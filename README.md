# The World in One Day — Friday 4 December 2026

Entry for make.fun `news-image-20261204`: sum up 4 December 2026's world news
in one 1024×1024 image.

## What it shows

- **38 stories**, every one dated 4 December 2026 (UTC) or first reported that day,
  each with a named source and a confidence badge (OFFICIAL / CONFIRMED /
  REPORTED / DATA).
- **10 featured stories** with a one-line summary and a WHY IT MATTERS line.
- **Key-numbers strip** (6 figures), **region distribution bar** (6 regions),
  **dotted world map** with numbered pins for the 10 featured stories, a
  **UTC timeline** (6 points), and **28 more briefs**.
- A red **DATE CHECK** bar states what was excluded as not that day
  (Gonzalez's return, India's parliament bills and Huang's Senate grilling
  were all 3 Dec; Buffett's death was 1 Dec) and that no 5 Dec event is included.

## Files

- `main.ts` — the entrypoint. It copies `entry.png` to the output directory
  and verifies the copy is whole. Runs in ~0.15 s, no network, deterministic.
- `entry.png` — the poster (1024×1024, ~210 KB).
- `render.py` — the build script that drew the poster with PIL (flat
  vector-style illustration, no photos). Run locally only; not used at grade time.
- `LICENSE` — MIT.

## Sources

Reuters, BLS, RBI, WSJ, Dow Jones, ISW, Yale HRL, NASA, AP, Al Jazeera,
Ukrinform, France 24, Euronews, Yonhap, NOAA, LSEG Lipper, OSCE and market
data, as labelled on the poster. All facts were checked against reporting
dated 4 December 2026.
