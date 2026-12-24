from pathlib import Path
import base64
import math
import random
import zipfile

root = Path("outputs/pocketpilot-web/assets/tamil")
out = root / "editorial"
out.mkdir(parents=True, exist_ok=True)
ink = "#49372c"
cream = "#f3dfad"
gold = "#d9a34b"
red = "#ad4e39"
green = "#43705d"
pink = "#d47c83"

def path(d, fill="none", stroke=ink, width=3):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'

def group(body, transform):
    return f'<g transform="{transform}">{body}</g>'

def ellipse(x, y, rx, ry, fill, stroke=ink, width=3):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'

def svg(body, view="0 0 320 320", grain=True):
    rng = random.Random(43)
    fibers = "".join(f'<path d="M{rng.uniform(0,96):.1f} {rng.uniform(0,96):.1f} l{rng.uniform(.4,2.8):.1f} {rng.uniform(-.5,.5):.1f}" stroke="#583d2b" stroke-width="{rng.uniform(.3,.8):.1f}"/>' for _ in range(115))
    dots = "".join(f'<circle cx="{rng.uniform(0,96):.1f}" cy="{rng.uniform(0,96):.1f}" r="{rng.uniform(.2,.7):.1f}" fill="#583d2b"/>' for _ in range(130))
    defs = f'''<defs><pattern id="fibers" width="96" height="96" patternUnits="userSpaceOnUse">{fibers}{dots}</pattern><filter id="grain" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency=".68" numOctaves="3" stitchTiles="stitch"/>
      <feColorMatrix type="saturate" values="0"/></filter></defs>'''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}">{defs}{body}</svg>'
            if grain else f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}">{body}</svg>')

def texture(w, h):
    return f'<rect width="{w}" height="{h}" filter="url(#grain)" opacity=".19" style="mix-blend-mode:multiply" pointer-events="none"/><rect width="{w}" height="{h}" fill="url(#fibers)" opacity=".3" pointer-events="none"/>'

def flower(x, y, scale=1, color="#fff1cb"):
    petals = "".join(group(ellipse(0, -11, 5, 10, color, ink, 1.3), f"rotate({i*60})") for i in range(6))
    return group(petals + ellipse(0, 0, 4, 4, gold, ink, 1), f"translate({x} {y}) scale({scale})")

def kolam():
    b = ""
    # Continuous-looking interlaced loops around a square grid of dots.
    for angle in (0, 90, 180, 270):
        b += group(path("M160 32 C144 45 139 55 151 68 L211 128 Q224 141 211 154 L183 182 Q170 195 157 182 L129 154 Q116 141 129 128 L169 88 Q181 76 169 64 Q158 52 147 64 L116 95", "none", red, 5), f"rotate({angle} 160 160)")
    for x in range(100, 221, 30):
        for y in range(100, 221, 30):
            b += ellipse(x, y, 3.2, 3.2, red, red, 1)
    return b

def saree():
    b = path("M59 30 Q99 19 137 33 L259 48 246 276 Q203 300 161 280 L54 259Z", green)
    b += path("M59 30 Q99 19 137 33 L158 84 Q122 110 57 109Z", red)
    b += path("M58 93 Q112 97 155 72 L248 56 238 95 Q169 105 139 143 L104 263 54 259Z", "#c36249")
    b += path("M141 125 Q177 104 246 93 L246 115 Q174 124 145 151 L112 272 93 267Z", gold)
    b += path("M56 238 Q105 253 155 259 Q208 280 248 252 L246 276 Q203 300 161 280 L54 259Z", gold)
    b += path("M65 244 Q120 263 158 266 Q209 286 241 264", "none", red, 2)
    for x in (166, 185, 204, 223):
        b += path(f"M{x} 143 q-8 45 -5 100", "none", "#315848", 2)
        for y in (155, 184, 213):
            b += path(f"M{x-3} {y} l4 -6 4 6 -4 6Z", gold, ink, 1)
    b += path("M69 42 Q100 34 128 44 M67 54 Q99 47 132 55 M68 68 Q104 59 137 66", "none", cream, 2)
    for y in range(113, 233, 19):
        b += path(f"M64 {y} q11 5 24 3 m-21 4 q9 3 19 2", "none", "#e7a262", 1.5)
    for x in range(61, 230, 9):
        b += path(f"M{x} 261 l-2 9", "none", "#8d5933", 1.5)
    return b

