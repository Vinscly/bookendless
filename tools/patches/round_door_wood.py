#!/usr/bin/env python3
"""Round green door: aged painted wood planks and a tarnished brass knob (roadmap #6).

Before: t_() painted nine flat, very saturated green stripes (rgb up to ~(43,161,80)) with thin dark lines,
plain grey iron bands, no bump or roughness variation, and the knobs used the shared shiny brass material,
so the door read as a flat bright-green plastic disc with a glowing gold ball.
After: bkDoorTex() paints the same nine planks in a deeper, less saturated, slightly uneven green paint with
wood grain and knots showing through, worn and chipped paint (mostly low down, at plank edges and round
the knob) revealing brown wood, grime at the foot, and darker forged-iron bands with rust and nail heads.
It also makes a bump map (plank gaps, grain, raised bands and nails, sunken chips) and a roughness map
(satin paint, dry bare wood, iron), and a small tarnished-brass texture for the two knobs.

Shared by both doors that use gc(): the Garden's round door (seen from outside) and the Round Room's door.
The frame, its studs and the shared brass material used elsewhere are unchanged.
Usage: python3 tools/patches/round_door_wood.py vr.html   (asserts each target occurs exactly once)
"""
import sys

DOOR_TEX_FN = r'''function bkDoorTex(){let W=512,N=9,r=St(8),P=Math.PI*2,mk=w=>{let c=document.createElement("canvas");return c.width=c.height=w,c},
C=mk(W),B=mk(W),R=mk(256),c=C.getContext("2d"),b=B.getContext("2d"),q=R.getContext("2d"),pw=W/N,kx=W*.786,ky=W*.5;
b.fillStyle="#808080",b.fillRect(0,0,W,W),q.fillStyle="#9a9a9a",q.fillRect(0,0,256,256);
let wood=(x,y,w,h)=>{c.fillStyle="#5e4128",c.fillRect(x,y,w,h)};
for(let i=0;i<N;i++){let x=i*pw,h=140+r()*10,s=30+r()*10,l=23+r()*7;c.fillStyle="hsl("+h+","+s+"%,"+l+"%)",c.fillRect(x,0,pw,W);
for(let k=0;k<10;k++){let y=r()*W,hh=30+r()*120;c.fillStyle=r()<.5?"rgba(0,20,8,.10)":"rgba(170,210,170,.06)",c.fillRect(x,y,pw,hh)}
for(let k=0;k<34;k++){let gx=x+2+r()*(pw-4),a=.05+r()*.12,dk=r()<.7,amp=1+r()*3,ph=r()*P;c.strokeStyle=dk?"rgba(10,22,10,"+a+")":"rgba(190,215,180,"+a*.6+")",c.lineWidth=.6+r()*1.2;
b.strokeStyle=dk?"rgba(40,40,40,.35)":"rgba(200,200,200,.25)",b.lineWidth=c.lineWidth;
for(let t of[c,b]){t.beginPath();for(let y=0;y<=W;y+=16)t.lineTo(gx+amp*Math.sin(y/W*5+ph)+amp*.5*Math.sin(y/W*13+ph*2),y);t.stroke()}}
let nk=r()<.55?1:0;for(let k=0;k<nk;k++){let ox=x+pw*(.3+r()*.4),oy=W*(.1+r()*.8),rx=3+r()*4,ry=8+r()*10;for(let j=0;j<5;j++){c.strokeStyle="rgba(20,18,8,"+(.25-j*.04)+")",c.lineWidth=1.2,c.beginPath(),c.ellipse(ox,oy,rx+j*2.4,ry+j*5,0,0,P),c.stroke(),b.strokeStyle="rgba(60,60,60,.4)",b.beginPath(),b.ellipse(ox,oy,rx+j*2.4,ry+j*5,0,0,P),b.stroke()}
c.fillStyle="rgba(30,22,10,.5)",c.beginPath(),c.ellipse(ox,oy,rx,ry,0,0,P),c.fill()}}
let chip=(x,y,s,dark)=>{let n=6+(r()*5|0),pts=[];for(let k=0;k<n;k++){let a=k/n*P,d=s*(.5+r()*.6);pts.push([x+Math.cos(a)*d,y+Math.sin(a)*d*(1.3+r())])}
for(let [t,f] of[[c,dark?"rgba(52,40,28,.8)":"rgba(98,82,62,.88)"],[b,"rgba(70,70,70,.9)"]]){t.fillStyle=f,t.beginPath();for(let p of pts)t.lineTo(p[0],p[1]);t.closePath(),t.fill()}
q.fillStyle="#e0e0e0",q.beginPath();for(let p of pts)q.lineTo(p[0]/2,p[1]/2);q.closePath(),q.fill()};
for(let k=0;k<200;k++){let y=W*(1-Math.pow(r(),2.2)*.55),x=r()*W;chip(x,y,1.5+r()*5*(y/W),r()<.3)}
for(let i=1;i<N;i++)for(let k=0;k<26;k++){let x=i*pw+(r()-.5)*7,y=r()*W;chip(x,y,1+r()*3,!1)}
for(let k=0;k<40;k++){let a=r()*P,d=Math.pow(r(),1.6)*W*.08;chip(kx+Math.cos(a)*d,ky+Math.sin(a)*d,1+r()*2.5,!1)}
let hg=c.createRadialGradient(kx,ky,0,kx,ky,W*.09);hg.addColorStop(0,"rgba(40,30,18,.32)"),hg.addColorStop(1,"rgba(40,30,18,0)"),c.fillStyle=hg,c.fillRect(kx-W*.1,ky-W*.1,W*.2,W*.2);
let gg=c.createLinearGradient(0,W*.7,0,W);gg.addColorStop(0,"rgba(30,24,12,0)"),gg.addColorStop(1,"rgba(30,24,12,.5)"),c.fillStyle=gg,c.fillRect(0,W*.7,W,W*.3);
for(let i=0;i<=N;i++){let x=i*pw;c.fillStyle="rgba(6,10,4,.85)",c.fillRect(x-1.5,0,3,W),c.fillStyle="rgba(170,200,160,.08)",c.fillRect(x+1.5,0,1.5,W),b.fillStyle="#141414",b.fillRect(x-2,0,4,W),q.fillStyle="#c8c8c8",q.fillRect(x/2-1,0,2,256)}
for(let o of[.2,.5,.8]){let y=o*W-14,h=28;c.fillStyle="#24221f",c.fillRect(0,y,W,h);
for(let k=0;k<260;k++){let x=r()*W,yy=y+r()*h,s=1+r()*4;c.fillStyle=r()<.55?"rgba(92,50,28,"+(.1+r()*.2)+")":"rgba(70,66,60,"+(.12+r()*.2)+")",c.beginPath(),c.ellipse(x,yy,s*1.6,s,0,0,P),c.fill()}
c.fillStyle="rgba(200,190,170,.10)",c.fillRect(0,y+1,W,2),c.fillStyle="rgba(0,0,0,.45)",c.fillRect(0,y+h-2,W,3),c.fillRect(0,y+h+1,W,3);
b.fillStyle="#c8c8c8",b.fillRect(0,y,W,h),b.fillStyle="#b0b0b0",b.fillRect(0,y,W,2),b.fillRect(0,y+h-2,W,2),q.fillStyle="#b4b4b4",q.fillRect(0,y/2,256,h/2);
for(let x=20;x<W;x+=52){let yy=o*W;c.fillStyle="#2e2c29",c.beginPath(),c.arc(x,yy,5,0,P),c.fill(),c.fillStyle="rgba(210,200,180,.22)",c.beginPath(),c.arc(x-1.4,yy-1.6,2.2,0,P),c.fill();
let rg=c.createLinearGradient(0,yy,0,yy+40+r()*50);rg.addColorStop(0,"rgba(110,50,20,.35)"),rg.addColorStop(1,"rgba(110,50,20,0)"),c.fillStyle=rg,c.fillRect(x-2.5+(r()-.5)*2,y+h,4+r()*2,40+r()*50);
let bg=b.createRadialGradient(x,yy,0,x,yy,6);bg.addColorStop(0,"#ffffff"),bg.addColorStop(1,"#c8c8c8"),b.fillStyle=bg,b.beginPath(),b.arc(x,yy,6,0,P),b.fill()}}
let t1=new Dt(C);t1.colorSpace=mt,t1.anisotropy=8;let t2=new Dt(B);t2.anisotropy=8;let t3=new Dt(R);
let K=mk(64),k=K.getContext("2d");k.fillStyle="#a8843f",k.fillRect(0,0,64,64);for(let i=0;i<140;i++){let x=r()*64,y=r()*64,s=1+r()*6;k.fillStyle=r()<.7?"rgba(58,40,18,"+(.2+r()*.35)+")":r()<.6?"rgba(212,180,110,.35)":"rgba(70,110,85,.35)",k.beginPath(),k.arc(x,y,s,0,P),k.fill()}
let t4=new Dt(K);t4.colorSpace=mt;return{map:t1,bump:t2,rough:t3,knob:t4}}'''.replace('\n', '')

