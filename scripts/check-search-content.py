"""Check the generated search content, service links and factual breadcrumb schema."""
from pathlib import Path
import html
import json
import re
import sys
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

root = Path(sys.argv[1])
origin = "https://www.jmbetonservice.nl"
urls = {n.text for n in ET.parse(root / "sitemap.xml").findall("{*}url/{*}loc")}
checked = 0

def read(path):
    return (root / path.lstrip("/") / "index.html").read_text(encoding="utf-8")

for url in sorted(urls):
    path = urlsplit(url).path
    source = read(path)
    nav = re.search(r'<nav class="breadcrumbs"[^>]*>.*?</nav>', source, re.S)
    scripts = re.findall(r'<script type="application/ld\+json" id="jm-breadcrumb-schema">(.*?)</script>', source, re.S)
    assert len(scripts) == int(bool(nav) and path != "/"), path
    if not scripts:
        continue
    data = json.loads(scripts[0])
    assert data["@type"] == "BreadcrumbList", path
    visible = re.findall(r'<li><a href="(/[^"]*)">([^<]+)</a></li>', nav[0])
    current = re.search(r'<span aria-current="page">([^<]+)</span>', nav[0])
    assert current and visible, path
    expected = [(origin + href, html.unescape(label)) for href, label in visible] + [(url, html.unescape(current[1]))]
    items = data["itemListElement"]
    assert [(entry["item"], entry["name"]) for entry in items] == expected, path
    assert [entry["position"] for entry in items] == list(range(1, len(items) + 1)), path
    assert all(entry["item"] in urls and entry["@type"] == "ListItem" for entry in items), path
    checked += 1

assert checked >= 12, f"Unexpected breadcrumb coverage: {checked}"
for path, block_id, destination in [
    ("/bedrijven/", "jm-bedrijfsvloer-planning", "/diensten/epoxyvloeren/"),
    ("/diensten/injectiewerk-vochtproblemen/", "jm-scheuronderzoek", "/diensten/betonreparatie/"),
]:
    found = re.findall(fr'<section[^>]*aria-labelledby="{block_id}"[^>]*>(.*?)</section>', read(path), re.S)
    assert len(found) == 1 and f'id="{block_id}"' in found[0], path
    assert f'href="{destination}"' in found[0] and 'href="/contact/"' in found[0], path
contact = read("/contact/")
assert "08:00–17:00" in contact and "geen bezoekadres" in contact
print(f"Search content PASS: two decision paths, contact details and {checked} breadcrumb trails.")
assert 'href="/diensten/betonreparatie/">Betonreparatie in Dordrecht<span' in read("/")
assert 'href="/diensten/betonreparatie/">betonherstel en betonrot</a>' in read("/projecten/")

repair = read("/diensten/betonreparatie/")
price = re.search(r'<section[^>]*aria-labelledby="price-title"[^>]*>(.*?)</section>', repair, re.S)
assert price and "Wat kost betonreparatie?" in price[1]
assert "staat van de wapening" in price[1] and "gekozen vloersysteem" not in price[1]
assert 'href="/contact/?dienst=betonreparatie"' in price[1]
assert re.search(r'<details><summary>Betonrot aan een balkonrand:.*?href="/diensten/balkoncoatings/".*?</details>', repair, re.S)
print("Local concrete-repair quote content PASS.")
owner_question = "Wanneer moet ik beton laten repareren door een specialist?"
owner_answer = re.findall(r'<details><summary>' + re.escape(owner_question) + r'</summary>(.*?)</details>', repair, re.S)
assert len(owner_answer) == 1
assert "eigen woning" in owner_answer[0] and "Houd afstand" in owner_answer[0]
assert 'href="/tips-advies/betonrot-herkennen/"' in owner_answer[0]
assert 'href="/contact/?dienst=betonreparatie"' in owner_answer[0]
assert repair.count('<link rel="canonical" href="' + origin + '/diensten/betonreparatie/">') == 1
assert origin + "/diensten/betonreparatie/" in urls
print("Homeowner repair decision, safe assessment and canonical PASS.")


