"""The funniest three-word production outage alert."""
from pathlib import Path

LINE = "Friday Deploy Curse (we shipped at 4:59 p.m. and prod chose violence)"


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    out.chmod(0o644)


if __name__ == "__main__":
    main()
