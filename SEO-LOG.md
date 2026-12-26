## 2026-12-26 (high-RPM day: 2 upgrades, 1 refresh)

**Priority:** two substantive upgrades (Best Free Online Course Platforms, Brilliant review) and one named refresh (Codecademy). Edited the built HTML directly rather than running `build.py` or `update_prices.py`, per today's instruction, and verified the GA4 Consent Mode v2 snippet and the Cloudflare Web Analytics beacon are still present on every edited page afterward (`G-H2V3Q60MXM` and the `cloudflareinsights` beacon script, both unchanged). Did not touch `/pricing-tracker/`, the homepage cost block, `reviews/datacamp.html` or `reviews/udacity.html` (already done 23 Dec).

**Re-checked live on 26 Dec 2026, directly on each provider's own page:**
- Brilliant subscribe page: individual $17.50/mo list, $14/mo under a "Save 20% this Holiday Season" sale ($210 vs $168 a year); family (6 seats) $35/mo list, $28/mo sale ($420 vs $336 a year). That's a *lower* list price than the $20/$40 we read on 20 Nov, with the same $14/$28 sale price now framed as 20% off instead of 30%. Brilliant's free-vs-Premium help article was itself updated 17 Dec 2026 and no longer states an exact daily free-learning number, so the review's long-standing "2 keys a day" line was retired. The trial, cancellation and refund help articles, and the Terms of Use, were re-read and added as sources (no self-serve refund guarantee; nonrefundable except where law requires it).
- Codecademy pricing page: Basic $0, Plus $14.99/$29.99, Pro $19.99/$39.99, unchanged since 15 Oct. The free-trial and refund help articles, which 404'd on our 21 Nov check, loaded cleanly this time: 7-day trial (card required, billed day 8), no prorated or full refunds. Both are now stated as checked facts instead of open questions.
- Khan Academy, Alison and Duolingo help pages: unchanged from prior checks, re-dated 26 Dec. edX's own audit-vs-verified comparison table was itself updated 22 Dec 2026 (a real, recent change on edX's side, not ours) and re-read 26 Dec. Coursera Plus: a materially different offer from our last check, $199 for the first year against a $399 list (previously recorded as $59/month or $399/year), 7-day trial on monthly / 14-day refund on annual, offer stated to end 2 Feb 2027.

**What changed:**
- `compare/best-free-online-course-platforms.html`: expanded short answer naming which platforms are free end-to-end (Khan Academy, Codecademy Basic) vs free-up-to-a-point (Alison study vs. certificate, edX audit vs. verified, Coursera preview vs. Plus, Duolingo lessons vs. Super). Replaced the by-platform-column table with a six-row table (Khan Academy, Alison, edX, Duolingo, Coursera, Codecademy) with a "what's free / what needs payment / Checked" structure, every row dated 26 Dec 2026. Added a sixth FAQ ("Is Codecademy really free?"), updated the Coursera FAQ with its current $199/$399 Plus offer, and swapped two off-topic MasterClass next-read cards for Codecademy and edX reviews. Dropped the expired edX CYBERMONTH2026 promo citation.
- `reviews/brilliant.html`: new H1/title/meta that no longer claims "2 free lessons a day"; short answer, Key facts table and a new dedicated pricing table carry the 26 Dec sale prices with a Checked column; added a new "Trials and refunds" section (trial, cancellation, refund and Terms of Use, none cited on this page before); reworked "Who it suits" math for the new sale prices; swapped Skillshare/Udemy next-reads for Codecademy and Khan Academy.
- `reviews/codecademy.html`: confirmed prices unchanged; the free-trial and refund rows and the break-even section now state the 7-day trial and no-refunds policy as checked facts (previously marked unconfirmed because the help articles errored out); added a `#trial-refund` anchor from the short answer; two new sources.
- Site-wide image rule for these 3 pages only: every image caption's visible "AI-generated image." label text was removed, leaving only a small "Source" link to `/image-policy/` (9 captions changed per page). The sitewide footer disclosure line ("Decorative photos are original AI-generated images...") was left as is: it's a one-line legal/trust disclosure repeated on every page of the site, not a per-image label, and changing it only on 3 pages would be inconsistent; a site-wide pass is a separate decision.

**Checks:** `python3 audit.py` → 0 new issues (same 3 pre-existing issues on `compare/teachable-vs-thinkific.html`, `reviews/kajabi.html`, `reviews/thinkific.html` from before, plus the by-design `thanks.html` exemption); `python3 scripts/legal_gate.py check` → 0 HOLD_REVIEW across 59 pages. JSON-LD on all 3 pages re-parsed and validated after edits. Did not run `build.py` or `update_prices.py`.

**Not done today (explicitly out of scope):** `/pricing-tracker/`, the homepage cost block, `reviews/datacamp.html`, `reviews/udacity.html`. `reviews/pluralsight.html` was considered for the second upgrade slot but its pricing page renders prices with JavaScript only (confirmed again today, same as the 28 Oct and 21 Nov notes above), so no new Pluralsight figure could be verified live; that effort went into making the Brilliant review more thorough instead, per the day's instructions.

