"""Almost Uni — the 3-ingredient home recipe that tastes expensive.

Three of the cheapest things in any kitchen: hot rice, an egg yolk,
and soy sauce. The trick is placement and patience. Bury the yolk
under steaming rice for 2 minutes and the residual heat sets it
jammy — custardy, never scrambled. Ring the soy sauce around the
bowl's edge instead of drowning the yolk, so it warms and caramelises
against the hot ceramic and seasons each bite at the rim. The result
tastes like sea urchin: rich, salty-sweet, almost uni.
"""

import os
from pathlib import Path

LINE = (
    "Hot rice, egg yolk, soy sauce: bury yolk under steaming rice "
    "2 min till jammy, ring soy around the bowl's edge — custardy, "
    "caramel-salty, almost uni-rich."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
