from pathlib import Path
import math
import random
import zipfile

ROOT = Path("outputs/pocketpilot-web/assets/kerala")
INK, GOLD, CREAM = "#49372c", "#c99a43", "#f2dfb4"
GREEN, RED, PINK = "#376b57", "#893f32", "#cf7775"
PALE, BLUE, WOOD = "#f8edcf", "#729c91", "#a66840"

def path(d, fill="none", stroke=INK, width=2.5):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'

def circle(x, y, r, fill, stroke="none", width=1):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'

def group(body, transform):
    return f'<g transform="{transform}">{body}</g>'

def place(body, x, y, size, angle=0):
    return group(body, f"translate({x} {y}) rotate({angle} {size/2} {size/2}) scale({size/320})")

def flower():
    b = circle(160,160,145,RED,INK,3) + circle(160,160,138,GOLD,INK,2)
    b += circle(160,160,132,GREEN,INK,1.5)
    for i in range(32):
        petal = path("M160 71 Q148 52 160 29 Q172 52 160 71Z", PINK if i%2 else GOLD, INK, 1.3)
        petal += path("M160 63 V39","none",CREAM,1)
        b += group(petal, f"rotate({i*11.25} 160 160)")
    b += circle(160,160,91,RED,INK,2)
    for i in range(20):
        petal = path("M160 95 Q146 77 160 56 Q174 77 160 95Z", CREAM if i%2 else GOLD, INK, 1.3)
        b += group(petal, f"rotate({i*18} 160 160)")
    b += circle(160,160,64,GREEN,INK,2)
    for i in range(12):
        petal = path("M160 147 Q146 132 160 107 Q174 132 160 147Z", PINK if i%2 else GOLD, INK, 1.3)
        b += group(petal, f"rotate({i*30} 160 160)")
    b += circle(160,160,24,CREAM,INK,2)
    for i in range(10):
        a = i*math.tau/10
        b += circle(round(160+19*math.cos(a),2),round(160+19*math.sin(a),2),3,RED)
    return b + circle(160,160,8,GOLD,INK,1.5)

def palm():
    b = path("M121 299 Q155 219 150 113 L164 108 Q176 210 146 302Z",WOOD)
    for y in range(144,292,15):
        x = 151 - max(0,y-200)*.28
        b += path(f"M{x:.0f} {y} l15 -5", "none", CREAM, 2)
    for dx,dy in ((-126,17),(-103,-42),(-46,-75),(36,-76),(102,-40),(135,13),(93,54),(-87,56)):
        x0,y0 = 157,110
        x1,y1 = x0+dx,y0+dy
        cx,cy = x0+dx*.55,y0+dy*.25-27
        b += path(f"M{x0} {y0} Q{cx} {cy} {x1} {y1}", "none", INK, 5)
        b += path(f"M{x0} {y0} Q{cx} {cy} {x1} {y1}", "none", "#a5b77c", 3)
        for j in range(1,9):
            t=j/10
            x=(1-t)**2*x0+2*(1-t)*t*cx+t*t*x1
            y=(1-t)**2*y0+2*(1-t)*t*cy+t*t*y1
            length=19*(1-t)+5
            b += path(f"M{x:.1f} {y:.1f} q{-length*.4:.1f} 5 {-length*.7:.1f} {length:.1f} M{x:.1f} {y:.1f} q{length*.4:.1f} -3 {length*.8:.1f} {length*.75:.1f}", "none", "#9caf76", 3.2)
    for x,y in ((149,113),(161,118),(169,109)):
        b += circle(x,y,6,GOLD,INK,1.5)
    return b

def boat():
    b = path("M12 231 Q152 268 307 218 Q281 263 225 267 L76 264 Q36 258 12 231Z",WOOD)
    b += path("M20 239 Q151 270 298 230 M43 251 Q156 275 273 246","none",GOLD,3)
    b += path("M61 215 Q87 145 137 137 Q210 130 252 200 L265 226 Q159 242 61 232Z",CREAM)
    b += path("M55 216 Q92 133 144 131 Q213 126 257 200 L269 218 Q168 239 55 231Z",GOLD)
    for x in range(75,250,10):
        top=143+int(abs(x-151)*.52)
        b += path(f"M{x} {top} Q{x+4} 190 {x+13} 224","none",WOOD,1.4)
    b += path("M91 221 V193 Q107 179 123 189 V227Z M139 229 V192 Q157 178 175 187 V231Z M194 228 V187 Q213 182 228 198 V224Z",GREEN,INK,2)
    b += path("M36 285 q24 6 49 0 M99 292 q34 5 61-1 M183 284 q32 5 60-1 M254 278 q23 2 42-5","none",BLUE,2.5)
    b += path("M237 242 l49 -57 m-3 4 l15 -13 4 4 -11 17Z",WOOD,INK,2)
    return b

