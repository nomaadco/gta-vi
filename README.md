# GTA VI Tracker

Patrick's own GTA VI 100% tracker, published at https://gta.nomaad.co behind a password.

## What's where
- `data/catalog.json`: everything there is to track (missions, missables, collectibles, map pins, tattoos, clothing, 100% rewards).
- `data/progress.json`: what Patrick has done. The site saves checkmarks here through the GitHub API.
- `site/template.html`: the page. `build.py` puts both data files inside it.
- `.github/workflows/deploy.yml`: on every push to main, checks the data, builds, locks with `SITE_PASSWORD` (StatiCrypt) and publishes to Pages.

## One-time setup
1. Settings > Pages > Source: **GitHub Actions**. Custom domain: `gta.nomaad.co` (DNS: CNAME `gta` -> `nomaadco.github.io`), then Enforce HTTPS.
2. Settings > Secrets and variables > Actions: add `SITE_PASSWORD`.
3. On each device, open the site's **Sync** tab and paste a fine-grained GitHub token with Contents read/write on this repo only.

## Local check
    python build.py                       # writes build/index.html (open it in a browser)
    python -m unittest discover -s tests
