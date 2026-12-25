"""Shared pieces for the regional art generators: palette, SVG helpers and common scenery."""
import math
import re
from pathlib import Path

ASSETS = Path("outputs/pocketpilot-web/assets")
INK, CREAM, SAND = "#3a1c15", "#fff6e0", "#f6e2b4"
MAROON, DEEP, TERRA, TURMERIC = "#7a2231", "#4a141d", "#c2562f", "#eaa91f"
LEAF, LEAF_DEEP, BROWN = "#4f8a3c", "#2f5d2e", "#8a5230"
PINK, BLUE, BRASS, STONE = "#e27d92", "#1f7f8c", "#d99a2b", "#e9cd94"


# --- drawing helpers -------------------------------------------------------
def p(d, fill="none", stroke=INK, w=3):
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')

def e(x, y, rx, ry=None, fill=CREAM, stroke=INK, w=3):
    ry = rx if ry is None else ry
    return f'<ellipse cx="{x:g}" cy="{y:g}" rx="{rx:g}" ry="{ry:g}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>'

def r(x, y, w, h, fill, rx=0, stroke=INK, sw=3):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>')

def g(body, transform="", cls=""):
    return f'<g{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}{f" transform={chr(34)}{transform}{chr(34)}" if transform else ""}>{body}</g>'

def at(body, x, y, scale=1.0, angle=0):
    return g(body, f"translate({x:g} {y:g}) rotate({angle:g}) scale({scale:g})")

def svg(body, w, h, style=""):
    css = f"<style>{style}</style>" if style else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{css}{body}</svg>'

def diecut(body, edge=11, color="#fffaf0"):
    """A sticker edge: the same artwork, recoloured and thickened, behind itself."""
    back = re.sub(r'fill="(?!none)[^"]*"', f'fill="{color}"', body)
    back = re.sub(r'stroke="[^"]*"', f'stroke="{color}"', back)
    back = re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{float(m[1]) + edge:g}"', back)
    return back + body

def write(theme, folder, name, data):
    target = ASSETS / theme / folder / f"{name}.svg"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(data, encoding="utf-8")


# --- common motifs and scenery ---
def auto():
    b = p("M34 146 L40 92 Q46 60 82 56 H140 Q160 58 164 84 L170 146Z", "#f0b323")
    b += p("M34 96 Q42 54 84 50 H142 Q162 54 166 88 L40 92Z", INK)
    b += p("M50 98 Q54 74 78 74 L76 118 H46Z", "#cfe6df", w=2.6) + p("M90 74 H136 Q142 76 144 118 H90Z", DEEP, w=2.6)
    b += p("M96 118 V102 Q98 96 112 96 H134 Q140 98 140 118Z", MAROON, w=2.4)
    b += p("M34 122 H168", "none", LEAF_DEEP, 6) + e(42, 132, 6, fill=CREAM)
    b += r(98, 128, 40, 10, CREAM, 2, sw=1.8) + p("M103 133 H133", "none", MAROON, 2.4)
    for x in (62, 142):
        b += e(x, 152, 17, fill=INK) + e(x, 152, 7, fill=STONE, w=2)
    return b

def lotus():
    b = p("M40 150 Q100 186 160 150 Q132 136 100 150 Q68 136 40 150Z", LEAF)
    for angle, tone in ((-68, PINK), (68, PINK), (-44, "#eb9aaa"), (44, "#eb9aaa"), (-22, PINK), (22, PINK), (0, "#f6b9c3")):
        b += at(p("M0 0 Q-24 -40 0 -86 Q24 -40 0 0Z", tone) + p("M0 -16 V-58", "none", "#b54c65", 1.8), 100, 152, 1, angle)
    return b

def ground(back, front, y=292):
    """Hills that rise from nothing on the left, where the page title sits."""
    b = p(f"M-60 {max(y + 190, 470)} Q150 {y - 30} 360 {y - 10} T660 {y - 14} T990 {y - 20} V600 H-60Z", back, "none", 0)
    b += p(f"M-20 {max(y + 190, 470)} Q220 {y + 30} 430 {y + 38} T860 {y + 26} H990 V600 H-20Z", front, "none", 0)
    return b + p("".join(f"M{x} {y + 66 + (x // 60) % 2 * 16} q9 -12 18 0 " for x in range(320, 940, 60)), "none", "#ffffff", 2.4).replace("<path", '<path opacity=".28"')

def sun(x, y, radius, color="#f3b83c"):
    rays = p("".join(f"M{x + (radius + 12) * math.cos(a):.1f} {y + (radius + 12) * math.sin(a):.1f} L{x + (radius + 24) * math.cos(a):.1f} {y + (radius + 24) * math.sin(a):.1f} "
                     for a in (k * math.pi / 14 for k in range(28))), "none", color, 4)
    return e(x, y, radius, fill=color, stroke="none", w=0) + rays

