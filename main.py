#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — entry generator (account: syukuran).

Writes one complete upgraded instant-noodle recipe to /output/entry.txt
(or $OUTPUT_PATH / argv[1] when set, for local runs).

Profile: COCONUT CURRY — red curry paste + coconut milk, fish sauce,
sugar and lime over one pack of instant noodles, with prawns, green beans,
carrot, a jammy 6.5-minute egg, and a crispy coconut-tempeh crumble
scattered at the table so it never goes soggy.

Deterministic: the recipe text is a fixed list of lines; no input, no
randomness, no network, no clock. Every run writes byte-identical output.

Anchor (drand mainnet, quoted before the first write of this entry):
  chain 8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce
  round 6690155, fetched 2026-12-01T14:34:40Z
  signature 9a00417aea8216deaec346d77232e3f36ca80503a46a1755b89294f1de50c79b77189303c648e8dfe4fd1e3464a57d9f10d6a173423aaa968fe13b6d49c152297be90b81f73b24baf9abd4235e72a105767b6b207e1a698bccad460ca1c08830
"""

import os
import sys
from pathlib import Path

# Each part of the recipe, in the order it appears in the entry.
# The wording is the entry: changing any of these changes the bowl.
PARTS = {
    "title": "COCONUT CURRY NOODLES \u2014 ONE PACK",
    "base": "1 pack instant noodles + 500ml water.",
    "boost": (
        "BOOST: 1 tbsp red curry paste, 80ml coconut milk, 1 tsp fish sauce, "
        "1 tsp sugar, 1/2 lime, juiced."
    ),
    "protein": "PROTEIN: 80g prawns, 1 tsp soy sauce.",
    "veg": "VEG: 50g green beans, 40g shredded carrot.",
    "egg": "EGG: 1 egg, jammy, 6.5 min.",
    "top": "TOP: crispy coconut-tempeh crumble (step 2), 1 spring onion.",
    "cook": (
        "COOK: 1) Boil water on high; egg 6.5 min, ice bath, halve. "
        "2) Fry 40g crumbled tempeh + 1 tbsp desiccated coconut, 1 tsp oil, "
        "medium, 3 min till golden; set aside. "
        "3) Same pot: noodles, sachet, prawns, beans, carrot, high, 2.5 min. "
        "4) Off heat, stir in paste, coconut milk, fish sauce, sugar, lime. "
        "5) Bowl; top egg, crumble, spring onion."
    ),
    "variations": (
        "VARIATIONS: (1) Chicken: 80g chicken thigh, 3 min, for prawns. "
        "(2) Veggie: 100g mushrooms + extra tempeh for prawns."
    ),
    "tips": (
        "TIPS: 1) Cook noodles 30 sec under packet time; they finish in broth. "
        "2) Add coconut milk off heat so it stays silky, never splits. "
        "3) Scatter crumble at the table so it stays crunchy, never soggy."
    ),
}

ORDER = ["title", "base", "boost", "protein", "veg", "egg", "top", "cook", "variations", "tips"]


def build_entry() -> str:
    return "\n".join(PARTS[key] for key in ORDER)


ENTRY = build_entry()


def resolve_output() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))


def main() -> None:
    # Gate (RULES.txt): the entry must be UTF-8 text of 1-1000 characters.
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError(f"entry must be 1-1000 characters, got {len(ENTRY)}")
    out_path = resolve_output()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY, encoding="utf-8")
    # Read-back self-check: the written file must match the entry exactly.
    if out_path.read_text(encoding="utf-8") != ENTRY:
        raise ValueError("entry.txt read-back mismatch")
    print(f"wrote {out_path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
