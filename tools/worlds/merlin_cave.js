function bkMerlin({
    renderer: i,
    scene: e,
    books: t,
    atlas: n,
    quality: s = "high"
}) {
    /* Merlin's Cave (world id "merlin"). Reached through Gwenn, the silver cloak in the Gothic Library; the same cloak hangs here to take you back.
       Everything is generated in code (no asset files). Readable copy kept in tools/worlds/merlin_cave.js. */
    const low = s === "low",
        rnd = St(5021),
        root = new Ye;
    e.add(root);
    const HGT = 6.6,
        AXR = 5.3,
        AZR = 8.8,
        smst = (lo, hi, x) => {
            let k = Math.min(1, Math.max(0, (x - lo) / (hi - lo)));
            return k * k * (3 - 2 * k)
        },
        hsh = (x, y, z) => {
            let h = Math.sin(x * 127.1 + y * 311.7 + z * 74.7) * 43758.5453;
            return h - Math.floor(h)
        },
        vn3 = (x, y, z) => {
            let x0 = Math.floor(x),
                y0 = Math.floor(y),
                z0 = Math.floor(z),
                fx = x - x0,
                fy = y - y0,
                fz = z - z0;
            fx = fx * fx * (3 - 2 * fx), fy = fy * fy * (3 - 2 * fy), fz = fz * fz * (3 - 2 * fz);
            let mx = (p, q, k) => p + (q - p) * k,
                cn = (dx, dy, dz) => hsh(x0 + dx, y0 + dy, z0 + dz);
            return mx(mx(mx(cn(0, 0, 0), cn(1, 0, 0), fx), mx(cn(0, 1, 0), cn(1, 1, 0), fx), fy), mx(mx(cn(0, 0, 1), cn(1, 0, 1), fx), mx(cn(0, 1, 1), cn(1, 1, 1), fx), fy), fz) * 2 - 1
        },
        fbm = (x, y, z, oc = 4) => {
            let sum = 0,
                fq = 1,
                amp = .5;
            for (let k = 0; k < oc; k++) sum += amp * vn3(x * fq + k * 17.3, y * fq, z * fq), fq *= 2.07, amp *= .5;
            return sum
        },
        Rf = th => {
            let sn = Math.sin(th),
                cs = Math.cos(th);
            return 1 / Math.sqrt(sn * sn / (AXR * AXR) + cs * cs / (AZR * AZR)) + .45 * fbm(sn * 1.6, cs * 1.6, 3.7, 3)
        },
        ceilY = (x, z) => {
            let q = Math.min(.999, Math.hypot(x, z) / Rf(Math.atan2(x, z)));
            return HGT * Math.sin(Math.acos(Math.pow(q, 1 / .55)))
        },
        wallPt = (th, y) => {
            let r = Rf(th) * Math.pow(Math.cos(Math.asin(Math.min(.999, y / HGT))), .55);
            return [Math.sin(th) * r, Math.cos(th) * r]
        };

    /* ---- textures: rough cave rock (tileable) ---- */
    const TS = low ? 256 : 512,
        rockN = qi(TS, TS, 77, 4, 4, 5, .5),
        crkN = qi(TS, TS, 78, 6, 6, 4, .55),
        rockTx = tc(TS, TS, rockN, (v, x, y) => {
            let d = Math.abs(crkN[y * TS + x] - .5),
                crk = d < .004 ? .9 : 1,
                band = .9 + .1 * Math.sin(y / TS * 6.283 * 5 + v * 7),
                k = (.4 + .9 * v) * band * crk * (.92 + .16 * rnd());
            return rnd() < .0004 ? [150, 160, 190] : [98 * k, 90 * k, 84 * k]
        }, (v, x, y) => {
            let d = Math.abs(crkN[y * TS + x] - .5);
            return .15 + .85 * v - (d < .005 ? .25 : 0)
        }),
        rockMap = Ii(rockTx.c, {
            aniso: 4
        }),
        rockBump = Ii(rockTx.cb, {
            srgb: !1,
            aniso: 4
        }),
        rockMat = new we({
            map: rockMap,
            bumpMap: rockBump,
            bumpScale: 2.4,
            roughness: .92,
            vertexColors: !0,
            side: Mt,
            envMapIntensity: .5
        }),
        floorMat = new we({
            map: rockMap,
            bumpMap: rockBump,
            bumpScale: 1.4,
            roughness: .78,
            vertexColors: !0,
            color: 13154464,
            side: Mt,
            envMapIntensity: .5
        });

    /* ---- book niches (flat shelves set into the rock) and the return cloak ---- */
    const CLEN = 2.3,
        CDEP = .34,
        caseDefs = [],
        keep = [];
    for (const zc of [-2.7, 1.6]) caseDefs.push({
        o: [-3.95, zc + CLEN / 2],
        nrm: [1, 0],
        len: CLEN
    }, {
        o: [3.95, zc - CLEN / 2],
        nrm: [-1, 0],
        len: CLEN
    });
    for (const cd of caseDefs) keep.push({
        ox: cd.o[0],
        oz: cd.o[1],
        nx: cd.nrm[0],
        nz: cd.nrm[1],
        lx: cd.nrm[1],
        lz: -cd.nrm[0],
        a0: -.35,
        a1: cd.len + .35,
        back: CDEP + .3,
        top: 3.2
    });
    const CLX = 1.3,
        CLZ = 7.6;
    keep.push({
        ox: CLX + .65,
        oz: CLZ,
        nx: 0,
        nz: -1,
        lx: -1,
        lz: 0,
        a0: 0,
        a1: 1.3,
        back: .42,
        top: 2.5
    });
    const carve = (x, y, z) => {
        let hit = 0;
        for (const k of keep) {
            let rx = x - k.ox,
                rz = z - k.oz,
                a = rx * k.lx + rz * k.lz,
                nn = rx * k.nx + rz * k.nz;
            if (nn > 1.6 || nn < -k.back - .05) continue;
            let wa = Math.min(smst(k.a0 - .7, k.a0, a), 1 - smst(k.a1, k.a1 + .7, a)),
                wy = 1 - smst(k.top, k.top + .7, y),
                w = wa * wy;
            if (w <= 0) continue;
            let target = -k.back - .05 - .08 * (.5 + .5 * vn3(x * 2, y * 2, z * 2)),
                dd = (target - nn) * w;
            x += k.nx * dd, z += k.nz * dd, hit = Math.max(hit, w)
        }
        return [x, z, hit]
    };

    /* ---- cave shell: walls and vaulted ceiling ---- */
    const NS = low ? 64 : 96,
        MS = low ? 16 : 22,
        UC = Math.max(1, Math.round(2 * Math.PI * Math.sqrt((AXR * AXR + AZR * AZR) / 2) / 3)),
        mkGeo = (pos, uvA, col, idx) => {
            let g = new dt;
            return g.setAttribute("position", new Ue(pos, 3)), g.setAttribute("uv", new Ue(uvA, 2)), g.setAttribute("color", new Ue(col, 3)), g.setIndex(idx), g.computeVertexNormals(), g
        },
        grid = (rows, cols) => {
            let idx = [];
            for (let k = 0; k < rows; k++)
                for (let j = 0; j < cols; j++) {
                    let a = k * (cols + 1) + j,
                        b2 = a + cols + 1;
                    idx.push(a, b2, a + 1, a + 1, b2, b2 + 1)
                }
            return idx
        };
    let shellGeo;
    {
        let pos = [],
            uvA = [],
            col = [],
            arc = 0,
            pr = 0,
            py = 0;
        for (let k = 0; k <= MS; k++) {
            let ph = k / MS * Math.PI / 2,
                rf = Math.pow(Math.cos(ph), .55),
                y0 = HGT * Math.sin(ph);
            k > 0 && (arc += Math.hypot(rf * 7 - pr, y0 - py)), pr = rf * 7, py = y0;
            for (let j = 0; j <= NS; j++) {
                let th = j / NS * Math.PI * 2 - Math.PI,
                    sn = Math.sin(th),
                    cs = Math.cos(th),
                    rr = Rf(th) * rf,
                    x = sn * rr,
                    z = cs * rr,
                    y = y0,
                    amp = .85 * (k === 0 ? .6 : 1),
                    d = amp * fbm(x * .36, y * .36, z * .36, 4) + .25 * fbm(x * 1.3, y * 1.3, z * 1.3, 2);
                x += sn * Math.cos(ph) * d, z += cs * Math.cos(ph) * d, y = k === 0 ? 0 : y + Math.sin(ph) * d;
                let cv = carve(x, y, z);
                x = cv[0], z = cv[1];
                let c = .62 + .38 * (.5 + .5 * fbm(x * 1.3 + 9, y * 1.3, z * 1.3, 2));
                c *= .82 + .18 * (.5 + .5 * vn3(th * 9, 0, 1.3)), c *= 1 - .4 * smst(2.5, HGT, y), c *= .7 + .3 * smst(0, .7, y), c *= 1 - .22 * cv[2];
                pos.push(x, y, z), uvA.push(j / NS * UC, arc / 3), col.push(c, c, c * 1.05)
            }
        }
        shellGeo = mkGeo(pos, uvA, col, grid(MS, NS))
    }

    /* ---- floor: flat underfoot, damp patches, rising under the walls ---- */
    const PX = 0,
        PZ = -1.6;
    let floorGeo;
    {
        let FR = low ? 10 : 16,
            pos = [],
            uvA = [],
            col = [];
        for (let k = 0; k <= FR; k++)
            for (let j = 0; j <= NS; j++) {
                let th = j / NS * Math.PI * 2 - Math.PI,
                    rw = Rf(th),
                    rr = (rw + 1.4) * Math.pow(k / FR, .85),
                    x = Math.sin(th) * rr,
                    z = Math.cos(th) * rr,
                    q = rr / rw,
                    y = .025 * fbm(x * .8, 0, z * .8, 2) + .5 * smst(.97, 1.25, q),
                    c = .58 + .42 * (.5 + .5 * fbm(x * .5, 7, z * .5, 3)),
                    dp = Math.hypot(x - PX, z - PZ);
                c *= 1 - .3 * Math.exp(-Math.pow(dp - 1.55, 2) / .25), c *= 1 - .35 * smst(.8, 1, q), pos.push(x, y, z), uvA.push(x / 2.5, z / 2.5), col.push(c, c * .97, c * .94)
            }
        floorGeo = mkGeo(pos, uvA, col, grid(FR, NS))
    }
    root.add(new B(floorGeo, floorMat));

    /* ---- rocks, stalactites, stalagmites, scrying-pool basin (one merged mesh) ---- */
    const pieces = [shellGeo.toNonIndexed()],
        shade = (g, c) => gn(g, new De(c, c, c * 1.04)),
        nearKeep = (x, z, pad) => keep.some(k => {
            let rx = x - k.ox,
                rz = z - k.oz,
                a = rx * k.lx + rz * k.lz,
                nn = rx * k.nx + rz * k.nz;
            return a > k.a0 - pad && a < k.a1 + pad && nn < 1.2 && nn > -2
        }),
        TPX = -2.55,
        TPZ = -5.7,
        BCX = .2,
        BCZ = -8,
        BKX = -1.9,
        BKZ = 7.3,
        clear = (x, z, pad) => !nearKeep(x, z, pad) && Math.hypot(x - TPX, z - TPZ) > 1.4 + pad && Math.hypot(x - PX, z - PZ) > 1.6 + pad && Math.hypot(x, z - 6.2) > 1.2 + pad && Math.hypot(x - BKX, z - BKZ) > .9 + pad && Math.min(Math.hypot(x - 4.15, z + .55), Math.hypot(x + 4.15, z + .55)) > .6 + pad,
        lump = (g, amt, fr) => {
            let p = g.attributes.position;
            for (let k = 0; k < p.count; k++) {
                let x = p.getX(k),
                    y = p.getY(k),
                    z = p.getZ(k),
                    m = 1 + amt * fbm(x * fr + 3, y * fr, z * fr, 3);
                p.setXYZ(k, x * m, y * m, z * m)
            }
            return g
        },
        place = (g, x, y, z, ry) => (g.rotateY(ry), g.translate(x, y, z), g);
    for (let k = 0, tries = 0; k < (low ? 26 : 40) && tries < 400; tries++) {
        let th = rnd() * Math.PI * 2,
            q = .12 + rnd() * .72,
            r = Rf(th) * q,
            x = Math.sin(th) * r,
            z = Math.cos(th) * r,
            L = .3 + rnd() * rnd() * 1.4,
            yc = ceilY(x, z);
        if (yc - L < 2.5) continue;
        let g = new vo(.05 + L * .12, L + .6, 7, 3, !1).rotateX(Math.PI);
        lump(g, .25, 3), g.toNonIndexed && (g = g.toNonIndexed()), g.computeVertexNormals(), shade(g, .75 + rnd() * .2), pieces.push(place(g, x, yc + .3 - L / 2, z, rnd() * 6)), k++
    }
    for (let k = 0, tries = 0; k < (low ? 10 : 15) && tries < 400; tries++) {
        let th = rnd() * Math.PI * 2,
            r = Rf(th) * (.9 + rnd() * .07),
            x = Math.sin(th) * r,
            z = Math.cos(th) * r;
        if (!clear(x, z, .6)) continue;
        let L = .3 + rnd() * .9,
            g = new vo(.08 + L * .16, L, 7, 3, !1);
        lump(g, .22, 3), g = g.toNonIndexed(), g.computeVertexNormals(), shade(g, .5 + rnd() * .2), pieces.push(place(g, x, L / 2 - .05, z, rnd() * 6)), k++
    }
    for (let k = 0, tries = 0; k < (low ? 16 : 26) && tries < 400; tries++) {
        let th = rnd() * Math.PI * 2,
            r = Rf(th) * (.93 + rnd() * .08),
            x = Math.sin(th) * r,
            z = Math.cos(th) * r;
        if (!clear(x, z, .4)) continue;
        let S = .25 + rnd() * .6,
            g = lump(low ? new Pt(1, 10, 7) : new Pt(1, 16, 11), .35, 1.4);
        g.scale(S * (1 + rnd() * .6), S * (.55 + rnd() * .4), S), g.computeVertexNormals(), g = g.toNonIndexed(), shade(g, .45 + rnd() * .25), pieces.push(place(g, x, S * .15, z, rnd() * 6)), k++
    } {
        let g = new ri([
            [1.45, 0],
            [1.4, .2],
            [1.27, .42],
            [1.13, .55],
            [1.02, .57],
            [.96, .5],
            [.9, .2]
        ].map(([a, c]) => new pe(a, c)), low ? 32 : 44);
        let p = g.attributes.position;
        for (let k = 0; k < p.count; k++) {
            let x = p.getX(k),
                y = p.getY(k),
                z = p.getZ(k),
                r = Math.hypot(x, z),
                m = 1 + (r > 1 ? .06 : .02) * fbm(x * 2, y * 2, z * 2, 2);
            p.setXYZ(k, x * m, y + (y > .4 ? .03 * fbm(x * 3, 1, z * 3, 2) : 0), z * m)
        }
        g = g.toNonIndexed(), g.computeVertexNormals(), shade(g, .85), pieces.push(g.translate(PX, 0, PZ))
    }
    const rockMesh = new B(Xi(pieces.map(g => {
        for (let a of Object.keys(g.attributes)) a !== "position" && a !== "normal" && a !== "uv" && a !== "color" && g.deleteAttribute(a);
        return g
    }), !1), rockMat);
    root.add(rockMesh);

    /* ---- crystals ---- */
    const crystalMat = new we({
        color: 14212095,
        emissive: 7299327,
        emissiveIntensity: .9,
        roughness: .16,
        metalness: .05,
        vertexColors: !0,
        envMapIntensity: 1.4
    });
    crystalMat.onBeforeCompile = ch => {
        ch.fragmentShader = ch.fragmentShader.replace("#include <emissivemap_fragment>", "#include <emissivemap_fragment>\ntotalEmissiveRadiance*=vColor.rgb*(.45+1.3*pow(1.-abs(dot(normal,normalize(vViewPosition))),2.));")
    }, crystalMat.customProgramCacheKey = () => "bkCrystal";
    const cryst = [],
        glows = [],
        upV = new b(0, 1, 0),
        cluster = (x, y, z, nx, ny, nz, cnt, sz, hue) => {
            let nv = new b(nx, ny, nz).normalize();
            for (let k = 0; k < cnt; k++) {
                let L = sz * (.45 + rnd() * .9) * (k === 0 ? 1.35 : 1),
                    R = L * (.1 + rnd() * .06),
                    g = new ri([
                        [0, 0],
                        [R, .02 * L],
                        [R * 1.05, L * .72],
                        [R * .3, L * .93],
                        [0, L]
                    ].map(([a, c]) => new pe(a, c)), 6).toNonIndexed();
                g.computeVertexNormals();
                let p = g.attributes.position,
                    cl = [],
                    tint = .85 + rnd() * .3;
                for (let j = 0; j < p.count; j++) {
                    let f = (.5 + .7 * p.getY(j) / L) * tint;
                    cl.push(hue[0] * f, hue[1] * f, hue[2] * f)
                }
                g.setAttribute("color", new Ue(cl, 3));
                let dir = nv.clone().add(new b((rnd() - .5) * 1.1, (rnd() - .5) * .6, (rnd() - .5) * 1.1)).normalize();
                k === 0 && dir.copy(nv);
                let qt = new ss().setFromUnitVectors(upV, dir),
                    off = new b((rnd() - .5) * sz * .5, 0, (rnd() - .5) * sz * .5);
                g.applyQuaternion(qt), g.translate(x + off.x - dir.x * .08, y + off.y - dir.y * .08, z + off.z - dir.z * .08), cryst.push(g)
            }
            let sp = new Bn(new Hn({
                map: Kn("rgba(190,180,255,.75)", "rgba(110,90,230,.18)"),
                blending: en,
                depthWrite: !1,
                transparent: !0,
                opacity: sz > .8 ? .55 : .3,
                fog: !1
            }));
            sp.scale.setScalar(sz * 2.6), sp.position.set(x + nv.x * sz * .6, y + nv.y * sz * .6, z + nv.z * sz * .6), root.add(sp), glows.push(sp)
        },
        VIO = [.75, .62, 1],
        ICE = [.55, .78, 1];
    cluster(BCX, 0, BCZ, 0, 1, .25, 9, 1.25, VIO), cluster(1.25, 0, -3.05, .3, 1, 0, 4, .35, ICE), cluster(-3.75, 0, -6.9, .4, 1, .3, 5, .5, VIO), cluster(.9, ceilY(.9, -3.4) + .15, -3.4, 0, -1, 0, 6, .45, ICE), cluster(BKX, 0, BKZ, -.2, 1, -.35, 6, .6, ICE);
    for (const [th, y, cnt, sz, hu] of [
            [2.6, 2.4, 6, .5, VIO],
            [-2.55, 3.1, 5, .45, ICE],
            [1.95, 4.1, 5, .4, ICE],
            [-1.5, 4.4, 4, .4, VIO],
            [.55, 3.6, 5, .45, ICE],
            [-.6, 1.9, 4, .35, VIO],
            [-.35, 2.3, 5, .4, ICE],
            [.4, 3.2, 4, .35, VIO]
        ]) {
        let [x, z] = wallPt(th, y);
        cluster(x * .97, y, z * .97, -Math.sin(th), .45, -Math.cos(th), cnt, sz, hu)
    }
    root.add(new B(Xi(cryst, !1), crystalMat));

    /* ---- lights and air ---- */
    const env = Uo(i, {
            top: [.012, .014, .03],
            horizon: [.016, .018, .03],
            bottom: [.008, .007, .006],
            lamps: [
                [0, 2, -8, 3, 3, 9403903, .9],
                [-3, 1.5, -5, 1, 1, 16755034, .6]
            ]
        }),
        hemi = new os(3818072, 1446156, .7),
        lBig = new Zn(9403903, 30, 16, 1.4),
        lPool = new Zn(8833279, 8, 8, 1.5),
        lBack = new Zn(10140927, 14, 11, 1.5),
        lCand = new Zn(16755034, 6, 7, 1.6);
    lBig.position.set(BCX, 2, BCZ + .8), lPool.position.set(PX, 1.6, PZ), lBack.position.set(BKX + .6, 2.2, BKZ - .5), root.add(hemi, lBig, lCand, lBack), low || root.add(lPool);
    if (!low) {
        let l4 = new Zn(10140927, 12, 11, 1.5);
        l4.position.set(.9, 4.3, -3.4), root.add(l4)
    }
    const dust = No({
        count: low ? 200 : 420,
        radius: 5,
        height: 6,
        color: [.72, .8, 1],
        size: .014,
        near: [PX, 1, PZ],
        rise: .012,
        sway: .3,
        alpha: .55,
        cz: -1
    });
    root.add(dust.points);

    /* ---- the scrying pool ---- */
    const wU = {
            uT: {
                value: 0
            }
        },
        water = new B(new dn(.98, 48), new tn({
            uniforms: wU,
            vertexShader: "varying vec2 vP; varying vec3 vW; void main(){ vP=position.xy; vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }",
            fragmentShader: "uniform float uT; varying vec2 vP; varying vec3 vW; void main(){ float r=length(vP)/0.98; vec2 q=vP*2.0; float t=uT*0.08; vec2 w=q+vec2(sin(q.y*1.7+t*3.0),cos(q.x*1.3-t*2.0))*0.6; float a=atan(w.y,w.x)+t+length(w)*1.8; float m=0.5+0.5*sin(a*2.0+sin(length(w)*5.0-t*4.0)); float m2=0.5+0.5*sin(w.x*2.3+w.y*1.9+t*1.5); float mist=pow(m*m2,1.5)*(1.0-r*r)*0.8; vec3 V=normalize(cameraPosition-vW); float fr=pow(1.0-max(V.y,0.0),3.0); vec3 col=vec3(0.006,0.012,0.026)+vec3(0.5,0.58,0.85)*mist*0.32+vec3(0.22,0.26,0.42)*fr*0.55+vec3(0.45,0.55,0.9)*smoothstep(0.86,1.0,r)*0.07; gl_FragColor=vec4(col,1.0); }"
        }));
    water.rotation.x = -Math.PI / 2, water.position.set(PX, .5, PZ), root.add(water);

    /* ---- Merlin's table ---- */
    const wd = ai(141, [72, 50, 32]),
        woodMat = new we({
            map: wd.map,
            bumpMap: wd.bump,
            bumpScale: 1.2,
            roughness: .82,
            color: 10521208,
            envMapIntensity: .25
        }),
        brass = new we({
            color: 11570750,
            roughness: .35,
            metalness: .9,
            envMapIntensity: 1.2
        }),
        parch = new we({
            color: 14207392,
            roughness: .9,
            envMapIntensity: .2
        }),
        tbl = new Ye,
        add = (g, m, x, y, z) => {
            let me2 = new B(g, m);
            return me2.position.set(x, y, z), tbl.add(me2), me2
        };
    add(new Qe(1.7, .09, .85), woodMat, 0, .78, 0);
    for (const sx of [-.62, .62]) add(new Qe(.12, .72, .62), woodMat, sx, .37, 0);
    add(new Qe(1.3, .08, .08), woodMat, 0, .2, 0), add(new Qe(.5, .02, .34), new we({
        color: 4855328,
        roughness: .7
    }), -.15, .835, .05);
    for (const sx of [-1, 1]) {
        let pg = add(new Qe(.23, .022, .31), parch, -.15 + sx * .118, .852, .05);
        pg.rotation.z = -sx * .07
    }
    add(new $e(.03, .03, .42, 12).rotateZ(Math.PI / 2), parch, .45, .855, -.25);
    for (const [jx, jz, jh] of [
            [.62, .22, .22],
            [.7, .05, .16]
        ]) add(new $e(.055, .06, jh, 14), new we({
        color: 2316326,
        roughness: .12,
        metalness: .1,
        envMapIntensity: 1.5
    }), jx, .825 + jh / 2, jz), add(new $e(.035, .035, .03, 10), woodMat, jx, .84 + jh, jz);
    const arm = new Ye;
    arm.position.set(.32, .98, .18), tbl.add(arm), add(new $e(.015, .05, .16, 10), brass, .32, .9, .18);
    for (const [rx, rz] of [
            [0, 0],
            [Math.PI / 2, 0],
            [Math.PI / 2, Math.PI / 2.6]
        ]) {
        let rg = new B(new An(.12, .006, 6, 40), brass);
        rg.rotation.set(rx, 0, rz), arm.add(rg)
    }
    arm.add(new B(new Pt(.028, 12, 8), brass));
    const flames = [],
        flameTex = Kn("rgba(255,244,210,1)", "rgba(255,150,60,.45)");
    for (const [cx, cz, ch] of [
            [-.62, -.24, .16],
            [-.52, -.3, .1],
            [-.68, -.12, .07]
        ]) {
        add(new $e(.024, .028, ch, 10), new we({
            color: 15655620,
            roughness: .6,
            emissive: 4204560,
            emissiveIntensity: .4
        }), cx, .825 + ch / 2, cz);
        let fl = new Bn(new Hn({
            map: flameTex,
            blending: en,
            depthWrite: !1,
            transparent: !0
        }));
        fl.position.set(cx, .825 + ch + .035, cz), fl.scale.set(.045, .085, 1), tbl.add(fl), flames.push(fl);
        let hl = new Bn(new Hn({
            map: flameTex,
            blending: en,
            depthWrite: !1,
            transparent: !0,
            opacity: .22
        }));
        hl.position.copy(fl.position), hl.scale.setScalar(.38), tbl.add(hl)
    }
    const iron = new we({
            color: 2763298,
            roughness: .5,
            metalness: .6,
            envMapIntensity: .6
        }),
        waxM = new we({
            color: 15655620,
            roughness: .6,
            emissive: 4204560,
            emissiveIntensity: .4
        }),
        stands = [];
    for (const sx of [-1, 1]) {
        let cg = new Ye,
            pc = (g, m, x, y, z) => {
                let mm = new B(g, m);
                return mm.position.set(x, y, z), cg.add(mm), mm
            };
        pc(new $e(.15, .2, .06, 12), iron, 0, .03, 0), pc(new $e(.018, .024, 1.8, 8), iron, 0, .93, 0), pc(new $e(.16, .1, .035, 14), iron, 0, 1.84, 0);
        for (const [cx, cz, ch] of [
                [0, 0, .16],
                [.1, .03, .11],
                [-.08, -.06, .13]
            ]) {
            pc(new $e(.022, .025, ch, 10), waxM, cx, 1.86 + ch / 2, cz);
            let fl = new Bn(new Hn({
                map: flameTex,
                blending: en,
                depthWrite: !1,
                transparent: !0
            }));
            fl.position.set(cx, 1.86 + ch + .035, cz), fl.scale.set(.045, .085, 1), cg.add(fl), flames.push(fl)
        }
        let hl = new Bn(new Hn({
            map: flameTex,
            blending: en,
            depthWrite: !1,
            transparent: !0,
            opacity: .25
        }));
        hl.position.set(0, 2.05, 0), hl.scale.setScalar(.6), cg.add(hl);
        let lt = new Zn(16757866, 9, 8, 1.6);
        lt.position.set(0, 2.25, 0), cg.add(lt), stands.push(lt), cg.position.set(sx * 4.15, 0, -.55), root.add(cg)
    }
    tbl.position.set(TPX, 0, TPZ), tbl.rotation.y = .5, root.add(tbl), tbl.updateMatrixWorld(!0), lCand.position.set(-.6, 1.25, -.2).applyMatrix4(tbl.matrixWorld);

    /* ---- shelves of the reader's own books ---- */
    const shelfWood = new we({
            map: wd.map,
            bumpMap: wd.bump,
            bumpScale: 1.4,
            roughness: .8,
            color: 8418656,
            envMapIntensity: .25
        }),
        shelf = new Ec({
            cases: caseDefs,
            levels: 6,
            levelH: .4,
            baseY: .08,
            depth: CDEP
        });
    shelf.buildWoodwork(shelfWood);
    const atl = n || Rs(t);
    shelf.fill(atl.count, atl.dims, 13), shelf.buildBooks(atl.textures, tx => new kn({
        map: tx,
        vertexColors: !0,
        color: 12169636
    })), shelf.bookMeshes.forEach(bm => {
        let at2 = bm.geometry.attributes,
            nr = at2.normal.array,
            cl = at2.color.array;
        for (let k = 0; k < nr.length; k += 3) nr[k + 1] > .9 && (cl[k] *= .4, cl[k + 1] *= .4, cl[k + 2] *= .4);
        at2.color.needsUpdate = !0
    }), root.add(shelf.group);

    /* ---- Gwenn again: the cloak that takes you back ---- */
    const cloakG = new Ye;
    cloakG.position.set(CLX, 0, CLZ), cloakG.rotation.y = Math.PI, root.add(cloakG);
    {
        let V = new Bt(.74, 1.5, 24, 36),
            re = V.attributes.position,
            Ee = V.attributes.uv;
        for (let ge = 0; ge < re.count; ge++) {
            let ne = Ee.getX(ge),
                Oe = 1 - Ee.getY(ge),
                Ke = Math.min(1, Oe / .22),
                ke = .2 + .8 * Ke * Ke * (3 - 2 * Ke),
                wt = Math.abs(ne - .5) * 2;
            re.setXYZ(ge, (ne - .5) * .74 * ke * (1 + .12 * Oe), -Oe * 1.5 + .035 * wt * wt * Oe - .03 * Math.sin(ne * 9 + 1) * Oe ** 3, .04 + (.045 * Math.sin(ne * Math.PI * 9 + Oe * .8) + .02 * Math.sin(ne * Math.PI * 4 - Oe * 2)) * Math.min(1, Oe / .18) * (.6 + .4 * Oe) + .035 * Oe * Oe - .05 * wt * wt * Math.min(1, Oe / .3) + .05 * Math.max(0, 1 - Oe / .12))
        }
        V.computeVertexNormals();
        let uT = {
                value: 0
            },
            uN = {
                value: 0
            },
            ge = new we({
                color: 13225174,
                roughness: .55,
                metalness: 0,
                envMapIntensity: .6,
                transparent: !0,
                opacity: .62,
                depthWrite: !1,
                side: Mt
            });
        ge.onBeforeCompile = ch => {
            ch.uniforms.bkT = uT, ch.uniforms.bkN = uN, ch.vertexShader = ch.vertexShader.replace("#include <common>", "#include <common>\nvarying vec2 vBkUv;uniform float bkT;").replace("#include <begin_vertex>", "#include <begin_vertex>\nvBkUv=uv;float bkt=1.-uv.y;transformed.z+=sin(bkT*.8+uv.x*3.)*.012*bkt*bkt;transformed.x+=sin(bkT*.6+bkt*2.)*.008*bkt;"), ch.fragmentShader = ch.fragmentShader.replace("#include <common>", "#include <common>\nvarying vec2 vBkUv;uniform float bkT;uniform float bkN;").replace("#include <opaque_fragment>", "float bkE=1.-abs(dot(normal,normalize(vViewPosition)));float bkS=.5+.5*sin(vBkUv.y*38.-bkT*1.6+sin(vBkUv.x*9.+bkT*.7)*2.);diffuseColor.a*=((.3+.7*pow(bkE,1.4))*(1.-.5*bkN)+.15*bkS*bkN)*smoothstep(0.,.04,vBkUv.y);\n#include <opaque_fragment>")
        }, ge.customProgramCacheKey = () => "bkGwenn";
        let cm = new B(V, ge);
        cm.position.set(0, 1.84, 0), cm.renderOrder = 3, cm.onBeforeRender = (Oe, Ke, ke) => {
            uT.value = performance.now() / 1e3;
            let wt = ke.matrixWorld.elements,
                vt = Math.hypot(wt[12] - CLX, wt[13] - 1.2, wt[14] - (CLZ - .25));
            uN.value = Math.min(1, Math.max(0, (2.2 - vt) / 1.4))
        }, cloakG.add(cm);
        let pegM = new we({
                color: 6044190,
                roughness: .7,
                envMapIntensity: .3
            }),
            peg = new B(new $e(.016, .02, .11, 10).rotateX(Math.PI / 2).translate(0, 0, .055), pegM);
        peg.position.set(0, 1.88, 0), cloakG.add(peg);
        let knob = new B(new Pt(.026, 10, 8), pegM);
        knob.position.set(0, 1.885, .115), cloakG.add(knob)
    }

    /* ---- things to touch ---- */
    const pk = (g, x, y, z) => {
            let m = new B(g, new pt);
            return m.visible = !1, m.position.set(x, y, z), root.add(m), m
        },
        picks = [{
            mesh: pk(new $e(1.4, 1.4, .7, 12), PX, .3, PZ),
            type: "use",
            use(V) {
                V.say("You lean over the still water. Silver mist turns slowly beneath the surface, and for a moment it shows a hall of shelves you have never seen\u2026", 7)
            }
        }, {
            mesh: pk(new Qe(1.9, 1.1, 1.1).rotateY(.5), TPX, .55, TPZ),
            type: "use",
            use(V) {
                V.say("An open book in a cramped, ancient hand. Beside it a ring of brass circles turns slowly by itself. The candles have burned low, yet they never seem to get any shorter.", 8)
            }
        }, {
            mesh: pk(new Qe(.9, 1.7, .5), CLX, 1.05, CLZ - .1),
            type: "use",
            use(V) {
                V.say("You draw the silver cloak around your shoulders\u2026", 3), V.goTo("gothic", {
                    color: 8425664,
                    veil: !0,
                    spawn: {
                        x: 6,
                        z: 7.6,
                        yaw: -.77
                    },
                    scale: 1,
                    say: "Moonlight and old stone. The cloak hangs on its peg again, as if it had never moved.",
                    sayFor: 7
                })
            }
        }];

    /* ---- where you can walk ---- */
    const blockers = [
            [PX, PZ, 1.8],
            [TPX, TPZ, 1.2],
            [BCX, BCZ, 1.7],
            [CLX, CLZ, .55],
            [1.25, -3.05, .5],
            [-3.75, -6.9, .7],
            [BKX, BKZ, .75],
            [-4.15, -.55, .4],
            [4.15, -.55, .4]
        ],
        clampXZ = (x, z) => {
            for (const [cx, cz, cr] of blockers) {
                let dx = x - cx,
                    dz = z - cz,
                    d = Math.hypot(dx, dz);
                d < cr && d > 1e-4 && (x = cx + dx / d * cr, z = cz + dz / d * cr)
            }
            for (const k of keep) {
                if (k.top < 3) continue;
                let rx = x - k.ox,
                    rz = z - k.oz,
                    a = rx * k.lx + rz * k.lz,
                    nn = rx * k.nx + rz * k.nz;
                a > -.3 && a < CLEN + .3 && nn < .32 && (x += (.32 - nn) * k.nx, z += (.32 - nn) * k.nz)
            }
            let th = Math.atan2(x, z),
                lim = Rf(th) - .85,
                r = Math.hypot(x, z);
            return r > lim && (x *= lim / r, z *= lim / r), [x, z]
        },
        spawn = {
            x: 0,
            z: 6.2,
            yaw: 0
        };
    return {
        id: "merlin",
        name: "Merlin's Cave",
        root,
        wall: shelf,
        atlas: atl,
        pickables: picks,
        spawn,
        apply() {
            e.background = new De(197640), e.fog = new rs(461072, .03), e.environment = env, i.toneMappingExposure = 1.2, i.shadowMap.enabled = !1, hi.setScene("merlin")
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
            dust.update(tm, sc), wU.uT.value = tm;
            let f = 1 + .08 * Math.sin(tm * 11) + .05 * Math.sin(tm * 23.7 + 1);
            lCand.intensity = 6 * f, stands.forEach((lt, k) => lt.intensity = 9 * (1 + .06 * Math.sin(tm * 9.3 + k * 2) + .04 * Math.sin(tm * 21 + k))), flames.forEach((fl, k) => fl.scale.set(.045 * (1 + .1 * Math.sin(tm * 13 + k)), .085 * f, 1)), arm.rotation.y = tm * .15, arm.children[0].rotation.y = tm * .1;
            let pu = 1 + .07 * Math.sin(tm * .7);
            lBig.intensity = 30 * pu, crystalMat.emissiveIntensity = .9 * pu
        },
        dispose() {
            e.remove(root)
        }
    }
}
