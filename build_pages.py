#!/usr/bin/env python3
"""build_pages.py — Amália Mediterranean Raw Bar (Doylestown PA), template v2, card t_01918944.
Custom identity: "fado & azulejo" — deep garnet/oxblood hero (the press's moody red lighting +
Douro wine), cream paper body (honey-colored floors), cobalt-and-white azulejo grid (the raw-bar
tile), olive-green + honey accents (olive walls). Oyster-line glyph, wave dividers. No builder
runtime, no third-party JS.
Facts ONLY from: Inquirer 2026-11-25 review (inquirer.com/food/restaurants/amalia-
doylestown-portuguese-cooking-20261125.html: concept, chef bio, dishes + menu ranges, 92 seats,
interior, BYOB + wine notes, name homage, hours close); Visit Bucks County CVB listing
(visitbuckscounty.com/listing/amalia-mediterranean-raw-bar/8918/: open lunch & dinner seven
days a week, daily specials, published owner email nancy@amalia52.com); FB Page intro + IG bio
(phone 215-602-7555, Sunday 1-9 corroborated); Nominatim geocode 40.310321,-75.128965.
Built 2026-11-28. <!-- BUILT-2026-11-28 --> marker per ruling uid 3034."""
import os, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(HERE, "public")
ORIGIN = "https://amalia-mediterranean-raw-bar-demo.up.railway.app"

SITE = "Amália Mediterranean Raw Bar"
SHORT = "Amália"
CITY = "Doylestown, Pennsylvania"
EMAIL = "nancy@amalia52.com"
MAILTO = "mailto:" + EMAIL
TEL = "+121****7555"
TEL_TXT = "(215) 602-7555"
ADDR1 = "52 E. State Street"
ADDR_FULL = "52 E. State Street, Doylestown, PA 18901"
IG = "https://www.instagram.com/amalia_18901/"
IG_H = "@amalia_18901"
FB = "https://www.facebook.com/amalia18901"
OG_URL = ORIGIN + "/og.png"
LAT, LON = 40.310321, -75.128965
MAPQ = "https://www.google.com/maps?q=52+E+State+St,+Doylestown,+PA+18901&output=embed"
NEWS_LINE = "Menus & specials announcements: Instagram " + IG_H
NEWS_LINE_SHORT = "Menus and specials announced on Instagram"

def esc(s): return html.escape(str(s), quote=True)

# ---------------- shared chrome ----------------
OYSTER_GLYPH = ('<svg class="mark" viewBox="0 0 44 30" width="30" height="21" aria-hidden="true" focusable="false">'
 '<path d="M3 17C3 8.5 12.5 3 22 3C31.5 3 41 8.5 41 17C41 20.5 39 23 36 23C31 23 30 19 22 19C14 19 13 23 8 23C5 23 3 20.5 3 17Z" fill="none" stroke="#f6efe2" stroke-width="2.2" stroke-linejoin="round"/>'
 '<path d="M8 12.5C12 8.5 32 8.5 36 12.5" fill="none" stroke="#d9a45a" stroke-width="2.2" stroke-linecap="round"/>'
 '<circle cx="22" cy="12" r="2.4" fill="#3f7ec4"/></svg>')

WAVE = ('<svg class="wave" viewBox="0 0 1200 26" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
 '<path d="M0 20 C 100 8, 200 8, 300 20 S 500 32, 600 20 S 800 8, 900 20 S 1100 32, 1200 20" fill="none" stroke="currentColor" stroke-width="2.4"/>'
 '<path d="M0 10 C 100 -2, 200 -2, 300 10 S 500 22, 600 10 S 800 -2, 900 10 S 1100 22, 1200 10" fill="none" stroke="currentColor" stroke-width="1.2" opacity=".45"/></svg>')

def head(title, path, desc, ld=None):
    ld_block = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    return f'''<!DOCTYPE html>
<!-- BUILT-2026-11-28 -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{ORIGIN}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(SITE)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{ORIGIN}{path}">
<meta property="og:image" content="{OG_URL}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{OG_URL}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{ld_block}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site">
  <a class="brand" href="/">{OYSTER_GLYPH}<span>Am{esc('á')}lia <em>Mediterranean&nbsp;Raw&nbsp;Bar</em></span></a>
  <nav aria-label="Main">
    <a href="/menu">Menu</a>
    <a href="/raw-bar">Raw bar</a>
    <a href="/portuguese-kitchen">Kitchen</a>
    <a href="/byob">BYOB</a>
    <a href="/visit">Visit</a>
    <a href="/contact">Contact</a>
    <a class="btn call" href="tel:{TEL}">Call {esc(TEL_TXT)}</a>
  </nav>
</header>
<main id="main">
'''

FOOTER = f'''</main>
<footer class="site">
  <div class="fwrap">
    <p class="fbrand">{OYSTER_GLYPH} {esc(SITE)} — a Portuguese kitchen, a full raw bar, and BYOB in downtown Doylestown, Pennsylvania.</p>
    <address class="fnap">{esc(ADDR_FULL)} · <a href="tel:{TEL}">{esc(TEL_TXT)}</a> · <a href="{MAILTO}">{EMAIL}</a> · <a href="{IG}">Instagram {esc(IG_H)}</a> · <a href="{FB}">Facebook</a></address>
    <p class="fhrs">Open daily for lunch &amp; dinner · Mon–Thu 11:30 a.m.–9 p.m. · Fri–Sat 11:30 a.m.–10 p.m. · Sun 1 p.m.–9 p.m.</p>
    <p class="footline">Courtyard off State Street · Doylestown, Pennsylvania</p>
  </div>
</footer>
</body>
</html>
'''

def MAPBLOCK(id_, h=380):
    return (f'<div class="mapcell"><iframe title="Map showing {esc(SITE)} at {esc(ADDR1)}, Doylestown, PA 18901" '
            f'src="{MAPQ}" width="100%" height="{h}" style="border:0;border-radius:12px" referrerpolicy="no-referrer-when-downgrade" '
            f'tabindex="0" loading="eager"></iframe></div>')

# ---------------- JSON-LD pieces ----------------
GEO = {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LON}
POSTAL = {"@type": "PostalAddress", "streetAddress": "52 E. State Street", "addressLocality": "Doylestown",
          "addressRegion": "PA", "postalCode": "18901", "addressCountry": "US"}

def ld_restaurant(url_root):
    return {
        "@type": "Restaurant", "@id": url_root + "/#restaurant",
        "name": SITE, "url": url_root + "/",
        "servesCuisine": ["Portuguese", "Mediterranean", "Seafood"],
        "telephone": "+1-215-602-7555", "email": EMAIL, "image": OG_URL,
        "priceRange": "$7–$43",
        "address": POSTAL, "geo": GEO, "foundingDate": "2026-11",
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"],
             "opens": "11:30", "closes": "21:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Friday", "Saturday"],
             "opens": "11:30", "closes": "22:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Sunday", "opens": "13:00", "closes": "21:00"},
        ],
        "sameAs": [IG, FB],
    }

