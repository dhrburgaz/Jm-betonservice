from pathlib import Path
import sys, json, re, html
from xml.sax.saxutils import escape
root=Path(sys.argv[1])
cfg=json.loads("{\"common\":{\"Zuid-Holland, Zeeland en richting Amsterdam\":\"Zuid-Holland en Amsterdam\",\"De website wordt als statische preview aangeboden via GitHub Pages.\":\"De website wordt gehost via GitHub Pages.\",\"Deze preview is niet bedoeld voor gepersonaliseerde advertenties.\":\"Deze website gebruikt geen gepersonaliseerde advertenties.\",\"door deze afrondingspatch geen analyse- of marketingcookies toegevoegd.\":\"geen analyse- of marketingcookies door JM Betonservice geplaatst.\",\"Een zakelijk e-mailadres wordt toegevoegd zodra dit is ingericht.\":\"U kunt ook mailen naar <a href=\\\"mailto:info@jmbetonservice.nl\\\">info@jmbetonservice.nl</a>.\",\"KvK 67385524<a href=\\\"tel:+31648381164\\\" style=\\\"display:block\\\">06 48 38 11 64</a>\":\"KvK 67385524<a href=\\\"tel:+31648381164\\\" style=\\\"display:block\\\">06 48 38 11 64</a><a href=\\\"mailto:info@jmbetonservice.nl\\\" style=\\\"display:block;overflow-wrap:anywhere\\\">info@jmbetonservice.nl</a>\"},\"per\":{\"index.html\":{\"Uw vloer strak afgewerkt. Uw beton zorgvuldig hersteld.\":\"Strakke vloeren. Vakkundig betonherstel.\",\"Een nieuwe gietvloer, uw balkon laten aanpakken of beschadigd beton laten herstellen? JM Betonservice denkt met u mee over de mogelijkheden. Met 16 jaar praktijkervaring.\":\"JM Betonservice is uw specialist in gietvloeren, balkonafwerking en betonreparatie. Met 16 jaar praktijkervaring verzorgen wij vloer- en betonwerk voor woningen en bedrijven.\",\"Uw balkon aanpakken\":\"Balkonrenovatie\",\"Een strakke vloer die past bij uw ruimte, wensen en dagelijks gebruik.\":\"Een naadloze vloerafwerking, afgestemd op uw interieur en dagelijks gebruik.\",\"JM Betonservice is een jong bedrijf met veel praktijkervaring in vloer- en betonwerk. Wij bespreken wat bij uw situatie past.\":\"Bij JM Betonservice combineren we 16 jaar praktijkervaring met aandacht voor de ondergrond, voorbereiding en afwerking.\",\"We leggen uit welke werkzaamheden mogelijk zijn.\":\"U krijgt advies over de voorbereiding, afwerking of reparatie.\",\"Vertel ons over uw klus. Wij denken met u mee.\":\"Een nieuw vloer- of betonproject?\",\"Een nieuwe vloer, een balkon dat aandacht nodig heeft of beschadigd beton? Neem contact op en vertel kort wat er speelt.\":\"Vraag een offerte aan voor uw vloer, balkon of betonreparatie. Stuur een korte omschrijving en foto's van de huidige situatie.\"},\"over-ons/index.html\":{\"Een jong bedrijf. Gebouwd op 16 jaar praktijkervaring.\":\"16 jaar vakervaring in vloer- en betonwerk.\",\"Vakervaring als uitgangspunt\":\"Vakmanschap begint bij de ondergrond\",\"We helpen de vraag duidelijk te krijgen voordat het werk wordt besproken.\":\"Wij adviseren over de afwerking in relatie tot belasting, onderhoud en planning.\",\"We leggen uit welke werkzaamheden relevant kunnen zijn, welke informatie nog nodig is en waarom een bepaalde aanpak afhangt van de situatie.\":\"U krijgt uitleg over de voorgestelde voorbereiding, materialen en afwerking, zodat u weet waarvoor u kiest.\"},\"diensten/balkoncoatings/index.html\":{\"Uw balkonvloer weer netjes afgewerkt\":\"Balkonrenovatie en balkoncoatings\",\"We doen geen algemene toezegging dat iedere coating automatisch een balkon waterdicht of veilig maakt.\":\"Waterdichtheid en veiligheid vragen om beoordeling van de volledige balkonopbouw, niet alleen de afwerklaag.\"},\"diensten/betonreparatie/index.html\":{\"Betonreparatie begint bij het begrijpen van de schade\":\"Betonreparatie voor beschadigd beton\",\"Daarna bespreken we of en hoe JM Betonservice kan helpen.\":\"Zo kunnen wij gericht adviseren over de benodigde beoordeling en herstelwerkzaamheden.\"},\"bedrijven/index.html\":{\"Een vloer voor uw bedrijf. Passend bij het gebruik.\":\"Bedrijfsvloeren voor werkplaatsen en bedrijfsruimtes.\",\"Dat helpt bij het gesprek over de mogelijkheden.\":\"Zo kunnen wij de vereiste eigenschappen van de vloer beoordelen.\"},\"werkwijze/index.html\":{\"Een duidelijke aanpak, van eerste vraag tot voorstel.\":\"Van eerste contact naar een duidelijk voorstel.\",\"Aan de hand van de informatie kan worden besproken welke voorbereiding en afwerking passend kunnen zijn.\":\"Wij adviseren over de voorbereiding van de ondergrond en de passende afwerking.\"},\"contact/index.html\":{\"Aanvragen verlopen momenteel via WhatsApp. U kunt ons wel bellen om uw klus te bespreken.\":\"Vraag een offerte aan via WhatsApp of mail rechtstreeks naar <a href=\\\"mailto:info@jmbetonservice.nl\\\">info@jmbetonservice.nl</a>. Telefonisch overleggen kan ook.\",\"Zodra een formulierontvanger is aangesloten, kunnen de foto's met het formulier worden meegestuurd.\":\"U kunt uw foto's ook als bijlage mailen naar info@jmbetonservice.nl.\"},\"projecten/index.html\":{\"De foto's geven een indruk van uiteenlopende werkzaamheden.\":\"Bekijk voorbeelden van vloerafwerking, balkonwerk en voorbereiding van de ondergrond.\"}},\"titles\":{\"index.html\":[\"Gietvloeren, balkonrenovatie & betonreparatie | JM Betonservice\",\"Gietvloeren, balkonrenovatie en betonreparatie in Zuid-Holland en Amsterdam. 16 jaar praktijkervaring. Vraag uw offerte aan.\"],\"diensten/gietvloeren/index.html\":[\"Gietvloer laten aanbrengen | JM Betonservice\",\"Gietvloeren voor woningen en bedrijven in Zuid-Holland en Amsterdam. Advies over ondergrond, voorbereiding en afwerking.\"],\"diensten/balkoncoatings/index.html\":[\"Balkonrenovatie & balkoncoating | JM Betonservice\",\"Balkonvloer renoveren of coaten? JM Betonservice adviseert over voorbereiding, herstel en afwerking in Zuid-Holland en Amsterdam.\"],\"diensten/betonreparatie/index.html\":[\"Betonreparatie & betonherstel | JM Betonservice\",\"Betonschade, scheuren of beschadigde betonranden? Bespreek betonreparatie met JM Betonservice in Zuid-Holland en Amsterdam.\"],\"bedrijven/index.html\":[\"Bedrijfsvloeren & epoxyvloeren | JM Betonservice\",\"Vloerafwerking voor werkplaatsen, garages en bedrijfsruimtes. Actief in Zuid-Holland en Amsterdam. Vraag een zakelijke offerte aan.\"],\"contact/index.html\":[\"Offerte aanvragen | JM Betonservice\",\"Vraag een offerte aan voor gietvloeren, balkonrenovatie of betonreparatie. Bel 06 48 38 11 64 of mail info@jmbetonservice.nl.\"]}}")
origin="https://www.jmbetonservice.nl/"
# Informational search intent, distinct from the existing paid-work service
# page. Generate before canonical/sitemap/breadcrumb processing so all inherit
# the same rules as the existing guides.
advice_route = "/tips-advies/betonrot-herkennen/"
advice_title = "Betonrot herkennen: schade aan balkon of trap"
advice_desc = (
    "Scheuren, roeststrepen of losse betondelen? Lees wat u kunt vastleggen, "
    "wanneer u een deskundige inschakelt en hoe u JM om betonreparatie vraagt."
)
shell = (root / "tips-advies/gietvloer-of-epoxyvloer/index.html").read_text(encoding="utf-8")
page_title = html.escape(advice_title + " | JM Betonservice")
shell, changed = re.subn(r"<title>.*?</title>", lambda m: f"<title>{page_title}</title>", shell, count=1)
assert changed == 1
for attr, key, value in (
    ("name", "description", html.escape(advice_desc)),
    ("property", "og:title", page_title),
    ("property", "og:description", html.escape(advice_desc)),
):
    shell, changed = re.subn(fr'<meta {attr}="{key}" content="[^"]*">',
                            lambda m: f'<meta {attr}="{key}" content="{value}">', shell, count=1)
    assert changed == 1, key

