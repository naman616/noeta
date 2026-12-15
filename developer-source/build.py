#!/usr/bin/env python3
"""Builds the Noeta Advisory static website.
Usage: python3 build.py <services_data.py> <deadline_calendar.xlsx> <linkedin_posts.txt> <out_dir>
"""
import sys, os, re, json, runpy, html, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import *  # noqa

SVC_FILE, XLSX, POSTS, OUT = sys.argv[1:5]
PILLARS = runpy.run_path(SVC_FILE)["PILLARS"]
PACKAGES = runpy.run_path(SVC_FILE)["PACKAGES"]
NOT_DIRECT = [x for x in runpy.run_path(SVC_FILE)["NOT_DIRECT"] if "tax agent" not in x.lower()]
SV = {p["id"]: p for p in PILLARS}
IDX = {p["id"]: i + 1 for i, p in enumerate(PILLARS)}
e = html.escape
TODAY = datetime.date(2026, 12, 14)


def ref(n):
    return f"{n:02d}"


def slugify(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s[:70].rstrip("-")


# ------------------------------------------------------------------ insights
CAT_MAP = {
    "Accounting": ("Accounting", "accounting"), "VAT": ("VAT", "vat"), "Corporate tax": ("Corporate Tax", "corporate-tax"),
    "Licensing": ("Business Setup", "business-setup"), "Pillar 2": ("Structuring", "international-tax"),
    "Founder FAQ": ("Business Setup", "business-setup"), "Year-end": ("Accounting", "accounting"),
    "E-invoicing": ("E-invoicing", "e-invoicing"), "Myth vs fact": ("Corporate Tax", "corporate-tax"),
    "Calendar": ("Corporate Tax", "corporate-tax"), "Structuring": ("Structuring", "international-tax"),
    "Founder roadmap": ("Business Setup", "business-setup"), "Year in review": ("Corporate Tax", "corporate-tax"),
}
MON = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}


def parse_posts(path):
    txt = open(path, encoding="utf-8").read()
    blocks = re.split(r"\n-{20,}\n", txt)
    posts = []
    for b in blocks:
        lines = [l.rstrip() for l in b.strip().split("\n")]
        if not lines:
            continue
        m = re.match(r"^(\w{3}) (\d{1,2}) (\w{3}) · ([^·]+) · (.+)$", lines[0])
        if not m:
            continue
        _, dd, mon, cat, title = m.groups()
        cat = cat.strip()
        if cat not in CAT_MAP:
            continue  # skips launch post, poll, offer
        body = []
        for l in lines[1:]:
            if l.startswith("#") or l.startswith("====") or l.isupper():
                break
            if l.startswith("Noeta Advisory ·"):
                continue
            if re.match(r"^First consultation is free", l):
                continue
            body.append(l)
        while body and not body[-1].strip():
            body.pop()
        y = 2026 if MON[mon] >= 11 else 2027
        date = datetime.date(y, MON[mon], int(dd))
        label, svc = CAT_MAP[cat]
        posts.append(dict(title=title.strip().strip('"'), raw_title=title.strip(), date=date, cat=label, svc=svc,
                          body=[l for l in body if l.strip()],
                          slug=f"{date.isoformat()}-{slugify(title)}"))
    return posts


def body_html(lines):
    out, ul = [], []

    def flush():
        if ul:
            out.append("<ul>" + "".join(f"<li>{e(x)}</li>" for x in ul) + "</ul>")
            ul.clear()
    for i, l in enumerate(lines):
        s = l.strip()
        if re.match(r"^Days \d+ to \d+$", s) or re.match(r"^(Poll options):?$", s):
            flush(); out.append(f"<h3>{e(s)}</h3>"); continue
        is_para = bool(re.search(r"[.?!:\"”)]$", s)) or len(s) > 140 or i == 0
        if is_para:
            flush()
            cls = ' class="first"' if not out else ""
            out.append(f"<p{cls}>{e(s)}</p>")
        else:
            ul.append(s)
    flush()
    return "\n".join(out)


POSTS_LIST = parse_posts(POSTS)
POSTS_LIST.sort(key=lambda p: p["date"], reverse=True)


def excerpt(p, n=150):
    t = p["body"][0] if p["body"] else ""
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + "…"


def find_post(sub):
    for p in POSTS_LIST:
        if sub.lower() in p["raw_title"].lower():
            return p
    return None


# ------------------------------------------------------------------ deadlines
def load_deadlines(path):
    import openpyxl
    ws = openpyxl.load_workbook(path, data_only=True)["Deadline Calendar"]
    rows = list(ws.iter_rows(values_only=True))[1:]
    out = []
    for r in rows:
        if not r[0]:
            continue
        date, _, _, what, who, _, _, note, _ = r[:9]
        t = what
        if "E-invoicing" in t or "e-invoicing" in t:
            area, svc = "E-invoicing", "e-invoicing"
        elif "DMTT" in t or "GloBE" in t or "Pillar Two" in t:
            area, svc = "Pillar Two", "international-tax"
        elif "Emiratisation" in t:
            area, svc = "HR & labour", "licence-pro"
        elif "Transfer pricing" in t:
            area, svc = "Corporate tax", "transfer-pricing"
        elif "Audited financial" in t:
            area, svc = "Corporate tax", "accounting"
        elif "VAT" in t:
            area, svc = "VAT", "vat"
        else:
            area, svc = "Corporate tax", "corporate-tax"
        # who: the spreadsheet groups several items per date; tailor where obvious
        if area == "VAT" and "older VAT credits" in t:
            who = "VAT-registered businesses with old credit balances"
        elif area == "HR & labour":
            who = "Private-sector employers with 50 or more employees"
        elif "31 March 2026" in t:
            who = "Companies whose financial year ended on 31 March 2026"
        elif "30 June 2026" in t:
            who = "Companies whose financial year ended on 30 June 2026"
        elif area == "Pillar Two":
            who = "UAE entities of large multinational groups (EUR 750m+ revenue)"
        elif "30 September 2026" in t:
            who = "Companies whose financial year ended on 30 September 2026"
        elif "Accredited Service Provider" in t:
            who = "Almost every VAT-registered business under AED 50 million revenue"
        clean_note = None
        if note and "weekend" in note:
            clean_note = "Falls on a weekend: file by the Friday before."
        elif note and "Pillar Two guide" in (note or ""):
            clean_note = "Date as published in industry guidance; confirm for your group."
        ins = None
        if area == "E-invoicing":
            ins = find_post("6-step plan") if "under AED 50" in t or "Accredited" in t else find_post("E-invoicing starts")
        elif area == "Pillar Two":
            ins = find_post("Pillar 2")
        elif "older VAT credits" in t:
            ins = find_post("last chance to claim")
        elif area == "VAT":
            ins = find_post("supplier before you claim")
        elif "31 December 2026" in t or "1 Jan - 31 Dec 2026" in t:
            ins = find_post("December year-end")
        elif area == "Corporate tax":
            ins = find_post("December year-end")
        elif area == "HR & labour":
            ins = find_post("10 things to close")
        out.append(dict(date=date.date().isoformat(), area=area, service=svc, title=what, who=who,
                        note=clean_note, insight=("insights/" + ins["slug"] + ".html") if ins else None,
                        insight_date=ins["date"].isoformat() if ins else None))
    return out


DEADLINES = load_deadlines(XLSX)
for _d in DEADLINES:
    for _k in ("title", "who"):
        if isinstance(_d.get(_k), str):
            _d[_k] = re.sub(r",? \(?per RSM's 2026 Pillar Two guide\)?", "", _d[_k])

# ------------------------------------------------------------------ chrome
ICON_WA = '<svg class="wa-ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.2a8.8 8.8 0 0 0-7.6 13.2L3.2 20.8l4.5-1.2A8.8 8.8 0 1 0 12 3.2Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M9.1 8.3c.2-.4.5-.4.7-.4h.5c.2 0 .4 0 .5.4l.7 1.6c.1.2 0 .4-.1.6l-.5.6c-.1.1-.2.3 0 .5.3.6 1.3 1.9 2.7 2.5.2.1.4.1.5-.1l.6-.8c.2-.2.4-.2.6-.1l1.6.8c.2.1.3.2.3.4 0 .5-.2 1.1-.6 1.4-.5.4-1.3.6-2.2.3-1.3-.4-2.6-1.2-3.7-2.4-1-1.1-1.7-2.3-1.9-3.3-.1-.8.1-1.5.4-2Z" fill="currentColor"/></svg>'
CHEV = '<svg class="chev" viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>'
TICK = '<svg class="tick" viewBox="0 0 16 16" aria-hidden="true"><path d="M2.5 8.5l3.5 3.5 7.5-8"/></svg>'
WA_URL = f"https://wa.me/{WA_NUM}?text={WA_TEXT}"


def wa_link(text):
    from urllib.parse import quote
    return f"https://wa.me/{WA_NUM}?text={quote(text)}"


