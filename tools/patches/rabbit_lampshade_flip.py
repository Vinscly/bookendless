#!/usr/bin/env python3
"""Rabbit Hole: the table lamp's shade was upside down (spotted by Chris's wife, 2026-12-29).

The shade is a lathe profile that ran from radius 0.06 m at y 0.20 to radius 0.17 m at y 0.40: narrow at the
bottom, wide at the top, like a funnel. A lampshade is the other way round.

Fix: the shade mesh is turned over about its own middle (rotation.x = PI, position.y = 0.60, so it still spans
y 0.20-0.40): now wide at the bottom, narrow at the top. Rotating, rather than rewriting the profile, keeps the
linen texture, seams, trim and the glow (brightest where the shade passes closest to the bulb) exactly as they
were. Bulb, halo, light, base, and the lamp's position are unchanged.

Usage: python3 tools/patches/rabbit_lampshade_flip.py vr.html   (asserts the target occurs exactly once)
"""
import sys

OLD = 'let r=new B(cs([[.06,.2],[.1,.26],[.15,.36],[.17,.4],[.166,.405],[.145,.36],[.095,.27],[.055,.21]],28),s);e.add(r);'
NEW = 'let r=new B(cs([[.06,.2],[.1,.26],[.15,.36],[.17,.4],[.166,.405],[.145,.36],[.095,.27],[.055,.21]],28),s);r.rotation.x=Math.PI,r.position.y=.6;e.add(r);'


def main(path):
    s = open(path, encoding='utf-8').read()
    assert s.count(NEW) == 0, 'already patched'
    assert s.count(OLD) == 1, s.count(OLD)
    open(path, 'w', encoding='utf-8').write(s.replace(OLD, NEW))
    print('patched', path)


if __name__ == '__main__':
    main(sys.argv[1])
