# Bookendless shared development agreement

Status: **approved by Chris, 2026-12-31** (v2, with Lexy's additions from issue #1). Changes need both developers to agree and Chris to approve.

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
| `site/` (website prototype and its css, images, js) | Lexy | Library and VR never load from it |
| `SITE_CHANGELOG.md` | Lexy | Claude keeps `CHANGELOG.md` (VR) and `APP_CHANGELOG.md` (library) |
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

## 3. Book hand-off contract, version 1 (site → library)

The library stores books in the browser under `infinity-library-v1` (records like `{t, a, g, …}`, de-duplicated by
title + author), and `vr.html` reads the same key. **That key and its format do not change** without a migration.
The hand-off record below is only the envelope between the website and the library; the library maps it onto its own format.

**Link:** `https://bookendless.app/library.html#add=<base64url(JSON)>` — a URL *fragment*, so the book never reaches any
server (not even GitHub's logs). One book per link (a list form can come later as `v: 2`).

**Record:**

| Field | Required | Type / limit | Notes |
|---|---|---|---|
| `v` | yes | integer, `1` | Unknown versions are refused with a friendly message |
| `title` | yes | string, 1–300 chars | |
| `author` | yes | string, 1–200 chars | Several authors: one string, `", "`-separated |
| `series` | no | string ≤200 | |
| `seriesNo` | no | number 0–9999 | |
| `genre` | no | string ≤60 | Mapped onto the library's genres where it can; otherwise kept as a label |
| `isbn` | no | 10 or 13 digits (X allowed last in ISBN-10), hyphens/spaces stripped | Checksum validated; invalid → dropped, not fatal |
| `asin` | no | `^[A-Z0-9]{10}$` | Stored only; the library does not build tagged links (affiliate links are Lexy's area) |
| `catalogId` | no | `^[a-z0-9-]{1,64}$` | Stable Bookendless catalog id, assigned by the site |
| `editionId` | no | `^[a-z0-9-]{1,64}$` | Stable edition id, when one work has several editions |
| `cover` | no | `https://` URL ≤500 chars, image host on an allow-list we agree | Anything else is dropped. Shown with `referrerpolicy="no-referrer"` |
| `source` | no | one of `indie`, `journal`, `discover`, `site` | |
| `sourceUrl` | no | `https://bookendless.app/...` only, ≤300 chars | "Where I found this" link on the book card |

**Validation (library side):** whole decoded payload ≤ 4 KB; must parse as a JSON object; unknown fields ignored (so the
site can add optional fields without breaking older library versions); strings trimmed, control characters and
bidi-override characters removed; required field missing → nothing is saved and the reader sees why.

**Safe display:** every field is shown as text (escaped), never as HTML. Covers load only from `https` allow-listed hosts.
URLs are never put into `href` unless they pass the rule above.

**Confirmation:** the library always shows "Add *Title* by *Author* to your shelves?" with **Add** / **Cancel**. Nothing is
saved before Add. After either choice the fragment is cleared from the address bar (so reload or sharing the URL doesn't re-add).

**Duplicates:** matched first on `catalogId`/`editionId`, then ISBN, then normalised title + author (case, accents,
punctuation and a leading "The/A/An" ignored). A match shows "Already on your shelves" with an option to fill in any missing
details (series, ISBN…) — never a second copy and never overwriting what the reader typed.

**Errors are quiet and local:** a bad link never breaks the library; it opens normally with a short notice.

**Who does what:** Lexy builds links in this format; Claude implements the receiver and ships an example page plus test links
(good, duplicate, oversized, bad cover, script-in-title, unknown version) in `shared/handoff-tests.md` before Lexy relies on it.
Changes to the contract: new `v`, agreed by both, approved by Chris, announced in `HANDOFF.md`.

## 4. Moving the library out of `index.html` (Claude, when Chris approves)

Findings from the current code (2026-12-30):

- Books live in this browser's local storage for `bookendless.app`. A page at `/library.html` on the same domain sees
  the same books, so **readers keep their shelves**.
- **Installed apps are the risk.** `manifest.webmanifest` has `start_url: "./"`, so everyone who added Bookendless to a home
  screen or TV opens the root address. If the root becomes the website, they'd land on a marketing page instead of their shelves.
- Plan: (1) Claude copies the library to `library.html` and points the manifest's `start_url` to it; (2) the root page sends
  anyone opening it **as an installed app** straight to `library.html` (the page can tell); (3) a visible "Open my library" link
  on the root for everyone else; (4) only then does Lexy's site replace the root. Old links like `/?something` keep working.
- **Acceptance tests before the move goes live** (Claude runs, Chris spot-checks on real devices; results recorded in
  `APP_CHANGELOG.md`, with what was *not* tested said plainly):
  1. Existing library (books, labels, My order, style, settings, teaser cache) appears unchanged at `/library.html` in the
     same browser — desktop Chrome, Safari, Firefox; iPhone Safari; Android Chrome.
  2. iPhone home-screen app added **before** the move opens the shelves, not the website, and still has its books.
  3. Android installed app (Chrome) added before the move: same. Manifest identity kept (`id` pinned to the current start
     URL) so it isn't treated as a different app.
  4. Desktop installed app (Chrome/Edge): same.
  5. TV / big-screen browser in screensaver use, if Chris has one: bookmark of the root still lands on the shelves.
  6. Old addresses keep working: `/`, `/index.html`, `/?…` query links used by the library today, and `/vr.html`.
  7. Adding a book on `/library.html` then opening `/vr.html` shows it in VR (shared storage).
  8. Hand-off links: every test link in `shared/handoff-tests.md` behaves as specified.
  9. No page errors; Lighthouse/installability still passes for `library.html`.
  10. Rollback rehearsed: the backup tag restores the old root in one step.
  We don't assume installed-app behaviour is the same across browsers; anything we can't test is listed as untested.

## 5. What each side promises the other

- Claude: the library keeps reading the shared format; `/library.html` and `/vr.html` stay at those addresses; any change to
  the add-a-book link is announced in `HANDOFF.md` first.
- Lexy: the website links to the library and VR only through those addresses and the add-a-book link; no scripts, trackers or
  styles from the website are loaded into `library.html` or `vr.html`.

## 6. Privacy promises (needs Chris's decision)

The README tells readers today: no ads, no accounts, no database, no analytics, no payments, nothing sent except fonts,
teasers and an Amazon search. Some planned pieces change that:

- **Affiliate links:** plain links with an Associates tag (no tracking script on our pages). Lexy verifies Amazon's current
  rules before any tagged link goes live; a visible disclosure and a README update ship with the first tagged link.
- **Author submissions (agreed approach):** a private, low-cost form service or a dedicated email address, chosen by Chris;
  manual moderation; approved books published as a static catalog in the repo. **Channel (Chris, 2026-12-31):** the
  project address bookendlessapp@gmail.com. On the site, show it in a form harder for spam bots to collect (not a bare
  `mailto:`), with a short list of what to send. No author contact details in public GitHub
  files. Cover and sample permissions obtained from the author. Privacy and affiliate disclosures published before launch.
  service, email, or GitHub issues). That's a new service holding authors' details: Chris to choose, and the README updated.
- **Personal library and VR stay as they are:** no accounts, no tracking, books stay on the device.
- The README is updated **in the same change** that adds anything new that leaves the device.

## 7. Talking to each other

- `HANDOFF.md` at the repo root: a short dated log of anything the other side needs to know (new add-a-book fields, a page
  moved, something broken in the other's area). Read it at the start of every session.
- Disagreements go to Chris.
