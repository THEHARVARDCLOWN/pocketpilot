"""Draw the Tamil Nadu sticker set, borders and page scenes as original SVG.

Run from the handoff root. Everything here is drawn from code, with no traced or embedded images.
"""
import math

from art_kit import *


# --- motifs, each drawn in a 200 x 200 box ---------------------------------
def kolam(size=2, color=CREAM, dot=TURMERIC, w=4):
    """Sikku kolam: one looping line woven around a diamond grid of dots (pulli)."""
    step = 176 / (2 * size + 1.3)
    h, loop = step / 2, step * .34
    dots = {(x, y) for x in range(-size, size + 1) for y in range(-size, size + 1) if abs(x) + abs(y) <= size}
    turns = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    lines = marks = ""
    for x, y in sorted(dots):
        cx, cy = 100 + x * step, 100 + y * step
        marks += e(cx, cy, w * .85, fill=dot, stroke="none", w=0)
        for i, a in enumerate(turns):
            b = turns[(i + 1) % 4]
            ja, jb = ((x + a[0], y + a[1]) in dots), ((x + b[0], y + b[1]) in dots)
            la, lb = (h if ja else loop), (h if jb else loop)
            if ja and jb:
                ca, cb = h / 2, h / 2
            elif ja:
                ca, cb = h - loop, loop
            elif jb:
                ca, cb = loop, h - loop
            else:
                ca = cb = loop
            pt = lambda m, n: f"{cx + a[0] * m + b[0] * n:.1f} {cy + a[1] * m + b[1] * n:.1f}"
            lines += f"M{pt(la, 0)} Q{pt(ca, cb)} {pt(0, lb)} "
    return p(lines, "none", color, w) + marks

