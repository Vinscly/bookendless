function bkPilot({
    renderer: i,
    scene: e,
    books: t,
    atlas: n,
    quality: s = "high"
}) {
    /* The Pilothouse (world id "pilothouse"): a Mississippi steamboat pilothouse, tied up at the New Orleans levee at dusk, in fog.
       Reached through the scrying pool in Merlin's Cave; the bell rope takes you back. Everything generated in code. */
    const low = s === "low",
        rnd = St(1883),
        root = new Ye;
    e.add(root);
    const HW = 2.4,
        HD = 2.2,
        CH = 2.7,
        SILL = 1.15,
        FOGC = 7364973,
        mb = (w, h, d, m, x, y, z, par = root) => {
            let me2 = new B(new Qe(w, h, d), m);
            return me2.position.set(x, y, z), par.add(me2), me2
        },
        wdA = ai(203, [96, 58, 32]),
        wdB = ai(207, [70, 42, 24], {
            boards: 10
        }),
        wood = new we({
            map: wdA.map,
            bumpMap: wdA.bump,
            bumpScale: 1.2,
            roughness: .55,
            color: 12298890,
            envMapIntensity: .5
        }),
        floorTex = wdB.map.clone(),
        floorBump = wdB.bump.clone();
    floorTex.repeat.set(2, 2), floorBump.repeat.set(2, 2), floorTex.needsUpdate = floorBump.needsUpdate = !0;
    const floorM = new we({
            map: floorTex,
            bumpMap: floorBump,
            bumpScale: 1.2,
            roughness: .7,
            color: 10979418,
            envMapIntensity: .35
        }),
        paint = new we({
            color: 15200727,
            roughness: .75,
            envMapIntensity: .4
        }),
        darkM = new we({
            color: 1710618,
            roughness: .6,
            metalness: .3,
            envMapIntensity: .5
        }),
        brass = new we({
            color: 11570750,
            roughness: .3,
            metalness: .9,
            envMapIntensity: 1.3
        }),
        velvet = new we({
            color: 6824481,
            roughness: .9,
            envMapIntensity: .2
        });

    /* ---- the pilothouse ---- */
    mb(2 * HW + .2, .1, 2 * HD + .2, floorM, 0, -.05, 0), mb(2 * HW + .1, .08, 2 * HD + .1, wood, 0, CH + .04, 0), mb(2 * HW + 1.2, .12, 2 * HD + 1.2, paint, 0, CH + .16, 0), mb(2 * HW + 1.3, .08, 2 * HD + 1.3, darkM, 0, CH + .26, 0);
    for (const [w, d, x, z] of [
            [2 * HW, .08, 0, -HD],
            [2 * HW, .08, 0, HD],
            [.08, 2 * HD, -HW, 0],
            [.08, 2 * HD, HW, 0]
        ]) mb(w, SILL, d, wood, x, SILL / 2, z), mb(w + .04, .06, d + .1, wood, x, SILL + .03, z), mb(w, CH - 2.42, d, wood, x, (2.42 + CH) / 2, z);
    for (const sx of [-1, 1])
        for (const sz of [-1, 1]) mb(.12, CH, .12, wood, sx * HW, CH / 2, sz * HD);
    for (let k = 1; k < 4; k++) {
        let f = -HW + 2 * HW * k / 4;
        mb(.06, 2.42 - SILL, .06, paint, f, (SILL + 2.42) / 2, -HD), mb(.06, 2.42 - SILL, .06, paint, f, (SILL + 2.42) / 2, HD)
    }
    for (let k = 1; k < 4; k++) {
        let f = -HD + 2 * HD * k / 4;
        mb(.06, 2.42 - SILL, .06, paint, -HW, (SILL + 2.42) / 2, f), mb(.06, 2.42 - SILL, .06, paint, HW, (SILL + 2.42) / 2, f)
    }
    {
        /* gingerbread trim along the eaves */
        let g = [];
        for (let k = 0; k < 44; k++) {
            let side = k % 4,
                f = (Math.floor(k / 4) + .5) / 11 * 2 - 1,
                d = new $e(.035, .01, .16, 6);
            side < 2 ? d.translate(f * HW, CH + .02, (side ? 1 : -1) * (HD + .5)) : d.translate((side === 2 ? 1 : -1) * (HW + .5), CH + .02, f * HD), g.push(d.toNonIndexed())
        }
        root.add(new B(Xi(g, !1), paint))
    }

    /* ---- the pilot wheel (lower half sinks into its well in the floor) ---- */
    const wheel = new Ye;
    wheel.position.set(0, .95, -1.35), root.add(wheel);
    {
        let ws = [new An(1.05, .045, 8, low ? 40 : 56), new An(.45, .03, 6, 32), new $e(.13, .13, .2, 16).rotateX(Math.PI / 2)];
        for (let k = 0; k < 12; k++) {
            let a = k / 12 * Math.PI * 2,
                sp = new $e(.022, .03, 1.22, 8).translate(0, .64, 0).rotateZ(a),
                kn2 = new Pt(.04, 8, 6).translate(0, 1.27, 0).rotateZ(a);
            ws.push(sp, kn2)
        }
        wheel.add(new B(Xi(ws.map(g => g.toNonIndexed()), !1), wood)), wheel.add(new B(new $e(.05, .05, .02, 16).rotateX(Math.PI / 2).translate(0, 0, .11), brass))
    }
    mb(2.6, .3, .55, wood, 0, .15, -1.35), mb(.1, .55, .1, darkM, 0, .4, -1.62);
    /* speaking tube and bell rope */
    {
        let tube = new B(new $e(.025, .025, 1.3, 10), brass);
        tube.position.set(-1.15, .65, -1.05), root.add(tube);
        let mouth = new B(new $e(.06, .03, .1, 12).rotateX(-Math.PI / 2.4), brass);
        mouth.position.set(-1.15, 1.32, -1.02), root.add(mouth)
    }
    const ropeM = new we({
            color: 9071946,
            roughness: .95
        }),
        rope = new B(new $e(.008, .008, 1.25, 6), ropeM);
    rope.position.set(1.05, CH - .63, -.95), root.add(rope), mb(.04, .04, .04, brass, 1.05, CH - .02, -.95);
    const handle = new B(new $e(.022, .022, .16, 10).rotateZ(Math.PI / 2), wood);
    handle.position.set(1.05, CH - 1.28, -.95), root.add(handle);

    /* ---- lazy bench, stove, lamp ---- */
    mb(2.4, .07, .5, wood, .15, .44, 1.85), mb(2.3, .08, .44, velvet, .15, .51, 1.85), mb(2.4, .5, .06, wood, .15, .72, 2.1);
    for (const lx of [-1, 1.3]) mb(.07, .42, .42, wood, lx, .21, 1.85);
    const stoveP = [-1.8, 1.75];
    {
        let st2 = new B(new $e(.24, .27, .62, 16), darkM);
        st2.position.set(stoveP[0], .45, stoveP[1]), root.add(st2), mb(.62, .06, .62, darkM, stoveP[0], .1, stoveP[1]);
        let pipe = new B(new $e(.06, .06, CH - .76, 10), darkM);
        pipe.position.set(stoveP[0], .76 + (CH - .76) / 2, stoveP[1]), root.add(pipe);
        let grate = new B(new Bt(.18, .1), new pt({
            color: new De(16738354).multiplyScalar(1.4)
        }));
        grate.position.set(stoveP[0] + .19, .36, stoveP[1] - .17), grate.rotation.y = 2.3, root.add(grate)
    }
    const lampG = new Ye;
    lampG.position.set(0, CH, .25), root.add(lampG);
    {
        let ch2 = new B(new $e(.008, .008, .4, 6), brass);
        ch2.position.y = -.2, lampG.add(ch2);
        let font = new B(new Pt(.09, 14, 10), brass);
        font.scale.y = .7, font.position.y = -.48, lampG.add(font);
        let glass = new B(new $e(.05, .07, .2, 14), new pt({
            color: new De(16764060).multiplyScalar(1.5)
        }));
        glass.position.y = -.33, lampG.add(glass)
    }
    const halo = new Bn(new Hn({
        map: Kn("rgba(255,226,170,.85)", "rgba(255,160,70,.22)"),
        blending: en,
        depthWrite: !1,
        transparent: !0,
        opacity: .5
    }));
    halo.scale.setScalar(.9), halo.position.set(0, CH - .33, .25), root.add(halo);

    /* ---- shelves of the reader's books under the side windows ---- */
    const CDEP = .3,
        shelf = new Ec({
            cases: [{
                o: [-2.0, 1.3],
                nrm: [1, 0],
                len: 2.6
            }, {
                o: [2.0, -1.3],
                nrm: [-1, 0],
                len: 2.6
            }],
            levels: 2,
            levelH: .42,
            baseY: .06,
            depth: CDEP
        });
    shelf.buildWoodwork(wood);
    const atl = n || Rs(t);
    shelf.fill(atl.count, atl.dims, 29), shelf.buildBooks(atl.textures, tx => new kn({
        map: tx,
        vertexColors: !0,
        color: 12169636
    })), shelf.bookMeshes.forEach(bm => {
        let at2 = bm.geometry.attributes,
            nr = at2.normal.array,
            cl = at2.color.array;
        for (let k = 0; k < nr.length; k += 3) nr[k + 1] > .9 && (cl[k] *= .45, cl[k + 1] *= .45, cl[k + 2] *= .45);
        at2.color.needsUpdate = !0
    }), root.add(shelf.group);

    /* ---- outside: the roof deck, the chimneys, the river, the levee, the city in fog ---- */
    const deckM = new we({
            map: floorTex,
            roughness: .8,
            color: 9474192,
            envMapIntensity: .3
        }),
        hullM = new we({
            color: 13421249,
            roughness: .8,
            envMapIntensity: .4
        });
    mb(11, .1, 22, deckM, 0, -.16, -1);
    {
        let rails = [];
        for (let k = 0; k <= 44; k++) {
            let f = k / 44;
            rails.push(new Qe(.04, .8, .04).translate(-5.4, .25, 10 - f * 22).toNonIndexed(), new Qe(.04, .8, .04).translate(5.4, .25, 10 - f * 22).toNonIndexed())
        }
        rails.push(new Qe(.06, .05, 22).translate(-5.4, .66, -1).toNonIndexed(), new Qe(.06, .05, 22).translate(5.4, .66, -1).toNonIndexed(), new Qe(10.8, .05, .06).translate(0, .66, -12).toNonIndexed());
        for (let k = 0; k <= 20; k++) rails.push(new Qe(.04, .8, .04).translate(-5.4 + k * .54, .25, -12).toNonIndexed());
        root.add(new B(Xi(rails, !1), paint))
    }
    mb(11.4, 3, 24, hullM, 0, -1.7, -1), mb(12.5, .15, 26, paint, 0, -3.25, -1), mb(14, 3.4, 30, hullM, 0, -5, -1), mb(14, 2.6, 32, paint, 0, -8, -1);
    for (const sx of [-1, 1]) {
        let ck = new B(new $e(.55, .6, 15, 14), darkM);
        ck.position.set(sx * 2.4, 3.5, -7.5), root.add(ck);
        let crown = new B(new $e(.95, .55, .7, 14, 1, !0), darkM);
        crown.position.set(sx * 2.4, 11.3, -7.5), root.add(crown)
    }
    mb(4.8, .08, .08, darkM, 0, 9.4, -7.5);
    const water = new B(new Bt(600, 600), new we({
        color: 3220000,
        roughness: .28,
        metalness: .1,
        envMapIntensity: 1.1
    }));
    water.rotation.x = -Math.PI / 2, water.position.y = -9.3, root.add(water);
    /* levee slope and the street above it */
    const groundM = new we({
            color: 5591617,
            roughness: .95,
            envMapIntensity: .3
        }),
        slope = new B(new Bt(260, 14), groundM);
    slope.rotation.x = -Math.PI / 2 + .36, slope.position.set(0, -6.9, -25), root.add(slope);
    let street = new B(new Bt(260, 80), groundM);
    street.rotation.x = -Math.PI / 2, street.position.set(0, -4.5, -71.5), root.add(street);
    {
        let bales = [];
        for (let k = 0; k < (low ? 50 : 90); k++) {
            let gx = (rnd() - .5) * 90,
                gz = -34 - rnd() * 8,
                stack = rnd() < .4 ? 2 : 1;
            for (let j = 0; j < stack; j++) {
                let b2 = new Qe(1.5, .75, .95);
                b2.rotateY((rnd() - .5) * .3), b2.translate(gx, -4.5 + .38 + j * .76, gz), gn(b2, new De(.78 + rnd() * .1, .75 + rnd() * .08, .68)), bales.push(b2.toNonIndexed())
            }
        }
        for (let k = 0; k < 20; k++) {
            let b3 = new $e(.4, .4, 1, 10);
            b3.rotateZ(Math.PI / 2), b3.translate((rnd() - .5) * 80, -4.1, -31 - rnd() * 3), gn(b3, new De(.42, .3, .2)), bales.push(b3.toNonIndexed())
        }
        root.add(new B(Xi(bales, !1), new we({
            vertexColors: !0,
            roughness: .95,
            envMapIntensity: .3
        })))
    }
    /* storefronts with lit windows, and a three-spired church beyond, all softened by fog */
    {
        let cw = ls(256, 256),
            cx = cw.getContext("2d");
        cx.fillStyle = "#000", cx.fillRect(0, 0, 256, 256);
        for (let r = 0; r < 4; r++)
            for (let c = 0; c < 4; c++) {
                let lit = rnd();
                cx.fillStyle = lit < .3 ? "rgb(255," + (120 + rnd() * 45 | 0) + ",50)" : lit < .45 ? "rgb(80,52,34)" : "rgb(10,8,8)", cx.fillRect(c * 64 + 18, r * 64 + 10, 28, 44)
            }
        let wt = new Dt(cw);
        wt.colorSpace = mt, wt.wrapS = wt.wrapT = zi;
        let bldM = new we({
                color: 7101760,
                roughness: .9,
                emissive: 16777215,
                emissiveMap: wt,
                emissiveIntensity: 2,
                map: wt,
                envMapIntensity: .2
            }),
            parts = [];
        for (let x = -70; x < 70;) {
            let w = 7 + rnd() * 7,
                h = 7 + rnd() * 6,
                g = new Qe(w, h, 10),
                uv = g.attributes.uv;
            for (let k = 0; k < uv.count; k++) uv.setXY(k, uv.getX(k) * w / 9, uv.getY(k) * h / 15);
            g.translate(x + w / 2, -4.5 + h / 2, -52 - rnd() * 3), parts.push(g.toNonIndexed()), x += w + .3
        }
        root.add(new B(Xi(parts, !1), bldM));
        let ch3 = new we({
                color: 4342850,
                roughness: 1
            }),
            church = new Ye;
        church.position.set(-6, -4.5, -95), root.add(church), mb(26, 16, 12, ch3, 0, 8, 0, church);
        for (const [sx, sh] of [
                [-10, 26],
                [0, 34],
                [10, 26]
            ]) {
            mb(4.5, sh - 6, 4.5, ch3, sx, (sh - 6) / 2, 6.5, church);
            let sp = new B(new vo(2.6, 8, 6), ch3);
            sp.position.set(sx, sh + 1.5, 6.5), church.add(sp)
        }
    }
    const lampTex = Kn("rgba(255,214,140,1)", "rgba(255,170,90,.3)"),
        glowM = new Hn({
            map: lampTex,
            blending: en,
            depthWrite: !1,
            transparent: !0,
            fog: !1,
            opacity: .75
        });
    for (let k = 0; k < 14; k++) {
        let lx = -52 + k * 8 + (rnd() - .5) * 2;
        mb(.12, 4, .12, darkM, lx, -2.5, -38.5);
        let gl = new Bn(glowM);
        gl.scale.setScalar(2.4), gl.position.set(lx, -.4, -38.5), root.add(gl)
    }
    /* neighbouring steamboats, tied up bow-in like this one */
    for (const bx of [-20, 20, -38]) {
        let g = new Ye;
        g.position.set(bx, 0, (rnd() - .5) * 4), root.add(g), mb(13, 2.6, 32, hullM, 0, -8, 0, g), mb(12, 3.2, 28, hullM, 0, -5.1, 0, g), mb(10, 2.8, 22, hullM, 0, -1.8, 2, g), mb(4.2, 2.6, 4, hullM, 0, 1.2, 0, g);
        let lw = new B(new Bt(27.5, .7), new pt({
            color: new De(16758364).multiplyScalar(1.1)
        }));
        lw.position.set(bx > 0 ? -6.05 : 6.05, -4.8, 0), lw.rotation.y = bx > 0 ? -Math.PI / 2 : Math.PI / 2, g.add(lw);
        let lw2 = lw.clone();
        lw2.scale.set(.75, .9, 1), lw2.position.set(bx > 0 ? -5.05 : 5.05, -1.5, 2), g.add(lw2);
        for (const sx of [-1, 1]) {
            let ck = new B(new $e(.5, .55, 15, 10), darkM);
            ck.position.set(sx * 2.3, 3.5, -8), g.add(ck)
        }
    }
    /* dusk sky dome */
    {
        let fogL = new De(FOGC),
            sg = new Pt(320, 32, 16),
            p = sg.attributes.position,
            cl = [];
        for (let k = 0; k < p.count; k++) {
            let y = p.getY(k) / 320,
                zz = p.getZ(k) / 320,
                hz = Math.max(0, -zz),
                c0 = [fogL.r, fogL.g, fogL.b],
                c1 = [.035, .03, .06],
                f = Math.min(1, Math.max(0, y * 2.2)),
                warm = Math.max(0, 1 - y * 3) * hz;
            cl.push((c0[0] + (c1[0] - c0[0]) * f) + .09 * warm, (c0[1] + (c1[1] - c0[1]) * f) + .035 * warm, c0[2] + (c1[2] - c0[2]) * f)
        }
        sg.setAttribute("color", new Ue(cl, 3));
        let sky = new B(sg, new pt({
            vertexColors: !0,
            side: Qt,
            fog: !1,
            depthWrite: !1
        }));
        sky.renderOrder = -1, root.add(sky)
    }

    /* ---- light ---- */
    const env = Uo(i, {
            top: [.12, .1, .16],
            horizon: [.4, .3, .28],
            bottom: [.05, .045, .04],
            lamps: [
                [0, 1, -9, 4, 2, 16753994, .5]
            ]
        }),
        hemi = new os(9343128, 3089952, 1.1),
        dusk = new _o(16756080, .7),
        lamp = new Zn(16761964, 7, 9, 1.6);
    dusk.position.set(-20, 12, -40), lamp.position.set(0, CH - .4, .25), root.add(hemi, dusk, lamp);
    let stoveL = null;
    low || (stoveL = new Zn(16740907, 1.6, 3, 1.8), stoveL.position.set(stoveP[0] + .3, .45, stoveP[1] - .3), root.add(stoveL));
    const mist = No({
        count: low ? 160 : 320,
        radius: 9,
        height: 8,
        color: [.9, .82, .78],
        size: .03,
        near: [0, 1, -8],
        rise: .006,
        sway: .6,
        alpha: .22,
        cz: -9
    });
    root.add(mist.points);

    /* ---- things to touch ---- */
    const pk = (g, x, y, z) => {
            let m = new B(g, new pt);
            return m.visible = !1, m.position.set(x, y, z), root.add(m), m
        },
        picks = [{
            mesh: pk(new Qe(2.5, 2.2, .5), 0, 1.05, -1.35),
            type: "use",
            use(V) {
                V.say("The spokes are worn smooth by a pilot's hands. Someone has carved words into the rim: \u201CThe face of the water, in time, became a wonderful book\u2014a book that was a dead language to the uneducated passenger, but which told its mind to me without reserve\u2026\u201D", 12)
            }
        }, {
            mesh: pk(new Qe(.3, 1.3, .3), 1.05, 1.85, -.95),
            type: "use",
            use(V) {
                V.say("You pull the bell rope. One deep note rolls out over the river\u2026 and the fog turns cold and blue.", 4), V.goTo("merlin", {
                    color: 8425664,
                    veil: !0,
                    spawn: {
                        x: 0,
                        z: .5,
                        yaw: 0
                    },
                    scale: 1,
                    say: "The cave again. The pool is still, and the mist under the water turns as if nothing happened.",
                    sayFor: 7
                })
            }
        }, {
            mesh: pk(new Qe(.7, .9, .7), stoveP[0], .45, stoveP[1]),
            type: "use",
            use(V) {
                V.say("The little stove ticks as it cools. It smells of coffee and coal smoke.", 4)
            }
        }];

    /* ---- where you can walk ---- */
    const clampXZ = (x, z) => {
            x = Math.max(-1.62, Math.min(1.62, x)), z = Math.max(-1.95, Math.min(1.42, z)), Math.abs(x) < 1.45 && z < -.8 && (z = -.8);
            let dx = x - stoveP[0],
                dz = z - stoveP[1],
                d = Math.hypot(dx, dz);
            return d < .6 && d > 1e-4 && (x = stoveP[0] + dx / d * .6, z = stoveP[1] + dz / d * .6), [x, z]
        },
        spawn = {
            x: 0,
            z: .45,
            yaw: 0
        };
    return {
        id: "pilothouse",
        name: "The Pilothouse",
        root,
        wall: shelf,
        atlas: atl,
        pickables: picks,
        spawn,
        apply() {
            e.background = new De(FOGC), e.fog = new rs(FOGC, .024), e.environment = env, i.toneMappingExposure = 1.05, i.shadowMap.enabled = !1, hi.setScene("pilothouse")
        },
        leave() {
            hi.setScene(""), i.toneMappingExposure = .95
        },
        clampXZ,
        canStand: (x, z) => {
            let c = clampXZ(x, z);
            return Math.abs(c[0] - x) < .05 && Math.abs(c[1] - z) < .05
        },
        update(dt, tm, sc) {
            mist.update(tm, sc);
            let f = 1 + .03 * Math.sin(tm * 7.7) + .02 * Math.sin(tm * 17.3);
            lamp.intensity = 7 * f, halo.material.opacity = .5 * f, stoveL && (stoveL.intensity = 1.6 * (1 + .15 * Math.sin(tm * 5.1) + .1 * Math.sin(tm * 13))), wheel.rotation.z = .04 * Math.sin(tm * .23), lampG.rotation.z = .015 * Math.sin(tm * .6)
        },
        dispose() {
            e.remove(root)
        }
    }
}
