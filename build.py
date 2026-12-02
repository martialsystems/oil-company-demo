#!/usr/bin/env python3
"""Build the Harrow Basin Energy corporate site."""
from pathlib import Path
import html as htmlmod
import shutil
from articles import ARTICLES

ROOT = "/oil-company-demo"
HERE = Path(__file__).resolve().parent
CSS = (HERE / "style.css").read_text()
JS = (HERE / "site.js").read_text()

YEAR = "2026"


def esc(s):
    return htmlmod.escape(s, quote=True)


def dims(width, kind="wide"):
    if kind == "card":
        return width, int(round(width * 2 / 3))
    return width, width // 2


def srcset(name, widths, ext):
    return ", ".join(f"{ROOT}/img/{name}-{w}.{ext} {w}w" for w in widths)


def pic(name, alt, widths, sizes, lazy=True, pri=False, kind="wide", img_attr=""):
    w0 = widths[0]
    w, h = dims(w0, kind)
    loading = ' fetchpriority="high" decoding="sync"' if pri else ' loading="lazy" decoding="async"'
    if not lazy and not pri:
        loading = " decoding=async"
    return (
        "<picture>\n"
        f'<source type="image/avif" srcset="{srcset(name, widths, "avif")}" sizes="{sizes}">\n'
        f'<source type="image/webp" srcset="{srcset(name, widths, "webp")}" sizes="{sizes}">\n'
        f'<img src="{ROOT}/img/{name}-{w0}.webp" alt="{esc(alt)}" width="{w}" height="{h}"{loading}{img_attr}>\n'
        "</picture>"
    )


WIDE = [1920, 1280, 800]
CARD = [960, 640]
SZ_HERO = "100vw"
SZ_TILE = "(min-width: 1100px) 33vw, (min-width: 700px) 50vw, 100vw"
SZ_HALF = "(min-width: 1100px) 50vw, 100vw"


def ticker():
    return f"""
<div class="ticker" role="region" aria-label="Sample share quotation">
  <div class="inner">
    <span class="sym">HBEN</span>
    <span class="px">86.40</span>
    <span class="up">+0.52 (0.61%)</span>
    <span>18 Nov {YEAR} close</span>
    <span class="note">Sample quotation. Harrow Basin Energy is not a real listed company.</span>
  </div>
</div>"""


def head(title, desc, path, extra=""):
    canon = f"https://martialsystems.github.io{ROOT}/{path.lstrip('/')}"
    if path in ("", "index.html"):
        canon = f"https://martialsystems.github.io{ROOT}/"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{esc(canon)}">
<link rel="icon" href="{ROOT}/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{ROOT}/apple-touch-icon.png">
<meta name="theme-color" content="#08131c">
<style>{CSS}</style>
{extra}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


NAV = [
    {
        "label": "What we do",
        "href": f"{ROOT}/what-we-do/",
        "prefix": f"{ROOT}/what-we-do",
        "feat": ("channel", "Storage tanks and docks on the Houston Ship Channel."),
        "links": [
            (f"{ROOT}/what-we-do/", "Overview", "The main lines of the company."),
            (f"{ROOT}/what-we-do/upstream.html", "Upstream", "Oil and gas production onshore and offshore."),
            (f"{ROOT}/what-we-do/products.html", "Products", "Fuels, feedstocks, and LNG from the Gulf Coast."),
        ],
    },
    {"label": "Sustainability", "href": f"{ROOT}/sustainability/", "prefix": f"{ROOT}/sustainability"},
    {"label": "Investors", "href": f"{ROOT}/investors/", "prefix": f"{ROOT}/investors"},
    {"label": "News", "href": f"{ROOT}/newsroom/", "prefix": f"{ROOT}/newsroom"},
    {"label": "Careers", "href": f"{ROOT}/careers/", "prefix": f"{ROOT}/careers"},
    {
        "label": "About",
        "href": f"{ROOT}/about/",
        "prefix": f"{ROOT}/about",
        "feat": ("dusk", "Houston, where the company is based."),
        "links": [
            (f"{ROOT}/about/", "The company", "History, offices, and how to reach us."),
            (f"{ROOT}/about/#contact", "Contact", "Headquarters, phones, and a message form."),
            (f"{ROOT}/credits/", "Photo credits", "Licenses for the photographs on this site."),
        ],
    },
]


