#!/usr/bin/env python3
"""Draw Yuri's News Image 3 Dec candidate v1.5: the FRONT PAGE, second pass.

One page, 1024x1024, classic newspaper front page (system modelled on
the current #1 leaderboard entry's page, as in v1.4). v1.5 applies the
ranked fixes from the v1.4-vs-#1 gap analysis (v14-vs-top1-GAPS.md):

- Selection: the five verified #1 stories join as scenes (US jobless
  181,000; EU 8-step Russian visa curb; Nepal 3,915 declared dead;
  Brazil Amendment 142/2026; Australia M5.3 Mackay quake); Ituri is
  swapped for #1's verified South Kivu item (1,725 into Burundi, IRC).
  Papua, Serbia and Seoul drop to briefs; Epstein leaves the page.
- Brent corrected: no longer a scene claiming "tops $96"; it runs as a
  brief with the verified close — falls 2.5% to $92.94 (Reuters).
- Kyiv lead names the Oasis mall and carries the 30+ hurt figure.
- Trust strip: a one-line EXCLUDED · NOT 3 DEC badge line (off-page
  stories only) plus a short affirmative date-check line.
- Every brief now carries a concrete numeral.
- Art: the ticker band is deleted; the freed space goes to taller
  scenes (leads ~126 px, grid ~76 px); Kyiv, Climate, India and Congo
  are redrawn with richer multi-element art; the dot-matrix map is
  replaced by filled continent silhouettes with numbered pins.

Deterministic: pure PIL primitive drawing, fixed data, no randomness
(the one star field uses a fixed seed), no clock, no network.
Run: python3 draw.py  -> writes entry.png beside it.
"""
from PIL import Image, ImageDraw, ImageFont
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = H = 1024
PAPER = (247, 243, 234)
PAPER2 = (240, 234, 219)
INK = (22, 24, 28)
INK2 = (52, 54, 58)
GREY = (110, 106, 98)
RULE = (178, 170, 152)
RED = (163, 32, 38)
DARKRED = (122, 24, 30)
BLUE = (31, 58, 95)
GREEN = (43, 92, 60)
OCHRE = (150, 104, 26)
PURPLE = (110, 46, 120)
WHITE = (255, 255, 255)

FD = "/usr/share/fonts/truetype"
F_SERIF_BLACK = f"{FD}/noto/NotoSerifDisplay-Black.ttf"
F_SERIF_BOLD = f"{FD}/noto/NotoSerifDisplay-Bold.ttf"
F_SERIF_IT = f"{FD}/liberation/LiberationSerif-Italic.ttf"
F_SANS = f"{FD}/liberation/LiberationSans-Regular.ttf"
F_SANS_B = f"{FD}/liberation/LiberationSans-Bold.ttf"
F_SANS_IT = f"{FD}/liberation/LiberationSans-Italic.ttf"
F_COND_B = f"{FD}/noto/NotoSans-CondensedBold.ttf"
F_COND = f"{FD}/noto/NotoSans-Condensed.ttf"
F_SERIF_CB = f"{FD}/noto/NotoSerif-CondensedBold.ttf"
F_SERIF = f"{FD}/noto/NotoSerifDisplay-Bold.ttf"
NAVY = (16, 32, 54)
NAVY2 = (23, 44, 74)

_cache = {}
def F(path, size):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, size)
    return _cache[key]

img = Image.new("RGB", (W, H), PAPER)
dr = ImageDraw.Draw(img)

def tw(s, f):
    return dr.textlength(s, font=f)

def tracked(x, y, s, f, fill, tr=1.6, anchor_top=True):
    """Draw letter-spaced text; returns end x."""
    cx = x
    for ch in s:
        dr.text((cx, y), ch, font=f, fill=fill)
        cx += tw(ch, f) + tr
    return cx - tr

def tracked_w(s, f, tr=1.6):
    return sum(tw(c, f) for c in s) + tr * (len(s) - 1) if s else 0

def tracked_r(x_right, y, s, f, fill, tr=1.6):
    w = tracked_w(s, f, tr)
    tracked(x_right - w, y, s, f, fill, tr)
    return x_right - w

