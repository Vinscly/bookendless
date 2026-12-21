# Changelog — Bookendless VR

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