def cloth():
    b = path("M28 47 Q99 34 173 54 Q235 69 286 42 L300 260 Q231 288 161 266 Q101 247 35 279Z",CREAM)
    b += path("M31 63 Q100 48 172 69 Q239 84 288 57 M33 74 Q102 60 172 80 Q238 97 289 69","none",GOLD,4)
    b += path("M35 220 Q98 198 163 220 Q233 243 296 212 L300 260 Q231 288 161 266 Q101 247 35 279Z",GOLD)
    for y in (228,237,249,260):
        b += path(f"M38 {y} Q101 {y-20} 165 {y+1} Q233 {y+24} 298 {y-8}","none",RED if y==237 else CREAM,1.8)
    for x in range(52,280,9):
        b += path(f"M{x} 91 q-3 54 3 104","none",WOOD,.65)
    return b

def lamp():
    b = path("M102 288 Q109 275 127 270 L132 256 H188 L193 270 Q211 275 218 288Z",GOLD)
    b += path("M123 269 H197 M111 282 H209","none",RED,2)
    b += path("M140 257 Q151 240 151 222 Q135 208 151 196 L153 145 H167 L169 196 Q185 208 169 222 Q169 240 180 257Z",GOLD)
    b += path("M146 232 H174 M145 216 H175 M145 201 H175 M150 165 H170","none",RED,2)
    b += path("M93 125 Q104 156 160 158 Q216 156 227 125 Q160 140 93 125Z",GOLD)
    b += path("M100 128 Q159 144 220 128","none",CREAM,3)
    for x,y in ((106,119),(132,124),(160,125),(188,124),(214,119)):
        b += path(f"M{x} {y} q-13 -9 0 -27 q14 17 0 27Z",PINK,RED,1.6)
        b += path(f"M{x} {y-2} q-5 -6 0 -13 q5 8 0 13Z",CREAM,"none",0)
    return b

def kathakali():
    b = path("M61 138 Q57 61 119 41 L160 12 201 41 Q263 61 259 138 L235 160 85 160Z",GOLD)
    for y,rx in ((52,44),(68,67),(85,83),(103,94),(121,99)):
        b += path(f"M{160-rx} {y} Q160 {y-23} {160+rx} {y}","none",RED,3)
        for x in range(160-rx+8,160+rx-4,13):
            b += circle(x,y-3,2.8,CREAM,INK,1)
    b += path("M97 117 Q160 91 223 117 L216 196 Q202 240 160 253 Q118 240 104 196Z",GREEN)
    b += path("M108 162 Q119 139 143 151 M177 151 Q201 139 212 162","none",RED,6)
    b += path("M109 166 Q126 152 145 166 Q128 178 109 166Z M175 166 Q194 152 211 166 Q192 178 175 166Z",CREAM)
    b += circle(128,165,4,INK) + circle(192,165,4,INK)
    b += path("M160 154 l-9 35 10 4 10 -4 M142 209 Q160 201 178 209 Q160 222 142 209Z",RED,INK,2)
    b += path("M102 176 Q91 224 126 245 Q160 270 194 245 Q229 224 218 176 Q240 232 207 258 Q161 291 113 258 Q80 230 102 176Z",PALE)
    for x in (83,237):
        b += circle(x,183,13,GOLD,INK,2) + circle(x,183,6,RED,INK,1)
    return b

def drum():
    b = path("M67 86 Q160 59 254 86 L245 240 Q160 269 75 240Z",WOOD)
    for x in range(78,242,19):
        b += path(f"M{x} 91 l18 145 M{x+18} 91 l-18 145","none",CREAM,2.2)
    b += path("M69 90 Q160 115 253 90 L251 102 Q160 128 70 103Z M75 230 Q160 252 246 230 L245 243 Q160 267 75 242Z",RED)
    b += f'<ellipse cx="160" cy="86" rx="94" ry="23" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>'
    b += f'<ellipse cx="160" cy="86" rx="76" ry="15" fill="none" stroke="{WOOD}" stroke-width="2"/>'
    return b

