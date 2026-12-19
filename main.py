"""Midnight Pantry Rescue Recipe Cards — entry program.

Writes the recipe card text to entry.txt in the output directory.
"""

import os
import sys

CARD = """MIDNIGHT TUNA-PEANUT NOODLES — serves 1, 12 min
For: no veg, no sauce jar, one tired cook.

INGREDIENTS
- 100 g spaghetti, or 1 instant noodle block
- 1 small can tuna in oil (120 g), oil kept
- Sauce 4:2:1:1 — 4 tbsp hot pasta water, 2 tbsp peanut butter,
  1 tbsp soy sauce, 1 tsp vinegar
- 1 tsp sugar, 1/2 tsp chili flakes, 1/4 tsp pepper
- Optional: 1 egg

METHOD
1. Boil noodles in water + 1 tsp salt/litre, 1 min less than packet
   time. Save 200 ml pasta water, drain.
2. In the eating bowl whisk peanut butter, soy, vinegar, sugar, chili,
   pepper; stir in 4 tbsp hot pasta water until glossy, like cream.
3. Noodles back in hot pot, heat OFF. Add tuna + half its oil, pour
   sauce over, toss 30 sec. Too thick? Add pasta water 1 tbsp at a
   time, max 3.
4. Optional: fry egg 2 min in tuna oil, crisp edges, lay on top.

PRO TIP
Never rinse the noodles: their starch glues the sauce on. No peanut
butter? Use 2 tbsp tahini, same ratio."""


def check_card(text):
    """Guard the card's required sections before it ships."""
    for section in ("INGREDIENTS", "METHOD", "PRO TIP"):
        if section not in text:
            raise SystemExit("recipe card is missing section: " + section)
    steps = [line for line in text.splitlines() if line[:2] in ("1.", "2.", "3.", "4.")]
    if len(steps) < 3:
        raise SystemExit("recipe card needs at least three method steps")


def main():
    check_card(CARD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(CARD)
    with open(path, encoding="utf-8") as handle:
        if handle.read() != CARD:
            raise SystemExit("written card does not match the source card")
    print("wrote %s (%d chars)" % (path, len(CARD)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
