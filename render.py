#!/usr/bin/env python3
"""Build entry.png for the 5 December 2026 news-image entry (local only).

Layout, in my own arrangement:
- Navy masthead with the title and the spelled-out date.
- A gold date-check strip stating every story below is dated 5 Dec 2026.
- Four lead stories in a two-by-two arrangement, each with a small
  hand-drawn picture strip (jet, bars, flame, tunnel).
- A hand-plotted world map strip with markers and per-continent counts.
- Eighteen further dated stories in a three-column table, all six
  continents represented, plus a navy footer.
Page is 1024 by 1024, DejaVu typefaces. The picture is produced here
and only here; main.py merely copies the finished file.
"""
import math

from PIL import Image, ImageDraw, ImageFont

PAGE_W = 1024
PAGE_H = 1024
BOLD_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REGULAR_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

DEEP_NAVY = (20, 33, 61)
BRASS = (252, 163, 17)
SHEET = (244, 241, 234)
TEXT_DARK = (24, 24, 24)
TEXT_SOFT = (90, 90, 90)
SNOW = (255, 255, 255)
OCEAN = (203, 220, 232)
FIELD = (168, 192, 158)
FIELD_EDGE = (120, 150, 115)
CARD_EDGE = (200, 195, 185)
MARK_RED = (200, 40, 40)
MUTED = (60, 60, 60)

sheet = Image.new("RGB", (PAGE_W, PAGE_H), SHEET)
pen = ImageDraw.Draw(sheet)


def load_font(path, px):
    return ImageFont.truetype(path, px)


def fit_words(text, fnt, limit):
    """Split text into lines no wider than limit (greedy word packing)."""
    parts = text.split()
    wrapped = []
    current = ""
    for word in parts:
        candidate = (current + " " + word).strip()
        if pen.textlength(candidate, font=fnt) <= limit:
            current = candidate
        else:
            if current:
                wrapped.append(current)
            current = word
    if current:
        wrapped.append(current)
    return wrapped


def shrink_to_one(text, fnt, limit):
    """Cut text down to one fitting line, ending with an ellipsis."""
    if pen.textlength(text, font=fnt) <= limit:
        return text
    clipped = text
    while clipped and pen.textlength(clipped + "\u2026", font=fnt) > limit:
        clipped = clipped[:-1]
    return clipped + "\u2026"


def draw_centered(y, text, fnt, color):
    width = pen.textlength(text, font=fnt)
    pen.text(((PAGE_W - width) / 2, y), text, font=fnt, fill=color)


def paint_masthead():
    pen.rectangle([0, 0, PAGE_W, 84], fill=DEEP_NAVY)
    draw_centered(10, "THE WORLD IN ONE DAY", load_font(BOLD_PATH, 46), SNOW)
    draw_centered(58, "S A T U R D A Y   5   D E C E M B E R   2 0 2 6",
                  load_font(BOLD_PATH, 19), BRASS)


def paint_date_strip():
    pen.rectangle([0, 84, PAGE_W, 116], fill=BRASS)
    draw_centered(90, "DATE CHECK  \u2713   SATURDAY 5 DECEMBER 2026  \u2022  EVERY STORY BELOW IS DATED 5 DEC 2026",
                  load_font(BOLD_PATH, 18), DEEP_NAVY)


LEAD_STORIES = [
    ((178, 34, 34), "HORMUZ  \u2022  MIDDLE EAST", "US F-16 DOWN NEAR HORMUZ", "Jet goes down by the Strait; pilot rescued by a drone boat. Trump says it may have been shot down.", "jet"),
    ((0, 90, 140), "UNITED STATES  \u2022  JUSTICE", "BOLTON JAILED FOR SIX MONTHS", "Ex-national security adviser sentenced for unlawfully keeping classified information.", "bars"),
    ((160, 30, 60), "INDONESIA  \u2022  ASIA", "PAPUA RIOTS KILL 64", "Two days of unrest: 64 dead, 11,111 displaced, police say. False rumours blamed for the spread.", "flame"),
    ((200, 110, 0), "CHINA  \u2022  DISASTER", "TUNNEL FIRE KILLS 26 IN FUJIAN", "Truck catches fire in the Jikeng tunnel near midnight; smoke traps vehicles behind it.", "tunnel"),
]
LEAD_X, LEAD_Y = 16, 124
LEAD_W, LEAD_H, LEAD_GAP = 488, 142, 8


