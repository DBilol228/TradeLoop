"""Thread-safe login/registration limits for a single server process."""
import hashlib
import math
import time
from collections import deque
from threading import Lock
from fastapi import HTTPException

_lock = Lock()
_requests = {}


def check_auth_limit(action, ip, username=""):
    now = time.monotonic()
    rules = [(f"{action}:ip:{ip}", 30 if action == "login" else 5, 60 if action == "login" else 900)]
    if action == "login":
        digest = hashlib.sha256(username.strip().casefold().encode()).hexdigest()
        rules.append((f"login:account:{ip}:{digest}", 10, 900))
    with _lock:
        for key in list(_requests):
            if not _requests[key] or _requests[key][-1] <= now - 900:
                del _requests[key]
        queues = []
        for key, maximum, window in rules:
            queue = _requests.setdefault(key, deque())
            while queue and queue[0] <= now - window:
                queue.popleft()
            if len(queue) >= maximum:
                retry = max(1, math.ceil(queue[0] + window - now))
                raise HTTPException(429, detail="auth_rate_limit", headers={"Retry-After": str(retry)})
            queues.append(queue)
        for queue in queues:
            queue.append(now)
