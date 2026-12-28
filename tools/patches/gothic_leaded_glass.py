#!/usr/bin/env python3
"""Gothic Library: leaded stained glass and coloured moonlight pools on the floor (roadmap #10).

Before: Ap() painted each window (256x640) as a grid of flat, evenly coloured diamonds on black with plain
black lines, a ring of 8 discs at the top and a black cross through it. The floor pools under the windows
were a plain blue-white radial glow (Kn()).

After: Ap() paints a 384x960 leaded window in the medallion style (head mosaic with rosette, pale grisaille
diamond quarries with painted sprigs and some coloured ones, three ruby/blue medallions with gold or green
quatrefoils, border strip, per-piece tint variation, streaky seedy glass, grime, lead cames with trace paint
and highlight, solder joints, iron saddle bars). Overall brightness is kept the same as before (mean
luminance of the canvas ~49 vs ~47). bkGlassPool() makes each floor pool from its own window's picture,
blurred, lifted toward moonlight blue and faded to a soft ellipse, so the light on the floor is faintly
coloured. Readable source: tools/patches/gothic_leaded_glass.js.

Usage: python3 tools/patches/gothic_leaded_glass.py vr.html   (asserts each target occurs exactly once)
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load_js():
    s = open(os.path.join(HERE, 'gothic_leaded_glass.js'), encoding='utf-8').read()
    s = re.sub(r'/\*.*?\*/', '', s, flags=re.S)
    lines = [ln.strip() for ln in s.split('\n')]
    return '\n'.join(ln for ln in lines if ln)


def main(path):
    s = open(path, encoding='utf-8').read()
    # 1) replace the window painter Ap() (and add bkGlassPool next to it)
    start, end_marker = 'function Ap(i=5){', 'return u.colorSpace=mt,u.anisotropy=4,u}function rc('
    assert s.count(start) == 1, 'Ap start'
    a = s.index(start)
    b = s.index(end_marker, a)
    assert b - a < 4000, 'Ap too long?'
    b += len(end_marker) - len('function rc(')
    s = s[:a] + load_js() + s[b:]
    edits = [
        # 2) floor-pool helper takes an optional texture
        ('let U=(V,re,Ee,ge,ne)=>{let Oe=new B(new Bt(Ee,ge),new pt({map:Kn("rgba(150,175,230,.9)","rgba(110,135,200,.22)")',
         'let U=(V,re,Ee,ge,ne,bkM)=>{let Oe=new B(new Bt(Ee,ge),new pt({map:bkM||Kn("rgba(150,175,230,.9)","rgba(110,135,200,.22)")'),
        # 3) end window pool from the end window's own glass
        ('Ie.push(U(0,-9.6,3.4,8.5,.15))', 'Ie.push(U(0,-9.6,3.4,8.5,.15,bkGlassPool(We[0].map.image,0)))'),
        # 4) side window pools from their own glass (ge = +1 right wall, -1 left wall)
        ('Ie.push(U(ge*(h+g-1),ne,1.8,2.4,.13))', 'Ie.push(U(ge*(h+g-1),ne,1.8,2.4,.13,bkGlassPool(Ke.material.map.image,ge)))'),
    ]
    for old, new in edits:
        n = s.count(old)
        assert n == 1, (n, old[:80])
        s = s.replace(old, new)
    open(path, 'w', encoding='utf-8').write(s)
    print('patched', path, 1 + len(edits), 'edits')


if __name__ == '__main__':
    main(sys.argv[1])