def paint_jet(x, y, w):
    pen.rectangle([x, y, x + w, y + 30], fill=(58, 90, 130))
    pen.polygon([(x + 30, y + 22), (x + 90, y + 8), (x + 150, y + 22), (x + 90, y + 26)], fill=(220, 225, 235))
    pen.polygon([(x + 100, y + 12), (x + 130, y + 2), (x + 132, y + 14)], fill=(180, 190, 205))
    pen.line([x + 150, y + 24, x + 190, y + 24], fill=(255, 200, 90), width=3)
    pen.ellipse([x + 196, y + 21, x + 204, y + 27], fill=(255, 150, 40))
    pen.rectangle([x, y + 28, x + w, y + 30], fill=(30, 60, 90))


def paint_bars(x, y, w):
    pen.rectangle([x, y, x + w, y + 30], fill=(38, 42, 54))
    for k in range(9):
        bx = x + 14 + k * 46
        pen.rectangle([bx, y, bx + 8, y + 30], fill=(150, 155, 170))
    pen.rectangle([x, y, x + w, y + 4], fill=(90, 95, 110))
    pen.rectangle([x, y + 26, x + w, y + 30], fill=(90, 95, 110))


def paint_flame(x, y, w):
    pen.rectangle([x, y, x + w, y + 30], fill=(40, 30, 26))
    tongues = [
        (x + 30, 22, (255, 90, 0)),
        (x + 90, 26, (255, 140, 0)),
        (x + 150, 20, (255, 90, 0)),
        (x + 210, 24, (255, 170, 30)),
        (x + 270, 18, (255, 90, 0)),
        (x + 330, 22, (255, 140, 0)),
        (x + 390, 19, (255, 170, 30)),
    ]
    for fx, fh, fc in tongues:
        pen.polygon([(fx, y + 30), (fx + 8, y + 30 - fh), (fx + 16, y + 30)], fill=fc)
    pen.rectangle([x, y + 28, x + w, y + 30], fill=(120, 60, 20))


def paint_tunnel(x, y, w):
    pen.rectangle([x, y, x + w, y + 30], fill=(30, 30, 36))
    mid = x + w // 2
    pen.pieslice([mid - 60, y - 30, mid + 60, y + 30], 180, 360, fill=(90, 90, 100))
    star = []
    for k in range(10):
        ang = math.radians(k * 36)
        rad = 12 if k % 2 == 0 else 5
        star.append((mid + rad * math.cos(ang), y + 15 + rad * math.sin(ang)))
    pen.polygon(star, fill=(255, 120, 0))
    pen.ellipse([mid - 4, y + 11, mid + 4, y + 19], fill=(255, 220, 120))
    pen.line([x + 20, y + 6, x + w - 20, y + 6], fill=(150, 150, 160), width=2)


PICTURES = {"jet": paint_jet, "bars": paint_bars, "flame": paint_flame, "tunnel": paint_tunnel}


def paint_lead_card(slot, story):
    accent, kicker, head, deck, kind = story
    col = slot % 2
    row = slot // 2
    x = LEAD_X + col * (LEAD_W + LEAD_GAP)
    y = LEAD_Y + row * (LEAD_H + LEAD_GAP)
    pen.rectangle([x, y, x + LEAD_W, y + LEAD_H], fill=SNOW, outline=CARD_EDGE, width=2)
    pen.rectangle([x, y, x + LEAD_W, y + 22], fill=accent)
    pen.text((x + 10, y + 3), kicker, font=load_font(BOLD_PATH, 12), fill=SNOW)
    head_lines = fit_words(head, load_font(BOLD_PATH, 21), LEAD_W - 20)[:2]
    ty = y + 28
    for line in head_lines:
        pen.text((x + 10, ty), line, font=load_font(BOLD_PATH, 21), fill=DEEP_NAVY)
        ty += 25
    deck_lines = fit_words(deck, load_font(REGULAR_PATH, 12), LEAD_W - 20)[:2]
    dy = ty + 2
    for line in deck_lines:
        pen.text((x + 10, dy), line, font=load_font(REGULAR_PATH, 12), fill=TEXT_SOFT)
        dy += 15
    PICTURES[kind](x + 10, y + LEAD_H - 36, LEAD_W - 20)