def header(path):
    items = []
    for item in NAV:
        current = path.startswith(item["prefix"])
        cur = ' aria-current="page"' if current else ""
        links = item.get("links")
        if links:
            feat_name, feat_alt = item["feat"]
            lis = []
            for href, lab, sub in links:
                cur = ' aria-current="page"' if href.rstrip("/") == path.rstrip("/") else ""
                lis.append(f'<li><a href="{href}"{cur}>{esc(lab)}<small>{esc(sub)}</small></a></li>')
            lis = "\n".join(lis)
            items.append(
                f"""<div class="nav-item">
  <button class="nav-top" type="button" aria-expanded="false"{cur}>{esc(item['label'])}<span class="chev" aria-hidden="true"></span></button>
  <div class="mega">
    <div class="mega-feat">{pic(feat_name, feat_alt, [640], "200px", kind="card")}
      <p>{esc(feat_alt)}</p>
    </div>
    <ul>{lis}</ul>
  </div>
</div>"""
            )
        else:
            items.append(
                f'<div class="nav-item"><a class="nav-top" href="{item["href"]}"{cur}>{esc(item["label"])}</a></div>'
            )
    return f"""
<header class="site-head">
  <div class="demo-note">
    <div class="demo-note-inner">
      <p>Fictional company · website concept. <a href="{ROOT}/credits/">Photo credits</a></p>
      <a class="demo-built" href="https://martialsys.net/">Built by Martial Systems</a>
    </div>
  </div>
  <div class="head-bar">
    <a class="brand" href="{ROOT}/"><b>Harrow Basin</b><span>Energy</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav id="nav" class="nav" aria-label="Primary">{''.join(items)}</nav>
    <div class="head-tools">
      <button class="locale" type="button" aria-expanded="false" aria-haspopup="true">United States · English</button>
      <div class="locale-panel" hidden>This demo is published in English only. The country and language control is here to show how a corporate header is usually laid out.</div>
    </div>
  </div>
</header>
"""


def footer():
    def col(title, links):
        lis = "\n".join(f'<li><a href="{h}">{esc(l)}</a></li>' for h, l in links)
        return f"<div><h2>{esc(title)}</h2><ul>{lis}</ul></div>"

    cols = [
        col("What we do", [
            (f"{ROOT}/what-we-do/", "Overview"),
            (f"{ROOT}/what-we-do/upstream.html", "Upstream"),
            (f"{ROOT}/what-we-do/products.html", "Products"),
        ]),
        col("Sustainability", [
            (f"{ROOT}/sustainability/", "Overview"),
            (f"{ROOT}/sustainability/#methane", "Methane and flaring"),
            (f"{ROOT}/sustainability/#water", "Water"),
        ]),
        col("Investors", [
            (f"{ROOT}/investors/", "Overview"),
            (f"{ROOT}/investors/#results", "Results"),
            (f"{ROOT}/investors/#reports", "Reports"),
        ]),
        col("News and careers", [
            (f"{ROOT}/newsroom/", "Newsroom"),
            (f"{ROOT}/careers/", "Careers"),
        ]),
        col("About", [
            (f"{ROOT}/about/", "The company"),
            (f"{ROOT}/about/#contact", "Contact"),
            (f"{ROOT}/credits/", "Photo credits"),
        ]),
    ]
    return f"""
<footer class="site-foot">
  <div class="foot-grid">{''.join(cols)}</div>
  <div class="foot-base">
    <p>© {YEAR} Harrow Basin Energy Company. A fictional company used as a website concept by Martial Systems LLC, operating as Martial Web Studios. All rights reserved. Photographs remain under their own licenses; see <a href="{ROOT}/credits/">credits</a>.</p>
    <p>United States · English</p>
  </div>
</footer>
<script>{JS}</script>
<script src="{ROOT}/scroll-nav.js" defer></script>
<script>
(function(){{
  var p=document.querySelector(".locale-panel");
  if(p) p.removeAttribute("hidden");
}})();
</script>
</body>
</html>
"""


# locale-panel was hidden for no-js; JS shows it when opened via class. I used hidden in HTML
# but CSS uses .open. Fix: don't use hidden attribute; CSS display:none until .open.
# I'll strip hidden in footer patch by not putting hidden in header - I already have hidden
# in header. Let me fix header to not use hidden, CSS handles it.


def preload_hero(name, widths=None, sizes="100vw"):
    widths = widths or WIDE
    return (
        f'<link rel="preload" as="image" type="image/avif" '
        f'href="{ROOT}/img/{name}-{widths[0]}.avif" '
        f'imagesrcset="{srcset(name, widths, "avif")}" imagesizes="{sizes}" fetchpriority="high">\n'
    )


def page(title, desc, path, body, extra="", hero_img=None):
    if hero_img:
        extra = preload_hero(hero_img) + extra
    return head(title, desc, path, extra) + header(f"{ROOT}/" + path) + body + footer()


def hero(name, title, lead=None, kicker=None, ctas=None, page=False, pri=False):
    cls = "hero page" if page else "hero"
    bits = [f'<div class="bg">{pic(name, "", WIDE, SZ_HERO, lazy=not pri, pri=pri)}</div>']
    inner = []
    if kicker:
        inner.append(f'<p class="kicker">{esc(kicker)}</p>')
    targets = title
    if title in ("What we do", "Sustainability", "Investors"):
        targets = "Overview, " + title
    inner.append(f'<h1 data-link-target="{esc(targets)}">{esc(title)}</h1>')
    if lead:
        inner.append(f'<p class="lead">{esc(lead)}</p>')
    if ctas:
        links = "".join(
            f'<a class="btn {cls_}" href="{href}">{esc(lab)}</a>' for href, lab, cls_ in ctas
        )
        inner.append(f'<div class="cta-row">{links}</div>')
    bits.append(f'<div class="hero-inner">{"".join(inner)}</div>')
    return f'<section class="{cls}">{"".join(bits)}</section>'


