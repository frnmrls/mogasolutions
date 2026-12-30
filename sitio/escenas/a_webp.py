"""Pasa los renders de Blender a WebP: python3 a_webp.py <carpeta de renders> <carpeta de salida>

Las cámaras «b» y «c» apaisadas (1600 × 1000) salen como <escena>-<cámara>-ancha.webp
y las verticales (1200 × 1400), como <escena>-<cámara>-alta.webp.
"""
import sys
from pathlib import Path
from PIL import Image

ent, sal = Path(sys.argv[1]), Path(sys.argv[2])
for f in sorted(ent.glob('*-[abc].png')):
    im = Image.open(f).convert('RGB')
    ancha = '' if f.stem[-1] == 'a' or im.width == im.height else '-ancha' if im.width > im.height else '-alta'
    im.save(sal / f'{f.stem}{ancha}.webp', quality=84, method=6)
    print(f.stem + ancha)

# Escenas de los servicios: <servicio>-alta.png y <servicio>-ancha.png, y un recorte cuadrado para las guías
for f in sorted([*ent.glob('*-alta.png'), *ent.glob('*-ancha.png')]):
    im = Image.open(f).convert('RGB')
    im.save(sal / f's-{f.stem}.webp', quality=84, method=6)
    if f.stem.endswith('-alta'):
        k = im.width / 1200; im.crop([int(v * k) for v in (60, 110, 1140, 1190)]).resize((700, 700), Image.LANCZOS).save(sal / f's-{f.stem[:-5]}.webp', quality=82, method=6)
    print(f.stem)
