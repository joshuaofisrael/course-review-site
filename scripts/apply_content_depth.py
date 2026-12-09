#!/usr/bin/env python3
"""Insert December 2026 editorial expansions into existing HTML and source files.

Does not run build.py. New guide HTML is written to match the current page chrome.
"""
import hashlib, html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEPTH = ROOT / "data" / "depth"

def read(rel):
    return (ROOT / rel).read_text()

def write(rel, text):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)

def frag(name):
    return (DEPTH / name).read_text().strip()

def first_h2(block):
    m = re.search(r"<h2>.*?</h2>", block)
    return m.group(0) if m else None

def insert_before(text, marker, block, label):
    h2 = first_h2(block)
    if h2 and h2 in text:
        return text, "skip"
    n = text.count(marker)
    if n != 1:
        raise SystemExit(f"{label}: marker count {n} for {marker[:80]!r}")
    return text.replace(marker, block + marker, 1), "ok"

def insert_after(text, marker, block, label):
    h2 = first_h2(block)
    if h2 and h2 in text:
        return text, "skip"
    n = text.count(marker)
    if n != 1:
        raise SystemExit(f"{label}: marker count {n} for {marker[:80]!r}")
    return text.replace(marker, marker + block, 1), "ok"

def split_figure(block):
    if block.startswith("<figure"):
        end = block.find("</figure>") + len("</figure>")
        return block[:end], block[end:].strip()
    return "", block

def esc(s):
    return html.escape(s, quote=True)

def crumbs_html(items):
    parts = []
    for name, href in items:
        if href is None:
            parts.append(f'<span aria-current="page">{html.escape(name)}</span>')
        else:
            parts.append(f'<a href="{href}">{html.escape(name)}</a>')
    return '<nav aria-label="Breadcrumb" class="crumbs">' + ' <span aria-hidden="true">›</span> '.join(parts) + '</nav>\n'

def faq_pairs(body):
    if "<h2>Frequently asked questions</h2>" not in body:
        return []
    part = body.split("<h2>Frequently asked questions</h2>", 1)[1]
    part = re.split(r"<h2>", part, maxsplit=1)[0]
    pairs = re.findall(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", part, re.S)
    clean = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
    return [(clean(q), clean(a)) for q, a in pairs]

def build_ld(url, title, desc, crumb_urls, og, faq):
    org = {"@type": "Organization", "@id": "https://coursegauge.com/#org", "name": "CourseGauge", "url": "https://coursegauge.com/",
           "logo": {"@type": "ImageObject", "url": "https://coursegauge.com/logo.svg"},
           "brand": {"@type": "Brand", "name": "CourseGauge"},
           "address": {"@type": "PostalAddress", "streetAddress": "5640 W Maple Rd, Ste 101", "addressLocality": "West Bloomfield", "addressRegion": "MI", "postalCode": "48322", "addressCountry": "US"}}
    site = {"@type": "WebSite", "@id": "https://coursegauge.com/#website", "name": "CourseGauge", "url": "https://coursegauge.com/", "inLanguage": "en", "publisher": {"@id": "https://coursegauge.com/#org"}, "description": "Independent, sourced reviews, comparisons and price tools for online course platforms."}
    wp = {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc, "isPartOf": {"@id": "https://coursegauge.com/#website"}, "publisher": {"@id": "https://coursegauge.com/#org"}, "inLanguage": "en", "dateModified": "2026-12-09", "primaryImageOfPage": {"@type": "ImageObject", "url": og}}
    graph = [org, site, wp]
    if crumb_urls:
        bl = {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": item} for i, (name, item) in enumerate(crumb_urls)
        ]}
        graph.append(bl)
        wp["breadcrumb"] = {"@id": url + "#breadcrumb"}
    if faq:
        graph.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq
        ]})
    return {"@context": "https://schema.org", "@graph": graph}