# Lightweight original drawings. Captions describe the same details in text;
# they are illustrations, not photos or a diagnosis of a particular property.
damage_cards = (
    ("Roestspoor", "Een bruine streep loopt vanaf een punt op het beton naar beneden.",
     '<path d="M37 33H203L224 54H58Z" fill="#ddd8d1"/>'
     '<path d="M58 54H224V113H58Z" fill="#bcb7af"/>'
     '<path d="M58 54L37 33V91L58 113Z" fill="#96918a"/>'
     '<path d="M124 58L140 63L151 58" fill="none" stroke="#57524d" stroke-width="2.5"/>'
     '<path d="M141 63C138 72 146 79 141 88S142 102 139 108" fill="none" stroke="#a44423" stroke-width="7" stroke-linecap="round"/>'
     '<path d="M146 67C149 78 146 82 150 88" fill="none" stroke="#874226" stroke-width="2.5"/>'
     '<circle cx="142" cy="82" r="30" fill="none" stroke="#941c2d" stroke-width="2" stroke-dasharray="4 4"/>'),
    ("Scheur", "Een onderbroken, grillige lijn is zichtbaar in het betonoppervlak.",
     '<path d="M37 33H203L224 54H58Z" fill="#ddd8d1"/>'
     '<path d="M58 54H224V113H58Z" fill="#bcb7af"/>'
     '<path d="M58 54L37 33V91L58 113Z" fill="#96918a"/>'
     '<path d="M100 54L111 67L104 78L121 85L118 96L142 102L148 113M121 85L137 72L154 76L166 65" '
     'fill="none" stroke="#423a35" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
     '<circle cx="128" cy="83" r="31" fill="none" stroke="#941c2d" stroke-width="2" stroke-dasharray="4 4"/>'),
    ("Weggebrokkeld beton", "Een stuk van de rand ontbreekt; in het voorbeeld is metaal zichtbaar.",
     '<path d="M37 33H203L224 54H58Z" fill="#ddd8d1"/>'
     '<path d="M58 54H224V113H174L166 101L152 98L139 85L120 91L107 103L97 113H58Z" fill="#bcb7af"/>'
     '<path d="M58 54L37 33V91L58 113Z" fill="#96918a"/>'
     '<path d="M111 104L120 91L139 85L152 98L166 101L176 113L163 111L143 102L127 101Z" fill="#91877f"/>'
     '<path d="M110 107L162 105" fill="none" stroke="#6b3b32" stroke-width="5" stroke-linecap="round"/>'
     '<path d="M131 119L142 117L146 124L136 128Z M154 121L160 123L158 129L150 129Z" fill="#a59c93"/>'
     '<ellipse cx="139" cy="103" rx="40" ry="27" fill="none" stroke="#941c2d" stroke-width="2" stroke-dasharray="4 4"/>'),
)
damage_gallery = '<div id="jm-betonrot-illustraties" class="jm-damage-grid">' + "".join(
    f'<figure class="jm-damage-card"><svg viewBox="0 0 256 146" width="256" height="146" '
    f'aria-hidden="true" focusable="false">{drawing}</svg>'
    f'<figcaption><strong>{label}</strong><span>{caption}</span></figcaption></figure>'
    for label, caption, drawing in damage_cards
) + '</div><p class="jm-damage-note">Schematische voorbeelden, geen projectfoto’s. Deze signalen zijn geen diagnose.</p>'
damage_style = (
    '<style id="jm-betonrot-illustratie-stijl">'
    '.jm-damage-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:16px 0 8px}'
    '.jm-damage-grid .jm-damage-card{margin:0;min-width:0;background:#fff;border:1px solid #d5cec8;border-radius:12px;overflow:hidden}'
    '.jm-damage-card svg{display:block;width:100%;height:auto;background:#ede9e4}'
    '.jm-damage-card figcaption{padding:10px 12px;color:#312d2a;font-size:0.94rem;line-height:1.45}'
    '.jm-damage-card figcaption strong,.jm-damage-card figcaption span{display:block}'
    '.jm-damage-card figcaption strong{margin-bottom:4px;color:#741a28}'
    '.jm-damage-note{font-size:.875rem;color:#514a45}'
    '@media(max-width:680px){.jm-damage-grid{grid-template-columns:minmax(0,1fr)}'
    '.jm-damage-grid .jm-damage-card{display:grid;grid-template-columns:42% minmax(0,1fr);align-items:center}'
    '.jm-damage-card svg{height:100%;min-height:90px}'
    '.jm-damage-card figcaption{padding:8px 10px}}</style>'
)
assert shell.count("</head>") == 1
shell = shell.replace("</head>", damage_style + "</head>", 1)

