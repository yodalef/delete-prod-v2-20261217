"""Leave one courteous note after a very bad afternoon."""

import os
from pathlib import Path

# The apology offers up its own keys; that surrender is the punchline.
CEILING = 200
NOTE = (
    "I am so sorry: I deleted the production database, entirely my error. "
    "Please revoke my write access, demote me to read-only, and let me "
    "earn back each permission one careful query at a time."
)


def deliver() -> None:
    if not 1 <= len(NOTE) <= CEILING:
        raise ValueError(f"note length {len(NOTE)} outside 1..{CEILING}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(NOTE, encoding="utf-8")
    print(len(NOTE))


if __name__ == "__main__":
    deliver()
