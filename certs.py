# Certification lookup pages and thin-page redirects (http-equiv=refresh).
# Loaded from build.py after page()/BASE/BRAND helpers exist.
import json as _json

CERTS = _json.load(open("data/certifications.json"))
CHECKED_CERT = "December 31, 2026"

# Thin review/compare URLs folded into the certification lookup. Keep quiz,
# pricing-tracker, calculator, news, about/legal at their existing URLs.
REVIEW_REDIRECTS = {
    "alison": "certifications/",
    "babbel": "certifications/",
    "brilliant": "certifications/",
    "codecademy": "certifications/aws-cloud-practitioner/",
    "coursera": "certifications/",
    "datacamp": "certifications/aws-cloud-practitioner/",
    "domestika": "certifications/",
    "duolingo": "certifications/cambridge-celta/",
    "edx": "certifications/",
    "futurelearn": "certifications/",
    "great-courses-plus": "certifications/",
    "kajabi": "certifications/",
    "khan-academy": "certifications/",
    "linkedin-learning": "certifications/",
    "masterclass": "certifications/",
    "pluralsight": "certifications/comptia-security-plus/",
    "rosetta-stone": "certifications/cambridge-celta/",
    "skillshare": "certifications/",
    "teachable": "certifications/",
    "thinkific": "certifications/",
    "udacity": "certifications/aws-solutions-architect-associate/",
    "udemy": "certifications/",
}


def redirect_page(path, target, label):
    """GitHub Pages cannot emit HTTP 301s; use the http-equiv=refresh pattern
    that works on our other static sites, with canonical + noindex."""
    dest = f"{BASE}/{target}"
    rel = "../" * path.count("/")
    # Prefer root-absolute target paths for refresh/replace.
    href = "/" + target
    html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Moved | {BRAND}</title>
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="{dest}">
<meta http-equiv="refresh" content="0; url={href}">
</head><body>
<p>This page has moved to <a href="{href}">{label}</a>.</p>
<script>location.replace({_json.dumps(href)});</script>
</body></html>"""
    d = os.path.dirname(path)
    if d:
        os.makedirs(d, exist_ok=True)
    open(path, "w").write(html)


def cert_table(v):
    rows = [
        ("Certifying body", v["body"]),
        ("Cost", v["cost"]),
        ("Exam format", v["exam_format"]),
        ("Passing score", v["passing_score"]),
        ("Prerequisites", v["prerequisites"]),
        ("Renewal", v["renewal"]),
    ]
    return '<div class="tw"><table class="facts">' + "".join(
        f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in rows
    ) + "</table></div>"


def cert_sources(v):
    lis = "".join(f'<li><a href="{u}" rel="noopener">{_H.escape(t)}</a></li>' for t, u in v["sources"])
    return (
        f'<h2>Sources</h2><ul class="src">{lis}</ul>'
        f'<p class="src">Facts checked {v["checked"]}. Certification fees, exam codes and rules change; confirm on the certifying body\'s site before you apply or pay. '
        f'<a href="../../about.html">How we research and check facts</a>.</p>'
    )


def related_certs(slug):
    items = []
    cat = CERTS[slug]["category"]
    for other, v in CERTS.items():
        if other == slug:
            continue
        if v["category"] == cat or len(items) < 2:
            items.append((f"../{other}/", v["question_title"], "cat-tech" if "IT" in v["category"] or v["category"] == "Cloud" or v["category"] == "Cybersecurity" else "cat-business"))
        if len(items) >= 4:
            break
    items.append(("../", "All certification lookups", "cat-general"))
    return items[:4]


def build_certifications():
    cards = []
    by_cat = {}
    for slug, v in CERTS.items():
        by_cat.setdefault(v["category"], []).append((slug, v))
        quick = "<ul>" + "".join(f"<li><strong>{a}:</strong> {b}</li>" for a, b in v["quick"]) + "</ul>"
        notes = ""
        if v.get("notes"):
            notes = "<h2>Notes</h2><ul>" + "".join(f"<li>{n}</li>" for n in v["notes"]) + "</ul>"
        rel = related_certs(slug)
        end = next_reads(rel, r="../../", heading="Related lookups")
        body = f"""<h1>{v['question_title']}</h1>{byline()}
