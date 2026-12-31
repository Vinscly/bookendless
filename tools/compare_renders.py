#!/usr/bin/env python3
"""Compare two folders of renders from tools/render_worlds.js (same file names).

Prints, per view: mean brightness before, after, and mean per-pixel difference (0-255).
Rule of thumb from past sessions: <=1.5 is render noise; Garden up to ~5 from moving grass; Rabbit Hole lanterns bob.
usage: python3 tools/compare_renders.py <before_dir> <after_dir>
"""
import glob, os, sys
from PIL import Image, ImageChops, ImageStat

a_dir, b_dir = sys.argv[1:3]
for f in sorted(glob.glob(os.path.join(a_dir, '*.png'))):
    n = os.path.basename(f)
    g = os.path.join(b_dir, n)
    if not os.path.exists(g):
        print(n, 'missing in after'); continue
    a, b = Image.open(f).convert('RGB'), Image.open(g).convert('RGB')
    d = sum(ImageStat.Stat(ImageChops.difference(a, b)).mean) / 3
    la, lb = ImageStat.Stat(a.convert('L')).mean[0], ImageStat.Stat(b.convert('L')).mean[0]
    print(f'{n:28s} {la:6.1f} {lb:6.1f}  diff {d:5.2f}' + ('  <-- changed' if d > 1.5 else ''))
