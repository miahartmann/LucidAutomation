"""Small CLI surface for running Midnight Relay helpers."""
from pathlib import Path
from typing import List

from scripts.reminders import fresh_reminder, remind_to_breathe


def load_schedule(path: Path) -> List[str]:
    if not path.exists():
        return ["schedule missing"]
    return [line.strip() for line in path.read_text().splitlines() if line.strip()]


def cli_summary() -> str:
    reminders = [fresh_reminder(), remind_to_breathe()]
    return "; ".join([r["instruction"] for r in reminders])
