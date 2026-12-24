import math
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph
from xml.sax.saxutils import escape

pdfmetrics.registerFont(TTFont('Segoe', 'C:/Windows/Fonts/segoeui.ttf'))
pdfmetrics.registerFont(TTFont('SegoeBold', 'C:/Windows/Fonts/segoeuib.ttf'))
pdfmetrics.registerFont(TTFont('Georgia', 'C:/Windows/Fonts/georgia.ttf'))
pdfmetrics.registerFontFamily('Segoe', normal='Segoe', bold='SegoeBold')
doc = canvas.Canvas('outputs/PocketPilot-Expanded-Asset-Guide.pdf', pagesize=A4)
doc.setTitle('PocketPilot - Expanded Asset Guide')
width, height = A4
ink = HexColor('#19352f')
muted = HexColor('#50655b')
teal = HexColor('#176b58')
paper = HexColor('#f4f2e9')
line = HexColor('#d5dbcc')
white = HexColor('#fffdf6')
gold = HexColor('#e1bc63')
body = ParagraphStyle('body', fontName='Segoe', fontSize=11, leading=16, textColor=ink)
small = ParagraphStyle('small', parent=body, fontSize=9.5, leading=13, textColor=muted)
margin = 42
usable = width - margin * 2

def box(x, top, w, h, fill=white, stroke=None, radius=8):
    doc.setFillColor(fill)
    if stroke:
        doc.setStrokeColor(stroke)
    doc.roundRect(x, height-top-h, w, h, radius, fill=1, stroke=int(stroke is not None))

def text(value, x, top, font='Segoe', size=11, color=ink):
    doc.setFillColor(color)
    doc.setFont(font, size)
    doc.drawString(x, height-top-size, value)

def para(value, x, top, w, style=body):
    block = Paragraph(value, style)
    _, block_height = block.wrap(w, height)
    block.drawOn(doc, x, height-top-block_height)
    return top + block_height

def heading(value, top):
    text(value, margin, top, 'SegoeBold', 15, teal)
    return top + 25

def page(number, title, subtitle):
    doc.setFillColor(paper)
    doc.rect(0, 0, width, height, fill=1, stroke=0)
    doc.setFillColor(teal)
    doc.rect(0, height-8, width, 8, fill=1, stroke=0)
    text('POCKETPILOT  /  DESIGN HANDOFF', margin, 26, 'SegoeBold', 10, teal)
    text(title, margin, 52, 'Georgia', 30)
    para(escape(subtitle), margin, 98, usable, small)
    doc.setStrokeColor(line)
    doc.line(margin, 39, width-margin, 39)
    text('Asset production guide  |  v2.0', margin, height-30, 'Segoe', 9, muted)
    text(f'{number} / 6', width-margin-27, height-30, 'Segoe', 9, muted)

def finish():
    doc.showPage()

def motif(cx, cy, radius, kind, color):
    doc.saveState()
    doc.setStrokeColor(color)
    doc.setLineWidth(1)
    doc.circle(cx, cy, radius, fill=0)
    doc.circle(cx, cy, radius*.88, fill=0)
    for index in range(12):
        doc.saveState()
        doc.translate(cx, cy)
        doc.rotate(index*30)
        path = doc.beginPath()
        path.moveTo(0, 0)
        if kind == 'tamil':
            path.lineTo(-radius*.17, radius*.37)
            path.lineTo(-radius*.17, radius*.63)
            path.lineTo(0, radius*.79)
            path.lineTo(radius*.17, radius*.63)
            path.lineTo(radius*.17, radius*.37)
        else:
            path.curveTo(-radius*.32, radius*.32, -radius*.22, radius*.64, 0, radius*.8)
            path.curveTo(radius*.22, radius*.64, radius*.32, radius*.32, 0, 0)
        path.close()
        doc.drawPath(path)
        doc.restoreState()
    doc.circle(cx, cy, radius*.1, fill=0)
    doc.restoreState()