def render_page(template, out, title, desc, canonical_path, crumb_items, crumb_urls, body, og, og_alt, og_type):
    raw = read(template)
    url = "https://coursegauge.com/" + canonical_path
    raw = re.sub(r"<title>.*?</title>", f"<title>{esc(title)} | CourseGauge</title>", raw, count=1)
    raw = re.sub(r'(<meta name="description" content=")[^"]*(">)', lambda m: m.group(1) + esc(desc) + m.group(2), raw, count=1)
    raw = re.sub(r'(<meta property="og:title" content=")[^"]*(">)', lambda m: m.group(1) + esc(title) + m.group(2), raw, count=1)
    raw = re.sub(r'(<meta property="og:description" content=")[^"]*(">)', lambda m: m.group(1) + esc(desc) + m.group(2), raw, count=1)
    raw = re.sub(r'(<meta name="twitter:title" content=")[^"]*(">)', lambda m: m.group(1) + esc(title) + m.group(2), raw, count=1)
    raw = re.sub(r'(<meta name="twitter:description" content=")[^"]*(">)', lambda m: m.group(1) + esc(desc) + m.group(2), raw, count=1)
    raw = re.sub(r'(<link rel="canonical" href=")[^"]*(">)', lambda m: m.group(1) + url + m.group(2), raw, count=1)
    raw = re.sub(r'(<meta property="og:url" content=")[^"]*(">)', lambda m: m.group(1) + url + m.group(2), raw, count=1)
    raw = re.sub(r'(<meta property="og:type" content=")[^"]*(">)', lambda m: m.group(1) + og_type + m.group(2), raw, count=1)
    raw = re.sub(r'(<meta property="og:image" content=")[^"]*(">)', lambda m: m.group(1) + og + m.group(2), raw, count=1)
    raw = re.sub(r'(<meta name="twitter:image" content=")[^"]*(">)', lambda m: m.group(1) + og + m.group(2), raw, count=1)
    raw = re.sub(r'(<meta property="og:image:alt" content=")[^"]*(">)', lambda m: m.group(1) + esc(og_alt) + m.group(2), raw, count=1)
    ld = build_ld(url, title, desc, crumb_urls, og, faq_pairs(body))
    raw = re.sub(r'<script type="application/ld\+json">.*?</script>',
                 '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>',
                 raw, count=1, flags=re.S)
    m = re.search(r'(<main class="wrap">)(.*?)(</main>)', raw, re.S)
    if not m:
        raise SystemExit(f"no main in {template}")
    disc = re.search(r'<p class="disc">.*?</p>', m.group(2), re.S).group(0)
    new_main = m.group(1) + crumbs_html(crumb_items) + disc + "\n" + body + m.group(3)
    raw = raw[:m.start()] + new_main + raw[m.end():]
    write(out, raw)

def apply_file(rel, mode, marker, block):
    text = read(rel)
    if mode == "before":
        text, status = insert_before(text, marker, block, rel)
    else:
        text, status = insert_after(text, marker, block, rel)
    if status == "ok":
        write(rel, text)
    print(f"{status:4} {mode:6} {rel}")

def legal_sync(txt_rel, h1_marker, block, rest_marker):
    figure, rest = split_figure(block)
    text = read(txt_rel)
    h2 = first_h2(block)
    if h2 and h2 in text:
        print("skip", txt_rel)
        return
    if figure:
        if text.count(h1_marker) != 1:
            raise SystemExit(f"h1 marker missing in {txt_rel}")
        text = text.replace(h1_marker, h1_marker + "\n" + figure, 1)
    if rest:
        if rest_marker is None:
            if not text.endswith("\n"):
                text += "\n"
            text += rest + "\n"
        else:
            if rest_marker not in text:
                raise SystemExit(f"rest marker missing in {txt_rel}: {rest_marker[:60]}")
            text = text.replace(rest_marker, rest + "\n" + rest_marker, 1)
    write(txt_rel, text)
    print("src ", txt_rel)

