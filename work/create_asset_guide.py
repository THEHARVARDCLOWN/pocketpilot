from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.pdfgen import canvas

pdfmetrics.registerFont(TTFont('Segoe', 'C:/Windows/Fonts/segoeui.ttf'))
pdfmetrics.registerFont(TTFont('SegoeBold', 'C:/Windows/Fonts/segoeuib.ttf'))
pdfmetrics.registerFontFamily('Segoe', normal='Segoe', bold='SegoeBold')
output = canvas.Canvas('outputs/PocketPilot-Asset-Size-Guide.pdf', pagesize=A4)
output.setTitle('PocketPilot - Asset Size Guide')
page_width, page_height = A4
ink = colors.HexColor('#18313A')
teal = colors.HexColor('#007C78')
muted = colors.HexColor('#49616A')
style = ParagraphStyle('cell', fontName='Segoe', fontSize=10, leading=14, textColor=ink)
note_style = ParagraphStyle('note', parent=style, fontSize=11, leading=16)

def paragraph(text, x, top, available_width, paragraph_style=note_style):
    block = Paragraph(text, paragraph_style)
    _, block_height = block.wrap(available_width, page_height)
    block.drawOn(output, x, top - block_height)
    return top - block_height

output.setFillColor(colors.HexColor('#F5F3ED'))
output.rect(0, 0, page_width, page_height, fill=1, stroke=0)
output.setFillColor(teal)
output.rect(0, page_height - 8, page_width, 8, fill=1, stroke=0)
output.setFont('SegoeBold', 10)
output.drawString(42, page_height - 42, 'POCKETPILOT  /  DESIGN HANDOFF')
output.setFillColor(ink)
output.setFont('SegoeBold', 29)
output.drawString(42, page_height - 85, 'Asset size guide')
paragraph('Recommended master sizes for Tamil Nadu, Kerala and future themes. Ratios are width to height.', 42, page_height - 100, page_width - 84)

rows = [
    ['Asset', 'Ratio', 'Master size', 'Export notes'],
    ['Theme preview', '4:3', '1200 x 900 px', 'WebP or PNG; show a dashboard crop.'],
    ['Onboarding illustration', '4:3', '1200 x 900 px', 'Keep key art inside the central 80%.'],
    ['Savings motif', '1:1', '512 x 512 px', 'Vector preferred for line animation.'],
    ['Repeating pattern tile', '1:1', '512 x 512 px', 'Match opposite edges for seamless tiling.'],
    ['Decorative border', '4:1', '1600 x 400 px', 'Vector or stretchable center with fixed corners.'],
    ['Category icon', '1:1', '24 x 24 dp display', 'Vector master; consistent stroke weight.'],
    ['App icon artwork', '1:1', '1024 x 1024 px', 'Export Android icon layers and check cropping.'],
    ['Swipe card art', '4:5 starting point', '800 x 1000 px', 'Optional background only; UI height stays flexible.'],
]
table = Table([[Paragraph(value, style) for value in row] for row in rows], colWidths=[112, 76, 109, page_width - 84 - 297])
table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#D8EAE6')),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#EDEEE8')]),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ('LEFTPADDING', (0, 0), (-1, -1), 7),
    ('RIGHTPADDING', (0, 0), (-1, -1), 7),
    ('TOPPADDING', (0, 0), (-1, -1), 7),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
]))
_, table_height = table.wrap(page_width - 84, page_height)
table_top = page_height - 151
table.drawOn(output, 42, table_top - table_height)
cursor = table_top - table_height - 28
output.setFillColor(teal)
output.setFont('SegoeBold', 15)
output.drawString(42, cursor, 'Export rules')
cursor -= 13
cursor = paragraph('Use SVG masters for web and compatible Android vector exports for simple linework. Use transparent WebP or PNG for detailed layered art. Export raster variants for device densities as needed.', 42, cursor, page_width - 84) - 8
cursor = paragraph('Keep text, amounts and controls in the app UI. Preserve legibility and contrast across themes. Include attribution and licensing details with each theme package.', 42, cursor, page_width - 84)
assert cursor > 50
output.setStrokeColor(colors.HexColor('#C8D2D0'))
output.line(42, 39, page_width - 42, 39)
output.setFillColor(muted)
output.setFont('Segoe', 9)
output.drawString(42, 24, 'PocketPilot  |  Asset specifications  |  v1.0')
output.drawRightString(page_width - 42, 24, '1')
output.save()

import pypdfium2 as pdfium
from pypdf import PdfReader

guide_path = 'outputs/PocketPilot-Asset-Size-Guide.pdf'
rendered = pdfium.PdfDocument(guide_path)
assert len(rendered) == 1
assert 'Asset size guide' in PdfReader(guide_path).pages[0].extract_text()
rendered[0].render(scale=1.5).to_pil().save('work/asset-guide-preview.png')
