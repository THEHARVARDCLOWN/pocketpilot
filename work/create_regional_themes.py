"""Draw the Rajasthan, Punjab, West Bengal and Maharashtra themes as original SVG.

Run from the handoff root. Everything here is drawn from code, with no traced or embedded images.
To add a region: draw its motif, border and stickers, then add one entry to REGIONS.
"""
from art_kit import *

flat = lambda d, fill: p(d, fill, "none", 0)
spot = lambda x, y, size, fill: e(x, y, size, fill=fill, stroke="none", w=0)
ring = lambda n, radius, start=0: [(100 + radius * math.cos(start + k * math.tau / n), 100 + radius * math.sin(start + k * math.tau / n), start + k * math.tau / n) for k in range(n)]


# --- motifs: one emblem per region, 200 x 200, in two colours ---------------
def bandhani(a, b, w=4):
    """Tie-dye dots in rings, the pattern pinched into Rajasthani bandhani."""
    out = spot(100, 100, 7 + w / 2, b)
    for n, radius, size, tone in ((8, 24, 5, a), (16, 44, 4.6, b), (24, 88, 4.4, a)):
        out += "".join(spot(x, y, size + w * .35, tone) for x, y, _ in ring(n, radius))
    return out + "".join(at(p("M0 -10 Q-12 -22 0 -34 Q12 -22 0 -10Z", "none", a, w), 100, 100, 1, k * 45).replace("M0 -10", "M0 -50").replace("-12 -22 0 -34 Q12 -22 0 -10", "-15 -64 0 -80 Q15 -64 0 -50") for k in range(8))

def phulkari(a, b, w=4):
    """Darn-stitch diamonds, the 'flower work' of Punjabi shawls."""
    out = ""
    for i in range(-2, 3):
        for j in range(-2, 3):
            if abs(i) + abs(j) > 2:
                continue
            x, y, tone = 100 + 34 * i, 100 + 34 * j, a if (i + j) % 2 == 0 else b
            out += "".join(p(f"M{x - 13 + d} {y + d * s_:g} L{x + d} {y - 13 * s_ + d * s_:g}", "none", tone, w * .8) for s_ in (1, -1) for d in (0, 6.5, 13))
    return out + p("M100 4 L196 100 100 196 4 100Z", "none", a, w)

def alpona(a, b, w=4):
    """Rice-paste alpona: an open lotus with a trailing leaf edge."""
    out = e(100, 100, 15, fill="none", stroke=b, w=w) + spot(100, 100, 5, b)
    for k in range(8):
        out += at(p("M0 -20 Q-21 -42 0 -66 Q21 -42 0 -20Z M0 -30 V-52", "none", a, w), 100, 100, 1, k * 45)
        out += at(p("M0 -70 Q-14 -76 -11 -88 Q-3 -94 0 -84 Q3 -94 11 -88 Q14 -76 0 -70Z", "none", b, w * .8), 100, 100, 1, k * 45 + 22.5)
    return out

def dancer(color, w=4, tarpa=False):
    """A Warli figure: two triangles meeting at the waist."""
    b = e(0, -46, 7.5, fill=color, stroke="none", w=0) + flat("M-15 -36 H15 L0 -12Z M0 -14 L-13 10 H13Z", color)
    b += p("M-6 10 L-12 30 L-18 30 M6 10 L12 30 L18 30", "none", color, w * .7)
    if tarpa:
        return b + p("M-13 -35 L-20 -20 L-30 -30 M13 -35 L18 -22 L6 -40", "none", color, w * .7) + p("M-6 -44 Q-30 -36 -40 -2 L-56 8 L-42 16 L-32 2 Q-24 -30 -6 -44Z", color, color, 1)
    return b + p("M-14 -35 L-25 -22 L-34 -30 M14 -35 L25 -22 L34 -30", "none", color, w * .7)

def warli(a, b, w=4):
    """The tarpa dance: figures linked in a ring around the player."""
    out = "".join(at(dancer(a, w), x, y, .72, math.degrees(t) + 90) for x, y, t in ring(8, 62))
    return out + at(dancer(b, w, True), 106, 106, .66) + e(100, 100, 94, fill="none", stroke=a, w=w * .7).replace("/>", ' stroke-dasharray="2 9" stroke-linecap="round"/>')

def warli_mark(a, b, w=4):
    return at(dancer(a, 7), 100, 116, 1.75) + "".join(spot(x, y, 5, b) for x, y, _ in ring(22, 90))


# --- borders, 24 x 19 -------------------------------------------------------
def edge_arches(a, b, c):
    """Cusped arches from a jharokha window."""
    return r(0, 0, 24, 5, a, stroke="none", sw=0) + flat("M0 4 H24 V8 Q23 12 19 12 Q17 17 12 18 Q7 17 5 12 Q1 12 0 8Z", a) + flat("M6 5 H18 Q18 11 12 14 Q6 11 6 5Z", b) + spot(12, 8.4, 1.9, c)

def edge_stitches(a, b, c):
    """Stepped phulkari diamonds."""
    return (r(0, 0, 24, 3, a, stroke="none", sw=0) + flat("M12 3 L20 11 12 19 4 11Z", a) + flat("M12 7 L16 11 12 15 8 11Z", b)
            + flat("M0 4 L6 10 0 16Z M24 4 L18 10 24 16Z", c) + flat("M0 7.5 L2.6 10 0 12.6Z M24 7.5 L21.4 10 24 12.6Z", a))

def edge_saree(a, b, c):
    """Laal paar: the broad red edge of a white Bengali sari."""
    return (r(0, 0, 24, 9, a, stroke="none", sw=0) + p("M0 4.5 Q3 1.6 6 4.5 T12 4.5 T18 4.5 T24 4.5", "none", b, 1.3) + r(0, 11, 24, 1.8, a, stroke="none", sw=0)
            + flat("M12 13 Q8.6 15 12 19 Q15.4 15 12 13Z", a) + spot(0, 15, 1.4, c) + spot(24, 15, 1.4, c))

def edge_narali(a, b, c):
    """Narali: the coconut-row edge of a Paithani."""
    out = r(0, 0, 24, 6, b, stroke="none", sw=0) + "".join(flat(f"M{x} 1 l2 2 -2 2 -2 -2Z", c) for x in (4, 12, 20))
    return out + "".join(flat(f"M{x - 4} 6 H{x + 4} V9 Q{x + 2} 12 {x} 18 Q{x - 2} 12 {x - 4} 9Z", a) + spot(x, 9, 1.2, b) for x in (4, 12, 20))


