# City Energy Partnerships

Free estate energy analysis and decarbonisation guides for UK councils, at
cityenergypartnerships.co.uk. Built from Hospital Energy Insights: the same
analyser and solar calculator, with council building presets and council
guides (estate decarbonisation, funding, long-term energy partnerships,
delivery models, heat network zoning and each building type).

The analyser runs entirely in the visitor's browser: meter data is never
uploaded.

## The journey

1. **Upload** half-hourly files for every metered building (`site/analyser/`).
2. **Rank** buildings by type: base load, out-of-hours use, unusual days.
   New sites start on the civic office preset.
3. **Check headroom** against agreed supply capacity for heat pumps and EV charging.
4. **Size solar** building by building, passed to `solar-calculator.html`.
5. **Report**: building and estate PDFs and Excel.

## What's here

| Path | What it is |
| --- | --- |
| `site/` | The published website (Netlify publishes this folder, see `netlify.toml`). |
| `site/analyser/index.html` | The analyser, one self-contained page built from `analyser/`. |
| `site/solar-calculator.html` | The solar calculator, built by `tools/build_calculator.py`. |
| `tools/build_pages.py` | Builds every page in `site/` (and the calculator page). Run `python3 tools/build_pages.py` after any edit. |
| `tools/kit.py` | Site settings (name, domain, contact, lead email), layout, nav, footer and structured data. |
| `tools/pages_council.py` | Council decarbonisation hub, partnerships, delivery models, funding, heat networks and building type pages, each sourced and dated. |
| `tools/pages_guides.py` | Data guides, the worked leisure centre example, glossary and the guides index. |
| `tools/pages_solar.py`, `tools/pages_solarguides.py` | Solar sizing page and the solar guides taken from the UK Solar Calculator (`tools/content/solar/`). |
| `tools/vendor/` | The UK Solar Calculator's own calculator page and stylesheet, kept unchanged so its method stays in step. |
| `analyser/` | Source of the analyser (React, TypeScript, Vite). |

## Updating

```
cd analyser && npm ci && npm test && npm run build   # analyser
python3 tools/build_pages.py                         # pages and calculator
node scripts/check-static-site.mjs                   # links, images, SEO
```

To take a newer calculator from the UK Solar Calculator, copy its
`calculator.html` and `css/shared.css` over the two files in `tools/vendor/`
and rebuild. The build stops if a replacement no longer matches.

### Search and duplicate content

- **Search titles and descriptions** live in `tools/seo_meta.py` (titles up to
  60 characters, descriptions 120 to 160). The build warns about any page
  outside those limits.
- **Pages copied from the sister sites** (supplier data guides, MPAN, prices,
  non-energy charges, benchmarks, and the general solar cost,
  generation and method guides) stay for the journey, but their canonical link
  points at the original on Half Hourly Insights or the UK Solar Calculator, and
  they're left out of the sitemap and llms.txt. The list is
  `CANONICAL_ELSEWHERE` in `tools/kit.py`. Rewrite a page for healthcare before
  taking it off that list.
- **The worked example** uses the made-up `site/samples/example-hospital.csv`
  (`python3 tools/make_samples.py`). Its figures are locked in
  `analyser/tests/website-claims.test.ts`, so a change to the file or the engine
  fails the tests instead of leaving the page out of date.

### Keeping pages current

Funding, policy and price pages are reviewed every six months, other guides
every year. `python3 tools/review_due.py` lists what's due; the build also
warns about anything overdue. After checking a page's figures against their
sources, update its date in `tools/review.json`. Change a figure on a guide and
the same figure on `nhs-estates-energy-facts.html` in the same commit.

### Funding tracker and monthly update

`funding-tracker.html` is built from `tools/pages_tracker.py`. A monthly
scheduled task re-checks every row against its source, edits only that file,
rebuilds and opens a pull request. Review and merge it, then send the update to
the `updates` sign-ups (export them from Netlify Forms). Scotland and Wales
pages live in `tools/pages_nations.py`.

## Who runs it

Run by Kinetic Energy Consulting, as with the UK Solar Calculator and Half
Hourly Insights. Named contact: Paul Johnston. Not affiliated with or endorsed
by any council or government body. These are set at the top of `tools/kit.py`.

## Before going live

- **Domain:** cityenergypartnerships.co.uk, registered at Porkbun (28 Nov 2026). DNS at Porkbun: `ALIAS` at the apex to `apex-loadbalancer.netlify.com`, `CNAME www` to `cityenergypartnerships.netlify.app`. Email forwarding records (MX, SPF) are Porkbun's; keep DNS at Porkbun.
- **Netlify:** project `cityenergypartnerships`, publishing `site/` from `main`. Add the domain as primary under Domain management.
- **Email shown:** `enquiries@cityenergypartnerships.co.uk`, a Porkbun forward to the owner's inbox.
- **Forms:** Netlify Forms. Two forms: `enquiry` (contact page) and `updates` (the monthly funding update sign-up on the tracker, Scotland and Wales pages). Turn on form detection under Forms in Netlify, then add an email notification for each form under Forms > Form notifications.
- **Analytics:** off until this site has its own Cloudflare Web Analytics token (`ANALYTICS` in `tools/kit.py`).
- **Google Maps key:** add the domain to the solar calculator key's allowed referrers.
- **Images:** add council photos to `site/images/heroes/` (`tools/make_heroes.py`) and `site/images/guides/`.

## IndexNow

`netlify-plugins/indexnow/` runs after every successful production deploy and tells Bing and the other IndexNow search engines (not Google, which doesn't take part) which public pages are new, materially changed or removed. It reads the sitemap, skips noindex pages and pages whose canonical points elsewhere, and never re-sends unchanged pages. Failed sends retry on the next deploy. The result shows in the Netlify deploy log as "IndexNow: ...". Tests: `node --test netlify-plugins/indexnow/selftest.cjs`. The key file is `d6d99aeabd1231f5fae96d70b81e9470.txt` at the site root; don't delete it.
