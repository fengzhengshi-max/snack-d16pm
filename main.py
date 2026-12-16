"""Print one three-ingredient 2 AM snack recipe to /output/entry.txt."""

import os
from pathlib import Path

RECIPE = """2 AM Creamy Fire Noodles
Ingredients (exactly three): 1 pack spicy instant noodles with seasoning, 1 egg, 1 slice American cheese.
1. Boil the noodles 2 minutes, until just loosened, still firm.
2. Drain, leaving 3 tablespoons of water. Add the seasoning; toss 30 seconds until glossy and saucy, not soupy.
3. On low heat, push noodles aside, scramble the egg into soft ribbons, then fold through.
4. Lay the cheese on top, lid on, heat off, 30 seconds. Stir once.
Eat from the pot while cheese pulls: springy, fiery, creamy, silky egg in every bite. Five minutes, one pot, no bowl to wash.
"""


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE, encoding="utf-8")
    print(RECIPE, end="")
    print(f"[{len(RECIPE)} characters]")


if __name__ == "__main__":
    main()
