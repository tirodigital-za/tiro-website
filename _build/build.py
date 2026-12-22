import json
"""Builds the inner pages of tirodigital.co.za from one template.

    python _build/build.py

Writes insights/index.html, one insights/<slug>/index.html per article,
health-check/index.html, payroll-check/index.html, sitemap.xml and robots.txt. index.html stays hand-written;
the footer of every generated page is copied from it, so the two never drift.
Folders starting with "_" are not published by GitHub Pages.
"""
import html, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from content import ARTICLES, GRANT_CHECK, HEALTH_CHECK, PAYROLL_CHECK, REVENUE_CHECK, START  # noqa: E402
from answers import ANSWERS, GLOSSARY, SHOW_BILLING_TERMS, _BILLING  # noqa: E402
from services import SERVICES, SHOW_CLINIC_DATES, _CLINIC_DATES, _CLINIC_PLAIN  # noqa: E402
from faqs import FAQS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://tirodigital.co.za"
ORG = {"@type": "Organization", "name": "Tiro Digital", "url": SITE + "/",
       "logo": SITE + "/assets/apple-touch-icon.png"}

index = (ROOT / "index.html").read_text(encoding="utf-8")
FOOTER = re.search(r"<footer>.*?</footer>", index, re.S).group(0).replace('href="#top"', 'href="/"')
FOOTER = FOOTER.replace("Tiro Digital, back to top", "Tiro Digital, home")

NAV = [("/#services", "Services", None), ("/health-check/", "Health check", "health"),
       ("/payroll-check/", "Payroll check", "payroll"), ("/revenue-check/", "Revenue check", "revenue"),
       ("/grant-check/", "Grant check", "grant"),
       ("/insights/", "Insights", "insights"),
       ("/#approach", "Approach", None)]


def header(active):
    links = "\n".join(
        f'      <a href="{h}"{" aria-current=\"page\"" if k == active else ""}>{t}</a>' for h, t, k in NAV)
    return f"""<header>
  <div class="wrap nav">
    <a href="/" aria-label="Tiro Digital home"><img src="/assets/logo-reversed.svg" alt="Tiro Digital" width="170" height="34"></a>
    <nav>
{links}
      <a class="btn btn-primary" href="/#contact">Talk to us</a>
    </nav>
  </div>
</header>"""


ART_IMG = json.load(open(Path(__file__).with_name("article_images.json"), encoding="utf-8"))


COURSES = ["Building the operating and capital budget", "The MFMA budget cycle, end to end",
           "From budget to books to schedules", "UIFW, controls and the audit lens",
           "The monthly close and cash discipline", "Billing, collection and the revenue plan",
           "GRAP 17 lifecycle and the asset register", "mSCOA in practice", "Submission and rejection triage",
           "IDP, SDBIP and the performance chain", "Councillor finance oversight: asking the right questions"]


