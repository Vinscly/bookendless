function bkRiver() {
    /* The Pilothouse: river water lapping at the hull, a low harbour hum, old timbers creaking, a distant steamboat whistle now and then. Synthesized. */
    let t0 = st.currentTime,
        srcs = [],
        out = st.createGain();
    out.gain.setValueAtTime(0, t0), out.gain.linearRampToValueAtTime(1, t0 + 2.5), out.connect(ci);
    for (const side of [-.5, .5]) {
        let nz = bkNoise(),
            bp = st.createBiquadFilter(),
            g = st.createGain(),
            p = vc(side),
            l1 = st.createOscillator(),
            a1 = st.createGain(),
            l2 = st.createOscillator(),
            a2 = st.createGain();
        bp.type = "bandpass", bp.frequency.value = 520 + Math.random() * 200, bp.Q.value = 1.1, g.gain.value = .02, l1.frequency.value = .31 + Math.random() * .1, a1.gain.value = .018, l2.frequency.value = .83 + Math.random() * .2, a2.gain.value = .008, l1.connect(a1), a1.connect(g.gain), l2.connect(a2), a2.connect(g.gain), nz.connect(bp), bp.connect(g), g.connect(p), p.connect(out), nz.start(t0, Math.random() * 2), l1.start(t0), l2.start(t0), srcs.push(nz, l1, l2)
    } {
        let nz = Bo(),
            lp = st.createBiquadFilter(),
            g = st.createGain();
        lp.type = "lowpass", lp.frequency.value = 160, g.gain.value = .06, nz.connect(lp), lp.connect(g), g.connect(out), nz.start(t0, Math.random()), srcs.push(nz)
    }
    xc = {
        stop() {
            let q = st.currentTime;
            try {
                out.gain.cancelScheduledValues(q), out.gain.setValueAtTime(out.gain.value, q), out.gain.linearRampToValueAtTime(0, q + .6)
            } catch {}
            setTimeout(() => {
                srcs.forEach(x => {
                    try {
                        x.stop()
                    } catch {}
                });
                try {
                    out.disconnect()
                } catch {}
            }, 700)
        }
    }, Aa(l_, 9, 20), Aa(() => bkWhistle(out), 18, 45)
}

function bkWhistle(out) {
    let t = st.currentTime + .05,
        p = vc(Math.random() * 1.2 - .6),
        lp = st.createBiquadFilter(),
        g = st.createGain(),
        dur = 2.2 + Math.random() * 1.2,
        oscs = [];
    lp.type = "lowpass", lp.frequency.value = 900, g.gain.setValueAtTime(1e-4, t), g.gain.exponentialRampToValueAtTime(.018, t + .35), g.gain.setValueAtTime(.018, t + dur - .6), g.gain.exponentialRampToValueAtTime(1e-4, t + dur);
    for (const f of [196, 247, 294]) {
        let o = st.createOscillator();
        o.type = "sawtooth", o.frequency.setValueAtTime(f * .97, t), o.frequency.linearRampToValueAtTime(f, t + .3), o.connect(lp), o.start(t), o.stop(t + dur + .05), oscs.push(o)
    }
    lp.connect(g), g.connect(p), p.connect(out), setTimeout(() => {
        try {
            lp.disconnect(), g.disconnect(), p.disconnect()
        } catch {}
    }, (dur + .5) * 1e3)
}
