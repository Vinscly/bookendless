#!/usr/bin/env python3
"""Rabbit Hole: daylight from the opening lights the earthen shaft above the shelves (roadmap #4, step 1).

Problem: above the bookcases (shelf top ~12.2 m) the shaft is bare earth with hanging roots up to the sky opening at 20 m,
but nothing lights it: the lanterns hang at 2-10 m and the spotlight is a narrow beam pointing down. So the whole upper
shaft rendered near-black and the room read as a cylinder of shelves with a hole in the top.

Fix: a small shader step on the two Rabbit Hole earth materials (the shaft wall `E` and the root/gap mesh `R`) adds
cool daylight from the open sky. It is strongest at the rim and fades out (squared smoothstep) by ~11.5 m, just under
the top of the shelves, so nothing at eye level changes. Upward-facing surfaces (root tops, bumps in the earth) catch
more of it than downward-facing ones, so roots and clods read as shapes. No new lights, textures or geometry.

Readable version of the inserted code:

    let bkSky = mt => {
      mt.onBeforeCompile = sh => {
        // vertex: pass world position
        //   vBkW = (modelMatrix * vec4(transformed, 1.)).xyz;
        // fragment, before <opaque_fragment>:
        //   float bkS = smoothstep(h - 8.5, h + .4, vBkW.y); bkS *= bkS;      // 0 below ~11.5 m, 1 at the rim
        //   vec3 bkUp = normalize((viewMatrix * vec4(0,1,0,0)).xyz);
        //   float bkU = .55 + .45 * dot(normal, bkUp);                         // sky sits above
        //   outgoingLight += diffuseColor.rgb * vec3(.78,.86,1.) * (12. * bkS * bkU);
      };
      mt.customProgramCacheKey = () => "bkSkyShaft";
    };
    bkSky(E); bkSky(R);

Usage: python3 tools/patches/rabbit_skylight_shaft.py vr.html   (asserts the target occurs exactly once)
"""
import sys

OLD = 'R=new we({map:g.map,bumpMap:g.bump,bumpScale:4,roughness:.95,color:14337712});u.add(new os(9075354,2759184,.5));'
INS = ('let bkSky=mt=>{mt.onBeforeCompile=sh=>{sh.vertexShader=sh.vertexShader.replace("#include <common>","#include <common>\\nvarying vec3 vBkW;")'
       '.replace("#include <begin_vertex>","#include <begin_vertex>\\nvBkW=(modelMatrix*vec4(transformed,1.)).xyz;");'
       'sh.fragmentShader=sh.fragmentShader.replace("#include <common>","#include <common>\\nvarying vec3 vBkW;")'
       '.replace("#include <opaque_fragment>",`float bkS=smoothstep(${(h-8.5).toFixed(2)},${(h+.4).toFixed(2)},vBkW.y);bkS*=bkS;'
       'vec3 bkUp=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz);float bkU=.55+.45*dot(normal,bkUp);'
       'outgoingLight+=diffuseColor.rgb*vec3(.78,.86,1.)*(12.*bkS*bkU);\\n#include <opaque_fragment>`)};'
       'mt.customProgramCacheKey=()=>"bkSkyShaft"};bkSky(E),bkSky(R);')
NEW = OLD.replace('u.add(new os(', INS + 'u.add(new os(', 1)


def main(path):
    s = open(path, encoding='utf-8').read()
    assert s.count('bkSkyShaft') == 0, 'already patched'
    assert s.count(OLD) == 1, s.count(OLD)
    open(path, 'w', encoding='utf-8').write(s.replace(OLD, NEW))
    print('patched', path)


if __name__ == '__main__':
    main(sys.argv[1])
