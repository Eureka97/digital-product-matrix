# Digital Product Matrix

Three data-driven, original English digital products + a zero-dependency build pipeline + a config-driven one-command Pocketsflow batch publisher.

## Live products (all verified on Pocketsflow)

| Product | Category | Price | Live page |
| --- | --- | --- | --- |
| The Freelancer Money Kit | Business & Money | $39 | https://zechen.pocketsflow.com/freelancer-money-kit |
| Midnight Studio - Developer Theme & Icon Pack | Design | $29 | https://zechen.pocketsflow.com/midnight-studio-theme-pack |
| 120 Client-Situation AI Prompts | Self-Improvement / AI | $47 | https://zechen.pocketsflow.com/120-client-situation-ai-prompts |

Launch code: `LAUNCH20` (20% off, bound to all three).

## Why these three

Selected from cross-platform sales data (Gumroad 236,706 tracked listings, Etsy public shop sales, Whop Trends) rather than intuition. Full analysis in [`research/market_research_2026.md`](research/market_research_2026.md).

| Data signal | Product built |
| --- | --- |
| Business & Money $10.1M on Gumroad; "Invoice Template Google Sheets" evergreen on Etsy | Formula-driven 7-sheet money dashboard + invoice/quote templates + playbook |
| Dracula Pro $654K, iOS Icons $463K | Original 13-token dark palette + 4 installable theme targets + 48 hand-authored SVGs |
| Validated $47 situation-first prompt pack: 256 sales / $11,891 in 7 months | 24 real client situations x 5 guarded prompts = 120 original prompts |

## Rebuild everything from scratch

```bash
python build/gen_money_kit.py
python build/gen_midnight_studio.py
python build/gen_client_prompts.py
python build/package_all.py
node publish/publish_batch.mjs --dry-run
```

Zero npm / pip dependencies. `build/minipdf.py` is a PDF 1.4 writer; `build/minixlsx.py` is a multi-sheet OOXML writer with live formulas, number formats and styles.

## Publish to Pocketsflow

```bash
cp publish/.env.example publish/.env   # set POCKETSFLOW_API_KEY=pk_live_...
node publish/publish_batch.mjs
```

`publish/products.json` is the single source of truth: add a new entry (name, price, slug, HTML description, bundle, cover, gallery) and the same publisher handles upload, gallery binding, download limits (5 / 7 days), PDF buyer-email stamping, 30-day refund policy, checkout session and launch discount. Re-running is idempotent by product name.

## Repository layout

```
assets/        Cover + preview PNGs generated for each product
build/         Zero-dependency PDF / XLSX engines + 3 product generators + packager
products/      Deliverable source files for each product
publish/       Config-driven batch publisher, products.json, .env.example
research/      Data-driven selection report
LAUNCH_CHECKLIST.md
```

## License & safety

All product content, palette values, SVG paths, formulas and prompt text are original works. `.env` and `publish/dist/launch-results.json` are gitignored and never committed.
