import os
from pathlib import Path

ENTRY = """PEANUT-LIME CHILLI NOODLES — one pack

BROTH BOOST: 1 tbsp peanut butter, 1 tsp chilli crisp, 1 tsp soy sauce, 1/2 tsp sugar, 1/2 lime juice.
PROTEIN: 80 g shredded cooked chicken.
VEG: 1 handful spinach, 2 spring onions, sliced.
EGG: 1 egg. TOPPINGS: 1 tbsp crushed salted peanuts.

1. Put egg in a pan of cold water, boil, simmer 6 1/2 min, cool, peel, halve.
2. Meanwhile boil 400 ml water; add noodles, cook 2 min on medium-high, stirring once.
3. Stir in sachet, peanut butter, chilli crisp, soy and sugar; simmer 1 min until creamy.
4. Add chicken and spinach; cook 1 min until wilted. Take off the heat.
5. Serve in a bowl, squeeze in the lime, top with egg, spring onions and peanuts.

VARIATIONS: (1) Swap chicken for 8 prawns at step 4. (2) Swap lime for rice vinegar + 1/2 tsp sesame oil.
TIPS: (1) Keep peanut butter to 1 tbsp — more hides the noodles. (2) Add lime off the heat so it stays bright. (3) Eat at once; after 5 min the noodles drink the broth."""

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
