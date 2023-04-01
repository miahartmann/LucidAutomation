"""Core contracts for the Midnight Relay automation"""

from dataclasses import dataclass
from typing import Callable, Iterable, Optional


@dataclass
class NightSignal:
    name: str
    action: Callable[[], None]
    tags: Iterable[str]
    description: str

    def trigger(self) -> None:
        """Run the configured action and report the label."""
        print(f"Signal {self.name}: {self.description}")
        self.action()


def register_signals(signals: Iterable[NightSignal]) -> None:
    """Register a small set of signals for the nightly review."""
    for signal in signals:
        print(f"Registering {signal.name} with tags {list(signal.tags)}")

