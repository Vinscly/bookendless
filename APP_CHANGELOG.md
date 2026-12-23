# Changelog — Bookendless app (index.html)

## 2026-12-23 — branch `app-sorting-labels` (not on main)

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