def wrap(s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def fit_size(s, path, start, maxw, minsz=10, tracked_tr=None):
    sz = start
    while sz > minsz:
        f = F(path, sz)
        w = tracked_w(s, f, tracked_tr) if tracked_tr else tw(s, f)
        if w <= maxw:
            return sz
        sz -= 1
    return minsz

def chip(x_right, y, label, color):
    f = F(F_SANS_B, 8)
    w = tracked_w(label, f, 1.2) + 10
    dr.rounded_rectangle([x_right - w, y, x_right, y + 13], 3, fill=color)
    tracked(x_right - w + 5, y + 2.5, label, f, WHITE, 1.2)
    return x_right - w

# ---------------------------------------------------------------- stories
# Page order 1..13. Leads (1-3) carry body + why; grid cards carry deck.
# Content: the team's verified set with the v1.3 corrections, plus the
# five gap-verified #1 stories (see BUILD-REPORT.md for sources).
PAGE = [
    dict(n=1, scene="mall", kick="UKRAINE · WAR", ribbon="4 KILLED",
         head="Drone strike hits Kyiv's Oasis mall, killing 4",
         body="A Russian drone hit the Oasis mall in Kyiv's Obolon district minutes after an all-clear, killing four people. Officials say 30+ were hurt across the city, about 20 of them in hospital. The toll is counted apart from Wednesday's 24 dead.",
         why="WHY IT MATTERS: a mall strike in the morning widens the war's civilian toll.",
         srcs="REUTERS · AP", chip="CONFIRMED", chipcol=BLUE),
    dict(n=2, scene="climate", kick="GLOBAL · CLIMATE", ribbon="+2.05°C",
         head="November averages +2.05°C — first month past 2°C",
         body="The WMO confirmed November averaged +2.05°C above the pre-industrial baseline — the first single month past +2°C. It ties the peak to the strongest El Niño since 1950, now building in the Pacific.",
         why="WHY IT MATTERS: a first month past +2°C is the climate signal of the year.",
         srcs="WMO · REUTERS", chip="OFFICIAL", chipcol=GREEN),
    dict(n=3, scene="parliament", kick="INDIA · PARLIAMENT", ribbon="850 SEATS",
         head="India votes to grow parliament to 850 seats",
         body="Parliament voted 177–65 to expand the lower house from 550 to 850 seats, its biggest change in decades. Supporters call it overdue representation; opponents warn it rewards population growth.",
         why="WHY IT MATTERS: 850 seats redraws who speaks for 1.4 billion people.",
         srcs="PTI · REUTERS", chip="CONFIRMED", chipcol=BLUE),
    dict(n=4, scene="jobless", kick="WASHINGTON · JOBS", ribbon="SINCE 1969",
         head="US jobless claims fall to lowest since 1969",
         deck="Initial claims fell 10,000 to 181,000 in the week to 28 Nov; the 4-week average is 194,000.",
         srcs="REUTERS · AP", chip="OFFICIAL", chipcol=GREEN),
    dict(n=5, scene="visas", kick="BRUSSELS · EUROPE", ribbon="8 STEPS",
         head="EU agrees 8 steps to curb Russian visas",
         deck="Eight commitments agreed in Brussels cut non-essential Russian travel to a minimum.",
         srcs="EU COUNCIL · EURONEWS", chip="OFFICIAL", chipcol=GREEN),
    dict(n=6, scene="btc", kick="NEW YORK · MARKETS", ribbon="BELOW $51,000",
         head="Bitcoin sinks below $51,000, lowest since Aug 2024",
         deck="Bitcoin touched $50,855 on Binance; $1.4B in long positions were liquidated.",
         srcs="NYT · REUTERS", chip="CONFIRMED", chipcol=BLUE),
    dict(n=7, scene="gaza", kick="GAZA · HUMANITARIAN", ribbon="4,902 FAMILIES",
         head="Winter storm floods 67 Gaza tent camps",
         deck="Heavy rain swamped displaced shelters, hitting 4,902 families at 67 sites.",
         srcs="OCHA · AP", chip="OFFICIAL", chipcol=GREEN),
    dict(n=8, scene="nepal", kick="KATHMANDU · NEPAL", ribbon="3,915 DEAD",
         head="Nepal declares 3,915 flood missing dead",
         deck="3,292 Nepalis and 623 foreigners from 19 countries; 1,370 are still missing.",
         srcs="CNN · REUTERS", chip="CONFIRMED", chipcol=BLUE),
    dict(n=9, scene="train", kick="BEIJING · NORTH KOREA", ribbon="VISIT ENDS",
         head="Kim ends 44-year-first Beijing visit",
         deck="Kim tours Beijing, then boards his armoured train home to Pyongyang.",
         srcs="REUTERS · AP", chip="CONFIRMED", chipcol=BLUE),
    dict(n=10, scene="congo", kick="SOUTH KIVU · DR CONGO", ribbon="1,725 IN 72H",
         head="1,725 flee South Kivu into Burundi in 72 hours",
         deck="The FRN advance took Luvungi on 30 Nov; Burundi counts ~6,000 arrivals in all.",
         srcs="IRC · AFRICANEWS", chip="REPORTED", chipcol=OCHRE),
    dict(n=11, scene="brazil", kick="BRASÍLIA · BRAZIL", ribbon="ENACTED",
         head="Congress enacts security Amendment 142/2026",
         deck="Amendment 142/2026 writes the SUSP system into the constitution, curbing gang bosses.",
         srcs="UPI · PRENSA LATINA", chip="OFFICIAL", chipcol=GREEN),
    dict(n=12, scene="quake", kick="QUEENSLAND · AUSTRALIA", ribbon="M5.3 QUAKE",
         head="M5.3 quake off Mackay felt along 1,100 km",
         deck="497 felt reports from Townsville to Gladstone; no tsunami threat, officials say.",
         srcs="GEOSCIENCE AUS · ABC", chip="OFFICIAL", chipcol=GREEN),
    dict(n=13, scene="clipper", kick="SPACE · NASA", ribbon="20:14 UTC",
         head="Europa Clipper flies past Earth at 20:14 UTC",
         deck="Clipper bent its path toward Jupiter at 20:14 UTC; it arrives in 2030.",
         srcs="NASA · AP", chip="TONIGHT", chipcol=PURPLE),
]

# (category, text, sources) — every line carries a concrete numeral.
BRIEFS = [
    ("LEBANON", "UN report counts 3,798 dead in Lebanon war", "UN · REUTERS"),
    ("SAUDI", "Houthi missile debris injures 4 in Riyadh", "REUTERS"),
    ("CHIPS", "Huang admits chip smuggling; 400 servers traced", "REUTERS · AP"),
    ("VENEZUELA", "González returns after 27 months in exile", "AP"),
    ("CANADA", "Carney concedes 2030 target; track is a 25% cut", "AP"),
    ("SEOUL", "Court upholds Kim Keon Hee's 5-year term", "YONHAP · REUTERS"),
    ("PAPUA", "Papua unrest toll reaches at least 17 dead", "GUARDIAN · AP"),
    ("SERBIA", "Serbia arrests 2 Russians in $294M crypto case", "AP · REUTERS"),
    ("OIL", "Brent crude falls 2.5% to $92.94 on US supply", "REUTERS"),
    ("HORMUZ", "1 tanker hit near the Strait of Hormuz", "REUTERS"),
    ("IRAN", "Iran inflation reaches 85.8% as blockade looms", "REUTERS"),
    ("UNESCO", "Baklava joins UNESCO list; Türkiye's tally hits 34", "ANADOLU"),
    ("US POLICY", "US sets 1st federal ultra-processed food definition", "AP"),
    ("PACIFIC", "Bougainville assembly votes 81–25", "PINA"),
    ("PACIFIC", "Marape offers Bougainville a 15-year path", "PINA"),
    ("CHILE", "Colo Colo rout O'Higgins 5–2 in Chile", "REUTERS"),
]

NUMS15 = [("4", "1", "killed in Kyiv mall drone strike"),
          ("+2.05°C", "2", "November global heat above pre-industrial"),
          ("550→850", "3", "seats in India's enlarged lower house"),
          ("181,000", "4", "US jobless claims — lowest since 1969"),
          ("4,902", "7", "Gaza families hit by winter flooding"),
          ("3,915", "8", "Nepal flood missing declared dead")]

PINS15 = {1: (30, 50), 2: (6, 46), 3: (77, 28), 4: (-77, 39), 5: (4, 50),
          6: (-74, 41), 7: (34, 31), 8: (84, 28), 9: (116, 40),
          10: (29, -3), 11: (-48, -16), 12: (149, -21)}

# ---------------------------------------------------------------- scenes
def _box(x, y, w, h):
    def X(u): return x + u * w
    def Y(v): return y + v * h
    return X, Y

def sc_mall(x, y, w, h):
    """Kyiv Oasis mall — redrawn: domed mall, dashed drone path, fire truck."""
    import math
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(172, 192, 208))
    dr.rectangle([x, Y(.72), x + w, y + h], fill=(148, 152, 148))  # street
    # mall block with dome
    dr.rectangle([X(.06), Y(.34), X(.66), Y(.74)], fill=(228, 224, 214))
    dr.rectangle([X(.06), Y(.34), X(.66), Y(.40)], fill=(88, 90, 96))
    dr.pieslice([X(.22), Y(.10), X(.50), Y(.42)], 180, 360, fill=(120, 150, 175))
    dr.pieslice([X(.22), Y(.13), X(.50), Y(.42)], 180, 360, fill=(150, 178, 200))
    for r in range(2):
        for c in range(5):
            dr.rectangle([X(.10 + c * .105), Y(.46 + r * .13), X(.185 + c * .105), Y(.56 + r * .13)],
                         fill=(96, 140, 175))
    dr.rectangle([X(.28), Y(.62), X(.44), Y(.74)], fill=(70, 96, 120))  # entrance
    # dashed drone trajectory from top-right to the mall roof
    pts = []
    for i in range(21):
        t = i / 20
        px = .94 - .52 * t
        py = .06 + .26 * t + .05 * math.sin(t * 5.2)
        pts.append((X(px), Y(py)))
    for i in range(0, 20, 2):
        dr.line([pts[i], pts[i + 1]], fill=DARKRED, width=2)
    dx, dy = pts[0]
    dr.rectangle([dx - 8, dy - 3.5, dx + 8, dy + 3.5], fill=INK)  # drone
    dr.line([dx - 12, dy - 7, dx + 12, dy - 7], fill=INK, width=2)
    dr.line([dx - 12, dy + 7, dx + 12, dy + 7], fill=INK, width=2)
    # smoke first, then the burst on top of it at the impact point
    for ex, ey in ((.56, .11), (.63, .16)):
        dr.ellipse([X(ex - .045), Y(ey - .04), X(ex + .045), Y(ey + .04)], fill=(105, 105, 108))
    bx, by = X(.40), Y(.29)
    star = []
    for i in range(10):
        ang = i * math.pi / 5
        rr = (11 if i % 2 == 0 else 5) / max(w, 1) * 2.4
        star.append((bx + rr * w * math.cos(ang) * .42, by + rr * h * math.sin(ang)))
    dr.polygon(star, fill=(240, 176, 60))
    dr.ellipse([bx - 3, by - 3, bx + 3, by + 3], fill=(232, 110, 40))
    # fire truck foreground
    dr.rectangle([X(.70), Y(.58), X(.97), Y(.72)], fill=(178, 40, 44))
    dr.rectangle([X(.70), Y(.58), X(.97), Y(.63)], fill=(205, 70, 66))
    dr.rectangle([X(.885), Y(.485), X(.97), Y(.58)], fill=(178, 40, 44))  # cab
    dr.rectangle([X(.895), Y(.50), X(.945), Y(.565)], fill=(200, 224, 238))
    for i in range(4):  # ladder
        dr.line([X(.715 + i * .05), Y(.575), X(.755 + i * .05), Y(.50)], fill=(225, 225, 220), width=2)
    for wx in (.755, .915):
        dr.ellipse([X(wx - .032), Y(.685), X(wx + .032), Y(.745)], fill=INK)
        dr.ellipse([X(wx - .014), Y(.703), X(wx + .014), Y(.727)], fill=(200, 200, 200))

