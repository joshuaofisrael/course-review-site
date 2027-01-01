# Legal gate report — coursegauge.com (2027-01-01)

Branch: `legal-gate-2027-01`  
Operator: Joshua Israel Ventures LLC (Florida LLC); CourseGauge trade name  
Scope: conservative legal-risk remediation for credential claims, review honesty, FTC affiliate disclosure, provider logos/screenshots, consent/privacy alignment, and licence inventory.  
**Does not claim zero risk or legal compliance.** Draft PR only; do not merge or deploy without owner approval.

## Overlapping open PRs (do not merge this gate into them blindly)

| PR | Title | Overlap note |
| --- | --- | --- |
| **#18 (pending)** | Rebrand CourseGauge as a professional certification lookup | Large pivot; folds most reviews/compares into `/certifications/`. Credential sourcing rules in this gate should be ported if #18 lands. |
| #17 | Refresh stale course prices and add sourced buyer guides | Price/source freshness |
| #16 | Add sourced guides and expand thin CourseGauge pages | Content depth |
| #15 | Expand thin pages and add original course guides | Content depth |
| #14 | Load GA4 on every page with Consent Mode v2 | Consent/analytics (partially superseded by this gate’s GPC + beacon gating) |
| #13 | Centralize dated prices and hide figures that have not been rechecked | Dating of prices |

## Live vs repo

Fetched `https://coursegauge.com/` (HTTP 200, Cloudflare Pages). **Live diverges materially from this repo on consent:** live head loads `gtag/js` immediately, sets a non-EEA default of `analytics_storage:"granted"`, and includes an ungated Cloudflare `beacon.min.js`. Live banner text also differs (EEA-only framing) and privacy link is `/privacy`. **live-only content / behaviour; fix must be ported** when deploying this branch — do not assume production already matches repo. No Cloudflare deploy was run from this agent.

## Issue table

| domain | exact URL | observed issue | priority | current evidence (short quotes, file paths) | fix made | test results | unresolved requirement / owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| coursegauge.com | `/news/alison-free-interactive-python-coding-labs.html` | Credential claim “CPD-accredited” without issuing-body link/timestamp | P0 | `news.py`: “Alison's certificates are its own CPD-accredited credentials…” | Rewrote to cite Alison Help certificate page (20 Nov 2026 read via review sources); no CPD claim without issuer page; explicit no job/outcome guarantee | Rebuild OK; string absent in built HTML | Counsel may still want a primary CPD issuer URL if Alison asserts one later — Joshua / counsel |
| coursegauge.com | `/compare/coursera-vs-udemy.html`, `/compare/best-online-course-platforms-for-certificates.html`, quiz, Coursera review | “Recognised certificates” / employer-recognition wording without clear issuer+timestamp+no-outcome hedge | P0 | `data/compare.json` answer/desc; `extras.py` quiz option “Yes, one employers recognise”; Coursera `good`/`tagline` | Reworded to partner/university certificates; added issuer-linked Coursera Professional Certificates source; sources footer states no employer/job guarantee; quiz option includes “not a job guarantee” | Rebuild OK; spot checks pass | Ongoing: every future credential claim needs issuer link + date — editorial process / Joshua |
| coursegauge.com | Review/compare pages generally | Method could be read as hands-on testing; institutional byline only | P0 | About promised “we say when we have not personally tested”; most reviews said “page we read” without sitewide method line | Sitewide method note under byline: public pages only unless page says enrolled; no invented reviewers/testimonials; About + Disclaimer strengthened | Rebuild OK; Coursera/Kajabi contain method note | no finding on invented named reviewers (none found) |
| coursegauge.com | Sitewide affiliate disclosure | On-site disclosure accurate (no affiliates); outreach drafts contradicted it | P0 | Banner + `disclosure.html`: no affiliate relationships; `outreach/2026-10-16-*.txt` claimed pages “carry affiliate links” | Corrected three outreach drafts; preserved originals under `_legal_hold/outreach/` | Disclosure still present on all pages; no `rel=sponsored` affiliate URLs found | If affiliates added later: label + `rel=sponsored` + update disclosure — Joshua |
| coursegauge.com | Provider logos / screenshots | Policy said none; two AI assets may show people/faces and undercut “objects only” | P0 | `creator-recording-course*`, `online-course-laptop-desk*` used on Kajabi/Thinkific/Teachable-vs-Thinkific; captions sometimes omitted “AI-generated” | LEGAL hold copies in `_legal_hold/images/`; pages rebuild to category scene images; files kept at `/images/` URLs (no 404); assets.json + image-policy updated | Kajabi HTML no longer references held set; AI captions restored via build | Owner review before re-attaching held images — Joshua |
| coursegauge.com | `/privacy.html` + network behaviour (repo + live) | Privacy advertised AdSense; ads.txt empty / no ads tags; repo previously ungated CF beacon; **live currently loads GA+beacon before consent** (analytics_storage granted outside EEA list) | P0 | Live HTML head gtag config + ungated beacon; repo `build.py` prior BEACON; privacy AdSense text | Branch: privacy rewritten; GA+CF only after Accept; GPC=reject; `page_location` path-only; Consent Mode defaults denied; LEGAL_HOLD_ADS keeps ads.txt empty | Local consent test **pass** (0 before / 0 reject); **live fails until deploy** | Port/deploy only with owner approval; Google-certified CMP if personalized ads return in EEA/UK/CH — Joshua; edge Sec-GPC — Joshua / infra |
| coursegauge.com | Codecademy trial on Brilliant vs Codecademy | Stale “7-day trial” after Codecademy review withdrew day count | P1 | `data/compare.json` Brilliant FAQ still claimed 7-day trial | Aligned with 21 Nov 2026 Codecademy re-check (try-for-free / Basic tier) | String removed from compare page | Re-check Codecademy help when article returns — editorial |
| coursegauge.com | Multiple reviews | “Facts checked October 15, 2026” older than “Last updated” | P1 | `build.py` `srcs()` only used update date if ≥2026-11-20 | Facts checked uses page update `nice` date when present | Coursera shows Facts checked October 19, 2026 | LinkedIn Learning still lacks its own `updated` object — editorial re-check |
| coursegauge.com | Footers | LLC named mainly on legal pages | P1 | `_legal_foot` split | LLC + address on every footer | Present on home | Florida LLC vs Michigan mailing address explanation — counsel / Joshua |
| coursegauge.com | Homepage / tracker counts | “20 platforms” while `reviews.json` has 22; tracker missing Thinkific/Kajabi | monitor | Home copy; `data/pricing.json` length 20 | Left alone this sprint (out of credential focus; not deleted) | Noted | Add Thinkific/Kajabi to tracker or correct counts — Joshua |
| coursegauge.com | Job/outcome guarantees | Searched for job guarantees / invented outcomes | monitor | Disclaimer + reviews | Disclaimer now explicit on certificates/jobs; no “guaranteed job” tripwires in legal_gate | `legal_gate.py check`: 0 HOLD_REVIEW | no finding for explicit job guarantees in prior copy |
| coursegauge.com | Invented reviewers / fake testimonials | Searched | monitor | Institutional “editorial team” byline only | Method note reinforces | Spot check | no finding |
| coursegauge.com | FTC affiliate disclosure prominence | Banner on every page + disclosure page | monitor | `build.py` disc banner | Kept; outreach aligned | Present Accept/Reject equal | no finding on missing on-site FTC disclosure (current status: no affiliates) |
| coursegauge.com | Provider logos/screenshots in use | Page image scan | monitor | image-policy | Confirmed text trademarks only for brands | no finding for third-party logo/screenshot republication |
| coursegauge.com | Legal pages inventory | about, contact, privacy, terms, disclaimer, disclosure, image-policy | P1 | All present; contact via FormSubmit | Privacy/disclaimer/image-policy/about updated; others adequate | Legal-pages check below | Brand/DBA/trademark clearance — counsel; DMCA process if UGC added — counsel |
| coursegauge.com | Accessibility | WCAG 2.2 AA target | P1 | Consent controls, labels | Automated axe on home + 2 key pages | See a11y section | Manual keyboard/SR flows and full AA conformance — not claimed; owner / a11y specialist |

