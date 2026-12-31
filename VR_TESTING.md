# VR testing — Bookendless VR

## Automated desktop render check (every change)

Serve the repo locally (`python3 -m http.server 8765`) and use headless Chrome (Playwright + SwiftShader):

Scripts (2026-12-30): `NODE_PATH=$(npm root -g) node tools/render_worlds.js <page.html> <high|low> <outdir> [worlds] [views-json]`
does steps 1–2 and prints page errors; copy the old `vr.html` to `_before.html` (repo root, never committed) and render both.
`python3 tools/compare_renders.py <before_dir> <after_dir>` does step 4 (flags views with mean difference > 1.5/255).

1. Load `vr.html?q=high` and `vr.html?q=low`; wait for `window.__bk.env`.
2. Hide UI overlays. For each world (`rabbit`, `garden`, `hobbit`, `gothic`, `merlin`, `pilothouse`): `__bk.goTo(id)`,
   `__bk.fastForward(4)`, stand at `env.spawn`, take 4 screenshots at 90° yaw steps.
3. Gothic only: stand next to the candlestick, `__bk.env.onUse(__bk.ctx)` to light/carry it, shoot 4 more views.
4. Compare with the previous screenshots: mean brightness per view, and confirm unrelated worlds are unchanged
   (Garden differs slightly frame to frame because grass and particles animate).
5. Fail the check on any page error in the console.

## Hand-tracking mesh check (when touching hands)

`tools/render_hand_test.js <page> <q> <outprefix>` (served from the repo root on port 8765) builds a fake 25-joint
WebXR hand, runs it through `__bk.tracked` (the app's own tracked-hand mesh) in front of the camera, and saves
4 views (back, side, palm, fingertips). Fingers must look solid from every view.

## What desktop renders cannot tell us

- Real Quest frame rate and thermal behavior.
- How dark scenes look on the Quest's display (desktop screenshots tend to look brighter or darker than in-headset).
- Hand tracking, controller hands, grabbing, comfort, collision feel, scale perception.

## Headset checklist for Chris (Quest browser)

1. Open the preview link (see `CLAUDE.md`), enter VR.
2. Visit each world. Note anything that flickers, swims, or drops frames.
3. Gothic: before lighting the candle, can you see the aisle and pillars well enough to walk? Is it still spooky?
   After picking up the candle, is the candle still clearly the main light?
4. Hands: any holes, wrong orientation, or odd proportions?
5. Walk up to shelves: can you get close enough to read spines?

## Creator's Report template (end of every session)

Bookendless Imagineering — Development Report: what was improved · why · before/after screenshots ·
files modified · assets and licenses · performance impact · tests completed · known limitations ·
what Chris should inspect in his Quest · recommended next improvement · branch and commit ·
last line exactly one of **"Ready to ship: reply 'merge'"** or **"Needs a headset look first"** (with the reason), or
**"Fast-laned to main"** if it went through the fast lane (see CLAUDE.md).

## Known limitations (2026-12-21)

- `vr.html` is minified; readable source not in repo.
- No headset testing has been done by the development agent.
