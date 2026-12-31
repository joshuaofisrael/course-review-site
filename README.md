# course-review-site (CourseGauge)

Static professional certification lookup site for Joshua Israel Ventures LLC. Plain HTML/CSS, Python build (stdlib only).

- Edit certification facts in `data/certifications.json` (official sources only; never invent missing figures)
- Legacy course-platform tables remain in `data/reviews.json`, `data/compare.json`, `data/pricing.json` for the archived tracker/calculator
- Regenerate: `python3 build.py`
- Output: `index.html`, `certifications/`, quiz, archived price tools, legal pages, `sitemap.xml`, `robots.txt`, `ads.txt`, `llms.txt`
- Thin former review/compare URLs are folded with `meta http-equiv="refresh"` stubs (GitHub Pages cannot emit HTTP 301s)

## Intellectual property
All writing, structure, design, the "CourseGauge" name and the SVG logo are original work of Joshua Israel Ventures LLC. Certification facts are taken from certifying bodies' public pages and cited on every lookup. Credential names are used only descriptively (nominative fair use).

## IndexNow
Key file: `2e39508c439447c8b3541321bc9f2792.txt`. After each deploy, run `python3 indexnow.py`.

## SEO audit
`python3 audit.py` checks built pages. Redirect stubs are skipped. Target 0 issues on indexable pages.
