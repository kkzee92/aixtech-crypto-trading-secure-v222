"""ETH strategy: momentum + relative strength."""

from src.strategies.base import BaseStrategy
from typing import Dict, Any

class ETHStrategy(BaseStrategy):
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "action": "NEUTRAL",
            "confidence": 0.55,
            "reason": "ETH relative strength monitoring (placeholder)"
        }
