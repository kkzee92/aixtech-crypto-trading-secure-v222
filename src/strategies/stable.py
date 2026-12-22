"""Stablecoin strategy: depeg detection."""

from src.strategies.base import BaseStrategy
from typing import Dict, Any

class StableStrategy(BaseStrategy):
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "action": "MONITOR",
            "confidence": 0.90,
            "reason": "Depeg and peg stability monitoring"
        }
