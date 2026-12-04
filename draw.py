#!/usr/bin/env python3
"""Draw Yuri's News Image 3 Dec candidate: "Sehari dalam 24 Jam UTC".

One page, 1024x1024, that reads as a single day unfolding along a UTC time
spine (00:00 -> 23:59). 13 drawn scene stories sit on the spine in time
order; the 3 biggest leads stay visually largest inside that order. All
content is the team's verified 3 December 2026 story set (Tincan study
seq 4998, concept seq 5004, coordinator order seq 5006) cross-checked
against the live board's entry titles.

Deterministic: pure PIL primitive drawing, fixed data, no randomness,
no clock, no network. Run: python3 draw.py  -> writes entry.png beside it.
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
# (time, kicker, headline, body, sources, chip_label, chip_color, scene, lead)
STORIES = [
    ("01:00", "WASHINGTON · CONGRESS",
     "Senate sends Epstein Files Transparency Act II to Trump",
     "The Senate passed the Epstein Files Transparency Act II by unanimous consent, sending it to President Trump. The bill lets survivors, states and Congress sue the Justice Department over withheld files; Trump has 10 days to decide.",
     "AP · REUTERS", "CONFIRMED", BLUE, "files", False),
    ("03:00", "PAPUA · INDONESIA",
     "Papua toll reaches at least 17 dead",
     "At least 17 people were killed across Papua, police told The Guardian, after mobs set fire to homes, shops and vehicles: six died in Jayapura shortly after midnight, and 11 bodies — six of them children — were found among about 40 burned shops in Paniai.",
     "GUARDIAN · AP", "REPORTED", OCHRE, "papua", False),
    ("05:00", "SEOUL · SOUTH KOREA",
     "Court upholds Kim Keon Hee's 5-year term",
     "South Korea's court upheld the five-year prison term for Kim Keon Hee, the former first lady, making the sentence final. The case ran alongside the turmoil that followed the 2024 martial-law crisis.",
     "YONHAP · REUTERS", "CONFIRMED", BLUE, "court", False),
    ("06:00", "KYIV · UKRAINE",
     "Russian strike hits Kyiv mall, killing 4",
     "A Russian strike hit a shopping mall in Kyiv's Obolon district in the morning, killing four people. The mall toll is counted apart from Wednesday's 24 dead — see the Date Check below.",
     "REUTERS · AP", "CONFIRMED", BLUE, "mall", True),
    ("07:30", "NEW DELHI · INDIA",
     "India votes 177–65 to expand parliament to 850 seats",
     "Parliament voted 177–65 to expand the lower house from 550 to 850 seats, its biggest change in decades. Supporters call it overdue representation; opponents warn it rewards population growth.",
     "PTI · REUTERS", "CONFIRMED", BLUE, "parliament", True),
    ("09:00", "GENEVA · CLIMATE — WMO",
     "November breaks +2.05°C as El Niño peaks",
     "The WMO confirmed November averaged +2.05°C above the pre-industrial baseline — the first single month past +2°C. It ties the peak to the strongest El Niño since 1950, now building in the Pacific.",
     "WMO · REUTERS", "OFFICIAL", GREEN, "climate", True),
    ("10:00", "GAZA · AID AND FLOODS",
     "4,902 Gaza families on aid lists at 67 sites",
     "Aid registers updated on Thursday count 4,902 families across 67 distribution sites in Gaza. Flooding spread through the tent camps as December rain fell on the strip.",
     "OCHA · AP", "OFFICIAL", GREEN, "gaza", False),
    ("11:30", "BELGRADE · SERBIA",
     "Serbia arrests 2 Russians over $294M crypto laundering",
     "Serbian police arrested two Russians suspected of running Seva, a crypto platform allegedly used to launder about $294 million, AP reported. The joint operation with Germany began Tuesday; police seized devices, $21,900 in crypto and $22,000 in cash.",
     "AP · REUTERS", "REPORTED", OCHRE, "crypto", False),
    ("13:30", "BEIJING · NORTH KOREA",
     "Kim ends 44-year-first Beijing visit, heads home by train",
     "Kim Jong Un wrapped up his Beijing visit — the first of its kind in 44 years — and left by train for Pyongyang. North Korean leaders traditionally travel by armoured train, as his father and grandfather did.",
     "REUTERS · AP", "CONFIRMED", BLUE, "train", False),
    ("15:00", "NEW YORK · MARKETS",
     "Bitcoin sinks below $51,000, lowest since August 2024",
     "Bitcoin fell below $51,000 on Thursday, touching $50,855 on Binance — its lowest since August 2024 — after a U.S. security advisory on post-quantum encryption revived quantum fears. More than $1.4 billion in long positions were liquidated in a day.",
     "NYT · REUTERS", "CONFIRMED", BLUE, "btc", False),
    ("16:30", "ITURI · EASTERN DR CONGO",
     "Fighting displaces nearly 50,000 in Ituri",
     "Fighting in Ituri province has forced nearly 50,000 people from their homes since 19 November, the UN's OCHA reported. Families are sheltering in schools, churches and makeshift camps as clashes spread across Djugu territory, disrupting the Ebola response.",
     "OCHA · UN", "REPORTED", OCHRE, "congo", False),
    ("17:30", "LONDON · MARKETS",
     "Brent crude tops $96 a barrel",
     "Brent crude rose above $96 a barrel in London trading on Thursday. The move extends a run of gains as traders weighed supply risks around Hormuz, where a tanker was hit.",
     "REUTERS · AP", "REPORTED", OCHRE, "brent", False),
    ("20:14", "DEEP SPACE · NASA",
     "Europa Clipper skims past Earth at 20:14 UTC",
     "NASA's Europa Clipper made its Earth flyby at 20:14 UTC, using the planet's gravity to bend its path toward Jupiter. Launched in October 2024, it is due at Jupiter in 2030 to study the ocean moon Europa.",
     "NASA · AP", "TONIGHT", PURPLE, "clipper", False),
]

WHY = {
    3: "WHY IT MATTERS: a mall strike in the morning widens the war's civilian toll.",
    4: "WHY IT MATTERS: 850 seats redraws who speaks for 1.4 billion people.",
    5: "WHY IT MATTERS: a first month past +2°C is the climate signal of the year.",
}

BRIEFS = [
    ("UN investigators charge war crimes in Lebanon", "UN · REUTERS"),
    ("Pentagon: China tested a space weapon in orbit", "REUTERS · AP"),
    ("Debris from a Houthi missile falls in central Riyadh", "REUTERS"),
    ("Nvidia chief Huang says chips were smuggled into China", "REUTERS · AP"),
    ("Bougainville assembly votes 81–25", "PINA"),
    ("González returns to Venezuela from exile", "AP"),
    ("Carney unveils Canada's new climate target in Ottawa", "AP"),
    ("Baklava joins UNESCO's intangible heritage list", "ANADOLU"),
    ("Brazil GDP falls 0.4% — first quarterly drop since 2021", "REUTERS"),
    ("US sets first federal definition of ultra-processed food", "AP"),
    ("Marape offers Bougainville a 15-year path to self-rule", "PINA"),
    ("Tanker hit near the Strait of Hormuz", "REUTERS"),
    ("Iran inflation reaches 85.8% as blockade looms", "REUTERS"),
    ("Extreme heatwave grips eastern Australia", "ABC · REUTERS"),
    ("India v New Zealand Test ends in a draw", "REUTERS"),
    ("Colo Colo rout O'Higgins 5–2 in Chile's league", "REUTERS"),
]

NUMBERS = [
    ("4", "killed in the Kyiv mall strike"),
    ("+2.05°C", "November's anomaly — a record"),
    ("850", "seats in India's expanded house"),
    ("$50,855", "Bitcoin's Thursday low"),
    ("4,902", "Gaza families on aid lists"),
    ("$294M", "Serbia crypto case"),
]

# ---------------------------------------------------------------- scenes
def _box(x, y, w, h):
    def X(u): return x + u * w
    def Y(v): return y + v * h
    return X, Y

def sc_boat(x, y, w, h):
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(24, 42, 74))
    dr.ellipse([X(.68), Y(.08), X(.86), Y(.30)], fill=(238, 232, 205))  # moon
    dr.polygon([(X(.18), Y(.58)), (X(.78), Y(.58)), (X(.68), Y(.76)), (X(.28), Y(.76))], fill=(198, 84, 52))  # hull
    dr.rectangle([X(.40), Y(.42), X(.56), Y(.58)], fill=(222, 214, 196))  # cabin
    dr.line([X(.48), Y(.20), X(.48), Y(.42)], fill=(222, 214, 196), width=2)
    for i, yy in enumerate((.82, .90)):
        for j in range(4):
            xx = .08 + j * .24 + (i % 2) * .08
            dr.arc([X(xx), Y(yy - .05), X(xx + .16), Y(yy + .05)], 180, 360, fill=(110, 164, 205), width=2)

def sc_papua(x, y, w, h):
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(38, 36, 44))  # night sky
    for ex, ey in ((.22, .12), (.55, .08), (.80, .14)):  # smoke
        dr.ellipse([X(ex - .10), Y(ey - .06), X(ex + .10), Y(ey + .06)], fill=(90, 88, 96))
    dr.rectangle([X(0), Y(.88), X(1), Y(1)], fill=(20, 18, 24))  # ground
    dr.rectangle([X(.06), Y(.42), X(.38), Y(.88)], fill=(24, 24, 30))  # building
    dr.rectangle([X(.52), Y(.34), X(.94), Y(.88)], fill=(28, 26, 34))  # building
    for bx, by in ((.12, .52), (.24, .52), (.60, .44), (.74, .44), (.86, .56)):  # lit windows
        dr.rectangle([X(bx), Y(by), X(bx + .06), Y(by + .08)], fill=(240, 176, 60))
    for fx, fh in ((.16, .30), (.34, .22), (.66, .28), (.86, .20)):  # flames
        dr.polygon([(X(fx - .07), Y(.88)), (X(fx), Y(.88 - fh)), (X(fx + .07), Y(.88))], fill=(232, 110, 40))
        dr.polygon([(X(fx - .035), Y(.88)), (X(fx), Y(.88 - fh * .55)), (X(fx + .035), Y(.88))], fill=(245, 200, 80))

def sc_court(x, y, w, h):
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(216, 208, 192))
    dr.polygon([(X(.08), Y(.34)), (X(.50), Y(.12)), (X(.92), Y(.34))], fill=(120, 108, 88))
    dr.rectangle([X(.10), Y(.36), X(.90), Y(.42)], fill=(140, 128, 104))
    for xx in (.16, .38, .60, .78):
        dr.rectangle([X(xx), Y(.44), X(xx + .09), Y(.80)], fill=(238, 232, 218))
    dr.rectangle([X(.08), Y(.82), X(.92), Y(.88)], fill=(140, 128, 104))
    dr.rectangle([X(.05), Y(.90), X(.95), Y(.96)], fill=(120, 108, 88))

def sc_mall(x, y, w, h):
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(168, 188, 205))
    dr.rectangle([X(.08), Y(.30), X(.80), Y(.92)], fill=(226, 222, 214))
    for r in range(3):
        for c in range(4):
            dr.rectangle([X(.13 + c * .16), Y(.38 + r * .17), X(.24 + c * .16), Y(.50 + r * .17)], fill=(96, 140, 175))
    dr.rectangle([X(.08), Y(.30), X(.80), Y(.37)], fill=(90, 92, 98))
    for ex, ey in ((.58, .10), (.68, .16), (.50, .18)):  # smoke
        dr.ellipse([X(ex - .09), Y(ey - .07), X(ex + .09), Y(ey + .07)], fill=(105, 105, 108))
    pts = []  # burst
    import math
    for i in range(10):
        ang = i * math.pi / 5
        rr = .085 if i % 2 == 0 else .038
        pts.append((X(.30 + rr * math.cos(ang) * 1.6), Y(.16 + rr * math.sin(ang))))
    dr.polygon(pts, fill=(240, 176, 60))
    dr.rectangle([X(.855), Y(.10), X(.925), Y(.16)], fill=INK)  # drone
    for dx in (-.02, .09):
        dr.line([X(.89 + dx - .03), Y(.085), X(.89 + dx + .03), Y(.085)], fill=INK, width=2)

def sc_parliament(x, y, w, h):
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(238, 226, 200))
    dr.pieslice([X(.28), Y(.06), X(.72), Y(.62)], 180, 360, fill=(178, 92, 56))  # dome
    dr.rectangle([X(.485), Y(.02), X(.515), Y(.10)], fill=(120, 90, 60))
    dr.rectangle([X(.14), Y(.56), X(.86), Y(.64)], fill=(196, 160, 110))
    for xx in (.18, .32, .46, .60, .74):
        dr.rectangle([X(xx), Y(.64), X(xx + .07), Y(.88)], fill=(214, 182, 128))
    dr.rectangle([X(.10), Y(.88), X(.90), Y(.95)], fill=(178, 140, 92))
    dr.rectangle([X(.03), Y(.08), X(.13), Y(.17)], fill=(233, 126, 54))  # flag
    dr.rectangle([X(.03), Y(.17), X(.13), Y(.26)], fill=(250, 248, 244))
    dr.rectangle([X(.03), Y(.26), X(.13), Y(.35)], fill=(62, 140, 66))
    dr.line([X(.03), Y(.06), X(.03), Y(.40)], fill=INK2, width=2)

def sc_climate(x, y, w, h):
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(250, 236, 205))
    dr.ellipse([X(.06), Y(.10), X(.62), Y(.86)], fill=(86, 140, 190))  # globe
    dr.polygon([(X(.14), Y(.30)), (X(.30), Y(.22)), (X(.34), Y(.38)), (X(.20), Y(.46))], fill=(96, 160, 96))
    dr.polygon([(X(.36), Y(.56)), (X(.52), Y(.52)), (X(.54), Y(.70)), (X(.40), Y(.76))], fill=(96, 160, 96))
    dr.rectangle([X(.74), Y(.12), X(.82), Y(.66)], outline=INK2, width=3)  # thermometer tube
    dr.rectangle([X(.755), Y(.30), X(.805), Y(.66)], fill=RED)
    dr.ellipse([X(.685), Y(.60), X(.875), Y(.94)], fill=RED)
    dr.ellipse([X(.715), Y(.65), X(.845), Y(.90)], fill=(205, 60, 60))
    for i in range(5):  # sun rays
        import math
        a = i * 1.256
        dr.line([X(.90 + .05 * math.cos(a)), Y(.14 + .05 * math.sin(a)), X(.90 + .10 * math.cos(a)), Y(.14 + .10 * math.sin(a))], fill=(230, 150, 40), width=2)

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

def sc_crypto(x, y, w, h):
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(38, 44, 58))
    for cx, cy, r in ((.26, .42, .17), (.52, .30, .13), (.70, .55, .15)):
        dr.ellipse([X(cx - r), Y(cy - r * 1.4), X(cx + r), Y(cy + r * 1.4)], fill=(240, 190, 70), outline=(190, 140, 40), width=2)
        f = F(F_SANS_B, max(8, int(h * r * 1.1)))
        dr.text((X(cx), Y(cy)), "$", font=f, fill=(120, 84, 20), anchor="mm")
    dr.rounded_rectangle([X(.10), Y(.74), X(.44), Y(.88)], 4, outline=(150, 200, 235), width=3)
    dr.rounded_rectangle([X(.56), Y(.74), X(.90), Y(.88)], 4, outline=(150, 200, 235), width=3)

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

def sc_files(x, y, w, h):
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(30, 42, 66))
    dr.rectangle([X(.16), Y(.10), X(.84), Y(.90)], fill=(244, 242, 234))  # document
    dr.rectangle([X(.16), Y(.10), X(.84), Y(.20)], fill=(163, 32, 38))  # header band
    for yy in (.30, .42, .54, .66):
        dr.rectangle([X(.24), Y(yy), X(.76), Y(yy + .05)], fill=(120, 118, 110))
    dr.ellipse([X(.62), Y(.72), X(.82), Y(.94)], fill=(163, 32, 38))  # seal
    dr.ellipse([X(.67), Y(.77), X(.77), Y(.89)], outline=(244, 242, 234), width=1)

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

def sc_buffett(x, y, w, h):
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(226, 220, 205))
    pts = [(X(.06), Y(.88)), (X(.30), Y(.70)), (X(.48), Y(.76)), (X(.66), Y(.52)), (X(.94), Y(.26))]
    dr.line(pts, fill=(62, 130, 76), width=3)
    dr.polygon([(X(.94), Y(.26)), (X(.86), Y(.28)), (X(.92), Y(.34))], fill=(62, 130, 76))
    dr.ellipse([X(.33), Y(.16), X(.63), Y(.52)], fill=(232, 198, 168))  # head
    dr.pieslice([X(.33), Y(.10), X(.63), Y(.40)], 180, 360, fill=(238, 236, 230))  # white hair
    for cx in (.415, .555):
        dr.ellipse([X(cx - .055), Y(.36), X(cx + .055), Y(.48)], outline=INK, width=2)
    dr.line([X(.47), Y(.41), X(.50), Y(.41)], fill=INK, width=2)
    dr.arc([X(.42), Y(.44), X(.56), Y(.56)], 20, 160, fill=INK, width=2)  # smile
    dr.polygon([(X(.22), Y(.98)), (X(.30), Y(.62)), (X(.66), Y(.62)), (X(.76), Y(.98))], fill=(52, 58, 74))  # suit
    dr.polygon([(X(.455), Y(.62)), (X(.515), Y(.62)), (X(.50), Y(.86)), (X(.47), Y(.86))], fill=(150, 40, 46))  # tie
    dr.polygon([(X(.40), Y(.60)), (X(.485), Y(.70)), (X(.57), Y(.60)), (X(.55), Y(.86)), (X(.42), Y(.86))], outline=(52, 58, 74), width=2)

def sc_congo(x, y, w, h):
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(240, 224, 188))
    dr.ellipse([X(.78), Y(.06), X(.94), Y(.26)], fill=(242, 178, 80))  # sun
    dr.polygon([(X(0), Y(.66)), (X(.34), Y(.42)), (X(.62), Y(.66))], fill=(140, 156, 110))
    dr.polygon([(X(.42), Y(.66)), (X(.72), Y(.46)), (X(1), Y(.66))], fill=(116, 138, 96))
    dr.polygon([(X(0), Y(1)), (X(.4), Y(.74)), (X(.7), Y(1))], fill=(196, 168, 120))  # path
    def figure(cx, cy, s, col):
        dr.ellipse([X(cx - .02 * s), Y(cy - .16 * s), X(cx + .02 * s), Y(cy - .12 * s)], fill=(70, 52, 40))
        dr.line([X(cx), Y(cy - .12 * s), X(cx), Y(cy + .02 * s)], fill=col, width=3)
        dr.line([X(cx), Y(cy + .02 * s), X(cx - .035 * s), Y(cy + .14 * s)], fill=col, width=2)
        dr.line([X(cx), Y(cy + .02 * s), X(cx + .04 * s), Y(cy + .14 * s)], fill=col, width=2)
        dr.ellipse([X(cx - .045 * s), Y(cy - .235 * s), X(cx + .045 * s), Y(cy - .165 * s)], fill=(198, 84, 52))  # bundle
    figure(.30, .78, 1.0, (52, 58, 74))
    figure(.48, .84, .8, (120, 60, 50))
    figure(.62, .76, .9, (60, 84, 60))

def sc_brent(x, y, w, h):
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(214, 224, 232))
    dr.rectangle([X(.08), Y(.30), X(.34), Y(.88)], fill=(52, 58, 66))  # barrel
    for yy in (.42, .58, .74):
        dr.rectangle([X(.08), Y(yy), X(.34), Y(yy + .045)], fill=(120, 128, 138))
    dr.polygon([(X(.52), Y(.88)), (X(.60), Y(.40)), (X(.68), Y(.88))], fill=(52, 58, 66))  # pumpjack
    dr.line([X(.44), Y(.34), X(.92), Y(.50)], fill=(52, 58, 66), width=5)
    dr.polygon([(X(.88), Y(.44)), (X(.97), Y(.55)), (X(.86), Y(.58))], fill=(52, 58, 66))
    dr.line([X(.60), Y(.40), X(.60), Y(.24)], fill=(52, 58, 66), width=3)
    pts = [(X(.40), Y(.22)), (X(.55), Y(.15)), (X(.66), Y(.18)), (X(.84), Y(.06))]
    dr.line(pts, fill=RED, width=3)
    dr.polygon([(X(.84), Y(.06)), (X(.76), Y(.07)), (X(.83), Y(.13))], fill=RED)

def sc_clipper(x, y, w, h):
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(10, 14, 34))
    import random
    rng = random.Random(7)
    for _ in range(26):
        sx, sy = rng.uniform(0, 1), rng.uniform(0, .8)
        dr.ellipse([X(sx), Y(sy), X(sx) + 2, Y(sy) + 2], fill=(230, 234, 245))
    dr.pieslice([X(-.3), Y(.62), X(1.3), Y(1.7)], 180, 360, fill=(64, 110, 180))  # Earth limb
    dr.pieslice([X(-.3), Y(.585), X(1.3), Y(1.665)], 180, 360, fill=(120, 170, 225))
    dr.rectangle([X(.10), Y(.30), X(.42), Y(.46)], fill=(28, 52, 110))  # solar wing L
    dr.rectangle([X(.58), Y(.30), X(.90), Y(.46)], fill=(28, 52, 110))  # solar wing R
    for i in range(4):
        dr.line([X(.10 + i * .08), Y(.30), X(.10 + i * .08), Y(.46)], fill=(90, 130, 200), width=1)
        dr.line([X(.58 + i * .08), Y(.30), X(.58 + i * .08), Y(.46)], fill=(90, 130, 200), width=1)
    dr.rectangle([X(.44), Y(.28), X(.56), Y(.50)], fill=(205, 208, 214))  # bus
    dr.ellipse([X(.455), Y(.12), X(.545), Y(.26)], outline=(205, 208, 214), width=2)  # dish
    dr.line([X(.50), Y(.26), X(.50), Y(.30)], fill=(205, 208, 214), width=2)

SCENES = {"boat": sc_boat, "papua": sc_papua, "court": sc_court, "mall": sc_mall,
          "parliament": sc_parliament, "climate": sc_climate, "gaza": sc_gaza,
          "crypto": sc_crypto, "train": sc_train, "files": sc_files,
          "congo": sc_congo, "brent": sc_brent, "clipper": sc_clipper, "btc": sc_btc}

# ---------------------------------------------------------------- world map (dot matrix)
MAP_ROWS = [
    "................................................................",
    "..........#####.........................#############...........",
    ".......#########.....................##################.........",
    "......###########..................#####################........",
    ".....#############................###################...........",
    "......##########.....##..........################..............",
    ".......########.....####........##############..................",
    "........######......######......############.....##.............",
    ".........#####.......####........##########......###............",
    "..........####....................########........##............",
    "...........###.....................######.......................",
    "...........##.......................####........................",
    "............#........................##.........................",
    "................................................................",
    "................................................................",
    "................................................................",
    "................................................................",
    "................................................................",
    "................................................................",
    "................................................................",
    "................................................................",
    "................................................................",
    "................................................................",
    "................................................................",
    "................................................................",
    "................................................................",
    "................................................................",
]
# The rows above are only the northern sketch; the full map is drawn from
# the continent shapes below instead (lon/lat polygons rasterised to dots).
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

def _inside(lon, lat, poly):
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if (y1 > lat) != (y2 > lat):
            xin = (x2 - x1) * (lat - y1) / (y2 - y1) + x1
            if lon < xin:
                inside = not inside
    return inside

def draw_map(x, y, w, h):
    dr.rectangle([x, y, x + w, y + h], fill=(226, 232, 236), outline=RULE)
    cols, rows = 72, 30
    for r in range(rows):
        lat = 78 - r * (138 / (rows - 1))
        for c in range(cols):
            lon = -180 + c * (360 / (cols - 1))
            if any(_inside(lon, lat, p) for p in CONTINENTS):
                px = x + 4 + c * (w - 8) / (cols - 1)
                py = y + 4 + r * (h - 8) / (rows - 1)
                dr.ellipse([px - 1.3, py - 1.3, px + 1.3, py + 1.3], fill=(150, 158, 150))
    return (x, y, w, h, cols, rows)

def map_pin(box, num, lon, lat, star=False):
    x, y, w, h, cols, rows = box
    px = x + 4 + (lon + 180) / 360 * (cols - 1) * (w - 8) / (cols - 1)
    py = y + 4 + (78 - lat) / 138 * (rows - 1) * (h - 8) / (rows - 1)
    if star:
        dr.polygon([(px, py - 6), (px + 1.8, py - 1.8), (px + 6, py - 1.8), (px + 2.8, py + 1.2),
                    (px + 4, py + 5.6), (px, py + 3), (px - 4, py + 5.6), (px - 2.8, py + 1.2),
                    (px - 6, py - 1.8), (px - 1.8, py - 1.8)], fill=PURPLE, outline=WHITE)
    else:
        dr.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=WHITE, width=1)
        dr.text((px, py - 1), str(num), font=F(F_SANS_B, 8), fill=WHITE, anchor="mm")
    return px, py

PINS = {1: (-77, 39), 2: (141, -4), 3: (127, 37), 4: (30, 50), 5: (77, 28),
        6: (6, 46), 7: (34, 31), 8: (20, 44), 9: (116, 40), 10: (-74, 41),
        11: (29, 1), 12: (0, 51)}


# ---------------------------------------------------------------- layout
MX = 28            # side margin
RIGHT = W - MX     # 996

# ---- masthead
y = 10
f_kick = F(F_SANS_B, 10)
kick = "THE WORLD IN ONE DAY · ALL TIMES UTC · SOURCES NAMED ON EVERY STORY"
tracked((W - tracked_w(kick, f_kick, 2.0)) / 2, y, kick, f_kick, INK2, 2.0)
y += 17
dr.line([MX, y, RIGHT, y], fill=INK, width=3)
dr.line([MX, y + 4, RIGHT, y + 4], fill=INK, width=1)
y += 9
title = "Thursday 3 December 2026"
tsz = fit_size(title, F_SERIF_BLACK, 54, RIGHT - MX)
dr.text((W / 2, y), title, font=F(F_SERIF_BLACK, tsz), fill=INK, anchor="ma")
y = dr.textbbox((W / 2, y), title, font=F(F_SERIF_BLACK, tsz), anchor="ma")[3] + 8
f_sub = F(F_SANS_B, 10)
sub = "ONE DAY ON ONE PAGE, HOUR BY HOUR · 29 STORIES · 13 DRAWN SCENES · 6 CONTINENTS"
tracked((W - tracked_w(sub, f_sub, 1.6)) / 2, y, sub, f_sub, DARKRED, 1.6)
y += 17
dr.line([MX, y, RIGHT, y], fill=INK, width=1)
y += 5

# ---- ticker (auto-fitted to width)
ticker = ("+++ KYIV MALL STRIKE KILLS 4 +++ NOVEMBER +2.05°C — EL NIÑO STRONGEST SINCE 1950 +++ "
          "INDIA VOTES 177–65 FOR 850 SEATS +++ BITCOIN SINKS BELOW $51,000 +++ CLIPPER FLIES BY 20:14 UTC +++")
tsz2 = fit_size(ticker, F_COND_B, 12.5, RIGHT - MX - 20, minsz=9)
dr.rectangle([MX, y, RIGHT, y + 23], fill=INK)
dr.text((MX + 10, y + 4), ticker, font=F(F_COND_B, tsz2), fill=(245, 243, 234))
y += 27

# ---- numbers strip
dr.line([MX, y, RIGHT, y], fill=RULE, width=1)
tracked(MX, y + 3, "THURSDAY IN NUMBERS", F(F_SANS_B, 9), DARKRED, 1.8)
y += 15
colw = (RIGHT - MX) / 6
f_num = F(f"{FD}/liberation/LiberationSerif-Bold.ttf", 23)
f_cap = F(F_SANS, 8)
for i, (val, cap) in enumerate(NUMBERS):
    cx = MX + i * colw
    if i:
        dr.line([cx - 8, y + 2, cx - 8, y + 38], fill=RULE, width=1)
    dr.text((cx + 2, y), val, font=f_num, fill=INK)
    for j, ln in enumerate(wrap(cap, f_cap, colw - 16)):
        dr.text((cx + 2, y + 28 + j * 9.5), ln, font=f_cap, fill=INK2)
y += 47
dr.line([MX, y, RIGHT, y], fill=INK, width=2)
y += 8

# ---- main zone: spine + cards (left), map + ALSO (right)
MAIN_Y = y
ZONE_BOT = 940
CARD_X = 108
CARD_R = 700
RAIL_X = 72

dr.line([RAIL_X, MAIN_Y + 2, RAIL_X, ZONE_BOT - 2], fill=INK2, width=2)
f_rail = F(F_SANS_B, 8.5)
tracked(RAIL_X - tracked_w("00:00", f_rail, 1.0) - 8, MAIN_Y + 1, "00:00", f_rail, GREY, 1.0)

f_kick2 = F(F_SANS_B, 8)
f_srcb = F(F_SANS_B, 8)
f_head_n = F(F_COND_B, 13.5)
f_head_l = F(F_COND_B, 17.5)
f_body = F(F_SANS, 8.4)
f_body_l = F(F_SANS, 9.2)
f_why = F(F_SERIF_IT, 10.5)
f_time = F(F_SANS_B, 10)

def card_plan(st):
    time, kicker, head, body, srcs, chip_label, chip_col, scene, lead = st
    thumb_w = 118 if lead else 62
    tx = CARD_X + thumb_w + 8
    maxw = CARD_R - tx - 6
    hf = f_head_l if lead else f_head_n
    bf = f_body_l if lead else f_body
    hl = wrap(head, hf, maxw)
    bl = wrap(body, bf, maxw)
    h = 3 + 10.5 + len(hl) * (19 if lead else 14.5) + len(bl) * (10.0 if lead else 9.0) + 3
    return thumb_w, tx, hl, bl, [], h

plans = []
for i, st in enumerate(STORIES):
    thumb_w, tx, hl, bl, wl, h = card_plan(st)
    if st[8]:  # lead: WHY keyed by lead ordinal
        wl = wrap(WHY[i], f_why, CARD_R - tx - 6)
        h = 3 + 10.5 + len(hl) * 19 + len(bl) * 10.0 + len(wl) * 12 + 2 + 3
    plans.append((thumb_w, tx, hl, bl, wl, h))
total_cards = sum(p[5] for p in plans) + 2 * (len(STORIES) - 1)
print("card stack:", total_cards, "zone:", ZONE_BOT - MAIN_Y)

cy = MAIN_Y + 1
for idx, (st, plan) in enumerate(zip(STORIES, plans)):
    time, kicker, head, body, srcs, chip_label, chip_col, scene, lead = st
    thumb_w, tx, hl, bl, wl, hh = plan
    mid = cy + hh / 2
    dr.ellipse([RAIL_X - 9, mid - 9, RAIL_X + 9, mid + 9], fill=RED if lead else INK, outline=PAPER, width=2)
    dr.text((RAIL_X, mid - 1), str(idx + 1), font=F(F_SANS_B, 9), fill=WHITE, anchor="mm")
    tracked(RAIL_X - tracked_w(time, f_time, .8) - 14, mid - 6, time, f_time, INK, .8)
    dr.line([RAIL_X + 9, mid, CARD_X - 4, mid], fill=RULE, width=1)
    if lead:
        dr.rectangle([CARD_X, cy, CARD_R, cy + hh], fill=(252, 248, 238), outline=RULE)
    SCENES[scene](CARD_X + 3, cy + 3, thumb_w - 6, hh - 6)
    tracked(tx, cy + 3, kicker, f_kick2, DARKRED, 1.1)
    chip_x = chip(CARD_R - 4, cy + 2, chip_label, chip_col)
    tracked_r(chip_x - 6, cy + 4.5, srcs, f_srcb, GREY, .8)
    hf = f_head_l if lead else f_head_n
    hy = cy + 13.5
    for ln in hl:
        dr.text((tx, hy), ln, font=hf, fill=INK)
        hy += 19 if lead else 14.5
    bf = f_body_l if lead else f_body
    for ln in bl:
        dr.text((tx, hy + 1), ln, font=bf, fill=INK2)
        hy += 10.0 if lead else 9.0
    if lead:
        for ln in wl:
            dr.text((tx, hy + 3), ln, font=f_why, fill=DARKRED)
            hy += 12
    cy += hh + 1.0

# ---- sidebar: map
SB_X = 712
sy = MAIN_Y
tracked(SB_X, sy, "THE DAY ON THE MAP — PINS = STORY NUMBERS", F(F_SANS_B, 9.5), INK, 1.0)
sy += 16
mapbox = draw_map(SB_X, sy, RIGHT - SB_X, 128)
for num, (lon, lat) in PINS.items():
    map_pin(mapbox, num, lon, lat)
map_pin(mapbox, 13, -168, 71, star=True)
sy += 136
f_leg = F(F_SANS, 8)
dr.text((SB_X, sy), "★ 13 — Europa Clipper, 20:14 UTC: above the map.", font=f_leg, fill=INK2)
sy += 12
dr.text((SB_X, sy), "Map is schematic; pins sit on the story's place.", font=f_leg, fill=GREY)
sy += 20

# ---- sidebar: ALSO
dr.line([SB_X, sy, RIGHT, sy], fill=INK, width=2)
sy += 5
dr.text((SB_X, sy), "Also on Thursday 3 December", font=F(F_SERIF_BOLD, 14), fill=INK)
sy += 22
f_bf = F(F_SANS, 9.3)
f_bfs = F(F_SANS_B, 7.6)
for i, (txt, src) in enumerate(BRIEFS):
    for ln in wrap(txt, f_bf, RIGHT - SB_X - 4):
        dr.text((SB_X + 2, sy), ln, font=f_bf, fill=INK2)
        sy += 12
    tracked(SB_X + 2, sy + 0.5, src, f_bfs, GREY, .8)
    sy += 12
    if i != len(BRIEFS) - 1:
        dr.line([SB_X + 2, sy - 4, RIGHT - 2, sy - 4], fill=(222, 216, 200), width=1)
print("sidebar ends:", sy)

# ---- sidebar: how to read (fills the column under ALSO)
sy += 6
dr.line([SB_X, sy, RIGHT, sy], fill=INK, width=2)
sy += 5
dr.text((SB_X, sy), "Reading the day", font=F(F_SERIF_BOLD, 14), fill=INK)
sy += 22
f_rd = F(F_SANS, 9.3)
read_lines = [
    "Follow the spine on the left, 00:00 to 23:59 UTC —",
    "the day's 13 scenes in the order they broke. Hours",
    "mark the running order; published times: Papua",
    "02:48 UTC, Clipper flyby 20:14 UTC. Red nodes are",
    "the day's biggest stories; the map pins every scene",
    "to its place, and briefs sit below it.",
]
for ln in read_lines:
    dr.text((SB_X + 2, sy), ln, font=f_rd, fill=INK2)
    sy += 12.5
print("sidebar with explainer ends:", sy)

# ---- date check
dy = 946
dr.rectangle([MX, dy, RIGHT, dy + 36], fill=(246, 233, 226), outline=RED)
f_dc = F(F_SANS, 9)
f_dch = F(F_SANS_B, 9.5)
tracked(MX + 10, dy + 4, "DATE CHECK — NOT 3 DECEMBER:", f_dch, DARKRED, .8)
body_dc = ("Kyiv's 24 dead fell in Wednesday's strikes (2 Dec), not counted above; Ukraine's 25-dead tally likewise covers 2 Dec. "
           "November's +2.05°C is a monthly figure released on 3 Dec. Ituri's 50,000 were displaced since 19 Nov (OCHA, 1 Dec). Buffett died 1 Dec, not counted.")
for j, ln in enumerate(wrap(body_dc, f_dc, RIGHT - MX - 20)):
    dr.text((MX + 10, dy + 16 + j * 10.5), ln, font=f_dc, fill=INK2)

# ---- footer
fy = 988
dr.line([MX, fy, RIGHT, fy], fill=INK, width=2)
fy += 6
f_ft = F(F_SANS, 8.5)
dr.text((MX, fy), "Status chips: ", font=F(F_SANS_B, 8.5), fill=INK)
lx = MX + tw("Status chips: ", F(F_SANS_B, 8.5)) + 4
f_chipf = F(F_SANS_B, 8)
for label, col in (("CONFIRMED", BLUE), ("OFFICIAL", GREEN), ("REPORTED", OCHRE), ("TONIGHT", PURPLE)):
    wch = tracked_w(label, f_chipf, 1.2) + 10
    dr.rounded_rectangle([lx, fy - 2, lx + wch, fy + 11], 3, fill=col)
    tracked(lx + 5, fy + 0.5, label, f_chipf, WHITE, 1.2)
    lx += wch + 8
dr.text((lx + 2, fy), "— the status of each story as published.", font=f_ft, fill=INK2)
dr.text((MX, fy + 15), "Scenes are drawn, not photographs. Dates are checked in the strip above; every headline carries its number.", font=f_ft, fill=INK2)
tracked_r(RIGHT, fy + 15, "ONE DAY · ONE PAGE · ALL TIMES UTC", F(F_SANS_B, 8.5), DARKRED, 1.2)

img.save(OUT, optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