advice = f"""<main id="main">
<nav class="breadcrumbs" aria-label="Broodkruimelpad"><div class="container"><ol>
<li><a href="/">Home</a></li><li><a href="/tips-advies/">Tips &amp; advies</a></li>
<li><span aria-current="page">Betonrot herkennen</span></li></ol></div></nav>
<section class="page-hero" aria-labelledby="page-title"><div class="container">
<p class="eyebrow">Praktisch betonadvies</p><h1 id="page-title">{html.escape(advice_title)}</h1>
<p class="lead">Een roeststreep onder het balkon, een scheur of een afgebrokkelde trederand? Lees wat u kunt vastleggen, wat u beter niet zelf doet en welke informatie helpt bij een beoordeling.</p>
</div></section>
<section class="section"><div class="container article"><div class="prose">
<div class="info-box" id="jm-betonrot-veiligheid"><h2>Eerst veilig blijven</h2>
<p>Vallen er stukken naar beneden of ziet u een plotselinge vervorming? Gebruik het balkon of de trap niet, blijf uit de ruimte eronder en meld het direct bij de eigenaar, verhuurder of VvE-beheerder. Laat de constructie beoordelen door een deskundige. Ga niet op of onder het bouwdeel staan om foto’s te maken.</p></div>

<h2>Drie signalen om te laten bekijken</h2>
{damage_gallery}
<ul class="checklist">
<li><strong>Roestsporen:</strong> kijk vanaf een veilige plek of het spoor uit een scheur lijkt te komen. Een streep onder metalen hekwerk kan ook van het hek zelf komen.</li>
<li><strong>Scheuren:</strong> noteer of de scheur langs de rand, in een trede of bij de aansluiting op de gevel zit. Vertel wanneer u hem voor het eerst zag en of hij verandert.</li>
<li><strong>Los of weggebrokkeld beton:</strong> geef door aan welke kant het beton loslaat en of er metaal zichtbaar is. Trek geen stukken los en probeer de plek niet zelf open te hakken.</li>
</ul>
<p>Bij betonrot tast roest de stalen wapening aan. Een foto kan een zichtbaar signaal vastleggen, maar niet aantonen wat er onder de afwerking zit of of het bouwdeel veilig is.</p>

<h2 id="jm-betonschade-fotos">Welke foto’s en gegevens helpen?</h2>
<ol>
<li><strong>Overzicht:</strong> het hele balkon, de galerij of de trap vanaf een veilige plek. Zorg dat duidelijk is waar de schade zit ten opzichte van de gevel of toegang.</li>
<li><strong>Detail:</strong> zoom veilig in op de scheur, roeststreep of afgebrokkelde rand. Annoteer desnoods achteraf op de foto welke plek u bedoelt.</li>
<li><strong>Context:</strong> vermeld de plaats, verdieping, wanneer u de schade opmerkte, eventuele lekkage en of het bij meerdere balkons of treden speelt.</li>
</ol>
<p>Zijn de details niet veilig te fotograferen? Stuur een overzicht en beschrijf wat u ziet. Bij meerdere balkons kunt u de foto’s nummeren per bouwdeel, zonder namen van bewoners mee te sturen.</p>

<h2>Herstellen of alleen opnieuw afwerken?</h2>
<p>Een nieuwe coating kan een versleten afwerking vervangen, maar herstelt geen aangetast beton. Laat eerst bepalen welk deel aandacht nodig heeft. Bekijk <a href="/diensten/betonreparatie/">betonreparatie in Dordrecht</a> of lees wat er bij <a href="/diensten/balkoncoatings/">balkonrenovatie</a> komt kijken.</p>
<div class="btn-row"><a class="btn btn--primary" href="/contact/?dienst=betonreparatie">Leg uw betonschade voor aan JM</a></div>
<p>Meer achtergrond: <a href="https://www.eigenhuis.nl/problemenwijzer/betonrot">Vereniging Eigen Huis over betonrot</a>.</p>
</div></div></section></main>"""
shell, changed = re.subn(r'<main id="main">.*?</main>', lambda m: advice, shell, count=1, flags=re.S)
assert changed == 1
target = root / advice_route.strip("/") / "index.html"
target.parent.mkdir()
target.write_text(shell, encoding="utf-8")