for route, service, heading, next_service in [
    ('/diensten/balkoncoatings/', 'balkoncoatings', 'Wat kost het renoveren van een betonnen balkon?', 'betonreparatie'),
    ('/diensten/epoxyvloeren/', 'epoxyvloeren&amp;doelgroep=bedrijf', 'Wat kost een epoxyvloer voor een garage of werkplaats?', 'vloercoatings'),
]:
    page = read(route)
    block = re.search(r'<section[^>]*aria-labelledby="price-title"[^>]*>(.*?)</section>', page, re.S)
    assert block and heading in block[1]
    assert f'href="/contact/?dienst={service}"' in block[1]
    faq = re.search(r'<section[^>]*aria-labelledby="faq-title"[^>]*>(.*?)</section>', page, re.S)
    assert faq and f'href="/diensten/{next_service}/"' in faq[1]
    assert f'href="{route}"' in read('/projecten/')
print("Local balcony and epoxy offer paths PASS.")

for slug, block, link in [
    ('betonreparatie', 'jm-beton-voorstel', '/diensten/injectiewerk-vochtproblemen/'),
    ('balkoncoatings', 'jm-balkon-vve-plan', '/tips-advies/balkonvloer-coaten/'),
    ('epoxyvloeren', 'jm-epoxy-in-gebruik', '/tips-advies/gietvloer-of-epoxyvloer/'),
]:
    page = read(f'/diensten/{slug}/')
    guide = re.findall(fr'<section[^>]*aria-labelledby="{block}"[^>]*>(.*?)</section>', page, re.S)
    assert len(guide) == 1 and f'id="{block}"' in guide[0] and guide[0].count('<li>') == 3, slug
    assert f'href="{link}"' in guide[0], slug
    assert page.index(f'id="{block}"') < page.index('id="gal-title"'), slug
    assert f'href="/contact/?dienst={slug}' in page, slug
print("Three distinct buyer decision guides PASS.")

for slug, fragment, image in [
    ('betonreparatie', 'buitentrap-langs-bakstenen-muur', 'F34'),
    ('balkoncoatings', 'balkonvloer-met-hekwerk', 'F02'),
    ('epoxyvloeren', 'grijze-bedrijfsvloer', 'F13'),
]:
    portfolio = read('/projecten/')
    card = re.findall(fr'<article[^>]*id="{fragment}"[^>]*>(.*?)</article>', portfolio, re.S)
    assert len(card) == 1 and f'data-photo="{image}"' in card[0], fragment
    assert f'href="/diensten/{slug}/"' in card[0], fragment
    assert f'href="/contact/?dienst={slug}"' in card[0], fragment
    assert f'href="/projecten/#{fragment}"' in read(f'/diensten/{slug}/'), slug
print("Three archive examples linked to their services and quote requests PASS.")

home = read("/")
hero = re.search(r'<figure\b[^>]*class="photo photo--fill hero__bg"[^>]*>.*?</figure>', home, re.S)
preloads = re.findall(r'<link\b[^>]*rel="preload"[^>]*as="image"[^>]*>', home)
assert hero and len(preloads) == 1 and 'F22.' not in preloads[0]
avif = re.search(r'<source srcset="([^"]+)" type="image/avif" sizes="([^"]+)">', hero[0])
assert avif and f'imagesrcset="{avif[1]}"' in preloads[0] and f'imagesizes="{avif[2]}"' in preloads[0]
advice = read("/tips-advies/gietvloer-of-epoxyvloer/")
before = advice.split('<h2>Wanneer dit relevant is</h2>', 1)[0].split('aria-labelledby="jm-vloer-keuze"', 1)[1]
for slug in ("gietvloeren", "epoxyvloeren", "vloercoatings"):
    assert f'href="/diensten/{slug}/"' in before, slug
print("Homepage hero preload matches its responsive source; floor advice links three buyer paths PASS.")

