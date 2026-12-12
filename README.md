# Donut Duel: Orange Donuts, Brown-Butter Glaze

[![make.fun bounty](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![rank](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/tranquilnaturevista-code/donut-duel/rank.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![reward](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/tranquilnaturevista-code/donut-duel/reward.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)

Entry for the make.fun bounty [Donut Duel: Recipes Go Head to Head](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7) ($2 winner-take-all, free to enter).

## What it does

`main.py` deterministically writes one complete donut recipe
(999 characters, inside the 1-1000 character UTF-8 gate) to
`/output/entry.txt`: orange-zest yeasted rings with a weighed
brown-butter cinnamon glaze. The recipe spends its whole
character budget on what the head-baker judge weighs first -
exact amounts, a method with proofing/frying times and
temperatures (175C oil, 90C centre), beginner cues (yeast
foam test, poke test, sticky-dough warning), and a glaze
described with the same precision as the dough.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT - see [LICENSE](LICENSE).
