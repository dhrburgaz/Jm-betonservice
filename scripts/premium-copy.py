from pathlib import Path
from html import unescape
import sys,json,re
root=Path(sys.argv[1])
edits=json.loads("{\"index.html\":{\"Waarmee kunnen wij u helpen?\":\"Specialistisch vloer- en betonwerk\",\"Is uw balkonvloer versleten of beschadigd? Bekijk wat er bij een nieuwe afwerking komt kijken.\":\"Herstel van beschadigde balkonvloeren en een nieuwe afwerking, met aandacht voor afwatering en aansluitingen.\",\"Scheuren of beschadigd beton? De juiste aanpak begint met het begrijpen van de oorzaak.\":\"Herstel van scheuren, afbrokkelende randen en andere betonschade, met aandacht voor de oorzaak.\",\"16 jaar praktijkervaring. Aandacht voor iedere afwerking.\":\"Kwaliteit begint vóór de afwerking.\",\"Bij JM Betonservice combineren we 16 jaar praktijkervaring met aandacht voor de ondergrond, voorbereiding en afwerking.\":\"Een strak eindresultaat begint bij een geschikte ondergrond. Met 16 jaar praktijkervaring kijken wij naar de staat van het beton, de benodigde voorbereiding en het gebruik van de ruimte. Zo weet u wat het werk inhoudt, ook waar u het later niet meer ziet.\",\"We bespreken uitvoering en kosten voordat u beslist.\":\"U krijgt duidelijkheid over de werkzaamheden en kosten voordat u beslist.\",\"Bekijk een selectie uit de eerdere werkzaamheden van JM Betonservice. De foto's laten verschillende vloeren en buitenoppervlakken zien.\":\"Bekijk onze werkfoto's: van afgewerkte woon- en bedrijfsvloeren tot balkons en de voorbereiding van de ondergrond.\"},\"over-ons/index.html\":{\"Met aandacht voor de bestaande ondergrond, het gebruik van de ruimte en een afwerking die bij het project past.\":\"Onze aandacht gaat niet alleen naar het eindresultaat, maar ook naar de voorbereiding waarop dat resultaat steunt.\",\"Geen enkele ruimte is precies hetzelfde. Een mooie afwerking begint daarom met de juiste vragen. Hoe wordt het oppervlak gebruikt? Wat is de huidige ondergrond? Zijn er bestaande beschadigingen of vochtproblemen? Die informatie helpt om samen te kijken welke werkzaamheden passend kunnen zijn.\":\"Een woonvloer vraagt een andere aanpak dan een werkplaats of een balkon. Wij kijken naar de staat van de ondergrond, eventuele schade en het dagelijks gebruik. Pas daarna adviseren we over de afwerking.\",\"We willen dat u begrijpt wat er wordt besproken. Ook als u niet precies weet welke vloer, coating of behandeling u nodig heeft, kunt u uw situatie gewoon aan ons voorleggen.\":\"U hoeft zelf geen vloerspecialist te zijn. Wij leggen uit welke voorbereiding nodig is, welke afwerkingen mogelijk zijn en welke keuzes invloed hebben op de kosten.\",\"Helder over de mogelijkheden\":\"Duidelijkheid over het werk\",\"We bespreken de mogelijkheden\":\"Advies over de aanpak\",\"We stemmen de vervolgstap af\":\"Een duidelijk vervolg\"},\"werkwijze/index.html\":{\"Vertel ons wat u wilt laten doen\":\"Uw project en wensen\",\"We bespreken de situatie\":\"Beoordeling van de situatie\",\"We bekijken mogelijke werkzaamheden\":\"Advies en voorbereiding\",\"Een passend voorstel als de opdracht duidelijk is\":\"Een duidelijk voorstel\",\"De precieze inhoud hangt af van de situatie, de benodigde voorbereiding en de gekozen werkzaamheden. We bespreken de uitvoering en de kosten voordat u beslist.\":\"De offerte draait om de benodigde werkzaamheden: van voorbereiding en herstel tot de gekozen afwerking. We bespreken de uitvoering en kosten vooraf, zodat u weet wat u kunt vergelijken.\"},\"diensten/gietvloeren/index.html\":{\"Een gietvloer wordt vloeibaar aangebracht en vormt na uitharding doorgaans een aaneengesloten vloeroppervlak. De juiste opbouw hangt af van uw ruimte, ondergrond en wensen.\":\"Een naadloze gietvloer geeft uw ruimte een rustige, strakke uitstraling. JM Betonservice adviseert over de juiste vloeropbouw, van voorbereiding van de ondergrond tot de uiteindelijke afwerking.\",\"Hoe verloopt het gesprek?\":\"Uw gietvloer op maat\",\"Vertel om welke ruimte het gaat en, als u dat weet, hoeveel vierkante meter u wilt laten aanpakken. Een foto van de bestaande vloer helpt om gerichte vragen te stellen. Daarna kunnen we bespreken welke mogelijkheden passend zijn.\":\"Geef de ruimte, geschatte oppervlakte en gewenste uitstraling door. Foto's van de bestaande vloer helpen ons bij het beoordelen van de voorbereiding. Op basis daarvan bespreken wij de afwerking en kosten.\",\"De oppervlakte, de bestaande ondergrond en de voorbereiding maken verschil. Bij herstelwerk speelt ook de aard van de schade mee. Beschrijf uw situatie voor een passend gesprek over de werkzaamheden en kosten.\":\"De prijs bestaat niet alleen uit de zichtbare afwerklaag. De oppervlakte, staat van de ondervloer, benodigde voorbereiding en keuze van het vloersysteem bepalen de werkzaamheden. Vraag een offerte aan op basis van uw eigen situatie.\"},\"diensten/betonreparatie/index.html\":{\"Scheuren, losse stukken of andere beschadigingen kunnen verschillende oorzaken hebben. Daarom is het verstandig de situatie eerst goed te beoordelen voordat een herstelmethode wordt gekozen.\":\"Scheuren, afbrokkelend beton en beschadigde randen verdienen een gerichte aanpak. JM Betonservice kijkt naar de aard en oorzaak van de schade voordat de herstelwerkzaamheden worden bepaald.\",\"Een goede aanvraag begint met informatie\":\"Gericht advies over betonschade\",\"De oppervlakte, de bestaande ondergrond en de voorbereiding maken verschil. Bij herstelwerk speelt ook de aard van de schade mee. Beschrijf uw situatie voor een passend gesprek over de werkzaamheden en kosten.\":\"De kosten van betonreparatie worden bepaald door de omvang en diepte van de schade, de bereikbaarheid en de noodzakelijke voorbereiding en herstelmethode. Stuur foto's voor een eerste beoordeling van uw aanvraag.\"},\"bedrijven/index.html\":{\"Van een werkplaats tot een bedrijfsruimte: een vloer moet passen bij wat er dagelijks gebeurt. JM Betonservice bespreekt de bestaande ondergrond, de gewenste afwerking en de praktische omstandigheden van uw project.\":\"Een bedrijfsvloer is onderdeel van uw dagelijkse bedrijfsvoering. JM Betonservice adviseert over vloerafwerking voor werkplaatsen, garages en bedrijfsruimtes, met aandacht voor belasting, onderhoud en planning.\",\"Wordt de ruimte dagelijks gebruikt door mensen, gereedschap of voertuigen? Beschrijf wat er op de vloer gebeurt. Zo kunnen wij de vereiste eigenschappen van de vloer beoordelen. Wilt u een nette, makkelijk te gebruiken garagevloer? Leg uit wat de ruimte moet kunnen verdragen, zodat het juiste systeem kan worden besproken.\":\"Bij een werkplaats of garage tellen voertuigbelasting, gereedschap, vuil en onderhoud. Wij adviseren over een vloerafwerking die aansluit op de werkelijke omstandigheden.\",\"Een werkplaats, garage of bedrijfshal vraagt om een vloer die past bij het dagelijks gebruik. Vertel ons welke ruimte u wilt laten aanpakken en wat er met de vloer gebeurt.\":\"Voor een bedrijfsruimte of magazijn zijn dagelijkse belasting, beschikbare werktijd en de staat van de ondergrond belangrijke uitgangspunten voor het vloeradvies.\",\"Wat vertelt u ons bij een zakelijke aanvraag?\":\"Een gerichte offerte voor uw bedrijfsruimte\"},\"contact/index.html\":{\"Vertel ons over uw klus\":\"Vraag uw offerte aan\",\"Vertel ons wat u wilt bereiken. Een korte omschrijving is genoeg om te beginnen.\":\"Een nieuwe vloer, balkonrenovatie of betonherstel? Beschrijf uw project. Wij helpen u bij het kiezen van de juiste aanpak.\",\"U hoeft niet precies te weten welk materiaal of welke behandeling nodig is. Vertel kort wat u wilt laten doen.\":\"Beschrijf de huidige situatie, uw wensen en indien bekend de oppervlakte. U hoeft zelf nog geen materiaal te kiezen.\",\"Zonder ingeschakelde formulierontvanger opent de aanvraag in WhatsApp. Geselecteerde foto’s worden daarbij niet automatisch meegestuurd; u voegt deze zelf toe.\":\"Uw aanvraag opent in WhatsApp. Voeg uw foto's daar toe voordat u het bericht verstuurt.\"}}")
total=0
for rel,pairs in edits.items():
    p=root/rel
    s=p.read_text(encoding="utf-8")
    for old,new in pairs.items():
        count=s.count(old)
        if not count:
            raise RuntimeError(f"Copy target missing: {rel}: {old[:70]}")
        s=s.replace(old,new)
        total+=count
    p.write_text(s,encoding="utf-8")
print(f"Premium positioning: {total} text replacements on {len(edits)} pages")


# Desktop-only design layer; mobile styles and existing navigation remain intact.
desktop_css = """<style id="jm-desktop-design">
@media (min-width:1200px){
body{font-family:Arial,Helvetica,sans-serif;font-size:17px;line-height:1.65;color:#24272b;background:#f7f7f5}
main{background:#fff}
main h1,main h2,main h3{font-family:Arial,Helvetica,sans-serif;letter-spacing:-.035em;line-height:1.12;text-wrap:balance}
main h1{font-size:clamp(44px,4.1vw,68px);font-weight:750}
main h2{font-size:clamp(30px,2.7vw,44px);font-weight:700}
main h3{font-size:23px;font-weight:700}
main p{line-height:1.7;max-width:72ch}
main section{scroll-margin-top:110px}
.primary-nav a{font-size:15px;font-weight:600;letter-spacing:0}
main img{max-width:100%;object-fit:cover}
main a:focus-visible,.primary-nav a:focus-visible{outline:3px solid #b91c1c;outline-offset:4px}
.site-footer{font-size:15px;line-height:1.65}
}
</style>"""
for page in sorted(root.rglob("*.html")):
    source = page.read_text(encoding="utf-8")
    assert source.count("</head>") == 1, page
    assert 'id="jm-desktop-design"' not in source, page
    page.write_text(source.replace("</head>", desktop_css + "</head>", 1), encoding="utf-8")
print("Desktop design layer applied; breakpoint 1200px")

# Release 2026-12-07: publish approved PR #9 via existing gh-pages workflow.


# JM Architectural: owner-approved visual direction, existing work archive,
# confirmed-by-owner experience and certification claims (documents to be checked).
# Preserve existing pages, contact flow, SEO metadata, scripts and navigation.
home = root / "index.html"
s = home.read_text(encoding="utf-8")
def once(old, new):
    global s
    if s.count(old) != 1:
        raise RuntimeError("Architect layout anchor changed: " + old[:100])
    s = s.replace(old, new, 1)

# Existing F44 work photo (verified against the original archive). Use the
# already available responsive exports, not generated or stock images.
photo = re.search(r'<figure\b[^>]*data-photo="F44"[^>]*>.*?</figure>', s, re.S)
assert photo, "F44 gallery source missing"
picture = re.search(r'<picture>.*?</picture>', photo.group(), re.S).group()
for ext, extra in {
    "avif": " /_astro/F44.Bj6UtQBE_xp5Tb.avif 1200w, /_astro/F44.Bj6UtQBE_ZaOaEF.avif 1600w",
    "webp": " /_astro/F44.Bj6UtQBE_Z2fzwlc.webp 1200w, /_astro/F44.Bj6UtQBE_ZCf9yt.webp 1600w",
    "jpeg": " /_astro/F44.Bj6UtQBE_Z130GMv.jpeg 1200w, /_astro/F44.Bj6UtQBE_1a3vOk.jpeg 1600w",
}.items():
    for url in re.findall(r'(/_astro/[^ ,]+)', extra):
        assert (root / url.lstrip("/")).is_file(), url
    picture = re.sub(r'(srcset="[^"]+\.'+ext+r' 800w)(")',lambda m:m.group(1)+","+extra+m.group(2),picture,count=1)
