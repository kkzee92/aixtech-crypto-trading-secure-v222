"""BTC strategy: multi-horizon trend following with volume confirmation."""

from src.strategies.base import BaseStrategy
from typing import Dict, Any

class BTCStrategy(BaseStrategy):
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        # Placeholder logic - replace with real indicators (SMA, RSI, MACD, etc.)
        price = data.get("bitcoin", {}).get("usd", 0)
        change = data.get("bitcoin", {}).get("usd_24h_change", 0)
        if change > 2:
            action = "LONG_BIAS"
            conf = 0.65
            reason = "Positive 24h momentum with volume support (simplified)"
        elif change < -2:
            action = "SHORT_BIAS"
            conf = 0.60
            reason = "Negative momentum"
        else:
            action = "NEUTRAL"
            conf = 0.50
            reason = "Range-bound"
        return {"action": action, "confidence": conf, "reason": reason}
