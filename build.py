import os, json
BASE="https://coursegauge.com"
BRAND="CourseGauge"
CF_BEACON_TOKEN = "73c6bccca4c14c9e95d33f88b6da2b76"
GA_ID="G-H2V3Q60MXM"
GA_TEXT=('</p><h3>Google Analytics 4</h3><p>With your consent, we also use Google Analytics 4, a service provided by Google LLC (1600 Amphitheatre Parkway, Mountain View, CA 94043, USA), to understand how visitors use the Site. It collects information such as pages viewed, time on page, referring site, approximate location (derived from IP address; Google Analytics 4 does not log or store full IP addresses), device, browser and operating system, and interactions such as clicks and scrolls. It sets first-party cookies named <code>_ga</code> and <code>_ga_&lt;ID&gt;</code> (expiring after up to 2 years) to distinguish visitors and sessions. Google may process this data in the United States. We do not use it for advertising or to identify you personally.</p>'
 '<h3>Consent and withdrawal</h3><p>Google Analytics does not load until you click “Accept” in our cookie banner; by default all Google consent signals are set to denied (Google Consent Mode v2). Your choice is stored in your browser\'s local storage. You can change or withdraw consent at any time with the “Cookie settings” link in the footer of every page, and you can delete cookies in your browser settings. You can also opt out of Google Analytics on all sites with Google\'s browser add-on: <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener">tools.google.com/dlpage/gaoptout</a>. See how Google uses data at <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">policies.google.com/technologies/partner-sites</a>.')
CONSENT=('<div id="cc" role="region" aria-label="Cookie consent" hidden style="position:fixed;left:0;right:0;bottom:0;z-index:99;background:#fff;border-top:2px solid #1b4d3e;padding:12px 18px;box-shadow:0 -2px 8px rgba(0,0,0,.15)"><p style="margin:0 0 8px">We use Google Analytics cookies to understand how the site is used, only if you accept. <a href="/privacy.html">Privacy policy</a>.</p><button type="button" id="cc-a">Accept</button> <button type="button" id="cc-r" style="background:#555">Reject</button></div>'
 '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag("consent","default",{ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied",analytics_storage:"denied"});'
 '(function(){var K="cg_consent",d=document,b=d.getElementById("cc"),L=0;function load(){if(L)return;L=1;gtag("consent","update",{analytics_storage:"granted"});gtag("js",new Date());gtag("config","'+GA_ID+'");var s=d.createElement("script");s.async=1;s.src="https://www.googletagmanager.com/gtag/js?id='+GA_ID+'";d.head.appendChild(s)}'
 'function set(v){try{localStorage.setItem(K,v)}catch(e){}b.hidden=true;if(v=="granted")load();else if(L){gtag("consent","update",{analytics_storage:"denied"});location.reload()}}'
 'var v=null;try{v=localStorage.getItem(K)}catch(e){}if(v=="granted")load();else if(v!="denied")b.hidden=false;'
 'd.getElementById("cc-a").onclick=function(){set("granted")};d.getElementById("cc-r").onclick=function(){set("denied")};'
 'var c=d.getElementById("cc-open");if(c)c.onclick=function(e){e.preventDefault();b.hidden=false;d.getElementById("cc-a").focus()}})();</script>')