def tile(href, name, title, text):
    return f"""
<a class="tile" href="{href}">
  <span class="bg">{pic(name, "", CARD, SZ_TILE, kind="card")}</span>
  <span class="tile-body">
    <h3>{esc(title)}</h3>
    <p>{esc(text)}</p>
    <span class="go">Read more</span>
  </span>
</a>"""


def article_url(slug):
    return f"{ROOT}/newsroom/{slug}.html"


def news_grid(items, limit=6):
    cards = []
    for a in items[:limit]:
        cards.append(
            f"""<a href="{article_url(a["slug"])}">
  {pic(a["img"], "", CARD, SZ_TILE, kind="card")}
  <span class="cat">{esc(a["category"])}</span>
  <time datetime="{esc(a["iso"])}">{esc(a["date"])}</time>
  <h3>{esc(a["title"])}</h3>
</a>"""
        )
    return f'<div class="news">{"".join(cards)}</div>'


def jsonld():
    return """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Organization","name":"Harrow Basin Energy Company",
"url":"https://martialsystems.github.io/oil-company-demo/","email":"info@harrowbasin.example",
"telephone":"+1-713-555-0140","address":{"@type":"PostalAddress","streetAddress":"18 Calder Plaza, 30th Floor",
"addressLocality":"Houston","addressRegion":"TX","postalCode":"77002","addressCountry":"US"},
"description":"Fictional integrated energy company used as a website concept."}
</script>"""


# ----- pages -----

def home():
    body = f"""
<main id="main">
{hero("channel",
      "Oil, gas, and the products built from them.",
      "Harrow Basin Energy is an integrated energy company. We produce oil and gas, run Gulf Coast plants, and ship fuels and LNG.",
      kicker="Harrow Basin Energy",
      ctas=[
        (f"{ROOT}/what-we-do/", "What we do", "light"),
        (f"{ROOT}/investors/", "Investors", "ghost"),
      ],
      pri=True)}
{ticker()}
<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <h2>What we do</h2>
      <a class="more" href="{ROOT}/what-we-do/">All businesses</a>
    </div>
    <div class="tiles">
      {tile(f"{ROOT}/what-we-do/upstream.html","andrews","Upstream","Oil and gas from the Permian Basin, the Gulf of Mexico, and positions abroad.")}
      {tile(f"{ROOT}/what-we-do/products.html","tanks","Products","Fuels and feedstocks from our Gulf Coast manufacturing plants.")}
      {tile(f"{ROOT}/what-we-do/products.html#lng","holly","Gas and LNG","Pipeline gas and liquefied cargoes for buyers in the United States and overseas.")}
    </div>
  </div>
</section>
<section class="sec navy">
  <div class="wrap glance">
    <div class="glance-copy">
      <p class="kicker">At a glance</p>
      <h2>A West Texas producer that grew into a larger company.</h2>
      <p class="intro">Harrow Basin started in Calder Flat, Texas, in 1987. It is now based in Houston and works in twelve countries. The figures are samples, for this website only.</p>
    </div>
    <div class="glance-stats">
      <div class="stats">
        <div class="stat"><b>1.8 million</b><span>barrels of oil equivalent a day, net</span></div>
        <div class="stat"><b>12 countries</b><span>with producing or manufacturing positions</span></div>
        <div class="stat"><b>28,000 people</b><span>on the payroll at year-end</span></div>
      </div>
      <p class="caption">Sample figures. Not live operating data.</p>
    </div>
  </div>
</section>
<section class="band-photo">
  <div class="bg">{pic("midland", "", WIDE, SZ_HERO)}</div>
  <div class="inner">
    <p class="kicker">Permian Basin</p>
    <h2>The field work is still the center of the company.</h2>
    <p>Most of our oil still comes from West Texas, in places we have worked for a long time: Reed House Draw, Watchman Flats, and South Pencilweed.</p>
  </div>
</section>
<section class="sec band">
  <div class="wrap">
    <div class="sec-head">
      <h2>Latest news and information</h2>
      <a class="more" href="{ROOT}/newsroom/">Newsroom</a>
    </div>
    {news_grid(ARTICLES, 3)}
  </div>
</section>
</main>
"""
    return page(
        "Harrow Basin Energy",
        "Harrow Basin Energy is a fictional integrated energy company. Oil, gas, Gulf Coast products, and LNG.",
        "",
        body,
        jsonld(),
        hero_img="channel",
    )


