# GlobeSalt — Jekyll (GitHub Pages)

Static site for https://globesalt.com built with Jekyll.

## Local
```bash
bundle install
bundle exec jekyll serve
```
Visit http://localhost:4000

## Edit
- Products: `_products/*.md`
- Categories: `_categories/*.md`
- Navigation: `_data/nav.yml`
- Styles: `assets/css/custom.css`

## Deploy
Push to GitHub and enable **Settings → Pages** (GitHub Actions workflow included).

## Domain
CNAME is set to `globesalt.com` — configure DNS and enforce HTTPS in Pages settings.


## Data-driven catalog
- Edit `_data/catalog.yml` to add or change products (sizes, moisture, packaging, etc.).
- On push, GitHub Actions runs `scripts/generate_products.py` to create `_products/*.md` automatically.

**Notes & constraints**
- Vacuum salt: ≥ 99.7% NaCl, moisture < 0.2%.
- Food iodization: applies only to food salt variants.
- Tablets: typical 25×15 mm, 10/25 kg.
- Common curves: 0–4, 0–8, 4–10 mm; fine bands 0.2–0.8 and 0.2–1.2 mm.
- Moisture ranges supported: 0.25%, 0.5%, 1.0%, 1.5%, 2.5%, 3.5%, 4.5% variants as needed.


## Catalog editing guide
- Edit `_data/catalog.yml` to add or modify SKUs
- Keys: handle, title, category, purity, moisture, sizes[], packaging[], source, iodized (food only), anti_caking, downloads[]
- Commit & push; GitHub Actions will regenerate `_products/*.md` and deploy.

## Downloads
Place final PDFs under `/downloads/tds/` and `/downloads/sds/` with the same filenames used in the catalog. Current files are placeholders.


## Regions & Arabic mirrors
- Add `regions: [EU, UK, US, Canada, GCC]` to catalog items to tag market targeting.
- Optional Arabic fields: `ar_title`, `ar_notes`. The generator produces mirrored pages under `/ar/_products/`.
- Arabic products index is available at `/ar/products/`.


## RFQ Contact Form
- Set `contact_email` in `_config.yml` (default: sales@globesalt.com).
- Optional: set `formspree_id` to enable POST to Formspree. Without it, the form falls back to a `mailto:` compose.
- Product pages include a **Request a Quote** button that links to `/contact/?product=<handle>` and auto-fills the hidden field.

## Regional Category Pages
- New pages under `/regions/<region>/<category>/` filter by both region tag and product category.
- Regions supported: EU/UK, US/Canada, GCC/MENA.