def tea():
    b = path("M20 255 Q87 205 174 239 Q229 269 303 238 Q248 304 167 288 Q81 266 20 255Z",GREEN)
    b += path("M25 255 Q144 238 291 247 M64 250 l15 -15 M96 249 l17 -18 M217 259 l21 20","none",CREAM,2)
    b += path("M77 218 Q113 200 149 218 L139 246 Q113 256 87 246Z",GOLD)
    b += path("M83 125 Q112 112 142 125 L137 216 Q113 229 88 216Z",CREAM)
    b += path("M88 150 Q113 143 138 150 L134 211 Q113 221 92 211Z",WOOD,INK,1.5)
    b += f'<ellipse cx="112" cy="125" rx="29" ry="8" fill="{PALE}" stroke="{INK}" stroke-width="2"/>'
    b += path("M99 108 q-13 -14 2 -29 M115 105 q-13 -16 2 -33 M130 108 q-8 -10 2 -21","none",WOOD,2)
    b += path("M177 216 Q173 193 193 182 Q211 192 210 216Z",GOLD)
    b += path("M211 216 Q207 192 228 184 Q248 197 245 219Z",GOLD)
    return b

def bus():
    b = path("M27 122 Q28 103 47 99 L263 101 Q283 106 292 128 L299 215 Q290 228 273 231 L42 230 Q25 223 23 209Z",CREAM)
    b += path("M25 175 H295 L299 212 Q290 227 272 228 H42 Q25 221 23 209Z",RED)
    b += path("M25 185 H296 M27 196 H297","none",GOLD,3)
    for x in range(40,254,31):
        b += path(f"M{x} 116 h24 l2 39 h-27Z",BLUE,INK,2)
    b += path("M259 117 l18 6 9 35 -25 -2Z",BLUE)
    for x in (75,253):
        b += circle(x,227,17,INK) + circle(x,227,8,GOLD,INK,2)
    b += path("M39 104 H250","none",GREEN,4)
    return b

def ledger():
    b = path("M58 51 Q145 36 244 57 L269 262 Q157 245 75 274Z",RED)
    b += path("M68 53 Q154 43 235 61 L258 247 Q158 230 83 258Z",CREAM)
    b += path("M91 66 L108 244 M102 89 Q162 79 232 96 M105 111 Q167 100 235 119 M108 134 Q168 123 237 141 M110 157 Q174 147 240 164 M114 181 Q177 170 243 187 M116 205 Q180 195 246 212","none",WOOD,2)
    for x,y in ((127,109),(146,132),(121,155),(161,179)):
        b += path(f"M{x} {y} l5 5 10 -12","none",GREEN,3)
    return b

MOTIFS = {"pookalam":flower,"palm":palm,"houseboat":boat,"kasavu":cloth,
          "nilavilakku":lamp,"kathakali":kathakali,"chenda":drum,"coffee":tea,"bus":bus,"ledger":ledger}

DEFS = '''<defs>
<pattern id="grain" width="71" height="67" patternUnits="userSpaceOnUse">
<path d="M3 9l7 -1 M24 17l3 1 M49 5l8 2 M11 36l6 1 M38 30l9 -1 M57 47l7 1 M21 58l8 -2 M2 63l4 1" stroke="#79583c" stroke-width="1" opacity=".3"/>
<path d="M12 14l6 -1 M34 7l4 2 M58 25l9 -1 M24 40l7 1 M5 50l6 -1 M42 57l8 1" stroke="#fff6df" stroke-width="1.3" opacity=".65"/>
</pattern></defs>'''

