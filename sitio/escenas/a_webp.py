"""Pasa los renders de Blender a WebP: python3 a_webp.py <carpeta de renders> <carpeta de salida>"""
import sys
from pathlib import Path
from PIL import Image

ent, sal = Path(sys.argv[1]), Path(sys.argv[2])
for e in ('cafeteria', 'tienda', 'reformas', 'taller'):
    for c in 'abc':
        for n in (f'{e}-{c}.png', f'{e}-{c}t.png', f'{e}-t.png'):
            if (ent / n).exists():
                Image.open(ent / n).convert('RGB').save(sal / f'{e}-{c}.webp', quality=84, method=6)
                print(n)
                break
