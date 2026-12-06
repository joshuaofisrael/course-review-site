"""Single dated source for price, trial and refund figures.

data/pricing.json is the only record. Reviews, comparisons, the homepage
and the calculator render those fields from here. A core field last
confirmed more than 30 days ago is flagged and is not shown as current.
After 60 days it expires the same way. The last recorded wording stays
in an archive line. This module does not invent prices.
"""
import datetime, html, json, re

FRESH_DAYS = 30
EXPIRE_DAYS = 60
# Date this display rule shipped. Sitemap lastmod uses it when a page
# gained the shared price block. It does not move on later rebuilds.
SHIPPED = "2026-12-06"

# field, row index, label
FIELDS = (
    ("monthly", 1, "Monthly"),
    ("annual", 2, "Annual"),
    ("trial", 3, "Free trial"),
    ("free", 4, "Free tier"),
    ("refund", 5, "Refund"),
    ("certificate", 6, "Certificate"),
)
CORE = ("monthly", "annual", "trial", "refund")
IDX = {f: i for f, i, _ in FIELDS}
LABEL = {f: lab for f, _, lab in FIELDS}
# Comparison and review fact labels that must render from the tracker.
FACT_MAP = {
    "Pricing model": ("monthly", "annual"),
    "Monthly option": ("monthly",),
    "Free trial": ("trial",),
    "Refunds": ("refund",),
    "Creator refunds": ("refund",),
    "Price": ("monthly", "annual"),
    "Personal Plan price": ("monthly", "annual"),
    "Creator pricing (US list)": ("monthly", "annual"),
    "Premium price": ("monthly", "annual"),
    "Plus price": ("monthly", "annual"),
    "Unlimited price": ("annual",),
}
_MONTHS = "January February March April May June July August September October November December".split()
_TOKEN = re.compile(r"\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?")


def load_rows(path="data/pricing.json"):
    rows = json.load(open(path))
    return {r[0]: r for r in rows}


ROWS = load_rows()


def meta(row):
    if len(row) > 8 and isinstance(row[8], dict):
        return row[8]
    return {}


