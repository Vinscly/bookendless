function bkCave() {
    /* Merlin's Cave: low cave air, a faint hum, slow echoing drips, rare soft crystal chimes. All synthesized, no audio files. */
    let t0 = st.currentTime,
        srcs = [],
        out = st.createGain();
    out.gain.setValueAtTime(0, t0), out.gain.linearRampToValueAtTime(1, t0 + 2.5), out.connect(ci); {
        let nz = Bo(),
            lp = st.createBiquadFilter(),
            g = st.createGain(),
            lf = st.createOscillator(),
            la = st.createGain();
        lp.type = "lowpass", lp.frequency.value = 220, g.gain.value = .07, lf.frequency.value = .05, la.gain.value = .035, lf.connect(la), la.connect(g.gain), nz.connect(lp), lp.connect(g), g.connect(out), nz.start(t0, Math.random()), lf.start(t0), srcs.push(nz, lf)
    } {
        let o1 = st.createOscillator(),
            g1 = st.createGain();
        o1.type = "sine", o1.frequency.value = 55, g1.gain.value = .012, o1.connect(g1), g1.connect(out), o1.start(t0), srcs.push(o1)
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
    }, Aa(c_, 2, 6), Aa(() => bkChime(out), 9, 22)
}

function bkChime(out) {
    let t = st.currentTime + .05,
        p = vc(Math.random() * 1.6 - .8),
        g = st.createGain(),
        f0 = [1318.5, 1567.98, 1760, 2093][Math.floor(Math.random() * 4)];
    g.gain.setValueAtTime(1e-4, t), g.gain.exponentialRampToValueAtTime(.025, t + .01), g.gain.exponentialRampToValueAtTime(1e-4, t + 2.6);
    for (const m of [1, 2.76, 5.4]) {
        let o = st.createOscillator(),
            og = st.createGain();
        o.frequency.value = f0 * m, og.gain.value = m === 1 ? 1 : .25 / m, o.connect(og), og.connect(g), o.start(t), o.stop(t + 2.7)
    }
    g.connect(p), p.connect(out), setTimeout(() => {
        try {
            g.disconnect(), p.disconnect()
        } catch {}
    }, 3200)
}
