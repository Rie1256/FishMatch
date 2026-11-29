# BACKEND
"""Image storage. Photos are saved as real files (not inside the database); the database keeps only the /uploads/<name> link.
When permanent storage is on (see storage.py) every photo is also copied to the bucket, and a photo missing from the disk
(after a restart on a host with a temporary disk) is fetched back from the bucket."""
import base64
import os
import re
import uuid

from application import storage
from database import db

MAX_BYTES = 600000
MAX_PER_USER = 20000
_TYPES = {b"\xff\xd8\xff": "jpg", b"\x89PNG": "png"}
_MISSING = set()  # names the bucket does not have, so repeated requests do not keep asking it
_NAME = re.compile(r"^[a-f0-9]{32}\.(jpg|png|webp)$")
CTYPE = {"jpg": "image/jpeg", "png": "image/png", "webp": "image/webp"}


def folder():
    d = os.environ.get("FISHMATCH_UPLOADS") or os.path.join(os.path.dirname(db.db_path()), "uploads")
    os.makedirs(d, exist_ok=True)
    return d


def _ext(raw):
    for magic, ext in _TYPES.items():
        if raw.startswith(magic):
            return ext
    if raw[:4] == b"RIFF" and raw[8:12] == b"WEBP":
        return "webp"
    return None


def save(user, data_url):
    m = re.match(r"^data:image/(?:jpeg|png|webp);base64,([A-Za-z0-9+/=]+)$", str(data_url or ""))
    if not m:
        raise ValueError("Photo must be a JPG, PNG or WebP image.")
    try:
        raw = base64.b64decode(m.group(1), validate=True)
    except ValueError:
        raise ValueError("That photo could not be read.")
    if len(raw) > MAX_BYTES:
        raise ValueError("That photo is too large (max %d KB). Try again." % (MAX_BYTES // 1000))
    ext = _ext(raw)
    if not ext:
        raise ValueError("That file is not a real JPG, PNG or WebP image.")
    if db.fetch_one("SELECT COUNT(*) AS n FROM uploads WHERE owner_id=?", (user["id"],))["n"] >= MAX_PER_USER:
        raise ValueError("You have uploaded too many photos. Remove some listings first.")
    name = uuid.uuid4().hex + "." + ext
    try:
        storage.put_image(name, raw, CTYPE[ext])  # to the permanent bucket first: a photo that cannot be kept is refused, not lost later
    except storage.StorageError:
        raise ValueError("The photo could not be saved right now. Please try again in a moment.")
    with open(os.path.join(folder(), name), "wb") as f:
        f.write(raw)
    db.execute("INSERT INTO uploads(name,owner_id) VALUES(?,?)", (name, user["id"]))
    return "/uploads/" + name


def owned(uid, url):
    m = re.match(r"^/uploads/([a-f0-9]{32}\.(?:jpg|png|webp))$", str(url or ""))
    return bool(m and db.fetch_one("SELECT 1 AS x FROM uploads WHERE name=? AND owner_id=?", (m.group(1), uid)))


def read(name):
    """(bytes, content-type) for a stored file, or None."""
    if not _NAME.match(name):
        return None
    ctype = CTYPE[name.rsplit(".", 1)[1]]
    path = os.path.join(folder(), name)
    try:
        with open(path, "rb") as f:
            return f.read(), ctype
    except OSError:
        pass
    if name in _MISSING:
        return None
    try:
        raw = storage.get_image(name)  # not on this disk: ask the permanent bucket (and keep a copy here)
    except storage.StorageError:
        return None
    if raw is None:
        if len(_MISSING) < 2000:
            _MISSING.add(name)
        return None
    with open(path, "wb") as f:
        f.write(raw)
    return raw, ctype


def purge_user(uid):
    for r in db.fetch_all("SELECT name FROM uploads WHERE owner_id=?", (uid,)):
        try:
            os.remove(os.path.join(folder(), r["name"]))
        except OSError:
            pass
        storage.delete_image(r["name"])
