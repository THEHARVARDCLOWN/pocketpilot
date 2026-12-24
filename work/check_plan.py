import pypdfium2 as pdfium
from PIL import Image, ImageOps, ImageDraw
from pypdf import PdfReader

path = 'outputs/PocketPilot-Product-Plan.pdf'
pdf = pdfium.PdfDocument(path)
reader = PdfReader(path)
thumb_width, thumb_height = 330, 467
sheet = Image.new('RGB', (thumb_width * 5, (thumb_height + 22) * 2), '#d8dcd9')
draw = ImageDraw.Draw(sheet)
for index in range(len(pdf)):
    page = pdf[index]
    bitmap = page.render(scale=1.4)
    image = bitmap.to_pil().convert('RGB')
    image.save(f'work/plan-page-{index + 1}.png')
    image = ImageOps.contain(image, (thumb_width - 12, thumb_height - 8))
    left = (index % 5) * thumb_width + 6
    top = (index // 5) * (thumb_height + 22) + 4
    sheet.paste(image, (left, top))
    draw.text((left, top + thumb_height), f'Page {index + 1}', fill='black')
    assert len(reader.pages[index].extract_text()) > 300
sheet.save('work/plan-contact.png')
print(f'Validated {len(pdf)} pages')