# --- hangings above each page header, 80 x 44 -------------------------------
def bloom(x, y, tone, heart, size=1.0):
    return at("".join(e(5 * math.cos(k), 5 * math.sin(k), 4, fill=tone, stroke=heart, w=.8) for k in (j * math.pi / 3 for j in range(6))) + e(0, 0, 3.6, fill=heart, stroke="none", w=0), x, y, size)

def hang_bunting():
    line = p("M0 5 Q40 11 80 5", "none", "#7c4a1c", 2)
    return line + "".join(p(f"M{x - 11} {y} H{x + 11} L{x} {y + 25}Z", tone, "#ffffff", 1.6) + spot(x, y + 8, 2.6, "#ffffff") for x, y, tone in ((13, 6, "#c42f68"), (40, 8, "#f0a321"), (67, 6, "#2f66b4")))

def hang_tassels():
    out = p("M0 5 H80", "none", "#7c4a1c", 2.4)
    for x, tone, n in ((10, "#d02f6b", 36), (30, "#f08a1e", 28), (50, "#3b8f4d", 36), (70, "#f2bd2e", 28)):
        out += p(f"M{x} 5 V{n - 14}", "none", "#7c4a1c", 1.4) + e(x, n - 15, 5, fill=tone, stroke="#5b2417", w=1) + p(f"M{x - 4} {n - 10} L{x - 6} {n + 3} H{x + 6} L{x + 4} {n - 10}Z", tone, "#5b2417", 1) + p(f"M{x - 2} {n - 7} V{n + 1} M{x + 2} {n - 7} V{n + 1}", "none", "#fff3d6", .9)
    return out

def hang_shola():
    out = p("M0 4 Q20 18 40 4 T80 4", "none", "#3f7a4a", 2.6)
    for x, y in ((7, 9), (15, 11), (25, 11), (33, 9), (47, 9), (55, 11), (65, 11), (73, 9)):
        out += e(x, y, 3.8, fill="#ffffff", stroke="#8a6f4a", w=1.4)
    return out + "".join(p(f"M{x} 6 V24", "none", "#3f7a4a", 2) + e(x, 18, 3.4, fill="#ffffff", stroke="#8a6f4a", w=1.4) + bloom(x, 29, "#d8322f", "#f3bf3f", .95) for x in (0, 40, 80))

def hang_marigold():
    mango = lambda x, n: p(f"M{x} 5 Q{x - 8} {n * .5:g} {x} {n} Q{x + 8} {n * .5:g} {x} 5Z", LEAF, LEAF_DEEP, 1.3)
    return p("M0 5 H80", "none", BROWN, 2.6) + mango(20, 36) + mango(60, 36) + "".join(bloom(x, y, tone, "#c75a12", .82) for x in (0, 40, 80) for y, tone in ((8, "#f59a1c"), (20, "#f7c52f"), (32, "#f59a1c")))


# --- shared stickers, recoloured per region ---------------------------------
def ledger(cover, trim, motif):
    """Bahi khata: the cloth-bound account book tied with a cord."""
    b = p("M34 58 L150 40 L172 148 L54 170Z", "#fff6e0") + p("M56 162 L168 142 M54 154 L166 134", "none", "#d8c39a", 2)
    b += p("M28 50 L146 32 L164 132 L46 152Z", cover) + p("M37 59 L139 43 L154 125 L53 142Z", "none", trim, 3)
    b += at(motif(trim, trim, 8), 58, 62, .34, -8) if motif else ""
    return b + p("M118 36 L136 137", "none", trim, 6) + p("M128 92 Q150 78 158 96 Q148 106 128 92 Q142 112 134 124 M128 92 Q116 112 122 124", "none", trim, 4) + e(128, 92, 5, fill=trim, w=2)

def bag(cloth, trim, motif):
    b = p("M72 70 Q70 22 100 22 Q130 22 128 70", "none", INK, 12) + p("M72 70 Q70 22 100 22 Q130 22 128 70", "none", trim, 6)
    b += p("M40 64 Q100 74 160 64 L166 170 Q100 184 34 170Z", cloth) + p("M39 80 Q100 90 161 80 M36 156 Q100 170 164 156", "none", trim, 5)
    return b + at(motif(trim, trim, 8), 65, 86, .35)

def taxi(body, roof, stripe):
    b = p("M22 138 V112 Q24 102 44 100 L62 70 Q68 60 84 60 H124 Q136 60 142 70 L156 98 Q178 102 180 116 V138Z", body)
    b += p("M56 80 L62 70 Q68 60 84 60 H124 Q136 60 142 70 L148 80Z", roof) + p("M66 98 L76 72 H98 V98Z M104 98 V72 H124 Q130 72 133 78 L142 98Z", "#cfe6df", w=2.6)
    b += r(88, 48, 28, 12, "#fff6e0", 3, sw=2.4) + p("M22 118 H180", "none", stripe, 5) + p("M101 100 V136 M110 110 H120", "none", INK, 2.4)
    b += e(172, 112, 6, fill="#fff6e0", w=2.4) + r(14, 132, 172, 9, "#d9d3c4", 4, sw=2.4)
    for x in (56, 146):
        b += e(x, 142, 18, fill=INK) + e(x, 142, 8, fill="#e8e0cc", w=2)
    return b

def gullak(clay, band):
    """The clay coin pot, painted in the region's colours."""
    return undiyal().replace(TERRA, clay).replace(CREAM, band)

def tree(h=150, crown=LEAF):
    b = p(f"M-6 0 Q-3 {-h * .4:g} -7 {-h * .62:g} H7 Q3 {-h * .4:g} 6 0Z", BROWN, INK, 2.6)
    return b + e(0, -h * .74, h * .27, h * .24, fill=crown, w=2.8) + p(f"M{-h * .14:g} {-h * .78:g} q8 -10 16 -2 M{h * .02:g} {-h * .68:g} q9 -8 16 1", "none", "#cfe0a0", 2.4)