BEACON=(f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon=\'{{"token": "{CF_BEACON_TOKEN}"}}\'></script>' if CF_BEACON_TOKEN else "")
Y=2026; CHECKED="October 15, 2026"
ADDR="5640 W Maple Rd, Ste 101, West Bloomfield, MI 48322"
LOGO='<svg width="28" height="28" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="15" fill="#1b4d3e"/><path d="M6 20 A10 10 0 0 1 26 20" stroke="#f2c14e" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M16 20 L22 12" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/><circle cx="16" cy="20" r="2.5" fill="#fff"/></svg>'
CSS="""*{box-sizing:border-box}body{margin:0;font:17px/1.6 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#1a1a1a;background:#fbfaf7}
a{color:#0b5a8a}header,footer{background:#1b4d3e;color:#fff}header a,footer a{color:#fff}.wrap{max-width:860px;margin:auto;padding:0 18px}
header .wrap{display:flex;align-items:center;gap:10px;flex-wrap:wrap;padding:12px 18px}.brand{font-weight:700;font-size:1.2rem;text-decoration:none;display:flex;gap:8px;align-items:center}
nav{margin-left:auto;display:flex;gap:14px;flex-wrap:wrap}main{padding:24px 0 40px}.disc{background:#fff6dc;border:1px solid #e6cf8a;padding:10px 14px;border-radius:6px;font-size:.92rem}
table{border-collapse:collapse;width:100%;font-size:.95rem;background:#fff}th,td{border:1px solid #ccc;padding:8px;text-align:left;vertical-align:top}th{background:#eef3f1}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px}.card{background:#fff;border:1px solid #ddd;border-radius:8px;padding:14px}
footer{font-size:.9rem;padding:22px 0}footer p{margin:.4em 0}.src{font-size:.9rem}.crumbs{font-size:.9rem;margin:0 0 10px}fieldset{border:1px solid #ccc;border-radius:6px;margin:0 0 14px;background:#fff}legend{font-weight:700}label{display:inline-block;padding:4px 0}button{font:inherit;padding:10px 18px;background:#1b4d3e;color:#fff;border:0;border-radius:6px;cursor:pointer}button:focus,input:focus{outline:3px solid #f2c14e}caption{text-align:left;font-weight:600;padding:6px 0}.cform input[type=text],.cform input[type=email],.cform textarea{width:100%;max-width:560px;font:inherit;padding:8px;border:1px solid #999;border-radius:6px}.tw{overflow-x:auto;-webkit-overflow-scrolling:touch}img,svg{max-width:100%}@media(max-width:600px){body{font-size:16px}nav{margin-left:0;width:100%}th,td{padding:6px}}a:focus{outline:3px solid #f2c14e}
h1{color:#1b4d3e;line-height:1.2;margin:.4em 0 .5em}h2{color:#1b4d3e;margin:1.6em 0 .5em;padding-bottom:.2em;border-bottom:2px solid #f2c14e;display:inline-block}
header{background:linear-gradient(135deg,#1b4d3e,#256a55);box-shadow:0 2px 8px rgba(0,0,0,.15)}main{padding-top:28px}
.card{box-shadow:0 1px 4px rgba(0,0,0,.08);transition:box-shadow .2s,transform .2s}.card:hover{box-shadow:0 6px 16px rgba(0,0,0,.14);transform:translateY(-2px)}
.card.t{padding:0;overflow:hidden}.card.t img{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover}.card .cb{padding:12px 14px}.card h3{margin:.2em 0}.card .cap{margin:0;padding:4px 14px 0;font-size:.75rem;line-height:1.4;color:#555}
figure.ban{margin:0 0 18px}figure.ban img{display:block;width:100%;height:auto;border-radius:12px;box-shadow:0 4px 18px rgba(0,0,0,.18);background:#e9e5da}figure.ban.art{margin:18px 0}figure.ban figcaption{font-size:.82rem;color:#555;margin-top:6px}
.byline{font-size:.92rem;color:#444;margin:.2em 0 1em}.check{background:#fff;border:1px solid #c5d5cf;border-radius:8px;padding:14px 16px;margin:18px 0}.check h2{margin-top:0;border:0;padding:0;display:block;font-size:1.05rem}.check ul{margin:.4em 0 0;padding-left:1.2em}.next h2{margin-top:1.2em}
.hero{position:relative;margin:0 0 22px;border-radius:14px;overflow:hidden;box-shadow:0 6px 24px rgba(0,0,0,.22);background:#1b4d3e}.hero img{display:block;width:100%;height:auto;aspect-ratio:2/1;object-fit:cover}
.hero .ht{position:absolute;inset:auto 0 0 0;padding:70px 22px 20px;background:linear-gradient(to top,rgba(10,35,28,.92),rgba(10,35,28,0))}.hero h1{color:#fff;margin:0 0 .25em;font-size:clamp(1.5rem,4.5vw,2.3rem);text-shadow:0 1px 6px rgba(0,0,0,.5)}.hero p{color:#f3f3ea;margin:0;font-size:1rem}
table{box-shadow:0 1px 4px rgba(0,0,0,.06)}@media(max-width:600px){.hero img{aspect-ratio:4/3}.hero .ht{padding:40px 14px 12px}.hero p{font-size:.9rem}}"""
PAGES=[]
LASTMOD={}  # url -> real last substantive change date (only set when a page truly changes)
import re as _re, html as _H
ORG_ID=f"{BASE}/#org"; SITE_ID=f"{BASE}/#website"; OG_IMG=f"{BASE}/og-image.png"
ORG={"@type":"Organization","@id":ORG_ID,"name":BRAND,"url":f"{BASE}/","logo":{"@type":"ImageObject","url":f"{BASE}/logo.svg"},
     "brand":{"@type":"Brand","name":BRAND},"address":{"@type":"PostalAddress","streetAddress":"5640 W Maple Rd, Ste 101","addressLocality":"West Bloomfield","addressRegion":"MI","postalCode":"48322","addressCountry":"US"}}
# No on-site search exists, so WebSite carries no SearchAction (it would be false markup).
SITE={"@type":"WebSite","@id":SITE_ID,"name":BRAND,"url":f"{BASE}/","inLanguage":"en","publisher":{"@id":ORG_ID},"description":"Independent, sourced reviews, comparisons and price tools for online course platforms."}

IMGS={ # name -> (alt text describing the photo)
 "hero-home":"Laptop, notebook, coffee mug, headphones and a plant on a sunlit wooden desk, a home study setup for online courses",
 "hub-reviews":"Stack of notebooks, a spiral notepad with a pen and a tablet on a light desk",
 "hub-compare":"Two laptops side by side on a clean desk with a notepad and pen between them",
 "hub-tracker":"Calculator, notepad, coffee cup and a laptop showing a spreadsheet on a wooden desk",
 "hub-quiz":"Notebook with a pen, a smartphone, a coffee mug and reading glasses on a sunlit desk",
 "hub-calc":"Desk calendar, steaming coffee cup, pen and closed laptop on a wooden table",
 "hub-news":"Folded newspaper, coffee cup, reading glasses and a tablet on a table by a window",
 "cat-creative":"Home creative studio with a camera on a tripod, softbox light, sketchbook, brushes and a guitar",
 "cat-tech":"Dark developer desk with a laptop and monitor showing code, a mechanical keyboard and headphones",
 "cat-business":"Office desk with a laptop, leather notebook, fountain pen, coffee cup and plant in front of a city window",
 "cat-general":"Reading nook with a stack of books, open notebook, tablet, tea and headphones by a sunlit window",
 "cmp-khan-coursera":"Sunlit desk with notebook, coffee and laptop showing colorful abstract lesson cards",
 "cmp-brilliant-codecademy":"Dual monitors with abstract code and puzzle grid above a mechanical keyboard"}
IMGDIM={"hero-home":(1280,720)}
CAT={"creative":["masterclass","skillshare","domestika"],"tech":["codecademy","datacamp","pluralsight","udacity"],"business":["linkedin-learning","teachable"]}
def catof(keys):
    c=[next((g for g,l in CAT.items() if k in l),"general") for k in keys]
    return "cat-"+max(sorted(set(c)),key=lambda g:(c.count(g),-c.index(g)))
HUBIMG={"reviews/index.html":"hub-reviews","compare/index.html":"hub-compare","pricing-tracker/index.html":"hub-tracker","quiz/index.html":"hub-quiz","subscription-calculator/index.html":"hub-calc","news/index.html":"hub-news","index.html":"hero-home"}
def imgfor(path):
    if path in HUBIMG: return HUBIMG[path]
    d,_,f=path.partition("/")
    if d=="reviews" and f: return catof([f[:-5]])
    if d=="compare" and f:
        special={"khan-academy-vs-coursera.html":"cmp-khan-coursera","brilliant-vs-codecademy.html":"cmp-brilliant-codecademy"}
        if f in special: return special[f]
        return catof(C[f[:-5]]["p"]) if f[:-5] in C else None
    if d=="news" and f: return "hub-news"
    return None
