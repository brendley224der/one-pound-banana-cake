#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake - make.fun entry.

Writes one complete classic banana cake recipe (at most 1000 characters)
to /output/entry.txt. Pure standard library, fully deterministic: the same
text every run.
"""

import os

RECIPE = """ONE-POUND BANANA CAKE

Heat the oven to 175°C (350°F). Butter and flour a 23 cm loaf tin.

Cream 1 lb (454 g) soft butter with 1 lb (454 g) sugar for 3 minutes until pale. Beat in 1 lb (454 g) eggs, about 9, one at a time. Mash 1 lb (454 g) very ripe bananas — skins black all over — with 1 tsp vanilla. Fold in 1 lb (454 g) flour sifted with 2 tsp baking powder and 1 tsp salt, alternating with the banana, just until no dry streaks remain.

Bake 60–70 minutes until deep gold; a skewer comes out with moist crumbs. Cool 15 minutes in the tin, then on a rack. The crumb is buttery and tender, the crust caramel-dark, the banana warm and honeyed in every bite.

VARIATIONS: Stir in 100 g dark chocolate chips, or swap half the sugar for brown sugar and add 1 tsp cinnamon.

TIPS: Use bananas black all over — underripe fruit gives no flavour. Never overmix once the flour is in, or the crumb turns tough. Test at 60 minutes — a sunk middle means it needed 5 more minutes.
"""

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
