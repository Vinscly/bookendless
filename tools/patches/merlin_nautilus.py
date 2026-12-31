#!/usr/bin/env python3
"""Merlin's Cave: the Nautilus lies out at sea, seen from the sea entrance (Chris's idea, 2026-12-31, step 1 of 2).

Chris: "What if, out in the sea, visible from Merlin's cave, is a silhouette of the Nautilus. When you step out of the
cave toward Nemo's ship the Librarian is transported to Nemo's undersea library aboard the Nautilus!"
Chris chose: silhouette + "coming soon" moment first, library next; the look based on Verne's own description
(Twenty Thousand Leagues Under the Seas, 1870, public domain), not the 1954 film's design.

What Verne describes (Part 1, ch. 2-3 and 13-14): a long spindle-shaped iron hull, "a very long cylinder with conical
ends", about 70 m long and 8 m across, riding low with only a flat platform showing; the pilot's cage with lens
windows rising from the platform near the bow, the lantern housing toward the stern, a ram (spur) at the bow, and a
bright light glowing from the hull under water.

How it works (all in code, no assets):
- One merged mesh (hull lathe, platform, pilot's cage, lantern housing, spur), dark iron, unlit (vertex-coloured,
  lighter on top), about 100 m out and turned a little away from broadside so its whole length fits in the view from
  the cave mouth. Its own, lighter mist (so it reads as a silhouette through the sea mist, not as a solid model).
- A soft blue-white glow from the lantern near the stern, just under the waterline, pulsing slowly; it rides the swell
  with a gentle roll and pitch. +2 draw calls, no lights, no textures.
- Walking to the end of the passage (or touching the opening) says what you see, and that Captain Nemo's library is not
  open yet. That is the "coming soon" moment; the portal comes with the library.

Usage: python3 tools/patches/merlin_nautilus.py vr.html   (asserts each target occurs exactly once)
"""
import sys

NAUT = r'''
        /* the Nautilus, far out on the swell (Verne's description: spindle hull, platform, pilot's cage, lantern, spur) */
        const naut = new Ye;
        {
            const L2 = 35,
                RH = 4,
                parts = [],
                col = (g, top, bot) => {
                    let p = g.attributes.position,
                        c = [];
                    for (let k = 0; k < p.count; k++) {
                        let t = smst(-1, 2, p.getY(k));
                        c.push(bot * (1 - t) + top * t, (bot * (1 - t) + top * t) * 1.06, (bot * (1 - t) + top * t) * 1.12)
                    }
                    return g.setAttribute("color", new Ue(c, 3)), g
                };
            {
                let NX = low ? 40 : 64,
                    NR = low ? 14 : 20,
                    pos = [],
                    uvA = [],
                    cl = [];
                for (let k = 0; k <= NX; k++) {
                    let x = -1 + 2 * k / NX,
                        e = Math.min(1, (1 - Math.abs(x)) / .42),
                        r = RH * Math.pow(Math.max(e, 0), .62) * (x > 0 ? 1 : .96);
                    for (let j = 0; j <= NR; j++) {
                        let a = Math.PI * (.08 + .84 * j / NR);
                        pos.push(x * L2, Math.sin(a) * r - 2.45, Math.cos(a) * r), uvA.push(k / NX, j / NR), cl.push(0, 0, 0)
                    }
                }
                parts.push(col(mkGeo(pos, uvA, cl, grid(NX, NR)), .085, .03))
            }
            let bx = (w, h, d, x, y, z, top, bot) => {
                let g = new Qe(w, h, d).toNonIndexed();
                return g.translate(x, y, z), parts.push(col(g, top, bot)), g
            };
            bx(24, .3, 2.2, -1, 1.62, 0, .1, .045);
            {
                let g = new Pt(1, low ? 10 : 14, low ? 6 : 8).toNonIndexed();
                g.scale(1.5, 1.05, 1.1), g.translate(13, 1.75, 0), parts.push(col(g, .12, .05));
                let h = new Pt(1, low ? 10 : 14, low ? 6 : 8).toNonIndexed();
                h.scale(1.3, .85, 1.1), h.translate(-11, 1.75, 0), parts.push(col(h, .11, .05))
            }
            {
                let g = new $e(.02, .45, 4, 8).toNonIndexed();
                g.rotateZ(-Math.PI / 2), g.translate(L2 + .9, .1, 0), parts.push(col(g, .07, .035))
            }
            const nM = new pt({
                vertexColors: !0,
                side: Mt
            });
            nM.onBeforeCompile = ch => {
                ch.uniforms.bkMist = {
                    value: MIST
                }, ch.fragmentShader = ch.fragmentShader.replace("#include <common>", "#include <common>\nuniform vec3 bkMist;").replace("#include <fog_fragment>", "#ifdef USE_FOG\ngl_FragColor.rgb=mix(gl_FragColor.rgb,bkMist,.97*(1.-exp(-.000052*vFogDepth*vFogDepth)));\n#endif")
            }, nM.customProgramCacheKey = () => "bkNautMist";
            const hull = new B(Xi(parts.map(g => {
                g.index && (g = g.toNonIndexed());
                for (let a of Object.keys(g.attributes)) a !== "position" && a !== "normal" && a !== "color" && g.deleteAttribute(a);
                return g.attributes.normal || g.computeVertexNormals(), g
            }), !1), nM);
            hull.renderOrder = 8, naut.add(hull);
            const glow = new Bn(new Hn({
                map: Kn("rgba(200,236,255,.95)", "rgba(120,190,230,0)"),
                blending: en,
                depthWrite: !1,
                transparent: !0,
                opacity: .7,
                fog: !1
            }));
            glow.scale.set(20, 5, 1), naut.userData.glow = glow
        }
        {
            const P = W(-4, 64, SEA);
            naut.position.set(P[0], P[1], P[2]), naut.rotation.y = Math.atan2(-rz, rx) - .42, root.add(naut), naut.updateMatrixWorld(!0);
            const gp = naut.localToWorld(new b(-20, 0, 0)),
                M0 = W(0, 0, SEA),
                tw = new b(M0[0] - gp.x, 0, M0[2] - gp.z).normalize();
            naut.userData.glow.position.set(gp.x + tw.x * 6, SEA + .35, gp.z + tw.z * 6), root.add(naut.userData.glow)
        }
        let NY0 = naut.rotation.y;
        seaUpd = tm => {'''

