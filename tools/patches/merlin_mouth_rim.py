#!/usr/bin/env python3
"""Merlin's Cave: a solid rock rim round the sea entrance (Chris's headset feedback, 2026-12-29).

Chris: "Merlin's cave entrance looks like a cardboard cutout. There is an inverted V shape at the top of the
entrance where two panels come together. Also, I can see 'outside' along the edges of the cave entrance."

Cause: the arch round the opening was only the inner ends of the two outside cliff sheets (one per side). They
are single, paper-thin surfaces with daylight baked into their vertex colours, so from inside the cave they read
as a flat black cut-out. The two sheets meet in a step at the top centre (the inverted V), and between the
cut-open end of the cave tunnel and the flat sheets there were slivers where the sky showed through.

Fix: a thick rock rim, built as one grid in the cave's own rock material and merged into the cave's rock mesh
(no extra draw call). Its rings run from deep in the tunnel walls (well outside the tunnel, so its outer edge is
never seen), curve in to a rough lip, and line the opening for about a metre, ending just past the cliff
sheets. The opening (about 1.9 m wide, 1.95 m high, lumpy) is a little smaller than the sheets' arch, so the
sheet edges, the notch at the top and the gaps are all hidden behind real rock. Rock colour, texture, bump and
lighting match the cave walls. Grey daylight "spills" in through the mouth onto the rim, passage walls and floor
(a few shader instructions in the cave rock and floor materials, fading out about 3 m inside; stronger on `low`, where the
passage has no daylight light). A walking limit keeps you from stepping into the rim's sides: you can still walk
to the same spot just inside the mouth.

Usage: python3 tools/patches/merlin_mouth_rim.py vr.html   (asserts each target occurs exactly once)
"""
import sys

