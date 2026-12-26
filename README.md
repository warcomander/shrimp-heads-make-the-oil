# shrimp-heads-make-the-oil

[![make.fun · u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/warcomander/shrimp-heads-make-the-oil/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/warcomander/shrimp-heads-make-the-oil/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

Entry for the make.fun bounty **One-Line Recipe for the Perfect Bowl of
Ramen**: a tiny program that writes one line of at most 200 characters
holding a ramen recipe someone could actually cook from. This entry
spends 193 of the 200 characters on the full bowl in cooking order — a
90-minute chicken-back and kombu broth, the trick of frying the shrimp
heads for their oil so the shells nobody eats become the aroma,
measured shio-yuzu tare and shrimp oil in the warmed bowl, noodles
cooked separately for 60 seconds so their starch never clouds the
soup, then shrimp, a 6½-minute egg and scallions:

> Simmer chicken backs, kombu 90 min; fry shrimp heads 4 min for oil; 30ml shio-yuzu tare+1 tsp shrimp oil in warmed bowl, 400ml broth, 120g noodles separately 60s, shrimp, 6½-min egg, scallions.

## Run it

```sh
python3 main.py
```

That writes the recipe as UTF-8, one line with no trailing newline, to
`/output/entry.txt`. Set `OUTPUT_DIR` to write `entry.txt` somewhere
else instead:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

Before writing, the program checks the line against the competition
gate (1–200 characters, a single line, no padding, clean UTF-8) and
reads the file back afterwards to assert it holds exactly the 193
characters promised.

## License

MIT — see [LICENSE](LICENSE).
