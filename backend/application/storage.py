# BACKEND
"""Permanent storage for hosts whose disk is wiped on every restart (Render free plan).

The app keeps using its normal SQLite file and uploads folder. This module copies them to an S3-compatible bucket
(Backblaze B2, Supabase Storage, Cloudflare R2, AWS S3 ...) and brings them back when the server starts on an empty disk.

  * database: a consistent snapshot is uploaded within seconds after any change, and again when the server is stopped
  * pictures: uploaded to the bucket the moment they are saved; fetched back (and cached on disk) when a file is missing
  * start-up: if the disk is empty, the database is downloaded and checked before the site opens. If the bucket cannot be
    reached, the server refuses to start instead of opening an EMPTY database that would later overwrite the good backup.

Turn it on with environment variables (all five are needed); without them nothing changes and the app works as before:
  FISHMATCH_S3_ENDPOINT   e.g. https://s3.us-west-004.backblazeb2.com
  FISHMATCH_S3_BUCKET     bucket name
  FISHMATCH_S3_KEY_ID     access key id
  FISHMATCH_S3_SECRET     secret access key
  FISHMATCH_S3_REGION     e.g. us-west-004
  FISHMATCH_S3_PREFIX     optional folder inside the bucket, e.g. fishmatch/
Only the Python standard library is used (requests are signed with AWS Signature V4).
"""
import hashlib
import hmac
import os
import sqlite3
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from contextlib import closing
from datetime import datetime, timezone

import config
from database import db

DB_KEY = "db/fishmatch.db"


class StorageError(Exception):
    """The bucket could not be reached or refused us."""


_lock = threading.Lock()
_stop = threading.Event()
_thread = None
_safe = False  # True only once start-up restore finished properly; snapshots are never uploaded before that
STATE = {"restored": "", "last_backup": "", "last_error": "", "backups": 0, "daily_day": ""}


# ---------- settings ----------
def _cfg():
    c = {k: config.get("s3_" + k).strip() for k in ("endpoint", "bucket", "key_id", "secret", "region", "prefix")}
    if not all(c[k] for k in ("endpoint", "bucket", "key_id", "secret", "region")):
        return None
    if "://" not in c["endpoint"]:
        c["endpoint"] = "https://" + c["endpoint"]
    c["endpoint"] = c["endpoint"].rstrip("/")
    c["prefix"] = c["prefix"].strip("/")
    c["prefix"] = c["prefix"] + "/" if c["prefix"] else ""
    return c


def enabled():
    return _cfg() is not None


def status():
    """Safe to show anyone: no keys, no bucket name."""
    return {"enabled": enabled(), "restored": STATE["restored"], "last_backup": STATE["last_backup"],
            "backups": STATE["backups"], "last_error": STATE["last_error"]}


# ---------- AWS Signature Version 4 ----------
def _hmac(key, msg):
    return hmac.new(key, msg.encode(), hashlib.sha256).digest()


def signature(method, uri, query, headers, payload_hash, amzdate, region, service, secret):
    """Returns (signature, signed_header_names, credential_scope). `headers` must include host and x-amz-date."""
    low = {k.lower(): " ".join(str(v).split()) for k, v in headers.items()}
    names = sorted(low)
    canon = "\n".join([method, uri, query, "".join("%s:%s\n" % (n, low[n]) for n in names), ";".join(names), payload_hash])
    scope = "%s/%s/%s/aws4_request" % (amzdate[:8], region, service)
    to_sign = "\n".join(["AWS4-HMAC-SHA256", amzdate, scope, hashlib.sha256(canon.encode()).hexdigest()])
    k = _hmac(("AWS4" + secret).encode(), amzdate[:8])
    for part in (region, service, "aws4_request"):
        k = _hmac(k, part)
    return hmac.new(k, to_sign.encode(), hashlib.sha256).hexdigest(), ";".join(names), scope


def _http(method, key, body=b"", ctype=None, tries=4):
    """One signed request to the bucket. Returns (status, bytes). 404 is a normal answer; anything else that fails raises StorageError."""
    c = _cfg()
    if not c:
        raise StorageError("Permanent storage is not set up.")
    ep = urllib.parse.urlparse(c["endpoint"])
    uri = urllib.parse.quote("%s/%s/%s%s" % (ep.path.rstrip("/"), c["bucket"], c["prefix"], key), safe="/~")  # path style: works on B2, R2, Supabase, AWS
    url = "%s://%s%s" % (ep.scheme, ep.netloc, uri)
    last = ""
    for attempt in range(tries):
        now = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        phash = hashlib.sha256(body).hexdigest()
        hdr = {"host": ep.netloc, "x-amz-content-sha256": phash, "x-amz-date": now}
        sig, signed, scope = signature(method, uri, "", hdr, phash, now, c["region"], "s3", c["secret"])
        req = urllib.request.Request(url, data=body if method == "PUT" else None, method=method, headers={
            "x-amz-content-sha256": phash, "x-amz-date": now,
            "Authorization": "AWS4-HMAC-SHA256 Credential=%s/%s, SignedHeaders=%s, Signature=%s" % (c["key_id"], scope, signed, sig)})
        if ctype:
            req.add_header("Content-Type", ctype)
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            data = e.read()[:300].decode("utf-8", "replace")
            if e.code == 404:
                return 404, b""
            last = "HTTP %d %s" % (e.code, data)
            if e.code in (401, 403):
                raise StorageError("The bucket refused the keys (%s). Check the key id, secret, region and bucket name." % last)
            if e.code < 500:
                raise StorageError("The bucket said: " + last)
        except (urllib.error.URLError, OSError) as e:
            last = str(getattr(e, "reason", e))
        time.sleep(min(8, 2 ** attempt))
    raise StorageError("Could not reach the bucket (%s)." % last)


