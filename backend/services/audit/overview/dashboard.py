import random

DEFAULT_SCOPE_WEIGHT = 1


def calculate_res(api_usage: list, scope_weights: dict) -> float:
    """
    Calculate the Risk Exposure Score (RES) for a script.

    RES = sum of (API call frequency × sensitivity weight) for each scope.
    Scopes not found in scope_weights fall back to DEFAULT_SCOPE_WEIGHT.

    Args:
        api_usage: List of dicts with keys 'scope' (str) and 'count' (int).
        scope_weights: Dict mapping scope name to its sensitivity weight.

    Returns:
        RES as a float. Returns 0.0 for empty or invalid input.
    """
    if not api_usage:
        return 0.0

    return float(sum(
        entry.get("count", 0) * scope_weights.get(entry.get("scope", ""), DEFAULT_SCOPE_WEIGHT)
        for entry in api_usage
    ))


def calculate_jaccard_distance(requested_scopes: list, used_scopes: list) -> float:
    """
    Calculate the Jaccard Distance between requested and actually used scopes.

    Jaccard Distance = 1 - (|intersection| / |union|)

    - 0.0 → perfect match (no mismatch)
    - 1.0 → complete mismatch (all permissions unused or unrecognized)

    Args:
        requested_scopes: List of scopes declared by the script.
        used_scopes: List of scopes actually invoked at runtime.

    Returns:
        Jaccard Distance as a float between 0.0 and 1.0.
        Returns 0.0 if both sets are empty.
    """
    requested = set(requested_scopes or [])
    used = set(used_scopes or [])

    union = requested | used
    if not union:
        return 0.0

    intersection = requested & used
    return round(1 - len(intersection) / len(union), 4)


def generate_dashboard_data(scripts: list, scope_weights: dict) -> dict:
    """
    Generate aggregated security posture data for all scripts.

    For each script, computes:
    - RES (Risk Exposure Score)
    - Jaccard Distance (permission mismatch between requested vs used scopes)

    Args:
        scripts: List of script dicts. Each dict should contain:
            - 'name' (str): Script identifier.
            - 'requested_scopes' (list): Scopes declared by the script.
            - 'used_scopes' (list): Scopes actually used at runtime.
            - 'api_usage' (list): List of {'scope': str, 'count': int}.
        scope_weights: Dict mapping scope name to sensitivity weight.

    Returns:
        Dict with:
        - 'scripts': list of per-script results (name, res, jaccard_distance)
        - 'total_res': sum of all RES values across scripts
    """
    if not scripts:
        return {"scripts": [], "total_res": 0.0}

    results = []

    for script in scripts:
        name = script.get("name", "unknown")
        res = calculate_res(script.get("api_usage", []), scope_weights)
        jaccard = calculate_jaccard_distance(
            script.get("requested_scopes", []),
            script.get("used_scopes", [])
        )
        results.append({"name": name, "res": res, "jaccard_distance": jaccard})

    return {
        "scripts": results,
        "total_res": round(sum(r["res"] for r in results), 4)
    }


def calculate_res_and_matrix(db_session, scope_map: dict) -> dict:
    """
    Generate all data required by the /api/dashboard Flask route.

    Args:
        db_session: SQLAlchemy session (unused until DB integration).
        scope_map: Dict of OAuth scope metadata loaded from CSV.

    Returns:
        Dict with res_score, res_sparkline_30d, risk_distribution, quadrant_data.
    """
    mock_scripts = [
        {"name": "Invoice.gs",    "requested_scopes": ["drive.read", "gmail.send"], "used_scopes": ["drive.read"],              "api_usage": [{"scope": "drive.read", "count": 5}, {"scope": "gmail.send", "count": 2}]},
        {"name": "Payroll.gs",    "requested_scopes": ["sheets.write", "drive.read"], "used_scopes": ["sheets.write", "drive.read"], "api_usage": [{"scope": "sheets.write", "count": 8}]},
        {"name": "HRReport.gs",   "requested_scopes": ["gmail.send", "calendar.read"], "used_scopes": [],                       "api_usage": [{"scope": "gmail.send", "count": 1}]},
    ]

    weights = {k: v.get("weight", DEFAULT_SCOPE_WEIGHT) for k, v in scope_map.items()} if scope_map else {}
    dashboard = generate_dashboard_data(mock_scripts, weights)

    total_res = int(dashboard["total_res"])
    sparkline = [max(0, total_res + random.randint(-10, 10)) for _ in range(30)]

    red = sum(1 for s in dashboard["scripts"] if s["jaccard_distance"] > 0.6)
    yellow = sum(1 for s in dashboard["scripts"] if 0.3 < s["jaccard_distance"] <= 0.6)
    green = len(dashboard["scripts"]) - red - yellow

    quadrant_data = [
        {"file": s["name"], "sprawl": round(s["res"] / (total_res or 1), 4), "intent_mismatch": s["jaccard_distance"]}
        for s in dashboard["scripts"]
    ]

    return {
        "res_score": total_res,
        "res_sparkline_30d": sparkline,
        "risk_distribution": {"red": red, "yellow": yellow, "green": green},
        "quadrant_data": quadrant_data,
    }