urls=[]
for p in sorted(root.rglob("*.html")):
    rel=p.relative_to(root).as_posix()
    s=p.read_text(encoding="utf-8")
    for old,new in {**cfg["common"],**cfg["per"].get(rel,{})}.items():
        s=s.replace(old,new)
    if rel in cfg["titles"]:
        title,description=map(html.escape,cfg["titles"][rel])
        s=re.sub(r"<title>.*?</title>",lambda m:f"<title>{title}</title>",s,count=1)
        for key,value in [("description",description),("og:title",title),("og:description",description)]:
            attr="property" if key.startswith("og:") else "name"
            s=re.sub(fr'<meta {attr}="{key}" content="[^"]*">',lambda m:f'<meta {attr}="{key}" content="{value}">',s,count=1)
    if rel not in {"404.html","bedankt/index.html"}:
        url=origin+("" if rel=="index.html" else rel.removesuffix("index.html"))
        s=s.replace('<meta name="robots" content="noindex, nofollow">','<meta name="robots" content="index, follow">')
        s=re.sub(r'<link rel="canonical"[^>]*>','',s)
        s=re.sub(r'<meta property="og:url"[^>]*>','',s)
        s=s.replace("</head>",f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}"></head>',1)
        urls.append(url)
    p.write_text(s,encoding="utf-8")
(root/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: "+origin+"sitemap.xml\n",encoding="utf-8")
(root/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+escape(u)+'</loc></url>' for u in urls)+'</urlset>\n',encoding="utf-8")
assert len(urls)>=20
assert "info@jmbetonservice.nl" in (root/"contact/index.html").read_text()
assert "afrondingspatch" not in (root/"privacy/index.html").read_text()
print(f"Editorial and SEO update: {len(urls)} indexable routes")


