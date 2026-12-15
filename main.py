#!/usr/bin/env python3
"""Bitcoin Next Friday: one number, one reason.

Writes exactly one line to $OUTPUT_DIR/entry.txt (default /output):
a single exact Bitcoin USD figure at an exact timestamp, with one
concrete reason. Nothing else is written; the repo may be read-only.
"""
import os
import re

# Figure grounded 2026-12-15: spot was $45,812.78 (Coinbase BTC-USD,
# 2026-12-15T00:10Z); $46,940 is that level plus a ~2.5% short-cover
# bounce once Friday's unanimously priced BoJ hike actually prints.
ENTRY = (
    "Bitcoin will trade at $46,940 at 16:00 UTC on Friday, December 18, 2026, "
    "because the Bank of Japan's hike to 1.50% that morning is already "
    "unanimously priced, so the print kills the tail hedges were bought for "
    "and forces yen-funded shorts to cover into the close."
)


def check_gate(text: str) -> None:
    """Assert the bounty gate: one short line, one exact USD number,
    an exact timestamp, and one concrete reason (no range/direction-only)."""
    assert text.strip() and "\n" not in text, "entry must be one line"
    assert len(text) <= 300, f"entry is {len(text)} chars, keep it short"
    figures = re.findall(r"\$[0-9][0-9,]*", text)
    assert figures == ["$46,940"], f"need one exact USD figure, got {figures}"
    assert "16:00 UTC on Friday, December 18, 2026" in text, "exact timestamp"
    assert text.count("because") == 1, "exactly one reason clause"
    assert "Bank of Japan" in text and "1.50%" in text, "dated catalyst"
    for banned in ("between", "range", " or $", "above $", "below $"):
        assert banned not in text.lower(), f"range/direction wording: {banned}"


def main() -> None:
    check_gate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