route = "/tips-advies/betonrot-herkennen/"
advice = read(route)
assert origin + route in urls
assert 'id="jm-betonrot-veiligheid"' in advice and 'id="jm-betonschade-fotos"' in advice
for target in ("/diensten/betonreparatie/", "/diensten/balkoncoatings/", "/contact/?dienst=betonreparatie"):
    assert f'href="{target}"' in advice, target
for source in ("/tips-advies/", "/tips-advies/balkonvloer-coaten/",
               "/diensten/betonreparatie/", "/diensten/balkoncoatings/"):
    assert f'href="{route}"' in read(source), source
print("Concrete damage advice is canonical, linked and connected to the quote form PASS.")

gallery = re.search(r'<div id="jm-betonrot-illustraties"[^>]*>(.*?)</div>', advice, re.S)
assert gallery and gallery[1].count('<svg ') == 3 and gallery[1].count('<figcaption>') == 3
assert all(f'<strong>{label}</strong>' in gallery[1] for label in ('Roestspoor', 'Scheur', 'Weggebrokkeld beton'))
assert 'Schematische voorbeelden, geen projectfoto’s.' in advice
print("Three accessible original damage illustrations in the advice page PASS.")

service_hub = read("/diensten/")
for slug, label in [
    ('betonreparatie', 'Bekijk betonreparatie in Dordrecht'),
    ('balkoncoatings', 'Bekijk balkonrenovatie en balkoncoating'),
    ('epoxyvloeren', 'Bekijk epoxyvloeren voor garage en werkplaats'),
    ('vloercoatings', 'Bekijk vloercoatings op bestaand beton'),
    ('gietvloeren', 'Bekijk gietvloeren voor woningen'),
    ('egaliseren', 'Bekijk voorbereiding en vloeregalisatie'),
    ('injectiewerk-vochtproblemen', 'Bekijk scheurinjectie bij vochtproblemen'),
    ('grindvloeren', 'Bekijk mogelijkheden voor grindvloeren'),
]:
    assert f'href="/diensten/{slug}/">{label}<' in service_hub, slug
renew = re.search(r'<section[^>]*aria-labelledby="jm-garagevloer-opnieuw"[^>]*>(.*?)</section>',
                  read("/diensten/vloercoatings/"), re.S)
assert renew and all(f'href="{path}"' in renew[1] for path in
                     ("/diensten/egaliseren/", "/diensten/epoxyvloeren/", "/contact/?dienst=vloercoatings"))
print("Eight service intent links and a distinct garage coating quote path PASS.")

# The location claim applies to the photo collection, never to individual examples.
portfolio = read("/projecten/")
portfolio_intro = "Een groot deel van de foto’s op deze pagina is gemaakt tijdens ons werk in Dordrecht."
section = re.search(r'<section[^>]*aria-labelledby="jm-werkvoorbeelden"[^>]*>(.*?)</section>', portfolio, re.S)
assert section and portfolio.count(portfolio_intro) == 1
assert portfolio_intro in section[1] and portfolio_intro not in section[1].split("<article", 1)[1]
for slug in ("betonreparatie", "balkoncoatings", "epoxyvloeren"):
    path = f"/diensten/{slug}/"
    assert '<a class="text-link" href="/projecten/#jm-werkvoorbeelden">Bekijk meer werkfoto’s, veelal uit Dordrecht' in read(path), path
print("Collection-level Dordrecht context and three portfolio links PASS.")

# Check the finished image sitemap extension independently from its generator.
image_ns = "http://www.google.com/schemas/sitemap-image/1.1"
listed = {}
for entry in ET.parse(root / "sitemap.xml").getroot():
    route = urlsplit(entry.findtext("{*}loc")).path
    images = entry.findall(f"{{{image_ns}}}image")
    if images:
        assert all([child.tag for child in image] == [f"{{{image_ns}}}loc"] for image in images)
        listed[route] = [image[0].text for image in images]

