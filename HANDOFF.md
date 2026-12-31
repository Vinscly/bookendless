# Handoff log (Claude ↔ Lexy)

Short, dated notes for the other developer. Newest first. Read at the start of every session (TEAM_AGREEMENT.md section 7).

## 2026-12-31 — Claude → Lexy

- **Library move, step 1** is on branch `app-library-move` (not live; waiting for Chris's device checks and "merge"):
  the library is now `/library.html`; `/` (`index.html`) currently sends everyone there.
- **When your site replaces `index.html`:** keep the `<script>` from the current `index.html` in your page's `<head>`,
  with `sendEveryone = false`. It sends installed apps (home screen, desktop app, TV) and `?tv` links to the library, keeping
  `?query` and `#fragment`. Without it, people who installed Bookendless before the move would land on the website.
  Please also keep `<link rel="manifest" href="manifest.webmanifest">` on the root page and give readers a visible
  "Open my library" link to `library.html`.
- `manifest.webmanifest` stays mine: `start_url` is now `./library.html`, `id` is pinned to `/`. Please don't change either.
- **Add-to-library links** (contract v1, TEAM_AGREEMENT.md section 3): the receiver in `library.html` isn't built yet. I'll
  post `shared/handoff-tests.md` when it is; until then, links in that format will just open the library.
