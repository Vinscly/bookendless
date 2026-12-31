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

How it works (all in code, no assets). Dramatic pass the same day (Chris: "dramatic pass now... staying literary"):
- One merged hull mesh, unlit: a spindle lathe tapering to points, the flat platform, two low lens housings (the pilot's cage
  forward, the lantern aft), and a short iron ram at the waterline. A 256x128 canvas texture paints the overlapping plates
  ("like the scales of a large reptile"), lit along each upper edge. About 54 m out, turned well off broadside so the bow
  comes toward you and the whole ship fits in the cave mouth. Its own, lighter mist so it reads dark against the sea mist.
- The electric light: a flare at the lantern housing and a cold blue glow in the water by the stern (two additive sprites),
  pulsing slowly; a ring of surf around the hull at the waterline; a faint brighter break in the mist far behind.
  It rolls and pitches heavily and slowly with the swell. +5 draw calls in all, no lights.
- Walking to the end of the passage (or touching the opening) says what you see, and that Captain Nemo's library is not
  open yet. That is the "coming soon" moment; the portal comes with the library.
- Deliberately not the 1954 film's design (no fins, spine or "alligator" shape).

Usage: python3 tools/patches/merlin_nautilus.py vr.html   (asserts each target occurs exactly once)
"""
import sys

NAUT = r'''
        /* the Nautilus, far out on the swell. Verne (1870): a spindle-shaped iron hull, its plates overlapping "like the scales of
           a large reptile", a flat platform, the pilot's cage and the lantern housing with lens windows, a ram like a narwhal's
           tusk, and an intense electric light that makes the sea around it glow. Not the 1954 film's design. */
        const naut = new Ye;
        {
            const L2 = 35,
                RH = 4,
                parts = [],
                col = (g, top, bot) => {
                    let p = g.attributes.position,
                        c = [];
                    for (let k = 0; k < p.count; k++) {
                        let t = smst(-1, 2, p.getY(k)),
                            v = bot * (1 - t) + top * t;
                        c.push(v, v, v)
                    }
                    return g.setAttribute("color", new Ue(c, 3)), g
                };
            /* the overlapping iron plates: rows of scales, each lit along its upper edge and shadowed under the next row */
            const scv = document.createElement("canvas");
            scv.width = 256, scv.height = 128;
            {
                const sx = scv.getContext("2d"),
                    rs = St(2020);
                sx.fillStyle = "#151b1f", sx.fillRect(0, 0, 256, 128);
                for (let row = 9; row >= -1; row--)
                    for (let k = -1; k < 9; k++) {
                        let cx = k * 32 + (row & 1 ? 16 : 0),
                            cy = row * 14,
                            v = 30 + rs() * 22;
                        for (const o of [-256, 0, 256]) {
                            sx.beginPath(), sx.ellipse(cx + o, cy, 17, 15, 0, 0, Math.PI), sx.closePath();
                            let gr = sx.createLinearGradient(0, cy, 0, cy + 15);
                            gr.addColorStop(0, `rgb(${v * 1.9 | 0},${v * 2.05 | 0},${v * 2.15 | 0})`), gr.addColorStop(.35, `rgb(${v * 1.25 | 0},${v * 1.35 | 0},${v * 1.45 | 0})`), gr.addColorStop(1, `rgb(${v * .55 | 0},${v * .6 | 0},${v * .66 | 0})`), sx.fillStyle = gr, sx.fill(), sx.strokeStyle = "rgba(4,6,8,.85)", sx.lineWidth = 1.6, sx.stroke()
                        }
                    }
            }
            const scTx = new Dt(scv);
            scTx.colorSpace = mt, scTx.wrapS = scTx.wrapT = zi, scTx.anisotropy = 4;
            {
                let NX = low ? 48 : 72,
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
                        pos.push(x * L2, Math.sin(a) * r - 2.45, Math.cos(a) * r), uvA.push(k / NX * 22, j / NR * 5), cl.push(0, 0, 0)
                    }
                }
                parts.push(col(mkGeo(pos, uvA, cl, grid(NX, NR)), 1, .35))
            }
            let bx = (w, h, d, x, y, z, top, bot) => {
                let g = new Qe(w, h, d).toNonIndexed();
                return g.translate(x, y, z), parts.push(col(g, top, bot)), g
            };
            bx(24, .3, 2.2, -1, 1.62, 0, .9, .5);
            /* low housings with lens windows: the pilot's cage forward, the lantern aft */
            for (const [x, sxx] of [[13, 1.5], [-11, 1.3]]) {
                let g = new Pt(1, low ? 10 : 14, low ? 6 : 8, 0, Math.PI * 2, 0, Math.PI / 2).toNonIndexed();
                g.scale(sxx, .62, 1), g.translate(x, 1.76, 0), parts.push(col(g, 1, .6))
            }
            /* the ram: a long iron tusk at the waterline */
            {
                let g = new $e(.03, .5, 6, 10).toNonIndexed();
                g.attributes.uv.array.fill(.5), g.rotateZ(-Math.PI / 2 + .04), g.translate(31.5, -.05, 0), parts.push(col(g, .8, .45))
            }
            const nM = new pt({
                map: scTx,
                vertexColors: !0,
                side: Mt
            });
            nM.onBeforeCompile = ch => {
                ch.uniforms.bkMist = {
                    value: MIST
                }, ch.fragmentShader = ch.fragmentShader.replace("#include <common>", "#include <common>\nuniform vec3 bkMist;").replace("#include <fog_fragment>", "#ifdef USE_FOG\ngl_FragColor.rgb=mix(gl_FragColor.rgb,bkMist,.97*(1.-exp(-.000048*vFogDepth*vFogDepth)));\n#endif")
            }, nM.customProgramCacheKey = () => "bkNautMist";
            const hull = new B(Xi(parts.map(g => {
                g.index && (g = g.toNonIndexed());
                for (let a of Object.keys(g.attributes)) a !== "position" && a !== "normal" && a !== "uv" && a !== "color" && g.deleteAttribute(a);
                return g.attributes.normal || g.computeVertexNormals(), g
            }), !1), nM);
            hull.renderOrder = 8, naut.add(hull);
            /* the electric light: a lantern flare, and the sea glowing around the hull */
            const add = (c0, c1, op) => ({
                    map: Kn(c0, c1),
                    blending: en,
                    depthWrite: !1,
                    transparent: !0,
                    opacity: op,
                    fog: !1
                }),
                flare = new Bn(new Hn(add("rgba(240,252,255,1)", "rgba(150,215,250,.4)", .9))),
                seaGlow = new Bn(new Hn(add("rgba(170,235,255,1)", "rgba(60,170,230,.42)", .75))),
                foamC = document.createElement("canvas");
            flare.scale.set(11, 4.5, 1), seaGlow.scale.set(15, 3.6, 1);
            foamC.width = foamC.height = 128;
            {
                const fx2 = foamC.getContext("2d"),
                    gr = fx2.createRadialGradient(64, 64, 0, 64, 64, 64);
                gr.addColorStop(0, "rgba(255,255,255,0)"), gr.addColorStop(.66, "rgba(255,255,255,0)"), gr.addColorStop(.74, "rgba(244,249,250,.95)"), gr.addColorStop(.86, "rgba(244,249,250,.4)"), gr.addColorStop(1, "rgba(255,255,255,0)"), fx2.fillStyle = gr, fx2.fillRect(0, 0, 128, 128)
            }
            const foamT = new Dt(foamC),
                hullFoam = new B(new dn(1, 48).rotateX(-Math.PI / 2), mistFog(new pt({
                    map: foamT,
                    transparent: !0,
                    depthWrite: !1,
                    opacity: .8
                })));
            hullFoam.scale.set(L2 + 4, 1, 4.8);
            /* a brighter break in the mist far behind, so the ship stands dark against it */
            const brk = new Bn(new Hn({
                map: Kn("rgba(250,248,240,.5)", "rgba(236,240,244,.22)"),
                depthWrite: !1,
                transparent: !0,
                opacity: .85,
                fog: !1
            }));
            brk.scale.set(330, 110, 1), naut.userData = {
                flare,
                seaGlow,
                hullFoam,
                brk
            }
        }
        {
            const P = W(-9, 54, SEA),
                B2 = W(-14, 290, SEA + 22),
                u = naut.userData;
            naut.position.set(P[0], P[1], P[2]), naut.rotation.y = Math.atan2(-rz, rx) - .72, root.add(naut), naut.updateMatrixWorld(!0);
            const M0 = W(0, 0, SEA),
                fp = naut.localToWorld(new b(-11, 0, 0)),
                tw = new b(M0[0] - fp.x, 0, M0[2] - fp.z).normalize(),
                cp = naut.localToWorld(new b(-19, 0, 0));
            u.flare.position.set(fp.x + tw.x * 3.5, SEA + 2, fp.z + tw.z * 3.5), u.seaGlow.position.set(cp.x + (M0[0] - cp.x) * .5, SEA + .35, cp.z + (M0[2] - cp.z) * .5), u.hullFoam.position.set(P[0], SEA + .18, P[2]), u.hullFoam.rotation.y = naut.rotation.y, u.brk.position.set(B2[0], B2[1], B2[2]), u.brk.renderOrder = 11, root.add(u.flare, u.seaGlow, u.hullFoam, u.brk)
        }
        let NY0 = naut.rotation.y;
        seaUpd = tm => {'''

OLD_UPD = '''        seaUpd = tm => {
            seaU.uT.value = tm, foamTx.offset.x = tm * .012, foamM.opacity = .55 + .22 * Math.sin(tm * .55)
        }'''
NEW_UPD = NAUT + '''
            seaU.uT.value = tm, foamTx.offset.x = tm * .012, foamM.opacity = .55 + .22 * Math.sin(tm * .55);
            naut.position.y = SEA + .3 * Math.sin(tm * .3), naut.rotation.z = .02 * Math.sin(tm * .23 + 1), naut.rotation.x = .025 * Math.sin(tm * .33), naut.rotation.y = NY0;
            let nu = naut.userData,
                pl = .8 + .14 * Math.sin(tm * .5) + .06 * Math.sin(tm * 1.3);
            nu.flare.material.opacity = .9 * pl, nu.seaGlow.material.opacity = pl, nu.hullFoam.material.opacity = .62 + .2 * Math.sin(tm * .6 + 1)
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