# --- Rajasthan --------------------------------------------------------------
def hawa_mahal():
    """Hawa Mahal's stepped pink screen of small domed windows."""
    pink, deep = "#e08573", "#c4604f"
    b = r(12, 156, 176, 24, pink) + "".join(p(f"M{x} 180 v-12 q8 -10 16 0 v12Z", "#6d2b2c", w=2) for x in (28, 58, 92, 126, 156))
    for y, half, n in ((126, 82, 7), (96, 68, 6), (66, 48, 4), (40, 26, 2)):
        b += r(100 - half, y, 2 * half, 30, pink) + p(f"M{100 - half} {y + 27} H{100 + half}", "none", "#fff3e2", 3)
        step = 2 * half / n
        for k in range(n):
            x = 100 - half + step * (k + .5)
            b += p(f"M{x - 8:g} {y + 22} V{y + 11} Q{x:g} {y - 1} {x + 8:g} {y + 11} V{y + 22}Z", "#fff3e2", deep, 1.6) + p(f"M{x - 4:g} {y + 21} V{y + 13} Q{x:g} {y + 7} {x + 4:g} {y + 13} V{y + 21}Z", "#7d3136", "none", 0)
        for x in (100 - half, 100 + half):
            b += p(f"M{x - 9} {y} Q{x - 8} {y - 12} {x} {y - 13} Q{x + 8} {y - 12} {x + 9} {y}Z", deep, w=2.4) + p(f"M{x} {y - 13} v-7", "none", TURMERIC, 3)
    return b + p("M78 40 Q80 18 100 16 Q120 18 122 40Z", deep) + p("M100 16 V5", "none", TURMERIC, 4) + spot(100, 5, 3.4, TURMERIC)

def kathputli():
    """The string puppet, with a turban, moustache and swinging skirt."""
    b = p("M62 4 H138", "none", BROWN, 7) + p("M72 6 L56 96 M100 6 V24 M128 6 L144 96", "none", INK, 1.6)
    skirt = p("M78 104 Q100 112 122 104 L150 176 Q100 194 50 176Z", "#c42f68") + p("M55 164 Q100 181 145 164", "none", "#f6c245", 6) + p("M88 110 L74 168 M100 111 V174 M112 110 L126 168", "none", "#8f1c49", 2.4)
    b += g(skirt, cls="sway") + p("M80 72 Q100 66 120 72 L122 108 Q100 116 78 108Z", "#2f66b4") + p("M82 98 Q100 106 118 98", "none", "#f6c245", 5)
    b += p("M80 76 Q62 80 56 98 M120 76 Q138 80 144 98", "none", INK, 13) + p("M80 76 Q62 80 56 98 M120 76 Q138 80 144 98", "none", "#2f66b4", 8) + e(56, 99, 6, fill="#b87345", w=2.4) + e(144, 99, 6, fill="#b87345", w=2.4)
    head = e(100, 52, 19, 21, fill="#b87345") + p("M78 44 Q76 20 100 20 Q124 20 122 44 Q100 34 78 44Z", "#f0a321") + p("M82 38 Q100 24 118 30 M84 28 Q104 22 120 40", "none", "#c42f68", 3.4) + p("M120 34 Q136 40 132 60", "none", "#f0a321", 6)
    head += spot(92, 51, 2.8, INK) + spot(108, 51, 2.8, INK) + p("M100 60 Q90 56 84 63 M100 60 Q110 56 116 63", "none", INK, 3.6) + p("M95 66 Q100 69 105 66", "none", INK, 2)
    return b + g(head, cls="nod")

def camel():
    c = "#d9a158"
    b = p("M58 112 L54 172 M76 116 L78 172 M124 116 L122 172 M142 110 L146 172", "none", INK, 13) + p("M58 112 L54 172 M76 116 L78 172 M124 116 L122 172 M142 110 L146 172", "none", c, 7)
    b += p("M44 104 Q40 84 60 82 Q76 80 84 58 Q94 40 106 58 Q114 80 130 84 Q146 86 150 72 Q152 50 158 38 Q164 28 178 32 L192 40 Q194 48 184 49 L172 50 Q172 74 166 96 Q160 122 136 122 H64 Q46 122 44 104Z", c)
    b += p("M44 98 Q32 110 36 128", "none", INK, 4) + p("M162 34 L158 24 L168 29", c) + spot(173, 39, 2.6, INK) + p("M182 45 L190 44", "none", INK, 2)
    b += p("M72 84 Q82 66 86 56 Q95 44 104 56 Q110 72 122 84 L126 112 H68Z", "#c42f68") + p("M70 100 H125", "none", "#f6c245", 6) + p("M78 84 Q95 92 116 84", "none", "#ffffff", 3) + "".join(p(f"M{x} 112 v9", "none", "#2f66b4", 4.4) for x in (72, 84, 97, 110, 122))
    return b + p("M151 80 Q160 86 170 78", "none", "#c42f68", 6) + e(160, 88, 5, fill="#f6c245", w=2)

def kachori():
    b = e(100, 146, 82, 26, fill="#2f66b4") + e(100, 141, 82, 25, fill="#fff6e0") + e(100, 141, 66, 17, fill="none", stroke="#2f66b4", w=3).replace("/>", ' stroke-dasharray="3 8" stroke-linecap="round"/>')
    for x, y in ((72, 124), (124, 124), (98, 98)):
        b += p(f"M{x - 36} {y + 4} Q{x - 32} {y - 24} {x} {y - 25} Q{x + 32} {y - 24} {x + 36} {y + 4} Q{x} {y + 20} {x - 36} {y + 4}Z", "#d9912f") + p(f"M{x - 20} {y - 8} Q{x - 10} {y - 17} {x + 4} {y - 16} M{x + 12} {y - 10} l6 4 M{x - 6} {y} l8 3", "none", "#f6c871", 3)
    return b + e(150, 104, 20, 9, fill="#8a5230") + p("M130 104 Q132 124 150 124 Q168 124 170 104", "#c9793a") + e(150, 104, 19, 8, fill="#4f8a3c", w=2)


# --- Punjab -----------------------------------------------------------------
def tractor():
    b = p("M58 100 V44 H112 L118 100Z", "#cfe6df") + p("M52 44 H120", "none", INK, 11) + p("M52 44 H120", "none", "#d8322f", 6)
    b += p("M104 88 H168 Q180 90 180 104 V136 H100Z", "#d8322f") + p("M44 98 Q70 78 104 98 V140 H44Z", "#d8322f") + p("M116 102 H168 M116 113 H168", "none", "#ffe2b0", 4) + p("M148 88 V58 q0 -6 6 -6", "none", INK, 7)
    b += p("M96 82 L108 74", "none", INK, 4) + p("M62 92 q2 -18 18 -18 q14 0 16 18", "#7a3b20")
    b += e(66, 136, 40, fill=INK) + e(66, 136, 20, fill="#f2bd2e") + e(66, 136, 6, fill=INK) + "".join(p(f"M{66 + 31 * math.cos(k):.1f} {136 + 31 * math.sin(k):.1f} L{66 + 38 * math.cos(k):.1f} {136 + 38 * math.sin(k):.1f}", "none", "#8c7a6b", 3.4) for k in (j * math.pi / 7 for j in range(14)))
    return b + e(160, 152, 24, fill=INK) + e(160, 152, 11, fill="#f2bd2e") + e(182, 108, 5, fill="#fff6e0", w=2.4)

