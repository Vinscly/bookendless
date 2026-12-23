# Bookendless VR roadmap

Audit date: 2026-12-21. Based on reading the bundled code and headless desktop renders of every world
(`?q=high`, SwiftShader). **No headset testing yet.** Scores: Impact (H/M/L), Difficulty (1 easy – 5 hard),
Quest cost (None/Low/Med/High), Regression risk (L/M/H).

## Blocker to raise with Chris

**Recover the readable source for `vr.html`.** The repo only holds the minified bundle. Every change below is
harder and riskier without it. If the original project (from an earlier Claude session or a computer) exists,
commit it under `vr-src/` with its build command. Effort: Chris to locate; then 1 session to wire up.

## Top 15 visual improvements (ranked)

| # | Improvement | World | Impact | Diff. | Quest cost | Risk | Status |
|---|---|---|---|---|---|---|---|
| 1 | Moonlit base lighting so the library is navigable before the candle is lit (was ~1% brightness, 3 of 4 views black) | Gothic | H | 1 | None | L | **Done** (vr-development) |
| 2 | Tone down blown-out brass candlestick (renders as glowing white-yellow blob) — lower emissive / env intensity, add tarnish roughness | Gothic | M | 1 | None | L | **Done** 2026-12-22 (vr-development) |
| 3 | Rabbit Hole reading lamp renders as a flat overexposed white sphere — fabric shade with warm falloff, visible bulb glow inside | Rabbit | H | 2 | Low | L | **Partly done** 2026-12-23: the 4 floating globe lanterns (the flat white spheres) now shade as frosted glass with a hot core. Table-lamp shade still to do |
| 4 | Earthen walls and exposed roots between/above shelves; today the room reads as a cylinder of shelves | Rabbit | H | 3 | Low–Med | M | |
| 5 | Hobbit doorway opening is a flat white disc — sky/garden view or graded glow instead | Hobbit | M | 2 | Low | L | |
| 6 | Round green door: add wood-plank grain/roughness variation, aged brass knob (currently flat saturated green) | Garden/Hobbit | M | 2 | None | L | |
| 7 | Garden ground shows a visible tiling grid on lawns and hills — break repetition (macro variation, second UV scale) | Garden | H | 2 | Low | L | |
| 8 | Faceted low-poly bushes/trees — smooth normals, leaf-card clusters, bark texture | Garden | H | 4 | Med | M | |
| 9 | Gothic stone: cartoon-crisp mortar lines and uniform block size — add CC0 stone PBR (normal + roughness) at low res | Gothic | H | 3 | Low–Med | M | |
| 10 | Stained glass is flat colored diamonds — leaded-glass pattern texture plus faint colored light pool on the floor | Gothic | M | 2 | Low | L | |
| 11 | Shelf book spines repeat visibly across tall cases — vary heights/lean, add occasional props (bookends, candles) | All | M | 3 | Low | M | |
| 12 | Controller hands are capsule primitives with stitched-glove canvas texture — test on Quest, then consider a CC0 glove GLB | All | H | 4 | Med | H | Needs headset |
| 13 | Hobbit chandelier: vines are flat-shaded green capsules; candles lack wax drips | Hobbit | L | 2 | Low | L | |
| 14 | Fireplace: uneven animated firelight on the room (intensity flicker), ember glow on hearth | Hobbit | M | 2 | Low | L | |
| 15 | Shelf collision feel: verify in headset that players can stand close enough to read spines without being pushed back | All | M | 2 | None | M | Needs headset |

## Chris's Quest feedback (2026-12-22, first headset pass)

| Item | Status |
|---|---|
| Hand-tracking fingers hollow (inside-out) | **Done** 2026-12-22 |
| Gothic: floating artifact by candlestick (misplaced wick) | **Done** 2026-12-22 |
| Gothic: rat whiskers too bright | **Done** (removed) 2026-12-22 |
| Gothic: bottom 3 shelves glow (book tops) | **Done** 2026-12-22 |
| Gothic: a little too bright overall | **Done** (moonlight −30%) 2026-12-22 — recheck in headset |
| Gothic: basin ripples spill past rim | **Done** 2026-12-22 |
| Hands showed the plain fabric texture on first entry, correct after reload | Open — likely texture load timing; needs repro |
| Cobwebs stand out (bright) | Open — 2026-12-23: no cobweb mesh or texture found in the Gothic code or desktop renders. Need Chris to say where he saw them (world + spot) |
| Monkey's Paw passage in left-alcove open book | **Done** 2026-12-22 (text only) |
| Hidden object linked to the Monkey's Paw passage | Later — Chris to specify; do not build yet |
| Gwenn passage (Middle Welsh) in right-alcove open book | **Done** 2026-12-22 |
| Gwenn cloak on a peg in the same alcove | **Done** 2026-12-22 (visual only) — check look in headset |
| Cloak becomes a portal to a new Arthurian world (Merlin's Cave or Camelot library) | Next big item, once Chris picks the destination |

Chris liked: Rabbit Hole table, Gothic candle lighting the books, rats, water basin, tarnished candlestick.

## Performance notes from the audit

- Gothic Library: ~154 meshes, ~127k triangles, 112 standard materials, real-time point-light shadow on the
  candle (off on Quest `low`). Worth checking draw calls on Quest before adding geometry there.
- All textures are runtime canvas textures (no download cost). New CC0 textures should be ≤1K, shared across meshes.

## Later (Priority 3–4)

Distinct floor plans per world (not more round rooms), hidden chambers, literary mystery books with clues
between worlds (optional, no accounts), new worlds only after the list above is mostly done.