EDITS = [
    # 1) define the painter right before gc() (same scope; helpers St, Dt, mt as used by t_())
    ('function gc({brass:i,frameMat:e,R:t=.78}){let n=new Ye,s=t_(),',
     DOOR_TEX_FN + 'function gc({brass:i,frameMat:e,R:t=.78}){let n=new Ye,s=bkDoorTex(),'),
    # 2) door leaf material: painted wood map + bump + roughness map (roughness .65 kept as the multiplier base,
    #    envMapIntensity .4 kept so other code/tests that identify the door still match)
    ('let h=new we({map:s,roughness:.65,envMapIntensity:.4})',
     'let h=new we({map:s.map,bumpMap:s.bump,bumpScale:.9,roughnessMap:s.rough,roughness:.65,envMapIntensity:.4})'),
    # 3) the two knobs: their own tarnished-brass material instead of the shared shiny brass
    ('for(let g of[.07,-.07]){let y=new B(new Pt(.05,14,10),i);',
     'let bkKn=new we({map:s.knob,metalness:.85,roughness:.5,envMapIntensity:.7});for(let g of[.07,-.07]){let y=new B(new Pt(.05,14,10),bkKn);'),
]


def main(path):
    src = open(path, encoding='utf-8').read()
    assert 'bkDoorTex' not in src, 'patch already applied'
    for old, new in EDITS:
        c = src.count(old)
        assert c == 1, f'expected 1 occurrence, found {c}: {old[:60]}'
        src = src.replace(old, new)
    open(path, 'w', encoding='utf-8').write(src)
    print('applied', len(EDITS), 'edits')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'vr.html')
