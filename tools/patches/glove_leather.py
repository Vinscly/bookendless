#!/usr/bin/env python3
"""Controller hands: darker, less saturated leather with visible double stitching (Chris's pick, option 1, 2026-12-25).

Adi's Quest screenshot (Pilothouse): the gloves read as smooth orange plastic. The old leather (#7a5236) was a
saturated mid-brown that warm lamp/dusk light pushed to orange, and its grain (7% alpha) and thin light stitches vanished
at Quest resolution. Shapes are unchanged; only the shared glove texture (gM) and material (_a) change.
Note: tracked (hand-tracking) hands share this material, so they get the same leather.
Usage: python3 tools/patches/glove_leather.py vr.html  (asserts each target occurs exactly once)
"""
import sys

OLD_TEX_START = 'function gM(i){'
OLD_TEX_END = 'function rp(i)'
NEW_TEX = ('function gM(i){let t=document.createElement("canvas");t.width=t.height=256;let n=t.getContext("2d");'
  'n.fillStyle=i?"#808080":"#3e2e23",n.fillRect(0,0,256,256);let s=i?7:3,r=()=>(s=s*16807%2147483647,s/2147483647);'
  # broad mottling (colour only)
  'if(!i)for(let o=0;o<90;o++)n.globalAlpha=.05+r()*.06,n.fillStyle=r()<.55?"#22170f":"#5e4838",n.beginPath(),n.ellipse(r()*256,r()*256,10+r()*30,6+r()*18,r()*3,0,7),n.fill();'
  # pebbled grain
  'for(let o=0;o<3200;o++){let a=r()*256,l=r()*256,c=.8+r()*1.5;n.globalAlpha=i?.3:.13,n.fillStyle=r()<.55?i?"#000":"#1a110b":i?"#fff":"#6a5240",n.beginPath(),n.arc(a,l,c,0,7),n.fill()}'
  # two seams running along each finger/palm: a sunken groove with a row of raised thread on each side
  'n.lineCap="round";for(let o of[256*.25,256*.75]){n.globalAlpha=i?.75:.6,n.strokeStyle=i?"#000":"#23170f",n.lineWidth=i?4:5,n.beginPath(),n.moveTo(o,0),n.lineTo(o,256),n.stroke();'
  'n.globalAlpha=i?.7:.95,n.strokeStyle=i?"#fff":"#d9c29c",n.lineWidth=2.4;for(let e of[-6,6])for(let a=0;a<14;a++){let l=a*18.3+(e>0?9:0);n.beginPath(),n.moveTo(o+e-1,l),n.lineTo(o+e+1,l+10),n.stroke()}}'
  'n.globalAlpha=1;return t}')

OLD_MAT = 'function _a(){return mu||(mu=new we({map:rp(!1),bumpMap:rp(!0),bumpScale:.35,roughness:.82,metalness:0,envMapIntensity:.28,color:16777215})),mu}'
NEW_MAT = 'function _a(){return mu||(mu=new we({map:rp(!1),bumpMap:rp(!0),bumpScale:.6,roughness:.88,metalness:0,envMapIntensity:.18,color:16777215})),mu}'

path = sys.argv[1] if len(sys.argv) > 1 else 'vr.html'
h = open(path, encoding='utf-8').read()
assert '#3e2e23' not in h, 'already applied'
assert h.count(OLD_TEX_START) == 1 and h.count(OLD_MAT) == 1
a = h.index(OLD_TEX_START); b = h.index(OLD_TEX_END, a)
h = h[:a] + NEW_TEX + h[b:]
h = h.replace(OLD_MAT, NEW_MAT)
open(path, 'w', encoding='utf-8').write(h)
print('applied')
