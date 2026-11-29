# BACKEND
from application.extras import FRESH_SQL
from database import db

_FIELDS = ("species", "quantity_kg", "price_per_kg", "location", "freshness", "catch_date", "notes",
           "photo", "source", "delivery", "min_order_kg", "prep_options", "bulk_tiers", "caught_at", "photos")


def _defaults(d):
    out = {"prep_options": '["whole"]', "bulk_tiers": "[]", "caught_at": db.now_iso(), "photos": "[]"}
    out.update(d)
    return out


def create(owner_id, d):
    d = _defaults(d)
    cols = ",".join(_FIELDS)
    return db.execute("INSERT INTO fish_listings(owner_id,%s,updated_at) VALUES(?,%s,?)" % (cols, ",".join("?" * len(_FIELDS))),
                      (owner_id,) + tuple(d[k] for k in _FIELDS) + (db.now_iso(),))


def update(lid, d):
    d = _defaults(d)
    sets = ",".join("%s=?" % k for k in _FIELDS)
    db.execute("UPDATE fish_listings SET %s, updated_at=? WHERE id=?" % sets, tuple(d[k] for k in _FIELDS) + (db.now_iso(), lid))


def get(lid):
    return db.fetch_one("SELECT * FROM fish_listings WHERE id=?", (lid,))


def get_with_owner(lid):
    return db.fetch_one(
        "SELECT l.*, u.name AS owner_name, u.phone AS owner_phone, u.email AS owner_email, "
        "u.location AS owner_location, u.avatar AS owner_avatar, u.bio AS owner_bio, "
        "(SELECT ROUND(AVG(rating),1) FROM reviews WHERE seller_id=l.owner_id) AS owner_rating, (SELECT COUNT(*) FROM reviews WHERE seller_id=l.owner_id) AS owner_reviews FROM fish_listings l JOIN users u ON u.id=l.owner_id WHERE l.id=?", (lid,))


def list_by_owner(owner_id):
    return db.fetch_all("SELECT * FROM fish_listings WHERE owner_id=? ORDER BY id DESC", (owner_id,))


def list_active():
    return db.fetch_all("SELECT * FROM fish_listings WHERE status='active' AND " + FRESH_SQL.format(""))


def list_market(limit=200):
    return db.fetch_all(
        "SELECT l.*, u.name AS fisher_name, u.avatar AS fisher_avatar, "
        "(SELECT ROUND(AVG(rating),1) FROM reviews WHERE seller_id=l.owner_id) AS fisher_rating, (SELECT COUNT(*) FROM reviews WHERE seller_id=l.owner_id) AS fisher_reviews FROM fish_listings l JOIN users u ON u.id=l.owner_id "
        "WHERE l.status='active' AND " + FRESH_SQL.format("l.") + " ORDER BY l.id DESC LIMIT ?", (limit,))


def set_status(lid, status):
    db.execute("UPDATE fish_listings SET status=?, updated_at=? WHERE id=?", (status, db.now_iso(), lid))


def delete(lid):
    db.execute("DELETE FROM fish_listings WHERE id=?", (lid,))


def set_post(lid, post_id):
    db.execute("UPDATE fish_listings SET post_id=? WHERE id=?", (post_id, lid))