picture = re.sub(r'sizes="[^"]+"', 'sizes="(min-width: 1000px) 76vw, 100vw"', picture)
picture = picture.replace('loading="lazy"', 'loading="eager"').replace('fetchpriority="auto"', 'fetchpriority="high"')
hero = re.search(r'<figure\b[^>]*class="photo photo--fill hero__bg"[^>]*>.*?</figure>',s,re.S)
assert hero, "Missing existing hero"
# The export still preloads the old F22 image. Preload the same responsive
# AVIF candidate as the real F44 hero, without changing its layout or fallback.
preload = re.search(r'<link\b[^>]*rel="preload"[^>]*as="image"[^>]*>', s)
avif = re.search(r'<source srcset="([^"]+)" type="image/avif" sizes="([^"]+)">', picture)
assert preload and "F22." in preload[0] and avif, "Expected homepage preload/source missing"
once(preload[0], f'<link rel="preload" as="image" type="image/avif" '
     f'imagesrcset="{avif[1]}" imagesizes="{avif[2]}" fetchpriority="high">')
once(hero.group(), '<figure class="photo photo--fill hero__bg" style="--pos:50% 50%;--pos-m:65% 45%" data-photo="F44"><div class="photo__frame">'+picture+'</div></figure>')
s,n = re.subn(r'<h1 id="hero-title">.*?</h1>', '<h1 id="hero-title"><span>Betontechniek.</span><span>Vakmanschap.</span></h1>',s,count=1,flags=re.S)
assert n == 1
once('<p class="eyebrow eyebrow--light">JM Betonservice · Dordrecht</p>', '<p class="eyebrow eyebrow--light">Beton- en vloerspecialist · Dordrecht</p>')
s,n = re.subn(r'(<div class="hero__copy">.*?<p class="lead">).*?(</p>)',r'\g<1>Van betonreparatie en balkonherstel tot gietvloeren: gericht herstel en afwerking voor uw woning, bedrijf of vastgoed.\g<2>',s,count=1,flags=re.S)
assert n == 1
s,n = re.subn(r'(<div class="hero__copy">.*?<div class="btn-row">).*?(</div></div></div></section>)',r'\g<1><a class="btn btn--primary" href="/contact/">Bespreek uw project <span aria-hidden="true">↗</span></a><a class="btn btn--outline-light" href="/projecten/">Bekijk ons werk <span aria-hidden="true">↗</span></a><a class="jm-hero-phone" href="tel:+31648381164">Bel 06 48 38 11 64</a>\g<2>',s,count=1,flags=re.S)
assert n == 1
once('</div></div></section><section class="trust"', '</div></div><div class="jm-hero-caption"><small>Uit ons eigen werkarchief</small><strong>Vloerafwerking</strong></div></section><section class="trust"')
s,n = re.subn(r'(<section class="trust" aria-label="Kerngegevens"><div class="container">)<ul>.*?</ul>',r'\g<1><ul class="jm-credentials"><li><div><small>Kwaliteit</small><strong>die telt.</strong></div></li><li><div><strong>16<span>+</span></strong><small>Jaar praktijkervaring</small></div></li><li><div><strong>VCA<span aria-hidden="true"> ✓</span></strong><small>Gecertificeerd</small></div></li><li><div><strong>Vakmanschap<span aria-hidden="true"> ✓</span></strong><small>Gecertificeerd</small></div></li><li><div><strong>Dordrecht</strong><small>En omgeving</small></div></li></ul>',s,count=1,flags=re.S)
assert n == 1
# Existing service cards and links are retained. The audience paths are
# descriptive links to existing pages, not fabricated VvE references.
audience = '''<section class="jm-audience section" aria-labelledby="jm-audience-title"><div class="container"><p class="eyebrow">Voor uw situatie</p><h2 id="jm-audience-title">Een passende aanpak voor ieder project.</h2><div class="jm-audience-grid"><article><small>01 / WONEN</small><h3>Particulieren</h3><p>Een nieuwe vloer, balkonafwerking of herstel van beschadigd beton. Bespreek de ondergrond en de gewenste afwerking.</p><a class="text-link" href="/contact/?doelgroep=particulier">Bespreek uw woningproject →</a></article><article><small>02 / VASTGOED</small><h3>VvE’s en beheerders</h3><p>Leg de situatie, bereikbaarheid en eventuele betonschade voor. Bespreek wie verantwoordelijk is voor de constructie en afwerking.</p><a class="text-link" href="/diensten/balkoncoatings/">Bekijk balkonrenovatie →</a></article><article><small>03 / ZAKELIJK</small><h3>Bedrijven en aannemers</h3><p>Vloerafwerking en betonwerk afgestemd op gebruik, belasting en planning. Bespreek uw technische wensen.</p><a class="text-link" href="/bedrijven/">Bekijk zakelijke mogelijkheden →</a></article></div></div></section>'''
once('<section class="section section--steps" id="werkwijze"',audience+'<section class="section section--steps" id="werkwijze"')
# Showcase the existing gallery before FAQ and keep all existing image links,
# filtering, JavaScript and FAQ markup intact.
once('<h2>Projecten in beeld</h2>','<h2>Ons werk. In beeld.</h2>')
# Connect the homepage work collection to the existing specialty route.
home_gallery = '<div class="gallery" data-gallery><ul class="gallery__filters" role="list">'
once(home_gallery,
     '<p id="jm-betonschade-werk">Ziet u bij uw eigen trap of balkonrand scheuren of los beton? '
     '<a href="/diensten/betonreparatie/">Lees hoe wij betonschade in Dordrecht beoordelen</a> of '
     '<a href="/projecten/#buitentrap-langs-bakstenen-muur">bekijk onze werkfoto van een buitentrap</a>. '
     'Twijfelt u of het beton zelf beschadigd is of alleen de afwerking slijt? '
     '<a href="/tips-advies/betonrot-herkennen/">Herken de signalen van betonrot</a> of lees '
     '<a href="/tips-advies/balkonvloer-coaten/">wanneer een balkonvloer een nieuwe coating kan krijgen</a>.</p>' + home_gallery)
# Use clear text for certifications; no unverified badge, registration number,
# company-versus-person certificate level, review scores or project counts.
css = """<style id="jm-architect-design">
#main .hero{min-height:0;background:#181919;display:flex;align-items:center}
#main .hero:before{background:linear-gradient(90deg,#181919 0%,#181919f5 29%,#181919b8 45%,#1819191a 73%,#1819190a 100%)}
#main .hero__bg{left:30%}
#main .hero__bg img{filter:none;object-position:50% 50%}
#main .hero__inner{padding-block:clamp(50px,5vw,100px)}
#main .hero__copy{max-width:760px;position:relative}
#main .hero h1{font-family:Arial,Helvetica,sans-serif;font-weight:800;font-size:clamp(42px,5.3vw,82px);letter-spacing:-.052em;line-height:1.04;max-width:none;text-wrap:initial}
#main .hero h1 span{display:block}
#main .hero h1:after{content:"";display:block;width:180px;max-width:46%;height:4px;background:#b51222;margin:22px 0}
#main .hero .lead{max-width:43ch;font-size:clamp(16px,1.35vw,20px);line-height:1.55;color:#f0eeee;margin-top:0}
#main .hero .btn-row{gap:12px;flex-wrap:wrap}
#main .hero .btn{min-height:54px;border-radius:2px;font-weight:700}
#main .hero .btn--primary{background:#b51222;color:white}
.jm-hero-phone{color:white;text-decoration:underline;font-size:14px;min-height:44px;display:inline-flex;align-items:center}
.jm-hero-caption{position:absolute;right:5%;bottom:32px;padding:13px 20px;background:#181919e8;border-left:3px solid #b51222;color:#fff}
.jm-hero-caption small,.jm-hero-caption strong{display:block}.jm-hero-caption small{letter-spacing:.11em;text-transform:uppercase;font-size:10px;color:#ddd}.jm-hero-caption strong{font-size:18px}
#main .trust{background:#fff;color:#181919}
#main .trust .jm-credentials{grid-template-columns:repeat(5,minmax(0,1fr));gap:0;padding:24px 0}
#main .trust .jm-credentials li{min-width:0;display:block;text-align:left;padding:0 16px}
#main .trust .jm-credentials li:first-child{padding-left:0}
.jm-credentials strong,.jm-credentials small{display:block}
.jm-credentials strong{font-family:Arial,Helvetica,sans-serif;font-size:clamp(20px,2vw,29px);font-weight:800;letter-spacing:-.04em;line-height:1.2;overflow-wrap:anywhere}
.jm-credentials strong span{color:#b51222;font-size:.72em}
.jm-credentials small{font-size:13px;color:#575757;line-height:1.35;margin-top:6px}
.jm-credentials li:first-child small{color:#b51222;text-transform:uppercase;font-weight:700;letter-spacing:.1em}
#main #diensten .card__media .photo__frame{aspect-ratio:16/10}
#main #diensten .card{border-radius:3px}
#main #diensten .card__body{padding:clamp(15px,2vw,27px)}
#main #diensten .card h3{font-weight:750}
.jm-audience{background:#f5f3f0}
.jm-audience-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:25px}
.jm-audience-grid article{min-width:0;background:white;border-top:3px solid #b51222;padding:clamp(20px,3vw,36px)}
.jm-audience-grid small{font-size:11px;letter-spacing:.1em;color:#a51220;font-weight:700}
.jm-audience-grid h3{margin:12px 0;font-size:23px}
.jm-audience-grid p{margin-bottom:18px}
#main .duo{grid-template-columns:minmax(0,1fr);gap:50px}
#main .duo__projects .lead{display:block;max-width:65ch}
#main .duo__projects .gallery__grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
#main .duo__projects .gallery__item .photo__frame{aspect-ratio:16/10}
#main .duo__faq{max-width:960px;width:100%;margin-inline:auto}
#main a:focus-visible,#main button:focus-visible{outline:3px solid #b51222;outline-offset:3px}
@media(min-width:1000px){#main .hero{min-height:clamp(495px,40vw,700px)}#main .hero>.container{width:min(90%,1500px)}}
@media(max-width:999px){#main .hero__bg{left:0}#main .hero:before{background:linear-gradient(90deg,#181919f5,#18191985 75%,#18191955)}.jm-hero-caption{display:none}#main .trust .jm-credentials{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}#main .trust .jm-credentials li{padding:0 12px;border-left:0}#main .trust .jm-credentials li:first-child{grid-column:1/-1;padding:0 12px}.jm-audience-grid{grid-template-columns:1fr}}
@media(max-width:600px){#main .hero{display:block}#main .hero__bg{inset:0 0 auto;height:235px;position:absolute}#main .hero__bg .photo__frame{height:100%}#main .hero:before{background:linear-gradient(180deg,transparent 65px,#181919 235px)}#main .hero__inner{padding-top:205px;padding-bottom:30px}#main .hero h1{font-size:clamp(32px,9vw,44px);letter-spacing:-.045em}#main .hero h1:after{margin:16px 0;width:95px}#main .hero .lead{font-size:16px}#main .hero .btn-row{display:flex;flex-direction:column;align-items:stretch}#main .hero .btn{width:100%;justify-content:center}.jm-hero-phone{justify-content:center}#main .trust .jm-credentials{padding:18px 0;gap:14px}#main .trust .jm-credentials li{padding:0 6px}#main .trust .jm-credentials li:first-child{padding:0 6px} .jm-credentials strong{font-size:21px} .jm-credentials small{font-size:12px}#main .duo__projects .gallery__grid{gap:8px}#main #diensten .card__media .photo__frame{aspect-ratio:4/3}}
</style>"""
assert 'id="jm-architect-design"' not in s
once("</head>",css+"</head>")
home.write_text(s,encoding="utf-8")
print("JM Architectural homepage applied: F44 archive image, credentials, audience routes, portfolio, responsive layout.")

# Concrete repair has a different quote basis than floor installations.
# Keep the existing service URL and reuse the existing price/FAQ components.
repair = root / "diensten/betonreparatie/index.html"
source = repair.read_text(encoding="utf-8")
lead = ('Scheuren, afbrokkelend beton en beschadigde randen verdienen een gerichte aanpak. '
        'JM Betonservice kijkt naar de aard en oorzaak van de schade voordat de herstelwerkzaamheden worden bepaald.')
lead_new = (
    'Beton laten herstellen in Dordrecht of de Drechtsteden? Ziet u scheuren, roestsporen of afbrokkelend beton '
    'aan bijvoorbeeld een balkonrand of vloer? JM Betonservice kijkt eerst naar de oorzaak en de omvang van de schade.'
)
assert source.count(lead) == 1
source = source.replace(lead, lead_new, 1)
price_old = '<h2 id="price-title">Wat bepaalt de prijs?</h2>'
price_new = '<h2 id="price-title">Wat kost betonreparatie?</h2>'
assert source.count(price_old) == 1
source = source.replace(price_old, price_new, 1)
lo = source.index(price_new)
hi = source.index('</section>', lo)
price = source[lo:hi]
checklist = (
    '<ul class="checklist"><li>Het aantal en de grootte van de beschadigde plekken</li>'
    '<li>De diepte van de schade en de staat van de wapening</li>'
    '<li>De hoogte en bereikbaarheid van de plek</li>'
    '<li>Onderzoek, voorbereiding en benodigde afwerking</li></ul>'
)
price, n = re.subn(r'<ul class="checklist">.*?</ul>', lambda _: checklist, price, count=1)
assert n == 1
source = source[:lo] + price + source[hi:]

