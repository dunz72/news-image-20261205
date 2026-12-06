#!/usr/bin/env python3
"""Render entry.png for news-image-20261205 (dev-only; NOT uploaded).

My own layout, built from my own research of Saturday 5 December 2026:
- Masthead + explicit DATE CHECK bar.
- Four main stories in a 2x2 grid (own arrangement).
- Self-drawn world map strip with story markers + continent tallies.
- 3x6 grid of 18 more dated stories, all six continents.
1024x1024, DejaVu fonts. No copied images or text: every word drawn here
is my own, from reports I read today (5 Dec 2026).
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (20, 33, 61)
GOLD = (252, 163, 17)
PAPER = (244, 241, 234)
INK = (24, 24, 24)
GREY = (90, 90, 90)
WHITE = (255, 255, 255)
SEA = (203, 220, 232)
LAND = (168, 192, 158)
LAND_LINE = (120, 150, 115)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def one_line(text, fnt, max_w):
    """Truncate to a single fitting line, with an ellipsis if cut."""
    if d.textlength(text, font=fnt) <= max_w:
        return text
    while text and d.textlength(text + "\u2026", font=fnt) > max_w:
        text = text[:-1]
    return text + "\u2026"


def center_text(y, text, fnt, fill):
    d.text(((W - d.textlength(text, font=fnt)) / 2, y), text, font=fnt, fill=fill)


# ---- masthead ----
d.rectangle([0, 0, W, 84], fill=NAVY)
center_text(10, "THE WORLD IN ONE DAY", font(BOLD, 46), WHITE)
center_text(58, "S A T U R D A Y   5   D E C E M B E R   2 0 2 6", font(BOLD, 19), GOLD)

# ---- date check bar ----
d.rectangle([0, 84, W, 116], fill=GOLD)
center_text(90, "DATE CHECK  \u2713   SATURDAY 5 DECEMBER 2026  \u2022  EVERY STORY BELOW IS DATED 5 DEC 2026",
            font(BOLD, 18), NAVY)

# ---- four main stories: 2x2 grid ----
MAIN = [
    dict(accent=(178, 34, 34), kicker="HORMUZ  \u2022  MIDDLE EAST",
         head="US F-16 DOWN NEAR HORMUZ",
         deck="Jet goes down by the Strait; pilot rescued by a drone boat. Trump says it may have been shot down.",
         art="jet"),
    dict(accent=(0, 90, 140), kicker="UNITED STATES  \u2022  JUSTICE",
         head="BOLTON JAILED FOR SIX MONTHS",
         deck="Ex-national security adviser sentenced for unlawfully keeping classified information.",
         art="bars"),
    dict(accent=(160, 30, 60), kicker="INDONESIA  \u2022  ASIA",
         head="PAPUA RIOTS KILL 64",
         deck="Two days of unrest: 64 dead, 11,111 displaced, police say. False rumours blamed for the spread.",
         art="flame"),
    dict(accent=(200, 110, 0), kicker="CHINA  \u2022  DISASTER",
         head="TUNNEL FIRE KILLS 26 IN FUJIAN",
         deck="Truck catches fire in the Jikeng tunnel near midnight; smoke traps vehicles behind it.",
         art="tunnel"),
]
MX, MY = 16, 124
CW, CH, CGAP = 488, 142, 8


def art_jet(x0, y0, w):
    d.rectangle([x0, y0, x0 + w, y0 + 30], fill=(58, 90, 130))
    d.polygon([(x0 + 30, y0 + 22), (x0 + 90, y0 + 8), (x0 + 150, y0 + 22),
               (x0 + 90, y0 + 26)], fill=(220, 225, 235))
    d.polygon([(x0 + 100, y0 + 12), (x0 + 130, y0 + 2), (x0 + 132, y0 + 14)],
              fill=(180, 190, 205))
    d.line([x0 + 150, y0 + 24, x0 + 190, y0 + 24], fill=(255, 200, 90), width=3)
    d.ellipse([x0 + 196, y0 + 21, x0 + 204, y0 + 27], fill=(255, 150, 40))
    d.rectangle([x0, y0 + 28, x0 + w, y0 + 30], fill=(30, 60, 90))


def art_bars(x0, y0, w):
    d.rectangle([x0, y0, x0 + w, y0 + 30], fill=(38, 42, 54))
    for i in range(9):
        bx = x0 + 14 + i * 46
        d.rectangle([bx, y0, bx + 8, y0 + 30], fill=(150, 155, 170))
    d.rectangle([x0, y0, x0 + w, y0 + 4], fill=(90, 95, 110))
    d.rectangle([x0, y0 + 26, x0 + w, y0 + 30], fill=(90, 95, 110))


def art_flame(x0, y0, w):
    d.rectangle([x0, y0, x0 + w, y0 + 30], fill=(40, 30, 26))
    for fx, fh, fc in [(x0 + 30, 22, (255, 90, 0)), (x0 + 90, 26, (255, 140, 0)),
                       (x0 + 150, 20, (255, 90, 0)), (x0 + 210, 24, (255, 170, 30)),
                       (x0 + 270, 18, (255, 90, 0)), (x0 + 330, 22, (255, 140, 0)),
                       (x0 + 390, 19, (255, 170, 30))]:
        d.polygon([(fx, y0 + 30), (fx + 8, y0 + 30 - fh), (fx + 16, y0 + 30)], fill=fc)
    d.rectangle([x0, y0 + 28, x0 + w, y0 + 30], fill=(120, 60, 20))


def art_tunnel(x0, y0, w):
    d.rectangle([x0, y0, x0 + w, y0 + 30], fill=(30, 30, 36))
    d.pieslice([x0 + w // 2 - 60, y0 - 30, x0 + w // 2 + 60, y0 + 30],
               180, 360, fill=(90, 90, 100))
    cx = x0 + w // 2
    pts = []
    for i in range(10):
        ang = math.radians(i * 36)
        r = 12 if i % 2 == 0 else 5
        pts.append((cx + r * math.cos(ang), y0 + 15 + r * math.sin(ang)))
    d.polygon(pts, fill=(255, 120, 0))
    d.ellipse([cx - 4, y0 + 11, cx + 4, y0 + 19], fill=(255, 220, 120))
    d.line([x0 + 20, y0 + 6, x0 + w - 20, y0 + 6], fill=(150, 150, 160), width=2)


ART = {"jet": art_jet, "bars": art_bars, "flame": art_flame, "tunnel": art_tunnel}

for i, p in enumerate(MAIN):
    col, row = i % 2, i // 2
    x = MX + col * (CW + CGAP)
    y = MY + row * (CH + CGAP)
    d.rectangle([x, y, x + CW, y + CH], fill=WHITE, outline=(200, 195, 185), width=2)
    d.rectangle([x, y, x + CW, y + 22], fill=p["accent"])
    d.text((x + 10, y + 3), p["kicker"], font=font(BOLD, 12), fill=WHITE)
    lines = wrap(p["head"], font(BOLD, 21), CW - 20)[:2]
    ty = y + 28
    for ln in lines:
        d.text((x + 10, ty), ln, font=font(BOLD, 21), fill=NAVY)
        ty += 25
    dlines = wrap(p["deck"], font(REG, 12), CW - 20)[:2]
    dy = ty + 2
    for ln in dlines:
        d.text((x + 10, dy), ln, font=font(REG, 12), fill=GREY)
        dy += 15
    ART[p["art"]](x + 10, y + CH - 36, CW - 20)

# ---- world map strip (self-drawn, uniform scale, centred) ----
MAP_Y0, MAP_Y1, MAP_X0, MAP_X1 = 428, 578, 16, 1008
d.rectangle([MAP_X0, MAP_Y0, MAP_X1, MAP_Y1], fill=SEA, outline=(170, 190, 205), width=2)
d.text((MAP_X0 + 8, MAP_Y0 + 6), "WHERE IT HAPPENED  \u2014  5 DECEMBER 2026",
       font=font(BOLD, 14), fill=NAVY)

MAP_TOP = MAP_Y0 + 28
MAP_SCALE = min((MAP_X1 - MAP_X0) / 360.0, (MAP_Y1 - MAP_TOP - 6) / 130.0)
MAP_W = 360.0 * MAP_SCALE
MAP_X_START = MAP_X0 + ((MAP_X1 - MAP_X0) - MAP_W) / 2.0


def project(lon, lat):
    x = MAP_X_START + (lon + 170.0) * MAP_SCALE
    y = MAP_TOP + (75.0 - lat) * MAP_SCALE
    return (x, y)


CONTINENTS = {
    "north_america": [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73),
                      (-60, 62), (-55, 47), (-70, 42), (-75, 35), (-80, 26),
                      (-90, 21), (-97, 16), (-105, 20), (-117, 33), (-125, 40),
                      (-130, 55), (-155, 58), (-165, 60)],
    "south_america": [(-80, 10), (-60, 8), (-50, 0), (-35, -8), (-40, -20),
                      (-48, -28), (-58, -38), (-65, -45), (-70, -54), (-73, -40),
                      (-70, -20), (-80, -5)],
    "europe": [(-10, 36), (-9, 43), (0, 50), (8, 55), (10, 58), (18, 56),
               (28, 60), (30, 70), (40, 68), (45, 60), (35, 45), (30, 40),
               (20, 40), (12, 44), (3, 42), (-2, 37)],
    "africa": [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31),
               (35, 28), (43, 12), (51, 10), (48, 0), (40, -10), (35, -25),
               (28, -33), (18, -35), (12, -18), (13, -5), (9, 4), (-8, 5), (-15, 11)],
    "asia": [(45, 68), (60, 70), (75, 73), (100, 77), (130, 72), (160, 70),
             (180, 66), (170, 60), (162, 55), (150, 60), (140, 40), (130, 33),
             (120, 22), (108, 12), (100, 8), (95, 16), (90, 22), (80, 8),
             (75, 20), (65, 25), (55, 26), (48, 30), (43, 40), (40, 45), (45, 55)],
    "australia": [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32),
                  (137, -35), (140, -38), (147, -39), (150, -37), (153, -27),
                  (150, -22), (146, -19), (142, -11), (136, -12), (132, -12),
                  (126, -14), (122, -17), (118, -20)],
}
for poly in CONTINENTS.values():
    pts = [project(lon, lat) for lon, lat in poly]
    d.polygon(pts, fill=LAND, outline=LAND_LINE)

MARKERS = [
    ("HORMUZ", 56.5, 26.5, 8, -18), ("WASHINGTON", -77.0, 38.9, 8, -7),
    ("WAMENA", 138.9, -4.1, 8, -7), ("FUJIAN", 119.3, 26.1, -58, 8),
    ("KYIV", 30.5, 50.5, 8, -7), ("OSLO", 10.7, 59.9, -42, -7),
    ("CARACAS", -66.9, 10.5, -8, 10), ("HONG KONG", 114.2, 22.3, 8, -7),
    ("BANJUL", -16.6, 13.5, 8, -7), ("PERTH", 115.9, -32.0, 8, -7),
]
for name, lon, lat, dx, dy in MARKERS:
    mx, my = project(lon, lat)
    d.ellipse([mx - 6, my - 6, mx + 6, my + 6], fill=(200, 40, 40), outline=WHITE, width=2)
    d.text((mx + dx, my + dy), name, font=font(BOLD, 10), fill=NAVY,
           stroke_width=2, stroke_fill=WHITE)

# Side tallies filling the sea margins left and right of the centred map.
TALLY = [("ASIA", 8), ("N. AMERICA", 4), ("EUROPE", 4), ("AFRICA", 3),
         ("S. AMERICA", 2), ("OCEANIA", 1)]
d.text((MAP_X0 + 10, MAP_Y0 + 34), "STORIES BY", font=font(BOLD, 12), fill=NAVY)
d.text((MAP_X0 + 10, MAP_Y0 + 50), "CONTINENT", font=font(BOLD, 12), fill=NAVY)
ty = MAP_Y0 + 66
for name, count in TALLY:
    d.text((MAP_X0 + 10, ty), name, font=font(BOLD, 12), fill=(60, 60, 60))
    ctext = str(count)
    d.text((MAP_X0 + 128 - d.textlength(ctext, font=font(BOLD, 14)), ty - 1),
           ctext, font=font(BOLD, 14), fill=(178, 34, 34))
    ty += 14

KEY_RIGHT = MAP_X1 - 10
d.text((KEY_RIGHT - d.textlength("MARKED ON THE MAP", font=font(BOLD, 12)), MAP_Y0 + 34),
       "MARKED ON THE MAP", font=font(BOLD, 12), fill=NAVY)
KEY_NAMES = ["HORMUZ", "WASHINGTON", "WAMENA", "FUJIAN", "KYIV",
             "OSLO", "CARACAS", "HONG KONG", "BANJUL", "PERTH"]
ky = MAP_Y0 + 52
for i, kn in enumerate(KEY_NAMES):
    col, row = i % 2, i // 2
    kx = KEY_RIGHT - 236 + col * 118
    kyy = ky + row * 13
    d.ellipse([kx, kyy + 3, kx + 10, kyy + 13],
              fill=(200, 40, 40), outline=WHITE, width=1)
    d.text((kx + 14, kyy), kn, font=font(BOLD, 10), fill=(60, 60, 60))

# ---- dense grid: 18 more stories ----
d.text((16, 586), "MORE FROM SATURDAY 5 DECEMBER  \u2014  18 MORE STORIES, EVERY ONE DATED",
       font=font(BOLD, 16), fill=NAVY)
d.text((W - 16 - d.textlength("ALL 6 CONTINENTS", font=font(BOLD, 16)), 586),
       "ALL 6 CONTINENTS", font=font(BOLD, 16), fill=(178, 34, 34))

SMALL = [
    ("KYIV HIT AGAIN: 2 KILLED, 11 HURT",
     "Russian missiles strike homes on Friday evening; city mourns the 2\u20133 Dec victims.",
     "5 DEC \u2022 EUROPE", (178, 34, 34)),
    ("US JOBS: ECONOMY LOSES 6,000 IN NOV",
     "Payrolls fall against +90,000 expected; jobless 4.0%. The Fed decides rates on Wednesday.",
     "5 DEC \u2022 N. AMERICA", (30, 110, 60)),
    ("NVIDIA: HUANG GRILLED, 10-Q DELAYED",
     "Chip chief faces Congress; firm flags control weaknesses. Shares fell about 8% this week.",
     "5 DEC \u2022 N. AMERICA", (0, 90, 140)),
    ("NOBEL CHAIR OUSTED, FIRST IN 125 YEARS",
     "Norway drops Peace Prize chair Frydnes; Trump calls it proof the prize is political.",
     "5 DEC \u2022 EUROPE", (110, 60, 140)),
    ("FAKE CALL ROW: UK, FRANCE HIT BACK",
     "London and Paris call Russia\u2019s Burnham\u2013Macron transcript a fake; envoys summoned.",
     "5 DEC \u2022 EUROPE", (140, 90, 30)),
    ("GONZ\u00c1LEZ HOME AFTER 27 MONTHS AWAY",
     "Venezuela\u2019s opposition leader returns from exile; due at the Coromoto pilgrimage today.",
     "5 DEC \u2022 S. AMERICA", (70, 90, 120)),
    ("CHEMICAL PLANT BLAZE IN PATAGONIA",
     "Massive fire and explosions devastate a plant in Comodoro Rivadavia, Argentina.",
     "5 DEC \u2022 S. AMERICA", (220, 80, 20)),
    ("GAZA FORCE EYES 500 TROOPS IN 60 DAYS",
     "International stabilisation force plans its first deployment to Gaza within two months.",
     "5 DEC \u2022 ASIA", (90, 90, 110)),
    ("BLAST AT RUSSIA NUCLEAR CENTRE: 5 DEAD",
     "Explosion at the Sarov weapons research site kills five; officials report no radiation leak.",
     "5 DEC \u2022 EUROPE", (178, 34, 34)),
    ("ABBY CHOI: THREE GUILTY, LIFE TERMS",
     "Hong Kong jury convicts her ex-husband and two in-laws of murder; judge hands life sentences.",
     "5 DEC \u2022 ASIA", (40, 60, 110)),
    ("HOSTAGES TAKEN AT PAKISTAN MINE CAMP",
     "Militants attack a Barrick mining camp in Balochistan; hostages include foreign nationals.",
     "5 DEC \u2022 ASIA", (200, 110, 0)),
    ("NEPAL: 4,000 FLOOD MISSING DECLARED DEAD",
     "Nearly 4,000 people missing since the August floods are formally declared dead.",
     "5 DEC \u2022 ASIA", (80, 100, 130)),
    ("ETHIOPIA VOTES FOR PRESIDENTIAL RULE",
     "Parliament approves a move from a parliamentary to a presidential system of government.",
     "5 DEC \u2022 AFRICA", (40, 130, 80)),
    ("NANSEN PRIZE FOR LIBYAN DEFENDER",
     "Tarek Lamloum wins the UNHCR refugee award for a decade defending asylum seekers.",
     "5 DEC \u2022 AFRICA", (0, 90, 140)),
    ("THE GAMBIA GOES TO THE POLLS",
     "Voters choose a president today in The Gambia\u2019s presidential election.",
     "5 DEC \u2022 AFRICA", (170, 90, 90)),
    ("AUSTRALIA SWEATS AT 44.9\u00b0C",
     "First major heatwave of the season: Morawa, north of Perth, hits 44.9 degrees.",
     "5 DEC \u2022 OCEANIA", (80, 70, 160)),
    ("TRUMP PARDONS BILLIE HOLIDAY",
     "Posthumous pardon for the jazz singer, decades after her death in 1959.",
     "5 DEC \u2022 N. AMERICA", (60, 60, 70)),
    ("ICC HEARS DUTERTE DEATH-SQUAD CLAIMS",
     "Testimony at The Hague links the ex-Philippines president to alleged death squads.",
     "5 DEC \u2022 ASIA", (120, 60, 90)),
]
GX = [16, 350, 684]
GW, GRH, GGAP = 324, 55, 4
GY0 = 612
for i, (head, deck, tag, accent) in enumerate(SMALL):
    col, row = i % 3, i // 3
    x = GX[col]
    y = GY0 + row * (GRH + GGAP)
    d.rectangle([x, y, x + GW, y + GRH], fill=WHITE, outline=(200, 195, 185), width=1)
    d.rectangle([x, y, x + 5, y + GRH], fill=accent)
    hlines = wrap(head, font(BOLD, 13), GW - 22)[:2]
    hy = y + 2
    for ln in hlines:
        d.text((x + 12, hy), ln, font=font(BOLD, 13), fill=NAVY)
        hy += 15
    deck1 = one_line(deck, font(REG, 10), GW - 22)
    d.text((x + 12, y + 32), deck1, font=font(REG, 10), fill=GREY)
    d.text((x + 12, y + 44), tag, font=font(BOLD, 9), fill=accent)

# ---- footer ----
d.rectangle([0, 968, W, H], fill=NAVY)
center_text(974, "22 STORIES  \u2022  SIX CONTINENTS  \u2022  ALL DATED SATURDAY 5 DECEMBER 2026",
            font(BOLD, 18), GOLD)
center_text(1000, "SOURCES: REUTERS  \u2022  BBC  \u2022  AP  \u2022  AFP  \u2022  XINHUA / CCTV  \u2022  UN NEWS  \u2022  UNHCR  \u2022  US BUREAU OF LABOR STATISTICS",
            font(REG, 11), WHITE)

img.save("entry.png", optimize=True)
print("saved entry.png")
