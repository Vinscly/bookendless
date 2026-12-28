/* Gothic Library stained glass (roadmap #10). Readable source of the code that
   tools/patches/gothic_leaded_glass.py puts into vr.html (minified names: Ap = the window painter,
   St = seeded random, ls = make canvas, Dt = CanvasTexture, mt = SRGBColorSpace).

   Ap(seed): paints one leaded window (384 x 960) in the 13th-century medallion style:
   - a mosaic of small blue/purple pieces in the pointed head with a rosette (six foils round a gold roundel);
   - a lattice of diamond quarries: mostly pale greenish grisaille glass with a painted leaf motif,
     about one in four coloured;
   - three medallions down the middle (ruby ring in 8 pieces, pale fillet, blue ground, gold quatrefoil);
   - a ruby/blue border strip;
   - every piece slightly different in tint, streaky "antique" glass with seed bubbles, grime at the
     edges and foot;
   - real-looking lead cames (soft dark trace paint either side, black core, faint highlight),
     grey solder joints where leads meet, and iron saddle bars across.
   bkGlassPool(canvas, mode): the window's own picture, blurred and faded into a soft ellipse, laid on the
   floor as the moonlight pool under it (mode 0: end window, 1/-1: right/left side windows). */
function Ap(i = 5) {
  let e = St(i), t = 384, n = 960, s = ls(t, n), r = s.getContext("2d"), P = Math.PI * 2,
    C = ["#1c3a78", "#7a1424", "#1f5a3c", "#8a5a14", "#4a2a78", "#2a6a8a", "#a8402a"],
    G = ["#6e786a", "#787a65", "#68736d", "#7a7462"],
    jit = (c, k = .3) => {
      let v = 1 - k / 2 + e() * k, h = parseInt(c.slice(1), 16);
      return `rgb(${Math.min(255, (h >> 16) * v | 0)},${Math.min(255, (h >> 8 & 255) * v | 0)},${Math.min(255, (h & 255) * v | 0)})`
    },
    L = new Path2D, J = [],
    b = 16, y0 = n * .27, fh = n - b - y0, x0 = b, x1 = t - b;
  r.fillStyle = "#10121a", r.fillRect(0, 0, t, n);
  /* head: blue mosaic of small pieces */
  for (let y = 0; y < y0; y += 26) for (let x = x0 - e() * 20, w; x < x1; x += w) {
    w = 18 + e() * 22, r.fillStyle = jit(e() < .8 ? C[0] : C[4], .45), r.fillRect(x, y, w, 26), L.rect(x, y, w, 26)
  }
  /* field: diamond quarries */
  let dw = (x1 - x0) / 4, dh = dw * 1.34;
  r.save(), r.beginPath(), r.rect(x0, y0, x1 - x0, fh), r.clip();
  for (let row = 0, cy = y0; cy < n + dh; row++, cy += dh / 2)
    for (let cx = x0 + (row % 2 ? dw / 2 : 0); cx < x1 + dw; cx += dw) {
      let col = e() < .26, d = new Path2D;
      d.moveTo(cx, cy - dh / 2), d.lineTo(cx + dw / 2, cy), d.lineTo(cx, cy + dh / 2), d.lineTo(cx - dw / 2, cy), d.closePath();
      r.fillStyle = jit(col ? C[Math.floor(e() * C.length)] : G[Math.floor(e() * G.length)], col ? .3 : .18), r.fill(d), L.addPath(d);
      J.push([cx, cy - dh / 2]);
      if (!col) {
        /* painted grisaille: a four-leaf sprig */
        r.strokeStyle = "rgba(52,38,22,.4)", r.lineWidth = 2.2, r.beginPath();
        for (let k = 0; k < 4; k++) {
          let a = k * P / 4 + P / 8;
          r.moveTo(cx, cy), r.quadraticCurveTo(cx + Math.cos(a) * 18 - Math.sin(a) * 9, cy + Math.sin(a) * 22 + Math.cos(a) * 9, cx + Math.cos(a) * 22, cy + Math.sin(a) * 28)
        }
        r.stroke(), r.fillStyle = "rgba(52,38,22,.35)", r.beginPath(), r.arc(cx, cy, 4, 0, P), r.fill()
      }
    }
  r.restore();
  /* three medallions */
  let R = Math.min((x1 - x0) * .42, fh / 6 * .92);
  for (let k = 0; k < 3; k++) {
    let cx = t / 2, cy = y0 + fh * (k + .5) / 3;
    for (let q = 0; q < 8; q++) {
      r.fillStyle = jit(C[1], .3), r.beginPath(), r.arc(cx, cy, R, q * P / 8, (q + 1) * P / 8), r.arc(cx, cy, R * .82, (q + 1) * P / 8, q * P / 8, !0), r.closePath(), r.fill();
      let a = q * P / 8;
      L.moveTo(cx + Math.cos(a) * R * .82, cy + Math.sin(a) * R * .82), L.lineTo(cx + Math.cos(a) * R, cy + Math.sin(a) * R), J.push([cx + Math.cos(a) * R, cy + Math.sin(a) * R])
    }
    r.fillStyle = jit(G[1], .1), r.beginPath(), r.arc(cx, cy, R * .82, 0, P), r.fill();
    r.fillStyle = jit(C[0], .2), r.beginPath(), r.arc(cx, cy, R * .74, 0, P), r.fill();
    for (let rr of [R, R * .82, R * .74]) L.moveTo(cx + rr, cy), L.arc(cx, cy, rr, 0, P);
    let f = (k + Math.floor(i)) % 2 ? C[3] : C[2];
    for (let q = 0; q < 4; q++) {
      let a = q * P / 4, px = cx + Math.cos(a) * R * .27, py = cy + Math.sin(a) * R * .27;
      r.fillStyle = jit(f, .25), r.beginPath(), r.arc(px, py, R * .27, 0, P), r.fill(), L.moveTo(px + R * .27, py), L.arc(px, py, R * .27, 0, P)
    }
    r.fillStyle = jit(C[6], .2), r.beginPath(), r.arc(cx, cy, R * .13, 0, P), r.fill(), L.moveTo(cx + R * .13, cy), L.arc(cx, cy, R * .13, 0, P)
  }
  /* rosette in the head */
  {
    let cx = t / 2, cy = n * .12;
    r.fillStyle = jit(C[0], .15), r.beginPath(), r.arc(cx, cy, 104, 0, P), r.fill(), L.moveTo(cx + 104, cy), L.arc(cx, cy, 104, 0, P);
    for (let q = 0; q < 6; q++) {
      let a = q * P / 6 - P / 4, px = cx + Math.cos(a) * 62, py = cy + Math.sin(a) * 62;
      r.fillStyle = jit(C[[1, 3, 2][q % 3]], .25), r.beginPath(), r.arc(px, py, 34, 0, P), r.fill(), L.moveTo(px + 34, py), L.arc(px, py, 34, 0, P)
    }
    r.fillStyle = jit(C[3], .15), r.beginPath(), r.arc(cx, cy, 24, 0, P), r.fill(), L.moveTo(cx + 24, cy), L.arc(cx, cy, 24, 0, P)
  }
  /* border strip */
  for (let y = 0, q = 0; y < n; y += 44, q++) for (let x of [0, t - b]) r.fillStyle = jit(C[q % 2 ? 0 : 1], .3), r.fillRect(x, y, b, 44), L.rect(x, y, b, 44);
  for (let x = 0, q = 0; x < t; x += 44, q++) r.fillStyle = jit(C[q % 2 ? 0 : 1], .3), r.fillRect(x, n - b, 44, b), L.rect(x, n - b, 44, b);
  L.rect(x0, y0, x1 - x0, fh);
  /* antique glass: streaks, seed bubbles, smudges */
  for (let k = 0; k < 240; k++) {
    let x = e() * t, y = e() * n, len = 60 + e() * 260, w = (e() - .5) * 30;
    r.strokeStyle = e() < .5 ? `rgba(255,250,235,${.03 + e() * .05})` : `rgba(0,0,0,${.04 + e() * .06})`, r.lineWidth = 1 + e() * 3,
      r.beginPath(), r.moveTo(x, y), r.bezierCurveTo(x + w, y + len / 3, x - w, y + len * 2 / 3, x + w * .5, y + len), r.stroke()
  }
  for (let k = 0; k < 520; k++) r.fillStyle = `rgba(255,255,240,${.08 + e() * .12})`, r.beginPath(), r.arc(e() * t, e() * n, .6 + e() * 1.3, 0, P), r.fill();
  for (let k = 0; k < 260; k++) r.globalAlpha = .04 + e() * .07, r.fillStyle = e() < .7 ? "#1a1814" : "#bcc4d6", r.beginPath(), r.arc(e() * t, e() * n, 3 + e() * 12, 0, P), r.fill();
  r.globalAlpha = 1;
  let g = r.createLinearGradient(0, n * .72, 0, n);
  g.addColorStop(0, "rgba(22,18,12,0)"), g.addColorStop(1, "rgba(22,18,12,.45)"), r.fillStyle = g, r.fillRect(0, 0, t, n);
  g = r.createLinearGradient(0, 0, t, 0);
  g.addColorStop(0, "rgba(22,18,12,.3)"), g.addColorStop(.12, "rgba(22,18,12,0)"), g.addColorStop(.88, "rgba(22,18,12,0)"), g.addColorStop(1, "rgba(22,18,12,.3)"), r.fillStyle = g, r.fillRect(0, 0, t, n);
  /* lead cames: trace paint, core, highlight */
  r.lineJoin = "round";
  r.strokeStyle = "rgba(10,9,8,.32)", r.lineWidth = 12, r.stroke(L);
  r.strokeStyle = "#0a0b0e", r.lineWidth = 5, r.stroke(L);
  r.strokeStyle = "rgba(150,154,165,.22)", r.lineWidth = 1.3, r.stroke(L);
  for (let [x, y] of J) r.fillStyle = "#2c2e34", r.beginPath(), r.arc(x, y, 3.8, 0, P), r.fill(), r.fillStyle = "rgba(190,192,200,.35)", r.beginPath(), r.arc(x - 1, y - 1, 1.4, 0, P), r.fill();
  /* iron saddle bars */
  for (let k = 0; k < 5; k++) {
    let y = Math.round(y0 + fh * k / 5) - 3;
    r.fillStyle = "rgba(0,0,0,.3)", r.fillRect(0, y + 6, t, 4), r.fillStyle = "#060608", r.fillRect(0, y, t, 7)
  }
  let u = new Dt(s);
  return u.colorSpace = mt, u.anisotropy = 4, u
}

