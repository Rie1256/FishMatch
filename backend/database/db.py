# BACKEND
"""Database layer: SQLite connection and schema (users, fish_listings, buyer_requirements, match_results)."""
import os
import sqlite3
from datetime import datetime, timezone
from contextlib import closing

SCHEMA = """
CREATE TABLE IF NOT EXISTS users(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL, email TEXT NOT NULL, password_hash TEXT NOT NULL,
  role TEXT NOT NULL CHECK(role IN ('fisherfolk','buyer')),
  phone TEXT NOT NULL, location TEXT NOT NULL,
  avatar TEXT DEFAULT '', bio TEXT DEFAULT '', has_password INTEGER NOT NULL DEFAULT 1,
  created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS fish_listings(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  owner_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  species TEXT NOT NULL, quantity_kg REAL NOT NULL, price_per_kg REAL NOT NULL,
  location TEXT NOT NULL, freshness TEXT NOT NULL, catch_date TEXT NOT NULL, notes TEXT DEFAULT '',
  photo TEXT DEFAULT '', source TEXT NOT NULL DEFAULT 'wild', delivery TEXT NOT NULL DEFAULT 'pickup',
  min_order_kg REAL NOT NULL DEFAULT 0,
  status TEXT NOT NULL DEFAULT 'active', created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS orders(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  listing_id INTEGER REFERENCES fish_listings(id) ON DELETE SET NULL,
  seller_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  buyer_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  species TEXT NOT NULL, quantity_kg REAL NOT NULL, price_per_kg REAL NOT NULL, total REAL NOT NULL,
  status TEXT NOT NULL DEFAULT 'reserved' CHECK(status IN ('reserved','completed','cancelled')),
  created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS reports(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  reporter_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  reason TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP, UNIQUE(reporter_id, user_id));
CREATE TABLE IF NOT EXISTS sessions(
  token_hash TEXT PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  expires_at REAL NOT NULL);
CREATE TABLE IF NOT EXISTS device_tokens(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  token_hash TEXT NOT NULL UNIQUE, expires_at REAL NOT NULL,
  created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS password_resets(
  email TEXT PRIMARY KEY, code_hash TEXT NOT NULL, expires_at REAL NOT NULL,
  attempts INTEGER NOT NULL DEFAULT 0, last_sent REAL NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS passkeys(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  credential_id TEXT NOT NULL UNIQUE, public_key TEXT NOT NULL, sign_count INTEGER NOT NULL DEFAULT 0,
  label TEXT NOT NULL DEFAULT '', created_at TEXT DEFAULT CURRENT_TIMESTAMP, last_used TEXT);
CREATE TABLE IF NOT EXISTS buyer_requirements(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  buyer_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  species TEXT NOT NULL, quantity_kg REAL NOT NULL, max_price_per_kg REAL NOT NULL,
  location TEXT NOT NULL, min_freshness TEXT NOT NULL DEFAULT 'fair',
  status TEXT NOT NULL DEFAULT 'active', created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS dismissed_matches(
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  requirement_id INTEGER NOT NULL, listing_id INTEGER NOT NULL,
  PRIMARY KEY(user_id, requirement_id, listing_id));
CREATE TABLE IF NOT EXISTS match_results(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  requirement_id INTEGER NOT NULL REFERENCES buyer_requirements(id) ON DELETE CASCADE,
  listing_id INTEGER NOT NULL REFERENCES fish_listings(id) ON DELETE CASCADE,
  buyer_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  score REAL NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP,
  UNIQUE(requirement_id, listing_id));
CREATE TABLE IF NOT EXISTS reviews(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  order_id INTEGER NOT NULL UNIQUE REFERENCES orders(id) ON DELETE CASCADE,
  seller_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  buyer_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  rating INTEGER NOT NULL CHECK(rating BETWEEN 1 AND 5), comment TEXT NOT NULL DEFAULT '',
  created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS messages(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  order_id INTEGER NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
  sender_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  body TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE INDEX IF NOT EXISTS idx_messages_order ON messages(order_id, id);
CREATE TABLE IF NOT EXISTS order_history(
  order_id INTEGER NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  state TEXT NOT NULL CHECK(state IN ('archived','restored','hidden')),
  archived_at TEXT DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY(order_id, user_id));
CREATE TABLE IF NOT EXISTS posts(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  owner_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  caption TEXT NOT NULL DEFAULT '', created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE INDEX IF NOT EXISTS idx_posts_owner ON posts(owner_id, id);
CREATE TABLE IF NOT EXISTS post_comments(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  post_id INTEGER NOT NULL REFERENCES posts(id) ON DELETE CASCADE,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  parent_id INTEGER, body TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE INDEX IF NOT EXISTS idx_comments_post ON post_comments(post_id, id);
CREATE TABLE IF NOT EXISTS likes(
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  target_type TEXT NOT NULL CHECK(target_type IN ('post','comment')),
  target_id INTEGER NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY(user_id, target_type, target_id));
CREATE TABLE IF NOT EXISTS notifications(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  kind TEXT NOT NULL, actor_id INTEGER, text TEXT NOT NULL, link TEXT NOT NULL DEFAULT '',
  is_read INTEGER NOT NULL DEFAULT 0, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE INDEX IF NOT EXISTS idx_notif_user ON notifications(user_id, is_read, id);
CREATE TABLE IF NOT EXISTS follows(
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  seller_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  PRIMARY KEY(user_id, seller_id));
CREATE TABLE IF NOT EXISTS blocks(
  blocker_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  blocked_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  PRIMARY KEY(blocker_id, blocked_id));
CREATE TABLE IF NOT EXISTS saved(
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  post_id INTEGER NOT NULL REFERENCES posts(id) ON DELETE CASCADE,
  PRIMARY KEY(user_id, post_id));
CREATE TABLE IF NOT EXISTS dms(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  sender_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  receiver_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  body TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP, read_at TEXT);
CREATE TABLE IF NOT EXISTS chat_cleared(
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  other_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  msg_id INTEGER NOT NULL DEFAULT 0, dm_id INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY(user_id, other_id));
CREATE TABLE IF NOT EXISTS uploads(
  name TEXT PRIMARY KEY,
  owner_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  created_at TEXT DEFAULT CURRENT_TIMESTAMP);
"""