faq_anchor = '<details><summary>Kan ik beschadigd beton zomaar overschilderen?</summary>'
faq = (
    '<details><summary>Betonrot aan een balkonrand: met wie neem ik contact op?</summary>'
    '<p class="faq__a">Meld schade aan een gemeenschappelijk balkon of gevel eerst bij de VvE of beheerder. '
    'Heeft u losse, vallende delen of vermoedt u constructieve schade, houd afstand en laat het deskundig beoordelen. '
    'Lees ook wanneer <a href="/diensten/balkoncoatings/">balkonrenovatie of een nieuwe afwerking</a> aan de orde is.</p></details>'
)
assert source.count(faq_anchor) == 1
advice_heading = '<h2>Gericht advies over betonschade</h2>'
assert source.count(advice_heading) == 1
followup, n = re.subn(
    re.escape(advice_heading) + r'(<div class="prose">)<p>[^<]+</p>',
    lambda match: '<h2 id="jm-betonschade-inspectie">Is een bezoek nodig om de schade te beoordelen?</h2>'
    + match[1] + '<p>Met foto’s kunnen we de eerste vragen bepalen. Ze laten niet altijd zien '
    'hoe diep een scheur loopt of hoe het beton achter de zichtbare plek eraan toe is. Bij een terugkerende '
    'scheur helpt het als u vertelt wanneer die terugkwam en wat er eerder aan de plek is gedaan. '
    'Als de schade niet goed te overzien is, bespreken we welke beoordeling ter plaatse nodig is vóór een herstelvoorstel.</p>',
    source, count=1,
)
assert n == 1, "Concrete repair assessment copy anchor changed"
# Answer the repair decision for individual owners, without DIY structural advice.
owner_faq = (
    '<details><summary>Wanneer moet ik beton laten repareren door een specialist?</summary>'
    '<p class="faq__a">Ook bij een eigen woning kunnen scheuren, roeststrepen of afbrokkelende stukken wijzen op schade die verder gaat dan de afwerklaag. '
    'Laat een balkonrand, trap of ander dragend onderdeel met zulke signalen deskundig beoordelen. '
    'Houd afstand bij losse of vallende delen; ga niet zelf hakken of schuren om de diepte te controleren. '
    'Maak alleen vanaf een veilige plek een overzichtsfoto en een detailfoto. '
    'Bekijk <a href="/tips-advies/betonrot-herkennen/">de herkenningspunten van betonrot</a> of '
    '<a href="/contact/?dienst=betonreparatie">leg uw reparatievraag voor</a>. '
    'Bij gemeenschappelijke bouwdelen stemt u dit af met de VvE of beheerder.</p></details>'
)
assert followup.count(faq_anchor) == 1
repair.write_text(followup.replace(faq_anchor, faq + owner_faq + faq_anchor, 1), encoding="utf-8")

# Distinguish two buyer journeys on the existing local service URLs.
def local_offer(path, service, heading, intro, items, faq_heading, faq_text):
    file = root / path
    html = file.read_text(encoding="utf-8")
    start = html.index('aria-labelledby="price-title"')
    stop = html.index('</section>', start)
    old = html[start:stop]
    offer, count = re.subn(
        r'<h2 id="price-title">Wat bepaalt de prijs\?</h2><p>.*?</p>',
        lambda _: f'<h2 id="price-title">{heading}</h2><p>{intro}</p>',
        old, count=1, flags=re.S,
    )
    assert count == 1 and f'href="/contact/?dienst={service}"' in offer, path
    offer, count = re.subn(
        r'<ul class="checklist">.*?</ul>',
        lambda _: '<ul class="checklist">' + ''.join(f'<li>{item}</li>' for item in items) + '</ul>',
        offer, count=1, flags=re.S,
    )
    assert count == 1, path
    html = html[:start] + offer + html[stop:]
    anchor = '<div class="faq"><details>'
    assert html.count(anchor) == 1, path
    addition = f'<details><summary>{faq_heading}</summary><p class="faq__a">{faq_text}</p></details>'
    file.write_text(html.replace(anchor, '<div class="faq">' + addition + '<details>', 1), encoding="utf-8")


local_offer(
    'diensten/balkoncoatings/index.html', 'balkoncoatings',
    'Wat kost het renoveren van een betonnen balkon?',
    'Bij een aanvraag in Dordrecht of de Drechtsteden maken de staat van het beton, de afwatering en de bereikbaarheid verschil. '
    'Een nieuwe afwerking is een andere opdracht dan eerst beton herstellen en daarna coaten.',
    (
        'Stuur overzichtsfoto’s van het loopvlak, de randen en de afvoer als die veilig bereikbaar zijn.',
        'Noteer het aantal balkons, de geschatte afmetingen, de verdieping en de toegang.',
        'Meld scheuren, roestsporen of lekkage en geef aan of de aanvraag via een VvE loopt.',
    ),
    'Wat heeft een VvE nodig voor een aanvraag voor balkonherstel?',
    'Geef aan of het om één balkon gaat of om meerdere balkons en wie het aanspreekpunt is. '
    'Als losse delen kunnen vallen of de constructie beschadigd lijkt, houd afstand en meld het bij de beheerder. '
    'Bekijk ook <a href="/diensten/betonreparatie/">betonreparatie bij beschadigde balkonranden</a>.',
)

local_offer(
    'diensten/epoxyvloeren/index.html', 'epoxyvloeren&amp;doelgroep=bedrijf',
    'Wat kost een epoxyvloer voor een garage of werkplaats?',
    'Voor een offerte in Dordrecht of de Drechtsteden tellen niet alleen de vierkante meters, maar ook de staat van de ondervloer en het gebruik. '
    'Stuur foto’s mee en geef aan wanneer de ruimte weer in gebruik moet zijn.',
    (
        'Afmetingen, bestaande vloer en eventuele oude coating, olieplekken of scheuren.',
        'Dagelijkse belasting, bijvoorbeeld auto’s, gereedschap of rijdende karren.',
        'Gewenste grip, reiniging en de tijd die de ruimte buiten gebruik kan blijven.',
    ),
    'Kan ik kiezen tussen een epoxyvloer en coaten van mijn bestaande betonvloer?',
    'Dat hangt af van de staat van het beton, de benodigde voorbereiding en hoe zwaar de vloer wordt belast. '
    'Bekijk <a href="/diensten/vloercoatings/">vloercoatings op een bestaande ondergrond</a> of beschrijf uw gebruik en planning voor advies.',
)

portfolio = root / 'projecten/index.html'
html = portfolio.read_text(encoding="utf-8")
anchor = 'href="/diensten/betonreparatie/">betonherstel en betonrot</a>.</p>'
assert html.count(anchor) == 1
html = html.replace(anchor, anchor + '<p>Een situatie zoals op de foto’s? Bekijk welke informatie helpt bij een offerte voor '
    '<a href="/diensten/balkoncoatings/">balkonrenovatie</a> of een '
    '<a href="/diensten/epoxyvloeren/">epoxyvloer voor een garage of werkplaats</a>.</p>', 1)
portfolio.write_text(html, encoding="utf-8")

# Distinct decision support, not extra URLs or repeated locality text.
guides = {
    'betonreparatie': (
        'jm-beton-voorstel', 'Zo vergelijkt u voorstellen voor betonreparatie',
        '<p>Twee offertes kunnen allebei “betonherstel” heten, maar toch iets anders omvatten. '
        'Vraag welk deel van het beton wordt aangepakt en welk werk nog niet kan worden ingeschat zonder nadere beoordeling.</p>'
        '<ul class="checklist"><li><strong>Omvang:</strong> staat er welke balkonnen, randen of andere delen zijn meegenomen, '
        'en hoe extra schade wordt besproken als die pas na het openen zichtbaar wordt?</li>'
        '<li><strong>Toegang:</strong> wie regelt eventuele toegang vanaf buiten en het afzetten van de plek? '
        'Bij werk boven een doorgang is dat een apart punt om vast te leggen.</li>'
        '<li><strong>Afwerking:</strong> vraag of het voorstel alleen herstel van het beton omvat, '
        'of ook de zichtbare afwerking en aansluiting op het bestaande oppervlak.</li></ul>'
        '<p>Bij terugkerend vocht of een lekkende scheur is eerst duidelijkheid over de oorzaak nodig. '
        'Lees ook over <a href="/diensten/injectiewerk-vochtproblemen/">scheuren en vochtproblemen</a>. '
        'Bij twijfel over constructieve veiligheid is beoordeling door een deskundige nodig.</p>'
    ),
    'balkoncoatings': (
        'jm-balkon-vve-plan', 'Balkonrenovatie plannen met bewoners en VvE',
        '<p>Bij meerdere balkons kan de schade per woning verschillen. Maak voor een eerste gesprek een overzicht per balkon: '
        'wat is er zichtbaar, waar zit vocht, en welk deel is vanaf de woning of vanaf buiten toegankelijk?</p>'
        '<ul class="checklist"><li><strong>Stem het besluit af:</strong> leg met de beheerder vast welke delen bij de gezamenlijke opdracht horen. '
        'Neem daarbij de balkonranden, afvoeren en aansluitingen bij de deuren mee.</li>'
        '<li><strong>Plan de toegang:</strong> spreek af wie bewoners informeert over toegang, het leeghalen van balkons en de periode '
        'waarin ze het balkon niet kunnen gebruiken. Laat ruimte voor weersafhankelijke werkzaamheden.</li>'
        '<li><strong>Maak de oplevering concreet:</strong> vraag hoe u hoort wanneer het balkon weer toegankelijk is, '
        'welke reiniging past bij de afwerking en bij wie u een later probleem meldt.</li></ul>'
        '<p>Wilt u eerst weten of het loopvlak alleen een nieuwe afwerking nodig heeft? '
        'Bekijk de verschillen in <a href="/tips-advies/balkonvloer-coaten/">het advies over een balkonvloer coaten</a>.</p>'
    ),
    'epoxyvloeren': (
        'jm-epoxy-in-gebruik', 'Een epoxyvloer plannen zonder verrassingen',
        '<p>Een garage of werkplaats moet vaak snel weer open. Bespreek daarom niet alleen het leggen van de vloer, '
        'maar de hele periode vanaf het vrijmaken van de ruimte tot de hervatting van het werk.</p>'
        '<ul class="checklist"><li><strong>Voor het werk:</strong> geef aan welke machines, stellingen of voertuigen weg kunnen '
        'en welke delen bereikbaar moeten blijven. Meld plekken met olie, oude lijm of een afbladderende coating.</li>'
        '<li><strong>Bij de keuze:</strong> vertel waar de vloer regelmatig nat wordt en waar voertuigen draaien of parkeren. '
        'Gewenste grip, reiniging en slijtage zijn niet overal in dezelfde ruimte gelijk.</li>'
        '<li><strong>Na het leggen:</strong> vraag afzonderlijk wanneer voetverkeer, voertuigen en het terugplaatsen van zware spullen zijn toegestaan. '
        'Een beloopbare vloer is niet automatisch klaar voor de zwaarste belasting.</li></ul>'
        '<p>Weet u nog niet welke afwerking past? Lees <a href="/tips-advies/gietvloer-of-epoxyvloer/">het verschil tussen een gietvloer en epoxyvloer</a> '
        'en leg de gewenste planning naast de eisen van uw ruimte.</p>'
    ),
}
for slug, (block, heading, body) in guides.items():
    page = root / 'diensten' / slug / 'index.html'
    html = page.read_text(encoding="utf-8")
    anchor = '<section class="section section--tight" aria-labelledby="gal-title">'
    assert html.count(anchor) == 1 and f'id="{block}"' not in html, slug
    guide = (f'<section class="section section--tight" aria-labelledby="{block}"><div class="container">'
             f'<h2 id="{block}">{heading}</h2>{body}</div></section>')
    page.write_text(html.replace(anchor, guide + anchor, 1), encoding="utf-8")

