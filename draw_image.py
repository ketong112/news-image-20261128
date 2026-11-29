#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news front page (1024x1024 PNG).

Deterministic: fixed strings, fixed geometry, no clock, no network, no
randomness. Two runs of this file write byte-identical PNGs.
"""
import argparse
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (253, 252, 247)
INK = (17, 17, 17)
SOFT = (107, 114, 128)
HAIR = (216, 210, 196)
RED = (163, 22, 33)
GOLD = (245, 179, 1)
GOLD_EDGE = (180, 83, 9)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")

REGION_COLORS = {
    "EUROPE": (29, 78, 216),
    "MIDDLE EAST": (146, 64, 14),
    "N. AMERICA": (15, 118, 110),
    "LATIN AMERICA": (21, 128, 61),
    "AFRICA": (194, 65, 12),
    "ASIA-PACIFIC": (124, 58, 237),
    "SOUTH ASIA": (190, 18, 60),
    "OCEANIA": (3, 105, 161),
    "GLOBAL": (71, 85, 105),
}

LEAD = {
    "num": "01",
    "region": "SOUTH ASIA",
    "status": "REPORTED",
    "headline": "BLAST BESIDE AFGHAN SCHOOL KILLS 10, WOUNDS 110",
    "deck": ("Mining-explosives depot beside the Kunar school blew up at "
             "10 a.m.; officials blame negligence."),
    "why": ("WHY IT MATTERS \u2014 The deadliest school attack in years; "
            "explosives, not war, killed the children."),
}

NUMBERS = [
    ("1,246", "drones Russia says it downed"),
    ("\u20ac556bn", "Germany\u2019s 2027 budget, 317\u2013260"),
    ("123", "deaths in Kenya cult verdict"),
    ("$90.84", "Brent crude, down 4.0%"),
]

# (number, region, status, headline, deck)
STORIES = [
    ("02", "EUROPE", "CLAIM", "Russia says it downed 1,246 drones",
     "Record claim, unverified; Kyiv offers Black Sea truce."),
    ("03", "EUROPE", "REPORTED", "Spain votes as right leads polls",
     "PP and Vox could oust S\u00e1nchez; vote is on Sunday."),
    ("04", "EUROPE", "OFFICIAL", "Germany passes \u20ac556bn budget",
     "Bundestag votes 317\u2013260; \u20ac210bn in new borrowing."),
    ("05", "EUROPE", "REPORTED", "EU fails to agree 2028\u201334 budget",
     "\u20ac45bn Ukraine aid deferred as three states hold out."),
    ("06", "EUROPE", "OFFICIAL", "Estonia to shut Russia border 1 Dec",
     "Tallinn cites security; crossing closes from Monday."),
    ("07", "EUROPE", "REPORTED", "Zelensky: Trump\u2013Putin tie \u2018strange\u2019",
     "Kyiv leader compares Putin to Hitler in interview."),
    ("08", "MIDDLE EAST", "OFFICIAL", "Houthi missile at Riyadh intercepted",
     "Third weapon aimed at the kingdom in 72 hours."),
    ("09", "MIDDLE EAST", "REPORTED", "Israeli strike kills two MSF staff",
     "Charity says 17 of its staff have now died in Gaza."),
    ("10", "MIDDLE EAST", "REPORTED", "US disables ship in Iran blockade",
     "Forces fire on Palau-flagged ship in Gulf of Oman."),
    ("11", "MIDDLE EAST", "OFFICIAL", "UN chief condemns Kuwait drone attack",
     "Two Italians killed and two wounded, UN says."),
    ("12", "MIDDLE EAST", "REPORTED", "Cargo ship hijacked in Gulf of Aden",
     "UKMTO reports the seizure; crew fate unknown."),
    ("13", "N. AMERICA", "OFFICIAL", "Canada upholds Quebec symbols ban",
     "Top court largely backs ban for public officials."),
    ("14", "N. AMERICA", "REPORTED", "Pentagon denies Air Force cloud hacked",
     "Report says hackers breached systems in upgrade."),
    ("15", "N. AMERICA", "REPORTED", "Trump unsure if Putin joins Florida G20",
     "President says the choice is the Kremlin\u2019s."),
    ("16", "N. AMERICA", "REPORTED", "Nine Ukrainian children return home",
     "Melania Trump helped bring them back, officials say."),
    ("17", "LATIN AMERICA", "OFFICIAL", "Peru helicopter crash kills eight",
     "Pilot sole survivor in remote VRAEM valley."),
    ("18", "LATIN AMERICA", "REPORTED", "El Ni\u00f1o floods strike Peru, Ecuador",
     "Rains swamp cities; military sent to help."),
    ("19", "LATIN AMERICA", "OFFICIAL", "Palmeiras win fourth Libertadores",
     "S\u00e3o Paulo club lift the title again."),
    ("20", "LATIN AMERICA", "REPORTED", "Puerto Ricans march in day of outrage",
     "Thousands protest on the island."),
    ("21", "AFRICA", "OFFICIAL", "Kenyan cult leader guilty over 123 deaths",
     "Mackenzie told followers to fast to death."),
    ("22", "AFRICA", "OFFICIAL", "Uganda starts first mRNA Ebola trial",
     "Vaccine trial begins in Entebbe."),
    ("23", "AFRICA", "OFFICIAL", "Niger attack kills 13 National Guards",
     "Troops hit during anti-terror operation."),
    ("24", "ASIA-PACIFIC", "OFFICIAL", "Taiwan votes; China sends 33 warplanes",
     "China sends 33 warplanes, eight warships."),
    ("25", "ASIA-PACIFIC", "REPORTED", "Myanmar strikes kill dozens at wedding",
     "About 20 die at a wedding venue, monitors say."),
    ("26", "ASIA-PACIFIC", "REPORTED", "North Korea vows more nuclear arms",
     "Kim ignores Trump\u2019s outreach, state media say."),
    ("27", "ASIA-PACIFIC", "REPORTED", "China used AI personas in Taiwan vote",
     "Fake accounts pushed influence lines, report says."),
    ("28", "ASIA-PACIFIC", "OFFICIAL", "Magnitude 6.7 quake strikes Kamchatka",
     "No tsunami warning after far-east tremor."),
    ("29", "ASIA-PACIFIC", "OFFICIAL", "WHO flags measles gaps in SE Asia",
     "Region holds 47% of the world\u2019s cases."),
    ("30", "SOUTH ASIA", "REPORTED", "India proposes freezing Lok Sabha seats",
     "Plan would hold state shares for 25 years."),
    ("31", "OCEANIA", "OFFICIAL", "Conservatives win Victoria in landslide",
     "Labor\u2019s 12-year rule ends; Wilson to be premier."),
    ("32", "OCEANIA", "OFFICIAL", "NZ coalition ends one seat short",
     "Final results deny the ruling bloc a majority."),
    ("33", "GLOBAL", "OFFICIAL", "Markets rebound as AI fears ease",
     "S&P 500 +1.6%, Nasdaq +2.3%, gold +3.8%."),
    ("34", "GLOBAL", "OFFICIAL", "UN warns hunger will deepen in Mideast",
     "16 countries at risk; Sudan and Yemen gravest."),
    ("35", "GLOBAL", "REPORTED", "BepiColombo reaches Mercury",
     "Probe arrives after a fault on the way."),
]

COLUMNS = [STORIES[0:12], STORIES[12:23], STORIES[23:34]]


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def wrap(draw, text, fnt, max_w, max_lines):
    """Greedy word wrap; if words are dropped, ellipsis marks the last line."""
    words = text.split()
    lines, cur = [], ""
    dropped = False
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
            if len(lines) == max_lines:
                dropped = True
                break
    if not dropped and cur:
        lines.append(cur)
    if dropped and lines:
        last = lines[-1]
        while last and text_w(draw, last + "\u2026", fnt) > max_w:
            last = last.rsplit(" ", 1)[0] if " " in last else last[:-1]
        lines[-1] = last + "\u2026"
    return lines


def ellipsize(draw, text, fnt, max_w):
    if text_w(draw, text, fnt) <= max_w:
        return text
    out = text
    while out and text_w(draw, out + "\u2026", fnt) > max_w:
        out = out.rsplit(" ", 1)[0] if " " in out else out[:-1]
    return out + "\u2026"


def starburst(draw, cx, cy, r_out, r_in, points, fill, edge):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=fill, outline=edge)


def draw_school_blast(draw, x0, y0, x1, y1):
    """Pictogram: a schoolhouse under a blast starburst."""
    # blast
    starburst(draw, 112, 192, 26, 12, 12, GOLD, GOLD_EDGE)
    for cx, cy, r in ((160, 170, 2), (66, 168, 2), (150, 214, 2)):
        draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=INK)
    # roof + walls
    draw.polygon([(52, 244), (164, 244), (108, 218)], fill=INK)
    draw.rectangle((60, 244, 156, 298), fill=None, outline=INK, width=3)
    # door + windows
    draw.rectangle((100, 266, 116, 298), fill=INK)
    draw.rectangle((70, 256, 88, 270), outline=INK, width=2)
    draw.rectangle((128, 256, 146, 270), outline=INK, width=2)
    # ground
    draw.line((44, 298, 172, 298), fill=INK, width=3)


def column_height(draw, items, col_w, head_px, deck_px, gap):
    tag_f = font(SANS_B, 11)
    head_f = font(SANS_B, head_px)
    deck_f = font(SANS, deck_px)
    total = 0
    for num, region, status, head, deck in items:
        total += 14  # tag line
        total += len(wrap(draw, head, head_f, col_w, 2)) * (head_px + 2)
        total += (deck_px + 2)  # one deck line
        total += gap
    return total - gap


def draw_story(draw, x, y, col_w, item, head_px, deck_px):
    num, region, status, head, deck = item
    tag_f = font(SANS_B, 11)
    head_f = font(SANS_B, head_px)
    deck_f = font(SANS, deck_px)
    color = REGION_COLORS[region]
    draw.ellipse((x, y + 2, x + 8, y + 10), fill=color)
    tag = "%s \u00b7 %s \u00b7 %s" % (num, region, status)
    draw.text((x + 13, y), tag, font=tag_f, fill=INK)
    # region name picks up its colour; redraw the region word over it
    prefix = "%s \u00b7 " % num
    px = x + 13 + text_w(draw, prefix, tag_f)
    draw.text((px, y), region, font=tag_f, fill=color)
    y += 14
    for line in wrap(draw, head, head_f, col_w, 2):
        draw.text((x, y), line, font=head_f, fill=INK)
        y += head_px + 2
    draw.text((x, y), ellipsize(draw, deck, deck_f, col_w),
              font=deck_f, fill=SOFT)
    y += deck_px + 2
    return y


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 28
    right = W - mx
    content_w = right - mx

    # kicker
    kick_f = font(SANS_B, 13)
    kick = "THE WORLD IN ONE PAGE \u00b7 EVERY CONTINENT, ONE PICTURE"
    d.text(((W - text_w(d, kick, kick_f)) / 2, 12), kick, font=kick_f, fill=SOFT)

    # masthead
    mast_f = font(SERIF_B, 84)
    mast = "THE WORLD TODAY"
    d.text(((W - text_w(d, mast, mast_f)) / 2, 30), mast, font=mast_f, fill=INK)

    # double rule + dateline
    d.line((mx, 120, right, 120), fill=INK, width=3)
    d.line((mx, 125, right, 125), fill=INK, width=1)
    date_f = font(SANS_B, 16)
    dateline = ("SATURDAY, 28 NOVEMBER 2026 \u00b7 35 STORIES \u00b7 "
                "9 REGIONS \u00b7 ONE IMAGE")
    d.text(((W - text_w(d, dateline, date_f)) / 2, 132), dateline,
           font=date_f, fill=INK)
    d.line((mx, 156, right, 156), fill=INK, width=1)

    # ---- lead story ----
    lead_top, lead_bottom = 164, 326
    d.rectangle((mx, lead_top, right, lead_bottom), outline=INK, width=2)
    d.line((186, lead_top, 186, lead_bottom), fill=HAIR, width=1)
    draw_school_blast(d, mx, lead_top, 186, lead_bottom)
    tx = 200
    tag_f = font(SANS_B, 13)
    d.text((tx, lead_top + 10), "01 \u00b7 LEAD STORY \u2014 SOUTH ASIA",
           font=tag_f, fill=RED)
    head_f = font(SERIF_B, 34)
    hy = lead_top + 32
    for line in wrap(d, LEAD["headline"], head_f, right - tx, 2):
        d.text((tx, hy), line, font=head_f, fill=INK)
        hy += 40
    deck_f = font(SANS, 15)
    dy = hy + 4
    for line in wrap(d, LEAD["deck"], deck_f, right - tx, 2):
        d.text((tx, dy), line, font=deck_f, fill=INK)
        dy += 19
    why_f = font(SERIF, 14)
    wy = dy + 6
    for line in wrap(d, LEAD["why"], why_f, right - tx, 2):
        d.text((tx, wy), line, font=why_f, fill=SOFT)
        wy += 17

    # ---- big numbers ----
    num_top, num_bottom = 336, 406
    box_w = (content_w - 3 * 12) // 4
    big_f = font(SERIF_B, 36)
    cap_f = font(SANS, 12)
    for i, (num, cap) in enumerate(NUMBERS):
        bx = mx + i * (box_w + 12)
        d.rectangle((bx, num_top, bx + box_w, num_bottom), outline=HAIR, width=1)
        d.text(((bx + box_w / 2 - text_w(d, num, big_f) / 2), num_top + 6),
               num, font=big_f, fill=INK)
        d.text(((bx + box_w / 2 - text_w(d, cap, cap_f) / 2), num_top + 50),
               cap, font=cap_f, fill=SOFT)

    # ---- story columns ----
    col_top, col_bottom = 416, 982
    col_w = (content_w - 2 * 18) // 3
    col_x = [mx, mx + col_w + 18, mx + 2 * (col_w + 18)]
    avail = col_bottom - col_top
    tiers = [(13, 11, 6), (12, 10, 5), (11, 10, 4)]
    chosen = None
    for head_px, deck_px, gap in tiers:
        heights = [column_height(d, col, col_w, head_px, deck_px, gap)
                   for col in COLUMNS]
        if max(heights) <= avail:
            chosen = (head_px, deck_px, gap)
            break
    if chosen is None:
        raise SystemExit("columns do not fit even at smallest tier")
    head_px, deck_px, gap = chosen
    for cx, col in zip(col_x, COLUMNS):
        y = col_top
        for item in col:
            y = draw_story(d, cx, y, col_w, item, head_px, deck_px)
            y += gap

    # ---- footer ----
    foot_f = font(SANS, 11)
    d.line((mx, 992, right, 992), fill=HAIR, width=1)
    check = ("DATE CHECK \u2014 Left out on purpose: Argentina\u2019s money-printing "
             "ban (26 Nov) \u00b7 US Thanksgiving storms (27 Nov) \u00b7 EU loan "
             "deadlock (27 Nov).")
    d.text((mx, 998), check, font=foot_f, fill=SOFT)
    src = ("Sources: AP \u00b7 Reuters \u00b7 AFP \u00b7 BBC \u00b7 CNN \u00b7 UN \u00b7 UKMTO "
           "\u2014 drawn 29 Nov 2026 for make.fun news-image-20261128")
    d.text((mx, 1012), src, font=foot_f, fill=SOFT)
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="entry.png")
    args = ap.parse_args()
    img = build()
    img.save(args.out, format="PNG")
    print("wrote %s %dx%d" % (args.out, W, H))


if __name__ == "__main__":
    main()