# All eight commercial service routes must retain a real representative photo;
# the portfolio retains its original four curated examples.
expected_photo_ids = {
    "/": {"F44"}, "/projecten/": {"F02", "F34", "F13", "F44"},
    "/diensten/balkoncoatings/": {"F02"}, "/diensten/betonreparatie/": {"F34"},
    "/diensten/epoxyvloeren/": {"F13"}, "/diensten/egaliseren/": {"F16"},
    "/diensten/gietvloeren/": {"F44"}, "/diensten/grindvloeren/": {"F29"},
    "/diensten/injectiewerk-vochtproblemen/": {"F32"}, "/diensten/vloercoatings/": {"F19"},
    "/bedrijven/": {"F06"},
}
assert {route: len(images) for route, images in listed.items()} == {
    route: len(ids) for route, ids in expected_photo_ids.items()
}
assert {route: {urlsplit(image).path.rsplit("/", 1)[-1].split(".", 1)[0] for image in images}
        for route, images in listed.items()} == expected_photo_ids
assert set(listed["/projecten/"]) == {listed[route][0] for route in (
    "/", "/diensten/balkoncoatings/", "/diensten/betonreparatie/", "/diensten/epoxyvloeren/"
)}
assert len(set(listed["/projecten/"])) == 4
assert len({image for images in listed.values() for image in images}) == 9
for route, images in listed.items():
    img_sources = set(re.findall(r'<img\b[^>]*\bsrc="([^"]+)"', read(route)))
    for image in images:
        parsed = urlsplit(image)
        assert image == origin + parsed.path and parsed.path.endswith(".jpeg"), image
        assert parsed.path in img_sources and (root / parsed.path.lstrip("/")).is_file(), (route, image)
print("Image sitemap PASS: 9 real JPEGs, 14 associations across 11 indexable pages.")

def json_ld(markup, marker):
    hits = re.findall(rf'<script type="application/ld\+json" id="{marker}">(.*?)</script>', markup, re.S)
    assert len(hits) == 1, marker
    return json.loads(hits[0])

website = json_ld(home, "jm-website-schema")
business = json_ld(home, "jm-business-schema")
assert website["publisher"] == {"@id": business["@id"]}
services = [
    "gietvloeren", "epoxyvloeren", "vloercoatings", "egaliseren", "grindvloeren",
    "balkoncoatings", "betonreparatie", "injectiewerk-vochtproblemen",
]
evidence = {
    "betonreparatie": ("F34", "buitentrap-langs-bakstenen-muur"),
    "balkoncoatings": ("F02", "balkonvloer-met-hekwerk"),
    "epoxyvloeren": ("F13", "grijze-bedrijfsvloer"),
}
for slug in services:
    route = f"/diensten/{slug}/"
    url = origin + route
    markup = read(route)
    page, service = json_ld(markup, "jm-service-schema")["@graph"]
    assert page["@type"] == "WebPage" and service["@type"] == "Service", slug
    assert page["url"] == service["url"] == url and url in urls, slug
    assert page["isPartOf"] == {"@id": website["@id"]}, slug
    assert page["mainEntity"] == {"@id": service["@id"]}, slug
    assert service["mainEntityOfPage"] == {"@id": page["@id"]}, slug
    assert service["provider"] == {"@id": business["@id"]}, slug
    hero = markup.split('<section class="page-hero"', 1)[1].split('</section>', 1)[0]
    assert html.unescape(re.search(r'<p class="lead">([^<]+)</p>', hero)[1]) == service["description"], slug
    assert not ({"review", "aggregateRating", "offers"} & service.keys()), slug
    if slug in evidence:
        photo, fragment = evidence[slug]
        assert f'data-photo="{photo}"' in hero and f'href="/projecten/#{fragment}"' in hero, slug
print("Eight service graphs match what readers see; three hero captions link to the right real photo PASS.")

