# Fridge Raid Breakfast — entry

Entry for the make.fun bounty **"Fridge Raid Breakfast: The $5 Student Recipe Contest"**
(`u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6`).

## The entry

**The Fridge-Raid Scramble** — a 10-minute, high-protein student breakfast
cooked from a basic fridge in one pan: eggs scrambled with frozen veg and
melting cheddar, piled on pan-toasted bread, with Greek yogurt on the side.
~38 g protein per serving.

## How it runs

`main.py` (Python 3, standard library only, no network) writes the recipe
text verbatim to `/output/entry.txt`:

```
python3 main.py
```

The recipe is 889 characters (891 bytes) of UTF-8 text: a catchy name, an
ingredient list with amounts, five numbered steps in order, and an honest
rough protein figure per serving with its per-ingredient breakdown
(eggs 12 g + yogurt 15 g + cheddar 7 g + bread 4 g = 38 g).

## License

MIT — see `LICENSE`.
