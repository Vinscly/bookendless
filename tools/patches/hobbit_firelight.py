#!/usr/bin/env python3
"""Round Room fireplace: uneven firelight and glowing embers (roadmap #14).

Before: the fire's point light (orange, intensity 9, range 7 m) pulsed with two fixed sine waves
(9 + 0.9 sin 9t + 0.6 sin 23.1t), a steady, machine-like shimmer of about +/-17%. The firebox floor
under the logs was plain stone, and the hearth stone in front was lit only by the point light.

After:
1) Firelight flicker from smooth 1D value noise (three octaves: slow swells ~0.5 s, mid ~0.2 s and
   fast crackle), sharpened so most of the time the fire burns steady with occasional dips and flare-ups.
   Mean intensity stays ~9 and the range is about 7.2-10.8 (similar to before), so the room's average
   brightness does not change. The light also sways a few centimetres with the flames, so lit edges
   and shadows breathe a little. The surge into the Gothic Library (rt multiplier) is unchanged.
2) An ember bed under the logs: a charcoal-and-coals plane (normal blending, so the bed reads dark with
   glowing coals against the brightly lit firebox floor) plus the same texture flipped and added on top
   (additive), the two pulsing out of step so individual coals seem to brighten and fade. Brightness follows the same flicker and the surge.
3) A soft warm glow on the hearth stone in front of the opening, with a few stray coals near the lip,
   one additive plane, also following the flicker.

Cost: +3 small transparent meshes (+3 draw calls), two canvas textures (256x128 and 256x128) made once
when the Round Room is built. No new lights, shaders, shadows or geometry beyond three quads.

Usage: python3 tools/patches/hobbit_firelight.py vr.html   (asserts each target occurs exactly once)
"""
import sys

HEARTH_FN = r'''function bkHearth(K){
let rnd=St(41),N=t=>{let i=Math.floor(t),f=t-i,h=n=>{let x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};f=f*f*(3-2*f);return h(i)*(1-f)+h(i+1)*f},
fl=t=>{let v=N(t*2.3)*.5+N(t*6.1+17)*.32+N(t*15.7+41)*.18;v=(v-.5)*1.9;return Math.max(-1,Math.min(1,v*Math.abs(v)*1.6+v*.2))},
ember=()=>{let c=ls(256,128),x=c.getContext("2d");x.fillStyle="#140906";x.fillRect(0,0,256,128);for(let k=0;k<400;k++){let v=10+rnd()*28|0;x.fillStyle="rgb("+(v+6)+","+(v*.6|0)+","+(v*.45|0)+")";x.fillRect(rnd()*256,rnd()*128,2+rnd()*6,1+rnd()*4)}
for(let k=0;k<230;k++){let px=8+rnd()*240,py=8+rnd()*112,e=Math.min(px,256-px,py*2,(128-py)*2)/40,r=(3+rnd()*9)*Math.min(1,.45+e),hot=rnd(),g=x.createRadialGradient(px,py,0,px,py,r);
g.addColorStop(0,hot>.75?"rgba(255,190,90,.95)":hot>.35?"rgba(240,96,30,.85)":"rgba(150,34,10,.8)");g.addColorStop(.6,"rgba(110,22,6,.45)");g.addColorStop(1,"rgba(0,0,0,0)");x.fillStyle=g;x.beginPath();x.arc(px,py,r,0,7);x.fill()}
x.globalCompositeOperation="multiply";for(let k=0;k<55;k++){x.strokeStyle="rgba(0,0,0,.75)";x.lineWidth=1+rnd()*1.6;x.beginPath();let a=rnd()*256,b=rnd()*128;x.moveTo(a,b);for(let s=0;s<3;s++)a+=rnd()*22-11,b+=rnd()*14-7,x.lineTo(a,b);x.stroke()}
x.globalCompositeOperation="destination-in";let m=x.createRadialGradient(128,64,20,128,64,128);m.addColorStop(0,"#fff");m.addColorStop(.75,"rgba(255,255,255,.9)");m.addColorStop(1,"rgba(255,255,255,0)");x.setTransform(1,0,0,.5,0,32);x.fillStyle=m;x.fillRect(0,-64,256,256);
let T=new Dt(c);T.colorSpace=mt;return T},
glow=()=>{let c=ls(256,128),x=c.getContext("2d"),g=x.createRadialGradient(128,0,4,128,0,150);g.addColorStop(0,"rgba(255,140,60,.9)");g.addColorStop(.35,"rgba(200,80,30,.4)");g.addColorStop(1,"rgba(0,0,0,0)");x.fillStyle=g;x.fillRect(0,0,256,128);
for(let k=0;k<9;k++){let px=78+rnd()*100,py=2+rnd()*rnd()*40,r=1+rnd()*2.2;x.fillStyle=rnd()<.4?"rgba(255,170,80,.9)":"rgba(200,60,20,.85)";x.beginPath();x.arc(px,py,r,0,7);x.fill()}
let T=new Dt(c);T.colorSpace=mt;return T},
M=(t,o,n)=>new pt({map:t,transparent:!0,blending:n?1:en,depthWrite:!1,opacity:o}),et=ember(),
e1=new B(new Bt(.7,.4).rotateX(-Math.PI/2),M(et,1,1)),e2=new B(new Bt(.7,.4).rotateX(-Math.PI/2).rotateY(Math.PI),M(et,1)),
hg=new B(new Bt(1.3,.55).rotateX(-Math.PI/2),M(glow(),.55));
e1.position.set(0,.043,.26);e2.position.set(.01,.045,.25);hg.position.set(0,.052,.83);e1.renderOrder=e2.renderOrder=hg.renderOrder=2;K.add(e1,e2,hg);
let c1=e1.material.color,c2=e2.material.color,c3=hg.material.color;
return{fl,update(t,rt,L){let f=fl(t);L.intensity=9*(1+.2*f)*rt;L.position.set(N(t*1.7+5)*.05-.025,.6+N(t*2.9+9)*.04-.02,.62);
let s=Math.min(2.2,rt),a=(.62+.22*f+.16*N(t*.9+3))*s,b=(.62+.22*f+.16*N(t*1.1+23))*s;c1.setScalar(.7+a*.6);c2.setScalar(b*.9);c3.setScalar((.8+.25*f)*Math.min(1.8,rt))}}}'''.replace('\n', '')

EDITS = [
    # 1) module-scope helper, next to the other custom Round Room painter
    ('function bkDoorView(', HEARTH_FN + 'function bkDoorView('),
    # 2) build the ember bed and hearth glow inside the fireplace group K, right after the fire light
    ('bi.position.set(0,.6,.62),K.add(bi);', 'bi.position.set(0,.6,.62),K.add(bi);let bkHF=bkHearth(K);'),
    # 3) uneven flicker (replaces the two fixed sines); same surge multiplier rt
    ('bi.intensity=(9+Math.sin(be*9)*.9+Math.sin(be*23.1)*.6)*rt', 'bkHF.update(be,rt,bi)'),
]


def main(path):
    s = open(path, encoding='utf-8').read()
    assert s.count('bkHearth') == 0, 'already patched'
    for old, new in EDITS:
        n = s.count(old)
        assert n == 1, (n, old[:80])
        s = s.replace(old, new)
    open(path, 'w', encoding='utf-8').write(s)
    print('patched', path, len(EDITS), 'edits')


if __name__ == '__main__':
    main(sys.argv[1])