vve_route = "/voor-vve/"
vve = read(vve_route)
assert origin + vve_route in urls
assert 'id="jm-vve-opname"' in vve and 'id="jm-vve-offerte"' in vve
for source in ("/", "/bedrijven/", "/diensten/balkoncoatings/", "/diensten/betonreparatie/"):
    assert f'href="{vve_route}"' in read(source), source
for href in ("/contact/?dienst=balkoncoatings&amp;doelgroep=bedrijf",
             "/contact/?dienst=betonreparatie&amp;doelgroep=bedrijf",
             "/projecten/#balkonvloer-met-hekwerk", "/projecten/#buitentrap-langs-bakstenen-muur"):
    assert f'href="{href}"' in vve, href
assert 'href="/voor-vve/opnamekaart.txt" download' in vve
worksheet = (root / "voor-vve/opnamekaart.txt").read_text(encoding="utf-8")
assert "Nog onbekend / te beoordelen:" in worksheet and "geen namen van bewoners" in worksheet
print("VvE audience page, inventory download, evidence and quote routes PASS.")

chooser = read("/diensten/").split('aria-labelledby="jm-zoekkeuze"', 1)[1].split("</section>", 1)[0]
for path in ("/diensten/betonreparatie/", "/tips-advies/betonrot-herkennen/", "/diensten/balkoncoatings/",
             "/voor-vve/", "/diensten/epoxyvloeren/", "/diensten/vloercoatings/", "/tips-advies/gietvloer-of-epoxyvloer/"):
    assert f'href="{path}"' in chooser and origin + path in urls, path
for article, service, term in (
    ("betonrot-herkennen", "betonreparatie", "Betonrot en betonreparatie in Dordrecht"),
    ("balkonvloer-coaten", "balkoncoatings", "Balkonreparatie en balkonrenovatie in Dordrecht"),
    ("gietvloer-of-epoxyvloer", "epoxyvloeren", "Epoxyvloer laten leggen in Dordrecht"),
):
    advisory = read(f"/tips-advies/{article}/")
    offer = read(f"/diensten/{service}/")
    assert advisory.count('id="jm-kostenpad"') == 1
    assert f'href="/diensten/{service}/#price-title"' in advisory
    assert offer.count('id="price-title"') == 1
    assert f"<title>{term} | JM Betonservice</title>" in offer
    assert term not in re.search(r"<title>(.*?)</title>", advisory)[1]
print("Search framing PASS: unique intent titles, problem chooser, and three valid advice-to-price anchors.")

for route in ("/tips-advies/betonrot-herkennen/", "/tips-advies/balkonvloer-coaten/",
              "/tips-advies/gietvloer-of-epoxyvloer/", "/projecten/", "/voor-vve/"):
    markup = read(route)
    context = json_ld(markup, "jm-editorial-schema")
    assert context["url"] == origin + route
    assert context["isPartOf"] == {"@id": website["@id"]}
    assert context["publisher"] == {"@id": business["@id"]}
    assert context["about"]
    for service in context["about"]:
        service_url = service["@id"].removesuffix("#service")
        assert service_url in urls and f'href="{urlsplit(service_url).path}"' in markup, route
portfolio = read("/projecten/")
for fragment, image in (("buitentrap-langs-bakstenen-muur", "F34"),
                        ("balkonvloer-met-hekwerk", "F02"),
                        ("grijze-bedrijfsvloer", "F13")):
    assert f'href="#{fragment}"' in portfolio
    card = re.search(fr'<article\b[^>]*id="{fragment}"[^>]*>(.*?)</article>', portfolio, re.S)[1]
    enlargement = re.search(r'<a class="text-link" href="(/_astro/[^"]+)">Open de grotere foto', card)[1]
    assert enlargement.startswith(f"/_astro/{image}.") and (root / enlargement.lstrip("/")).is_file()
print("Five linked knowledge pages and three factual portfolio navigation/enlargement routes PASS.")

