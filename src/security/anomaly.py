"""Basic anomaly detection for data feeds."""

from typing import Dict, Any

class AnomalyDetector:
    def is_anomalous(self, data: Dict[str, Any]) -> bool:
        if "error" in data:
            return True
        # Simple checks: extreme price changes, zero volume, etc.
        # Expand with statistical methods (z-score, isolation forest) in future
        return False
