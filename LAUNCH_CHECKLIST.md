# Launch Checklist - Digital Product Matrix

## Done
- [x] Cross-platform data research and category selection
- [x] 4 original deliverables built (PDF xref verified, XLSX XML/formulas verified, CSV column alignment verified, JSON/SVG parsed)
- [x] Cover + 2 preview images generated per product
- [x] ZIP bundles uploaded and bound to each Pocketsflow product
- [x] Download limits ON (5 downloads / 7 days) + PDF buyer-email stamping ON
- [x] 30-day refund policy attached to all products
- [x] Hosted checkout sessions generated
- [x] `LAUNCH20` 20% discount bound to all 5 products (4 matrix + tarot)
- [x] Public product pages return HTTP 200
- [x] Identity verified + domestic CN bank payout account connected (`/payouts/status` = active, on_demand)
- [x] End-to-end $0 self-test: checkout -> order -> receipt email -> download entitlement verified
- [x] Refund API scope verified (`money` scope required; temporary key created, tested, and revoked)
- [x] Conversion settings ON: testimonial request after 3 days, testimonial wall, checkout strip, social proof (threshold 3 sales)
- [x] Static storefront catalog + GitHub Pages site live (`https://eureka97.github.io/digital-product-matrix/`)
- [x] Free lead-magnet kit built and published ($0, `freelance-rate-overdue-quick-kit`) with upgrade path inside
- [x] 5 long-tail SEO guides with FAQPage JSON-LD live under `/guides/`
- [x] 10 Pinterest Pins (1000x1500) + `pinterest-bulk-upload.csv` ready
- [x] 30 social posts + 14-day schedule + 3 Reddit value posts ready in `marketing/social/`

## Etsy status (resolved: not viable for a new mainland-China account)
- Etsy official: "At this time, new shops cannot open in China"; Hong Kong is a supported shop country, requiring a real +852 number plus matching HK identity/address/bank chain and Persona verification.
- No +86 phone channel exists for a Hong Kong shop, and virtual numbers / bought accounts violate seller policy (account termination + frozen funds).
- Decision: skip Etsy; run the self-controlled traffic pack below instead.

## Growth actions (the part that actually drives revenue)
- [ ] Upload `marketing/pins/` via `pinterest-bulk-upload.csv` to 3-5 boards (Freelance Tips, Small Business Tools, Notion Templates, Developer Aesthetics)
- [x] 30-day schedule built (`marketing/social/30_day_schedule.csv` + `schedule.json`, 2026-12-29 → 2027-01-27, 30 posts mapped to exact product/guide URLs)
- [x] Day 01 published on X (@alifun17) with link in first reply; daily 20:30 automation enabled for the remaining 29 posts (tracked in `marketing/social/published_log.json`)
- [x] Log in to LinkedIn before Day 03 (2026-12-31) — verified: account 陈棘, "Start a post" composer open with "Post to Anyone" visibility
- [x] Switch X @alifun17 from protected to public (verified: anonymous non-logged-in browser can read the post)
- [ ] Submit the 5 `/guides/` pages to Google Search Console and Bing Webmaster Tools; build 3-5 contextual backlinks (Reddit answers, Indie Hackers, newsletter mentions)
- [ ] Add product entry points on Mystic Star Tarot site and other owned properties
- [ ] Collect first 3 sales to unlock social proof, then request testimonials via the automated 3-day email
- [ ] Track source -> conversion for 14 days, double down on the channel that converts
- [ ] Once a real paid order exists, test one refund with a short-lived `money`-scope API key and revoke it afterwards
