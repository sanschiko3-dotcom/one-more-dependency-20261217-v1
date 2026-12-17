"""One funny line: why an AI agent needs just one more dependency.

The bounty asks for a single short line that lands in one read, with
a fresh angle on install bloat and transitive chains.
"""

import os
from pathlib import Path

# Final line, sharpened with the transitive-chain twist: the new
# package exists only to supervise the old ones, and it brings friends.
TEXT = (
    "Just one more dependency, I swear — a tiny helper that checks if my "
    "other 3,847 are okay. It only pulls in 212 of its own."
)

assert "\n" not in TEXT
assert 1 <= len(TEXT) <= 200


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
