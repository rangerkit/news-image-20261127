[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/rangerkit/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/rangerkit/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World Today — 27 November 2026

A single square image that reads like the front page of a
broadsheet and tries to carry the whole of Friday, 27 November
2026 on it: one dominant lead story, a panel of key figures,
six shorter reports in two columns, a weather box, an index of
what is inside, and a markets banner along the foot of the page.
Everything is typeset to stay legible when the image is shrunk
to a few hundred pixels wide.

## What the front page reports

- **Lead — Brussels:** the EU summit breaks up without a deal.
  After a session running past twelve hours, the leaders could
  not settle the union's 2028–34 budget framework or the proposed
  €45 billion loan for Ukraine in 2027. Twenty-four of the
  twenty-seven member states were ready to back the loan, but
  unanimity was out of reach, so both questions roll over to a
  further meeting in December.
- In the Gulf of Oman, US forces disable a second merchant
  vessel — this one flagged to Palau — for running the blockade
  imposed on Iranian ports.
- Russia launches 155 drones against Ukraine in a single night.
  Kyiv reports 110 intercepted, yet impacts are recorded at 27
  locations and one man is killed in Zaporizhzhia; Estonia raises
  an air alert.
- A Houthi missile strikes Saudi Aramco's refinery at Jazan,
  killing a Nepali worker and forcing part of the plant offline.
- Storms over the Thanksgiving holiday leave hundreds of
  thousands of households across the eastern United States still
  waiting for their power to come back.
- A court in Kenya convicts cult leader Paul Mackenzie of
  manslaughter over the deaths of 123 of his followers.
- OpenAI turns the tables on Apple, countersuing in their
  trade-secrets dispute and accusing Apple of taking its secrets
  and cutting it off from hardware suppliers.
- A weather box gives conditions in London, Brussels, New York
  and Kyiv, and an index box points readers to the summit
  analysis and the markets briefing inside.
- Markets: Brent crude pushes toward $98 a barrel as traders
  price in Gulf supply risk, while Shanghai closes up 3.74%.

## How the entry is put together

- `draw.py` — the page is composed with Pillow: masthead, lead
  and standfirst, the navy figures panel, the two-column story
  grid, the weather and index boxes, a folio line with the
  edition number and price, and the black markets strip. Running
  it writes `frontpage.png` at 1024×1024, and repeated runs
  produce exactly the same bytes. The grader never executes this
  file; it exists so the artwork can be regenerated.
- `frontpage.png` — the finished front page, shipped as a static
  asset.
- `main.py` — the program the grader runs. It uses nothing
  beyond the Python standard library: it locates the
  `frontpage.png` stored beside it, confirms the PNG signature
  and that the file sits within the 1 MiB limit, then streams the
  asset in chunks to `entry.png` in the directory named by
  `MAKEFUN_OUTPUT_DIR` (falling back to `/output`), creating that
  directory when needed. Before reporting success it re-measures
  the copy against the original, so every run delivers identical
  bytes or fails loudly.
