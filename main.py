#!/usr/bin/env python3
"""Fridge Raid Breakfast entry.

Writes one complete recipe (a 10-minute, high-protein student breakfast)
to /output/entry.txt. Deterministic: the recipe text below is the entry,
written verbatim.
"""

import os

RECIPE = """The Fridge-Raid Scramble — 10 minutes, 1 pan, ~38 g protein

Ingredients (1 serving):
- 2 eggs
- 1 slice bread
- 150 g Greek yogurt
- 30 g cheddar, grated
- 100 g frozen mixed veg
- 1 tsp butter or oil
- Salt, pepper and a pinch of chilli flakes

1. Boil the kettle. Tip the frozen veg into a bowl, cover with boiling water, leave 2 minutes, then drain.
2. Toast the bread in a dry pan over medium heat, 1 minute a side, then set aside.
3. Melt the butter in the same pan. Crack in the eggs with a pinch of salt and scramble gently for 2 minutes until just set and still creamy.
4. Stir in the drained veg and half the cheddar; cook 1 more minute until the cheese melts.
5. Pile the scramble onto the toast, scatter the rest of the cheddar on top, and spoon the yogurt alongside with pepper and chilli flakes.

~38 g protein per serving: eggs 12 g + yogurt 15 g + cheddar 7 g + bread 4 g.
"""

def main() -> None:
    # The gate allows 1-1000 UTF-8 characters; refuse to write an entry
    # that could never pass it, instead of silently shipping bad output.
    if not 1 <= len(RECIPE) <= 1000:
        raise SystemExit(f"entry is {len(RECIPE)} chars, must be 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote /output/entry.txt ({len(RECIPE)} chars)")

if __name__ == "__main__":
    main()
