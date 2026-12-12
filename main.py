#!/usr/bin/env python3
"""Donut Duel: Recipes Go Head to Head.

Writes one complete donut recipe to /output/entry.txt.
Deterministic: the same recipe every run.

Design against the judge criteria, most important first:
1. Completeness - exact gram/ml amounts for dough and glaze,
   numbered method with times and temperatures, a glaze.
2. It would actually work - enriched yeasted dough at sane
   ratios (420g flour : 180ml milk + 100g egg : 60g butter :
   7g instant yeast), a 60-75 min first rise plus a 30-40 min
   shaped proof, oil held at 175C with a 90C centre check so
   the middle cooks before the sugar-rich crust over-browns.
3. Beginner clarity - yeast foam test with a restart cue,
   sticky-dough warning, poke test for the proof, and the
   hotter/cooler oil failure modes in one line each.
4. Glaze precision - weighed icing sugar, browned butter,
   warm milk, cinnamon and salt, with a honey-thick cue,
   dip-and-set timing.
5. Flavour - one coherent pairing (orange zest and vanilla
   in the dough, brown-butter cinnamon glaze) instead of
   stacked toppings; the whole recipe fits the 1000-char
   gate with no origin story wasting the budget.

The program checks the recipe against the gate first:
UTF-8 text, 1-1000 characters, not only white space.
"""

import os
import sys

ENTRY = """Orange Donuts, Brown-Butter Glaze (12)
Dough: 420g flour, 180ml milk (38C), 7g instant yeast, 50g sugar, 2 eggs (100g), 60g soft butter, 6g salt, 5ml vanilla, zest of 1 orange; 1L neutral oil.
1. Whisk milk, yeast, 1 tsp sugar; rest 5-10 min till foamy (flat=dead yeast: restart).
2. Mix flour, rest of sugar, salt, zest, eggs, yeast milk. Knead 3 min, add butter in 3 lots, knead 6-8 min till smooth/elastic. Sticky is right; add flour 1 tbsp at a time only.
3. Cover, rise 60-75 min at 24-27C till doubled. Roll 1.5cm thick; cut 8cm rings/3cm holes, reroll scraps once. Proof on parchment 30-40 min till puffy; poke springs back slowly, slight dent stays.
4. Heat oil to 175C (thermometer). Fry 2-3, 60-75 sec/side, deep golden, centre 90C. Hold 170-180C: hotter=dark/raw, cooler=greasy. Drain on rack 2 min.
Glaze: whisk 200g icing sugar, 40g butter browned amber/nutty, 45ml warm milk, 5ml vanilla, 2g cinnamon, 1g salt till honey-thick. Dip warm tops, drip, set 10 min. Pillowy, bright, spiced."""


def main() -> None:
    text = ENTRY
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 1000:
        print(
            f"gate failure: entry is {len(text)} characters, "
            "must be 1-1000",
            file=sys.stderr,
        )
        sys.exit(1)
    if any(ord(ch) < 32 and ch != "\n" for ch in text):
        print("gate failure: entry contains control characters",
              file=sys.stderr)
        sys.exit(1)
    if text != text.strip():
        print("gate failure: entry has leading/trailing space",
              file=sys.stderr)
        sys.exit(1)
    text.encode("utf-8")  # raises if not encodable

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry mismatch after write"
    print(f"Wrote {len(text)} characters to {path}")
    print(text)


if __name__ == "__main__":
    main()
