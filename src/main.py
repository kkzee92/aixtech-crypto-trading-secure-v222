#!/usr/bin/env python3
"""
Main entry point for the Automated Crypto Trading Information System v222.
Paper-only informational signals.
"""

import argparse
from src.data.fetcher import DataFetcher
from src.strategies.btc import BTCStrategy
from src.strategies.eth import ETHStrategy
from src.strategies.alt import AltStrategy
from src.strategies.stable import StableStrategy
from src.strategies.defi import DeFiStrategy
from src.security.anomaly import AnomalyDetector

def get_strategy(asset_class: str):
    strategies = {
        "BTC": BTCStrategy,
        "ETH": ETHStrategy,
        "ALT": AltStrategy,
        "STABLE": StableStrategy,
        "DEFI": DeFiStrategy,
    }
    cls = strategies.get(asset_class.upper())
    if not cls:
        raise ValueError(f"Unknown asset class: {asset_class}")
    return cls()

def main():
    parser = argparse.ArgumentParser(description="Crypto Trading Info System v222")
    parser.add_argument("--asset", default="BTC", help="Asset class: BTC, ETH, ALT, STABLE, DEFI")
    parser.add_argument("--symbol", default=None, help="Specific symbol (optional)")
    args = parser.parse_args()

    fetcher = DataFetcher()
    detector = AnomalyDetector()
    strategy = get_strategy(args.asset)

    data = fetcher.fetch(args.asset, args.symbol)
    if detector.is_anomalous(data):
        print("ANOMALY DETECTED: Data feed may be unreliable. Proceed with caution.")
        return

    signal = strategy.generate_signal(data)
    print(f"Asset Class: {args.asset}")
    print(f"Signal: {signal['action']} (confidence: {signal['confidence']:.2f})")
    print(f"Reason: {signal['reason']}")

if __name__ == "__main__":
    main()