# Confirmed business identity and local SEO (2026-11-25).
# The registered address is not advertised as a walk-in location.
business = {
    "@context": "https://schema.org",
    "@type": "HomeAndConstructionBusiness",
    "@id": origin + "#business",
    "name": "JM Betonservice",
    "url": origin,
    "telephone": "+31648381164",
    "email": "info@jmbetonservice.nl",
    "vatID": "NL002210676B47",
    "identifier": {"@type": "PropertyValue", "propertyID": "KvK", "value": "67385524"},
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "Admiraalsplein 209",
        "postalCode": "3317 BD",
        "addressLocality": "Dordrecht",
        "addressRegion": "Zuid-Holland",
        "addressCountry": "NL"
    },
    "areaServed": ["Dordrecht", "Zuid-Holland", "Amsterdam"],
    "description": "Gietvloeren, balkonrenovatie en betonreparatie vanuit Dordrecht."
}
business_lines = (
    '<span style="display:block">Btw: NL002210676B47</span>'
    '<span style="display:block">Admiraalsplein 209</span>'
    '<span style="display:block">3317 BD Dordrecht</span>'
)
footer_anchor = 'JM Betonservice · KvK 67385524'
contact_anchor = '<p class="contact-meta">Actief in Zuid-Holland en Amsterdam.</p>'
contact_details = (
    '<p class="contact-meta">Gevestigd in Dordrecht. Actief in Zuid-Holland en Amsterdam.</p>'
    '<p class="contact-meta"><strong>Bedrijfsgegevens</strong><br>JM Betonservice<br>'
    'Admiraalsplein 209<br>3317 BD Dordrecht<br>KvK 67385524<br>Btw: NL002210676B47<br>'
    '<a href="mailto:info@jmbetonservice.nl" style="overflow-wrap:anywhere">info@jmbetonservice.nl</a></p>'
)
privacy_anchor = 'KvK-nummer: <strong>67385524</strong>.'
privacy_details = (
    privacy_anchor + ' Btw-nummer: NL002210676B47. '
    'Adres: Admiraalsplein 209, 3317 BD Dordrecht, Nederland. '
    'E-mail: <a href="mailto:info@jmbetonservice.nl">info@jmbetonservice.nl</a>.'
)
local_meta = {
    "diensten/gietvloeren/index.html": ("Gietvloer in Dordrecht & omgeving | JM Betonservice",
        "Een gietvloer laten aanbrengen in Dordrecht of omgeving? JM Betonservice adviseert over de ondergrond, voorbereiding en afwerking voor woningen en bedrijven."),
    "diensten/betonreparatie/index.html": ("Betonreparatie Dordrecht & omgeving | JM Betonservice",
        "Betonschade, scheuren of beschadigde betonranden? JM Betonservice uit Dordrecht beoordeelt de situatie en adviseert over passend betonherstel."),
    "diensten/balkoncoatings/index.html": ("Balkonrenovatie & balkoncoating Dordrecht | JM Betonservice",
        "Uw balkonvloer laten renoveren of coaten in Dordrecht en omgeving? Vraag advies over de voorbereiding, herstel en afwerking bij JM Betonservice."),
    "bedrijven/index.html": ("Bedrijfsvloeren & epoxyvloeren Dordrecht | JM Betonservice",
        "Vloerafwerking voor garages, werkplaatsen en bedrijfsruimtes. JM Betonservice uit Dordrecht adviseert over belasting, voorbereiding en onderhoud."),
    "projecten/index.html": ("Werkfoto’s en vloerprojecten | JM Betonservice",
        "Bekijk werkfoto’s van JM Betonservice: vloerafwerking, balkonwerk en voorbereiding van de ondergrond. Bespreek uw eigen project en vraag een offerte aan."),
    "index.html": ("JM Betonservice Dordrecht | Gietvloeren & betonreparatie",
        "JM Betonservice in Dordrecht: gietvloeren, balkonrenovatie en betonreparatie in Zuid-Holland en Amsterdam. Vraag uw offerte aan."),
    "contact/index.html": ("Contact & offerte | JM Betonservice Dordrecht",
        "Contact met JM Betonservice in Dordrecht voor gietvloeren, balkonrenovatie en betonreparatie. Bel 06 48 38 11 64 of mail info@jmbetonservice.nl."),
    "over-ons/index.html": ("Over JM Betonservice Dordrecht | 16 jaar praktijkervaring",
        "JM Betonservice uit Dordrecht heeft 16 jaar praktijkervaring in gietvloeren, coatings en betonwerk voor woningen en bedrijven.")
}
count = 0
for page in sorted(root.rglob("*.html")):
    rel = page.relative_to(root).as_posix()
    source = page.read_text(encoding="utf-8")
    assert source.count(footer_anchor) == 1, f"Business footer missing or duplicated: {rel}"
    source = source.replace(footer_anchor, footer_anchor + business_lines, 1)
    if rel == "contact/index.html":
        assert source.count(contact_anchor) == 1, "Contact address insertion point changed"
        source = source.replace(contact_anchor, contact_details, 1)
    if rel == "projecten/index.html":
        gallery_heading = '<h2 id="cta-title">Ook een vloer of balkon aanpakken?</h2>'
        assert source.count(gallery_heading) == 1, "Gallery service link insertion point changed"
        source = source.replace(gallery_heading, gallery_heading +
            '<p>Meer weten over de werkzaamheden? Bekijk onze <a href="/diensten/gietvloeren/">gietvloeren</a> en '
            '<a href="/diensten/balkoncoatings/">balkonrenovatie en balkoncoatings</a>.</p>', 1)
    if rel == "privacy/index.html":
        assert source.count(privacy_anchor) == 1, "Privacy identity insertion point changed"
        source = source.replace(privacy_anchor, privacy_details, 1)
    if rel in local_meta:
        title, desc = map(html.escape, local_meta[rel])
        source, n = re.subn(r"<title>.*?</title>", lambda m: f"<title>{title}</title>", source, count=1)
        assert n == 1, rel
        for key, value in [("description", desc), ("og:title", title), ("og:description", desc)]:
            attr = "property" if key.startswith("og:") else "name"
            source, n = re.subn(fr'<meta {attr}="{key}" content="[^"]*">', lambda m: f'<meta {attr}="{key}" content="{value}">', source, count=1)
            assert n == 1, (rel, key)
    if rel == "index.html":
        hero_label = '<p class="eyebrow eyebrow--light">Gietvloeren · Balkonafwerking · Betonreparatie</p>'
        assert source.count(hero_label) == 1, "Homepage brand insertion point changed"
        source = source.replace(hero_label, '<p class="eyebrow eyebrow--light">JM Betonservice · Dordrecht</p>', 1)
        website_schema = json.dumps({
            "@context": "https://schema.org",
            "@type": "WebSite",
            "name": "JM Betonservice",
            "url": origin,
        }, ensure_ascii=False)
        assert "</head>" in source and 'id="jm-website-schema"' not in source
        source = source.replace("</head>", '<script type="application/ld+json" id="jm-website-schema">' + website_schema + "</script></head>", 1)
        schema = json.dumps(business, ensure_ascii=False)
        assert json.loads(schema)["address"]["postalCode"] == "3317 BD"
        assert 'id="jm-business-schema"' not in source
        source = source.replace("</head>", '<script type="application/ld+json" id="jm-business-schema">' + schema + "</script></head>", 1)
    assert "NL002210676B47" in source and "Admiraalsplein 209" in source, rel
    page.write_text(source, encoding="utf-8")
    count += 1