def sc_climate(x, y, w, h):
    """Climate — redrawn: shaded globe, ticks thermometer, sun, melt drip."""
    import math
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(250, 236, 205))
    # globe with two-tone continents and shading
    dr.ellipse([X(.04), Y(.06), X(.60), Y(.94)], fill=(86, 140, 190))
    dr.ellipse([X(.04), Y(.06), X(.60), Y(.94)], outline=(60, 105, 150), width=2)
    dr.polygon([(X(.13), Y(.26)), (X(.30), Y(.17)), (X(.36), Y(.30)), (X(.28), Y(.42)), (X(.16), Y(.40))], fill=(96, 160, 96))
    dr.polygon([(X(.22), Y(.50)), (X(.33), Y(.47)), (X(.35), Y(.66)), (X(.25), Y(.74))], fill=(76, 138, 80))
    dr.polygon([(X(.40), Y(.24)), (X(.55), Y(.22)), (X(.57), Y(.38)), (X(.45), Y(.44)), (X(.39), Y(.34))], fill=(96, 160, 96))
    dr.polygon([(X(.44), Y(.52)), (X(.54), Y(.54)), (X(.52), Y(.68)), (X(.43), Y(.62))], fill=(120, 172, 100))
    dr.pieslice([X(.13), Y(.045), X(.51), Y(.30)], 180, 360, fill=(240, 246, 250))  # polar cap
    dr.arc([X(.06), Y(.08), X(.58), Y(.92)], 100, 250, fill=(150, 195, 230), width=3)  # sheen
    # melt drip under globe
    dr.polygon([(X(.30), Y(.94)), (X(.325), Y(.94)), (X(.312), Y(1.0))], fill=(86, 140, 190))
    # thermometer with scale ticks
    dr.rectangle([X(.755), Y(.08), X(.825), Y(.64)], outline=INK2, width=3)
    dr.rectangle([X(.768), Y(.22), X(.812), Y(.64)], fill=RED)
    for i in range(4):
        yy = .16 + i * .11
        dr.line([X(.825), Y(yy), X(.855), Y(yy)], fill=INK2, width=2)
    dr.ellipse([X(.70), Y(.58), X(.88), Y(.95)], fill=RED)
    dr.ellipse([X(.725), Y(.63), X(.855), Y(.90)], fill=(215, 70, 70))
    # sun with rays
    dr.ellipse([X(.885), Y(.03), X(.975), Y(.20)], fill=(245, 190, 70))
    for i in range(8):
        a = i * math.pi / 4
        dr.line([X(.93 + .045 * math.cos(a)), Y(.115 + .075 * math.sin(a)),
                 X(.93 + .062 * math.cos(a)), Y(.115 + .105 * math.sin(a))], fill=(230, 150, 40), width=2)

def sc_parliament(x, y, w, h):
    """India — redrawn: parliament, tricolour, dotted seats arc."""
    import math
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(238, 226, 200))
    # parliament building
    dr.pieslice([X(.10), Y(.02), X(.46), Y(.52)], 180, 360, fill=(178, 92, 56))
    dr.pieslice([X(.13), Y(.06), X(.43), Y(.52)], 180, 360, fill=(196, 112, 70))
    dr.rectangle([X(.265), Y(.0), X(.295), Y(.06)], fill=(120, 90, 60))
    dr.rectangle([X(.05), Y(.44), X(.52), Y(.52)], fill=(196, 160, 110))
    for xx in (.08, .19, .30, .41):
        dr.rectangle([X(xx), Y(.52), X(xx + .06), Y(.74)], fill=(214, 182, 128))
    dr.rectangle([X(.03), Y(.74), X(.54), Y(.80)], fill=(178, 140, 92))
    # flagpole + tricolour
    dr.line([X(.70), Y(.04), X(.70), Y(.56)], fill=INK2, width=2)
    dr.rectangle([X(.70), Y(.05), X(.94), Y(.135)], fill=(233, 126, 54))
    dr.rectangle([X(.70), Y(.135), X(.94), Y(.22)], fill=(250, 248, 244))
    dr.rectangle([X(.70), Y(.22), X(.94), Y(.305)], fill=(62, 140, 66))
    dr.ellipse([X(.795), Y(.155), X(.845), Y(.205)], outline=(40, 60, 140), width=1)
    # dotted seats arc (three colour bands)
    cols = [(233, 126, 54), (240, 236, 228), (62, 140, 66)]
    for band in range(3):
        r = .26 + band * .075
        for i in range(15):
            a = math.pi * (0.08 + 0.84 * i / 14)
            cx = .57 + r * math.cos(a) * .88
            cy = .62 + r * math.sin(a) * .52
            dr.ellipse([X(cx - .016), Y(cy - .028), X(cx + .016), Y(cy + .028)], fill=cols[band])

def sc_jobless(x, y, w, h):
    """US jobless claims — falling bar chart with dashed trend arrow."""
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(244, 246, 248))
    for i in range(3):  # gridlines
        yy = .18 + i * .22
        dr.line([X(.10), Y(yy), X(.94), Y(yy)], fill=(205, 212, 220), width=1)
    dr.line([X(.10), Y(.08), X(.10), Y(.86)], fill=INK2, width=2)  # axis
    dr.line([X(.10), Y(.86), X(.94), Y(.86)], fill=INK2, width=2)
    heights = [.62, .54, .47, .38, .26]
    for i, hh in enumerate(heights):
        bx = .16 + i * .155
        dr.rectangle([X(bx), Y(.86 - hh), X(bx + .105), Y(.86)], fill=(70, 110, 165))
        dr.rectangle([X(bx), Y(.86 - hh), X(bx + .105), Y(.86 - hh + .045)], fill=(110, 150, 200))
    tops = [(X(.16 + i * .155 + .05), Y(.86 - heights[i])) for i in range(5)]
    for i in range(4):  # dashed trend over the bar tops
        x1, y1 = tops[i]
        x2, y2 = tops[i + 1]
        for t in (0.0, .35, .7):
            dr.line([(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t),
                     (x1 + (x2 - x1) * (t + .18), y1 + (y2 - y1) * (t + .18))], fill=RED, width=3)
    ax, ay = tops[-1]
    dr.polygon([(ax + 4, ay - 2), (ax + 16, ay + 3), (ax + 3, ay + 9)], fill=RED)