def veshti():
    b = path("M71 36 Q142 27 227 41 L247 254 Q168 280 73 262 L58 91Z", "#e8d8b4")
    b += path("M70 37 Q143 27 227 41 L231 70 Q145 53 61 68Z", "#f5e8c7")
    b += path("M62 73 Q142 59 231 74 L235 96 Q150 82 64 97Z", gold)
    b += path("M64 79 Q148 68 232 81 M65 91 Q148 79 234 92", "none", red, 2)
    b += path("M194 95 L215 95 234 258 212 265Z", gold)
    b += path("M201 98 L220 259 M209 98 L228 257", "none", red, 2)
    b += path("M77 112 Q87 176 84 248 M103 108 Q114 185 110 249 M177 103 Q182 174 190 253", "none", "#b6a480", 2)
    b += path("M73 246 Q149 260 211 246 L213 264 Q149 280 73 262Z", gold)
    b += path("M78 254 Q145 267 210 254", "none", red, 2)
    for y in range(120, 240, 9):
        b += path(f"M119 {y} l7 2", "none", "#c4af89", 1)
    return b

def coffee():
    b = ellipse(160, 248, 111, 37, "#b77938")
    b += path("M50 237 Q59 269 160 276 Q256 270 270 237 L265 226 55 226Z", gold)
    b += ellipse(160, 226, 108, 34, "#efc877")
    b += ellipse(160, 227, 85, 23, "#bd843f", ink, 2)
    b += path("M99 88 L111 216 Q157 239 207 215 L221 88Z", gold)
    b += path("M110 100 L121 210 M196 108 L188 215", "none", "#a26a34", 3)
    b += ellipse(160, 88, 62, 23, "#f1c477")
    b += ellipse(160, 88, 50, 15, "#75452d", ink, 2)
    b += path("M129 85 Q144 75 163 86 T192 85 M136 91 Q155 85 175 92", "none", "#e4b47a", 2)
    b += path("M135 53 Q121 40 137 24 M160 52 Q147 35 163 16 M184 52 Q171 40 187 29", "none", "#9c7650", 3)
    return b

def bus():
    b = path("M29 102 Q31 88 48 85 L257 85 Q277 87 286 109 L298 198 284 218 35 218 23 201Z", "#e7c770")
    b += path("M29 147 L291 147 298 198 284 218 35 218 23 201Z", green)
    b += path("M28 153 L291 153 293 165 26 165Z", "#e6b850")
    for x in range(40, 227, 37):
        b += path(f"M{x} 100 h30 l2 37 h-32Z", "#b9c9b3", ink, 2)
        b += path(f"M{x+3} 114 h25", "none", ink, 1.5)
    b += path("M243 100 L265 101 Q278 109 282 137 L245 137Z", "#afc2b1")
    b += path("M241 171 h43 l3 32 h-45Z", "#d3ad61", ink, 2)
    b += path("M46 181 h166 M46 189 h166", "none", "#2f5145", 2)
    for x in (77, 246):
        b += ellipse(x, 214, 23, 23, ink)
        b += ellipse(x, 214, 11, 11, "#b6a582", ink, 2)
    b += path("M45 84 L254 84 261 91 39 91Z", red)
    b += path("M286 177 l9 2 -1 10 -8 -1Z", cream, ink, 2)
    b += path("M146 91 h47", "none", cream, 3)
    b += '<text x="132" y="158" font-size="8" fill="#49372c" font-family="sans-serif" font-weight="bold">TN • CITY</text>'
    for x in (48, 85, 122, 159, 196):
        b += path(f"M{x} 132 q5 -10 11 -2", "none", "#647d6d", 2)
    return b

def jasmine():
    b = path("M49 83 C25 156 64 247 150 270 C240 294 284 196 256 115", "none", green, 9)
    b += path("M48 83 C25 156 64 247 150 270 C240 294 284 196 256 115", "none", gold, 3)
    for i in range(23):
        t = math.pi * (0.05 + i * .9 / 22)
        x = 155 - 111 * math.cos(t)
        y = 99 + 166 * math.sin(t)
        b += flower(round(x), round(y), .78 + (i % 3)*.05)
    b += path("M48 91 Q21 60 27 35 Q52 48 48 91 M256 118 Q289 87 292 61 Q260 77 256 118", green, ink, 2)
    return b

def lotus():
    b = path("M160 174 Q164 224 151 296", "none", green, 7)
    b += path("M156 253 Q102 205 55 229 Q87 265 156 253 M155 270 Q209 219 261 235 Q220 274 155 270", green)
    for angle in (-55, -34, -16, 16, 34, 55):
        b += group(path("M160 180 Q118 137 160 73 Q202 137 160 180Z", pink), f"rotate({angle} 160 180)")
    b += path("M160 181 Q127 137 160 88 Q193 137 160 181Z", "#e6a0a2")
    b += path("M160 176 Q152 138 160 104", "none", red, 2)
    return b

art = {"saree":saree(), "veshti":veshti(), "filter-coffee":coffee(),
       "tamil-nadu-bus":bus(), "jasmine-garland":jasmine(), "lotus":lotus(), "kolam":kolam()}
for name, body in art.items():
    # Grain is clipped to painted shapes so individual illustrations retain transparency.
    clip = f'<defs><clipPath id="paint">{body}</clipPath></defs>'
    (out / f"{name}.svg").write_text(svg(body + f'<g clip-path="url(#paint)">{texture(320,320)}</g>'), encoding="utf-8")

