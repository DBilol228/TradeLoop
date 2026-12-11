"""Login/registration limits shared by local workers and retained on restart."""
from app.services.runtime_state import check_limits


def check_auth_limit(action, ip, username=""):
    rules = [(f"{action}:ip:{ip}", 30 if action == "login" else 5, 60 if action == "login" else 900, 0)]
    if action == "login":
        rules.append((f"login:account:{ip}:{username.strip().casefold()}", 10, 900, 0))
    check_limits(rules, "auth_rate_limit")