**Note for whoever ports this to the live Cloudflare Pages deploy:** these 3 pages were edited directly in HTML, not through `data/*.json` + `build.py`, so the generator's data files are now out of sync with the shipped Brilliant/Codecademy/best-free content (title, price figures, FAQ, sources). If a future `build.py` run is safe to do (GA4/CF beacon confirmed intact), the underlying data files should be updated to match before that run, or it will regenerate these 3 pages from stale data and overwrite today's edits. The pricing-tracker's Brilliant row (still reading 20 Nov figures) and the homepage cost block were deliberately left untouched and are now a version behind the Brilliant review's price table.

## 2026-11-21 (high-RPM day: upgrade, refreshes, compliance)

**Priority:** two substantive pages (Great Courses Plus upgrade, plus the Kajabi review on a separate unmerged PR because its assigned photo is missing), two named refreshes (Codecademy, DataCamp), and a doubled quality pass on the next-thinnest pages (Khan Academy, Duolingo, Domestika, Skillshare vs Domestika).

**Re-read on 21 Nov 2026, and only those pages:**
- The Great Courses Plus plans page and its plan data: US offer is $4.99 a month for two months, then $15.99, banner through 30 Nov 2026, no refund for early termination. No annual US price and no stated free-day count, so the old euro prices and the 7-day trial are not repeated.
- Codecademy pricing: Basic $0, Plus $14.99/$29.99, Pro $19.99/$39.99, unchanged. Career paths and interview tools are Pro only. The annual workshop is on both paid annual plans. Trial and refund help articles did not load, so those day-counts are not restated as reconfirmed.
- DataCamp pricing: Premium special $11 a month billed annually. The page also printed $28. The October $14 and $35 figures were not in this view. Help overview of 14 Oct 2026: AI Engineering track is not included in Premium.
- Domestika Plus: $33.90 a month, $246.75 the first year, renewal $329. The $164.50 first-year price was not on the page. Credits are what keep a course.
- Skillshare pricing: still $167.88 a year.
- Khan Academy help article (dated 20 Sep 2021): library still free, no ads. Khanmigo homepage: free teacher sign-up, no learner price printed.
- Duolingo Super help and terms: same lessons for everyone, payments nonrefundable unless the law requires otherwise. No public Super price and no trial length on the pages that loaded.
- edX promo page: FALL2026 is gone. CYBERMONTH2026, 15% off select certificates, until 26 Nov 2026, 11:59 p.m. Eastern. A banner on the same page also says up to 20%.

**Engagement:** review and comparison next-reads are 4 thumbnail cards mid-article and at the end. Card thumbnails now carry an AI-generated caption linking to /image-policy/. News stories use the same thumbnail next-reads. Article photos were already captioned.

**Not merged here:** Kajabi review. The assigned file `/workspace/image-bank/which/creator-recording-course.png` is not on this machine. PR #8 (Thinkific) stays open for the same missing photos. Its topic was not redone.

**Checks:** `python3 build.py`; `python3 audit.py` issues are only thanks.html (noindex, out of sitemap); `python3 scripts/legal_gate.py check` 0 HOLD_REVIEW. AdSense tag, ads.txt, GA4 and the Cloudflare beacon were not removed.

## 2026-11-19 (compliance + Teachable refresh)

**Priority:** compliance only (no new article topic).

**Shipped:**
- New `/image-policy/` page; footer links (About, Contact, Privacy, Terms, Editorial & sourcing policy, Image policy); every photo caption links to the image policy.
- Brand byline ("By the CourseGauge editorial team") on every review and comparison.
- Engagement on reviews/comparisons: mid- and end-of-article next-reads with thumbnails, plus a check-another / compare-something-else box.
- Disclosure: editorial label clarified; AI images section links to the image policy.
- Refresh: `reviews/teachable.html` expanded from ~90 content words with re-checked Teachable pricing facts (list prices, 7-day trial, 30-day money-back, Starter 7.5% fee, product limits; checked 19 Nov 2026 on teachable.com/pricing).

**Checks:** `python3 build.py`; `python3 audit.py` → 2 expected issues (thanks.html noindex + out of sitemap); `python3 scripts/legal_gate.py check` → 0 HOLD_REVIEW.

**Not today:** link asset (Course comparison dataset); no new comparison article.

# CourseGauge SEO log

