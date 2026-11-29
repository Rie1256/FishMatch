# BACKEND
"""Permanent storage checks, against a small fake S3 bucket that really verifies the request signatures.
Run: python tests/test_storage.py"""
import base64
import json
import os
import re
import signal
import socket
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
TMP = tempfile.mkdtemp()
os.environ["FISHMATCH_DB"] = os.path.join(TMP, "a", "fishmatch.db")
os.environ["FISHMATCH_UPLOADS"] = os.path.join(TMP, "a", "uploads")
for k in list(os.environ):
    if k.startswith("FISHMATCH_S3_"):
        del os.environ[k]

from application import auth, storage, uploads  # noqa: E402
from database import db  # noqa: E402
from database.db import init_db  # noqa: E402

fails = []


def check(name, ok):
    print(("PASS  " if ok else "FAIL  ") + name)
    if not ok:
        fails.append(name)


# ---------- a fake bucket (path style, checks the SigV4 signature on every request) ----------
SECRET, KEY_ID, REGION, BUCKET = "test/secret+key", "AKIATEST", "us-west-004", "fishbucket"
OBJECTS, BAD_SIG, FAIL_MODE = {}, [], {"on": False}


class Fake(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _check(self, body):
        auth_h = self.headers.get("Authorization", "")
        m = re.match(r"AWS4-HMAC-SHA256 Credential=([^/]+)/(\d{8})/([^/]+)/s3/aws4_request, SignedHeaders=([^,]+), Signature=([0-9a-f]{64})$", auth_h)
        if not m or m.group(1) != KEY_ID or m.group(3) != REGION:
            return False
        names = m.group(4).split(";")
        hdr = {n: self.headers.get(n) for n in names}
        import hashlib
        if self.headers.get("x-amz-content-sha256") != hashlib.sha256(body).hexdigest():
            return False
        sig, _, _ = storage.signature(self.command, self.path.split("?")[0], "", hdr, self.headers["x-amz-content-sha256"], self.headers["x-amz-date"], REGION, "s3", SECRET)
        return sig == m.group(5)

    def _do(self):
        n = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(n) if n else b""
        if FAIL_MODE["on"]:
            self.send_response(503)
            self.end_headers()
            return
        if not self._check(body):
            BAD_SIG.append(self.path)
            self.send_response(403)
            self.end_headers()
            self.wfile.write(b"<Error>SignatureDoesNotMatch</Error>")
            return
        key = self.path.split("?")[0]
        if self.command == "PUT":
            OBJECTS[key] = body
            self.send_response(200)
            self.end_headers()
        elif self.command == "GET":
            if key in OBJECTS:
                self.send_response(200)
                self.send_header("Content-Length", str(len(OBJECTS[key])))
                self.end_headers()
                self.wfile.write(OBJECTS[key])
            else:
                self.send_response(404)
                self.end_headers()
        elif self.command == "DELETE":
            OBJECTS.pop(key, None)
            self.send_response(204)
            self.end_headers()

    do_GET = do_PUT = do_DELETE = _do


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


srv = ThreadingHTTPServer(("127.0.0.1", free_port()), Fake)
srv.daemon_threads = True
threading.Thread(target=srv.serve_forever, daemon=True).start()
ENDPOINT = "http://127.0.0.1:%d" % srv.server_address[1]
S3_ENV = {"FISHMATCH_S3_ENDPOINT": ENDPOINT, "FISHMATCH_S3_BUCKET": BUCKET, "FISHMATCH_S3_KEY_ID": KEY_ID, "FISHMATCH_S3_SECRET": SECRET,
          "FISHMATCH_S3_REGION": REGION, "FISHMATCH_S3_PREFIX": "fishmatch/"}

# ---------- 1. the signer ----------
sig, signed, scope = storage.signature("GET", "/", "", {"host": "example.amazonaws.com", "x-amz-date": "20150830T123600Z"},
                                       "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855", "20150830T123600Z", "us-east-1", "service",
                                       "wJalrXUtnFEMI/K7MDENG+bPxRfiCYEXAMPLEKEY")
check("signature matches the official AWS test vector", sig == "5fa00fa31553b73ebf1942676e86291e8372ff2a2260956d9b8aae1d763fbf31")

# ---------- 2. off by default: nothing changes ----------
check("storage is off without settings", not storage.enabled() and "OFF" in storage.restore_db())
check("snapshot and images do nothing when off", storage.snapshot_db() is False and storage.get_image("x.png") is None)
PNG = "data:image/png;base64," + base64.b64encode(b"\x89PNG\r\n\x1a\n" + b"x" * 60).decode()
os.makedirs(os.path.dirname(db.db_path()), exist_ok=True)
init_db()
u1 = auth.public(db.fetch_one("SELECT * FROM users WHERE id=?", (db.execute("INSERT INTO users(name,email,password_hash,role,phone,location) VALUES('Off','off@x.com','x','buyer','1','x')"),)))
url_off = uploads.save(u1, PNG)
check("photos still save locally when storage is off", os.path.isfile(os.path.join(uploads.folder(), url_off.split("/")[-1])) and not OBJECTS)

# ---------- 3. turn it on ----------
os.environ.update(S3_ENV)
check("storage turns on with the five settings", storage.enabled())
check("status never shows keys", "secret" not in json.dumps(storage.status()).lower() and BUCKET not in json.dumps(storage.status()))
check("snapshot is refused before the start-up restore (cannot overwrite a good backup with an empty db)", storage.snapshot_db() is False and not OBJECTS)
os.remove(db.db_path())
check("empty disk + empty bucket = fresh start", "fresh" in storage.restore_db())
init_db()
a = auth.register({"name": "Mang Tonyo", "email": "tonyo@x.com", "password": "Passw0rd!", "role": "fisherfolk", "phone": "09171234567", "location": "Bulan, Sorsogon"})
seller = auth.public(db.fetch_one("SELECT * FROM users WHERE email='tonyo@x.com'"))
check("the database is uploaded to the bucket", storage.snapshot_db() is True and "/%s/fishmatch/db/fishmatch.db" % BUCKET in OBJECTS)
check("a daily copy is kept too", any("/db/daily-" in k for k in OBJECTS))
check("every request was signed correctly", not BAD_SIG)
url = uploads.save(seller, PNG)
name = url.split("/")[-1]
check("a new photo goes to the bucket at once", "/%s/fishmatch/img/%s" % (BUCKET, name) in OBJECTS)
storage.snapshot_db()  # (the background thread does this a few seconds after every change)

# ---------- 4. the disk is wiped (what Render does on every restart) ----------
os.remove(db.db_path())
for f in os.listdir(uploads.folder()):
    os.remove(os.path.join(uploads.folder(), f))
msg = storage.restore_db()
check("database comes back from the bucket", "restored" in msg and os.path.getsize(db.db_path()) > 0)
init_db()
check("the account is still there", db.fetch_one("SELECT name FROM users WHERE email='tonyo@x.com'")["name"] == "Mang Tonyo")
check("and can log in again with the same password", auth.login("tonyo@x.com", "Passw0rd!")[1]["id"] == seller["id"])
got = uploads.read(name)
check("the photo is fetched back from the bucket", got is not None and got[1] == "image/png" and got[0].startswith(b"\x89PNG"))
check("the photo is cached on disk again", os.path.isfile(os.path.join(uploads.folder(), name)))
check("a photo the bucket does not have is simply 404", uploads.read("0" * 32 + ".png") is None)
check("an existing disk database is not overwritten by restore", "already" in storage.restore_db())

# ---------- 5. safety ----------
storage._safe = False
FAIL_MODE["on"] = True
os.remove(db.db_path())
real_sleep = time.sleep
time.sleep = lambda s: None  # do not wait for the retries (storage uses the same time module)
try:
    storage.restore_db()
    check("bucket down at start-up: refuses to start with an empty database", False)
except storage.StorageError:
    check("bucket down at start-up: refuses to start with an empty database", True)
time.sleep = real_sleep
check("and the damaged-state upload is blocked", storage.snapshot_db() is False)
FAIL_MODE["on"] = False
good = OBJECTS["/%s/fishmatch/db/fishmatch.db" % BUCKET]
OBJECTS["/%s/fishmatch/db/fishmatch.db" % BUCKET] = b"this is not a database"
try:
    storage.restore_db()
    check("a damaged backup is never used", False)
except storage.StorageError as e:
    check("a damaged backup is never used", "damaged" in str(e) and not os.path.exists(db.db_path()))
OBJECTS["/%s/fishmatch/db/fishmatch.db" % BUCKET] = good
bad_before = len(BAD_SIG)
saved = os.environ["FISHMATCH_S3_SECRET"]
os.environ["FISHMATCH_S3_SECRET"] = "wrong"
try:
    storage.restore_db()
    check("wrong keys give a clear error", False)
except storage.StorageError as e:
    check("wrong keys give a clear error", "refused the keys" in str(e))
os.environ["FISHMATCH_S3_SECRET"] = saved
storage.restore_db()
init_db()

# ---------- 6. changes are noticed and uploaded by the background thread ----------
storage.start_background(interval=0.2)
time.sleep(0.7)
OBJECTS["/%s/fishmatch/db/fishmatch.db" % BUCKET] = b""
db.execute("UPDATE users SET bio='saved by the backup thread' WHERE email='tonyo@x.com'")
for _ in range(30):
    time.sleep(0.2)
    if OBJECTS["/%s/fishmatch/db/fishmatch.db" % BUCKET]:
        break
check("a change in the database is uploaded within seconds", len(OBJECTS["/%s/fishmatch/db/fishmatch.db" % BUCKET]) > 1000)
tmpdb = os.path.join(TMP, "check.db")
open(tmpdb, "wb").write(OBJECTS["/%s/fishmatch/db/fishmatch.db" % BUCKET])
import sqlite3  # noqa: E402
check("the uploaded copy has the new data", sqlite3.connect(tmpdb).execute("SELECT bio FROM users WHERE email='tonyo@x.com'").fetchone()[0] == "saved by the backup thread")
storage.final_snapshot()

# ---------- 7. deleting an account removes its photos from the bucket too ----------
check("photo is in the bucket before the account is deleted", "/%s/fishmatch/img/%s" % (BUCKET, name) in OBJECTS)
uploads.purge_user(seller["id"])
check("deleting the account removes the photo from the bucket", "/%s/fishmatch/img/%s" % (BUCKET, name) not in OBJECTS)
check("only the deliberately wrong keys were ever refused", len(BAD_SIG) == bad_before + 1)

# ---------- 8. the real server, stopped and started on a brand-new empty disk ----------
OBJECTS.clear()


def start(tag):
    port = free_port()
    env = dict(os.environ, **S3_ENV, FISHMATCH_DB=os.path.join(TMP, tag, "fishmatch.db"), FISHMATCH_UPLOADS=os.path.join(TMP, tag, "uploads"), PORT=str(port), HOST="127.0.0.1")
    p = subprocess.Popen([sys.executable, os.path.join(HERE, "app.py")], env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    lines = []
    for _ in range(100):
        line = p.stdout.readline()
        lines.append(line)
        if "FishMatch running" in line or p.poll() is not None:
            break
    return p, port, lines


def call(port, method, path, body=None, tok=None, raw=False):
    h = {"Content-Type": "application/json", "X-Requested-With": "fishmatch"}
    if tok:
        h["X-Session-Token"] = tok
    req = urllib.request.Request("http://127.0.0.1:%d%s" % (port, path), data=json.dumps(body).encode() if body is not None else None, headers=h, method=method)
    try:
        r = urllib.request.urlopen(req)
        d = r.read()
        return r.status, d if raw else json.loads(d)
    except urllib.error.HTTPError as e:
        return e.code, e.read()


p1, port1, lines1 = start("run1")
check("server 1 starts with a fresh database", any("fresh database" in l for l in lines1) and p1.poll() is None)
st, user = call(port1, "POST", "/api/register", {"name": "Aling Rosa", "email": "rosa@x.com", "password": "Passw0rd!", "role": "fisherfolk", "phone": "09171234567", "location": "Cavite"})
tok = user["session_token"]
st, up = call(port1, "POST", "/api/upload", {"data": PNG}, tok)
check("server 1: account created and photo uploaded", st == 201 and up["url"].startswith("/uploads/"))
st, h = call(port1, "GET", "/api/health")
check("health page works and shows no secrets", st == 200 and h["storage"]["enabled"] is True and "secret" not in json.dumps(h).lower())
time.sleep(1)
p1.send_signal(signal.SIGTERM)  # exactly what Render does before it sleeps or redeploys
try:
    out1 = p1.communicate(timeout=30)[0]
except subprocess.TimeoutExpired:
    p1.kill()
    out1 = ""
check("server 1 stops cleanly and sends a final backup", p1.returncode == 0 and "Final backup uploaded" in out1)

p2, port2, lines2 = start("run2")  # a different, EMPTY folder = a new Render disk
check("server 2 restores the database on the empty disk", any("restored from the bucket" in l for l in lines2) and p2.poll() is None)
st, login = call(port2, "POST", "/api/login", {"email": "rosa@x.com", "password": "Passw0rd!"})
check("server 2: the account survived the restart", st == 200 and login["name"] == "Aling Rosa")
st, img = call(port2, "GET", up["url"], raw=True)
check("server 2: the photo survived the restart", st == 200 and img.startswith(b"\x89PNG"))
p2.send_signal(signal.SIGTERM)
p2.communicate(timeout=30)

# bucket unreachable at start-up -> the server must refuse to start
env = dict(os.environ, **dict(S3_ENV, FISHMATCH_S3_ENDPOINT="http://127.0.0.1:%d" % free_port()), FISHMATCH_DB=os.path.join(TMP, "run3", "fishmatch.db"), FISHMATCH_UPLOADS=os.path.join(TMP, "run3", "u"), PORT=str(free_port()))
p3 = subprocess.run([sys.executable, os.path.join(HERE, "app.py")], env=env, capture_output=True, text=True, timeout=90)  # retries for about 15 seconds, then gives up
check("bucket unreachable at boot: server stops instead of opening an empty database", p3.returncode == 1 and "STOPPED" in p3.stdout and not os.path.exists(os.path.join(TMP, "run3", "fishmatch.db")))

print("\nAll checks passed." if not fails else "\nFAILED: %d" % len(fails))
sys.exit(1 if fails else 0)
