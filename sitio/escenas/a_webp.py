"""Pasa los renders de Blender a WebP: python3 a_webp.py <carpeta de renders> <carpeta de salida>

Las cámaras «b» y «c» apaisadas (1600 × 1000) salen como <escena>-<cámara>-ancha.webp.
"""
import sys
from pathlib import Path
from PIL import Image

ent, sal = Path(sys.argv[1]), Path(sys.argv[2])
for f in sorted(ent.glob('*-[abc].png')):
    im = Image.open(f).convert('RGB')
    ancha = '-ancha' if f.stem[-1] != 'a' and im.width > im.height else ''
    im.save(sal / f'{f.stem}{ancha}.webp', quality=84, method=6)
    print(f.stem + ancha)