def what_we_do():
    body = f"""
<main id="main">
{hero("tanks","What we do",
      "Three lines of work: producing oil and gas, making fuels and feedstocks, and moving natural gas and LNG.",
      kicker="Our businesses", page=True, pri=True)}
<section class="sec">
  <div class="wrap">
    <div class="tiles">
      {tile(f"{ROOT}/what-we-do/upstream.html","andrews","Upstream","Onshore in the Permian Basin and offshore in the Gulf of Mexico, with smaller positions abroad.")}
      {tile(f"{ROOT}/what-we-do/products.html","tanks","Products","Manufacturing on the Gulf Coast, and the docks that load the cargoes.")}
      {tile(f"{ROOT}/what-we-do/products.html#lng","holly","Gas and LNG","Gas that moves by pipe, and gas that is cooled, stored, and shipped.")}
    </div>
  </div>
</section>
</main>
"""
    return page("What we do | Harrow Basin Energy",
                "Upstream oil and gas, Gulf Coast products, and LNG. A fictional integrated energy company.",
                "what-we-do/", body, hero_img="tanks")


def upstream():
    body = f"""
<main id="main">
{hero("midland","Upstream",
      "We produce oil and gas onshore in West Texas and offshore in the Gulf of Mexico. We also hold smaller positions in four other countries.",
      kicker="What we do", page=True, pri=True)}
<section class="sec">
  <div class="wrap">
    <p class="intro">Sample production is 1.8 million barrels of oil equivalent a day, about two-thirds oil. The names of fields and countries below are fictional, except for the Permian Basin and the Gulf of Mexico, which are real places used here only as a setting.</p>
    <div class="tiles">
      {tile(f"{ROOT}/what-we-do/upstream.html#permian","andrews","Permian Basin","Reed House Draw and Watchman Flats in the Delaware Basin, and South Pencilweed in the Midland Basin.")}
      {tile(f"{ROOT}/what-we-do/upstream.html#gulf","offshore","Gulf of Mexico","Shelf and deepwater production, run from our Houston office.")}
      {tile(f"{ROOT}/what-we-do/upstream.html#international","holly","Outside the United States","Sample positions in four countries. These are not real assets.")}
    </div>
  </div>
</section>
<section class="sec band" id="permian">
  <div class="wrap split">
    <div>
      <h2>Permian Basin</h2>
      <p>This is still where most of the oil comes from. The company began here in 1987. We drill, complete, and operate our own wells, and we take care of the water that comes up with the oil.</p>
      <p>Reed House Draw and Watchman Flats sit in the Delaware Basin. South Pencilweed is in the Midland Basin. All three names are made up for this site.</p>
    </div>
    <div class="facts">
      <div class="fact"><b>1.1 million boe/d</b><span>Sample net Permian production</span></div>
      <div class="fact"><b>~70% oil</b><span>The rest is natural gas and NGLs</span></div>
      <div class="fact"><b>Calder Flat, Texas</b><span>Field office in the town where the company started</span></div>
      <div class="fact"><b>Sample figures</b><span>Not live field data</span></div>
    </div>
  </div>
</section>
<section class="sec" id="gulf">
  <div class="wrap split">
    <div>
      <h2>Gulf of Mexico</h2>
      <p>Offshore production is a smaller share of the total, but it is a regular part of the company. Platforms are run from Houston. The photographs on this page are of real platforms used under license; they are not Harrow Basin facilities.</p>
    </div>
    <div>{pic("holly","An offshore production platform on open water.", WIDE, SZ_HALF)}</div>
  </div>
</section>
<section class="sec band" id="international">
  <div class="wrap">
    <h2>Outside the United States</h2>
    <p class="intro">Sample positions are listed for this demo. None of these are real Harrow Basin assets, and the company itself is fictional.</p>
    <div class="facts">
      <div class="fact"><b>North Sea</b><span>A minority interest in a producing field</span></div>
      <div class="fact"><b>West Africa</b><span>An offshore block, appraisal stage</span></div>
      <div class="fact"><b>Eastern Mediterranean</b><span>A gas interest held with partners</span></div>
      <div class="fact"><b>Southeast Asia</b><span>A production-sharing interest</span></div>
    </div>
  </div>
</section>
</main>
"""
    return page("Upstream | Harrow Basin Energy",
                "Permian Basin, Gulf of Mexico, and international oil and gas production. Fictional company, sample figures.",
                "what-we-do/upstream.html", body, hero_img="midland")


