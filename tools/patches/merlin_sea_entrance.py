#!/usr/bin/env python3
"""Merlin's Cave: a sea entrance. A passage opens through the cave wall onto a rocky shore, cliffs and a misty sea.

Requested by Chris (2026-12-26): "Merlin's cave is on the coast. Can we open an entrance in the cave and have a rocky
shoreline and misty ocean fading into the distance?"

How it works (all in code, no assets):
- The cave shell is pushed outward into a short tunnel at one place in the wall (angle TH0, to your right as you
  arrive), and the far end of that tunnel is cut open. The floor runs out through the tunnel; you can walk to
  within half a metre of the opening (not out onto the shore).
- A rock arch (the inner end of the cliff face) frames the opening, so the cut edge of the cave wall is never seen.
- Outside: a rock platform falling to the sea, grass-topped cliffs curving out to headlands on both sides,
  boulders, sea stacks, surf foam along the rocks, an animated grey sea and an overcast misty sky. Everything
  outside fades into the same mist colour with distance, so the sea melts into the horizon.
- Outside is unlit by real lights (lighting is baked into vertex colours) and is one mesh + sea + sky + foam,
  so the Quest cost is a few draw calls. On `high` only, one soft daylight point light inside the passage.
- Soft surf joins the cave sound.
- The random layout of the cave (rocks, crystals) is kept: rocks that would block the passage are simply not
  added, without changing the random sequence.

Usage: python3 tools/patches/merlin_sea_entrance.py vr.html   (asserts each target occurs exactly once)
"""
import sys

HELPERS = r'''
            return [Math.sin(th) * r, Math.cos(th) * r]
        };
    /* ---- the sea entrance (2026-12-26): where the wall opens into a passage ---- */
    const TH0 = .72,
        DEP = 2.6,
        dTh = th => Math.abs(Math.atan2(Math.sin(th - TH0), Math.cos(th - TH0))),
        wTh = th => 1 - smst(.17, .32, dTh(th)),
        wY = y => 1 - smst(2.6, 3.4, y),
        inMouth = (x, z) => dTh(Math.atan2(x, z)) < .38;
    let seaUpd = () => {};'''

