# The World in One Picture — 27 November 2026

[![rank](https://make.fun/badge/news-image-20261127/UltraViewer/world-in-one-picture-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/UltraViewer/world-in-one-picture-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)
[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)

A newspaper front page summing up Friday 27 November 2026 in one image,
built for the [make.fun](https://make.fun/bounty/news-image-20261127)
news-image-20261127 competition.

## The day

- **Hero — Second ship disabled:** US forces disabled a second merchant
  ship, a Palau-flagged vessel in the Gulf of Oman, trying to breach the
  blockade of Iranian ports on day 16 of the standoff. Houthis hit Saudi
  Aramco's Jazan refinery on Thursday, killing one Nepali worker.
- **Europe — No deal:** EU leaders ended their summit with no agreement on
  the 2028–2034 budget or the extra €45bn loan for Ukraine after 12+ hours
  in Brussels. 24 states backed the loan for 2027; a final decision waits
  until December.
- **Ukraine — 155 drones:** Russia launched 155 drones overnight, including
  83 jet-powered Shaheds; air defences downed 110. Strikes hit 27 locations;
  one man was killed in Zaporizhzhia. Estonia scrambled NATO jets.
- **Cyber — Air Force cloud breached:** hackers breached the US Air Force's
  Cloud One computing platform, Reuters reported.
- **In brief:** Spain's snap election, Congo Ebola at 12,021 cases, US
  Thanksgiving storms, Kim Jong Un's nuclear-factory tour, New Zealand's
  one-seat-short coalition, Kenya's cult-leader conviction, Gaza, Trump's
  GDP-figures claim, and the markets.

All figures were verified against Reuters, AP, BBC and other wire reports;
nothing in the image is invented. The entry is deterministic: rendering
twice produces byte-identical PNGs.

## How it works

`compose.py` draws the front page with PIL (Liberation fonts only) and
writes `entry.png` (1024×1024, deterministic — two runs produce identical
bytes). `main.py` is a self-contained standard-library copier: it validates
the PNG next to it and copies it to `MAKEFUN_OUTPUT_DIR`.

```sh
python3 compose.py
python3 -P -s main.py
```

## License

MIT — see `LICENSE`.
