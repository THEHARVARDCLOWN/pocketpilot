import pypdfium2 as pdfium
from PIL import Image, ImageDraw, ImageOps
from pypdf import PdfReader

path = 'outputs/PocketPilot-Expanded-Asset-Guide.pdf'
document = pdfium.PdfDocument(path)
reader = PdfReader(path)
sheet = Image.new('RGB', (1080, 1020), '#d5dbcc')
draw = ImageDraw.Draw(sheet)
for index in range(len(document)):
    image = document[index].render(scale=1.5).to_pil().convert('RGB')
    image.save(f'work/expanded-assets-{index+1}.png')
    thumbnail = ImageOps.contain(image, (350, 485))
    left = (index % 3) * 360 + 5
    top = (index // 3) * 510 + 5
    sheet.paste(thumbnail, (left, top))
    draw.text((left, top+487), f'Page {index+1}', fill='black')
    assert len(reader.pages[index].extract_text()) > 300
assert len(document) == 6
sheet.save('work/expanded-assets-contact.png')
print('Validated 6 pages')