def header(r, active):
    cols = ""
    for g, sub, ids in GROUPS:
        ids = sorted(ids, key=lambda x: IDX[x])
        links = "".join(f'<a href="{r}services/{i}.html"><i>{ref(IDX[i])}</i><span>{e(SHORT[i])}</span></a>' for i in ids)
        cols += f'<div class="mega-col"><h4>{e(g)}</h4>{links}</div>'
    def cur(k):
        return ' aria-current="page"' if active == k else ""
    mob_svcs = "".join(f'<a href="{r}services/{p["id"]}.html">{e(SHORT[p["id"]])}</a>' for p in PILLARS)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
 <div class="wrap nav">
  <a class="wordmark" href="{r}index.html" aria-label="Noeta Advisory home"><span class="mk" aria-hidden="true"></span><span class="nm">Noeta<small>ADVISORY</small></span></a>
  <nav aria-label="Main">
   <ul class="menu">
    <li data-mega><button type="button" aria-expanded="false" aria-haspopup="true"{' data-current="1"' if active=="services" else ""}>Services {CHEV}</button>
     <div class="mega" role="region" aria-label="Services menu"><div class="mega-inner">
      <div class="mega-intro"><div class="folio">16 service areas</div><h3>Everything your business needs, under one <em class="it" style="color:var(--mint)">roof.</em></h3><p>From your first licence to your last filing.</p><a class="link-arrow" href="{r}services.html">All services <span>→</span></a></div>
      <div class="mega-cols">{cols}</div></div></div></li>
    <li><a href="{r}business-setup.html"{cur("setup")}>Business Setup</a></li>
    <li><a href="{r}packages.html"{cur("packages")}>Packages</a></li>
    <li><a href="{r}deadlines.html"{cur("deadlines")}>Deadlines</a></li>
    <li><a href="{r}insights.html"{cur("insights")}>Insights</a></li>
    <li><a href="{r}about.html"{cur("about")}>About</a></li>
    <li><a href="{r}contact.html"{cur("contact")}>Contact</a></li>
   </ul>
  </nav>
  <div class="nav-cta"><a class="btn btn--sm" href="{r}book.html">Free consultation <span class="arr">↗</span></a>
   <button class="burger" type="button" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button></div>
 </div>
</header>
<div class="mobile-panel" aria-label="Mobile menu">
 <details><summary>Services <span>+</span></summary><a href="{r}services.html"><b>All services</b></a>{mob_svcs}</details>
 <a href="{r}business-setup.html">Business Setup</a><a href="{r}packages.html">Packages</a><a href="{r}deadlines.html">Deadlines</a>
 <a href="{r}insights.html">Insights</a><a href="{r}about.html">About</a><a href="{r}faq.html">FAQ</a><a href="{r}contact.html">Contact</a>
 <a class="btn" href="{r}book.html">Book a free consultation →</a>
</div>'''


def cta_band(r, heading="Have a business question? Ask us first.", text="Book a free 30-minute consultation or send us a message on WhatsApp. We reply within one business day.", wa_text=None):
    wl = wa_link(wa_text) if wa_text else WA_URL
    words = heading.rsplit(" ", 1)
    h = e(words[0]) + (" <em>" + e(words[1]) + "</em>" if len(words) > 1 else "")
    return f'''<section class="cta-band" aria-label="Free consultation"><div class="wrap">
 <div class="cta-card rv">
  <svg class="cta-chart" viewBox="0 0 500 400" preserveAspectRatio="none" aria-hidden="true"><g class="grid"><line x1="0" y1="80" x2="500" y2="80"/><line x1="0" y1="160" x2="500" y2="160"/><line x1="0" y1="240" x2="500" y2="240"/><line x1="0" y1="320" x2="500" y2="320"/><line x1="40" y1="0" x2="40" y2="400"/></g><path d="M40 360 C140 350 170 300 230 270 S320 250 360 200 S440 90 500 40"/></svg>
  <div class="cta-grid">
   <div><div class="folio">Free consultation · 30 minutes</div><h2>{h}</h2><p>{e(text)}</p>
    <div class="cta-side" style="margin-top:28px"><div class="btn-row"><a class="btn btn--paper" href="{r}book.html">Book a free consultation <span class="arr">↗</span></a>
    <a class="btn btn--glass" href="{wl}" target="_blank" rel="noopener">{ICON_WA} WhatsApp {PHONE_DISPLAY}</a></div>
    <small>Or email <a href="mailto:{EMAIL}">{EMAIL}</a></small></div></div>
  </div>
 </div>
</div></section>'''


def footer(r):
    letters = "".join(f'<span class="ch">{c}</span>' for c in "NOETA")
    return f'''<footer class="site-footer">
 <div class="wrap">
  <div class="f-news">
   <div><span class="pill-dot">Deadline alerts</span><h2>UAE deadlines, <em>delivered.</em></h2><p>A short note before each VAT, corporate tax and e-invoicing deadline, plus the rule changes that matter to your business.</p></div>
   <form class="f-sub-wrap" data-subscribe action="mailto:{EMAIL}" method="get"><div class="f-sub"><label class="sr-only" for="f-sub-email">Your email address</label><input id="f-sub-email" type="email" name="email" placeholder="Your email address" required autocomplete="email"><button class="btn btn--sm" type="submit">Subscribe <span class="arr">↗</span></button></div><p class="f-sub-note">Opens your email app to send the request. No spam, unsubscribe any time.</p></form>
  </div>
  <div class="f-main">
   <div class="f-brand"><a class="wordmark" href="{r}index.html" aria-label="Noeta Advisory home"><span class="mk" aria-hidden="true"></span><span class="nm">Noeta<small>ADVISORY</small></span></a><p>Every business question, one trusted adviser. Accounting, tax, setup and structuring in the UAE, under one roof.</p>
    <p class="f-contact"><a href="{WA_URL}" target="_blank" rel="noopener">{PHONE_DISPLAY}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a><br>{e(ADDRESS)}</p></div>
   <div class="f-col"><h4>Explore</h4><ul><li><a href="{r}index.html">Home</a></li><li><a href="{r}about.html">About</a></li><li><a href="{r}services.html">Services</a></li><li><a href="{r}packages.html">Packages</a></li><li><a href="{r}business-setup.html">Business setup</a></li></ul></div>
   <div class="f-col"><h4>Resources</h4><ul><li><a href="{r}deadlines.html">Tax deadlines</a></li><li><a href="{r}insights.html">Insights</a></li><li><a href="{r}faq.html">FAQ</a></li><li><a href="{r}assets/docs/Noeta-Corporate-Profile.pdf" download>Company profile</a></li></ul></div>
   <div class="f-col"><h4>Connect</h4><ul><li><a href="{r}contact.html">Contact</a></li><li><a href="{r}book.html">Free consultation</a></li><li><a href="{WA_URL}" target="_blank" rel="noopener">WhatsApp</a></li><li><a href="https://www.linkedin.com/company/noeta-advisory" target="_blank" rel="noopener">LinkedIn</a></li><li><a href="mailto:{EMAIL2}">Email</a></li></ul></div>
  </div>
  <div class="f-big" aria-hidden="true"><div class="word">{letters}</div></div>
  <p class="f-disc">{e(DISCLAIMER)}</p>
  <div class="f-bottom"><span>© <span data-year>2026</span> Noeta Advisory. All rights reserved.</span>
   <span class="f-legal"><a href="{r}privacy.html">Privacy Policy</a><a href="{r}terms.html">Terms of Use</a><a href="{r}disclaimer.html">Disclaimer</a><a href="{r}cookies.html">Cookie Policy</a></span></div>
 </div>
</footer>
<div class="cookie-bar" role="region" aria-label="Cookie notice" data-cookie-bar hidden>
 <p><b>Cookies.</b> We use only what the site needs to work, and no tracking or advertising cookies. If we ever add analytics, they will only run with your consent. <a href="{r}cookies.html">Cookie Policy</a></p>
 <div class="cookie-btns"><button type="button" class="btn btn--sm btn--ghost" data-cookie="declined">Decline</button><button type="button" class="btn btn--sm" data-cookie="accepted">Accept</button></div>