# Show what the archive supports without inventing a job address, material, or repair method.
work_examples = (
    ('balkoncoatings', 'balkonvloer-met-hekwerk', 'F02', 'Balkonvloer langs het hekwerk',
     'Op deze foto loopt de grijze balkonvloer tot langs het metalen hekwerk. Stuur bij uw eigen aanvraag ook een foto van de deurdrempel en afvoer. Zo kunnen we bespreken of alleen de afwerking aan de beurt is of ook de aansluitingen aandacht vragen.',
     'Bekijk balkonrenovatie', 'Bespreek uw balkon'),
    ('betonreparatie', 'buitentrap-langs-bakstenen-muur', 'F34', 'Buitentrap langs een bakstenen muur',
     'Op deze foto zijn de treden en hun voorranden goed zichtbaar. Brokkelt uw buitentrap af? Stuur een overzicht van de hele trap en een close-up van de beschadigde trederand. Vermeld ook of dit de enige toegang tot het pand is.',
     'Bekijk betonreparatie', 'Leg uw betonschade voor'),
    ('epoxyvloeren', 'grijze-bedrijfsvloer', 'F13', 'Grijze vloer in een bedrijfsruimte',
     'Op deze foto ziet u een groot doorlopend grijs vloeroppervlak. Voor advies over uw eigen bedrijfsvloer helpt een overzicht van de hele ruimte, plus foto’s van slijtage bij de ingang en op rijroutes. Vertel ook wanneer de vloer weer belast moet kunnen worden.',
     'Bekijk epoxyvloeren', 'Bespreek uw bedrijfsvloer'),
)
source = portfolio.read_text(encoding="utf-8")
cards = []
for service, fragment, photo, title, caption, service_cta, quote_cta in work_examples:
    figures = re.findall(rf'<figure\b[^>]*\bdata-photo="{photo}"[^>]*>.*?</figure>', source, re.S)
    assert len(figures) == 1, photo
    figure = figures[0].replace('sizes="(min-width: 62em) 400px, 50vw"',
                                'sizes="(min-width: 820px) 360px, 92vw"')
    cards.append(
        f'<article class="jm-work-card" id="{fragment}" aria-labelledby="{fragment}-titel">{figure}'
        f'<div><h3 id="{fragment}-titel">{title}</h3><p>{caption}</p>'
        f'<a class="text-link" href="/diensten/{service}/">{service_cta} →</a>'
        f'<a class="text-link" href="/contact/?dienst={service}">{quote_cta} →</a></div></article>'
    )
    path = root / 'diensten' / service / 'index.html'
    service_html = path.read_text(encoding="utf-8")
    heading = '<h2 id="gal-title">Uit ons werkarchief</h2>'
    assert service_html.count(heading) == 1, service
    path.write_text(service_html.replace(
        heading, heading + f'<p><a class="text-link" href="/projecten/#{fragment}">'
        f'Bekijk het werkvoorbeeld: {title.lower()} →</a></p>'
        '<p><a class="text-link" href="/projecten/#jm-werkvoorbeelden">'
        'Bekijk meer werkfoto’s, veelal uit Dordrecht →</a></p>', 1), encoding="utf-8")

gallery_start = '<section class="section"><div class="container"><div class="gallery" data-gallery>'
assert source.count(gallery_start) == 1
example_section = (
    '<section class="section section--tight jm-work" aria-labelledby="jm-werkvoorbeelden"><div class="container">'
    '<p class="eyebrow">Uit ons werkarchief</p><h2 id="jm-werkvoorbeelden">Werkvoorbeelden</h2>'
    '<p class="lead">Een groot deel van de foto’s op deze pagina is gemaakt tijdens ons werk in Dordrecht. Bekijk drie voorbeelden en lees welke foto’s ons helpen bij uw aanvraag.</p>'
    f'<div class="jm-work-grid">{"".join(cards)}</div></div></section>'
    '<style>.jm-work-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:24px}'
    '.jm-work-card{min-width:0;border:1px solid #d5d3d0;border-radius:12px;overflow:hidden;scroll-margin-top:115px}'
    '.jm-work-card .photo{margin:0}.jm-work-card>div{padding:18px}.jm-work-card h3{margin-top:0}'
    '.jm-work-card .text-link{display:block;width:fit-content;padding:6px 0}'
    '@media(max-width:819px){.jm-work-grid{grid-template-columns:minmax(0,1fr)}}</style>'
)
portfolio.write_text(source.replace(gallery_start, example_section + gallery_start, 1), encoding="utf-8")


# Searchers already find the comparison. Help them choose and reach the
# matching service earlier, without turning the advice into a duplicate sales page.
advice = root / 'tips-advies/gietvloer-of-epoxyvloer/index.html'
source = advice.read_text(encoding="utf-8")
anchor = '<h2>Wanneer dit relevant is</h2>'
assert source.count(anchor) == 1
choice = (
    '<div class="info-box" aria-labelledby="jm-vloer-keuze">'
    '<h2 id="jm-vloer-keuze">Woonvloer, garage of werkplaats: waar let u op?</h2>'
    '<ul class="checklist">'
    '<li><strong>Woonruimte:</strong> kijk naar het loopcomfort, de uitstraling en of de vloer moet passen bij vloerverwarming. '
    'Bekijk <a href="/diensten/gietvloeren/">gietvloeren voor woningen</a>.</li>'
    '<li><strong>Garage of werkplaats:</strong> denk aan banden, gereedschap, olie en waar de vloer nat kan worden. '
    'Welke grip en voorbereiding nodig zijn, hangt af van uw gebruik en ondervloer. '
    'Bekijk <a href="/diensten/epoxyvloeren/">epoxyvloeren voor garages en werkplaatsen in Dordrecht</a>.</li>'
    '<li><strong>Een bestaande betonvloer behouden:</strong> een coating kan voldoende zijn als de ondergrond geschikt is. '
    'Laat oude lagen, scheuren of olieplekken beoordelen en bekijk <a href="/diensten/vloercoatings/">coatings voor een bestaande vloer</a>.</li>'
    '</ul><h3 id="jm-epoxy-gietvloer-of-coating">Epoxy gietvloer of coating: wat staat er in de offerte?</h3>'
    '<p>Beide namen kunnen naar een afwerking met epoxy verwijzen. Vergelijk daarom niet alleen het woord “epoxy”, '
    'maar laat opschrijven welke lagen worden aangebracht, vanaf de bestaande vloer tot de toplaag. '
    'Vraag ook of het verwijderen van een oude laag en het herstellen van beschadigingen in de prijs zitten. '
    'Als twee voorstellen daarin verschillen, is een prijs per vierkante meter niet één op één vergelijkbaar.</p>'
    '<h3 id="jm-pu-of-epoxy">PU of epoxy gietvloer: wat past bij uw ruimte?</h3>'
    '<p>PU staat voor polyurethaan; epoxy is een andere kunsthars. Het materiaal alleen vertelt niet of een vloer past. '
    'In een woonkamer zijn loopcomfort en vloerverwarming belangrijke vragen. Voor een garage of werkplaats tellen ook bandenbelasting, grip en het schoonmaken. '
    'Vergelijk daarom de volledige vloeropbouw en vraag welke eigenschappen voor uw gebruik worden onderbouwd.</p>'
    '<h3 id="jm-gietvloer-of-pvc">Gietvloer of PVC: wat is het verschil?</h3>'
    '<p>Een gietvloer wordt vloeibaar aangebracht en vormt na uitharding doorgaans een aaneengesloten oppervlak. PVC bestaat meestal uit afzonderlijke stroken of tegels. '
    'Voor beide zijn de vlakheid en staat van de ondervloer belangrijk. Bij de keuze voor een woning kunt u de uitstraling, het loopcomfort, de geschiktheid voor vloerverwarming, onderhoud en de benodigde voorbereiding vergelijken. '
    'Vraag ook of het verwijderen van de bestaande vloer en het egaliseren in de offerte zijn opgenomen. '
    'Wilt u een naadloze afwerking laten aanbrengen? Bekijk onze <a href="/diensten/gietvloeren/">gietvloeren voor woningen in Dordrecht</a>. '
    'Deze vergelijking is keuzehulp; JM biedt op deze pagina geen PVC-legservice aan.</p>'
    '<h3 id="jm-epoxy-buiten">Kan een epoxy gietvloer ook buiten?</h3>'
    '<p>Kies voor een balkon niet automatisch hetzelfde vloersysteem als binnen. Laat toetsen of het systeem geschikt is voor buitengebruik '
    'en bespreek zon, regen, afwatering en grip bij nat weer. Ziet u scheuren of losse stukken? Laat de schade dan eerst beoordelen. '
    'Lees hoe we kijken naar <a href="/diensten/balkoncoatings/">balkonreparatie en een passende afwerking</a>.</p></div>'
)
advice.write_text(source.replace(anchor, choice + anchor, 1), encoding="utf-8")

# A descriptive existing link connects the related floor-preparation advice
# to the comparison without creating another competing epoxy landing page.
underfloor_advice = root / 'tips-advies/vloer-voorbereiden/index.html'
source = underfloor_advice.read_text(encoding="utf-8")
related = '<a class="text-link" href="/tips-advies/gietvloer-of-epoxyvloer/">Lees de uitleg'
assert source.count(related) == 1
underfloor_advice.write_text(source.replace(related,
    '<a class="text-link" href="/tips-advies/gietvloer-of-epoxyvloer/">Vergelijk een epoxy gietvloer met een coating', 1),
    encoding="utf-8")

# Let visitors recognize their specific job from the existing service overview.
# Link each problem to one primary service; keep all existing URLs and cards.
service_index = root / 'diensten/index.html'
source = service_index.read_text(encoding="utf-8")
job_cards = {
    'gietvloeren': (
        'Een gietvloer laten aanbrengen',
        'Een naadloze afwerking voor uw woonkamer, keuken of andere binnenruimte. Bespreek de ondervloer, gewenste uitstraling en het dagelijks gebruik.',
        'Bekijk gietvloeren voor woningen',
    ),
    'epoxyvloeren': (
        'Epoxyvloer voor garage of werkplaats',
        'Zoekt u een vloer voor auto’s, gereedschap of rijdende karren? Stem de vloeropbouw af op belasting, grip, schoonmaak en wanneer de ruimte weer open moet.',
        'Bekijk epoxyvloeren voor garage en werkplaats',
    ),
    'vloercoatings': (
        'Een bestaande betonvloer coaten',
        'Wilt u uw garagevloer of werkplaatsvloer opnieuw laten coaten? De staat van de bestaande vloer bepaalt of alleen een nieuwe afwerklaag mogelijk is.',
        'Bekijk vloercoatings op bestaand beton',
    ),
    'grindvloeren': (
        'Een grindvloer met zichtbare korrelstructuur',
        'Zoekt u een decoratieve vloer met een korrelstructuur? Bespreek het gebruik, de gewenste korrel en het onderhoud voordat u een systeem kiest.',
        'Bekijk mogelijkheden voor grindvloeren',
    ),
    'egaliseren': (
        'Een ongelijke vloer laten egaliseren',
        'Zijn er hoogteverschillen of reparatieplekken? Laat beoordelen welke voorbereiding nodig is voordat een nieuwe vloerafwerking wordt aangebracht.',
        'Bekijk voorbereiding en vloeregalisatie',
    ),
    'balkoncoatings': (
        'Een betonnen balkon renoveren of coaten',
        'Bij een versleten balkonvloer kan een nieuwe afwerking passen. Bij scheuren of los beton moet u eerst weten of er herstel nodig is. Ook voor VvE’s en beheerders.',
        'Bekijk balkonrenovatie en balkoncoating',
    ),
    'betonreparatie': (
        'Betonrot of beschadigde randen herstellen',
        'Is een betonnen trede afgebrokkeld of ziet u roestsporen of scheuren aan de balkonrand? Laat beoordelen wat er hersteld moet worden.',
        'Bekijk betonreparatie in Dordrecht',
    ),
    'injectiewerk-vochtproblemen': (
        'Scheuren in beton laten beoordelen voor injectie',
        'Een scheur die vocht doorlaat vraagt om een andere beoordeling dan oppervlakkige schade. Eerst kijken waar het vocht vandaan komt en of injectiewerk zinvol is.',
        'Bekijk scheurinjectie bij vochtproblemen',
    ),
}
for slug, (title, description, label) in job_cards.items():
    pattern = (rf'<h3>[^<]+</h3>\s*<p>[^<]+</p>\s*'
               rf'(<a class="text-link" href="/diensten/{slug}/">)[^<]+(<span class="arrow")')
    source, n = re.subn(pattern, lambda m: f'<h3>{title}</h3><p>{description}</p>{m[1]}{label}{m[2]}', source)
    assert n == 1, slug
old_intro = ('Bij JM Betonservice kunt u terecht voor een nieuwe vloerafwerking, werkzaamheden aan uw balkon of het herstellen van beschadigd beton. Kies hieronder de dienst waarover u meer wilt weten.')
assert source.count(old_intro) == 1
source = source.replace(old_intro,
    'Zoekt u in Dordrecht of de Drechtsteden een vakman voor betonherstel, een versleten balkon of een nieuwe vloer? Kies hieronder wat u wilt aanpakken. U hoeft de naam van het materiaal of de werkwijze nog niet te weten.', 1)
service_index.write_text(source, encoding="utf-8")

