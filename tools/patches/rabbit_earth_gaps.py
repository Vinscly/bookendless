#!/usr/bin/env python3
"""Rabbit Hole: the earth between the bookcases reads as earth at eye level (roadmap #4, step 2).

Problem: the twelve bookcases stand ~0.28 m apart. Through each gap you should see the bare earth of the burrow
wall (and the roots that hang in it), but the gap sits behind the cases' sides, out of the lanterns' reach, so it
rendered as a near-black strip next to the dark wooden case sides: from eye level the room read as one wooden
cylinder of shelves, not shelves dug into earth.

Fix: the shader step added by rabbit_skylight_shaft.py (on the shaft-wall earth `E` and the root/earth mesh `R`)
gets a second term below the top of the shelves: a soft warm fill, as if lantern light bounced off the books into
the gap, so the soil texture, clods and roots become visible. It is a little cooler and greyer than the firelit
wood, strongest on the upward-facing parts of roots and clods, and fades out by ~11 m (the skylight takes over above).
The earth wall itself is only visible through the gaps below the shelf top, so nothing else changes.
No new lights, textures or geometry; a few shader instructions in the existing program.

Readable version of the inserted GLSL (after the skylight term):

    float bkG = 1. - smoothstep(10.6, 12.1, vBkW.y);           // 1 below ~10.6 m, 0 above the shelf top
    vec3 bkSoil = mix(vec3(dot(diffuseColor.rgb, vec3(.33))), diffuseColor.rgb, .45);  // less saturated than the wood
    outgoingLight += bkSoil * vec3(.96, .88, .76) * (2.2 * bkG * (.75 + .25 * dot(normal, bkUp)));

Usage: python3 tools/patches/rabbit_earth_gaps.py vr.html   (asserts the target occurs exactly once)
"""
import sys

FILL = '2.2'
OLD = 'outgoingLight+=diffuseColor.rgb*vec3(.78,.86,1.)*(12.*bkS*bkU);'
NEW = OLD + ('float bkG=1.-smoothstep(10.6,12.1,vBkW.y);vec3 bkSoil=mix(vec3(dot(diffuseColor.rgb,vec3(.33))),diffuseColor.rgb,.45);'
             'outgoingLight+=bkSoil*vec3(.96,.88,.76)*(' + FILL + '*bkG*(.75+.25*dot(normal,bkUp)));')
KEY_OLD = 'mt.customProgramCacheKey=()=>"bkSkyShaft"'
KEY_NEW = 'mt.customProgramCacheKey=()=>"bkSkyShaft2"'


def main(path, fill=None):
    s = open(path, encoding='utf-8').read()
    assert s.count('bkSoil') == 0, 'already patched'
    assert s.count(OLD) == 1, s.count(OLD)
    assert s.count(KEY_OLD) == 1, s.count(KEY_OLD)
    new = NEW if fill is None else NEW.replace('(' + FILL + '*bkG', '(' + fill + '*bkG')
    open(path, 'w', encoding='utf-8').write(s.replace(OLD, new).replace(KEY_OLD, KEY_NEW))
    print('patched', path)


if __name__ == '__main__':
    main(sys.argv[1], *sys.argv[2:3])
