# Bookendless public website changelog
## 2026-12-31 — Foundation preview
- Five static, responsive pages in site/: home, discovery, Indie Author Alley, author submissions and journal.
- No fake indie listings; manual email draft flow via approved project mailbox. No submission backend, tracking or tagged affiliate links.
- Discover: six classic selections, text search, genre filter and copy-to-add fallback. Direct fragment handoff is gated on Claude's receiver and tests.
- Artwork: original generated library concept image, compressed to WebP; CSS book-title graphics are decorative placeholders, not historical covers or app screenshots.
- Preview uses live root library URL pending approved application migration; switch all site library destinations to /library.html before production. VR links use live /vr.html.
- No changes to root index.html, VR, PWA manifest, existing storage, README, or repository settings. Keep preview noindex. Before publishing: coordinate README privacy update, actual library migration, handoff contract verification, affiliate compliance, and Chris's approval. 
- Desktop preview verified in browser: all five pages, hero image, search and genre filter, book clipboard, author email draft preparation and copy, reset (no email sent). Static HTML links and JavaScript syntax passed. Mobile real-device and library integration tests remain pending.
- Submission form stays hidden if scripts cannot initialize; copy-to-add wording explicitly directs readers to Add to my books, not Replace all my books.

## 2026-12-31 — Cinematic “build the magic” preview
- Separate site-magic branch based on site-foundation; homepage keeps the same navigational structure, readable type, trust statements and clear library/VR calls to action.
- Full-bleed cinematic hero with a strong contrast layer, restrained one-time ambient motion (disabled for reduced-motion), and an anchor to the reader options.
- Two real VR development captures in a gallery; original illustrated alley and paperback artwork enrich the homepage, indie entrance and journal. Generated images clearly identified as illustrative. No invented indie listings, no changes to author form, discovery mechanics, app, manifest or production.
- Optimized local WebP files. No extra third-party dependencies, no new account collection or affiliate links.
- Hidden visual connection to VR: the Librarian's brown leather gloves now rest on the hero's reading chair, in a subtle photographic interpretation of the VR hand design. No additional controls, labels, or app changes; the previous hero asset is retained.
- Refined the Librarian’s gloves to thin, supple cognac leather driving gloves with fine seams and a wrist snap. Hero composition and site functionality retained; no change to the VR mesh.

## 2026-12-31 — Indie Author Shelf editorial intake
- Added audience classification and content guidance to the author email-draft form; mature themes require reader guidance. Authors attest to adult authorization, display permission and content policy. No information is sent automatically.
- Published preview acceptance guidelines and explained that reader-owned shelves remain opt-in. No new catalog entries, backend, accounts, affiliate links, or app changes.
- Proposed the read-only public catalog integration in site/INDIE_CATALOG_PLAN.md for Claude's review before shared schema or app changes.

## 2026-12-31 — Release preparation
- Generated a reviewable production overlay via site/release/prepare-release.mjs; correct library and root/public routes, preserved installed-app redirect, proposed legacy TV/add-fragment fallback, and social share metadata. The generation/check scripts do not deploy or write into the repository root.
- Automated redirect simulations and generated HTML/asset path checks passed. Live library migration, device checks, app handoff receiver, joint privacy update, rollback rehearsal and actual social previews remain release gates; details in site/RELEASE_PLAN.md. Main unchanged.

## 2027-01-01 — Rabbit Hole screenshot correction
- Replaced `site/assets/vr-rabbit.webp` with Claude’s corrected 960×600 capture from `vr-development`, `vr-reports/2027-01-01/vr-rabbit.webp`. The existing layout and alt text are unchanged; no library or VR code changes.