assert count >= 20
print(f"Business identity verified on {count} HTML pages; local metadata and business JSON-LD generated.")

# Use existing service URLs. Give each page a distinct search intent and a useful
# next step; work-archive photos are not presented as verified local case studies.
service_detail = {
    "gietvloeren": (
        "Gietvloer laten leggen in Dordrecht",
        "Een gietvloer op uw bestaande ondergrond",
        "Wilt u een bestaande vloer laten afwerken? Geef bij uw aanvraag door wat er nu ligt, hoeveel vierkante meter het is en of er vloerverwarming is. Vermeld het ook als er scheuren, hoogteverschillen of oude lijmresten zichtbaar zijn. Dat helpt om het voorwerk mee te nemen in de offerte.",
        "Gietvloer aanvragen",
    ),
    "betonreparatie": (
        "Betonreparatie in Dordrecht",
        "Betonrot of afbrokkelend beton laten beoordelen",
        "Ziet u roestsporen, loslatend beton of blootliggende wapening? Dat kan op betonschade wijzen, maar een foto alleen bewijst de oorzaak niet. Stuur voor een eerste beoordeling zowel een overzichtsfoto als een detailfoto. Noteer waar de plek zit, wanneer u de schade opmerkte en of er vocht bij komt. Blijf bij loshangende delen of direct gevaar op afstand.",
        "Betonschade voorleggen",
    ),
    "balkoncoatings": (
        "Balkonrenovatie en balkoncoating in Dordrecht",
        "Een balkonvloer renoveren: afwerking of eerst herstel?",
        "Bij een versleten afwerklaag is de vraag of de ondergrond nog vast en geschikt is. Brokkelt ook het beton af, blijft er water staan of lekt het bij de gevel? Stuur een foto van de vloer, de randen en de afvoer. Zit het balkon bij een appartement? Controleer dan eerst bij de VvE wie verantwoordelijk is voor de constructie en de afwerking.",
        "Balkonwerk aanvragen",
    ),
}
for slug, (heading, detail_heading, explanation, call_to_action) in service_detail.items():
    page = root / "diensten" / slug / "index.html"
    source = page.read_text(encoding="utf-8")
    source, n = re.subn(r'(<h1 id="page-title">).*?(</h1>)',
                       lambda m: m[1] + html.escape(heading) + m[2], source, count=1)
    assert n == 1, slug
    anchor = '<section class="section section--tight" aria-labelledby="gal-title">'
    assert source.count(anchor) == 1, slug
    detail = (
        '<section class="section section--tight" aria-labelledby="jm-service-details">'
        '<div class="container">'
        f'<h2 id="jm-service-details">{html.escape(detail_heading)}</h2>'
        f'<p>{html.escape(explanation)}</p>'
        f'<p><a href="/contact/">{html.escape(call_to_action)}</a></p>'
        '</div></section>'
    )
    source = source.replace(anchor, detail + anchor, 1)
    page.write_text(source, encoding="utf-8")
print("Local service content verified on three existing service pages.")

# Assign separate jobs to existing pages rather than publishing duplicate city
# pages. In particular /bedrijven/ is a buyer's overview, /epoxyvloeren/ the
# material-specific service, and the comparison guide remains informational.
intent_pages = {
    "bedrijven/": ("Bedrijfsvloer laten aanbrengen in Dordrecht",
        "Werkplaats, garage of bedrijfsruimte in Dordrecht? Vergelijk vloerafwerkingen op belasting, onderhoud en de staat van de vloer voordat u een offerte aanvraagt."),
    "diensten/epoxyvloeren/": ("Epoxyvloer voor garage of werkplaats in Dordrecht",
        "Een epoxyvloer voor een garage, werkplaats of bedrijfsruimte? JM Betonservice in Dordrecht kijkt naar de ondergrond, verkeersbelasting en gewenste afwerking."),
    "diensten/vloercoatings/": ("Vloercoating voor garage of werkplaats in Dordrecht",
        "Wilt u een bestaande garagevloer of werkplaatsvloer laten coaten? JM Betonservice beoordeelt in Dordrecht en omgeving of de ondergrond geschikt is."),
    "diensten/egaliseren/": ("Vloer laten egaliseren in Dordrecht",
        "Een ongelijke ondervloer laten egaliseren als voorbereiding op een nieuwe vloerafwerking? JM Betonservice beoordeelt welke voorbereiding uw vloer nodig heeft."),
    "diensten/grindvloeren/": ("Grindvloer laten leggen in Dordrecht",
        "Een grindvloer met herkenbare korrelstructuur? JM Betonservice in Dordrecht adviseert over de ondergrond, afwerking en het onderhoud van uw vloer."),
    "diensten/injectiewerk-vochtproblemen/": ("Scheurinjectie bij betonschade of vochtproblemen",
        "Een betonscheur of vochtprobleem laten beoordelen in Dordrecht en omgeving? JM Betonservice bekijkt of injectiewerk bij de oorzaak en uw situatie past."),
}
for route, (heading, description) in intent_pages.items():
    page = root / route / "index.html"
    source = page.read_text(encoding="utf-8")
    heading = html.escape(heading)
    description = html.escape(description)
    source, n = re.subn(r'(<h1 id="page-title">).*?(</h1>)',
                       lambda m: m[1] + heading + m[2], source, count=1)
    assert n == 1, route
    title = heading + " | JM Betonservice"
    source, n = re.subn(r"<title>.*?</title>", lambda m: f"<title>{title}</title>", source, count=1)
    assert n == 1, route
    for attr, key, value in [("property", "og:title", title), ("name", "description", description),
                             ("property", "og:description", description)]:
        source, n = re.subn(fr'<meta {attr}="{key}" content="[^"]*">',
                            lambda m: f'<meta {attr}="{key}" content="{value}">', source, count=1)
        assert n == 1, (route, key)
    page.write_text(source, encoding="utf-8")

