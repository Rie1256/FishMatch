# BACKEND
"""Fake-account control: people report, admins ban. Ban = logged out everywhere, can never log in, listings removed."""
from application import auth
from database import db


def _admin(user):
    if not user.get("is_admin"):
        raise auth.Forbidden("Admins only.")


def _target(uid):
    try:
        u = db.fetch_one("SELECT * FROM users WHERE id=?", (int(uid),))
    except (TypeError, ValueError):
        u = None
    if not u:
        raise LookupError("User not found.")
    return u


def users(user):
    _admin(user)
    return db.fetch_all(
        "SELECT u.id,u.verified,u.name,u.email,u.phone,u.role,u.location,u.banned,u.ban_reason,u.created_at,"
        "(SELECT COUNT(*) FROM reports r WHERE r.user_id=u.id) AS reports,"
        "(SELECT COUNT(*) FROM orders o WHERE o.seller_id=u.id OR o.buyer_id=u.id) AS orders "
        "FROM users u WHERE u.is_admin=0 ORDER BY u.banned, reports DESC, u.id DESC")


def ban(user, d):
    _admin(user)
    t = _target(d.get("user_id"))
    if t["is_admin"] or t["id"] == user["id"]:
        raise auth.Forbidden("You cannot ban this account.")
    reason = str(d.get("reason") or "").strip()[:200] or "Fake or suspicious account"
    db.transaction([
        ("UPDATE users SET banned=1, ban_reason=? WHERE id=?", (reason, t["id"])),
        ("DELETE FROM sessions WHERE user_id=?", (t["id"],)),
        ("DELETE FROM device_tokens WHERE user_id=?", (t["id"],)),
        ("DELETE FROM passkeys WHERE user_id=?", (t["id"],)),
        ("UPDATE fish_listings SET status='removed' WHERE owner_id=? AND status='active'", (t["id"],)),
        ("UPDATE buyer_requirements SET status='removed' WHERE buyer_id=? AND status='active'", (t["id"],)),
        ("UPDATE orders SET status='cancelled' WHERE status='reserved' AND (buyer_id=? OR seller_id=?)", (t["id"], t["id"]))])
    return {"ok": True}


def unban(user, d):
    _admin(user)
    t = _target(d.get("user_id"))
    db.execute("UPDATE users SET banned=0, ban_reason='' WHERE id=?", (t["id"],))
    return {"ok": True}


def report(user, uid, d):
    t = _target(uid)
    if t["id"] == user["id"] or t["is_admin"]:
        raise ValueError("You cannot report this account.")
    reason = str(d.get("reason") or "").strip()[:200]
    if len(reason) < 3:
        raise ValueError("Please tell us briefly why you are reporting this account.")
    db.execute("INSERT OR REPLACE INTO reports(reporter_id,user_id,reason) VALUES(?,?,?)", (user["id"], t["id"], reason))
    return {"ok": True}


def activity(user):
    """What people did in the app, newest first. Private chat messages are deliberately left out."""
    _admin(user)
    return db.fetch_all(
        "SELECT a.kind, a.detail, a.created_at, u.id AS user_id, u.name FROM ("
        "SELECT 'New account' AS kind, id AS uid, role AS detail, created_at FROM users WHERE is_admin=0 "
        "UNION ALL SELECT 'Posted fish', owner_id, species || ', ' || quantity_kg || ' kg', created_at FROM fish_listings "
        "UNION ALL SELECT 'Commented', user_id, body, created_at FROM post_comments "
        "UNION ALL SELECT 'Ordered', buyer_id, species || ', ' || quantity_kg || ' kg (' || status || ')', created_at FROM orders "
        "UNION ALL SELECT 'Rated a seller', buyer_id, rating || ' stars ' || comment, created_at FROM reviews "
        "UNION ALL SELECT 'Reported an account', r.reporter_id, t.name || ': ' || r.reason, r.created_at FROM reports r JOIN users t ON t.id=r.user_id"
        ") a JOIN users u ON u.id=a.uid ORDER BY a.created_at DESC LIMIT 200")


def verify(user, d):
    _admin(user)
    t = _target(d.get("user_id"))
    if t["role"] != "fisherfolk" or t["is_admin"]:
        raise ValueError("Only sellers can be verified.")
    db.execute("UPDATE users SET verified=? WHERE id=?", (1 if d.get("on") else 0, t["id"]))
    return {"ok": True}


def stats(user):
    _admin(user)
    one = lambda sql: db.fetch_one(sql)["n"]
    return {"buyers": one("SELECT COUNT(*) AS n FROM users WHERE role='buyer' AND is_admin=0"),
            "sellers": one("SELECT COUNT(*) AS n FROM users WHERE role='fisherfolk' AND is_admin=0"),
            "listings": one("SELECT COUNT(*) AS n FROM fish_listings WHERE status='active'"),
            "orders": one("SELECT COUNT(*) AS n FROM orders WHERE status!='cancelled'"),
            "sales": one("SELECT COALESCE(SUM(total),0) AS n FROM orders WHERE status='completed'"),
            "top": db.fetch_all("SELECT species, ROUND(SUM(quantity_kg),2) AS kg FROM orders WHERE status!='cancelled' "
                                "GROUP BY LOWER(species) ORDER BY kg DESC LIMIT 5")}