EXTERIOR = r'''root.add(rockMesh);

    /* ---- the sea entrance: a rocky shore, cliffs and a misty sea outside the passage ---- */
    {
        const rnd2 = St(9090),
            R0 = Rf(TH0) + DEP,
            ux = Math.sin(TH0),
            uz = Math.cos(TH0),
            rx = -uz,
            rz = ux,
            W = (a, f, y) => [ux * (R0 + f) + rx * a, y, uz * (R0 + f) + rz * a],
            SEA = -1.5,
            sunV = new b(ux * .85 - rx * .35, .32, uz * .85 - rz * .35).normalize(),
            litV = new b(ux * .55 - rx * .3, .8, uz * .55 - rz * .3).normalize(),
            MIST = new De(.66, .71, .74),
            MD = .012,
            outG = [],
            bake = g => {
                let p = g.attributes.position,
                    nr = g.attributes.normal,
                    c = g.attributes.color;
                for (let k = 0; k < p.count; k++) {
                    let y = p.getY(k),
                        d = Math.max(0, nr.getX(k) * litV.x + nr.getY(k) * litV.y + nr.getZ(k) * litV.z),
                        l = (.45 + .7 * d) * (.55 + .45 * smst(SEA - .4, SEA + .6, y)) * 2.3;
                    c.setXYZ(k, c.getX(k) * l, c.getY(k) * l, c.getZ(k) * l)
                }
                return g
            },
            alb = (x, y, z, a, f) => {
                let v = .8 + .2 * fbm(x * .7, y * .7, z * .7, 3),
                    o = smst(.2, 3, f + .5 * Math.max(0, Math.abs(a) - 1.3)),
                    w = .04 * fbm(x * .2, 4, z * .2, 2);
                return [((.41 + w) * o + .07 * (1 - o)) * v, (.44 * o + .08 * (1 - o)) * v, ((.48 - w) * o + .11 * (1 - o)) * v]
            },
            mistFog = m => (m.onBeforeCompile = ch => {
                ch.uniforms.bkMist = {
                    value: MIST
                }, ch.uniforms.bkMD = {
                    value: MD
                }, ch.fragmentShader = ch.fragmentShader.replace("#include <common>", "#include <common>\nuniform vec3 bkMist;uniform float bkMD;").replace("#include <fog_fragment>", "#ifdef USE_FOG\ngl_FragColor.rgb=mix(gl_FragColor.rgb,bkMist,1.-exp(-bkMD*bkMD*vFogDepth*vFogDepth));\n#endif")
            }, m.customProgramCacheKey = () => "bkSeaMist", m);

        /* the rock platform in front of the mouth, falling into the sea */
        const yL = (a, f) => {
            let g = f + .55 * Math.max(0, Math.abs(a) - 4) + .9 * fbm(a * .25, 3, f * .25, 2);
            return -.05 - 2.7 * smst(.6, 9.5, g) + .3 * fbm(a * .6, 1, f * .6, 3) * smst(.8, 3, Math.max(f, Math.abs(a) - 1.5))
        };
        {
            let NA = low ? 36 : 56,
                NF = low ? 22 : 34,
                pos = [],
                uvA = [],
                col = [];
            for (let k = 0; k <= NF; k++)
                for (let j = 0; j <= NA; j++) {
                    let a = -18 + 36 * j / NA,
                        f = -.4 + 14.4 * Math.pow(k / NF, 1.25),
                        y = yL(a, f),
                        P = W(a, f, y),
                        v = alb(P[0], y, P[2], a, f),
                        wt = y < SEA + .4 ? .72 : 1;
                    pos.push(P[0], P[1], P[2]), uvA.push(a / 3, f / 3), col.push(v[0] * wt, v[1] * wt, v[2] * wt * 1.02)
                }
            outG.push(bake(mkGeo(pos, uvA, col, grid(NF, NA).reverse())))
        }

        /* cliffs on both sides, curving out to headlands; their inner end is the arch around the mouth */
        const fC = a => -.15 + .0085 * Math.max(0, a - 3) ** 2,
            hC = a => 9.5 + 4 * smst(0, 30, a) + 2 * fbm(a * .08, 9, 1, 2),
            archY = a => a < 1.15 ? 2.1 * Math.sqrt(1 - (a / 1.15) ** 2) : -99,
            cliffAt = (s, a, y) => {
                let df = 2 * .0085 * Math.max(0, a - 3),
                    nl = Math.hypot(df, 1),
                    dd = .12 * fbm(s * 5 + a * .9, y * .9, 2, 2) + 2.6 * smst(1.5, 8, a) * (.5 + .5 * fbm(s * 7 + a * .14, y * .16, 4, 3));
                return [s * a - s * df / nl * dd, fC(a) + dd / nl - .22 * Math.max(0, y - 3)]
            };
        for (const s of [-1, 1]) {
            let NC = low ? 56 : 84,
                NY = low ? 12 : 16,
                pos = [],
                uvA = [],
                col = [];
            for (let k = 0; k <= NY + 2; k++)
                for (let j = 0; j <= NC; j++) {
                    let a = 120 * Math.pow(j / NC, 1.7),
                        H = hC(a),
                        top = k > NY,
                        y, L, f;
                    if (top) {
                        [L, f] = cliffAt(s, a, H), y = H + (k - NY) * .5 + .5 * fbm(a * .3, k, s, 2), f -= k - NY === 1 ? 2.5 : 9
                    } else y = Math.max(-4 + (H + 4) * Math.pow(k / NY, .9), archY(a)), [L, f] = cliffAt(s, a, y);
                    let P = W(L, f, y),
                        v = alb(P[0], y, P[2], L, f),
                        gr = top ? 1 : smst(H - 1.6, H, y),
                        st2 = .84 + .16 * fbm(a * 2.1 + s * 3, 0, 3, 2);
                    pos.push(P[0], P[1], P[2]), uvA.push(s * a / 3, y / 3), col.push((v[0] * (1 - gr) + .26 * gr) * st2, (v[1] * (1 - gr) + .36 * gr) * st2, (v[2] * (1 - gr) + .18 * gr) * st2)
                }
            let ix = grid(NY + 2, NC);
            outG.push(bake(mkGeo(pos, uvA, col, s < 0 ? ix.reverse() : ix)))
        }

        /* boulders on the platform and in the shallows */
        for (let k = 0, tries = 0; k < (low ? 18 : 30) && tries < 300; tries++) {
            let a = (rnd2() - .5) * 30,
                f = 2 + rnd2() * 11;
            if (Math.abs(a) < 3.5 && f < 4.5) continue;
            let y0 = yL(a, f);
            if (y0 < SEA - 1.1) continue;
            let S = .35 + rnd2() * rnd2() * 1.6,
                g = lump(new Pt(1, low ? 9 : 12, low ? 6 : 8), .4, 1.6);
            g.scale(S * (1 + rnd2() * .5), S * (.5 + rnd2() * .4), S), g.rotateY(rnd2() * 6), g.computeVertexNormals();
            let P = W(a, f, y0 + S * .12);
            g.translate(P[0], P[1], P[2]), gn(g, new De(.42, .43, .43)), outG.push(bake(g)), k++
        }

        /* sea stacks fading into the mist */
        for (const [a, f, h, r] of [
                [-22, 38, 18, 4],
                [30, 62, 24, 5],
                [-55, 120, 30, 7],
                [8, 170, 20, 5]
            ]) {
            let g = lump(lump(new $e(r * .45, r, h, 12, 8), .45, .12), .15, .6);
            g.computeVertexNormals();
            let P = W(a, f, SEA - 3 + h / 2);
            g.translate(P[0], P[1], P[2]), gn(g, new De(.4, .41, .42)), outG.push(bake(g))
        }

        const outM = mistFog(new pt({
                map: rockMap,
                vertexColors: !0,
                side: Mt
            })),
            outMesh = new B(Xi(outG.map(g => {
                g.index && (g = g.toNonIndexed());
                for (let a of Object.keys(g.attributes)) a !== "position" && a !== "normal" && a !== "uv" && a !== "color" && g.deleteAttribute(a);
                return g
            }), !1), outM);
        outMesh.renderOrder = 8, root.add(outMesh);

        /* the sea: gentle swell, sky reflection, a soft glint, fading into the mist */
        const seaU = {
                uT: {
                    value: 0
                },
                uMist: {
                    value: MIST
                },
                uMD: {
                    value: MD
                },
                uL: {
                    value: sunV
                }
            },
            sea = new B(new Bt(720, 720).rotateX(-Math.PI / 2), new tn({
                uniforms: seaU,
                fog: !1,
                vertexShader: "varying vec3 vW; void main(){ vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }",
                fragmentShader: "uniform float uT; uniform vec3 uMist; uniform float uMD; uniform vec3 uL; varying vec3 vW; float h(vec2 p){ return sin(p.x*.35+uT*.9)*.5+sin(p.y*.5-uT*1.1+p.x*.2)*.35+sin((p.x+p.y)*1.3+uT*1.7)*.12+sin((p.x-p.y*.7)*2.9-uT*2.3)*.05; } void main(){ vec3 V=cameraPosition-vW; float d=length(V); V/=d; vec2 p=vW.xz; float e=.05; vec3 n=normalize(vec3(-(h(p+vec2(e,0.))-h(p-vec2(e,0.)))/(2.*e)*.22,1.,-(h(p+vec2(0.,e))-h(p-vec2(0.,e)))/(2.*e)*.22)); n=normalize(mix(n,vec3(0.,1.,0.),smoothstep(15.,110.,d))); float fr=.04+.96*pow(1.-max(dot(n,V),0.),5.); vec3 c=mix(vec3(.15,.21,.24),vec3(.6,.66,.7),clamp(fr*1.15,0.,1.)); c*=.92+.08*n.x*4.; vec3 Hh=normalize(uL+V); c+=vec3(.95,.93,.88)*pow(max(dot(n,Hh),0.),70.)*.22; float m=1.-exp(-uMD*uMD*d*d); gl_FragColor=vec4(mix(c,uMist,m),1.); }"
            }));
        sea.position.y = SEA, sea.renderOrder = 9, root.add(sea);

        /* overcast sky, brighter where a low sun hides in the mist */
        const sky = new B(new Pt(370, 32, 16), new tn({
            uniforms: {
                uMist: {
                    value: MIST
                },
                uL: {
                    value: sunV
                }
            },
            side: 1,
            depthWrite: !1,
            fog: !1,
            vertexShader: "varying vec3 vD; void main(){ vD=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }",
            fragmentShader: "uniform vec3 uMist; uniform vec3 uL; varying vec3 vD; void main(){ vec3 d=normalize(vD); float y=d.y; vec3 c=mix(uMist,vec3(.53,.59,.66),smoothstep(.02,.55,y)); float s=max(dot(d,uL),0.); c+=vec3(1.,.96,.88)*(pow(s,6.)*.1+pow(s,48.)*.16)*smoothstep(-.04,.15,y); gl_FragColor=vec4(c,1.); }"
        }));
        sky.renderOrder = 10, root.add(sky);

        /* surf foam along the platform and at the foot of the cliffs */
        const fcv = document.createElement("canvas");
        fcv.width = 256, fcv.height = 64;
        const fx = fcv.getContext("2d");
        for (let k = 0; k < 900; k++) {
            let v = rnd2(),
                x = rnd2() * 256,
                y = Math.pow(v, 1.8) * 64,
                r = 1 + rnd2() * 5 * (1 - v * .6);
            fx.fillStyle = "rgba(240,246,248," + (.12 + .5 * (1 - v)) * rnd2() + ")";
            for (const o of [-256, 0, 256]) fx.beginPath(), fx.ellipse(x + o, y, r * 1.8, r, 0, 0, Math.PI * 2), fx.fill()
        }
        const foamTx = new Dt(fcv);
        foamTx.colorSpace = mt, foamTx.wrapS = zi;
        const foamM = mistFog(new pt({
                map: foamTx,
                transparent: !0,
                depthWrite: !1,
                opacity: .7,
                side: Mt
            })),
            strips = [],
            strip = pts => {
                let pos = [],
                    uvA = [],
                    idx = [],
                    u = 0;
                for (let k = 0; k < pts.length; k++) {
                    let [L, f, nL, nf] = pts[k];
                    k && (u += Math.hypot(L - pts[k - 1][0], f - pts[k - 1][1]));
                    let A = W(L - nL * .3, f - nf * .3, SEA + .03),
                        Q = W(L + nL * 1.1, f + nf * 1.1, SEA + .03);
                    pos.push(...A, ...Q), uvA.push(u / 5, 0, u / 5, 1), k && idx.push((k - 1) * 2, k * 2 - 1, k * 2, k * 2 - 1, k * 2 + 1, k * 2)
                }
                let g = new dt;
                return g.setAttribute("position", new Ue(pos, 3)), g.setAttribute("uv", new Ue(uvA, 2)), g.setIndex(idx), g
            },
            withNormals = run => run.map((p, k) => {
                let A = run[Math.max(0, k - 1)],
                    C = run[Math.min(run.length - 1, k + 1)],
                    tL = C[0] - A[0],
                    tf = C[1] - A[1],
                    l = Math.hypot(tL, tf) || 1,
                    nL = -tf / l,
                    nf = tL / l;
                return nf < 0 ? [p[0], p[1], -nL, -nf] : [p[0], p[1], nL, nf]
            });
        {
            let run = [];
            for (let a = -17; a <= 17.01; a += .5) {
                let hit = -1;
                for (let f = 0; f < 14; f += .1)
                    if (yL(a, f) < SEA) {
                        hit = f;
                        break
                    } hit < 0 ? (run.length > 2 && strips.push(strip(withNormals(run))), run = []) : run.push([a, hit])
            }
            run.length > 2 && strips.push(strip(withNormals(run)))
        }
        for (const s of [-1, 1]) {
            let run = [];
            for (let a = 12; a <= 90; a += 1.2) run.push(cliffAt(s, a, SEA));
            strips.push(strip(withNormals(run)))
        }
        const foam = new B(Xi(strips, !1), foamM);
        root.add(foam);

        /* daylight in the passage */
        const mg = new Bn(new Hn({
                map: Kn("rgba(215,228,240,.55)", "rgba(150,170,190,.12)"),
                blending: en,
                depthWrite: !1,
                transparent: !0,
                opacity: .26,
                fog: !1
            })),
            mp = W(0, -.9, 1.25);
        if (mg.position.set(mp[0], mp[1], mp[2]), mg.scale.setScalar(3.2), root.add(mg), !low) {
            let ml = new Zn(12570848, 7, 10, 1.4),
                lp = W(0, -1.4, 1.7);
            ml.position.set(lp[0], lp[1], lp[2]), root.add(ml)
        }
        seaUpd = tm => {
            seaU.uT.value = tm, foamTx.offset.x = tm * .012, foamM.opacity = .55 + .22 * Math.sin(tm * .55)
        }
    }'''