guide_paths = {
    "tips-advies/gietvloer-of-epoxyvloer/": (
        "Gaat het om een woonruimte of om een garage of werkplaats? Bekijk wat JM doet met ",
        (("/diensten/gietvloeren/", "gietvloeren"), ("/diensten/epoxyvloeren/", "epoxyvloeren voor functionele ruimtes"))),
    "tips-advies/balkonvloer-coaten/": (
        "Wilt u weten of uw balkon vooral een nieuwe afwerking nodig heeft of eerst herstel? Lees meer over ",
        (("/diensten/balkoncoatings/", "balkonrenovatie en balkoncoating"), ("/diensten/betonreparatie/", "betonreparatie bij beschadigde randen"))),
    "tips-advies/vloer-voorbereiden/": (
        "Heeft de bestaande vloer hoogteverschillen of oneffenheden? Bekijk hoe JM kijkt naar ",
        (("/diensten/egaliseren/", "de vloer egaliseren"), ("/diensten/vloercoatings/", "de ondergrond voorbereiden op een coating"))),
}
for route, (intro, links) in guide_paths.items():
    page = root / route / "index.html"
    source = page.read_text(encoding="utf-8")
    anchor = ">Meer uitleg</h2>"
    first, second = [f'<a href="{url}">{html.escape(label)}</a>' for url, label in links]
    assert source.count(anchor) == 1, route
    source = source.replace(anchor, anchor + f"<p>{html.escape(intro)}{first} en {second}.</p>", 1)
    page.write_text(source, encoding="utf-8")
print("Expanded search-intent coverage: six service pages and three advice pages.")

# Distinguish the existing service and comparison routes, without claiming
# installation times, prices or a repair method before inspecting a project.
ordered_edits = {
    "bedrijven/index.html": (
        '<section class="section section--sand" aria-labelledby="belangrijk-title">',
        '<section class="section section--tight" aria-labelledby="jm-bedrijfsvloer-planning">'
        '<div class="container"><h2 id="jm-bedrijfsvloer-planning">Een nieuwe vloer terwijl uw bedrijf draait</h2>'
        '<p>Geef bij uw aanvraag aan wanneer de ruimte leeg kan zijn en vanaf wanneer u ze weer nodig hebt. '
        'Vermeld het zwaarste verkeer op de vloer, zoals een personenauto, palletwagen of voertuigen met een hogere belasting, '
        'en laat weten of er olie, water of schoonmaakmiddelen op de vloer komen. Zo kunnen we bespreken '
        'welke afwerking past en wanneer de vloer weer gebruikt kan worden.</p>'
        '<p>Lees ook over <a href="/diensten/epoxyvloeren/">epoxyvloeren voor garages en werkplaatsen</a> '
        'en <a href="/diensten/vloercoatings/">een coating op een bestaande vloer</a>. '
        '<a href="/contact/">Vraag advies over uw bedrijfsvloer</a>.</p></div></section>'),
    "diensten/injectiewerk-vochtproblemen/index.html": (
        '<section class="section section--soft" aria-labelledby="faq-title">',
        '<section class="section section--tight" aria-labelledby="jm-scheuronderzoek">'
        '<div class="container"><h2 id="jm-scheuronderzoek">Wanneer is scheurinjectie het overwegen waard?</h2>'
        '<p>Injectiewerk kan bij sommige scheuren passen, maar bijvoorbeeld vocht langs een aansluiting '
        'en een bewegende scheur vragen een andere beoordeling. Meld of de plek vooral na regen nat wordt, '
        'of de scheur zichtbaar verandert en of eerder herstel loslaat. Bij twijfel over de constructie '
        'is eerst een deskundige beoordeling nodig.</p>'
        '<p>Is er ook beton afgebrokkeld? Lees dan over <a href="/diensten/betonreparatie/">betonreparatie</a>. '
        '<a href="/contact/">Leg uw situatie voor</a> voor een eerste beoordeling.</p></div></section>'),
}
for rel, (anchor, block) in ordered_edits.items():
    page = root / rel
    source = page.read_text(encoding="utf-8")
    assert source.count(anchor) == 1, rel
    page.write_text(source.replace(anchor, block + anchor, 1), encoding="utf-8")

