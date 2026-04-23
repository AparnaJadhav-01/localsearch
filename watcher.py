"""
watcher.py — Auto re-index when files change

Uses the `watchdog` library to monitor your document folders.
Run this alongside app.py in a separate terminal, or integrate
it into app.py using threading (see comment at bottom).

Usage:
    python watcher.py
"""

import sys
import time
import threading
import requests
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

SUPPORTED_EXTENSIONS = {".txt", ".md", ".pdf", ".docx"}
FLASK_URL = "http://localhost:5000"
DEBOUNCE_SECONDS = 3.0   # wait this long after last change before re-indexing


class ChangeHandler(FileSystemEventHandler):
    def __init__(self):
        self._timer: threading.Timer | None = None
        self._lock = threading.Lock()

    def on_any_event(self, event):
        if event.is_directory:
            return
        # Only react to supported file types
        src = event.src_path.lower()
        if not any(src.endswith(ext) for ext in SUPPORTED_EXTENSIONS):
            return
        # Debounce: reset timer on every rapid change
        with self._lock:
            if self._timer:
                self._timer.cancel()
            self._timer = threading.Timer(DEBOUNCE_SECONDS, self._reindex)
            self._timer.start()

    def _reindex(self):
        print("\n  [watcher] File change detected — triggering re-index…", flush=True)
        try:
            resp = requests.post(f"{FLASK_URL}/index", timeout=120)
            data = resp.json()
            print(
                f"  [watcher] Done — {data.get('file_count')} files indexed",
                flush=True
            )
        except Exception as e:
            print(f"  [watcher] Re-index failed: {e}", flush=True)


def start_watcher(roots: list[str]):
    handler = ChangeHandler()
    observer = Observer()
    for root in roots:
        observer.schedule(handler, root, recursive=True)
        print(f"  [watcher] Watching: {root}")
    observer.start()
    print("  [watcher] Running — press Ctrl+C to stop\n")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()


if __name__ == "__main__":
    import os

    roots_env = os.environ.get("SEARCH_ROOT")
    if roots_env:
        roots = [os.path.expanduser(roots_env)]
    else:
        candidates = [
            os.path.expanduser("~/Documents"),
            os.path.expanduser("~/Notes"),
            os.path.expanduser("~/notes"),
        ]
        roots = [r for r in candidates if os.path.isdir(r)]
        if not roots:
            roots = [os.getcwd()]

    start_watcher(roots)


# ── How to integrate into app.py instead of running separately ────────────────
#
# In app.py, after creating the `indexer` object:
#
#   import threading
#   from watcher import start_watcher
#
#   watcher_thread = threading.Thread(
#       target=start_watcher,
#       args=(ROOTS,),
#       daemon=True,   # exits when Flask exits
#   )
#   watcher_thread.start()
