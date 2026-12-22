"""Input validation and sanitization utilities."""

import re

def sanitize_symbol(symbol: str) -> str:
    if not symbol:
        return ""
    return re.sub(r"[^A-Za-z0-9]", "", symbol).upper()[:20]

def validate_asset_class(asset: str) -> bool:
    return asset.upper() in {"BTC", "ETH", "ALT", "STABLE", "DEFI"}
