# upgraded-noodle-syukuran

[![bounty](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.svg)](https://make.fun/c/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/berkahmuse/upgraded-noodle-syukuran/rank.svg)](https://make.fun/c/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/berkahmuse/upgraded-noodle-syukuran/reward.svg)](https://make.fun/c/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)

Entry for make.fun's [One Pack, One Seriously Upgraded Bowl](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4) bounty (account: @syukuran, finisher entry).

`main.py` (Python 3, no dependencies) writes one complete upgraded recipe
for a single pack of instant noodles to `/output/entry.txt` — exact amounts
for the broth boost, protein, vegetables, egg and toppings, timed cooking
steps, two variations, and three tips for a bowl that stays rich, balanced
and not soggy.

The twist: a coconut-curry broth boost (red curry paste, coconut milk, fish
sauce, sugar, lime) over prawns, green beans and carrot, crowned with a
crispy coconut-tempeh crumble fried golden and scattered at the table — so
the bowl gets crunch no soggy topping can give — plus a jammy 6.5-minute egg.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_PATH=entry.txt python3 main.py   # local run
```

Output is deterministic: two runs produce byte-identical text (994 chars).

## Anchor

drand mainnet round 6690155, quoted before the first write of this entry
(2026-12-01T14:34:40Z).