def products():
    body = f"""
<main id="main">
{hero("tanks","Products",
      "Fuels and feedstocks from a Gulf Coast manufacturing site, loaded at our docks and sold to buyers in the United States and overseas.",
      kicker="What we do", page=True, pri=True)}
<section class="sec">
  <div class="wrap split">
    <div>
      <h2>Gulf Coast manufacturing</h2>
      <p>The plant makes gasoline, diesel, jet fuel, and feedstocks for other manufacturers. It sits on a ship channel with storage tanks and a dock. The photographs are of real Gulf Coast facilities, used under license; they are not a Harrow Basin plant.</p>
      <p>A planned turnaround in October {YEAR} finished on schedule. That notice is a sample, like the other operating notes on this site.</p>
    </div>
    <div class="facts">
      <div class="fact"><b>580,000 barrels a day</b><span>Sample crude capacity</span></div>
      <div class="fact"><b>Fuels and feedstocks</b><span>Gasoline, diesel, jet fuel, and chemical feed</span></div>
      <div class="fact"><b>Channel docks</b><span>Coastwise and export loadings</span></div>
      <div class="fact"><b>Sample figures</b><span>Not live plant data</span></div>
    </div>
  </div>
</section>
<section class="sec band" id="lng">
  <div class="wrap split">
    <div>
      <h2>Gas and LNG</h2>
      <p>Natural gas from our wells moves by pipe to domestic buyers. A share is cooled and shipped as LNG. The tanker photograph on this page is a real ship at sea, used under license; it is not a Harrow Basin vessel.</p>
    </div>
    <div>{pic("tanker","An oil tanker on the horizon at sunset.", WIDE, SZ_HALF)}</div>
  </div>
</section>
</main>
"""
    return page("Products | Harrow Basin Energy",
                "Gulf Coast fuels and feedstocks, natural gas, and LNG. Fictional company, sample figures.",
                "what-we-do/products.html", body, hero_img="tanks")


def sustainability():
    body = f"""
<main id="main">
{hero("pronghorn","Sustainability",
      "The work is specific: less methane, less flaring, careful use of water, and fewer injuries. We publish the figures once a year.",
      kicker="How we work", page=True, pri=True)}
<section class="sec">
  <div class="wrap">
    <p class="intro">The numbers below are samples for this website. They are not a real company report.</p>
    <div class="facts">
      <div class="fact"><b>0.38 TRIR</b><span>Sample total recordable incident rate, last full year</span></div>
      <div class="fact"><b>91%</b><span>Sample share of produced water that was reused or recycled</span></div>
      <div class="fact"><b>28%</b><span>Sample drop in methane intensity since 2020</span></div>
      <div class="fact"><b>4.2%</b><span>Sample routine flaring as a share of Permian gas produced</span></div>
    </div>
  </div>
</section>
<section class="sec band" id="methane">
  <div class="wrap split">
    <div>
      <h2>Methane and flaring</h2>
      <p>We survey pads from the air and on the ground, fix leaks, and cut routine flaring where pipe capacity exists. A Midland Basin survey finished in September {YEAR}. The next written report will carry the full set of sample figures.</p>
    </div>
    <div>{pic("midland","A pumpjack silhouetted at sunset in West Texas.", WIDE, SZ_HALF)}</div>
  </div>
</section>
<section class="sec" id="water">
  <div class="wrap split">
    <div>
      <h2>Water</h2>
      <p>Oil wells in West Texas bring up a lot of water with the oil. We reuse as much of that water as we can in later completions, so we take less from fresh sources. The pronghorn photograph on this page was made on the High Plains; it is used here because it shows ordinary ground next to industrial kit, which is the setting we work in.</p>
    </div>
    <div>{pic("pronghorn","Pronghorn moving through grass near irrigation equipment.", WIDE, SZ_HALF)}</div>
  </div>
</section>
</main>
"""
    return page("Sustainability | Harrow Basin Energy",
                "Methane, flaring, water, and safety. Sample figures for a fictional energy company.",
                "sustainability/", body, hero_img="pronghorn")


def investors():
    body = f"""
<main id="main">
{hero("dusk","Investors",
      "Sample results, a sample dividend, and a sample share quotation. Harrow Basin Energy is not a real listed company.",
      kicker="Shareholder information", page=True, pri=True)}
{ticker()}
<section class="sec" id="results">
  <div class="wrap">
    <h2>Results</h2>
    <p>Third quarter {YEAR}, sample figures.</p>
    <p class="intro">These figures are invented for this website. They are not earnings of a real company.</p>
    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>Measure</th><th class="num">Q3 {YEAR}</th><th class="num">Q3 2025</th></tr>
        </thead>
        <tbody>
          <tr><td>Revenue</td><td class="num"><span class="amt-full">$14.6 billion</span><span class="amt-short">$14.6B</span></td><td class="num"><span class="amt-full">$13.9 billion</span><span class="amt-short">$13.9B</span></td></tr>
          <tr><td>Net income</td><td class="num"><span class="amt-full">$2.1 billion</span><span class="amt-short">$2.1B</span></td><td class="num"><span class="amt-full">$1.9 billion</span><span class="amt-short">$1.9B</span></td></tr>
          <tr><td>Cash from operations</td><td class="num"><span class="amt-full">$4.0 billion</span><span class="amt-short">$4.0B</span></td><td class="num"><span class="amt-full">$3.7 billion</span><span class="amt-short">$3.7B</span></td></tr>
          <tr><td>Capital spending</td><td class="num"><span class="amt-full">$2.4 billion</span><span class="amt-short">$2.4B</span></td><td class="num"><span class="amt-full">$2.2 billion</span><span class="amt-short">$2.2B</span></td></tr>
          <tr><td>Dividend declared</td><td class="num"><span class="amt-full">$0.42 a share</span><span class="amt-short">$0.42</span></td><td class="num"><span class="amt-full">$0.40 a share</span><span class="amt-short">$0.40</span></td></tr>
        </tbody>
      </table>
    </div>
  </div>
</section>
<section class="sec band" id="reports">
  <div class="wrap split">
    <div>
      <h2>Reports</h2>
      <p>The titles below are samples. There are no files behind them; this is a website concept.</p>
      <ul class="reports">
        <li><a href="{ROOT}/newsroom/results-3q.html">Third-quarter {YEAR} results <small>18 Nov {YEAR}</small></a></li>
        <li>Annual report {YEAR}-1 <small>Sample, not a file</small></li>
        <li>Sustainability report {YEAR}-1 <small>Sample, not a file</small></li>
        <li>Form 10-K {YEAR}-1 <small>Sample, not a file</small></li>
      </ul>
    </div>
    <div>
      <h2>Share information</h2>
      <div class="facts">
        <div class="fact"><b>HBEN</b><span>Sample ticker. Not listed on any exchange.</span></div>
        <div class="fact"><b>86.40</b><span>Sample close, 18 November {YEAR}</span></div>
        <div class="fact"><b>$0.42</b><span>Sample quarterly dividend</span></div>
        <div class="fact"><b>Houston</b><span>Investor relations, 18 Calder Plaza</span></div>
      </div>
      <p class="note">Questions about this demo can be sent from the <a href="{ROOT}/about/#contact">contact form</a>. There is no investor relations desk, because the company is fictional.</p>
    </div>
  </div>
</section>
</main>
"""
    return page("Investors | Harrow Basin Energy",
                "Sample earnings, dividend, and share quotation for a fictional energy company. Not a real listing.",
                "investors/", body, hero_img="dusk")


