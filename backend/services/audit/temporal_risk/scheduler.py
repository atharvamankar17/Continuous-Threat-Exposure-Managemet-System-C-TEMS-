from datetime import datetime
from typing import Optional

DATE_FORMAT = "%Y-%m-%d"


def parse_date(date_string: str) -> Optional[datetime]:
    """
    Safely parse a date string into a datetime object.

    Args:
        date_string: A date string in YYYY-MM-DD format.

    Returns:
        A datetime object, or None if the string is invalid or None.
    """
    if not date_string:
        return None
    try:
        return datetime.strptime(date_string, DATE_FORMAT)
    except (ValueError, TypeError):
        return None


def check_jit_policy(last_used_date: datetime, current_date: datetime, max_idle_days: int) -> bool:
    """
    Check if a permission has exceeded its allowed idle period.

    Args:
        last_used_date: The last datetime the permission was actively used.
        current_date: The reference datetime (usually now).
        max_idle_days: Maximum number of days a permission can remain unused.

    Returns:
        True if the permission is expired (idle too long), False otherwise.
    """
    return (current_date - last_used_date).days > max_idle_days


def evaluate_permissions(permission_data: list, max_idle_days: int) -> list:
    """
    Evaluate a list of permissions against the JIT idle policy.

    Args:
        permission_data: List of dicts with keys 'scope' and 'last_used' (YYYY-MM-DD string).
        max_idle_days: Maximum allowed idle days before a permission is flagged.

    Returns:
        List of dicts with keys 'scope' and 'expired' (bool).
        Permissions with missing or invalid dates are flagged as expired by default.

    Example input:
        [{"scope": "drive.read", "last_used": "2026-05-01"}]

    Example output:
        [{"scope": "drive.read", "expired": True}]
    """
    if not permission_data:
        return []

    current_date = datetime.now()
    results = []

    for perm in permission_data:
        scope = perm.get("scope", "unknown")
        last_used_str = perm.get("last_used")

        last_used_date = parse_date(last_used_str)

        if last_used_date is None:
            reason = "missing last_used" if not last_used_str else "invalid date format"
            results.append({"scope": scope, "expired": True, "reason": reason})
            continue

        expired = check_jit_policy(last_used_date, current_date, max_idle_days)
        results.append({"scope": scope, "expired": expired})

    return results


def simulate_scheduler_run(permission_data: list, max_idle_days: int = 30) -> None:
    """
    Simulate a background scheduler run that evaluates permissions and prints flagged ones.

    Designed to be easily replaced by APScheduler or Celery in production.

    Args:
        permission_data: List of permission dicts (same format as evaluate_permissions).
        max_idle_days: Idle threshold in days. Default is 30.
    """
    print(f"[Scheduler] Running JIT policy check | max_idle_days={max_idle_days}")

    results = evaluate_permissions(permission_data, max_idle_days)
    flagged = [r for r in results if r["expired"]]

    if not flagged:
        print("[Scheduler] No expired permissions found.")
        return

    print(f"[Scheduler] {len(flagged)} permission(s) flagged for revocation:")
    for perm in flagged:
        reason = perm.get("reason", "idle threshold exceeded")
        print(f"  - {perm['scope']} → {reason}")


def manage_policies(request, db_session) -> dict:
    """
    Handle GET/POST for JIT policy rules required by /api/policies/jit Flask route.

    On POST: reads new rule from request JSON and echoes it back with existing rules.
    On GET: returns current mock rules and Gantt timeline.

    Args:
        request: Flask request object.
        db_session: SQLAlchemy session (unused until DB integration).

    Returns:
        Dict with rules and gantt_timeline.
    """
    from datetime import datetime, timedelta

    mock_rules = [
        {"scope": "drive.read",    "ttl": 30},
        {"scope": "gmail.send",    "ttl": 15},
        {"scope": "sheets.write",  "ttl": 45},
        {"scope": "calendar.read", "ttl": 7},
    ]

    if request.method == "POST":
        body = request.get_json(silent=True) or {}
        new_scope = body.get("scope")
        new_ttl = body.get("ttl")
        if new_scope and new_ttl is not None:
            mock_rules.append({"scope": new_scope, "ttl": int(new_ttl)})

    today = datetime.now().date()
    gantt_timeline = [
        {
            "token": f"token_{rule['scope'].replace('.', '_')}",
            "expires_on": str(today + timedelta(days=rule["ttl"])),
        }
        for rule in mock_rules
    ]

    return {"rules": mock_rules, "gantt_timeline": gantt_timeline}
