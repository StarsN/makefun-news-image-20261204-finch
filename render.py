#!/usr/bin/env python3
"""Render the news-image-20261204 poster (1024x1024 PNG) with PIL.
Vector-style flat illustration: no photos. All facts dated 4 Dec 2026 (UTC)
or first reported that day, each with a named source.
Run: python3 render.py  -> writes entry.png next to this script (and into repo)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
NAVY = (20, 33, 61)
NAVY2 = (28, 48, 88)
RED = (193, 39, 45)
TEAL = (14, 124, 123)
GOLD = (217, 164, 65)
INK = (30, 34, 42)
MUTED = (90, 100, 114)
LIGHT = (255, 255, 255)
CARD = (255, 255, 255)
LINE = (203, 209, 216)
GREEN = (31, 122, 58)
AMBER = (176, 120, 10)
BLUE = (29, 84, 160)
DOT = (154, 165, 177)

FD = "/usr/share/fonts/truetype/dejavu"


def F(bold=False, size=12):
    return ImageFont.truetype(
        os.path.join(FD, "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), size)


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
MX = 28  # margin

# ---------------- header ----------------
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((MX, 16), "THE WORLD IN ONE DAY", font=F(True, 40), fill=LIGHT)
d.text((MX, 66), "FRIDAY  4  DECEMBER  2026", font=F(True, 20), fill=GOLD)
d.text((MX, 94), "38 STORIES  ·  6 REGIONS  ·  9 FIELDS  ·  EVERY STORY DATED 4 DEC 2026",
       font=F(False, 12), fill=(200, 208, 220))
d.rectangle([W - 218, 20, W - 28, 96], outline=GOLD, width=2)
d.text((W - 208, 28), "THE DAY'S", font=F(True, 13), fill=(200, 208, 220))
d.text((W - 208, 46), "NEWS,", font=F(True, 13), fill=LIGHT)
d.text((W - 208, 64), "ONE IMAGE", font=F(True, 13), fill=LIGHT)

# ---------------- key numbers strip ----------------
KEY = [
    ("-6,000", "US jobs lost in Nov\nvs +85,000 expected"),
    ("$50,000", "Bitcoin falls below\nfirst time since Aug 2024"),
    ("$100bn", "TSMC's extra US\ninvestment, in Arizona"),
    ("6.00%", "India repo rate after\n50bp hike, biggest since 2022"),
    ("38,601", "Ukrainian children\nforcibly deported — Yale"),
    ("11,000", "FTSE 100 tops\n11,000 for the first time"),
]
y0, bh, bw, gap = 130, 66, 156, 8
for i, (num, cap) in enumerate(KEY):
    x = MX + i * (bw + gap)
    d.rounded_rectangle([x, y0, x + bw, y0 + bh], radius=6, fill=CARD, outline=LINE)
    d.text((x + 10, y0 + 6), num, font=F(True, 19), fill=RED)
    for j, ln in enumerate(cap.split("\n")):
        d.text((x + 10, y0 + 30 + j * 13), ln, font=F(False, 10), fill=INK)
d.text((MX, y0 + bh + 6), "KEY NUMBERS — as reported on 4 Dec 2026",
       font=F(True, 10), fill=MUTED)

# ---------------- region distribution ----------------
REGIONS = [
    ("Europe", 14, TEAL),
    ("Asia–Pacific", 9, (90, 110, 160)),
    ("Global", 6, GOLD),
    ("North America", 4, NAVY2),
    ("Middle East", 4, RED),
    ("Africa", 1, (120, 140, 120)),
]
ry = 226
d.text((MX, ry), "WHERE THE NEWS CAME FROM — Europe 14 · Asia–Pacific 9 · Global 6 · North America 4 · Middle East 4 · Africa 1",
       font=F(True, 11), fill=NAVY)
bar_x, bar_y, bar_w, bar_h = MX, ry + 18, 968, 16
cx = bar_x
for name, n, col in REGIONS:
    seg = bar_w * n / 38
    d.rectangle([cx, bar_y, cx + seg - 1, bar_y + bar_h], fill=col)
    if seg >= 90:
        lab = f"{name} {n}"
        d.text((cx + 6, bar_y + 3), lab, font=F(True, 9), fill=LIGHT)
    cx += seg

# ---------------- featured 10 ----------------
# (num, tag, headline, summary, why, source, badge, badge_colour)
FEAT = [
    (1, "US JOBS", "US sheds 6,000 jobs; jobless rate falls to 4.0%",
     "BLS: payrolls fell in Nov vs +85,000 expected; rate lowest since Jan 2025.",
     "A weak jobs print days before the Fed meets.",
     "BLS", "OFFICIAL", BLUE),
    (2, "AI SELLOFF", "OpenAI revenue miss sinks AI stocks worldwide",
     "WSJ: OpenAI ARR stuck at $50bn, ~20% below Q4 target.",
     "The AI trade's payoff is suddenly in doubt.",
     "WSJ / Dow Jones", "CONFIRMED", GREEN),
    (3, "BITCOIN", "Bitcoin crashes below $50,000 on quantum fears",
     "Fell 15% in 48 hours as AI encryption warnings spook crypto holders.",
     "A security scare, not a hack — and no quick fix.",
     "Reuters", "CONFIRMED", GREEN),
    (4, "UKRAINE WAR", "Russian missiles hit Kyiv — 2 killed, 12 wounded",
     "Ballistic missiles strike the capital on Friday evening, officials say.",
     "Kyiv's civilians are hit again as winter sets in.",
     "Reuters", "CONFIRMED", GREEN),
    (5, "TSMC", "TSMC to invest another $100bn in the US",
     "CEO C.C. Wei announces the extra sum at the Phoenix campus groundbreaking.",
     "The chip race's biggest bet lands in Arizona.",
     "Reuters", "CONFIRMED", GREEN),
    (6, "INDIA", "India's central bank hikes rates 50bp to 6.00%",
     "RBI acts as inflation tops its band; GDP forecast raised to 7.5%.",
     "A hawkish surprise from a fast-growing economy.",
     "RBI / The Hindu", "OFFICIAL", BLUE),
    (7, "MARKETS", "Nikkei -2.7%, Kospi -5.0%; FTSE tops 11,000",
     "Asia crashes on the AI scare; London's record run goes the other way.",
     "One scare, two directions: fear in Asia, rotation in London.",
     "Market data", "DATA", BLUE),
    (8, "UKRAINE", "Ukraine reveals Op Whale: 37 towns freed",
     "Kyiv: 10-month counteroffensive retook 875 sq km in the south-east.",
     "Ukraine's biggest announced gain of the year.",
     "ISW / Kyiv", "CONFIRMED", GREEN),
    (9, "CHILDREN", "Russia deported up to 38,601 Ukrainian children",
     "Yale lab counts forced transfers since 2022; UN flags property seizures.",
     "A war-crimes dossier measured in children.",
     "Yale HRL / ISW", "REPORTED", AMBER),
    (10, "SPACE", "Europa Clipper slingshots past Earth to Jupiter",
     "NASA probe's final gravity assist sets course for Europa, arrival 2030.",
     "The hunt for life on an icy moon is on its way.",
     "NASA / AP", "OFFICIAL", BLUE),
]
fy = 268
d.text((MX, fy), "THE TEN STORIES THAT DEFINED THE DAY",
       font=F(True, 13), fill=NAVY)
fy += 22
col_w, row_h = 478, 58
for idx, (num, tag, head, summ, why, src, badge, bcol) in enumerate(FEAT):
    col, row = idx % 2, idx // 2
    x = MX + col * (col_w + 12)
    y = fy + row * row_h
    d.rounded_rectangle([x, y, x + col_w, y + row_h - 6], radius=5, fill=CARD, outline=LINE)
    d.ellipse([x + 8, y + 8, x + 30, y + 30], fill=RED)
    d.text((x + 19, y + 10), str(num), font=F(True, 13), fill=LIGHT, anchor="mt")
    d.text((x + 36, y + 6), tag, font=F(True, 9), fill=RED)
    d.text((x + 36, y + 17), head, font=F(True, 12), fill=INK)
    lines = wrap(d, summ, F(False, 10), col_w - 44)
    for j, ln in enumerate(lines[:1]):
        d.text((x + 36, y + 32 + j * 12), ln, font=F(False, 10), fill=(60, 66, 76))
    bw_ = d.textlength(badge, font=F(True, 8)) + 10
    d.rounded_rectangle([x + col_w - bw_ - 8, y + 6, x + col_w - 8, y + 18],
                        radius=3, fill=bcol)
    d.text((x + col_w - bw_ - 3, y + 7), badge, font=F(True, 8), fill=LIGHT)
    src_txt = "Source: " + src
    src_w = d.textlength(src_txt, font=F(False, 8))
    d.text((x + col_w - 8, y + 44), src_txt, font=F(False, 8),
           fill=MUTED, anchor="rt")
    why_txt = "WHY IT MATTERS: " + why
    avail = col_w - 44 - src_w - 12
    while d.textlength(why_txt, font=F(False, 9)) > avail and len(why_txt) > 4:
        why_txt = why_txt[:-2] + "…"
    d.text((x + 36, y + 44), why_txt, font=F(False, 9), fill=MUTED)

# ---------------- map + timeline ----------------
my = fy + 5 * row_h + 6
d.text((MX, my), "THE DAY ON THE MAP — numbered pins are the ten stories above",
       font=F(True, 11), fill=NAVY)
map_x, map_y, map_w, map_h = MX, my + 20, 600, 150
d.rounded_rectangle([map_x, map_y, map_x + map_w, map_y + map_h], radius=6,
                    fill=(232, 238, 244), outline=LINE)
# coarse land ranges per row (lat bands from 75N to -55S, 5-degree lon cols)
LAND = [
    [(4, 9), (27, 31), (40, 68)], [(3, 10), (12, 24), (28, 31), (33, 35), (37, 70)],
    [(4, 9), (11, 25), (30, 30), (33, 36), (37, 71)],
    [(4, 8), (10, 26), (31, 31), (34, 37), (38, 71)],
    [(10, 27), (31, 32), (33, 35), (37, 71)],
    [(9, 28), (31, 40), (42, 60)], [(6, 16), (32, 40), (43, 62), (66, 68)],
    [(5, 17), (31, 41), (44, 62), (66, 68)], [(5, 16), (30, 42), (43, 48), (52, 63), (66, 67)],
    [(6, 15), (30, 40), (44, 48), (50, 54), (55, 63)], [(6, 11), (30, 42), (44, 48), (50, 53), (56, 62)],
    [(7, 11), (32, 44), (51, 53), (57, 62)], [(8, 11), (33, 45), (58, 63)],
    [(14, 19), (34, 46), (59, 63)], [(14, 20), (35, 46), (59, 66)],
    [(15, 21), (36, 45), (60, 67)], [(15, 21), (37, 44), (61, 69)],
    [(16, 21), (37, 43), (63, 68)], [(16, 21), (37, 42), (45, 45), (62, 69)],
    [(17, 21), (37, 42), (45, 45), (61, 69)], [(17, 20), (37, 41), (61, 69)],
    [(17, 20), (37, 41), (62, 68)], [(18, 19), (38, 40), (63, 67), (70, 71)],
    [(18, 19), (70, 70)], [(18, 19)], [(18, 19)], [(18, 18)],
]
rows = len(LAND)
for r, ranges in enumerate(LAND):
    for c0, c1 in ranges:
        for c in range(c0, c1 + 1):
            px = map_x + 8 + c * (map_w - 16) / 72
            py = map_y + 8 + r * (map_h - 16) / rows
            d.ellipse([px - 1.6, py - 1.6, px + 1.6, py + 1.6], fill=DOT)


def pin(lon, lat, n):
    px = map_x + 8 + (lon + 180) / 360 * (map_w - 16)
    py = map_y + 8 + (90 - lat) / 130 * (map_h - 16)
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=LIGHT, width=2)
    d.text((px, py - 1), str(n), font=F(True, 8), fill=LIGHT, anchor="mm")


pin(-77, 39, 1)   # Washington
pin(-122, 37, 2)  # San Francisco (OpenAI)
pin(-74, 40, 3)   # New York (crypto markets)
pin(30, 50, 4)    # Kyiv
pin(-112, 33, 5)  # Phoenix (TSMC)
pin(77, 28, 6)    # New Delhi
pin(0, 51, 7)     # London
pin(37, 48, 8)    # Donetsk region
pin(-73, 41, 9)   # New Haven (Yale)
pin(-118, 34, 10) # Pasadena (JPL)
d.text((map_x + 8, map_y + map_h - 16), "10 is pinned at JPL, which flies the mission; 3 is a global market story.",
       font=F(False, 8), fill=MUTED)

# timeline (right column)
tx = MX + map_w + 16
d.text((tx, my), "THE DAY IN UTC", font=F(True, 11), fill=NAVY)
TL = [
    ("04:30", "RBI hikes repo rate 50bp to 6.00%"),
    ("06:10", "AI stocks plunge in Asia on OpenAI miss"),
    ("13:30", "US jobs: -6,000 in Nov; jobless rate 4.0%"),
    ("16:30", "FTSE 100 closes at a record near 11,000"),
    ("20:05", "TSMC announces extra $100bn US investment"),
    ("21:16", "Bitcoin under $50,000 as crypto rout deepens"),
]
ty = my + 22
d.line([tx + 4, ty + 6, tx + 4, ty + 6 + 5 * 26], fill=NAVY, width=2)
for i, (t, ev) in enumerate(TL):
    y = ty + i * 26
    d.ellipse([tx, y + 2, tx + 8, y + 10], fill=RED)
    d.text((tx + 14, y), t, font=F(True, 10), fill=RED)
    ev_lines = wrap(d, ev, F(False, 10), 968 - map_w - 16 - 62)
    for j, ln in enumerate(ev_lines[:1]):
        d.text((tx + 62, y), ln, font=F(False, 10), fill=INK)

# ---------------- briefs ----------------
by = my + 20 + map_h + 8
d.text((MX, by), "AND 28 MORE — every one dated 4 December 2026",
       font=F(True, 13), fill=NAVY)
BRIEFS = [
    (11, "Russian drones: 71 launched overnight, 44 shot down", "Ukraine air force"),
    (12, "Ukraine hits Sverdlov explosives plant, Temryuk port, arsenal", "Ukr. General Staff"),
    (13, "Russian strike on Kremenchuk kills 2, injures 12", "Ukrinform"),
    (14, "Russian strike damages Suspilne TV office in Kyiv; 4 hurt", "Ukrinform"),
    (15, "Russia proposes local ceasefire at Zaporizhzhia nuclear plant", "ISW"),
    (16, "Zelensky names Sukharevskyi Marine Corps commander", "Ukrinform"),
    (17, "Russian losses hit record 68,104 in November, Kyiv says", "Al Jazeera"),
    (18, "Israel strikes armed suspects in southern Syria", "Reuters"),
    (19, "Gaza force: 500 troops to deploy within 60 days", "Al Jazeera"),
    (20, "Hezbollah protests clash with Lebanese army; soldiers hurt", "Al Jazeera"),
    (21, "Pakistan invites US and Iran to talks in Islamabad", "Wires"),
    (22, "Paris conference targets Russia's shadow fleet", "RFI"),
    (23, "Russia summons UK, French envoys over 'fake' call transcript", "France 24"),
    (24, "Eisenkot: new Israeli government coming next week", "Euronews"),
    (25, "Ethiopia approves shift to presidential system", "Reuters"),
    (26, "Azerbaijan bids to chair the OSCE in 2027", "OSCE"),
    (27, "Yoon Suk-yeol's sentence cut from 30 years to 23", "Yonhap"),
    (28, "Sara Duterte testifies at her impeachment trial", "Wires"),
    (29, "NOAA links rocket metals in upper atmosphere to launches", "NOAA"),
    (30, "Swara Baby IPO gets bids for only 66% of shares", "Reuters"),
    (31, "Global equity funds take in $17.14bn in week to 2 Dec", "LSEG Lipper"),
    (32, "Russian Urals discounts widen as India buys Saudi oil", "Reuters"),
    (33, "India finds expired flavouring at Reliance bottler", "Reuters"),
    (34, "Italy wins maiden men's ODI, beating Nepal by 7 wickets", "Reuters"),
    (35, "Odermatt wins Beaver Creek downhill season opener", "Reuters"),
    (36, "Bronze urges FIFA to set women's World Cup prize standard", "Reuters"),
    (37, "Fort Hood execution set for Saturday; top court weighs pause", "Reuters"),
    (38, "PNG says no to Bougainville independence — for now", "Wires"),
]
by += 22
for i, (n, txt, src) in enumerate(BRIEFS):
    col, row = i % 2, i // 2
    x = MX + col * 484
    y = by + row * 12
    d.text((x, y), f"{n}.", font=F(True, 9), fill=RED)
    d.text((x + 22, y), txt, font=F(False, 9), fill=INK)
    d.text((x + 478, y), src, font=F(False, 8), fill=MUTED, anchor="rt")

# ---------------- footer ----------------
fy2 = by + 14 * 12 + 4
d.text((MX, fy2), "HOW SURE:  OFFICIAL = stated by the institution itself  ·  CONFIRMED = wire report or named official  ·  REPORTED = single-source report  ·  DATA = market data",
       font=F(False, 9), fill=MUTED)
d.rectangle([0, fy2 + 14, W, H], fill=RED)
d.text((MX, fy2 + 21),
       "DATE CHECK — Every story above happened, or was first reported, on 4 Dec 2026 (UTC).",
       font=F(True, 12), fill=LIGHT)
d.text((MX, fy2 + 39),
       "Excluded as NOT that day: Gonzalez's return, India's parliament bills, Huang's Senate grilling (all 3 Dec); Buffett's death (1 Dec). No 5 Dec event included.",
       font=F(False, 10), fill=LIGHT)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print("saved", out, os.path.getsize(out), "bytes", img.size)
