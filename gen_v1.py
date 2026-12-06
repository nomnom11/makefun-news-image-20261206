#!/usr/bin/env python3
"""Generator v1 — news-image-20261206: 'Sunday 6 December 2026 — The World in One Day'.
Fresh-written in this Builder session. PIL-only, deterministic, no network.
Output: 1024x1024 PNG mode P (<50 KB target), readable at 300 px.
Layout: masthead + chess lead strip + Fort Hood strip + world-map/scenes row
+ 6x6 grid of date-labelled story panels (36) = 38 audited stories total.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry", "entry.png")

FD = "/usr/share/fonts/truetype/dejavu"
def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

F_SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
F_SANS_B = lambda s: F("DejaVuSans-Bold.ttf", s)
F_SANS = lambda s: F("DejaVuSans.ttf", s)

# Palette: newspaper — paper, navy masthead, red lead, day chips.
PAPER = (250, 246, 236)
INK = (18, 22, 34)
NAVY = (16, 32, 66)
NAVY2 = (24, 48, 92)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
WHITE = (255, 255, 255)
GREY = (90, 92, 100)
LINE = (120, 118, 108)
PANEL_BG = (255, 253, 247)
CHIP = {"SUN": (178, 34, 34), "SAT": (24, 64, 140), "FRI": (28, 110, 60),
        "THU": (96, 96, 96)}

# (day, icon, headline lines, sub/detail) — 36 grid panels, all date-checked.
PANELS = [
    ("SUN", "flag", ["FINLAND MARKS", "109TH INDEPENDENCE", "DAY"], "torchlight, flags"),
    ("SUN", "vote", ["SPAIN'S", "CONSTITUTION DAY"], "1978 charter"),
    ("SUN", "star", ["ST NICHOLAS DAY", "ADVENT II", "HANUKKAH DAY 3"], "festivals"),
    ("SUN", "shield", ["UKRAINE ARMED", "FORCES DAY"], "6 December"),
    ("SAT", "missile", ["KYIV HIT 5TH", "STRAIGHT DAY"], "12+ killed, dam hit"),
    ("SAT", "mine", ["PAKISTAN MINE", "SIEGE ENDS"], "8 hostages executed"),
    ("SAT", "bitcoin", ["BITCOIN CRASHES", "BELOW $42,000"], "down 30% in 3 days"),
    ("SAT", "vote", ["PSOE RATIFIES", "CARETAKER TEAM"], "Armengol to lead"),
    ("SAT", "oil", ["IRGC CLAIMS 5", "TANKERS EXPLODED"], "Hormuz — unverified"),
    ("SAT", "virus", ["EBOLA IN EASTERN", "CONGO"], "6,209 dead — WHO"),
    ("SAT", "atom", ["ZAPORIZHZHIA", "NUCLEAR PLANT"], "power restored"),
    ("SAT", "congress", ["U.S. CONGRESS", "SPEEDS NUCLEAR", "PERMITS"], "BAAJA passes"),
    ("FRI", "fire", ["CHINA TUNNEL", "FIRE KILLS 26"], "toll confirmed Sat"),
    ("FRI", "gavel", ["EISENKOT REJECTS", "NETANYAHU UNITY", "OFFER"], "Israel politics"),
    ("FRI", "atom", ["5 KILLED AT", "RUSSIA NUCLEAR", "CENTRE"], "Sarov fire"),
    ("FRI", "chart", ["NVIDIA DELAYS", "FILING"], "AI stocks routed"),
    ("FRI", "jobs", ["U.S. LOSES", "6,000 JOBS"], "jobless rate 4.0%"),
    ("FRI", "bank", ["INDIA HIKES RATE", "TO 6.00%"], "RBI, +50bp"),
    ("FRI", "bitcoin", ["BITCOIN FALLS", "BELOW $50,000"], "first time in 2 yrs"),
    ("FRI", "oil", ["IRGC CLAIMS 3", "TANKERS HIT MINES"], "Hormuz — unverified"),
    ("FRI", "flag", ["KIM HEADS HOME"], "first state visit"),
    ("FRI", "gavel", ["DUTERTE TRIAL", "DAY 5"], "UN rapporteur testifies"),
    ("FRI", "chess", ["CHESS GAME 9", "ENDS DRAWN"], "Sindarov leads 5.5-3.5"),
    ("FRI", "fire", ["PAPUA RIOTS", "KILL AT LEAST 62"], "Indonesia"),
    ("FRI", "flag", ["GONZALEZ RETURNS", "TO VENEZUELA"], "after exile"),
    ("FRI", "gavel", ["YOON SENTENCE", "CUT TO 23 YEARS"], "South Korea"),
    ("THU", "storm", ["STRONGEST EL", "NINO ON RECORD"], "Nov passes +2C"),
    ("THU", "gavel", ["NORWAY OUSTS", "NOBEL PEACE CHAIR"], "first in 125 years"),
    ("THU", "storm", ["GAZA STORM", "FLOODS 20,000", "TENTS"], "boy, 5, drowns"),
    ("THU", "vote", ["INDIA PASSES", "WOMEN'S", "RESERVATION BILLS"], "parliament"),
    ("FRI", "boat", ["SENEGAL MIGRANT", "BOAT SINKS"], "100+ feared dead"),
    ("FRI", "storm", ["CALIFORNIA", "STORM KILLS 3"], "atmospheric river"),
    ("FRI", "chart", ["FRANCE: 5.6M", "IN POVERTY"], "new figures"),
    ("FRI", "storm", ["NEPAL FLOODS", "KILL 5,366"], "monsoon toll"),
    ("FRI", "oil", ["TRUMP-PUTIN", "DIESEL DEAL FAILS"], "sanctions bite"),
    ("THU", "quake", ["QUAKE M5.5", "HITS TURKEY"], "Corum province"),
]

def wrap(draw, text, font, max_w):
    """Greedy word wrap to max width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_icon(d, kind, cx, cy, s, col):
    """Simple geometric pictogram centred at (cx, cy), size s, colour col."""
    x0, y0, x1, y1 = cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2
    if kind == "chess":
        for r in range(4):
            for c in range(4):
                if (r + c) % 2 == 0:
                    d.rectangle([x0 + c * s // 4, y0 + r * s // 4,
                                 x0 + (c + 1) * s // 4, y0 + (r + 1) * s // 4], fill=col)
        d.rectangle([x0, y0, x1, y1], outline=INK, width=2)
    elif kind == "flag":
        d.rectangle([cx - 2, y0, cx + 2, y1], fill=col)
        d.polygon([(cx + 2, y0), (x1, y0 + s // 4), (cx + 2, y0 + s // 2)], fill=RED)
    elif kind == "star":
        d.ellipse([x0, y0, x1, y1], outline=col, width=3)
        d.polygon([(cx, y0 + 3), (cx + 4, cy - 2), (x1 - 2, cy - 2), (cx + 5, cy + 3),
                   (cx + 8, y1 - 3), (cx, cy + 5), (cx - 8, y1 - 3), (cx - 5, cy + 3),
                   (x0 + 2, cy - 2), (cx - 4, cy - 2)], fill=GOLD)
    elif kind == "shield":
        d.polygon([(cx, y0), (x1, y0 + s // 4), (x1, y0 + s // 2),
                   (cx, y1), (x0, y0 + s // 2), (x0, y0 + s // 4)], outline=col, width=3)
        d.line([cx - s // 4, cy, cx + s // 4, cy], fill=col, width=3)
    elif kind == "missile":
        d.polygon([(cx, y0), (x1, cy), (cx, y1), (x0 + 4, cy)], fill=col)
        d.line([x0, cy + s // 4, cx - 4, cy + s // 4], fill=RED, width=3)
    elif kind == "mine":
        d.rectangle([x0 + 4, y0 + s // 3, x1 - 4, y1 - 4], fill=col)
        d.polygon([(x0 + 4, y0 + s // 3), (cx, y0), (x1 - 4, y0 + s // 3)], fill=col)
        d.line([cx, y0, cx, y0 - 6], fill=INK, width=2)
    elif kind == "bitcoin":
        d.ellipse([x0, y0, x1, y1], outline=col, width=3)
        d.text((cx, cy), "B", font=F_SANS_B(s - 8), fill=col, anchor="mm")
    elif kind == "vote":
        d.rectangle([x0, y0, x1, y1], outline=col, width=3)
        d.line([x0 + 4, cy, cx - 2, y1 - 5, x1 - 4, y0 + 5], fill=RED, width=3)
    elif kind == "oil":
        d.ellipse([x0, y0 + s // 3, x1, y1], fill=col)
        d.polygon([(cx - 6, y0 + s // 3), (cx, y0), (cx + 6, y0 + s // 3)], fill=col)
    elif kind == "virus":
        d.ellipse([x0 + 5, y0 + 5, x1 - 5, y1 - 5], outline=col, width=3)
        for a in range(8):
            import math
            ang = a * math.pi / 4
            d.line([cx + int(10 * math.cos(ang)), cy + int(10 * math.sin(ang)),
                    cx + int(15 * math.cos(ang)), cy + int(15 * math.sin(ang))],
                   fill=col, width=2)
    elif kind == "atom":
        d.ellipse([x0, y0, x1, y1], outline=col, width=2)
        d.ellipse([x0 + 5, y0, x1 - 5, y1], outline=col, width=2)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=col)
    elif kind == "congress":
        d.polygon([(x0, y1), (x1, y1), (cx, y0)], fill=col)
        d.rectangle([x0, y1 - 4, x1, y1], fill=col)
    elif kind == "fire":
        d.polygon([(cx, y0), (x1 - 2, cy), (cx + 4, y1), (cx - 4, y1),
                   (x0 + 2, cy)], fill=RED)
        d.ellipse([cx - 4, cy, cx + 4, cy + 8], fill=GOLD)
    elif kind == "gavel":
        d.line([x0, y1, x1, y0], fill=col, width=5)
        d.rectangle([x0 + 2, y1 - 8, x1 - 2, y1 - 3], fill=col)
    elif kind == "chart":
        pts = [(x0, y1 - 4), (cx - 6, cy + 2), (cx, cy - 6), (cx + 6, cy), (x1, y0 + 4)]
        d.line(pts, fill=col, width=3, joint="curve")
        d.line([x0, y1, x1, y1], fill=INK, width=2)
    elif kind == "jobs":
        d.rectangle([x0 + 3, y0 + s // 3, x1 - 3, y1], outline=col, width=3)
        d.rectangle([x0 + 3, y0, x1 - 3, y0 + s // 3], fill=col)
    elif kind == "bank":
        d.polygon([(x0, cy), (cx, y0), (x1, cy)], fill=col)
        for i in range(3):
            px = x0 + 4 + i * (s - 8) // 2
            d.rectangle([px, cy + 3, px + 3, y1 - 4], fill=col)
        d.rectangle([x0, y1 - 4, x1, y1], fill=col)
    elif kind == "storm":
        d.ellipse([x0 + 2, y0 + 4, x1 - 6, cy + 6], fill=col)
        d.line([cx - 6, cy + 8, cx, y1 - 2, cx + 6, cy + 8], fill=GOLD, width=3)
    elif kind == "boat":
        d.polygon([(x0, cy), (x1, cy), (cx + 6, y1 - 2), (cx - 6, y1 - 2)], fill=col)
        d.line([cx, cy, cx, y0 + 2], fill=col, width=2)
        d.polygon([(cx, y0 + 2), (cx + 8, cy - 2), (cx, cy - 2)], fill=RED)
    elif kind == "quake":
        d.line([x0, y1, cx - 4, cy + 2, cx + 2, cy - 4, x1, y0 + 6], fill=col, width=3)
    else:
        d.ellipse([x0, y0, x1, y1], outline=col, width=3)

def draw_masthead(d):
    d.rectangle([16, 12, W - 16, 116], fill=NAVY)
    d.rectangle([16, 12, W - 16, 116], outline=GOLD, width=2)
    d.text((W // 2, 30), "SUNDAY 6 DECEMBER 2026", font=F_SERIF_B(44),
           fill=WHITE, anchor="mt")
    d.text((W // 2, 82), "THE WORLD IN ONE DAY  ·  38 AUDITED, DATE-CHECKED STORIES",
           font=F_SANS_B(19), fill=GOLD, anchor="mt")
    d.text((W // 2, 106), "EVERY STORY HAPPENED, WAS FIRST REPORTED, OR IS HAPPENING TODAY — SUN = TODAY · SAT = YESTERDAY · FRI = FRIDAY",
           font=F_SANS(11), fill=(200, 208, 225), anchor="mt")

def draw_lead_chess(d):
    y0, y1 = 124, 224
    d.rectangle([16, y0, W - 16, y1], fill=(255, 244, 224), outline=RED, width=3)
    # chessboard scene, left
    bx, by, bs = 28, y0 + 10, 80
    for r in range(8):
        for c in range(8):
            col = INK if (r + c) % 2 == 0 else WHITE
            d.rectangle([bx + c * bs // 8, by + r * bs // 8,
                         bx + (c + 1) * bs // 8, by + (r + 1) * bs // 8], fill=col)
    d.rectangle([bx, by, bx + bs, by + bs], outline=INK, width=2)
    # two kings on the board (drawn crowns — glyph fonts lack chess pieces)
    def crown(cx, cy, col):
        d.polygon([(cx - 9, cy + 8), (cx - 9, cy - 2), (cx - 4, cy + 3),
                   (cx, cy - 7), (cx + 4, cy + 3), (cx + 9, cy - 2),
                   (cx + 9, cy + 8)], fill=col)
        d.rectangle([cx - 9, cy + 8, cx + 9, cy + 11], fill=col)
    crown(bx + 18, by + 16, WHITE)
    crown(bx + 62, by + 62, INK)
    tx = 126
    d.text((tx, y0 + 10), "WORLD CHESS — GAME 10 TODAY, 3 PM CET",
           font=F_SANS_B(24), fill=RED)
    d.text((tx, y0 + 42), "Gukesh (White) must win · Sindarov leads 5.5–3.5,",
           font=F_SANS_B(17), fill=INK)
    d.text((tx, y0 + 64), "two points from the world title · Geneva",
           font=F_SANS_B(17), fill=INK)
    d.text((tx, y0 + 86), "SUN · LIVE TODAY 15:00 CET / 21:00 WIB — RESULT NOT YET KNOWN",
           font=F_SANS(12), fill=GREY)

def draw_fort_hood(d):
    y0, y1 = 232, 316
    d.rectangle([16, y0, W - 16, y1], fill=(232, 236, 244), outline=NAVY2, width=2)
    # firing-squad silhouette scene, left
    sx = 28
    d.rectangle([sx, y0 + 14, sx + 84, y1 - 14], fill=NAVY2)
    for i in range(4):
        px = sx + 12 + i * 18
        d.ellipse([px, y0 + 30, px + 8, y0 + 38], fill=WHITE)
        d.rectangle([px - 1, y0 + 39, px + 9, y0 + 58], fill=WHITE)
        d.line([px + 4, y0 + 44, px + 16, y0 + 38], fill=GOLD, width=2)
    d.text((sx + 42, y1 - 22), "FORT HOOD", font=F_SANS_B(10), fill=GOLD, anchor="mm")
    tx = 126
    d.text((tx, y0 + 8), "FIRST U.S. MILITARY EXECUTION IN 65 YEARS",
           font=F_SANS_B(22), fill=NAVY)
    d.text((tx, y0 + 38), "Nidal Hasan executed by firing squad Saturday, 1:17 PM CT —",
           font=F_SANS_B(16), fill=INK)
    d.text((tx, y0 + 60), "first since 1961 · 14-soldier squad · 55 victims' families watched",
           font=F_SANS_B(16), fill=INK)

def draw_map_row(d):
    y0, y1 = 324, 428
    # world map panel (left, ~500 wide)
    mx0, mx1 = 16, 516
    d.rectangle([mx0, y0, mx1, y1], fill=(214, 230, 242), outline=LINE, width=2)
    d.text((mx0 + 10, y0 + 6), "WHERE IT HAPPENED — WORLD MAP", font=F_SANS_B(13), fill=NAVY)
    # rough continents as blobs
    d.ellipse([mx0 + 60, y0 + 34, mx0 + 150, y0 + 78], fill=(176, 196, 150))   # N America
    d.ellipse([mx0 + 150, y0 + 30, mx0 + 240, y0 + 62], fill=(176, 196, 150))  # Europe-ish
    d.ellipse([mx0 + 250, y0 + 36, mx0 + 330, y0 + 84], fill=(176, 196, 150))  # Asia
    d.ellipse([mx0 + 210, y0 + 62, mx0 + 260, y0 + 92], fill=(176, 196, 150))  # Africa
    d.ellipse([mx0 + 380, y0 + 40, mx0 + 470, y0 + 88], fill=(176, 196, 150))  # Oceania
    marks = [("Geneva", 226, 50, -8, -14), ("Kyiv", 272, 46, 6, -14),
             ("Fort Hood", 92, 62, 6, -14), ("Fujian", 336, 68, 6, 2),
             ("Reko Diq", 296, 62, -52, 6)]
    for name, dx, dy, lx, ly in marks:
        px, py = mx0 + dx, y0 + dy
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED, outline=WHITE, width=1)
        d.text((px + lx, py + ly), name, font=F_SANS_B(10), fill=INK)
    d.text((mx0 + 10, y1 - 18), "Red dots: Geneva · Kyiv · Fort Hood · Fujian · Reko Diq",
           font=F_SANS(10), fill=GREY)
    # drawn scene 1: Kaniv dam (middle)
    s1x0, s1x1 = 524, 764
    d.rectangle([s1x0, y0, s1x1, y1], fill=(222, 234, 244), outline=LINE, width=2)
    d.text((s1x0 + 8, y0 + 6), "KANIV DAM HIT", font=F_SANS_B(12), fill=NAVY)
    d.rectangle([s1x0 + 16, y0 + 44, s1x1 - 16, y0 + 62], fill=(120, 130, 140))
    for i in range(5):
        d.line([s1x0 + 28 + i * 40, y0 + 62, s1x0 + 28 + i * 40, y0 + 86],
               fill=(70, 110, 160), width=6)
    d.polygon([(s1x0 + 120, y0 + 30), (s1x0 + 140, y0 + 46), (s1x0 + 100, y0 + 46)],
              fill=(240, 120, 40))
    d.text((s1x0 + 8, y1 - 18), "SAT: Kyiv day 5 — dam targeted", font=F_SANS(10), fill=GREY)
    # drawn scene 2: bitcoin crash (right)
    s2x0, s2x1 = 772, 1008
    d.rectangle([s2x0, y0, s2x1, y1], fill=(252, 232, 224), outline=LINE, width=2)
    d.text((s2x0 + 8, y0 + 6), "BITCOIN FALLS", font=F_SANS_B(12), fill=RED)
    pts = [(s2x0 + 14, y0 + 34), (s2x0 + 60, y0 + 44), (s2x0 + 100, y0 + 40),
           (s2x0 + 150, y0 + 58), (s2x0 + 200, y0 + 76)]
    d.line(pts, fill=RED, width=4, joint="curve")
    d.ellipse([s2x0 + 96, y0 + 30, s2x0 + 128, y0 + 62], outline=RED, width=3)
    d.text((s2x0 + 112, y0 + 46), "B", font=F_SANS_B(22), fill=RED, anchor="mm")
    d.text((s2x0 + 8, y1 - 18), "SAT: below $42,000 — down 30%", font=F_SANS(10), fill=GREY)

def draw_grid(d):
    gx0, gy0 = 16, 436
    cols, rows = 6, 6
    gap = 8
    pw = (W - 32 - gap * (cols - 1)) // cols
    ph = (1008 - gy0 - 8 - gap * (rows - 1)) // rows
    for i, (day, icon, lines, sub) in enumerate(PANELS):
        r, c = divmod(i, cols)
        x0 = gx0 + c * (pw + gap)
        y0 = gy0 + r * (ph + gap)
        x1, y1 = x0 + pw, y0 + ph
        d.rectangle([x0, y0, x1, y1], fill=PANEL_BG, outline=LINE, width=1)
        # day chip
        chip = CHIP[day]
        d.rectangle([x0, y0, x0 + 34, y0 + 15], fill=chip)
        d.text((x0 + 17, y0 + 7), day, font=F_SANS_B(10), fill=WHITE, anchor="mm")
        # pictogram
        draw_icon(d, icon, x0 + pw // 2, y0 + 33, 26, NAVY2)
        # headline lines
        f = F_SANS_B(11)
        yy = y0 + 50
        for ln in lines:
            d.text((x0 + pw // 2, yy), ln, font=f, fill=INK, anchor="ma")
            yy += 12
        # sub line only when a 2-line headline leaves room
        if len(lines) <= 2:
            d.text((x0 + pw // 2, yy + 2), sub, font=F_SANS(9), fill=GREY, anchor="ma")

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_lead_chess(d)
    draw_fort_hood(d)
    draw_map_row(d)
    draw_grid(d)
    # footer line
    d.text((W // 2, 1016), "SUNDAY 6 DECEMBER 2026 · ALL STORIES DATE-LABELLED · DRAWN AND WRITTEN FOR THIS DAY ONLY",
           font=F_SANS(9), fill=GREY, anchor="mm")
    # indexed palette, adaptive, then save
    pal = img.quantize(colors=48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    pal.save(OUT, optimize=True)
    print("saved", OUT, os.path.getsize(OUT), "bytes", pal.size, pal.mode)

if __name__ == "__main__":
    main()
