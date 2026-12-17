"""Emit the three-word outage alert one-liner for the judge."""
import os
from pathlib import Path

WINNING_LINE = (
    "Friday Deploy Curse (we shipped at 4:59 p.m. and prod chose violence)"
)

def main() -> None:
    assert len(WINNING_LINE) <= 140
    assert "\n" not in WINNING_LINE
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(WINNING_LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)

if __name__ == "__main__":
    main()
