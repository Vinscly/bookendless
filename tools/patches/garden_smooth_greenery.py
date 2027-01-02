#!/usr/bin/env python3
"""Garden: softer, leafier greenery instead of faceted low-poly blobs (roadmap #8, step 1).

Before: every tree canopy was a 9x6-segment sphere (visible flat facets and a polygon outline), the grassy mound over
the little door was an icosahedron with flat-shaded triangles (computeVertexNormals on non-indexed geometry), and the
six bushes were smooth but perfectly round 12x8 spheres.

After (no new lights, textures, materials or draw calls; same random sequence, so every tree stays where it was):
- bkLump(): finer spheres (canopies 16x12 on high, 12x9 on low; bushes 20x14 / 14x10), pushed in and out by a smooth
  direction-based noise so each canopy and bush has a lumpy, leaf-cluster outline. Each blob gets its own noise phase.
- bkSmooth(): averages normals across vertices that share a position, so seams, poles and the mound are smooth.
- bkShade(): canopy vertex colours get lighter on top and darker underneath (soft self-shadow) with a faint dapple.
Usage: python3 tools/patches/garden_smooth_greenery.py vr.html  (asserts each target occurs exactly once)
"""
import sys

HELPERS = (
  # smooth normals across coincident vertices (UV seams, poles, non-indexed triangles)
  'function bkSmooth(g){let p=g.attributes.position,q=g.attributes.normal,m=new Map,k=[];'
  'for(let i=0;i<p.count;i++){let h=Math.round(p.getX(i)*1e4)+","+Math.round(p.getY(i)*1e4)+","+Math.round(p.getZ(i)*1e4),a=m.get(h);'
  'a||(a=[0,0,0],m.set(h,a)),a[0]+=q.getX(i),a[1]+=q.getY(i),a[2]+=q.getZ(i),k.push(a)}'
  'for(let i=0;i<p.count;i++){let a=k[i],l=Math.hypot(a[0],a[1],a[2])||1;q.setXYZ(i,a[0]/l,a[1]/l,a[2]/l)}q.needsUpdate=!0;return g}'
  'var bkLs=0;'
  # lumpy outline: radial push by smooth noise of the unit direction (so coincident vertices move together)
  'function bkLump(g,A){let p=g.attributes.position,o=(bkLs+=2.39)*1.7;'
  'for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i),l=Math.hypot(x,y,z)||1,u=x/l,v=y/l,w=z/l,'
  'n=.5*Math.sin(3.1*u+1.9*v+o)*Math.cos(2.7*w-1.3*v+o*.7)+.3*Math.sin(5.3*v+4.1*w+o*1.3)*Math.sin(4.7*u-o)+.2*Math.sin(6.9*u+5.3*w+4.1*v+o*2.1),'
  's=1+A*n-A*.15*Math.max(0,-v);p.setXYZ(i,x*s,y*s,z*s)}'
  'p.needsUpdate=!0,g.computeVertexNormals();return bkSmooth(g)}'
  # canopy tone: sunlit top, shaded underside, faint dapple (uses the normals, so it works after translate)
  'function bkShade(g){let c=g.attributes.color,q=g.attributes.normal,p=g.attributes.position;'
  'for(let i=0;i<c.count;i++){let f=.8+.36*(q.getY(i)*.5+.5)+.07*Math.sin(p.getX(i)*3.7+p.getY(i)*2.9)*Math.sin(p.getZ(i)*3.3-p.getY(i)*1.7);'
  'c.setXYZ(i,c.getX(i)*f,c.getY(i)*f,c.getZ(i)*f)}return g}'
)

EDITS = [
  # canopies (helpers are declared here, at the top level of the Garden builder)
  ('let m=[];for(let K=0;K<(n?14:24);K++)',
   HELPERS + 'let m=[];for(let K=0;K<(n?14:24);K++)'),
  ('for(let Xe=0;Xe<4;Xe++)m.push(gn(Ji(2.6*D*(.7+s()*.4),9,6).translate(le+(s()-.5)*2.4*D,6.2*D+s()*2.2*D,Te+(s()-.5)*2.4*D),new De(4094516).offsetHSL((s()-.5)*.05,0,(s()-.5)*.1)))}}',
   'for(let Xe=0;Xe<4;Xe++)m.push(bkShade(gn(bkLump(Ji(2.6*D*(.7+s()*.4),n?14:20,n?10:15),.16).translate(le+(s()-.5)*2.4*D,6.2*D+s()*2.2*D,Te+(s()-.5)*2.4*D),new De(4094516).offsetHSL((s()-.5)*.05,0,(s()-.5)*.1))))}}'),
  # bushes by the door
  ('[4,-4,.8]].forEach(([K,j,ie])=>{let D=new B(new Pt(ie,12,8),Y);',
   '[4,-4,.8]].forEach(([K,j,ie])=>{let D=new B(bkLump(new Pt(ie,n?14:20,n?10:14),.11),Y);'),
  # grassy mound over the little door: smooth instead of flat-shaded triangles
  ('_e.setAttribute("color",new Ue(ze,3)),_e.computeVertexNormals();',
   '_e.setAttribute("color",new Ue(ze,3)),_e.computeVertexNormals(),bkSmooth(_e);'),
]

path = sys.argv[1] if len(sys.argv) > 1 else 'vr.html'
h = open(path, encoding='utf-8').read()
assert 'function bkSmooth(' not in h, 'already applied'
for old, new in EDITS:
    assert h.count(old) == 1, ('not unique', old[:60], h.count(old))
    h = h.replace(old, new)
open(path, 'w', encoding='utf-8').write(h)
print('applied')