# ---------- database ----------
def _integrity_ok(path):
    try:
        with closing(sqlite3.connect(path)) as c:
            return c.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
    except sqlite3.DatabaseError:
        return False


def restore_db():
    """Call once before init_db(). Brings the database back if this disk is empty. Returns a sentence for the log."""
    global _safe
    if not enabled():
        return "Permanent storage is OFF (set the FISHMATCH_S3_* variables to keep data across restarts)."
    path = db.db_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    if os.path.exists(path) and os.path.getsize(path) > 0:
        _safe = True
        STATE["restored"] = "kept the database already on disk"
        return "Permanent storage ON. Using the database already on this disk."
    status_code, data = _http("GET", DB_KEY)
    if status_code == 404:
        _safe = True
        STATE["restored"] = "no backup yet (fresh start)"
        return "Permanent storage ON. No backup in the bucket yet, starting a fresh database."
    tmp = path + ".restore"
    with open(tmp, "wb") as f:
        f.write(data)
    if not _integrity_ok(tmp):
        os.remove(tmp)
        raise StorageError("The backup in the bucket is damaged, so it was NOT used. Nothing was overwritten. Open the bucket and check db/fishmatch.db and the db/daily-*.db copies.")
    os.replace(tmp, path)
    STATE["restored"] = "restored %d KB from the bucket" % (len(data) // 1000)
    _safe = True
    return "Permanent storage ON. Database restored from the bucket (%d KB)." % (len(data) // 1000)


def snapshot_db():
    """Upload a consistent copy of the database now. Returns True if it was uploaded."""
    if not enabled() or not _safe:
        return False
    with _lock:
        fd, tmp = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        try:
            with closing(sqlite3.connect(db.db_path())) as src, closing(sqlite3.connect(tmp)) as dst:
                src.backup(dst)  # safe while the site is running
            if not _integrity_ok(tmp):
                raise StorageError("Local database failed its integrity check; the backup was not uploaded.")
            with open(tmp, "rb") as f:
                data = f.read()
        finally:
            try:
                os.remove(tmp)
            except OSError:
                pass
        _http("PUT", DB_KEY, data, "application/octet-stream")
        today = datetime.now(timezone.utc)
        if STATE["daily_day"] != today.strftime("%Y-%m-%d"):  # one extra copy per weekday (7 rolling copies) in case a bad change is ever backed up
            _http("PUT", "db/daily-%d.db" % today.weekday(), data, "application/octet-stream")
            STATE["daily_day"] = today.strftime("%Y-%m-%d")
        STATE["last_backup"] = today.strftime("%Y-%m-%dT%H:%M:%SZ")
        STATE["backups"] += 1
        STATE["last_error"] = ""
        return True


def _loop(interval):
    conn = sqlite3.connect(db.db_path(), check_same_thread=False)  # this connection never writes, so data_version moves only when the app changes data
    seen = None
    while not _stop.is_set():
        try:
            v = conn.execute("PRAGMA data_version").fetchone()[0]
            if v != seen:
                if snapshot_db():
                    seen = v
        except Exception as e:  # keep trying every round; never crash the site because of the backup
            STATE["last_error"] = str(e)[:200]
            print("Backup problem:", e)
        _stop.wait(interval)
    conn.close()


def start_background(interval=10):
    """Start the backup thread (after the restore). Does nothing when storage is off or the restore did not finish."""
    global _thread
    if not enabled() or not _safe or (_thread and _thread.is_alive()):
        return
    _stop.clear()
    _thread = threading.Thread(target=_loop, args=(interval,), daemon=True, name="fishmatch-backup")
    _thread.start()


def final_snapshot():
    """Last upload when the server is stopped (Render sends a stop signal before it sleeps or redeploys)."""
    _stop.set()
    if _thread:
        _thread.join(timeout=15)
    try:
        if snapshot_db():
            print("Final backup uploaded.")
    except Exception as e:
        print("Final backup failed:", e)


# ---------- pictures ----------
def put_image(name, raw, ctype):
    if enabled():
        _http("PUT", "img/" + name, raw, ctype)


def get_image(name):
    if not enabled():
        return None
    status_code, data = _http("GET", "img/" + name)
    return data if status_code == 200 else None


def delete_image(name):
    if enabled():
        try:
            _http("DELETE", "img/" + name, tries=2)
        except StorageError:
            pass