def db_path():
    return os.environ.get("FISHMATCH_DB") or os.path.join(
        os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "fishmatch.db")


def connect():
    conn = sqlite3.connect(db_path())
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


NEW_LISTING_COLUMNS = [("photo", "TEXT DEFAULT ''"), ("source", "TEXT NOT NULL DEFAULT 'wild'"),
                       ("delivery", "TEXT NOT NULL DEFAULT 'pickup'"), ("min_order_kg", "REAL NOT NULL DEFAULT 0"),
                       ("prep_options", "TEXT NOT NULL DEFAULT '[\"whole\"]'"), ("bulk_tiers", "TEXT NOT NULL DEFAULT '[]'"),
                       ("caught_at", "TEXT NOT NULL DEFAULT ''"), ("updated_at", "TEXT NOT NULL DEFAULT ''"),
                       ("photos", "TEXT NOT NULL DEFAULT '[]'"), ("post_id", "INTEGER")]

NEW_ORDER_COLUMNS = [("prep", "TEXT NOT NULL DEFAULT 'whole'"), ("regular_total", "REAL NOT NULL DEFAULT 0"),
                     ("discount", "REAL NOT NULL DEFAULT 0"), ("accepted", "INTEGER NOT NULL DEFAULT 0"),
                     ("pickup_at", "TEXT NOT NULL DEFAULT ''"), ("pickup_place", "TEXT NOT NULL DEFAULT ''"),
                     ("proof", "TEXT NOT NULL DEFAULT ''"), ("paid", "INTEGER NOT NULL DEFAULT 0"),
                     ("delivery", "TEXT NOT NULL DEFAULT ''"),
                     ("method", "TEXT NOT NULL DEFAULT ''"), ("address", "TEXT NOT NULL DEFAULT ''"), ("landmark", "TEXT NOT NULL DEFAULT ''")]