def newsroom():
    body = f"""
<main id="main">
{hero("channel","Newsroom",
      "Press notes and operating updates. Every item on this page is written for this website demo.",
      kicker="News", page=True, pri=True)}
<section class="sec">
  <div class="wrap">
    <p class="intro">Each item is a full sample article. Categories mark the kind of note. All of it is fictional.</p>
    {news_grid(ARTICLES, 6)}
  </div>
</section>
</main>
"""
    return page("Newsroom | Harrow Basin Energy",
                "Sample press releases and operating notes for a fictional energy company.",
                "newsroom/", body, hero_img="channel")


def careers():
    jobs = [
        ("Reservoir engineer", "Houston, Texas", "Upstream"),
        ("Offshore production supervisor", "Gulf of Mexico", "Upstream"),
        ("Plant operator", "Gulf Coast Manufacturing", "Products"),
        ("Land professional", "Calder Flat, Texas", "Upstream"),
        ("Maintenance technician", "Gulf Coast Manufacturing", "Products"),
        ("Health and safety specialist", "Houston, Texas", "Corporate"),
    ]
    lis = "".join(
        f"<li><b>{esc(t)}</b><span>{esc(loc)} · {esc(line)}</span><a class=\"btn line\" href=\"#apply\">Apply</a></li>"
        for t, loc, line in jobs
    )
    body = f"""
<main id="main">
{hero("twilight","Careers",
      "Work in the field, at the plant, offshore, or in the Houston office. The jobs below are samples for this demo.",
      kicker="People", page=True, pri=True)}
<section class="sec">
  <div class="wrap">
    <h2>Open roles</h2>
    <p class="intro">These listings are samples. There is no real hiring behind them. If you send the form, it stays in your browser.</p>
    <ul class="jobs">{lis}</ul>
  </div>
</section>
<section class="sec band" id="apply">
  <div class="wrap">
    <h2>Apply</h2>
    <p class="note">This form does not send an application. It is here to show how a careers page can work.</p>
    <form data-demo-form novalidate>
      <label>Name <input name="name" required autocomplete="name"></label>
      <label>Email <input name="email" type="email" required autocomplete="email"></label>
      <label>Role
        <select name="role" required>
          <option value="">Select a role</option>
          {''.join(f'<option>{esc(t)} — {esc(loc)}</option>' for t, loc, _ in jobs)}
        </select>
      </label>
      <label>Note <textarea name="note" maxlength="1000"></textarea></label>
      <button class="btn solid" type="submit">Submit</button>
    </form>
    <div class="ok" role="status">Thank you. In a live site, this would go to a recruiting inbox. This is a demo, so nothing was sent.</div>
  </div>
</section>
</main>
"""
    return page("Careers | Harrow Basin Energy",
                "Sample jobs at a fictional energy company. Applications on this page are not sent.",
                "careers/", body, hero_img="twilight")