def gopuram(tones=(TERRA, TURMERIC, BLUE, PINK, LEAF, TURMERIC)):
    half = lambda t: 24 + 38 * (1 - t) ** 1.35
    b = r(28, 176, 144, 13, STONE, 2) + r(36, 142, 128, 35, CREAM)
    for x in list(range(40, 80, 10)) + list(range(124, 164, 10)):
        b += r(x, 143, 5, 33, TERRA, stroke="none", sw=0)
    b += r(36, 142, 128, 35, "none") + r(80, 138, 40, 39, STONE)
    b += p("M88 177 V157 Q88 146 100 146 Q112 146 112 157 V177Z", DEEP)
    b += r(32, 134, 136, 9, STONE, 3)
    n, low, high = len(tones), 134, 52
    for i, tone in enumerate(tones):
        y0, y1 = low - (low - high) * i / n, low - (low - high) * (i + 1) / n
        w0, w1 = half(i / n), half((i + 1) / n)
        b += p(f"M{100 - w0:.1f} {y0:.1f} L{100 - w1:.1f} {y1:.1f} H{100 + w1:.1f} L{100 + w0:.1f} {y0:.1f}Z", tone, w=2.4)
        count = 5 if i < 3 else 3
        for k in range(count):
            x = 100 + (k - (count - 1) / 2) * (2 * w1 / count)
            s = 4.4 if k == count // 2 else 3
            b += p(f"M{x - s:.1f} {y0 - 1:.1f} v-4 q{s:.1f} -6 {2 * s:.1f} 0 v4Z", CREAM if k != count // 2 else DEEP, w=1.3)
        b += r(100 - w1 - 4, y1 - 1.5, 2 * w1 + 8, 4, SAND, 2, sw=1.8)
    b += p("M70 50 Q64 44 68 34 Q76 27 100 27 Q124 27 132 34 Q136 44 130 50Z", TERRA)
    b += p("M80 49 V32 M90 49 V29 M100 49 V28 M110 49 V29 M120 49 V32", "none", TURMERIC, 2.2)
    b += p("M70 50 Q60 46 61 35 Q67 39 70 34 M130 50 Q140 46 139 35 Q133 39 130 34", TURMERIC, w=2.4)
    for x in (78, 89, 100, 111, 122):
        b += p(f"M{x - 3} 27 Q{x - 5} 21 {x} 19 V13 V19 Q{x + 5} 21 {x + 3} 27Z", BRASS, w=1.8)
    return b

def peacock():
    b = ""
    for i, angle in enumerate(range(-84, 85, 14)):
        n = 84 if i % 2 == 0 else 74
        eye = p(f"M0 0 L0 {-n + 18}", "none", LEAF_DEEP, 3)
        eye += p(f"M0 {-n + 26} Q-17 {-n + 8} 0 {-n - 10} Q17 {-n + 8} 0 {-n + 26}Z", LEAF, w=2.2)
        eye += e(0, -n + 5, 6.5, 8, TURMERIC, w=1.6) + e(0, -n + 7, 3.4, 4.2, BLUE, "none", 0)
        b += at(eye, 100, 134, 1, angle)
    b += p("M94 172 V186 M106 172 V186 M88 187 H98 M102 187 H112", "none", BRASS, 3.4)
    b += p("M100 72 Q113 74 112 92 Q110 108 120 124 Q134 150 118 168 Q100 182 82 168 Q66 150 80 124 Q90 108 88 92 Q87 74 100 72Z", BLUE)
    b += p("M88 140 q6 6 12 0 q6 6 12 0 M92 153 q4 5 8 0 q4 5 8 0", "none", "#9fd6cf", 2.4)
    b += p("M92 70 L88 58 M100 69 V54 M108 70 L112 58", "none", INK, 2.2)
    b += e(88, 57, 3, fill=TURMERIC, w=1.6) + e(100, 53, 3, fill=TURMERIC, w=1.6) + e(112, 57, 3, fill=TURMERIC, w=1.6)
    b += e(94, 86, 4.6, fill=CREAM, stroke="none", w=0) + e(106, 86, 4.6, fill=CREAM, stroke="none", w=0)
    b += e(94.6, 87, 2.4, fill=INK, stroke="none", w=0) + e(105.4, 87, 2.4, fill=INK, stroke="none", w=0)
    return b + p("M96 93 H104 L100 101Z", TURMERIC, w=2)

def bommai():
    """Thalaiyatti bommai, the Thanjavur doll whose head and body rock separately."""
    skin = "#b9703f"
    b = e(100, 184, 50, 7, BROWN)
    b += p("M80 118 Q66 146 46 178 Q100 194 154 178 Q134 146 120 118Z", MAROON)
    b += p("M58 158 Q100 172 142 158 M50 171 Q100 186 150 171", "none", TURMERIC, 5)
    b += p("M91 120 Q86 148 84 183 Q100 186 116 183 Q114 148 109 120Z", LEAF)
    b += p("M92 134 h16 M90 148 h20 M88 162 h24", "none", TURMERIC, 2.6)
    arms = p("M83 98 Q58 104 55 78 M117 98 Q142 104 145 78", "none", INK, 13)
    arms += p("M83 98 Q58 104 55 78 M117 98 Q142 104 145 78", "none", skin, 8)
    arms += p("M55 78 L48 66 M55 78 L57 64 M145 78 L152 66 M145 78 L143 64", "none", INK, 7)
    arms += p("M55 78 L48 66 M55 78 L57 64 M145 78 L152 66 M145 78 L143 64", "none", skin, 3.6)
    arms += p("M51 84 l9 -2 M149 84 l-9 -2", "none", TURMERIC, 4)
    b += g(arms + p("M80 92 Q100 82 120 92 L118 120 Q100 127 82 120Z", TERRA)
           + p("M86 92 Q100 108 114 92 M88 101 Q100 116 112 101", "none", TURMERIC, 2.6), cls="sway")
    head = e(100, 42, 31, 29, INK) + e(100, 17, 12, 10, INK)
    head += "".join(e(100 + 15 * math.cos(a), 21 + 7 * math.sin(a), 4, fill=CREAM, w=1.4)
                    for a in (math.pi * k / 6 for k in range(7)))
    head += p("M94 72 h12 v14 h-12Z", skin) + e(100, 52, 26, 25, skin)
    head += p("M75 46 Q80 27 100 27 Q120 27 125 46 Q112 34 100 33 Q88 34 75 46Z", INK, w=1)
    head += p("M100 28 V37", "none", TURMERIC, 3) + e(100, 41, 3, fill="#c4202f", stroke="none", w=0)
    head += p("M84 52 Q90 46 96 52 M104 52 Q110 46 116 52 M92 63 Q100 71 108 63", "none", INK, 2.8)
    head += e(83, 60, 4, 3, PINK, "none", 0) + e(117, 60, 4, 3, PINK, "none", 0)
    head += p("M73 56 v5 M127 56 v5", "none", TURMERIC, 5)
    return b + g(head, cls="nod")

def olai():
    """Olai chuvadi, palm-leaf manuscripts tied with cord."""
    b = ""
    for i, (angle, y) in enumerate(((-15, 134), (-8, 120), (-1, 106), (6, 92))):
        leaf = p("M-78 -11 Q0 -16 78 -11 L82 0 78 11 Q0 6 -78 11 L-82 0Z", (STONE, "#dfbd7c")[i % 2])
        leaf += p("M-66 -4 h38 M-18 -5 h34 M28 -5 h36 M-66 3 h30 M-26 2 h46 M30 2 h30", "none", BROWN, 1.8)
        b += at(leaf + e(-52, 0, 2.6, fill=DEEP, stroke="none", w=0) + e(52, 0, 2.6, fill=DEEP, stroke="none", w=0), 100, y, 1, angle)
    b += p("M48 80 Q40 112 52 152 M152 92 Q160 112 148 128", "none", MAROON, 4.5)
    b += p("M52 152 q-14 10 -8 24 M52 152 q8 12 2 26", "none", MAROON, 3.6)
    b += e(43, 178, 4.5, fill=TURMERIC, w=2) + e(55, 180, 4.5, fill=TURMERIC, w=2)
    return b + at(p("M0 0 L58 -46 66 -40 8 8 -6 11Z", BRASS), 118, 72, .9, 0)

def vilakku():
    b = p("M64 186 Q66 170 90 166 H110 Q134 170 136 186Z", BRASS)
    b += p("M92 168 Q97 152 93 142 Q86 134 94 128 V96 H106 V128 Q114 134 107 142 Q103 152 108 168Z", BRASS)
    b += p("M58 84 Q62 104 100 106 Q138 104 142 84 Q100 95 58 84Z", BRASS)
    b += p("M94 86 Q92 66 100 48 Q108 66 106 86", BRASS) + e(100, 44, 6, fill=TURMERIC)
    b += p("M93 116 H107 M89 138 H111 M72 178 H128", "none", MAROON, 3)
    flames = "".join(p(f"M{x} {y} q-9 -9 0 -25 q9 16 0 25Z", "#f07a2b", w=2) + p(f"M{x} {y - 2} q-4 -5 0 -12 q4 7 0 12Z", "#ffe27a", "none", 0)
                     for x, y in ((62, 82), (81, 87), (119, 87), (138, 82)))
    return b + g(flames, cls="flicker")

def coffee():
    steam = p("M88 42 Q80 32 89 22 M103 40 Q95 28 105 16 M118 42 Q111 32 120 22", "none", BROWN, 3.4)
    b = e(100, 166, 66, 17, BRASS) + p("M40 144 Q42 170 100 172 Q158 170 160 144Z", TURMERIC)
    b += e(100, 144, 60, 15, "#f4cd66") + e(100, 145, 44, 9, "#7b4527", w=2)
    b += p("M70 56 L78 142 Q100 151 122 142 L130 56Z", BRASS) + p("M80 72 L86 134", "none", "#f7dc8d", 5)
    b += p("M71 68 Q100 78 129 68", "none", BROWN, 2.4) + e(100, 56, 32, 9, "#f4cd66")
    b += e(100, 57, 25, 6, "#8a4d2a", w=2) + e(94, 56, 8, 2.4, "#e7bd8b", "none", 0)
    return g(steam, cls="steam") + b

def manjappai():
    """The yellow cloth bag carried to every market in Tamil Nadu."""
    b = p("M74 74 Q74 22 100 22 Q126 22 126 74", "none", INK, 13) + p("M74 74 Q74 22 100 22 Q126 22 126 74", "none", "#d9931a", 7)
    b += p("M44 66 Q100 76 156 66 L164 172 Q100 188 36 172Z", "#f3b92c") + p("M44 80 Q100 90 157 80", "none", MAROON, 4)
    b += p("M40 158 Q100 173 162 158", "none", MAROON, 4) + p("M60 92 L56 146 M144 92 L148 146", "none", "#d9931a", 3)
    return b + at(kolam(1, MAROON, TERRA, 9), 50, 78, .5)

def leaf():
    b = p("M30 168 Q18 96 78 48 Q124 14 176 26 Q184 82 146 126 Q100 176 30 168Z", LEAF)
    b += p("M22 180 Q86 108 174 28", "none", "#bcd68a", 5)
    for i in range(1, 8):
        x, y = 34 + i * 17, 166 - i * 17
        b += p(f"M{x} {y} q-4 -20 2 -32 M{x} {y} q20 4 32 -2", "none", LEAF_DEEP, 2)
    return b

def jasmine_flower(x, y, s=1.0):
    petals = "".join(at(e(0, -6, 3.4, 6, "#fffdf5", BROWN, 1.2), 0, 0, 1, a) for a in range(0, 360, 60))
    return at(petals + e(0, 0, 2.4, fill=TURMERIC, stroke="none", w=0), x, y, s)

def garland(width, drop, count=12):
    """Malli saram: a hanging string of jasmine."""
    points = [(width * i / count, 4 * drop * (i / count) * (1 - i / count)) for i in range(count + 1)]
    b = p(f"M0 0 Q{width / 2:g} {2 * drop:g} {width:g} 0", "none", LEAF_DEEP, 4)
    return b + "".join(jasmine_flower(x, y, 1.05) for x, y in points)


# --- stickers --------------------------------------------------------------
STICKERS = {"gopuram": gopuram, "peacock": peacock, "bommai": bommai, "undiyal": undiyal, "postbox": postbox,
            "olai": olai, "vilakku": vilakku, "auto": auto, "coffee": coffee, "lotus": lotus, "leaf": leaf, "manjappai": manjappai}
for name, draw in STICKERS.items():
    art = draw()
    write("tamil", "stickers", name, svg(diecut(art), 200, 200, MOTION if 'class="' in art else ""))
write("tamil", "stickers", "kolam", svg(kolam(2, MAROON, TERRA, 4.5), 200, 200))
write("tamil", "stickers", "kolam-light", svg(kolam(2, "#f4c451", CREAM, 4.5), 200, 200))
write("tamil", "stickers", "kolam-ghost", svg(kolam(3, "#7a3040", "#8f3f4c", 3), 200, 200))
write("tamil", "stickers", "kolam-mark", svg(kolam(1, "#f4c451", CREAM, 9), 200, 200))


# --- borders and page texture ----------------------------------------------
def moggu(base, tip, dot):
    """Pillaiyar moggu: the temple-spire edge woven into Kanchipuram silk."""
    return (r(0, 0, 24, 4, base, stroke="none", sw=0) + p("M0 4 H24 L22 7 H20 V10 H17 V13 H14.5 L12 18 9.5 13 H7 V10 H4 V7 H2Z", base, "none", 0)
            + p("M7 6 H17 L12 12Z", tip, "none", 0) + e(0, 13, 1.5, fill=dot, stroke="none", w=0) + e(24, 13, 1.5, fill=dot, stroke="none", w=0))
write("tamil", "ui", "border-temple", svg(moggu(MAROON, TURMERIC, TERRA), 24, 19))
write("tamil", "ui", "border-temple-gold", svg(moggu("#e9ae35", MAROON, "#f4c451"), 24, 19))
# Kaasu malai: a chain of gold coins.
write("tamil", "ui", "border-coins", svg(p("M0 5 H20", "none", BROWN, 1) + e(10, 9, 6, fill=TURMERIC, stroke=BROWN, w=1)
                               + e(10, 9, 3.4, fill="none", stroke=BROWN, w=.8) + e(0, 5, 1.8, fill=TERRA, stroke="none", w=0)
                               + e(20, 5, 1.8, fill=TERRA, stroke="none", w=0), 20, 16))
# Maavilai thoranam: mango leaves and marigolds hung over a doorway.
mango = lambda x, c, n: p(f"M{x} 5 Q{x - 9} {n * .5:g} {x} {n} Q{x + 9} {n * .5:g} {x} 5Z", c, LEAF_DEEP, 1.4) + p(f"M{x} 8 V{n - 6}", "none", "#bcd68a", 1.2)
bloom = "".join(e(40 + 5 * math.cos(a), 12 + 5 * math.sin(a), 4, fill="#f0941f", stroke=TERRA, w=1) for a in (k * math.pi / 3 for k in range(6)))
write("tamil", "ui", "thoranam", svg(p("M0 5 H80", "none", BROWN, 3) + mango(8, LEAF, 34) + mango(24, "#6ba04a", 40) + mango(56, "#6ba04a", 40)
                           + mango(72, LEAF, 34) + bloom + e(40, 12, 4, fill=TURMERIC, stroke=TERRA, w=1), 80, 44))
# Payment cards, 600 x 400, with details overlaid in HTML.
for name, draw, paper, wash in (("food", coffee, "#fdeec6", "#f6d488"), ("transport", auto, "#eef0cf", "#c9d79a"),
                                ("shopping", manjappai, "#fbe3d0", "#efb893"), ("other", None, "#f7e6cf", "#e6c39a")):
    card = r(0, 0, 600, 400, paper, stroke="none", sw=0) + e(520, 330, 170, fill=wash, stroke="none", w=0)
    card += at(diecut(draw(), 9), 392, 186, .98, -5) if draw else at(kolam(2, MAROON, TERRA, 5), 398, 190, .92)
    card += "".join(at(moggu(MAROON, TURMERIC, TERRA), x, 0, 1.25) for x in range(0, 600, 30))
    write("tamil", "ui", f"pay-{name}", svg(card, 600, 400))
# Page doodles: sparse line art, kept faint.
doodle = (at(kolam(1, BROWN, BROWN, 5), 14, 12, .24) + at(kolam(1, BROWN, BROWN, 5), 164, 176, .2)
          + at(p("M0 0 Q-9 -18 0 -36 Q9 -18 0 0 M0 -4 V-28 M0 0 Q-20 -8 -26 -24 Q-8 -20 0 0 M0 0 Q20 -8 26 -24 Q8 -20 0 0", "none", BROWN, 1.6), 190, 62)
          + at(p("M0 0 Q20 -26 52 -28 Q42 2 0 0 M4 -2 L46 -25", "none", BROWN, 1.6), 30, 176)
          + "".join(e(x, y, 1.7, fill=BROWN, stroke="none", w=0) for x, y in ((112, 34), (122, 34), (117, 26), (117, 42), (96, 132), (106, 132), (101, 124), (101, 140))))
write("tamil", "ui", "doodles", svg(g(doodle).replace("<g>", '<g opacity=".1">'), 240, 220))


# --- page scenes, 780 x 420, cropped from the centre by the header ----------
s = lambda draw, x, y, size, angle=0: at(diecut(draw(), 9), x, y, size / 200, angle)
scenes = {
    "home": sun(520, 170, 84) + cloud(300, 96) + cloud(640, 80, .8) + ground("#7fa650", LEAF)
            + at(palmyra(170), 300, 318) + at(palmyra(128), 344, 326) + at(palmyra(150), 716, 316)
            + s(gopuram, 392, 56, 270) + s(auto, 612, 232, 130),
    "inbox": sun(350, 150, 58) + cloud(560, 84) + ground("#d98b4e", TERRA) + at(palmyra(160), 706, 320)
             + s(postbox, 420, 82, 236) + s(auto, 244, 196, 176) ,
    "coach": e(510, 210, 150, fill="#efb544", stroke="none", w=0) + e(510, 210, 124, fill="#f7cf72", stroke="none", w=0)
             + ground("#a83e3a", MAROON, 306) + s(bommai, 398, 66, 256) + s(vilakku, 262, 172, 160) + s(lotus, 640, 224, 124),
    "recap": sun(700, 76, 40) + ground("#c56a3b", "#a5452a", 128)
             + at(kolam(3, CREAM, "#f4c451", 4.4), 372, 122, 1.4) + s(coffee, 600, 176, 160),
    "history": sun(630, 140, 60) + cloud(330, 88) + ground("#93ab55", LEAF_DEEP, 302) + at(palmyra(170), 700, 322)
               + s(olai, 376, 76, 256, -3) + s(vilakku, 262, 186, 146),
    "settings": sun(500, 190, 100, "#f0b03a") + cloud(290, 88) + ground("#7fa650", BLUE, 306)
                + s(peacock, 392, 70, 256) + s(lotus, 278, 232, 126, -5) + s(lotus, 640, 236, 112, 6),
}
for name, art in scenes.items():
    write("tamil", "town", f"scene-{name}", scene(art))

# Balance card: transparent so the maroon panel shows through.
hero = (e(500, 214, 158, fill="#e9a32c", stroke="none", w=0) + e(500, 214, 128, fill="#f2bd4b", stroke="none", w=0)
        + p("M225 420 Q330 322 500 338 T800 322 V420Z", "#8f2f36", "none", 0) + p("M320 420 Q440 360 600 374 T800 364 V420Z", TERRA, "none", 0)
        + at(palmyra(170), 330, 366) + at(palmyra(210), 736, 352) + s(manjappai, 372, 104, 270, -4) + s(coffee, 566, 206, 172))
write("tamil", "town", "balance", svg(hero, 800, 420))

# Welcome artwork: a Thanjavur-style cusped arch opening onto the temple town.
arch = "M250 760 V372 Q250 318 296 300 Q290 236 356 214 Q370 150 446 138 Q486 80 600 66 Q714 80 754 138 Q830 150 844 214 Q910 236 904 300 Q950 318 950 372 V760Z"
beads = "".join(e(x, y, 7, fill=c, stroke=DEEP, w=2) for x, y, c in
                [(222, yy, "#f4c451" if k % 2 else "#d6463a") for k, yy in enumerate(range(372, 760, 27))]
                + [(978, yy, "#f4c451" if k % 2 else "#d6463a") for k, yy in enumerate(range(372, 760, 27))])
town = r(0, 0, 1200, 900, "#f8dd9d", stroke="none", sw=0) + sun(600, 330, 138) + cloud(300, 356) + cloud(800, 300)
town += p("M200 640 Q420 570 640 610 T1000 590 V900 H200Z", "#7fa650", "none", 0) + p("M200 700 Q460 640 700 680 T1000 660 V900 H200Z", LEAF, "none", 0)
town += at(palmyra(250), 332, 676, 1.1) + at(palmyra(190), 392, 690, 1.05) + at(palmyra(240), 868, 672, 1.1)
town += at(diecut(gopuram(), 7), 382, 222, 2.2) + s(auto, 716, 566, 190)
welcome = r(0, 0, 1200, 900, MAROON, stroke="none", sw=0)
welcome += "".join(at(kolam(1, "#93394a", "#93394a", 7), x, y, .5) for x in range(-20, 1200, 120) for y in range(-20, 900, 120))
welcome += p(arch, "#e9ae35", DEEP, 60) + p(arch, "#e9ae35", "#e9ae35", 50) + p(arch, "none", TERRA, 26) + p(arch, "none", "#f8d777", 6)
welcome += f'<defs><clipPath id="door"><path d="{arch}"/></clipPath></defs><g clip-path="url(#door)">{town}</g>' + p(arch, "none", DEEP, 5) + beads
welcome += r(150, 760, 900, 34, "#e9ae35", 4) + r(110, 794, 980, 40, TERRA, 4) + r(-10, 834, 1220, 80, DEEP)
welcome += "".join(p(f"M{x} 777 l12 -10 12 10 -12 10Z", MAROON, "none", 0) for x in range(164, 1036, 34))
welcome += "".join(p(f"M{x} 830 v-14 q14 -20 28 0 v14Z", "#e08a5c", DEEP, 2) for x in range(126, 1070, 47))
welcome += at(garland(230, 92, 13), 120, 60) + at(garland(230, 92, 13), 850, 60)
welcome += s(peacock, 40, 540, 300, -3) + s(undiyal, 890, 566, 270, 4) + e(600, 100, 13, fill="#d6463a", stroke=DEEP, w=3)
write("tamil", "town", "welcome", svg(welcome, 1200, 900, MOTION))

(ASSETS / "tamil" / "stickers" / "README.txt").write_text("""PocketPilot Tamil Nadu sticker set
Original artwork drawn by work/create_tamil_stickers.py. No traced or embedded images.
Stickers use a 200 x 200 viewBox with a die-cut edge. Some move gently and stop for reduced motion.
gopuram: temple gateway tower          bommai: Thanjavur rocking doll, used for the coach
undiyal: clay savings pot              postbox: red letter box, used for the inbox
olai: palm-leaf manuscript, history    vilakku: brass lamp
manjappai: yellow cloth bag, shopping  peacock, auto, coffee, lotus, leaf
kolam: sikku kolam woven around a dot grid
""", encoding="utf-8")
print(f"Drew {len(STICKERS) + 4} stickers, 9 patterns and cards and {len(scenes) + 2} scenes")
