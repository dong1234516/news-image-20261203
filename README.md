![make.fun badge](https://make.fun/badge/news-image-20261203.svg)
![make.fun rank badge](https://make.fun/badge/news-image-20261203/dong1234516/news-image-20261203/rank.svg)
![make.fun reward badge](https://make.fun/badge/news-image-20261203/dong1234516/news-image-20261203/reward.svg)

# One Day of World News — Thursday 3 December 2026

A single front-page image that sums up the world's news of Thursday
3 December 2026, built for the [make.fun bounty "Sum up 3 December's
world news in one image"](https://make.fun/bounty/news-image-20261203)
on [make.fun](https://make.fun).

The page leads with the date, then covers six stories from that day:
the Russian strikes on Ukraine, Warren Buffett's death at 96, the US
Senate's unanimous Epstein files vote, the NATO war warning, Xi
Jinping's meeting with Kim Jong Un in Beijing, and Nvidia's CEO being
questioned by Congress over chips reaching China.

## Files

- `entry.png` — the finished front page, 1024x1024, under 1 MiB
- `main.py` — the program that publishes the image
- `LICENSE` — MIT license
- `.makefun/owner.json` — the entrant's wallet address

## How it runs

The program uses only the Python standard library and needs no
network. It copies the bundled `entry.png` to the output directory:

```bash
MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

It writes `/output/entry.png` and exits with 1 if the image is
missing or over the 1 MiB limit. Running it twice produces
byte-identical output.
