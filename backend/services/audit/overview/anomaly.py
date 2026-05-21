import pandas as pd
from sklearn.ensemble import IsolationForest


class AnomalyDetector:
    """
    Detects anomalous script execution behavior using IsolationForest.

    Anomalies are rare patterns that deviate significantly from normal behavior.
    IsolationForest assigns:
        -1 → anomaly (suspicious)
         1 → normal
    """

    def __init__(self):
        """Initialize the IsolationForest model with fixed hyperparameters."""
        self._model = IsolationForest(
            n_estimators=100,
            contamination=0.1,
            random_state=42
        )
        self._trained = False

    def prepare_data(self, logs: list) -> pd.DataFrame:
        """
        Convert raw execution logs into a cleaned DataFrame.

        Args:
            logs: List of dicts, each representing one execution log entry.
                  Expected keys: 'execution_time', 'api_calls', 'user_activity'.

        Returns:
            A pandas DataFrame with missing values filled with 0.

        Raises:
            ValueError: If logs is empty.
        """
        if not logs:
            raise ValueError("logs must be a non-empty list.")
        return pd.DataFrame(logs).fillna(0)

    def train(self, logs: list) -> None:
        """
        Train the IsolationForest model on execution log data.

        Args:
            logs: List of execution log dicts (same format as prepare_data).
        """
        df = self.prepare_data(logs)
        self._model.fit(df)
        self._trained = True

    def predict(self, logs: list) -> list:
        """
        Predict whether each log entry is anomalous.

        Args:
            logs: List of execution log dicts to evaluate.

        Returns:
            List of dicts with keys:
            - 'data': original log entry
            - 'anomaly': True if the entry is anomalous, False otherwise

        Raises:
            RuntimeError: If the model has not been trained yet.
            ValueError: If logs is empty.
        """
        if not self._trained:
            raise RuntimeError("Model is not trained yet. Call train() first.")

        df = self.prepare_data(logs)
        predictions = self._model.predict(df)

        return [
            {"data": log, "anomaly": bool(pred == -1)}
            for log, pred in zip(logs, predictions)
        ]

    def get_anomaly_scores(self, logs: list) -> list:
        """
        Return anomaly scores for each log entry.

        Scores from decision_function():
        - Negative → more anomalous
        - Positive → more normal

        Args:
            logs: List of execution log dicts to score.

        Returns:
            List of dicts with keys:
            - 'score': float anomaly score
            - 'anomaly': True if score < 0, False otherwise

        Raises:
            RuntimeError: If the model has not been trained yet.
            ValueError: If logs is empty.
        """
        if not self._trained:
            raise RuntimeError("Model is not trained yet. Call train() first.")

        df = self.prepare_data(logs)
        scores = self._model.decision_function(df)

        return [
            {"score": round(float(score), 4), "anomaly": bool(score < 0)}
            for score in scores
        ]


def fetch_anomalies(db_session) -> dict:
    """
    Generate anomaly data required by the /api/anomalies Flask route.

    Trains AnomalyDetector on mock logs and returns live feed + 30-day heatmap.

    Args:
        db_session: SQLAlchemy session (unused until DB integration).

    Returns:
        Dict with live_feed and heatmap_30d.
    """
    from datetime import datetime, timedelta
    import random

    mock_logs = [
        {"execution_time": 120, "api_calls": 10, "user_activity": 3},
        {"execution_time": 115, "api_calls": 9,  "user_activity": 3},
        {"execution_time": 130, "api_calls": 11, "user_activity": 4},
        {"execution_time": 118, "api_calls": 10, "user_activity": 3},
        {"execution_time": 900, "api_calls": 80, "user_activity": 1},
        {"execution_time": 110, "api_calls": 8,  "user_activity": 2},
        {"execution_time": 125, "api_calls": 10, "user_activity": 3},
        {"execution_time": 850, "api_calls": 75, "user_activity": 1},
        {"execution_time": 122, "api_calls": 9,  "user_activity": 3},
        {"execution_time": 119, "api_calls": 10, "user_activity": 4},
    ]

    script_names = ["Invoice.gs", "Payroll.gs", "HRReport.gs", "Rogue.gs", "Sync.gs"]

    detector = AnomalyDetector()
    detector.train(mock_logs)
    scores = detector.get_anomaly_scores(mock_logs)

    base_time = datetime.now()
    live_feed = [
        {
            "timestamp": (base_time - timedelta(minutes=i * 15)).strftime("%Y-%m-%dT%H:%M:%S"),
            "script": random.choice(script_names),
            "score": entry["score"],
        }
        for i, entry in enumerate(scores) if entry["anomaly"]
    ]

    today = datetime.now().date()
    heatmap_30d = [
        {"date": str(today - timedelta(days=i)), "anomaly_count": random.randint(0, 6)}
        for i in range(29, -1, -1)
    ]

    return {"live_feed": live_feed, "heatmap_30d": heatmap_30d}