def sc_visas(x, y, w, h):
    """EU visa curb — passport under a prohibition ring, ring of stars."""
    import math
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(38, 54, 96))
    for i in range(10):  # ring of gold stars (dots)
        a = i * math.pi * 2 / 10 - math.pi / 2
        cx, cy = .5 + .40 * math.cos(a), .48 + .40 * math.sin(a)
        dr.ellipse([X(cx - .018), Y(cy - .032), X(cx + .018), Y(cy + .032)], fill=(240, 200, 80))
    # passport booklet
    dr.rounded_rectangle([X(.30), Y(.16), X(.66), Y(.86)], 5, fill=(24, 38, 92), outline=(240, 200, 80), width=2)
    dr.ellipse([X(.415), Y(.26), X(.545), Y(.50)], outline=(240, 200, 80), width=2)
    dr.arc([X(.415), Y(.30), X(.545), Y(.54)], 0, 360, fill=(240, 200, 80), width=1)
    dr.line([X(.44), Y(.38), X(.52), Y(.38)], fill=(240, 200, 80), width=1)
    for yy in (.62, .70):
        dr.line([X(.38), Y(yy), X(.58), Y(yy)], fill=(200, 210, 235), width=2)
    # prohibition ring + slash
    dr.ellipse([X(.56), Y(.44), X(.90), Y(.90)], outline=RED, width=5)
    dr.line([X(.615), Y(.815), X(.845), Y(.525)], fill=RED, width=5)

def sc_nepal(x, y, w, h):
    """Nepal — layered ranges with snow caps, flood river, slope houses."""
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(206, 224, 236))
    dr.polygon([(X(0), Y(.55)), (X(.22), Y(.18)), (X(.40), Y(.48)), (X(.58), Y(.12)), (X(.78), Y(.44)), (X(1), Y(.28)), (X(1), Y(.62)), (X(0), Y(.62))],
               fill=(168, 182, 198))  # back range
    for px, py, s in ((.22, .18, .10), (.58, .12, .12), (.92, .28, .07)):
        dr.polygon([(X(px - s), Y(py + s * 1.1)), (X(px), Y(py)), (X(px + s), Y(py + s * 1.1)),
                    (X(px + s * .35), Y(py + s * .8)), (X(px), Y(py + s * 1.05)), (X(px - s * .35), Y(py + s * .8))],
                   fill=(248, 250, 252))
    dr.polygon([(X(0), Y(.78)), (X(.30), Y(.44)), (X(.52), Y(.72)), (X(.74), Y(.40)), (X(1), Y(.66)), (X(1), Y(.86)), (X(0), Y(.86))],
               fill=(110, 128, 148))  # front range
    for px, py, s in ((.30, .44, .075), (.74, .40, .085)):
        dr.polygon([(X(px - s), Y(py + s * 1.1)), (X(px), Y(py)), (X(px + s), Y(py + s * 1.1)),
                    (X(px + s * .35), Y(py + s * .8)), (X(px), Y(py + s * 1.05)), (X(px - s * .35), Y(py + s * .8))],
                   fill=(240, 244, 248))
    dr.rectangle([X(0), Y(.86), X(1), Y(1)], fill=(96, 140, 190))  # flood river
    for i in range(3):
        dr.arc([X(.06 + i * .3), Y(.885), X(.30 + i * .3), Y(.965)], 0, 180, fill=(215, 232, 244), width=2)
    for hx, hy in ((.10, .66), (.84, .60)):  # slope houses
        dr.rectangle([X(hx), Y(hy), X(hx + .09), Y(hy + .10)], fill=(238, 232, 218))
        dr.polygon([(X(hx - .015), Y(hy)), (X(hx + .045), Y(hy - .055)), (X(hx + .105), Y(hy))], fill=(163, 32, 38))

def sc_brazil(x, y, w, h):
    """Brasília — Congress towers with bowl and dish, lawn, flag colours."""
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(176, 208, 232))
    dr.rectangle([X(0), Y(.78), X(1), Y(1)], fill=(96, 158, 92))  # lawn
    dr.rectangle([X(.44), Y(.14), X(.505), Y(.78)], fill=(232, 230, 224))  # tower L
    dr.rectangle([X(.515), Y(.14), X(.58), Y(.78)], fill=(214, 212, 204))  # tower R
    for i in range(6):
        yy = .20 + i * .09
        dr.line([X(.44), Y(yy), X(.58), Y(yy)], fill=(150, 155, 150), width=1)
    dr.pieslice([X(.10), Y(.52), X(.40), Y(.86)], 0, 180, fill=(232, 230, 224))  # bowl (senate)
    dr.pieslice([X(.62), Y(.48), X(.92), Y(.80)], 180, 360, fill=(232, 230, 224))  # dish (chamber)
    dr.rectangle([X(.06), Y(.76), X(.96), Y(.80)], fill=(200, 198, 190))  # platform
    dr.rectangle([X(.045), Y(.06), X(.135), Y(.115)], fill=(62, 140, 66))  # flag
    dr.rectangle([X(.045), Y(.115), X(.135), Y(.17)], fill=(245, 205, 60))
    dr.line([X(.045), Y(.04), X(.045), Y(.22)], fill=INK2, width=2)

def sc_quake(x, y, w, h):
    """Queensland quake — cracked house, seismograph with a spiking trace."""
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(240, 232, 208))
    dr.rectangle([X(0), Y(.80), X(1), Y(1)], fill=(196, 168, 120))  # ground
    dr.line([X(.02), Y(.80), X(.30), Y(.80), X(.36), Y(.87), X(.43), Y(.80), X(.98), Y(.80)], fill=(120, 92, 60), width=3)  # crack
    # house
    dr.rectangle([X(.06), Y(.46), X(.36), Y(.80)], fill=(238, 232, 218))
    dr.polygon([(X(.03), Y(.46)), (X(.21), Y(.28)), (X(.39), Y(.46))], fill=(163, 32, 38))
    dr.rectangle([X(.17), Y(.62), X(.25), Y(.80)], fill=(120, 90, 60))
    dr.line([X(.10), Y(.50), X(.15), Y(.58), X(.11), Y(.66), X(.16), Y(.74)], fill=INK, width=2)  # wall crack
    # seismograph drum + trace
    dr.rectangle([X(.52), Y(.30), X(.96), Y(.74)], fill=(250, 248, 242), outline=INK2, width=2)
    trace = [(.54, .52), (.60, .52), (.63, .50), (.66, .54), (.69, .36), (.72, .68),
             (.75, .30), (.78, .62), (.81, .50), (.85, .52), (.90, .51), (.94, .52)]
    dr.line([(X(a), Y(b)) for a, b in trace], fill=RED, width=2)
    dr.line([X(.90), Y(.30), X(.90), Y(.40)], fill=INK2, width=2)  # needle arm
    dr.rectangle([X(.52), Y(.74), X(.96), Y(.80)], fill=(150, 140, 120))
    dr.ellipse([X(.86), Y(.08), X(.95), Y(.20)], fill=(242, 178, 80))  # sun

