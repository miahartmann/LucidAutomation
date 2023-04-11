"""Reminder builders for the nightly relay."""
from typing import Dict


def format_reminder(name: str, cue: str, instruction: str) -> Dict[str, str]:
    return {
        "name": name,
        "cue": cue,
        "instruction": instruction,
    }


def fresh_reminder() -> Dict[str, str]:
    """Produce a placeholder reminder for the current session."""
    return format_reminder(
        "fresh-sheet",
        "open journal",
        "Collect the smallest win from today and jot it down.",
    )


def remind_to_breathe() -> Dict[str, str]:
    return format_reminder(
        "slow-breath",
        "hourly trigger",
        "Drop everything for sixty seconds and breathe through the nose.",
    )
