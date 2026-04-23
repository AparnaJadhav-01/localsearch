"""
indexer.py — Core search engine

Responsibilities:
  1. Crawl folders and parse .txt .md .pdf .docx files
  2. Build an inverted index:  token → {file_id: [positions]}
  3. Compute TF-IDF scores for ranking
  4. Answer search queries (plain text + AND / OR / NOT boolean)
  5. Return results with file metadata + snippet
  6. Persist the index to disk with pickle
"""

import os
import re
import math
import time
import pickle
import datetime
from collections import defaultdict
from typing import Optional

# ── Optional parsers (gracefully degraded if not installed) ──────────────────
try:
    import pdfplumber
    PDF_SUPPORT = True
except ImportError:
    PDF_SUPPORT = False

try:
    from docx import Document as DocxDocument
    DOCX_SUPPORT = True
except ImportError:
    DOCX_SUPPORT = False

# ── Constants ────────────────────────────────────────────────────────────────
SUPPORTED_EXTENSIONS = {".txt", ".md", ".pdf", ".docx"}
SNIPPET_RADIUS = 160          # characters around a match for the snippet
MAX_FILE_SIZE_MB = 50         # skip files larger than this
STOPWORDS = {
    "a","an","the","and","or","not","in","on","at","to","for","of",
    "is","it","its","be","was","are","were","as","by","from","with",
    "that","this","he","she","they","we","i","you","have","has","had",
    "do","did","does","will","would","could","should","may","might",
    "but","if","so","yet","no","up","out","about","than","then","when",
    "which","who","how","all","each","any","one","two","more","also",
}

# ── Indexer ──────────────────────────────────────────────────────────────────

