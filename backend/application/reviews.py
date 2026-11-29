# BACKEND
"""Seller ratings and reviews. Only the buyer of a completed order can review it, once."""
from application import auth, notifications
from database import db


def submit(user, oid, d):
    auth.require_role(user, "buyer")
    try:
        oid = int(oid)
        rating = int(d.get("rating"))
    except (TypeError, ValueError):
        raise ValueError("Choose a star rating from 1 to 5.")
    if not 1 <= rating <= 5:
        raise ValueError("Choose a star rating from 1 to 5.")
    comment = str(d.get("comment") or "").strip()
    if len(comment) > 500:
        raise ValueError("Your review is too long (max 500 characters).")
    o = db.fetch_one("SELECT * FROM orders WHERE id=?", (oid,))
    if not o or o["buyer_id"] != user["id"]:
        raise LookupError("Order not found.")
    if o["status"] != "completed":
        raise ValueError("You can review a seller after the seller marks your order as completed.")
    try:
        db.execute("INSERT INTO reviews(order_id,seller_id,buyer_id,rating,comment) VALUES(?,?,?,?,?)",
                   (oid, o["seller_id"], user["id"], rating, comment))
    except Exception as e:  # UNIQUE(order_id)
        if "UNIQUE" in str(e):
            raise ValueError("You already reviewed this order.")
        raise
    notifications.push(o["seller_id"], "review", user, "%s rated you %d★%s" % (user["name"], rating, (": " + comment[:60]) if comment else ""), "#/seller/%d" % o["seller_id"])
    return {"ok": True}


def summary(seller_id):
    r = db.fetch_one("SELECT COUNT(*) AS n, AVG(rating) AS avg FROM reviews WHERE seller_id=?", (seller_id,))
    return {"count": r["n"], "avg": round(r["avg"], 1) if r["n"] else 0}


def seller_profile(user, sid):
    s = db.fetch_one("SELECT id,name,location,bio,avatar,created_at,role,banned,verified FROM users WHERE id=?", (int(sid),))
    if not s or s["banned"]:
        raise LookupError("Profile not found.")
    s.pop("banned")  # buyers and sellers both have a public profile; no email or phone is included
    s.update(summary(s["id"]))
    s["reviews"] = db.fetch_all(
        "SELECT r.rating, r.comment, r.created_at, r.buyer_id, u.name AS buyer_name, u.avatar AS buyer_avatar FROM reviews r JOIN users u ON u.id=r.buyer_id "
        "WHERE r.seller_id=? ORDER BY r.id DESC LIMIT 100", (s["id"],))
    s["stars"] = {str(i): db.fetch_one("SELECT COUNT(*) AS n FROM reviews WHERE seller_id=? AND rating=?", (s["id"], i))["n"] for i in (5, 4, 3, 2, 1)}
    s["listings"] = db.fetch_all("SELECT id,species,price_per_kg,quantity_kg,photo,caught_at,catch_date FROM fish_listings WHERE owner_id=? AND status='active' ORDER BY id DESC LIMIT 12", (s["id"],))
    row = db.fetch_one("SELECT id FROM orders WHERE (buyer_id=? AND seller_id=?) OR (seller_id=? AND buyer_id=?) ORDER BY id DESC",
                       (user["id"], s["id"], user["id"], s["id"]))  # chat needs an order between the two
    chat = row["id"] if row else None
    s["chat_order_id"] = chat
    return s