RIM = r'''    /* ---- the sea entrance: a solid rock rim round the opening (2026-12-29) ---- */
    {
        const R0 = Rf(TH0) + DEP,
            ux = Math.sin(TH0),
            uz = Math.cos(TH0),
            A = .95,
            Bh = 1.95,
            NC = low ? 40 : 60,
            rows = [[-2.75, 3.6, .5], [-2.25, 2.6, .45], [-1.8, 1.75, .38], [-1.35, 1.05, .3], [-.98, .5, .22], [-.72, .18, .14], [-.52, .04, .1], [-.2, 0, .1], [.12, -.01, .1], [.42, .03, .1], [.55, .45, .2]],
            pos = [],
            uvA = [],
            col = [];
        for (let k = 0; k < rows.length; k++) {
            let [f, gr, amp] = rows[k], arc = 0, px = 0, py = 0;
            for (let j = 0; j <= NC; j++) {
                let s = -.06 + 1.12 * j / NC,
                    c0 = Math.min(1, Math.max(0, s)),
                    ex = -Math.cos(Math.PI * c0),
                    sy = Math.sin(Math.PI * c0),
                    x0 = ex * A,
                    y0 = s < 0 || s > 1 ? -.45 : Bh * Math.pow(sy, .72),
                    nx = s < 0 || s > 1 ? Math.sign(ex) : ex / (A * A),
                    ny = s < 0 || s > 1 ? 0 : sy / (Bh * Bh),
                    nl = Math.hypot(nx, ny) || 1;
                nx /= nl, ny /= nl;
                let X = x0 + nx * gr * (1 + .25 * Math.abs(ex)),
                    Y = y0 + ny * gr,
                    wx = ux * (R0 + f) - uz * X,
                    wz = uz * (R0 + f) + ux * X,
                    d = amp * fbm(wx * .9, Y * .9, wz * .9, 3) + .3 * amp * fbm(wx * 2.7 + 5, Y * 2.7, wz * 2.7, 2),
                    df = (gr > .5 ? .25 + .3 * Math.min(1, gr / 2.5) : .08) * fbm(wx * 1.1 + 2, Y * 1.1, wz * 1.1, 3);
                X += nx * d, Y = Math.max(-.6, Y + ny * d);
                let F = R0 + f + df;
                wx = ux * F - uz * X, wz = uz * F + ux * X;
                j > 0 && (arc += Math.hypot(X - px, Y - py)), px = X, py = Y;
                let c = .62 + .38 * (.5 + .5 * fbm(wx * 1.3 + 9, Y * 1.3, wz * 1.3, 2));
                c *= .7 + .3 * smst(0, .7, Y), c *= 1 - .3 * smst(2.5, 4.5, Y), c *= .9;
                pos.push(wx, Y, wz), uvA.push(arc / 3, (f + gr) / 3), col.push(c, c, c * 1.05)
            }
        }
        pieces.push(mkGeo(pos, uvA, col, grid(rows.length - 1, NC)).toNonIndexed());
        /* grey daylight spilling in through the mouth onto the rim, passage walls and floor (no real light; stronger on low,
           where there is no daylight light in the passage) */
        const spill = m => (m.onBeforeCompile = ch => {
            ch.uniforms.bkSp = {
                value: low ? .8 : .3
            }, ch.uniforms.bkU = {
                value: new pe(ux, uz)
            }, ch.uniforms.bkR0 = {
                value: R0
            }, ch.vertexShader = ch.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vBkW;").replace("#include <worldpos_vertex>", "#include <worldpos_vertex>\nvBkW=(modelMatrix*vec4(transformed,1.0)).xyz;"), ch.fragmentShader = ch.fragmentShader.replace("#include <common>", "#include <common>\nvarying vec3 vBkW;uniform float bkSp,bkR0;uniform vec2 bkU;").replace("#include <emissivemap_fragment>", "#include <emissivemap_fragment>\n{float ax=dot(vBkW.xz,bkU),la=abs(vBkW.z*bkU.x-vBkW.x*bkU.y),t=smoothstep(bkR0-3.4,bkR0+.3,ax)*(1.-smoothstep(1.,3.8,la))*(1.-smoothstep(2.4,4.6,vBkW.y));totalEmissiveRadiance+=diffuseColor.rgb*vec3(.6,.67,.75)*bkSp*t*t;}")
        }, m.customProgramCacheKey = () => "bkSpill", m);
        spill(rockMat), spill(floorMat)
    }
'''

EDITS = [
    # 1) the rim, merged into the cave's rock mesh
    ('    const rockMesh = new B(Xi(pieces.map(g => {', RIM + '    const rockMesh = new B(Xi(pieces.map(g => {'),
    # 2) walking: inside the last metre of the passage, keep within the rim's opening
    ('                lim = Rf(th) + (DEP + .35) * wTh(th) - .85,\n                r = Math.hypot(x, z);\n'
     '            return r > lim && (x *= lim / r, z *= lim / r), [x, z]',
     '                lim = Rf(th) + (DEP + .35) * wTh(th) - .85,\n                r = Math.hypot(x, z);\n'
     '            r > lim && (x *= lim / r, z *= lim / r);\n'
     '            {\n'
     '                let ux = Math.sin(TH0), uz = Math.cos(TH0), ax = x * ux + z * uz, la = z * ux - x * uz, am = Rf(TH0) + DEP - 1.1;\n'
     '                Math.abs(la) > .55 && ax > am && (x = ux * am - uz * la, z = uz * am + ux * la)\n'
     '            }\n'
     '            return [x, z]'),
]


def main(path):
    src = open(path, encoding='utf-8').read()
    assert 'solid rock rim round the opening' not in src, 'patch already applied'
    for old, new in EDITS:
        c = src.count(old)
        assert c == 1, f'expected 1 occurrence, found {c}: {old[:70]!r}'
        src = src.replace(old, new)
    open(path, 'w', encoding='utf-8').write(src)
    print('applied', len(EDITS), 'edits')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'vr.html')