def dhol():
    """The dhol, ready for bhangra."""
    b = p("M52 64 Q100 6 156 58", "none", INK, 9) + p("M52 64 Q100 6 156 58", "none", "#d02f6b", 5)
    b += p("M46 66 Q100 44 154 66 Q168 106 154 146 Q100 168 46 146 Q32 106 46 66Z", "#c9793a")
    b += p("M50 70 L72 150 L94 60 L112 152 L132 62 L150 144", "none", "#fff3d6", 4.4) + p("M50 144 L70 60 L94 154 L112 58 L132 152 L150 70", "none", "#fff3d6", 4.4)
    b += e(44, 106, 17, 43, fill="#fff3d6") + e(44, 106, 9, 28, fill="#ecd3a2", w=2) + p("M156 64 Q172 106 156 148", "none", "#d02f6b", 9)
    b += g(p("M14 60 Q22 84 40 92", "none", INK, 9) + p("M14 60 Q22 84 40 92", "none", "#f2bd2e", 5), cls="nod")
    for x, tone in ((92, "#d02f6b"), (108, "#f2bd2e"), (124, "#3b8f4d")):
        b += p(f"M{x} 156 v14", "none", INK, 2.6) + e(x, 174, 7, fill=tone, w=2.4)
    return b

def kite():
    """A Basant kite."""
    b = p("M100 118 Q130 150 104 162 T118 192", "none", INK, 2.4)
    b += p("M100 14 L166 72 L100 140 L34 72Z", "#f2bd2e") + p("M100 14 L166 72 L100 76Z", "#d02f6b") + p("M100 140 L34 72 L100 76Z", "#3b8f4d") + p("M100 14 V140 M34 72 Q100 28 166 72", "none", INK, 2.6)
    b += e(100, 74, 15, fill="#fff6e0") + at(phulkari("#d02f6b", "#f08a1e", 9), 88, 62, .12)
    return b + p("M86 138 L100 128 L114 138 L107 158 L100 144 L93 158Z", "#f08a1e") + p("M108 162 l12 -7 v14Z M108 162 l-12 -7 v14Z", "#d02f6b", w=2)

def lassi():
    b = p("M62 56 L74 170 Q100 182 126 170 L138 56Z", "#c9793a") + p("M68 104 Q100 116 132 104 M70 124 Q100 136 130 124", "none", "#fff3d6", 4.4) + p("M76 74 L82 156", "none", "#e9a56c", 5)
    b += "".join(spot(x, y, 3, "#fff3d6") for x, y in ((80, 115), (93, 119), (107, 119), (120, 115)))
    b += e(100, 56, 40, 13, fill="#e9a56c") + p("M64 54 Q66 34 82 38 Q90 22 104 32 Q120 24 122 40 Q138 42 136 55 Q100 68 64 54Z", "#fffaf0") + p("M82 48 Q90 40 98 47 M106 42 q8 -4 12 4", "none", "#e6d4ae", 3)
    return b + p("M86 44 l6 -4 M108 50 l7 -2 M98 38 l5 3", "none", "#5b9a4c", 3.6) + spot(116, 47, 2.4, "#d8322f")

def mustard(h=60):
    b = p(f"M0 0 Q4 {-h * .5:g} 0 {-h} M1 {-h * .4:g} Q-12 {-h * .5:g} -14 {-h * .72:g} M2 {-h * .5:g} Q12 {-h * .6:g} 14 {-h * .82:g}", "none", LEAF_DEEP, 3.4) + p(f"M0 -4 Q-18 -6 -22 -20 Q-6 -20 0 -4 M1 -10 Q16 -12 22 -24 Q6 -26 1 -10", LEAF, "none", 0)
    return b + "".join(spot(x + dx, y + dy, 4.4, tone) for x, y in ((0, -h), (-14, -h * .74), (14, -h * .84)) for dx, dy, tone in ((-4, 0, "#f6c52c"), (4, 0, "#f6c52c"), (0, -5, "#fbd95a"), (0, 4, "#eeb01c")))


# --- West Bengal ------------------------------------------------------------
def howrah():
    """Howrah Bridge, 340 x 170."""
    steel, w = "#5e7f8c", 6
    top = "M6 118 L92 14 Q170 92 248 14 L334 118"
    b = p(top, "none", INK, 13) + p("M92 14 V160 M248 14 V160", "none", INK, 17)
    b += p("M34 84 V118 M62 50 V118 M118 40 V118 M144 58 V118 M170 65 V118 M196 58 V118 M222 40 V118 M278 50 V118 M306 84 V118", "none", steel, 4)
    b += p("M34 118 L62 50 L92 118 L118 40 L144 118 L170 65 L196 118 L222 40 L248 118 L278 50 L306 118", "none", steel, 3.4)
    b += p(top, "none", "#86a5ae", 7) + p("M92 14 V160 M248 14 V160", "none", "#86a5ae", 10)
    return b + p("M0 121 H340", "none", INK, 14) + p("M0 121 H340", "none", steel, 8) + p("M80 160 H104 M236 160 H260", "none", INK, 14)

def owl():
    """The painted wooden owl of Natungram, companion of Lakshmi."""
    b = p("M58 176 Q38 120 52 68 Q50 40 56 24 Q74 38 100 38 Q126 38 144 24 Q150 40 148 68 Q162 120 142 176 Q100 188 58 176Z", "#fff6e0")
    b += p("M56 90 Q38 124 60 164 Q76 132 72 96Z M144 90 Q162 124 140 164 Q124 132 128 96Z", "#d8322f") + p("M56 110 Q62 116 71 114 M54 128 Q62 134 72 130 M58 146 Q63 150 69 147 M144 110 Q138 116 129 114 M146 128 Q138 134 128 130 M142 146 Q137 150 131 147", "none", "#f6c245", 3.4)
    face = "".join(e(x, 72, 25, fill="#f6c245") + e(x, 72, 17, fill="#fffaf0", w=2.4) + e(x, 72, 9, fill=INK, w=0) + spot(x + 3, 69, 3, "#ffffff") for x in (76, 124))
    face += p("M100 80 L91 92 L100 108 L109 92Z", "#d8322f") + p("M62 40 Q80 50 98 46 M138 40 Q120 50 102 46", "none", "#17606a", 4)
    b += face + p("M84 118 q8 9 16 0 q8 9 16 0 M80 134 q10 10 20 0 q10 10 20 0 M84 150 q8 9 16 0 q8 9 16 0", "none", "#17606a", 3.6)
    return b + p("M66 170 Q100 180 134 170", "none", "#d8322f", 6) + p("M80 178 v8 M90 180 v8 M110 180 v8 M120 178 v8", "none", "#f0a321", 5)

