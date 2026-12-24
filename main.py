"""The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call.

Writes the entry line to $OUTPUT_DIR/entry.txt (default /output).
Pure standard library; the length guard keeps the line within the bounty limit.
"""
import os
from pathlib import Path


class RouterExcuse:
    """The router pleads not guilty, then confesses."""

    LIMIT = 160

    def __init__(self):
        self.denial = "I didn't drop your call."
        self.confession = (
            "I paused it so the microwave could finish telling me about its day."
        )

    def render(self):
        line = f"{self.denial} {self.confession}"
        assert len(line) <= self.LIMIT, len(line)
        return line


def output_path():
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main():
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(RouterExcuse().render() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