def sc_congo(x, y, w, h):
    """South Kivu crossing — redrawn: river, figures with bundles, signpost."""
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(240, 224, 188))
    dr.ellipse([X(.80), Y(.05), X(.95), Y(.24)], fill=(242, 178, 80))  # sun
    dr.polygon([(X(0), Y(.52)), (X(.34), Y(.28)), (X(.62), Y(.52))], fill=(140, 156, 110))
    dr.polygon([(X(.42), Y(.52)), (X(.72), Y(.32)), (X(1), Y(.52))], fill=(116, 138, 96))
    dr.rectangle([X(0), Y(.52), X(1), Y(.70)], fill=(96, 140, 190))  # river
    for i in range(4):
        dr.arc([X(.05 + i * .24), Y(.56), X(.22 + i * .24), Y(.64)], 0, 180, fill=(215, 232, 244), width=2)
    dr.rectangle([X(0), Y(.70), X(1), Y(1)], fill=(214, 188, 138))  # far bank path
    def figure(cx, cy, s, col):
        dr.ellipse([X(cx - .02 * s), Y(cy - .16 * s), X(cx + .02 * s), Y(cy - .12 * s)], fill=(70, 52, 40))
        dr.line([X(cx), Y(cy - .12 * s), X(cx), Y(cy + .02 * s)], fill=col, width=3)
        dr.line([X(cx), Y(cy + .02 * s), X(cx - .035 * s), Y(cy + .14 * s)], fill=col, width=2)
        dr.line([X(cx), Y(cy + .02 * s), X(cx + .04 * s), Y(cy + .14 * s)], fill=col, width=2)
        dr.ellipse([X(cx - .045 * s), Y(cy - .235 * s), X(cx + .045 * s), Y(cy - .165 * s)], fill=(198, 84, 52))
    figure(.24, .82, 1.0, (52, 58, 74))
    figure(.40, .88, .8, (120, 60, 50))
    figure(.54, .80, .9, (60, 84, 60))
    # signpost to Burundi
    dr.line([X(.72), Y(.56), X(.72), Y(.95)], fill=(120, 92, 60), width=3)
    dr.polygon([(X(.72), Y(.60)), (X(.945), Y(.60)), (X(.99), Y(.67)), (X(.945), Y(.74)), (X(.72), Y(.74))], fill=(238, 232, 218), outline=(120, 92, 60))
    f = F(F_SANS_B, max(6, int(h * .075)))
    dr.text((X(.735), Y(.648)), "BURUNDI", font=f, fill=INK2)

def sc_gaza(x, y, w, h):
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(186, 196, 200))
    for i in range(6):  # rain
        xx = .06 + i * .17
        dr.line([X(xx), Y(.06), X(xx - .03), Y(.20)], fill=(90, 120, 150), width=2)
    for i, xx in enumerate((.06, .38, .68)):
        yy = .52 if i != 1 else .46
        dr.polygon([(X(xx), Y(yy + .26)), (X(xx + .15), Y(yy)), (X(xx + .30), Y(yy + .26))], fill=(232, 226, 210))
        dr.polygon([(X(xx + .15), Y(yy)), (X(xx + .30), Y(yy + .26)), (X(xx + .15), Y(yy + .26))], fill=(206, 198, 182))
    dr.rectangle([X(0), Y(.80), X(1), Y(1)], fill=(110, 140, 165))  # flood water
    for i in range(3):
        dr.arc([X(.08 + i * .3), Y(.84), X(.30 + i * .3), Y(.94)], 0, 180, fill=(210, 228, 238), width=2)
    dr.rectangle([X(.80), Y(.30), X(.95), Y(.44)], fill=(250, 248, 244))  # aid box
    dr.rectangle([X(.855), Y(.335), X(.895), Y(.405)], fill=RED)
    dr.rectangle([X(.838), Y(.352), X(.912), Y(.388)], fill=RED)

def sc_btc(x, y, w, h):
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(24, 30, 54))
    for i in range(1, 4):  # grid
        dr.line([X(.08), Y(i * .22), X(.92), Y(i * .22)], fill=(52, 62, 96), width=1)
    pts = [(X(.10), Y(.22)), (X(.26), Y(.30)), (X(.40), Y(.28)),
           (X(.54), Y(.48)), (X(.68), Y(.62)), (X(.84), Y(.78))]
    dr.line(pts, fill=(232, 80, 70), width=3)  # falling price line
    dr.polygon([(X(.84), Y(.78)), (X(.76), Y(.76)), (X(.83), Y(.86))], fill=(232, 80, 70))
    dr.ellipse([X(.70), Y(.06), X(.92), Y(.32)], fill=(240, 190, 70), outline=(190, 140, 40), width=2)
    f = F(F_SANS_B, max(8, int(h * .18)))
    dr.text((X(.81), Y(.19)), "B", font=f, fill=(120, 84, 20), anchor="mm")

def sc_train(x, y, w, h):
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(206, 220, 232))
    dr.polygon([(X(0), Y(.78)), (X(.3), Y(.52)), (X(.55), Y(.78))], fill=(150, 168, 150))
    dr.polygon([(X(.45), Y(.78)), (X(.75), Y(.50)), (X(1), Y(.78))], fill=(128, 150, 128))
    dr.rectangle([X(.06), Y(.52), X(.94), Y(.76)], fill=(46, 92, 60))  # train body
    dr.rectangle([X(.06), Y(.52), X(.94), Y(.60)], fill=(178, 40, 44))
    for i in range(6):
        dr.rectangle([X(.12 + i * .13), Y(.63), X(.21 + i * .13), Y(.71)], fill=(235, 240, 245))
    for xx in (.18, .42, .66, .86):
        dr.ellipse([X(xx - .045), Y(.74), X(xx + .045), Y(.86)], fill=INK)
    dr.line([X(.02), Y(.90), X(.98), Y(.90)], fill=INK2, width=3)
    for i in range(7):
        dr.line([X(.06 + i * .14), Y(.86), X(.06 + i * .14), Y(.94)], fill=INK2, width=2)
    for ex, ey in ((.16, .30), (.26, .22), (.38, .16)):
        dr.ellipse([X(ex - .06), Y(ey - .05), X(ex + .06), Y(ey + .05)], fill=(240, 242, 244))