</div>
<a class="wa-float" href="{WA_URL}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">{ICON_WA}<span class="lbl">Chat on WhatsApp</span></a>
<button class="to-top" type="button" aria-label="Back to top">↑</button>'''


def page(path, title, desc, main, active=None, cta=True, cta_kw=None, schema=None, scripts_data=False, solid=False):
    depth = path.count("/")
    r = "../" * depth
    jsonld = f'<script type="application/ld+json">{json.dumps(schema)}</script>' if schema else ""
    data_js = f'<script src="{r}assets/js/deadlines.js"></script>' if scripts_data else ""
    doc = f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#173F31">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Noeta Advisory">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{r}assets/img/og-share.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}assets/img/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{r}assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon-180.png">
<link rel="stylesheet" href="{r}assets/css/fonts.css">
<link rel="stylesheet" href="{r}assets/css/site.css">
{jsonld}
</head>
<body data-root="{r}"{' class="solid-header"' if solid else ""}>
{header(r, active)}
<main id="main">
{main}
{cta_band(r, **(cta_kw or {})) if cta else ""}
</main>
{footer(r)}
<script>window.NOETA_SERVICES={json.dumps({p["id"]: SHORT[p["id"]] for p in PILLARS})};</script>
{data_js}
<script src="{r}assets/js/site.js"></script>
</body>
</html>
'''
    doc = pen_strike(doc)
    _pc = iter(range(1, 999))
    doc = re.sub(r'<svg class="pen-s".*?</svg>', lambda m: m.group(0).replace('penG', 'penG%d' % next(_pc)), doc, flags=re.S)
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(doc)


def crumbs(r, items):
    li = f'<li><a href="{r}index.html">Home</a></li>'
    for label, href in items:
        li += f'<li><a href="{href}">{e(label)}</a></li>' if href else f'<li aria-current="page">{e(label)}</li>'
    return f'<nav aria-label="Breadcrumb"><ol class="crumbs">{li}</ol></nav>'


PEN_SVG = ('<svg class="pen-s" viewBox="0 0 200 24" preserveAspectRatio="none" aria-hidden="true">'
           '<defs><linearGradient id="penG" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="currentColor" stop-opacity=".55"/>'
           '<stop offset=".35" stop-color="currentColor"/><stop offset="1" stop-color="currentColor"/></linearGradient></defs>'
           '<path fill="url(#penG)" d="M2 18.5 C 30 14.5, 82 10, 140 8.6 C 166 8, 186 6.8, 198 4.8 C 189 10.4, 168 14, 140 15 C 92 16.6, 42 18.8, 5 21.4 Q 0.5 21.2 2 18.5 Z"/></svg>')


def pen_strike(doc):
    """Replace the old double line under a heading with an animated pen stroke under its italic last word."""
    def fix(m):
        open_t, tag, inner, close_t = m.group(1), m.group(2), m.group(4), m.group(5)
        if "<em" not in inner:
            # wrap the last word of the visible text in <em>
            mm = re.search(r"([^\s<>]+)(\s*(?:</span>)?\s*)$", inner)
            if not mm:
                return m.group(0)
            inner = inner[:mm.start(1)] + "<em>" + mm.group(1) + "</em>" + mm.group(2)
        i = inner.rfind("<em")
        j = inner.rfind("</em>")
        inner = inner[:i] + '<em class="pen"' + inner[i + 3:j] + PEN_SVG + inner[j:]
        return open_t + inner + close_t
    return re.sub(r'(<(h1|h2)([^>]*)>)(.*?)(</\2>)\s*<span class="dbl[^"]*"></span>', fix, doc, flags=re.S)


def em_last(t):
    if "<" in t:
        return t
    if " " not in t:
        return f"<em>{t}</em>"
    a, b = t.rsplit(" ", 1)
    return f"{a} <em>{b}</em>"


def page_hero(r, folio, h1, lead, crumb_items, big=None, extra=""):
    bigs = f'<div class="ref-big" aria-hidden="true">{e(big)}</div>' if big else ""
    return f'''<section class="page-hero">
 {bigs}
 <div class="wrap">
  {crumbs(r, crumb_items)}
  <div class="folio rv">{folio}</div>
  <h1 class="h-line"><span>{em_last(h1)}</span></h1>
  <span class="dbl"></span>
  {f'<p class="lead rv rv-d2">{lead}</p>' if lead else ""}
  {extra}
 </div>
</section>'''


def lrows(r, ids):
    out = ""
    for k, i in enumerate(ids, 1):
        p = SV[i]
        out += f'''<li class="lrow"><a href="{r}services/{i}.html" data-n="{ref(IDX[i])}" data-title="{e(p["title"])}" data-short="{e(p["short"])}" data-groups="{e("|".join(g[0].split(" (")[0] for g in p["groups"]))}"><span class="ref">{k:02d}</span><span class="tt">{e(p["title"])}</span><span class="sm">{e(p["short"])}</span><span class="go" aria-hidden="true">↗</span></a></li>'''
    return out


def post_card(r, p, hidden_future=True):
    return f'''<a class="post-card" href="{r}insights/{p["slug"]}.html" data-pub="{p["date"].isoformat()}">
 <div class="post-cover"><span class="c">{e(p["cat"])}</span><span class="t">{e(p["cat"])}</span></div>
 <div class="post-body"><span class="meta"><span class="tag">{e(p["cat"])}</span>{p["date"].strftime("%-d %B %Y")}</span><h3>{e(p["title"])}</h3><p>{e(excerpt(p))}</p></div>
</a>'''


def options_html():
    return '<option value="">Not sure yet</option>' + "".join(f'<option value="{e(p["title"])}" data-id="{p["id"]}">{e(p["title"])}</option>' for p in PILLARS)


def enquiry_form(r):
    return f'''<form class="form" data-enquiry novalidate>
 <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required><div class="err">Please tell us your name.</div></div>
 <div class="field"><label for="f-company">Company <i>(optional)</i></label><input id="f-company" name="company" autocomplete="organization"></div>
 <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required><div class="err">Please enter a valid email.</div></div>
 <div class="field"><label for="f-phone">Phone / WhatsApp</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" placeholder="+971" required><div class="err">Please enter a phone number.</div></div>
 <div class="field full"><label for="f-service">Service of interest</label><select id="f-service" name="service">{options_html()}</select></div>
 <div class="field full"><label for="f-message">Your question</label><textarea id="f-message" name="message" required placeholder="Tell us about your business and what you need help with."></textarea><div class="err">Please add a short message.</div></div>
 <label class="check full"><input type="checkbox" name="consent" required><span>I agree to be contacted and to the <a href="{r}privacy.html">Privacy Policy</a>.</span></label>
 <div class="full btn-row"><button class="btn" type="submit">Send by email <span class="arr">↗</span></button><button class="btn btn--ghost" type="button" data-send-wa>{ICON_WA} Send on WhatsApp</button></div>
 <p class="full form-note">Both buttons open your own email or WhatsApp app with the message ready to send. We reply within one business day.</p>
</form>
<div class="form-ok" role="status"><h3>Thank you, we'll be in touch shortly</h3><p data-how></p><p class="muted">For anything urgent, message us on <a href="{WA_URL}" target="_blank" rel="noopener">WhatsApp</a>.</p></div>'''