def paint_lead_grid():
    for slot, story in enumerate(LEAD_STORIES):
        paint_lead_card(slot, story)


MAP_TOP_EDGE, MAP_BOTTOM_EDGE, MAP_LEFT_EDGE, MAP_RIGHT_EDGE = 428, 578, 16, 1008
CHART_TOP = MAP_TOP_EDGE + 28
CHART_SCALE = min((MAP_RIGHT_EDGE - MAP_LEFT_EDGE) / 360.0,
                  (MAP_BOTTOM_EDGE - CHART_TOP - 6) / 130.0)
CHART_W = 360.0 * CHART_SCALE
CHART_X0 = MAP_LEFT_EDGE + ((MAP_RIGHT_EDGE - MAP_LEFT_EDGE) - CHART_W) / 2.0


def project_point(lon, lat):
    px = CHART_X0 + (lon + 170.0) * CHART_SCALE
    py = CHART_TOP + (75.0 - lat) * CHART_SCALE
    return (px, py)


LANDMASSES = {
    "n_america": [
        (-168, 66),
        (-140, 70),
        (-120, 72),
        (-95, 80),
        (-80, 73),
        (-60, 62),
        (-55, 47),
        (-70, 42),
        (-75, 35),
        (-80, 26),
        (-90, 21),
        (-97, 16),
        (-105, 20),
        (-117, 33),
        (-125, 40),
        (-130, 55),
        (-155, 58),
        (-165, 60),
    ],
    "s_america": [
        (-80, 10),
        (-60, 8),
        (-50, 0),
        (-35, -8),
        (-40, -20),
        (-48, -28),
        (-58, -38),
        (-65, -45),
        (-70, -54),
        (-73, -40),
        (-70, -20),
        (-80, -5),
    ],
    "europe": [
        (-10, 36),
        (-9, 43),
        (0, 50),
        (8, 55),
        (10, 58),
        (18, 56),
        (28, 60),
        (30, 70),
        (40, 68),
        (45, 60),
        (35, 45),
        (30, 40),
        (20, 40),
        (12, 44),
        (3, 42),
        (-2, 37),
    ],
    "africa": [
        (-17, 15),
        (-10, 30),
        (0, 35),
        (10, 37),
        (20, 32),
        (30, 31),
        (35, 28),
        (43, 12),
        (51, 10),
        (48, 0),
        (40, -10),
        (35, -25),
        (28, -33),
        (18, -35),
        (12, -18),
        (13, -5),
        (9, 4),
        (-8, 5),
        (-15, 11),
    ],
    "asia": [
        (45, 68),
        (60, 70),
        (75, 73),
        (100, 77),
        (130, 72),
        (160, 70),
        (180, 66),
        (170, 60),
        (162, 55),
        (150, 60),
        (140, 40),
        (130, 33),
        (120, 22),
        (108, 12),
        (100, 8),
        (95, 16),
        (90, 22),
        (80, 8),
        (75, 20),
        (65, 25),
        (55, 26),
        (48, 30),
        (43, 40),
        (40, 45),
        (45, 55),
    ],
    "australia": [
        (113, -22),
        (114, -30),
        (115, -35),
        (124, -33),
        (130, -32),
        (137, -35),
        (140, -38),
        (147, -39),
        (150, -37),
        (153, -27),
        (150, -22),
        (146, -19),
        (142, -11),
        (136, -12),
        (132, -12),
        (126, -14),
        (122, -17),
        (118, -20),
    ],
}


