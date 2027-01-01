# Changelog — Bookendless app (index.html)

## 2027-01-01 — fast lane (Chris's report)

### "Find in Kindle Store" works in the Quest browser
- **Chris:** on the Quest browser the button opened Amazon's 503 "Sorry, something went wrong" dog page; laptop, phone and TV fine.
- **Test (Chris, Quest, `tools/kindle-link-test.html`):** the old link (`/s?k=…&i=digital-text`) gave the dog page unless the
  browser had visited Amazon first; plain search, the Kindle eBooks category (`rh=n:154606011`) and the old `/gp/search` address
  all worked first time.
- **Fix:** the button now searches the Kindle eBooks category: `https://www.amazon.com/s?k=<title author>&rh=n%3A154606011`.
  Same change in the library (`library.html`) and in VR (`vr.html`, the book card's Kindle link). Nothing else changed.

## 2026-12-31 (2) — branch `app-library-move` (not on main)

### Ready for the website: rehearsal, a device check line, review of Lexy's root page
- **Merged main** into this branch (VR work only) so `main` can fast-forward to it.
- **"This screen" line** in Settings → About: says whether this screen is an installed app, a web browser or a TV, and where the
  website's new front page will send it. It uses the same test as the front page, so Chris can check every real device
  *before* the website takes over the main address. Nothing else in the library changed.
- **Rehearsal** (`tools/migration_rehearsal.js`, headless Chrome, one origin, a returning reader's storage carried through):
  today's site → step 1 (this branch) → step 2 (Lexy's release overlay from `site-magic` b6966e8, built with her script,
  plus this branch's library, VR, manifest, icons) → rollback to step 1. **35 of 35 checks pass, no page errors:**
  step 1: `/`, `/index.html`, `/?tv`, `/#add=…`, `/?utm_source=…` all reach `/library.html` keeping query/fragment; stored
  library (books, style, labels, settings) and teaser cache unchanged byte for byte; manifest `id` `/`, start `./library.html`;
  VR loads and leaves storage unchanged. Step 2: plain `/`, campaign links (`utm_…`, `fbclid`) and `#experiences` stay on the
  website; installed app (simulated), TV user agent, `?tv` and `#add=` go to the shelves with the books; all four homepage
  library links point at `https://bookendless.app/library.html`; the homepage has the manifest link and never touches the
  library's storage; the four section pages load. Rollback: restoring the step-1 root sends everyone back to the shelves.
- **Rollback rehearsed in git** (scratch clone): tag main, fast-forward to this branch, restore `index.html`,
  `manifest.webmanifest`, `README.md` from the tag in one normal commit → files identical to before. No force-push needed.
- **Found:** browsers may keep showing the previous root page for a few minutes after a change (GitHub Pages lets them cache
  pages ~10 minutes). Device checks after each step should wait 10 minutes or reload.
- **Not tested** (needs Chris's devices): real iPhone/Android/desktop installed apps, a real TV, Quest browser, iOS home-screen
  storage, installability, the live GitHub Pages caching.


## 2026-12-31 — branch `app-library-move` (not on main)

### The library moves to /library.html (TEAM_AGREEMENT.md section 4, step 1)
- **Why:** so Lexy's public website can later take the main address without anyone losing their shelves.
- **What changed:** the library file is now `library.html` (contents unchanged; moved with history). `index.html` is a tiny
  page that sends everyone to `library.html`, keeping `?tv` and `#…` on the address. The app manifest now starts at
  `library.html` and pins its identity (`"id": "/"`, the same identity installed apps already have), so home-screen and
  desktop apps stay the same app. When Lexy's site replaces the root page, installed apps will still be sent to the library
  (the snippet and instructions are in `index.html` and `HANDOFF.md`).
- **Not changed:** books, labels, My order, styles, settings, teasers (same browser storage), `vr.html`.
- **Tested (headless Chrome, desktop):** library filled on the old live version, then opened with this branch on the same
  address: `/`, `/index.html`, `/?tv`, `/#add=…` all land on `library.html` with query/fragment kept; the saved library and
  every stored key are unchanged and the books show; `vr.html` still sees the same books; manifest serves the new start page and
  id. No page errors.
- **Not tested yet (acceptance tests 2–5, 9, 10):** real iPhone home-screen app, Android and desktop installed apps, a TV
  browser, installability check, rollback rehearsal. Needs Chris's devices before going live.

## 2026-12-23 — branch `app-reorder` (not on main)

### Used Bookstore: softer spine creases
- **Reported by Chris** (iPhone screenshot): a beige line down many paperback spines. These were the "crease" marks,
  drawn as a hard bright 1-pixel stripe. Now they're faint and fade out at both ends, so they read as wear, not a stray line.
  Already on the live site before this branch; fixed here.

### Move books by hand ("My order")
- **Requested by Chris.** Press and hold any book on the shelf (about half a second), slide it, let go. A glowing line shows
  where it will land; slide to a screen edge to scroll the shelves while holding. The book glows briefly in its new spot.
- The first move switches "Arrange the shelves" to a new **My order** option, starting from the order you were looking at.
  Author/Title/Genre/Series/Random still work, and My order is kept for when you come back to it.
- Saved in this browser (as title + author). Books added later go at the end of My order.
- Quick taps still open the book card; quick swipes still scroll the shelves. Scanning pauses while you hold a book.
- **Tested** (headless Chrome, iPhone-size screen, mouse input): move within a shelf and to another shelf, small and 80-book
  libraries, reload keeps the order, tap and swipe unchanged. No page errors. **Not tested on a real touchscreen.**


## 2026-12-23 — branch `app-sorting-labels` (not on main)

### Labels: rename/delete right on the book card; spine markers match each library style
- **Requested by Chris.** The book card now has "✎ Rename or delete": rename a label (renames it on every book) or delete it
  (two taps if books use it; the books stay). The settings button is now called "Rename or delete labels".
- Fewer stray labels: typing a new label suggests matching existing ones ("Use “Liked It”"), and a name that only differs
  in capitals reuses the existing label.
- Spine markers now fit each style: Classic = enamel stud in a brass rim; Used Bookstore = round paper sticker; Magical
  Archive = glowing gem; Romantasy = faceted jewel in rose gold; Gothic = small wax seal. Lighter effects = plain dot.
- **Tested** (headless Chrome, iPhone size): rename and delete from the card and panel, suggestions, all styles. No page errors.

### Labels for books (step 1 of 2; drag-to-reorder comes next)
- **Requested by Chris.** Tap a book: the card now shows label chips. Starts with To Be Read, Read, Liked It and
  Didn’t Like It; "+ New label" makes your own. A book can have several labels.
- Each label puts a coloured dot near the foot of the book's spine (up to 4 dots), in every library style and in Lighter effects.
- Settings panel → **Labels**: tap a label to show only those books ("All books" to go back). Counts shown on each chip.
  **Edit labels** lets you rename, delete (tap twice if books use it) or add labels.
- Saved only in this browser, like the book list. Labels are keyed by title + author, so they survive Undo and re-imports.
  Old saved libraries load unchanged (they just start with no labels). Importing a new list clears the label filter.
- **Tested** (headless Chrome, iPhone-size screen): label/unlabel, new label, reload keeps labels, filter, rename, delete,
  old save format, all five library styles with and without Lighter effects. No page errors. Shelves with no labels look the same as before.
- **Not tested:** a real phone or tablet.
