import numpy as np


def compute_decay_score(last_used_days: int, k: float = 0.1) -> float:
    """
    Compute the decay score for a single OAuth scope.

    Uses exponential decay: y = e^(-k * t)

    Args:
        last_used_days: Days elapsed since the scope was last used.
        k: Decay constant. Higher values cause faster decay. Default is 0.1.

    Returns:
        A float between 0 and 1.
        - Close to 1 → recently used (fresh)
        - Close to 0 → not used for a long time (stale)
    """
    return float(np.exp(-k * last_used_days))


def generate_decay_curve(max_days: int = 30, k: float = 0.1) -> list[dict]:
    """
    Generate a decay curve from day 0 to max_days.

    Useful for visualizing how a scope's relevance fades over time.

    Args:
        max_days: Number of days to simulate. Default is 30.
        k: Decay constant. Default is 0.1.

    Returns:
        A list of dicts: [{"day": int, "score": float}, ...]
        Scores are rounded to 4 decimal places for readability.
    """
    days = np.arange(0, max_days + 1)
    scores = np.exp(-k * days)

    return [
        {"day": int(day), "score": round(float(score), 4)}
        for day, score in zip(days, scores)
    ]


def calculate_decay_curves(db_session) -> dict:
    """
    Generate decay curve data required by the /api/analytics/decay Flask route.

    Args:
        db_session: SQLAlchemy session (unused until DB integration).

    Returns:
        Dict with decay_curves: list of {day, probability} over 30 days.
    """
    curve = generate_decay_curve(max_days=30, k=0.1)
    return {
        "decay_curves": [{"day": point["day"], "probability": point["score"]} for point in curve]
    }