def horse():
    """The Bankura terracotta horse: upright neck, pointed ears."""
    c, light = "#c2562f", "#f0b487"
    b = "".join(p(f"M{x} 112 L{x - 3} 174 H{x + 17} L{x + 16} 112Z", c) + p(f"M{x} 160 H{x + 14}", "none", light, 3) for x in (54, 74, 112, 132))
    b += p("M50 98 Q36 92 32 116 Q38 122 48 114", c)
    b += p("M46 96 Q50 80 76 82 L112 82 Q112 52 118 34 L112 6 L126 20 L136 4 L140 26 Q162 34 172 58 Q172 68 160 68 L142 62 Q146 86 150 104 Q150 126 134 126 H60 Q44 122 46 96Z", c)
    b += e(134, 38, 5, fill="#fff6e0", w=2.4) + spot(135, 38, 2.2, INK) + p("M164 60 l5 -2", "none", INK, 2.4)
    b += p("M114 58 Q126 66 142 62 M112 72 Q128 82 145 76 M112 86 Q130 96 148 92", "none", light, 4.4) + "".join(spot(x, y, 2.8, light) for x, y in ((120, 66), (130, 69), (138, 69), (120, 81), (132, 85), (142, 84)))
    return b + p("M64 84 Q62 104 70 124 M94 83 Q92 104 100 125", "none", light, 4) + e(81, 104, 8, fill="none", stroke=light, w=3) + spot(81, 104, 2.6, light) + p("M120 24 L138 30", "none", light, 4)

def rosogolla():
    b = p("M46 92 Q32 170 100 174 Q168 170 154 92Z", "#b9552f") + p("M46 112 Q100 128 154 112", "none", "#f0b487", 4) + p("M44 130 Q100 148 156 130", "none", "#f0b487", 3).replace("/>", ' stroke-dasharray="1 9"/>')
    b += e(100, 90, 64, 20, fill="#d98b5c") + e(100, 90, 54, 14, fill="#f4e6bd", w=2)
    for x, y, size in ((72, 78, 21), (128, 78, 21), (100, 84, 22), (100, 56, 21)):
        b += e(x, y, size, fill="#fffdf6") + p(f"M{x - 11} {y - 4} Q{x - 7} {y - 13} {x + 1} {y - 13}", "none", "#e6dcc2", 3)
    return b


# --- Maharashtra ------------------------------------------------------------
def gateway():
    """The Gateway of India, in yellow basalt."""
    stone, light, dark = "#e0b056", "#f3cf83", "#6b4a1f"
    b = r(10, 166, 180, 14, light) + r(20, 74, 160, 92, stone) + r(58, 56, 84, 110, light)
    for x in (34, 166):
        b += p(f"M{x - 9} 166 V118 Q{x} 104 {x + 9} 118 V166Z", dark, w=2.6)
    b += p("M74 166 V106 Q76 80 100 76 Q124 80 126 106 V166Z", "#4a3216") + p("M82 166 V108 Q84 90 100 86 Q116 90 118 108 V166Z", "#bfe0e0", "none", 0)
    b += p("M20 84 H58 M142 84 H180 M20 96 H54 M146 96 H180 M58 67 H142", "none", "#b98630", 3.4) + "".join(p(f"M{x} 80 v-1", "none", dark, 4) for x in range(28, 58, 8)) + "".join(p(f"M{x} 80 v-1", "none", dark, 4) for x in range(148, 178, 8))
    for x, y in ((58, 56), (142, 56), (82, 56), (118, 56)):
        b += r(x - 8, y - 22, 16, 22, stone, sw=2.6) + p(f"M{x} {y - 14} v9", "none", dark, 4) + p(f"M{x - 10} {y - 22} Q{x - 8} {y - 37} {x} {y - 39} Q{x + 8} {y - 37} {x + 10} {y - 22}Z", light, w=2.6) + p(f"M{x} {y - 39} v-7", "none", INK, 2.6)
    return b

def tarpa_player():
    """The Warli tarpa player, white on a red-earth disc."""
    b = e(100, 100, 88, fill="#a5432a") + e(100, 100, 78, fill="none", stroke="#fff3e2", w=2.6).replace("/>", ' stroke-dasharray="1 9" stroke-linecap="round"/>')
    b += p("M34 142 Q100 156 166 142", "none", "#fff3e2", 3) + p("M46 142 v-16 M46 134 l-7 -6 M46 134 l7 -6 M160 141 v-14 M160 134 l-6 -6 M160 134 l6 -6", "none", "#fff3e2", 2.6)
    return b + g(at(dancer("#fff3e2", 4.6, True), 112, 108, 1.2), cls="sway") + spot(56, 62, 7, "#fff3e2") + p("M56 48 v-4 M42 62 h-4 M46 52 l-3 -3 M66 52 l3 -3 M70 62 h4", "none", "#fff3e2", 2.6)

def chappal():
    """Kolhapuri chappals."""
    def one():
        b = p("M-24 -66 Q0 -84 24 -66 Q34 -30 24 4 Q22 40 20 62 Q0 78 -20 62 Q-22 40 -26 4 Q-34 -30 -24 -66Z", "#8a4a22") + p("M-18 -61 Q0 -75 18 -61 Q27 -30 18 4 Q16 38 14 57 Q0 68 -14 57 Q-16 38 -20 4 Q-27 -30 -18 -61Z", "#d3904c", w=2)
        b += p("M-28 -34 Q0 -58 28 -34 L27 -10 Q0 -32 -28 -10Z", "#a65c2a") + p("M-20 -30 Q0 -46 20 -30", "none", "#f6d28a", 3).replace("/>", ' stroke-dasharray="4 4"/>')
        return b + p("M0 -40 V-62", "none", "#a65c2a", 6) + e(0, -34, 9, fill="#c42f4d", w=2.4) + spot(0, -34, 3.4, "#f6c245")
    return at(one(), 64, 104, 1.02, -9) + at(one(), 138, 104, 1.02, 9)

