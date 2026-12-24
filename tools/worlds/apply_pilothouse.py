"""Insert The Pilothouse (Twain's steamboat at the New Orleans levee) into vr.html.

usage: python3 tools/worlds/apply_pilothouse.py vr.html   (after apply_merlin_cave.py)
Uses this bundle build's minified names; re-map them after a rebuild.
"""
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
path = sys.argv[1]
h = open(path, encoding="utf-8").read()
world = open(os.path.join(here, "pilothouse.js"), encoding="utf-8").read().strip()
sound = open(os.path.join(here, "pilothouse_sound.js"), encoding="utf-8").read().strip()
assert "bkMerlin" in h and "bkPilot" not in h


def rep(old, new):
    global h
    n = h.count(old)
    assert n == 1, (n, old[:80])
    h = h.replace(old, new)


rep('var At=i=>document.querySelector(i)', world + '\nvar At=i=>document.querySelector(i)')
rep('merlin:()=>bkMerlin({renderer:It,scene:Tn,books:Ti,atlas:Cs,quality:or})',
    'merlin:()=>bkMerlin({renderer:It,scene:Tn,books:Ti,atlas:Cs,quality:or}),'
    'pilothouse:()=>bkPilot({renderer:It,scene:Tn,books:Ti,atlas:Cs,quality:or})')
rep('function bkGarden(){', sound + '\nfunction bkGarden(){')
rep('if(i==="merlin")return bkCave();', 'if(i==="merlin")return bkCave();if(i==="pilothouse")return bkRiver();')

# the scrying pool in Merlin's Cave becomes the way to the river
old_pool = ('V.say("You lean over the still water. Silver mist turns slowly beneath the surface, and for a moment it shows '
            'a hall of shelves you have never seen\\u2026", 7)')
new_pool = ('V.say("You lean over the still water. The silver mist clears, and you see a wide brown river at dusk, '
            'lamps glowing through fog\\u2026", 4), V.goTo("pilothouse", {color: 7364973, veil: !0, spawnKey: "spawn", scale: 1, '
            'say: "Warm, damp air and the smell of the river. You are in the pilothouse of a steamboat, tied up at the New Orleans '
            'levee. A bell rope hangs by the wheel.", sayFor: 10})')
rep(old_pool, new_pool)

open(path, "w", encoding="utf-8").write(h)
print("ok")
