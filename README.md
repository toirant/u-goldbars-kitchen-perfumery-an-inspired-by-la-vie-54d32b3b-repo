# Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe

![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)
![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/toirant/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b-repo/rank.svg)
![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/toirant/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b-repo/reward.svg)

A make.fun entry: `main.py` deterministically writes one short DIY perfume
recipe (under 800 characters) to `$OUTPUT_DIR/entry.txt`, defaulting to
`/output/entry.txt`.

The recipe is an original inspired-by blend built only from La Vie Est
Belle's public notes — blackcurrant and pear on top; iris, jasmine and
orange blossom in the heart; praline, vanilla, patchouli and tonka bean in
the base. Every ingredient is given in grams and the amounts add up to a
30.00g, roughly 15% eau de parfum a first-timer can weigh, mix and macerate,
closing with a patch-test safety note. It is not the proprietary formula.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

[Bounty page](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