def vada_pav():
    b = e(100, 158, 80, 19, fill="#4f9a4a") + e(100, 153, 80, 18, fill="#fff6e0")
    b += p("M38 132 Q100 152 162 132 Q164 156 146 158 H54 Q36 156 38 132Z", "#d98f45") + e(100, 122, 60, 25, fill="#e8a92c") + p("M56 116 q6 -6 12 0 M80 130 q6 -5 12 0 M112 128 q7 -6 13 0 M132 116 q5 -5 10 0", "none", "#b9741a", 3)
    b += p("M44 112 Q70 126 100 116 Q130 128 156 112", "none", "#4f9a4a", 6) + p("M36 104 Q34 48 100 46 Q166 48 164 104 Q100 126 36 104Z", "#d98f45") + p("M58 78 Q70 60 96 59", "none", "#f6cf97", 6)
    return b + p("M152 100 Q176 96 184 78 Q186 100 160 114Z", "#4f9a4a") + p("M184 78 l4 -8", "none", LEAF_DEEP, 4)


# --- page scenes ------------------------------------------------------------
def birds(x, y, color):
    return at(p("M0 0 q8 -9 15 0 q8 -9 15 0 M38 -18 q6 -7 12 0 q6 -7 12 0", "none", color, 3.4), x, y)

def dunes(back, front):
    return flat("M-60 470 Q240 250 430 296 Q600 330 990 236 V600 H-60Z", back) + flat("M-20 480 Q300 306 520 342 Q700 366 990 296 V600 H-20Z", front) + p("M420 352 q60 22 130 14 M560 386 q60 12 120 -4 M330 392 q50 16 100 10", "none", "#ffffff", 2.6).replace("<path", '<path opacity=".3"')

def river(bank, water):
    return ground(bank, water, 304) + p("M430 372 q14 -8 28 0 t28 0 M560 396 q14 -8 28 0 t28 0 M650 366 q14 -8 28 0 t28 0", "none", "#d6efee", 3)

fields = lambda: ground("#e9bd3a", "#5b9247", 288) + "".join(at(mustard(56 + k % 3 * 9), 330 + k * 31 + (k % 2) * 6, 372 + k % 3 * 10, .8) for k in range(14))
s = lambda draw, x, y, size, angle=0: at(diecut(draw(), 9), x, y, size / 200, angle)
post = lambda: postbox()

R_LEDGER, P_LEDGER = (lambda: ledger("#c42f68", "#ffd884", bandhani)), (lambda: ledger("#2d6a45", "#ffd35e", phulkari))
B_LEDGER, M_LEDGER = (lambda: ledger("#c9282c", "#fff3e2", alpona)), (lambda: ledger("#6a2c7c", "#f6cf62", warli_mark))
R_POT, P_POT = (lambda: gullak("#2f66b4", "#ffffff")), (lambda: gullak("#d9692c", "#ffe08a"))
B_POT, M_POT = (lambda: gullak("#b9552f", "#fff6e0")), (lambda: gullak("#a5432a", "#fff3e2"))
yellow_taxi = lambda: taxi("#f5bf2a", "#f5bf2a", "#2b6f9e")
kaali_peeli = lambda: taxi("#2b2523", "#f2b824", "#f2b824")

