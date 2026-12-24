"""Insert Merlin's Cave into the minified vr.html bundle.

usage: python3 tools/worlds/apply_merlin_cave.py vr.html

Each anchor must occur exactly once. The world code uses this bundle build's minified names
(B = Mesh, we = MeshStandardMaterial, Ec = flat bookcase wall, ...); after a rebuild of the
bundle, re-map those names before re-applying.
"""
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
path = sys.argv[1]
h = open(path, encoding="utf-8").read()
world = open(os.path.join(here, "merlin_cave.js"), encoding="utf-8").read().strip()
sound = open(os.path.join(here, "merlin_cave_sound.js"), encoding="utf-8").read().strip()

assert "bkMerlin" not in h, "already applied"


def rep(old, new):
    global h
    n = h.count(old)
    assert n == 1, (n, old[:80])
    h = h.replace(old, new)


# 1) the world builder, placed after the Gothic Library builder
rep('var At=i=>document.querySelector(i)', world + '\nvar At=i=>document.querySelector(i)')

# 2) register the world
rep('gothic:()=>c0({renderer:It,scene:Tn,books:Ti,atlas:Cs,quality:or})',
    'gothic:()=>c0({renderer:It,scene:Tn,books:Ti,atlas:Cs,quality:or}),'
    'merlin:()=>bkMerlin({renderer:It,scene:Tn,books:Ti,atlas:Cs,quality:or})')

# 3) Gwenn, the cloak in the Gothic Library, becomes the portal
rep('let tt={x:0,z:f-.35,yaw:0}',
    'ct.push({mesh:q(new Qe(.9,1.7,.5),6.92,1.05,6.62),type:"use",use(V){'
    'V.say("You draw the silver cloak around your shoulders. The library fades\\u2026",3),'
    'V.goTo("merlin",{color:8425664,veil:!0,spawnKey:"spawn",scale:1,'
    'say:"Cold air, wet stone, and a blue light from deep inside the hill. Someone has been reading here for a very long time. The cloak hangs on a peg behind you.",sayFor:10})}});'
    'let tt={x:0,z:f-.35,yaw:0}')

# 4) cave ambience
rep('function bkGarden(){', sound + '\nfunction bkGarden(){')
rep('if(i==="garden")return bkGarden();', 'if(i==="garden")return bkGarden();if(i==="merlin")return bkCave();')

open(path, "w", encoding="utf-8").write(h)
print("ok")
