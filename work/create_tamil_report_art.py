from pathlib import Path
import random
import xml.etree.ElementTree as ET
import zipfile

base = Path("outputs/pocketpilot-web/assets/tamil")
out = base / "reports"
out.mkdir(parents=True, exist_ok=True)
ns = "http://www.w3.org/2000/svg"
ET.register_namespace("", ns)
ink, paper, cream = "#49372c", "#ead7a9", "#f3e4bf"
red, green, gold = "#ad4e39", "#43705d", "#d9a34b"

def path(d, fill="none", stroke=ink, width=3):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'

def group(body, transform):
    return f'<g transform="{transform}">{body}</g>'

def motif(name, x, y, size, angle=0):
    root = ET.parse(base / "editorial" / f"{name}.svg").getroot()
    for child in list(root):
        if child.tag == f"{{{ns}}}defs" or "clip-path" in child.attrib:
            root.remove(child)
    root.set("x", str(x)); root.set("y", str(y))
    root.set("width", str(size)); root.set("height", str(size))
    return group(ET.tostring(root, encoding="unicode"), f"rotate({angle} {x+size/2} {y+size/2})")

def lines(x, y, width, count, step=15, color="#ad9671"):
    return "".join(path(f"M{x} {y+i*step} h{width}", "none", color, 1.5) for i in range(count))

def print_art(body, name):
    rng = random.Random(78)
    specks = "".join(f'<path d="M{rng.uniform(0,80):.1f} {rng.uniform(0,80):.1f} l{rng.uniform(.3,2):.1f} -.3" stroke="{ink}" stroke-width=".7"/>' for _ in range(125))
    defs = f'<defs><pattern id="papergrain" width="80" height="80" patternUnits="userSpaceOnUse">{specks}</pattern><clipPath id="sheet"><path d="M21 33 L590 18 620 375 39 403Z"/></clipPath></defs>'
    backdrop = path("M21 33 L590 18 620 375 39 403Z", paper, "none", 0)
    grain = '<rect width="640" height="420" fill="url(#papergrain)" opacity=".23" clip-path="url(#sheet)"/>'
    svg = f'<svg xmlns="{ns}" viewBox="0 0 640 420">{defs}{backdrop}{body}{grain}</svg>'
    (out / f"{name}.svg").write_text(svg, encoding="utf-8")

# Open account book with a hand-printed chart.
recap = path("M64 80 Q187 53 313 96 Q434 52 562 75 L582 333 Q446 316 318 366 Q185 318 68 345Z", red)
recap += path("M63 65 Q184 43 309 85 L318 348 Q182 306 65 332Z", cream)
recap += path("M309 85 Q433 43 558 62 L578 323 Q450 310 318 348Z", "#f6e9c9")
recap += path("M309 85 Q305 201 318 348", "none", "#987a50", 3)
recap += lines(94, 106, 169, 3, 13)
recap += path("M100 274 H272 M101 272 V157", "none", ink, 2)
for x, height, color in ((115,45,green),(151,75,red),(187,57,gold),(223,98,green)):
    recap += path(f"M{x} 272 v-{height} h22 v{height}Z", color, ink, 2)
recap += lines(348, 103, 155, 8, 19)
recap += motif("kolam", 449, 216, 90, 8)
recap += path("M75 315 Q180 289 307 330 M328 333 Q443 297 565 312", "none", "#bd9b60", 2)
print_art(recap, "recap-ledger")

# Fanned receipts with a woven binding and a printed kolam seal.
history = group(path("M142 65 L421 57 445 331 161 343Z", "#d4bd88") + lines(173, 99, 189, 10, 19), "rotate(-12 290 200)")
history += group(path("M174 52 L454 61 456 343 179 337Z", "#e3c68c") + lines(198, 92, 209, 11, 19), "rotate(8 305 200)")
history += path("M187 45 L463 50 463 349 444 343 424 352 402 345 381 354 360 346 337 354 316 346 294 354 273 346 252 354 230 346 207 354 186 345Z", cream)
history += path("M211 73 H437 M211 83 H437 M212 118 H436", "none", red, 2)
history += lines(213, 142, 151, 6, 23)
history += lines(383, 142, 50, 6, 23)
history += path("M170 247 Q321 228 475 247 L475 264 Q317 245 173 265Z", green)
history += path("M173 254 Q323 235 474 255", "none", gold, 2)
history += motif("kolam", 414, 226, 112, -8)
print_art(history, "history-receipts")

# A brass kuthu vilakku beside a small planning notebook.
coach = group(path("M74 138 L310 127 325 331 88 344Z", red) +
              path("M70 127 L300 116 313 317 83 330Z", cream) +
              path("M85 137 L289 129", "none", green, 5) +
              lines(101, 164, 162, 7, 19) + motif("kolam", 226, 234, 65), "rotate(-7 195 220)")
lamp = path("M411 327 Q456 308 500 327 L510 345 Q458 368 400 345Z", gold)
lamp += path("M414 327 Q459 315 498 327 M405 342 Q458 359 505 342", "none", red, 2)
lamp += path("M440 319 Q448 295 447 275 L449 169 Q438 160 442 147 H470 Q475 160 462 169 L465 275 Q464 299 475 319 Q460 329 440 319Z", "#d5a64f")
lamp += path("M449 181 Q456 185 464 181 M448 270 Q458 277 466 271 M445 295 Q457 300 470 295", "none", red, 2)
lamp += path("M409 127 Q458 145 501 126 L514 115 Q483 120 465 110 Q434 117 403 111Z", gold)
lamp += path("M413 127 Q457 140 494 127", "none", red, 2)
lamp += path("M456 111 Q433 94 453 67 Q455 84 469 93 Q477 109 456 111Z", "#dd7950")
lamp += path("M456 105 Q448 96 458 84 Q468 100 456 105Z", "#f2ca69", ink, 1.5)
coach += lamp + motif("jasmine-garland", 490, 208, 102, 14)
print_art(coach, "coach-lamp")

# A blank ledger page for empty history and recap states.
empty = path("M154 57 L451 43 474 345 169 362Z", red)
empty += path("M148 43 L443 35 463 331 161 346Z", cream)
empty += path("M168 63 L424 55 M170 75 L425 67", "none", green, 3)
empty += lines(185, 125, 220, 8, 23)
empty += motif("lotus", 310, 184, 108, 10)
empty += motif("jasmine-garland", 86, 195, 110, -18)
print_art(empty, "empty-ledger")

(out / "README.txt").write_text("""Tamil Nadu report illustrations
Editable SVG artwork, viewBox 640 x 420.
recap-ledger: open account book and chart
history-receipts: fanned receipts with woven binding
coach-lamp: brass lamp and planning notebook
empty-ledger: blank ledger with lotus and jasmine
Illustrations are decorative and carry no real transaction data.
""", encoding="utf-8")
with zipfile.ZipFile("outputs/tamil-report-assets.zip", "w", zipfile.ZIP_DEFLATED) as archive:
    for file in sorted(out.iterdir()):
        if file.is_file():
            archive.write(file, file.name)
print("Created four report illustrations")
