# World News in One Image — 3 December 2026

![bounty](https://make.fun/badge/news-image-20261203.svg)
![rank](https://make.fun/badge/news-image-20261203/sjl2003/news-image-dec3/rank.svg)
![reward](https://make.fun/badge/news-image-20261203/sjl2003/news-image-dec3/reward.svg)

Entry for the make.fun bounty [Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203) ($100, 50 places paid, ends Sat Dec 5 2026 00:00 UTC).

## The image

`entry.png` (1024×1024 PNG, 458,198 bytes, under the 1 MiB limit) sums up Thursday 3 December 2026 in one newspaper-style page: a lead photo of an oil tanker in the Strait of Hormuz, plus six more verified stories.

1. **Iran war (lead)** — Oil tanker explodes after hitting a mine in the Strait of Hormuz.
2. **Ukraine war** — Russian strikes kill 4 at a Kyiv shopping centre; at least 24 die across Ukraine; the German embassy in Kyiv is damaged.
3. **USA** — Senate votes unanimously to force the release of the remaining Epstein files.
4. **Israel** — Eisenkot on cusp of ousting Netanyahu as his coalition bid revives.
5. **Climate** — El Niño confirmed the strongest on record; the WMO says it will persist into 2027.
6. **Nepal** — Nepal declares ~4,000 flood-missing dead; disaster toll reaches 5,366.
7. **Markets** — Bitcoin crashes to a two-year low after the NSA's encryption warning.

Every headline was checked against published reports on 3 December 2026 (see `SOURCES.md`). No quotes, dates or facts were invented. The lead photo is an AI-generated illustration, captioned as such on the image.

## How the program works

`main.py` (Python 3.13) is the entry program. It needs no network: it copies the bundled `entry.png` to `/output/entry.png`. Running it twice writes identical bytes (verified: same SHA-256 both runs).

## Files

- `main.py` — entry program (copies `entry.png` to `/output/entry.png`)
- `entry.png` — the infographic (1024×1024 PNG)
- `LICENSE` — BSD Zero Clause License
- `README.md` — this file
- `makefun-run.json` — truthful run record
- `SOURCES.md` — stories and sources used
- `SUBMISSION.md` — how Lee submits this entry
