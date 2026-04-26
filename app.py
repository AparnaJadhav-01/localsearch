"""
LocalSearch — Flask backend
Routes: GET /search, POST /index, POST /open, GET /status
"""

import os
import subprocess
import sys
import platform
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from indexer import Indexer

app = Flask(__name__)
CORS(app)  # allow requests from the browser UI (file:// or localhost)

UI_DIR = os.path.dirname(os.path.abspath(__file__))

# ── Config ──────────────────────────────────────────────────────────────────
# Default: index the user's home Documents + Notes folders.
# Override with the SEARCH_ROOT env var:  export SEARCH_ROOT=~/my-notes
DEFAULT_ROOTS = [
    os.path.join(os.path.dirname(__file__), "sample_docs"),
    os.path.expanduser("~/Documents"),
    os.path.expanduser("~/Downloads"),
    os.path.expanduser("~/Notes"),
    os.path.expanduser("~/notes"),
    os.path.expanduser("~/Desktop"),
]
SEARCH_ROOT = os.environ.get("SEARCH_ROOT", None)
if SEARCH_ROOT:
    # Support multiple roots separated by os.pathsep (: on Mac/Linux, ; on Windows)
    ROOTS = [os.path.expanduser(r.strip()) for r in SEARCH_ROOT.split(os.pathsep)]
    ROOTS = [r for r in ROOTS if os.path.isdir(r)]
else:
    ROOTS = [r for r in DEFAULT_ROOTS if os.path.isdir(r)]
    if not ROOTS:
        ROOTS = [os.getcwd()]

INDEX_PATH = os.path.join(os.path.dirname(__file__), "search_index.pkl")

# ── Singleton indexer ────────────────────────────────────────────────────────
indexer = Indexer(roots=ROOTS, index_path=INDEX_PATH)

# Load existing index on startup (fast — reads from disk)
indexer.load()

# ── Routes ───────────────────────────────────────────────────────────────────

@app.route("/")
def serve_ui():
    """Serve the browser UI at http://127.0.0.1:5000"""
    return send_from_directory(UI_DIR, "index.html")


@app.route("/status")
def status():
    """Health check + index stats."""
    stats = indexer.stats()
    return jsonify({
        "ok": True,
        "file_count": stats["file_count"],
        "word_count": stats["word_count"],
        "last_indexed": stats["last_indexed"],
        "roots": ROOTS,
    })


@app.route("/search")
def search():
    """
    GET /search?q=<query>&limit=<n>
    Returns ranked results with file info and snippet.
    Supports:  plain text, AND / OR / NOT boolean operators.
    """
    q = request.args.get("q", "").strip()
    limit = int(request.args.get("limit", 20))

    if not q:
        return jsonify({"results": [], "query": q, "total": 0})

    results = indexer.search(q, limit=limit)
    return jsonify({
        "query": q,
        "total": len(results),
        "results": results,
    })


@app.route("/index", methods=["POST"])
def rebuild_index():
    """
    POST /index
    Crawls all roots and rebuilds the index. Blocking — takes a few seconds.
    For large collections, run this in a background thread instead.
    """
    stats = indexer.build()
    return jsonify({
        "ok": True,
        "file_count": stats["file_count"],
        "word_count": stats["word_count"],
        "last_indexed": stats["last_indexed"],
    })


@app.route("/open", methods=["POST"])
def open_file():
    """
    POST /open  { "path": "/absolute/path/to/file.md" }
    Opens the file in the OS default application.
    """
    data = request.get_json(silent=True) or {}
    path = data.get("path", "").strip()

    if not path:
        return jsonify({"ok": False, "error": "no path provided"}), 400

    # Unify slashes first (index stores paths with forward slashes)
    # then let os.path.abspath resolve to the correct OS format
    path = path.replace("\\", "/")
    path = os.path.abspath(os.path.expanduser(path))

    print(f"  [open] Attempting to open: {path}")

    if not os.path.isfile(path):
        print(f"  [open] File not found: {path}")
        return jsonify({"ok": False, "error": f"file not found: {path}"}), 404

    try:
        system = platform.system()
        if system == "Windows":
            # subprocess with 'start' is more reliable than os.startfile
            # from a server process — shell=True is required for 'start'
            subprocess.Popen(
                f'start "" "{path}"',
                shell=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        elif system == "Darwin":
            subprocess.Popen(["open", path])
        else:
            subprocess.Popen(["xdg-open", path])

        return jsonify({"ok": True, "path": path})
    except Exception as e:
        print(f"  [open] Error: {e}")
        return jsonify({"ok": False, "error": str(e)}), 500


# ── Entry point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print(f"\n  LocalSearch backend")
    print(f"  Indexing roots: {ROOTS}")
    print(f"  Index file:     {INDEX_PATH}\n")

    # Build if: no saved index exists, OR saved index has 0 files (was empty/corrupt) 
    IS_PRODUCTION = os.environ.get("RENDER", False)  # Render sets this automatically

    stats = indexer.stats()
    if IS_PRODUCTION or not indexer.is_loaded() or stats["file_count"] == 0:
        print("  Building fresh index...")
        indexer.build()
        print("  Done.\n")
    else:
        print(f"  Index ready: {stats['file_count']} files loaded.\n")

# Running on localhost
# app.run(host="127.0.0.1", port=5000, debug=False)

# Render
port = int(os.environ.get("PORT", 5000))
app.run(host="0.0.0.0", port=port, debug=False)