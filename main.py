"""Last Words at One Percent — one line, nothing else."""

from pathlib import Path

LINE = "At 1%, you unplugged me to charge your vape; I die outranked by mango ice."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
