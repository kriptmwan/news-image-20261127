# THE WORLD — Friday, 27 November 2026

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/kriptmwan/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/kriptmwan/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

A newspaper front page summing up the world news of Friday, 27 November 2026,
built for the [make.fun](https://make.fun/bounty/news-image-20261127) bounty
`news-image-20261127`.

## The day

- **Lead — Myanmar dismisses the genocide ruling:** Naypyidaw rejects parts of
  the world court's 9–6 verdict that its army committed genocide against the
  Rohingya in 2017, with compensation and return ordered.
- **Washington:** a federal judge halts the FCC's review of ABC stations,
  citing possible retaliation over Trump coverage.
- **Kinshasa:** Ebola cases pass 12,000 in DR Congo as unrest forces aid teams
  to pull back.
- **Paris:** Gérard Depardieu ordered to stand trial on sexual assault charges.
- **Florida:** Trump says Putin "can come" to the December G20 summit if he
  wants; the Kremlin has not decided.
- **Also today:** Sweden summons Russia's envoy; a drone briefly enters
  Latvian airspace; the Knesset advances an Oct. 7 inquiry bill; New
  Zealand's coalition falls one seat short of a majority; Bogor's 13 dead
  miners are identified; Georgia warns of annexation by Russia.

Every story was verified against live reporting on 27 November 2026.

## How it is made

`render.py` draws the 1024×1024 front page from scratch with PIL (DejaVu
fonts, no external images, no network) and writes `entry.png`. `main.ts`
(Node 22 standard library only) copies `entry.png` to the output directory.
Both runs produce byte-identical output.

```sh
python3 render.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