contact = root / "contact/index.html"
source = contact.read_text(encoding="utf-8")
assert source.count(contact_details) == 1
reachability = (
    '<p class="contact-meta"><strong>Bereikbaar:</strong> maandag t/m zaterdag 08:00–17:00. '
    'Zondag gesloten. Wij werken op locatie bij de klant; het bedrijfsadres is geen bezoekadres.</p>'
)
contact.write_text(source.replace(contact_details, reachability + contact_details, 1), encoding="utf-8")

# Use the already visible breadcrumb hierarchy, not additional landing pages.
for page in sorted(root.rglob("index.html")):
    rel = page.relative_to(root).as_posix()
    if rel in {"index.html", "bedankt/index.html"}:
        continue
    source = page.read_text(encoding="utf-8")
    nav = re.search(r'<nav class="breadcrumbs"[^>]*>.*?</nav>', source, re.S)
    if not nav:
        continue
    links = re.findall(r'<li><a href="(/[^"]*)">([^<]+)</a></li>', nav[0])
    current = re.search(r'<span aria-current="page">([^<]+)</span>', nav[0])
    assert links and current, rel
    route = "/" + rel.removesuffix("index.html")
    elements = [
        {"@type": "ListItem", "position": position, "name": html.unescape(name),
         "item": origin.rstrip("/") + path}
        for position, (path, name) in enumerate(links + [(route, current[1])], 1)
    ]
    markup = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList",
                         "itemListElement": elements}, ensure_ascii=False).replace("<", "\\u003c")
    assert source.count("</head>") == 1
    page.write_text(source.replace("</head>", '<script type="application/ld+json" id="jm-breadcrumb-schema">'
                                   + markup + "</script></head>", 1), encoding="utf-8")

# Make the contextual links to the local concrete-repair page descriptive.
home = root / "index.html"
source = home.read_text(encoding="utf-8")
link_label = 'href="/diensten/betonreparatie/">Bekijk betonreparatie<span'
assert source.count(link_label) == 1
home.write_text(source.replace(link_label,
    'href="/diensten/betonreparatie/">Betonreparatie in Dordrecht<span', 1), encoding="utf-8")

gallery = root / "projecten/index.html"
source = gallery.read_text(encoding="utf-8")
link_tail = '<a href="/diensten/balkoncoatings/">balkonrenovatie en balkoncoatings</a>.</p>'
assert source.count(link_tail) == 1
gallery.write_text(source.replace(link_tail,
    '<a href="/diensten/balkoncoatings/">balkonrenovatie en balkoncoatings</a>. '
    'Ziet u beschadigd beton? Lees over <a href="/diensten/betonreparatie/">betonherstel en betonrot</a>.</p>', 1),
    encoding="utf-8")

# Crawlable contextual entries alongside the existing sales and advice pages.
for path, anchor, label in [
    ('diensten/betonreparatie/index.html', '<h2>Wat voor schade ziet u?</h2>',
     'Lees hoe u signalen van betonrot herkent en vastlegt'),
    ('diensten/balkoncoatings/index.html', '<h2>Wanneer is voorbereiding of herstel nodig?</h2>',
     'Lees wat u kunt doen bij roestsporen of losse balkonranden'),
    ('tips-advies/balkonvloer-coaten/index.html', '>Meer uitleg</h2>',
     'Betonrot vermoeden onder uw balkon? Lees welke signalen u veilig kunt vastleggen'),
]:
    page = root / path
    source = page.read_text(encoding="utf-8")
    assert source.count(anchor) == 1, path
    page.write_text(source.replace(anchor, anchor + f'<p><a href="{advice_route}">{label}</a>.</p>', 1), encoding="utf-8")
hub = root / 'tips-advies/index.html'
source = hub.read_text(encoding="utf-8")
anchor = '<ul class="cards cards--plain">'
assert source.count(anchor) == 1
card = ('<li class="card card--text"><h3>Betonrot herkennen</h3>'
        '<p>Roeststrepen, scheuren of losse stukken? Lees wat u veilig kunt vastleggen en wanneer u hulp inschakelt.</p>'
        f'<a class="text-link" href="{advice_route}">Lees het betonrotadvies '
        '<span class="arrow" aria-hidden="true">→</span></a></li>')
hub.write_text(source.replace(anchor, anchor + card, 1), encoding="utf-8")

# The common source text can vary by export. Normalize only former service-area
# wording, never project place names, business address or contact details.
for page in root.rglob("*.html"):
    source = page.read_text(encoding="utf-8")
    updated = source.replace("Zuid-Holland, Zeeland en richting Amsterdam", "Zuid-Holland en Amsterdam").replace(
        "Zuid-Holland, Zeeland en de regio Amsterdam", "Zuid-Holland en Amsterdam").replace(
        "Zuid-Holland, Zeeland en regio Amsterdam", "Zuid-Holland en Amsterdam")
    if updated != source:
        page.write_text(updated, encoding="utf-8")

# IndexNow ownership proof is a public file, not a secret. Do not send API
# submissions from the build. Submit only distinctly changed URLs manually
# after verifying their production status.
indexnow_key = Path(__file__).with_name("indexnow-key.txt").read_text(encoding="utf-8").strip()
assert re.fullmatch(r"[a-f0-9]{32}", indexnow_key)
(root / f"{indexnow_key}.txt").write_text(indexnow_key, encoding="utf-8")
