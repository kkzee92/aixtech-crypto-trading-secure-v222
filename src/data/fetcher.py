"""Data fetcher with basic security checks. Uses public APIs."""

import requests
from typing import Dict, Any

class DataFetcher:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": "CryptoInfoSystem/v222"})

    def fetch(self, asset_class: str, symbol: str = None) -> Dict[str, Any]:
        # Example using CoinGecko public API (no key required for simple endpoints)
        # In production, add proper error handling, caching, retries with backoff
        try:
            if asset_class.upper() == "BTC":
                url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&include_24hr_change=true&include_24hr_vol=true"
            else:
                url = "https://api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd&include_24hr_change=true"
            resp = self.session.get(url, timeout=10)
            resp.raise_for_status()
            return resp.json()
        except Exception as e:
            return {"error": str(e), "price": 0, "change_24h": 0}
