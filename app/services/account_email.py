"""Private development outbox or SMTP; never expose action links in API responses."""
import logging
import smtplib
import ssl
from email.message import EmailMessage
from pathlib import Path
from uuid import uuid4
from fastapi import HTTPException
from app.core.config import settings

logger = logging.getLogger(__name__)
OUTBOX_DIR = Path(__file__).resolve().parents[2] / ".local" / "mail"


def check_delivery():
    if settings.EMAIL_DELIVERY == "smtp":
        if not settings.SMTP_HOST or not settings.SMTP_FROM:
            raise HTTPException(503, detail="email_not_configured")
        if settings.APP_BASE_URL.scheme != "https" and settings.APP_BASE_URL.host not in ("localhost", "127.0.0.1", "::1"):
            raise HTTPException(503, detail="email_not_configured")


def send_account_email(recipient, purpose, raw_token, language):
    if recipient is None:
        return
    route = "verify-email" if purpose == "verify" else "reset-password"
    link = str(settings.APP_BASE_URL).rstrip("/") + f"/#/{route}?token={raw_token}"
    texts = {
        "en": ("Confirm your email", "Reset your password", "Open the link below to continue. It works once and expires. If you did not request this email, you can ignore it."),
        "ru": ("Подтвердите почту", "Восстановление пароля", "Откройте ссылку ниже. Она одноразовая и действует ограниченное время. Если вы не запрашивали письмо, просто проигнорируйте его."),
        "tg": ("Почтаи худро тасдиқ кунед", "Барқарор кардани рамз", "Истиноди зерро кушоед. Он як бор ва дар муддати маҳдуд кор мекунад. Агар шумо ин паёмро дархост накарда бошед, онро нодида гиред."),
    }
    verify_subject, reset_subject, introduction = texts[language]
    message = EmailMessage()
    message["Subject"] = "TradeLoop — " + (verify_subject if purpose == "verify" else reset_subject)
    message["From"] = settings.SMTP_FROM
    message["To"] = recipient
    message.set_content(introduction + "\n\n" + link + "\n", cte="8bit")
    if settings.EMAIL_DELIVERY == "local":
        OUTBOX_DIR.mkdir(parents=True, exist_ok=True)
        with (OUTBOX_DIR / (uuid4().hex + ".eml")).open("xb") as file:
            file.write(message.as_bytes())
        return
    context = ssl.create_default_context()
    factory = smtplib.SMTP_SSL if settings.SMTP_SECURITY == "ssl" else smtplib.SMTP
    kwargs = {"host": settings.SMTP_HOST, "port": settings.SMTP_PORT, "timeout": 12}
    if settings.SMTP_SECURITY == "ssl":
        kwargs["context"] = context
    with factory(**kwargs) as server:
        if settings.SMTP_SECURITY == "starttls":
            server.ehlo()
            server.starttls(context=context)
            server.ehlo()
        if settings.SMTP_USER:
            server.login(settings.SMTP_USER, settings.SMTP_PASSWORD.get_secret_value() if settings.SMTP_PASSWORD else "")
        server.send_message(message)


def deliver_account_email(recipient, purpose, raw_token, language):
    # Runs after the HTTP response. Provider timings don't reveal account existence.
    try:
        send_account_email(recipient, purpose, raw_token, language)
    except Exception:
        # Do not log recipients, tokens, URLs, passwords, or provider response bodies.
        logger.warning("Account email delivery failed; check mail configuration and retry.")
