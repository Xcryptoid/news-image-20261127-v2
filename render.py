#!/usr/bin/env python3
"""Render the news-image entry for Friday 27 November 2026.

One 1024x1024 newspaper front page: masthead, a visible date-check line,
six lead stories, a schematic world map with the lead stories located,
two drawn scenes (Strait of Hormuz, Mercury), and the remaining 44 stories
in sections. Every story below was verified against reporting published
on Friday 27 November 2026 (sources listed in the footer of the image).
No story, quote, number or event here is invented; nothing is assigned a
time of day it did not have. Run: python3 render.py  ->  entry.png
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (25, 25, 25)
RED = (168, 35, 26)
NAVY = (29, 58, 95)
SEA = (34, 70, 107)
LAND = (216, 207, 174)
GOLD = (176, 132, 40)
GREY = (90, 90, 90)
LIGHT_RULE = (180, 172, 150)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- stories
# (number, place, headline) — all verified against 27 Nov 2026 reporting.
LEAD = [
    (1, "GULF OF OMAN",
     "US disables second ship breaching Iran blockade",
     "A US aircraft fired on a Palau-flagged ship; its crew was unharmed."),
    (2, "BRUSSELS",
     "EU fails to agree budget; \u20ac45bn Ukraine loan in limbo",
     "After 12+ hours of talks, no deal on the 2028\u201334 budget."),
    (3, "KYIV",
     "Zelensky: strange for Trump to call Putin a friend",
     "Kyiv offered a Black Sea ceasefire for grain exports."),
    (4, "KYIV",
     "Russian strikes hit Ukraine energy as winter sets in",
     "Drone strikes hit energy and rail sites; power exports halted."),
    (5, "ITURI, CONGO",
     "Ebola outbreak passes 12,000 cases, 5,904 deaths",
     "Second-largest outbreak on record; fighting hampers the response."),
    (6, "PENNSYLVANIA",
     "Thanksgiving storms cut power to hundreds of thousands",
     "Macy's 100th parade moved to Saturday; nearly 400 flights axed."),
]

SECTIONS = [
    ("CONFLICT", [
        (7, "TAIZ", "Houthi attacks on Saudi Arabia continue"),
        (8, "KUWAIT", "Two Italians killed in drone strike on Kuwait site"),
        (9, "GAZA CITY", "Israeli strikes kill Palestinians in Gaza"),
        (10, "PYONGYANG", "Kim Jong Un calls for bigger nuclear arsenal"),
        (11, "MOSCOW", "Russia denies nuclear satellite plan reports"),
        (12, "NARVA", "Estonia to close all road crossings with Russia"),
    ]),
    ("POLITICS & JUSTICE", [
        (13, "MALINDI", "Cult leader convicted over 123 more deaths"),
        (14, "CAIRO", "Cairo tanker fire kills 31; driver detained"),
        (15, "MADRID", "Spain votes Sunday; conservatives lead polls"),
        (16, "WELLINGTON", "NZ coalition one seat short of majority"),
        (17, "OTTAWA", "Canada upholds Quebec religious symbols ban"),
        (18, "BERLIN", "Germany approves record defence rise"),
        (19, "CARACAS", "Venezuela to repeal law barring opposition"),
        (20, "MEXICO CITY", "Mexico files complaint over DEA tip line"),
        (21, "BRAS\u00cdLIA", "Lula picks banker Trabuco as finance minister"),
        (22, "TAIPEI", "Taiwan local elections test Lai government"),
        (23, "ERBIL", "Baghdad moves to control Kurdish oil, borders"),
        (24, "BELGRADE", "Serbia sets 27 December presidential vote"),
    ]),
    ("ECONOMY", [
        (25, "SHANGHAI", "Chinese stocks post biggest gain in two years"),
        (26, "SANTA CLARA", "AI shares rebound as Nvidia chief Huang returns"),
        (27, "LONDON", "Norse Atlantic grounds flights; Poundland collapses"),
        (28, "LONDON", "Fuel costs bite; UK bills to rise 26% in January"),
        (29, "BAGHDAD", "Oil near $91 as OPEC+ faces tough talks"),
        (30, "WASHINGTON", "US tariff plan draws pushback, including Japan"),
        (31, "TOKYO", "Tokyo inflation 2.9% backs Bank of Japan hike"),
        (32, "SAVAR", "Bangladesh garment workers clash over wage"),
        (33, "BUENOS AIRES", "Argentina bars central bank from funding state"),
        (34, "NEW YORK", "Stocks rally; S&P up 1.6%, Shanghai up 3.74%"),
    ]),
    ("HEALTH & CLIMATE", [
        (35, "KHARTOUM", "UN warns of hunger across 16 hotspots"),
        (36, "GLOBAL", "Earth tops 2\u00b0C warming for seven straight days"),
        (37, "KAMPALA", "Uganda tests Moderna Ebola vaccine"),
        (38, "NAIROBI", "Twice-yearly HIV shot reaches Africa"),
    ]),
    ("SCIENCE & SPACE", [
        (39, "MERCURY", "ESA confirms BepiColombo safe in Mercury orbit"),
        (40, "DIMORPHOS", "Hera reveals crater on asteroid hit by NASA probe"),
        (41, "WASHINGTON", "FCC approves SpaceX plan for a million satellites"),
        (42, "LAGOS", "Satellite data shows African coastal cities sinking"),
        (43, "SPACE", "Most distant quasar found, 630m years after Big Bang"),
    ]),
    ("SPORT & SOCIETY", [
        (44, "TOKYO", "Malinin sets short program world record, 114.81"),
        (45, "LONDON", "Ireland beat Australia 38\u201314 in Nations finale"),
        (46, "ARLINGTON", "Eagles rally from 21 down to beat Cowboys"),
        (47, "SPAIN", "M\u00e1rquez to retire from MotoGP after eighth title"),
        (48, "MELBOURNE", "Sinner out of Australian Open with knee injury"),
        (49, "PARIS", "Depardieu ordered to stand trial for rape"),
        (50, "PARIS", "Marie-Antoinette bowl sells for \u20ac2.9m record"),
    ]),
]

# Dots for the schematic map: (story number, longitude, latitude).
MAP_DOTS = [
    (1, 57, 25), (2, 4.4, 50.8), (3, 30.5, 50.4), (5, 30, 1.5),
    (6, -77, 41), (7, 44, 15), (9, 34.5, 31.5), (13, 40, -3.2),
    (15, -3.7, 40.4), (25, 121.5, 31.2),
]

# Rough continent outlines in (lon, lat), schematic only, not to scale.
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-120, 71), (-95, 69), (-80, 73), (-60, 62),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-115, 30), (-125, 40), (-125, 49), (-140, 60),
     (-155, 58), (-165, 60)],
    # South America
    [(-80, 9), (-72, 11), (-60, 8), (-52, 5), (-42, -3), (-35, -8),
     (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -52),
     (-74, -40), (-73, -25), (-77, -12), (-81, 0)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (12, 55),
     (18, 56), (21, 59), (28, 71), (40, 68), (44, 62), (40, 55),
     (30, 46), (23, 40), (19, 42), (12, 44), (3, 42), (-1, 38)],
    # Africa
    [(-17, 15), (-16, 20), (-10, 30), (0, 36), (10, 37), (20, 32),
     (32, 31), (35, 28), (43, 12), (51, 11), (46, 2), (40, -10),
     (36, -18), (32, -26), (20, -35), (15, -27), (12, -18), (9, -1),
     (9, 4), (-8, 5)],
    # Asia
    [(44, 62), (55, 68), (70, 73), (90, 75), (110, 77), (130, 72),
     (160, 66), (178, 65), (170, 60), (158, 52), (142, 45), (135, 35),
     (127, 34), (122, 30), (115, 22), (108, 12), (103, 8), (98, 8),
     (92, 16), (88, 22), (80, 15), (76, 8), (72, 20), (66, 25),
     (58, 26), (52, 28), (48, 30), (44, 38), (40, 46), (38, 55)],
    # Australia
    [(114, -22), (122, -14), (132, -12), (142, -11), (150, -23),
     (153, -27), (150, -37), (140, -38), (130, -32), (120, -34),
     (114, -32)],
]


def draw_map(d, x0, y0, w, h):
    """Schematic world map with numbered dots for the lead stories."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SEA, outline=NAVY, width=2)
    # schematic projection: latitude 84..-58 fills the panel
    for poly in CONTINENTS:
        pts = [(x0 + (lon + 180) / 360 * w, y0 + (84 - lat) / 142 * h)
               for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=(150, 140, 110))
    for num, lon, lat in MAP_DOTS:
        px = x0 + (lon + 180) / 360 * w
        py = y0 + (84 - lat) / 142 * h
        r = 9
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                  outline=(255, 255, 255), width=2)
        f = font(SANS_B, 10)
        tw = d.textlength(str(num), font=f)
        d.text((px - tw / 2, py - 6), str(num), font=f, fill=(255, 255, 255))


