"""Wallet Horoscopes for Next Week — round 2 entry writer.

Running this script produces the competition entry file. It takes the
output folder from the MAKEFUN_OUTPUT_DIR environment variable and
writes a single file called entry.txt there, containing exactly one
horoscope line and nothing else (no trailing newline).
"""

import os
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 140
MAX_WORDS = 20

HOROSCOPE = (
    "Next week your wallet finally 10x's \u2014 the gas fee, "
    "$2 to $20, while your coin sleeps at $0.00."
)


def check_entry(line: str) -> None:
    """Enforce the competition gates on the entry line."""
    encoded = line.encode("utf-8")
    decoded = encoded.decode("utf-8")
    assert decoded == line, "entry must round-trip as valid UTF-8"
    char_count = len(line)
    assert MIN_CHARS <= char_count <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {char_count}"
    )
    word_count = len(line.split())
    assert word_count <= MAX_WORDS, (
        f"entry must be at most {MAX_WORDS} words, got {word_count}"
    )


def main() -> None:
    check_entry(HOROSCOPE)
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(HOROSCOPE.encode("utf-8"))
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
