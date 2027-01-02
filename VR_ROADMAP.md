# Bookendless VR roadmap

Audit date: 2026-12-21. Based on reading the bundled code and headless desktop renders of every world
(`?q=high`, SwiftShader). **No headset testing yet.** Scores: Impact (H/M/L), Difficulty (1 easy – 5 hard),
Quest cost (None/Low/Med/High), Regression risk (L/M/H).

## Blocker to raise with Chris

**Recover the readable source for `vr.html`.** The repo only holds the minified bundle. Every change below is
harder and riskier without it. If the original project (from an earlier Claude session or a computer) exists,
commit it under `vr-src/` with its build command. Effort: Chris to locate; then 1 session to wire up.
2026-12-30: explained to Chris (he thought everything was on GitHub).

## Top 15 visual improvements (ranked)

| # | Improvement | World | Impact | Diff. | Quest cost | Risk | Status |
|---|---|---|---|---|---|---|---|
| 1 | Moonlit base lighting so the library is navigable before the candle is lit (was ~1% brightness, 3 of 4 views black) | Gothic | H | 1 | None | L | **Done** (vr-development) |
| 2 | Tone down blown-out brass candlestick (renders as glowing white-yellow blob) — lower emissive / env intensity, add tarnish roughness | Gothic | M | 1 | None | L | **Done** 2026-12-22 (vr-development) |
| 3 | Rabbit Hole reading lamp renders as a flat overexposed white sphere — fabric shade with warm falloff, visible bulb glow inside | Rabbit | H | 2 | Low | L | **Done** 2026-12-23/24: floating globe lanterns shade as frosted glass (12-23); table-lamp shade is lit woven linen with seams, trim and warm falloff (12-24) — check both in headset |
| 4 | Earthen walls and exposed roots between/above shelves; today the room reads as a cylinder of shelves | Rabbit | H | 3 | Low–Med | M | Step 1 done 2026-12-30: daylight from the opening lights the earth and hanging roots above the shelves (they were black). Step 2 done 2026-12-31: the earth and roots in the gaps between cases (and the tiny door's gap) are lit softly at eye level, so they read as earth, not dark wood — check both in headset (gaps too bright or glowing? earth reads as earth?). Still to do: more/thicker roots, maybe roots or stones poking out over the case tops |
| 5 | Hobbit doorway opening is a flat white disc — sky/garden view or graded glow instead | Hobbit | M | 2 | Low | L | **Done** 2026-12-25: painted garden view (sky, hills, cobbled path, flowers, oak) at normal brightness — check in headset; flat, no parallax |
| 6 | Round green door: add wood-plank grain/roughness variation, aged brass knob (currently flat saturated green) | Garden/Hobbit | M | 2 | None | L | **Done** 2026-12-26: painted planks with grain, knots, worn paint, rusty iron bands, bump + roughness maps; tarnished knob — check in headset |
| 7 | Garden ground shows a visible tiling grid on lawns and hills — break repetition (macro variation, second UV scale) | Garden | H | 2 | Low | L | **Done** 2026-12-27: seamless texture, repeating blotches removed on the lawn, soft world-space colour patches on lawn and hill — check in headset (too flat? too dark?) |
| 8 | Faceted low-poly bushes/trees — smooth normals, leaf-card clusters, bark texture | Garden | H | 4 | Med | M | Step 1 done 2027-01-02: tree canopies and bushes are finer, lumpy (leaf-cluster outline) and smooth-shaded, canopies lighter on top and darker underneath; the grassy mound over the little door is smooth instead of faceted — check in headset (trees still look like cartoon blobs? frame rate in the Garden on Quest?). Still to do: leaf texture or leaf cards on canopies, bark on trunks |
| 9 | Gothic stone: cartoon-crisp mortar lines and uniform block size — add CC0 stone PBR (normal + roughness) at low res | Gothic | H | 3 | Low–Med | M || Step 1 done 2027-01-01: procedural stone reworked (varied courses, worn rounded joints, lime-grey mortar, per-block tone, seamless wrap); no asset — check in headset (joints too soft? walls still read as stone?). Step 2 if wanted: CC0 stone normal/roughness map (≤1K) for close-up relief |
| 10 | Stained glass is flat colored diamonds — leaded-glass pattern texture plus faint colored light pool on the floor | Gothic | M | 2 | Low | L | **Done** 2026-12-28: medallion windows with grisaille, lead cames, solder, saddle bars; floor pools coloured by their own window — check in headset (too bright? pools visible?) |
| 11 | Shelf book spines repeat visibly across tall cases — vary heights/lean, add occasional props (bookends, candles) | All | M | 3 | Low | M | |
| 12 | Controller hands are capsule primitives with stitched-glove canvas texture — test on Quest, then consider a CC0 glove GLB | All | H | 4 | Med | H | Step 1 done 2026-12-25: darker leather + visible stitching (Adi saw orange plastic). Shapes/GLB still to do; needs headset |
| 13 | Hobbit chandelier: vines are flat-shaded green capsules; candles lack wax drips | Hobbit | L | 2 | Low | L | |
| 14 | Fireplace: uneven animated firelight on the room (intensity flicker), ember glow on hearth | Hobbit | M | 2 | Low | L | **Done** 2026-12-29: noise-driven flicker with dips and flare-ups (same average brightness), light sways a little; glowing coal bed under the logs; warm glow and stray coals on the hearth stone — check in headset (flicker too busy? embers visible from the room?) |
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
| Round Room: Sofi bumped the round door and was sent straight to the Rabbit Hole (2026-12-25) | **Done** 2026-12-25: two taps to leave, smaller touch box — recheck in headset |
| Round door (2026-12-26): looked great; all portals work; New Orleans church silhouette liked; hands much better | Noted 2026-12-26 |
| Gothic: ambient sound (wind/rain) a bit too loud (2026-12-26) | **Done** 2026-12-26: background air ~7 dB quieter — recheck in headset |
| Hands showed the plain fabric texture on first entry, correct after reload | Open — likely texture load timing; needs repro |
| Fireplace embers, stained glass, quieter Gothic wind (2026-12-29): liked; all merged to `main` with Chris's approval | Noted 2026-12-29 |
| Merlin's Cave entrance looked like a cardboard cut-out: V at the top where two panels meet, outside visible along the edges (2026-12-29) | **Done** 2026-12-29: solid rock rim — recheck in headset |
| Rabbit Hole table lamp shade upside down (Chris's wife, 2026-12-29) | **Done** 2026-12-29 — recheck in headset |
| Rabbit Hole skylight down the earthen shaft (2026-12-30): "looked great"; merged to `main` with Chris's approval (commit bc9d1e6) | Noted 2026-12-30 |
| Rabbit Hole earth between the bookcases (2026-12-31): merged to `main` with Chris's approval ("Merge!"), commit 4d9bb9e (also carried the docs-only commits c140a64, 5130ea4) | Noted 2026-12-31 |
| Nautilus out at sea from Merlin's Cave; stepping toward it takes you to Nemo's undersea library (Chris's idea, 2026-12-31). Look from Verne's own description, not the 1954 film | Step 1 done 2026-12-31: silhouette + "coming soon" message at the end of the sea passage — check in headset (visible enough? too modern-looking?). Step 2: Nemo's library world (ebony and brass cases, leather divans, the great salon window onto the sea) + portal from the passage |
| Library (laptop, app and browser): "Find in Kindle Store" opens Amazon's 503 "SORRY something went wrong" page for every book tried (Left Hand of Darkness, Count of Monte Cristo); searching by hand on Amazon works; phone fine (Chris, 2026-12-31). Library move step 1 went live the same day; this link did not change in the move | 2027-01-01: laptop, phone and TV browser now fine (no change made). **Reopened same day:** on the Quest browser the button still opens Amazon's 503 dog page. Chris's Quest test: only the old `&i=digital-text` link failed (worked after visiting Amazon first). **Done** 2027-01-01: link now uses the Kindle eBooks category (`rh=n%3A154606011`) in library and VR. **Confirmed by Chris 2027-01-01:** "They all three work!" |
| Nautilus off Merlin's Cave (silhouette + dramatic pass): merged to `main` with Chris's approval ("Merge!", 2026-12-31), with the Rabbit Hole/roadmap docs; `main` already had the library move (step 1), merged into `vr-development` first so `main` fast-forwards | Noted 2026-12-31 |
| Gothic stone reworked (roadmap #9 step 1): "That looks great! Merge." Merged to `main` with Chris's approval (2027-01-01), commit fa6b610 | Noted 2027-01-01 |
| Kindle link fix for the Quest browser: fast-laned to `main` 2027-01-01, commit 33b42ef (carried the docs/tools commits a982dd2, f2eeb90, 66f85fb) | Noted 2027-01-01 |
| Cobwebs stand out (bright) | **Closed** 2026-12-23 — Chris confirmed these were the rat whiskers (removed 2026-12-22); nothing else to do |
| Monkey's Paw passage in left-alcove open book | **Done** 2026-12-22 (text only) |
| Hidden object linked to the Monkey's Paw passage | Later — Chris to specify; do not build yet |
| Gwenn passage (Middle Welsh) in right-alcove open book | **Done** 2026-12-22 |
| Gwenn cloak on a peg in the same alcove | **Done** 2026-12-22 (visual only) — check look in headset |
| Cloak becomes a portal to a new Arthurian world (Merlin's Cave or Camelot library) | **First version done** 2026-12-24: Merlin's Cave (Adi's pick). Needs headset pass; see "Merlin's Cave next steps" |

Chris liked: Rabbit Hole table, Gothic candle lighting the books, rats, water basin, tarnished candlestick.

## The literary chain (Chris, 2026-12-24)

Gothic Library → (Gwenn the cloak) → Merlin's Cave → (scrying pool; *A Connecticut Yankee*) → The Pilothouse at the New Orleans
levee (*Life on the Mississippi*) → next: a New Orleans world in the spirit of Anne Rice. **Her books are in copyright:** atmosphere
only (Garden District, above-ground cemeteries, candlelit mansions), no characters, names or quoted text.

Pilothouse v1 limits: no window glass; the city and neighbouring steamboats are simple fogged shapes; no way to sit on the lazy
bench; the river is not visible from inside (you are high up). Good next touches: rain or drips on the roof, a river chart on the
wall, a hint of lights moving on the water.

## Merlin's Cave next steps (after Chris's headset pass)

- Rock walls: still read a little soft/cloudy; a CC0 rock normal map (ambientCG, ≤1K) would add real relief.
- **Sea entrance: first version done 2026-12-26** (Chris's idea). Next: walk out onto the shore; rougher, greyer shore rock; seabirds;
  a castle ruin on the cliff top (Tintagel) if Chris wants it. Check in headset: is the passage easy to find, comfortable to stand in?
- **Nautilus: silhouette done 2026-12-31** (Chris's idea). Next: Captain Nemo's library aboard the Nautilus as a new world, reached
  from the end of the sea passage. Verne's text (1870) is public domain: atmosphere and short quotations are fine.
- Pool: hand-touch ripples (like the Gothic basin). (The pool is now the portal to the Pilothouse.)
- Open book on Merlin's table: real pages (public-domain Malory or Geoffrey of Monmouth passage, Chris to choose).
- Discoverability: nothing yet tells players the Gothic cloak can be touched (the shimmer when near is the only hint).
- Quest: 5 point lights on `low` (crystal, back crystal, table candles, 2 candle stands). Drop one if frame rate suffers.

## Performance notes from the audit

- Gothic Library: ~154 meshes, ~127k triangles, 112 standard materials, real-time point-light shadow on the
  candle (off on Quest `low`). Worth checking draw calls on Quest before adding geometry there.
- All textures are runtime canvas textures (no download cost). New CC0 textures should be ≤1K, shared across meshes.

## Later (Priority 3–4)

Distinct floor plans per world (not more round rooms), hidden chambers, literary mystery books with clues
between worlds (optional, no accounts), new worlds only after the list above is mostly done.
