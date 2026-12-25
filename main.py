"""Risk Assessment

Drafts considered included the landlord's "Wi-Fi included" deal on the
neighbour's router and a 4:59 disconnect at "while I've got you".
Risk Assessment won because the router has a motive for picking sides.

Revision note: Save the plug for the final word so the threat lands last.
"""

import os
from pathlib import Path


ENTRY = "It was your client call or the toddler's trains in 4K. Your client can't reach my plug."
LIMIT = 160


def main():
    count = len(ENTRY)
    assert count <= LIMIT, f"Entry exceeds the limit by {count - LIMIT} characters"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

    print(ENTRY)
    print(f"{count}/{LIMIT} characters. Dropped calls: 1. Derailed trains: 0.")


if __name__ == "__main__":
    main()
