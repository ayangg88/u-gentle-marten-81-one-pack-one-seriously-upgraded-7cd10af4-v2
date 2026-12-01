#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl - v2 entry (D4t, Charred Onion Pho).

Writes the recipe text to /output/entry.txt. The text is the whole entry:
one pack of instant noodles, exact amounts for broth boost, protein,
vegetables, egg and toppings, timed steps, two variations, three tips.
Gate: UTF-8 text of 1 to 1000 characters. Blind-vote winner over 12 fresh
candidates plus the live v1 (see RECORD.md in the build work dir). Charred
onion and ginger fake real pho depth from a beef pack in three minutes.
"""

import os

LINE = (
    "CHARRED ONION PHO BOWL \u2014 1 pack beef instant noodles. Broth boost: "
    "1/2 onion, charred + 20 g ginger, sliced + 1 star anise + 1 tsp fish "
    "sauce, stirred into the seasoning. Protein: 100 g thinly sliced beef. "
    "Veg: 100 g bean sprouts; 4 spring onions, sliced. Egg: 1, boiled 6 1/2 "
    "min, halved. Toppings: 1 tbsp lime juice + 1 tsp hoisin sauce + 1 tsp "
    "chopped coriander. Cook: char onion and ginger 2 min on high until "
    "black. Add 450 ml water, star anise and noodles; cook 3 min on "
    "medium-high. Stir in fish sauce. Add beef, cook 30 sec until just pink. "
    "Off the heat, stir in lime juice. Serve in a warm bowl, top with bean "
    "sprouts, egg, spring onions, hoisin and coriander. Variations: swap "
    "beef for 100 g chicken, cooked 2 min; swap star anise for 1/2 tsp "
    "five-spice powder. Tips: 1) Char the onion hard \u2014 the blackened "
    "edges are the broth's sweetness. 2) Beef cooks in the hot broth; a "
    "second more and it toughens. 3) Hoisin on top, not stirred in, so each "
    "spoonful can be as sweet as you like."
)

assert 1 <= len(LINE.encode("utf-8")) <= 1000, len(LINE.encode("utf-8"))
assert LINE.strip(), "entry must not be only whitespace"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(f"entry: {len(LINE.encode('utf-8'))} bytes, {len(LINE)} chars")