def draw_hormuz(d, x0, y0, w, h):
    """Drawn scene: a tanker and a warship in the Strait of Hormuz."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(252, 214, 150),
                outline=NAVY, width=2)
    # sun
    d.ellipse([x0 + w - 52, y0 + 8, x0 + w - 16, y0 + 44], fill=(230, 120, 40))
    # sea
    d.rectangle([x0, y0 + h * 0.55, x0 + w, y0 + h], fill=(38, 84, 130))
    for i in range(5):
        yy = y0 + h * 0.60 + i * 9
        d.line([x0 + 8, yy, x0 + w - 8, yy], fill=(120, 170, 210), width=1)
    # tanker hull and containers
    hx, hy, hw, hh = x0 + 18, y0 + h * 0.52, w * 0.52, h * 0.20
    d.rectangle([hx, hy, hx + hw, hy + hh], fill=(40, 40, 44))
    for i in range(4):
        cx = hx + 12 + i * (hw - 24) / 4
        d.rectangle([cx, hy - 16, cx + (hw - 24) / 4 - 4, hy],
                    fill=[(176, 60, 40), (40, 110, 70), (200, 150, 40),
                          (70, 90, 150)][i])
    d.rectangle([hx + hw - 26, hy - 30, hx + hw - 8, hy], fill=(90, 90, 90))
    # warship
    wx, wy = x0 + w * 0.68, y0 + h * 0.58
    d.polygon([(wx, wy), (wx + w * 0.26, wy), (wx + w * 0.22, wy + 12),
               (wx + 6, wy + 12)], fill=(70, 78, 86))
    d.rectangle([wx + w * 0.10, wy - 14, wx + w * 0.14, wy], fill=(70, 78, 86))
    d.line([wx + w * 0.12, wy - 26, wx + w * 0.12, wy - 14], fill=INK, width=2)
    f = font(SANS_B, 12)
    d.text((x0 + 8, y0 + h - 18),
           "GULF OF OMAN \u2014 a second ship stopped at the blockade",
           font=f, fill=(255, 255, 255))


def draw_mercury(d, x0, y0, w, h):
    """Drawn scene: the BepiColombo probe approaching cratered Mercury."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(12, 14, 28),
                outline=NAVY, width=2)
    import random
    rng = random.Random(27)
    for _ in range(28):
        sx = x0 + rng.uniform(6, w - 6)
        sy = y0 + rng.uniform(6, h * 0.45)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(220, 220, 230))
    # Mercury: big cratered disc, lower right
    cx, cy, r = x0 + w * 0.68, y0 + h * 0.78, h * 0.52
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(168, 158, 142))
    for cr in [(0.55, 0.62, 0.10), (0.78, 0.70, 0.07), (0.62, 0.85, 0.12),
               (0.85, 0.55, 0.06), (0.45, 0.80, 0.08)]:
        px, py, pr = x0 + w * cr[0], y0 + h * cr[1], h * cr[2]
        d.ellipse([px - pr, py - pr, px + pr, py + pr],
                  outline=(120, 110, 96), width=2)
    # probe with solar panels, upper left
    px, py = x0 + w * 0.22, y0 + h * 0.30
    d.rectangle([px - 26, py - 4, px - 6, py + 4], fill=(40, 90, 160))
    d.rectangle([px + 6, py - 4, px + 26, py + 4], fill=(40, 90, 160))
    d.rectangle([px - 6, py - 7, px + 6, py + 7], fill=(200, 200, 205))
    d.line([px + 6, py, cx - r * 0.55, cy - r * 0.45], fill=(220, 220, 230),
           width=1)
    f = font(SANS_B, 12)
    d.text((x0 + 8, y0 + h - 18),
           "MERCURY \u2014 BepiColombo confirmed safe in orbit after a glitch",
           font=f, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 24  # margin

    # ---- masthead
    f_mast = font(SERIF, 54)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 14), title, font=f_mast, fill=INK)
    f_sub = font(SANS_B, 18)
    sub = "FRIDAY 27 NOVEMBER 2026  \u00b7  50 STORIES  \u00b7  00:00\u201323:59 UTC"
    tw = d.textlength(sub, font=f_sub)
    d.text(((W - tw) / 2, 76), sub, font=f_sub, fill=RED)
    d.line([M, 102, W - M, 102], fill=INK, width=2)

    # ---- date-check strip
    d.rectangle([M, 108, W - M, 132], fill=RED)
    f_chk = font(SANS_B, 15)
    chk = ("DATE CHECK \u2014 Friday 27 November 2026: every story on this "
           "page was reported on this day.")
    d.text((M + 10, 112), chk, font=f_chk, fill=(255, 255, 255))

    # ---- lead stories (left) and map (right)
    lead_x, lead_y, lead_w = M, 142, 624
    map_x, map_y, map_w, map_h = 664, 142, W - M - 664, 220
    f_lead_h = font(SERIF, 19)
    f_lead_s = font(SANS, 13)
    f_num = font(SANS_B, 15)
    ly = lead_y
    for num, place, head, summ in LEAD:
        d.text((lead_x, ly), str(num), font=f_num, fill=RED)
        d.text((lead_x + 26, ly - 1), head, font=f_lead_h, fill=INK)
        d.text((lead_x + 26, ly + 20), summ, font=f_lead_s, fill=(60, 60, 60))
        ly += 36
        if num < 6:
            d.line([lead_x, ly - 2, lead_x + lead_w, ly - 2],
                   fill=LIGHT_RULE, width=1)
    draw_map(d, map_x, map_y, map_w, map_h)
    f_cap = font(SANS, 11)
    d.text((map_x, map_y + map_h + 4),
           "Schematic map \u2014 numbered dots mark the lead stories.",
           font=f_cap, fill=GREY)
    d.text((map_x, map_y + map_h + 18),
           "1 Gulf of Oman  2 Brussels  3 Kyiv  5 Congo  6 Pennsylvania",
           font=f_cap, fill=GREY)

    # ---- drawn scenes
    scene_y, scene_h = 396, 80
    sw = (W - 2 * M - 16) // 2
    draw_hormuz(d, M, scene_y, sw, scene_h)
    draw_mercury(d, M + sw + 16, scene_y, sw, scene_h)

    # ---- remaining stories, two columns
    stories_y = 484
    col_w = (W - 2 * M - 24) // 2
    col_x = [M, M + col_w + 24]
    # column A: Conflict (6) + Politics (12) + Economy first 5 = 23
    # column B: Economy last 5 + Health (4) + Science (5) + Sport (7) = 21
    flat = []
    for name, items in SECTIONS:
        flat.append(("HEAD", name))
        flat.extend(("ITEM", it) for it in items)
    col_a = flat[0:26]
    col_b = flat[26:]
    f_head = font(SANS_B, 14)
    f_item = font(SANS, 13)
    f_item_b = font(SANS_B, 13)
    for ci, rows in enumerate((col_a, col_b)):
        x = col_x[ci]
        y = stories_y
        for kind, val in rows:
            if kind == "HEAD":
                d.rectangle([x, y, x + col_w, y + 17], fill=NAVY)
                d.text((x + 6, y + 2), val, font=f_head, fill=(255, 255, 255))
                y += 20
            else:
                num, place, head = val
                prefix = "%d \u00b7 %s \u2014 " % (num, place)
                # wrap the headline after the bold prefix
                lines = wrap(d, head, f_item, col_w - d.textlength(prefix, font=f_item_b))
                d.text((x, y), prefix, font=f_item_b, fill=INK)
                px = x + d.textlength(prefix, font=f_item_b)
                for li, ln in enumerate(lines):
                    d.text((px if li == 0 else x, y + li * 15), ln,
                           font=f_item, fill=INK)
                y += 15 * max(1, len(lines))
    # ---- footer: full-day bar + sources
    fy = 946
    d.line([M, fy, W - M, fy], fill=INK, width=2)
    f_foot = font(SANS, 12)
    d.text((M, fy + 6),
           "ONE FULL DAY \u2014 Friday 27 November 2026, 00:00\u201323:59 UTC",
           font=font(SANS_B, 12), fill=INK)
    # day bar
    bx, by, bw = M, fy + 26, W - 2 * M
    d.rectangle([bx, by, bx + bw, by + 8], fill=(200, 190, 160))
    for frac, lab in [(0.0, "00:00"), (0.25, "06:00"), (0.5, "12:00"),
                      (0.75, "18:00"), (1.0, "23:59")]:
        tx = bx + frac * bw
        d.line([tx, by - 3, tx, by + 11], fill=INK, width=1)
        tw = d.textlength(lab, font=f_foot)
        d.text((min(max(tx - tw / 2, M), W - M - tw), by + 13), lab,
               font=f_foot, fill=GREY)
    f_src = font(SANS, 11)
    src = ("Sources: BBC, Al Jazeera, Reuters, AP, CNN, Guardian, "
           "Euronews, France 24, CNBC, NPR, UPI, AFP, Japan Times, "
           "El Pa\u00eds, Phys.org, Sky News, CBC, RNZ, DW.")
    for li, ln in enumerate(wrap(d, src, f_src, W - 2 * M)):
        d.text((M, fy + 56 + li * 14), ln, font=f_src, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
