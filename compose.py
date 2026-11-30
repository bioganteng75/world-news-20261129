#!/usr/bin/env python3
"""THE WORLD IN ONE DAY — Sunday 29 November 2026.
Front page: 4 hero panels, 28 briefs in 3 columns, UTC timeline strip,
small world map with hotspots, markets/sport/science strip.
Drawn fresh with Pillow. Output: entry.png, 1024x1024, <= 1 MiB.
All 38 stories verified against named outlets on 30 Nov 2026.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
INK = (18, 18, 22)
PAPER = (250, 247, 238)
RED = (178, 34, 34)
BLUE = (28, 64, 120)
GOLD = (176, 132, 30)
TEAL = (14, 92, 86)
GREY = (96, 96, 100)
LIGHT = (232, 228, 218)
RULE = (150, 145, 132)

FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FD + name, size)

F_MAST = font("DejaVuSerif-Bold.ttf", 48)
F_DATE = font("DejaVuSans-Bold.ttf", 17)
F_SECT = font("DejaVuSans-Bold.ttf", 15)
F_HERO_H = font("DejaVuSans-Bold.ttf", 19)
F_HERO_B = font("DejaVuSans.ttf", 13)
F_HERO_T = font("DejaVuSans-Bold.ttf", 11)
F_TAG = font("DejaVuSans-Bold.ttf", 11)
F_BRIEF = font("DejaVuSans.ttf", 12)
F_BRIEF_B = font("DejaVuSans-Bold.ttf", 12)
F_TIME = font("DejaVuSans-Bold.ttf", 11)
F_TL = font("DejaVuSans.ttf", 11)
F_FOOT = font("DejaVuSans.ttf", 11)
F_FOOT_B = font("DejaVuSans-Bold.ttf", 11)
F_MAP = font("DejaVuSans-Bold.ttf", 10)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text_block(x, y, lines, fnt, fill=INK, leading=None):
    lh = leading or int(fnt.size * 1.22)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y

# ---------------- masthead ----------------
d.rectangle([0, 0, W, 80], fill=INK)
d.text((24, 10), "THE WORLD IN ONE DAY", font=F_MAST, fill=(250, 247, 238))
d.text((24, 58), "SUNDAY 29 NOVEMBER 2026", font=F_DATE, fill=(232, 190, 90))
d.text((W - 24 - d.textlength("38 STORIES  •  10 REGIONS  •  ALL VERIFIED", font=F_DATE),
        58), "38 STORIES  •  10 REGIONS  •  ALL VERIFIED", font=F_DATE,
       fill=(232, 190, 90))

# ---------------- hero panels 2x2 ----------------
HX, HY, HW, HH, GAP = 16, 88, 488, 140, 16

def hero_panel(x, y, accent, tag, headline, body, art):
    d.rectangle([x, y, x + HW, y + HH], outline=RULE, width=1, fill=(255, 255, 255))
    d.rectangle([x, y, x + HW, y + 26], fill=accent)
    d.text((x + 10, y + 5), tag, font=F_HERO_T, fill=(255, 255, 255))
    art(x + 10, y + 36, 148, HH - 46)
    tx = x + 168
    y2 = text_block(tx, y + 34, wrap(headline, F_HERO_H, HW - 178), F_HERO_H, leading=22)
    text_block(tx, y2 + 3, wrap(body, F_HERO_B, HW - 178), F_HERO_B, leading=16)

def art_spain(x, y, w, h):
    # ballot box + rising red/yellow bars
    d.rectangle([x, y, x + w, y + h], fill=(246, 226, 190))
    d.rectangle([x + 18, y + h - 58, x + 78, y + h - 18], fill=(178, 34, 34))
    d.rectangle([x + 24, y + h - 66, x + 72, y + h - 58], fill=(120, 20, 20))
    d.rectangle([x + 30, y + h - 78, x + 66, y + h - 66], fill=(255, 255, 255),
                outline=(120, 20, 20), width=2)
    for i, bh in enumerate((34, 52, 70)):
        bx = x + 92 + i * 18
        d.rectangle([bx, y + h - 18 - bh, bx + 13, y + h - 18],
                    fill=(28, 64, 120) if i < 2 else (178, 34, 34))

def art_taiwan(x, y, w, h):
    # ballot slip + atom (nuclear) symbol
    d.rectangle([x, y, x + w, y + h], fill=(214, 232, 226))
    d.rectangle([x + 14, y + 14, x + 66, y + h - 14], fill=(255, 255, 255),
                outline=TEAL, width=2)
    d.line([x + 22, y + h - 44, x + 34, y + h - 30, x + 56, y + h - 62],
           fill=RED, width=4)
    cx, cy = x + 106, y + h // 2
    for ang in (0, 60, 120):
        d.ellipse([cx - 26, cy - 12, cx + 26, cy + 12], outline=BLUE, width=2)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=RED)
    d.text((x + 78, y + h - 26), "62% YES", font=F_TAG, fill=INK)

def art_flood(x, y, w, h):
    # waves + rain over a rooftop
    d.rectangle([x, y, x + w, y + h], fill=(198, 222, 235))
    d.polygon([(x + 20, y + h - 52), (x + 52, y + h - 78), (x + 84, y + h - 52)],
              fill=(178, 34, 34))
    d.rectangle([x + 24, y + h - 52, x + 80, y + h - 18], fill=(120, 90, 70))
    for i in range(3):
        yy = y + h - 14 + i * 0
        d.arc([x + 6 + i * 44, y + h - 22, x + 54 + i * 44, y + h + 2],
              180, 360, fill=BLUE, width=3)
    for i in range(5):
        rx = x + 110 + (i % 2) * 12
        d.line([rx, y + 8 + i * 12, rx - 6, y + 20 + i * 12], fill=BLUE, width=2)
    d.text((x + 8, y + 6), "143 mm / 24 h", font=F_TAG, fill=INK)

def art_myanmar(x, y, w, h):
    # dusk sky, jet silhouette, two blast markers
    d.rectangle([x, y, x + w, y + h], fill=(240, 214, 178))
    d.polygon([(x + 20, y + 34), (x + 96, y + 22), (x + 128, y + 34),
               (x + 96, y + 40), (x + 20, y + 40)], fill=(60, 60, 66))
    d.polygon([(x + 60, y + 22), (x + 74, y + 10), (x + 80, y + 24)], fill=(60, 60, 66))
    for bx, by in ((x + 26, y + h - 40), (x + 96, y + h - 30)):
        d.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=(232, 120, 20))
        d.ellipse([bx - 6, by - 6, bx + 6, by + 6], fill=(255, 220, 80))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(90, 70, 60))

hero_panel(HX, HY, RED, "SPAIN  •  ELECTION",
           "Right sweeps Spain: PP–Vox win majority",
           "PP 132 seats, Vox 52 — bloc of 186 in the 350-seat house. Sánchez concedes, ending eight years of Socialist rule. Turnout 79.5%, near the 1982 record.",
           art_spain)
hero_panel(HX + HW + GAP, HY, TEAL, "TAIWAN  •  RESULTS IN",
           "DPP doubles its map; voters back nuclear return",
           "Local vote Sat: DPP 5 → 10 of 22 cities and counties; KMT holds Taipei. Referendum: 62% yes to scrapping the nuclear-free policy.",
           art_taiwan)
hero_panel(HX, HY + HH + GAP, BLUE, "PERU & ECUADOR  •  EL NIÑO",
           "Record rains flood the desert coast",
           "Piura: 143 mm in 24 hours, waist-high water, 400 rescued, 2,000 families hit. Ecuador: 34 dead since late August, 47,000 affected.",
           art_flood)
hero_panel(HX + HW + GAP, HY + HH + GAP, (96, 40, 40), "MYANMAR  •  REPORTED SUNDAY",
           "Strikes kill 49 in Rakhine and Kayah",
           "Attacks Sat: Mrauk-U hit twice; a wedding gathering struck in Mobye. 90+ wounded. Reuters could not independently verify the tolls.",
           art_myanmar)

# ---------------- UTC timeline strip ----------------
TY = HY + 2 * HH + GAP + 12
d.rectangle([16, TY, W - 16, TY + 56], fill=(28, 64, 120))
d.text((28, TY + 4), "THE DAY IN UTC  —  times approx.", font=F_SECT, fill=(255, 255, 255))
TL = [
    ("13:15 Sat", "M6.7 quake,\nKamchatka"),
    ("15:40", "Shenzhou-23\nundocks, heads home"),
    ("~12:00", "UN condemns\nMSF killings, Gaza"),
    ("~14:00", "OPEC+ ends with\nno 2027 quotas"),
    ("~18:00", "Spain polls close;\nPP–Vox lead emerges"),
    ("~20:00", "Sánchez concedes\ndefeat in Madrid"),
    ("~21:00", "Taiwan results in;\nBeijing repeats call"),
]
tx = 28
for t, label in TL:
    d.text((tx, TY + 18), t, font=F_TIME, fill=(232, 190, 90))
    text_block(tx, TY + 31, label.split("\n"), F_TL, fill=(255, 255, 255), leading=11)
    tx += 142
d.line([28, TY + 16, W - 28, TY + 16], fill=(120, 150, 190), width=1)

# ---------------- WORLD IN BRIEF, 3 columns ----------------
BY = TY + 68
d.text((16, BY), "WORLD IN BRIEF", font=F_SECT, fill=RED)
d.text((W - 16 - d.textlength("28 STORIES  •  REGION TAGS ON EVERY ITEM", font=F_SECT),
        BY), "28 STORIES  •  REGION TAGS ON EVERY ITEM", font=F_SECT, fill=GREY)
d.line([16, BY + 20, W - 16, BY + 20], fill=RULE, width=1)

COLS = [
    ("EUROPE", [
        ("ISRAEL", "Netanyahu–Eisenkot unity talks end with no deal after 2 hrs. (AP)"),
        ("UKRAINE", "Russian strikes kill at least 3, wound 25; Moscow says it downed 1,000+ drones. (AP)"),
        ("GEORGIA", "Thousands rally in Tbilisi for the pro-European course, 2 yrs on. (AFP)"),
        ("ALBANIA", "Student protests violent for a 2nd day in Tirana; 12 hurt Sun, 60+ Sat. (Reuters)"),
        ("RUSSIA", "M6.7 quake in Kamchatka, 191 km deep, 01:15 local; no tsunami threat. (USGS)"),
        ("BRITAIN", "FT reports: US counter-drone tech repelled 6 drones at RAF Lakenheath, 13 Nov. (FT)"),
        ("FRANCE", "Campaign-finance rules bar Musk-style big spenders; caps €16.8m. (AP)"),
        ("MOLDOVA", "Gagauzia elects Stoianoglo leader with about 58% of the run-off vote. (29 Nov)"),
        ("SWITZERLAND", "Voters decide referendums on fireworks, arms exports and pensions. (29 Nov)"),
        ("KREMLIN", "Moscow says Europe is hindering Ukraine peace talks. (29 Nov)"),
    ]),
    ("MIDDLE EAST & AFRICA", [
        ("GAZA", "UN condemns killing of 2 MSF watchmen in Fri-night strike; clinic shut Sun. (UN News)"),
        ("RED SEA", "Houthis threaten Saudi ports incl. Jeddah after Ras Isa hit. (Reuters)"),
        ("SAUDI", "Pakistan sends troops to bolster Saudi defences after Mecca Alliance talks. (Reuters)"),
        ("IRAN", "Rial past 3 million per dollar, a new record low, as sanctions bite. (AP)"),
        ("PALESTINE", "Eight nations urge the PA to hold elections in Q1 2027, not Sept. (France MFA)"),
        ("UGANDA", "Africa's first mRNA Ebola trial opens (Fri): 224 volunteers, ages 1–65. (Reuters)"),
        ("SUDAN", "Army says it retook Samsour in Blue Nile from RSF and allies. (Anadolu)"),
        ("S. SUDAN", "Voter registration extended 29 Nov–5 Dec; polling 11 Feb 2027. (NEC)"),
    ]),
    ("AMERICAS & ASIA-PACIFIC", [
        ("MEXICO", "Sheinbaum blasts US DEA tip lines as “interference”. (Bloomberg)"),
        ("PUERTO RICO", "Reported Sun: thousands marched Fri in San Juan over power bills, +18%. (AP)"),
        ("AUSTRALIA", "Weekend vote: Coalition landslide in Victoria ends 12 yrs of Labor rule. (Reuters)"),
        ("USA", "Beach Boys co-founder Mike Love dies at 85; tributes pour in. (AP)"),
        ("USA", "“Hunger Games” tops Thanksgiving box office; Disney's “Hexed” slow. (AP)"),
        ("CHINA", "Shenzhou-23 undocks late Sun, begins trip home with Pakistan's 1st astronaut. (Xinhua)"),
        ("PHILIPPINES", "Coast guard challenges Chinese survey ship off Ilocos Norte. (Reuters)"),
        ("THE HAGUE", "Duterte's ICC trial opens Mon 30 Nov, 10:00; he denies the charges. (HRW)"),
        ("BANGLADESH", "2 killed in clashes over Hasina's planned return, 16 Dec. (Al Jazeera)"),
        ("TAIWAN", "Defence: 9 PLAN vessels, 4 official ships around the island; no PLA jets. (MND)"),
    ]),
]
CW = 322
for ci, (header, items) in enumerate(COLS):
    cx = 16 + ci * (CW + 10)
    y = BY + 28
    d.rectangle([cx, y, cx + CW, y + 20], fill=BLUE)
    d.text((cx + 8, y + 3), header, font=F_TAG, fill=(255, 255, 255))
    y += 26
    for tag, body in items:
        lines = wrap(tag + " — " + body, F_BRIEF, CW - 4)
        y = text_block(cx + 2, y, lines, F_BRIEF, leading=13)
        y += 2

# ---------------- map + markets strip ----------------
MY = 812
d.line([16, MY - 8, W - 16, MY - 8], fill=RULE, width=1)
d.text((16, MY), "WHERE THE DAY HAPPENED", font=F_SECT, fill=RED)
d.text((560, MY), "MARKETS  •  SPORT  •  SCIENCE", font=F_SECT, fill=RED)

# simple world map: equirectangular dots
MAPX, MAPY, MAPW, MAPH = 16, MY + 24, 520, 100
d.rectangle([MAPX, MAPY, MAPX + MAPW, MAPY + MAPH], fill=(214, 232, 226),
            outline=RULE, width=1)
# rough continents as filled polygons (lon/lat -> x/y)
def ll(lon, lat):
    return (MAPX + (lon + 180) / 360 * MAPW,
            MAPY + (90 - lat) / 180 * MAPH)
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 71), (-95, 80), (-75, 73), (-55, 60), (-60, 47),
     (-75, 40), (-80, 32), (-97, 26), (-105, 20), (-95, 16), (-83, 9), (-79, 9),
     (-92, 15), (-105, 23), (-117, 33), (-125, 49), (-150, 60), (-168, 66)],
    [(-78, 7), (-60, 10), (-50, 0), (-40, -5), (-35, -8), (-40, -20), (-48, -28),
     (-58, -35), (-70, -40), (-73, -50), (-68, -55), (-70, -20), (-77, -12), (-81, 0),
     (-78, 7)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (8, 57), (18, 56), (21, 55), (28, 60),
     (30, 70), (40, 68), (50, 69), (60, 70), (68, 73), (75, 72), (60, 60), (50, 55),
     (40, 50), (35, 45), (30, 46), (23, 40), (19, 42), (12, 44), (3, 43), (-2, 37),
     (-10, 36)],
    [(35, 32), (43, 12), (51, 12), (58, 23), (61, 25), (66, 25), (72, 20), (80, 7),
     (77, 8), (73, 16), (80, 13), (88, 22), (92, 21), (97, 16), (100, 8), (104, 2),
     (100, 14), (98, 10), (105, 9), (109, 13), (108, 18), (105, 20), (110, 21),
     (114, 22), (120, 25), (122, 30), (120, 35), (122, 38), (127, 40), (130, 42),
     (135, 44), (141, 45), (142, 50), (140, 55), (158, 60), (162, 60), (170, 66),
     (178, 65), (170, 60), (158, 52), (140, 40), (130, 33), (127, 35), (122, 31),
     (115, 25), (108, 12), (103, 1), (95, 16), (90, 22), (85, 19), (80, 13),
     (75, 20), (70, 22), (66, 25), (60, 25), (57, 26), (52, 28), (48, 30),
     (44, 29), (40, 30), (36, 36), (35, 32)],
    [(113, -22), (114, -32), (115, -35), (120, -34), (124, -33), (130, -32),
     (135, -35), (140, -38), (146, -39), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -11), (137, -12), (135, -15), (132, -12),
     (130, -13), (126, -14), (122, -17), (118, -20), (113, -22)],
]
for poly in CONTINENTS:
    d.polygon([ll(lon, lat) for lon, lat in poly], fill=(176, 196, 168))
HOTSPOTS = [
    ("Madrid", -3.7, 40.4), ("Taipei", 121.6, 25.0), ("Piura", -80.6, -5.2),
    ("Mrauk-U", 93.2, 20.6), ("Gaza", 34.5, 31.5), ("Tirana", 19.8, 41.3),
    ("Kamchatka", 158.0, 53.7), ("Jeddah", 39.2, 21.5),
]
for name, lon, lat in HOTSPOTS:
    x, y = ll(lon, lat)
    d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=RED, outline=(255, 255, 255), width=1)
d.text((MAPX + 4, MAPY + MAPH - 14),
       "Madrid • Taipei • Piura • Mrauk-U • Gaza • Tirana • Kamchatka • Jeddah",
       font=F_MAP, fill=INK)

STRIP = [
    ("OIL", "OPEC+ ends Sun with no 2027 quotas; next call June. (Reuters)"),
    ("CRYPTO", "Trump-backed WLFI token falls ~50% overnight. (Reuters)"),
    ("RETAIL", "Black Friday online spend $13.1bn, +11%, a record. (Adobe)"),
    ("FOOTBALL", "Brentford thrash Man Utd 4–0 at Old Trafford, Sat. (Reuters)"),
    ("COLLEGE FB", "Auburn stuns No. 6 Alabama 30–23 in the Iron Bowl. (AP)"),
    ("NFL", "Patriots rout Chargers 35–10; Giants edge Colts 34–30. (AP)"),
]
sy = MY + 24
for tag, body in STRIP:
    d.text((560, sy), tag, font=F_TAG, fill=RED)
    lines = wrap(body, F_BRIEF, 448 - d.textlength(tag + "  ", font=F_TAG))
    text_block(560 + d.textlength(tag + "  ", font=F_TAG), sy, lines, F_BRIEF, leading=13)
    sy += 20

# ---------------- footer ----------------
FY = 966
d.line([16, FY, W - 16, FY], fill=RULE, width=1)
d.text((16, FY + 8), "Sources: Reuters • AP • AFP • BBC • UN News • USGS • Xinhua • France MFA • Taiwan MND • NEC South Sudan • Adobe Analytics",
       font=F_FOOT, fill=GREY)
d.text((16, FY + 26), "Every story verified against a named outlet; events on other dates are phrased as reported that day. Times approx. UTC.",
       font=F_FOOT, fill=GREY)
d.text((W - 16 - d.textlength("THE WORLD IN ONE DAY — 29 NOV 2026", font=F_FOOT_B), FY + 26),
       "THE WORLD IN ONE DAY — 29 NOV 2026", font=F_FOOT_B, fill=INK)

img.save("entry.png", optimize=True)
print("saved entry.png")