def sc_clipper(x, y, w, h):
    """Europa Clipper — composed on its own layer and pasted into the box,
    so nothing can spill past the card: navy space panel, stars, one
    complete Earth disc, the probe, and a dashed flyby arc that starts
    and ends inside the panel. (v1.5 fix: the old Earth-limb pieslices
    were drawn on an oversized off-box ellipse and swept out of the card.)"""
    import math, random
    lw, lh = int(round(w)), int(round(h))
    layer = Image.new("RGB", (lw, lh), (10, 14, 34))
    ld = ImageDraw.Draw(layer)
    X, Y = _box(0, 0, lw, lh)
    rng = random.Random(7)
    for _ in range(26):
        sx, sy = rng.uniform(.02, .98), rng.uniform(.02, .78)
        ld.ellipse([X(sx), Y(sy), X(sx) + 2, Y(sy) + 2], fill=(230, 234, 245))
    # dashed flyby arc: ellipse centred (.50, .66), radii (.40, .44),
    # drawn only across the top — endpoints land at (.11, .55) / (.86, .47)
    for i in range(14):
        a0 = math.radians(195 + i * 10)
        a1 = math.radians(195 + i * 10 + 6)
        pts = [(X(.50 + .40 * math.cos(a0 + (a1 - a0) * k / 4)),
                Y(.66 + .44 * math.sin(a0 + (a1 - a0) * k / 4))) for k in range(5)]
        ld.line(pts, fill=(150, 190, 240), width=2)
    # Earth: one complete disc, fully inside the panel
    ld.ellipse([X(.36), Y(.52), X(.64), Y(.94)], fill=(64, 110, 180))
    ld.pieslice([X(.36), Y(.52), X(.64), Y(.94)], 205, 325, fill=(88, 138, 200))
    ld.ellipse([X(.43), Y(.60), X(.52), Y(.66)], fill=(215, 232, 244))  # cloud
    ld.ellipse([X(.50), Y(.75), X(.59), Y(.80)], fill=(215, 232, 244))  # cloud
    ld.ellipse([X(.36), Y(.52), X(.64), Y(.94)], outline=(120, 170, 225), width=2)
    # the probe: two solar wings, bus, dish
    ld.rectangle([X(.12), Y(.30), X(.42), Y(.44)], fill=(28, 52, 110))  # solar wing L
    ld.rectangle([X(.58), Y(.30), X(.88), Y(.44)], fill=(28, 52, 110))  # solar wing R
    for i in range(4):
        ld.line([X(.12 + i * .075), Y(.30), X(.12 + i * .075), Y(.44)], fill=(90, 130, 200), width=1)
        ld.line([X(.58 + i * .075), Y(.30), X(.58 + i * .075), Y(.44)], fill=(90, 130, 200), width=1)
    ld.rectangle([X(.44), Y(.27), X(.56), Y(.49)], fill=(205, 208, 214))  # bus
    ld.ellipse([X(.455), Y(.10), X(.545), Y(.25)], outline=(205, 208, 214), width=2)  # dish
    ld.line([X(.50), Y(.25), X(.50), Y(.27)], fill=(205, 208, 214), width=2)
    img.paste(layer, (int(round(x)), int(round(y))))

SCENES = {"mall": sc_mall, "climate": sc_climate, "parliament": sc_parliament,
          "jobless": sc_jobless, "visas": sc_visas, "btc": sc_btc,
          "gaza": sc_gaza, "nepal": sc_nepal, "train": sc_train,
          "congo": sc_congo, "brazil": sc_brazil, "quake": sc_quake,
          "clipper": sc_clipper}

# ---------------------------------------------------------------- world map
# Filled continent silhouettes. No Natural Earth dataset ships with the
# kit or the Checkers work, so the silhouettes are projected from the
# simplified lon/lat continent polygons already used by this entry's
# earlier variants (previously rasterised as a dot matrix; v1.5 fills
# them, per the gap analysis' map fix).
CONTINENTS = [
    # North America
    [(-165, 68), (-140, 70), (-125, 71), (-108, 69), (-95, 69), (-88, 67), (-85, 64),
     (-80, 62), (-78, 58), (-72, 55), (-65, 50), (-60, 46), (-66, 44), (-70, 42),
     (-74, 39), (-75, 35), (-79, 33), (-81, 30), (-80, 26), (-82, 23), (-86, 21),
     (-90, 20), (-95, 18), (-97, 16), (-95, 17), (-92, 15), (-88, 14), (-84, 12),
     (-80, 9), (-84, 11), (-90, 14), (-96, 16), (-102, 18), (-105, 22), (-108, 26),
     (-112, 30), (-117, 33), (-122, 37), (-124, 42), (-124, 47), (-128, 52),
     (-135, 58), (-150, 61), (-160, 58), (-168, 62)],
    # Greenland
    [(-46, 60), (-30, 68), (-22, 70), (-20, 76), (-28, 82), (-45, 80), (-55, 74), (-54, 66)],
    # South America
    [(-79, 9), (-72, 11), (-64, 10), (-55, 6), (-50, 0), (-44, -3), (-35, -8),
     (-39, -13), (-40, -20), (-46, -24), (-52, -30), (-58, -35), (-63, -39),
     (-65, -42), (-67, -47), (-68, -52), (-71, -54), (-74, -50), (-74, -44),
     (-73, -37), (-72, -30), (-70, -22), (-70, -18), (-75, -15), (-79, -8),
     (-81, -4), (-80, 1), (-78, 5)],
    # Africa
    [(-6, 35), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (38, 22),
     (40, 15), (44, 11), (51, 11), (48, 5), (42, -2), (40, -10), (38, -18),
     (35, -24), (32, -29), (28, -33), (20, -35), (17, -32), (15, -26),
     (13, -18), (12, -10), (10, -2), (9, 3), (6, 4), (-2, 5), (-8, 4),
     (-13, 7), (-17, 12), (-17, 18), (-16, 24), (-14, 28), (-10, 31)],
    # Europe
    [(-9, 43), (-2, 44), (0, 46), (-4, 48), (-1, 50), (3, 52), (6, 54),
     (8, 55), (8, 57), (12, 56), (18, 56), (21, 55), (24, 58), (28, 60),
     (30, 62), (28, 66), (32, 70), (40, 68), (48, 66), (45, 62), (40, 60),
     (36, 56), (30, 52), (28, 48), (30, 46), (28, 42), (26, 40), (23, 38),
     (22, 37), (19, 40), (15, 40), (12, 42), (10, 44), (7, 44), (3, 43),
     (-1, 44), (-2, 48), (-5, 50), (-3, 53), (-5, 55), (-3, 58), (-6, 58),
     (-8, 54), (-10, 52), (-6, 52), (-4, 50), (-2, 47)],
    # Scandinavia patch (kept separate so the Baltic reads)
    [(5, 58), (10, 59), (12, 60), (16, 62), (20, 64), (24, 66), (28, 68),
     (30, 70), (24, 70), (18, 68), (14, 66), (10, 62), (6, 60)],
    # Asia (incl. Siberia, India, SE Asia)
    [(48, 66), (60, 68), (75, 72), (90, 74), (105, 77), (120, 73), (135, 71),
     (150, 70), (165, 68), (178, 66), (178, 62), (165, 60), (158, 54), (150, 50),
     (142, 46), (140, 40), (135, 35), (130, 33), (126, 34), (122, 31), (120, 26),
     (115, 23), (110, 20), (108, 15), (107, 10), (105, 6), (103, 2), (100, 6),
     (98, 10), (96, 15), (93, 18), (91, 22), (89, 22), (86, 20), (82, 16),
     (80, 13), (78, 8), (75, 12), (72, 18), (70, 22), (66, 25), (61, 25),
     (57, 26), (52, 26), (50, 29), (48, 30), (44, 29), (42, 32), (40, 38),
     (36, 42), (33, 46), (36, 50), (40, 54), (44, 58), (46, 62)],
    # Indonesia / Papua islands (blobs)
    [(95, 5), (103, 2), (110, -1), (115, -3), (112, -5), (100, -3), (96, 1)],
    [(131, -1), (138, -2), (144, -4), (147, -7), (143, -6), (136, -4), (131, -3)],
    # Japan
    [(130, 31), (134, 34), (138, 35), (140, 37), (141, 40), (142, 44), (140, 44), (137, 38), (133, 34), (130, 33)],
    # Australia
    [(114, -22), (114, -30), (115, -34), (118, -35), (124, -33), (130, -32),
     (135, -35), (138, -36), (140, -38), (145, -38), (149, -37), (150, -35),
     (153, -30), (153, -25), (151, -20), (149, -15), (146, -12), (142, -11),
     (141, -13), (140, -18), (139, -20), (136, -15), (135, -12), (132, -11),
     (129, -14), (126, -16), (122, -18), (118, -20)],
    # New Zealand
    [(167, -46), (170, -44), (173, -42), (175, -38), (177, -37), (174, -39), (172, -41), (169, -44), (166, -46)],
    # Britain
    [(-5, 50), (-3, 53), (-4, 56), (-6, 58), (-8, 55), (-6, 52), (-4, 50)],
    # Madagascar
    [(44, -16), (47, -14), (50, -16), (49, -20), (47, -24), (45, -25), (43, -21), (43, -18)],
]

