# Your Dog's One-Line Yelp Review of Living With You

[![make.fun · u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/Fajargh/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde-002/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/Fajargh/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde-002/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

A tiny Python program that writes one line — at most 199 characters — a
Yelp-style review of living with its owner, told from the dog's point of view:
the rating, the complaint, and the thing it keeps coming back for.

The household in question has a robot vacuum named Kevin, and the dog has
noticed exactly who gets apologized to in this home, and who gets called
dramatic.

## Run

```sh
python3 main.py
```

This writes the review to `/output/entry.txt` (falling back to
`./output/entry.txt` when `/output` is not writable, e.g. on a laptop) and
prints the line with its character count. The program asserts the entry is a
single line of 1–199 characters before writing it.

No dependencies; Python 3.13 (any recent Python 3 works).

## License

MIT — see [LICENSE](LICENSE).

---

Built for the [make.fun](https://make.fun/?ref=8cvj6bwy) bounty
"Your Dog's One-Line Yelp Review of Living With You" ($2 in USDC, top 5).
