from pathlib import Path
import random
import xml.etree.ElementTree as ET
import zipfile

base = Path("outputs/pocketpilot-web/assets/tamil")
out = base / "scenes"
out.mkdir(parents=True, exist_ok=True)
ns = "http://www.w3.org/2000/svg"
ET.register_namespace("", ns)
ink, red, green, gold, cream = "#49372c", "#a84f38", "#426b57", "#d4a34d", "#f1e0b8"

def p(d, fill="none", stroke=ink, w=3):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'

def g(body, transform):
    return f'<g transform="{transform}">{body}</g>'

def old(name, x, y, size, angle=0):
    root = ET.parse(base / "editorial" / f"{name}.svg").getroot()
    for child in list(root):
        if child.tag == f"{{{ns}}}defs" or "clip-path" in child.attrib:
            root.remove(child)
    for key, val in (("x", x), ("y", y), ("width", size), ("height", size)):
        root.set(key, str(val))
    return g(ET.tostring(root, encoding="unicode"), f"rotate({angle} {x+size/2} {y+size/2})")

def gateway():
    b = p("M75 294 L246 294 259 311 62 311Z", gold)
    b += p("M82 267 H239 L247 296 H74Z", red)
    b += p("M96 265 V230 H225 V265Z", cream)
    b += p("M140 265 V240 Q160 217 181 240 V265Z", green)
    for y, left, right in ((221,91,230),(188,98,223),(157,106,215),(127,114,207),(100,123,198)):
        b += p(f"M{left} {y} L{right} {y} {right-4} {y-22} {left+4} {y-22}Z", cream)
        b += p(f"M{left-4} {y} H{right+4} L{right+1} {y+6} H{left-1}Z", red, ink, 2)
        for x in range(left+10, right-8, 15):
            b += p(f"M{x} {y-3} v-9 q4-7 8 0 v9 M{x+3} {y-4} v-5", "none", green, 1.6)
    b += p("M126 80 Q161 63 195 80 L191 94 H130Z", gold)
    b += p("M140 69 Q159 52 181 69 M160 57 V48", "none", red, 3)
    b += p("M83 283 H237 M91 273 H229", "none", gold, 2)
    return b

def leaves():
    b = p("M46 278 Q136 218 276 85", "none", green, 7)
    for x,y,angle,scale in ((76,233,-36,.9),(121,205,-22,1),(164,165,-7,1),(209,126,10,.8)):
        leaf = p("M0 0 Q-36-47 1-95 Q36-53 0 0Z", "#779366", ink, 2)
        leaf += p("M0-2 Q-2-47 1-89", "none", green, 2)
        for i in range(1,7):
            y1 = -i*11
            leaf += p(f"M0 {y1} l-15 -10 M0 {y1} l15 -11", "none", green, 1.4)
        b += g(leaf, f"translate({x} {y}) rotate({angle}) scale({scale})")
    return b

def textile():
    b = p("M26 59 Q117 36 193 68 L282 51 300 242 Q201 274 131 251 L43 272Z", red)
    b += p("M43 69 Q115 49 189 77 L272 61 285 225 Q207 254 135 232 L53 253Z", green)
    b += p("M47 215 Q124 194 196 216 Q240 229 282 205 L285 225 Q208 254 135 232 L53 253Z", gold)
    b += p("M54 230 Q130 207 192 229 Q242 244 282 218", "none", red, 2)
    for x in range(67,266,27):
        for y in (96,127,158,189):
            b += p(f"M{x} {y} l5 -7 5 7 -5 7Z", gold, ink, 1.2)
    return b

def seal():
    b = f'<circle cx="160" cy="160" r="111" fill="{cream}" stroke="{red}" stroke-width="4"/>'
    b += f'<circle cx="160" cy="160" r="100" fill="none" stroke="{red}" stroke-width="2" stroke-dasharray="3 5"/>'
    return b + old("kolam", 70, 70, 180)

motifs = {"gateway":gateway(), "leaves":leaves(), "textile":textile(), "seal":seal()}
def place(name, x, y, size, angle=0):
    if name in motifs:
        return g(motifs[name], f"translate({x} {y}) rotate({angle} {size/2} {size/2}) scale({size/320})")
    return old(name, x, y, size, angle)

def report(name):
    root = ET.parse(base / "reports" / f"{name}.svg").getroot()
    root.set("width", "640")
    root.set("height", "420")
    return ET.tostring(root, encoding="unicode")