REGIONS = {
    "rajasthan": dict(
        motif=bandhani, mark=bandhani, edge=edge_arches, hang=hang_bunting,
        side="#1c3873", ghost=("#33528f", "#3f60a0"), bright=("#f7b733", "#ffe9c4"), ink=("#b52a5e", "#e08a1e"),
        edges=(("#b52a5e", "#ffd98a", "#2f66b4"), ("#f2ac2c", "#1c3873", "#fff3d6")), sky="#fbdcae", doodle="#a5603a",
        hero=("#f6b23a", "#fbcd6b", "#c2487a", "#e58a4e"),
        cards=(("food", kachori, "#fdebc8", "#f7cf8a"), ("transport", auto, "#e4ecf6", "#b9cdea"), ("shopping", lambda: bag("#d8447c", "#ffe08a", bandhani), "#fbdfe5", "#f0afc3"), ("other", None, "#f8e4d2", "#ecc3a0")),
        stickers=dict(landmark=hawa_mahal, host=kathputli, camel=camel, food=kachori, pot=R_POT, ledger=R_LEDGER, postbox=postbox),
        scenes=dict(
            home=sun(520, 160, 92) + cloud(292, 104) + birds(640, 96, "#a5603a") + dunes("#eeb273", "#e0924f") + s(hawa_mahal, 386, 56, 272) + s(camel, 624, 212, 156),
            inbox=sun(350, 144, 58) + cloud(560, 84) + dunes("#eeb273", "#d97e4a") + s(postbox, 440, 82, 236) + s(camel, 246, 182, 190),
            coach=spot(510, 206, 150, "#f3a83a") + spot(510, 206, 124, "#fbcd6b") + ground("#c2487a", "#8f1f4b", 306) + s(kathputli, 396, 62, 262) + s(lotus, 640, 224, 124) + s(R_POT, 262, 196, 136),
            recap=sun(690, 76, 40) + ground("#3a62a6", "#1c3873", 128) + at(bandhani("#ffe9c4", "#f7b733", 5), 380, 134, 1.3) + s(kachori, 612, 184, 156),
            history=sun(640, 140, 60) + cloud(330, 88) + dunes("#eeb273", "#e0924f") + s(R_LEDGER, 386, 70, 256, -3) + s(R_POT, 256, 190, 144),
            settings=sun(500, 186, 100, "#f3a83a") + birds(300, 100, "#a5603a") + dunes("#eeb273", "#d97e4a") + s(camel, 380, 70, 268)),
        town=lambda: dunes_town("#f4c07e", "#e0924f") + at(diecut(hawa_mahal(), 7), 372, 226, 2.26) + s(camel, 726, 530, 236),
        front=(kathputli, R_POT), arch=("#f2ac2c", "#c42f68", "#ffe3a0")),
    "punjab": dict(
        motif=phulkari, mark=phulkari, edge=edge_stitches, hang=hang_tassels,
        side="#1d4a33", ghost=("#326448", "#3f7356"), bright=("#f5c02f", "#ffe9c4"), ink=("#c22a62", "#e07a1a"),
        edges=(("#c22a62", "#ffd35e", "#f08a1e"), ("#f5c02f", "#1d4a33", "#f08a1e")), sky="#fbe7a6", doodle="#8a6a2a",
        hero=("#f2b22c", "#f9d163", "#3b7f4d", "#e2b32e"),
        cards=(("food", lassi, "#fdf0c4", "#f8d876"), ("transport", tractor, "#e3efd6", "#b7d59c"), ("shopping", lambda: bag("#c22a62", "#ffd35e", phulkari), "#fbdfe2", "#f3b0bf"), ("other", None, "#fbe8d0", "#f3c793")),
        stickers=dict(landmark=tractor, host=dhol, kite=kite, food=lassi, pot=P_POT, ledger=P_LEDGER, postbox=postbox),
        scenes=dict(
            home=sun(540, 150, 74) + cloud(300, 100) + at(tree(170), 724, 306) + at(kite(), 288, 116, .46, 14) + fields() + s(tractor, 412, 96, 262),
            inbox=sun(350, 144, 58) + cloud(560, 84) + at(tree(150), 716, 312) + fields() + s(postbox, 440, 82, 236) + s(tractor, 246, 178, 196),
            coach=spot(510, 206, 150, "#f2b22c") + spot(510, 206, 124, "#f9d163") + ground("#3b7f4d", "#1d4a33", 306) + s(dhol, 390, 72, 256) + s(lassi, 262, 188, 146) + at(kite(), 660, 100, .5, 16),
            recap=sun(690, 76, 40) + ground("#d64a80", "#a81f52", 128) + at(phulkari("#ffe08a", "#ffb347", 5), 380, 134, 1.3) + s(lassi, 612, 176, 162),
            history=sun(640, 140, 60) + cloud(330, 88) + fields() + s(P_LEDGER, 386, 70, 256, -3) + s(P_POT, 256, 190, 144),
            settings=sun(660, 130, 50) + cloud(290, 110) + cloud(560, 220, .8) + fields() + s(kite, 392, 52, 270, 10) + at(kite(), 290, 150, .46, -14)),
        town=lambda: field_town() + s(tractor, 400, 300, 420),
        front=(dhol, P_POT), arch=("#f5c02f", "#c22a62", "#fff0b8")),
    "bengal": dict(
        motif=alpona, mark=alpona, edge=edge_saree, hang=hang_shola,
        side="#12464f", ghost=("#28616a", "#336f78"), bright=("#fff3e2", "#f3bf3f"), ink=("#c0272b", "#17606a"),
        edges=(("#c0272b", "#fff3e2", "#c0272b"), ("#fff3e2", "#c0272b", "#f3bf3f")), sky="#f9e2c8", doodle="#a0553f",
        hero=("#f3b23b", "#f9cf74", "#e8ddc8", "#c0272b"),
        cards=(("food", rosogolla, "#fdf0d6", "#f6d9a2"), ("transport", yellow_taxi, "#dfeeee", "#aed4d4"), ("shopping", lambda: bag("#fffaf0", "#c9282c", alpona), "#fbdcd6", "#f0aca3"), ("other", None, "#f8e8d8", "#e9c9aa")),
        stickers=dict(landmark=lambda: at(howrah(), 4, 50, .565), host=owl, horse=horse, taxi=yellow_taxi, food=rosogolla, pot=B_POT, ledger=B_LEDGER, postbox=postbox),
        scenes=dict(
            home=sun(530, 140, 84) + cloud(292, 92) + birds(660, 70, "#17606a") + river("#7fa36a", "#2d8390") + at(diecut(howrah(), 8), 326, 128, 1.24) + s(yellow_taxi, 566, 226, 180),
            inbox=sun(350, 144, 58) + cloud(560, 84) + ground("#d98a68", "#b8443a") + at(palmyra(160), 716, 320) + s(postbox, 440, 82, 236) + s(yellow_taxi, 240, 180, 196),
            coach=spot(510, 206, 150, "#f3b23b") + spot(510, 206, 124, "#f9cf74") + ground("#c9483f", "#94201f", 306) + s(owl, 394, 60, 262) + s(lotus, 640, 224, 124) + s(lotus, 270, 226, 118, -5),
            recap=sun(690, 76, 40) + ground("#c9483f", "#a32323", 128) + at(alpona("#fffaf0", "#ffe0a0", 5), 380, 134, 1.3) + s(rosogolla, 612, 184, 158),
            history=sun(640, 140, 60) + cloud(330, 88) + ground("#93ab55", LEAF_DEEP, 302) + at(palmyra(170), 716, 322) + s(B_LEDGER, 386, 70, 256, -3) + s(B_POT, 256, 190, 144),
            settings=sun(510, 180, 100, "#f3b23b") + cloud(290, 88) + ground("#d98a68", "#b8443a", 306) + s(horse, 392, 64, 262) + s(horse, 270, 180, 160)),
        town=lambda: river_town() + at(diecut(howrah(), 7), 262, 360, 1.98) + s(yellow_taxi, 640, 566, 220),
        front=(owl, B_POT), arch=("#fff3e2", "#c0272b", "#fffaf0")),
    "maharashtra": dict(
        motif=warli, mark=warli_mark, edge=edge_narali, hang=hang_marigold,
        side="#40204f", ghost=("#5a3a69", "#674776"), bright=("#f6c645", "#ffe9c4"), ink=("#7a2f8c", "#a5432a"),
        edges=(("#6a2c7c", "#f3bf3f", "#2f8a5c"), ("#f3bf3f", "#2f8a5c", "#fff3d6")), sky="#fadfb8", doodle="#8f4a2e",
        hero=("#f2ae35", "#f9cd69", "#8c4a9c", "#a5432a"),
        cards=(("food", vada_pav, "#fdefc8", "#f8d583"), ("transport", kaali_peeli, "#e2efdf", "#b4d8b9"), ("shopping", lambda: bag("#2f8a5c", "#f6cf62", warli_mark), "#efe0f1", "#d6b2dc"), ("other", None, "#f6ddcf", "#e3a98d")),
        stickers=dict(landmark=gateway, host=tarpa_player, chappal=chappal, taxi=kaali_peeli, food=vada_pav, pot=M_POT, ledger=M_LEDGER, postbox=postbox),
        scenes=dict(
            home=sun(520, 160, 86) + cloud(292, 96) + birds(650, 80, "#6a2c7c") + ground("#dda35c", "#2b7f94", 300) + s(gateway, 388, 56, 270) + s(kaali_peeli, 622, 222, 152),
            inbox=sun(350, 144, 58) + cloud(560, 84) + ground("#8dab5b", "#4b8a4c") + at(palmyra(160), 716, 320) + s(postbox, 440, 82, 236) + s(kaali_peeli, 240, 180, 196),
            coach=spot(510, 206, 150, "#f2ae35") + spot(510, 206, 124, "#f9cd69") + ground("#7f4590", "#4e2560", 306) + s(tarpa_player, 392, 72, 252) + s(vada_pav, 636, 214, 136) + s(M_POT, 262, 196, 136),
            recap=sun(690, 76, 40) + ground("#bb5736", "#8f3820", 128) + at(warli("#fff3e2", "#ffd98a", 5), 380, 134, 1.3) + s(vada_pav, 612, 184, 158),
            history=sun(640, 140, 60) + cloud(330, 88) + ground("#8dab5b", "#4b8a4c", 302) + at(palmyra(170), 716, 322) + s(M_LEDGER, 386, 70, 256, -3) + s(M_POT, 256, 190, 144),
            settings=sun(510, 180, 100, "#f2ae35") + cloud(290, 88) + ground("#dda35c", "#a5432a", 306) + s(chappal, 384, 66, 262)),
        town=lambda: river_town("#dda35c", "#2b7f94") + at(diecut(gateway(), 7), 384, 236, 2.16) + s(kaali_peeli, 700, 566, 200),
        front=(tarpa_player, M_POT), arch=("#f3bf3f", "#2f8a5c", "#ffe9a8")),
}

