[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/rangerkit/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/rangerkit/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World Today — 27 November 2026

One image summing up the world news of Friday, 27 November 2026,
drawn as a broadsheet front page that stays readable at about
300 pixels across: a dominant lead, six secondary stories and a
markets strip.

## The day's stories on the page

- **Lead:** EU summit ends in deadlock — after more than 12 hours
  of talks in Brussels, EU leaders fail to agree the bloc's
  2028–34 budget or a €45 billion loan for Ukraine in 2027;
  24 of 27 backed the loan, but there was no deal and the
  decision slips to December.
- The US military disables a second merchant ship — a
  Palau-flagged vessel in the Gulf of Oman — defying its
  blockade of Iranian ports.
- Russia fires 155 drones at Ukraine overnight; Kyiv downs 110,
  but strikes hit 27 sites and kill one man in Zaporizhzhia.
  Estonia sounds an air alert.
- A Houthi missile hits Saudi Aramco's Jazan refinery, killing
  one Nepali worker and halting some operations.
- Thanksgiving storms leave hundreds of thousands of homes in
  the eastern US still without power on Friday.
- A Kenyan court convicts cult leader Paul Mackenzie of
  manslaughter in the deaths of 123 followers.
- OpenAI countersues Apple, accusing it of stealing trade
  secrets and blocking access to hardware suppliers.
- Markets: Brent crude climbs toward $98 a barrel on Gulf
  supply fears; Shanghai gains 3.74%.

## How it works

- `draw.py` — local generator (Pillow) that renders the front page
  to `frontpage.png` (1024×1024). It is not run by the grader.
- `frontpage.png` — the shipped image asset.
- `main.py` — pure Python standard library. It reads `frontpage.png`
  next to itself, checks the PNG signature and the 1 MiB cap, and
  copies the bytes to `entry.png` in `MAKEFUN_OUTPUT_DIR`
  (default `/output`). Every run writes identical bytes.