def svg(body, w=320, h=320, defs=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{defs}{body}</svg>'

def write(folder, name, data):
    dest = ROOT / folder / (name+".svg")
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(data,encoding="utf-8")

def kasavu_border():
    b = f'<rect width="120" height="14" fill="{GOLD}"/>'
    b += path("M0 2 H120 M0 12 H120","none",RED,1.5)
    for x in range(0,120,10):
        b += path(f"M{x} 7 l5 -4 5 4 -5 4Z",CREAM,WOOD,1)
    return b

def scene(name, label, arrangement):
    b = f'<rect width="500" height="250" fill="{GREEN}"/>'
    b += path("M0 0 H112 L143 32 123 65 151 100 129 147 154 180 130 218 145 250 H0Z",CREAM,"none",0)
    b += path("M359 0 H384 L430 250 H405Z",GOLD,"none",0)
    for y in range(22,245,26):
        b += path(f"M180 {y} q11 -4 22 0 m75 5 q12 -4 24 0 m119 -3 q12 -4 24 0","none",BLUE,1.2)
    for y in range(2,250,7):
        x=359+y*.184
        b += path(f"M{x:.1f} {y} l23 0","none",CREAM,1)
    layouts = {
        "home":[("palm",95,-4,175,-8),("houseboat",160,-12,280,-5),("pookalam",389,135,110,8)],
        "inbox":[("kasavu",210,-29,260,10),("coffee",87,24,213,-9),("chenda",280,75,178,12)],
        "recap":[("kasavu",220,-23,259,-8),("ledger",90,5,225,-8),("pookalam",315,113,140,12)],
        "history":[("kasavu",232,-27,252,7),("ledger",85,6,227,7),("coffee",300,92,170,-10)],
        "coach":[("palm",45,-12,185,-5),("nilavilakku",158,-3,247,3),("pookalam",357,137,113,-7)],
        "settings":[("kasavu",223,-22,258,-7),("kathakali",96,0,235,3),("pookalam",337,118,128,9)]
    }
    for motif,x,y,size,angle in layouts[name]:
        b += place(MOTIFS[motif](),x,y,size,angle)
    b += f'<rect width="500" height="250" fill="url(#grain)" opacity=".65" pointer-events="none"/>'
    return svg(b,500,250,DEFS)

for name,fn in MOTIFS.items():
    write("art",name,svg(fn()))

scenes = {
    "home": ("വീട്",[("palm",424,-30,240,-9),("houseboat",430,120,320,-5),("pookalam",642,250,146,8)]),
    "inbox": ("ചെലവുകൾ",[("kasavu",470,17,290,9),("coffee",445,106,220,-8),("chenda",616,190,160,12)]),
    "recap": ("മാസക്കണക്ക്",[("kasavu",479,12,282,-8),("ledger",443,66,272,-8),("pookalam",630,223,150,12)]),
    "history": ("രേഖകൾ",[("kasavu",495,0,280,7),("ledger",464,54,260,7),("coffee",638,207,145,-10)]),
    "coach": ("ഉപദേശം",[("palm",440,0,230,-5),("nilavilakku",500,76,255,3),("pookalam",649,246,128,-7)]),
    "settings": ("ക്രമീകരണങ്ങൾ",[("kasavu",475,0,285,-7),("kathakali",473,52,264,3),("pookalam",648,246,130,9)])
}
for name,(label,arrangement) in scenes.items():
    write("scenes","scene-"+name,scene(name,label,arrangement))

write("scenes","paper-tile",svg(f'<rect width="71" height="67" fill="url(#grain)" opacity=".3"/>',71,67,DEFS))
write("scenes","kasavu-tile",svg(kasavu_border(),120,14))
fl = path("M12 2 Q16 8 12 12 Q8 8 12 2Z M22 12 Q16 16 12 12 Q16 8 22 12Z M12 22 Q8 16 12 12 Q16 16 12 22Z M2 12 Q8 8 12 12 Q8 16 2 12Z",RED,GOLD,1)
write("scenes","flower-tile",svg(fl,24,24))
write("ui","border-kasavu",svg(kasavu_border(),120,14))
write("ui","border-flowers",svg(fl,24,24))

for category,motif in {"food":"coffee","transport":"bus","shopping":"kasavu","other":"pookalam"}.items():
    b = f'<rect width="600" height="400" fill="{PALE}"/>'
    b += path("M0 0 H600 V16 H0Z M0 384 H600 V400 H0Z",GOLD,"none",0)
    for x in range(0,600,16):
        b += path(f"M{x} 8 l8 -5 8 5 -8 5Z",CREAM,RED,1)
    b += place(MOTIFS[motif](),375,177,208,-7)
    b += f'<rect width="600" height="400" fill="url(#grain)" opacity=".45"/>'
    write("ui","upi-card-"+category,svg(b,600,400,DEFS))

icons = {
    "home":"M2 10 Q7 8 12 3 Q17 8 22 10Z M5 11 V21 H19 V11 M9 21 V14 H15 V21 M3 8 Q12 4 21 8",
    "inbox":"M3 8 L6 4 H18 L21 8 V20 H3Z M3 12 H8 L10 15 H14 L16 12 H21 M7 8 H17",
    "coach":"M6 11 Q7 15 12 15 Q17 15 18 11Z M12 15 V19 M8 21 H16 L14 19 H10Z M12 9 Q9 6 12 3 Q15 6 12 9Z",
    "recap":"M3 21 H21 M5 18 V12 H8 V18Z M10 18 V5 H13 V18Z M15 18 V8 H18 V18Z M4 9 l2 -2",
    "history":"M4 7 H19 V21 H4Z M7 3 H21 V17 M7 11 H16 M7 15 H16 M7 18 H12",
    "settings":"M12 3 L15 5 19 5 19 9 22 12 19 15 19 19 15 19 12 22 9 19 5 19 5 15 2 12 5 9 5 5 9 5Z M12 9 A3 3 0 1 0 12 15 A3 3 0 1 0 12 9",
    "food":"M6 7 Q11 5 16 7 L15 16 Q11 18 7 16Z M4 18 Q11 22 19 18 M9 5 Q7 3 10 2 M13 5 Q11 3 14 2",
    "transport":"M3 7 Q3 4 6 4 H18 Q21 4 21 7 V17 H3Z M3 12 H21 M8 5 V11 M13 5 V11 M6 17 V20 M18 17 V20 M7 15 H8 M16 15 H17",
    "shopping":"M4 8 H20 L19 21 H5Z M8 9 V6 Q12 1 16 6 V9",
    "other":"M12 3 Q16 8 12 12 Q8 8 12 3Z M21 12 Q16 16 12 12 Q16 8 21 12Z M12 21 Q8 16 12 12 Q16 16 12 21Z M3 12 Q8 8 12 12 Q8 16 3 12Z"
}
for name,d in icons.items():
    write("ui","icon-"+name,svg(path(d,"none","#000",1.9),24,24))

write("art","empty-ledger",svg(place(ledger(),12,4,270,-8)+place(flower(),200,192,105,8)))
dashboard = path("M0 0 H360 V270 H0Z",GREEN,"none",0)
dashboard += path("M215 0 H235 L276 270 H255Z",GOLD,"none",0)
dashboard += place(palm(),10,-8,175,-6)+place(boat(),73,14,260,-5)+place(flower(),253,150,105,8)
dashboard += f'<rect width="360" height="270" fill="url(#grain)" opacity=".45"/>'
write("art","dashboard-collage",svg(dashboard,360,270,DEFS))
hero = f'<rect width="640" height="480" fill="{CREAM}"/>'
hero += path("M0 0 H640 V480 H0Z",GREEN,"none",0)
hero += place(cloth(),280,-34,385,-9)+place(palm(),5,-10,275,-8)
hero += place(boat(),120,106,410,-5)+place(flower(),440,271,195,9)
hero += place(tea(),-5,275,180,-8)
hero += f'<rect width="640" height="480" fill="url(#grain)" opacity=".65"/>'
write("art","heritage-collage",svg(hero,640,480,DEFS))

readme = """PocketPilot Kerala art pack
All artwork is original, editable SVG. Scenes are 780 x 420; UPI cards 600 x 400.
Motifs are 320 x 320. Icons are 24 x 24 monochrome masks.
Scenes and cards use embedded paper grain patterns. Borders and tiles repeat in CSS.
Art includes a pookalam, coconut palm, houseboat, kasavu textile, nilavilakku,
kathakali face, chenda, coffee, bus and ledger. Malayalam labels are editable text.
"""
(ROOT/"README.txt").write_text(readme,encoding="utf-8")
with zipfile.ZipFile("outputs/kerala-art-pack.zip","w",zipfile.ZIP_DEFLATED) as z:
    for file in ROOT.rglob("*"):
        if file.is_file():
            z.write(file, file.relative_to(ROOT.parent))