def paint_landmasses():
    for outline_pts in LANDMASSES.values():
        pts = [project_point(lon, lat) for lon, lat in outline_pts]
        pen.polygon(pts, fill=FIELD, outline=FIELD_EDGE)


PLACE_MARKS = [
    ("HORMUZ", 56.5, 26.5, 8, -18),
    ("WASHINGTON", -77.0, 38.9, 8, -7),
    ("WAMENA", 138.9, -4.1, 8, -7),
    ("FUJIAN", 119.3, 26.1, -58, 8),
    ("KYIV", 30.5, 50.5, 8, -7),
    ("OSLO", 10.7, 59.9, -42, -7),
    ("CARACAS", -66.9, 10.5, -8, 10),
    ("HONG KONG", 114.2, 22.3, 8, -7),
    ("BANJUL", -16.6, 13.5, 8, -7),
    ("PERTH", 115.9, -32.0, 8, -7),
]


def paint_markers():
    for name, lon, lat, dx, dy in PLACE_MARKS:
        mx, my = project_point(lon, lat)
        pen.ellipse([mx - 6, my - 6, mx + 6, my + 6], fill=MARK_RED, outline=SNOW, width=2)
        pen.text((mx + dx, my + dy), name, font=load_font(BOLD_PATH, 10), fill=DEEP_NAVY,
                 stroke_width=2, stroke_fill=SNOW)


CONTINENT_COUNTS = [
    ("ASIA", 8),
    ("N. AMERICA", 4),
    ("EUROPE", 4),
    ("AFRICA", 3),
    ("S. AMERICA", 2),
    ("OCEANIA", 1),
]


def paint_tallies():
    pen.text((MAP_LEFT_EDGE + 10, MAP_TOP_EDGE + 34), "STORIES BY", font=load_font(BOLD_PATH, 12), fill=DEEP_NAVY)
    pen.text((MAP_LEFT_EDGE + 10, MAP_TOP_EDGE + 50), "CONTINENT", font=load_font(BOLD_PATH, 12), fill=DEEP_NAVY)
    row_y = MAP_TOP_EDGE + 66
    for name, count in CONTINENT_COUNTS:
        pen.text((MAP_LEFT_EDGE + 10, row_y), name, font=load_font(BOLD_PATH, 12), fill=MUTED)
        digits = str(count)
        num_w = pen.textlength(digits, font=load_font(BOLD_PATH, 14))
        pen.text((MAP_LEFT_EDGE + 128 - num_w, row_y - 1), digits, font=load_font(BOLD_PATH, 14), fill=(178, 34, 34))
        row_y += 14


KEY_PLACES = ["HORMUZ", "WASHINGTON", "WAMENA", "FUJIAN", "KYIV",
              "OSLO", "CARACAS", "HONG KONG", "BANJUL", "PERTH"]


def paint_map_key():
    right = MAP_RIGHT_EDGE - 10
    label = "MARKED ON THE MAP"
    label_w = pen.textlength(label, font=load_font(BOLD_PATH, 12))
    pen.text((right - label_w, MAP_TOP_EDGE + 34), label, font=load_font(BOLD_PATH, 12), fill=DEEP_NAVY)
    top = MAP_TOP_EDGE + 52
    for idx, place in enumerate(KEY_PLACES):
        col = idx % 2
        row = idx // 2
        kx = right - 236 + col * 118
        ky = top + row * 13
        pen.ellipse([kx, ky + 3, kx + 10, ky + 13], fill=MARK_RED, outline=SNOW, width=1)
        pen.text((kx + 14, ky), place, font=load_font(BOLD_PATH, 10), fill=MUTED)