# A different decision from the existing epoxy-floor offer: when a client can
# keep a floor and renew its coating, and what to discuss if that won't work.
coatings = root / 'diensten/vloercoatings/index.html'
source = coatings.read_text(encoding="utf-8")
anchor = '<section class="section section--tight" aria-labelledby="gal-title">'
assert source.count(anchor) == 1
renew = (
    '<section class="section section--tight" aria-labelledby="jm-garagevloer-opnieuw"><div class="container">'
    '<h2 id="jm-garagevloer-opnieuw">Een garagevloer opnieuw laten coaten: kan de oude laag blijven?</h2>'
    '<p>Een slijtplek bij de ingang is iets anders dan een laag die in schilfers loskomt. Stuur van beide kanten van de garage een overzichtsfoto, '
    'en een close-up van de plekken waar de laag loslaat of waar olie in de vloer zit. Geef aan of er onder de oude coating kaal beton, tegels of een andere laag zit, voor zover u dat weet.</p>'
    '<ul class="checklist"><li><strong>Bestaande laag zit stevig vast:</strong> laat beoordelen of ze geschikt is voor een nieuwe afwerking.</li>'
    '<li><strong>De laag laat los of er is terugkerend vocht:</strong> laat eerst de oorzaak en de ondergrond beoordelen; een nieuwe laag eroverheen is niet vanzelf een oplossing.</li>'
    '<li><strong>Grote oneffenheden of intensief gebruik:</strong> vergelijk de voorbereiding en een nieuw vloersysteem, niet alleen de afwerklaag. '
    'Bekijk <a href="/diensten/egaliseren/">egaliseren van de ondervloer</a> of <a href="/diensten/epoxyvloeren/">een epoxyvloer voor de werkplaats</a>.</li></ul>'
    '<p>Vraag om een voorstel dat voorbereiding, het eventuele verwijderen van de oude laag en de heropening van de garage apart benoemt.</p>'
    '<a class="btn btn--primary" href="/contact/?dienst=vloercoatings">Bespreek uw garagevloer</a>'
    '</div></section>'
)
coatings.write_text(source.replace(anchor, renew + anchor, 1), encoding="utf-8")

# Add a small set of real work photos to the existing, submitted page sitemap.
# Derive JPEGs from the actual HTML output: regenerated Astro hashes need no
# manual changes. Only list images visibly shown on the associated page.
from html.parser import HTMLParser
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree as ET

class WorkPhotoSources(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.figures = []
        self.sources = {}

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "figure":
            self.figures.append(values.get("data-photo"))
        elif tag == "img" and self.figures and self.figures[-1]:
            if (values.get("alt") or "").strip():
                self.sources.setdefault(self.figures[-1], set()).add(values.get("src", ""))

    def handle_endtag(self, tag):
        if tag == "figure" and self.figures:
            self.figures.pop()

photo_routes = {
    "/": ("F44",),
    "/projecten/": ("F02", "F34", "F13", "F44"),
    "/diensten/balkoncoatings/": ("F02",),
    "/diensten/betonreparatie/": ("F34",),
    "/diensten/epoxyvloeren/": ("F13",),
    "/diensten/egaliseren/": ("F16",),
    "/diensten/gietvloeren/": ("F44",),
    "/diensten/grindvloeren/": ("F29",),
    "/diensten/injectiewerk-vochtproblemen/": ("F32",),
    "/diensten/vloercoatings/": ("F19",),
    "/bedrijven/": ("F06",),
}
sitemap_ns = "http://www.sitemaps.org/schemas/sitemap/0.9"
image_ns = "http://www.google.com/schemas/sitemap-image/1.1"
origin = "https://www.jmbetonservice.nl"
sitemap_path = root / "sitemap.xml"
sitemap = ET.parse(sitemap_path)
ET.register_namespace("", sitemap_ns)
ET.register_namespace("image", image_ns)
page_nodes = {entry.findtext(f"{{{sitemap_ns}}}loc"): entry
              for entry in sitemap.getroot().findall(f"{{{sitemap_ns}}}url")}
crawler = RobotFileParser()
crawler.parse((root / "robots.txt").read_text(encoding="utf-8").splitlines())
for route, photo_ids in photo_routes.items():
    page_url = origin + route
    assert page_url in page_nodes and crawler.can_fetch("Googlebot", page_url), route
    parser = WorkPhotoSources()
    parser.feed((root / route.lstrip("/") / "index.html").read_text(encoding="utf-8"))
    parser.close()
    entry = page_nodes[page_url]
    for existing in entry.findall(f"{{{image_ns}}}image"):
        entry.remove(existing)
    for photo_id in photo_ids:
        sources = parser.sources.get(photo_id, set())
        assert len(sources) == 1, (route, photo_id, sources)
        asset_url, = sources
        assert re.fullmatch(rf"/_astro/{photo_id}\.[A-Za-z0-9_-]+\.jpe?g", asset_url), asset_url
        asset = (root / asset_url.lstrip("/")).resolve()
        assert asset.is_relative_to(root.resolve()) and asset.is_file(), asset_url
        with asset.open("rb") as source_file:
            assert source_file.read(3) == b"\xff\xd8\xff", asset_url
        public_image = origin + asset_url
        assert crawler.can_fetch("Googlebot-Image", public_image), public_image
        image = ET.SubElement(entry, f"{{{image_ns}}}image")
        ET.SubElement(image, f"{{{image_ns}}}loc").text = public_image
sitemap.write(sitemap_path, encoding="utf-8", xml_declaration=True)

# Tie the same business identity to the eight service pages. Only describe
# services visibly offered on each page; no invented reviews, offers or cases.
def positioning_schema(node, element_id):
    serialized = json.dumps(node, ensure_ascii=False).replace("<", "\\u003c")
    return f'<script type="application/ld+json" id="{element_id}">{serialized}</script>'

website_id = origin + "/#website"
organization_id = origin + "/#business"
website_pattern = r'<script type="application/ld\+json" id="jm-website-schema">(.*?)</script>'
homepage = home.read_text(encoding="utf-8")
assert len(re.findall(website_pattern, homepage, re.S)) == 1
business_pattern = r'<script type="application/ld\+json" id="jm-business-schema">(.*?)</script>'
business = json.loads(re.search(business_pattern, homepage, re.S)[1])
assert business["@id"] == organization_id

def link_website(match):
    website = json.loads(match[1])
    website.update({"@id": website_id, "publisher": {"@id": organization_id}, "inLanguage": "nl-NL"})
    return positioning_schema(website, "jm-website-schema")

home.write_text(re.sub(website_pattern, link_website, homepage, count=1), encoding="utf-8")
# The archive confirms what each image shows, not individual job locations
# or the products applied. Put this evidence by the first visible photograph.
priority_services = {
    "betonreparatie": (
        "F34", "buitentrap-langs-bakstenen-muur", "Bekijk de buitentrap in ons werkarchief",
        "Buitentrap langs een bakstenen muur; de voorranden van de treden zijn zichtbaar.",
        "JM Betonservice beoordeelt scheuren, roestsporen en afbrokkelend beton aan trappen, balkonranden en vloeren in Dordrecht en de Drechtsteden. De oorzaak en omvang bepalen welk herstel nodig is.",
    ),
    "balkoncoatings": (
        "F02", "balkonvloer-met-hekwerk", "Bekijk de balkonvloer in ons werkarchief",
        "Grijze balkonvloer langs een metalen hekwerk.",
        "JM Betonservice renoveert en coat balkonvloeren in Dordrecht. Bij slijtage beoordelen we de afwerking, afvoer en aansluitingen. Bij scheuren of los beton kijken we eerst of betonherstel nodig is.",
    ),
    "epoxyvloeren": (
        "F13", "grijze-bedrijfsvloer", "Bekijk de bedrijfsvloer in ons werkarchief",
        "Doorlopend grijs vloeroppervlak in een bedrijfsruimte.",
        "JM Betonservice legt epoxyvloeren voor garages, werkplaatsen en bedrijfsruimtes in Dordrecht en omgeving. We beoordelen de bestaande vloer, belasting en gewenste grip voordat we een opbouw adviseren.",
    ),
}
service_names = {
    "gietvloeren": "Gietvloeren",
    "epoxyvloeren": "Epoxyvloeren",
    "vloercoatings": "Vloercoatings",
    "egaliseren": "Vloeregalisatie",
    "grindvloeren": "Grindvloeren",
    "balkoncoatings": "Balkonrenovatie en balkoncoating",
    "betonreparatie": "Betonreparatie",
    "injectiewerk-vochtproblemen": "Scheurinjectie bij betonschade of vochtproblemen",
}
portfolio_markup = portfolio.read_text(encoding="utf-8")
for slug, name in service_names.items():
    service_path = root / "diensten" / slug / "index.html"
    markup = service_path.read_text(encoding="utf-8")
    page_url = f"{origin}/diensten/{slug}/"
    assert markup.count(f'<link rel="canonical" href="{page_url}">') == 1, slug
    main_start = markup.index('<main id="main">')
    hero_start = markup.index('<section class="page-hero"', main_start)
    hero_end = markup.index("</section>", hero_start)
    hero = markup[hero_start:hero_end]
    lead_match = re.search(r'<p class="lead">([^<]+)</p>', hero)
    assert lead_match, slug
    description = unescape(lead_match[1])
    if slug in priority_services:
        photo, fragment, label, caption, description = priority_services[slug]
        assert markup.count('<script type="application/ld+json" id="jm-service-schema">') == 0, slug
        assert portfolio_markup.count(f'id="{fragment}"') == 1, fragment
        hero = hero[:lead_match.start(1)] + description + hero[lead_match.end(1):]
        assert f'data-photo="{photo}"' in hero, slug
        hint = '<figcaption class="photo__note">Foto uit ons werkarchief</figcaption>'
        assert hero.count(hint) == 1, slug
        hero = hero.replace(hint, '<figcaption class="photo__note">' + caption
                            + f' <a class="text-link" href="/projecten/#{fragment}">{label}</a></figcaption>', 1)
        markup = markup[:hero_start] + hero + markup[hero_end:]

    service_id = page_url + "#service"
    service = {
        "@type": "Service", "@id": service_id, "url": page_url, "name": name,
        "description": description, "provider": {"@id": organization_id},
        "mainEntityOfPage": {"@id": page_url + "#webpage"},
    }
    # The local area is explicit in the visible introduction or service heading.
    if "Dordrecht" in hero:
        service["areaServed"] = {"@type": "City", "name": "Dordrecht"}
        if "Drechtsteden" in hero:
            service["areaServed"] = [service["areaServed"], {"@type": "Place", "name": "Drechtsteden"}]
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": page_url + "#webpage", "url": page_url,
         "name": unescape(re.search(r'<h1[^>]*>([^<]+)</h1>', hero)[1]), "inLanguage": "nl-NL",
         "isPartOf": {"@id": website_id}, "mainEntity": {"@id": service_id}},
        service,
    ]}
    assert markup.count("</head>") == 1 and 'id="jm-service-schema"' not in markup, slug
    service_path.write_text(markup.replace("</head>", positioning_schema(graph, "jm-service-schema") + "</head>", 1), encoding="utf-8")

print("JM positioning: website–business links, eight service graphs and three annotated work images.")

# Distinct audience intent: boards compare work per building, not a single coating.
# Reuse the approved chrome and classes, without cloning another landing page's content.
from html import escape

vve_route = "/voor-vve/"
vve_url = origin + vve_route
vve_name = "Voor VvE’s en beheerders"
vve_title = "Balkonrenovatie en betonherstel voor VvE’s in Dordrecht | JM Betonservice"
vve_description = (
    "Bereid als VvE of beheerder balkonrenovatie en betonherstel in Dordrecht voor. "
    "Vergelijk werk per balkon en gebruik de gratis opnamekaart."
)
business_page = root / "bedrijven/index.html"
shell = business_page.read_text(encoding="utf-8")
for pattern, replacement in (
    (r"<title>[^<]+</title>", f"<title>{escape(vve_title)}</title>"),
    (r'<meta name="description" content="[^"]+">', f'<meta name="description" content="{escape(vve_description)}">'),
    (r'<meta property="og:title" content="[^"]+">', f'<meta property="og:title" content="{escape(vve_title)}">'),
    (r'<meta property="og:description" content="[^"]+">', f'<meta property="og:description" content="{escape(vve_description)}">'),
    (r'<meta property="og:url" content="[^"]+">', f'<meta property="og:url" content="{vve_url}">'),
    (r'<link rel="canonical" href="[^"]+">', f'<link rel="canonical" href="{vve_url}">'),
):
    shell, n = re.subn(pattern, lambda _: replacement, shell)
    assert n == 1, pattern

