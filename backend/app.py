# BACKEND
"""Entry point: python app.py [port]"""
import os
import signal
import sys
import threading

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from application import storage  # noqa: E402
from database.db import init_db  # noqa: E402
from presentation import api  # noqa: E402
from presentation.api import make_server  # noqa: E402


@api.route("GET", "/api/health", False)
def _health(c):
    """Open this in a browser (/api/health) to see whether the permanent backup is working. It shows no secrets."""
    return 200, {"ok": True, "storage": storage.status()}


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else int(os.environ.get("PORT", 8000))
    try:
        print(storage.restore_db())  # empty disk (Render free plan)? bring the database back from the bucket before anything else
    except storage.StorageError as e:
        print("\nSTOPPED so the saved data is not overwritten: %s" % e)
        sys.exit(1)
    init_db()
    try:
        server = make_server(os.environ.get("HOST", "127.0.0.1"), port)
    except OSError:
        print("\nPort %d is already in use (FishMatch may already be running in another window)." % port)
        print("Close that window, or use another port:  python app.py %d" % (port + 1))
        sys.exit(1)
    print("FishMatch running. Open this in your browser:  http://localhost:%d  (Ctrl+C to stop)" % port)
    storage.start_background()  # uploads the database after every change; does nothing when permanent storage is off
    if hasattr(signal, "SIGTERM"):  # the host (Render) stops the site with SIGTERM: leave the loop so the last backup can be sent
        signal.signal(signal.SIGTERM, lambda *_: threading.Thread(target=server.shutdown, daemon=True).start())
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        storage.final_snapshot()