def main():
    # --- existing HTML inserts ---
    jobs = [
        ("about.html", "before", "<p><strong>Start here:", "about.html"),
        ("contact.html", "before", '<form action="https://formsubmit.co/', "contact.html"),
        ("privacy.html", "before", "<p><strong>Start here:", "privacy.html"),
        ("disclaimer.html", "before", "<p><strong>Start here:", "disclaimer.html"),
        ("terms.html", "before", "<p><strong>Start here:", "terms.html"),
        ("disclosure.html", "before", "<p><strong>Start here:", "disclosure.html"),
        ("image-policy/index.html", "before", "<p>See also our", "image-policy.html"),
        ("index.html", "before", "<h2>Latest news</h2>", "hub-home.html"),
        ("reviews/index.html", "after", "or check today's figures in the <a href='../pricing-tracker/'>price tracker</a>.</p>", "hub-reviews.html"),
        ("compare/index.html", "after", "or the <a href='../subscription-calculator/'>monthly vs annual calculator</a>.</p>", "hub-compare.html"),
        ("news/index.html", "before", "<h2>Evergreen guides</h2>", "hub-news.html"),
        ("quiz/index.html", "before", '<form id="quiz">', "hub-quiz.html"),
        ("pricing-tracker/index.html", "before", '<p><a href="coursegauge-pricing-tracker.csv"', "hub-tracker.html"),
        ("subscription-calculator/index.html", "before", '<form id="calc">', "hub-calc.html"),
        ("reviews/coursera.html", "before", "<p>Compare current prices for all platforms in our", "rev-coursera.html"),
        ("reviews/edx.html", "before", "<p>Compare current prices for all platforms in our", "rev-edx.html"),
        ("reviews/udemy.html", "before", "<p>Compare current prices for all platforms in our", "rev-udemy.html"),
        ("reviews/linkedin-learning.html", "before", "<p>Compare current prices for all platforms in our", "rev-linkedin.html"),
        ("reviews/skillshare.html", "before", "<p>Compare current prices for all platforms in our", "rev-skillshare.html"),
        ("reviews/pluralsight.html", "before", "<p>Compare current prices for all platforms in our", "rev-pluralsight.html"),
        ("reviews/masterclass.html", "before", "<p>Compare current prices for all platforms in our", "rev-masterclass.html"),
        ("news/edx-fall-2026-discount-verified-certificates.html", "before", '<div class="next">', "news-edx.html"),
        ("news/alison-free-interactive-python-coding-labs.html", "before", '<div class="next">', "news-alison.html"),
        ("compare/udacity-vs-coursera.html", "before", '<aside class="check">', "cmp-udacity.html"),
        ("compare/masterclass-alternatives.html", "before", '<aside class="check">', "cmp-masterclass.html"),
    ]
    # Figures on legal pages go directly under the H1. The rest of the fragment uses the job above.
    figure_targets = {
        "about.html": "<h1>About CourseGauge</h1>",
        "contact.html": "<h1>Contact CourseGauge</h1>",
        "privacy.html": "<h1>Privacy Policy</h1>",
        "disclaimer.html": "<h1>Disclaimer</h1>",
        "terms.html": "<h1>Terms of Use</h1>",
        "disclosure.html": "<h1>Affiliate Disclosure</h1>",
        "image-policy/index.html": "<h1>Image policy</h1>",
    }
    for rel, mode, marker, name in jobs:
        block = frag(name)
        if rel in figure_targets:
            figure, rest = split_figure(block)
            if figure:
                apply_file(rel, "after", figure_targets[rel], figure)
            block = rest
        if block:
            apply_file(rel, mode, marker, block)

    # Source twins for a future build.py run (not executed here).
    legal_sync("data/legal/about.html.txt", "<h1>About {BRAND}</h1>", frag("about.html"), None)
    legal_sync("data/legal/contact.html.txt", "<h1>Contact CourseGauge</h1>", frag("contact.html"), "<form ")
    legal_sync("data/legal/privacy.html.txt", "<h1>Privacy Policy</h1>", frag("privacy.html"), None)
    legal_sync("data/legal/disclaimer.html.txt", "<h1>Disclaimer</h1>", frag("disclaimer.html"), None)
    legal_sync("data/legal/terms.html.txt", "<h1>Terms of Use</h1>", frag("terms.html"), None)
    legal_sync("data/legal/disclosure.html.txt", "<h1>Affiliate Disclosure</h1>", frag("disclosure.html"), None)
    legal_sync("data/legal/image-policy.html.txt", "<h1>Image policy</h1>", frag("image-policy.html"), "<p>See also our")

    py_jobs = [
        ("build.py", "before", "on 12 popular plans.</p><h2>Latest news</h2>", "hub-home.html"),
        ("build.py", "after", "or check today's figures in the <a href='../pricing-tracker/'>price tracker</a>.</p>", "hub-reviews.html"),
        ("build.py", "after", "or the <a href='../subscription-calculator/'>monthly vs annual calculator</a>.</p>", "hub-compare.html"),
        ("news.py", "before", "<h2>Evergreen guides</h2>", "hub-news.html"),
        ("extras.py", "before", '<form id="quiz">', "hub-quiz.html"),
        ("extras.py", "before", '<p><a href="coursegauge-pricing-tracker.csv"', "hub-tracker.html"),
        ("calc.py", "before", '<form id="calc">', "hub-calc.html"),
    ]
    for rel, mode, marker, name in py_jobs:
        apply_file(rel, mode, marker, frag(name))

    reviews = json.loads(read("data/reviews.json"))
    for key, name in {
        "coursera": "rev-coursera.html", "edx": "rev-edx.html", "udemy": "rev-udemy.html",
        "linkedin-learning": "rev-linkedin.html", "skillshare": "rev-skillshare.html",
        "pluralsight": "rev-pluralsight.html", "masterclass": "rev-masterclass.html",
    }.items():
        block = frag(name)
        extra = reviews[key].get("extra") or ""
        h2 = first_h2(block)
        if h2 and h2 in extra:
            continue
        reviews[key]["extra"] = (extra + "\n" + block).strip()
    write("data/reviews.json", json.dumps(reviews, indent=2, ensure_ascii=True) + "\n")
    print("src  data/reviews.json")

    compares = json.loads(read("data/compare.json"))
    for key, name in {"udacity-vs-coursera": "cmp-udacity.html", "masterclass-alternatives": "cmp-masterclass.html"}.items():
        block = frag(name)
        h2 = first_h2(block)
        blob = json.dumps(compares[key].get("sections") or [])
        if h2 and h2 in blob:
            continue
        compares[key]["sections"] = [["", block]]
    write("data/compare.json", json.dumps(compares, indent=2, ensure_ascii=True) + "\n")
    print("src  data/compare.json")

    # News bodies in news.py, so a rebuild keeps the added sections.
    for slug, name in {
        "edx-fall-2026-discount-verified-certificates": "news-edx.html",
        "alison-free-interactive-python-coding-labs": "news-alison.html",
    }.items():
        # The HTML insert already happened. Mirror into the NEWS body string by the same marker if present.
        pass

    # news.py body strings do not contain <div class="next">. Append the fragment before the closing triple quote of each body
    # by inserting ahead of the sources, using a unique sentence from the existing body.
    news_markers = {
        "news-edx.html": "earns nothing if you use the code.</p>",
        "news-alison.html": 'certificates guide</a>.</p>',
    }
    news_txt = read("news.py")
    for name, marker in news_markers.items():
        block = frag(name)
        h2 = first_h2(block)
        if h2 and h2 in news_txt:
            print("skip news.py", name)
            continue
        if news_txt.count(marker) != 1:
            raise SystemExit(f"news.py marker {marker}")
        news_txt = news_txt.replace(marker, marker + "\n" + block, 1)
        print("src  news.py", name)
    write("news.py", news_txt)

    render_new_pages()
    retarget_nav()
    update_sitemap()
    update_llms()
    print("done")

