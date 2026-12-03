"""Provider-call accounting. Stores metadata only, never prompts, images or keys."""
from contextlib import contextmanager
from contextvars import ContextVar
from decimal import Decimal
import time
from app.core.config import settings
from app.models.ai_usage import AIUsage

_context = ContextVar("ai_usage_context", default=None)


@contextmanager
def usage_context(db, user_id, operation):
    token = _context.set((db, user_id, operation))
    try:
        yield
    finally:
        _context.reset(token)


def recorded_post(client, url, payload):
    start = time.monotonic()
    response = None
    try:
        response = client.post(url, json=payload)
        return response
    finally:
        context = _context.get()
        if context:
            db, user_id, operation = context
            usage = {}
            if response is not None:
                try:
                    body = response.json()
                    usage = body.get("usage", {}) if isinstance(body, dict) else {}
                except (ValueError, TypeError):
                    pass
            if not isinstance(usage, dict):
                usage = {}
            def count(name):
                value = usage.get(name)
                return value if type(value) is int and 0 <= value < 10**9 else None
            incoming, outgoing = count("prompt_tokens"), count("completion_tokens")
            prices = settings.AI_MODEL_PRICES.get(payload["model"], {})
            cost = None
            if incoming is not None and outgoing is not None and all(k in prices for k in ("input", "output")):
                rates = [Decimal(str(prices[k])) for k in ("input", "output")]
                if all(r.is_finite() and 0 <= r <= 100000 for r in rates):
                    cost = (incoming * rates[0] + outgoing * rates[1]) / Decimal(1000000)
            db.add(AIUsage(user_id=user_id, operation=operation, model=payload["model"],
                status="success" if response is not None and response.is_success else "error",
                prompt_tokens=incoming, completion_tokens=outgoing,
                duration_ms=int((time.monotonic() - start) * 1000), estimated_cost_usd=cost))
            # This session contains only read queries and usage rows in AI endpoints.
            # Persist each round even when a subsequent provider round fails.
            db.commit()