MAP_LAT_TOP, MAP_LAT_BOT = 82, -62

def draw_map(x, y, w, h):
    dr.rectangle([x, y, x + w, y + h], fill=(219, 228, 233), outline=RULE)
    def PX(lon): return x + 4 + (lon + 180) / 360 * (w - 8)
    def PY(lat): return y + 4 + (MAP_LAT_TOP - lat) / (MAP_LAT_TOP - MAP_LAT_BOT) * (h - 8)
    for poly in CONTINENTS:
        pts = [(PX(lon), PY(lat)) for lon, lat in poly]
        dr.polygon(pts, fill=(236, 227, 201), outline=(178, 166, 140))
    return (x, y, w, h)

def map_pin(box, num, lon, lat, star=False):
    x, y, w, h = box
    px = x + 4 + (lon + 180) / 360 * (w - 8)
    py = y + 4 + (MAP_LAT_TOP - lat) / (MAP_LAT_TOP - MAP_LAT_BOT) * (h - 8)
    if star:
        dr.polygon([(px, py - 6), (px + 1.8, py - 1.8), (px + 6, py - 1.8), (px + 2.8, py + 1.2),
                    (px + 4, py + 5.6), (px, py + 3), (px - 4, py + 5.6), (px - 2.8, py + 1.2),
                    (px - 6, py - 1.8), (px - 1.8, py - 1.8)], fill=PURPLE, outline=WHITE)
    else:
        dr.ellipse([px - 6.5, py - 6.5, px + 6.5, py + 6.5], fill=RED, outline=WHITE, width=1)
        dr.text((px, py - 1), str(num), font=F(F_SANS_B, 8), fill=WHITE, anchor="mm")
    return px, py

# ---------------------------------------------------------------- layout
# v1.5 FRONT PAGE. Same system as v1.4 (navy masthead with the date as
# the giant serif title, numbers strip with superscript story refs,
# three lead cards, 5x2 grid, pin map + ALSO bottom zone, trust strip,
# footer) minus the ticker band: its ~39 px and a redistribution go to
# the scenes (leads 126 px tall, grid 76 px), per Gap 3 of the analysis.
MX = 20
RIGHT = W - MX          # 1004
CW = RIGHT - MX         # 984

def badge(cx, cy, num, r=10):
    dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=NAVY, outline=WHITE, width=2)
    dr.text((cx, cy - 1), str(num), font=F(F_SANS_B, r + 1), fill=WHITE, anchor="mm")

def ribbon(x_right, y, label):
    f = F(F_COND_B, 9)
    w = tw(label, f) + 12
    dr.rectangle([x_right - w, y, x_right, y + 15], fill=RED)
    dr.text((x_right - w + 6, y + 2), label, font=f, fill=WHITE)
    return w

def src_chip_row(x, xr, y, srcs, chip_label, chip_col):
    tracked(x, y + 1, srcs, F(F_SANS_B, 7.5), GREY, .8)
    chip(xr, y, chip_label, chip_col)

# ---- masthead: navy band, date as the giant serif title
dr.rectangle([0, 0, W, 106], fill=NAVY)
dr.rectangle([0, 106, W, 110], fill=RED)
f_mh = F(F_SANS_B, 10.5)
tracked(MX, 9, "THE WORLD IN ONE DAY", f_mh, WHITE, 2.0)
f_mh2 = F(F_SANS_B, 9)
tracked_r(RIGHT, 10, "29 SOURCED STORIES · 13 DRAWN SCENES · 16 IN BRIEF · ALL TIMES UTC",
          f_mh2, (178, 196, 220), 1.2)
title = "Thursday 3 December 2026"
tsz = fit_size(title, F_SERIF_BLACK, 52, CW)
dr.text((MX - 2, 26), title, font=F(F_SERIF_BLACK, tsz), fill=WHITE)
sub = "Kyiv mall hit by Russian drone · November crosses the 2°C mark · India backs the 850-seat house · Europa Clipper flies past Earth"
f_sub = F(F_SANS, 12.5)
while tw(sub, f_sub) > CW and f_sub.size > 9:
    f_sub = F(F_SANS, f_sub.size - 1)
dr.text((MX, 87), sub, font=f_sub, fill=(240, 196, 186))

# ---- numbers strip (no ticker band in v1.5 — its space went to scenes)
y = 114
dr.line([MX, y, RIGHT, y], fill=RULE, width=1)
tracked(MX, y + 6, "THURSDAY", F(F_SANS_B, 10), DARKRED, 1.8)
tracked(MX, y + 19, "IN NUMBERS", F(F_SANS_B, 10), DARKRED, 1.8)
colx = MX + 96
colw = (RIGHT - colx) / 6
f_num = F(f"{FD}/liberation/LiberationSerif-Bold.ttf", 23)
f_sup = F(F_SANS_B, 10)
f_cap = F(F_SANS, 8)
for i, (val, ref, cap) in enumerate(NUMS15):
    cx = colx + i * colw
    if i:
        dr.line([cx - 7, y + 6, cx - 7, y + 40], fill=RULE, width=1)
    dr.text((cx + 2, y + 3), val, font=f_num, fill=INK)
    vw = tw(val, f_num)
    dr.text((cx + 4 + vw, y + 4), ref, font=f_sup, fill=RED)
    for j, ln in enumerate(wrap(cap, f_cap, colw - 14)):
        dr.text((cx + 2, y + 31 + j * 9.5), ln, font=f_cap, fill=INK2)
y += 52
dr.line([MX, y, RIGHT, y], fill=INK, width=2)
y += 8
print("main zone starts:", y)

