# Changelog — Bookendless VR

## 2027-01-02 — vr-development

### Garden: smooth, lumpy tree canopies and bushes instead of faceted low-poly blobs (roadmap #8, step 1)
- **Problem:** every tree canopy was a coarse 9x6-segment sphere (polygon outline, visible facets), the six bushes by the door were
  perfectly round spheres, and the grassy mound over the little door was flat-shaded triangles.
- **Fix:** canopies are finer spheres (20x15 on `high`, 14x10 on `low`) pushed in and out by a smooth noise, so each one has a
  lumpy leaf-cluster outline; normals are averaged so they shade smoothly; canopy colour is a little lighter on top and darker
  underneath (soft self-shadow) with a faint dapple. Bushes get the same lumps (20x14 / 14x10). The mound keeps its shape and
  colour but is now smooth-shaded. Tree positions, sizes and colours are unchanged (same random sequence).
- **Not changed:** grass, flowers, hills, sky, the round door, the little door, lighting, every other world.
- **Performance:** no new lights, textures, materials or draw calls (canopies are still one merged mesh). More triangles in that
  one mesh: roughly +13k on `low` (Quest), +45k on `high`. Built once at load. `vr.html` +1.2 KB. Not measured on Quest.
- **Code:** `tools/patches/garden_smooth_greenery.py` (four exact, single-match replacements; readable inside). **Assets:** none.
- **Test (headless Chrome, SwiftShader):** all six worlds at `q=high` and `q=low` (4 views each). No page errors (only the old
  404). Only the Garden changed; every other world within render noise (≤0.93/255). Image:
  `vr-reports/2027-01-02/garden_greenery_before_after.png`. **Not tested in a headset.**
- **Known limitation:** canopies are still solid shapes with no leaf texture; up close they read as soft, rounded blobs rather
  than foliage. Step 2: leaf texture or leaf cards, bark on trunks.

## 2027-01-01 — fast lane (Chris's report)

### "Find in Kindle Store" works in the Quest browser
- **Chris:** on the Quest browser the button opened Amazon's 503 "Sorry, something went wrong" dog page; laptop, phone and TV fine.
- **Test (Chris, Quest, `tools/kindle-link-test.html`):** the old link (`/s?k=…&i=digital-text`) gave the dog page unless the
  browser had visited Amazon first; plain search, the Kindle eBooks category (`rh=n:154606011`) and the old `/gp/search` address
  all worked first time.
- **Fix:** the button now searches the Kindle eBooks category: `https://www.amazon.com/s?k=<title author>&rh=n%3A154606011`.
  Same change in the library (`library.html`) and in VR (`vr.html`, the book card's Kindle link). Nothing else changed.
- **Test:** all six worlds at `q=high` and `q=low`: no page errors (only the old 404), no visual change (Garden ≤6.2/255 from moving grass).

## 2027-01-01 — vr-development

### Gothic Library: hand-dressed stone instead of cartoon-crisp blocks (roadmap #9)
- **Problem:** every stone surface in the Gothic Library (walls, pillars, arches, ribs, floor flags) came from one texture with
  identical course heights, a hard near-black line round every block and flat faces, so the room read like a cartoon grid.
  The texture also had a seam at its left/right edge.
- **Fix:** a new generator (still made in code, same 512x512 size, same materials): course heights vary, block widths vary
  more and wrap seamlessly; joints are narrower or wider per block with worn, slightly wandering edges; the mortar is a dirty
  lime grey instead of black; each block's edge is rounded (darkens gradually, and the bump map slopes into the joint instead
  of stepping); each block has its own tone, tint, a gentle gradient and fine pitting. Cracks and green damp streaks kept.
  Average brightness of the stone kept close to before so the moonlight/candle balance Chris approved doesn't shift.
- **Not changed:** lighting, geometry, books, candle, rats, bats, glass, basin, cloak portal, every other world.
- **Performance:** no new lights, textures, materials, geometry or draw calls. The texture is still built once at load (a
  little more work per pixel; not measured on Quest). `vr.html` +1 KB.
- **Code:** `tools/patches/gothic_stone.py` (one exact, single-match replacement of the stone generator; readable inside).
  **Assets:** none.
- **Test (headless Chrome, SwiftShader):** all six worlds at `q=high` and `q=low` (4 views each) plus 7 Gothic close-ups and
  4 candle-lit views at each quality. No page errors (only the old 404). Gothic views change only in the stone (mean
  brightness within ±2/255 moonlit, ±2 candle-lit). Other worlds within render noise (≤1.3/255; Garden `low` ≤6.6 from moving
  grass). Image: `vr-reports/2027-01-01/gothic_stone_before_after.png`. **Not tested in a headset.**
- **Known limitation:** held right up against a pillar with the candle, the stone texture is magnified and the soft joints
  look blurry (the old ones looked like pen lines); a real CC0 stone normal map would fix that and is the next step if wanted.

## 2026-12-31 (2) — vr-development (Chris's idea)

### Merlin's Cave: the Nautilus lies out at sea, seen from the sea entrance (step 1 of 2)
- **Chris:** "What if, out in the sea, visible from Merlin's cave, is a silhouette of the Nautilus. When you step out of the cave
  toward Nemo's ship the Librarian is transported to Nemo's undersea library aboard the Nautilus!" He chose: the silhouette and a
  "coming soon" moment first, the library next; the look from Verne's own description (*Twenty Thousand Leagues Under the Seas*,
  1870, public domain), not the 1954 film's design.
