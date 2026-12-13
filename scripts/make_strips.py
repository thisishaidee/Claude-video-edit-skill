#!/usr/bin/env python3
"""Build a labelled contact sheet of frames every STEP seconds starting at START.
Usage: make_strips.py VIDEO START [COUNT=20] [STEP=0.1] [OUT=strip.jpg]
Default = 20 frames at 0.1s (a 2s window), 5 columns x 4 rows. Env COLS/W/H override the grid.
Use around each cut/transition."""
import subprocess, sys, tempfile, os
from PIL import Image, ImageDraw, ImageFont
v = sys.argv[1]; t0 = float(sys.argv[2])
n = int(sys.argv[3]) if len(sys.argv) > 3 else 20
step = float(sys.argv[4]) if len(sys.argv) > 4 else 0.1
out = sys.argv[5] if len(sys.argv) > 5 else 'strip.jpg'
cols = int(os.environ.get('COLS',5)); rows = (n + cols - 1) // cols; w, h = int(os.environ.get('W',384)), int(os.environ.get('H',216))
sheet = Image.new('RGB', (cols * w, rows * h)); font = ImageFont.load_default(size=22)
tmp = tempfile.mkdtemp()
for i in range(n):
    t = t0 + i * step; f = os.path.join(tmp, f'{i}.jpg')
    subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',v,'-frames:v','1','-vf',f'scale={w}:{h}','-q:v','4',f],check=False)
    if not os.path.exists(f): continue
    im = Image.open(f); d = ImageDraw.Draw(im)
    d.rectangle([0,0,100,26],fill=(0,0,0)); d.text((4,2),f'{t:.1f}s',fill=(255,255,0),font=font)
    sheet.paste(im, ((i % cols) * w, (i // cols) * h))
sheet.save(out, quality=85); print(out)