def pic(name,suf,r,cls="",eager=False,w=None,h=None):
    w,h=(w,h) if w else IMGDIM.get(name,(1024,576)) if suf=="" else {"-md":(800,450),"-sm":(480,270)}[suf]
    return f'<img src="{r}images/{name}{suf}.webp" width="{w}" height="{h}" alt="{_H.escape(IMGS[name])}"'+(' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"')+'>'
def thumb(name): return f'<img src="@@/images/{name}-sm.webp" width="480" height="270" alt="{_H.escape(IMGS[name])}" loading="lazy" decoding="async"><p class="cap"><small>AI-generated image. <a href="@@/image-policy/">Image policy</a></small></p>'
def inject_img(body,path,r):
    n=imgfor(path)
    if not n or path=="index.html": return body
    if path in HUBIMG:
        f=f'<figure class="ban">{pic(n,"",r,eager=True)}{imgcap(r)}</figure>'
        return body.replace("</h1>","</h1>"+f,1) if "</h1>" in body else body
    f=f'<figure class="ban art">{pic(n,"-md",r)}{imgcap(r)}</figure>'
    m=_re.search(r"</h1>(?:\s*<p class=\"byline\">.*?</p>|\s*<p class=\"src\">.*?</p>|\s*<p><small>.*?</small></p>)?\s*<p>.*?</p>",body,_re.S)
    return body[:m.end()]+f+body[m.end():] if m else body
PAGEINFO=[]  # (url, title, desc) for llms.txt
def _clean(h): return _re.sub(r"\s+"," ",_H.unescape(_re.sub(r"<[^>]+>","",h))).strip()
def _legal_foot(path):
    legal_names=("terms.html","privacy.html","disclaimer.html","disclosure.html","contact.html","image-policy.html","editorial-policy.html")
    if os.path.basename(path) in legal_names or path.startswith("image-policy/"):
        return f"<p>© {Y} Joshua Israel Ventures LLC. All rights reserved. {BRAND} is a trade name of Joshua Israel Ventures LLC, a Florida limited liability company.</p>\n<p>Joshua Israel Ventures LLC, {ADDR}</p>"
    return f"<p>{ADDR}</p>"
def imgcap(r):
    return f'<figcaption>AI-generated image. <a href="{r}image-policy/">Image policy</a></figcaption>'
def byline():
    return f'<p class="byline"><small>By the {BRAND} editorial team</small></p>'