## Unverified / out of scope this PR

- Counsel review of Florida LLC vs Michigan address presentation.
- Google-certified CMP (needed only if personalized AdSense returns in EEA/UK/CH).
- HTTP `Sec-GPC: 1` edge enforcement (client `navigator.globalPrivacyControl` handled; header cannot be fully simulated as geo-IP).
- Full sitemap crawl of every outbound official source against live robots.txt of each provider (requests kept light).
- PR #18 certification pages’ credential tables (not in this branch’s tree).

## Tests actually run

### Build
- `python3 build.py` — success (2027-01-01).

### Consent (Playwright; `scripts/consent_test.mjs` → `reports/consent-test-*.json`)
Fresh contexts; US (`en-US`, `America/New_York`) and EEA-like (`de-DE`, `Europe/Berlin`). **Real geo-IP cannot be simulated.** Modes: default + GPC (`Sec-GPC: 1` and `navigator.globalPrivacyControl`).

| Target | Locale | Mode | Nonessential reqs before interact | After reject/GPC | After accept | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| local branch `http://127.0.0.1:8765` | US / EEA-like | default | **0** | **0** | 3 (gtag + beacon) | Accept/Reject equal; Cookie settings present |
| local branch | US / EEA-like | gpc | **0** | **0** | n/a | Banner hidden; treated as reject |
| **live** coursegauge.com | US / EEA-like | default | **4** (gtag, GA collect, beacon) | 0 new after reject | present | **Fails gate** until this branch is deployed |
| live | US / EEA-like | gpc | **4** | — | — | Live lacks GPC-as-reject |

### Accessibility (axe-core via Playwright; home, Coursera review, disclosure)
- After source-list target-size CSS fix: **0 violations** on all three pages (`reports/a11y-axe-2027-01-01.json`). Automation does not prove WCAG 2.2 AA conformance.

### Legal pages check
about, contact, privacy, terms, disclaimer, disclosure, image-policy — **OK** for LLC naming, affiliate status, ads/consent text alignment on privacy, outcome disclaimer.

### Legal gate script
- `python3 scripts/legal_gate.py check --no-queue` — **0 HOLD_REVIEW** (59 pages).

### Licence manifest
- `license-manifest.csv` — 78 rows (images, originals, datasets, FormSubmit, explicit no-finding for provider logos/screenshots). Attribution ≠ permission.

### Link check (changed pages)
- Internal hash/`/privacy.html`/quiz template false positives only in naive file checker; files resolve on static server.
- Light outbound HEAD/GET: Coursera, Alison help, adssettings, gaoptout **200**; Codecademy pricing **503** at check time (not treated as removed).

### SEO audit.py
- Still reports LLC/copyright outside former “legal-only” heuristic (intentional: LLC now on every footer). Not treated as a legal defect.