def cloud(x, y, s=1.0):
    return at(p("M0 0 H92 M14 -11 H70 M34 11 H112", "none", "#fffaf0", 7), x, y, s)

def scene(art, sky="#f6dfa8"):
    return svg(r(0, 0, 780, 420, sky, stroke="none", sw=0) + at(art, 100, 66, .82), 780, 420)

def undiyal(coin=True):
    """Clay savings pot sold at village fairs."""
    b = ""
    if coin:
        b += g(e(100, 26, 17, fill=TURMERIC) + e(100, 26, 11.5, fill="none", stroke=BROWN, w=1.6)
               + p("M95 20 H106 M95 25 H106 M96 20 Q105 20 104 25 Q103 29 96 29 L103 35", "none", BROWN, 2.2), cls="drop")
    b += p("M100 54 Q170 56 170 120 Q168 172 128 184 H72 Q32 172 30 120 Q30 56 100 54Z", TERRA)
    b += p("M48 96 Q58 74 78 68", "none", "#e99467", 5)
    b += e(100, 60, 34, 8, "#a9441f") + r(82, 57, 36, 6, DEEP, 3, sw=1.6)
    b += p("M31 112 Q100 134 169 112 M36 148 Q100 170 164 148", "none", CREAM, 3.4)
    for i in range(6):
        x = 46 + i * 21.6
        y = 134 + 5.5 * math.sin(math.pi * i / 5)
        b += p(f"M{x - 8:.1f} {y:.1f} L{x:.1f} {y - 9:.1f} L{x + 8:.1f} {y:.1f} L{x:.1f} {y + 9:.1f}Z", "none", CREAM, 2.8)
        b += e(x, y, 2, fill=TURMERIC, stroke="none", w=0)
    return b

def postbox():
    b = r(62, 172, 76, 14, DEEP, 3) + r(66, 58, 68, 116, "#c2342c", 4)
    b += p("M58 60 Q60 26 100 24 Q140 26 142 60Z", "#d6463a") + r(56, 56, 88, 9, "#a8281f", 4)
    b += e(100, 21, 6, 5, TURMERIC) + r(76, 76, 48, 9, DEEP, 4)
    b += r(78, 100, 44, 52, "#d6463a", 3) + r(86, 108, 28, 17, CREAM, 2, sw=2)
    b += p("M90 114 H110 M90 119 H104", "none", BROWN, 2) + e(113, 137, 3.4, fill=TURMERIC, w=2)
    b += p("M66 160 H134", "none", INK, 5) + p("M73 68 V152", "none", "#ef7a6b", 4)
    b += at(r(-22, -15, 44, 29, CREAM, 2) + p("M-22 -14 L0 4 L22 -14", "none", BROWN, 2.4)
            + e(13, 6, 4, fill=TERRA, stroke="none", w=0), 124, 70, 1, 14)
    return b

def palmyra(h=150):
    """Panai maram, the state tree of Tamil Nadu. Base sits at (0, 0)."""
    b = p(f"M-6 0 Q-3 {-h / 2:g} -4 {-h} H4 Q4 {-h / 2:g} 7 0Z", BROWN, w=2.4)
    b += p("".join(f"M-5 {-y} h10 " for y in range(12, h - 10, 13)), "none", INK, 1.4)
    for i, angle in enumerate(range(-125, 126, 25)):
        fan = p("M0 0 L-13 -36 -7 -34 -4 -43 0 -38 4 -43 7 -34 13 -36Z", (LEAF, LEAF_DEEP)[i % 2], w=1.8)
        b += at(fan, 0, -h, 1, angle)
    return b + e(-5, -h + 4, 5, fill=DEEP, w=1.6) + e(6, -h + 5, 5, fill=DEEP, w=1.6)

MOTION = ("@media(prefers-reduced-motion:no-preference){"
          ".nod{animation:nod 4.8s ease-in-out;transform-origin:100px 84px}"
          ".sway{animation:sway 4.8s ease-in-out;transform-origin:100px 120px}"
          ".flicker{animation:fl 1.6s ease-in-out 3;transform-origin:100px 86px}"
          ".steam{animation:st 2.4s ease-in-out 2}"
          ".drop{animation:dr 3.4s ease-in-out}}"
          "@keyframes nod{17%,83%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}"
          "@keyframes sway{17%,83%{transform:rotate(5deg)}50%{transform:rotate(-5deg)}}"
          "@keyframes fl{50%{transform:scaleY(.93)}}"
          "@keyframes st{50%{opacity:.35;transform:translateY(-3px)}}"
          "@keyframes dr{0%,60%,100%{transform:translateY(0)}30%{transform:translateY(7px)}}")
