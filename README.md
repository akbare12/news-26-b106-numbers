# news-26-b106-numbers

[![news-26-b106-numbers](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b106-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b106-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image that sums up the world's news of **Thursday 26 November 2026**
— 50 stories across 10 regions, in layout V102: masthead, timeline strip,
three-column heroes, a 2×5 card grid, ALSO (37 more stories) beside a
world map, and a footer DATE CHECK.

## Heroes

1. **Macy's 100th Thanksgiving Parade postponed by the storm** — the first
   weather postponement in the parade's history; gusts to 60 mph, back
   Saturday 28 Nov at 08:30 ET. Tag: [C].
2. **IRGC claims 2 tankers hit by mines in Hormuz** — a supertanker
   carrying 2 million barrels; UKMTO also logged a blast near a tanker
   off Dubai. Tag: [CL] (claim, not independently verified).
3. **Global markets rebound as the tariff salvo lands soft** — STOXX +1.6%,
   14 partners, China 20%. Tag: [C].

Every card and every ALSO item also carries a literal [C], [R] or [CL]
tag. Items about 25 Nov events carry [CL] plus the words "25 Nov".
Bogor (13 dead, 13 missing — the 26 Nov figures) is a card.

## DATE CHECK

Stories deliberately excluded because they are not 26 Nov news — COP31
(failed 22 Nov), Shenzhou-24 (25 Nov), the Cairo tanker blast (25 Nov),
the Cartagena hostages (25 Nov), the Australia–Solomon pact (25 Nov),
UK energy +26% (25 Nov), the Huawei verdict (24 Nov) — are listed in
the footer DATE CHECK, not presented as 26 Nov news.

## How it is built

- `gen.py` (Pillow) renders `entry.png` at build time, 1024×1024.
- `main.py` is standard-library only: it copies the committed
  `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` for the grader.
- Every text box is asserted inside its panel before the image is saved.

## Repo

Owner: akbare12 / news-26-b106-numbers. License: MIT. Wallet (owner):
BFJ7yNgwq25qdkgo2Fiy65RyHdB5th1aU1QeNXfNvb4S — see `owner.json`.
