"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Writes exactly three numbered steps (one per line) to $OUTPUT_PATH or
/output/entry.txt. Standard library only.
"""

import os
import re
import sys

TEXT = (
    "1. Off the heat now—don't stir, or the burnt taste spreads.\n"
    "2. Gently spoon the pale top rice into a clean bowl, stopping above "
    "the crust; leave dark grains behind.\n"
    "3. Lay a bread slice on top, cover 10 minutes to absorb the smoky "
    "smell, discard it, fluff with a fork."
)

MAX_CHARS = 280
SAFETY_MARGIN = 5  # keep clear of the gate limit


def validate(text: str) -> None:
    """Raise ValueError unless text is a valid three-step entry."""
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS - SAFETY_MARGIN:
        raise ValueError(
            f"entry is {len(text)} chars; limit is {MAX_CHARS} "
            f"(with {SAFETY_MARGIN}-char safety margin)"
        )
    text.encode("utf-8")  # must be UTF-8 encodable
    lines = text.splitlines()
    if len(lines) != 3:
        raise ValueError(f"expected exactly 3 lines, got {len(lines)}")
    for i, line in enumerate(lines, start=1):
        if not re.match(rf"^{i}\. \S", line):
            raise ValueError(f"line {i} must start with '{i}. ': {line!r}")
        if not line.rstrip().endswith("."):
            raise ValueError(f"step {i} should end with a period: {line!r}")


def main() -> int:
    validate(TEXT)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT)

    with open(output_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    validate(written)
    if written != TEXT:
        raise ValueError("read-back does not match the intended text")

    print(written)
    print(f"\n[{len(written)} characters, written to {output_path}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
