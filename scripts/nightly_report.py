"""Helpers for the nightly summary that Midnight Relay will present."""
from datetime import datetime
from typing import Iterable


def format_summary(signals: Iterable[str]) -> str:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = [f"{timestamp} | {signal}" for signal in signals]
    return "\n".join(lines)


def default_report() -> str:
    return format_summary(["No signals fired", "Logs captured", "Short reflection pending"])