<p class="src"><small>Last checked {v['checked']} · {v['body']}</small></p>
<p><strong>Short answer:</strong></p>{quick}
<p>{v['intro']} Official home: <a href="{v['official_home']}" rel="noopener">{v['body']} page</a>.</p>
<h2>At a glance</h2>{cert_table(v)}
<p>A line that says a point was not clearly published is not a zero and not a waiver. The certifying body's page controls.</p>
{notes}
<aside class="check"><h2>Check another certification</h2><p>Open a different lookup, or return to the full list.</p><ul>
{''.join(f'<li><a href="../{s}/">{CERTS[s]["name"]}</a></li>' for s in CERTS if s != slug)}
<li><a href="../">All certifications</a></li>
<li><a href="../../quiz/">Which certification quiz</a></li>
</ul></aside>
{end}
{cert_sources(v)}"""
        path = f"certifications/{slug}/index.html"
        page(
            path,
            v["question_title"],
            v["desc"],
            body,
            crumbs=[("Certifications", "certifications/"), (v["name"], None)],
            ogtype="article",
            faq=[tuple(x) for x in v.get("faq", [])] or None,
            modified=v["checked"],
        )
        LASTMOD[f"{BASE}/certifications/{slug}/"] = v["checked"]
        cards.append(
            f'<div class="card"><h3><a href="{slug}/">{v["name"]}</a></h3>'
            f'<p>{v["question_title"]}</p><p><small>{v["category"]} · {v["body"]}</small></p></div>'
        )

    sections = []
    for cat in sorted(by_cat):
        lis = "".join(f'<li><a href="{slug}/">{v["name"]}</a> — {v["question_title"]}</li>' for slug, v in by_cat[cat])
        sections.append(f"<h2>{cat}</h2><ul>{lis}</ul>")
    hub = f"""<h1>Professional certification lookup</h1>
<p>{BRAND} answers narrow certification questions with one structured page per credential. Each page uses the same table: cost, exam format, passing score, prerequisites and renewal, cited to the official certifying body. We do not invent missing figures.</p>
<p>Start with a certification below, or take the <a href="../quiz/">which certification quiz</a>. Read <a href="../about.html">how we research</a>.</p>
{''.join(sections)}
<div class="cards">{''.join(cards)}</div>
<p>Older course-platform review URLs now redirect here. Price-history tools remain at the <a href="../pricing-tracker/">price tracker</a> and <a href="../subscription-calculator/">calculator</a> for reference. Archived notes stay under <a href="../news/">news</a>.</p>"""
    page(
        "certifications/index.html",
        "All certification lookups",
        "Lookup pages for CompTIA, PMP, AWS, CPA Exam, Cambridge CELTA and more: cost, format, passing score, prerequisites and renewal, cited to official bodies.",
        hub,
        crumbs=[("Certifications", None)],
        modified="2026-12-31",
    )
    LASTMOD[f"{BASE}/certifications/"] = "2026-12-31"


def fold_thin_pages():
    redirect_page("reviews/index.html", "certifications/", "Professional certification lookup")
    for k, target in REVIEW_REDIRECTS.items():
        label = "Professional certification lookup"
        if target.startswith("certifications/") and target != "certifications/":
            slug = target.strip("/").split("/", 1)[-1]
            label = CERTS.get(slug, {}).get("question_title", label)
        redirect_page(f"reviews/{k}.html", target, label)
    redirect_page("compare/index.html", "certifications/", "Professional certification lookup")
    for k in C:
        redirect_page(f"compare/{k}.html", "certifications/", "Professional certification lookup")
