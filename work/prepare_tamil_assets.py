from pathlib import Path
from PIL import Image, ImageOps

source = Path('source-art/tamil')
destination = Path('outputs/pocketpilot-web/assets/tamil')
destination.mkdir(parents=True, exist_ok=True)

with Image.open(source / '1797800670800.png') as image:
    image = image.convert('RGB')
    image.thumbnail((1200, 1200), Image.Resampling.LANCZOS)
    image.save(destination / 'everyday-pattern.webp', quality=88, method=6)

with Image.open(source / '1797799360531.png') as image:
    image = image.convert('RGB')
    width, height = image.size
    image = image.crop((width*.13, height*.13, width*.87, height*.87))
    image = ImageOps.fit(image, (600, 600), method=Image.Resampling.LANCZOS)
    image.save(destination / 'theme-mark.webp', quality=90, method=6)

with Image.open(source / '1797798584756.png') as image:
    image = image.convert('RGB')
    image.thumbnail((850, 1500), Image.Resampling.LANCZOS)
    image.save(destination / 'heritage-collage.webp', quality=87, method=6)