balcony = read("/diensten/balkoncoatings/")
triage = balcony.split('aria-labelledby="jm-balkonreparatie"', 1)[1].split("</section>", 1)[0]
assert '<h1 id="page-title">Balkonreparatie en balkonrenovatie in Dordrecht</h1>' in balcony
assert balcony.count('id="jm-balkonreparatie"') == 1
assert '<link rel="canonical" href="' + origin + '/diensten/balkoncoatings/">' in balcony
assert 'href="/diensten/balkoncoatings/#jm-balkonreparatie"' in chooser
for href in ("/diensten/betonreparatie/", "/tips-advies/betonrot-herkennen/",
             "/contact/?dienst=betonreparatie", "/contact/?dienst=balkoncoatings"):
    assert f'href="{href}"' in triage, href
print("Balcony repair triage, distinct contact routes and unchanged canonical PASS.")

# The water-crack improvement answers a specific public enquiry and keeps
# the service boundary and confirmed geography consistent.
water = read("/diensten/injectiewerk-vochtproblemen/")
assert water.count('id="jm-water-door-scheur"') == 1
triage = water.split('aria-labelledby="jm-water-door-scheur"', 1)[1].split("</section>", 1)[0]
for phrase in ("Komt er water door een scheur in het beton?", "geen algemene oplossing",
               "één overzichtsfoto", "Zuid-Holland", "Amsterdam"):
    assert phrase in triage, phrase
assert 'href="/contact/"' in triage and 'href="/diensten/betonreparatie/"' in triage
graph = json_ld(water, "jm-service-schema")
service = next(item for item in graph["@graph"] if item["@type"] == "Service")
assert service["areaServed"] == [
    {"@type": "AdministrativeArea", "name": "Zuid-Holland"},
    {"@type": "City", "name": "Amsterdam"},
]
assert 'href="/diensten/injectiewerk-vochtproblemen/">wat te doen bij water door een scheur in beton' in read("/diensten/betonreparatie/")
assert "JM werkt in Zuid-Holland en Amsterdam." in read("/diensten/")
assert set(business["areaServed"]) == {"Dordrecht", "Zuid-Holland", "Amsterdam"}
for url in urls:
    generated = read(urlsplit(url).path)
    assert "Zuid-Holland, Zeeland en" not in generated and '"Regio Amsterdam"' not in generated, url
print("Injection customer triage, canonical repair link and confirmed geo scope PASS.")

# IndexNow proof must be UTF-8 exact key text at the public root, and not a
# page-sitemap entry. CI does not send any request to IndexNow.
indexnow_key = Path(__file__).with_name("indexnow-key.txt").read_text(encoding="utf-8").strip()
assert re.fullmatch(r"[a-f0-9]{32}", indexnow_key)
assert (root / f"{indexnow_key}.txt").read_bytes() == indexnow_key.encode("utf-8")
assert origin + "/" + indexnow_key + ".txt" not in urls
assert len(list(root.glob(f"{indexnow_key}.txt"))) == 1
print("IndexNow ownership text file exists at root, exact body, not in page sitemap; no submissions.")

# A distinct locality-planning section stays on the existing service URL.
delft=read("/diensten/betonreparatie/")
assert delft.count('id="jm-betonreparatie-delft"')==1
plan=delft.split('aria-labelledby="jm-betonreparatie-delft"',1)[1].split("</section>",1)[0]
for phrase in ("Betonreparatie in Delft", "autoluwe gebied", "beschermd stadsgezicht", "afzetting"):
    assert phrase in plan, phrase
assert 'href="https://erfgoeddelft.nl/monumenten"' in plan
for href in ("/voor-vve/", "/contact/?dienst=betonreparatie"):
    assert f'href="{href}"' in plan
g=json_ld(delft,"jm-service-schema")
places=next(n for n in g["@graph"] if n["@type"]=="Service")["areaServed"]
assert {"@type":"City","name":"Delft"} in places
assert {"@type":"AdministrativeArea","name":"Zuid-Holland"} in places
assert '<link rel="canonical" href="'+origin+'/diensten/betonreparatie/">' in delft
print("Delft concrete repair planning, source links, same service canonical and explicit scope PASS.")