- **What's new:** about 54 m out, Captain Nemo's ship lies low on the swell, its bow angled toward you: a long spindle-shaped iron
  hull tapering to points, its plates overlapping "like the scales of a large reptile" (Verne), the flat platform with two low
  lens housings (the pilot's cage forward, the lantern aft) and an iron ram at the waterline. The electric light flares at the
  lantern and glows cold blue in the water by the stern, pulsing slowly; surf breaks round the hull; a faint brighter patch in
  the mist far behind sets it off. It rolls and pitches slowly and heavily. Its own, lighter mist keeps it dark against the sea mist.
  (Same day: first a plain grey silhouette; then, with Chris, a "dramatic pass" that stays with Verne's description and avoids the
  1954 film's design.)
- **Coming soon:** walk to the end of the sea passage (or touch the opening) and the cave says: "Far out in the mist a long, dark
  shape lies low on the swell, too still for a whale. A pale light glows beneath the water at one end. The Nautilus. Captain Nemo's
  library is not open to visitors yet." (once per visit to the mouth). No portal yet; that comes with the library.
- **Performance:** +5 draw calls (one merged hull mesh, unlit; three glow sprites; one surf ring), about 3k triangles (`high`) /
  1.8k (`low`), one 256x128 and one 128x128 canvas texture made once. No lights, no shadows. `vr.html` +9 KB.
- **Code:** `tools/patches/merlin_nautilus.py` (four exact, single-match replacements, readable code inside). **Assets:** none.
- **Test (headless Chrome, SwiftShader):** all six worlds at `q=high` and `q=low` (4 views each) plus five views from the cave
  and the sea passage at both qualities. No page errors (only the old 404). Every world's standard views unchanged within render
  noise (≤0.8/255; Garden from moving grass). The message appears at the end of the passage. Image:
  `vr-reports/2026-12-31/merlin_nautilus_before_after.png`. **Not tested in a headset.**

## 2026-12-31 — vr-development

### Rabbit Hole: the earth between the bookcases reads as earth at eye level (roadmap #4, step 2)
- **Problem:** the bookcases stand a hand's width apart, and the wide gap by the tiny door is about 0.7 m. Through them you should
  see the burrow's earth wall and the roots hanging in it, but the lanterns don't reach in there, so each gap was a near-black,
  red-brown strip next to the dark wooden case sides. From eye level the room still read as one wooden cylinder of shelves.
- **Fix:** the earth shader added on 12-30 gets a second term below the top of the shelves: a soft warm fill, as if lantern light
  bounced off the books into the gaps. It is a little greyer and less saturated than the firelit wood, so the soil, its pebbles and
  the hanging roots now show as earth. It fades out from ~10.6 m to the shelf top, where the 12-30 daylight takes over.
  The tiny door's gap is now a lit earth wall too, so the door is a little easier to spot.
- **Not changed:** books, shelves, lanterns, the lamp, the floor, the tiny door and its portal, every other world.
- **Performance:** no new lights, textures, geometry or draw calls; a few more shader instructions in the existing earth program
  (same on `low` and `high`). `vr.html` +0.2 KB.
- **Code:** `tools/patches/rabbit_earth_gaps.py` (one exact, single-match replacement plus the shader cache key; readable GLSL
  inside). **Assets:** none.
- **Test (headless Chrome, SwiftShader):** all six worlds at `q=high` and `q=low` (4 views each), eight gap close-ups and three
  upward Rabbit Hole views, before vs after. No page errors (only the old 404). Rabbit Hole views brighter only in the gaps (mean
  +1 to +2.4/255). Other worlds within render noise (≤1.1/255; Garden ≤5.4, and two "before" renders of Garden differ by up to 9.4
  from moving grass). Gothic candle-lit views not re-shot (Gothic code untouched).
  Image: `vr-reports/2026-12-31/rabbit_earth_gaps_before_after.png`. **Not tested in a headset.**

## 2026-12-30 (2) — process (Chris's go-ahead)

- **Shipping:** reports now end with "Ready to ship: reply 'merge'" or "Needs a headset look first"; approvals can stack ("merge all");
  fast lane for small fixes to bugs Chris reported (rules in `CLAUDE.md`, "Shipping to `main`").
- **Testing:** the render check is now in the repo: `tools/render_worlds.js` and `tools/compare_renders.py` (see `VR_TESTING.md`).
- No change to `vr.html`.

## 2026-12-30 — vr-development

### Rabbit Hole: daylight falls down the earthen shaft above the shelves (roadmap #4, step 1)
- **Problem:** above the bookcases (top shelf ~12 m) the shaft is bare earth with hanging roots up to the sky opening at 20 m, but
  nothing lit it: the lanterns hang at 2–10 m and the spotlight is a narrow downward beam. Looking up, the earth and roots were
  black, so the room read as a cylinder of shelves with a hole cut in the top.
- **Fix:** a small shader step on the Rabbit Hole's two earth materials (shaft wall, and the roots/earth between cases) adds cool
  daylight from the open sky: strongest at the rim, fading out by ~11.5 m, just below the top of the shelves. Upward-facing surfaces
  (root tops, clods) catch more of it, so the hanging roots and the rough earth around the opening now read as shapes.
- **Not changed:** anything at eye level (spawn views identical within render noise), the lanterns, spotlight, sky, every other world.
- **Performance:** no new lights, textures, geometry or draw calls; a few shader instructions per pixel on the two earth materials
  (one extra shader program). Same on `low` and `high`. `vr.html` +0.7 KB.
- **Code:** `tools/patches/rabbit_skylight_shaft.py` (one exact, single-match replacement, readable code inside). **Assets:** none.
- **Test (headless Chrome, SwiftShader):** all six worlds at `q=high` and `q=low` (4 views each) plus three upward Rabbit Hole views at
  both qualities, before vs after. No page errors (only the old 404). Spawn views of every world within render/animation noise (mean
  pixel difference ≤0.95/255, Garden ≤3.1 from moving grass). Gothic candle-lit views not re-shot (Gothic code untouched).
  Image: `vr-reports/2026-12-30/rabbit_skylight_before_after.png`. **Not tested in a headset.**

## 2026-12-29 (2) — vr-development (Chris's headset feedback)

### Merlin's Cave: the sea entrance has a solid rock rim (no more cardboard cut-out)
- **Chris:** "Merlin's cave entrance looks like a cardboard cutout. There is an inverted V shape at the top of the entrance where two
  panels come together. Also, I can see 'outside' along the edges of the cave entrance."
- **Cause:** the arch was only the inner ends of the two outside cliff sheets, paper-thin and lit for daylight, so from inside they read
  as a flat black cut-out. The two sheets met in a step at the top (the V), and slivers of sky showed between them and the cave tunnel.
- **Fix:** a thick rock rim lines the opening: it grows out of the tunnel walls, curves in to a rough lip and lines the opening for about
  a metre, ending just past the cliff sheets. It uses the cave's own rock texture, bump and lighting, and is merged into the cave's rock
  mesh. The opening (about 1.9 m wide, 1.95 m high) is a little smaller than the old arch, so the sheet edges, the V and the gaps are
  hidden behind rock. Grey daylight now spills in through the mouth onto the rim, passage walls and floor, fading out about 3 m inside.
  This is a shader effect, not a light, and it is stronger on `low`, where the passage was nearly black because there is no daylight
  light. You can still walk to the same spot just inside the mouth; a walking limit stops you stepping into the rim's sides.
- **Performance:** about +800 triangles (`low`) / +1,200 (`high`) in an existing mesh; a few shader instructions per pixel on the
  cave rock and floor; no new draw calls, lights or textures.
- **Code:** `tools/patches/merlin_mouth_rim.py` (two exact, single-match replacements, readable code inside).

### Rabbit Hole: the table lamp's shade is the right way up
- **Spotted by Chris's wife:** the shade was upside down (narrow at the bottom, wide at the top, like a funnel).
- **Fix:** the shade is turned over about its middle, so it is wide at the bottom and narrow at the top, in the same place. Linen, seams,
  trim and glow are unchanged. **Code:** `tools/patches/rabbit_lampshade_flip.py` (one exact replacement).

- **Assets:** none. **Test (headless Chrome, SwiftShader):** all six worlds at `q=high` and `q=low`, nine views of the cave mouth at
  both qualities, four lamp close-ups, before vs after. No page errors. Image: `vr-reports/2026-12-29/feedback_fixes_before_after.png`.
  **Not tested in a headset.**

## 2026-12-29 — vr-development

### Round Room fireplace: uneven firelight and glowing embers (roadmap #14)
- **Problem:** the fire's light pulsed with two fixed sine waves, a steady, machine-like shimmer. The firebox floor under the logs
  was plain grey stone and the hearth stone in front had nothing on it, so the fire looked like logs placed on a lit shelf.
- **Fix:** (1) the flicker now comes from smooth noise (slow swells, quicker flutter, fast crackle), shaped so the fire mostly burns
  steady with occasional dips and flare-ups; the light also sways a few centimetres, so lit edges breathe. Average brightness is the
  same as before (9.0 → 9.0; range 7.5–10.5 → 7.2–10.8). (2) A bed of charcoal and glowing coals under the logs, with a second
  layer of the same coals pulsing out of step, so single coals seem to brighten and fade. (3) A soft warm glow and a few stray coals
  on the hearth stone just in front of the opening. Embers and glow follow the flicker and brighten during the fire surge into the
  Gothic Library.
- **Not changed:** flames, logs, the fire portal and its surge, every other light, every other world.
- **Performance:** +3 small transparent quads (+3 draw calls), two 256×128 canvas textures made once when the Round Room is built.
  No new lights, shaders or shadows. `vr.html` +2.7 KB.
- **Code:** `tools/patches/hobbit_firelight.py` (three exact, single-match replacements, readable code inside). **Assets:** none.
- **Docs:** also fixed a stray table cell in roadmap row #10.
- **Test (headless Chrome, SwiftShader):** all six worlds at `q=high` and `q=low` (4 views each) plus eight fireplace views, before vs
  after. No page errors (only the old 404). Only the fireplace changed; other worlds within render/animation noise (mean pixel
  difference ≤1.5/255, Garden ≤4.7 from moving grass). Gothic candle-lit views not re-shot (Gothic code untouched).
  Image: `vr-reports/2026-12-29/hobbit_firelight_before_after.png`. **Not tested in a headset.**

## 2026-12-28 — vr-development

### Gothic Library: real leaded stained glass, faintly coloured moonlight on the floor (roadmap #10)
- **Problem:** the three window designs were rows of flat, evenly coloured diamonds on black with plain black lines and a ring
  of discs at the top. They read as a game texture, not old glass. The light pools under the windows were a plain blue-white glow.
- **Fix:** each window is now painted (in code) as a 13th-century medallion window: a blue mosaic head with a rosette (six foils
  round a gold roundel); pale greenish grisaille diamonds with a painted leaf sprig, about one in four coloured; three medallions
  down the middle (ruby ring, pale fillet, blue ground, gold or green quatrefoil); a ruby/blue border. Every piece has its own tint,
  the glass is streaky with seed bubbles and grime at the edges and foot, the leads have dark trace paint, a black core and a faint
  highlight, with solder joints, and iron saddle bars cross the window. The floor pool under each window is now made from that
  window's own picture, blurred, softened toward moonlight blue and faded out, so the light on the floor is faintly coloured.
- **Brightness:** the glass canvas averages about the same as before (the pale glass was dimmed after a first render looked a
  little bright); a close view of the end window renders ~12% darker on average, other views unchanged.
- **Not changed:** window shapes and frames, moonlight, light shafts, pool sizes and opacity, every other world.
- **Performance:** window textures 384×960 instead of 256×640 (3 textures, ~+3.3 MB GPU memory incl. mipmaps), plus seven 128×128
  pool textures in place of seven 128×128 glow textures. All made once when the Gothic Library is built. No new geometry, lights,
  shaders or draw calls. `vr.html` +5 KB.
- **Code:** `tools/patches/gothic_leaded_glass.py` (Ap() replaced, three exact single-match replacements; readable source in
  `tools/patches/gothic_leaded_glass.js`). **Assets:** none.
- **Test (headless Chrome, SwiftShader):** all six worlds at `q=high` and `q=low` (4 views each) plus six Gothic window views, before
  vs after. No page errors (only the old 404). Only the Gothic windows changed; other worlds within animation noise (Garden grass and
  Rabbit Hole lanterns move between frames). Image: `vr-reports/2026-12-28/gothic_leaded_glass_before_after.png`.
  **Not tested in a headset.**

## 2026-12-27 — vr-development

### Garden: no more chequerboard lawn (roadmap #7)
- **Problem:** past the tall grass, the Garden lawn read as a dark green chequerboard of ~1.5 m squares lined up to the horizon.
  The grass texture's big light/dark blotches were cut off at the tile edges (hard seams) and repeated identically 220 times across.
- **Fix:** (1) the blotches are now painted wrapped round the tile edges, so the texture tiles without seams; (2) on the lawn a small
  shader step takes the texture's own big blotches out (keeping the fine blades) and replaces them with soft, non-repeating patches
  from world-space noise: broad lusher/drier areas (~5–20 m) and small clumps (~0.5–1.5 m). The hobbit-hole hill keeps its mottled
  look and just gets the broad colour patches.
- **Not changed:** tall grass, flowers, trees, distant hills, the door, every other world.
- **Performance:** two extra texture reads and four cheap noise lookups per pixel on the lawn and the hill; no new textures, geometry,
  lights or draw calls. On WebGL1 browsers the blotch removal is skipped (guarded), the rest still applies. `vr.html` +1.3 KB.
- **Code:** `tools/patches/garden_ground_variation.py` (four exact, single-match replacements). **Assets:** none.
- **Test (headless Chrome, SwiftShader):** all six worlds at `q=high` and `q=low` (4 views each, Garden 8), plus three raised views
  of the lawn, before vs after. No page errors (only the old 404). Only the Garden changed (other worlds within render noise, mean
  pixel difference ≤1/255). Image: `vr-reports/2026-12-27/garden_ground_variation_before_after.png`. **Not tested in a headset.**

## 2026-12-26 — vr-development

### Merlin's Cave: a sea entrance onto a rocky shore and a misty sea
- **Chris's idea:** Merlin's cave is on the coast. Open an entrance with a rocky shoreline and a misty ocean fading into the distance.
- **What you see:** a passage opens in the cave wall, to your right as you arrive (past the cloak). Daylight glows in it. Walk in
  and you can stand just inside the mouth, under a dark rock arch, looking out over a rock platform with boulders running down to a
  grey sea. Surf foam washes along the rocks, grass-topped cliffs curve out to headlands on both sides, and sea stacks stand in the
  water, each fainter than the last, until sea and sky melt into the mist. Touch the opening for a line of text. Soft surf joins the
  cave sound. You can't walk out onto the shore (yet).
- **How:** the cave wall is pushed out into a short tunnel and its far end is cut open; the floor runs through it. The outside is one
  mesh with lighting painted into it (no real lights), plus an animated sea, a sky dome and foam strips. Two boulders and nothing else
  in the cave moved (rocks that blocked the passage are left out; the cave's random layout is otherwise unchanged).
- **Performance:** about +12k triangles on `q=low` (finer cave wall grid plus the outside), +4 draw calls, no new lights on `low`
  (one soft daylight light in the passage on `high`), one 256×64 foam texture. Built once on entry.
- **Code:** `tools/patches/merlin_sea_entrance.py` (16 exact, single-match replacements, readable code inside). **Assets:** none.
- **Test (headless Chrome):** Merlin's Cave at `q=high`/`q=low` from the arrival point, the far end, the passage and the mouth (out,
  left, right, back); all six worlds at both qualities: no page errors (only the old 404), only Merlin's Cave changed. Image:
  `vr-reports/2026-12-26/merlin_sea_entrance.png`. **Not tested in a headset; surf not listened to.**

### Gothic Library: quieter background air (Chris's headset feedback)
- **Reported by Chris (Quest, 2026-12-26):** the ambient sound in the Gothic Library (wind or rain?) was a bit too loud.
- **Cause:** the constant bed of filtered noise (it sounds like wind) peaked about 3× louder than the cave air in Merlin's Cave.
- **Fix:** its level goes from 0.16 ± 0.09 to 0.07 ± 0.04, about 7 dB quieter, the same as the cave air. It still slowly rises and falls.
  Rat squeaks, bat chirps, scratching and wing sounds are unchanged.
- **Code:** `tools/patches/gothic_ambience_quieter.py` (one exact, single-match replacement). **Performance:** none. **Assets:** none.
- **Test:** headless Chrome `q=low`: no page errors, all worlds load, Gothic views identical to before. **Not listened to**: headless
  tests can't judge loudness, so Chris should check it in the headset.

### Round green door: aged painted wood and a tarnished brass knob (roadmap #6)
- **Problem:** the round door (Garden, and the open door in the Round Room) was nine flat, very bright green stripes with plain grey
  bands and a shiny gold ball for a knob. It read as green plastic, not an old painted wooden door.
- **Fix:** the door is now painted in code as nine planks in a deeper, slightly uneven green with wood grain and the odd knot showing
  through; the paint is worn and chipped (mostly low down, along the plank edges and around the knob) to show grey-brown wood, with
  grime at the foot. The iron bands are darker forged iron with nail heads and a little rust running down from the nails. A bump map
  gives the plank gaps, grain, raised bands and nails real relief in the light, and a roughness map makes bare wood drier than the paint.
  The two knobs now have their own tarnished brass (darker, mottled, less mirror-like).
- **Not changed:** the door frame and its brass studs, the door's shape, opening animation and touch actions, the doorway view, and
  every other world.
- **Performance:** per world that has the door (Garden, Round Room): one 512² colour + one 512² bump + one 256² roughness + one 64²
  knob canvas, made once at build time (~2.4 MB GPU memory), replacing one 512² texture. One extra material (knob). No new lights,
  geometry or shaders. `vr.html` +5 KB.
- **Code:** `tools/patches/round_door_wood.py` (three exact, single-match replacements). **Assets:** none (painted in code).
- **Test (headless Chrome, SwiftShader):** all six worlds at `q=high` and `q=low` (4 views each) plus front and close-up views of
  every round-door mesh, before vs after. No page errors (only the 404 for a missing file that was there before too). Only the door
  changed: Garden spawn views differ by grass/flower animation as usual; Gothic identical; Rabbit, Merlin, Pilothouse within render
  noise. Image: `vr-reports/2026-12-26/round_door_wood_before_after.png`. **Not tested in a headset.**

## 2026-12-25 — vr-development

### Hands: darker brown leather gloves with visible stitching (no more orange plastic)
- **Reported by Chris (Adi's Quest screenshot, Pilothouse):** the controller hands looked like smooth orange plastic capsules.
- **Cause:** not a loading bug (desktop renders the same). The glove leather was a saturated mid-brown (#7a5236) that warm lamp
  and dusk light pushed to orange; its grain (7% strength) and thin light stitches disappeared at Quest resolution.
- **Fix (Chris picked option 1):** darker, less saturated leather (#3e2e23) with stronger mottling and pebbled grain, and two seams
  along every finger, palm and wrist: a sunken groove with a row of cream thread on each side (raised in the bump map). Material
  bump 0.35→0.6, roughness 0.82→0.88, reflections 0.28→0.18. **Shapes unchanged.** The hand-tracking hands share the material, so
  they get the same leather.
- **Code:** `tools/patches/glove_leather.py`. **Performance:** none (same 256² textures, same material count). **Assets:** none.
- **Test:** controller hands rendered in the Pilothouse (`q=low`/`q=high`) and Rabbit Hole (`q=low`), before vs after; hand-tracking
  mesh test (4 views, solid, no holes); all six worlds at `q=low`: no page errors, worlds unchanged (hands aren't in those views).
  Image: `vr-reports/2026-12-25/glove_leather_before_after.png`. **Not tested in a headset.**

### Round Room: the open round door asks before sending you back (Sofi's first play)
- **Reported by Chris (Sofi, first headset play):** she bumped the door in the Round Room and was teleported back to the Rabbit Hole.
- **Cause:** the door's invisible touch box was 1.7 × 1.7 × 0.7 m and reached the floor, so pointing at the floor just in front of
  the door (to move) or reaching for the door counted as using it, and one use left the room at once.
- **Fix:** the first tap now only says "The round door stands open to the sunshine. Tap it again to step outside."; a second tap within
  6 s steps out (same two-tap idea as the Garden door). The touch box is trimmed to the doorway (1.4 × 1.3 × 0.3 m, starting ~0.3 m
  above the floor). Where it leads is unchanged (Rabbit Hole).
- **Code:** `tools/patches/hobbit_door_confirm.py`. **Performance:** none. **Assets:** none.
- **Test (headless Chrome, `q=low`/`q=high`):** old build: rays at the floor 0.1 and 0.3 m in front of the door hit the door, one tap
  left the room. New build: those rays hit the floor; a ray at the doorway still hits the door; one tap stays, two taps go to the
  Rabbit Hole; no page errors; Round Room and Rabbit Hole renders unchanged. **Not tested in a headset.**

### Hobbit Round Room: a sunny garden through the open round door (no more flat white disc)
- **Problem (roadmap #5):** with the round green door open, the doorway showed a flat, overexposed cream-white disc. It was the small
  portrait window picture (256×384) squashed into the circle and brightened 1.3×, so the sky and sun glow clipped to white.
- **Fix:** the doorway now has its own painted view, made in code on a 512×512 canvas: blue sky warming to gold at the horizon, sun
  haze and soft clouds, hazy far hills with little trees and hedges, a cobbled path winding away from the door between flower borders,
  an oak framing the left side, and a soft shadow ring where the door frame meets the view. Brightness 1.05 instead of 1.3, so it reads
  as daylight without clipping.
- **Not changed:** the windows (still use their own picture), the door, its frame, the doorway's walk-out action, the Garden world's view
  of the door from outside, and every other world.
- **Performance:** one 512×512 canvas texture made once when the Round Room is built (~1 MB GPU memory). No new lights, geometry,
  material types or shaders. `vr.html` +4.5 KB.
- **Code:** `tools/patches/hobbit_doorway_view.py` (readable painter + the two exact, single-match replacements it makes).
- **Assets:** none (painted in code).
- **Test:** all six worlds at `q=high`/`q=low` (4 views each) plus 3 doorway close-ups, before vs after: no page errors (only a
  404 for a missing file that was there before too); only the Round Room doorway changed (Garden differs only by grass
  animation; Gothic, Rabbit, Merlin, Pilothouse within render noise). Image: `vr-reports/2026-12-25/hobbit_doorway_view_before_after.png`.
  **Not seen in a headset yet.** The view is a flat painting, so it has no parallax when you move your head.

## 2026-12-24 — vr-development

### New world: The Pilothouse, a steamboat at the New Orleans levee (through Merlin's scrying pool)
- **Chris's idea:** the scrying pool ties Merlin's Cave (where *A Connecticut Yankee in King Arthur's Court* ends) to Mark Twain's
  river. Touch the pool: the mist clears into a river at dusk, and you arrive in the pilothouse of a steamboat tied up at the levee.
  Pull the **bell rope** beside the wheel to return to the cave, at the pool.
- **Inside:** varnished wood, windows all round, the big pilot wheel sinking into its well in the floor, a brass speaking tube,
  a lazy bench with a red cushion, a little coal stove with a glowing grate, a swaying oil lamp, and **your books** on low shelves
  under the side windows.
- **Outside, through the fog:** the boat's two tall black chimneys, the roof deck and railings, the levee with cotton bales and
  barrels, a row of gas lamps, storefronts with lit windows, a three-spired church faint in the distance, and other steamboats tied
  up alongside. Dusk sky.
- **Touch:** the wheel shows a carved line from *Life on the Mississippi* (1883, public domain): "The face of the water, in time,
  became a wonderful book…". The stove and bell rope have their own lines.
- **Sound (synthesized):** water lapping at the hull, a low river hum, old timbers creaking, a distant steamboat whistle now and then.
- **Performance:** about 12k triangles, 2 point lights + 1 directional + fill on `low` (one more small stove light on `high`), no
  shadows, no new textures beyond small canvases. Built on first entry (about 1–2 s in headless Chrome on `low`). `vr.html` +27 KB.
- **Code:** `tools/worlds/pilothouse.js`, `pilothouse_sound.js`, `apply_pilothouse.py` (run after `apply_merlin_cave.py`).
  The only change to an existing world is the pool's touch action in Merlin's Cave.
- **Assets:** none. **Test:** headless Chrome `q=high`/`q=low`: pool → pilothouse → bell rope → cave, touch targets hit by ray,
  9 views, no page errors; all other worlds unchanged. Image: `vr-reports/2026-12-24/pilothouse_first_look.png`.
  **Not tested in a headset; sound not listened to.**

### New world: Merlin's Cave (through Gwenn, the cloak)
- **Requested by Chris; destination picked by Adi.** Touch (point and pull the trigger on) the silver cloak in the Gothic Library and
  you are taken to Merlin's Cave. The same cloak hangs on a peg behind where you arrive; touch it to return beside the cloak in the
  Gothic Library.
- **The cave:** an irregular, long rock chamber (not another round room) with a rough vaulted ceiling, stalactites, stalagmites and
  boulders. Violet and ice-blue crystal clusters (a big one at the far end, others on walls and ceiling) are the main light. A raised
  rock scrying pool in the middle has silver mist turning slowly under dark water. Merlin's table has candles, an open book, a slowly
  turning brass armillary sphere, jars and a scroll. **Your own books** fill four bookcases set into niches in the rock, lit by two
  iron candle stands. Floating dust, and quiet cave sound (soft air, echoing drips, a rare crystal chime), all synthesized.
- Touching the pool, the table or the cloak gives a short line of text, like other worlds.
- **How:** a new world builder added to `vr.html`, reusing the app's own bookcase, dust, glow and cloak code. All textures are drawn in
  code. The readable source and the script that inserts it are in `tools/worlds/` (`merlin_cave.js`, `merlin_cave_sound.js`,
  `apply_merlin_cave.py`). Only one existing line in the Gothic Library changed: the cloak now has a touch target.
- **Performance:** about 25k triangles on `low` (36k `high`), no shadows, 5 point lights on `low` (6 on `high`) plus a soft fill light,
  rock texture 256² on `low` / 512². Built only when you first enter (about 3 s in desktop headless Chrome on `low`). `vr.html` +36 KB.
- **Assets:** none.
- **Test:** headless Chrome at `q=high` and `q=low`: enter through the Gothic cloak, 11 views in the cave, back through the cave cloak to
  the Gothic Library and in again; book picking on the cave shelves; shelf rebuild while inside; no page errors. All four other
  worlds render as before (only normal animation differences). Image: `vr-reports/2026-12-24/merlin_cave_first_look.png`.
  **Not tested in a headset; sound not listened to.**

### Rabbit Hole: table reading lamp now has a lit linen shade instead of a flat white cone
- **Problem (roadmap #3, second half):** the reading lamp on the side table rendered as a flat, overexposed cream-white cone. Its shade
  glowed evenly everywhere, and the lamp's own light (right inside it) blew the inside out to white.
- **Fix:** the shade is now woven linen (fine weave, a few slubs) sewn from 6 panels with darker seams, with a dark burgundy braided
  trim on the top and bottom edges. Light through it falls off away from the bulb: brightest inside near the bulb, a warm amber glow
  through the outside, dimmer toward the rim. The shade ignores most of the bulb's direct light so it no longer clips to white. The bulb
  is brighter, so it reads as a hot bulb. The shade is now opaque (was 94% opaque), like real fabric.
- **Not changed:** the lamp's light colour, brightness and flicker, its halo, the brass base, position, and every other world.
- **Performance:** two 512×256 canvas textures made once at load (~1 MB GPU memory), one extra shader program. No new lights,
  geometry or shadows. Slightly less overdraw (shade no longer transparent).
- **Assets:** none (textures drawn in code).
- **Test:** all four worlds at `q=high`/`q=low` plus 4 close-ups of the lamp, before vs after: no page errors; only the lamp changed
  (Garden and Hobbit differ only by animation noise; Gothic identical). Image: `vr-reports/2026-12-24/rabbit_table_lamp_shade_before_after.png`.
  **Not seen in a headset yet.**

## 2026-12-23 — vr-development

### The Garden: grass rustling in a gentle breeze, and quiet insects
- **Requested by Chris.** Entering the Garden now fades in a soft breeze: two layers of grass rustle (left and right) that swell
  and settle in slow gusts, over a very low, soft wind. Every few seconds a grasshopper chirps somewhere in the grass, and now
  and then a bee drifts past from one side to the other. It fades out when you leave. The Settings sound switch mutes it.
- **How:** all synthesized with Web Audio (filtered noise and tiny oscillators), the same way the Gothic Library's sounds are made.
  No audio files, nothing downloaded. Audio starts after your first tap or click, as browsers require.
- **Level:** quieter than the Gothic Library's ambience (measured about 60% of its level in desktop Chrome).
- **Test:** recorded 30 s in headless Chrome (`vr-reports/2026-12-23/garden_ambience_preview.m4a`, loudness raised for listening);
  confirmed it stops after leaving; all four worlds render as before; no page errors. **Not heard on a Quest yet.**
- **Performance:** about a dozen audio nodes while in the Garden; no graphics cost. **Assets:** none.


### "Up next" ribbon: deeper red that takes the room's light
- **Reported by Chris in Quest:** the red ribbon on up-next books looked too bright and vibrant for its surroundings.
- **Cause:** it used an unlit material in bright red (#C02B32), so it glowed the same in every light, even the dark Gothic Library.
- **Fix:** now a lit, matte silk-like material in a deep burgundy red (#6B1A25). It is lit by lamps, fire, moonlight and your candle
  like the books around it, so it is subtle in dim rooms and still easy to spot. Shape and position unchanged.
- **Test:** all four worlds `q=low`, plus ribbons on every third book (Rabbit, Hobbit, Gothic): no page errors, nothing else changed.
  Image: `vr-reports/2026-12-23/upnext_ribbon_before_after.png`. **Performance:** none (one material).


### Moved all VR work onto Chris's newer vr.html (keeps Literary Discovery)
- **Why:** on 2026-12-21 Chris uploaded a rebuilt `vr.html` to `main` that adds **Literary Discovery** (gold-star suggested books,
  VR settings). The dev work had been built on the version just before it, so pushing it would have removed that feature.
- **How:** every dev change (hand-tracking fix, all Gothic Library changes including the Monkey's Paw and Gwenn books and the
  cloak, the Rabbit Hole lanterns) was re-applied to the newer bundle by aligning the two builds token by token and renaming
  identifiers to match. The font and page code were carried over unchanged.
- **Test:** all four worlds at `q=high`/`q=low`, Gothic candle, cloak and both open books, hand-mesh test: same as the old dev
  build (Garden differs only by grass animation). Literary Discovery still works (25 suggestions added, no errors). No page errors.
- `main` and `vr-development` now share history, so future pushes are a simple fast-forward.


### Rabbit Hole: floating globe lanterns no longer render as flat white discs
- **Problem (roadmap #3):** the 4 floating lantern globes (brass cap, slow bob) used an unlit material at 1.6× brightness, so after tone
  mapping each one was a flat, clipped white circle with no roundness.
- **Fix:** same material, plus a small shader tweak: the globe is brightest where it faces you (hot core, like a bulb behind frosted glass)
  and falls off to warm amber at the edges. Light colour, light intensity, halo sprite, bobbing and positions unchanged.
- **Not changed:** the table reading lamp's cone shade (rest of roadmap #3) and every other world.
- **Performance:** None that matters: a few extra shader instructions on 4 small spheres; one extra shader program. No textures, lights or geometry.
- **Assets:** None.
- **Test:** all four worlds at `q=high`/`q=low` plus Gothic candle views, before vs after: no page errors; only the Rabbit Hole lantern view
  changed (other views within normal animation noise). Image: `vr-reports/2026-12-23/rabbit_lantern_globes_before_after.png`.

## 2026-12-22 — vr-development

### Gothic Library: Gwenn, Arthur's mantle of invisibility, hanging on a peg (no portal yet)
- **Requested by Chris.** A pale silver cloak hangs by its collar from a wooden peg on the alcove's side wall
  (wall away from the chair, peg about 1.9 m high, within reach of where you can stand).
- **Look:** ordinary lit fabric (catches moonlight and your candle, never glows by itself), semi-transparent with soft vertical
  folds and a slow sway. Walk within about 2 m and it turns more see-through, with a faint moving shimmer.
- **Not done yet:** it does nothing when touched; no portal or new world. Built as one mesh plus a peg, so it's easy to hook up later.
- **Performance:** 1 transparent mesh (~900 triangles) + 2 tiny peg meshes, no textures, no lights, no shadows. **Assets:** none.
- **Test:** `q=high`/`q=low`, moonlight, candle and close-up. All four worlds: no page errors, nothing else changed.
  Image: `vr-reports/2026-12-22/gothic_gwenn_cloak_and_book.png`.

### Gothic Library: Middle Welsh passage about Arthur's mantle Gwenn (right alcove nearest the fireplace)
- **Requested by Chris** (idea from his granddaughter). The open book directly across from the Monkey's Paw book
  (right side facing out from the fireplace; x ≈ 7.05, z = 8) now shows the Middle Welsh from *Breuddwyd Rhonabwy*
  (Red Book of Hergest, c. 1400; public domain), with the manuscript punctuation exactly as Chris supplied it:
  left: "Gwenn oed enw y llenn. ac vn o genedueu y llenn oed. y dyn ydottit ynygylch. nywelei neb euo ac euo awelei bawp."
  right: "Ac ny thrigyei liw arnei vyth. namyn y lliw ehun." No translation, title or attribution in-world.
- Same parchment and hand as the Monkey's Paw book. The page code is now one shared function; the Monkey's Paw pages render
  as before (pixel-compared). The Nemo ledger (right alcove nearest the basin) and every other book are unchanged.
- **Test:** `q=high`/`q=low`, moonlight and candle: legible. All four worlds: no page errors.

### Gothic Library: Monkey's Paw passage in the open book (Easter egg, text only)
- **Requested by Chris.** The open book on the desk in the **left alcove nearest the fireplace** (facing out from the
  fireplace; x ≈ −7.05, z = 8) now shows, on aged parchment with darkened page edges:
  left page: "The first man had his three wishes, yes… I don't know what the first two were, but the third was for death."
  right page: "That's how I got the paw." No title, author or hint. Every other book keeps its scribbles (that book
  shared its texture with the right-hand alcove's book, so this one now gets its own texture).
- **How:** new canvas texture (2048×1366, like the ledger) drawn in a late-Victorian formal script, dark faded-brown ink with
  a slightly thickened stroke for headset legibility. About 80 px letters on the page (roughly 2 cm tall), generous margins.
  The book's position, size, material and desk are unchanged. The hidden-object mechanic is **not** implemented.
- **Font:** Petit Formal Script (SIL OFL 1.1) embedded in `vr.html` (+38 KB). It loads asynchronously; the page shows blank
  parchment until the font loads, with an italic serif fallback if loading fails.
- **Test:** desktop renders at `q=high`/`q=low`, in moonlight and carrying the candle: legible. All four worlds re-rendered,
  no page errors, nothing else changed. Image: `vr-reports/2026-12-22/gothic_open_book_monkeys_paw.png`.
- **Note:** in this script the capital "I" has a top bar like a "J" (a period-authentic letterform). Check it reads naturally in the headset.

### Gothic Library: keep basin ripples inside the rim
- **Problem:** touching the water near the rim made ripples spread past the basin onto the stone.
- **Fix:** the ripple material discards pixels outside the basin's inner radius (small shader addition), so ripples stop at the rim like real water.
- **Reported by Chris in Quest.** Tested together with the other 2026-12-22 Gothic fixes: all four worlds at `q=high`/`q=low`, no page errors, Rabbit/Garden/Hobbit unchanged. Image: `vr-reports/2026-12-22/gothic_feedback_fixes_before_after.png`.
- **Performance:** None. **Assets:** None.

### Gothic Library: reduce moonlight about 30%
- **Problem:** after the earlier moonlight boost the library felt a little too bright overall.
- **Fix:** hemisphere moonlight 6 → 4.2, directional moonlight 1.5 → 1.05 (about 30% less; still brighter than the original 3 / 0.35). Candle light and exposure unchanged, so the candle stands out more.
- **Desktop render:** spawn view mean brightness 6.3 → 4.1 (out of 255).
- **Reported by Chris in Quest.** Tested together with the other 2026-12-22 Gothic fixes: all four worlds at `q=high`/`q=low`, no page errors, Rabbit/Garden/Hobbit unchanged. Image: `vr-reports/2026-12-22/gothic_feedback_fixes_before_after.png`.
- **Performance:** None. **Assets:** None.

### Gothic Library: darken upward book tops (bottom shelves glowing)
- **Problem:** looking across the room, the bottom 3 shelves stood out: you see the *tops* of those books (cream page edges), which face straight up into the moonlight.
- **Fix:** Gothic only: book faces pointing up get 40% vertex colour (spines untouched). The candle still lights the books.
- **Reported by Chris in Quest.** Tested together with the other 2026-12-22 Gothic fixes: all four worlds at `q=high`/`q=low`, no page errors, Rabbit/Garden/Hobbit unchanged. Image: `vr-reports/2026-12-22/gothic_feedback_fixes_before_after.png`.
- **Performance:** None. **Assets:** None.

### Gothic Library: remove rat whiskers
- **Problem:** the rats' white whiskers stood out against the dark library, like the cobwebs did.
- **Fix:** whiskers are no longer added to the rats (3 line meshes fewer). Rat bodies, ears, eyes and tails unchanged.
- **Reported by Chris in Quest.** Tested together with the other 2026-12-22 Gothic fixes: all four worlds at `q=high`/`q=low`, no page errors, Rabbit/Garden/Hobbit unchanged. Image: `vr-reports/2026-12-22/gothic_feedback_fixes_before_after.png`.
- **Performance:** None. **Assets:** None.

### Gothic Library: fix floating candle wick
- **Problem:** "a weird floating artifact on the left side" of the candlestick. It was the wick: it was tilted around the candlestick's base instead of its own base, which swung it about 4 cm sideways into the air.
- **Fix:** the wick now pivots at the top of the candle (same 0.2 rad tilt).
- **Reported by Chris in Quest.** Tested together with the other 2026-12-22 Gothic fixes: all four worlds at `q=high`/`q=low`, no page errors, Rabbit/Garden/Hobbit unchanged. Image: `vr-reports/2026-12-22/gothic_feedback_fixes_before_after.png`.
- **Performance:** None. **Assets:** None.

### Hand tracking: fingers were hollow (inside-out) — fixed (awaiting headset check)
- **Reported by Chris in Quest:** "the fingers are hollow" (hand-tracking hands).
- **Cause:** the finger/thumb tube meshes were wound inside-out, so the near side of every finger was
  back-face culled and you saw the inside of the far wall. Their computed normals also pointed inward,
  so lighting was flipped. (The palm mesh was already correct.)
- **Fix:** reversed the triangle winding for the finger tubes and their rounded tips (two index-order literals).
  Normals are recomputed every frame, so they now point outward too.
- **Test:** fake 25-joint WebXR hand driven through `__bk.tracked` in headless Chrome, 4 views, `q=high` and `q=low`:
  fingers now render solid and round. All four worlds re-rendered: no page errors, no changes beyond animation noise.
- **Performance:** None. **Assets:** None. Controller (non-tracked) hands unchanged.
- **Image:** `vr-reports/2026-12-22/hand_tracking_fingers_before_after.png` (top before, bottom after).

### Gothic Library: tarnished brass candlestick (experimental, awaiting headset check)
- **What:** Retuned the candlestick's brass material (used only by the candlestick base and handle):
  colour `#A88434` → darker, warmer `#7A5A22`; roughness .5 → .7 (tarnish); metalness .85 → .9;
  environment reflection .8 → 1.6 (keeps it visible in moonlight now that the base colour is darker).
- **Why:** Once lit, the candle flame sits ~10–20 cm above the brass, so the base rendered as a glowing
  white-yellow blob (roadmap #2). It now reads as warm, aged gold metal while lit and carried.
- **Result (desktop render):** Lit/carried: base goes from clipped white-yellow to amber-gold with visible shading.
  Unlit: essentially unchanged (still findable on the table). Other worlds and other Gothic views: unchanged
  apart from normal animation noise.
- **Files:** `vr.html` (one material literal in the Gothic builder).
- **Performance:** None. Same material count, no new lights, textures or geometry.
- **Assets:** None.
- **Report images:** `vr-reports/2026-12-22/`.

## 2026-12-21 — vr-development

### Gothic Library: moonlit base lighting (experimental, awaiting headset check)
- **What:** Raised the hemisphere (moonlight) fill from 3 to 6 and the cool directional moonlight from 0.35 to 1.5.
- **Why:** Before the candle is lit, the library rendered almost entirely black (average brightness 0–2 out of 255;
  three of four spawn views showed nothing). It read as a rendering failure, not atmosphere.
- **Result (desktop render):** Pillars, arches, the carpet runner, shelves and the candle table are now readable
  in cool blue moonlight (spawn view ~1% → ~3% average brightness). With the candle carried, the warm pool is still the
  dominant light.
- **Files:** `vr.html` (two numeric literals in the Gothic builder).
- **Performance:** None. Light count and shadow settings unchanged.
- **Assets:** None.

### Project infrastructure
- Added `CLAUDE.md`, `VR_ROADMAP.md`, `CHANGELOG.md`, `ASSET_LICENSES.md`, `VR_TESTING.md`.
- Created the `vr-development` branch. `main` (production) untouched.