def nice(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {_MONTHS[d.month - 1]} {d.year}"


def checked(row, field):
    per = (meta(row).get("fields") or {}).get(field) or {}
    if per.get("checked"):
        return per["checked"]
    return meta(row).get("checked") or "2026-10-15"


def age_days(iso, today=None):
    today = today or datetime.date.today()
    return (today - datetime.date.fromisoformat(iso)).days


def status(row, field, today=None):
    age = age_days(checked(row, field), today)
    if age <= FRESH_DAYS:
        return "current"
    if age <= EXPIRE_DAYS:
        return "flagged"
    return "expired"


def tokens(text):
    found = set(_TOKEN.findall(text or ""))
    extra = set()
    for t in found:
        if t.endswith(".00"):
            extra.add(t[:-3])
    return found | extra


def _row(key):
    return ROWS.get(key)


def latest_check(key):
    row = _row(key)
    if not row:
        return None
    dates = [checked(row, f) for f, _, _ in FIELDS]
    crawl = (meta(row).get("crawl") or {}).get("date")
    if crawl:
        dates.append(crawl)
    return max(dates)


def flagged_keys(today=None):
    out = []
    for key, row in ROWS.items():
        for field in CORE:
            raw = row[IDX[field]]
            if status(row, field, today) != "current" and raw != "SEE":
                out.append(key)
                break
    return out


def cell_html(key, field):
    row = _row(key)
    if not row:
        return "see official pricing"
    raw = row[IDX[field]]
    url = row[7]
    link = f'<a href="{html.escape(url)}" rel="nofollow noopener">see official pricing</a>'
    st = status(row, field)
    when = nice(checked(row, field))
    if raw == "SEE":
        tail = "" if st == "current" else f" <small>Last checked {when}.</small>"
        return link + tail
    if st == "current":
        return html.escape(raw)
    # Stale core fields, and any stale field that still contains a price.
    if field in CORE or tokens(raw):
        return f"Not confirmed since {when}. {link}."
    return f"{html.escape(raw)} <small>Last checked {when}.</small>"


def fact_html(key, label):
    spec = FACT_MAP.get(label)
    if not spec or key not in ROWS:
        return None
    parts = []
    for field in spec:
        parts.append(f"<strong>{LABEL[field]}.</strong> {cell_html(key, field)}")
    return "<br>".join(parts)


def _flag_sentence(key):
    row = _row(key)
    stale = []
    for field in CORE:
        raw = row[IDX[field]]
        if status(row, field) != "current" and raw != "SEE":
            stale.append(field)
    if not stale:
        return ""
    names = ", ".join(LABEL[f].lower() for f in stale)
    oldest = min(checked(row, f) for f in stale)
    age = age_days(oldest)
    lead = "This row was" if len(stale) == 1 else "These rows were"
    sentence = f"{lead} last confirmed on {nice(oldest)}: {names}."
    if age > EXPIRE_DAYS:
        sentence += " That is past 60 days, so the figure expires until the official page is checked again."
    else:
        sentence += " That is past 30 days."
    crawl = meta(row).get("crawl") or {}
    http = crawl.get("http")
    if crawl.get("date"):
        if http == 403:
            sentence += f" The official page refused the read on {nice(crawl['date'])}."
        elif http == 404:
            sentence += f" The official page returned not found on {nice(crawl['date'])}."
        elif http and http != 200:
            sentence += f" The official page could not be read on {nice(crawl['date'])}."
        elif http == 200:
            sentence += f" A read on {nice(crawl['date'])} did not confirm the old figure."
    sentence += " The old figure is not shown as current."
    return sentence


def archive_bits(key):
    """Plain strings for the archive line. Includes hidden cell text and any stored archive notes."""
    row = _row(key)
    if not row:
        return []
    bits = []
    arch = meta(row).get("archive") or {}
    if isinstance(arch, dict):
        for text in arch.values():
            if text:
                bits.append(str(text))
    elif arch:
        bits.append(str(arch))
    have = " ".join(bits)
    for field, idx, label in FIELDS:
        raw = row[idx]
        if raw == "SEE" or status(row, field) == "current":
            continue
        if field not in CORE and not tokens(raw):
            continue
        if raw in have:
            continue
        bits.append(f"{label}, last recorded {nice(checked(row, field))}: {raw}")
    return bits


def archive_html(key):
    bits = archive_bits(key)
    if not bits:
        return ""
    inner = " ".join(html.escape(b) for b in bits)
    return f'<div class="archive"><p><strong>Archive, not a current price.</strong> {inner}</p></div>'


def price_box(key):
    row = _row(key)
    if not row:
        return ""
    flag = _flag_sentence(key)
    flag_html = f"<p><strong>Price check.</strong> {html.escape(flag)}</p>" if flag else ""
    # flag is built without raw user HTML; escape is safe. It has no tags.
    rows = "".join(
        f'<tr><th scope="row">{LABEL[f]}</th><td>{cell_html(key, f)}</td></tr>'
        for f in CORE
    )
    url = html.escape(row[7])
    return (
        '<section class="pricebox"><h2>Price, trial and refund</h2>'
        f'<p class="src">These four rows come from the <a href="../pricing-tracker/">price tracker</a>. '
        f'Official page: <a href="{url}" rel="nofollow noopener">source</a>.</p>'
        f"{flag_html}"
        f'<div class="tw"><table>{rows}</table></div>'
        f"{archive_html(key)}</section>"
    )


def _retired_and_current(keys):
    retired, current = set(), set()
    for key in keys:
        row = _row(key)
        if not row:
            continue
        for field, idx, _ in FIELDS:
            raw = row[idx]
            if status(row, field) == "current":
                current |= tokens(raw)
            else:
                retired |= tokens(raw)
        for bit in archive_bits(key):
            # Archive notes hold retired figures even after the live cell was replaced.
            retired |= tokens(bit)
    # A figure that is current for any platform on the page stays.
    # Drop archive tokens that are the same as a live current cell on this page.
    live = set()
    for key in keys:
        row = _row(key)
        if not row:
            continue
        for field, idx, _ in FIELDS:
            if status(row, field) == "current":
                live |= tokens(row[idx])
    return (retired - live), live


def keys_from(text):
    found = set(re.findall(r"reviews/([a-z0-9-]+)(?:\.html|/)", text or ""))
    # Same-directory review links are "coursera.html", not "reviews/coursera.html".
    found.update(re.findall(r'href="(?:\.\./)*(?:reviews/)?([a-z0-9-]+)\.html"', text or ""))
    for group in re.findall(r'data-platforms="([^"]*)"', text or ""):
        found.update(group.split())
    return [k for k in found if k in ROWS]


def redact(text, keys):
    """Replace retired dollar amounts with a link to the official page.

    keys: platform slugs this page is about. Review links in the text are added
    so a stale figure quoted on another platform's page is caught too.
    Archive blocks and script tags are left alone.
    """
    if not text:
        return text
    keys = list(dict.fromkeys(list(keys) + keys_from(text)))
    kill, _current = _retired_and_current(keys)
    if not kill:
        return text
    # Longest first so $15.99 is not partly eaten as $15.
    ordered = sorted(kill, key=len, reverse=True)
    url_for = {}
    for token in ordered:
        url_for[token] = "../pricing-tracker/"
        for key in keys:
            row = _row(key)
            if not row:
                continue
            blob = " ".join(archive_bits(key))
            for field, idx, _ in FIELDS:
                if status(row, field) != "current":
                    blob += " " + (row[idx] or "")
            if token in tokens(blob):
                url_for[token] = row[7]
                break

    def sub_chunk(chunk):
        for token in ordered:
            repl = f'<a href="{html.escape(url_for[token])}" rel="nofollow noopener">see official pricing</a>'
            chunk = re.sub(
                re.escape(token) + r"(?![\d.])(?: a year| a month|/year|/yr|/mo)?",
                repl,
                chunk,
            )
        return chunk

    parts = re.split(r"(<script\b[^>]*>.*?</script>|<div class=\"archive\">.*?</div>)", text, flags=re.S | re.I)
    out = []
    for part in parts:
        if part.startswith("<script") or part.startswith("<div class=\"archive\">") or part.startswith("<SCRIPT"):
            out.append(part)
        else:
            out.append(sub_chunk(part))
    return "".join(out)


def redact_text(text, keys):
    """Same replacement, words only, for JSON-LD text."""
    html_out = redact(text, keys)
    return re.sub(r'<a [^>]*>see official pricing</a>', "see official pricing", html_out)
