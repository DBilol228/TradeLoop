import hashlib
import secrets
import time
from collections import deque
from datetime import datetime, timedelta, timezone
from threading import Lock
from fastapi import HTTPException
from sqlalchemy import func, select
from app.core.config import settings
from app.core.security import hash_password
from app.models.user import User

_lock = Lock()
_limits = {}


def token_hash(token):
    return hashlib.sha256(token.encode("utf8")).hexdigest()


def limit_account_action(action, ip, email=None):
    now = time.monotonic()
    keys = [(f"{action}:ip:{ip}", 20, False)]
    if email:
        keys.append((f"{action}:email:{token_hash(email.casefold())}", 3, True))
    with _lock:
        for key in list(_limits):
            if not _limits[key] or _limits[key][-1] <= now - 900:
                del _limits[key]
        queues = []
        for key, maximum, cooldown in keys:
            queue = _limits.setdefault(key, deque())
            while queue and queue[0] <= now - 900:
                queue.popleft()
            if len(queue) >= maximum or (cooldown and queue and queue[-1] > now - 60):
                raise HTTPException(429, detail="account_rate_limit", headers={"Retry-After": "60"})
            queues.append(queue)
        for queue in queues:
            queue.append(now)


def issue_token(db, user_id, purpose):
    user = db.scalar(select(User).where(User.id == user_id).with_for_update().execution_options(populate_existing=True))
    if user is None or not user.is_active or (purpose == "verify" and user.is_email_verified):
        return None, None
    token = secrets.token_urlsafe(32)
    now = datetime.now(timezone.utc)
    if purpose == "verify":
        user.email_verification_token_hash = token_hash(token)
        user.email_verification_expires_at = now + timedelta(hours=settings.EMAIL_VERIFICATION_EXPIRE_HOURS)
    elif purpose == "reset":
        user.password_reset_token_hash = token_hash(token)
        user.password_reset_expires_at = now + timedelta(minutes=settings.PASSWORD_RESET_EXPIRE_MINUTES)
    else:
        raise ValueError("Unknown token purpose")
    recipient = user.email
    db.commit()
    return recipient, token


def reset_recipient(db, email):
    # Ambiguous legacy case-variant email addresses must not select an arbitrary account.
    ids = db.scalars(select(User.id).where(func.lower(User.email) == email.lower(), User.is_active.is_(True)).limit(2)).all()
    return ids[0] if len(ids) == 1 else None


def consume_token(db, token, purpose, new_password=None):
    if purpose == "verify":
        column = User.email_verification_token_hash
    elif purpose == "reset":
        column = User.password_reset_token_hash
    else:
        raise ValueError("Unknown token purpose")
    user = db.scalar(select(User).where(column == token_hash(token)).with_for_update().execution_options(populate_existing=True))
    expires = getattr(user, "email_verification_expires_at" if purpose == "verify" else "password_reset_expires_at", None)
    if user is None or not user.is_active or expires is None or expires <= datetime.now(timezone.utc):
        raise HTTPException(400, detail="invalid_or_expired_token")
    if purpose == "verify":
        user.is_email_verified = True
        user.email_verification_token_hash = None
        user.email_verification_expires_at = None
    else:
        user.password_hash = hash_password(new_password)
        user.token_version += 1
        user.password_reset_token_hash = None
        user.password_reset_expires_at = None
        user.email_verification_token_hash = None
        user.email_verification_expires_at = None
    db.commit()
