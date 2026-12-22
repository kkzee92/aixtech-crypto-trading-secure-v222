"""Altcoin strategy: mean-reversion with volatility filters."""

from src.strategies.base import BaseStrategy
from typing import Dict, Any

class AltStrategy(BaseStrategy):
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "action": "NEUTRAL",
            "confidence": 0.45,
            "reason": "Alt mean-reversion (placeholder - high risk)"
        }
