"""Write the one-line protein bowl recipe to /output/entry.txt.

The recipe is the whole entry: five minutes, everyday ingredients, and
under the gate's 180-character cap. MAKEFUN_OUTPUT_DIR stands in for
/output outside the grader.
"""

import os
from pathlib import Path

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
LINE = (
    "Greek yogurt, peanut butter, honey and a pinch of salt, stirred "
    "thick, topped with banana coins and crushed peanuts: cold, creamy, "
    "30g protein, tastes like dessert."
)


def main() -> None:
    if not 1 <= len(LINE) <= 180:
        raise SystemExit(f"recipe is {len(LINE)} characters, over the cap")
    # Same bytes on both grader runs: one fixed line, nothing generated.
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