# ================================================================== PAGES
def build_home():
    r = ""
    tabs, panels = "", ""
    for i, (g, sub, ids) in enumerate(GROUPS):
        sel = "true" if i == 0 else "false"
        tabs += f'<button class="tab" role="tab" id="t{i}" aria-controls="p{i}" aria-selected="{sel}" tabindex="{0 if i==0 else -1}">{e(g)}</button>'
        panels += f'<ul class="ledger-list list-anim" role="tabpanel" id="p{i}" aria-labelledby="t{i}"{"" if i==0 else " hidden"}>{lrows(r, sorted(ids, key=lambda x: IDX[x]))}</ul>'
    first = PILLARS[0]
    fchips = "".join(f"<span>{e(g[0].split(' (')[0])}</span>" for g in first["groups"])
    steps = "".join(f'<div class="step"><div class="no">{ref(n+1)}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for n, (t, d) in enumerate(STEPS))
    who = "".join(f'<div><b>{ref(n+1)}</b><p>{e(t)}</p></div>' for n, t in enumerate(WHO))
    posts = "".join(post_card(r, p) for p in POSTS_LIST)
    faqs = "".join(f'<details><summary>{e(q)}<span class="pm"></span></summary><div class="a"><p>{e(a)}</p><a class="link-arrow" href="{l}">Learn more <span>→</span></a></div></details>' for q, a, l in FAQ[:5])
    items = sum(len(g[1]) for p in PILLARS for g in p["groups"])
    zones = ["Dubai mainland", "DMCC", "IFZA", "Meydan", "DIFC", "ADGM", "JAFZA", "DAFZA", "Dubai South", "RAKEZ", "SPC", "SHAMS", "KEZAD", "twofour54", "Masdar", "Ajman", "Fujairah", "Umm Al Quwain", "RAK ICC", "Abu Dhabi mainland"]
    mq = "".join(f"<span>{e(z)}</span>" for z in zones) * 2
    chips = "".join(f'<a href="services/{i}.html">{e(t)}</a>' for i, t in [("accounting", "Accounting"), ("vat", "VAT"), ("corporate-tax", "Corporate tax"), ("business-setup", "Setup"), ("visas", "Visas"), ("international-tax", "Structuring")])
    many = ["A setup agent for the licence", "A bookkeeper who only sees the books", "A VAT agent working from last quarter's numbers", "A tax consultant brought in at year-end", "A bank relationship manager chasing documents", "A lawyer you call once a year"]
    ours = ["One adviser who sees licence, books, tax and structure together", "A written scope and fixed fee before work starts", "A compliance calendar, so no deadline is missed", "Licensed partners for audit and legal work, coordinated by us", "A reply within one business day, on WhatsApp, email or phone"]
    many_li = "".join(f"<li><i>✕</i>{e(x)}</li>" for x in many)
    ours_li = "".join(f"<li><i>✓</i>{e(x)}</li>" for x in ours)
    main = f'''
<section class="hero">
 <svg class="rings" viewBox="0 0 900 900" aria-hidden="true"><circle cx="450" cy="450" r="440"/><circle cx="450" cy="450" r="350"/><circle cx="450" cy="450" r="260" stroke-dasharray="4 10"/></svg>
 <div class="wrap hero-grid">
  <div>
   <h1><span class="h-line"><span>Every business question,</span></span><span class="h-line"><span>one trusted <em class="pen">adviser.{PEN_SVG}</em></span></span></h1>
   <p class="lead rv rv-d2">Company setup, accounting, VAT, corporate tax, structuring and compliance in the UAE, handled under one roof from DIFC, Dubai.</p>
   <div class="btn-row rv rv-d3"><a class="btn btn--paper" href="services.html">Explore our services <span class="arr">↗</span></a><a class="btn btn--glass" href="{WA_URL}" target="_blank" rel="noopener">{ICON_WA} Chat on WhatsApp</a></div>
  </div>
  <div class="arch-wrap rv rv-d2">
   <div class="arch">
    <div class="arch-art" aria-hidden="true">
     <div class="big">16<small>service areas, one roof</small></div>
     <ul class="arch-rows">
      <li><i class="ok">✓</i><span>VAT return</span><b>Filed</b></li>
      <li><i class="ok">✓</i><span>Corporate tax</span><b>On track</b></li>
      <li><i class="dot"></i><span>E-invoicing</span><b>Ready by Jul 2027</b></li>
     </ul>
     <svg class="arch-line" viewBox="0 0 400 260" preserveAspectRatio="none"><defs><linearGradient id="ag" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A9D8DA" stop-opacity=".35"/><stop offset="1" stop-color="#A9D8DA" stop-opacity="0"/></linearGradient></defs><path class="ga" d="M0 230 C70 225 110 200 160 170 S250 150 290 110 S360 40 400 20 L400 260 L0 260Z"/><path class="gl" d="M0 230 C70 225 110 200 160 170 S250 150 290 110 S360 40 400 20"/></svg>
    </div>
   </div>
   <div class="glass hero-card"><div class="t"><span>One adviser around you</span><span>16</span></div><h3>Setup, books, tax and structure, connected.</h3><div class="chips">{chips}</div></div>
   <a class="hero-next" href="deadlines.html" data-countdown="next"><span class="t">Next UAE deadline</span><span class="nx" data-cd-label>See the compliance calendar</span><span class="cd"><span><b style="display:inline;font-size:15px;margin:0">–</b> days to go</span><span>→</span></span></a>
  </div>
 </div>
</section>

<section class="marquee-sec">
 <div class="wrap">
  <div class="section-head" style="margin-bottom:34px"><div><div class="folio rv">Wherever you set up</div><h2 class="rv">Mainland, free zone or <em>offshore.</em></h2></div><p class="rv">We compare jurisdictions on cost, activity, visas, tax and banking, then handle every step for you, across every emirate.</p></div>
 </div>
 <div class="marquee" aria-label="Jurisdictions and free zones we work with"><div class="marquee-track">{mq}</div></div>
</section>

<section class="section" id="why">
 <div class="wrap">
  <div class="section-head"><div><div class="folio rv">Why one adviser</div><h2 class="rv">Six advisers who never speak. Or one who sees it <em>all.</em></h2></div><p class="rv">Things fall between the gaps: a licence activity that triggers VAT, a free zone structure that loses its tax status, a bank account delayed for a missing document.</p></div>
  <div class="compare-cards stagger">
   <div class="cmp"><h3>The usual way</h3><ul>{many_li}</ul></div>
   <div class="cmp cmp--ours"><h3>The Noeta way</h3><ul>{ours_li}</ul></div>
  </div>
 </div>
</section>

<section class="section--tight" style="padding-top:0">
 <div class="wrap">
  <div class="counters stagger">
   <div class="counter"><div class="n" data-count="16">16</div><div class="l">service areas, from first licence to final filing</div></div>
   <div class="counter"><div class="n" data-count="{items}">{items}</div><div class="l">items in our written scope of services</div></div>
   <div class="counter"><div class="n" data-count="5">5</div><div class="l">jurisdictions: mainland, free zone, DIFC, ADGM, offshore</div></div>
   <div class="counter"><div class="n" data-count="30">30</div><div class="l">minute free first consultation, no obligation</div></div>
  </div>
 </div>
</section>

<section class="section" id="services">
 <div class="wrap">
  <div class="section-head"><div><div class="folio rv">What we do</div><h2 class="rv">The right expertise for every <em>stage.</em></h2></div><p class="rv">From your first licence to your last filing: start, run, grow, protect and, when the time comes, change or exit.</p></div>
  <div class="svc-board">
   <div>
    <div class="tabs" role="tablist" aria-label="Service groups">{tabs}</div>
    {panels}
    <div class="btn-row" style="margin-top:32px"><a class="btn" href="services.html">See all 16 service areas <span class="arr">↗</span></a><a class="link-arrow" href="assets/docs/Noeta-Scope-of-Services.pdf" download>Download the full scope (PDF) <span>↓</span></a></div>
   </div>
   <aside class="svc-panel" data-svc-panel aria-live="polite">
    <span class="tagp" data-p-tag>{ref(1)} · {e(SHORT[first["id"]])}</span>
    <div class="num" data-p-num>{ref(1)}</div>
    <h3 data-p-title>{e(first["title"])}</h3>
    <p data-p-short>{e(first["short"])}</p>
    <div class="chips" data-p-chips>{fchips}</div>
    <a class="btn btn--paper btn--sm" data-p-link href="services/{first["id"]}.html" style="align-self:flex-start">Explore <span class="arr">↗</span></a>
   </aside>
  </div>
 </div>
</section>

<section class="section dark" id="process">
 <div class="wrap">
  <div class="section-head"><div><div class="folio rv">How we work</div><h2 class="rv">From question to clear <em>action.</em></h2></div><p class="rv" style="color:rgba(255,255,255,.74)">A written scope and fixed fee before any work starts. Then we do the work, and keep you ahead of every date.</p></div>
  <div class="steps"><span class="bar"></span>{steps}</div>
 </div>
</section>

<section class="section" id="deadlines">
 <div class="wrap">
  <div class="sheet">
   <div class="dl-grid">
    <div>
     <div class="folio rv">Deadlines</div>
     <h2 class="rv">The dates that matter, before they <em>matter.</em></h2>
     <p class="rv">UAE e-invoicing arrives in 2027. Businesses under AED 50 million revenue must appoint an Accredited Service Provider by <b>31 March 2027</b> and go live on <b>1 July 2027</b>.</p>
     <div class="cd-card rv"><div class="countdown" data-countdown="2027-03-31" aria-label="Countdown to 31 March 2027"><div><b>–</b><span>Days</span></div><div><b>–</b><span>Hours</span></div><div><b>–</b><span>Minutes</span></div></div><p class="cd-label">until the e-invoicing provider deadline</p></div>
     <div class="btn-row rv"><a class="btn" href="services/e-invoicing.html">Get e-invoicing ready <span class="arr">↗</span></a><a class="btn btn--ghost" href="deadlines.html">Full calendar</a></div>
    </div>
    <div class="rv rv-d2"><div class="folio">Coming up next</div><ul class="dl-list" data-deadlines data-limit="5" data-compact></ul></div>
   </div>
  </div>
 </div>
</section>

<section class="section" id="who" style="padding-top:0">
 <div class="wrap">
  <div class="section-head"><div><div class="folio rv">Who we work with</div><h2 class="rv">Built for owners who want straight <em>answers.</em></h2></div></div>
  <div class="who stagger">{who}</div>
 </div>
</section>

<section class="section" id="insights" style="padding-top:0">
 <div class="wrap">
  <div class="section-head"><div><div class="folio rv">Insights</div><h2 class="rv">Perspectives on UAE tax and <em>business.</em></h2></div><a class="btn btn--ghost rv" href="insights.html">All insights <span class="arr">↗</span></a></div>
  <div class="grid-3" data-latest="3">{posts}</div>
 </div>
</section>

<section class="section" id="faq" style="padding-top:0">
 <div class="wrap split">
  <div><div class="folio rv">FAQ</div><h2 class="rv">Questions, <em>answered.</em></h2><p class="rv">Can't find yours? <a href="contact.html">Ask us directly</a>.</p><a class="btn btn--ghost rv" href="faq.html">All questions <span class="arr">↗</span></a></div>
  <div class="faq rv">{faqs}</div>
 </div>
</section>
'''
    schema = {"@context": "https://schema.org", "@type": ["ProfessionalService", "AccountingService"], "name": "Noeta Advisory",
              "slogan": TAGLINE, "telephone": PHONE_TEL, "email": EMAIL,
              "address": {"@type": "PostalAddress", "addressLocality": "DIFC, Dubai", "addressCountry": "AE"},
              "areaServed": "United Arab Emirates", "url": "https://noeta.ae/"}
    page("index.html", "Noeta Advisory | Accounting, Tax & Business Setup in the UAE",
         "One adviser for every business question in the UAE: company setup, accounting, VAT, corporate tax, structuring and compliance. Book a free consultation.",
         main, active="home", schema=schema, scripts_data=True)


def build_services_index():
    r = ""
    cards = ""
    for p in PILLARS:
        key = (p["title"] + " " + p["short"] + " " + " ".join(g[0] + " " + " ".join(g[1]) for g in p["groups"])).lower()
        cards += f'''<a class="card" href="services/{p["id"]}.html" data-svc-card="{e(key)}"><span class="ref"><span>No. {ref(IDX[p["id"]])}</span><span>{sum(len(g[1]) for g in p["groups"])} items</span></span><h3>{e(p["title"])}</h3><p>{e(p["short"])}</p><span class="more">Learn more <span>↗</span></span><span class="cardline"></span></a>'''
    nd = "".join(f"<li>{e(x)}</li>" for x in NOT_DIRECT)
    extra = '''<div class="rv rv-d3" style="margin-top:28px;max-width:520px"><div class="field"><label for="svc-q">Search our scope</label><input id="svc-q" type="search" placeholder="e.g. golden visa, VAT refund, foundation, payroll" data-svc-filter></div></div>'''
    main = page_hero(r, "Services <b>16 areas</b>", "Everything your business needs, under one roof",
                     "From your first licence to your last filing, we cover every stage of a UAE business: start, run, grow, protect and, when the time comes, change or exit.",
                     [("Services", None)], extra=extra) + f'''
<section class="section">
 <div class="wrap">
  <div class="grid-3 stagger">{cards}</div>
  <p data-svc-empty hidden class="lead">Nothing matched. <a href="contact.html">Ask us directly</a>: if it's a UAE business question, we can probably help.</p>
 </div>
</section>
<section class="section section--white">
 <div class="wrap split">
  <div><div class="folio rv">Partners <b>Licensed work</b></div><h2 class="rv">Where the law needs a licence, we bring the partner</h2><span class="dbl"></span></div>
  <div><p class="lead rv">Some services must, by law, be delivered by licensed professionals. We work with trusted UAE-licensed partners for these, and we remain your single point of contact throughout.</p>
  <div class="article rv"><ul>{nd}</ul></div>
  <a class="link-arrow rv" href="assets/docs/Noeta-Scope-of-Services.pdf" download>Download the full scope of services (PDF) <span>↓</span></a></div>
 </div>
</section>'''
    page("services.html", "Our Services | Noeta Advisory UAE",
         "Business setup, accounting, VAT, corporate tax, transfer pricing, structuring, compliance and due diligence in the UAE.", main, active="services")


def build_service(p, n):
    r = "../"
    i = p["id"]
    groups = ""
    for gi, (gt, items) in enumerate(p["groups"]):
        lis = "".join(f"<li>{e(x)}</li>" for x in items)
        groups += f'<details{" open" if gi < 2 else ""}><summary><span class="i">{ref(n)}.{gi+1}</span><h3>{e(gt)}</h3><span class="pm" aria-hidden="true"></span></summary><ul>{lis}</ul></details>'
    rel = RELATED.get(i, [])
    rel_html = "".join(f'<a class="card" href="{x}.html"><span class="ref"><span>No. {ref(IDX[x])}</span></span><h3>{e(SV[x]["title"])}</h3><p>{e(SV[x]["short"])}</p><span class="more">Learn more <span>↗</span></span><span class="cardline"></span></a>' for x in rel[:3])
    posts = [q for q in POSTS_LIST if q["svc"] == i][:3]
    posts_html = "".join(f'<li data-pub="{q["date"].isoformat()}"><a href="../insights/{q["slug"]}.html"><span>{e(q["title"])}</span><span class="d">{q["date"].strftime("%-d %b")}</span></a></li>' for q in posts)
    has_dl = any(d["service"] == i for d in DEADLINES)
    dl_box = f'''<div class="aside-box"><h4>Upcoming deadlines</h4><ul class="dl-list" data-deadlines data-area="{i}" data-limit="3" data-compact></ul><p style="margin-top:14px"><a class="link-arrow" href="../deadlines.html">Full calendar <span>→</span></a></p></div>''' if has_dl else ""
    posts_box = f'<div class="aside-box"><h4>Related insights</h4><ul class="mini-list">{posts_html}</ul></div>' if posts else ""
    fee = ""
    if i == "accounting":
        fee = '<div class="aside-box"><h4>Guide fee</h4><p><span class="serif" style="font-size:1.6rem;color:var(--green)">From AED 3,600</span> a year for up to 360 invoices, including monthly bookkeeping, bank reconciliations and MIS reports. Excludes VAT. Every engagement is confirmed in a written proposal.</p></div>'
    extra_note = ""
    if i == "legal-support":
        extra_note = '<p class="note rv">We are not a law firm. Legal advice and representation are provided by independent UAE-licensed legal partners; we coordinate the work and stay your single point of contact.</p>'
    if i == "business-setup":
        extra_note = '<p class="rv"><a class="link-arrow" href="../business-setup.html">Compare mainland, free zone, DIFC, ADGM and offshore <span>→</span></a></p>'
    prev_p = PILLARS[(n - 2) % len(PILLARS)]
    next_p = PILLARS[n % len(PILLARS)]
    wa_t = f"Hello Noeta Advisory, I would like a free consultation about {p['title']}."
    main = page_hero(r, f'Service No. {ref(n)} <b>{e(SHORT[i])}</b>', e(p["title"]), e(p["intro"]),
                     [("Services", "../services.html"), (p["title"], None)], big=ref(n),
                     extra=f'<div class="btn-row rv rv-d3" style="margin-top:28px"><a class="btn" href="../book.html?service={e(p["title"])}">Book a free consultation <span class="arr">↗</span></a><a class="btn btn--ghost" href="{wa_link(wa_t)}" target="_blank" rel="noopener">{ICON_WA} Ask on WhatsApp</a></div>') + f'''
<section class="section">
 <div class="wrap svc-layout">
  <div>
   <div class="folio rv">What we cover <b>{sum(len(g[1]) for g in p["groups"])} items</b></div>
   {extra_note}
   <div class="scope rv">{groups}</div>
  </div>
  <aside class="sticky">
   <div class="aside-box rv"><h4>Who it is for</h4><p>{e(p["who"])}</p><h4>What you receive</h4><p>{e(p["deliverables"])}</p></div>
   {fee}
   <div class="aside-box aside-green rv"><h4>Free consultation</h4><p>Talk to us about {e(p["title"].split(" (")[0].lower() if not p["title"].startswith(("VAT","E-")) else p["title"].split(" (")[0])}. 30 minutes, no obligation.</p>
    <a class="btn btn--paper" href="../book.html?service={e(p["title"])}">Book a free consultation</a><a class="btn btn--line" href="{wa_link(wa_t)}" target="_blank" rel="noopener">{ICON_WA} WhatsApp us</a></div>
   {dl_box}
   {posts_box}
   <div class="aside-box"><h4>Documents</h4><ul class="mini-list"><li><a href="../assets/docs/Noeta-Scope-of-Services.pdf" download><span>Scope of services</span><span class="d">PDF ↓</span></a></li><li><a href="../assets/docs/Noeta-Corporate-Profile.pdf" download><span>Company profile</span><span class="d">PDF ↓</span></a></li></ul></div>
  </aside>
 </div>
</section>
<section class="section section--white">
 <div class="wrap">
  <div class="section-head"><div><div class="folio rv">Related <b>Often handled together</b></div><h2 class="rv">Clients who need this also ask about</h2></div></div>
  <div class="grid-3 stagger">{rel_html}</div>
  <div class="pager" style="margin-top:56px"><a href="{prev_p["id"]}.html"><small>← Previous · No. {ref(IDX[prev_p["id"]])}</small><span>{e(prev_p["title"])}</span></a><a href="{next_p["id"]}.html"><small>Next · No. {ref(IDX[next_p["id"]])} →</small><span>{e(next_p["title"])}</span></a></div>
 </div>
</section>'''
    short_t = p["title"].split(" (")[0]
    page(f"services/{i}.html", f"{short_t} UAE | Noeta Advisory",
         f"{p['short']} Book a free consultation with Noeta Advisory.", main, active="services",
         cta_kw=dict(heading=f"Talk to us about {short_t.lower() if not short_t.startswith(('VAT','E-')) else short_t}.",
                     text="Book a free consultation or message us on WhatsApp. We reply within one business day.", wa_text=wa_t),
         scripts_data=True)


def build_setup():
    r = ""
    blocks = ""
    for k, n, s, h, body, use in JURISDICTIONS:
        blocks += f'''<div class="jur-block" id="{k}"><div class="k rv">{e(n)}</div><div class="rv"><h2 style="font-size:clamp(1.6rem,2.6vw,2.2rem)">{e(h)}</h2><p class="lead">{e(body)}</p>
        <div class="btn-row"><a class="btn btn--sm" href="book.html?service=Business%20Setup%20%26%20Incorporation">Compare options with us <span class="arr">↗</span></a><a class="link-arrow" href="{wa_link(f"Hello Noeta Advisory, I am interested in a {n} company setup.")}" target="_blank" rel="noopener">Ask on WhatsApp <span>→</span></a></div></div></div>'''
    rows = "".join(f'<tr><th scope="row">{e(n)}</th><td>{e(use)}</td></tr>' for k, n, s, h, body, use in JURISDICTIONS)
    jur = "".join(f'<a href="#{k}"><b>{e(n)}</b><span>{e(s)}</span></a>' for k, n, s, *_ in JURISDICTIONS)
    steps = [("Days 1 to 15", ["Choose mainland or free zone, and your activity", "Reserve your trade name and get initial approval", "Sign the office or flexi-desk agreement"]),
             ("Days 15 to 45", ["Licence issued; apply for establishment card", "Investor or employee visa: entry permit, medical, Emirates ID", "Prepare the bank file: business profile, source of funds, contracts"]),
             ("Days 45 to 90", ["Corporate bank account opened", "Register for corporate tax", "Register for VAT if you will pass AED 375,000 in sales", "Start monthly bookkeeping from your first invoice", "Pick an e-invoicing provider, ready for 2027"])]
    road = "".join(f'<div class="step"><div class="no">{n+1}</div><h3>{e(t)}</h3><div class="article"><ul>{"".join(f"<li>{e(x)}</li>" for x in items)}</ul></div></div>' for n, (t, items) in enumerate(steps))
    rp = find_post("first 90 days")
    main = page_hero(r, "Business setup <b>5 jurisdictions</b>", "Set up in the right place, the first time",
                     "Mainland, free zone, DIFC, ADGM or offshore: we compare jurisdictions on cost, activity, visas, tax and banking, then handle every step of the formation for you.",
                     [("Business Setup", None)], extra=f'<div class="jur rv rv-d3" style="margin-top:36px">{jur}</div>') + f'''
<section class="section">
 <div class="wrap">
  <div class="section-head"><div><div class="folio rv">At a glance <b>Typical use</b></div><h2 class="rv">Which jurisdiction fits?</h2></div><p class="rv">It depends on where your customers are, the activity, the number of visas you need and your tax position. We compare the options side by side in the free consultation.</p></div>
  <div class="table-scroll rv"><table class="compare"><thead><tr><th>Jurisdiction</th><th>Typically chosen for</th></tr></thead><tbody>{rows}</tbody></table></div>
  <div style="margin-top:24px">{blocks}</div>
 </div>
</section>
<section class="section section--white">
 <div class="wrap">
  <div class="section-head"><div><div class="folio rv">Roadmap <b>First 90 days</b></div><h2 class="rv">Your first 90 days in the UAE, in order</h2></div><p class="rv">The order you do things in decides how fast you start trading. {f'<a href="insights/{rp["slug"]}.html">Read the full note</a>.' if rp else ""}</p></div>
  <div class="light-steps"><div class="steps steps-3"><span class="bar"></span>{road}</div></div>
  <div class="section-head" style="margin-top:96px"><div><div class="folio rv">Services <b>Setup</b></div><h2 class="rv">What we handle for <em>you</em></h2></div><p class="rv">Formation, bank account and visas, run as one project with one point of contact.</p></div>
  <div class="grid-3 stagger">
   <a class="card" href="services/business-setup.html"><span class="ref"><span>No. 01</span></span><h3>Business Setup &amp; Incorporation</h3><p>The full scope: pre-incorporation advice to establishment card.</p><span class="more">Learn more <span>↗</span></span><span class="cardline"></span></a>
   <a class="card" href="services/banking.html"><span class="ref"><span>No. {ref(IDX["banking"])}</span></span><h3>Bank Account Opening</h3><p>{e(SV["banking"]["short"])}</p><span class="more">Learn more <span>↗</span></span><span class="cardline"></span></a>
   <a class="card" href="services/visas.html"><span class="ref"><span>No. {ref(IDX["visas"])}</span></span><h3>Visa &amp; Immigration</h3><p>{e(SV["visas"]["short"])}</p><span class="more">Learn more <span>↗</span></span><span class="cardline"></span></a>
  </div>
 </div>
</section>'''
    page("business-setup.html", "Business Setup in the UAE: Mainland, Free Zone, DIFC, ADGM, Offshore | Noeta Advisory",
         "Compare mainland, free zone, DIFC, ADGM and offshore company setup in the UAE. Book a free consultation with Noeta Advisory.",
         main, active="setup", cta_kw=dict(heading="Not sure which jurisdiction is right?", text="Book a free consultation and we will compare them for you."))


def build_packages():
    r = ""
    cards = ""
    for n, (t, d) in enumerate(PACKAGES):
        links = "".join(f'<a href="services/{x}.html">{e(SHORT[x])}</a>' for x in PACKAGE_LINKS.get(t, []))
        from_line = '<div class="from">Bookkeeping alone from <b>AED 3,600</b> a year (up to 360 invoices, incl. MIS reports, excl. VAT)</div>' if t == "Monthly Compliance Retainer" else '<div class="from">Fixed fee, agreed in a written proposal</div>'
        cards += f'''<div class="pkg"><span class="ref">Package {ref(n+1)}</span><h3>{e(t)}</h3><p>{e(d)}</p><div class="links">{links}</div>
        <div class="btn-row" style="margin-bottom:18px"><a class="btn btn--sm btn--ghost" href="{wa_link(f"Hello Noeta Advisory, please send me a proposal for the {t} package.")}" target="_blank" rel="noopener">Request a proposal <span class="arr">↗</span></a></div>{from_line}</div>'''
    main = page_hero(r, "Packages <b>Fixed fees</b>", "Packages that fit how you work",
                     "Standard packages for new businesses, monthly compliance, holding structures, tax health checks, e-invoicing and company closure.",
                     [("Packages", None)]) + f'''
<section class="section">
 <div class="wrap">
  <div class="grid-3 stagger">{cards}</div>
  <p class="note rv" style="margin-top:44px;max-width:70ch">Every package is tailored. Tell us about your business and we will send a written proposal with a fixed fee. Government and third-party fees are passed on at cost.</p>
 </div>
</section>'''
    page("packages.html", "Service Packages | Noeta Advisory",
         "Standard packages for new businesses, monthly compliance, holding structures, tax health checks, e-invoicing and company closure.",
         main, active="packages", cta_kw=dict(heading="Request a proposal", text="Tell us what you need and we will reply with a written scope and fixed fee, usually within one business day."))


def build_deadlines():
    r = ""
    roll = "".join(f'<tr><th scope="row"><a href="services/{s}.html">{e(a)}</a></th><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c, s in ROLLING)
    main = page_hero(r, "Calendar <b>2026–2027</b>", "UAE tax and compliance calendar",
                     "The dates that matter for UAE businesses. Miss one and penalties follow. Message us if you are unsure which apply to you.",
                     [("Deadlines", None)]) + f'''
<section class="section section--tight">
 <div class="wrap">
  <div class="feature-deadline rv">
   <div><div class="folio">E-invoicing <b>Phase 2</b></div><div class="when">31 March 2027</div><p>Businesses under AED 50 million revenue must appoint an Accredited Service Provider.</p><p class="left" data-daysto="2027-03-31"></p><a class="link-arrow" href="services/e-invoicing.html">Get ready with us <span>→</span></a></div>
   <div><div class="folio">E-invoicing <b>Go-live</b></div><div class="when">1 July 2027</div><p>E-invoicing goes live for businesses with revenue under AED 50 million.</p><p class="left" data-daysto="2027-07-01"></p><a class="link-arrow" href="{f'insights/{find_post("6-step plan")["slug"]}.html' if find_post("6-step plan") else 'services/e-invoicing.html'}">Read the 6-step plan <span>→</span></a></div>
  </div>
 </div>
</section>
<section class="section" style="padding-top:20px">
 <div class="wrap">
  <div class="folio rv">Filter <b>by area</b></div>
  <div class="filters" data-filters></div>
  <div data-calendar><noscript><p>Turn on JavaScript to see the calendar, or <a href="contact.html">ask us</a> for a copy.</p></noscript></div>
  <p class="form-note" style="margin-top:28px">Dates are based on Federal Tax Authority and Ministry of Finance publications and reputable industry guidance as of December 2026. Rules change: confirm the date for your own tax period, or ask us. Use “Add to calendar” to get a reminder seven days before.</p>
 </div>
</section>
<section class="section section--white">
 <div class="wrap">
  <div class="section-head"><div><div class="folio rv">Rolling <b>Every year</b></div><h2 class="rv">Obligations that repeat</h2></div></div>
  <div class="table-scroll rv"><table class="compare"><thead><tr><th>Obligation</th><th>When</th><th>Notes</th></tr></thead><tbody>{roll}</tbody></table></div>
 </div>
</section>'''
    page("deadlines.html", "UAE Tax Deadlines 2027 | VAT, Corporate Tax, E-Invoicing | Noeta Advisory",
         "Key UAE tax and compliance deadlines for VAT, corporate tax, e-invoicing and licences, kept up to date by Noeta Advisory.",
         main, active="deadlines", scripts_data=True,
         cta_kw=dict(heading="Not sure which dates apply to you?", text="Send us your licence and year-end, and we will build your own compliance calendar in the free consultation."))


def build_insights():
    r = ""
    cats = []
    for p in POSTS_LIST:
        if p["cat"] not in cats:
            cats.append(p["cat"])
    chips = '<button class="chip" type="button" aria-pressed="true" data-cat="All">All</button>' + "".join(f'<button class="chip" type="button" aria-pressed="false" data-cat="{e(c)}">{e(c)}</button>' for c in cats)
    cards = "".join(post_card(r, p).replace('<a class="post-card"', f'<a class="post-card" data-cat="{e(p["cat"])}"') for p in POSTS_LIST)
    main = page_hero(r, "Insights <b>Notes from the ledger</b>", "Practical notes on UAE tax and business",
                     "Short, plain-language notes on what each rule means for your business and what to do about it.", [("Insights", None)]) + f'''
<section class="section">
 <div class="wrap">
  <div class="filters" data-insight-filters>{chips}</div>
  <div class="grid-3" data-insights>{cards}</div>
 </div>
</section>'''
    page("insights.html", "Insights | UAE Tax, Accounting & Business Setup Notes | Noeta Advisory",
         "Plain-language notes on UAE VAT, corporate tax, e-invoicing, accounting and business setup from Noeta Advisory.", main, active="insights")
    for idx, p in enumerate(POSTS_LIST):
        rr = "../"
        svc = SV[p["svc"]]
        others = [q for q in POSTS_LIST if q is not p and q["cat"] == p["cat"]][:2] or [q for q in POSTS_LIST if q is not p][:2]
        more = "".join(post_card(rr, q) for q in others)
        art = f'''<section class="page-hero"><div class="wrap">
  {crumbs(rr, [("Insights", "../insights.html"), (p["title"], None)])}
  <div class="folio rv">{e(p["cat"])} <b>{p["date"].strftime("%-d %B %Y")}</b></div>
  <h1 class="rv" style="max-width:24ch;font-size:clamp(2rem,4vw,3.2rem)">{e(p["title"])}</h1><span class="dbl"></span>
  <div class="article-meta rv"><span class="tag">{e(p["cat"])}</span><span>Noeta Advisory</span><span>·</span><span>{max(1, round(sum(len(l.split()) for l in p["body"]) / 220))} min read</span></div>
 </div></section>
<section class="section"><div class="wrap svc-layout">
 <article class="article rv">{body_html(p["body"])}
  <p class="note" style="margin-top:2em">This note is general information as at {p["date"].strftime("%-d %B %Y")}, not advice for your specific situation. UAE rules change often; ask us before acting.</p>
 </article>
 <aside class="sticky">
  <div class="aside-box aside-green"><h4>Free consultation</h4><p>Questions about this? The first 30-minute consultation is free.</p><a class="btn btn--paper" href="../book.html?service={e(svc["title"])}">Book a free consultation</a><a class="btn btn--line" href="{wa_link("Hello Noeta Advisory, I read your note: " + p["title"])}" target="_blank" rel="noopener">{ICON_WA} WhatsApp us</a></div>
  <div class="aside-box"><h4>Related service</h4><ul class="mini-list"><li><a href="../services/{svc["id"]}.html"><span>{e(svc["title"])}</span><span class="d">No. {ref(IDX[svc["id"]])} →</span></a></li><li><a href="../deadlines.html"><span>UAE tax &amp; compliance calendar</span><span class="d">→</span></a></li></ul></div>
 </aside>
</div></section>
<section class="section section--white"><div class="wrap"><div class="section-head"><div><div class="folio">More <b>{e(p["cat"])}</b></div><h2>Keep reading</h2></div><a class="link-arrow" href="../insights.html">All insights <span>→</span></a></div><div class="grid-2">{more}</div></div></section>'''
        schema = {"@context": "https://schema.org", "@type": "Article", "headline": p["title"], "datePublished": p["date"].isoformat(),
                  "author": {"@type": "Organization", "name": "Noeta Advisory"}, "publisher": {"@type": "Organization", "name": "Noeta Advisory"}}
        page(f"insights/{p['slug']}.html", f"{p['title']} | Noeta Advisory", excerpt(p, 155), art, active="insights", schema=schema)


def build_about():
    r = ""
    appr = "".join(f'<div class="card"><span class="ref"><span>{ref(n+1)}</span></span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for n, (t, d) in enumerate(APPROACH))
    nd = "".join(f"<li>{e(x)}</li>" for x in NOT_DIRECT)
    main = page_hero(r, "About <b>Noeta Advisory</b>", "Clear advice. One point of contact.",
                     "Noeta Advisory is an advisory firm based in DIFC, Dubai. We were set up for business owners who want straight answers and one adviser who sees the whole picture: the licence, the books, the tax position and the structure behind it.",
                     [("About", None)]) + f'''
<section class="section section--white">
 <div class="wrap split">
  <div><div class="folio rv">The name <b>noesis</b></div><h2 class="rv">Insight, understanding</h2><span class="dbl"></span></div>
  <div><p class="big-quote rv">The name comes from the Greek <em class="serif-it">noesis</em>, meaning insight or understanding. That is what we aim to give every client: an understanding of where their business stands and what to do next.</p></div>
 </div>
</section>
<section class="section">
 <div class="wrap">
  <div class="section-head"><div><div class="folio rv">Our approach <b>Five principles</b></div><h2 class="rv">How we work with you</h2></div></div>
  <div class="grid-3 stagger">{appr}<div class="card" style="background:var(--green);color:var(--paper);border-color:var(--green)"><span class="ref" style="color:#A9C2B6"><span>Download</span></span><h3 style="color:var(--paper)">Our company profile</h3><p style="color:#CFE0D7">Services, approach and how to engage us, in one PDF.</p><a class="btn btn--paper btn--sm" style="margin-top:auto;align-self:flex-start" href="assets/docs/Noeta-Corporate-Profile.pdf" download>Download PDF ↓</a></div></div>
 </div>
</section>
<section class="section section--white">
 <div class="wrap split">
  <div><div class="folio rv">Our partner network <b>Licensed</b></div><h2 class="rv">One contact, with licensed partners where the law requires</h2><span class="dbl"></span></div>
  <div><p class="lead rv">Some services must, by law, be delivered by licensed professionals. For statutory audit, legal representation, and regulated financial services, we work with trusted UAE-licensed partners, and we remain your single point of contact throughout.</p>
  <div class="article rv"><ul>{nd}</ul></div>
  <div class="btn-row rv"><a class="btn" href="assets/docs/Noeta-Corporate-Profile.pdf" download>Download our company profile (PDF) ↓</a><a class="btn btn--ghost" href="book.html">Book a free consultation <span class="arr">↗</span></a></div></div>
 </div>
</section>'''
    page("about.html", "About Noeta Advisory | UAE Advisory Firm in DIFC, Dubai",
         "Noeta Advisory brings company setup, accounting, tax, structuring and compliance under one roof for UAE businesses and families.", main, active="about")


def build_faq():
    r = ""
    faqs = "".join(f'<details><summary>{e(q)}<span class="pm"></span></summary><div class="a"><p>{e(a)}</p><a class="link-arrow" href="{l}">Learn more <span>→</span></a></div></details>' for q, a, l in FAQ)
    main = page_hero(r, "FAQ <b>Common questions</b>", "Frequently asked questions",
                     "Answers to common questions on UAE company setup, VAT, corporate tax, bookkeeping and working with us.", [("FAQ", None)]) + f'''
<section class="section"><div class="wrap split"><div><p class="rv muted">Can't find your question? <a href="contact.html">Ask us directly</a> or <a href="{WA_URL}" target="_blank" rel="noopener">message us on WhatsApp</a>.</p></div><div class="faq rv">{faqs}</div></div></section>'''
    schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a, _ in FAQ]}
    page("faq.html", "Frequently Asked Questions | Noeta Advisory",
         "Answers to common questions on UAE company setup, VAT, corporate tax, bookkeeping and working with Noeta Advisory.", main, active="faq", schema=schema)


def contact_lines():
    return f'''<ul class="contact-lines">
 <li><small>Phone &amp; WhatsApp</small><span><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a><br><a class="link-arrow" style="font-size:.9rem" href="{WA_URL}" target="_blank" rel="noopener">Chat on WhatsApp <span>↗</span></a></span></li>
 <li><small>Email</small><span><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
 <li><small>Office</small><span class="serif" style="font-size:1.2rem">{e(ADDRESS)}<br><a class="link-arrow" style="font-family:var(--sans);font-size:.9rem" href="https://www.google.com/maps/search/?api=1&query=DIFC%2C%20Dubai" target="_blank" rel="noopener">Open in Google Maps <span>→</span></a></span></li>
 <li><small>Hours</small><span>{e(HOURS)}</span></li>
</ul>'''


def build_contact():
    r = ""
    main = page_hero(r, "Contact <b>We reply within one business day</b>", "Let's talk about your business",
                     "Send us a message, chat on WhatsApp or book a call. We reply within one business day.", [("Contact", None)]) + f'''
<section class="section">
 <div class="wrap split--even split">
  <div class="rv">{contact_lines()}
   <div class="aside-box" style="margin-top:32px"><h4>Company profile</h4><p>Our services and how we work, in one PDF.</p><a class="btn btn--ghost btn--sm" href="assets/docs/Noeta-Corporate-Profile.pdf" download>Download PDF ↓</a></div></div>
  <div class="rv rv-d2" id="form"><div class="folio">Send a message <b>Free consultation</b></div>{enquiry_form(r)}</div>
 </div>
</section>'''
    page("contact.html", "Contact Noeta Advisory | DIFC, Dubai",
         "Call or WhatsApp +971 55 876 3398, email info@noeta.ae, or book a free consultation with Noeta Advisory.", main, active="contact", cta=False)


def build_book():
    r = ""
    main = page_hero(r, "Free consultation <b>30 minutes</b>", "Book your free 30-minute consultation",
                     "Choose how you'd like to talk. We will call you on WhatsApp or by phone, or send a video link. Bring your questions; no preparation needed.", [("Book a consultation", None)]) + f'''
<section class="section">
 <div class="wrap">
  <div class="grid-3 stagger">
   <a class="card" href="{WA_URL}" target="_blank" rel="noopener"><span class="ref"><span>Fastest</span></span><h3>WhatsApp us</h3><p>Message {PHONE_DISPLAY} with a good time to talk. We answer seven days a week.</p><span class="more">Open WhatsApp <span>↗</span></span><span class="cardline"></span></a>
   <a class="card" href="tel:{PHONE_TEL}"><span class="ref"><span>Direct</span></span><h3>Call us</h3><p>{PHONE_DISPLAY}, Monday to Friday, 9:00 am to 6:00 pm (Dubai time).</p><span class="more">Call now <span>↗</span></span><span class="cardline"></span></a>
   <a class="card" href="#form"><span class="ref"><span>Written</span></span><h3>Send your question</h3><p>Use the form below and suggest two or three times that suit you.</p><span class="more">Go to form <span>↓</span></span><span class="cardline"></span></a>
  </div>
 </div>
</section>
<section class="section section--white" id="form">
 <div class="wrap split">
  <div><div class="folio rv">Your details <b>Takes a minute</b></div><h2 class="rv">Tell us about your business</h2><span class="dbl"></span><div class="light-steps"><div class="steps steps-v"><div class="step"><div class="no">1</div><p>We confirm a time within one business day.</p></div><div class="step"><div class="no">2</div><p>A 30-minute call on WhatsApp, phone or video.</p></div><div class="step"><div class="no">3</div><p>If you want us to proceed, a written proposal with a fixed fee.</p></div></div></div></div>
  <div class="rv">{enquiry_form(r)}</div>
 </div>
</section>'''
    page("book.html", "Book a Free Consultation | Noeta Advisory",
         "Book a free 30-minute consultation with Noeta Advisory on WhatsApp, by phone or video.", main, active="book", cta=False)


def build_legal(path, title, h1, sections, desc):
    r = ""
    body = ""
    for h, t in sections:
        body += (f"<h2>{e(h)}</h2>" if h else "") + f"<p>{t}</p>"
    main = page_hero(r, "Legal <b>Updated 15 December 2026</b>", e(h1), None, [(h1, None)]) + f'''
<section class="section"><div class="wrap"><div class="legal">
 {body}
 <p class="muted" style="margin-top:2em">Questions about this page? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></div></section>'''
    page(path, title, desc, main, cta=False)


def build_misc():
    r = ""
    main = f'''<section class="section nf"><div class="wrap"><div class="big">404</div><div class="folio">Not found <b>Page missing</b></div><h1>This page has moved or doesn't exist</h1><span class="dbl is-in"></span>
<p class="lead">Try our services page, or message us on WhatsApp and we'll point you in the right direction.</p>
<div class="btn-row"><a class="btn" href="services.html">Our services <span class="arr">↗</span></a><a class="btn btn--ghost" href="{WA_URL}">{ICON_WA} WhatsApp us</a><a class="link-arrow" href="index.html">Home <span>→</span></a></div></div></section>'''
    page("404.html", "Page not found | Noeta Advisory", "This page has moved or doesn't exist.", main, cta=False, solid=True)
    # 404 can be served at any depth: set a base so relative links work at the site root or under a /repo/ subpath (GitHub Pages)
    f404 = os.path.join(OUT, "404.html"); h = open(f404, encoding="utf-8").read()
    base = "<script>(function(){var m=location.pathname.match(/^\\/(noeta)\\//i);document.write('<base href=\"'+(location.protocol==='file:'?'./':(m?'/'+m[1]+'/':'/'))+'\">');})();</script>"
    open(f404, "w", encoding="utf-8").write(h.replace("<meta charset=\"utf-8\">", "<meta charset=\"utf-8\">\n" + base, 1))
    main = f'''<section class="section nf"><div class="wrap"><div class="folio">Received <b>Thank you</b></div><h1>Thank you, we'll be in touch shortly</h1><span class="dbl"></span>
<p class="lead">Your message has reached us and we will reply within one business day. For anything urgent, message us on WhatsApp.</p>
<div class="btn-row"><a class="btn" href="index.html">Back to home <span class="arr">↗</span></a><a class="btn btn--ghost" href="{WA_URL}" target="_blank" rel="noopener">{ICON_WA} WhatsApp us</a></div></div></section>'''
    page("thank-you.html", "Thank you | Noeta Advisory", "We have received your message.", main, cta=False, solid=True)


def write_data():
    js = ("/* Noeta Advisory: UAE deadline calendar.\n"
          "   To add or change a date, copy one line and edit it. Keep the commas.\n"
          "   date: YYYY-MM-DD   area: the filter label   service: page name in /services (without .html)\n"
          "   Past dates hide themselves automatically. */\n"
          "window.NOETA_DEADLINES = [\n" +
          ",\n".join("  " + json.dumps(d, ensure_ascii=False) for d in DEADLINES) + "\n];\n")
    open(os.path.join(OUT, "assets/js/deadlines.js"), "w", encoding="utf-8").write(js)


def write_seo():
    urls = ["", "services.html", "business-setup.html", "packages.html", "deadlines.html", "insights.html", "about.html", "faq.html", "contact.html", "book.html",
            "privacy.html", "terms.html", "disclaimer.html", "cookies.html"]
    urls += [f"services/{p['id']}.html" for p in PILLARS] + [f"insights/{p['slug']}.html" for p in POSTS_LIST]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         "".join(f"  <url><loc>https://noeta.ae/{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(OUT, "robots.txt"), "w").write("User-agent: *\nAllow: /\nSitemap: https://noeta.ae/sitemap.xml\n")


if __name__ == "__main__":
    write_data()
    build_home()
    build_services_index()
    for n, p in enumerate(PILLARS, 1):
        build_service(p, n)
    build_setup()
    build_packages()
    build_deadlines()
    build_insights()
    build_about()
    build_faq()
    build_contact()
    build_book()
    build_legal("privacy.html", "Privacy Policy | Noeta Advisory", "Privacy Policy", PRIVACY, "How Noeta Advisory collects and uses personal data.")
    build_legal("terms.html", "Terms of Use | Noeta Advisory", "Terms of Use", TERMS, "Terms of use for the Noeta Advisory website.")
    build_legal("disclaimer.html", "Disclaimer | Noeta Advisory", "Disclaimer", DISCLAIMER_PAGE, "Noeta Advisory disclaimer.")
    build_legal("cookies.html", "Cookie Policy | Noeta Advisory", "Cookie Policy", COOKIES, "How the Noeta Advisory website uses cookies.")
    build_misc()
    write_seo()
    print("posts", len(POSTS_LIST), "deadlines", len(DEADLINES))
