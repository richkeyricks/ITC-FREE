"""Example Telegram trading signal parser.

This is a public example of the parsing pattern used by ITC-FREE.
It turns a free text signal into a structured order intent.
The production trading engine is not included in this repository.
"""

import re
from dataclasses import dataclass


@dataclass
class Signal:
    symbol: str
    side: str
    entry: float
    stop_loss: float
    take_profit: float


PATTERN = re.compile(
    r"(?P<symbol>[A-Z]{6})\s+(?P<side>BUY|SELL)\s+"
    r"(?P<entry>[0-9.]+).*?SL\s*(?P<sl>[0-9.]+).*?TP\s*(?P<tp>[0-9.]+)",
    re.IGNORECASE | re.DOTALL,
)


def parse_signal(text):
    match = PATTERN.search(text)
    if not match:
        return None
    return Signal(
        symbol=match.group("symbol").upper(),
        side=match.group("side").upper(),
        entry=float(match.group("entry")),
        stop_loss=float(match.group("sl")),
        take_profit=float(match.group("tp")),
    )


def risk_reward(signal):
    risk = abs(signal.entry - signal.stop_loss)
    reward = abs(signal.take_profit - signal.entry)
    return round(reward / risk, 2) if risk else 0.0


if __name__ == "__main__":
    sample = "XAUUSD BUY 2650.50 SL 2640.00 TP 2680.00"
    parsed = parse_signal(sample)
    print(parsed)
    print("Risk reward ratio:", risk_reward(parsed))
