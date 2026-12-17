#!/usr/bin/env python3
"""Cron Job Confessions: a 140-character one-line excuse.

Writes exactly one line to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable, e.g. locally).
Stdlib only.
"""

import os
import sys

# The excuse: good-news/bad-news framing, the cron syntax that caused
# it, and the absurd arithmetic of a monthly job run every minute
# (43,200 runs in 30 days = 3,600 years of monthly jobs).
ENTRY = (
    "Sorry. Good news: your monthly job ran. Bad news: so did the next "
    "3,599 years of them — I typed * * * * * and called that 'monthly.'"
)

MAX_CHARS = 140


def validate(text: str) -> None:
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be exactly one line"
    assert 1 <= len(text) <= MAX_CHARS, f"{len(text)} chars, limit {MAX_CHARS}"
    # The joke must stay on-brief: the cron expression and the
    # minute-vs-month mix-up are both named in the line itself.
    assert "* * * * *" in text and "monthly" in text


def output_path() -> str:
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    validate(ENTRY)
    if "--check" in sys.argv:
        print(f"ok: {len(ENTRY)} chars (limit {MAX_CHARS}), one line")
        print(ENTRY)
        return 0
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