shell, n = re.subn(r'<script type="application/ld\+json" id="jm-breadcrumb-schema">.*?</script>', "", shell, count=1, flags=re.S)
assert n == 1
crumb = {
    "@context": "https://schema.org", "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": origin + "/"},
        {"@type": "ListItem", "position": 2, "name": vve_name, "item": vve_url},
    ],
}
shell = shell.replace("</head>", positioning_schema(crumb, "jm-breadcrumb-schema") + "</head>", 1)
vve_main = """<main id="main">
<nav class="breadcrumbs" aria-label="Broodkruimelpad"><div class="container"><ol><li><a href="/">Home</a></li><li><span aria-current="page">Voor VvE’s en beheerders</span></li></ol></div></nav>
<section class="page-hero" aria-labelledby="jm-vve-title"><div class="container page-hero__grid">
<div><p class="eyebrow">Dordrecht en de Drechtsteden</p><h1 id="jm-vve-title">Balkonrenovatie en betonherstel voor VvE’s</h1>
<p class="lead">Moeten meerdere balkons aan één gevel worden aangepakt? JM Betonservice helpt VvE’s en beheerders om eerst onderscheid te maken tussen schade aan het beton, aansluitingen die aandacht nodig hebben en een afwerklaag die aan vervanging toe is.</p>
<div class="btn-row"><a class="btn btn--primary" href="/contact/?dienst=balkoncoatings&amp;doelgroep=bedrijf">Bespreek het balkonwerk</a><a class="btn btn--secondary" href="#jm-vve-opname">Gebruik de opnamekaart</a></div>
</div></div></section>
<section class="section section--tight" aria-labelledby="jm-vve-keuze"><div class="container">
<h2 id="jm-vve-keuze">Welk werk hoort bij de gezamenlijke aanvraag?</h2>
<ul class="checklist">
<li><strong>De looplaag is versleten.</strong> Maak foto’s van slijtage, plassen bij de afvoer en de aansluiting met de deur. Kijk welke voorbereiding nodig kan zijn vóór een <a href="/diensten/balkoncoatings/">nieuwe balkonafwerking</a>.</li>
<li><strong>De balkonrand, trede of onderzijde is beschadigd.</strong> Zet schade aan het beton apart op de lijst; een nieuwe coating is geen vervanging voor <a href="/diensten/betonreparatie/">betonherstel</a>.</li>
<li><strong>De oorzaak van lekkage is nog onbekend.</strong> Noteer waar en wanneer vocht zichtbaar wordt. Gebruik het <a href="/tips-advies/betonrot-herkennen/">advies over zichtbare betonschade</a> als hulp bij het beschrijven, niet als diagnose.</li>
</ul>
</div></section>
<section class="section section--tight" aria-labelledby="jm-vve-opname"><div class="container">
<h2 id="jm-vve-opname">Opnamekaart per balkon: neem dezelfde punten op</h2>
<p>Gebruik één regel per balkon en herkenbare fotonummers, bijvoorbeeld B01-overzicht en B01-detail. Een ontbrekende foto is geen bewijs dat een deel in orde is. Deel geen namen of andere gegevens van bewoners in de eerste inventarisatie.</p>
<ol class="checklist"><li>Bouwdeel, verdieping of volgnummer</li><li>Zichtbare plek: vloer, rand, onderzijde, afvoer of drempel</li><li>Overzichtsfoto en detailfoto, gemaakt vanaf een veilige plek</li><li>Bereikbaarheid en eventuele beperking voor bewoners</li><li>Is de plek eerder hersteld, en wat is nog onbekend?</li></ol>
<p><a class="text-link" href="/voor-vve/opnamekaart.txt" download>Download de lege opnamekaart (tekstbestand)</a></p>
</div></section>
<section class="section section--tight" aria-labelledby="jm-vve-offerte"><div class="container">
<h2 id="jm-vve-offerte">Zo zijn offertes voor de vergadering vergelijkbaar</h2>
<p>Laat iedere offerte aangeven welke balkons en bouwdelen zijn opgenomen, welk herstel en welke afwerking daarin zitten en hoe extra schade wordt afgestemd nadat delen zijn geopend. Vraag apart wie de toegang en bewonersinformatie regelt, wanneer balkons niet gebruikt kunnen worden en wat er bij oplevering wordt vastgelegd.</p>
<p>Bekijk onze werkfoto’s van een <a href="/projecten/#balkonvloer-met-hekwerk">balkonvloer langs het hekwerk</a> en een <a href="/projecten/#buitentrap-langs-bakstenen-muur">buitentrap langs een bakstenen muur</a>. Dit zijn voorbeelden van details, geen vermelding van VvE-opdrachten.</p>
<div class="btn-row"><a class="btn btn--primary" href="/contact/?dienst=balkoncoatings&amp;doelgroep=bedrijf">Leg uw balkonvraag voor</a><a class="btn btn--secondary" href="/contact/?dienst=betonreparatie&amp;doelgroep=bedrijf">Bespreek betonschade</a></div>
</div></section></main>"""
shell, n = re.subn(r'<main id="main">.*?</main>', lambda _: vve_main, shell, count=1, flags=re.S)
assert n == 1 and "/bedrijven/" not in shell.split("<main", 1)[1].split("</main>", 1)[0]
vve_dir = root / "voor-vve"
vve_dir.mkdir()
(vve_dir / "index.html").write_text(shell, encoding="utf-8")
(vve_dir / "opnamekaart.txt").write_text("""JM Betonservice | Opnamekaart voor balkons en betonwerk
https://www.jmbetonservice.nl/voor-vve/

Een lege kaart om te kopiëren per balkon of bouwdeel.
Noteer geen namen van bewoners. Uw waarnemingen vervangen geen inspectie.

Balkon of bouwdeel / verdieping:
Zichtbare schade en plek (vloer / rand / onderzijde / afvoer / deur):
Overzichtsfoto en detailfoto (van een veilige plek):
Toegang en beperking voor bewoners:
Eerder uitgevoerd werk, indien bekend:
Nog onbekend / te beoordelen:

Samen af te spreken:
1. Welke balkons en onderdelen horen bij dezelfde aanvraag?
2. Wat is herstel, wat is afwerking en hoe wordt meerwerk afgestemd?
3. Wie regelt toegang, planning en informatie voor bewoners?
4. Wat wordt bij oplevering vastgelegd?
""", encoding="utf-8")
# Four context links, not a duplicate sitewide menu item or a new city page per variation.
home_html = home.read_text(encoding="utf-8")
old_vve_card = '<a class="text-link" href="/diensten/balkoncoatings/">Bekijk balkonrenovatie →</a></article><article><small>03 / ZAKELIJK</small>'
new_vve_card = '<a class="text-link" href="/voor-vve/">Plan balkon- en betonwerk als VvE →</a></article><article><small>03 / ZAKELIJK</small>'
assert home_html.count(old_vve_card) == 1
home.write_text(home_html.replace(old_vve_card, new_vve_card, 1), encoding="utf-8")
vve_links = [
    (business_page, 'id="jm-bedrijfsvloer-planning"', "Gaat het om balkons van een VvE? Bekijk de gezamenlijke aanpak."),
    (root / "diensten/balkoncoatings/index.html", 'id="jm-balkon-vve-plan"', "Gebruik onze opnamekaart voor meerdere balkons"),
    (repair, 'id="jm-betonschade-inspectie"', "Schade in een appartementencomplex? Bereid de aanvraag voor als VvE."),
]
for page_path, target, label in vve_links:
    data = page_path.read_text(encoding="utf-8")
    main_start = data.index('<main id="main">')
    pos = data.find(target, main_start)
    assert pos != -1, page_path
    # In each case place the new link after the surrounding first explanatory paragraph.
    end = data.find("</p>", pos)
    assert end != -1 and end < data.index("</main>", main_start), page_path
    end += len("</p>")
    assert f'href="{vve_route}"' not in data, page_path
    updated = data[:end] + f'<p><a class="text-link" href="{vve_route}">{label}</a></p>' + data[end:]
    page_path.write_text(updated, encoding="utf-8")

assert vve_url not in page_nodes and crawler.can_fetch("Googlebot", vve_url)
page_node = ET.SubElement(sitemap.getroot(), f"{{{sitemap_ns}}}url")
ET.SubElement(page_node, f"{{{sitemap_ns}}}loc").text = vve_url
sitemap.write(sitemap_path, encoding="utf-8", xml_declaration=True)
print("JM VvE route: one indexable page, downloadable inventory, four links and service-specific quote routes.")

# Distinguish an offer from a comparison guide, and a single property from a VvE request.
# Keyword variants stay on their relevant canonical page, not copied city pages.
search_framing = {
    "/diensten/": (
        "Vloeren, balkonwerk en betonherstel in Dordrecht | JM Betonservice",
        "Kies betonreparatie, balkonrenovatie of een nieuwe vloer in Dordrecht. Bekijk per situatie welke dienst en welke uitleg bij uw aanvraag passen.",
    ),
    "/diensten/betonreparatie/": (
        "Betonrot en betonreparatie in Dordrecht | JM Betonservice",
        "Betonrot aan een balkonrand, trap of vloer laten herstellen in Dordrecht? Bekijk hoe JM de schade beoordeelt, wat de prijs bepaalt en welke foto’s helpen.",
    ),
    "/diensten/balkoncoatings/": (
        "Balkonreparatie en balkonrenovatie in Dordrecht | JM Betonservice",
        "Balkon repareren in Dordrecht? Lees wat u kunt doen bij een beschadigde betonrand, lekkage of losse coating. Bekijk welke beoordeling en offerte bij uw situatie passen.",
    ),
    "/diensten/epoxyvloeren/": (
        "Epoxyvloer laten leggen in Dordrecht | JM Betonservice",
        "Epoxyvloer voor uw garage, werkplaats of bedrijfsruimte in Dordrecht? Lees wat betonvoorbereiding, belasting, grip en heropening betekenen voor uw offerte.",
    ),
    "/tips-advies/betonrot-herkennen/": (
        "Betonrot herkennen: drie signalen bij balkon of trap | JM Betonservice",
        "Scheuren, roeststrepen of afbrokkelend beton? Bekijk drie geïllustreerde signalen en wat u vanaf een veilige plek kunt vastleggen voor een beoordeling.",
    ),
    "/tips-advies/balkonvloer-coaten/": (
        "Balkonvloer coaten of eerst herstellen? | JM Betonservice",
        "Loslatende coating, scheuren of plassen op uw balkonvloer? Lees welke klachten over de afwerking gaan en wanneer eerst onderzoek naar de ondergrond nodig is.",
    ),
    "/tips-advies/gietvloer-of-epoxyvloer/": (
        "Epoxy gietvloer of coating? Vergelijk PU en PVC | JM Betonservice",
        "Epoxy gietvloer, PU, PVC of coating? Vergelijk vloeropbouw, ondergrond, dagelijks gebruik en voorbereiding vóór u een vloer kiest.",
    ),
}
for route, (title, desc) in search_framing.items():
    path = root / route.strip("/") / "index.html"
    html = path.read_text(encoding="utf-8")
    fields = {
        r"<title>[^<]+</title>": f"<title>{escape(title)}</title>",
        r'<meta name="description" content="[^"]+">': f'<meta name="description" content="{escape(desc)}">',
        r'<meta property="og:title" content="[^"]+">': f'<meta property="og:title" content="{escape(title)}">',
        r'<meta property="og:description" content="[^"]+">': f'<meta property="og:description" content="{escape(desc)}">',
    }
    for pattern, replacement in fields.items():
        html, n = re.subn(pattern, lambda _:replacement, html)
        assert n == 1, (route, pattern)
    path.write_text(html, encoding="utf-8")

# Route balcony visitors by the problem, not the coating product.
balcony_page = root / "diensten/balkoncoatings/index.html"
markup = balcony_page.read_text(encoding="utf-8")
balcony_h1 = "Balkonrenovatie en balkoncoating in Dordrecht"
assert markup.count(f'<h1 id="page-title">{balcony_h1}</h1>') == 1
markup = markup.replace(f'<h1 id="page-title">{balcony_h1}</h1>',
                        '<h1 id="page-title">Balkonreparatie en balkonrenovatie in Dordrecht</h1>', 1)
balcony_triage = """<section class="section section--tight" aria-labelledby="jm-balkonreparatie"><div class="container">
<h2 id="jm-balkonreparatie">Uw balkon laten repareren: wat is er beschadigd?</h2>
<p>Een beschadigde rand, vocht bij de balkondeur en een afbladderende vloer vragen niet vanzelf om dezelfde oplossing. Kies hieronder wat u ziet.</p>
<ul class="checklist">
<li><strong>Los beton of roest bij de rand of onderkant:</strong> een coating herstelt het beton niet. Bekijk <a href="/diensten/betonreparatie/">betonreparatie</a> of <a href="/contact/?dienst=betonreparatie">leg de betonschade voor</a>.</li>
<li><strong>Lekkage of plassen:</strong> geef aan waar het water blijft staan of naar binnen komt, bijvoorbeeld bij de deur of rond de afvoer. Laat de oorzaak beoordelen vóór u een nieuwe laag kiest.</li>
<li><strong>Alleen de vloerafwerking laat los:</strong> laat de ondergrond beoordelen en <a href="/contact/?dienst=balkoncoatings">bespreek een nieuwe balkonafwerking</a>.</li>
</ul>
<p>Vallen er stukken naar beneden of ziet u een plotselinge vervorming? Gebruik het balkon niet, blijf uit de ruimte eronder en meld het direct bij de eigenaar, verhuurder of VvE. <a href="/tips-advies/betonrot-herkennen/">Lees wat u veilig kunt vastleggen</a>.</p>
</div></section>"""
hero_start = markup.index('<section class="page-hero"')
hero_end = markup.index("</section>", hero_start) + len("</section>")
assert 'id="jm-balkonreparatie"' not in markup
balcony_page.write_text(markup[:hero_end] + balcony_triage + markup[hero_end:], encoding="utf-8")