function bkGlassPool(src, mode) {
  let W = 128, H = 128, c = ls(W, H), x = c.getContext("2d"), sw = src.width, sh = src.height;
  x.fillStyle = "#000", x.fillRect(0, 0, W, H), x.filter = "blur(5px)";
  mode ? x.setTransform(0, mode * H / sw, mode * W / sh, 0, mode > 0 ? 0 : W, mode > 0 ? 0 : H) : x.setTransform(W / sw, 0, 0, -H / sh, 0, H);
  x.drawImage(src, 0, 0), x.setTransform(1, 0, 0, 1, 0, 0), x.filter = "none";
  /* lift the glass colours towards moonlight so the pool is soft, not a slide projection */
  x.globalCompositeOperation = "lighter", x.fillStyle = "rgba(40,48,70,1)", x.fillRect(0, 0, W, H);
  x.globalCompositeOperation = "destination-in";
  let g = x.createRadialGradient(W / 2, H / 2, 0, W / 2, H / 2, W / 2);
  g.addColorStop(0, "rgba(0,0,0,.95)"), g.addColorStop(.45, "rgba(0,0,0,.55)"), g.addColorStop(1, "rgba(0,0,0,0)"), x.fillStyle = g, x.fillRect(0, 0, W, H);
  let t = new Dt(c);
  return t.colorSpace = mt, t
}
