import hashlib
import secrets
from datetime import datetime, timedelta, timezone
from fastapi import HTTPException
from sqlalchemy import func, select
from app.core.config import settings
from app.core.security import hash_password
from app.models.user import User
from app.services.runtime_state import check_limits


def token_hash(token):
    return hashlib.sha256(token.encode("utf8")).hexdigest()


def limit_account_action(action, ip, email=None):
    rules = [(f"account:{action}:ip:{ip}", 20, 900, 0)]
    if email:
        rules.append((f"account:{action}:email:{email.casefold()}", 3, 900, 60))
    check_limits(rules, "account_rate_limit")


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
