from fastapi import APIRouter, BackgroundTasks, Depends, Request
from sqlalchemy.orm import Session
from app.core.config import settings
from app.core.security import get_current_user
from app.database.database import get_db
from app.models.user import User
from app.schemas.account import AccountAction, AccountToken, EmailLanguage, PasswordReset, PasswordResetEmail
from app.services.account_email import check_delivery, deliver_account_email
from app.services.account_tokens import consume_token, issue_token, limit_account_action, reset_recipient

router = APIRouter(prefix="/auth", tags=["Account recovery"])


def client_ip(request):
    return request.client.host if request.client else "unknown"


@router.post("/forgot-password", response_model=AccountAction)
def forgot_password(data: PasswordResetEmail, request: Request, background: BackgroundTasks, db: Session = Depends(get_db)):
    check_delivery()
    limit_account_action("reset_email", client_ip(request), str(data.email))
    user_id = reset_recipient(db, str(data.email))
    recipient, raw_token = issue_token(db, user_id, "reset") if user_id is not None else (None, None)
    background.add_task(deliver_account_email, recipient, "reset", raw_token, data.language)
    return AccountAction(message="reset_email_requested", delivery=settings.EMAIL_DELIVERY)


@router.post("/reset-password", response_model=AccountAction)
def reset_password(data: PasswordReset, request: Request, db: Session = Depends(get_db)):
    limit_account_action("reset_token", client_ip(request))
    consume_token(db, data.token, "reset", data.new_password)
    return AccountAction(message="password_reset_complete")


@router.post("/request-email-verification", response_model=AccountAction)
def request_verification(data: EmailLanguage, request: Request, background: BackgroundTasks, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    check_delivery()
    limit_account_action("verify_email", client_ip(request), user.email)
    recipient, raw_token = issue_token(db, user.id, "verify")
    background.add_task(deliver_account_email, recipient, "verify", raw_token, data.language)
    return AccountAction(message="verification_email_requested", delivery=settings.EMAIL_DELIVERY)


@router.post("/verify-email", response_model=AccountAction)
def verify_email(data: AccountToken, request: Request, db: Session = Depends(get_db)):
    limit_account_action("verify_token", client_ip(request))
    consume_token(db, data.token, "verify")
    return AccountAction(message="email_verified")