def with_faq(path, body, schema):
    """Append the page's question-and-answer block and add FAQPage (and, for training, the courses)."""
    qa = FAQS.get(path)
    if not qa:
        return body, schema
    items = "\n".join(f'        <h3>{html.escape(q)}</h3>\n        <p>{html.escape(a)}</p>' for q, a in qa)
    body = body + f"""

  <section class="mist" id="questions">
    <div class="wrap prose">
      <div class="eyebrow">Questions</div>
      <h2>Common questions</h2>
{items}
    </div>
  </section>"""
    graph = [{k: v for k, v in schema.items() if k != "@context"},
             {"@type": "FAQPage", "url": SITE + path,
              "mainEntity": [{"@type": "Question", "name": q,
                              "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}]
    if path == "/training/":
        graph.append({"@type": "ItemList", "name": "Tiro Digital municipal finance courses",
                      "itemListElement": [{"@type": "ListItem", "position": i + 1,
                                           "item": {"@type": "Course", "name": c, "provider": ORG,
                                                    "inLanguage": "en-ZA",
                                                    "description": c + ": a practical course for South African municipal officials."}}
                                          for i, c in enumerate(COURSES)]})
    return body, {"@context": "https://schema.org", "@graph": graph}


def page(path, title, desc, body, active, schema, og=None):
    body, schema = with_faq(path, body, schema)
    url = SITE + path
    ld = json.dumps(schema, ensure_ascii=False, indent=1)
    return f"""<!doctype html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{'article' if active == 'insights' and path != '/insights/' else 'website'}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{og or SITE + '/assets/og-image.png'}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0B2440">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Inter+Tight:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>

{header(active)}

<main id="top">
{body}
</main>

{FOOTER}

<script src="/assets/site.js" defer></script>
</body>
</html>
"""


def nice_date(iso):
    y, m, d = iso.split("-")
    months = "January February March April May June July August September October November December".split()
    return f"{int(d)} {months[int(m) - 1]} {y}"


CTA = """<div class="cta-box">
  <div><h2>Want this checked on your own data?</h2><p>Our data string health check finds what Treasury will reject and what the auditors will find, at a fixed fee agreed before we start.</p></div>
  <a class="btn btn-primary" href="/health-check/">See the health check</a>
</div>"""

# Articles with "cta": "payroll" point at the payroll check instead.
CTA_PAYROLL = """<div class="cta-box">
  <div><h2>Want your payroll checked?</h2><p>Our payroll check ties your payroll to the ledger, the mSCOA accounts, SARS and the budget, at a fixed fee agreed before we start.</p></div>
  <a class="btn btn-primary" href="/payroll-check/">See the payroll check</a>
</div>"""

# Articles with "cta": "revenue" point at the revenue check instead.
CTA_REVENUE = """<div class="cta-box">
  <div><h2>Want your revenue books checked?</h2><p>Our revenue check proves your customer ledger, debtor control votes, billing data and cash book agree, at a fixed fee agreed before we start.</p></div>
  <a class="btn btn-primary" href="/revenue-check/">See the revenue check</a>
</div>"""

# Articles with "cta": "grant" point at the grant check instead.
CTA_GRANT = """<div class="cta-box">
  <div><h2>Want your grants reconciled?</h2><p>Our grant check proves your grant register, ledger and bank agree, and that Treasury's schedules show the work you did, at a fixed fee agreed before we start.</p></div>
  <a class="btn btn-primary" href="/grant-check/">See the grant check</a>
</div>"""


def start_box(slug):
    """The free method: four steps the reader can take this month, shown before the CTA."""
    heading, steps = START[slug]
    items = "\n".join(f"    <li><b>{html.escape(w)}</b>{html.escape(x)}</li>" for w, x in steps)
    return f"""<div class="start-box">
  <h2>{html.escape(heading)}</h2>
  <ul class="timeline">
{items}
  </ul>
</div>"""


def write(rel, text):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")
    print("wrote", rel)


def og_for(a):
    return f"{SITE}/img/og/{a['slug']}.jpg" if a["slug"] in ART_IMG else SITE + "/assets/og-image.png"


def banner(a):
    alt = ART_IMG.get(a["slug"])
    return f'<img class="art-banner" src="/img/insights/{a["slug"]}.jpg" alt="{html.escape(alt)}" width="1600" height="800">' if alt else ""


pages = [("/", "2026-12-07", "1.0")]

# ---- articles
for a in ARTICLES:
    path = f"/insights/{a['slug']}/"
    body = f"""  <section class="page-hero on-dark">
    <div class="wrap">
      <p class="crumbs"><a href="/insights/">Insights</a> · {html.escape(a['topic'])}</p>
      <h1>{a['h1']}</h1>
      <p class="lead">{html.escape(a['lede'])}</p>
      <p class="meta">Tiro Digital · {nice_date(a['date'])} · {a['minutes']} min read</p>
    </div>
  </section>
  <section>
    <div class="wrap">
      <article class="prose">
{banner(a)}
{a['body']}
{start_box(a['slug'])}
<p class="note">General guidance only, not advice on any municipality's specific circumstances. Deadlines and requirements are set by the MFMA, its regulations and National Treasury circulars, which change: confirm the current version before relying on a date or threshold.</p>
{CTA_PAYROLL if a.get('cta') == 'payroll' else CTA_REVENUE if a.get('cta') == 'revenue' else CTA_GRANT if a.get('cta') == 'grant' else CTA}
      </article>
    </div>
  </section>"""
    schema = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"],
              "description": a["lede"], "datePublished": a["date"], "dateModified": a["date"],
              "author": ORG, "publisher": ORG, "mainEntityOfPage": SITE + path,
              "image": og_for(a), "inLanguage": "en-ZA"}
    write(f"insights/{a['slug']}/index.html",
          page(path, f"{a['title']} | Tiro Digital", a["lede"], body, "insights", schema, og_for(a)))
    pages.append((path, a["date"], "0.7"))

# ---- insights index
cards = "\n".join(f"""        <a class="post" href="/insights/{a['slug']}/">
          {('<img class="thumb" src="/img/insights/' + a['slug'] + '.jpg" alt="" loading="lazy" width="1600" height="800">') if a['slug'] in ART_IMG else ''}
          <span class="eyebrow">{html.escape(a['topic'])}</span>
          <h2>{html.escape(a['title'])}</h2>
          <p>{html.escape(a['lede'])}</p>
          <span class="more">Read · {a['minutes']} min →</span>
        </a>""" for a in ARTICLES)
body = f"""  <section class="page-hero on-dark">
    <div class="wrap">
      <div class="eyebrow">Insights</div>
      <h1>Practical notes on <span>municipal finance.</span></h1>
      <p class="lead">Short, plain-language guides for CFOs, budget offices, finance teams and councillors: mSCOA data strings, MFMA reporting, budgeting and oversight.</p>
    </div>
  </section>
  <section class="mist">
    <div class="wrap">
      <div class="posts">
{cards}
      </div>
    </div>
  </section>"""
schema = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Insights | Tiro Digital",
          "url": SITE + "/insights/", "publisher": ORG,
          "hasPart": [{"@type": "Article", "headline": a["title"], "url": f"{SITE}/insights/{a['slug']}/"} for a in ARTICLES]}
write("insights/index.html", page("/insights/", "Insights | Tiro Digital",
      "Practical guides to mSCOA, MFMA reporting, municipal budgeting and council oversight from Tiro Digital.",
      body, "insights", schema))
pages.append(("/insights/", max(a["date"] for a in ARTICLES), "0.8"))

# ---- health check
h = HEALTH_CHECK
schema = {"@context": "https://schema.org", "@type": "Service", "name": h["title"],
          "serviceType": "mSCOA data string diagnostic", "provider": ORG, "areaServed": "ZA",
          "audience": {"@type": "Audience", "audienceType": "South African municipalities"},
          "description": h["lede"], "url": SITE + "/health-check/"}
write("health-check/index.html", page("/health-check/", h["page_title"], h["lede"], h["body"], "health", schema))
pages.append(("/health-check/", h["date"], "0.9"))

# ---- payroll check
h = PAYROLL_CHECK
schema = {"@context": "https://schema.org", "@type": "Service", "name": h["title"],
          "serviceType": "Municipal payroll review", "provider": ORG, "areaServed": "ZA",
          "audience": {"@type": "Audience", "audienceType": "South African municipalities"},
          "description": h["lede"], "url": SITE + "/payroll-check/"}
write("payroll-check/index.html", page("/payroll-check/", h["page_title"], h["lede"], h["body"], "payroll", schema))
pages.append(("/payroll-check/", h["date"], "0.9"))

# ---- billing and revenue reconciliation (service 6)
h = REVENUE_CHECK
schema = {"@context": "https://schema.org", "@type": "Service", "name": h["title"],
          "serviceType": "Municipal billing and revenue reconciliation", "provider": ORG, "areaServed": "ZA",
          "audience": {"@type": "Audience", "audienceType": "South African municipalities"},
          "description": h["lede"], "url": SITE + "/revenue-check/"}
write("revenue-check/index.html", page("/revenue-check/", h["page_title"], h["lede"], h["body"], "revenue", schema))
pages.append(("/revenue-check/", h["date"], "0.9"))

# ---- grant management and reconciliation (service 7)
h = GRANT_CHECK
schema = {"@context": "https://schema.org", "@type": "Service", "name": h["title"],
          "serviceType": "Municipal grant management and reconciliation", "provider": ORG, "areaServed": "ZA",
          "audience": {"@type": "Audience", "audienceType": "South African municipalities"},
          "description": h["lede"], "url": SITE + "/grant-check/"}
write("grant-check/index.html", page("/grant-check/", h["page_title"], h["lede"], h["body"], "grant", schema))
pages.append(("/grant-check/", h["date"], "0.9"))

# ---- service pages: advisory, training, financial statements and audit readiness
for h in SERVICES:
    path = f"/{h['slug']}/"
    body = h["body"].replace("{clinics}", _CLINIC_DATES if SHOW_CLINIC_DATES else _CLINIC_PLAIN)
    schema = {"@context": "https://schema.org", "@type": "Service", "name": h["title"],
              "serviceType": h["service_type"], "provider": ORG, "areaServed": "ZA",
              "audience": {"@type": "Audience", "audienceType": "South African municipalities"},
              "description": h["lede"], "url": SITE + path}
    write(f"{h['slug']}/index.html", page(path, h["page_title"], h["lede"], body, h["nav"], schema))
    pages.append((path, h["date"], "0.9"))

# ---- answer pages (one buyer's question each)
def _text(h):
    return html.unescape(re.sub(r"<[^>]+>", "", h)).strip()


ANS_DATE = "2026-12-22"
for a in ANSWERS:
    path = f"/answers/{a['slug']}/"
    if a.get("glossary"):
        items = "\n".join(f'<dt id="{i}"><a href="#{i}">{html.escape(t)}</a></dt>\n<dd>{html.escape(d)}</dd>' for i, t, d in GLOSSARY)
        inner = f'<p><strong>This glossary explains, in plain language, the terms used in South African municipal finance and mSCOA reporting.</strong> Each term has its own link, so you can share the one you need.</p>\n<dl class="glossary">\n{items}\n</dl>'
        schema = {"@context": "https://schema.org", "@type": "DefinedTermSet", "name": a["title"], "url": SITE + path,
                  "publisher": ORG, "inLanguage": "en-ZA",
                  "hasDefinedTerm": [{"@type": "DefinedTerm", "name": t, "description": d, "url": f"{SITE}{path}#{i}"} for i, t, d in GLOSSARY]}
    else:
        inner = a["body"].replace("{billing}", _BILLING if SHOW_BILLING_TERMS else "")
        if a.get("faq"):
            qs = re.findall(r"<h2[^>]*>(.*?)</h2>\s*(.*?)(?=<h2|$)", inner, re.S)
            schema = {"@context": "https://schema.org", "@type": "FAQPage", "url": SITE + path, "inLanguage": "en-ZA",
                      "mainEntity": [{"@type": "Question", "name": _text(q),
                                      "acceptedAnswer": {"@type": "Answer", "text": _text(ans)}} for q, ans in qs]}
        else:
            schema = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["lede"],
                      "datePublished": ANS_DATE, "dateModified": ANS_DATE, "author": ORG, "publisher": ORG,
                      "mainEntityOfPage": SITE + path, "inLanguage": "en-ZA"}
    body = f"""  <section class="page-hero on-dark">
    <div class="wrap">
      <p class="crumbs"><a href="/">Tiro Digital</a> · Answers</p>
      <h1>{html.escape(a['title'])}</h1>
      <p class="lead">{html.escape(a['lede'])}</p>
    </div>
  </section>
  <section>
    <div class="wrap">
      <article class="prose">
{inner}
<p class="note">Related: <a href="{a['related']}">{html.escape(a['related_label'])}</a>. Questions? Email <a href="mailto:info@tirodigital.co.za">info@tirodigital.co.za</a>. The Tiro Digital team.</p>
      </article>
    </div>
  </section>"""
    write(f"answers/{a['slug']}/index.html", page(path, f"{a['title']} | Tiro Digital", a["lede"], body, None, schema))
    pages.append((path, ANS_DATE, "0.8"))

# ---- sitemap + robots
urls = "\n".join(f"  <url><loc>{SITE}{p}</loc><lastmod>{d}</lastmod><priority>{pr}</priority></url>" for p, d, pr in pages)
write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
