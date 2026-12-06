# The World in One Day — Sunday 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/mengyf1005-hash/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/mengyf1005-hash/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)


A single 1024×1024 editorial image summing up Sunday 6 December 2026,
for the make.fun competition `news-image-20261206`.

## The image (v4 — six stories + a round-up strip)

`entry.png` (1024×1024, 713,230 bytes) is a newspaper front page
under the masthead **THE WORLD IN ONE DAY — SUNDAY 6 DECEMBER
2026**, laid out as a 3×2 grid of **six** story panels — each story
with its OWN small illustration on top, headline and short caption
below — plus a full-width **ALSO TODAY** round-up strip at the
bottom (the user asked for six main stories, each with its own
picture, and the round-up as a strip below, like v3's bottom-right
panel but full-width). There is NO single large hero image. All
text is typeset (no AI-rendered text), so every headline is spelled
correctly and legible at full size. All six illustrations are
original AI-generated paintings; no copyrighted photographs are
used.

v4 replaces v3 (kept as `entry-v3-grid.png`, five stories + a
bottom-right round-up panel), v2 (kept as `entry-v2-hero.png`, one
big Europa Clipper picture) and v1 (kept as `entry-v1-war.png`, all
war and bad news). The sixth story in v4 is the one serious / hard
news item the user asked for — the first U.S. military execution
since 1961 — kept factual and not graphic, with a sober
illustration (flag at half-staff over an empty parade ground at
dawn, courthouse in the mist; no people, no violence).

## The stories (all verified against news reports dated 6 December 2026)

1. **Space — Europa, here we come.** NASA's Europa Clipper buzzed
   past Earth on its way to Jupiter and its icy moon Europa, using
   Earth's gravity to speed on toward the Jovian system.
2. **Science — a living computer.** Scientists at Princeton
   University built a computer using tens of thousands of living
   brain cells, combined with a three-dimensional electronic mesh,
   showing how biological neurons could make AI computing far more
   energy-efficient. Published in *Nature Electronics*.
3. **Health — AI takes on cancer.** Google DeepMind's CellGemma, a
   new AI model released under the free Apache 2.0 licence, predicts
   how human cells respond to drugs and genetic changes. Trained on
   more than 564 million cellular states, it ran over a million
   virtual experiments across nearly 20,000 genes and 15,000 drugs,
   including work pointing at thyroid-cancer treatments.
4. **Climate — wind passes 51 GW.** China's installed offshore wind
   capacity reached 51.27 GW by the end of October 2026 — more than
   half the global total, world leader for the fifth year running.
5. **Sport — a Sunday of comebacks.** Barcelona beat Celta Vigo 4-1
   (Raphinha brace) to widen their lead at the top of La Liga, and
   Italy beat Spain to win a fourth Davis Cup title in a row.
6. **Justice — first execution since 1961.** Former Maj. Nidal
   Hasan, who killed 13 people at Fort Hood in 2009, was executed
   by a 13-member military firing squad in Texas — the first U.S.
   military execution since 1961.
7. **Also today (strip).** Henna was recognised by UNESCO as
   Intangible Cultural Heritage; thousands celebrated the
   Traditional Khmer Wedding's UNESCO listing in Phnom Penh; ISRO's
   NVS-03 navigation satellite restored India's NavIC service;
   Joaquin Niemann won the Australian Open in a play-off with Ryo
   Hisatsune at Kingston Heath, Melbourne; and Canada beat Jamaica
   3-1 to win a third Concacaf W Championship title in Houston.

## Sources

- Newsmriti / The Indian Express, NDTV, BBC et al., "School Assembly
  News Headlines, 6 December 2026" — Europa Clipper, Barcelona 4-1
  (https://srihayavadhana.com/newsmriti/school-assembly/)
- The Good News Brief, "Good News This Week: Verified Positive
  Stories" — offshore wind 51.27 GW, p-wave magnetism, FDA xDRIVE
  (https://thegoodnewsbrief.com/good-news-this-week)
- bdnews24 / ScienceDaily, "Princeton scientists integrate living
  neurons into a computer for energy-efficient AI", 6 Dec 2026
  (https://bdnews24.com/science/rgqgjmhbeo)
- The Hans India, "MyVoice: Views of our readers 6th December 2026"
  — CellGemma (https://www.thehansindia.com/my-voice/myvoice-views-of-our-readers-6th-december-2026-1148867)
- Horizon, The Hindu, Apprised, 6 Dec 2026 — Fort Hood: former Maj.
  Nidal Hasan executed by a 13-member military firing squad in
  Texas, the first U.S. military execution since 1961
- StudMentor, "News Headlines for School Assembly – 07 December
  2026" — ISRO NVS-03 / NavIC, Gaia star map
  (https://studmentor.in/news-headlines-for-school-assembly-07-december-2026/)
- Telangana Today, "Premier League: Chelsea thrash 10-man Liverpool,
  Man Utd beat Coventry", 6 Dec 2026
  (https://telanganatoday.com/premier-league-chelsea-thrash-10-man-liverpool-man-utd-beat-coventry)
- News18, "Inter Milan Make Super Comeback … Napoli Lose Again",
  6 Dec 2026 — Italy's 4th Davis Cup in a row
  (https://www.news18.com/sports/football/inter-milan-make-super-comeback-to-play-4-4-draw-napoli-lose-again-in-serie-a-ws-l-10454730.html)
- The Daily Jagran, "Today's School Assembly News Headline
  December 6, 2026" — Henna / UNESCO, KL Rahul, Gukesh
  (https://www.thedailyjagran.com/education/news/todays-school-assembly-news-headline-december-6-2026-check-top-national-international-and-sports-news-here-10338793)
- The Bright Herald, "A Better View of the World" — Khmer Wedding
  UNESCO celebration, Canada 3-1 Jamaica
  (https://www.thebrightherald.com/)

## How it is built

- `compose.py` — builds `entry.png` from the six per-story AI
  illustrations with PIL typesetting (cover-cropped to 314×170 per
  panel, headlines auto-fit to the panel width, captions wrapped to
  two lines):
  - `media-generation-europa-clipper-earth-flyby-*.webp` — space
  - `media-generation-living-neurons-computer-*.webp` — science
  - `media-generation-cellgemma-cancer-ai-*.webp` — health
  - `media-generation-offshore-wind-sunrise-*.webp` — climate
  - `media-generation-sport-comebacks-*.webp` — sport
  - `media-generation-fort-hood-sober-*.webp` — justice (new in v4)
  (all kept in the repo as the illustration sources).
- `main.py` — the competition program. It copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`).
  No network, no randomness, no re-encoding: two runs write
  byte-identical files.
- `entry-v3-grid.png` — the superseded v3 front page (five stories +
  a bottom-right round-up panel); `entry-v2-hero.png` — v2 (one big
  hero image); `entry-v1-war.png` — v1 (all war). None of them is
  used by `main.py`.

## Test

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
cmp /tmp/out1/entry.png /tmp/out2/entry.png   # identical
python3 -c "from PIL import Image; im=Image.open('entry.png'); print(im.size)"
# (1024, 1024)
```

## License

MIT — see `LICENSE`.
