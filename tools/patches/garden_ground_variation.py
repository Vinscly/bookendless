#!/usr/bin/env python3
"""Garden: break up the visible tiling grid on the lawn and the hill (roadmap #7).

Before: the grass texture Lu() (512x512, shared by the flat lawn, repeat 220x220 over a 160 m disc, and the
hobbit-hole hill, repeat 30x2 / 30x3) painted 40 large light/dark blotches without wrapping them round the
tile edges, so every tile ended in a hard seam. Past the tall grass the lawn read as a dark green
chequerboard of ~1.5 m squares, and the identical tiles lined up to the horizon.

After:
1) The blotches are painted wrapped (each drawn at the 9 tile offsets), so the texture tiles seamlessly.
2) bkGroundVar(material) adds, in the shader, two things the repeating texture cannot:
   - removes the texture's own big blotches (which repeat every ~1.5 m and read as a chequerboard) by dividing
     by a blurred read of the texture (mip 4.5) and multiplying by its overall average, keeping the fine blades;
     WebGL2 only (guarded with __VERSION__; WebGL1 keeps the plain texture);
   - broad colour patches from world-space noise (lusher darker green <-> drier yellow-green, ~5-20 m)
     plus soft non-repeating clumps (~0.5-1.5 m) in place of the removed blotches, so the lawn has
     meadow-like variation into the distance.
   The blotch removal is for the lawn only (the hill keeps its mottled look); the colour patches go on the
   lawn and the two hill pieces. Two extra texture reads and 4 cheap value-noise lookups
   per pixel (sine-free hash, safe at mediump). No new textures, geometry or lights.

Usage: python3 tools/patches/garden_ground_variation.py vr.html   (asserts each target occurs exactly once)
"""
import sys

GROUND_FN = r'''function bkGroundVar(m,f){m.onBeforeCompile=s=>{
s.vertexShader=s.vertexShader.replace("#include <common>","#include <common>\nvarying vec3 vBkW;").replace("#include <worldpos_vertex>","#include <worldpos_vertex>\nvBkW=(modelMatrix*vec4(transformed,1.0)).xyz;");
s.fragmentShader=s.fragmentShader.replace("#include <common>","#include <common>\nvarying vec3 vBkW;\nfloat bkH(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}\nfloat bkVn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(bkH(i),bkH(i+vec2(1,0)),f.x),mix(bkH(i+vec2(0,1)),bkH(i+vec2(1,1)),f.x),f.y);}").replace("#include <map_fragment>","#ifdef USE_MAP\nvec4 bkA=texture2D(map,vMapUv);\n"+(f?"#if __VERSION__>=300\nvec3 bkL=textureLod(map,vMapUv,4.5).rgb,bkG=textureLod(map,vec2(.5),9.).rgb;\nbkA.rgb=clamp(bkA.rgb*bkG/max(bkL,vec3(.02)),0.,1.);\n#endif\n":"")+"vec2 bkP=vBkW.xz+vBkW.y;\nfloat bkN=bkVn(bkP*.05)*.6+bkVn(bkP*.18+3.7)*.4,bkC=bkVn(bkP*.7+7.3)*.6+bkVn(bkP*1.9+1.3)*.4;\nvec3 bkT=mix(vec3(.66,.84,.58),vec3(1.24,1.14,.8),smoothstep(.3,.7,bkN))*(.8+.4*bkC);\ndiffuseColor.rgb*=bkA.rgb*bkT;\n#endif")};
m.customProgramCacheKey=()=>"bkGroundVar"+(f?1:0);return m}'''.replace('\n', '')

EDITS = [
    # 1) define bkGroundVar next to the grass painter Lu() (module scope)
    ('function Lu(){', GROUND_FN + 'function Lu(){'),
    # 2) wrap the big light/dark blotches round the tile edges (removes the seam grid)
    ('l.addColorStop(0,c?"rgba(20,50,14,.35)":"rgba(110,150,50,.3)"),l.addColorStop(1,"rgba(0,0,0,0)"),e.fillStyle=l,e.fillRect(r-a,o-a,a*2,a*2)}',
     'l.addColorStop(0,c?"rgba(20,50,14,.35)":"rgba(110,150,50,.3)"),l.addColorStop(1,"rgba(0,0,0,0)"),e.fillStyle=l;'
     'for(let bh of[-t,0,t])for(let bu of[-n,0,n])e.setTransform(1,0,0,1,bh,bu),e.fillRect(r-a,o-a,a*2,a*2);e.setTransform(1,0,0,1,0,0)}'),
    # 3) the lawn
    ('let g=new B(new dn(160,64),new we({map:p,roughness:1,color:11849626,envMapIntensity:.4}));',
     'let g=new B(new dn(160,64),bkGroundVar(new we({map:p,roughness:1,color:11849626,envMapIntensity:.4}),1));'),
    # 4) the hobbit-hole hill (wall and dome)
    ('let A=K=>new we({map:K,roughness:1,color:13494948,envMapIntensity:.4})',
     'let A=K=>bkGroundVar(new we({map:K,roughness:1,color:13494948,envMapIntensity:.4}))'),
]


def main(path):
    s = open(path, encoding='utf-8').read()
    for old, new in EDITS:
        n = s.count(old)
        assert n == 1, (n, old[:80])
        s = s.replace(old, new)
    open(path, 'w', encoding='utf-8').write(s)
    print('patched', path, len(EDITS), 'edits')


if __name__ == '__main__':
    main(sys.argv[1])
