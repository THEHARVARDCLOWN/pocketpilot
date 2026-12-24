from pathlib import Path
import xml.etree.ElementTree as ET
import zipfile

base = Path("outputs/pocketpilot-web/assets/tamil")
out = base / "ui"
out.mkdir(parents=True, exist_ok=True)
ns = "http://www.w3.org/2000/svg"
ET.register_namespace("", ns)
ink = "#49372c"

def wrap(body, view):
    return f'<svg xmlns="{ns}" viewBox="{view}">{body}</svg>'

def line(d):
    return f'<path d="{d}"/>'

def circle(x, y, r):
    return f'<circle cx="{x}" cy="{y}" r="{r}"/>'

icons = {
    "food": line("M12 15 Q24 10 36 15 L33 33 Q24 38 15 33Z M11 15 Q24 22 37 15 Q24 8 11 15 M8 34 Q24 43 40 34 Q24 29 8 34 M19 10 q-3-4 0-7 M26 10 q-3-4 0-7"),
    "transport": line("M5 15 Q6 10 12 10 H36 Q41 11 43 19 L45 32 41 36 H6 L3 31Z M5 25 H43 M10 15 H17 V22 H9Z M20 15 H27 V22 H20Z M30 15 H36 L40 22 H30Z") + circle(12,35,4) + circle(36,35,4),
    "shopping": line("M12 5 Q24 3 35 7 L37 40 Q24 44 10 39Z M12 12 Q25 9 35 14 M11 32 Q24 37 36 33 M16 17 l4 4 -4 4 -4-4Z M27 17 l4 4 -4 4 -4-4Z"),
    "other": line("M24 3 Q12 12 24 18 L35 29 Q42 36 34 40 L24 31 14 40 Q6 36 13 29 L24 18 Q36 12 24 3Z M3 24 Q12 12 18 24 L30 35 M45 24 Q36 12 30 24 L18 35") + circle(24,24,2),
    "home": line("M5 22 L24 6 43 22 M10 19 V41 H38 V19 M19 41 V28 H29 V41 M10 15 l3-4 3 1"),
    "inbox": line("M7 9 H41 L45 29 V39 H3 V29Z M3 29 H15 l4 5 h10 l4-5 h12 M10 16 H38 M9 21 H39"),
    "coach": line("M24 3 Q16 12 24 18 Q32 12 24 3Z M8 21 Q24 29 40 21 L35 30 Q24 36 13 30Z M24 33 V39 M14 42 H34"),
    "recap": line("M5 41 H43 M9 36 V24 H16 V36 M21 36 V15 H28 V36 M33 36 V7 H40 V36 M8 20 l9-7 8-3"),
    "history": line("M6 18 A18 18 0 1 1 7 31 M5 8 V19 H16 M24 13 V24 L33 29"),
    "settings": line("M24 4 l5 4 6-1 3 6 6 4 -2 7 2 7 -6 4 -3 6 -6-1 -5 4 -5-4 -6 1 -3-6 -6-4 2-7 -2-7 6-4 3-6 6 1Z") + circle(24,24,8),
}
for name, body in icons.items():
    (out / f"icon-{name}.svg").write_text(wrap(
        f'<g fill="none" stroke="#000" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round">{body}</g>',
        "0 0 48 48"), encoding="utf-8")

diamond = '<path d="M0 8 L8 0 16 8 8 16Z M4 8 L8 4 12 8 8 12Z"/>'
flower = '<path d="M8 5 Q2 0 3 6 Q-2 9 5 11 Q8 18 11 11 Q18 9 13 6 Q14 0 8 5Z"/><circle cx="8" cy="8" r="1.5"/>'
borders = {
    "kolam": (16, diamond),
    "woven": (12, '<path d="M0 2 H12 M0 14 H12 M0 4 l6 8 6-8 M0 12 l6-8 6 8"/>'),
    "jasmine": (16, flower)
}
for name, (tile, motif) in borders.items():
    body = f'<defs><pattern id="tile" width="{tile}" height="16" patternUnits="userSpaceOnUse"><g fill="none" stroke="#b28b50" stroke-width="1.4" stroke-linejoin="round">{motif}</g></pattern></defs><rect width="160" height="16" fill="url(#tile)"/>'
    (out / f"border-{name}.svg").write_text(wrap(body, "0 0 160 16"), encoding="utf-8")

cards = {
    "food": ("filter-coffee", "#f3e2bd", "#b47c3c"),
    "transport": ("tamil-nadu-bus", "#dce6d1", "#56816b"),
    "shopping": ("saree", "#f1dcd1", "#ad5948"),
    "other": ("kolam", "#eee2c6", "#97734a")
}
for name, (art, paper, accent) in cards.items():
    drawing = ET.parse(base / "editorial" / f"{art}.svg").getroot()
    drawing.set("x", "402")
    drawing.set("y", "194")
    drawing.set("width", "180")
    drawing.set("height", "180")
    motif = ET.tostring(drawing, encoding="unicode")
    border = borders["woven" if name == "shopping" else "kolam"][1]
    tile_width = 12 if name == "shopping" else 16
    body = f'''<defs><pattern id="edge" width="{tile_width}" height="16" patternUnits="userSpaceOnUse">
      <g fill="none" stroke="{accent}" stroke-width="1.4">{border}</g></pattern>
      <pattern id="dots" width="13" height="13" patternUnits="userSpaceOnUse">
      <circle cx="3" cy="4" r=".7" fill="{ink}" opacity=".15"/><path d="M8 10 l2 -.5" stroke="{ink}" opacity=".13"/></pattern></defs>
      <rect width="600" height="400" fill="{paper}"/>
      <path d="M0 0 H600 V16 H0Z M0 384 H600 V400 H0Z" fill="url(#edge)"/>
      <path d="M15 21 H585 M15 379 H585" stroke="{accent}" opacity=".6"/>
      <path d="M430 232 Q510 192 600 215 V380 H433Z" fill="{accent}" opacity=".10"/>
      {motif}<rect width="600" height="400" fill="url(#dots)" pointer-events="none"/>'''
    (out / f"upi-card-{name}.svg").write_text(wrap(body, "0 0 600 400"), encoding="utf-8")

(out / "README.txt").write_text("""Tamil Nadu UI assets
Icons use a 48 × 48 viewBox and can be used as CSS masks.
Borders use a 160 × 16 viewBox and repeat horizontally.
UPI card backgrounds use a 600 × 400 viewBox. Overlay payment details in HTML.
These are decorative demo cards, with no official payment brand marks.
""", encoding="utf-8")
with zipfile.ZipFile("outputs/tamil-ui-assets.zip", "w", zipfile.ZIP_DEFLATED) as archive:
    for file in sorted(out.iterdir()):
        if file.is_file():
            archive.write(file, file.name)
print("Created Tamil UI assets")