OLD_UPD = '''        seaUpd = tm => {
            seaU.uT.value = tm, foamTx.offset.x = tm * .012, foamM.opacity = .55 + .22 * Math.sin(tm * .55)
        }'''
NEW_UPD = NAUT + '''
            seaU.uT.value = tm, foamTx.offset.x = tm * .012, foamM.opacity = .55 + .22 * Math.sin(tm * .55);
            naut.position.y = SEA + .25 * Math.sin(tm * .37), naut.rotation.z = .012 * Math.sin(tm * .29 + 1), naut.rotation.x = .02 * Math.sin(tm * .41), naut.rotation.y = NY0;
            naut.userData.glow.material.opacity = .75 + .2 * Math.sin(tm * .6) + .06 * Math.sin(tm * 1.7)
        }'''

NEMO = ("Far out in the mist a long, dark shape lies low on the swell, too still for a whale. A pale light glows beneath "
        "the water at one end. The Nautilus. Captain Nemo's library is not open to visitors yet.")

OLD_USE = 'V.say("Cold salt wind on your face. Grey sea and drifting mist, as far as you can see. The waves have been wearing at this rock for longer than anyone has told stories.", 8)'
NEW_USE = 'V.say("Cold salt wind on your face. Grey sea and drifting mist. ' + NEMO.replace('Far out in the mist a', 'Far out, a') + '", 9)'

OLD_CLAMP = '''i.toneMappingExposure = 1.2, i.shadowMap.enabled = !1, hi.setScene("merlin")
        },'''
NEW_CLAMP = '''i.toneMappingExposure = 1.2, i.shadowMap.enabled = !1, hi.setScene("merlin")
        },
        checkExit(P, V) {
            let ux = Math.sin(TH0),
                uz = Math.cos(TH0),
                ax = P.x * ux + P.z * uz,
                la = P.z * ux - P.x * uz,
                am = Rf(TH0) + DEP - 1.1;
            ax > am - .35 && Math.abs(la) < 1 ? nemoSaid || (nemoSaid = !0, V.say("''' + NEMO + '''", 9)) : ax < am - 2.5 && (nemoSaid = !1)
        },'''

OLD_DECL = '    let seaUpd = () => {};'
NEW_DECL = '    let seaUpd = () => {},\n        nemoSaid = !1;'


def main(path):
    src = open(path, encoding='utf-8').read()
    assert 'bkNautMist' not in src, 'patch already applied'
    for old, new in [(OLD_UPD, NEW_UPD), (OLD_USE, NEW_USE), (OLD_CLAMP, NEW_CLAMP), (OLD_DECL, NEW_DECL)]:
        c = src.count(old)
        assert c == 1, f'expected 1 occurrence, found {c}: {old[:70]!r}'
        src = src.replace(old, new)
    open(path, 'w', encoding='utf-8').write(src)
    print('applied 4 edits')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'vr.html')
