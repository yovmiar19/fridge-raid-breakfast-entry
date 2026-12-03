#!/usr/bin/env python3
"""Snooze-Button Stack entry.

Writes one complete recipe (a 10-minute, high-protein student breakfast)
to /output/entry.txt. Deterministic: the recipe text below is the entry,
written verbatim.
"""

import os

RECIPE = """Snooze-Button Stack: chilli-cheese eggs on cool yogurt toast
10 minutes, 1 pan, ~45 g protein

Ingredients (1 serving):
- 2 eggs
- 2 slices bread
- 150 g Greek yogurt
- 30 g cheddar, grated
- 100 g frozen mixed veg
- 1 tsp butter
- Salt, pepper, 1/4 tsp chilli flakes

1. Toast the bread in a dry pan over medium heat, 1 minute a side. Put on a plate.
2. Melt the butter in the same pan with the chilli. Add the veg straight from frozen and fry 3 minutes, stirring, until hot and dry.
3. Meanwhile, season the yogurt with salt and pepper and spread it thickly over both toasts.
4. Crack the eggs into the veg with a pinch of salt and scramble gently for 2 minutes until just set. Off the heat, stir in half the cheddar.
5. Pile the eggs onto the yogurt toast and scatter over the rest of the cheddar.

~45 g protein: eggs 12 g + yogurt 15 g + cheddar 7 g + bread 8 g + veg 3 g = ~45 g.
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
