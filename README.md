# 🔍 LocalSearch — Local File Search Engine

> Full-text search across your documents — **instantly**. Built with Python, Flask, and a custom TF-IDF engine from scratch.

[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0-black?logo=flask)](https://flask.palletsprojects.com)

---

## 📸 Demo

> **Live demo →** [[https://localsearch-98sm.onrender.com](https://localsearch-98sm.onrender.com/)]
> *(May take 20–30 seconds to wake up on first load — free tier)*

Search across `.txt`, `.md`, `.pdf`, and `.docx` files with relevance ranking, keyword highlighting, and boolean query support — all from a clean browser UI.

---

## ✨ Features

- **Full-text search** across `.txt`, `.md`, `.pdf`, `.docx` files
- **TF-IDF ranking** — built from scratch, no external search libraries
- **Boolean queries** — `python AND flask NOT django`
- **Keyword highlighting** in result snippets
- **Live search** — results update as you type (280ms debounce)
- **Filter by file type** — `.md`, `.txt`, `.pdf`, `.docx`
- **Auto re-index** via file watcher (`watchdog`) on file save
- **Search history** — persisted in `localStorage`
- **One-click file open** — opens file in your OS default app
- **Sub-300ms** query response time

---

## 🗂 Project Structure

```
localsearch/
├── app.py                  ← Flask server (4 API routes)
├── indexer.py              ← Inverted index + TF-IDF engine
├── watcher.py              ← Auto re-index on file change (optional)
├── index.html              ← Browser UI (vanilla JS, no framework)
├── requirements.txt
├── sample_docs/            ← Demo documents (committed for hosted demo)
│   ├── personal/           ← Health records, budget, travel, offer letter
│   ├── tech/               ← OCI guide, AI proposal, API docs, system design
│   └── *.md / *.txt        ← Notes, cheatsheets, interview prep
└── search_index.pkl        ← Generated at runtime (gitignored)
```

---

## 🚀 Run Locally — 5 Steps

### Prerequisites
- Python 3.10 or higher
- pip

### 1. Clone the repo

```bash
git clone https://github.com/AparnaJadhav-01/localsearch.git
cd localsearch
```

### 2. Create a virtual environment

```bash
# Mac / Linux
python -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. (Optional) Point it at your own documents

By default the app indexes `~/Documents`, `~/Downloads`, `~/Desktop`, and `~/Notes`.

To override, set the `SEARCH_ROOT` environment variable:

```bash
# Mac / Linux
export SEARCH_ROOT=~/my-notes

# Windows (Command Prompt)
set SEARCH_ROOT=C:\Users\YourName\Documents

# Windows (PowerShell)
$env:SEARCH_ROOT = "C:\Users\YourName\Documents"

# Multiple folders (separate with : on Mac/Linux, ; on Windows)
export SEARCH_ROOT=~/Documents:~/Notes
```

### 5. Start the server

```bash
python app.py
```

On **first run**, the app automatically crawls your documents and builds the index. You'll see each file logged as it's indexed:

```
  LocalSearch backend
  Indexing roots: ['C:/Users/You/Downloads']
  Building index…
    + indexed: flask_notes.md
    + indexed: OCI_Access_Steps.txt
    + indexed: project_proposal.pdf
  Indexed 42 files / 18,432 unique tokens in 3.2s
```

Then open **http://127.0.0.1:5000** in your browser.

---

## 🔎 How to Search

| Query | Result |
|-------|--------|
| `flask` | All files mentioning flask |
| `oracle OCI` | Files mentioning oracle or OCI, ranked by relevance |
| `python AND flask` | Only files containing **both** terms |
| `python NOT django` | Python files, excluding any with django |
| `python AND flask NOT django` | Combined boolean |

Use the **filter chips** to narrow by file type, and the **sort dropdown** to sort by relevance or name.

---

## 🔄 Auto Re-index (Optional)

Run this in a **second terminal** to automatically re-index whenever you save a file:

```bash
python watcher.py
```

The watcher debounces rapid changes (3 second delay) so a bulk file save doesn't trigger multiple rebuilds.

Or click the **↻ re-index** button in the top-right of the UI to manually trigger a rebuild.

---

## 🌐 API Endpoints

The Flask backend exposes 4 endpoints:

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Serves the browser UI |
| `GET` | `/search?q=<query>&limit=<n>` | Search — returns ranked results with snippets |
| `POST` | `/index` | Rebuild the index (called by UI re-index button) |
| `POST` | `/open` | Open a file in OS default app `{ "path": "..." }` |
| `GET` | `/status` | Health check + file count + last indexed time |

### Example search response

```json
{
  "query": "flask",
  "total": 3,
  "results": [
    {
      "file": "python_flask_cheatsheet.md",
      "path": "C:/Users/You/Downloads/python_flask_cheatsheet.md",
      "ext": "md",
      "score": 0.94,
      "snippet": "...Flask is a lightweight WSGI web application framework...",
      "size": "4.2 KB",
      "modified": "2 hours ago",
      "matches": 7
    }
  ]
}
```

---

## ⚙️ How It Works

### Inverted Index

The indexer builds a data structure mapping every unique token to the list of files containing it:

```
"flask"  →  { "notes.md": [5, 23, 47],  "cheatsheet.txt": [12] }
"oracle" →  { "OCI_guide.pdf": [3, 89],  "meeting_notes.md": [14] }
```

This enables O(1) lookup per token instead of scanning every file on every search.

### TF-IDF Ranking

Results are ranked using TF-IDF (Term Frequency–Inverse Document Frequency):

```
TF(term, doc)  = count of term in doc / total tokens in doc
IDF(term)      = log(total_docs / docs_containing_term)
TF-IDF         = TF × IDF
```

Words common across all files (`"the"`, `"and"`) get near-zero IDF — they don't affect ranking.
Specific words rare across the corpus but frequent in one file get high scores — they surface that file.

### Boolean Query Parser

Queries are parsed for `AND`, `OR`, `NOT` operators before lookup:

- `AND` tokens are required in results and weighted 2× in scoring
- `NOT` tokens filter out any document containing them
- Plain tokens are treated as `OR` — all scored by relevance

---

## 📁 Supported File Types

| Extension | Parser |
|-----------|--------|
| `.txt` | Built-in `open()` with encoding fallback |
| `.md` | Built-in `open()` with encoding fallback |
| `.pdf` | `pdfplumber` (up to 40 pages per file) |
| `.docx` | `python-docx` |

Files larger than 50MB are skipped automatically.

---

## 🛠 Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.10+, Flask 3.0 |
| Search Engine | Custom inverted index + TF-IDF (no Elasticsearch) |
| File Parsing | `pdfplumber`, `python-docx` |
| File Watching | `watchdog` |
| Frontend | Vanilla JavaScript (no React/Vue) |
| Fonts | DM Sans + DM Mono (Google Fonts) |
| Persistence | `pickle` (index cache) |