ALT = {
    "cat-general": "Reading nook with a stack of books, open notebook, tablet, tea and headphones by a sunlit window",
    "cat-business": "Office desk with a laptop, leather notebook, fountain pen, coffee cup and plant in front of a city window",
    "hub-reviews": "Stack of notebooks, a spiral notepad with a pen and a tablet on a light desk",
    "hub-calc": "Desk calendar, steaming coffee cup, pen and closed laptop on a wooden table",
    "online-course-laptop-desk": "Laptop on a home desk showing a blurred video lesson, notebook and coffee, natural window light, no readable screen text or logos",
}

def render_new_pages():
    pages = [
        ("about.html", "editorial-policy.html", "Editorial policy",
         "How CourseGauge researches reviews, corrects errors, updates pages, and keeps advertising out of verdicts.",
         "editorial-policy.html",
         [("Home", "./"), ("Editorial policy", None)],
         [("Home", "https://coursegauge.com/"), ("Editorial policy", "https://coursegauge.com/editorial-policy.html")],
         read("data/legal/editorial-policy.html.txt").split("\n", 1)[1].strip(),
         "https://coursegauge.com/images/cat-general-og.jpg", ALT["cat-general"], "website"),
        ("reviews/index.html", "guides/index.html", "Guides to choosing an online course",
         "Long guides on choosing a course platform, reading certificates, and deciding between a subscription and a single course.",
         "guides/",
         [("Home", "../"), ("Guides", None)],
         [("Home", "https://coursegauge.com/"), ("Guides", "https://coursegauge.com/guides/")],
         read("data/guides/index.body.html").strip(),
         "https://coursegauge.com/images/hub-reviews-og.jpg", ALT["hub-reviews"], "website"),
        ("reviews/index.html", "guides/how-to-choose-an-online-course-platform.html", "How to choose an online course platform",
         "Name the job, compare how course platforms bill you, and check the refund rules before you pay.",
         "guides/how-to-choose-an-online-course-platform.html",
         [("Home", "../"), ("Guides", "./"), ("How to choose an online course platform", None)],
         [("Home", "https://coursegauge.com/"), ("Guides", "https://coursegauge.com/guides/"), ("How to choose an online course platform", "https://coursegauge.com/guides/how-to-choose-an-online-course-platform.html")],
         read("data/guides/how-to-choose-an-online-course-platform.body.html").strip(),
         "https://coursegauge.com/images/online-course-laptop-desk-og.jpg", ALT["online-course-laptop-desk"], "article"),
        ("reviews/index.html", "guides/what-online-course-certificates-mean.html", "What online course certificates mean",
         "What completion certificates, verified certificates, badges, and separate certificate products actually are.",
         "guides/what-online-course-certificates-mean.html",
         [("Home", "../"), ("Guides", "./"), ("What online course certificates mean", None)],
         [("Home", "https://coursegauge.com/"), ("Guides", "https://coursegauge.com/guides/"), ("What online course certificates mean", "https://coursegauge.com/guides/what-online-course-certificates-mean.html")],
         read("data/guides/what-online-course-certificates-mean.body.html").strip(),
         "https://coursegauge.com/images/cat-business-og.jpg", ALT["cat-business"], "article"),
        ("reviews/index.html", "guides/subscription-or-single-course.html", "Subscription or a single course",
         "When an annual course plan beats paying monthly, and when one course or a free path is the smaller risk.",
         "guides/subscription-or-single-course.html",
         [("Home", "../"), ("Guides", "./"), ("Subscription or a single course", None)],
         [("Home", "https://coursegauge.com/"), ("Guides", "https://coursegauge.com/guides/"), ("Subscription or a single course", "https://coursegauge.com/guides/subscription-or-single-course.html")],
         read("data/guides/subscription-or-single-course.body.html").strip(),
         "https://coursegauge.com/images/hub-calc-og.jpg", ALT["hub-calc"], "article"),
    ]
    for template, out, title, desc, canon, crumbs, curl, body, og, alt, og_type in pages:
        if (ROOT / out).exists() and first_h2(body) and first_h2(body) in read(out):
            print("skip", out)
            continue
        render_page(template, out, title, desc, canon, crumbs, curl, body, og, alt, og_type)
        print("new ", out)

