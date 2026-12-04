"""Round-2 wallet horoscope: the gas fee does the 10x instead of the coin.

Writes the single horoscope line to entry.txt inside the output
directory the platform points at, then verifies the file on disk
byte for byte. The line is 19 words and 94 characters, inside the
brief's 20-word / 140-character caps.
"""

import hashlib
import os
import stat

LINE = (
    "Next week your wallet finally 10x's \u2014 the gas fee, "
    "$2 to $20, while your coin sleeps at $0.00."
)


def output_dir():
    """MAKEFUN_OUTPUT_DIR wins; OUTPUT_DIR is the fallback."""
    for key in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(key)
        if value:
            return value
    return "/output"


def run():
    text = LINE
    assert 1 <= len(text) <= 140, "line must fit 1-140 characters"
    assert len(text.split()) <= 20, "line must fit 20 words"

    data = text.encode("utf-8")
    assert not data.endswith(b"\n"), "entry must not end with a newline"
    digest = hashlib.sha256(data).hexdigest()

    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")

    with open(path, "wb") as out:
        out.write(data)
    os.chmod(path, 0o644)

    with open(path, "rb") as check:
        saved = check.read()
    assert saved == data, "entry.txt bytes do not match the line"
    assert hashlib.sha256(saved).hexdigest() == digest, "sha256 mismatch"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644, (
        "entry.txt must be mode 0644"
    )

    print(f"wrote {len(data)} bytes to {path} (sha256 {digest})")


if __name__ == "__main__":
    run()