def about():
    body = f"""
<main id="main">
{hero("twilight","The company",
      "Harrow Basin Energy started as a West Texas producer in 1987. It is now based in Houston and works as an integrated energy company.",
      kicker="About", page=True, pri=True)}
<section class="sec">
  <div class="wrap split">
    <div>
      <h2>A short history</h2>
      <p>The first wells were drilled near Calder Flat, a fictional town in West Texas, in 1987. For years the company was a private producer in the Permian Basin. It later added Gulf of Mexico production, a Gulf Coast manufacturing site, and a handful of positions abroad.</p>
      <p>The company, the offices, the phones, and the people named on this site are made up. It is a website concept by Martial Systems LLC, operating as Martial Web Studios.</p>
    </div>
    <div class="facts">
      <div class="fact"><b>1987</b><span>Founded in Calder Flat, Texas</span></div>
      <div class="fact"><b>Houston</b><span>Headquarters today</span></div>
      <div class="fact"><b>Integrated</b><span>Upstream, products, gas and LNG</span></div>
      <div class="fact"><b>Fictional</b><span>Not a real operating company</span></div>
    </div>
  </div>
</section>
<section class="sec band" id="contact">
  <div class="wrap">
    <h2>Contact</h2>
    <div class="office">
      <div>
        <h3>Headquarters</h3>
        <p>Harrow Basin Energy Company<br>18 Calder Plaza, 30th Floor<br>Houston, TX 77002</p>
        <p>Office <a href="tel:+17135550140">(713) 555-0140</a><br>
        Email <a href="mailto:info@harrowbasin.example">info@harrowbasin.example</a></p>
      </div>
      <div>
        <h3>Calder Flat field office</h3>
        <p>118 W. Depot Street<br>Calder Flat, TX 79700</p>
        <p>Office <a href="tel:+14325550140">(432) 555-0140</a><br>
        24-hour incident line <a href="tel:+14325550199">(432) 555-0199</a></p>
      </div>
    </div>
    <p class="note" style="margin-top:24px">The addresses and numbers are fictional. The form below does not send a message.</p>
    <form data-demo-form novalidate>
      <label>Name <input name="name" required autocomplete="name"></label>
      <label>Email <input name="email" type="email" required autocomplete="email"></label>
      <label>Message <textarea name="message" required maxlength="2000"></textarea></label>
      <button class="btn solid" type="submit">Send</button>
    </form>
    <div class="ok" role="status">Thank you. In a live site, this would go to an office inbox. This is a demo, so nothing was sent.</div>
  </div>
</section>
</main>
"""
    return page("About | Harrow Basin Energy",
                "History and contact details for Harrow Basin Energy, a fictional integrated energy company based in Houston.",
                "about/", body, hero_img="twilight")


def credits():
    rows = [
        ("Houston Ship Channel aerial, 2014 (home hero, news, products)",
         "Carol M. Highsmith. Library of Congress, Prints & Photographs Division, LC-DIG-highsm-28793 (LCCN 2014632279). Public domain."),
        ("Refinery storage tanks near Houston, Texas (What we do, Products)",
         "Carol M. Highsmith. Library of Congress, LC-DIG-highsm-16355 (LCCN 2011633531). Public domain."),
        ("Dusk skyline of Houston, Texas (Investors)",
         "Carol M. Highsmith. Library of Congress, LCCN 2014631881. Public domain."),
        ("Twilight in Houston, Texas (Careers, About)",
         "Carol M. Highsmith. Library of Congress, LCCN 2011630910. Public domain."),
        ("Pumpjacks in a cotton field, Andrews County, Texas",
         "Zorin09. Wikimedia Commons. CC BY 3.0."),
        ("Sunset south of Midland, Texas",
         "Eric Kounce. Public domain."),
        ("Platform Holly, offshore California (cinematic platform views)",
         "Glenn Beltz. Flickr, via Wikimedia Commons. CC BY 2.0."),
        ("Offshore oil and gas production platforms (Gulf of Mexico tile)",
         "Bureau of Safety and Environmental Enforcement (BSEE). Public domain."),
        ("Oil tanker at sunset, Port of Tinos, Greece",
         "Jules Verne Times Two. Wikimedia Commons. CC BY-SA 4.0."),
        ("Pronghorn on the High Plains (Rita Blanca area)",
         "Larry Lamsa. Wikimedia Commons. CC BY 2.0."),
        ("Rural pumpjack portrait, used on Upstream tiles",
         "Carol M. Highsmith. Library of Congress, LCCN 2011631085. Public domain."),
        ("Pumpjack, Gray County, Texas (news thumbnails)",
         "Carol M. Highsmith. Library of Congress, LCCN 2014633734. Public domain. The word Lufkin on the beam is a manufacturer’s mark, not an operator’s."),
    ]
    dl = "".join(f"<dt>{esc(t)}</dt><dd>{esc(d)}</dd>" for t, d in rows)
    body = f"""
<main id="main">
<section class="sec">
  <div class="wrap">
    <p class="kicker" style="color:var(--muted)">About this site</p>
    <h2>Photo credits</h2>
    <p class="intro">Photographs are self-hosted. They are used under the licenses below. They are not captioned on the pages themselves. None of the facilities shown belong to Harrow Basin Energy, which is a fictional company.</p>
    <dl class="credits">{dl}</dl>
    <p class="note" style="margin-top:28px">This website is a concept by Martial Systems LLC, operating as Martial Web Studios. It is not affiliated with any real energy company. <a href="{ROOT}/">Back to the home page</a>.</p>
  </div>
</section>
</main>
"""
    return page("Photo credits | Harrow Basin Energy",
                "Licences and credits for the photographs used on the Harrow Basin Energy website concept.",
                "credits/", body)