PICK = r'''        }, {
            mesh: pk(new Qe(2.4, 1.6, .3).rotateY(TH0), Math.sin(TH0) * (Rf(TH0) + DEP - .1), 1.5, Math.cos(TH0) * (Rf(TH0) + DEP - .1)),
            type: "use",
            use(V) {
                V.say("Cold salt wind on your face. Grey sea and drifting mist, as far as you can see. The waves have been wearing at this rock for longer than anyone has told stories.", 8)
            }
        }, {
            mesh: pk(new Qe(1.9, 1.1, 1.1).rotateY(.5), TPX, .55, TPZ),'''

SURF = r'''o1.type = "sine", o1.frequency.value = 55, g1.gain.value = .012, o1.connect(g1), g1.connect(out), o1.start(t0), srcs.push(o1)
    } {
        /* distant surf from the sea entrance: slow swells of low, soft noise */
        let nz = Bo(),
            lp = st.createBiquadFilter(),
            g = st.createGain(),
            lf = st.createOscillator(),
            la = st.createGain();
        lp.type = "lowpass", lp.frequency.value = 520, g.gain.value = .022, lf.frequency.value = .085, la.gain.value = .016, lf.connect(la), la.connect(g.gain), nz.connect(lp), lp.connect(g), g.connect(out), nz.start(t0, Math.random()), lf.start(t0), srcs.push(nz, lf)'''