## 2026-10-16 (daily SEO routine)
**Data reviewed:** site went live on HTTPS on Oct 15; GSC and Bing were set up last night, so there is no search data yet. Live checks: /, sitemap.xml, pricing tracker, reviews and comparisons all return 200; www redirects 301 to the apex; robots.txt allows all crawlers. (Plain http:// could not be tested from the box because outbound port 80 is blocked for every site, not just ours.)

**Price check:** `update_prices.py` flagged Coursera, Codecademy, Brilliant and Domestika as "changed", but the pages were served in GBP because the box IP geolocated to the UK today; the GBP price structures match the USD figures, so these were false positives. Baseline NOT re-saved. Fixed the script to report this as REGION instead of CHANGED. 403 (unchecked) sources unchanged from before: MasterClass, Skillshare, Udemy, edX, Udacity, FutureLearn. Babbel page returned no prices to the script (JS-rendered); verify by hand at the next browser check.

**Highest-value action: built a new linkable asset, /subscription-calculator/** (the "next asset" in BACKLINK-PLAN.md). Why: a brand-new site has no rankings to compound yet, so the best long-run lever is a citable, original resource to lead outreach with. The page has an in-browser calculator (pick a plan or enter any prices, enter months of use, get the cheaper option and savings), a static break-even table for 11 plans (Coursera Plus, Codecademy Plus/Pro, DataCamp Premium, Brilliant Individual/Family, Pluralsight Core Tech/Complete, Babbel, Rosetta Stone, Domestika Plus) using the Oct 15 verified official prices, original findings (annual pays off from 5 to 9 months, median 7; 29% to 60% saving over a year), refund and renewal caveats, method, CSV download (CC BY 4.0), WebApplication JSON-LD. Promotional prices labelled (DataCamp special, Domestika first year).

**Internal links:** calculator added to the top nav, home page and every review page; News added to nav.

**News post:** "Alison adds free in-browser Python coding labs" at /news/alison-free-interactive-python-coding-labs.html (new /news/ section, NewsArticle JSON-LD, visible date). Sources: Alison press release (Oct 15, 2026), Alison blog post, Alison Python course page (fetched, confirms free interactive courses), Codecademy pricing. Own words, no images, says we haven't tested the labs. Linked from the Alison review ("Latest news") and to coding, free and certificate guides.

**Technical:** sitemap lastmod is now per page (LASTMOD in build.py) and only bumped for pages that really changed (home, Alison review, calculator, news). 49 URLs. All pages index,follow; LLC footer and West Bloomfield address present.

**Deploy:** pushed 5e180c8; calculator and news pages live (200), live sitemap 49 URLs; IndexNow returned 200.

**Next:** use the calculator as the lead asset in outreach (personal-finance and student-money targets); when GSC data appears, review queries and compound on any page with impressions.

## 2026-10-18 (daily SEO routine, first run under the 18 Oct SEO max directive)
**Data reviewed:** no search or analytics data is available to check without the browser (GSC and Bing were set up on Oct 15 and the Cloudflare beacon went live on Oct 16, so little or no data is expected yet). Ran a new site-wide audit of all 49 built pages instead. Baseline (`reports/audit-2026-10-18-before.txt`): **946 issues across 16 checks**. 441 internal links pointed at non-canonical `.../index.html` URLs. All 49 pages were missing Open Graph/Twitter tags and top-level Organization + WebSite JSON-LD, and 36 reviews/comparisons/news pages had no BreadcrumbList. There were 10 meta descriptions under 70 characters and 2 over 160, 1 title over 65 characters, 7 pages with fewer than 3 contextual links out, and weak inbound links to the hubs (reviews/compare index pages had 0 contextual inbound, about had 0, news index had 1). There were no broken links, no noindex, every page had the LLC footer and West Bloomfield address plus the beacon, and the sitemap was complete.

**Highest-value action: technical/structured-data and internal-link fixes across the whole site.** Why: on a three-day-old site with no rankings yet, the best way to compound is fixing every page at once. That means clean canonical signals, an entity graph, rich-result eligibility, a share preview and stronger hub linking. Doing this before outreach and news add more pages beats writing new content.

**What changed (all in the generators, not hand-edited output):**
- `audit.py` (new, stdlib): runs every check in the directive checklist and writes reports to `reports/`.
- `page()` now emits one JSON-LD `@graph`: Organization (LLC, West Bloomfield address, logo), WebSite, WebPage, BreadcrumbList on reviews, comparisons, news, hubs, tools and legal pages, plus FAQPage only where a visible FAQ is rendered. WebSite has no SearchAction because the site has no search, so the markup would be false. There is no ratings markup; the existing Review schema stays rating-free, with publisher and the reviewed platform's URL added.
- Open Graph + Twitter `summary_large_image` tags on every page, plus an original 1200x630 share image (`og-image.png`, drawn by `make_og.py`).
- Visible breadcrumbs. All internal links rewritten to canonical directory URLs (`reviews/` rather than `reviews/index.html`).
- Real visible FAQs with FAQPage markup on `/subscription-calculator/` (4 Qs, computed from the page's own data) and `/pricing-tracker/` (4 Qs from the Oct 15 verified figures: free platforms, trials, refunds, monthly vs annual).
- About page: new "Our method in practice" section (E-E-A-T: official sources, re-check script, open CSV data, honesty about untested features, no paid placement). Every review and comparison now links to it ("How we research and check facts").
- Home page: "Latest news" block. Reviews, comparisons and news hubs get intro text with contextual links. Legal pages get a "Start here" links line.
- Meta descriptions: review descriptions now use each platform's tagline (unique, 117 to 148 characters). Rewrote the hub, legal and 3 short comparison descriptions. Calculator title trimmed to 62 characters and its description to 160 or less, and the Alison news description to 160 or less.
- `llms.txt` rebuilt with sections (tools and data with CSV links and the calculator's key finding, comparisons, reviews, news, about/policies) and a one-line factual summary per page. `robots.txt` unchanged: it already allows every crawler, including GPTBot, ClaudeBot, CCBot, Google-Extended, Bytespider and PerplexityBot, and lists the sitemap.

**Audit after:** 0 issues across 49 pages (`reports/audit-2026-10-18-after.txt`). Legal pages are exempt from the 3-contextual-inbound rule because the site-wide footer links them.

**Sitemap lastmod:** bumped only for pages whose visible content changed: home, about, pricing tracker, calculator and news index (2026-10-18). Everything else got only head/markup or breadcrumb changes, so it keeps its earlier dates.

**News post:** no relevant news. I searched Oct 15 to 18 for MasterClass, Coursera, Udemy, Skillshare, edX, Codecademy, DataCamp, LinkedIn Learning, Duolingo and Alison. The newest items were Alison's coding labs (already covered on Oct 16), MasterClass's Oct 6 to 8 class and podcast launches, Coursera/Udemy's Oct 6 program announcement and DataCamp's Oct 13 UAE schools partnership. All were either too old or not useful to course shoppers.

**Deploy:** pushed 0e0e833. Live checks all returned 200: /, calculator (FAQ present), tracker, about, news, a review, a comparison, llms.txt, og-image.png, sitemap.xml and robots.txt. og:image is live. IndexNow returned 200.

**Next:** visible FAQs on the top comparison pages (Coursera vs Udemy, best free platforms, certificates), but only real Q&A. Compress or lazy-load check is not needed yet (there are no raster images in page bodies), but run a PageSpeed/CWV spot check when the browser slot allows. Review GSC/Bing and Cloudflare data at the next browser slot. Keep the calculator as the lead outreach asset.

## 2026-10-19 (daily SEO routine)
**Data reviewed:** Pulled first and kept Joshua's Oct 18 commit b195ddb as it was (FormSubmit contact form, thanks page, privacy update); a clean rebuild reproduced the committed output exactly. The audit before (`reports/audit-2026-10-19-before.txt`) found **3 issues on 50 pages**, all on the new `thanks.html`: a 69-character meta description, no inbound links (orphan), and 0 contextual inbound links. Then re-checked the facts behind the planned FAQs against official pages. That turned up three outdated facts on the site: (1) Coursera replaced free course auditing with a free preview of the first module of most courses on Aug 8, 2025 (Coursera Blog), but the Coursera review still said "many courses can be audited free"; (2) Coursera completed its combination with Udemy on May 11, 2026 (Coursera investor release, SEC 8-K, Coursera Blog FAQ: still separate platforms, accounts and subscriptions), which no page mentioned; (3) MasterClass now sells MasterClass Certificates, which are 15 to 20-hour certificate courses with a capstone project, from $299 per course (MasterClass press releases of Apr 7 and Jun 25, 2026) or a Certificates Annual Pass (MasterClass Certificates help centre), but the review said "not a credential-focused platform". Also re-confirmed: Coursera Plus $59/mo, 7-day trial, 14-day annual refund with certificates revoked if refunded, $49–$79 single courses, degrees excluded from Plus (Coursera Plus page); the Udemy refund policy (30-day for eligible courses, credits or abuse limits, no refunds on Udemy.com subscriptions unless the law requires one); the Skillshare web price of $13.99/mo or $167.88/yr, with "Certificates and Badges" listed; edX audit vs verified (help page updated Oct 15, 2026); Alison "free to learn"; Khan Academy free with no ads, 501(c)(3). The Cloudflare Web Analytics, GSC and Bing browser check was **skipped today because the box browser lock was held by another bot**.

**Highest-value action: real FAQ sections (FAQPage JSON-LD) on the 4 top comparison pages, plus the fact corrections above.** Why: these are the head-term money pages (Coursera vs Udemy, best free, certificates, the 4-way MasterClass/Coursera/Skillshare/Udemy) where People Also Ask boxes appear. Answer-first Q&A built on facts checked today should make them eligible for PAA and AI-answer citations. Fixing three stale facts on those same pages protects trust (E-E-A-T), and wrong "free audit" or "no certificates" claims are exactly what readers and AI answers catch.

**What changed (generators and data only):**
- `build.py`: `page()` can place the FAQ at a `<!--FAQ-->` marker, so the FAQ now sits above Sources. Compare entries accept `faq`, extra `sources` and `updated` fields. Reviews and comparisons with a real change show "Last updated <date>" under the H1 and a dated "Updated ...: <what changed>" note under Sources, add `dateModified` to the WebPage JSON-LD and set their sitemap lastmod from the same `updated` field, so freshness signals come only from real edits. The thanks page has its own meta description.
- `data/compare.json`: FAQs on coursera-vs-udemy (6 Qs: same company?, certificates, cheaper, trials, refunds, still auditable?), best-free-online-course-platforms (5), best-online-course-platforms-for-certificates (5) and masterclass-vs-coursera-vs-skillshare-vs-udemy (5). Each has contextual links to reviews, comparisons, the calculator and the tracker. New "Same owner, separate platforms" section on Coursera vs Udemy. The best-free answer and meta description are corrected (edX audit is time-limited, with certificates extra on Alison and edX).
- `data/reviews.json`: Coursera (free option now preview, ownership row, refund detail, 2 new sources), Udemy (ownership row, refund detail, 2 sources), MasterClass (certificates row, verdict and "look elsewhere" text, 3 sources), Skillshare (certificates wording).
- Tables on 5 more comparisons changed through the shared facts (coursera-vs-edx, udacity-vs-coursera, masterclass-alternatives, masterclass-vs-skillshare, skillshare-vs-domestika), so each got its own dated update note and lastmod. futurelearn-vs-coursera and best-platforms-to-learn-coding-and-tech only gained source links, so their lastmod was not bumped.
- `llms.txt`: new "Recent fact updates" section with the 3 corrected facts.
- `audit.py`: `thanks.html` is treated as a form-confirmation utility page (reached by the form redirect, not by links), so it is exempt from the orphan and inbound-link checks. It stays indexable and in the sitemap.

**Audit:** before 3 issues → after **0 issues** across 50 pages (`reports/audit-2026-10-19-after.txt`). FAQPage now on 6 pages (4 comparisons, calculator, tracker). Every page still has index,follow, the LLC footer, the West Bloomfield address and the beacon. robots.txt is unchanged (all crawlers, including AI bots, allowed).

**Sitemap lastmod → 2026-10-19 (visible content changed):** reviews/coursera, udemy, masterclass, skillshare; compare/coursera-vs-udemy, best-free-online-course-platforms, best-online-course-platforms-for-certificates, masterclass-vs-coursera-vs-skillshare-vs-udemy, coursera-vs-edx, udacity-vs-coursera, masterclass-alternatives, masterclass-vs-skillshare, skillshare-vs-domestika.

**News post:** no relevant news. Searched Oct 17–19 for MasterClass, Coursera, Udemy, Skillshare, edX, Codecademy, DataCamp, LinkedIn Learning, Duolingo, Alison, Pluralsight and Babbel. Candidates rejected: Duolingo's Oct 19 blog post (Image Flashcards, Avatar Suits, Chess Game Review) is a minor app update with only one source so far; a "Codecademy AI Builder" item dated Oct 17 was a scraper repost of a February 2026 launch; Coursera's Oct 19 Ghana Global Skills Report release is regional and of no use to course shoppers; Pluralsight AI MCP (Oct 14) is enterprise-only and outside the window; Coursera's Q3 earnings date (Oct 29) is investor news.

**Deploy:** pushed 0d4361b. The GitHub Pages build finished, and all 13 changed pages plus llms.txt, sitemap.xml, thanks.html, contact.html (FormSubmit form intact) and robots.txt returned 200 live with the new content. IndexNow returned **200**.

**Next:** update the pricing tracker's Coursera "free tier" cell and CSV to say "first-module preview" (this needs a dated data refresh of the tracker, not a one-cell edit). Add FAQs to the next comparison tier (MasterClass vs Skillshare, Coursera vs edX, best coding platforms, best language apps). Consider a short evergreen explainer on what the Coursera–Udemy combination means for buyers if search demand shows up. Review GSC/Bing/Cloudflare data at the next free browser slot, plus a PageSpeed/CWV spot check.

## 2026-10-20 (daily SEO routine, lean run under the usage pacing until the 22 Oct reset)
**Data reviewed:** no browser slot used (lean run), so no GSC/Bing/Cloudflare numbers today. Audit before: 0 issues on 50 pages. Found the pricing tracker (the lead linkable asset) out of step with the facts fixed on Oct 19: Coursera's free-tier cell still said "see official pricing" with no mention that free auditing ended, MasterClass's certificate cell said "see official pricing" although MasterClass now sells certificate courses, and Skillshare's price cells said "see official pricing" while the Skillshare review already carried the verified web price.

**Re-checked today on official pages:** Coursera Blog (Aug 8, 2025: course preview replaces audit; first module of most courses free, Community Impact courses free, financial aid); Coursera Plus page ($59/mo, $49–$79/mo single programs, 7-day trial on monthly, 14-day refund on annual with certificates revoked, degrees excluded; the $399/yr annual figure was not shown on today's page view, so it stays dated Oct 15); MasterClass Certificates help centre (15–20-hour courses, capstone, shareable certificate, 30-day guarantee if no certificate issued, Certificates Annual Pass; the $299 starting price comes from MasterClass's 2026 press releases); Skillshare pricing page ($167.88/yr shown as $13.99/mo, billed in full after the trial, "Certificates and Badges").

**Highest-value action: dated data refresh of the pricing tracker.** Why: it's the page outreach leads with, so a stale "free audit" era table would undercut it with exactly the librarians being pitched the free-platforms guide. Per-row check dates make freshness honest instead of bumping the whole table.

**What changed:**
- `data/pricing.json`: Coursera free tier (first-module preview, Community Impact, financial aid) and certificate cells; MasterClass certificate cell; Skillshare monthly/annual/certificate cells. Each changed row carries its own `checked` date (2026-10-20), a note saying which cells were re-checked and which come from earlier checks, and a source link.
- `extras.py`: per-row "Checked" dates in the table and CSV; new CSV "Notes" column; new "Recent updates" section on the tracker; caption explains row-level dates; Dataset `dateModified` now the newest row check (2026-10-20); FAQ "completely free" answer now says Coursera ended free auditing in Aug 2025.
- `news.py`: tracker sitemap lastmod follows the newest dated row check (now 2026-10-20). No other page's lastmod changed.

**Audit after:** 0 issues across 50 pages. Tracker still index,follow with LLC footer, West Bloomfield address and the Cloudflare beacon.

**News post:** no relevant news. Searched Oct 19–20: Coursera Project Helix (enterprise-only, rollout H1 2027, announced Oct 16 at FWD 2026), Duolingo's Oct 19 feature post (minor, rejected yesterday) and a Duolingo Shanghainese course (one secondary source only) were rejected.

**Next:** FAQs on the next comparison tier (MasterClass vs Skillshare, Coursera vs edX, best coding platforms, best language apps); re-check remaining "see official pricing" cells row by row when time allows; GSC/Bing/Cloudflare review and a PageSpeed spot check at the next free browser slot (after the 22 Oct reset).

**Deploy:** pushed 071df02; live tracker shows the Recent updates section and per-row dates, CSV (new Notes column) returns 200. IndexNow returned **200**.

## 2026-10-23: photos and design polish (Joshua's global image rules)
- Generated 12 hyper-realistic, object/scene-only photos (hero-home x2 takes, 6 hub images, 4 category images); no people, no readable text, no logos. Originals in assets/originals/, WebP (1280 hero, 1024 hub, 800 article, 480 card) plus 1200x630 JPG og images in images/.
- build.py: home hero with overlay, hub banners (reviews, comparisons, tracker, quiz, calculator, news), mid-article photo on all 20 reviews, 15 comparisons and the news post, card thumbnails on home/reviews/comparisons, per-page og:image/twitter:image and primaryImageOfPage. Descriptive alt text, width/height set, hero eager with fetchpriority, all others lazy; no JS added. Light CSS polish (card shadows/hover, rounded images, heading accents, header gradient).
- audit.py: 0 issues, footer Contact link present on all pages.

## 2026-10-23 one-time audit (Joshua's order)
- Checked all 50 pages locally and live (home, review, disclosure, contact, thanks, robots, sitemap 200): unique titles/descriptions, canonical/OG/Twitter, viewport, JSON-LD parses, no rating markup, sitemap = all 50 pages, footer contact link and Maple Rd address on every page, images 1.4 MB total (webp, lazy).
- Fixed: disclosure wording said links "may be affiliate links / may earn commission" though no affiliate relationship exists; now states none currently (banner on every page, disclosure, about, terms, privacy, llms.txt); removed rel=sponsored from plain platform links; added missing images/hub-news-md.webp (news article image 404). Commit 860b306, Pages built.
- Not changed: Review JSON-LD has no datePublished (only "last updated" known); thanks.html is in sitemap (left indexable per rule); contact form untouched, no test submitted.
- 2026-10-24: Owner/LLC name moved to legal pages only (terms, privacy, disclaimer, disclosure, contact); JSON-LD publisher/creator now CourseGauge; footer keeps address only; llms.txt cleaned.

## 2026-10-25 (daily SEO routine)
**Data reviewed:** no browser slot used, so no GSC/Bing/Cloudflare numbers today. Audit before: 0 issues on 50 pages. `update_prices.py`: no verified price changes (most sources 403 or served GBP; Babbel's "change" is a parsing blank, not a price change).

**Highest-value action: FAQs on the next comparison tier.** Added visible 5-question FAQs with FAQPage JSON-LD to MasterClass vs Skillshare (price, monthly billing, trials, certificates, refunds) and Coursera vs edX (free options, price, certificates, trials, university courses). Every answer uses only facts already verified and cited on the review pages and pricing tracker (Oct 15–20 checks). Page "last updated" notes and sitemap lastmod moved to 2026-10-25. FAQPage now on 8 pages.

**News post:** "edX takes 15% off certificates until November 4" (`news/edx-fall-2026-discount-verified-certificates.html`), from edX's official promo page (re-read today): code FALL2026, 15% off select verified courses, Professional Certificates, MicroBachelors and MicroMasters, ends Nov 4, 2026 11:59 p.m. ET, excludes degrees, not combinable. States we have no affiliate relationship with edX and haven't tested the code. Contextual links added from the Coursera vs edX FAQ and the edX review "take". Rejected: Coursera's Oct 6 Madrid forum programs (older than the window), Udemy India price rise (third-party read, regional), Udemy Help Center relaunch (minor).

**TODO after Nov 4, 2026:** remove the dated FALL2026 sentence from `data/reviews.json` (edx take) and the Coursera vs edX price FAQ in `data/compare.json`.

**Audit after:** 0 issues across 51 pages (`reports/audit-2026-10-25.txt`); all pages index,follow with the address and Cloudflare beacon.

**Next:** FAQs for best coding platforms and best language apps; GSC/Bing/Cloudflare review and PageSpeed spot check at the next free browser slot.

## 2026-10-25 addendum (previously unlogged commit)
- b8a1b3e "Homepage: 154-char meta description, 5-question FAQ with FAQPage schema": homepage meta description rewritten (20 platforms, price/free-trial tracking, comparisons, quiz) and a visible 5-question FAQ with FAQPage JSON-LD (choosing a platform, subscription vs one-off, free trials, certificates, how CourseGauge researches). The homepage sitemap lastmod had stayed at 2026-10-18; corrected to 2026-10-25 on Oct 26 (news.py).

## 2026-10-26 (daily SEO routine)
**Data reviewed:** no browser slot used (this run has no browser), so no GSC/Bing/Cloudflare numbers and no PageSpeed spot check today. Audit before: 0 issues on 51 pages. Found the two remaining "best of" cluster pages (best language learning apps, best coding/tech platforms) were the thinnest comparisons: a one-line answer reused as the meta description, a table and nothing else, no FAQ.

**Re-checked today on official pages:** Duolingo Help "What is Super Duolingo?" (same lesson content for all users; Super = no ads, unlimited hearts, personalised practice, unlimited Legendary attempts); Codecademy Help "Codecademy Free Trial" (new accounts, 7 days, card required, charged after day 7). All other figures come from the Oct 15–20 checks already cited on the review pages and the pricing tracker, and are labelled "at our last check".

**Highest-value action: FAQs + richer meta on the two remaining "best of" pages.** Why: these are the broadest-intent pages in the language and coding clusters ("best language learning apps", "best way to learn to code") and the only cluster hubs left without People-Also-Ask coverage; the FAQs also add contextual links into the reviews, Babbel vs Duolingo, Codecademy vs DataCamp, best-free and certificates pages, tracker and calculator.

**What changed:**
- `data/compare.json`: best-language-learning-apps gets a 5-question FAQ (is Duolingo free, Babbel and Rosetta Stone prices, are lifetime plans worth it, certificates, which app for beginners) and a 155-char meta description; best-platforms-to-learn-coding-and-tech gets a 5-question FAQ (learn to code free, trials, prices, do certificates help get a job, refunds) and a 153-char meta description. Both show "Last updated October 26, 2026" with a dated update note; sitemap lastmod 2026-10-26. FAQPage now on 10 comparison/tool pages plus the homepage.
- `news.py`: homepage sitemap lastmod 2026-10-18 → 2026-10-25 (real change in b8a1b3e).
- `llms.txt`: regenerated with the two new descriptions.

**News post:** none. Searched Oct 24–26 for Coursera, Udemy, MasterClass, Skillshare, edX, Duolingo. Rejected: Duolingo securities class-action notices from law firms (Oct 25, investor news, not useful to course shoppers), Duolingo Q3 results date (Nov 3, investor), MasterClass "Perform Under Pressure" class (Oct 22, outside window, a single class launch), Coursera/Udemy 30+ programs (Oct 6) and Project Helix (Oct 16–17, enterprise), Duolingo Oct 19 feature post (already rejected).

**Audit after:** 0 issues across 51 pages (`reports/audit-2026-10-26.txt`); both changed pages index,follow with the Maple Rd address and the Cloudflare beacon, no LLC/owner name, JSON-LD parses.

**Reminder:** after Nov 4, 2026 remove the dated FALL2026 sentences (edX review take in `data/reviews.json`, Coursera vs edX price FAQ in `data/compare.json`). Not yet due.

**Next:** FAQs on Babbel vs Duolingo and Codecademy vs DataCamp (the cluster children); GSC/Bing/Cloudflare review and a PageSpeed/CWV spot check at the next free browser slot.

**Deploy:** pushed 06be886; GitHub Pages built, both changed pages, the homepage, sitemap.xml and llms.txt return 200 live with the new FAQs/descriptions. IndexNow (5 URLs) returned **200**.

## 2026-10-27 (daily SEO routine)
**Data reviewed:** no browser slot (this run has no browser), so no GSC/Bing/Cloudflare numbers and no PageSpeed spot check. Audit before: 0 issues on 51 pages. Babbel vs Duolingo and Codecademy vs DataCamp were the thinnest pages in the language and coding clusters: the meta description just repeated the one-line answer, there was a table and nothing else, no FAQ and no "last updated" note. `update_prices.py` was not re-run. Re-check attempts today: DataCamp pricing returned 403 and Babbel's prices page is JS-rendered (no prices in the HTML), so every figure comes from the Oct 15–26 checks already cited on the reviews and tracker and is labelled "at our last check(s)".

**Highest-value action: FAQs + richer meta on the two cluster child comparisons.** Why: these are the head-to-head queries under the two "best of" hubs upgraded yesterday ("babbel vs duolingo", "codecademy vs datacamp"). They answer People-Also-Ask questions (free use, price, refunds, trials, certificates) and add contextual links back to the hubs, reviews, tracker, calculator, best-free and certificates pages, which completes the cluster.

**What changed (`data/compare.json`, rebuilt):**
- babbel-vs-duolingo: 160-char meta description; visible 5-question FAQ with FAQPage JSON-LD (is either free, Babbel price, grammar vs habit-building, refunds, certificates). The refund answer says plainly that we haven't yet verified Babbel's refund terms on an official page. "Last updated October 27, 2026" note; sitemap lastmod 2026-10-27.
- codecademy-vs-datacamp: 155-char meta description; 5-question FAQ with FAQPage JSON-LD (which to choose, free tiers, Plus/Pro/Premium prices, trials and student plans, refunds and pausing). The DataCamp annual special price is dated to the Oct 15 check. Last-updated note and sitemap lastmod 2026-10-27.
- `llms.txt` regenerated with the two new descriptions. No other page's lastmod changed. FAQPage now on 12 comparison/tool pages plus the homepage.

**News post:** no relevant news. Searched Oct 25–27. Rejected: Coursera's new CMO, Amy Weisenbach (announced Oct 26, starts Nov 30; a corporate hire with no change for learners), Duolingo's Apple-store mascot stunt and Mixue Vietnam promo (marketing), Codecademy AI Builder (a re-post seen Oct 26, but Codecademy's blog dates the launch to Feb 3, 2026), Anthropic's 10 new free Coursera courses (added Oct 13, outside the window), MasterClass "Perform Under Pressure" (Oct 22, already rejected), DataCamp/GEMS partnership (Oct 6, school-only).

**Audit after:** 0 issues across 51 pages (`reports/audit-2026-10-27.txt`). Both changed pages are index,follow, carry the Maple Rd address and the Cloudflare beacon, show no LLC or owner name, and their JSON-LD parses (Organization, WebSite, WebPage, BreadcrumbList, FAQPage with 5 questions).

**Deploy:** pushed 22541bd. Both pages, sitemap.xml and llms.txt return 200 live with the new content. IndexNow (4 URLs: the 2 pages, sitemap, llms.txt) returned **200**.

**Reminder:** after Nov 4, 2026, remove the dated FALL2026 sentences (edX review take in `data/reviews.json`, Coursera vs edX price FAQ in `data/compare.json`). Not yet due.

**Next:** FAQs + meta on the remaining FAQ-less comparisons (Pluralsight vs LinkedIn Learning, FutureLearn vs Coursera, then Udacity vs Coursera, Skillshare vs Domestika, MasterClass alternatives); verify Babbel's refund/withdrawal terms on an official page when one is reachable; GSC/Bing/Cloudflare review and a PageSpeed/CWV spot check at the next free browser slot.

## 2026-10-28 (daily SEO routine)

**Highest-value action: FAQs + richer meta on the next two FAQ-less comparisons (Pluralsight vs LinkedIn Learning, FutureLearn vs Coursera).** Why: both match head-to-head queries with clear People-Also-Ask demand (can I buy LinkedIn Learning alone, free trials, certificates, refunds). Their meta descriptions just repeated the short answer.

**What changed (rebuilt):**
- pluralsight-vs-linkedin-learning (`data/compare.json`): 160-char meta; visible 5-question FAQ with FAQPage JSON-LD (which to choose, buying LinkedIn Learning alone, prices, free trials, refunds and certificates). The Pluralsight prices are dated to the Oct 15 check, because the pricing page renders prices with JavaScript and we couldn't reconfirm them on Oct 28. No LinkedIn Premium price is quoted (none on a public official page). Page sources: Pluralsight Help free-trial, renewal/refund and cancellation articles. Last updated Oct 28.
- futurelearn-vs-coursera: 155-char meta; 5-question FAQ (which is better, studying free, Unlimited vs Plus prices, certificate rules, renewal and refunds). FutureLearn Unlimited $349.99 list / $244.99 at 30% off and Coursera Plus $59/mo re-checked Oct 28; Coursera $399/yr is dated to Oct 15. Page sources: FutureLearn Help Limited Access, Certificates of Achievement and course-types articles. Last updated Oct 28.
- Pluralsight review and tracker row (`data/reviews.json`, `data/pricing.json`): the free trial now includes a selection of labs, with full labs, sandboxes and offline downloads needing a paid plan, and it converts on day 11. The refund cell says no refunds on individual subscriptions. The 404 Help Center renewal link was replaced with the current article (24357221837588), and the free-trial help source was added. The tracker row has an Oct 28 check note. The coding/tech hub picks up the new trial cell.
- Sitemap lastmod moved to 2026-10-28 for the 2 comparisons, reviews/pluralsight.html and pricing-tracker/. llms.txt regenerated.

**Legal hold gate (new, same commit):** `scripts/legal_gate.py` (RULE.md rules 1–8), `scripts/pre-push` installed as `.git/hooks/pre-push`, `legal/assets.json` image licence record (33 own assets), and `scripts/legal-gate.workflow.yml` (an Actions template, not active). Tests passed: the hold page exits 3, writes a draft and a test_only queue line, and the pre-push refuses it; the pass page exits 0. Evidence is in `/workspace/content-review/tests/coursegauge-gate-test-2026-10-28.txt`. Live tree: 51 pages, 0 HOLD_REVIEW. No HIGH or moderate items in today's content, and no legal notices or complaints found.

**News post:** none. Nothing relevant to course shoppers in Oct 26–28: Cengage, Intellum, OneOcean, D2L/DeVry and Pocket Prep items are institutional or B2B, and Coursera's Q3 earnings date is investor news.

**Audit after:** 0 issues across 51 pages (`reports/audit-2026-10-28.txt`).

**Deploy:** pushed c7e3885 through the pre-push gate. Both comparisons, the Pluralsight review, the tracker, sitemap.xml and llms.txt return 200 live with the new content. IndexNow (7 URLs) returned **200**.

**Reminder:** after Nov 4, 2026, remove the dated FALL2026 sentences (edX review, Coursera vs edX FAQ).

**Next:** FAQs + meta on Udacity vs Coursera and Skillshare vs Domestika, then MasterClass alternatives; reconfirm Pluralsight prices when the pricing page shows them in a browser; verify Babbel refund terms; GSC/Bing/Cloudflare and PageSpeed review at the next browser slot.