class Indexer:
    def __init__(self, roots: list[str], index_path: str):
        self.roots = roots
        self.index_path = index_path

        # ── Core data structures ──────────────────────────────────────────
        # file_id (int) → metadata dict
        self.files: dict[int, dict] = {}

        # token → {file_id: [char_positions]}
        self.inverted_index: dict[str, dict[int, list[int]]] = defaultdict(lambda: defaultdict(list))

        # token → IDF score (computed after indexing all files)
        self.idf: dict[str, float] = {}

        # token → {file_id: TF-IDF score}
        self.tfidf: dict[str, dict[int, float]] = {}

        # raw text cache for snippet extraction
        self.text_cache: dict[int, str] = {}

        self._loaded = False
        self._last_indexed: Optional[str] = None

    # ─────────────────────────────────────────────────────────────────────────
    # Public API
    # ─────────────────────────────────────────────────────────────────────────

    def build(self) -> dict:
        """Crawl all roots, parse files, build index, save to disk."""
        print("  Building index…")
        t0 = time.time()

        # Reset
        self.files = {}
        self.inverted_index = defaultdict(lambda: defaultdict(list))
        self.text_cache = {}

        file_id = 0
        for root in self.roots:
            if not os.path.isdir(root):
                print(f"    ⚠ root not found, skipping: {root}")
                continue
            print(f"    Scanning: {root}")
            for dirpath, dirnames, filenames in os.walk(root):
                # Skip hidden directories (works on both Windows and Unix)
                dirnames[:] = [
                    d for d in dirnames
                    if not d.startswith('.')
                    and not d.startswith('__')
                    and d not in {'node_modules', '$RECYCLE.BIN', 'System Volume Information'}
                ]
                for fname in filenames:
                    ext = os.path.splitext(fname)[1].lower()
                    if ext not in SUPPORTED_EXTENSIONS:
                        continue
                    fpath = os.path.join(dirpath, fname)
                    try:
                        self._index_file(fpath, file_id)
                        print(f"    + indexed: {fname}")
                        file_id += 1
                    except Exception as e:
                        print(f"    ⚠ skipped {fname}: {e}")

        if file_id == 0:
            print("  ⚠ No supported files found (.txt .md .pdf .docx)")
            print(f"     Looked in: {self.roots}")

        # Compute TF-IDF weights
        self._compute_tfidf()

        self._last_indexed = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        self._loaded = True
        self.save()

        elapsed = round(time.time() - t0, 2)
        stats = self.stats()
        print(f"  Indexed {stats['file_count']} files / {stats['word_count']:,} unique tokens in {elapsed}s")
        return stats

    def search(self, query: str, limit: int = 20) -> list[dict]:
        """
        Search the index. Supports:
          - Plain text:  python flask
          - Quoted:      "inverted index"
          - Boolean:     python AND flask NOT django
        Returns a list of result dicts sorted by TF-IDF score descending.
        """
        if not self._loaded:
            return []

        # Parse boolean query
        must_have, must_not, should_have = self._parse_query(query)

        # Score each candidate document
        scores: dict[int, float] = defaultdict(float)

        def add_token_scores(tokens, weight=1.0):
            for tok in tokens:
                tok = tok.lower()
                if tok in self.tfidf:
                    for fid, score in self.tfidf[tok].items():
                        scores[fid] += score * weight

        add_token_scores(should_have, weight=1.0)
        add_token_scores(must_have,   weight=2.0)

        # Filter: must_have tokens must ALL appear
        if must_have:
            required_files = None
            for tok in must_have:
                tok = tok.lower()
                present = set(self.inverted_index.get(tok, {}).keys())
                required_files = present if required_files is None else required_files & present
            if required_files is not None:
                scores = {fid: s for fid, s in scores.items() if fid in required_files}

        # Filter: must_not tokens must NOT appear
        if must_not:
            excluded = set()
            for tok in must_not:
                tok = tok.lower()
                excluded |= set(self.inverted_index.get(tok, {}).keys())
            scores = {fid: s for fid, s in scores.items() if fid not in excluded}

        if not scores:
            return []

        # Normalise scores to 0-1
        max_score = max(scores.values()) or 1.0
        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:limit]

        results = []
        all_tokens = [t.lower() for t in must_have + should_have]

        for fid, raw_score in ranked:
            meta = self.files.get(fid)
            if not meta:
                continue

            text = self.text_cache.get(fid, "")
            snippet = self._extract_snippet(text, all_tokens)
            matches = sum(
                len(self.inverted_index.get(t, {}).get(fid, []))
                for t in all_tokens
            )

            results.append({
                "file":     os.path.basename(meta["path"]),
                "path":     meta["path"],
                "ext":      meta["ext"].lstrip("."),
                "score":    round(raw_score / max_score, 4),
                "snippet":  snippet,
                "size":     self._format_size(meta["size"]),
                "modified": self._relative_time(meta["modified"]),
                "matches":  matches,
            })

        return results

    def load(self):
        """Load index from disk (fast startup)."""
        if not os.path.isfile(self.index_path):
            return
        try:
            with open(self.index_path, "rb") as f:
                data = pickle.load(f)
            self.files          = data["files"]
            self.inverted_index = data["inverted_index"]
            self.idf            = data["idf"]
            self.tfidf          = data["tfidf"]
            self.text_cache     = data["text_cache"]
            self._last_indexed  = data.get("last_indexed")
            self._loaded        = True
            print(f"  Loaded index: {len(self.files)} files")
        except Exception as e:
            print(f"  Could not load index: {e}")

    def save(self):
        """Persist index to disk."""
        data = {
            "files":          self.files,
            "inverted_index": dict(self.inverted_index),
            "idf":            self.idf,
            "tfidf":          self.tfidf,
            "text_cache":     self.text_cache,
            "last_indexed":   self._last_indexed,
        }
        with open(self.index_path, "wb") as f:
            pickle.dump(data, f, protocol=pickle.HIGHEST_PROTOCOL)

    def is_loaded(self) -> bool:
        return self._loaded

    def stats(self) -> dict:
        return {
            "file_count":   len(self.files),
            "word_count":   len(self.tfidf),
            "last_indexed": self._last_indexed or "never",
        }

    # ─────────────────────────────────────────────────────────────────────────
    # Indexing internals
    # ─────────────────────────────────────────────────────────────────────────

    def _index_file(self, path: str, file_id: int):
        """Parse one file and add its tokens to the inverted index."""
        size = os.path.getsize(path)
        if size > MAX_FILE_SIZE_MB * 1024 * 1024:
            return

        ext = os.path.splitext(path)[1].lower()
        text = self._read_file(path, ext)
        if not text.strip():
            return

        tokens = self._tokenize(text)
        if not tokens:
            return

        self.files[file_id] = {
            "path":     path.replace("\\", "/"),
            "ext":      ext,
            "size":     size,
            "modified": os.path.getmtime(path),
        }
        self.text_cache[file_id] = text[:4000]  # keep first 4000 chars for snippets

        for pos, token in enumerate(tokens):
            self.inverted_index[token][file_id].append(pos)

    def _read_file(self, path: str, ext: str) -> str:
        """Read and return the text content of a file."""
        if ext in (".txt", ".md"):
            return self._read_text(path)
        elif ext == ".pdf":
            return self._read_pdf(path)
        elif ext == ".docx":
            return self._read_docx(path)
        return ""

    def _read_text(self, path: str) -> str:
        for enc in ("utf-8", "latin-1", "cp1252"):
            try:
                with open(path, "r", encoding=enc) as f:
                    return f.read()
            except UnicodeDecodeError:
                continue
        return ""

    def _read_pdf(self, path: str) -> str:
        if not PDF_SUPPORT:
            return ""
        try:
            parts = []
            with pdfplumber.open(path) as pdf:
                for page in pdf.pages[:40]:  # cap at 40 pages
                    t = page.extract_text()
                    if t:
                        parts.append(t)
            return "\n".join(parts)
        except Exception:
            return ""

    def _read_docx(self, path: str) -> str:
        if not DOCX_SUPPORT:
            return ""
        try:
            doc = DocxDocument(path)
            return "\n".join(p.text for p in doc.paragraphs if p.text.strip())
        except Exception:
            return ""

    # ─────────────────────────────────────────────────────────────────────────
    # TF-IDF
    # ─────────────────────────────────────────────────────────────────────────

    def _compute_tfidf(self):
        """
        TF-IDF explanation (for interviews):

        TF (term frequency) = how often a word appears in *this* document
            TF(t,d) = count(t in d) / total_tokens(d)

        IDF (inverse document frequency) = how rare the word is across ALL docs
            IDF(t) = log( N / df(t) )
            where N = total documents, df(t) = documents containing t

        TF-IDF = TF × IDF
            High score = word appears a lot in this file but rarely elsewhere.
            Common words like "the" get near-zero IDF → near-zero TF-IDF.
            Specific words like "eigenvalue" get high IDF → high TF-IDF.
        """
        N = len(self.files)
        if N == 0:
            return

        # Compute TF per file per token
        # tf[file_id][token] = raw_frequency / total_tokens_in_file
        tf: dict[int, dict[str, float]] = {}
        for token, file_positions in self.inverted_index.items():
            for fid, positions in file_positions.items():
                if fid not in tf:
                    tf[fid] = {}
                tf[fid][token] = len(positions)  # raw count (normalise below)

        # Normalise TF by document length
        for fid in tf:
            total = sum(tf[fid].values()) or 1
            for token in tf[fid]:
                tf[fid][token] /= total

        # Compute IDF
        self.idf = {}
        for token, file_positions in self.inverted_index.items():
            df = len(file_positions)  # number of documents containing this token
            self.idf[token] = math.log((N + 1) / (df + 1)) + 1  # +1 smoothing

        # Compute TF-IDF
        self.tfidf = defaultdict(dict)
        for fid, token_tfs in tf.items():
            for token, tf_score in token_tfs.items():
                self.tfidf[token][fid] = tf_score * self.idf.get(token, 1.0)

    # ─────────────────────────────────────────────────────────────────────────
    # Query parsing
    # ─────────────────────────────────────────────────────────────────────────

    def _parse_query(self, query: str) -> tuple[list, list, list]:
        """
        Returns (must_have, must_not, should_have).

        Examples:
          "python flask"           → ([], [], ["python", "flask"])
          "python AND flask"       → (["python","flask"], [], [])
          "python NOT django"      → ([], ["django"], ["python"])
          "python AND flask NOT django"
        """
        must_have, must_not, should_have = [], [], []
        tokens = query.strip().split()
        i = 0
        while i < len(tokens):
            tok = tokens[i]
            if tok.upper() == "AND" and i + 1 < len(tokens):
                # previous token becomes must_have too
                if should_have:
                    must_have.extend(should_have)
                    should_have = []
                must_have.append(tokens[i + 1])
                i += 2
            elif tok.upper() == "NOT" and i + 1 < len(tokens):
                must_not.append(tokens[i + 1])
                i += 2
            elif tok.upper() == "OR":
                i += 1  # OR is implicit (all tokens scored)
            else:
                should_have.append(tok)
                i += 1

        return must_have, must_not, should_have

    # ─────────────────────────────────────────────────────────────────────────
    # Tokenisation
    # ─────────────────────────────────────────────────────────────────────────

    def _tokenize(self, text: str) -> list[str]:
        """
        Lowercase → keep only alphanumeric + apostrophes → split →
        remove stopwords → remove very short tokens.
        """
        text = text.lower()
        text = re.sub(r"[^a-z0-9\s']", " ", text)
        tokens = text.split()
        return [t for t in tokens if len(t) > 2 and t not in STOPWORDS]

    # ─────────────────────────────────────────────────────────────────────────
    # Snippet extraction
    # ─────────────────────────────────────────────────────────────────────────

    def _extract_snippet(self, text: str, tokens: list[str]) -> str:
        """
        Find the first occurrence of any search token in the raw text
        and return a window of characters around it.
        """
        if not text or not tokens:
            return text[:200] if text else ""

        text_lower = text.lower()
        best_pos = len(text)

        for tok in tokens:
            pos = text_lower.find(tok)
            if 0 <= pos < best_pos:
                best_pos = pos

        if best_pos == len(text):
            return text[:200]

        start = max(0, best_pos - SNIPPET_RADIUS // 2)
        end   = min(len(text), best_pos + SNIPPET_RADIUS)

        snippet = text[start:end].strip()
        if start > 0:
            snippet = "…" + snippet
        if end < len(text):
            snippet = snippet + "…"

        return snippet

    # ─────────────────────────────────────────────────────────────────────────
    # Formatting helpers
    # ─────────────────────────────────────────────────────────────────────────

    def _format_size(self, bytes_: int) -> str:
        for unit in ("B", "KB", "MB", "GB"):
            if bytes_ < 1024:
                return f"{bytes_:.1f} {unit}"
            bytes_ /= 1024
        return f"{bytes_:.1f} TB"

    def _relative_time(self, timestamp: float) -> str:
        delta = time.time() - timestamp
        if delta < 60:
            return "just now"
        elif delta < 3600:
            return f"{int(delta//60)} min ago"
        elif delta < 86400:
            return f"{int(delta//3600)} hr ago"
        elif delta < 7 * 86400:
            return f"{int(delta//86400)} days ago"
        else:
            return datetime.datetime.fromtimestamp(timestamp).strftime("%b %d %Y")
