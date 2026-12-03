#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry (program/v1).

Writes a single line (at most 199 characters) that sells sunscreen to a
vampire to /output/entry.txt. Deterministic, no network, no secrets.
"""

from pathlib import Path

LINE = (
    "You've dodged daylight for six centuries \u2014 one dab of SPF 50 and "
    "you can finally attend your granddaughter's beach wedding without "
    "bursting into flames."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars, must be 1-199"
    assert text.strip() == text and text, "line must not be only whitespace"
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
