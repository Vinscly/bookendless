#!/usr/bin/env python3
"""Gothic Library: quieter background air (Chris, Quest, 2026-12-26: "a bit too loud").

The constant bed is band-passed noise at 260 Hz whose level drifts slowly (0.09 Hz LFO).
Before: gain 0.16 +/- 0.09 (peaks 0.25). After: 0.07 +/- 0.04 (peaks 0.11), about 7 dB quieter,
the same level as the cave air in Merlin's Cave. Rat squeaks, bat chirps, scratching and wing sounds unchanged.
Usage: python3 tools/patches/gothic_ambience_quieter.py vr.html   (asserts the target occurs exactly once)
"""
import sys
OLD = 't.type="bandpass",t.frequency.value=260,t.Q.value=.7,n.gain.value=.16,s.frequency.value=.09,r.gain.value=.09'
NEW = 't.type="bandpass",t.frequency.value=260,t.Q.value=.7,n.gain.value=.07,s.frequency.value=.09,r.gain.value=.04'
p = sys.argv[1] if len(sys.argv) > 1 else 'vr.html'
s = open(p, encoding='utf-8').read()
assert s.count(OLD) == 1, f'expected 1 occurrence, found {s.count(OLD)}'
open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); print('applied')