page(1, 'Asset size reference', 'Master dimensions in pixels. Ratios are width to height.')
rows = [
    ('Theme preview', '4:3', '1200 x 900', 'Dashboard crop for the theme picker.'),
    ('Onboarding art', '4:3', '1200 x 900', 'Illustration only, with room for cropping.'),
    ('Savings motif', '1:1', '512 x 512', 'Vector preferred for progressive drawing.'),
    ('Pattern tile', '1:1', '512 x 512', 'Repeat seamlessly on both axes.'),
    ('Decorative border', '4:1', '1600 x 400', 'Keep corners fixed when stretching.'),
    ('Category icon', '1:1', '24 x 24 dp', 'Vector master; UI size, not raster pixels.'),
    ('App icon art', '1:1', '1024 x 1024', 'Export platform icon layers separately.'),
    ('Swipe card art', '4:5', '800 x 1000', 'Optional art layer; card height is flexible.'),
]
top = 133
columns = [margin, 157, 205, 295]
box(margin, top, usable, 29, HexColor('#dce9d7'), radius=5)
for label, xpos in zip(['Asset', 'Ratio', 'Master / size', 'Use'], columns):
    text(label, xpos+7, top+7, 'SegoeBold', 9.5, ink)
top += 32
for index, row in enumerate(rows):
    box(margin, top, usable, 54, white if index%2 == 0 else HexColor('#e9ede2'), radius=4)
    text(row[0], columns[0]+7, top+16, 'SegoeBold', 10)
    text(row[1], columns[1]+7, top+16, 'Segoe', 10)
    text(row[2], columns[2]+7, top+16, 'Segoe', 10)
    para(escape(row[3]), columns[3]+7, top+9, width-margin-columns[3]-14, small)
    top += 57
top = heading('How to use these sizes', top+13)
para('These are recommended production masters. The interface scales or crops artwork responsively. Keep labels, amounts and buttons in the UI. Export vector art where practical.', margin, top, usable)
finish()

page(2, 'Regional theme direction', 'Proposed visual interpretations for the first two themes.')
themes = [
    ('Tamil Nadu', 'tamil', '#194f41', '#e1bc63', ['#f4f2e9','#194f41','#176b58','#e1bc63'],
     'Kolam-inspired geometric linework. Use angular loops and dot grids at the edges of the dashboard and in the savings motif.'),
    ('Kerala', 'kerala', '#70341f', '#e3b453', ['#f5ede0','#70341f','#94421f','#e3b453'],
     'Mural-inspired botanical borders. Use warm ochre and red-brown fields with fine floral linework. Keep decorative art clear of financial labels.')
]
for index, (label, kind, background, ornament, palette, description) in enumerate(themes):
    top = 132 + index*275
    box(margin, top, usable, 252, white, line)
    box(margin+12, top+12, 160, 155, HexColor(background), radius=7)
    motif(margin+92, height-top-89, 61, kind, HexColor(ornament))
    text(label, margin+187, top+15, 'Georgia', 21)
    para(description, margin+187, top+48, usable-201)
    for swatch, color in enumerate(palette):
        box(margin+14+swatch*39, top+178, 33, 24, HexColor(color), line, radius=4)
        text(color, margin+14+swatch*39, top+205, 'Segoe', 7.5, muted)
    para('Illustrative motif study', margin+187, top+181, usable-201, small)
para('These are original design studies, not reproductions of traditional works. Review regional references with artists. Record sources and licenses. Keep sacred figures away from transactional controls.', margin, 695, usable, small)
finish()

page(3, 'Artwork placement', 'Use these proportions as layout guides. UI elements remain responsive.')
top = 132
for index, (label, ratio, w, h) in enumerate([
    ('Preview / onboarding', '4:3', 104, 78),
    ('Motif / tile / icon', '1:1', 78, 78),
    ('Border', '4:1', 156, 39),
    ('Swipe artwork', '4:5', 64, 80),
]):
    box(margin, top, 180, 106, white, line)
    box(margin+(180-w)/2, top+(106-h)/2, w, h, HexColor('#dce9d7'), teal, 3)
    text(ratio, margin+84-len(ratio)*2, top+46, 'SegoeBold', 12, teal)
    text(label, margin+198, top+13, 'SegoeBold', 15)
    descriptions = [
        'Allow a central 80% safe area for key details. Crop the edges as needed.',
        'Keep the complete motif visible. Tile patterns must meet at opposite edges.',
        'Use a stretchable middle. Preserve the corners and line thickness.',
        'Keep art behind the card content. Let the card grow with larger text.'
    ]
    para(descriptions[index], margin+198, top+37, usable-200, small)
    top += 120
top = heading('Dashboard and inbox', top+2)
para('Place a motif on the balance panel edge and a smaller version beside savings progress. Use subtle borders on swipe cards. Keep amounts, merchant names, category icons and buttons as separate UI elements.', margin, top, usable)
finish()