# A short navigation block by problem, placed before the full list of eight services.
choose = """<section class="section section--tight" aria-labelledby="jm-zoekkeuze"><div class="container">
<h2 id="jm-zoekkeuze">Van uw situatie naar de juiste dienst</h2>
<p>Is het beton beschadigd, is alleen de afwerking versleten of wilt u een vloer met andere eigenschappen? Begin bij het verschil; dat bepaalt welk werk u aanvraagt.</p>
<ul class="checklist">
<li><strong>Los beton of roestsporen:</strong> kies <a href="/diensten/betonreparatie/">betonrot laten herstellen in Dordrecht</a> voor een beoordeling of <a href="/tips-advies/betonrot-herkennen/">bekijk eerst de signalen van betonrot</a>.</li>
<li><strong>Schade of lekkage aan uw balkon:</strong> kies via <a href="/diensten/balkoncoatings/#jm-balkonreparatie">balkonreparatie</a> tussen betonherstel, onderzoek naar lekkage en vloerafwerking.</li>
<li><strong>Versleten balkonvloer:</strong> bekijk <a href="/diensten/balkoncoatings/">balkonvloer renoveren of coaten</a> voor één balkon. Voor hetzelfde werk aan meerdere woningen start u bij <a href="/voor-vve/">balkonwerk voor VvE’s en beheerders</a>.</li>
<li><strong>Een nieuwe woonvloer laten leggen:</strong> bekijk <a href="/diensten/gietvloeren/">gietvloeren voor woningen</a> en bij oneffenheden eerst <a href="/diensten/egaliseren/">egaliseren van de ondervloer</a>. Wilt u meer weten over de ondergrond? Lees <a href="/tips-advies/vloer-voorbereiden/">vloer voorbereiden</a>.</li>
<li><strong>Garage of werkplaats:</strong> zoek gericht naar <a href="/diensten/epoxyvloeren/">een epoxyvloer laten leggen</a>, naar <a href="/diensten/vloercoatings/">een bestaande garagevloer opnieuw coaten</a> of <a href="/tips-advies/gietvloer-of-epoxyvloer/">vergelijk de vloeropbouw voordat u kiest</a>.</li>
</ul><p>JM werkt in Zuid-Holland en Amsterdam. Vermeld uw plaats en postcode in uw <a href="/contact/">aanvraag</a>; zo kunnen we de locatie en bereikbaarheid van het werk bespreken.</p></div></section>"""
hub = root / "diensten/index.html"
html = hub.read_text(encoding="utf-8")
start = html.index('<section class="page-hero"')
end = html.index("</section>", start) + len("</section>")
hub.write_text(html[:end] + choose + html[end:], encoding="utf-8")

# Add distinct, actionable links from each research page to the existing price section.
handoffs = {
    "betonrot-herkennen": (
        "/diensten/betonreparatie/#price-title",
        "Bekijk wat betonrot laten repareren kost",
        "De prijs hangt onder meer af van bereikbaarheid, diepte en toestand van de wapening.",
    ),
    "balkonvloer-coaten": (
        "/diensten/balkoncoatings/#price-title",
        "Bekijk welke kosten bij balkonrenovatie meespelen",
        "Vergelijk niet alleen de nieuwe laag: voorbereiding, herstel en aansluitingen kunnen verschillen.",
    ),
    "gietvloer-of-epoxyvloer": (
        "/diensten/epoxyvloeren/#price-title",
        "Bekijk de kostenfactoren van een epoxyvloer voor een garage of werkplaats",
        "Zet een offerte voor een dunne coating niet naast een offerte voor een volledig vloersysteem zonder de voorbereiding mee te tellen.",
    ),
}
for name, (href, label, lead) in handoffs.items():
    path = root / "tips-advies" / name / "index.html"
    html = path.read_text(encoding="utf-8")
    assert html.count("</main>") == 1 and href not in html, name
    band = (f'<section class="section section--tight" aria-labelledby="jm-kostenpad">'
            f'<div class="container"><h2 id="jm-kostenpad">Van uitleg naar een prijsvoorstel</h2>'
            f'<p>{lead} <a href="{href}">{label}</a>.</p></div></section>')
    path.write_text(html.replace("</main>", band + "</main>", 1), encoding="utf-8")
print("JM search intent: seven distinct snippets, a service chooser and three advice-to-cost paths.")

# Put the authentic visual examples within reach without inventing case history.
portfolio_markup = portfolio.read_text(encoding="utf-8")
work_grid = '<div class="jm-work-grid">'
assert portfolio_markup.count(work_grid) == 1
archive_nav = """<nav aria-label="Kies een werkfoto">
<p>Direct naar:</p><ul class="checklist">
<li><a href="#buitentrap-langs-bakstenen-muur">Buitentrap en betonnen trederanden</a></li>
<li><a href="#balkonvloer-met-hekwerk">Balkonvloer langs het hekwerk</a></li>
<li><a href="#grijze-bedrijfsvloer">Vloer in een bedrijfsruimte</a></li>
</ul></nav>"""
portfolio_markup = portfolio_markup.replace(work_grid, archive_nav + work_grid, 1)
archive_photos = (
    ("buitentrap-langs-bakstenen-muur", "F34", "de buitentrap"),
    ("balkonvloer-met-hekwerk", "F02", "de balkonvloer"),
    ("grijze-bedrijfsvloer", "F13", "de bedrijfsvloer"),
)
for fragment, photo, label in archive_photos:
    card = re.compile(rf'(<article\b[^>]*\bid="{fragment}"[^>]*>)(.*?)(</article>)', re.S)
    matches = list(card.finditer(portfolio_markup))
    assert len(matches) == 1 and f'data-photo="{photo}"' in matches[0][2], fragment
    image = re.search(r'<img\b[^>]*\bsrc="([^"]+)"', matches[0][2])[1]
    assert re.fullmatch(rf"/_astro/{photo}\.[A-Za-z0-9_-]+\.jpe?g", image)
    zoom = f'<p><a class="text-link" href="{image}">Open de grotere foto van {label}</a></p>'
    assert matches[0][2].endswith("</div>"), fragment
    portfolio_markup, n = card.subn(lambda m: m[1] + m[2][:-6] + zoom + "</div>" + m[3], portfolio_markup)
    assert n == 1
portfolio.write_text(portfolio_markup, encoding="utf-8")

# A reader and a crawler can follow the same connection from archival/guide content
# to the service referenced in the visible links. No invented authors or dates.
info_pages = {
    "/tips-advies/betonrot-herkennen/": ("betonreparatie", "balkoncoatings"),
    "/tips-advies/balkonvloer-coaten/": ("balkoncoatings",),
    "/tips-advies/gietvloer-of-epoxyvloer/": ("gietvloeren", "epoxyvloeren", "vloercoatings"),
    "/voor-vve/": ("balkoncoatings", "betonreparatie"),
    "/projecten/": ("betonreparatie", "balkoncoatings", "epoxyvloeren"),
}
for route, subjects in info_pages.items():
    page_path = root / route.strip("/") / "index.html"
    markup = page_path.read_text(encoding="utf-8")
    page_url = origin + route
    refs = []
    for slug in subjects:
        target = f"/diensten/{slug}/"
        assert f'href="{target}"' in markup.split("<main",1)[1].split("</main>",1)[0], (route, slug)
        refs.append({"@id": origin + target + "#service"})
    node = {"@context": "https://schema.org", "@type": "WebPage",
            "@id": page_url + "#webpage", "url": page_url,
            "name": unescape(re.search(r'<title>([^<]+)</title>', markup)[1]),
            "isPartOf": {"@id": website_id}, "publisher": {"@id": organization_id},
            "inLanguage": "nl-NL", "about": refs}
    assert 'id="jm-editorial-schema"' not in markup
    page_path.write_text(markup.replace("</head>", positioning_schema(node, "jm-editorial-schema") + "</head>", 1), encoding="utf-8")
print("JM archive navigation and enlarged work photos, plus five evidence-to-service schema connections.")

# Show real archive evidence beside the advice without asserting job history.
archive_paths = {
    "betonrot-herkennen": (
        "buitentrap-langs-bakstenen-muur", "Bekijk de werkfoto van een betonnen buitentrap",
        "Een overzicht van de hele trap laat zien waar treden en randen zitten. Maak vanaf een veilige plek ook een detailfoto van de plek met schade. De werkfoto is een voorbeeld van het soort overzicht dat helpt, geen diagnose of voor-en-nafoto.",
    ),
    "balkonvloer-coaten": (
        "balkonvloer-met-hekwerk", "Bekijk de werkfoto van een balkonvloer langs het hekwerk",
        "Op de werkfoto is te zien hoe de vloer langs het hekwerk loopt. Voeg bij uw eigen overzicht ook een foto van de deurdrempel en afvoer toe. Zo is beter te bespreken waar de afwerking moet aansluiten, zonder op basis van een foto te bepalen of er betonherstel nodig is.",
    ),
}
for route, (fragment, label, lead) in archive_paths.items():
    path = root / "tips-advies" / route / "index.html"
    html = path.read_text(encoding="utf-8")
    marker = '<section class="section section--tight" aria-labelledby="jm-kostenpad">'
    href = f"/projecten/#{fragment}"
    assert html.count(marker) == 1 and href not in html, route
    assert portfolio_markup.count(f'id="{fragment}"') == 1, fragment
    block = ('<section class="section section--tight" aria-labelledby="jm-werkfoto-voorbeeld">'
             '<div class="container"><h2 id="jm-werkfoto-voorbeeld">Voorbeeld uit ons werkarchief</h2>'
             f'<p>{lead} <a href="{href}">{label}</a>.</p></div></section>')
    path.write_text(html.replace(marker, block + marker, 1), encoding="utf-8")

# Separate residential gietvloer intent from epoxy garage/workplace intent.
# GSC 2026-12-10 through 16: "gietvloer dordrecht" surfaced both service URLs.
floor_intent_edits = {
    "diensten/gietvloeren/index.html": (
        "Een vloer bepaalt voor een groot deel hoe een ruimte aanvoelt. Bij een gietvloer spelen niet alleen kleur en uitstraling een rol, maar ook dagelijks gebruik, onderhoud en de bestaande basis. Daarom is het verstandig eerst te kijken welk vloersysteem geschikt kan zijn.",
        "Wilt u een naadloze gietvloer laten leggen in uw woning in Dordrecht? Begin met de bestaande ondervloer en het gebruik van de ruimte: een woonkamer, keuken of andere leefruimte vraagt om een passende combinatie van uitstraling, loopcomfort en onderhoud. Bespreek ook eventuele vloerverwarming. Zo kunt u eerst de geschikte vloeropbouw kiezen en daarna de afwerking vergelijken.",
    ),
    "diensten/epoxyvloeren/index.html": (
        "Gietvloer is een verzamelnaam voor vloeren die vloeibaar worden aangebracht. Een epoxyvloer is een specifiek type kunststof gietvloer. Niet iedere gietvloer is van epoxy gemaakt.",
        'Gietvloer is een verzamelnaam voor vloeren die vloeibaar worden aangebracht. Een epoxyvloer is een specifiek type kunststof gietvloer. Niet iedere gietvloer is van epoxy gemaakt. Zoekt u vooral een naadloze woonvloer waarbij uitstraling en loopcomfort belangrijk zijn? Bekijk dan onze <a href="/diensten/gietvloeren/">gietvloeren voor woningen in Dordrecht</a>. Op deze pagina staat juist de vloer voor garages, werkplaatsen en bedrijfsruimtes centraal.',
    ),
}
for rel, (old, new) in floor_intent_edits.items():
    path = root / rel
    html = path.read_text(encoding="utf-8")
    assert html.count(old) == 1, rel
    path.write_text(html.replace(old, new, 1), encoding="utf-8")

