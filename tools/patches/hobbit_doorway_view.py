#!/usr/bin/env python3
"""Hobbit Round Room: paint a real garden view inside the open round door (roadmap #5).

Before: the open doorway showed the small portrait window texture (sc(), 256x384) squashed into the
circle and brightened 1.3x, so it read as a flat, clipped cream-white disc.
After: a dedicated 512x512 canvas painting (bkDoorView) of a sunny garden seen through the door:
blue-to-gold sky, sun haze and soft clouds, hazy far hills with trees, a flagstone path running away
from the door between flower borders, and a soft shadow ring where the door frame meets the view.
Brightness 1.05 instead of 1.3, so the sky no longer clips to white.

Only the hobbit door disc changes. The window texture sc() and the Garden world are untouched.
Usage: python3 tools/patches/hobbit_doorway_view.py vr.html   (asserts each target occurs exactly once)
"""
import sys

DOOR_VIEW_FN = r'''function bkDoorView(){let W=512,H=512,t=ls(W,H),n=t.getContext("2d"),r=St(27),hz=H*.42,P=Math.PI*2;
let s=n.createLinearGradient(0,0,0,hz);s.addColorStop(0,"#8fb9de"),s.addColorStop(.55,"#c9dde6"),s.addColorStop(1,"#f6e2ac"),n.fillStyle=s,n.fillRect(0,0,W,hz+30);
let g=n.createRadialGradient(W*.7,H*.16,0,W*.7,H*.16,W*.42);g.addColorStop(0,"rgba(255,249,222,.9)"),g.addColorStop(.35,"rgba(255,238,190,.35)"),g.addColorStop(1,"rgba(255,238,190,0)"),n.fillStyle=g,n.fillRect(0,0,W,hz+30);
for(let i=0;i<7;i++){let x=r()*W,y=H*(.06+r()*.2),w=40+r()*70;n.fillStyle="rgba(255,255,255,"+(.25+r()*.25)+")";for(let k=0;k<5;k++){n.beginPath(),n.ellipse(x+(k-2)*w*.32,y+(r()-.5)*8,w*.32,w*.13,0,0,P),n.fill()}}
let hill=(base,amp,f,ph,col)=>{n.fillStyle=col,n.beginPath(),n.moveTo(0,H);for(let x=0;x<=W;x+=8)n.lineTo(x,base-amp*(.6*Math.sin(x/W*f+ph)+.4*Math.sin(x/W*f*2.3+ph*1.7)));n.lineTo(W,H),n.closePath(),n.fill()};
hill(hz-6,16,4,1.2,"#b4c4a6"),hill(hz+2,12,6,4,"#9db986");
let tree=(x,y,s2,c)=>{n.fillStyle=c;for(let k=0;k<5;k++){n.beginPath(),n.arc(x+(r()-.5)*s2*1.2,y-s2*(.5+r()*.7),s2*(.55+r()*.35),0,P),n.fill()}};
for(let i=0;i<14;i++)tree(r()*W,hz+6+r()*8,3+r()*5,"rgba(70,100,70,.8)");
let m=n.createLinearGradient(0,hz+10,0,H);m.addColorStop(0,"#8fb560"),m.addColorStop(.5,"#6a9c48"),m.addColorStop(1,"#3a7030");
hill(hz+14,6,9,2.2,"#86ae58"),n.fillStyle=m,n.beginPath(),n.moveTo(0,H);for(let x=0;x<=W;x+=8)n.lineTo(x,hz+20-4*Math.sin(x/W*11+.7));n.lineTo(W,H),n.fill();
for(let i=0;i<2200;i++){let y=hz+18+Math.pow(r(),.8)*(H-hz-18),q=(y-hz)/(H-hz);n.fillStyle=r()<.5?"rgba(30,70,25,.18)":"rgba(190,220,120,.16)",n.fillRect(r()*W,y,1+q*3,1+q*2)}
for(let i=0;i<5;i++){let x=r()<.5?r()*W*.3:W*.72+r()*W*.28,y=hz+22+r()*14;n.fillStyle="#4f7e3a";for(let k=0;k<6;k++){n.beginPath(),n.ellipse(x+k*7,y-4,9,7,0,0,P),n.fill()}n.fillStyle="rgba(255,255,255,.08)",n.beginPath(),n.ellipse(x+18,y-8,14,3,0,0,P),n.fill()}
let vx=W*.55,vy=hz+22,cx=q=>vx+(W*.48-vx)*q+Math.sin(q*3.4+.3)*W*.07*(1-q),hw=q=>W*.01+W*.21*Math.pow(q,1.1),qy=q=>vy+(H-vy)*q;
n.beginPath();for(let i=0;i<=40;i++){let q=i/40;n.lineTo(cx(q)-hw(q),qy(q))}for(let i=40;i>=0;i--){let q=i/40;n.lineTo(cx(q)+hw(q),qy(q))}n.closePath();
let pg=n.createLinearGradient(0,vy,0,H);pg.addColorStop(0,"#c9b892"),pg.addColorStop(1,"#7d6a50"),n.fillStyle=pg,n.fill();
for(let q=.02;q<1;){let dq=.03+q*.11,q2=Math.min(1,q+dq),k=1+Math.round(hw(q)/(W*.02+q*W*.05)),c=cx(q+dq/2),w=hw(q+dq/2),y0=qy(q),y1=qy(q2),off=r();
for(let j=0;j<k;j++){let u0=(j+off*.5)/k,u1=(j+1-.08+off*.3)/k;if(u1>1)u1=1;let x0=c-w+2*w*u0,x1=c-w+2*w*u1,gap=.6+q*2.5,l=(150+r()*55)|0;
n.fillStyle="rgb("+l+","+(l*.92|0)+","+(l*.76|0)+")",n.beginPath(),n.ellipse((x0+x1)/2,(y0+y1)/2,Math.max(.5,(x1-x0)/2-gap),Math.max(.4,(y1-y0)/2-gap*.6),0,0,P),n.fill();
n.fillStyle="rgba(255,250,230,.12)",n.beginPath(),n.ellipse((x0+x1)/2,(y0+y1)/2-(y1-y0)*.12,Math.max(.4,(x1-x0)/2-gap*1.8),Math.max(.3,(y1-y0)/4),0,0,P),n.fill()}q=q2}
let fl=["#f2a0b8","#f7d35a","#fff4e0","#b9a0e0","#e8605a","#f6b36a"];
for(let i=0;i<1100;i++){let q=Math.pow(r(),.7),y=qy(q),side=r()<.5?-1:1,off=hw(q)*(1.02+r()*1.5)+r()*W*.07*q,x=cx(q)+side*off,sz=(.6+q*5.5)*(.6+r()*.8);if(x<-10||x>W+10)continue;
n.fillStyle="rgba("+(30+r()*35|0)+","+(85+r()*60|0)+","+(30+r()*25|0)+",.92)",n.beginPath(),n.ellipse(x,y,sz*1.3,sz*.8,0,0,P),n.fill();
if(r()<.55){n.fillStyle=fl[r()*fl.length|0],n.beginPath(),n.arc(x+(r()-.5)*sz,y-sz*.5,sz*.45,0,P),n.fill()}}
n.fillStyle="#3e3022",n.fillRect(W*.1,H*.06,W*.035,hz+60-H*.06),n.beginPath(),n.moveTo(W*.1,hz+60),n.quadraticCurveTo(W*.08,hz+70,W*.06,hz+72),n.lineTo(W*.17,hz+72),n.quadraticCurveTo(W*.15,hz+68,W*.135,hz+60),n.fill();
n.fillStyle="rgba(40,60,30,.28)",n.beginPath(),n.ellipse(W*.13,hz+72,W*.13,9,0,0,P),n.fill();
for(let k=0;k<26;k++){let x=W*(-.06+r()*.36),y=H*(-.04+r()*.26),rr=W*(.05+r()*.07),sh=50+r()*45|0;n.fillStyle="rgb("+(sh*.55|0)+","+sh+","+(sh*.45|0)+")",n.beginPath(),n.arc(x,y,rr,0,P),n.fill();n.fillStyle="rgba(210,235,140,.14)",n.beginPath(),n.arc(x+rr*.25,y-rr*.25,rr*.6,0,P),n.fill()}
for(let k=0;k<700;k++){let x=W*(-.08+r()*.42),y=H*(-.08+r()*.34),d=Math.hypot((x-W*.11)/1.4,y-H*.06);if(d>W*.2)continue;n.fillStyle=r()<.5?"rgba(20,45,18,.35)":"rgba(170,210,110,.22)",n.beginPath(),n.ellipse(x,y,2+r()*3,1.2+r()*2,r()*3,0,P),n.fill()}
let v=n.createRadialGradient(W/2,H/2,W*.36,W/2,H/2,W*.5);v.addColorStop(0,"rgba(40,28,16,0)"),v.addColorStop(1,"rgba(40,28,16,.55)"),n.fillStyle=v,n.fillRect(0,0,W,H);
let a=new Dt(t);return a.colorSpace=mt,a}'''.replace('\n', '')

EDITS = [
    # 1) define the painter right before the window texture function (same scope, same helpers)
    ('function sc(){let t=ls(256,384)', DOOR_VIEW_FN + 'function sc(){let t=ls(256,384)'),
    # 2) the hobbit door disc uses it, at normal brightness
    ('let Je=new B(new dn(.78,40),new pt({map:de,color:new De(1.3,1.25,1.15)}));',
     'let Je=new B(new dn(.78,40),new pt({map:bkDoorView(),color:new De(1.05,1.04,1.02)}));'),
]

def main(path):
    src = open(path, encoding='utf-8').read()
    assert 'bkDoorView' not in src, 'patch already applied'
    for old, new in EDITS:
        c = src.count(old)
        assert c == 1, f'expected 1 occurrence, found {c}: {old[:60]}'
        src = src.replace(old, new)
    open(path, 'w', encoding='utf-8').write(src)
    print('applied', len(EDITS), 'edits')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'vr.html')