page(4, 'Export and variants', 'Prepare reusable assets for the web demo and a future Android app.')
top = heading('Vector masters', 130)
top = para('Use SVG for linework, motifs, borders and icons. Set a viewBox matching the master ratio. Keep strokes consistent and avoid embedding text in artwork. Export compatible Android vector assets when the shapes support it.', margin, top, usable) + 18
top = heading('Raster masters', top)
top = para('Use transparent PNG or WebP for detailed illustrations and layered artwork. Retain a high-resolution editable master. Export only the dimensions required by the interface and review edge quality at actual size.', margin, top, usable) + 18
top = heading('Density examples', top)
for label, dimensions in [
    ('24 dp icon', '24 px at 1x, 48 px at 2x, 72 px at 3x'),
    ('160 dp motif', '160 px at 1x, 320 px at 2x, 480 px at 3x'),
    ('300 dp artwork', '300 px at 1x, 600 px at 2x, 900 px at 3x'),
]:
    box(margin, top, usable, 36, white, line, 5)
    text(label, margin+10, top+9, 'SegoeBold', 10)
    text(dimensions, margin+145, top+9, 'Segoe', 10)
    top += 42
top = heading('Motion and cropping', top+15)
para('Animate vector paths or opacity when possible. Keep an unanimated fallback for reduced-motion settings. Test artwork on narrow phones, wide screens and high-density displays. Check transparency on every theme background.', margin, top, usable)
finish()

page(5, 'Generation prompts', 'Copy these briefs into an image-generation tool and review the results.')
prompts = [
    ('Tamil Nadu motif | 1:1', 'Create an original, clean geometric ornament inspired by Tamil kolam linework. Use symmetrical angular loops and a subtle dot grid. Fine warm-gold strokes on a transparent background. Center the full motif with generous margins. No text, numbers, logos or figures. Deliver as a square illustration.'),
    ('Kerala motif | 1:1', 'Create an original botanical ornament inspired by Kerala mural palettes. Use layered floral forms, fine ochre linework and restrained red-brown and green accents. Transparent background, centered full motif, generous margins. No text, logos or sacred figures. Square composition.'),
    ('Theme preview | 4:3', 'Create a 4:3 decorative illustration for a student budgeting app theme preview. Show a cohesive border and a central abstract motif using the selected regional palette. Leave the central area uncluttered. No interface text, amounts, logos or characters. Produce a clean, crisp image.'),
    ('Seamless tile | 1:1', 'Create a square repeating line pattern using the chosen theme motif and palette. Make left and right edges match and top and bottom edges match. Keep contrast low enough for a background treatment. No text or logos. Verify repetition in a 3 by 3 grid after export.')
]
top = 130
for title, prompt in prompts:
    top = heading(title, top)
    top = para(escape(prompt), margin, top, usable) + 19
para('For accurate geometry and seamless edges, refine generated art in a vector editor. Review cultural references and confirm usage rights before shipping.', margin, top+3, usable, small)
finish()

page(6, 'Delivery checklist', 'A reusable package for each regional theme.')
top = heading('Suggested folder structure', 130)
box(margin, top, usable, 139, HexColor('#e9ede2'), line)
for index, entry in enumerate([
    'themes/tamil-nadu/', '  theme.json', '  preview.webp', '  patterns/tile.svg',
    '  motifs/savings.svg', '  borders/header.svg', '  attribution.txt'
]):
    text(entry, margin+14, top+9+index*17, 'SegoeBold' if index == 0 else 'Segoe', 10, ink)
top += 160
top = heading('Theme metadata', top)
top = para('Include the theme ID, version, display name, semantic colors, asset paths, preview path, motion preferences and attribution. Use stable IDs for categories and gestures across themes.', margin, top, usable) + 18
top = heading('Review before delivery', top)
for item in [
    'Check aspect ratios, transparent edges and seamless tiling.',
    'Verify readable text and contrast on every background.',
    'Test theme switching, card gestures and reduced motion.',
    'Confirm licenses and regional review of decorative artwork.',
    'Keep original editable masters alongside final exports.'
]:
    top = para('•  ' + escape(item), margin, top, usable) + 5
top = heading('Reference reading', top+10)
para('<link href="https://ignca.gov.in/ICH/ich_detail/ich00008.pdf" color="#176b58">IGNCA: Kolam inventory</link>  |  <link href="https://www.keralatourism.org/shopping-options/shop-mural-paintings-kerala/8/" color="#176b58">Kerala Tourism: mural paintings</link>', margin, top, usable, small)
finish()
doc.save()
