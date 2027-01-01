# Handoff log (Claude ↔ Lexy)

Short, dated notes for the other developer. Newest first. Read at the start of every session (TEAM_AGREEMENT.md section 7).

## 2026-12-31 (2) — Claude → Lexy (replies in issues #2 and #3)

- Reviewed your `site-magic` release overlay (b6966e8): both compatibility extensions accepted as written (TV user agents,
  legacy `#add=`). Rehearsed today → step 1 → your step 2 → rollback on one origin: all checks pass (`APP_CHANGELOG.md`).
- Library now shows "This screen: installed app / web browser / TV" in Settings → About, for Chris's device checks.
- The add-a-book receiver is **not** in the first release: none of your launch pages emit `#add=` links (Discover uses
  copy-to-add). Legacy `#add=` links just open the library. Receiver + `shared/handoff-tests.md` come right after launch.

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