# ---- lead row: three cards, Kyiv widest, scenes 126 px tall
LEAD_W = [344, 312, 312]
LEAD_H = 292
LEAD_SCENE = 126
f_lkick = F(F_SANS_B, 8.5)
f_lhead = F(F_SERIF, 20)
f_lbody = F(F_SANS, 8.8)
f_lwhy = F(F_SERIF_IT, 10)
lx = MX
for li in range(3):
    st = PAGE[li]
    num = st["n"]
    w = LEAD_W[li]
    dr.rectangle([lx, y, lx + w, y + LEAD_H], fill=(252, 249, 242), outline=RULE)
    SCENES[st["scene"]](lx + 1, y + 1, w - 2, LEAD_SCENE)
    dr.rectangle([lx, y, lx + w, y + LEAD_SCENE + 1], outline=RULE)
    badge(lx + 15, y + 15, num, 11)
    ribbon(lx + w - 1, y + 1, st["ribbon"])
    ty = y + LEAD_SCENE + 8
    tracked(lx + 10, ty, st["kick"], f_lkick, DARKRED, 1.1)
    ty += 14
    for ln in wrap(st["head"], f_lhead, w - 20):
        dr.text((lx + 10, ty), ln, font=f_lhead, fill=INK)
        ty += 24
    ty += 2
    for ln in wrap(st["body"], f_lbody, w - 20):
        dr.text((lx + 10, ty), ln, font=f_lbody, fill=INK2)
        ty += 11
    ty += 3
    for ln in wrap(st["why"], f_lwhy, w - 20):
        dr.text((lx + 10, ty), ln, font=f_lwhy, fill=DARKRED)
        ty += 12
    src_chip_row(lx + 10, lx + w - 6, y + LEAD_H - 19, st["srcs"], st["chip"], st["chipcol"])
    print(f"lead {num} text ends {ty:.0f} of {y + LEAD_H - 22}")
    lx += w + 8
y += LEAD_H + 8

# ---- grid: 5 columns x 2 rows of numbered scene cards, scenes 76 px
GRID_W = (CW - 4 * 8) / 5
GRID_H = 154
GRID_SCENE = 76
f_gkick = F(F_SANS_B, 7.5)
f_ghead = F(F_SERIF_CB, 14.5)
f_gbody = F(F_SANS, 7.8)
for gi in range(10):
    st = PAGE[gi + 3]
    num = st["n"]
    gx = MX + (gi % 5) * (GRID_W + 8)
    gy = y + (gi // 5) * (GRID_H + 8)
    dr.rectangle([gx, gy, gx + GRID_W, gy + GRID_H], fill=(252, 249, 242), outline=RULE)
    SCENES[st["scene"]](gx + 1, gy + 1, GRID_W - 2, GRID_SCENE)
    dr.rectangle([gx, gy, gx + GRID_W, gy + GRID_SCENE + 1], outline=RULE)
    badge(gx + 12, gy + 12, num, 9)
    ribbon(gx + GRID_W - 1, gy + 1, st["ribbon"])
    ty = gy + GRID_SCENE + 2
    tracked(gx + 7, ty, st["kick"], f_gkick, DARKRED, .9)
    ty += 10
    for ln in wrap(st["head"], f_ghead, GRID_W - 14)[:2]:
        dr.text((gx + 7, ty), ln, font=f_ghead, fill=INK)
        ty += 14.6
    for ln in wrap(st["deck"], f_gbody, GRID_W - 14)[:2]:
        dr.text((gx + 7, ty), ln, font=f_gbody, fill=INK2)
        ty += 9.0
    src_chip_row(gx + 7, gx + GRID_W - 5, gy + GRID_H - 16, st["srcs"], st["chip"], st["chipcol"])
    print(f"grid {num} text ends {ty:.0f} of {gy + GRID_H - 18}")
y += 2 * GRID_H + 8 + 8
print("bottom zone starts:", y)

# ---- bottom zone: filled-silhouette map (left) + ALSO (right)
BZ = y
tracked(MX, BZ, "THE DAY ON THE MAP", F(F_SANS_B, 10), INK, 1.2)
tracked_r(MX + 300, BZ, "PINS 1–13", F(F_SANS_B, 8.5), GREY, 1.0)
mapbox = draw_map(MX, BZ + 14, 300, 116)
for num, (lon, lat) in PINS15.items():
    map_pin(mapbox, num, lon, lat)
map_pin(mapbox, 13, -25, 12, star=True)
f_cap2 = F(F_SANS, 8)
dr.text((MX, BZ + 134), "Pins match stories 1–13 · ★ 13 = the Clipper flyby, above the Atlantic.", font=f_cap2, fill=INK2)

AX = MX + 316
tracked(AX, BZ, "ALSO ON THURSDAY 3 DECEMBER", F(F_SERIF_BOLD, 14), INK, .4)
tracked_r(RIGHT, BZ + 2, "16 MORE STORIES · ALL SOURCED", F(F_SANS_B, 8.5), GREY, 1.0)
dr.line([AX, BZ + 19, RIGHT, BZ + 19], fill=INK, width=2)
f_bcat = F(F_SANS_B, 8)
f_btxt = F(F_SANS, 9)
f_bsrc = F(F_SANS_B, 7.5)
BCOL_W = (RIGHT - AX - 14) / 2
brow_y = BZ + 25
for bi, (cat, txt, src) in enumerate(BRIEFS):
    col = bi // 8
    row = bi % 8
    bx = AX + col * (BCOL_W + 14)
    by = brow_y + row * 16.2
    tracked(bx, by + 1, cat, f_bcat, RED, .7)
    catw = tracked_w(cat, f_bcat, .7) + 7
    srcw = tracked_w(src, f_bsrc, .8)
    line = txt
    while tw(line, f_btxt) > BCOL_W - catw - srcw - 8 and len(line) > 10:
        line = line[:-1]
    if line != txt:
        print(f"brief {bi + 1} TRUNCATED: {txt!r} -> {line!r}")
    dr.text((bx + catw, by), line, font=f_btxt, fill=INK2)
    tracked_r(bx + BCOL_W, by + 1, src, f_bsrc, GREY, .8)
    if row != 7:
        dr.line([bx, by + 13.2, bx + BCOL_W, by + 13.2], fill=(226, 220, 204), width=1)
print("briefs end:", brow_y + 8 * 16.2)

# ---- trust strip: EXCLUDED badge line + affirmative date check
dy = 954
dr.rectangle([MX, dy, RIGHT, dy + 30], fill=(246, 233, 226), outline=RED)
f_dch = F(F_SANS_B, 9.5)
f_dc = F(F_SANS, 9)
lx2 = tracked(MX + 10, dy + 4, "EXCLUDED · NOT 3 DEC:", f_dch, DARKRED, .8)
dr.text((lx2 + 8, dy + 4.5),
        "Mauritania's 224 boat deaths (1–2 Dec) · Warren Buffett, who died 1 Dec · Kyiv's 24 dead (2 Dec strikes, counted apart above)",
        font=f_dc, fill=INK2)
lx3 = tracked(MX + 10, dy + 17, "DATE CHECK:", f_dch, DARKRED, .8)
dr.text((lx3 + 8, dy + 17.5),
        "every story on this page is dated Thursday 3 December 2026, UTC — released, decided, struck or reported that day. November's +2.05°C is the month's figure, published 3 Dec.",
        font=f_dc, fill=INK2)

# ---- footer
fy = 990
dr.line([MX, fy, RIGHT, fy], fill=INK, width=2)
f_ft = F(F_SANS, 8.5)
dr.text((MX, fy + 6), "Every story above is anchored to Thursday 3 December 2026, UTC. Illustrations are drawn editorial artwork.", font=f_ft, fill=INK2)
tracked_r(RIGHT, fy + 6, "CONFIRMED 2+ OUTLETS · OFFICIAL AGENCY/DATA · REPORTED AID/LOCAL TALLY · TONIGHT SPACE EVENT",
          F(F_SANS_B, 7.5), GREY, .8)
dr.text((MX, fy + 19), "Scenes are drawn, not photographs. Map pins are placed on each story's home city or region.", font=f_ft, fill=GREY)

img.save(OUT, optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