EDITS = [
    # finer shell and floor grids so the opening has a clean edge
    ('NS = low ? 64 : 96,', 'NS = low ? 112 : 160,'),
    ('MS = low ? 16 : 22,', 'MS = low ? 24 : 32,'),
    # helpers after wallPt
    ('\n            return [Math.sin(th) * r, Math.cos(th) * r]\n        };', HELPERS),
    # shell: remember each vertex's opening weight, push the wall out into a tunnel there
    ('            pr = 0,\n            py = 0;', '            pr = 0,\n            py = 0,\n            wArr = [];'),
    ('x += sn * Math.cos(ph) * d, z += cs * Math.cos(ph) * d, y = k === 0 ? 0 : y + Math.sin(ph) * d;',
     'x += sn * Math.cos(ph) * d, z += cs * Math.cos(ph) * d, y = k === 0 ? 0 : y + Math.sin(ph) * d;\n'
     '                let wq = wTh(th) * wY(y0);\n'
     '                x += sn * DEP * wq, z += cs * DEP * wq, wArr.push(wq);'),
    # shell: cut open the far end of the tunnel
    ('shellGeo = mkGeo(pos, uvA, col, grid(MS, NS))',
     'shellGeo = mkGeo(pos, uvA, col, grid(MS, NS).reduce((o, v, k, A) => (k % 3 || (wArr[A[k]] > .98 && wArr[A[k + 1]] > .98 && wArr[A[k + 2]] > .98) || o.push(A[k], A[k + 1], A[k + 2]), o), []))'),
    # floor runs out through the passage, flat, to just past the opening
    ('rw = Rf(th),\n                    rr = (rw + 1.4) * Math.pow(k / FR, .85),',
     'rw = Rf(th),\n                    wf = wTh(th),\n                    rr = (rw + 1.4 + (DEP - 1.1) * wf) * Math.pow(k / FR, .85),'),
    ('q = rr / rw,', 'q = rr / (rw + DEP * wf),'),
    ('y = .025 * fbm(x * .8, 0, z * .8, 2) + .5 * smst(.97, 1.25, q),',
     'y = .025 * fbm(x * .8, 0, z * .8, 2) + .5 * (1 - wf) * smst(.97, 1.25, q),'),
    # keep the passage clear of stalagmites and boulders (same random sequence, piece just not added)
    ('pieces.push(place(g, x, L / 2 - .05, z, rnd() * 6)), k++',
     '(inMouth(x, z) ? rnd() : pieces.push(place(g, x, L / 2 - .05, z, rnd() * 6))), k++'),
    ('pieces.push(place(g, x, S * .15, z, rnd() * 6)), k++',
     '(inMouth(x, z) ? rnd() : pieces.push(place(g, x, S * .15, z, rnd() * 6))), k++'),
    # the outside world
    ('root.add(rockMesh);', EXTERIOR),
    # touch the opening
    ('        }, {\n            mesh: pk(new Qe(1.9, 1.1, 1.1).rotateY(.5), TPX, .55, TPZ),', PICK),
    # walking: into the passage, up to ~0.5 m from the opening
    ('lim = Rf(th) - .85,', 'lim = Rf(th) + (DEP + .35) * wTh(th) - .85,'),
    # animate the sea and foam
    ('dust.update(tm, sc), wU.uT.value = tm;', 'dust.update(tm, sc), wU.uT.value = tm, seaUpd(tm);'),
    # sound: soft surf
    ('o1.type = "sine", o1.frequency.value = 55, g1.gain.value = .012, o1.connect(g1), g1.connect(out), o1.start(t0), srcs.push(o1)', SURF),
]


def main(path):
    src = open(path, encoding='utf-8').read()
    assert 'seaUpd' not in src, 'patch already applied'
    for old, new in EDITS:
        c = src.count(old)
        assert c == 1, f'expected 1 occurrence, found {c}: {old[:70]!r}'
        src = src.replace(old, new)
    open(path, 'w', encoding='utf-8').write(src)
    print('applied', len(EDITS), 'edits')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'vr.html')