NEW_USER_COLUMNS = [("avatar", "TEXT DEFAULT ''"), ("bio", "TEXT DEFAULT ''"), ("has_password", "INTEGER NOT NULL DEFAULT 1"),
                    ("banned", "INTEGER NOT NULL DEFAULT 0"), ("ban_reason", "TEXT DEFAULT ''"), ("is_admin", "INTEGER NOT NULL DEFAULT 0"),
                    ("history_days", "INTEGER NOT NULL DEFAULT 30"), ("verified", "INTEGER NOT NULL DEFAULT 0"), ("show_online", "INTEGER NOT NULL DEFAULT 1")]


def init_db():
    with closing(connect()) as c:
        c.executescript(SCHEMA)
        have_u = set(r[1] for r in c.execute("PRAGMA table_info(users)"))
        for name, decl in NEW_USER_COLUMNS:  # upgrade databases made before profiles existed
            if name not in have_u:
                c.execute("ALTER TABLE users ADD COLUMN %s %s" % (name, decl))
        try:  # one email = one account, whatever the capital letters
            c.execute("UPDATE users SET email=lower(trim(email))")
        except sqlite3.IntegrityError:
            pass
        have = set(r[1] for r in c.execute("PRAGMA table_info(fish_listings)"))
        for name, decl in NEW_LISTING_COLUMNS:  # upgrade databases made by an earlier version
            if name not in have:
                c.execute("ALTER TABLE fish_listings ADD COLUMN %s %s" % (name, decl))
        have_o = set(r[1] for r in c.execute("PRAGMA table_info(orders)"))
        for name, decl in NEW_ORDER_COLUMNS:
            if name not in have_o:
                c.execute("ALTER TABLE orders ADD COLUMN %s %s" % (name, decl))
        # old listings: use their created time as the "last updated" and their catch date as the catch time
        c.execute("UPDATE fish_listings SET updated_at=strftime('%Y-%m-%dT%H:%M:%SZ', created_at) WHERE updated_at=''")
        # messages: unread tracking (old messages count as already read)
        have_m = set(r[1] for r in c.execute("PRAGMA table_info(messages)"))
        if "read_at" not in have_m:
            c.execute("ALTER TABLE messages ADD COLUMN read_at TEXT")
            c.execute("UPDATE messages SET read_at=created_at")
        # every old listing becomes its own post, so the feed shows everything that was ever posted
        for r in c.execute("SELECT id, owner_id, created_at FROM fish_listings WHERE post_id IS NULL").fetchall():
            pid = c.execute("INSERT INTO posts(owner_id, caption, created_at) VALUES(?,?,?)", (r[1], "", r[2])).lastrowid
            c.execute("UPDATE fish_listings SET post_id=? WHERE id=?", (pid, r[0]))
        c.execute("CREATE INDEX IF NOT EXISTS idx_listings_post ON fish_listings(post_id)")
        c.commit()


def now_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def fetch_all(sql, params=()):
    with closing(connect()) as c:
        return [dict(r) for r in c.execute(sql, params).fetchall()]


def fetch_one(sql, params=()):
    rows = fetch_all(sql, params)
    return rows[0] if rows else None


def execute(sql, params=()):
    with closing(connect()) as c:
        cur = c.execute(sql, params)
        c.commit()
        return cur.lastrowid


def transaction(ops):
    """Run [(sql, params), ...] atomically."""
    with closing(connect()) as c:
        for sql, params in ops:
            c.execute(sql, params)
        c.commit()
