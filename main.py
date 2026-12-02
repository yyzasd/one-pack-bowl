#!/usr/bin/env python3
"""Entry for make.fun: One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded instant-noodle recipe to /output/entry.txt
(primary) and to output/entry.txt beside this file (local verification).
Standard library only: no network, no clock, no randomness.
"""

import os

RECIPE = """Peanut-miso upgrade for 1 pack instant noodles.

Broth boost: 1 tbsp white miso, 1 tbsp peanut butter, 1 tsp chilli crisp, 1 tsp rice vinegar, 1 tsp sesame oil. Protein: 100 g firm tofu, cubed. Vegetables: 1 spring onion and 40 g baby spinach. Egg: 1 large egg. Toppings: 1 tsp sesame seeds.

1. Boil 500 ml water; cook the egg 6.5 minutes at a gentle boil, chill 2 minutes, peel.
2. Fry tofu in 1 tbsp oil over medium-high heat 4 minutes until golden and crisp.
3. Boil 400 ml water, add noodles and the sachet, cook 3 minutes on medium heat. Stir in miso, peanut butter and vinegar, then spinach for 30 seconds.
4. Serve with tofu, halved egg, spring onion, sesame seeds, chilli crisp and sesame oil.

Variations: (a) swap tofu for 100 g chicken, pan-fried 5 minutes; (b) swap peanut butter for 1 tbsp tahini plus lime juice.

Tips: (1) Less water than the pack says keeps the broth rich. (2) Add vinegar off the boil to keep it bright. (3) Eat within 5 minutes — the noodles go soggy fast."""


def main():
    if not 1 <= len(RECIPE) <= 1000:
        # Fail loudly rather than silently writing an entry the sealed
        # scorer would score 0 for being outside the 1-1000 character gate.
        raise ValueError(
            "recipe must be 1-1000 characters, got %d" % len(RECIPE)
        )
    here = os.path.dirname(os.path.abspath(__file__))
    paths = ["/output/entry.txt", os.path.join(here, "output", "entry.txt")]
    for path in paths:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(RECIPE)
        except OSError:
            # A missing /output must not crash the run.
            continue


if __name__ == "__main__":
    main()
