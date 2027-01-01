#!/usr/bin/env python3
"""Gothic Library: hand-dressed stone instead of cartoon-crisp blocks (roadmap #9).

Problem (audit 2026-12-21): the Gothic stone texture (walls, pillars, arches, ribs and the floor flags, all from one
generator, minified name `Su` at the time of writing) drew every course the same height, every block edge as a
hard near-black 2.4 px line, and every face flat, so the walls read like a cartoon grid. The texture also did not
wrap at its left/right edge (a visible seam every repeat).

Fix: the generator is replaced by a new one (same inputs, same outputs, still generated in code, still 512x512):
- course heights vary (0.72x to 1.28x the old height, same number of courses, still tiles vertically);
- block widths vary more (60-200 px) and every course now wraps seamlessly at the texture edge;
- joints are 1.6-3 px wide per block, with noisy, worn edges instead of ruler-straight lines;
- the mortar is a dirty lime grey (darker than the stone, but no longer near-black);
- each block's edge (arris) is rounded over ~5-7 px: it darkens gradually towards the joint, and the bump map
  slopes down into the joint instead of stepping, so light catches the edges softly;
- each block gets its own tone, a slight tint, a gentle light-to-dark gradient across its face and fine pitting;
- the hairline cracks and green damp streaks are kept as they were (now also drawn across the wrap edge).
Average brightness of the stone faces is kept close to the old texture so the room's lighting balance (which Chris
approved) does not shift. No new lights, geometry, materials or draw calls; the texture is still made once at load.

Usage: python3 tools/patches/gothic_stone.py vr.html   (asserts the target occurs exactly once)
"""
import sys

OLD_HEAD = 'function Su(i=61,e=[118,112,104],t={}){let r=t.rows||8,o=512/r,a=St(i),'
OLD_TAIL = 'return{map:Ii(d,{aniso:8}),bump:Ii(p,{srgb:!1,aniso:8})}}'

# Readable; inserted as is (no minification needed). Uses the bundle's helpers: St (seeded random), qi (tiling
# fractal noise, Float32Array), tc (builds colour + bump canvases from per-pixel callbacks), Lr (clamp 0..1),
# Ii (canvas -> repeating texture).
NEW = r'''function Su(i=61,e=[118,112,104],t={}){
const bkN=512,r=t.rows||8,a=St(i),l=qi(bkN,bkN,i,4,4,5,.55),c=qi(bkN,bkN,i+1,24,24,3,.5),q=qi(bkN,bkN,i+2,20,20,3,.5);
let hs=[],hsum=0;for(let y=0;y<r;y++){let v=.72+.56*a();hs.push(v);hsum+=v}
let ys=[0];for(let y=0;y<r;y++)ys.push(ys[y]+hs[y]/hsum*bkN);ys=ys.map(Math.round);ys[r]=bkN;
const rows=[];
for(let y=0;y<r;y++){let s=a()*bkN,xs=[0],w=0;for(;;){let x=60+a()*140;if(w+x>bkN-55){xs.push(bkN);break}w+=x;xs.push(w)}
 let bl=[];for(let j=0;j<xs.length-1;j++)bl.push({x0:xs[j],x1:xs[j+1],k:.8+.36*a(),h:(a()-.5)*.14,g:.1+.18*a(),gx:a()-.5,gy:a()-.5,jw:1.6+a()*1.4});
 rows.push({s,bl})}
const D=new Float32Array(bkN*bkN),U=new Float32Array(bkN*bkN),Vv=new Float32Array(bkN*bkN),Bk=new Array(bkN*bkN);
for(let py=0,v=0;py<bkN;py++){for(;py>=ys[v+1];)v++;const rw=rows[v],y0=ys[v],rh=ys[v+1]-y0,yy=py-y0+.5,dy=Math.min(yy,rh-yy);
 for(let px=0;px<bkN;px++){const xx=((px+.5-rw.s)%bkN+bkN)%bkN;let b=rw.bl[0];for(const o of rw.bl)if(xx>=o.x0&&xx<o.x1){b=o;break}
  const k=py*bkN+px,dx=Math.min(xx-b.x0,b.x1-xx);let d=Math.min(dx,dy);if(dx<6&&dy<6)d=6-Math.hypot(6-dx,6-dy);
  D[k]=d+(q[k]-.5)*3.5-b.jw;U[k]=(xx-b.x0)/(b.x1-b.x0)-.5;Vv[k]=yy/rh-.5;Bk[k]=b}}
const ss=x=>x*x*(3-2*x);
let{c:d,cb:p}=tc(bkN,bkN,l,(y,m,f)=>{const k=f*bkN+m,b=Bk[k],dd=D[k],cc=c[k],qq=q[k];
  let S=1.05*(.6+.55*y)*b.k*(.9+.2*cc)*(1+b.g*(U[k]*b.gx+Vv[k]*b.gy)*2)*(1+(qq-.5)*.16);
  if(c[k]>.78)S*=.88;S*=.74+.26*ss(Lr(dd/5));
  const mo=.27+.14*cc+.05*y,w=ss(Lr(.5-dd/2)),T=S+(mo-S)*w;
  return[e[0]*T*(1+b.h*(1-w))*(1+.04*w),e[1]*T,e[2]*T*(1-b.h*(1-w))*(1-.05*w)]},
 (y,m,f)=>{const k=f*bkN+m,dd=D[k],cc=c[k];return Lr(.06+.06*cc+.5*ss(Lr((dd+1)/7))+.3*cc*(.7+.6*y)*ss(Lr(dd/6+.3))-(cc>.78?.05:0))}),
 g=d.getContext("2d");
for(let y=0;y<18;y++){let m0=a()*512,f0=a()*512,pts=[[m0,f0]];for(let v=0;v<6;v++)m0+=(a()-.5)*14,f0+=4+a()*10,pts.push([m0,f0]);
 g.strokeStyle="rgba(10,8,6,.28)",g.lineWidth=.7;for(const ox of[-512,0,512])for(const oy of[-512,0,512]){g.beginPath();pts.forEach(([x,z],n)=>n?g.lineTo(x+ox,z+oy):g.moveTo(x+ox,z+oy));g.stroke()}}
for(let y=0;y<10;y++){let m=a()*512,f=g.createLinearGradient(m,0,m+6,512);f.addColorStop(0,"rgba(20,24,20,0)"),f.addColorStop(.5,"rgba(20,26,22,.16)"),f.addColorStop(1,"rgba(20,24,20,0)"),g.fillStyle=f,g.fillRect(m,0,6+a()*10,512)}
return{map:Ii(d,{aniso:8}),bump:Ii(p,{srgb:!1,aniso:8})}}'''.replace('\n', '')


def main(path):
    s = open(path, encoding='utf-8').read()
    assert 'const bkN=512,r=t.rows' not in s, 'already patched'
    assert s.count(OLD_HEAD) == 1, s.count(OLD_HEAD)
    i = s.index(OLD_HEAD)
    j = s.index(OLD_TAIL, i) + len(OLD_TAIL)
    assert s.count(s[i:j]) == 1
    open(path, 'w', encoding='utf-8').write(s[:i] + NEW + s[j:])
    print('replaced', j - i, 'chars with', len(NEW))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'vr.html')