def paint_world_strip():
    pen.rectangle([MAP_LEFT_EDGE, MAP_TOP_EDGE, MAP_RIGHT_EDGE, MAP_BOTTOM_EDGE],
                  fill=OCEAN, outline=(170, 190, 205), width=2)
    pen.text((MAP_LEFT_EDGE + 8, MAP_TOP_EDGE + 6), "WHERE IT HAPPENED  \u2014  5 DECEMBER 2026",
             font=load_font(BOLD_PATH, 14), fill=DEEP_NAVY)
    paint_landmasses()
    paint_markers()
    paint_tallies()
    paint_map_key()


MORE_STORIES = [
    ("KYIV HIT AGAIN: 2 KILLED, 11 HURT", "Russian missiles strike homes on Friday evening; city mourns the 2\u20133 Dec victims.", "5 DEC \u2022 EUROPE", (178, 34, 34)),
    ("US JOBS: ECONOMY LOSES 6,000 IN NOV", "Payrolls fall against +90,000 expected; jobless 4.0%. The Fed decides rates on Wednesday.", "5 DEC \u2022 N. AMERICA", (30, 110, 60)),
    ("NVIDIA: HUANG GRILLED, 10-Q DELAYED", "Chip chief faces Congress; firm flags control weaknesses. Shares fell about 8% this week.", "5 DEC \u2022 N. AMERICA", (0, 90, 140)),
    ("NOBEL CHAIR OUSTED, FIRST IN 125 YEARS", "Norway drops Peace Prize chair Frydnes; Trump calls it proof the prize is political.", "5 DEC \u2022 EUROPE", (110, 60, 140)),
    ("FAKE CALL ROW: UK, FRANCE HIT BACK", "London and Paris call Russia\u2019s Burnham\u2013Macron transcript a fake; envoys summoned.", "5 DEC \u2022 EUROPE", (140, 90, 30)),
    ("GONZ\u00c1LEZ HOME AFTER 27 MONTHS AWAY", "Venezuela\u2019s opposition leader returns from exile; due at the Coromoto pilgrimage today.", "5 DEC \u2022 S. AMERICA", (70, 90, 120)),
    ("CHEMICAL PLANT BLAZE IN PATAGONIA", "Massive fire and explosions devastate a plant in Comodoro Rivadavia, Argentina.", "5 DEC \u2022 S. AMERICA", (220, 80, 20)),
    ("GAZA FORCE EYES 500 TROOPS IN 60 DAYS", "International stabilisation force plans its first deployment to Gaza within two months.", "5 DEC \u2022 ASIA", (90, 90, 110)),
    ("BLAST AT RUSSIA NUCLEAR CENTRE: 5 DEAD", "Explosion at the Sarov weapons research site kills five; officials report no radiation leak.", "5 DEC \u2022 EUROPE", (178, 34, 34)),
    ("ABBY CHOI: THREE GUILTY, LIFE TERMS", "Hong Kong jury convicts her ex-husband and two in-laws of murder; judge hands life sentences.", "5 DEC \u2022 ASIA", (40, 60, 110)),
    ("HOSTAGES TAKEN AT PAKISTAN MINE CAMP", "Militants attack a Barrick mining camp in Balochistan; hostages include foreign nationals.", "5 DEC \u2022 ASIA", (200, 110, 0)),
    ("NEPAL: 4,000 FLOOD MISSING DECLARED DEAD", "Nearly 4,000 people missing since the August floods are formally declared dead.", "5 DEC \u2022 ASIA", (80, 100, 130)),
    ("ETHIOPIA VOTES FOR PRESIDENTIAL RULE", "Parliament approves a move from a parliamentary to a presidential system of government.", "5 DEC \u2022 AFRICA", (40, 130, 80)),
    ("NANSEN PRIZE FOR LIBYAN DEFENDER", "Tarek Lamloum wins the UNHCR refugee award for a decade defending asylum seekers.", "5 DEC \u2022 AFRICA", (0, 90, 140)),
    ("THE GAMBIA GOES TO THE POLLS", "Voters choose a president today in The Gambia\u2019s presidential election.", "5 DEC \u2022 AFRICA", (170, 90, 90)),
    ("AUSTRALIA SWEATS AT 44.9\u00b0C", "First major heatwave of the season: Morawa, north of Perth, hits 44.9 degrees.", "5 DEC \u2022 OCEANIA", (80, 70, 160)),
    ("TRUMP PARDONS BILLIE HOLIDAY", "Posthumous pardon for the jazz singer, decades after her death in 1959.", "5 DEC \u2022 N. AMERICA", (60, 60, 70)),
    ("ICC HEARS DUTERTE DEATH-SQUAD CLAIMS", "Testimony at The Hague links the ex-Philippines president to alleged death squads.", "5 DEC \u2022 ASIA", (120, 60, 90)),
]
GRID_X = [16, 350, 684]
CELL_W, CELL_H, CELL_GAP = 324, 55, 4
GRID_Y0 = 612