# Landscapes seen through the welcome arch, 1200 x 900.
def dunes_town(back, front):
    return flat("M200 650 Q440 540 640 610 T1000 570 V900 H200Z", back) + flat("M200 700 Q460 640 700 690 T1000 660 V900 H200Z", front)
def field_town():
    return at(tree(300), 330, 660) + at(tree(260), 884, 650) + dunes_town("#e9bd3a", "#5b9247") + "".join(at(mustard(70), x, 748 + x % 3 * 6) for x in range(270, 950, 44))
def river_town(bank="#7fa36a", water="#2d8390"):
    return at(palmyra(240), 312, 640) + at(palmyra(210), 890, 640) + dunes_town(bank, water) + p("M300 730 q18 -9 36 0 t36 0 M560 716 q18 -9 36 0 t36 0", "none", "#d6efee", 4)

ARCH = "M250 760 V372 Q250 318 296 300 Q290 236 356 214 Q370 150 446 138 Q486 80 600 66 Q714 80 754 138 Q830 150 844 214 Q910 236 904 300 Q950 318 950 372 V760Z"
def stamp(name, art, places):
    """Define a motif once and reuse it, which keeps the file small."""
    return f'<defs><g id="{name}">{art}</g></defs>' + "".join(at(f'<use href="#{name}"/>', *place) for place in places)

def doorway(region):
    """The welcome artwork: a cusped arch opening onto the region."""
    gold, trim, glint = region["arch"]
    side, (g1, _) = region["side"], region["ghost"]
    out = r(0, 0, 1200, 900, side, stroke="none", sw=0) + stamp("mark", region["mark"](g1, g1, 6), ((x, y, .5) for x in range(-20, 1200, 130) for y in range(-20, 900, 130)))
    out += p(ARCH, gold, INK, 60) + p(ARCH, gold, gold, 50) + p(ARCH, "none", trim, 26) + p(ARCH, "none", glint, 6)
    view = r(0, 0, 1200, 900, region["sky"], stroke="none", sw=0) + sun(600, 320, 138) + cloud(300, 356) + cloud(810, 300) + region["town"]()
    out += f'<defs><clipPath id="door"><path d="{ARCH}"/></clipPath></defs><g clip-path="url(#door)">{view}</g>' + p(ARCH, "none", INK, 5)
    out += stamp("hang", region["hang"](), ((x, 0, 1.5) for x in range(0, 1200, 120))) + r(150, 760, 900, 30, gold, 4) + r(110, 790, 980, 44, trim, 4) + r(-10, 834, 1220, 80, side)
    out += stamp("edge", region["edge"](*region["edges"][0]), ((152 + 33.6 * k, 762, 1.4) for k in range(27))) if region["edge"] is not edge_saree else p("M160 775 H1040", "none", trim, 5)
    left, right = region["front"]
    return out + s(left, 30, 520, 320, -3) + s(right, 890, 566, 270, 4)


for name, region in REGIONS.items():
    style = lambda body: MOTION if 'class="' in body else ""
    for sticker, draw in region["stickers"].items():
        art = draw()
        write(name, "stickers", sticker, svg(diecut(art), 200, 200, style(art)))
    motif, mark, sky = region["motif"], region["mark"], region["sky"]
    write(name, "stickers", "motif", svg(motif(*region["ink"], 4.5), 200, 200))
    write(name, "stickers", "motif-ghost", svg(motif(*region["ghost"], 3.4), 200, 200))
    write(name, "stickers", "motif-mark", svg(mark(*region["bright"], 7), 200, 200))
    plain, light = (region["edge"](*tones) for tones in region["edges"])
    write(name, "ui", "border", svg(plain, 24, 19))
    write(name, "ui", "border-light", svg(light, 24, 19))
    write(name, "ui", "hanging", svg(region["hang"](), 80, 44))
    for card, draw, paper, wash in region["cards"]:
        art = r(0, 0, 600, 400, paper, stroke="none", sw=0) + spot(520, 330, 170, wash)
        art += at(diecut(draw(), 9), 392, 186, .98, -5) if draw else at(motif(*region["ink"], 5), 398, 190, .92)
        write(name, "ui", f"pay-{card}", svg(art + "".join(at(plain, x, 0, 1.25) for x in range(0, 600, 30)), 600, 400))
    tone = region["doodle"]
    doodle = at(mark(tone, tone, 7), 12, 10, .28) + at(mark(tone, tone, 7), 160, 162, .24)
    doodle += at(p("M0 0 Q20 -26 52 -28 Q42 2 0 0 M4 -2 L46 -25", "none", tone, 1.6), 30, 176) + at(p("M0 0 Q-9 -18 0 -36 Q9 -18 0 0 M0 0 Q-20 -8 -26 -24 Q-8 -20 0 0 M0 0 Q20 -8 26 -24 Q8 -20 0 0", "none", tone, 1.6), 190, 62)
    doodle += "".join(spot(x, y, 1.7, tone) for x, y in ((112, 34), (122, 34), (117, 26), (117, 42), (96, 132), (106, 132), (101, 124), (101, 140)))
    write(name, "ui", "doodles", svg(g(doodle).replace("<g>", '<g opacity=".11">', 1), 240, 220))
    for page, art in region["scenes"].items():
        write(name, "town", f"scene-{page}", scene(art, sky))
    disc, inner, hill, front = region["hero"]
    first, second = (draw for card, draw, *_ in region["cards"] if card in ("food", "shopping"))
    hero = spot(500, 214, 158, disc) + spot(500, 214, 128, inner) + flat("M225 420 Q330 322 500 338 T800 322 V420Z", hill) + flat("M320 420 Q440 360 600 374 T800 364 V420Z", front)
    write(name, "town", "balance", svg(hero + s(second, 360, 104, 264, -4) + s(first, 566, 200, 178), 800, 420))
    welcome = doorway(region)
    write(name, "town", "welcome", svg(welcome, 1200, 900, style(welcome)))
print(f"Drew {len(REGIONS)} regional themes")