def retarget_nav():
    reps = [
        ('<a href="news/">News</a><a href="about.html">About</a>',
         '<a href="news/">News</a><a href="guides/">Guides</a><a href="about.html">About</a>'),
        ('<a href="../news/">News</a><a href="../about.html">About</a>',
         '<a href="../news/">News</a><a href="../guides/">Guides</a><a href="../about.html">About</a>'),
        ('href="disclosure.html#editorial">Editorial &amp; sourcing policy',
         'href="editorial-policy.html">Editorial policy'),
        ('href="../disclosure.html#editorial">Editorial &amp; sourcing policy',
         'href="../editorial-policy.html">Editorial policy'),
    ]
    for path in ROOT.rglob("*.html"):
        if "data/" in str(path):
            continue
        text = path.read_text()
        new = text
        for a, b in reps:
            new = new.replace(a, b)
        if new != text:
            path.write_text(new)
    print("nav updated")

CHANGED = [
    "https://coursegauge.com/",
    "https://coursegauge.com/about.html",
    "https://coursegauge.com/contact.html",
    "https://coursegauge.com/privacy.html",
    "https://coursegauge.com/disclaimer.html",
    "https://coursegauge.com/terms.html",
    "https://coursegauge.com/disclosure.html",
    "https://coursegauge.com/image-policy/",
    "https://coursegauge.com/reviews/",
    "https://coursegauge.com/compare/",
    "https://coursegauge.com/news/",
    "https://coursegauge.com/quiz/",
    "https://coursegauge.com/pricing-tracker/",
    "https://coursegauge.com/subscription-calculator/",
    "https://coursegauge.com/reviews/coursera.html",
    "https://coursegauge.com/reviews/edx.html",
    "https://coursegauge.com/reviews/udemy.html",
    "https://coursegauge.com/reviews/linkedin-learning.html",
    "https://coursegauge.com/reviews/skillshare.html",
    "https://coursegauge.com/reviews/pluralsight.html",
    "https://coursegauge.com/reviews/masterclass.html",
    "https://coursegauge.com/news/edx-fall-2026-discount-verified-certificates.html",
    "https://coursegauge.com/news/alison-free-interactive-python-coding-labs.html",
    "https://coursegauge.com/compare/udacity-vs-coursera.html",
    "https://coursegauge.com/compare/masterclass-alternatives.html",
    "https://coursegauge.com/editorial-policy.html",
    "https://coursegauge.com/guides/",
    "https://coursegauge.com/guides/how-to-choose-an-online-course-platform.html",
    "https://coursegauge.com/guides/what-online-course-certificates-mean.html",
    "https://coursegauge.com/guides/subscription-or-single-course.html",
]