def ld_webpage(name, path, desc, about_restaurant=False, crumbs=False):
    node = {"@type": "WebPage", "@id": ORIGIN + path + "#webpage", "url": ORIGIN + path,
            "name": name, "description": desc, "inLanguage": "en", "isPartOf": {"@id": ORIGIN + "/#website"}}
    if about_restaurant: node["about"] = {"@id": ORIGIN + "/#restaurant"}
    if crumbs: node["breadcrumb"] = {"@id": ORIGIN + path + "#bread"}
    return node

WEBSITE_ORG = {"@type": "FoodEstablishment", "@id": ORIGIN + "/#website", "name": SITE, "url": ORIGIN + "/",
               "alternateName": "Amália Mediterranean Raw Bar Doylestown"}

def ld_crumbs(path, items):
    el = [{"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + u}
          for i, (n, u) in enumerate(items)]
    return {"@type": "BreadcrumbList", "@id": ORIGIN + path + "#bread", "itemListElement": el}

def ld_service(name, path, stype, desc):
    return {"@type": "Service", "@id": ORIGIN + path + "#service", "name": name,
            "serviceType": stype, "description": desc,
            "areaServed": {"@type": "City", "name": "Doylestown, Pennsylvania"},
            "provider": {"@id": ORIGIN + "/#restaurant"}, "url": ORIGIN + path}

def ld_graph(parts): return {"@context": "https://schema.org", "@graph": parts}

# ---------------- menu data (names + section ranges from the Inquirer review) ----------------
STARTERS = [
    ("Chouriço assado", "Portuguese sausage, flamed and sliced tableside"),
    ("Caldo verde", "the classic kale and potato soup"),
    ("Clams with garlic, cilantro and lemon", ""),
    ("Spanish-style octopus", ""),
    ("Lobster escargot", "in white wine butter"),
]
ENTREES = [
    ("Arroz de pato", "shredded duck and chouriço, baked under a golden crust"),
    ("Arroz de polvo", "octopus simmered in seafood broth"),
    ("Roast pork shank", "with clams and potato crisps"),
    ("Clay-pot chicken", ""),
    ("Short rib", "topped with a poached egg"),
    ("Branzino", "whole or filleted"),
    ("Mariscada", "shrimp, mussels, squid and clams in a garlicky red sauce"),
]

def dish_items(rows):
    return [{"@type": "MenuItem", "name": n} for n, _ in rows]

# ---------------- pages ----------------
def page_home():
    ld = ld_graph([
        ld_restaurant(ORIGIN),
        {"@type": "WebSite", "@id": ORIGIN + "/#website", "url": ORIGIN + "/", "name": SITE,
         "publisher": {"@id": ORIGIN + "/#restaurant"}},
        ld_webpage("Home — " + SITE, "/", "Portuguese kitchen, full raw bar and BYOB in a courtyard off "
                   "State Street in downtown Doylestown, PA. Open daily for lunch and dinner. "
                   "52 E. State Street · " + TEL_TXT + ".", about_restaurant=True),
    ])
    return head("Amália Mediterranean Raw Bar — Portuguese Seafood & Raw Bar, Doylestown PA", "/",
                "Portuguese kitchen, full raw bar and BYOB in a courtyard off State Street in downtown "
                "Doylestown, PA. Seafood, traditional rice dishes and slow-cooked meats, open daily for "
                "lunch and dinner.", ld) + f'''
<section class="hero">
  <div class="hero-in">
    <p class="eyebrow gold">Doylestown · Bucks County, Pennsylvania</p>
    <h1>Am{esc('á')}lia<br><em>Mediterranean Raw Bar</em></h1>
    <p class="hero-sub">A Portuguese kitchen and a full raw bar in a courtyard off State Street —
    seafood, traditional rice dishes, slow-cooked meats. <strong>BYOB.</strong></p>
    <p class="cta-row">
      <a class="btn solid olive" href="/menu">See the menu</a>
      <a class="btn ghost" href="tel:{TEL}">Call {esc(TEL_TXT)}</a>
    </p>
    <p class="hero-meta">Open daily for lunch &amp; dinner · {esc(ADDR1)}, Doylestown</p>
  </div>
  <div class="hero-azulejo azulejo" aria-hidden="true"></div>
</section>
{WAVE}
<section class="sec">
  <div class="wrap grid-2">
    <div>
      <p class="eyebrow">The room and the story</p>
      <h2>A Portuguese table, forty years in the making</h2>
      <p>Chef-owner David Marques — a child of Portuguese immigrants who spent four decades in
      Philadelphia restaurants — opened {esc(SHORT)} in early November 2026 in a courtyard off State
      Street in downtown Doylestown. The menu is built around the food he grew up eating: seafood,
      Portuguese classics, traditional rice dishes, and slow-cooked meats.</p>
      <p>The name carries two generations. Fado legend Am{esc('á')}lia Rodrigues gave the chef&rsquo;s
      youngest daughter her middle name — and she asked her father to name the restaurant after her.</p>
      <p class="muted">{esc(NEWS_LINE)}.</p>
    </div>
    <aside class="facts-card">
      <h3>Am{esc('á')}lia at a glance</h3>
      <ul class="facts">
        <li><b>Open since</b> early November 2026</li>
        <li><b>Kitchen</b> Portuguese &amp; Mediterranean seafood</li>
        <li><b>Raw bar</b> oysters, lobsters, whole fish</li>
        <li><b>BYOB</b> bring your own bottle</li>
        <li><b>Seats</b> 92 across two rooms</li>
        <li><b>Menu ranges</b> starters $7–$29 · salads $12–$22 · entrées $31–$43</li>
      </ul>
      <p class="cta-row"><a class="btn line" href="/visit">Hours &amp; directions</a></p>
    </aside>
  </div>
</section>
<section class="sec band">
  <div class="wrap">
    <p class="eyebrow gold">Three ways to eat here</p>
    <h2>Raw bar first, Portuguese kitchen close behind</h2>
    <div class="feature-grid">
      <a class="feature" href="/raw-bar">
        {OYSTER_GLYPH}<span class="fnum">01</span>
        <h3>The raw bar</h3>
        <p>Blue-and-white tiled, oversized pendant lights, and a display of oysters, lobsters and whole fish.</p>
        <span class="more">See the raw bar →</span>
      </a>
      <a class="feature" href="/portuguese-kitchen">
        {OYSTER_GLYPH}<span class="fnum">02</span>
        <h3>Rice dishes &amp; slow mains</h3>
        <p>Arroz de pato, arroz de polvo, clay-pot chicken, short rib with a poached egg — low-and-slow cooking.</p>
        <span class="more">Meet the kitchen →</span>
      </a>
      <a class="feature" href="/byob">
        {OYSTER_GLYPH}<span class="fnum">03</span>
        <h3>BYOB</h3>
        <p>Bring the bottle you want. The critic&rsquo;s pairing notes: Alvarinho, Baga, a Douro red.</p>
        <span class="more">BYOB details →</span>
      </a>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <p class="eyebrow">On the menu tonight</p>
    <h2>Start where a Portuguese kitchen starts</h2>
    <ul class="dish-grid">
      <li class="dish"><b>Chouriço assado</b><span>Portuguese sausage, flamed and sliced tableside</span></li>
      <li class="dish"><b>Arroz de pato</b><span>shredded duck and chouriço, baked under a golden crust</span></li>
      <li class="dish"><b>Arroz de polvo</b><span>octopus simmered in seafood broth</span></li>
      <li class="dish"><b>Caldo verde</b><span>the classic kale and potato soup</span></li>
      <li class="dish"><b>Lobster escargot</b><span>in white wine butter</span></li>
      <li class="dish"><b>Mariscada</b><span>shrimp, mussels, squid and clams in a garlicky red sauce</span></li>
    </ul>
    <p class="cta-row"><a class="btn solid garnet" href="/menu">Full menu &amp; prices</a>
    <a class="btn line" href="/contact">Ask about tonight</a></p>
  </div>
</section>
<section class="quote-band">
  <div class="wrap">
    <blockquote>{WAVE}<p>&ldquo;I decided I wanted to do a Portuguese restaurant because I&rsquo;m Portuguese.&rdquo;</p>
    <cite>— David Marques, chef-owner · quoted by the Philadelphia Inquirer, November 25, 2026</cite></blockquote>
  </div>
</section>
<section class="sec band">
  <div class="wrap grid-2">
    <div>
      <p class="eyebrow gold">Find us</p>
      <h2>In the courtyard at 52 E. State Street</h2>
      <p>{esc(SHORT)} sits in a courtyard off State Street in downtown Doylestown, near the Bucks
      County courthouse. Lunch and dinner share the same menu, seven days a week.</p>
      <table class="hours">
        <tr><td>Monday – Thursday</td><td>11:30 a.m. – 9:00 p.m.</td></tr>
        <tr><td>Friday &amp; Saturday</td><td>11:30 a.m. – 10:00 p.m.</td></tr>
        <tr><td>Sunday</td><td>1:00 p.m. – 9:00 p.m.</td></tr>
      </table>
      <p class="cta-row"><a class="btn solid olive" href="/contact">Message us</a>
      <a class="btn line" href="/visit">Directions &amp; FAQ</a></p>
    </div>
    <div class="fmap">
      {MAPBLOCK("home-map", 340)}
      <p class="mapnote">{esc(ADDR_FULL)} · <a href="tel:{TEL}">{esc(TEL_TXT)}</a></p>
    </div>
  </div>
</section>
''' + FOOTER

def page_menu():
    ld = ld_graph([
        ld_restaurant(ORIGIN),
        {"@type": "Menu", "@id": ORIGIN + "/menu#menu", "name": "Amália — Lunch & Dinner Menu",
         "inCategory": {"@id": ORIGIN + "/#restaurant"}, "url": ORIGIN + "/menu",
         "hasMenuSection": [
             {"@type": "MenuSection", "name": "Starters", "description": "Starters run $7 to $29.",
              "hasMenuItem": dish_items(STARTERS)},
             {"@type": "MenuSection", "name": "Salads", "description": "Salads run $12 to $22."},
             {"@type": "MenuSection", "name": "Entrées", "description": "Entrées run $31 to $43.",
              "hasMenuItem": dish_items(ENTREES)},
         ]},
        ld_service("Lunch &amp; dinner menu — " + SITE, "/menu", "Restaurant menu",
                   "Starters, salads and entrées served at lunch and dinner, with specials changing daily."),
        ld_crumbs("/menu", [("Home", "/"), ("Menu", "/menu")]),
    ])
    def rows(items):
        out = []
        for n, d in items:
            if d: out.append(f'<li class="dish"><b>{esc(n)}</b><span>{esc(d)}</span></li>')
            else: out.append(f'<li class="dish"><b>{esc(n)}</b></li>')
        return "\n      ".join(out)
    return head("Menu — Amália Mediterranean Raw Bar, Doylestown PA", "/menu",
                "Lunch and dinner share one menu at Amália: starters $7–$29, salads $12–$22, entrées "
                "$31–$43 — chouriço assado, arroz de pato, arroz de polvo, mariscada and more. BYOB.", ld) + f'''
<section class="pagehead slim"><div class="wrap">
  <p class="eyebrow">The menu</p>
  <h1>Seafood first, Portuguese at heart</h1>
  <p class="lead">{esc(SHORT)} serves the same menu at lunch and dinner, every day, with a full raw
  bar and specials changing daily. Starters run <strong>$7 to $29</strong>, salads <strong>$12 to
  $22</strong>, and entrées <strong>$31 to $43</strong>. Prices as reviewed by the Philadelphia
  Inquirer on November 25, 2026.</p>
</div></section>
<section class="sec"><div class="wrap">
  <h2 class="menu-head">Starters <span class="range">$7 – $29</span></h2>
  <ul class="dish-grid">
      {rows(STARTERS)}
  </ul>
  <h2 class="menu-head">Salads <span class="range">$12 – $22</span></h2>
  <ul class="dish-grid">
      <li class="dish"><b>Garden salads</b><span>served at lunch and dinner on the same menu</span></li>
  </ul>
  <h2 class="menu-head">Entrées <span class="range">$31 – $43</span></h2>
  <ul class="dish-grid">
      {rows(ENTREES)}
  </ul>
  <div class="note-card">
    <h3>Good to know</h3>
    <p><strong>It&rsquo;s BYOB.</strong> Bring whatever you&rsquo;d like to drink — the
    critic&rsquo;s pairing suggestions are on the <a href="/byob">BYOB page</a>.</p>
    <p>On the way: a daytime selection of Portuguese sandwiches, barbecue chicken and lighter
    dishes, plus occasional pasta specials from the chef&rsquo;s years in Italian kitchens.</p>
  </div>
  <p class="cta-row"><a class="btn solid garnet" href="tel:{TEL}">Call {esc(TEL_TXT)}</a>
  <a class="btn line" href="/contact">Send a message</a></p>
</div></section>
''' + FOOTER

def page_raw_bar():
    ld = ld_graph([
        ld_restaurant(ORIGIN),
        ld_service("Raw bar &amp; shellfish — " + SITE, "/raw-bar", "Raw bar & shellfish",
                   "Oysters, lobsters and whole fish on display at a blue-and-white tiled raw bar, "
                   "plus shellfish-forward plates."),
        ld_webpage("Raw bar — " + SITE, "/raw-bar",
                   "The raw bar at Amália: oysters, lobsters and whole fish under oversized pendant "
                   "lights, with clams, octopus, lobster escargot and mariscada on the menu.",
                   about_restaurant=True, crumbs=True),
        ld_crumbs("/raw-bar", [("Home", "/"), ("Raw bar", "/raw-bar")]),
    ])
    return head("Raw Bar, Oysters & Shellfish — Amália, Doylestown PA", "/raw-bar",
                "Amália's raw bar: blue-and-white azulejo tile, oversized pendant lights, and "
                "displays of oysters, lobsters and whole fish — in downtown Doylestown, PA.", ld) + f'''
<section class="pagehead slim azulejo-top"><div class="wrap">
  <p class="eyebrow">01 · The raw bar</p>
  <h1>The brightest corner of the room</h1>
  <p class="lead">Blue-and-white patterned tile, oversized pendant lights, and displays of oysters,
  lobsters, and whole fish — {esc(SHORT)}&rsquo;s raw bar is built for shellfish, and the menu
  runs from the case out.</p>
</div></section>
<section class="sec"><div class="wrap">
  <h2>At the bar</h2>
  <ul class="dish-grid">
    <li class="dish"><b>Oysters</b><span>on display at the bar</span></li>
    <li class="dish"><b>Lobsters</b><span>on display at the bar</span></li>
    <li class="dish"><b>Whole fish</b><span>on display at the bar</span></li>
    <li class="dish"><b>Lobster escargot</b><span>in white wine butter</span></li>
    <li class="dish"><b>Clams with garlic, cilantro and lemon</b></li>
    <li class="dish"><b>Spanish-style octopus</b></li>
    <li class="dish"><b>Mariscada</b><span>shrimp, mussels, squid and clams in a garlicky red sauce</span></li>
    <li class="dish"><b>Branzino</b><span>whole or filleted</span></li>
  </ul>
  <div class="note-card">
    <h3>And beside the kitchen</h3>
    <p>A charcuterie table sits off the kitchen holding an 800-day-aged prosciutto di Parma and a
    hefty wedge of Grana Padano, ready for slicing.</p>
  </div>
  <p class="cta-row"><a class="btn solid garnet" href="/menu">See the full menu</a>
  <a class="btn line" href="tel:{TEL}">Call {esc(TEL_TXT)}</a></p>
</div></section>
''' + FOOTER

def page_kitchen():
    ld = ld_graph([
        ld_restaurant(ORIGIN),
        ld_service("Portuguese rice dishes &amp; slow-cooked mains — " + SITE, "/portuguese-kitchen",
                   "Portuguese kitchen",
                   "Arroz de pato, arroz de polvo, clay-pot chicken, short rib and other "
                   "low-and-slow Portuguese mains, cooked by chef-owner David Marques."),
        ld_webpage("Portuguese kitchen — " + SITE, "/portuguese-kitchen",
                   "Two Portuguese rice dishes anchor the entrees at Amalia, beside slow-cooked "
                   "mains — the cooking of chef-owner David Marques, a child of Portuguese "
                   "immigrants.", about_restaurant=True, crumbs=True),
        ld_crumbs("/portuguese-kitchen", [("Home", "/"), ("Kitchen", "/portuguese-kitchen")]),
    ])
    return head("Portuguese Rice Dishes & Slow-Cooked Mains — Amália, Doylestown PA", "/portuguese-kitchen",
                "Arroz de pato, arroz de polvo, clay-pot chicken, roast pork shank and short rib — "
                "Portuguese rice dishes and slow-cooked mains at Amália, Doylestown PA.", ld) + f'''
<section class="pagehead slim"><div class="wrap">
  <p class="eyebrow">02 · The kitchen</p>
  <h1>Portuguese rice dishes &amp; slow-cooked mains</h1>
  <p class="lead">Two rice dishes anchor the entrées — <em>arroz de pato</em>, baked with shredded
  duck and chouriço under a golden crust, and <em>arroz de polvo</em>, octopus simmered in seafood
  broth — beside a table built for low-and-slow cooking.</p>
</div></section>
<section class="sec"><div class="wrap">
  <ul class="dish-grid">
    <li class="dish"><b>Arroz de pato</b><span>shredded duck and chouriço, baked under a golden crust</span></li>
    <li class="dish"><b>Arroz de polvo</b><span>octopus simmered in seafood broth</span></li>
    <li class="dish"><b>Roast pork shank</b><span>with clams and potato crisps</span></li>
    <li class="dish"><b>Clay-pot chicken</b></li>
    <li class="dish"><b>Short rib</b><span>topped with a poached egg</span></li>
    <li class="dish"><b>Chouriço assado</b><span>Portuguese sausage, flamed and sliced tableside</span></li>
    <li class="dish"><b>Caldo verde</b><span>the classic kale and potato soup</span></li>
  </ul>
</div></section>
<section class="sec band"><div class="wrap grid-2">
  <div>
    <p class="eyebrow gold">The chef</p>
    <h2>David Marques</h2>
    <p>Marques grew up in Olney and Northeast Philadelphia, the child of Portuguese immigrants. He
    started at sixteen in South Philadelphia at Dante &amp; Luigi&rsquo;s — old-school cooks, he calls
    them — then trained at the Restaurant School at Walnut Hill College.</p>
    <p>At twenty-two he took what should have been a three-month consulting stint at Food&amp;Rock, a
    Hard Rock Cafe-inspired restaurant in Porto. He stayed four and a half years. Back in
    Philadelphia he was chef-partner of two suburban Italian restaurants, including La Voglia, before
    opening {esc(SHORT)} — finally cooking the food he grew up eating.</p>
    <p class="muted">He still visits Portugal regularly, and keeps a home there.</p>
  </div>
  <aside class="facts-card">
    <h3>Drawn on his CV</h3>
    <ul class="facts">
      <li><b>Dante &amp; Luigi&rsquo;s</b> — South Philly, age 16</li>
      <li><b>Restaurant School at Walnut Hill College</b></li>
      <li><b>Food&amp;Rock, Porto</b> — 4{esc('½')} years</li>
      <li><b>La Voglia</b> — chef-partner, sold 2025</li>
      <li><b>{esc(SHORT)}</b> — opened November 2026</li>
    </ul>
  </aside>
</div></section>
<section class="sec"><div class="wrap">
  <p class="cta-row"><a class="btn solid garnet" href="/menu">Full menu &amp; prices</a>
  <a class="btn line" href="/contact">Ask the kitchen a question</a></p>
</div></section>
''' + FOOTER

def page_byob():
    ld = ld_graph([
        ld_restaurant(ORIGIN),
        ld_service("BYOB — " + SITE, "/byob", "BYOB",
                   "Amália is BYOB — bring your own bottle; the critic suggests Alvarinho, Arinto, "
                   "Baga and Douro reds to match the menu."),
        ld_webpage("BYOB — " + SITE, "/byob",
                   "Amália is BYOB. The Philadelphia Inquirer's critic suggested Alvarinho or Arinto "
                   "for the seafood, Baga for the chouriço, and a Douro red for the heartier meat "
                   "dishes.", about_restaurant=True, crumbs=True),
        ld_crumbs("/byob", [("Home", "/"), ("BYOB", "/byob")]),
    ])
    return head("BYOB & Portuguese Wine Pairings — Amália, Doylestown PA", "/byob",
                "Amália is BYOB. Bring your own bottle — the critic's notes suggest Alvarinho and "
                "Arinto for seafood, Baga for chouriço, a Douro red for the meat dishes.", ld) + f'''
<section class="pagehead slim azulejo-top"><div class="wrap">
  <p class="eyebrow">03 · BYOB</p>
  <h1>Bring the bottle you want</h1>
  <p class="lead">{esc(SHORT)} is BYOB. That&rsquo;s the whole wine policy for now — if you want to
  ask about details, call <a href="tel:{TEL}">{esc(TEL_TXT)}</a>.</p>
</div></section>
<section class="sec"><div class="wrap">
  <h2>What the critic suggested</h2>
  <ul class="dish-grid">
    <li class="dish"><b>Alvarinho or Arinto</b><span>for the seafood</span></li>
    <li class="dish"><b>Baga</b><span>for the chouriço</span></li>
    <li class="dish"><b>A Douro red</b><span>for the heartier meat dishes</span></li>
  </ul>
  <div class="note-card">
    <h3>From the review</h3>
    <p>&ldquo;It&rsquo;s BYOB. Consider bringing a bottle of Alvarinho or Arinto for the seafood, a
    Baga for the chouriço, or a Douro red for the heartier meat dishes.&rdquo; — Philadelphia
    Inquirer, November 25, 2026</p>
  </div>
  <p class="cta-row"><a class="btn solid garnet" href="/menu">See the menu</a>
  <a class="btn line" href="/contact">Ask about tonight</a></p>
</div></section>
''' + FOOTER

def page_visit():
    faq = {
        "@type": "FAQPage", "@id": ORIGIN + "/visit#faq",
        "mainEntity": [
            {"@type": "Question", "name": "Is Amália BYOB?",
             "acceptedAnswer": {"@type": "Answer", "text": "Yes — Amália is BYOB. Bring your own bottle; call the restaurant if you want to ask about details."}},
            {"@type": "Question", "name": "What are the hours?",
             "acceptedAnswer": {"@type": "Answer", "text": "Monday to Thursday 11:30 a.m. to 9 p.m.; Friday and Saturday 11:30 a.m. to 10 p.m.; Sunday 1 p.m. to 9 p.m. Open every day for lunch and dinner."}},
            {"@type": "Question", "name": "Is lunch served?",
             "acceptedAnswer": {"@type": "Answer", "text": "Yes — Amália serves the same menu at lunch and dinner, seven days a week."}},
            {"@type": "Question", "name": "Where is Amália located?",
             "acceptedAnswer": {"@type": "Answer", "text": "In the courtyard off State Street at 52 E. State Street, downtown Doylestown, PA 18901, near the Bucks County courthouse."}},
        ],
    }
    ld = ld_graph([
        ld_restaurant(ORIGIN),
        ld_webpage("Visit — hours & directions — " + SITE, "/visit",
                   "Hours, directions, the courtyard location near the Bucks County courthouse, and "
                   "FAQ for Amália Mediterranean Raw Bar, 52 E. State Street, Doylestown PA 18901.",
                   about_restaurant=True, crumbs=True),
        ld_crumbs("/visit", [("Home", "/"), ("Visit", "/visit")]),
        faq,
    ])
    faq_html = "\n    ".join(
        f'<details class="faq"><summary>{esc(q["name"])}</summary><p>{esc(q["acceptedAnswer"]["text"])}</p></details>'
        for q in faq["mainEntity"])
    return head("Visit — Hours, Directions & the Courtyard — Amália, Doylestown PA", "/visit",
                "Amália is open every day for lunch and dinner: Mon–Thu 11:30–9, Fri–Sat 11:30–10, "
                "Sun 1–9. In the courtyard at 52 E. State Street, downtown Doylestown, PA.", ld) + f'''
<section class="pagehead slim"><div class="wrap">
  <p class="eyebrow">Visit</p>
  <h1>Hours, directions &amp; the courtyard</h1>
  <p class="lead">{esc(SHORT)} is open every day for lunch and dinner, in a courtyard off State
  Street near the Bucks County courthouse — 92 seats across two rooms: rustic-contemporary dining
  with olive-green walls and exposed wood beams, and a brighter, tiled raw bar.</p>
</div></section>
<section class="sec"><div class="wrap grid-2">
  <div>
    <table class="hours">
      <tr><td>Monday – Thursday</td><td>11:30 a.m. – 9:00 p.m.</td></tr>
      <tr><td>Friday &amp; Saturday</td><td>11:30 a.m. – 10:00 p.m.</td></tr>
      <tr><td>Sunday</td><td>1:00 p.m. – 9:00 p.m.</td></tr>
    </table>
    <ul class="nap-list">
      <li><b>Address</b> {esc(ADDR1)}, Doylestown, PA 18901 — courtyard off State Street</li>
      <li><b>Phone</b> <a href="tel:{TEL}">{esc(TEL_TXT)}</a></li>
      <li><b>Email</b> <a href="{MAILTO}">{EMAIL}</a></li>
      <li><b>Instagram</b> <a href="{IG}">{esc(IG_H)}</a> · <a href="{FB}">Facebook</a></li>
    </ul>
    <p class="muted">{esc(NEWS_LINE)}.</p>
  </div>
  <div class="fmap">
    {MAPBLOCK("visit-map", 380)}
    <p class="mapnote">{esc(ADDR_FULL)}</p>
  </div>
</div></section>
<section class="sec band"><div class="wrap">
  <p class="eyebrow gold">Before you come</p>
  <h2>Questions, answered</h2>
  <div class="faq-list">
    {faq_html}
  </div>
  <p class="cta-row"><a class="btn solid olive" href="/contact">Send a message</a>
  <a class="btn line" href="/menu">See the menu</a></p>
</div></section>
''' + FOOTER

def page_contact():
    ld = ld_graph([
        ld_restaurant(ORIGIN),
        ld_webpage("Contact — " + SITE, "/contact",
                   "Contact Amália Mediterranean Raw Bar: 52 E. State Street, Doylestown PA 18901, "
                   "phone (215) 602-7555, or use the message form.", about_restaurant=True, crumbs=True),
        ld_crumbs("/contact", [("Home", "/"), ("Contact", "/contact")]),
    ])
    return head("Contact — Amália Mediterranean Raw Bar, Doylestown PA", "/contact",
                "Questions about Amália? Call (215) 602-7555, email " + EMAIL + ", or use the "
                "message form — we answer from the same inbox.", ld) + f'''
<section class="pagehead slim"><div class="wrap">
  <p class="eyebrow">Contact</p>
  <h1>Send us a message</h1>
  <p class="lead">Forms land in the same inbox as the address below. For anything time-sensitive,
  call <a href="tel:{TEL}">{esc(TEL_TXT)}</a>.</p>
</div></section>
<section class="sec"><div class="wrap grid-2">
  <form class="cform" method="post" action="/contact">
    <label>Your name*<input type="text" name="name" required maxlength="120" autocomplete="name"></label>
    <label>Email*<input type="email" name="email" required maxlength="160" autocomplete="email"></label>
    <label>Phone<input type="tel" name="phone" maxlength="40" autocomplete="tel"></label>
    <label>Message*<textarea name="message" required maxlength="2000" rows="5"></textarea></label>
    <p class="cta-row"><button class="btn solid garnet" type="submit">Send message</button></p>
    <p class="fineprint">We only use what you send to answer you.</p>
  </form>
  <div>
    <ul class="nap-list">
      <li><b>Address</b> {esc(ADDR1)}, Doylestown, PA 18901</li>
      <li><b>Phone</b> <a href="tel:{TEL}">{esc(TEL_TXT)}</a></li>
      <li><b>Email</b> <a href="{MAILTO}">{EMAIL}</a></li>
      <li><b>Instagram</b> <a href="{IG}">{esc(IG_H)}</a> · <a href="{FB}">Facebook</a></li>
    </ul>
    <div class="fmap">
      {MAPBLOCK("contact-map", 300)}
      <p class="mapnote">{esc(ADDR_FULL)}</p>
    </div>
  </div>
</div></section>
''' + FOOTER

def page_privacy():
    ld = ld_graph([
        ld_restaurant(ORIGIN),
        ld_webpage("Privacy — " + SITE, "/privacy",
                   "Amália's website keeps it simple: no analytics, no cookies of its own, no "
                   "third-party trackers — the contact form just sends a message to the restaurant.",
                   about_restaurant=True, crumbs=True),
        ld_crumbs("/privacy", [("Home", "/"), ("Privacy", "/privacy")]),
    ])
    return head("Privacy — Amália Mediterranean Raw Bar", "/privacy",
                "No analytics, no cookies of its own, no third-party trackers. The contact form "
                "just sends a message to Amália.", ld) + f'''
<section class="pagehead slim"><div class="wrap">
  <p class="eyebrow">Privacy</p>
  <h1>The short version: we keep it simple</h1>
</div></section>
<section class="sec"><div class="wrap prose">
  <h2>What this site collects</h2>
  <p>The message form on the <a href="/contact">contact page</a> collects your name, email, phone
  (optional) and message, and sends them by email to {esc(SHORT)}&rsquo;s inbox so someone can
  answer. That&rsquo;s the only information this site gathers.</p>
  <h2>Cookies &amp; analytics</h2>
  <p>This site sets no cookies of its own and runs no analytics or advertising scripts of its own.</p>
  <h2>The embedded map</h2>
  <p>The visit and contact pages show an embedded Google map. Tiles load from Google&rsquo;s
  servers, and moving or interacting with the map may set cookies under Google&rsquo;s own privacy
  policy.</p>
  <h2>Questions</h2>
  <p>Want a message you sent deleted, or have a privacy question? Email <a href="{MAILTO}">{EMAIL}</a>
  or call <a href="tel:{TEL}">{esc(TEL_TXT)}</a> and we&rsquo;ll take care of it.</p>
</div></section>
''' + FOOTER

def page_404():
    return head("Page Not Found — Amália Mediterranean Raw Bar", "/404",
                "That page isn't here. Back to Amália Mediterranean Raw Bar, Doylestown PA.") + f'''
<section class="pagehead slim"><div class="wrap">
  <p class="eyebrow">404</p>
  <h1>That page isn&rsquo;t on the menu.</h1>
  <p class="lead">It may have moved. Start from the top, or jump to the menu.</p>
  <p class="cta-row"><a class="btn solid garnet" href="/">Back to {esc(SHORT)}</a>
  <a class="btn line" href="/menu">Menu</a> <a class="btn line" href="/visit">Hours &amp; directions</a></p>
</div></section>
''' + FOOTER

def page_thanks():
    return head("Message sent — Amália Mediterranean Raw Bar", "/thanks",
                "Thanks — your message is on its way to Amália's inbox.") + f'''
<section class="pagehead slim"><div class="wrap">
  <p class="eyebrow">Sent</p>
  <h1>Your message is on its way.</h1>
  <p class="lead">It lands in the restaurant&rsquo;s inbox — the same one at <a href="{MAILTO}">{EMAIL}</a>
  — and the answer comes back from there. For live menus and specials, {esc(NEWS_LINE)}.</p>
  <p class="cta-row"><a class="btn solid olive" href="/">Back to {esc(SHORT)}</a> <a class="btn line" href="/menu">Menu</a></p>
</div></section>
''' + FOOTER

# ---------------- stylesheet ----------------
CSS = r'''/* Amália Mediterranean Raw Bar — "fado & azulejo": deep garnet hero (the review's moody red
lighting + Douro wine), cream paper body (honey floors), cobalt azulejo grid (the raw-bar tile),
olive + honey accents (olive-green walls). Hand-rolled, no frameworks; tile grid is pure CSS. */
:root{
  --garnet:#3d1622; --garnet-2:#4c1c2b; --oxblood:#2a0f18;
  --cream:#f6efe2; --paper:#eee3cf; --line:#d8c8ab; --ink:#251b18; --dim:#c7b299;
  --azul:#1d4e8f; --azul-hi:#3f7ec4; --olive:#57693c; --olive-hi:#71864e;
  --gold:#a8702e; --gold-hi:#d9a45a;
  --serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Times New Roman",serif;
  --sans:ui-sans-serif,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
}
*{box-sizing:border-box}
*{margin:0}
html{scroll-behavior:smooth}
body{font-family:var(--sans);color:var(--ink);background:var(--cream);line-height:1.55;font-size:17px}
h1,h2,h3,.brand,blockquote p{font-family:var(--serif);font-weight:700;line-height:1.12;letter-spacing:-.01em}
h1{font-size:clamp(2.1rem,5.4vw,3.5rem)}
h2{font-size:clamp(1.35rem,3vw,1.9rem)}
h3{font-size:1.15rem}
a{color:var(--azul)}
a:hover{color:var(--gold-hi)}
img{max-width:100%;height:auto}
.wrap{max-width:1080px;margin:0 auto;padding:0 24px}
.skip{position:absolute;left:-9999px}
html,body{overflow-x:clip}
.skip:focus{left:12px;top:12px;background:var(--gold);color:#fff;padding:8px 14px;border-radius:8px;z-index:9}
address{font-style:normal}
em{font-style:italic}

/* header */
header.site{position:sticky;top:0;z-index:8;display:flex;align-items:center;justify-content:space-between;gap:18px;flex-wrap:wrap;padding:14px 24px;background:var(--garnet);border-bottom:1px solid rgba(246,239,226,.22)}
.brand{display:flex;align-items:center;gap:10px;color:var(--cream);text-decoration:none;font-size:1.18rem}
.brand em{font-style:normal;font-size:.82em;color:var(--gold-hi);letter-spacing:.02em}
.brand .mark{flex:0 0 auto}
nav{display:flex;align-items:center;gap:22px;flex-wrap:wrap}
nav a{color:var(--dim);text-decoration:none;font-weight:600;font-size:.95rem}
nav a:hover{color:#fff}
nav a.btn.call{color:#fff}

/* buttons */
.btn{display:inline-block;border-radius:999px;padding:11px 22px;font-weight:700;font-size:.95rem;text-decoration:none;border:2px solid transparent;cursor:pointer;font-family:var(--sans)}
.btn.solid.garnet{background:var(--garnet);color:#fff}
.btn.solid.garnet:hover{background:var(--garnet-2);color:#fff}
.btn.solid.olive{background:var(--olive);color:#fff}
.btn.solid.olive:hover{background:var(--olive-hi);color:#fff}
.btn.ghost{border-color:rgba(246,239,226,.6);color:var(--cream)}
.btn.ghost:hover{border-color:#fff;color:#fff}
.btn.line{border-color:var(--line);color:var(--ink);background:#fff9}
.btn.line:hover{border-color:var(--gold);color:var(--ink)}

/* hero */
.hero{position:relative;background:linear-gradient(160deg,var(--oxblood),var(--garnet) 55%,var(--garnet-2));color:var(--cream);padding:76px 24px 96px;overflow:hidden}
.hero-in{max-width:1080px;margin:0 auto;position:relative;z-index:2}
.hero h1 em{color:var(--gold-hi);font-style:italic}
.hero-sub{max-width:56ch;font-size:1.15rem;color:#f0e6d4;margin-top:18px}
.hero-sub strong{color:#fff}
.hero-meta{margin-top:22px;font-size:.9rem;color:#cdb69b}
.eyebrow{text-transform:uppercase;letter-spacing:.18em;font-size:.8rem;font-weight:700;color:var(--azul);margin-bottom:10px}
.eyebrow.gold{color:var(--gold-hi)}
.hero .eyebrow{color:var(--gold-hi)}
.cta-row{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin-top:22px}
.hero-azulejo{position:absolute;inset:auto 0 0 0;height:54px;opacity:.9;z-index:1}
.azulejo{background:
  repeating-linear-gradient(90deg,transparent 0 46px,rgba(246,239,226,.16) 46px 48px,transparent 48px 50px),
  repeating-linear-gradient(0deg,transparent 0 46px,rgba(246,239,226,.16) 46px 48px,transparent 48px 50px),
  repeating-linear-gradient(45deg,rgba(63,126,196,.35) 0 26px,rgba(29,78,143,.55) 26px 52px),
  linear-gradient(135deg,#1d4e8f,#3f7ec4)}

/* wave divider */
.wave{display:block;width:100%;height:26px;color:var(--gold);margin:-26px 0 0;position:relative;z-index:3}

/* sections */
.sec{padding:64px 0}
.band{background:var(--paper);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.grid-2{display:grid;grid-template-columns:1.25fr 1fr;gap:44px;align-items:start}
.sec h2{margin-bottom:18px}
.sec p+p,.prose p+p{margin-top:14px}
.lead{font-size:1.12rem;max-width:64ch;margin-top:14px;color:#41332d}
.muted{color:#6c5a51;font-size:.95rem}
.pagehead{background:linear-gradient(160deg,var(--oxblood),var(--garnet));color:var(--cream);padding:56px 0 60px}
.pagehead.slim{padding:46px 0 50px}
.pagehead .eyebrow{color:var(--gold-hi)}
.pagehead .lead{color:#efe4d0}
.pagehead a{color:var(--gold-hi)}
.pagehead a:hover{color:#fff}
.azulejo-top{box-shadow:inset 0 -6px 0 var(--azul), inset 0 -14px 0 -6px var(--azul-hi)}

/* facts card */
.facts-card{background:#fff;border:1px solid var(--line);border-radius:16px;padding:26px;box-shadow:0 10px 30px rgba(37,27,24,.07)}
.facts-card h3{margin-bottom:14px;color:var(--garnet)}
.facts{list-style:none}
.facts li{display:flex;justify-content:space-between;gap:14px;padding:10px 0;border-bottom:1px dashed var(--line);font-size:.95rem}
.facts li:last-child{border-bottom:0}
.facts b{color:var(--garnet)}

/* feature cards */
.feature-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:26px}
.feature{display:block;background:#fff;border:1px solid var(--line);border-radius:18px;padding:26px;text-decoration:none;color:var(--ink);position:relative;overflow:hidden}
.feature:hover{border-color:var(--gold);transform:translateY(-2px)}
.feature .mark{opacity:.9;margin-bottom:12px}
.feature .mark path{stroke:var(--garnet)}
.feature .fnum{position:absolute;top:18px;right:20px;font-family:var(--serif);font-size:1.4rem;color:var(--gold)}
.feature h3{color:var(--garnet);margin-bottom:8px}
.feature p{color:#57463f;font-size:.97rem}
.feature .more{display:inline-block;margin-top:14px;font-weight:700;color:var(--azul);font-size:.93rem}
.feature:hover .more{color:var(--azul-hi)}

/* dish lists */
.dish-grid{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:8px 34px;margin-top:10px}
.dish{padding:13px 2px;border-bottom:1px solid var(--line)}
.dish b{font-family:var(--serif);font-size:1.12rem;color:var(--garnet);display:block}
.dish span{color:#63514a;font-size:.97rem}
.menu-head{display:flex;align-items:baseline;justify-content:space-between;gap:16px;margin:38px 0 6px;padding-top:26px;border-top:2px solid var(--garnet)}
.menu-head:first-of-type{margin-top:8px;padding-top:0;border-top:0}
.range{font-family:var(--sans);font-size:.85rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--gold);background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 14px;white-space:nowrap}
.note-card{margin-top:34px;background:#fff;border:1px solid var(--line);border-left:4px solid var(--azul);border-radius:12px;padding:22px 24px}
.note-card h3{margin-bottom:8px;color:var(--azul)}
.note-card p+p{margin-top:10px}

/* quote */
.quote-band{background:var(--oxblood);color:#f3e9d7;padding:70px 0;position:relative}
.quote-band .wave{height:22px;margin:0 0 18px;color:var(--gold-hi)}
.quote-band blockquote p{font-size:clamp(1.5rem,3.6vw,2.3rem);max-width:56ch}
.quote-band cite{display:block;margin-top:18px;font-style:normal;font-size:.95rem;color:var(--dim)}

/* hours + nap */
.hours{width:100%;border-collapse:collapse;background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden}
.hours td{padding:13px 18px;border-bottom:1px dashed var(--line);font-size:1rem}
.hours tr:last-child td{border-bottom:0}
.hours td:last-child{text-align:right;font-weight:700;color:var(--garnet);white-space:nowrap}
.nap-list{list-style:none;margin-top:18px}
.nap-list li{padding:9px 0;border-bottom:1px dashed var(--line);font-size:.98rem}
.nap-list li:last-child{border-bottom:0}
.nap-list b{display:inline-block;min-width:86px;color:var(--garnet);font-size:.82rem;text-transform:uppercase;letter-spacing:.08em}

/* faq */
.faq-list{display:grid;gap:12px;margin-top:22px}
.faq{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 20px}
.faq summary{font-weight:700;cursor:pointer;color:var(--garnet)}
.faq p{margin-top:10px;color:#57463f}

/* maps + form */
.fmap{min-width:0}
.mapcell{width:100%;min-width:0}
.mapcell iframe{display:block;width:100%;min-height:240px;background:#e7dcc7}
.mapnote{margin-top:10px;font-size:.9rem;color:#6c5a51}
.cform{background:#fff;border:1px solid var(--line);border-radius:18px;padding:28px;box-shadow:0 10px 30px rgba(37,27,24,.07)}
.cform label{display:flex;flex-direction:column;gap:7px;font-weight:700;font-size:.92rem;color:var(--garnet);margin-bottom:16px}
.cform input,.cform textarea{font:inherit;font-size:1rem;color:var(--ink);background:var(--cream);border:1px solid var(--line);border-radius:10px;padding:12px 14px}
.cform textarea{resize:vertical;min-height:120px}
.cform input:focus,.cform textarea:focus{outline:3px solid #3f7ec455;border-color:var(--azul)}
.fineprint{font-size:.85rem;color:#6c5a51;margin-top:4px}

/* footer */
footer.site{background:var(--oxblood);color:#e9ddc7;border-top:6px solid;border-image:linear-gradient(90deg,var(--azul),var(--azul-hi),var(--gold-hi),var(--azul)) 1;padding:48px 0 42px}
.fwrap{max-width:1080px;margin:0 auto;padding:0 24px}
.fbrand{font-family:var(--serif);font-size:1.15rem;color:#f4ead6;margin-bottom:14px}
.fbrand .mark{vertical-align:-4px;margin-right:6px}
.fnap{color:#cdb69b;font-size:.95rem}
.fnap a{color:#e9c89a;text-decoration:underline;text-underline-offset:3px}
.fnap a:hover{color:#fff}
.fhrs{margin-top:12px;font-size:.9rem;color:#b29a83}
.footline{margin-top:18px;padding-top:16px;border-top:1px solid rgba(233,221,199,.18);font-size:.85rem;letter-spacing:.06em;text-transform:uppercase;color:#93806e}

/* prose (privacy) */
.prose{max-width:820px}
.prose h2{margin-top:26px}
.prose h2:first-child{margin-top:0}

/* responsive */
@media (max-width:1000px){
  .grid-2{grid-template-columns:1fr;gap:34px}
  .feature-grid{grid-template-columns:1fr 1fr}
  .dish-grid{grid-template-columns:1fr}
}
@media (max-width:680px){
  .feature-grid{grid-template-columns:1fr}
  .hero{padding:56px 20px 78px}
  .sec{padding:48px 0}
  nav{gap:16px}
  header.site{padding:12px 18px}
  .cta-row{gap:10px}
}
@media (max-width:460px){
  .facts li{flex-direction:column;gap:3px}
  .hours td{padding:11px 12px;font-size:.93rem}
  .hours td:last-child{white-space:nowrap}
}
'''

def main():
    os.makedirs(PUBLIC, exist_ok=True)
    pages = {
        "index.html": page_home(),
        "menu.html": page_menu(),
        "raw-bar.html": page_raw_bar(),
        "portuguese-kitchen.html": page_kitchen(),
        "byob.html": page_byob(),
        "visit.html": page_visit(),
        "contact.html": page_contact(),
        "privacy.html": page_privacy(),
        "404.html": page_404(),
        "thanks.html": page_thanks(),
    }
    for name, doc in pages.items():
        with open(os.path.join(PUBLIC, name), "w", encoding="utf-8") as f:
            f.write(doc)
        print("wrote", name, len(doc.encode()), "bytes")
    with open(os.path.join(PUBLIC, "style.css"), "w", encoding="utf-8") as f:
        f.write(CSS)
    print("wrote style.css", len(CSS.encode()), "bytes")
    core = ["/", "/menu", "/raw-bar", "/portuguese-kitchen", "/byob", "/visit", "/contact", "/privacy"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         "".join(f"  <url><loc>{ORIGIN}{p}</loc><lastmod>2026-11-28</lastmod></url>\n" for p in core) + "</urlset>\n"
    open(os.path.join(PUBLIC, "sitemap.xml"), "w").write(sm)
    rb = f"""User-agent: *
Allow: /
Disallow: /thanks
Disallow: /open
Disallow: /healthz

Sitemap: {ORIGIN}/sitemap.xml
"""
    open(os.path.join(PUBLIC, "robots.txt"), "w").write(rb)
    fav = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#3d1622"/><path d="M5 39C5 22 17 12 32 12C47 12 59 22 59 39C59 45 55 49 50 49C43 49 42 43 32 43C22 43 21 49 14 49C9 49 5 45 5 39Z" fill="none" stroke="#f6efe2" stroke-width="3.4" stroke-linejoin="round"/><path d="M12 28C18 21 46 21 52 28" fill="none" stroke="#d9a45a" stroke-width="3.4" stroke-linecap="round"/><circle cx="32" cy="27" r="3.6" fill="#3f7ec4"/></svg>\n'''
    open(os.path.join(PUBLIC, "favicon.svg"), "w").write(fav)
    print("wrote sitemap.xml, robots.txt, favicon.svg")

if __name__ == "__main__":
    main()
