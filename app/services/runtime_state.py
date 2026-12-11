"""Durable state shared by workers on one host. No plaintext account/IP keys."""
from contextlib import contextmanager
import hashlib
import json
import logging
import math
from pathlib import Path
import secrets
import sqlite3
import time
from fastapi import HTTPException

STATE_PATH = Path(__file__).resolve().parents[2] / ".local" / "runtime.sqlite3"
logger = logging.getLogger(__name__)


def digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


@contextmanager
def connection():
    db = None
    try:
        STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
        db = sqlite3.connect(str(STATE_PATH), timeout=5, isolation_level=None)
        db.execute("PRAGMA busy_timeout=5000")
        db.execute("CREATE TABLE IF NOT EXISTS rate_events (bucket TEXT NOT NULL, moment REAL NOT NULL)")
        db.execute("CREATE INDEX IF NOT EXISTS rate_events_lookup ON rate_events(bucket, moment)")
        db.execute("CREATE TABLE IF NOT EXISTS rate_leases (bucket TEXT PRIMARY KEY, token TEXT NOT NULL, expires REAL NOT NULL)")
        db.execute("CREATE TABLE IF NOT EXISTS search_cache (cache_key TEXT PRIMARY KEY, terms TEXT NOT NULL, expires REAL NOT NULL)")
        yield db
    except (sqlite3.Error, OSError):
        logger.warning("Shared runtime state is unavailable")
        raise HTTPException(503, detail="runtime_state_unavailable") from None
    finally:
        if db is not None:
            if db.in_transaction:
                db.rollback()
            db.close()


def check_limits(rules, detail, lease_key=None):
    """Atomically check/increment all rules; optional 120-second AI lease."""
    with connection() as db:
        db.execute("BEGIN IMMEDIATE")
        now = time.time()
        db.execute("DELETE FROM rate_events WHERE moment <= ?", (now - 900,))
        db.execute("DELETE FROM rate_leases WHERE expires <= ?", (now,))
        lease_bucket = digest(lease_key) if lease_key else None
        if lease_bucket:
            row = db.execute("SELECT expires FROM rate_leases WHERE bucket = ?", (lease_bucket,)).fetchone()
            if row:
                raise HTTPException(429, detail=detail, headers={"Retry-After": str(max(1, math.ceil(row[0] - now)))})
        buckets = []
        for key, maximum, window, cooldown in rules:
            bucket = digest(key)
            count, first, last = db.execute(
                "SELECT COUNT(*), MIN(moment), MAX(moment) FROM rate_events WHERE bucket = ? AND moment > ?",
                (bucket, now - window)).fetchone()
            retry = 0
            if count >= maximum:
                retry = first + window - now
            if cooldown and last is not None:
                retry = max(retry, last + cooldown - now)
            if retry > 0:
                raise HTTPException(429, detail=detail, headers={"Retry-After": str(max(1, math.ceil(retry)))})
            buckets.append(bucket)
        db.executemany("INSERT INTO rate_events (bucket, moment) VALUES (?, ?)", [(bucket, now) for bucket in buckets])
        token = secrets.token_hex(16) if lease_bucket else None
        if lease_bucket:
            db.execute("INSERT INTO rate_leases (bucket, token, expires) VALUES (?, ?, ?)", (lease_bucket, token, now + 120))
        db.commit()
        return token


def release_lease(key, token):
    try:
        with connection() as db:
            db.execute("DELETE FROM rate_leases WHERE bucket = ? AND token = ?", (digest(key), token))
    except HTTPException:
        logger.warning("AI concurrency lease could not be released; it will expire")


def cache_key(user_id, model, query):
    return digest(json.dumps(["search-v1", user_id, model, " ".join(query.casefold().split())], ensure_ascii=False))


def cached_terms(key):
    try:
        with connection() as db:
            row = db.execute("SELECT terms FROM search_cache WHERE cache_key = ? AND expires > ?", (key, time.time())).fetchone()
        if row:
            terms = json.loads(row[0])
            if isinstance(terms, list) and 1 <= len(terms) <= 9 and all(isinstance(t, str) and 1 <= len(t) <= 150 for t in terms):
                return terms
    except (HTTPException, ValueError):
        logger.warning("AI search cache could not be read")
    return None


def save_terms(key, terms):
    try:
        with connection() as db:
            db.execute("BEGIN IMMEDIATE")
            now = time.time()
            db.execute("DELETE FROM search_cache WHERE expires <= ?", (now,))
            db.execute("INSERT INTO search_cache (cache_key, terms, expires) VALUES (?, ?, ?) "
                       "ON CONFLICT(cache_key) DO UPDATE SET terms=excluded.terms, expires=excluded.expires",
                       (key, json.dumps(terms, ensure_ascii=False), now + 600))
            db.execute("DELETE FROM search_cache WHERE cache_key IN (SELECT cache_key FROM search_cache ORDER BY expires DESC LIMIT -1 OFFSET 5000)")
            db.commit()
    except HTTPException:
        logger.warning("AI search cache could not be saved")
