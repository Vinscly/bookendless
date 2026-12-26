#!/usr/bin/env python3
"""Hobbit Round Room: the open round door no longer whisks you away on one accidental tap.

Sofi's first play (2026-12-25): she bumped the door in the Round Room and was sent straight back to the Rabbit Hole.
Cause: the door's invisible touch box was 1.7 x 1.7 x 0.7 m, reaching the floor and ~0.65 m into the room, so pointing at
the floor near the door (to move) or reaching for the door counted as "use", and one use left the room.
Fix: (1) the first tap only says the door is open and to tap again; a second tap within 6 s steps out (same as the Garden
door's two-tap behaviour). (2) the touch box is trimmed to the doorway: 1.4 x 1.3 x 0.3 m, starting ~0.3 m above the floor.
Destination unchanged (Rabbit Hole). Usage: python3 tools/patches/hobbit_door_confirm.py vr.html
"""
import sys
OLD = ('Is=[{mesh:jt(new Qe(1.7,1.7,.7),Vn.x,Vn.y,Vn.z,y+Math.PI),type:"use",use(oe){if(oe.small){oe.say("The round door is far too big and heavy for you at this size.",4);return}'
       'oe.say("You step out into the sunshine\\u2026",3)')
NEW = ('Is=[{mesh:jt(new Qe(1.4,1.3,.3),Vn.x,Vn.y+.15,Vn.z,y+Math.PI),type:"use",use(oe){if(oe.small){oe.say("The round door is far too big and heavy for you at this size.",4);return}'
       '{let bkN=performance.now();if(!this.bkAt||bkN-this.bkAt>6e3){this.bkAt=bkN,oe.say("The round door stands open to the sunshine. Tap it again to step outside.",4);return}this.bkAt=0}'
       'oe.say("You step out into the sunshine\\u2026",3)')
src = open(sys.argv[1] if len(sys.argv) > 1 else 'vr.html', encoding='utf-8').read()
assert 'bkAt' not in src, 'already applied'
assert src.count(OLD) == 1, src.count(OLD)
src = src.replace(OLD, NEW)
open(sys.argv[1] if len(sys.argv) > 1 else 'vr.html', 'w', encoding='utf-8').write(src)
print('applied')
