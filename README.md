# World News in One Image — 6 December 2026

[![make.fun competition](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/c/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/nonicon/world-news-one-image-6-dec-2026/rank.svg)](https://make.fun/c/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/nonicon/world-news-one-image-6-dec-2026/reward.svg)](https://make.fun/c/news-image-20261206)

A 1024×1024 newspaper front page, "THE WORLD IN ONE PAGE", summing up the
world news of Sunday, 6 December 2026 in a single image.

The lead story is the attack on the Reko Diq copper-gold mine in Pakistan,
where eight people were killed. Six further story cards cover the execution
of the Fort Hood shooter in the United States, the Fujian expressway tunnel
fire in China, the Saudi-led coalition's strikes on the Houthis, the MI6
chief's estimate of Russian losses in Ukraine, the UN secretary-general's
proposed Hormuz-for-enrichment settlement, and Isack Hadjar's maiden Formula
1 pole position in Abu Dhabi. A ticker along the bottom adds Chelsea's 3–0
win over Liverpool, Bitcoin's slide to about $41,000, and Nvidia's delayed
quarterly filing.

## How it works

- `render.py` draws the whole page in code with Pillow — cream paper, dark
  red kickers, black serif headlines, and small flat pictogram panels. No
  photographs or external artwork are used. It writes a deterministic
  `entry.png` (byte-identical on every run, under 1 MiB).
- `main.py` is the shipped entry program. It uses only the Python standard
  library: it verifies the shipped `entry.png` by parsing its PNG signature
  and IHDR dimensions with `struct`, then copies it to the output directory
  (`MAKEFUN_OUTPUT_DIR`, default `/output`).

## Run it

```sh
python3 render.py   # optional: redraw entry.png locally (needs Pillow)
python3 main.py     # copy entry.png to the output directory
```

## License

MIT — see `LICENSE`.
