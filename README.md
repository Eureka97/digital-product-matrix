# Digital Product Matrix

Four data-driven, original English digital products + a zero-dependency build pipeline + a config-driven one-command Pocketsflow batch publisher + a static storefront.

## Live products (all verified on Pocketsflow)

| Product | Category | Price | Live page |
| --- | --- | --- | --- |
| The Freelancer OS - Notion Client & Finance Hub | Notion / Productivity | $79 | https://zechen.pocketsflow.com/freelancer-os-notion-hub |
| The Freelancer Money Kit | Business & Money | $39 | https://zechen.pocketsflow.com/freelancer-money-kit |
| Midnight Studio - Developer Theme & Icon Pack | Design | $29 | https://zechen.pocketsflow.com/midnight-studio-theme-pack |
| 120 Client-Situation AI Prompts | Self-Improvement / AI | $47 | https://zechen.pocketsflow.com/120-client-situation-ai-prompts |

Plus the companion tarot product in the sister repo: https://zechen.pocketsflow.com/mystic-star-tarot-system ($29).

Launch code: `LAUNCH20` (20% off, bound to all five products). Storefront: [`storefront/index.html`](storefront/index.html).

## Why these products

Selected from cross-platform sales data (Gumroad 236,706 tracked listings, Etsy public shop sales, Whop Trends) rather than intuition. Full analysis in [`research/market_research_2026.md`](research/market_research_2026.md).

| Data signal | Product built |
| --- | --- |
| Notion systems $79-129 reaching $559K-$1.9M on Gumroad | 6 import-ready CSV databases, 8 paste-ready formulas, 6 views, 12 SOPs |
| Business & Money $10.1M on Gumroad; "Invoice Template Google Sheets" evergreen on Etsy | Formula-driven 7-sheet money dashboard + invoice/quote templates + playbook |
| Dracula Pro $654K, iOS Icons $463K | Original 13-token dark palette + 4 installable theme targets + 48 hand-authored SVGs |
| Validated $47 situation-first prompt pack: 256 sales / $11,891 in 7 months | 24 real client situations x 5 guarded prompts = 120 original prompts |

## Rebuild everything from scratch

```bash
python build/gen_money_kit.py
python build/gen_midnight_studio.py
python build/gen_client_prompts.py
python build/gen_freelancer_os.py
python build/package_all.py
node publish/publish_batch.mjs --dry-run
```

Zero npm / pip dependencies. `build/minipdf.py` is a PDF 1.4 writer; `build/minixlsx.py` is a multi-sheet OOXML writer with live formulas, number formats and styles.

## Publish to Pocketsflow

```bash
cp publish/.env.example publish/.env   # set POCKETSFLOW_API_KEY=pk_live_...
node publish/publish_batch.mjs                  # all products
node publish/publish_batch.mjs --only=freelancer-os  # single product
```

`publish/products.json` is the single source of truth: add a new entry (name, price, slug, HTML description, bundle, cover, gallery) and the same publisher handles upload, gallery binding, download limits (5 / 7 days), PDF buyer-email stamping, 30-day refund policy, checkout session and launch discount. Re-running is idempotent by product name.

### API key scopes
- `read` + `write` (default): products, images, discounts, checkout sessions, downloads, orders.
- `money` scope is required for **refunds, disputes and subscription billing**. Create a separate `money`-enabled key only when processing a refund, then revoke it.

### Verified payout & delivery state
- `GET /payouts/status`: `state=active`, `payoutsEnabled=true`, `payoutAccountStatus=connected`, `identityVerificationStatus=approved`, `payoutCountry=CN`, `schedule=on_demand` (withdraw available balance daily).
- End-to-end $0 self-test completed: discount -> hosted checkout -> order `6b3387044f90f5b2dd10eef3` -> receipt email `emailSent=true` -> download entitlement bound (5 downloads / 7 days, main ZIP). Note: PDF buyer-email stamping is enabled at the product level, but ZIP bundles show `stamped=false` at the order level; use individual PDF delivery if per-buyer stamping is critical.
- `$0` orders have no card payment attached, so `POST /orders/{id}/refund` returns `no_payment` as expected; real paid orders can be refunded with a `money`-scope key.

## Repository layout

```
assets/        Cover + preview PNGs generated for each product
build/         2 zero-dependency document engines + 4 product generators + packager
products/      Deliverable source files for each product
publish/       Config-driven batch publisher, products.json, .env.example
research/      Data-driven selection report
storefront/    Static product catalog landing page
LAUNCH_CHECKLIST.md
```

## License & safety

All product content, palette values, SVG paths, formulas and prompt text are original works. `.env`, `preview.png` and `publish/dist/launch-results.json` are gitignored and never committed.