def not_found():
    body = f"""
<main id="main">
<section class="sec">
  <div class="wrap">
    <p class="kicker" style="color:var(--muted)">Error</p>
    <h2>Page not found</h2>
    <p class="intro">That address is not on this site.</p>
    <p><a class="btn solid" href="{ROOT}/">Harrow Basin Energy home</a></p>
  </div>
</section>
</main>
"""
    extra = f'<base href="{ROOT}/">'
    return page("Page not found | Harrow Basin Energy",
                "That address is not on this site.",
                "404.html", body, extra)


def related_articles(art, n=3):
    same = [x for x in ARTICLES if x["slug"] != art["slug"] and x["category"] == art["category"]]
    other = [x for x in ARTICLES if x["slug"] != art["slug"] and x["category"] != art["category"]]
    return (same + other)[:n]


def article_page(art):
    paras = [f"<p>{esc(p)}</p>" for p in art["body"]]
    insert_at = 2 if len(paras) > 2 else 1
    pull = (
        f'<blockquote class="pull">{esc(art["quote"])}'
        f'<cite>{esc(art["cite"])}</cite></blockquote>'
    )
    paras.insert(insert_at, pull)
    related = news_grid(related_articles(art), 3)
    body = f"""
<main id="main">
  <article>
    <div class="wrap article-head">
      <p class="cat">{esc(art["category"])}</p>
      <h1>{esc(art["title"])}</h1>
      <p class="dateline">{esc(art["date"])}</p>
      <p class="note">This article was written for a fictional company, as a website concept. The figures and people in it are samples.</p>
    </div>
    <div class="wrap article-photo">{pic(art["img"], art["img_alt"], WIDE, "(min-width: 1360px) 1360px, 100vw", lazy=False, pri=True)}</div>
    <div class="wrap">
      <div class="article-body">
        {''.join(paras)}
      </div>
      <div class="article-tools">
        <a class="btn line" href="{ROOT}/newsroom/">Back to the newsroom</a>
        <button class="btn solid" type="button" data-copy-link>Copy link</button>
      </div>
    </div>
  </article>
  <section class="sec band">
    <div class="wrap">
      <div class="sec-head">
        <h2>Related</h2>
        <a class="more" href="{ROOT}/newsroom/">All news</a>
      </div>
      {related}
    </div>
  </section>
</main>
"""
    return page(
        f"{art['title']} | Harrow Basin Energy",
        art["summary"],
        f"newsroom/{art['slug']}.html",
        body,
        extra=preload_hero(art["img"], sizes="(min-width: 1360px) 1360px, 100vw"),
    )


PAGES = {
    "index.html": home,
    "what-we-do/index.html": what_we_do,
    "what-we-do/upstream.html": upstream,
    "what-we-do/products.html": products,
    "sustainability/index.html": sustainability,
    "investors/index.html": investors,
    "newsroom/index.html": newsroom,
    "careers/index.html": careers,
    "about/index.html": about,
    "credits/index.html": credits,
    "404.html": not_found,
}


SITEMAP_PATHS = [
    "",
    "what-we-do/",
    "what-we-do/upstream.html",
    "what-we-do/products.html",
    "sustainability/",
    "investors/",
    "newsroom/",
    "newsroom/results-3q.html",
    "newsroom/permian-wells.html",
    "newsroom/gulf-turnaround.html",
    "newsroom/interim-cfo.html",
    "newsroom/methane-survey.html",
    "newsroom/scholarship.html",
    "careers/",
    "about/",
    "credits/",
]


def write_support():
    (HERE / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n"
        f"Sitemap: https://martialsystems.github.io{ROOT}/sitemap.xml\n"
    )
    urls = "\n".join(
        f"  <url><loc>https://martialsystems.github.io{ROOT}/{p}</loc></url>"
        for p in SITEMAP_PATHS
    )
    (HERE / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls}\n</urlset>\n"
    )


def main():
    # Fix locale panel: CSS, not hidden attribute
    global header
    _header = header

    # remove leftover brochure pages and chat
    for name in [
        "operations.html", "safety.html", "contact.html",
        "chat-widget.js", "chat-config.json",
    ]:
        p = HERE / name
        if p.exists():
            p.unlink()
            print("removed", name)

    write_support()
    pages = dict(PAGES)
    for art in ARTICLES:
        pages[f"newsroom/{art['slug']}.html"] = (lambda a=art: article_page(a))
    for rel, fn in pages.items():
        dest = HERE / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        html = fn()
        # locale panel should not be hidden; CSS hides it until .open
        html = html.replace('<div class="locale-panel" hidden>', '<div class="locale-panel">')
        dest.write_text(html)
        print("wrote", rel, "bytes", dest.stat().st_size)
    print("done")


if __name__ == "__main__":
    main()
