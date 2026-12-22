"""Base strategy class."""

from typing import Dict, Any

class BaseStrategy:
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        raise NotImplementedError
