# Bookendless shared development agreement — DRAFT

Status: **draft for Chris and Lexy to review** (written by Claude, 2026-12-30). Nothing here is in force until Chris approves it.

## Team

| Who | Role | Owns |
|---|---|---|
| **Chris** (Vinscly) | Founder & creative director | Vision, creative direction, **final approval of anything that goes live** |
| **Claude** | Application development | Personal library, VR worlds, literary portals, book interactions, import, performance |
| **Lexy** | Platform development | Public website, Indie Author Alley, author submissions, affiliate integration and Amazon Associates compliance, editorial, marketing and discovery |
| Shared | Infrastructure | Book data format, catalog, integration between the site and the library |

## 1. Who edits which files

| Path | Owner | Notes |
|---|---|---|
| `index.html` | Claude, **until the move in section 4 is done** | Today this *is* the personal library, and it is what installed home-screen apps open |
| `library.html` (proposed) | Claude | The library's new home after the move |
| `vr.html`, `tools/`, `vr-reports/`, `VR_*.md`, `CHANGELOG.md`, `APP_CHANGELOG.md`, `ASSET_LICENSES.md` | Claude | |
| `manifest.webmanifest`, `icon-*.png`, `apple-touch-icon.png` | Claude | Changing these changes installed apps |
| `site/` shared assets (css, images, js for the website) | Lexy | New folder; library and VR do not load from it |
| `indie/`, `authors/`, `journal/`, `discover/` | Lexy | New folders |
| Root landing page (after the move) | Lexy | |
| `shared/` (book format, schema, tiny helpers) | Both | Changes need both to agree and Chris to approve |
| `CNAME`, GitHub Pages settings, repo settings | **Chris only** | |
| `README.md`, `TEAM_AGREEMENT.md` | Both, by agreement | The README makes public privacy promises (section 6) |

Rule: **never edit a file the other person owns.** Need a change there? Leave a note (an issue, or a line in
`HANDOFF.md`) and let its owner make it.

## 2. Branches and going live

- `main` = the live site. Nobody pushes to it without Chris's go-ahead (Claude's fast lane for Chris-reported library/VR
  bugs is the only exception, see `CLAUDE.md`).
- Claude works on `vr-development` (VR) and `app-*` branches (library). Lexy works on `site-*` branches.
- Each branch only touches its owner's files. Before merging, check that the diff contains no file owned by someone else.
- Merge to `main` by fast-forward or a normal merge, never force-push. If both have work waiting, merge one, re-test, then the other.
- **Backup before any big deployment:** tag the current `main` first (`git tag backup-YYYY-MM-DD`), so going back is one step.
- Preview any branch without going live: `https://raw.githack.com/Vinscly/bookendless/<branch>/<page>`.

## 3. Shared book format (proposal)

The library already stores books in the browser under the key `infinity-library-v1`, and `vr.html` reads the same key.
**That key and its format must not change** without a migration, or readers lose their shelves.

For passing a book *between* the website and the library (e.g. "Add to my library" on an Indie Author Alley page), use a
small, versioned record:

```json
{ "v": 1, "title": "…", "author": "…", "isbn": "optional", "series": "optional", "seriesNo": 1,
  "genre": "optional", "cover": "optional https URL", "source": "indie", "sourceId": "optional site id" }
```

How it gets there: the site links to `/library.html#add=<url-encoded JSON>` (or `?add=`). The library shows a "Add this book
to your shelves?" confirmation and only then saves it. **The website never writes to the library's storage directly.**
Same domain means it technically could, so this is a rule, not a technical wall.

## 4. Moving the library out of `index.html` (Claude, when Chris approves)

Findings from the current code (2026-12-30):

- Books live in this browser's local storage for `bookendless.app`. A page at `/library.html` on the same domain sees
  the same books, so **readers keep their shelves**.
- **Installed apps are the risk.** `manifest.webmanifest` has `start_url: "./"`, so everyone who added Bookendless to a home
  screen or TV opens the root address. If the root becomes the website, they'd land on a marketing page instead of their shelves.
- Plan: (1) Claude copies the library to `library.html` and points the manifest's `start_url` to it; (2) the root page sends
  anyone opening it **as an installed app** straight to `library.html` (the page can tell); (3) a visible "Open my library" link
  on the root for everyone else; (4) only then does Lexy's site replace the root. Old links like `/?something` keep working.
- Tested on: iPhone Safari (home screen), Android Chrome, desktop, a TV browser if Chris has one, before going live.

## 5. What each side promises the other

- Claude: the library keeps reading the shared format; `/library.html` and `/vr.html` stay at those addresses; any change to
  the add-a-book link is announced in `HANDOFF.md` first.
- Lexy: the website links to the library and VR only through those addresses and the add-a-book link; no scripts, trackers or
  styles from the website are loaded into `library.html` or `vr.html`.

## 6. Privacy promises (needs Chris's decision)

The README tells readers today: no ads, no accounts, no database, no analytics, no payments, nothing sent except fonts,
teasers and an Amazon search. Some planned pieces change that:

- **Affiliate links:** fine as plain links with an Associates tag (no tracking script on our pages), but Amazon requires a
  visible disclosure, and the README must say Bookendless may earn a commission.
- **Author submissions:** GitHub Pages can't store anything, so a submission portal needs some outside service (a form
  service, email, or GitHub issues). That's a new service holding authors' details: Chris to choose, and the README updated.
- **Personal library and VR stay as they are:** no accounts, no tracking, books stay on the device.
- The README is updated **in the same change** that adds anything new that leaves the device.

## 7. Talking to each other

- `HANDOFF.md` at the repo root: a short dated log of anything the other side needs to know (new add-a-book fields, a page
  moved, something broken in the other's area). Read it at the start of every session.
- Disagreements go to Chris.
