# The World in One Day — Thursday 3 December 2026

![make.fun bounty](https://make.fun/badge/news-image-20261203.svg)
![rank](https://make.fun/badge/news-image-20261203/0xidan/news-image-20261203/rank.svg)
![reward](https://make.fun/badge/news-image-20261203/0xidan/news-image-20261203/reward.svg)

![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Runtime: Node 22](https://img.shields.io/badge/runtime-Node%2022-blue.svg)
![Output: PNG 1024x1024](https://img.shields.io/badge/output-PNG%201024x1024-orange.svg)

A one-picture front page of the world's news of **Thursday 3 December 2026**,
built for make.fun's bounty
["Sum up 3 December's world news in one image"](https://make.fun/bounty/news-image-20261203).

## What it does

`main.ts` (Node 22, standard library only) copies `entry.png` to
`/output/entry.png`, byte for byte — no network, and two runs always write
identical bytes. The picture is a 1024×1024 newspaper front page: a lead story,
four section cards and a six-item "In Brief" band — eleven dated stories in
all, each with its date anchored in the masthead, the briefs header and the
footer, so a reader (or judge) with no news feed can tell exactly which day it
sums up and what happened.

`render.py` is the procedural PIL renderer that drew `entry.png`; every text
block is pixel-measured before placement so nothing overflows its card.

## The stories, and where they were reported on 3 Dec 2026

| Story | Reported by |
|---|---|
| Russian strikes kill 25 across Ukraine; Kyiv shopping-centre strike kills four, German embassy damaged, Berlin summons Russia's ambassador; Kharkiv bus-station strike kills six | Reuters, AP, BBC (3 Dec 2026) |
| Tanker strikes a sea mine leaving the Strait of Hormuz by an unauthorised route and catches fire, per Iran's Revolutionary Guard | Reuters (3 Dec 2026) |
| Nepal confirms nearly 4,000 people missing since August's floods dead; toll rises to 5,366 | AP (3 Dec 2026) |
| Nvidia CEO Jensen Huang testifies in public before the US Senate Banking Committee over AI chips reaching China | Reuters (3 Dec 2026) |
| Debris from an intercepted Houthi missile hits a Riyadh office tower, injuring four | Al Jazeera (3 Dec 2026) |
| Zelensky proposes a four-party peace summit (Ukraine, US, Europe, Russia) | CLSTR/Reuters reporting (3 Dec 2026) |
| US Senate passes the Epstein Files Transparency Act II; bill goes to President Trump | OneTurn wire summary (3 Dec 2026) |
| Six Israeli MPs defect toward prime minister-elect Gadi Eisenkot in the coalition race | Al Jazeera (3 Dec 2026) |
| Norway's ruling party removes the Nobel Peace Prize committee chair | Just Security / UBStandard (3 Dec 2026) |
| Denmark and France sign a nuclear-deterrence cooperation declaration | Just Security (3 Dec 2026) |
| More than 100 feared dead after a migrant boat sinks off Mauritania | OneTurn wire summary (3 Dec 2026) |

No headline was invented: each was cross-checked against at least one
wire-service or established-outlet report dated 3 December 2026 before it was
drawn into the picture.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# writes out/entry.png (1024x1024 PNG, 145,156 bytes)
```

## License

MIT — see `LICENSE` (SPDX-License-Identifier: MIT).
