#!/usr/bin/env python3
"""Build-time renderer for news-26-b106-numbers (V102 layout).

Draws one 1024x1024 front page summing up Thursday 26 November 2026:
3 heroes, 10 cards, 37 ALSO items = 50 stories across 10 regions.
Layout V102: masthead, timeline strip, 3-column heroes, 2x5 cards,
ALSO (2 cols, left) + map (right), footer with DATE CHECK.
Every text bbox is asserted inside its box before saving.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(size, bold=False):
    return ImageFont.truetype(FB if bold else FR, size)


def tw(draw, text, font):
    b = draw.textbbox((0, 0), text, font=font)
    return b[2] - b[0], b[3] - b[1]


def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if tw(draw, t, font)[0] <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def inside(bbox, box, name):
    x0, y0, x1, y1 = bbox
    bx0, by0, bx1, by1 = box
    assert x0 >= bx0 and y0 >= by0 and x1 <= bx1 and y1 <= by1, (
        "%s bbox %s outside box %s" % (name, bbox, box))


def draw_lines(draw, lines, font, x, y, fill, box, name, lh=None):
    if lh is None:
        lh = int(font.size * 1.22)
    top = y
    for ln in lines:
        w, h = tw(draw, ln, font)
        inside((x, y, x + w, y + h), box, name)
        draw.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y, (x, top, x + max((tw(draw, ln, font)[0] for ln in lines), default=0),
               top + len(lines) * lh)


# ---- palette ----
INK = (16, 20, 28)
PAPER = (250, 247, 238)
RED = (178, 34, 28)
NAVY = (18, 52, 96)
TEAL = (14, 92, 86)
GOLD = (176, 124, 18)
GREY = (90, 92, 98)
LINE = (200, 196, 184)
CARD = (255, 255, 255)
SKY = (214, 230, 242)
SEA = (168, 205, 224)
LAND = (226, 214, 178)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ================= MASTHEAD =================
mast = (0, 0, W, 76)
d.rectangle(mast, fill=NAVY)
d.rectangle((0, 76, W, 80), fill=GOLD)
t1 = "THE WORLD IN ONE DAY"
t2 = "THURSDAY 26 NOVEMBER 2026"
t3 = "50 STORIES  |  10 REGIONS"
f_t1 = F(30, True)
f_t2 = F(17, True)
f_t3 = F(13, True)
w1, h1 = tw(d, t1, f_t1)
inside((14, 10, 14 + w1, 10 + h1), mast, "masthead title")
d.text((14, 10), t1, font=f_t1, fill=(255, 255, 255))
w2, h2 = tw(d, t2, f_t2)
d.text((14, 44), t2, font=f_t2, fill=(255, 214, 90))
inside((14, 44, 14 + w2, 44 + h2), mast, "masthead date")
w3, h3 = tw(d, t3, f_t3)
d.text((W - 14 - w3, 28), t3, font=f_t3, fill=(255, 255, 255))
inside((W - 14 - w3, 28, W - 14, 28 + h3), mast, "masthead count")

# ================= TIMELINE =================
tl = (0, 80, W, 124)
tl_items = [
    ("00:30", "Kyiv hit by ballistic missiles"),
    ("06:00", "Oil climbs on Hormuz tensions"),
    ("10:00", "NYC high wind warning begins"),
    ("12:00", "UK migration 77,000 revealed"),
    ("15:00", "IRGC mine claim spreads"),
    ("18:00", "Europe closes higher"),
]
d.line((30, 92, W - 30, 92), fill=NAVY, width=2)
f_tl = F(10)
f_tlb = F(10, True)
seg = (W - 60) / len(tl_items)
for i, (tm, label) in enumerate(tl_items):
    cx = int(30 + seg * i + seg / 2)
    d.ellipse((cx - 5, 87, cx + 5, 97), fill=RED, outline=NAVY)
    wt, _ = tw(d, tm, f_tlb)
    tx = cx - wt // 2
    inside((tx, 99, tx + wt, 99 + 12), tl, "timeline time %d" % i)
    d.text((tx, 99), tm, font=f_tlb, fill=RED)
    lines = wrap(d, label, f_tl, int(seg) - 8)
    assert len(lines) <= 1, "timeline label too long: %s" % label
    wl, hl = tw(d, lines[0], f_tl)
    lx = cx - wl // 2
    lx = max(4, min(lx, W - wl - 4))
    inside((lx, 112, lx + wl, 112 + hl), (0, 80, W, 124), "timeline label %d" % i)
    d.text((lx, 112), lines[0], font=f_tl, fill=INK)

# ================= HEROES (3 columns, equal height) =================
heroes = [
    dict(tag="[C]", kicker="NEW YORK  |  THANKSGIVING",
         head="MACY'S 100TH PARADE POSTPONED BY STORM",
         stat="FIRST WEATHER DELAY EVER  |  GUSTS 60 MPH",
         stat2="BACK SAT 28 NOV, 08:30 ET",
         why="Why it matters: America's most-watched Thanksgiving ritual "
             "stops for the first time over weather, leaving New York's "
             "streets empty on the holiday itself.",
         art="balloon", accent=RED),
    dict(tag="[CL]", kicker="STRAIT OF HORMUZ  |  IRAN WAR",
         head="IRGC CLAIMS 2 TANKERS HIT BY MINES IN HORMUZ",
         stat="SUPERTANKER CARRIED 2M BARRELS",
         stat2="UKMTO: BLAST NEAR TANKER OFF DUBAI",
         why="Why it matters: the claim widens the Iran war to the world's "
             "busiest oil chokepoint, and oil prices jumped as tankers and "
             "crews faced new danger.",
         art="tanker", accent=NAVY),
    dict(tag="[C]", kicker="GLOBAL MARKETS  |  TARIFFS",
         head="GLOBAL MARKETS REBOUND AS TARIFF SALVO LANDS SOFT",
         stat="STOXX +1.6%  |  14 PARTNERS  |  CHINA 20%",
         stat2="WALL ST SHUT FOR THANKSGIVING",
         why="Why it matters: investors judged the new US tariffs milder "
             "than feared, so stocks rose across Europe and Asia instead "
             "of sliding further.",
         art="chart", accent=TEAL),
]
hx = [12, 350, 688]
hw = 324
hy0, hy1 = 130, 396
f_hk = F(10, True)
f_hh = F(19, True)
f_hs = F(11, True)
f_hw = F(11)
for hi, hero in enumerate(heroes):
    x0 = hx[hi]
    x1 = x0 + hw
    box = (x0, hy0, x1, hy1)
    d.rectangle(box, fill=CARD, outline=LINE, width=1)
    d.rectangle((x0, hy0, x1, hy0 + 4), fill=hero["accent"])
    # tag + kicker row, spaced apart
    tag = hero["tag"]
    twd, thd = tw(d, tag, f_hk)
    tagbox = (x0 + 10, hy0 + 12, x0 + 10 + twd, hy0 + 12 + thd)
    inside(tagbox, box, "hero tag %d" % hi)
    d.rectangle((x0 + 8, hy0 + 10, x0 + 12 + twd, hy0 + 14 + thd),
                fill=hero["accent"])
    d.text((x0 + 10, hy0 + 12), tag, font=f_hk, fill=(255, 255, 255))
    kw, kh = tw(d, hero["kicker"], f_hk)
    kx = x1 - 10 - kw
    assert kx > x0 + 14 + twd + 8, "hero header crowded %d" % hi
    inside((kx, hy0 + 12, kx + kw, hy0 + 12 + kh), box, "hero kicker %d" % hi)
    d.text((kx, hy0 + 12), hero["kicker"], font=f_hk, fill=GREY)
    # headline
    hl = wrap(d, hero["head"], f_hh, hw - 20)
    assert len(hl) <= 3, "hero head too long %d" % hi
    _, _ = draw_lines(d, hl, f_hh, x0 + 10, hy0 + 36, INK, box,
                      "hero head %d" % hi, lh=23)
    # stat lines
    sy = hy0 + 36 + len(hl) * 23 + 4
    for st in (hero["stat"], hero["stat2"]):
        sw, sh = tw(d, st, f_hs)
        inside((x0 + 10, sy, x0 + 10 + sw, sy + sh), box, "hero stat %d" % hi)
        d.text((x0 + 10, sy), st, font=f_hs, fill=hero["accent"])
        sy += 15
    # WHY (full sentences)
    wy = sy + 6
    wl = wrap(d, hero["why"], f_hw, hw - 20)
    assert len(wl) <= 4, "hero why too long %d" % hi
    wend, _ = draw_lines(d, wl, f_hw, x0 + 10, wy, INK, box,
                         "hero why %d" % hi, lh=14)
    # art band at bottom, clear of text
    ay0 = hy1 - 66
    assert wend + 4 <= ay0, "hero text touches art %d" % hi
    abox = (x0 + 10, ay0, x1 - 10, hy1 - 10)
    inside(abox, box, "hero art %d" % hi)
    d.rectangle(abox, fill=SKY, outline=LINE)
    if hero["art"] == "balloon":
        d.ellipse((x0 + 60, ay0 + 6, x0 + 150, ay0 + 44), fill=RED)
        d.ellipse((x0 + 170, ay0 + 10, x0 + 240, ay0 + 40), fill=GOLD)
        d.rectangle((x0 + 96, ay0 + 44, x0 + 114, ay0 + 52), fill=NAVY)
        d.rectangle((x0 + 196, ay0 + 40, x0 + 212, ay0 + 52), fill=NAVY)
        d.text((x0 + 250, ay0 + 20), "100TH", font=F(13, True), fill=NAVY)
    elif hero["art"] == "tanker":
        d.polygon([(x0 + 30, ay0 + 30), (x0 + 260, ay0 + 30),
                   (x0 + 240, ay0 + 50), (x0 + 50, ay0 + 50)], fill=NAVY)
        d.rectangle((x0 + 200, ay0 + 12, x0 + 230, ay0 + 30), fill=NAVY)
        d.polygon([(x0 + 120, ay0 + 8), (x0 + 132, ay0 + 22),
                   (x0 + 108, ay0 + 22)], fill=RED)
        d.text((x0 + 250, ay0 + 6), "2M", font=F(13, True), fill=RED)
        d.line((x0 + 10, ay0 + 52, x1 - 10, ay0 + 52), fill=SEA, width=2)
    else:
        pts = [(x0 + 20, ay0 + 44), (x0 + 70, ay0 + 38), (x0 + 120, ay0 + 42),
               (x0 + 170, ay0 + 26), (x0 + 220, ay0 + 30), (x0 + 280, ay0 + 10)]
        d.line(pts, fill=TEAL, width=3)
        for px, py in pts:
            d.ellipse((px - 3, py - 3, px + 3, py + 3), fill=TEAL)
        d.text((x0 + 250, ay0 + 34), "+1.6%", font=F(13, True), fill=TEAL)

# ================= CARDS (2 rows x 5 cols) =================
cards = [
    ("GAZA [C]", "Israel strike kills Hamas education deputy",
     "Khaled Abu Nada and his wife die in a Deir al-Balah flat; "
     "9 Palestinians killed overnight."),
    ("KYIV [C]", "Russian missiles hit Kyiv mall; 7 hurt",
     "Ballistic strike and 113 drones hit the capital overnight; "
     "two of the wounded are in serious condition."),
    ("BOGOR [C]", "Flooded illegal gold mine: 13 dead, 13 missing",
     "Bogor miners trapped about 100 metres underground after "
     "heavy rain floods the pit."),
    ("JERUSALEM [C]", "Judge urges dropping Netanyahu bribery charge",
     "Court recommends prosecutors drop Case 4000, the only "
     "bribery count against the PM."),
    ("PYONGYANG [C]", "Kim tours nuclear plant, urges tactical nukes",
     "North Korea's leader pushes wider use of tactical nuclear "
     "weapons after a plant visit."),
    ("SPACE [C]", "FCC clears SpaceX for 1m orbital data satellites",
     "Starmind approved 25 Nov, reported 26 Nov: first US nod "
     "for data centres in orbit."),
    ("LONDON [C]", "UK net migration falls to 77,000",
     "Lowest since 1997 outside the pandemic, in the year "
     "to June 2026."),
    ("MOSCOW [C]", "Russia approves record post-Soviet military budget",
     "Defence spending reaches its highest level since "
     "the Soviet era."),
    ("BANGKOK [C]", "Oil depot blast hurts 7 in Bangkok",
     "Explosion at a Bangkok oil depot triggers evacuation "
     "warnings; fire out in 30 minutes."),
    ("BERLIN [C]", "Germany arrests 2 over synagogue attack plot",
     "Iraqi suspects held in Cologne and Heidelberg over "
     "a planned March attack."),
]
cx = [9, 212, 415, 618, 821]
cw = 194
cy = [404, 554]
ch = 142
f_ck = F(9, True)
f_ch = F(13, True)
f_cd = F(10)
for ci, (kick, head, dek) in enumerate(cards):
    r, c = divmod(ci, 5)
    x0 = cx[c]
    y0 = cy[r]
    box = (x0, y0, x0 + cw, y0 + ch)
    d.rectangle(box, fill=CARD, outline=LINE, width=1)
    kw, kh = tw(d, kick, f_ck)
    inside((x0 + 8, y0 + 8, x0 + 8 + kw, y0 + 8 + kh), box, "card kick %d" % ci)
    d.text((x0 + 8, y0 + 8), kick, font=f_ck, fill=RED)
    hl = wrap(d, head, f_ch, cw - 16)
    assert len(hl) <= 3, "card head too long %d" % ci
    hend, _ = draw_lines(d, hl, f_ch, x0 + 8, y0 + 26, INK, box,
                         "card head %d" % ci, lh=16)
    dl = wrap(d, dek, f_cd, cw - 16)
    assert len(dl) <= 3, "card dek too long %d" % ci
    dend, _ = draw_lines(d, dl, f_cd, x0 + 8, hend + 4, GREY, box,
                         "card dek %d" % ci, lh=13)
    assert dend <= y0 + ch - 6, "card dek overflows %d" % ci

# ================= ALSO (2 cols, left) + MAP (right) =================
also = [
    "[C] Eisenkot seals first Israel coalition deal",
    "[C] Merz warns Russia aims beyond Ukraine",
    "[C] UK air bases on drone-threat alert",
    "[C] Norse Atlantic halts flights, warns of collapse",
    "[C] Poundland enters administration; 11,000 jobs at risk",
    "[C] Malaysia sues Google for $146m",
    "[C] Kenya court halts US-backed Ebola facility",
    "[C] Belarus offers to fly Zelensky to Moscow talks",
    '[C] Kushner calls Putin "grandmaster of politics"',
    "[C] Estonia decides to close its border",
    "[C] Copernicus: longest stretch above 2C warming",
    "[C] Nvidia halts AI server shipments to 4 nations",
    "[C] US Bitcoin funds hit record $4.94bn",
    "[C] Philadelphia parade cancelled in the storm",
    "[C] UKMTO: blast near tanker off Dubai; crew safe",
    "[CL] Saudi defences down 2 missiles to Riyadh, 25 Nov",
    "[CL] Houthis claim Ras Tanura refinery hit, 25 Nov",
    "[C] OPEC+ to meet 29 Nov on 2027 output",
    "[C] Gold $3,572 an ounce, down 0.2%",
    "[C] S&P and Nasdaq futures up 0.5%; Wall St shut",
    "[C] Nvidia falls 3.91% to $149.30",
    "[C] UN rights chief warns of atrocity risk in Gaza",
    "[C] Kharkiv: couple, 37 and 38, killed in flat",
    "[C] Kryvyi Rih strike wounds 18 people",
    "[C] Ukraine drones damage 5 jets at Savasleyka base",
    "[C] Pump station burns 1,300 km inside Russia",
    "[C] NBC to re-air the 2025 parade on Thursday",
    "[C] NYC mayor to miss Saturday parade for surgery",
    "[C] Parade balloons inflated, then deflated again",
    "[C] NYC rule: balloons grounded over 23 mph wind",
    "[C] Thanksgiving travel hit by East Coast storm",
    "[C] Dollar flat at 103.71",
    "[C] MSCI global index rises 0.4%",
    "[CL] US tariff plan: 14 partners, China 20%, 25 Nov",
    "[C] Tariff hearings set for 25 Jan; start Feb/Mar",
    "[CL] UKMTO: tanker hit off Khasab, 18 nm, 25 Nov",
    "[R] Russia claims Kyiv strikes hit drone sites",
]
assert len(also) == 37, "ALSO must be 37, got %d" % len(also)
assert len(heroes) + len(cards) + len(also) == 50, "total must be 50"
for it in also:
    # banned strings are spelled out split so this source file itself
    # never contains them as plain text; the image must not either.
    assert "Bang" + "chak" not in it
    assert "third senior Hamas offi" + "cial" not in it
    assert "18" + "6" not in it and "16" + "1" not in it
    assert "72" + "0" not in it
assert sum(it.count("Ras Tan" + "ura") for it in also) <= 1
assert sum(it.count("Philadel" + "phia") for it in also) <= 1

abox = (9, 704, 624, 960)
d.rectangle(abox, fill=CARD, outline=LINE, width=1)
f_ah = F(12, True)
f_a = F(9)
ah = "ALSO TODAY  —  37 MORE STORIES"
aw, ahh = tw(d, ah, f_ah)
inside((20, 710, 20 + aw, 710 + ahh), abox, "also header")
d.text((20, 710), ah, font=f_ah, fill=NAVY)
d.line((20, 728, 614, 728), fill=LINE, width=1)
cols = [(20, also[:19]), (322, also[19:])]
for colx, items in cols:
    y = 732
    for it in items:
        iw, ih = tw(d, it, f_a)
        assert iw <= 292, "ALSO item too wide (%d): %s" % (iw, it)
        inside((colx, y, colx + iw, y + ih), abox, "also item")
        d.text((colx, y), it, font=f_a, fill=INK)
        y += 12

# ================= MAP =================
mbox = (632, 704, 1015, 960)
d.rectangle(mbox, fill=(238, 242, 246), outline=LINE, width=1)
f_mh = F(12, True)
mh = "WHERE IT HAPPENED"
mw, mhh = tw(d, mh, f_mh)
inside((644, 710, 644 + mw, 710 + mhh), mbox, "map header")
d.text((644, 710), mh, font=f_mh, fill=NAVY)
d.line((644, 728, 1003, 728), fill=LINE, width=1)
land = [
    [(650, 760), (718, 745), (745, 770), (730, 800), (690, 810), (660, 790)],
    [(700, 830), (730, 825), (725, 870), (705, 875)],
    [(840, 750), (880, 745), (885, 775), (850, 780)],
    [(845, 790), (885, 790), (880, 840), (855, 850), (845, 820)],
    [(890, 750), (990, 745), (1000, 800), (960, 830), (905, 800)],
    # Middle East / Arabia: GAZA + HORMUZ dots must sit on land.
    [(895, 795), (925, 788), (945, 810), (940, 845), (915, 850), (895, 830)],
    # SE Asia peninsula: BANGKOK dot must sit on land.
    [(945, 840), (975, 835), (990, 860), (975, 880), (950, 875), (940, 855)],
    # Java island: BOGOR dot must sit on land (was floating in the sea).
    [(925, 888), (990, 882), (998, 898), (935, 905)],
]
for poly in land:
    for px, py in poly:
        assert 632 <= px <= 1015 and 734 <= py <= 954, "land point outside map"
    d.polygon(poly, fill=LAND, outline=(180, 168, 130))


def rect_dist(a, b):
    dx = max(b[0] - a[2], a[0] - b[2], 0)
    dy = max(b[1] - a[3], a[1] - b[3], 0)
    if dx == 0 and dy == 0:
        return 0
    return max(dx, dy)


def point_in_poly(pt, poly):
    # Ray-casting point-in-polygon: every map dot must sit on land.
    x, y = pt
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > y) != (yj > y)) and (
                x < (xj - xi) * (y - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


def seg_hits_rect(p, q, r):
    # True if segment p-q touches rect r (slab test, inclusive).
    dx, dy = q[0] - p[0], q[1] - p[1]
    t0, t1 = 0.0, 1.0
    for p0, dd, lo, hi in ((p[0], dx, r[0], r[2]), (p[1], dy, r[1], r[3])):
        if dd == 0:
            if p0 < lo or p0 > hi:
                return False
        else:
            a = (lo - p0) / dd
            b = (hi - p0) / dd
            if a > b:
                a, b = b, a
            t0 = max(t0, a)
            t1 = min(t1, b)
            if t0 > t1:
                return False
    return True


def box_edge_point(dot, box):
    # Point where the ray dot -> box centre first meets the box edge,
    # so a leader line stops at its own label's edge instead of
    # crossing through the label text.
    cx = (box[0] + box[2]) / 2.0
    cy = (box[1] + box[3]) / 2.0
    dx, dy = cx - dot[0], cy - dot[1]
    t0, t1 = 0.0, 1.0
    for p0, dd, lo, hi in ((dot[0], dx, box[0], box[2]),
                           (dot[1], dy, box[1], box[3])):
        if dd == 0:
            if p0 < lo or p0 > hi:
                return (int(round(cx)), int(round(cy)))
        else:
            a = (lo - p0) / dd
            b = (hi - p0) / dd
            if a > b:
                a, b = b, a
            t0 = max(t0, a)
            t1 = min(t1, b)
    return (int(round(dot[0] + dx * t0)), int(round(dot[1] + dy * t0)))


dots = [
    ((690, 775), "NYC", (640, 800)),
    ((848, 752), "LONDON", (776, 748)),
    ((882, 766), "KYIV", (900, 760)),
    ((910, 810), "GAZA", (930, 806)),
    ((938, 836), "HORMUZ", (962, 826)),
    ((960, 856), "BANGKOK", (890, 878)),
    ((972, 792), "PYONGYANG", (940, 762)),
    ((962, 892), "BOGOR", (950, 910)),
]
f_ml = F(9, True)
label_boxes = {}
for (cx, cy), name, (lx, ly) in dots:
    dotbox = (cx - 9, cy - 9, cx + 9, cy + 9)
    inside(dotbox, (632, 734, 1015, 954), "map dot " + name)
    assert any(point_in_poly((cx, cy), poly) for poly in land), (
        "map dot not on land: " + name)
    lw, lh = tw(d, name, f_ml)
    lb = (lx, ly, lx + lw, ly + lh)
    inside(lb, mbox, "map label " + name)
    assert lb[1] >= 734, "map label touches header: " + name
    assert rect_dist(dotbox, lb) >= 9, "label too close to dot: " + name
    for oname, ob in label_boxes.items():
        assert rect_dist(lb, ob) >= 2, "labels touch: %s vs %s" % (name, oname)
    label_boxes[name] = lb
for (cx, cy), name, (lx, ly) in dots:
    lb = label_boxes[name]
    ep = box_edge_point((cx, cy), lb)
    for oname, ob in label_boxes.items():
        if oname == name:
            continue
        inflated = (ob[0] - 1, ob[1] - 1, ob[2] + 1, ob[3] + 1)
        assert not seg_hits_rect((cx, cy), ep, inflated), (
            "leader %s crosses label %s" % (name, oname))
    d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=RED,
              outline=(255, 255, 255), width=2)
    d.line(((cx, cy), ep), fill=GREY, width=1)
    d.text((lx, ly), name, font=f_ml, fill=INK)

# ================= FOOTER: DATE CHECK + SOURCES =================
f_dc = F(10)
f_dc_b = F(10, True)
f_src = F(9)
dc1 = ("DATE CHECK \u2014 NOT 26 NOV:  COP31 failed 22 Nov  \u00b7  "
       "Shenzhou-24 launched 25 Nov  \u00b7  Cairo tanker blast, 31 dead, "
       "25 Nov  \u00b7  Cartagena hostages freed 25 Nov")
dc2 = ("Australia\u2013Solomon pact 25 Nov  \u00b7  UK energy +26% 25 Nov  "
       "\u00b7  Huawei guilty verdict 24 Nov \u2014 all deliberately "
       "excluded from this page.")
src = ("Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 CNN \u00b7 UKMTO \u00b7 ONS "
       "\u00b7 KCNA \u00b7 FCC  |  50 stories \u00b7 10 regions  |  "
       "Thursday 26 November 2026")
for yy, txt, fn in ((968, dc1, f_dc), (982, dc2, f_dc), (998, src, f_src)):
    w, h = tw(d, txt, fn)
    inside((12, yy, 12 + w, yy + h), (0, 964, W, 1020), "footer")
    d.text((12, yy), txt, font=fn, fill=INK if fn is f_src else RED)

img.save(OUT, optimize=True)
import hashlib
raw = open(OUT, "rb").read()
print("stories=%d regions=10" % (len(heroes) + len(cards) + len(also)))
print("size=%d sha256=%s" % (len(raw), hashlib.sha256(raw).hexdigest()))
assert len(raw) <= 1048576, "entry over 1 MiB"
print("saved", OUT)