rng = random.Random(19)
fibers = "".join(f'<path d="M{rng.uniform(0,90):.1f} {rng.uniform(0,90):.1f} l{rng.uniform(.5,2.5):.1f} -.4" stroke="{ink}" stroke-width="{rng.uniform(.3,.8):.1f}"/>' for _ in range(160))
defs = f'''<defs>
  <pattern id="grain" width="90" height="90" patternUnits="userSpaceOnUse">{fibers}</pattern>
  <pattern id="weave" width="20" height="20" patternUnits="userSpaceOnUse">
    <path d="M0 4 l10 10 10-10 M0 14 l10-10 10 10" fill="none" stroke="{gold}" stroke-width="2"/>
  </pattern>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">
    <circle cx="11" cy="11" r="2" fill="{red}" opacity=".6"/>
  </pattern>
</defs>'''

def write(name, body, view="0 0 320 320"):
    (out / f"{name}.svg").write_text(f'<svg xmlns="{ns}" viewBox="{view}">{defs}{body}</svg>', encoding="utf-8")

for name, body in motifs.items():
    write(name, body)

scenes = {
    "home": [("seal",10,25,145,-12),("leaves",6,150,245,-15),("gateway",210,20,310,0),
             ("jasmine-garland",482,4,180,18),("tamil-nadu-bus",505,210,250,-4)],
    "inbox": [("textile",8,8,250,-12),("seal",210,188,170,5),("filter-coffee",360,30,220,9),
              ("tamil-nadu-bus",470,195,275,-5)],
    "recap": [("textile",0,160,245,-13),("seal",40,24,150,8),("leaves",190,95,195,-20),
              ("filter-coffee",515,180,205,9)],
    "history": [("leaves",8,42,245,-8),("textile",450,5,270,12),("seal",545,230,150,-6)],
    "coach": [("textile",15,120,235,-9),("jasmine-garland",435,2,220,10),("seal",580,235,140,0)],
    "settings": [("gateway",33,40,260,-3),("textile",236,142,245,12),("jasmine-garland",480,12,215,18)]
}
labels = {"home":"வீடு", "inbox":"செலவுகள்", "recap":"மாதக் கணக்கு",
          "history":"பதிவுகள்", "coach":"ஆலோசனை", "settings":"அமைப்புகள்"}
for name, placements in scenes.items():
    b = p("M0 0 H780 V420 H0Z", "#e9d9b1", "none", 0)
    b += p("M135 0 H780 V170 L613 152 462 180 298 154 128 178Z", "#b4674d", "none", 0)
    b += p("M330 0 H780 V150 L603 145 447 173 328 147Z", "url(#weave)", "none", 0)
    b += p("M0 238 L145 211 270 236 414 220 600 243 780 205 V420 H0Z", "#65816a", "none", 0)
    b += p("M0 246 L145 219 270 244 414 228 600 251 780 213 V420 H0Z", "url(#weave)", "none", 0)
    b += p("M0 0 H310 L284 75 306 143 275 211 293 295 264 420 H0Z", "#eee1bf", "none", 0)
    b += p("M0 0 H310 L284 75 306 143 275 211 293 295 264 420 H0Z", "url(#dots)", "none", 0)
    if name == "recap":
        b += old("kolam", 275, 8, 115, 10)
        b += g(report("recap-ledger"), "translate(290 75) rotate(-5) scale(.72)")
    elif name == "history":
        b += g(report("history-receipts"), "translate(212 45) rotate(-5) scale(.75)")
    elif name == "coach":
        b += g(report("coach-lamp"), "translate(222 34) rotate(-4) scale(.77)")
    b += "".join(place(*item) for item in placements)
    b += g(p("M0 3 L155 0 160 34 4 38Z", cream, ink, 1.5) +
           f'<text x="12" y="25" fill="{ink}" font-family="Nirmala UI, Latha, serif" font-size="19">{labels[name]}</text>',
           "translate(107 343) rotate(-4)")
    b += p("M0 6 H780 M0 414 H780", "none", gold, 3)
    b += '<rect width="780" height="420" fill="url(#grain)" opacity=".21"/>'
    write(f"scene-{name}", b, "0 0 780 420")

write("paper-tile", '<rect width="90" height="90" fill="url(#grain)" opacity=".08"/>', "0 0 90 90")
write("woven-tile", '<rect width="20" height="20" fill="url(#weave)"/>', "0 0 20 20")
write("kolam-tile", p("M0 10 L10 0 20 10 10 20Z M5 10 L10 5 15 10 10 15Z", "none", gold, 2), "0 0 20 20")
(out / "README.txt").write_text("""Tamil Nadu scene pack
Six editable 780 x 420 scene SVGs for PocketPilot page headers.
Four motifs and three repeating tiles are included.
The recap, history and coach scenes incorporate the earlier report illustrations.
All artwork is decorative and contains no real financial data.
""", encoding="utf-8")
with zipfile.ZipFile("outputs/tamil-scene-pack.zip", "w", zipfile.ZIP_DEFLATED) as archive:
    for file in sorted(out.iterdir()):
        if file.is_file():
            archive.write(file, file.name)
print("Created six scenes, four motifs and three tiles")