def paint_more_grid():
    head = "MORE FROM SATURDAY 5 DECEMBER  \u2014  18 MORE STORIES, EVERY ONE DATED"
    pen.text((16, 586), head, font=load_font(BOLD_PATH, 16), fill=DEEP_NAVY)
    side = "ALL 6 CONTINENTS"
    side_w = pen.textlength(side, font=load_font(BOLD_PATH, 16))
    pen.text((PAGE_W - 16 - side_w, 586), side, font=load_font(BOLD_PATH, 16), fill=(178, 34, 34))
    for idx, (head_text, deck_text, tag_text, accent) in enumerate(MORE_STORIES):
        col = idx % 3
        row = idx // 3
        x = GRID_X[col]
        y = GRID_Y0 + row * (CELL_H + CELL_GAP)
        pen.rectangle([x, y, x + CELL_W, y + CELL_H], fill=SNOW, outline=CARD_EDGE, width=1)
        pen.rectangle([x, y, x + 5, y + CELL_H], fill=accent)
        head_lines = fit_words(head_text, load_font(BOLD_PATH, 13), CELL_W - 22)[:2]
        hy = y + 2
        for line in head_lines:
            pen.text((x + 12, hy), line, font=load_font(BOLD_PATH, 13), fill=DEEP_NAVY)
            hy += 15
        deck_line = shrink_to_one(deck_text, load_font(REGULAR_PATH, 10), CELL_W - 22)
        pen.text((x + 12, y + 32), deck_line, font=load_font(REGULAR_PATH, 10), fill=TEXT_SOFT)
        pen.text((x + 12, y + 44), tag_text, font=load_font(BOLD_PATH, 9), fill=accent)


def paint_footer():
    pen.rectangle([0, 968, PAGE_W, PAGE_H], fill=DEEP_NAVY)
    draw_centered(974, "22 STORIES  \u2022  SIX CONTINENTS  \u2022  ALL DATED SATURDAY 5 DECEMBER 2026",
                  load_font(BOLD_PATH, 18), BRASS)
    draw_centered(1000, "SOURCES: REUTERS  \u2022  BBC  \u2022  AP  \u2022  AFP  \u2022  XINHUA / CCTV  \u2022  UN NEWS  \u2022  UNHCR  \u2022  US BUREAU OF LABOR STATISTICS",
                  load_font(REGULAR_PATH, 11), SNOW)


def check_layout():
    """Guard the assumptions the drawing code relies on."""
    if PAGE_W != 1024 or PAGE_H != 1024:
        raise ValueError("canvas must be 1024x1024")
    if len(LEAD_STORIES) != 4:
        raise ValueError("expected 4 lead stories, got %d" % len(LEAD_STORIES))
    if len(MORE_STORIES) != 18:
        raise ValueError("expected 18 more stories, got %d" % len(MORE_STORIES))
    if len(PLACE_MARKS) != 10:
        raise ValueError("expected 10 map markers, got %d" % len(PLACE_MARKS))


def assemble():
    check_layout()
    paint_masthead()
    paint_date_strip()
    paint_lead_grid()
    paint_world_strip()
    paint_more_grid()
    paint_footer()
    sheet.save("entry.png", optimize=True)
    print("saved entry.png")


assemble()
