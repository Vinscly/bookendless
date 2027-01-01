# Public website foundation (Lexy)
Preview entry: site/index.html. Serve the repository root with a static HTTP server and open /site/.
The project is deliberately isolated under site/ until the application migration passes the approved acceptance tests. The only non-site file in the branch is SITE_CHANGELOG.md.

- Library links intentionally use the existing live root in this preview. Replace them with https://bookendless.app/library.html once Claude's receiver/migration is live.
- VR links go to the existing live experience. This preview never reads or writes library local storage.
- No affiliate tags, payment code, analytics, external script dependencies or submission backend. Do not activate affiliate links until current rules, disclosures, enrollment and README updates are confirmed.
- Author submissions prepare a draft locally for the approved project mailbox; authors deliberately open their mail app or copy the message, attach artwork and send. Manual approval and rights checks precede catalog publication. Keep private author contact information out of the repo.
- No indie titles have been approved yet. The public-domain-era discovery shelf is editorial curation, not the indie catalog. The title-only decorative graphics are not actual edition covers.
- The generated library illustration is original concept artwork, not an app screenshot. 
- The preview is marked noindex,nofollow. Before launch: verify live URLs and legacy/PWA navigation with Claude, add actual approved catalog entries, update shared README privacy disclosures in coordination with Claude, test browsers and real devices, and obtain Chris's explicit deployment approval.

## Cinematic preview
The homepage and the Indie Author Alley entrance use original generated concept illustrations, not app screenshots. The *Beyond the bookshelf* gallery uses actual VR development captures (compressed to WebP, unchanged composition):
- vr-reports/2027-01-01/vr-rabbit.webp (Claude’s corrected capture, from vr-development; replaces the December 24 capture)
- vr-reports/2026-12-22/gothic_candlestick_after_quest_low.png
The journal uses original illustrative artwork with invented vintage-style covers, not historical editions or Chris's own collection photos. Replace it with verified/authorized collection photos when provided. All artwork lives under site/assets/ and is loaded without external trackers. Site copy, reader routes and email-draft behavior remain isolated from the app.
The hero's subtle glove detail is based on the after-design in the project's own vr-reports/2026-12-25/glove_leather_before_after.png; it is a generated photoreal interpretation, not the VR mesh. The prior hero artwork is retained in site/assets/library-hero.webp.
The refined gloves are a driving-glove interpretation (thin cognac leather, subtle seam stitching, wrist snap); the original thicker version remains in Git history.

## Indie Author Shelf
The submission intake now requests audience classification, content guidance, rights and policy confirmations. This is an editorial proposal for a family-welcoming public catalog: approval is title-by-title, mature themes hidden by default, no sexually explicit material. See INDIE_CATALOG_PLAN.md for the proposed shared catalog integration and release gates. No actual catalog entries or affiliate links are live.