def place(name, x, y, scale=1, angle=0):
    return group(art[name], f"translate({x} {y}) rotate({angle}) scale({scale})")

def paper(d, color):
    return path(d, color, "none", 0)

# A fragment of the supplied illustrated pattern is printed onto the paper.
source = root / "everyday-pattern.webp"
data = base64.b64encode(source.read_bytes()).decode("ascii")
pattern = f'<image x="0" y="0" width="450" height="450" href="data:image/webp;base64,{data}"/>'
print_source = Path("source-art/tamil/334fd74de2c9cb26e3242d2976bc403c.jpg")
print_data = base64.b64encode(print_source.read_bytes()).decode("ascii")
kolam_print = (f'<svg x="0" y="0" width="245" height="150" viewBox="15 10 310 190" '
               f'overflow="hidden" style="mix-blend-mode:multiply"><image width="736" height="736" '
               f'href="data:image/jpeg;base64,{print_data}"/></svg>')
collage = paper("M0 0 H1200 V900 H0Z", "#e7d5ac")
collage += paper("M0 0 H770 L743 122 767 235 724 350 746 499 704 619 718 900 H0Z", "#f0e2bf")
collage += paper("M741 0 H1200 V443 L1040 454 921 426 744 449 758 322 728 190Z", "#a6533d")
collage += '<defs><clipPath id="printed"><path d="M815 501 L1200 474 V900 H777 L797 761 778 638Z"/></clipPath></defs>'
collage += f'<g clip-path="url(#printed)" opacity=".9">{group(pattern,"translate(770 475) scale(1.1)")}</g>'
collage += paper("M0 590 L340 566 573 619 739 900 H0Z", "#63816a")
collage += group(paper("M-5 -5 L248 -8 253 153 0 158Z", "#e6d4ab") + kolam_print,
                 "translate(437 22) rotate(6)")
collage += place("saree", 22, 31, 1.55, -5)
collage += place("veshti", 392, 140, 1.04, 11)
collage += place("lotus", 645, 11, .81, -13)
collage += place("jasmine-garland", 855, 23, 1.05, 15)
collage += place("tamil-nadu-bus", 12, 568, 1.22, -3)
collage += place("filter-coffee", 427, 541, 1.02, 8)
collage += paper("M723 581 L901 568 927 767 737 785 718 680Z", "#efdfb8")
collage += place("kolam", 725, 576, .62, -5)
# Torn paper caption, restrained like a printed catalogue.
collage += paper("M30 475 L397 456 409 540 44 558 34 541Z", "#f8ebcb")
collage += '<text x="55" y="510" fill="#49372c" font-family="Georgia,serif" font-size="35">Tamil Nadu</text>'
collage += '<text x="56" y="537" fill="#78563d" font-family="sans-serif" font-size="15" letter-spacing="3">EVERYDAY PRINTS</text>'
collage += texture(1200,900)
(out / "tamil-editorial-collage.svg").write_text(svg(collage,"0 0 1200 900"), encoding="utf-8")

# A separate wide composition keeps the dashboard's text area clear.
wide = paper("M0 0 H800 V420 H0Z", "#e7d5ac")
wide += paper("M0 0 H500 L476 103 506 218 470 420 H0Z", "#e9dbb8")
wide += paper("M540 0 H800 V195 L528 216Z", red)
wide += place("saree", 462, -22, .72, -8)
wide += place("jasmine-garland", 650, 0, .47, 12)
wide += place("tamil-nadu-bus", 395, 181, .9, -2)
wide += place("filter-coffee", 645, 196, .51, 8)
wide += place("kolam", 327, 31, .42)
wide += texture(800,420)
(out / "dashboard-collage.svg").write_text(svg(wide,"0 0 800 420"), encoding="utf-8")
(out / "paper-grain.svg").write_text(svg(texture(320,320)), encoding="utf-8")
(out / "README.txt").write_text("""PocketPilot Tamil Nadu editorial assets

All illustrations are editable SVGs. Individual motifs use a 320 × 320
viewBox with transparent backgrounds. The editorial collage is 1200 × 900
(4:3), and the dashboard composition is 800 × 420 (40:21).

The collage incorporates fragments of the supplied everyday-pattern and kolam
artwork. The individual motifs are newly drawn in a flat, ink-and-paper style.
Use the SVG files directly in web layouts. Preserve the viewBox when resizing.
The paper-grain file is a transparent overlay for light paper surfaces.
""", encoding="utf-8")

with zipfile.ZipFile("outputs/tamil-editorial-assets.zip", "w", zipfile.ZIP_DEFLATED) as archive:
    for file in sorted(out.iterdir()):
        if not file.is_file():
            continue
        archive.write(file, file.name)
print(f"Created {len(list(out.glob('*.svg')))} SVG assets in {out}")
