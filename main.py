#!/usr/bin/env python3
"""Quantum One-Liner Sprint.

Turns out one joke a quantum computer would tell: asked whether the
code works, it answers yes and no at once, and the human ships it
anyway, pinning the blame on the observer. The humour rides on two
real ideas — superposition and the observer effect — and lands in a
single breath, with the ship-it punchline doing the work.
"""

import os
from pathlib import Path

ENTRY = (
    "I asked the quantum computer if my code works \u2014 it said yes "
    "and no at the same time, so I shipped it and blamed the observer."
)


def build_entry() -> str:
    text = ENTRY
    # One line means one sentence: a sentence-ending mark followed by a
    # space before the end would hide a second sentence in the line.
    core = text.rstrip()
    if any(mark in core[:-1] for mark in (". ", "! ", "? ")):
        raise ValueError("entry must be a single sentence")
    return text


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) < 1 or len(text) > 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(text)}")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if "quantum" not in text or "observer" not in text:
        raise ValueError("entry must name the quantum computer and the observer")
    if "yes" not in text or "no" not in text:
        raise ValueError("entry must hold both answers at once")


def main() -> None:
    text = build_entry()
    validate(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
