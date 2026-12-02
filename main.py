"""The Dinner Table Argument Line.

Writes one sharp, funny sentence arguing an unpopular food opinion
to /output/entry.txt, for make.fun's "The Dinner Table Argument Line"
bounty. Standard library only.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Salting your food before tasting it isn't seasoning dinner, "
    "it's confessing you never trusted the cook."
)

MAX_CHARS = 180


def validate(text: str) -> None:
    """Fail loudly if the entry would fail the bounty gate."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be blank")
    if len(stripped) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(stripped)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    validate(ENTRY)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