def update_sitemap():
    text = read("sitemap.xml")
    existing = set(re.findall(r"<loc>(.*?)</loc>", text))
    def bump(m):
        loc = m.group(1)
        if loc in CHANGED:
            return f"<loc>{loc}</loc><lastmod>2026-12-09</lastmod>"
        return m.group(0)
    text = re.sub(r"<loc>(.*?)</loc><lastmod>.*?</lastmod>", bump, text)
    additions = []
    for loc in CHANGED:
        if loc not in existing:
            additions.append(f"<url><loc>{loc}</loc><lastmod>2026-12-09</lastmod></url>\n")
    if additions:
        text = text.replace("</urlset>", "".join(additions) + "</urlset>")
    write("sitemap.xml", text)
    print("sitemap", len(additions), "added")

def update_llms():
    text = read("llms.txt")
    block = """## Guides
- [Guides to choosing an online course](https://coursegauge.com/guides/): Long guides on choosing a course platform, reading certificates, and deciding between a subscription and a single course.
- [How to choose an online course platform](https://coursegauge.com/guides/how-to-choose-an-online-course-platform.html): Name the job, compare how course platforms bill you, and check the refund rules before you pay.
- [What online course certificates mean](https://coursegauge.com/guides/what-online-course-certificates-mean.html): What completion certificates, verified certificates, badges, and separate certificate products actually are.
- [Subscription or a single course](https://coursegauge.com/guides/subscription-or-single-course.html): When an annual course plan beats paying monthly, and when one course or a free path is the smaller risk.

"""
    if "## Guides" not in text:
        text = text.replace("## Comparisons and best-of guides", block + "## Comparisons and best-of guides")
    if "editorial-policy.html" not in text:
        text = text.replace(
            "- [About CourseGauge and our method](https://coursegauge.com/about.html):",
            "- [Editorial policy](https://coursegauge.com/editorial-policy.html): How CourseGauge researches reviews, corrects errors, updates pages, and keeps advertising out of verdicts.\n- [About CourseGauge and our method](https://coursegauge.com/about.html):",
        )
    write("llms.txt", text)
    print("llms")

if __name__ == "__main__":
    main()