def page(path,title,desc,body,schema=None,crumbs=None,ogtype="website",faq=None,modified=None):
    """crumbs: [(name, root-relative href or None for the current page), ...] after Home.
    faq: [(question, answer_html), ...] rendered visibly AND as FAQPage JSON-LD (only real, visible Q&A)."""
    url=f"{BASE}/{path}".replace("index.html","")
    r="../"*path.count("/")
    home=r or "./"
    _n=imgfor(path); OG_IMG=f"{BASE}/images/{_n}-og.jpg" if _n else globals()["OG_IMG"]
    _oa=IMGS[_n] if _n else f"{BRAND}: sourced reviews and price tools for online course platforms"
    body=inject_img(body,path,r)
    wp={"@type":"WebPage","@id":url+"#webpage","url":url,"name":title,"description":desc,"isPartOf":{"@id":SITE_ID},"publisher":{"@id":ORG_ID},"inLanguage":"en","primaryImageOfPage":{"@type":"ImageObject","url":OG_IMG}}
    if modified: wp["dateModified"]=modified  # only passed for a real, dated content change
    graph=[ORG,SITE,wp]
    crumb_html=""
    if crumbs:
        items=[("Home","")]+list(crumbs)
        bl={"@type":"BreadcrumbList","@id":url+"#breadcrumb","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":(f"{BASE}/{h}" if h is not None else url)} for i,(n,h) in enumerate(items)]}
        graph.append(bl); wp["breadcrumb"]={"@id":url+"#breadcrumb"}
        parts=[f'<a href="{(r+h) or "./"}">{n}</a>' if h is not None else f'<span aria-current="page">{n}</span>' for n,h in items]
        crumb_html='<nav aria-label="Breadcrumb" class="crumbs">'+' <span aria-hidden="true">›</span> '.join(parts)+'</nav>'
    if faq:
        fh='<h2>Frequently asked questions</h2>'+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in faq)
        body=body.replace("<!--FAQ-->",fh) if "<!--FAQ-->" in body else body+fh
        graph.append({"@type":"FAQPage","@id":url+"#faq","mainEntity":[{"@type":"Question","name":_clean(q),"acceptedAnswer":{"@type":"Answer","text":_clean(a)}} for q,a in faq]})
    if schema:
        sc=dict(schema); sc.pop("@context",None); graph.append(sc)
    ld={"@context":"https://schema.org","@graph":graph}
    et=_H.escape(f"{title} | {BRAND}"); ed=_H.escape(desc)
    og=(f'<meta property="og:type" content="{ogtype}"><meta property="og:site_name" content="{BRAND}"><meta property="og:locale" content="en_US">'
        f'<meta property="og:title" content="{_H.escape(title)}"><meta property="og:description" content="{ed}"><meta property="og:url" content="{url}">'
        f'<meta property="og:image" content="{OG_IMG}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{_H.escape(_oa)}">'
        f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{_H.escape(title)}"><meta name="twitter:description" content="{ed}"><meta name="twitter:image" content="{OG_IMG}">')
    rb="noindex,follow" if url.endswith("/thanks.html") else "index,follow,max-snippet:-1,max-image-preview:large"
    html=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="google-site-verification" content="DCgsX3z63BjvDcQOFDkDgY4Mh44YQBuzn1vVoMX8nYs"><meta name="msvalidate.01" content="942EB99DB458637348E2ADBDEBDAA7AE"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{et}</title><meta name="description" content="{ed}"><meta name="robots" content="{rb}">
<link rel="canonical" href="{url}"><link rel="icon" href="{r}logo.svg">{og}<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False).replace("</","<\\/")}</script></head><body>
<header><div class="wrap"><a class="brand" href="{home}">{LOGO}{BRAND}</a><nav aria-label="Main"><a href="{r}reviews/">Reviews</a><a href="{r}compare/">Comparisons</a><a href="{r}pricing-tracker/">Price tracker</a><a href="{r}subscription-calculator/">Calculator</a><a href="{r}quiz/">Quiz</a><a href="{r}news/">News</a><a href="{r}guides/">Guides</a><a href="{r}about.html">About</a><a href="{r}contact.html">Contact</a></nav></div></header>
<main class="wrap">{crumb_html}
<p class="disc"><strong>Disclosure:</strong> {BRAND} currently has no affiliate relationships with the platforms we review and earns no commission from links on this page. If that changes, affiliate links will be labelled next to the link and on our disclosure page. <a href="{r}disclosure.html">Full disclosure</a>.</p>
{body}</main>
<footer><div class="wrap">{_legal_foot(path)}
<p><a href="{r}about.html">About</a> · <a href="{r}contact.html">Contact</a> · <a href="{r}privacy.html">Privacy</a> · <a href="{r}terms.html">Terms</a> · <a href="{r}editorial-policy.html">Editorial policy</a> · <a href="{r}image-policy/">Image policy</a> · <a href="{r}disclaimer.html">Disclaimer</a> · <a href="{r}disclosure.html">Affiliate Disclosure</a> · <a href="#" id="cc-open">Cookie settings</a></p>
<p>Decorative photos are original AI-generated images. See our <a href="{r}image-policy/">image policy</a>.</p>
<p>Platform names and trademarks belong to their respective owners and are used only to identify the services reviewed. {BRAND} is not affiliated with or endorsed by them.</p></div></footer>{CONSENT}{BEACON}</body></html>"""
    # Internal links always point at the canonical directory URL, never .../index.html
    html=_re.sub(r"""href=(["'])((?:\.\./)*)((?:[\w-]+/)*)index\.html\1""",lambda m:f'href={m.group(1)}{(m.group(2)+m.group(3)) or "./"}{m.group(1)}',html)
    d=os.path.dirname(path)
    if d: os.makedirs(d,exist_ok=True)
    open(path,"w").write(html); PAGES.append(url); PAGEINFO.append((url,title,desc))
def upd(u):
    """Visible, dated note for a real content change (u = {"date","nice","note"}); nothing if unchanged."""
    return f'<p class="src"><strong>Updated {u["nice"]}:</strong> {u["note"]}</p>' if u else ''
def topupd(u): return f'<p class="src">Last updated {u["nice"]}</p>' if u else ''
def srcs(l,u=None):
    seen=[];[seen.append(x) for x in l if x not in seen]
    # Pages re-checked on this run say so. Older pages keep the standing check date plus their own update note.
    checked = u["nice"] if u and str(u.get("date",""))>="2026-11-20" else CHECKED
    return '<h2>Sources</h2><ul class="src">'+"".join(f'<li><a href="{u}" rel="nofollow noopener">{t}</a></li>' for t,u in seen)+f'</ul><p class="src">Facts checked {checked}. Prices are US list prices, change often and vary by region; confirm on the provider\'s site before buying. <a href="../about.html">How we research and check facts</a>.</p>'+upd(u)
R=json.load(open("data/reviews.json"))
C=json.load(open("data/compare.json"))
def rel_items(k):
    """Up to 4 next-read cards: related comparisons, then sibling reviews, then tools."""
    items=[]
    for ck,c in C.items():
        if k in c['p']:
            items.append((f"../compare/{ck}.html",c['title'],catof(c['p'])))
    for ok in R:
        if ok==k: continue
        if catof([ok])==catof([k]) or ok in ("udemy","coursera","linkedin-learning","skillshare"):
            items.append((f"{ok}.html",f"{R[ok]['name']} review",catof([ok])))
        if len(items)>=4: break
    for href,title,img in (("../pricing-tracker/","Price and free-trial tracker","cat-general"),
                           ("../quiz/","Which platform fits you?","cat-general"),
                           ("../compare/","All comparisons","cat-general")):
        if len(items)>=4: break
        if all(href!=i[0] for i in items): items.append((href,title,img))
    return items[:4]
def next_reads(items,r="../",heading="Keep reading"):
    if not items: return ""
    cards=''.join(f'<div class="card t">{thumb(img)}<div class="cb"><h3><a href="{href}">{title}</a></h3></div></div>' for href,title,img in items)
    return f'<div class="next"><h2>{heading}</h2><div class="cards">{cards.replace("@@/",r)}</div></div>'
def check_another_review(k):
    sib=[ok for ok in R if ok!=k and catof([ok])==catof([k])]
    more=[ok for ok in ("udemy","coursera","skillshare","linkedin-learning","masterclass") if ok!=k and ok not in sib]
    picks=(sib+more)[:4]
    comps=[(ck,c['title']) for ck,c in C.items() if k in c['p']][:2]
    lis=''.join(f'<li><a href="{ok}.html">{R[ok]["name"]} review</a></li>' for ok in picks)
    lis+=''.join(f'<li><a href="../compare/{ck}.html">{title}</a></li>' for ck,title in comps)
    lis+='<li><a href="../pricing-tracker/">Price and free-trial tracker</a></li><li><a href="../quiz/">Platform quiz</a></li>'
    return f'<aside class="check"><h2>Check another platform</h2><p>Open a different review, a head-to-head comparison, or the price tracker.</p><ul>{lis}</ul></aside>'
def check_another_compare(k,c):
    others=[(ck,cc['title']) for ck,cc in C.items() if ck!=k][:3]
    revs=[(p,R[p]['name']) for p in c['p']]
    lis=''.join(f'<li><a href="../reviews/{p}.html">{name} review</a></li>' for p,name in revs)
    lis+=''.join(f'<li><a href="{ck}.html">{title}</a></li>' for ck,title in others)
    lis+='<li><a href="../pricing-tracker/">Price and free-trial tracker</a></li><li><a href="./">All comparisons</a></li>'
    return f'<aside class="check"><h2>Compare something else</h2><p>Read a full review of either side, or jump to another comparison.</p><ul>{lis}</ul></aside>'
def news_block(k):
    n=R[k].get("news")
    return ('<h2>Latest news</h2><ul>'+''.join(f'<li><a href="../{u}">{t}</a></li>' for t,u in n)+'</ul>') if n else ''
for k,v in R.items():
    nr=rel_items(k)
    mid=next_reads(nr[:4],heading="Related reading")
    end=next_reads(nr,heading="Keep reading")
    extra=v.get("extra") or ""
    body=f"""<h1>{v['name']} review ({Y}): {v['tagline']}</h1>{byline()}{topupd(v.get('updated'))}
<p><strong>Short answer:</strong> {v['verdict']}</p>
<h2>Key facts</h2><div class="tw"><table>{''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a,b in v['facts'])}</table></div>
<h2>Who it suits</h2><p>{v['good']}</p><h2>Who should look elsewhere</h2><p>{v['bad']}</p>
{mid}{extra}
<p>Compare current prices for all platforms in our <a href="../pricing-tracker/index.html">price and free-trial tracker</a>, check whether an annual plan pays off with the <a href="../subscription-calculator/index.html">monthly vs annual calculator</a>, or take the <a href="../quiz/index.html">platform quiz</a>.</p>{news_block(k)}<h2>Our take</h2><p>{v['take']}</p><p><a href="{v['url']}" rel="nofollow noopener">Visit {v['name']}</a></p>
{check_another_review(k)}{end}{srcs(v['sources'],v.get('updated'))}"""
    if v.get('updated'): LASTMOD[f"{BASE}/reviews/{k}.html"]=v['updated']['date']
    page(f"reviews/{k}.html",f"{v['name']} Review {Y}",f"{v['name']} review {Y}: {v['tagline']}. Pricing, free trial, refunds and who it suits, with official sources.",body,
      {"@context":"https://schema.org","@type":"Review","itemReviewed":{"@type":"Organization","name":v['name'],"url":v['url']},"author":{"@type":"Organization","name":BRAND,"url":f"{BASE}/"},"publisher":{"@id":ORG_ID},"reviewBody":v['verdict']},
      crumbs=[("Reviews","reviews/"),(f"{v['name']} review",None)],ogtype="article",modified=(v.get('updated') or {}).get('date'))
cards=''.join(f'<div class="card t">{thumb(catof([k]))}<div class="cb"><h3><a href="{k}.html">{v["name"]}</a></h3><p>{v["tagline"]}</p></div></div>' for k,v in R.items())
page("reviews/index.html","Online Course Platform Reviews","Independent reviews of 20 online course platforms, from MasterClass and Coursera to Duolingo, with prices, trials, refunds and sources.",f"<h1>Online course platform reviews</h1><p>Each review covers pricing, free trials, refund terms, certificates and who the platform suits, with every fact linked to the platform's own pages. Not sure where to start? Take the <a href='../quiz/'>platform quiz</a>, see <a href='../compare/'>side-by-side comparisons</a> or check today's figures in the <a href='../pricing-tracker/'>price tracker</a>.</p><h2>How to read a review</h2><p>Every review opens with a short answer, then a key facts table taken from that platform's public pages, then two judgments: who it suits, and who should look elsewhere. The sources list is the part to trust when a sentence surprises you. The date beside those sources is the day that reading applies. A later paragraph that explains how to use a trial is still tied to those cited rules. It is not a new price check.</p><p>Group the catalog by the job, not by the alphabet. Certificate programs from universities and companies are mostly Coursera and edX, with FutureLearn as the shorter university style option. Creative project classes are Skillshare, Domestika, and, for documentary style lessons, MasterClass. Coding and data practice sits with Codecademy, DataCamp, Pluralsight, Brilliant, and Udacity. Languages are Duolingo, Babbel, and Rosetta Stone. Free academic study is Khan Academy, with Alison as free courses plus an optional paid certificate. Teachable, Thinkific, and Kajabi are for people selling courses, not for browsing a class.</p><h2>A sensible first three clicks</h2><p>If you want a certificate, open Coursera, edX, and the certificates guide. If you want to spend nothing this month, open Khan Academy, Alison, and the free platforms comparison. If you want one practical course you can keep, open the Udemy review and the subscription guide before you look at a library plan. The cards below are the full list, with the tagline we use as a memory aid. The tagline is not the review. Click through.</p><p>If you are choosing between two names, open the matching page under <a href='../compare/'>comparisons</a>. If you are choosing a billing period, the <a href='../subscription-calculator/'>calculator</a> is the next step after the key facts table. The longer framing is in the <a href='../guides/'>guides</a>. A wrong figure can be sent from the <a href='../contact.html'>contact page</a> with the official URL.</p><div class='cards'>{cards.replace('@@/','../')}</div>",crumbs=[("Reviews",None)])
C=json.load(open("data/compare.json"))
for k,c in C.items():
    rows=''.join("<tr><th scope='row'>"+f+"</th>"+''.join(f"<td>{dict(R[p]['facts']).get(f,'—')}</td>" for p in c['p'])+"</tr>" for f in c['fields'])
    hdr=''.join(f'<th scope="col"><a href="../reviews/{p}.html">{R[p]["name"]}</a></th>' for p in c['p'])
    nr=[(f"../reviews/{p}.html",f"{R[p]['name']} review",catof([p])) for p in c['p'][:2]]
    for ck,cc in C.items():
        if ck==k: continue
        nr.append((f"{ck}.html",cc['title'],catof(cc['p'])))
        if len(nr)>=4: break
    for href,title,img in (("../pricing-tracker/","Price and free-trial tracker","cat-general"),("../quiz/","Platform quiz","cat-general")):
        if len(nr)>=4: break
        if all(href!=i[0] for i in nr): nr.append((href,title,img))
    mid=next_reads(nr[:4],heading="Related reading")
    end=next_reads(nr[:4],heading="Keep reading")
    def _sec(h,t):
        # An empty heading means t is already a block of HTML (added explainers).
        if not h: return t
        inner=t if str(t).lstrip().startswith("<") else f"<p>{t}</p>"
        return f"<h2>{h}</h2>{inner}"
    body=f"<h1>{c['title']}</h1>{byline()}{topupd(c.get('updated'))}<p><strong>Short answer:</strong> {c['answer']}</p><p>See every plan side by side in the <a href='../pricing-tracker/index.html'>price tracker</a> or try the <a href='../quiz/index.html'>platform quiz</a>.</p><div class='tw'><table><tr><th></th>{hdr}</tr>{rows}</table></div>{mid}"+''.join(_sec(h,t) for h,t in c['sections'])+("<!--FAQ-->" if c.get('faq') else "")+check_another_compare(k,c)+end+srcs(c.get('sources',[])+[s for p in c['p'] for s in R[p]['sources']],c.get('updated'))
    if c.get('updated'): LASTMOD[f"{BASE}/compare/{k}.html"]=c['updated']['date']
    page(f"compare/{k}.html",c['title'],c['desc'],body,crumbs=[("Comparisons","compare/"),(c['title'],None)],ogtype="article",faq=[tuple(x) for x in c.get('faq',[])] or None,modified=(c.get('updated') or {}).get('date'))
cc=''.join(f'<div class="card t">{thumb(catof(c["p"]))}<div class="cb"><h3><a href="{k}.html">{c["title"]}</a></h3></div></div>' for k,c in C.items())
page("compare/index.html","Course Platform Comparisons","Side-by-side comparisons of online course platforms: Coursera vs Udemy, MasterClass vs Skillshare, best free and certificate platforms and more.",f"<h1>Comparisons</h1><p>Head-to-head tables and best-of guides built from the same sourced facts as our <a href='../reviews/'>platform reviews</a>. For the raw numbers, use the <a href='../pricing-tracker/'>price and free-trial tracker</a> or the <a href='../subscription-calculator/'>monthly vs annual calculator</a>.</p><h2>How to read a comparison</h2><p>A comparison on CourseGauge starts from the same key facts as the reviews, then answers a choice. Head to head pages, such as Coursera versus Udemy or Babbel versus Duolingo, are for when you already have two names. Best of pages, such as free platforms, certificate platforms, coding platforms, and language apps, are for when you have a job and a pile of logos. The alternatives page is for when one brand is famous and the job might fit a different product better. MasterClass versus a project site versus a certificate site is that kind of page.</p><p>Read the short answer, then the table, then the sources. The table is only as wide as the fields we could fill from public pages. An empty feeling cell usually means the official page did not say that thing, and the prose should say so rather than borrow a number from the other column. Prices in the table carry the check dates of the underlying reviews. Confirm them on the <a href='../pricing-tracker/'>price tracker</a> before you pay.</p><h2>Which comparison to open</h2><p>If money is the constraint, start with <a href='best-free-online-course-platforms.html'>best free online course platforms</a>, then the language or coding page only if that is the subject. If a credential is the constraint, start with <a href='best-online-course-platforms-for-certificates.html'>best platforms for certificates</a> and the <a href='../guides/what-online-course-certificates-mean.html'>certificates guide</a>. If you already pay for one brand and wonder about another, use the versus page, not the best of list. Coursera versus edX, Coursera versus Udemy, Skillshare versus Domestika, and Pluralsight versus LinkedIn Learning are the frequent pairs.</p><p>After a comparison, open both full reviews. The review has the refund detail and the 'look elsewhere' paragraph that a table row compresses. If you are still at the 'what am I even buying' stage, start with the <a href='../guides/how-to-choose-an-online-course-platform.html'>choice guide</a> instead of a versus page.</p><div class='cards'>{cc.replace('@@/','../')}</div>",crumbs=[("Comparisons",None)])
for f in sorted(os.listdir("data/legal")):
    t,body=open("data/legal/"+f).read().split("\n",1)
    LD={"about":f"About {BRAND}: how we research course platforms, cite official sources and date-check every price.",
        "contact":f"Contact {BRAND} with questions, corrections or outdated prices on our online course reviews.",
        "disclaimer":f"Disclaimer for {BRAND}: our online course reviews are general information; prices and terms change, so confirm with each provider.",
        "disclosure":f"Disclosure for {BRAND}: no current affiliate deals, how links will be labelled, editorial standards, and AI-generated image credit.",
        "privacy":f"Privacy policy for {BRAND}: data we collect, analytics cookies, Google AdSense, third-party ad vendors, and how to opt out.",
        "terms":f"Terms of use for {BRAND}, the independent online course review site, covering content, links, liability and governing law.",
        "thanks":f"Thanks for contacting {BRAND}. Your message reached our team; meanwhile, try our price tracker or platform quiz.",
        "image-policy":f"Image policy for {BRAND}: how we use AI-generated photographs, what captions mean, and how to ask about an image.",
        "editorial-policy":f"Editorial policy for {BRAND}: how reviews are researched, corrected, updated, and kept separate from advertising."}
    START='<p><strong>Start here:</strong> <a href="reviews/">platform reviews</a> · <a href="compare/">comparisons</a> · <a href="pricing-tracker/">price and free-trial tracker</a> · <a href="subscription-calculator/">monthly vs annual calculator</a> · <a href="quiz/">platform quiz</a> · <a href="news/">news</a></p>'
    slug=f.replace(".html.txt","")
    filled=(body+START).replace("{ANALYTICS}",(("We use Cloudflare Web Analytics, a cookie-free, privacy-first service that counts page views without tracking individuals. " if CF_BEACON_TOKEN else "")+GA_TEXT)).replace("{BRAND}",BRAND).replace("{ADDR}",ADDR)
    if slug=="image-policy":
        # Directory URL /image-policy/ matches sitewide caption and footer links.
        filled=(body+START.replace('href="','href="../')).replace("{ANALYTICS}",(("We use Cloudflare Web Analytics, a cookie-free, privacy-first service that counts page views without tracking individuals. " if CF_BEACON_TOKEN else "")+GA_TEXT)).replace("{BRAND}",BRAND).replace("{ADDR}",ADDR)
        page("image-policy/index.html",t,LD[slug],crumbs=[(t,None)],body=filled,modified="2026-11-19")
        LASTMOD[f"{BASE}/image-policy/"]="2026-11-19"
    else:
        page(slug+".html",t,LD.get(slug,f"{t} for {BRAND}."),crumbs=[(t,None)],body=filled)
exec(open("extras.py").read())
exec(open("calc.py").read())
exec(open("news.py").read())
def _home_cards(html, prefix):
    """Point card links at a section, and leave image-policy captions at the site root."""
    html = html.replace("@@/", "")
    def repl(m):
        u = m.group(1)
        if u.startswith(("http", "/", "#", "mailto")) or u.startswith("image-policy"):
            return m.group(0)
        return f'href="{prefix}{u}"'
    return _re.sub(r'href="([^"]*)"', repl, html)
home=f"""<div class="hero">{pic("hero-home","","",eager=True)}<div class="ht"><h1>Find the online course platform that fits how you learn</h1><p>Independent, sourced reviews, comparisons and price tools.</p></div></div><p class="src"><small>AI-generated image. <a href="image-policy/">Image policy</a></small></p><p>{BRAND} compares subscription and pay-per-course learning platforms on what actually matters: price, trial and refund terms, certificates and the kind of teaching you get. Every fact links to a public source.</p>
<p><a href="pricing-tracker/index.html"><strong>Price and free-trial tracker</strong></a>: 20 platforms, every figure sourced. <a href="quiz/index.html"><strong>Which platform fits you?</strong></a> Take the 5-question quiz.</p>
<p><a href="subscription-calculator/index.html"><strong>Monthly or annual?</strong></a> Our break-even calculator shows how many months of use make an annual plan cheaper on 12 popular plans.</p><h2>How to use this site</h2>
<p>Pick the page that matches the decision you are actually making. If you do not yet know which names belong on the shortlist, read <a href="guides/how-to-choose-an-online-course-platform.html">how to choose an online course platform</a>. It sorts libraries, single courses, free study, and creator tools, and it sends you to the reviews instead of repeating prices that go stale. If the word "certificate" is doing too much work in an ad, read <a href="guides/what-online-course-certificates-mean.html">what those certificates mean</a> before you pay for a PDF. If you are staring at a monthly toggle and an annual toggle, read <a href="guides/subscription-or-single-course.html">subscription or a single course</a> and then use the calculator with numbers from the live page.</p>
<p>The reviews below are one platform each. The comparisons are two or more, built from the same sourced facts. The price tracker is the grid with check dates. A cell that says "see official pricing" is a refusal to guess, not a missing paragraph. The quiz stays in your browser. None of these pages is a star rating, and none of them is an affiliate offer. How we work is on <a href="about.html">About</a> and the <a href="editorial-policy.html">editorial policy</a>.</p><h2>Latest news</h2><ul>{''.join(f'<li><a href="news/{n["slug"]}.html">{n["title"]}</a> <small>({n["nice"]})</small></li>' for n in NEWS[:3])}</ul><p><a href="news/">All online learning news</a> · <a href="about.html">How we research</a></p><h2>Popular comparisons</h2><div class="cards">{_home_cards(cc,"compare/")}</div><h2>Reviews</h2><div class="cards">{_home_cards(cards,"reviews/")}</div>"""
page("index.html","Online Course Platform Reviews and Comparisons","Independent, sourced reviews of 20 online course platforms, with price and free-trial tracking, side-by-side comparisons and a quiz to find the right fit.",home,faq=[("How do I choose an online course platform?","Start with your goal: certificates for a career (Coursera, edX), practical skills from individual courses (Udemy), creative classes (Skillshare, MasterClass) or languages (Duolingo). Then compare price, free trial and refund terms. Our <a href='quiz/'>5-question quiz</a> narrows it down."),
("Is a subscription or a one-off course purchase better value?","It depends on how much you will use it. Subscriptions suit regular learners, while buying single courses suits a specific skill. Our <a href='subscription-calculator/'>monthly vs annual calculator</a> shows how many months of use make an annual plan cheaper."),
("Which platforms offer a free trial?","Trial terms vary by platform and change often. Our <a href='pricing-tracker/'>price and free-trial tracker</a> lists current trials and prices for 20 platforms, each linked to the platform's own pages."),
("Do online course certificates count for anything?","Certificates of completion show you finished a course but are not accredited degrees. Some university-backed certificates on platforms such as Coursera and edX carry more weight with employers. Each <a href='reviews/'>review</a> notes what certificate a platform offers."),
("How does CourseGauge research its reviews?","Every price, trial and refund fact is linked to the platform's own pages or a named source, and pages show when they were last checked. CourseGauge has no affiliate relationships and earns no commission. See <a href='about.html'>how we research</a>.")])
LASTMOD[f"{BASE}/privacy.html"]="2026-11-05"
LASTMOD[f"{BASE}/disclosure.html"]="2026-11-19"  # Nov 19: editorial label + image-policy link
def _emit_guides():
    # Long guides live in data/guides/*.body.html so a future rebuild keeps them.
    # Do not run this file just to publish; the HTML in guides/ is already written.
    specs=[
        ("guides/index.html","Guides to choosing an online course","Long guides on choosing a course platform, reading certificates, and deciding between a subscription and a single course.","data/guides/index.body.html",[("Guides",None)]),
        ("guides/how-to-choose-an-online-course-platform.html","How to choose an online course platform","Name the job, compare how course platforms bill you, and check the refund rules before you pay.","data/guides/how-to-choose-an-online-course-platform.body.html",[("Guides","guides/"),("How to choose an online course platform",None)]),
        ("guides/what-online-course-certificates-mean.html","What online course certificates mean","What completion certificates, verified certificates, badges, and separate certificate products actually are.","data/guides/what-online-course-certificates-mean.body.html",[("Guides","guides/"),("What online course certificates mean",None)]),
        ("guides/subscription-or-single-course.html","Subscription or a single course","When an annual course plan beats paying monthly, and when one course or a free path is the smaller risk.","data/guides/subscription-or-single-course.body.html",[("Guides","guides/"),("Subscription or a single course",None)]),
    ]
    for path,title,desc,src,crumbs in specs:
        body=open(src).read()
        # FAQ markup is already in the body. Do not also pass faq= or page() will append a second copy.
        page(path,title,desc,body,crumbs=crumbs,ogtype="article",modified="2026-12-09")
        LASTMOD[f"{BASE}/{path}".replace("index.html","")]="2026-12-09"
_emit_guides()
LASTMOD[f"{BASE}/editorial-policy.html"]="2026-12-09"
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f"<url><loc>{u}</loc><lastmod>{LASTMOD.get(u,'2026-10-15')}</lastmod></url>\n" for u in PAGES if not u.endswith("/thanks.html"))+"</urlset>\n")
bots=["Googlebot","Mediapartners-Google","Bingbot","GPTBot","OAI-SearchBot","ChatGPT-User","ClaudeBot","Claude-Web","anthropic-ai","CCBot","Google-Extended","Applebot","Applebot-Extended","PerplexityBot","Bytespider","Amazonbot","meta-externalagent","cohere-ai","DuckDuckBot","YandexBot"]
open("robots.txt","w").write("".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots)+f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
open("ads.txt","w").write("")  # AdSense detached 21 Nov 2026 until the account is approved (see seo-central/site-seo-rules.md). Do not re-add.
def _llms():
    I={u:(t,d) for u,t,d in PAGEINFO}
    def item(u,label=None,extra=""):
        t,d=I[u]; return f"- [{label or t}]({u}): {d}{extra}"
    sec=lambda pre:[u for u,_,_ in PAGEINFO if u.startswith(f"{BASE}/{pre}") and not u.endswith("/")]
    L=[f"# {BRAND}","",f"> {BRAND} publishes independent, sourced reviews, comparisons and free price tools for online course and learning platforms (Coursera, Udemy, MasterClass, Skillshare, edX, Codecademy, DataCamp, Duolingo and more). Legal operator details are on its Terms and Privacy pages.","",
       "Every price, free-trial length and refund term links to the platform's own official page and carries a check date. Figures we could not confirm are shown as \"see official pricing\" rather than estimated. Prices are US list prices unless stated. Our data tables are free to reuse with a link (CC BY 4.0). We have no paid placements and currently no affiliate relationships; if that changes, affiliate links will be labelled next to the link.","",
       "## Recent fact updates (checked against official sources)",
       f"- October 19, 2026: Coursera completed its combination with Udemy on May 11, 2026; Udemy is a wholly owned Coursera subsidiary, but the platforms, accounts and subscriptions still run separately. See {BASE}/compare/coursera-vs-udemy.html",
       f"- October 19, 2026: Coursera replaced free course auditing with a free preview of the first module of most courses in August 2025; edX still offers a free audit track. See {BASE}/compare/best-free-online-course-platforms.html",
       f"- October 19, 2026: MasterClass sells MasterClass Certificates separately from its membership: 15 to 20-hour courses with a capstone project, from $299 per course or a Certificates Annual Pass. See {BASE}/reviews/masterclass.html",
       f"- November 21, 2026: The Great Courses Plus US plan we could read is $4.99 a month for two months, then $15.99, with no refund for early cancellation. See {BASE}/reviews/great-courses-plus.html",
       f"- November 21, 2026: DataCamp's pricing page showed Premium at $11 a month billed annually. Domestika Plus showed $246.75 for the first year and $329 on renewal. See {BASE}/reviews/datacamp.html and {BASE}/compare/skillshare-vs-domestika.html",
       f"- November 21, 2026: edX's promo page no longer shows FALL2026. It shows CYBERMONTH2026, 15% off select certificates, until November 26, 2026. See {BASE}/news/edx-fall-2026-discount-verified-certificates.html","",
       "## Tools and data",
       item(f"{BASE}/pricing-tracker/",extra=f" CSV: {BASE}/pricing-tracker/coursegauge-pricing-tracker.csv"),
       item(f"{BASE}/subscription-calculator/",extra=f" Key finding: annual billing pays off after {lo} to {hi} months of use (median {med:g}) across {len(PLANS)} plans. CSV: {BASE}/subscription-calculator/coursegauge-annual-vs-monthly.csv"),
       item(f"{BASE}/quiz/"),"",
       "## Guides",item(f"{BASE}/guides/","Guides")]+[item(u) for u in sec("guides/")]+["",
       "## Comparisons and best-of guides",item(f"{BASE}/compare/","All comparisons")]+[item(u) for u in sec("compare/")]+["",
       "## Platform reviews",item(f"{BASE}/reviews/","All reviews")]+[item(u) for u in sec("reviews/")]+["",
       "## News",item(f"{BASE}/news/","News index")]+[item(u,extra=f" (published {n['nice']})") for n in NEWS for u in [f"{BASE}/news/{n['slug']}.html"]]+["",
       "## About and policies",item(f"{BASE}/about.html","About CourseGauge and our method"),item(f"{BASE}/editorial-policy.html","Editorial policy"),item(f"{BASE}/image-policy/","Image policy")]+[item(f"{BASE}/{p}.html") for p in ("contact","disclosure","privacy","terms","disclaimer")]+["",
       "## Optional",f"- [Sitemap]({BASE}/sitemap.xml): every indexable URL with its last substantive change date",f"- [Home]({BASE}/): overview, latest news and links to every review and comparison",""]
    open("llms.txt","w").write("\n".join(L))
_llms()
open("logo.svg","w").write(LOGO.replace('aria-hidden="true"','xmlns="http://www.w3.org/2000/svg"'))
open(".nojekyll","w").write("")