# Give the existing egaliseren service a distinct preparation intent.
# Search Console reports this URL unknown; strengthen links from relevant advice
# without creating another service URL or presenting a DIY/structural solution.
egal_slug = "/diensten/egaliseren/"
egal_page = root / "diensten/egaliseren/index.html"
egal_html = egal_page.read_text(encoding="utf-8")
egal_section = """<section class="section section--tight" aria-labelledby="jm-egaliseren-keuze"><div class="container">
<h2 id="jm-egaliseren-keuze">Egaliseren, plaatselijk herstellen of eerst onderzoeken?</h2>
<p>Een dunne egalisatielaag kan kleine hoogteverschillen of een ruwe, stabiele ondergrond helpen uitvlakken vóór een nieuwe vloerafwerking. Loszittende delen, actieve scheuren of vocht vragen eerst een beoordeling. Egaliseren is niet hetzelfde als het herstellen van een constructieve scheur.</p>
<p>Bij een renovatie tellen ook de gewenste vloerhoogte en de aansluiting op deuren en drempels. Stuur de geschatte oppervlakte, een overzichtsfoto en een detail van de oneffenheden. Vermeld welke vloer u wilt laten leggen en of er vloerverwarming is.</p>
<p>Lees ook <a href="/tips-advies/vloer-voorbereiden/">hoe u een bestaande vloer voorbereidt</a> of <a href="/werkwijze/">hoe beoordeling en offerte bij JM verlopen</a>.</p>
</div></section>"""
assert egal_html.count("</main>") == 1 and 'id="jm-egaliseren-keuze"' not in egal_html
egal_page.write_text(egal_html.replace("</main>", egal_section + "</main>", 1), encoding="utf-8")

for rel, text_link in {
    "tips-advies/vloer-voorbereiden/index.html": 'Is de ondervloer stabiel maar ongelijk? Lees <a href="/diensten/egaliseren/#jm-egaliseren-keuze">wanneer uw ondervloer egaliseren zinvol is</a> en wat we vóór een offerte nodig hebben.',
    "tips-advies/gietvloer-of-epoxyvloer/index.html": 'Verschillen de voorstellen in voorbereiding? Bekijk <a href="/diensten/egaliseren/#jm-egaliseren-keuze">wat vloeregalisatie inhoudt</a> voordat u prijzen voor de afwerking vergelijkt.',
}.items():
    path = root / rel
    html = path.read_text(encoding="utf-8")
    assert html.count("</main>") == 1 and 'id="jm-egaliseren-advieslink"' not in html, rel
    improved = f'<section class="section section--tight"><div class="container"><p id="jm-egaliseren-advieslink">{text_link}</p></div></section>'
    path.write_text(html.replace("</main>", improved + "</main>", 1), encoding="utf-8")

# The 18–24 Dec GSC query cluster (epoxy gietvloer, epoxy gietvloeren,
# epoxy gietvloer nadelen) drew 61 guide impressions at average position 10.95
# with zero reported clicks. Give the downside/decision query an explicit
# answer in the existing guide before the price path; no new competing URL.
epoxy_guide = root / "tips-advies/gietvloer-of-epoxyvloer/index.html"
epoxy_html = epoxy_guide.read_text(encoding="utf-8")
marker = '<h3 id="jm-epoxy-buiten">'
tradeoffs = """<h3 id="jm-epoxy-nadelen">Wat zijn de nadelen van een epoxy gietvloer?</h3>
<ul class="checklist">
<li><strong>De ondergrond telt:</strong> epoxy moet zich goed aan de bestaande vloer hechten. Vocht, losse lagen of scheuren vragen eerst onderzoek en voorbereiding. Niet iedere beschadiging is met een nieuwe laag op te lossen.</li>
<li><strong>Grip en afwerking:</strong> in een garage of werkplaats kan water bij het dagelijkse gebruik horen. Vraag welke grip het voorgestelde systeem heeft in natte omstandigheden en wat dit betekent voor schoonmaken.</li>
<li><strong>Gebruiksonderbreking:</strong> vraag niet alleen wanneer de vloer beloopbaar is maar ook wanneer voertuigen en zware spullen terug kunnen. De termijn hangt af van systeem en omstandigheden.</li>
<li><strong>Buitengebruik:</strong> een systeem voor binnen is niet automatisch geschikt voor zon, regen of een balkon. Laat de fabrikantseisen voor het voorgestelde systeem meewegen.</li></ul>
<p>Is uw bestaande vloer nog bruikbaar? Laat vergelijken of plaatselijk herstel en een coating volstaan, of dat een uitgebreider vloersysteem nodig is. Bekijk onze <a href="/diensten/epoxyvloeren/">epoxyvloeren voor garage en werkplaats in Dordrecht</a> voor een beoordeling van uw eigen vloer.</p>
<p>Algemene technische achtergrond: <a href="https://aus.sika.com/content/au/main/en/construction/flooring/resin-flooring/epoxy-flooring-productssystems.html">Sika, epoxyvloersystemen en ondergrondvoorbereiding</a>. Dit is geen vermelding van een product of merk dat JM standaard gebruikt.</p>"""
assert epoxy_html.count(marker)==1 and 'id="jm-epoxy-nadelen"' not in epoxy_html
epoxy_html = epoxy_html.replace(marker, tradeoffs + marker, 1)
epoxy_guide.write_text(epoxy_html, encoding="utf-8")

# The concrete injection page already appeared for NL Web search, but customers
# search by symptom. Answer the assessment question without diagnosing from
# a picture or promising that injection solves all water ingress.
injection_path = root / "diensten/injectiewerk-vochtproblemen/index.html"
injection_html = injection_path.read_text(encoding="utf-8")
water_triage = """<section class="section section--tight" aria-labelledby="jm-water-door-scheur"><div class="container">
<h2 id="jm-water-door-scheur">Komt er water door een scheur in het beton?</h2>
<p>Een natte scheur in een betonnen wand of vloer kan een route zijn waarlangs water binnendringt. Het zichtbare vochtpunt vertelt niet altijd waar het water vandaan komt. Daarom kijken we eerst naar de situatie, het soort schade en of injectiewerk zinvol is.</p>
<ul class="checklist">
<li><strong>Water lijkt vanuit een betonnen scheur of voeg te komen:</strong> laat beoordelen of die opening de oorzaak van het vochtprobleem is en of injecteren bij deze situatie past.</li>
<li><strong>Een hele wand is nat, of water komt bij een deur of afvoer naar binnen:</strong> scheurinjectie is geen algemene oplossing voor alle kelder-, leiding- of afwateringsproblemen. Eerst moet de oorzaak duidelijk zijn.</li>
<li><strong>Roestsporen, los beton of een veranderende scheur:</strong> laat eerst de betonschade en bij twijfel de constructieve veiligheid deskundig beoordelen. Bekijk ook <a href="/diensten/betonreparatie/">beton laten herstellen</a>.</li></ul>
<h3>Wat helpt bij een beoordeling van een lekkende betonscheur?</h3>
<p>Stuur, als u dit veilig kunt doen, één overzichtsfoto van de ruimte, één detailfoto van de plek en beschrijf wanneer het water zichtbaar wordt, bijvoorbeeld alleen bij regen of ook tijdens droge perioden. Vermeld wand, vloer of aansluiting, eerdere reparaties, plaats en postcode. Blijf weg van loshangend beton en water bij elektra.</p>
<p>JM neemt projecten aan in Zuid-Holland (waaronder Dordrecht en de Drechtsteden) en Amsterdam. <a href="/contact/">Leg uw situatie voor</a>; dan bespreken we welke beoordeling of werkzaamheden kunnen passen.</p>
<p>Algemene technische achtergrond: <a href="https://gcc.sika.com/en/construction/waterproofing/injection.html">Sika over verschillende injectiesystemen</a>. Dit is geen aanbeveling van een specifiek product en geen claim dat JM standaard een bepaald merk gebruikt.</p></div></section>"""
assert injection_html.count("</main>") == 1 and 'id="jm-water-door-scheur"' not in injection_html
injection_html = injection_html.replace("</main>", water_triage + "</main>", 1)
# Match machine-readable geography to the explicit visible service area.
injection_graph_pattern = r'<script type="application/ld\+json" id="jm-service-schema">(.*?)</script>'
def injection_scope(match):
    graph = json.loads(match[1])
    service = next(item for item in graph["@graph"] if item["@type"] == "Service")
    service["areaServed"] = [
        {"@type": "AdministrativeArea", "name": "Zuid-Holland"},
        {"@type": "City", "name": "Amsterdam"},
    ]
    return positioning_schema(graph, "jm-service-schema")
injection_html, count = re.subn(injection_graph_pattern, injection_scope, injection_html, count=1, flags=re.S)
assert count == 1
injection_path.write_text(injection_html, encoding="utf-8")

# Use the existing repair-to-injection link rather than adding a second link.
injection_repair_path = root / "diensten/betonreparatie/index.html"
injection_repair_html = injection_repair_path.read_text(encoding="utf-8")
injection_link = '<a href="/diensten/injectiewerk-vochtproblemen/">scheuren en vochtproblemen</a>'
assert injection_repair_html.count(injection_link) == 1
injection_repair_path.write_text(injection_repair_html.replace(injection_link,
    '<a href="/diensten/injectiewerk-vochtproblemen/">wat te doen bij water door een scheur in beton</a>', 1), encoding="utf-8")

# The 27 Nov–24 Dec GSC query "betonreparatie delft" already surfaced this
# canonical service URL. Add a useful Delft planning answer here rather than
# a cloned locality page or an unverified claim about local work completed.
delft_path = root / "diensten/betonreparatie/index.html"
delft_html = delft_path.read_text(encoding="utf-8")
delft_section = """<section class="section section--tight" aria-labelledby="jm-betonreparatie-delft"><div class="container">
<h2 id="jm-betonreparatie-delft">Betonreparatie in Delft: wat is nodig vóór een offerte?</h2>
<p>JM Betonservice werkt vanuit Dordrecht en neemt projecten aan in Zuid-Holland, waaronder Delft. Bij schade aan een betonnen balkonrand, latei, trap of vloer kijken we eerst naar de situatie en bereikbaarheid. Neem de plaats en postcode, overzichtsfoto’s en details van de schade mee in uw aanvraag; een diagnose op basis van alleen foto’s is niet altijd mogelijk.</p>
<h3>Bereikbaarheid en bijzondere gebouwen in Delft</h3>
<ul class="checklist">
<li><strong>Binnenstad:</strong> ligt het pand in of bij het autoluwe gebied? Vermeld of de plek vanaf de straat of alleen via een binnenterrein bereikbaar is. Bespreek vóór het werk hoe materiaal en materieel bij het pand kunnen komen. Raadpleeg zo nodig het <a href="https://www.delft.nl/sites/default/files/2024-05/Actualisatie-ontheffingenbeleid-autoluw-plusgebied.pdf">gemeentelijke ontheffingenbeleid</a> en controleer de actuele eisen voor uw project.</li>
<li><strong>Monument of beschermd stadsgezicht:</strong> vermeld vóór de opname dat het gebouw een beschermde status heeft. Bij werkzaamheden die materialen, uiterlijk of onderdelen raken, laat eerst met de gemeente vaststellen welke voorwaarden gelden. <a href="https://erfgoeddelft.nl/monumenten">Erfgoed Delft</a> biedt informatie en advies.</li>
<li><strong>Werk boven een entree, stoep of gemeenschappelijke route:</strong> vermeld wie eigenaar of beheerder is, hoeveel woningen of bouwdelen het betreft en welke doorgangen beschikbaar moeten blijven. Bespreek toegang, afzetting en eventuele gemeentelijke toestemming vóór de uitvoering.</li>
</ul>
<p>Vallen er stukken beton of is er een vermoeden dat een constructiedeel onveilig is? Houd afstand en waarschuw de beheerder; deskundige beoordeling is nodig. Voor meerdere appartementen is ook onze <a href="/voor-vve/">voorbereiding voor VvE’s en beheerders</a> relevant.</p>
<p><a href="/contact/?dienst=betonreparatie">Leg uw betonreparatie in Delft voor</a>. We bespreken welke opname, herstelwerkzaamheden en afwerking bij uw situatie passen.</p>
</div></section>"""
assert delft_html.count("</main>") == 1 and 'id="jm-betonreparatie-delft"' not in delft_html
delft_html = delft_html.replace("</main>", delft_section + "</main>", 1)
delft_graph_pattern = r'<script type="application/ld\+json" id="jm-service-schema">(.*?)</script>'
def delft_scope(match):
    graph = json.loads(match[1])
    service = next(item for item in graph["@graph"] if item["@type"] == "Service")
    prior = service.get("areaServed", [])
    if isinstance(prior, dict):
        prior = [prior]
    for place in ({"@type": "AdministrativeArea", "name": "Zuid-Holland"},
                  {"@type": "City", "name": "Delft"}):
        if place not in prior:
            prior.append(place)
    service["areaServed"] = prior
    return positioning_schema(graph, "jm-service-schema")
delft_html, count = re.subn(delft_graph_pattern, delft_scope, delft_html, count=1, flags=re.S)
assert count == 1
delft_path.write_text(delft_html, encoding="utf-8")
