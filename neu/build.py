#!/usr/bin/env python3
"""Generator der SHK-Seite v3 „Aufgedreht" — erzeugt alle Seiten aus einer Quelle.

Aufruf:  python3 neu/build.py            → schreibt nach neu/ (Vorschau unter /neu/, noindex)
         python3 neu/build.py --live     → schreibt in die Wurzel (Livegang, index)
Alle Texte und Zahlen stammen von der abgenommenen Seite (systeme/website-shk.md) — nichts erfunden.
"""
import sys, os, json, html, re, math
from pathlib import Path
from PIL import Image
from icons import IK, ic  # Icons statt Emojis (Drive-Designregel)

HIER = Path(__file__).resolve().parent
REPO = HIER.parent
LIVE = '--live' in sys.argv
B = '' if LIVE else '/neu/_vorschau'   # Basis-Pfad der Seiten
AUS = REPO if LIVE else HIER / '_vorschau'   # Vorschau nur lokal (gitignored): /neu war eine öffentliche Kopie der Live-Seite (Noah, 07.11.2026)
DOMAIN = 'https://handwerksmanufaktur.digital'
NOINDEX = not LIVE

TEL = '+49 8194 7174990'; TEL_HREF = 'tel:+4981947174990'
# WhatsApp (Noah, 11.12.2026): Fuß-Link + Chatfenster aus main.js (data-whatsapp öffnet es), Nummer wie auf der Gewerke-Seite
WA_HREF = 'https://wa.me/491795947911?text=Hallo%20Noah%2C%20'
WA_IK = '<svg class="ik" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/></svg>'
MAIL = 'info@handwerksmanufaktur.digital'
INSTA = 'https://www.instagram.com/handwerks.manufaktur/'   # neues Konto seit 27.09.2026 (marketing/instagram/README.md)
CAL_REC = 'https://calendly.com/noahseelau/recruiting-potenzial'
CAL_LEAD = 'https://calendly.com/noahseelau/leadgen-potenzial'
CAL_WEB = 'https://calendly.com/noahseelau/website-potenzial'
ERWIN_URL = 'https://erwin-schmidt-vorschau.handwerksmanufaktur.workers.dev/'   # Vorschlag 31.10.2026, vor Freischaltung ggf. Kundendomain
ERWIN_DA = (REPO / 'assets' / 'webdesign' / 'erwin-schmidt-start-desk.jpg').exists()   # dritte Referenz erst, wenn der Vorschlag steht   # Website-Erstgespräch (wie auf der HWM-Hauptseite)
# Gebaut, aber versteckt: nicht in Nav, Sitemap, llms.txt, robots noindex — Noah, 29.10.2026: „unter irgendeiner Unterseite, wo man es noch nicht unbedingt sieht“
VERSTECKT = {'/start-neu/', '/start-neu/monteure/', '/start-neu/auftraege/', '/start-neu/webdesign/'}   # /webdesign/ seit 14.11.2026 freigeschaltet (Noah: „Ja, freischalten“): Menü, Fuß, Sitemap, llms.txt, index

# Entwurf (Noah, 14.11.2026): auf den Entwurfsseiten zeigen Startseite und die drei Leistungen in den Entwurf, alles andere bleibt live
ENTWURF_ZIEL = {'/': '/start-neu/', '/monteure/': '/start-neu/monteure/', '/auftraege/': '/start-neu/auftraege/', '/webdesign/': '/start-neu/webdesign/'}
ENTWURF = False
def u(p):  # Seiten-Link
    if ENTWURF: p = ENTWURF_ZIEL.get(p, p)
    return f'{B}{p}'

def entwurf(fn):
    """Baut eine Entwurfsseite mit umgebogenen Links; die Live-Seiten bekommen nie einen Link in den Entwurf."""
    def bau():
        global ENTWURF
        ENTWURF = True
        try:
            return fn()
        finally:
            ENTWURF = False
    return bau

# ── Assets ────────────────────────────────────────────────────────────────
def css_js_version():
    import hashlib
    h = hashlib.md5((HIER/'styles.css').read_bytes() + (HIER/'main.js').read_bytes() + (REPO/'messung.js').read_bytes() + (HIER/'optimierung.py').read_bytes() + Path(__file__).read_bytes()).hexdigest()[:8]
    return h
V = css_js_version()

# Google-Bewertungszahl aus EINER Quelle (Noah, 07.12.2026: „Das muss immer aktuell sein“), live nachgezogen von system/scripts/shk_bewertungszahl.py
BEWERTUNGEN = json.loads((REPO.parent / 'praesentationen/shk/assets/reviews/reviews.json').read_text(encoding='utf-8'))['zahl']

LOGOS = []
for f in sorted((REPO/'Logos SHK').glob('Logo *.png')):
    if 'Handwerksmanufaktur' in f.name: continue
    im = Image.open(f); r = im.width / im.height
    LOGOS.append((f'/Logos%20SHK/{f.name.replace(" ", "%20")}', f.name[5:-4].replace(' weiss','').replace(' Weiss',''), r))

LOGOBOX = {'erwin-schmidt': 'Logo Erwin Schmidt weiss.png', 'senftleben': 'Logo Senftleben Haustechnik weiss.png', 'sussmann': 'Logo Sussmann weiss.png',
           'gallenberger': 'Logo Franz Gallenberger weiss.png', 'hannes-schmidt': 'Logo Hannes Schmidt GmbH Weiss.png', 'kirchner': 'Logo Kirchner weiss.png',
           'lanzinger': 'Logo Lanzinger GmbH weiss.png', 'suessmeier': 'Logo Suessmeier Heizungstechnik weiss.png', 'ressle': 'Logo Autohaus Ressle weiss.png',
           'entenmann': 'Logo Entenmann Haustechnik weiss.png', 'irlbacher': 'Logo Irlbacher weiss.png', 'stimpfle': 'Logo Yannick Stimpfle weiss.png', 'klass': 'Logo Heizung Sanitaer Klass weiss.png'}   # Vorzeigeprojekte /webdesign/ (29.10.2026)
def logos_box():
    """Jede Referenz-Kachel 336 × 120, Logo weiß, zentriert, Füllmaß 86 % × 72 % — dieselbe Regel für alle (Noah, 3× „exakt gleich groß")."""
    ziel = REPO / 'assets' / 'logos-box'; ziel.mkdir(exist_ok=True)
    W, H = 336, 120; mw, mh = int(W * .86), int(H * .72)
    for slug, quelle in LOGOBOX.items():
        im = Image.open(REPO / 'Logos SHK' / quelle).convert('RGBA'); im = im.crop(im.getbbox())
        k = min(mw / im.width, mh / im.height)
        im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)
        a = im.getchannel('A'); werte = sorted(v for v in a.getdata() if v > 40)
        ref = werte[int(len(werte) * .75)] if werte else 255  # 90. Perzentil → volle Deckkraft; dünne, weich gezeichnete Logos (Erwin Schmidt, Sussmann) standen sonst halb durchsichtig auf Nacht
        a = a.point(lambda v: min(255, round(v * 255 / ref)))
        weiss = Image.merge('RGBA', [Image.new('L', im.size, 255)] * 3 + [a])
        box = Image.new('RGBA', (W, H), (0, 0, 0, 0)); box.alpha_composite(weiss, dest=((W - im.width) // 2, (H - im.height) // 2))
        box.save(ziel / f'{slug}.png')
logos_box()


# ── Ladezeit + Messung: eine Quelle für Redesign und Live-Startseite (optimierung.py) ──
from optimierung import css_klein, fonts_css, messung_kopf, optimieren
CSS_INLINE = fonts_css() + css_klein((HIER/'styles.css').read_text(encoding='utf-8'))
MESSUNG_KOPF = messung_kopf('shk-v3')

# ── Bausteine ─────────────────────────────────────────────────────────────
NAV = [('/auftraege/', IK['bath'], 'Aufträge gewinnen'), ('/monteure/', IK['users'], 'Mitarbeiter einstellen'), ('/ueber-uns/', IK['handshake'], 'Über uns'), ('/jobs/', IK['rocket'], 'Jobs')]   # „Jobs“ statt „Karriere“ (Noah, 13.12.2026)   # Karriere oben im Menü (Noah, 05.12.2026: „jobs seite kommt oben in den reiter mit rein“)   # 05.12.2026 nach JM Vision (Noah: „Aufträge gewinnen · Mitarbeiter einstellen - wollen wir eigentlich genauso machen“); Websites nur noch im Fuß, Branchenpartner statt Webdesigner (David-Call 03.12.)   # Websites im Menü seit 14.11.2026 (Noah); „Andere Gewerke“ nur im Fuß (Noah, 05.12.2026: „braucht nicht oben in der menüzeile sein“)

# Logo-Intro nur auf der Startseite: auf Unterseiten verdeckte es beim Erstbesuch den Inhalt ~2,2 s (LCP mobil 2,8–3,0 s, 27.09.2026)
INTRO = '<div id="intro" aria-hidden="true"><img src="/assets/logo-hm-quer-weiss.svg" alt="" width="340" height="91"><span class="strich"><i></i></span></div>'

def kopf(titel, beschreibung, pfad, dunkel=False, schema_extra=None, og=None, noindex=False):
    canon = f'{DOMAIN}{pfad}'
    robots = 'noindex, nofollow' if (NOINDEX or noindex) else 'index, follow, max-image-preview:large, max-snippet:-1'
    org = {
        "@type": "ProfessionalService", "@id": "https://handwerksmanufaktur.digital/#organization",
        "name": "HandwerksManufaktur", "legalName": "HANDWERKSMANUFAKTUR LTD", "url": "https://handwerksmanufaktur.digital/",
        "description": "Marketing-Agentur ausschließlich für Handwerksbetriebe im DACH-Raum. Für SHK-Betriebe: Recruiting-Kampagnen für Monteure und Anlagenmechaniker sowie Auftrags-Kampagnen für Badsanierung und Wärmepumpe.",
        "image": f"{DOMAIN}/og-image.jpg", "logo": {"@type": "ImageObject", "url": f"{DOMAIN}/assets/logo-hm-quer-schwarz-1024.png", "width": 1024, "height": 360},
        "telephone": "+4981947174990", "email": MAIL,
        "address": {"@type": "PostalAddress", "streetAddress": "Georgiou Griva Digeni 51, Athineon Building, 1st floor", "postalCode": "8047", "addressLocality": "Paphos", "addressCountry": "CY"},
        "founder": {"@type": "Person", "name": "Noah Seelau"},
        "areaServed": [{"@type": "Country", "name": "Deutschland"}, {"@type": "Country", "name": "Österreich"}, {"@type": "Country", "name": "Schweiz"}],
        "knowsAbout": ["Mitarbeitergewinnung im SHK-Handwerk", "Social Recruiting für Anlagenmechaniker SHK", "Leadgenerierung Badsanierung", "Leadgenerierung Wärmepumpe", "Marketing für Handwerksbetriebe"],
        "sameAs": ["https://gewerke.handwerksmanufaktur.digital/", "https://www.instagram.com/handwerks.manufaktur/", "https://www.facebook.com/profile.php?id=61586469383281", "https://g.page/r/CTjThCpQd1pqEAE"],   # Google-Profil + Facebook (07.11.2026, GEO: Entität für KI-Suchen)
    }
    graph = [org, {"@type": "WebPage", "url": canon, "name": titel, "description": beschreibung, "inLanguage": "de-DE", "isPartOf": {"@type": "WebSite", "url": f"{DOMAIN}/", "name": "HandwerksManufaktur"}}]
    if schema_extra: graph += schema_extra
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    links = ''.join(f'<li><a href="{p if p.startswith("http") else u(p)}">{ic}{n}</a></li>' for p, ic, n in NAV)
    mlinks = ''.join(f'<a href="{p if p.startswith("http") else u(p)}">{ic}{n}</a>' for p, ic, n in NAV)
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<script>document.documentElement.classList.add('js');setTimeout(function(){{if(!window.__lebt)document.documentElement.classList.remove('js')}},3000)</script>
<meta charset="UTF-8">
<meta name="version" content="{V}">
<meta http-equiv="Cache-Control" content="no-cache, must-revalidate">
<script>(function(){{var v='{V}',n=0,laeuft=0;function pruefe(){{if(laeuft)return;laeuft=1;fetch('{u("/version.json")}?t='+Date.now(),{{cache:'no-store'}}).then(function(r){{return r.json()}}).then(function(j){{if(!j||!j.v||j.v===v){{laeuft=0;return}}return fetch(location.pathname,{{cache:'reload'}}).then(function(r){{return r.text()}}).then(function(t){{laeuft=0;if(t.indexOf('content="'+j.v+'"')>-1){{location.reload()}}else if(n++<20){{setTimeout(pruefe,20000)}}}})}}).catch(function(){{laeuft=0}})}}addEventListener('load',pruefe);addEventListener('pageshow',function(e){{if(e.persisted)pruefe()}});document.addEventListener('visibilitychange',function(){{if(document.visibilityState==='visible')pruefe()}})}})()</script>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(titel)}</title>
<meta name="description" content="{html.escape(beschreibung)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="{robots}">
<meta property="og:type" content="website"><meta property="og:locale" content="de_DE"><meta property="og:site_name" content="HandwerksManufaktur">
<meta property="og:url" content="{canon}"><meta property="og:title" content="{html.escape(titel)}"><meta property="og:description" content="{html.escape(beschreibung)}">
<meta property="og:image" content="{DOMAIN}{og or '/og-shk-0512.jpg'}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{'#0B1424' if dunkel else '#F3F6FA'}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<!-- Vorab nur die drei Schriften des ersten Bildschirms (Überschrift, Text, Kursiv) — acht Preloads teilten sich die Leitung, LCP wartete auf den Schrifttausch (27.09.2026) -->
<link rel="preload" href="/fonts/sub/archivo-latin-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/sub/inter-v20-latin_latin-ext-regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/sub/instrument-serif-v5-latin_latin-ext-italic.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS_INLINE}</style>
{MESSUNG_KOPF.replace("'shk-v3'", "'shk-wissen'") if pfad.startswith('/wissen/') else (MESSUNG_KOPF.replace("'shk-v3'", "'shk-region'") if pfad.strip('/') in ('bayern', 'muenchen', 'baden-wuerttemberg') else MESSUNG_KOPF)}
<script type="application/ld+json">{ld}</script>
</head>
<body>
{INTRO if pfad == '/' else ''}
<div class="regler-leiste" aria-hidden="true"></div>
<header class="nav{' dunkel' if dunkel else ''}">
  <div class="wrap">
    <a class="nav-logo" href="{u('/')}" aria-label="HandwerksManufaktur — Startseite">
      <img class="dunkelv" src="/assets/logo-hm-quer-schwarz.svg" alt="HandwerksManufaktur" width="340" height="91">
      <img class="hell" src="/assets/logo-hm-quer-weiss.svg" alt="" width="340" height="91">
    </a>
    <nav aria-label="Hauptnavigation"><ul class="nav-links">{links}<li><a class="nav-cta" href="{u('/potenzialanalyse/')}">{ic('chart')}Potenzialanalyse</a></li></ul></nav>
    <button class="burger" aria-label="Menü" aria-expanded="false" aria-controls="mobilmenu"><span></span><span></span><span></span></button>
  </div>
</header>
<div class="mobilmenu" id="mobilmenu">{mlinks}<a class="nav-cta" href="{u('/potenzialanalyse/')}">{ic('chart')}Potenzialanalyse</a></div>
<main>
'''

# Köpfe als Abschluss der Fußzeile, Satz darunter (Noah, 22.12.2026), dazu Elektrotechnik Wohner
FUSS_KOEPFE = '<style>.fuss-koepfe{display:flex;align-items:center;padding-left:9px;margin:14px 0 8px;padding-top:6px;max-width:100%;overflow:visible}.fuss .marke .fuss-koepfe img[width][height]{flex:none;width:30px;height:30px;max-width:none;margin-bottom:0;border-radius:50%;border:2px solid #fff;margin-left:-9px;object-fit:cover;background:#ddd;transition:transform .25s cubic-bezier(.2,.8,.2,1);position:relative}.fuss .marke .fuss-koepfe img[width][height]:hover{transform:translateY(-4px) scale(1.1);z-index:2}.fuss .marke p.fuss-150{margin:0;font-weight:600;color:var(--ink,#14110f)}</style><div class="fuss-koepfe" aria-hidden="true"><img src="/assets/koepfe/kopf-01.webp?v=2" alt="" width="30" height="30" loading="lazy" decoding="async"><img src="/assets/koepfe/kopf-02.webp?v=2" alt="" width="30" height="30" loading="lazy" decoding="async"><img src="/assets/koepfe/kopf-08.webp?v=2" alt="" width="30" height="30" loading="lazy" decoding="async"><img src="/assets/koepfe/kopf-05.webp?v=2" alt="" width="30" height="30" loading="lazy" decoding="async"><img src="/assets/koepfe/kopf-06.webp?v=2" alt="" width="30" height="30" loading="lazy" decoding="async"><img src="/assets/koepfe/kopf-18.webp?v=2" alt="" width="30" height="30" loading="lazy" decoding="async"><img src="/assets/koepfe/kopf-09.webp?v=2" alt="" width="30" height="30" loading="lazy" decoding="async"><img src="/assets/koepfe/kopf-12.webp?v=2" alt="" width="30" height="30" loading="lazy" decoding="async"><img src="/assets/koepfe/kopf-16.webp?v=2" alt="" width="30" height="30" loading="lazy" decoding="async"><img src="/assets/koepfe/kopf-17.webp?v=2" alt="" width="30" height="30" loading="lazy" decoding="async"></div>'

def fuss():
    return f'''</main>
<footer class="fuss">
  <div class="wrap">
    <div class="oben">
      <div class="marke">
        <img src="/assets/logo-hm-quer-schwarz.svg" alt="HandwerksManufaktur" width="340" height="91">
        <p>Branchen- und Wachstumspartner für SHK-Betriebe im DACH-Raum: Monteure und Aufträge, planbar statt nach Zufall.</p>
        {FUSS_KOEPFE}<p class="fuss-150">Über 150 Handwerksbetriebe vertrauen uns.</p>
      </div>
      <div><h4>Leistungen</h4><ul>
        <li><a href="{u('/monteure/')}">{ic('users')}Monteure gewinnen</a></li>
        <li><a href="{u('/auftraege/')}">{ic('bath')}Aufträge gewinnen</a></li>
        <li><a href="{u('/webdesign/')}">{ic('globe')}Websites für SHK-Betriebe</a></li>
        <li><a href="{u('/potenzialanalyse/')}">{ic('chart')}Potenzialanalyse</a></li>
      </ul></div>
      <div><h4>Handwerks&shy;Manufaktur</h4><ul>
        <li><a href="{u('/ueber-uns/')}">{ic('handshake')}Über uns</a></li>
        <li><a href="{u('/wissen/')}">{ic('docs')}Wissen &amp; Ratgeber</a></li>
        <li><a href="{u('/jobs/')}">{ic('rocket')}Jobs</a></li>
        <li><a class="fuss-vorschau" href="https://gewerke.handwerksmanufaktur.digital/">{ic('hardhat')}Anderes Gewerk?</a></li>
      </ul></div>
      <div><h4>Kontakt</h4><ul>
        <li><a href="{TEL_HREF}">{ic('phone')}{TEL}</a></li>
        <li><a href="mailto:{MAIL}">{ic('mail')}{MAIL}</a></li>
        <li><a href="{WA_HREF}" target="_blank" rel="noopener" data-whatsapp>{WA_IK}WhatsApp</a></li>
      </ul></div>
    </div>
    <div class="unten"><span><i class="kante" aria-hidden="true"></i>© 2026 HandwerksManufaktur</span><nav class="recht" aria-label="Rechtliches"><a href="{u('/impressum/')}">Impressum</a><a href="{u('/datenschutz/')}">Datenschutz</a></nav></div>
  </div>
</footer>
<script src="/neu/main.js?v={V}" defer></script>
<script src="/messung.js?v={V}" defer></script>
<script src="/termin.js?v=14" data-seite="shk" data-knopf="btn btn-ink" defer></script>
</body>
</html>
'''

GOOGLE_G = '<svg class="g" viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.5 0 6.6 1.2 9 3.6l6.7-6.7C35.6 2.6 30.2 0 24 0 14.6 0 6.5 5.4 2.6 13.3l7.8 6.1C12.3 13.5 17.7 9.5 24 9.5z"/><path fill="#4285F4" d="M46.5 24.5c0-1.6-.1-3.1-.4-4.5H24v8.6h12.7c-.6 3-2.2 5.5-4.7 7.2l7.5 5.8c4.4-4.1 7-10.1 7-17.1z"/><path fill="#FBBC05" d="M10.4 28.6A14.5 14.5 0 0 1 9.5 24c0-1.6.3-3.1.8-4.6l-7.8-6.1A24 24 0 0 0 0 24c0 3.9.9 7.5 2.6 10.7l7.8-6.1z"/><path fill="#34A853" d="M24 48c6.5 0 11.9-2.1 15.9-5.8l-7.5-5.8c-2.1 1.4-4.9 2.3-8.4 2.3-6.3 0-11.7-4-13.6-9.9l-7.8 6.1C6.5 42.6 14.6 48 24 48z"/></svg>'

# Fuß: „Anderes Gewerk?“ als normaler Punkt, beim Drüberfahren Vorschau des Gewerke-Heros ohne Cookie-Hinweis (Noah, 05./06.12.2026)
# Fuß: „Andere Gewerke“ als normaler Punkt unter HandwerksManufaktur, keine eigene Zeile „Kein SHK-Betrieb?“ (Noah, 05.12.2026: „nicht als extra punkt … sollte nicht auffallen“)
def trust(hell=True):
    return f'<p class="trust"><span><span class="stern" aria-hidden="true">{ic("star","voll")*5}</span> <b>5,0</b> auf Google</span><span>·</span><span><b>150+</b> Betriebe</span><span>·</span><span><b>Spezialisiert</b> auf SHK</span></p>'

def bildschirm_oben(img, verh=2.3):
    """Nur der obere Bildschirm eines langen Funnel-Screenshots. Im Unterseiten-Hero steht das Handy still
    (.uhero … animation:none) — die übrigen 13.000 px lud das Handy umsonst und hielten den LCP bei 2,7 s (28.09.2026)."""
    quelle = REPO / img.lstrip('/')
    ziel = quelle.with_name(quelle.stem + '-oben' + quelle.suffix)
    with Image.open(quelle) as im:
        w, h = im.size
        if h <= w * verh:
            return img
        if not ziel.exists() or ziel.stat().st_mtime < quelle.stat().st_mtime:
            im.convert('RGB').crop((0, 0, w, round(w * verh))).save(ziel, quality=88, optimize=True)
    return img.rsplit('/', 1)[0] + '/' + ziel.name

def hero_bild(img, rand=0.02, verh=2.3):
    """Hero-Handy: Weißraum über dem ersten Inhalt (Logo, Überschrift) auf einen festen Rand von 2 % der Bildbreite zuschneiden,
    damit alle Handys direkt unter der Kamera-Aussparung gleich beginnen (Noah, 15.11.2026: im Irlbacher-Funnel war oben viel leerer
    Platz, 90 px statt 20 px). Danach nur der obere Bildschirm wie bei bildschirm_oben."""
    quelle = REPO / img.lstrip('/')
    ziel = quelle.with_name(quelle.stem + '-hero' + quelle.suffix)
    if not ziel.exists() or ziel.stat().st_mtime < quelle.stat().st_mtime:
        with Image.open(quelle) as im:
            rgb = im.convert('RGB'); w, h = rgb.size
            grau = rgb.convert('L'); px = grau.load()
            grund = sorted(px[x, 0] for x in range(w))[w // 2]
            erste = 0
            for y in range(h):
                if sum(1 for x in range(0, w, 2) if abs(px[x, y] - grund) > 30) > w * 0.005:
                    erste = y; break
            oben = max(0, erste - round(w * rand))
            rgb.crop((0, oben, w, min(h, oben + round(w * verh)))).save(ziel, quality=88, optimize=True)
    return img.rsplit('/', 1)[0] + '/' + ziel.name

def etikett_text(etikett):
    """„Recruiting · Erwin Schmidt & Sohn" zweizeilig (Art / Betrieb) — einzeilig brach es auf schmalen Handys in vier Zeilen (Sichtprüfung 29.09.2026)."""
    if ' · ' not in etikett: return etikett
    a, b = etikett.split(' · ', 1)
    return f'<span class="et-t"><span class="et-a">{a}</span><span class="et-b">{b}</span></span>'

def wechsel_alt(woerter):
    """Wechselwort wie auf der früheren Startseite (Noah, 15.11.2026: „mach es einfach wieder wie vorher“): Takt 2,6 s, Breite folgt dem Wort."""
    return '<span class="wechsel">' + ''.join(f'<span{" class=\"an\"" if i == 0 else ""}>{w}</span>' for i, w in enumerate(woerter)) + '<i class="wechsel-lauf"></i></span>'

def wechsel(woerter, takt=1800):
    """Wechselwort (Mechanik aus der früheren Startseite, main.js „.wechsel“): feste Breite des längsten Worts, damit nichts springt (Noah, 15.11.2026)."""
    return f'<span class="wechsel fest" data-takt="{takt}">' + ''.join(f'<span{" class=\"an\"" if i == 0 else ""}>{w}</span>' for i, w in enumerate(woerter)) + '<i class="wechsel-lauf"></i></span>'

def phone(img, etikett, farbe, klasse='', delay='0s'):
    return f'''<div class="phone {klasse}" aria-hidden="true"><div class="scroller"><img src="{img}" alt="" loading="lazy" style="--d:{delay}"></div><span class="etikett"><i style="background:{farbe}"></i>{etikett_text(etikett)}</span></div>'''

def reel_phone(f, etikett, klasse, poster=''):
    p = f' poster="/assets/reels/{poster}"' if poster else ''
    return f'''<div class="phone reel {klasse}" aria-hidden="true"><video muted loop playsinline preload="none"{p} data-quelle="/assets/reels/{f}.mp4"></video><span class="etikett"><i style="background:#3DDC84"></i>{etikett}</span></div>'''

def hero_zettel():
    z = [(IK['inbox'], 'Neue Bewerbung', 'Anlagenmechaniker SHK · 8 Jahre · 12 km', 'qualifiziert'+IK['checkmark']), (IK['bath'], 'Neue Anfrage', 'Komplettbad · EFH Bj. 1994 · Eigentümer', 'vorqualifiziert'+IK['checkmark']), (IK['inbox'], 'Neue Bewerbung', 'Kundendiensttechniker · ab sofort · 7 km', 'qualifiziert'+IK['checkmark']), (IK['flame'], 'Neue Anfrage', 'Wärmepumpe · Ölheizung Bj. 2001 · 160 m²', 'vorqualifiziert'+IK['checkmark']), (IK['inbox'], 'Neue Bewerbung', 'Bäderbauer · Führerschein BE · 15 km', 'qualifiziert'+IK['checkmark']), (IK['bath'], 'Neue Anfrage', 'Bad barrierefrei · Eigentumswohnung · zeitnah', 'vorqualifiziert'+IK['checkmark'])]
    return ''.join(f'<div class="ticket"><span class="tic">{ic}</span><span><b>{t}</b><small>{sub}</small></span><span class="ok">{ok}</span></div>' for ic, t, sub, ok in z)

def logo_band():
    """Kundenlogos laufen durch (Noah, 27.09.2026: „die Kundenlogos sollen schon trotzdem weiter durchlaufen")."""
    wand = [l for l in LOGOS if 'Ressle' not in l[1] and 'Kirchner' not in l[1]]   # beide kein SHK (Noah, 27.09.2026: „lass auch kirchner … oben bei den logos raus")
    k = next(i for i, l in enumerate(wand) if 'Kramer' in l[1]); s = next(i for i, l in enumerate(wand) if 'Suessmeier' in l[1])
    kramer = wand.pop(k)   # Noah, 07.12.2026: „ganz am Anfang … minimalst mit drin, aber so, dass der gleich rausgeht“ → erstes Logo der Reihe 1, klein, nach dem ersten Durchlauf unsichtbar (main.js)
    arturi = wand.pop(next(i for i, l in enumerate(wand) if 'Arturi' in l[1]))   # Noah, 07.12.2026: „Arturi SHK da auch mit rein“ → vorne in Reihe 2
    def reihe(liste, rueck=''):
        kl = lambda name, r, leer=False: (' class="klein kramer-leer"' if leer else ' class="klein kramer"') if 'Kramer' in name else (' class=wide' if r >= 3.6 else '')
        imgs = ''.join(f'<img src="{src}" alt="{html.escape(name)}"{kl(name, r)}>' for src, name, r in liste)
        leer = ''.join(f'<img src="{src}" alt=""{kl(name, r, True)} aria-hidden="true">' for src, name, r in liste)
        return f'<div class="marq{rueck}">{imgs}{leer}</div>'
    halb = (len(wand) + 1) // 2
    wand = [kramer] + wand[:halb] + [arturi] + wand[halb:]; halb += 1
    return f'''<section class="band hell" aria-label="Betriebe, mit denen wir arbeiten">
  <div class="wrap"><div class="band-innen rv">
    {KOPFREIHE_KLEIN}
    <p class="band-t">Über <b>150 Betriebe</b> setzen auf uns.</p>
    {reihe(wand[:halb])}{reihe(wand[halb:], ' rueck')}
  </div></div>
</section>'''

# Köpfe der Inhaber über „Über 150 Betriebe“ (Noah, 21./22.12.2026: nur Inhaber, auf der HWM-Seite nur SHK-Betriebe)
KOPFREIHE = '<style>.kopfreihe{display:flex;justify-content:center;align-items:center;padding-left:12px;margin:0 0 14px}.kopfreihe img,.kopfreihe i{width:44px;height:44px;border-radius:50%;border:2px solid #fff;margin-left:-12px;object-fit:cover;background:#ddd;transition:transform .25s cubic-bezier(.2,.8,.2,1);position:relative}.kopfreihe img:hover{transform:translateY(-5px) scale(1.1);z-index:2}.kopfreihe i{display:grid;place-items:center;font-style:normal;font-size:13px;font-weight:700;color:#14110f;background:#E7C48F}@media(max-width:520px){.kopfreihe img:nth-of-type(n+9){display:none}.kopfreihe img,.kopfreihe i{width:38px;height:38px;margin-left:-10px}}</style><div class="kopfreihe" aria-hidden="true"><img src="/assets/koepfe/kopf-01.webp?v=2" alt="" width="44" height="44" decoding="async"><img src="/assets/koepfe/kopf-02.webp?v=2" alt="" width="44" height="44" decoding="async"><img src="/assets/koepfe/kopf-08.webp?v=2" alt="" width="44" height="44" decoding="async"><img src="/assets/koepfe/kopf-05.webp?v=2" alt="" width="44" height="44" decoding="async"><img src="/assets/koepfe/kopf-06.webp?v=2" alt="" width="44" height="44" decoding="async"><img src="/assets/koepfe/kopf-18.webp?v=2" alt="" width="44" height="44" decoding="async"><img src="/assets/koepfe/kopf-09.webp?v=2" alt="" width="44" height="44" decoding="async"><img src="/assets/koepfe/kopf-10.webp?v=2" alt="" width="44" height="44" decoding="async"><img src="/assets/koepfe/kopf-12.webp?v=2" alt="" width="44" height="44" decoding="async"><img src="/assets/koepfe/kopf-13.webp?v=2" alt="" width="44" height="44" decoding="async"><img src="/assets/koepfe/kopf-15.webp?v=2" alt="" width="44" height="44" decoding="async"><img src="/assets/koepfe/kopf-16.webp?v=2" alt="" width="44" height="44" decoding="async"><img src="/assets/koepfe/kopf-17.webp?v=2" alt="" width="44" height="44" decoding="async"><i>150+</i></div>'

# Über dem Logoband nur ganz klein (Noah, 22.12.2026); Kramer-Platz fällt weg statt Lücke nach Buchschmid
KOPFREIHE_KLEIN = '<style>.kopfreihe.klein{margin-bottom:10px;padding-left:9px}.kopfreihe.klein img,.kopfreihe.klein i{width:30px;height:30px;margin-left:-9px;border-width:1.5px}.kopfreihe.klein i{width:auto;padding:0 8px;border-radius:999px;font-size:13px;line-height:1}.marq img.kramer-leer,.marq.ohne-kramer img.kramer{display:none}</style>' + KOPFREIHE.replace('<div class="kopfreihe"', '<div class="kopfreihe klein"', 1)

WEGE_ALLE = [
    (IK['monitor'], 'Stellenportal', 'Sehen nur die, die gerade aktiv suchen. Wer in Arbeit ist, öffnet keins.'),
    (IK['van'], 'Aufkleber mit QR-Code', 'Auf dem Firmenwagen. Wer ihn liest, steht gerade im Stau.'),
    (IK['globe'], 'Die eigene Webseite', '„Wir suchen dich" steht bei allen. Wer es liest, sucht schon.'),
    (IK['speech'], 'Mundpropaganda', 'Kommt, wann sie will. Planen kannst du damit nichts.'),
    (IK['cards'], 'Lead-Portale', 'Dieselbe Anfrage geht an vier Betriebe gleichzeitig.'),
]
def leiter(wege=WEGE_ALLE, kick='Was du wahrscheinlich schon probiert hast', h2='Funktionieren die alten Wege <span class="em k">2026 noch?</span>', lead='Stellenportal, Aufkleber, eigene Seite: Das erreicht nur, wer gerade aktiv sucht. Das sind die wenigsten, und oft die, die alle paar Monate wechseln. Wer bleiben soll, ist in Arbeit und sucht nicht.', ende='„Hat aber nicht so wirklich was gebracht.“', von='Florian Schmidt, Erwin&nbsp;Schmidt&nbsp;&amp;&nbsp;Sohn', kopf_text='So wird bisher gesucht', farbe='k', gesicht=True):
    # Bauform nach dem Hista-Vorbild (firma/referenzen/hista-digital): Kopf-Pille, eine Reihe Wege, Schiene mit ✕-Marken, Ergebnis-Pille
    knoten = ''.join(f'''<li class="weg rv" data-d="{i+1}"><div class="ic" aria-hidden="true">{ic}</div><h3><span class="strich">{t}</span></h3><p>{p}</p><span class="x" aria-hidden="true">{IK["x"]}</span></li>''' for i, (ic, t, p) in enumerate(wege))
    return f'''<section class="probiert" id="probiert">
  <div class="wrap">
    <div class="sec-kopf"><div><p class="kick {farbe} rv">{kick}</p><h2 class="d rv">{h2}</h2></div><p class="lead rv">{lead}</p></div>
    <div class="leiter wege-plan n{len(wege)} rv"><div class="wp-kopf"><span>{kopf_text}</span></div><ol class="wp-reihe">{knoten}</ol><div class="wp-schiene" aria-hidden="true"></div><div class="ende schlicht" data-d="{len(wege)+1}">{'<img class="gesicht" src="/assets/fotos/florian-neutral.jpg" alt="Florian Schmidt, Geschäftsführer Erwin Schmidt &amp; Sohn" width="400" height="400" loading="lazy">' if gesicht else '<span class="ic" aria-hidden="true">' + IK['x'] + '</span>'}<span><b>{ende}</b><small>{von}</small></span></div></div>
  </div>
</section>'''

VERGLEICH = [
    # Texte so lang, dass jede Zelle am Desktop einzeilig und am Handy zweizeilig läuft (Noah, 15.11.2026: einheitlich umbrechen)
    ('team', IK['users'], 'Monteur fehlt', 'Das Bad wird abgesagt, weil der Monteur fehlt.', 'Bewerbungen kommen rein, bis besetzt ist.'),
    ('zeit', IK['clock'], 'Einer kündigt', 'Gesucht wird erst, wenn einer schon kündigt.', 'Kündigt einer, liegen schon Bewerbungen da.'),
    ('portal', IK['cards'], 'Gekaufte Anfragen', 'Dieselbe Anfrage ging an vier Betriebe.', 'Jede Anfrage gehört nur dir, keinem anderen.'),
    ('last', IK['calendar'], 'Mal voll, mal leer', 'Drei Wochen voll, danach wieder Zufall.', 'Aufträge im Tempo, das dein Team stemmt.'),
    ('umkreis', IK['eye'], 'Keiner kennt dich', 'Guter Betrieb, nur kennt ihn keiner im Ort.', 'Dein Team ist auf jedem Handy im Umkreis.'),
]

def vgl_bild(art, kanal):
    """Ein Bild je Lage, links heute, rechts mit Anzeigen (Noah, 27.09.2026: „die sektion etwas optimierter bzw. auch veranschaulichter")."""
    if art == 'team':
        m = '<i class="kopf"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8.5" r="4.2"/><path d="M4.5 21a7.5 7.5 0 0 1 15 0z"/></svg></i>'
        koepfe = m * 4 if kanal else m * 2 + '<i class="kopf leer"></i>' * 2
        chips = ('<span class="chip gut" style="--i:1">Bewerbung · Anlagenmechaniker</span><span class="chip gut" style="--i:2">Bewerbung · Kundendienst</span>' if kanal
                 else '<span class="chip schlecht" style="--i:1">Komplettbad · abgesagt</span><span class="chip schlecht" style="--i:2">Wärmepumpe · verschoben</span>')
        return f'<div class="vb vb-team"><div class="slots">{koepfe}</div><div class="chips">{chips}</div></div>'
    if art == 'zeit':
        if kanal:
            dots = ''.join(f'<circle class="pkt" style="--i:{i}" cx="{x}" cy="46" r="6"/>' for i, x in enumerate((40, 90, 140, 195, 250)))
            return ('<svg class="vb" viewBox="0 0 300 120" aria-hidden="true"><line class="achse gut" x1="10" y1="70" x2="290" y2="70"/>' + dots
                    + '<line class="mark" x1="165" y1="58" x2="165" y2="82"/><text x="165" y="106" text-anchor="middle">Kündigung</text>'
                    + '<text class="gut" x="150" y="22" text-anchor="middle">Bewerbungen kommen laufend</text></svg>')
        return ('<svg class="vb" viewBox="0 0 300 120" aria-hidden="true"><line class="achse" x1="10" y1="70" x2="110" y2="70"/>'
                '<line class="luecke" x1="110" y1="70" x2="230" y2="70"/><line class="achse" x1="230" y1="70" x2="290" y2="70"/>'
                '<circle class="rot" cx="110" cy="70" r="7"/><circle class="grau" cx="230" cy="70" r="7"/>'
                '<text x="110" y="46" text-anchor="middle">Kündigung</text><text x="230" y="46" text-anchor="middle">Neuer fängt an</text>'
                '<text class="schlecht" x="170" y="104" text-anchor="middle">Monate ohne Monteur</text></svg>')
    if art == 'portal':
        kopf = '<svg class="vb" viewBox="0 0 300 120" aria-hidden="true"><rect class="knoten" x="8" y="46" width="92" height="28" rx="14"/><text x="54" y="65" text-anchor="middle">Anfrage</text>'
        if kanal:
            return kopf + '<line class="strahl gut" x1="100" y1="60" x2="220" y2="60"/><circle class="du" cx="248" cy="60" r="27"/><text class="du-t" x="248" y="66" text-anchor="middle">Du</text></svg>'
        ys = (16, 45, 75, 104)
        linien = ''.join(f'<line class="strahl" style="--i:{i}" x1="100" y1="60" x2="226" y2="{y}"/>' for i, y in enumerate(ys))
        betriebe = ''.join(f'<circle class="grau" cx="238" cy="{y}" r="11"/>' for y in ys)
        return kopf + linien + betriebe + '<text class="schlecht gross" x="276" y="67" text-anchor="middle">×4</text></svg>'
    if art == 'last':
        h = (68, 70, 66, 71, 69, 67, 70, 68, 71, 69) if kanal else (96, 100, 92, 34, 18, 62, 100, 28, 12, 88)
        bars = ''.join(f'<i style="--h:{v}%;--i:{i}"></i>' for i, v in enumerate(h))
        return f'<div class="vb vb-last"><div class="saeulen">{bars}<span class="soll"><em>dein Team schafft</em></span></div></div>'
    if art == 'umkreis':
        pins = ((80, 40), (220, 34), (250, 84), (70, 92), (190, 104), (120, 20), (40, 62), (262, 48), (110, 104), (205, 62))
        p = ''.join(f'<circle class="{"pin an" if (kanal or i == 0) else "pin"}" style="--i:{i}" cx="{x}" cy="{y}" r="6"/>' for i, (x, y) in enumerate(pins))
        ring = '<circle class="ring" cx="150" cy="62" r="118"/><circle class="ring" cx="150" cy="62" r="66"/>' if kanal else ''
        return f'<svg class="vb" viewBox="0 0 300 124" aria-hidden="true">{ring}{p}<circle class="haus{" an" if kanal else ""}" cx="150" cy="62" r="11"/></svg>'
    return ''

W3F_KEY = '9a4e6ba4-58e9-4782-8953-e53eed867640'   # derselbe Web3Forms-Zugang wie auf handwerksmanufaktur.digital, geht an info@

def rechner_dialog():
    """Potenzial-Rechner als Pop-up (Noah, 27.09.2026: „der rechner kommt dann, wenn sie auf potenzial durchrechnen gehen …
    die tragen immer nur dann eine sache ein, müssen dann noch plz eingeben und dann name … abschicken … wie so nen cta")."""
    def wahl(schritt, werte):
        return '<div class="rd-wahl">' + ''.join(f'<button type="button" data-feld="{schritt}" data-wert="{w}">{l}</button>' for w, l in werte) + '</div>'
    return f'''<dialog class="rd" id="rechner-dialog" aria-labelledby="rd-titel">
  <form class="rd-form" novalidate>
    <input type="hidden" name="access_key" value="{W3F_KEY}"><input type="hidden" name="subject" value="Neue Potenzial-Anfrage über shk.handwerksmanufaktur.digital"><input type="hidden" name="from_name" value="SHK-Seite · Potenzial-Rechner"><input type="checkbox" name="botcheck" class="sr" tabindex="-1" autocomplete="off">
    <div class="rd-kopf"><p class="rd-kick" id="rd-titel">{ic('target','ic')}Potenzial durchrechnen</p><button type="button" class="rd-zu" aria-label="Schließen">{IK['x']}</button></div>
    <div class="rd-balken" aria-hidden="true"><i></i></div>
    <section class="rd-schritt an" data-schritt="1"><h3>Was fehlt dir gerade?</h3>{wahl('ziel', [('Monteure', ic('users','ic')+'Monteure'), ('Aufträge', ic('bath','ic')+'Aufträge')])}</section>
    <section class="rd-schritt" data-schritt="2" hidden><h3 data-text-monteure="Welche Stelle ist offen?" data-text-auftraege="Welche Aufträge willst du mehr?">Welche Stelle ist offen?</h3>
      <div data-fuer="Monteure">{wahl('stelle', [('Anlagenmechaniker SHK', 'Anlagenmechaniker SHK'), ('Kundendiensttechniker', 'Kundendiensttechniker'), ('Bäderbauer', 'Bäderbauer'), ('Andere Stelle', 'Andere Stelle')])}</div>
      <div data-fuer="Aufträge" hidden>{wahl('stelle', [('Badsanierung', 'Badsanierung'), ('Wärmepumpe', 'Wärmepumpe'), ('Heizung', 'Heizung'), ('Mehreres', 'Mehreres')])}</div></section>
    <section class="rd-schritt" data-schritt="3" hidden><h3 data-text-monteure="Wie viele Aufträge lehnst du im Monat ab, weil ein Monteur fehlt?" data-text-auftraege="Wie viele Aufträge mehr im Monat könnte dein Team bauen?">Wie viele Aufträge lehnst du im Monat ab?</h3>{wahl('anzahl', [('1', '1'), ('2', '2'), ('3', '3'), ('4', '4 oder mehr')])}</section>
    <section class="rd-schritt" data-schritt="4" hidden><h3>Was ist ein Auftrag bei dir im Schnitt wert?</h3>{wahl('wert', [('5000', '5.000 €'), ('10000', '10.000 €'), ('20000', '20.000 €'), ('35000', '35.000 € +')])}</section>
    <section class="rd-schritt" data-schritt="5" hidden><div class="rd-ergebnis"><small data-text-monteure="Liegen bei dir jeden Monat" data-text-auftraege="Wären jeden Monat zusätzlich drin">Liegen bei dir jeden Monat</small><b data-summe>0 €</b><small class="rd-grob">Umsatz, grob aus deinen Angaben gerechnet.</small><p data-beleg-monteure="Bei Erwin Schmidt &amp; Sohn kamen 25 Bewerbungen in 4 Wochen, bei Senftleben Haustechnik 21 in 18 Tagen." data-beleg-auftraege="Bei Senftleben Haustechnik kamen 21 Bad-Anfragen in 2 Monaten, bei Sussmann der erste Auftrag nach gut 2 Wochen."></p><span class="rd-fuss">Rechenbeispiel mit deinen Angaben, keine Zusage.</span></div>
      <button type="button" class="btn btn-ink rd-weiter" data-weiter>Für meinen Umkreis durchrechnen lassen <span aria-hidden="true">→</span></button></section>
    <section class="rd-schritt" data-schritt="6" hidden><h3>Wo sitzt dein Betrieb?</h3>
      <div class="rd-zeile"><label class="rd-feld rd-plz"><span>PLZ</span><input name="plz" autocomplete="postal-code" inputmode="numeric" maxlength="5" pattern="[0-9]{4,5}" placeholder="89584" required></label>
      <label class="rd-feld"><span>Ort</span><input name="ort" autocomplete="address-level2" placeholder="Ehingen" required></label></div>
      <p class="rd-fehler" data-fehler-ort hidden>Bitte Postleitzahl und Ort eintragen.</p>
      <button type="button" class="btn btn-ink rd-weiter" data-weiter>Umkreis vormerken <span aria-hidden="true">→</span></button></section>
    <section class="rd-schritt" data-schritt="7" hidden><div class="rd-radar" data-radar>
      <svg viewBox="0 0 220 220" aria-hidden="true"><defs><radialGradient id="rdSweep" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#1E90E8" stop-opacity=".0"/><stop offset="1" stop-color="#1E90E8" stop-opacity=".35"/></radialGradient></defs>
        <circle class="rr" cx="110" cy="110" r="100"/><circle class="rr" cx="110" cy="110" r="68"/><circle class="rr" cx="110" cy="110" r="36"/>
        <path class="rd-sweep" d="M110 110 L110 10 A100 100 0 0 1 196.6 60 Z" fill="url(#rdSweep)"/>
        <circle class="rp" style="--i:0" cx="66" cy="72" r="5"/><circle class="rp" style="--i:1" cx="158" cy="80" r="5"/><circle class="rp" style="--i:2" cx="146" cy="150" r="5"/><circle class="rp" style="--i:3" cx="72" cy="146" r="5"/><circle class="rp" style="--i:4" cx="112" cy="42" r="5"/><circle class="rp" style="--i:5" cx="182" cy="122" r="5"/>
        <circle class="rd-mitte" cx="110" cy="110" r="9"/></svg>
      <p class="rd-radar-t" data-radar-text>Umkreis wird vorgemerkt …</p>
      <div class="rd-radar-ok" hidden><h3 data-radar-titel>Dein Umkreis ist vorgemerkt.</h3><p>Noah sieht sich vor dem Gespräch an, wer dort sucht und wer dort anbietet, und rechnet dir die Zahl für deinen Umkreis durch.</p>
      <button type="button" class="btn btn-ink rd-weiter" data-weiter>Weiter <span aria-hidden="true">→</span></button></div></div></section>
    <section class="rd-schritt" data-schritt="8" hidden><h3>Wie heißt dein Betrieb?</h3><label class="rd-feld"><span>Betrieb</span><input name="betrieb" autocomplete="organization" placeholder="z. B. Müller Haustechnik GmbH" required></label>
      <button type="button" class="btn btn-ink rd-weiter" data-weiter>Weiter <span aria-hidden="true">→</span></button></section>
    <section class="rd-schritt" data-schritt="9" hidden><h3>Wie erreichen wir dich?</h3>
      <label class="rd-feld"><span>Name</span><input name="name" autocomplete="name" required></label>
      <label class="rd-feld"><span>Telefon</span><input name="telefon" type="tel" autocomplete="tel" required></label>
      <label class="rd-feld"><span>E-Mail <em>(optional)</em></span><input name="email" type="email" autocomplete="email"></label>
      <p class="rd-hinweis">Mit dem Absenden meldet sich Noah bei dir wegen deines Umkreises. Deine Angaben nutzen wir nur dafür, mehr in der <a href="/datenschutz/">Datenschutzerklärung</a>.</p>
      <p class="rd-fehler" data-fehler-kontakt hidden>Bitte Name und Telefon ausfüllen.</p>
      <button type="submit" class="btn btn-ink rd-weiter">{ic('target','ic')}Abschicken</button></section>
    <section class="rd-schritt" data-schritt="10" hidden><div class="rd-danke"><span class="rd-ok">{IK['checkmark']}</span><h3>Danke, ist angekommen.</h3><p>Noah meldet sich in der Regel am selben oder nächsten Werktag bei dir. Lieber gleich einen Termin wählen?</p><a class="btn btn-ink" data-cal href="{CAL_REC}" target="_blank" rel="noopener">Termin wählen <span aria-hidden="true">→</span></a></div></section>
    <button type="button" class="rd-zurueck" hidden>← Zurück</button>
  </form>
</dialog>'''

def vergleich():
    tabs = ''.join(f'<button type="button" class="vgl-tab{" an" if i == 0 else ""}" role="tab" id="vgl-t{i}" aria-controls="vgl-p{i}" aria-selected="{"true" if i == 0 else "false"}"><span class="ic" aria-hidden="true">{icn}</span><b>{t}</b><i class="lauf" aria-hidden="true"></i></button>' for i, (a, icn, t, h, k) in enumerate(VERGLEICH))
    panels = ''.join(f'''<div class="vgl-panel{" an" if i == 0 else ""}" role="tabpanel" id="vgl-p{i}" aria-labelledby="vgl-t{i}"{"" if i == 0 else " hidden"}>
      <div class="vgl-seite heute"><span class="vgl-etikett">{IK["x"]}Heute · Zufall</span>{vgl_bild(a, False)}<p>{h}</p></div>
      <div class="vgl-seite kanal"><span class="vgl-etikett">{IK["checkmark"]}Morgen · planbar</span>{vgl_bild(a, True)}<p>{k}</p></div>
    </div>''' for i, (a, icn, t, h, k) in enumerate(VERGLEICH))
    return f'''<section class="vergleich" id="vergleich">
  <div class="wrap">
    <div class="sec-kopf"><div><p class="kick k rv">Vorher und nachher</p><h2 class="d rv">Heute Zufall. <span class="em w">Morgen</span> planbar.</h2></div><p class="lead rv">Fünf Situationen aus Gesprächen mit SHK-Inhabern. Zu jeder siehst du, wie es heute nach Zufall läuft und wie es morgen mit eigenen Anzeigen planbar wird.</p></div>
    <div class="vgl-buehne rv"><div class="vgl-tabs" role="tablist" aria-label="Lagen">{tabs}</div><div class="vgl-panels">{panels}</div></div>
  </div>
</section>'''

def vergleich_tafel(zeilen_daten=None, kick='Vorher und nachher', lead='Fünf Situationen aus Gesprächen mit SHK-Inhabern. Links, wie es heute nach Zufall läuft. Rechts, wie es morgen mit eigenen Anzeigen planbar wird.', h2='Heute Zufall. <span class="em w">Morgen planbar.</span>', kopf_heute='Heute · Zufall', kopf_morgen='Morgen · planbar', farbe='k'):
    """Einfache Fassung ohne Reiter und Bilder (Noah, 14.11.2026: Inhalt gut, Darstellung „zu komplex“): alle fünf Lagen auf einen Blick, links heute, rechts morgen."""
    zeilen = ''.join(f'<div class="vgl-t rv" data-d="{i+1}"><span class="ic" aria-hidden="true">{icn}</span><b>{t}</b></div><div class="vgl-c heute rv" data-d="{i+1}">{IK["x"]}<p>{h}</p></div><div class="vgl-c kanal rv" data-d="{i+1}">{IK["checkmark"]}<p>{k}</p></div>' for i, (a, icn, t, h, k) in enumerate(zeilen_daten or VERGLEICH))
    return f'''<section class="vergleich" id="vergleich">
  <div class="wrap">
    <div class="sec-kopf"><div><p class="kick {farbe} rv">{kick}</p><h2 class="d rv">{h2}</h2></div><p class="lead rv">{lead}</p></div>
    <div class="vgl-tafel drei"><div class="vgl-h leer" aria-hidden="true"></div><div class="vgl-h heute">{kopf_heute}</div><div class="vgl-h kanal">{kopf_morgen}</div>{zeilen}</div>
  </div>
</section>'''

TICKETS_REC = [(IK['users'], 'Anlagenmechaniker SHK', '8 Jahre Erfahrung · Führerschein B · 12 km entfernt', 'qualifiziert'+IK['checkmark']), (IK['wrench'], 'Kundendiensttechniker', 'Heizung &amp; Sanitär · ab sofort · 7 km entfernt', 'qualifiziert'+IK['checkmark']), (IK['users'], 'Geselle SHK', '3 Jahre Erfahrung · wechselwillig · 20 km entfernt', 'qualifiziert'+IK['checkmark']), (IK['bath'], 'Bäderbauer', 'Komplettbäder · Führerschein BE · 15 km entfernt', 'qualifiziert'+IK['checkmark'])]
TICKETS_LEAD = [(IK['bath'], 'Komplettbad', 'EFH · Baujahr 1994 · Eigentümer · Start im Frühjahr', 'vorqualifiziert'+IK['checkmark']), (IK['flame'], 'Wärmepumpe', 'Ölheizung Bj. 2001 · 160 m² · Eigentümer', 'vorqualifiziert'+IK['checkmark']), (IK['bath'], 'Bad barrierefrei', 'Bodengleiche Dusche · Eigentumswohnung · zeitnah', 'vorqualifiziert'+IK['checkmark']), (IK['flame'], 'Heizungstausch', 'Gas raus, Wärmepumpe rein · EFH · Förderung geklärt', 'vorqualifiziert'+IK['checkmark'])]
def tickets(liste):
    return '<div class="tickets" aria-hidden="true">' + ''.join(f'<div class="ticket" style="--d:{i*.12:.2f}s"><span class="tic">{ic}</span><span><b>{t}</b><small>{s}</small></span><span class="ok">{ok}</span></div>' for i, (ic, t, s, ok) in enumerate(liste)) + '</div>'

UMKREIS = '''<svg class="umkreis" viewBox="0 0 320 320" aria-hidden="true">
  <circle class="r" cx="160" cy="160" r="60"/><circle class="r" cx="160" cy="160" r="100"/><circle class="r aktiv" cx="160" cy="160" r="140"/>
  <circle class="puls" cx="160" cy="160" r="140"/>
  <circle class="pin" cx="110" cy="120" r="5"/><circle class="pin" cx="205" cy="95" r="5"/><circle class="pin" cx="240" cy="180" r="5"/><circle class="pin" cx="120" cy="230" r="5"/><circle class="pin" cx="190" cy="250" r="5"/><circle class="pin" cx="70" cy="170" r="5"/>
  <circle class="haus" cx="160" cy="160" r="9"/>
</svg>'''

# Fünf-Schritte-Bento je Leistung (Entwurf 14.11.2026): 'mix' = Startseite (beide Leistungen), 'rec' nur Monteure, 'lead' nur Aufträge
SYSTEM_TEXT = {
    'mix': dict(h2='Ein eigener Kanal. <span class="em w">Deine</span> Anfragen, <span class="em w">deine</span> Bewerber.',
                bild1=('/assets/fotos/stimpfle-team-wagen.jpg', 'Drei Monteure von Stimpfle Sanitär- und Heizungstechnik vor dem Firmenwagen — Shooting für die Kampagne', '50% 35%'),
                t1='Anzeigen mit Fotos aus deinem Betrieb', p1='„Wir suchen dich" mit Stockfoto wird gesehen und ignoriert. Deine Leute, dein Lager, dein Firmenwagen erkennt man im Umkreis. Für das Shooting kommen wir zu dir.',
                p2='Läuft auf deinen Namen, bespielt nur deinen Umkreis. Jede Anfrage gehört dir allein, nicht vier Wettbewerbern gleichzeitig.',
                phones=('erwin-schmidt-jobs-full', 'senftleben-jobs-full', 'senftleben-leadgen-full'),
                t3='Filterfragen vor jeder Bewerbung und Anfrage', p3='Bewerbung in 60 Sekunden, ohne Lebenslauf: Gewerk, Erfahrung, Führerschein. Bei Aufträgen Objekt, Baujahr, Eigentum, Zeitrahmen. Wer nicht passt, hört vorher auf.',
                p4='Mit Kontaktdaten und vorgeprüft, im Postfach. Die ersten oft schon 24 Stunden nach dem Start. Du rufst zurück, wen du sehen willst.',
                t5='Wir sehen, was jede Anfrage kostet', p5='Was funktioniert, bekommt mehr Budget. Auf Wunsch gedrosselt auf ein, zwei Aufträge im Monat.'),
    'rec': dict(h2='Ein eigener Kanal. <span class="em k">Deine</span> Bewerber.',
                bild1=('/assets/fotos/stimpfle-team-wagen.jpg', 'Drei Monteure von Stimpfle Sanitär- und Heizungstechnik vor dem Firmenwagen — Shooting für die Kampagne', '50% 35%'),
                t1='Anzeigen mit Fotos aus deinem Betrieb', p1='„Wir suchen dich" mit Stockfoto wird gesehen und ignoriert. Deine Leute, dein Lager, dein Firmenwagen erkennt man im Umkreis. Für das Shooting kommen wir zu dir.',
                p2='Die Anzeigen laufen auf deinen Namen und nur in deinem Umkreis. Dort sehen sie die Monteure, die gerade nicht suchen.',
                phones=('erwin-schmidt-jobs-full', 'senftleben-jobs-full', 'irlbacher-jobs-full'),
                t3='Filterfragen vor jeder Bewerbung', p3='Bewerbung in 60 Sekunden, ohne Lebenslauf. Vorher fragen wir Gewerk und Erfahrung ab, dazu den Führerschein. Wer nicht passt, hört vorher auf.',
                p4='Mit Kontaktdaten und vorgeprüft, im Postfach. Die ersten oft schon 24 Stunden nach dem Start. Du rufst zurück, wen du sehen willst.',
                t5='Wir sehen, was jede Bewerbung kostet', p5='Was funktioniert, bekommt mehr Budget.'),
    'lead': dict(h2='Ein eigener Kanal. <span class="em w">Deine</span> Anfragen.',
                bild1=('/assets/fotos/sussmann-team-wagen-duo.jpg', 'Patrick und Mirjana Wähnl mit ihren Monteuren an den Firmenwagen der Erich Sussmann GmbH', '74% 30%'),
                t1='Anzeigen mit dir und deinem Team', p1='Bei Senftleben stand der Inhaber selbst vor der Kamera, bei Sussmann Patrick und Mirjana. Für das Shooting kommen wir zu dir.',
                p2='Läuft auf deinen Namen, bespielt nur deinen Umkreis. Jede Anfrage gehört dir allein, nicht vier Wettbewerbern gleichzeitig.',
                phones=('senftleben-leadgen-full', 'sussmann-leadgen-hero', 'fischer-leadgen-full'),
                t3='Filterfragen vor jeder Anfrage', p3='Vor der Anfrage fragen wir Objekt und Baujahr ab, dazu Eigentum und Zeitrahmen. Wer nicht passt, hört vorher auf.',
                p4='Mit Kontaktdaten und vorgeprüft, im Postfach. Eine Anfrage ohne Adresse und Rückrufnummer zählt bei uns nicht als Anfrage. Du rufst zurück, wen du sehen willst.',
                t5='Wir sehen, was jede Anfrage kostet', p5='Was funktioniert, bekommt mehr Budget. Auf Wunsch gedrosselt auf ein, zwei Aufträge im Monat.'),
}

def system(mixed=True, kurz=False, kick='So wird es planbar', lead='Eigene Anzeigen auf Facebook und Instagram, die nur für deinen Betrieb laufen: Das ist dein Kanal. So läuft er, in fünf Schritten.', art='mix', farbe='w'):
    t = SYSTEM_TEXT[art]
    tk = {'rec': TICKETS_REC, 'lead': TICKETS_LEAD}.get(art) or (TICKETS_REC[:2] + TICKETS_LEAD[:2] if mixed else TICKETS_REC)
    if kurz: tk = [TICKETS_REC[0], TICKETS_LEAD[0]]   # Startseite: zwei statt vier Tickets, die Sektion war 1.700 px hoch (Noah, 14.11.2026: „nicht so riesig“)
    b_src, b_alt, b_pos = t['bild1']
    mini = ''.join(f'<div class="mini-phone" style="--off:{o}"><img src="/assets/funnels/{f}.jpg" alt="" loading="lazy"></div>' for f, o in zip(t['phones'], ('0%', '31%', '62%')))
    return f'''<section class="system" id="system">
  <div class="wrap">
    <div class="sec-kopf"><div><p class="kick {farbe} rv">{kick}</p><h2 class="d rv">{t['h2']}</h2></div><p class="lead rv">{lead}</p></div>
    <div class="bento">
      <article class="zelle z-a hoch rv"><div class="bild"><img src="{b_src}" alt="{b_alt}" loading="lazy" width="1600" height="1067" style="object-position:{b_pos}"></div><span class="nr">01</span><h3>{t['t1']}</h3><p>{t['p1']}</p></article>
      <article class="zelle z-b hoch rv" data-d="1">{UMKREIS}<span class="nr">02</span><h3>Nur in deinem Einzugsgebiet</h3><p>{t['p2']}</p></article>
      <article class="zelle z-c mit-panels rv" data-d="2"><div class="mini-phones" aria-hidden="true">{mini}</div><span class="nr">03</span><h3>{t['t3']}</h3><p>{t['p3']}</p></article>
      <article class="zelle z-d mit-tickets rv" data-d="3">{tickets(tk)}<span class="nr">04</span><h3>So kommt es bei dir an</h3><p>{t['p4']}</p></article>
      <article class="zelle z-e rv" data-d="4"><div class="bild"><img src="/assets/fotos/shk-02.jpg" alt="Inhaber und Mitarbeiter am Laptop" loading="lazy" width="1100" height="732" style="object-position:50% 30%"></div><span class="nr">05</span><h3>{t['t5']}</h3><p>{t['p5']}</p></article>
    </div>
  </div>
</section>'''

def hebel():
    return f'''<section class="hebel" id="hebel">
  <div class="wrap">
    <div class="sec-kopf mitte"><p class="kick rv">Womit du startest</p><h2 class="d rv">Was fehlt dir gerade: <span class="em k">Monteure</span> oder <span class="em w">Aufträge</span>?</h2></div>
    <div class="hebel-grid">
      <a class="hebel-karte rv" href="{u('/monteure/')}"><div class="txt"><span class="chip">{ic('users')}Hebel 1 · Monteure</span><h3>Mitarbeitergewinnung für SHK-Monteure.</h3><ul><li>{ic("checkmark")}Bewerbung in 60 Sekunden, ohne Lebenslauf</li><li>{ic("checkmark")}Vorqualifiziert: Gewerk, Erfahrung, Führerschein</li><li>{ic("checkmark")}Dein Betrieb als Marke, mit Fotos aus deinem Betrieb</li></ul><span class="btn btn-white">Monteure finden <span aria-hidden="true">→</span></span></div><div class="bild"><img src="/assets/fotos/klass-hebel-monteure.jpg" alt="Monteur von Heizung Sanitär Klaß am Firmenwagen" loading="lazy" width="1920" height="1277" style="object-position:62% 40%"></div></a>
      <a class="hebel-karte w rv" data-d="1" href="{u('/auftraege/')}"><div class="txt"><span class="chip">{ic('bath')}Hebel 2 · Aufträge</span><h3>Auftrags-Funnel für Bad &amp; Wärmepumpe.</h3><ul><li>{ic("checkmark")}Exklusiv für deinen Betrieb</li><li>{ic("checkmark")}Vorqualifiziert: Objekt, Baujahr, Eigentum, Zeitrahmen</li><li>{ic("checkmark")}Regelbar, auf Wunsch nur 1–2 Aufträge im Monat</li></ul><span class="btn btn-white">Aufträge gewinnen <span aria-hidden="true">→</span></span></div><div class="bild"><img src="/assets/fotos/klass-hebel-auftraege.jpg" alt="Planung vor Ort mit dem Team von Heizung Sanitär Klaß" loading="lazy" width="1920" height="1280" style="object-position:45% 35%"></div></a>
    </div>
  </div>
</section>'''

ESS_LOGO = '/assets/logos-box/erwin-schmidt.png'
SEN_LOGO = '/assets/logos-box/senftleben.png'
SUS_LOGO = '/assets/logos-box/sussmann.png'
STI_LOGO = '/assets/logos-box/stimpfle.png'
FIS_LOGO = '/assets/logos-box/fischer.png'

ICON = {'Projekte im Angebot': IK['pin'], 'Größtes Angebot, ca.': IK['clock'], 'Umkreis': IK['pin'], 'mit Erfahrung im Fach': IK['wrench'], 'Stelle: Anlagenmechaniker': IK['hardhat'], 'Erster Auftrag nach gut 2 Wochen': IK['euro'], 'Bewerbungen': IK['inbox'], 'Stelle besetzt': IK['check'], 'Wochen Laufzeit': IK['clock'], 'Aufrufe im Umkreis': IK['eye'], 'Bad-Anfragen': IK['bath'], 'Vor-Ort-Termine': IK['pin'], 'Erster Auftrag': IK['euro'], 'Tage Kampagne': IK['clock'], 'Tage Laufzeit': IK['clock'], 'Tage bis dahin': IK['clock'], 'Stelle: Lohn &amp; Buchhaltung': IK['check'], 'Aufrufe im 25-km-Umkreis': IK['eye'], 'Bad-Anfragen über den Funnel': IK['bath'], 'Vor-Ort-Termine in 2 Monaten': IK['pin'], 'Wochen Kampagnen-Laufzeit': IK['clock'], 'Stelle besetzt: Anlagenmechaniker SHK': IK['check'], 'Auftrag: Teilsanierung Bad': IK['euro'], 'Bad-Anfragen in 2 Monaten': IK['bath'], 'Bad-Anfragen in 2 Wochen': IK['bath'], 'Aufrufe im 25-km-Umkreis ': IK['eye']}
def zahl_html(b, s, k):
    ic = ICON.get(s, '')
    zi = f'<span class="zi" aria-hidden="true">{ic}</span>' if ic else ''
    return f'<div class="zahl {k}">{zi}<b>{b}</b><small>{s}</small></div>'

def fall_karte(logo, name, ort, chip, chipk, poster, video, dauer, zitat, zahlen, zeit, d=0, alt='', pos=None):
    pos = pos or ('8%' if 'senftleben-testimonial' in poster else '50%')
    z = ''.join(zahl_html(b, s, chipk) for b, s in zahlen)
    return f'''<article class="fall-karte rv" data-d="{d}">
  <div class="vid"><video preload="none" poster="{poster}" playsinline style="object-position:{pos if ' ' in pos else '50% ' + pos}"><source src="{video}" type="video/mp4">Dein Browser kann dieses Video nicht abspielen.</video><button class="play" type="button" aria-label="Video ansehen"><span>{ic("play","voll")} Video ansehen · {dauer}</span></button></div>
  <div class="txt">
    <span class="chip {chipk}"><i aria-hidden="true"></i>{chip}</span>
    <p class="erg">{zitat}</p>
    <div class="betrieb"><span class="lg"><img src="{logo}" alt="{html.escape(html.unescape(name))}"></span><span><b>{name}</b></span></div>
    <div class="zahlen">{z}</div>
  </div>
</article>'''


KAL_SEN = [1,3,4,7,9,12,13,16,18,19,22,24,25,28,30,31,34,36,37,40,41]  # 21 von 42 Werktagen (Juli + August)
def kaskade(variante='senftleben', kick_neu=None):
    if variante == 'senftleben':
        kick, h2, lead, k = 'Ein Betrieb, 42 Werktage', 'Jeder zweite Werktag <span class="em w">brachte eine Bad-Anfrage.</span>', 'Senftleben Haustechnik in Ehingen, Juli und August. Anzeigen im 25-Kilometer-Umkreis, Anfragen aus dem Werbekonto, Termine aus dem CRM.', 'w'
        stufen = [(100, '125000', '', '125.000', 'Mal im Umkreis ausgespielt', 'Anzeigen auf Instagram und Facebook, 25 Kilometer um den Betrieb.', '2 Monate'),
                  (46, '21', '', '21', 'Bad-Anfragen kamen an', 'Nach vier Filterfragen: Projektart, Zeitrahmen, Größe, Kontakt. Wer nicht passt, hört vorher auf.', '2 Monate'),
                  (24, '10', '+', '10+', 'Vor-Ort-Termine daraus', 'Benjamin Senftleben stand bei mehr als zehn dieser Anfragen im Bad.', '2 Monate')]
        tage, an, marke, kal_text, vorher = 42, KAL_SEN, 'Juli &amp; August', 'von 42 Werktagen brachten eine Anfrage, jeder zweite', 'Empfehlung, Stammkunden, Zufall'
        fuss = 'Eine Anfrage wurde abgesagt, weil sie über eine halbe Stunde entfernt lag.'
    else:
        kick, h2, lead, k = 'Ein Betrieb, 20 Werktage', 'An jedem Werktag <span class="em k">mindestens eine Bewerbung.</span>', 'Erwin Schmidt &amp; Sohn in Sindelfingen, vier Wochen Kampagne für einen Anlagenmechaniker im Kundendienst. Bewerbungen aus dem Funnel, Einstellung vom Betrieb bestätigt.', 'k'
        stufen = [(100, '25', '', '25', 'Bewerbungen kamen an', 'Über den Funnel, ohne Lebenslauf, mit Kontaktdaten und Antworten auf die Filterfragen.', '4 Wochen'),
                  (8, '1', '', '1', 'Stelle besetzt', 'Ein Anlagenmechaniker SHK, eingestellt aus diesen Bewerbungen.', '4 Wochen')]
        tage, an, marke, kal_text, vorher = 20, list(range(20)), '4 Wochen', 'Werktage, an jedem kam mindestens eine Bewerbung', 'Aufkleber am Firmenwagen, Stelle auf der eigenen Seite'
        fuss = 'Eine zweite Einstellung kam über einen anderen Weg und zählt hier nicht.'
    kick = kick_neu or kick
    st = ''.join(f'<li class="k-stufe rv" data-d="{i}" style="--b:{b}"><span class="k-zahl nr" data-zahl="{z}" data-nach="{n}">{t}</span><span class="k-text"><b>{tt}</b><small>{sm}</small></span><span class="k-zeit">{zt}</span><i class="k-balken"></i></li>' for i, (b, z, n, t, tt, sm, zt) in enumerate(stufen))
    raster = ''.join(f'<i class="an" data-rang="{an.index(i)}"></i>' if i in an else '<i></i>' for i in range(tage))
    return f'''<section class="sec kaskade-sek" id="kaskade"><div class="wrap">
    <div class="sec-kopf"><div><p class="kick {k} rv">{kick}</p><h2 class="d rv">{h2}</h2></div><p class="lead rv">{lead}</p></div>
    <div class="kal-tafel {k} rv" data-kalender data-treffer="{len(an)}"><div class="kal-kopf"><div><span class="kal-nr">0</span><small>{kal_text}</small></div><span class="kal-marke">{marke}</span></div><div class="kal-raster n{tage}" aria-hidden="true">{raster}</div><div class="kal-fuss"><span><b>Vorher</b> {vorher}</span><span class="kal-stand">Scroll weiter, dann füllen sich die Tage</span></div></div>
    <p class="fussnote rv">{fuss}</p>
  </div></section>'''

def fallstudien_teaser():
    # Sechs Fallstudien, 3 + 3 (seit 05.12.2026 mit Fischer; vorher 3 oben + 2 unten, Noah 14.11.2026), Bilder aus den Shootings statt Video-Standbild
    return f'''<section class="fall" id="fallstudien">
  <div class="wrap">
    <div class="sec-kopf"><div><p class="kick rv">Fallstudien</p><h2 class="d rv">Aktuelle Ergebnisse <span class="em w">unserer Kunden.</span></h2></div><figure class="kopf-zitat rv"><blockquote>„Dass so schnell so viele Anfragen kommen, hätte ich nicht gedacht.“</blockquote><figcaption>Benjamin Senftleben · Senftleben Haustechnik</figcaption></figure></div>
    <div class="fall-grid drei">
      {fall_karte(ESS_LOGO, 'Erwin Schmidt &amp; Sohn', 'Sindelfingen · SHK-Familienbetrieb in 3. Generation', 'Mitarbeiter', '', '/assets/fotos/erwin-schmidt-team-wagen.jpg', '/assets/testimonial/ess-testimonial.mp4', '2:20', '25 Bewerbungen in 4&nbsp;Wochen, 1&nbsp;Anlagenmechaniker eingestellt.', [('25', 'Bewerbungen'), ('1', 'Stelle besetzt'), ('4', 'Wochen Laufzeit')], 'Florian Schmidt, Geschäftsführer · Zahlen aus den ersten 4 Wochen', pos='50% 30%')}
      {sussmann_karte(1)}
      {fall_karte(SEN_LOGO, 'Senftleben Haustechnik', 'Ehingen (Donau) · Badsanierung in 3. Generation', 'Aufträge', 'w', '/assets/fotos/senftleben-benjamin-buero-team.jpg', '/assets/testimonial/senftleben-testimonial.mp4', '1:59', '21 Bad-Anfragen, fünfstelliges Auftragsvolumen abgeschlossen.', [('21', 'Bad-Anfragen'), ('10<span class="plus">+</span>', 'Vor-Ort-Termine'), ('125.000', 'Aufrufe im Umkreis')], 'Benjamin Senftleben, Inhaber · Zahlen aus den ersten 2 Monaten', 2, pos='50% 30%')}
      {stimpfle_karte(3)}
      {senftleben_recruiting_karte(4)}
      {fischer_karte(5)}
    </div>
  </div>
</section>'''

# Schalter Sussmann-Kundenfilm (Interview Patrick Wähnl). Noah, 26.11.2026: „nimm nochmal ganz kurz das video von patrick … runter,
# einfach solang ich dir sage, nimms wieder mit rein“ — True = Film wieder überall drin (Karte, große Fallstudie, Regionsseiten).
SUSSMANN_FILM = True

def fall_gross(logo, name, rolle, betrieb, poster, video, dauer, zitat, absatz, zahlen, chipk, aria, pos='50% 40%', anker=''):
    if 'sussmann-testimonial' in video and not SUSSMANN_FILM:
        video = ''
    z = ''.join(zahl_html(b, s, chipk) for b, s in zahlen)
    if not video:   # Fallstudie ohne Inhaber-Video: scharfes Foto aus dem Shooting (Noah, 27.09.2026)
        return f'''<article class="fall-gross rv"{f' id="{anker}"' if anker else ''}>
  <div class="vid bild-nur"><img src="{poster}" alt="{aria}" loading="lazy" width="1600" height="1067" style="object-position:{pos}"></div>
  <div class="txt">
    <div><blockquote>{zitat}</blockquote><p style="margin-top:18px">{absatz}</p></div>
    <div class="zahlen">{z}</div>
    <div class="person"><img src="{logo}" alt="{html.escape(betrieb)}"><span><b>{name}</b>{rolle}</span></div>
  </div>
</article>'''
    return f'''<article class="fall-gross rv"{f' id="{anker}"' if anker else ''}>
  <div class="vid{' beide' if 'ess-' in poster else ''}{' ganz' if 'sussmann-testimonial' in video else ''}"><video preload="none" poster="{poster}" playsinline aria-label="{aria}" style="object-position:{'50% 8%' if 'senftleben' in poster else ('52% 50%' if 'ess-' in poster else (pos if anker else '50% 50%'))}"><source src="{video}" type="video/mp4">Dein Browser kann dieses Video nicht abspielen.</video><button class="play" type="button" aria-label="Video ansehen"><span>{ic("play","voll")} Video ansehen · {dauer}</span></button></div>
  <div class="txt">
    <div><blockquote>{zitat}</blockquote><p style="margin-top:18px">{absatz}</p></div>
    <div class="zahlen">{z}</div>
    <div class="person"><img src="{logo}" alt="{html.escape(betrieb)}"><span><b>{name}</b>{rolle}</span></div>
  </div>
</article>'''

FALL_ESS = lambda: fall_gross(ESS_LOGO, 'Florian Schmidt', 'Geschäftsführer, Erwin Schmidt &amp; Sohn GmbH, Sindelfingen', 'Erwin Schmidt & Sohn', '/assets/testimonial/ess-testimonial-poster.jpg', '/assets/testimonial/ess-testimonial.mp4', '2:20', '„Wir haben nur nicht gedacht, dass es so viele sind. Weil man ja auch weiß, dass Fachpersonal einfach ein Mangel ist.“', 'Erwin Schmidt &amp; Sohn in Sindelfingen, SHK-Familienbetrieb in dritter Generation, suchte einen Anlagenmechaniker für den Kundendienst. Probiert war schon einiges: Aufkleber mit QR-Code auf den Firmenwagen, die Stelle auf der eigenen Webseite. Gebracht hat das wenig. Dann liefen 4 Wochen lang Anzeigen im Umkreis, mit Fotos aus dem Betrieb und Filterfragen vor der Bewerbung.', [('25', 'Bewerbungen'), ('4', 'Wochen Kampagnen-Laufzeit'), ('1', 'Stelle besetzt: Anlagenmechaniker SHK')], '', 'Fallstudie Erwin Schmidt & Sohn: 25 Bewerbungen in 4 Wochen')
FALL_SEN = lambda: fall_gross(SEN_LOGO, 'Benjamin Senftleben', 'Inhaber, Senftleben Haustechnik, Ehingen', 'Senftleben Haustechnik', '/assets/testimonial/senftleben-testimonial-poster.jpg', '/assets/testimonial/senftleben-testimonial.mp4', '1:59', '„Aber dass jetzt dann relativ schnell dann doch so viele Anfragen kommen, hätte ich jetzt nicht gedacht.“', '„Aufträge haben wir jetzt aktuell genügend“, sagt Benjamin Senftleben. Sein Meisterbetrieb in Ehingen, dritte Generation, ist ausgelastet. Trotzdem laufen seit Juli Anzeigen für Badsanierung im Umkreis von 25 km, mit ihm selbst vor der Kamera und Filterfragen vor der Anfrage. Werbung macht man nicht nur, wenn es gut läuft. Das hat er schon in der Schule gelernt.', [('125.000', 'Aufrufe im 25-km-Umkreis'), ('21', 'Bad-Anfragen über den Funnel'), ('10<span class="plus">+</span>', 'Vor-Ort-Termine in 2 Monaten')], 'w', 'Fallstudie Senftleben Haustechnik: 21 Bad-Anfragen in 2 Monaten')

FALL_SUS = lambda: fall_gross(SUS_LOGO, 'Patrick Wähnl', 'Geschäftsführer, Erich Sussmann GmbH, Kirchheim bei München', 'Erich Sussmann GmbH', '/assets/fotos/sussmann-wagen-nebeneinander.jpg', '/assets/testimonial/sussmann-testimonial.mp4', '2:57', '„Ich habe gedacht, ja gut, es werden wahrscheinlich schon so 10, 15 Anfragen sein, aber was es dann tatsächlich war, war ja dann viel, viel mehr.“', 'Erich Sussmann ist Meisterbetrieb für Heizung, Sanitär und Klima in Kirchheim bei München. Von Anfang September bis Anfang November liefen Anzeigen für Badsanierung im Umkreis von 30 km, mit Patrick und Mirjana vor der Kamera und Filterfragen vor jeder Anfrage. „Am Anfang war es extrem“, sagt Patrick über die ersten Tage. Nach gut zwei Wochen kam der erste Auftrag. Die Wartezeit auf einen Termin liegt inzwischen bei fast drei Wochen.', [('39', 'Bad-Anfragen in 2 Monaten'), ('14', 'Vor-Ort-Termine'), ('12.000&nbsp;€', 'Erster Auftrag nach gut 2 Wochen')], 'w', 'Patrick und Mirjana Wähnl am Empfang der Erich Sussmann GmbH', '40% 35%', anker='fallstudie-sussmann')
FALL_STI = lambda: fall_gross(STI_LOGO, 'Yannick Stimpfle', 'Inhaber, Stimpfle Sanitär- und Heizungstechnik, Stadtbergen', 'Stimpfle Sanitär & Heizung', '/assets/fotos/stimpfle-team-werkstatt.jpg', '/assets/testimonial/stimpfle-testimonial.mp4', '2:03', '„Seit wir es geschaltet haben, ist die Auftragslage deutlich hochgegangen, von Leuten, die ich auch noch nie gekannt habe.“', 'Stimpfle Sanitär- und Heizungstechnik in Stadtbergen bei Augsburg. Bis dahin lief viel über Hausverwaltungen. Seit Ende Oktober laufen Anzeigen für Badsanierung im Umkreis, mit Yannick selbst vor der Kamera. „Sie haben mich halt in Instagram gesehen, haben sich die Webseite angeschaut und haben das gut gefunden“, sagt Yannick über die neuen Kunden.', [('27', 'Bad-Anfragen in 7 Wochen'), ('8', 'Vor-Ort-Termine'), ('31.000&nbsp;€', 'Größtes Angebot, ca.')], 'w', 'Yannick Stimpfle mit zwei Monteuren in der Werkstatt in Stadtbergen', '50% 25%', anker='fallstudie-stimpfle')
FALL_SEN_REC = lambda: fall_gross(SEN_LOGO, 'Benjamin Senftleben', 'Inhaber, Senftleben Haustechnik, Ehingen', 'Senftleben Haustechnik', '/assets/fotos/senftleben-team-2026.jpg', '', '', '„21 Bewerbungen in 18 Tagen, diesmal fürs Büro.“', 'Nach dem Auftrags-Funnel ging Senftleben Haustechnik denselben Weg für eine Stelle in Lohn- und Buchhaltung: Anzeigen im Umkreis, mit dem eigenen Team im Bild, Bewerbung in 60 Sekunden ohne Lebenslauf. Nach 18 Tagen lagen 21 Bewerbungen vor, die Stelle ist besetzt.', [('21', 'Bewerbungen'), ('18', 'Tage Kampagne'), ('1', 'Stelle: Lohn &amp; Buchhaltung')], 'k', 'Das Team von Senftleben Haustechnik im Lager', '50% 40%')

KLASS_LOGO = '/assets/logos-box/klass.png'
# Zahlen aus der „Bewerbertabelle Klaß Heizungsbauer“ im Drive (Kunden → Klaß GmbH): 35 Bewerbungen ohne Testeintrag,
# 16 mit „Ja“ bei Vorerfahrung Heizungsbau/Anlagenmechanik/Elektrik (Noah, 28.09.2026: „beim Recruiting mit draufnehmen“)
FALL_KLASS = lambda: fall_gross(KLASS_LOGO, 'Heizung-Sanitär Klaß GmbH', 'Türkenfeld · Monteure 2024', 'Heizung-Sanitär Klaß', '/assets/fotos/klass-werkbank.jpg', '', '', '35 Bewerbungen für einen Heizungsbauer.', 'Heizung-Sanitär Klaß in Türkenfeld suchte einen Anlagenmechaniker für Sanitär-, Heizungs- und Klimatechnik, als Obermonteur mit Bauleitung. Fotografiert haben wir im Betrieb, mit dem eigenen Team. Die Anzeigen liefen im Umkreis und zeigten, was der Betrieb bietet: eigene Projekte, festes Team, 4-Tage-Woche. Vor der Bewerbung stand eine Frage: Hast du schon im Heizungsbau, in der Anlagenmechanik oder Elektrik gearbeitet?', [('35', 'Bewerbungen'), ('16', 'mit Erfahrung im Fach'), ('SHK', 'Stelle: Anlagenmechaniker')], 'k', 'Zwei Monteure von Heizung-Sanitär Klaß am Firmenwagen', '50% 30%')

def senftleben_recruiting_karte(d=1):
    # Gleicher Aufbau wie die Nachbarkarten (Foto statt Video wie Sussmann), Zahlen mit Icon (Noah, 24.10.2026)
    return f'''<article class="fall-karte rv" data-d="{d}">
  <div class="vid"><img src="/assets/fotos/senftleben-team-2026.jpg" alt="Das Team von Senftleben Haustechnik im Lager" loading="lazy" width="1600" height="1067" style="object-position:50% 40%"></div>
  <div class="txt">
    <span class="chip"><i aria-hidden="true"></i>Mitarbeiter</span>
    <p class="erg">21 Bewerbungen in 18&nbsp;Tagen, 1&nbsp;Stelle im Büro besetzt.</p>
    <div class="betrieb"><span class="lg"><img src="{SEN_LOGO}" alt="Senftleben Haustechnik"></span><span><b>Senftleben Haustechnik</b></span></div>
    <div class="zahlen">{zahl_html('21', 'Bewerbungen', '')}{zahl_html('1', 'Stelle besetzt', '')}{zahl_html('18', 'Tage Laufzeit', '')}</div>
  </div>
</article>'''

def sussmann_karte(d=1):
    # Seit 25.11.2026 mit Kundenfilm (Interview Patrick Wähnl, 24.11.2026) statt Foto + Link
    if not SUSSMANN_FILM:   # Film vorübergehend raus (26.11.2026): Foto wie vor dem Film, Zahlen aktuell
        return f'''<article class="fall-karte rv" data-d="{d}">
  <div class="vid"><img src="/assets/fotos/sussmann-team-wagen-duo.jpg" alt="Patrick und Mirjana Wähnl mit ihren Monteuren an den Firmenwagen der Erich Sussmann GmbH" loading="lazy" width="1600" height="1067" style="object-position:74% 30%"></div>
  <div class="txt">
    <span class="chip w"><i aria-hidden="true"></i>Aufträge</span>
    <p class="erg">Erster Auftrag über 12.000&nbsp;€ nach gut 2&nbsp;Wochen unterschrieben.</p>
    <div class="betrieb"><span class="lg"><img src="{SUS_LOGO}" alt="Sussmann GmbH"></span><span><b>Sussmann GmbH</b></span></div>
    <div class="zahlen">{zahl_html('39', 'Bad-Anfragen', 'w')}{zahl_html('14', 'Vor-Ort-Termine', 'w')}{zahl_html('12.000&nbsp;€', 'Erster Auftrag', 'w')}</div>
  </div>
</article>'''
    return fall_karte(SUS_LOGO, 'Sussmann GmbH', 'Kirchheim bei München · Badsanierung', 'Aufträge', 'w', '/assets/fotos/sussmann-team-wagen-duo.jpg', '/assets/testimonial/sussmann-testimonial.mp4', '2:57', 'Erster Auftrag über 12.000&nbsp;€ nach gut 2&nbsp;Wochen unterschrieben.', [('39', 'Bad-Anfragen'), ('14', 'Vor-Ort-Termine'), ('12.000&nbsp;€', 'Erster Auftrag')], 'Patrick Wähnl, Geschäftsführer', d, pos='74% 30%')

def stimpfle_karte(d=2):
    # Seit 19.12.2026 mit Kundenfilm (Interview Yannick Stimpfle 18.12.2026, Fassung 18, Codex APPROVED; Noah, 19.12.: „nimm die überall mit rein“)
    # Zahlen Perspective 18.12.2026: 27 Anfragen, 8 Vor-Ort-Termine (6 Termin + 2 Angebot); Yannick: erste Aufträge über die Sichtbarkeit (Interview 18.12.)
    return fall_karte(STI_LOGO, 'Stimpfle Sanitär &amp; Heizung', 'Stadtbergen · Badsanierung', 'Aufträge', 'w', '/assets/fotos/stimpfle-team-werkstatt.jpg', '/assets/testimonial/stimpfle-testimonial.mp4', '2:03', '27 Bad-Anfragen in 7&nbsp;Wochen, erste Aufträge gewonnen.', [('27', 'Bad-Anfragen'), ('8', 'Vor-Ort-Termine'), ('31.000&nbsp;€', 'Größtes Angebot, ca.')], 'Yannick Stimpfle, Inhaber', d, pos='50% 25%')

def fischer_karte(d=5):
    # Stand 17.12.2026 aus Perspective: 8 Anfragen 29.11.–14.12.
    # Kampagne seit 29.11.2026, Meta zählte 5 Anfragen in den ersten 4 Tagen, davon 1 Testanfrage (04.12.2026); Anzeigen nur fürs Bad, 30 km Umkreis
    # Noah, 05.12.2026: „mach btw auch fischer da rein bei den testimonials“
    return f'''<article class="fall-karte rv" data-d="{d}">
  <div class="vid"><img src="/assets/fotos/fischer-team-wagen.jpg" alt="Das Team der Fischer GmbH vor den Firmenwagen in Chemnitz" loading="lazy" width="1600" height="1062" style="object-position:56% 42%"></div>
  <div class="txt">
    <span class="chip w"><i aria-hidden="true"></i>Aufträge</span>
    <p class="erg">8 Bad-Anfragen in 2&nbsp;Wochen, die ersten 4 nach 4&nbsp;Tagen.</p>
    <div class="betrieb"><span class="lg"><img src="{FIS_LOGO}" alt="FISCHER Bad Heizung Solar"></span><span><b>FISCHER Bad Heizung Solar</b></span></div>
    <div class="zahlen">{zahl_html('8', 'Bad-Anfragen', 'w')}{zahl_html('2', 'Wochen Laufzeit', 'w')}{zahl_html('30&nbsp;km', 'Umkreis', 'w')}</div>
  </div>
</article>'''

REELS = [('patrick-reel', 'Patrick'), ('josef', 'Josef'), ('mirjana-hook', 'Mirjana'), ('meike-solo', 'Meike'), ('benjamin-schirm', 'Benjamin')]
def reels():
    r = ''.join(f'<figure class="reel rv" data-d="{i+1}"><video muted loop playsinline preload="none" data-quelle="/assets/reels/{f}.mp4" data-standbild="/assets/reels/{f}-standbild.webp" aria-label="Ausschnitt aus einer Kampagne"></video><figcaption>{n}</figcaption></figure>' for i, (f, n) in enumerate(REELS))
    return f'''<section class="reels" id="reels">
  <div class="wrap">
    <div class="sec-kopf"><div><p class="kick rv">Aus der Praxis</p><h2 class="d rv">Direkt im Betrieb <span class="em w">gedreht.</span></h2></div><p class="lead rv">Inhaber und Monteure unserer Kunden vor der Kamera. Genau so laufen die Anzeigen im Feed.</p></div>
    <div class="reel-reihe">{r}</div>
  </div>
</section>'''

STIMMEN = [
    ('Franz Gallenberger', 'Sanitär · Heizung · Klimatechnik', '„(…) Vom ersten Kontakt bis zur Umsetzung hat wirklich alles wunderbar funktioniert. (…) Das Ergebnis hat unsere Erwartungen (…) sogar übertroffen. (…)“'),
    ('Benjamin Senftleben', 'Senftleben Haustechnik, Ehingen', '„(…) Wir sind sehr zufrieden! Auch der Kontakt mit Noah ist immer freundlich. (…)“'),
    ('Lanzinger GmbH', 'Sanitär · Heizung · Klimatechnik', '„(…) Alle gewünschten Details wurden super umgesetzt. Vielen Dank für die einwandfreie Zusammenarbeit, gerne wieder.“'),
    ('Andrea Süßmeier', 'Süßmeier Heizungstechnik · SHK', '„Zusammenarbeit mit Hr. Seelau der HandwerksManufaktur ist nur zu empfehlen! Immer angenehm mit ihm zu schreiben oder zu telefonieren. (…)“'),
    ('Hannes Schmidt GmbH', 'Sanitär-Heizung-Klima', '„(…) verlief die Umsetzung reibungslos und zu unserer vollen Zufriedenheit. (…) Wir können die Zusammenarbeit definitiv weiterempfehlen.“'),
]
STIMMEN_LOGO = {'Franz Gallenberger': 'gallenberger', 'Benjamin Senftleben': 'senftleben', 'Lanzinger GmbH': 'lanzinger', 'Andrea Süßmeier': 'suessmeier', 'Hannes Schmidt GmbH': 'hannes-schmidt', 'Alisa Kirchner': 'kirchner', 'Isabella Rauch': 'ressle'}
def stimmen(liste=None, h2='Wir könnten viel erzählen. <span class="em k">Betriebe erzählen es besser.</span>', kick='Stimmen aus der Branche'):
    liste = STIMMEN if liste is None else liste
    def karte(n, b, z):
        return f'<figure class="stimme"><div class="kopf"><span class="stern" aria-hidden="true">{ic("star","voll")*5}</span><span class="google-mini" aria-hidden="true">{GOOGLE_G}</span></div><blockquote>{z}</blockquote><figcaption class="wer"><span class="lg"><img src="/assets/logos-box/{STIMMEN_LOGO[n]}.png" alt="" width="336" height="120"></span><span><b>{n}</b><small>{b}</small></span></figcaption></figure>'
    reihe1 = ''.join(karte(n, b, z) for n, b, z in liste)
    still = lambda k: k.replace('<figure class="stimme">', '<figure class="stimme" aria-hidden="true">')
    return f'''<section class="stimmen" id="stimmen">
  <div class="wrap">
    <div class="sec-kopf mitte"><p class="kick rv">{kick}</p><h2 class="d rv">{h2}</h2><p class="rv"><span class="google">{GOOGLE_G}<span>5,0 <span class="stern" aria-hidden="true">{ic("star","voll")*5}</span></span><span style="font-weight:500;color:var(--sub)">{BEWERTUNGEN} Google-Bewertungen</span></span></p></div>
  </div>
  <div class="stimmen-marq rv"><div class="spur">{reihe1}{still(reihe1)}</div></div>
</section>'''

def ueber_offen(kurz=True):
    return f'''<section class="ueber offen" id="ueber-uns">
  <div class="wrap"><div class="ueber-grid rv">
    <div class="bilder nur-noah">
      <figure class="gross"><img src="/assets/fotos/noah-buero.jpg" alt="Noah Seelau am Schreibtisch" loading="lazy" width="1234" height="946" style="object-position:50% 30%"></figure>
    </div>
    <div class="txt">
      <p class="kick">Wer dahinter steht</p>
      <h2 class="d">Du beherrschst dein Handwerk. <span class="em w">Wir unseres.</span></h2>
      <p>Servus, ich bin Noah, Inhaber der HandwerksManufaktur. Dass wir nur fürs Handwerk arbeiten, kommt nicht von ungefähr.</p>
      <p>Meine drei Brüder haben alle im Handwerk gelernt. Zwei davon sind Meister. Zusätzlich haben wir in der Familie mehrere Handwerksbetriebe. Dadurch habe ich schon von klein auf täglich mitgekriegt, wie es im Handwerk wirklich zugeht.</p>
      <p>Über 150 Handwerksbetriebe vertrauen uns. Dadurch wissen wir mittlerweile ganz genau, was ein Handwerksbetrieb online braucht, damit Kunden und Bewerber bei ihm landen.</p>
      <div class="gruender"><img class="rund-bart" src="/assets/fotos/noah-gruender-rund-bart.jpg?v=659c6549" alt="Porträt Noah Seelau, Inhaber der HandwerksManufaktur" width="480" height="480" loading="lazy"><span><b>Noah Seelau</b><small>Inhaber der HandwerksManufaktur</small></span></div>
      <div class="stats hell"><div class="stat"><b>5,0<span class="stern">{ic("star","voll")}</span></b><small>Sterne aus {BEWERTUNGEN} Bewertungen</small></div><div class="stat"><b>150<span>+</span></b><small>Handwerks&shy;betriebe betreut</small></div><div class="stat"><b>8<span>+</span></b><small>Jahre Erfahrung</small></div></div>
      {'' if not kurz else f'<p style="margin-top:10px"><a class="btn btn-ink" href="{u("/ueber-uns/")}">Mehr über uns <span aria-hidden="true">→</span></a></p>'}
    </div>
  </div></div>
</section>'''

# Stand 21.12.2026: Das Live-Team (vier große Karten + Verstärkung) steht direkt in index.html #team,
# diese Liste ist nur noch Rückfall. Rollen wie live: Noah Inhaber & Branchenexperte, Philipp Kundenberatung,
# Robert Shooting & Videos, Rudolf Anzeigen & Websites (Noah, 21.12.2026).
TEAM = [('noah', 'Noah', 'Inhaber&nbsp;&amp;&nbsp;Branchenexperte', '50% 50%'),   # rundes Lächel-Porträt 03/2026 als Kreis — ganzer Kopf, und kein zweites Mal das Laptop-Foto aus „Wer dahinter steht" (Noah, 27.09.2026)
        ('robert-rund', 'Robert', 'Shooting&nbsp;&amp;&nbsp;Videos', '50% 50%'),   # Kopf mit Luft nach oben — im Original berührt das Haar den Rand (Noah, 27.09.2026)
        (None, 'Rudolf', 'Anzeigen&nbsp;&amp;&nbsp;Websites', '')]   # Noah, 27.09.2026: „mach gesicht von rudolf raus!!! und einfach n R rein … füll die kreise aus"

def team():
    """Wer wir sind — auf jeder Seite (Noah, 27.09.2026: „bau überall noch ne team sektion … nicht so detailreich")."""
    def bild(d, n, r, pos):
        if d is None:   # kein Foto: ausgefüllter Kreis mit Initiale
            return f'<figure class="initiale" aria-hidden="true"><span>{n[0]}</span></figure>'
        return f'''<figure><img src="/assets/team/{d}.jpg" alt="{n}, {r.replace('&nbsp;', ' ').replace('&amp;', '&')}" loading="lazy" width="{ {'noah': 480, 'robert-rund': 600}.get(d, 800) }" height="{ {'noah': 480, 'robert-rund': 600}.get(d, 1000) }" style="object-position:{pos}"></figure>'''
    k = ''.join(f'''<article class="person rv" data-d="{i+1}">{bild(d, n, r, pos)}<div class="txt"><h3>{n}</h3><p>{r}</p></div></article>''' for i, (d, n, r, pos) in enumerate(TEAM))
    return f'''<section class="sec team" id="team"><div class="wrap">
  <div class="sec-kopf"><div><p class="kick rv">Das Team</p><h2 class="d rv">Kleines Team. <span class="em k">Kurze Wege.</span></h2></div><p class="lead rv">Bei uns landest du nicht in einer großen Agentur. Du sprichst von Anfang bis Ende mit denselben Leuten, und jeder im Team weiß, was bei dir gerade läuft.</p></div>
  <div class="team-grid">{k}</div>
</div></section>'''

def statement(text_html, mitte=False, von='', cta='', kick='', kopf=''):
    # Wörter einzeln, damit sich der Satz beim Scrollen füllt; <em> bleibt als Akzent
    teile = re.split(r'(<em>.*?</em>)', text_html)
    out = []
    for t in teile:
        if t.startswith('<em>'):
            for w in t[4:-5].split(): out.append(f'<span class="w em">{w}</span>')
        else:
            for w in t.split(): out.append(f'<span class="w">{w}</span>')
    # Kopf des Zitierten klein unter dem Satz, damit das Zitat nicht nach Noah aussieht (Noah, 15.11.2026)
    bild = f'<img src="{kopf}" alt="" width="320" height="320" loading="lazy">' if kopf else ''
    cite = f'<cite class="rv{" mit-kopf" if kopf else ""}">{bild}<span>{von}</span></cite>' if von else ''
    knopf = f'<div class="statement-cta rv">{cta}</div>' if cta else ''
    return f'<section class="statement{" mitte" if mitte else ""}" aria-label="Leitsatz"> <div class="wrap">{f'<span class="kick stm-kick rv">{kick}</span>' if kick else ""}<p>{" ".join(out)}</p>{cite}{knopf}</div></section>'

FAQ_ALLE = [
    ('Ich habe schon eine Agentur bezahlt, und es kam nichts.', 'Das hören wir öfter. Wir haben einige Kunden, bei denen es davor mit einer anderen Agentur nicht funktioniert hat. Wir sind auf SHK-Betriebe spezialisiert und wissen deshalb ganz genau, was im Markt funktioniert und was nicht. Für jeden Betrieb arbeiten wir eine individuelle Strategie aus und garantieren Ergebnisse.'),
    ('Wie schnell kommen die ersten Bewerbungen und Anfragen?', 'Das hängt von der Stelle und vom Einzugsgebiet ab. Die ersten Bewerbungen und Anfragen kommen oft schon in den ersten Tagen, nachdem die Anzeigen laufen.'),
    ('Ich habe keine Zeit für Social Media.', 'Brauchst du auch nicht. Die meisten Betriebe haben sowieso genug zu tun. Deswegen haben wir den meisten Aufwand und du so wenig wie möglich. Wir kümmern uns um komplett alles. Du rufst nur noch die Bewerber und Kunden an, die sich bei dir melden.'),
    ('Wir haben keine 4-Tage-Woche und keinen Firmenwagen.', 'Musst du auch nicht. Das haben viele unserer Kunden nicht und stellen trotzdem ein. Wir schauen uns im Erstgespräch an, was euch als Betrieb ausmacht, und genau das zeigen wir dann den Monteuren in deinem Umkreis.'),
    ('Wir sitzen auf dem Land. Lohnt sich das da?', 'Ja. Viele unserer Kunden sitzen ländlich, und da funktioniert es genauso. Die Anzeigen laufen nur in deinem Einzugsgebiet, meistens so 25 bis 30 Kilometer um deinen Betrieb. Wie groß der Umkreis bei dir sein sollte, schauen wir uns gemeinsam an.'),
    ('Was, wenn wir die Anfragen nicht abarbeiten können?', 'Dann drosseln wir, auf Wunsch auf ein, zwei Aufträge im Monat. Du bekommst Anfragen in dem Tempo, das dein Team stemmt.'),
    ('Wie lange arbeiten wir zusammen?', 'Aus Erfahrung mindestens drei Monate. So lange braucht eine Kampagne, bis sie eingespielt ist und du die Ergebnisse siehst. Die ersten Bewerbungen und Anfragen kommen oft schon in den ersten Tagen. Nach den drei Monaten entscheidest du jeden Monat neu.'),
    ('Woher wisst ihr, welcher Monteur zu mir passt?', 'Vor der Bewerbung stehen Filterfragen: Gewerk, Erfahrung, Führerschein, Entfernung. Wer nicht passt, hört vorher auf. Du entscheidest, wen du zurückrufst.'),
]
FAQ_START = [FAQ_ALLE[i] for i in (0, 1, 2, 3, 4)]
# Noah, 09.12.2026: „NICHTS ÜBER VERTRAGSLAUFZEITEN ODER PRICING GENERELL IN FAQ“ — diese Fragen erscheinen auf keiner Seite, egal welche Liste sie nennt
FAQ_NIE = {'Wie lange arbeiten wir zusammen?', 'Was kostet eine Website bei euch?', 'Was heißt garantiert?'}
FAQ_NIE_WORT = re.compile(r'Laufzeit|Vertrag|kündig|Mindest|jeden Monat neu|aussteigen|Was kostet|Preis', re.I)
# Noah, 11.12.2026: „die faq texte … sind echt noch schlecht unauthentisch“ — Antworten bodenständig wie im Setting-Call (Spezialisierung, individuelle Strategie, wir garantieren Ergebnisse), ohne Kundenergebnisse und ohne Dreh als Standard
FAQ_TON_NIE = re.compile(r'^(Gerade dort|Dein Aufwand:)|Stockfotos|wirbt dort kaum jemand|Den Gedanken können wir|siehst du bei den Ergebnissen|weil so ein Bad geplant wird', re.I)
def faq_erlaubt(fragen):
    return [f for f in fragen if f[0] not in FAQ_NIE]
def faq(fragen=FAQ_START, h2='Bevor du <span class="em k">fragst.</span>', satz='Häufige Fragen kurz beantwortet. Alles andere klären wir im Erstgespräch.'):
    fragen = faq_erlaubt(fragen)
    for q, _ in fragen:   # Seiten-FAQ (nicht Ratgeber-Artikel)
        assert not FAQ_NIE_WORT.search(q), f'FAQ zu Laufzeit/Preis gesperrt: {q}'
    for q, antwort in fragen:
        assert not FAQ_TON_NIE.search(antwort), f'FAQ-Antwort klingt nicht nach Noah (Regel 11.12.2026): {q}'
    items = ''.join(f'<details class="faq-item"{" open" if i == 0 else ""}><summary>{q}<i aria-hidden="true">+</i></summary><div class="a"><p>{a}</p></div></details>' for i, (q, a) in enumerate(fragen))
    return f'''<section class="faq" id="faq">
  <div class="wrap"><div class="faq-grid">
    <div class="links rv"><p class="kick">Häufige Fragen</p><h2 class="d">{h2}</h2><p>{satz}</p>
      <div class="faq-anker"><div class="wer"><img src="/assets/fotos/noah-gruender-rund-bart.jpg?v=659c6549" alt="Porträt Noah Seelau, Inhaber der HandwerksManufaktur" width="480" height="480" loading="lazy"><span><b>Deine Frage steht nicht dabei?</b><small>Dann ruf einfach an.</small></span></div><a class="btn btn-ink" href="{TEL_HREF}">{ic('phone','ic')}{TEL}</a></div>
    </div>
    <div class="faq-liste rv" data-d="1">{items}</div>
  </div></div>
</section>'''

def faq_schema(fragen):
    fragen = faq_erlaubt(fragen)
    return [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": html.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub('<[^>]+>', '', a))}} for q, a in fragen]}]

# Nur SHK-Betriebe plus wenige passende Nachbarn (Noah, 27.09.2026: „tendenziell eher die SHK-Firmen … Alpplast, Küchenhaus
# Hirschvogel … Industrie-Montage … aber so Metallbau-Bilder, von einer Zimmerei oder von Pröbstl … draußen lassen“).
# SHK: Klaß k07 k15 k17 k18 k40 · Erwin Schmidt k34–k36 k41–k46 · Senftleben k37 k38 k47 k48 · Ott Sanitär k49
# Seit 17.10.2026 (Noah: „bei der SHK-Seite … Fischer, Stimpfle, Irlbacher mit rein, wir haben ja immer mehr Fotos“):
# Fischer k50–k52 · Stimpfle k53–k55 · Irlbacher k56–k58 — damit ist die Collage komplett SHK, die Nachbarn
# (Allplast k24 k26 k29 k30 k32 · Hirschvogel k19 k20 k23 · Hawe k08) sind raus.
# Raus bleibt: Pröbstl k01 k03 k05 k14 · Zimmerei Schneider k02 k04 k06 k09 k10 k12 k13 k16 · Metallbau k33 k39
# Reihenfolge reihum (Noah, 18.10.2026: „kein Kunde soll 2x kommen, bevor nicht alle Kunden 1x gekommen sind"):
# Klaß → Erwin Schmidt → Senftleben → Fischer → Stimpfle → Irlbacher (→ Ott, nur ein Foto). Die ersten 16 stehen beim Laden,
# deshalb ist jeder Betrieb schon im ersten Bild drin; Erwin Schmidt hat die meisten Fotos und füllt den Rest.
COLLAGE = [7, 34, 37, 50, 53, 56, 49,
           15, 42, 47, 51, 54, 57,
           17, 35, 38, 52, 55, 58,
           18, 43, 48, 40, 36, 41, 44, 45, 46]

def kontakt(h2='Was ist in deinem <span class="em w">Umkreis drin?</span>', kick=None, satz='Am Ende steht eine Zahl für deinen Umkreis. Reicht sie nicht, sagen wir es dir.', wahl=None):
    """Potenzialanalyse — neu angesetzt (Noah, 27.09.2026, vierte Ansage: „immer noch gleich … pass es endlich an"):
    zwei gleich breite Hälften, links ein echtes Foto aus einem Kundenbetrieb, rechts drei Zeilen und die zwei Wege. Kein Avatar-Band, keine Häkchen-Liste."""
    return f'''<section class="kontakt" id="kontakt">
  <div class="wrap"><div class="kontakt-karte kontakt-neu rv">
    <figure class="kontakt-bild collage-feld"><div class="collage" data-pool='{json.dumps([f"/assets/collage/k{i:02d}.webp" for i in COLLAGE])}'>{"".join(f'<img src="/assets/collage/k{i:02d}.webp" alt="" width="320" height="320" loading="lazy" decoding="async">' for i in COLLAGE[:16])}</div><figcaption>Aus unseren Shootings in den Betrieben</figcaption></figure>
    <div class="kontakt-text">
      <p class="kick">{kick or 'Potenzialanalyse'}</p>
      <h2 class="d">{h2}</h2>
      <p class="kontakt-satz">{satz} Das Gespräch dauert 30&nbsp;Minuten und kostet nichts.</p>
      <div class="wahl">{wahl if wahl is not None else f"""
        <a href="{CAL_REC}" target="_blank" rel="noopener">{ic('users','ic')}<span><h3>Monteure finden</h3><small>Monteur-Potenzial deiner Region</small></span><span class="pfeil" aria-hidden="true">→</span></a>
        <a class="w" href="{CAL_LEAD}" target="_blank" rel="noopener">{ic('bath','ic')}<span><h3>Aufträge gewinnen</h3><small>Bad- und Wärmepumpen-Potenzial</small></span><span class="pfeil" aria-hidden="true">→</span></a>"""}
      </div>
      <p class="kontakt-hinweis">Wir bitten um Verständnis, dass wir Erstgespräche ausschließlich mit Geschäftsführern oder Inhabern führen.</p>
      <p class="kontakt-zeile"><a href="{TEL_HREF}">{ic('phone')}{TEL}</a><a href="mailto:{MAIL}">{ic('mail')}{MAIL}</a></p>
    </div>
  </div></div>
</section>'''

def vorteile_bild(liste):
    """Drei Vorteile mit je einem Bild statt eines Icons (Noah, 27.09.2026: „mehr veranschaulichen als diese drei simplen Icons")."""
    return '<div class="vorteile bilder-v">' + ''.join(f'<article class="vorteil mit-bild {k} rv" data-d="{i+1}"><div class="v-bild" aria-hidden="true">{b}</div><h3>{tt}</h3><p>{pp}</p></article>' for i, (k, b, tt, pp) in enumerate(liste)) + '</div>'

def v_phone(src):
    return f'<div class="mini-phone v-phone"><img src="{src}" alt="" loading="lazy"></div>'

def szene(*icons):
    """Kleine Bildfolge statt eines Einzel-Icons (Noah, 27.09.2026: „dass die Icons so ein bisschen mehr erzählen“).
    Drei Stationen, verbunden durch eine Linie, die letzte hervorgehoben."""
    return '<div class="szene" aria-hidden="true">' + '<i class="sz-linie"></i>'.join(f'<span class="sz{" ziel" if i == len(icons)-1 else ""}">{IK[k]}</span>' for i, k in enumerate(icons)) + '</div>'

def vorteile_szene(liste):
    return '<div class="vorteile">' + ''.join(f'<article class="vorteil mit-szene {k} rv" data-d="{i+1}">{sz}<h3>{t}</h3><p>{p}</p></article>' for i, (k, sz, t, p) in enumerate(liste)) + '</div>'

def vorteile(liste):
    return '<div class="vorteile">' + ''.join(f'<article class="vorteil {k} rv" data-d="{i+1}"><div class="ic" aria-hidden="true">{ic}</div><h3>{t}</h3><p>{p}</p></article>' for i, (k, ic, t, p) in enumerate(liste)) + '</div>'

def praxis_streifen():
    fotos = [('shk-01.jpg', 'Auf der Baustelle'), ('klass-werkbank.jpg', 'An der Werkbank'), ('erwin-schmidt-van.jpg', 'Zwei Monteure am Firmenwagen'), ('shk-04.jpg', 'Im Rohbau'), ('senftleben-team.jpg', 'Das Team im Lager'), ('shk-06.jpg', 'Bohrarbeiten'), ('klass-beratung.jpg', 'Beratung im Betrieb'), ('shk-08.jpg', 'Im Lager')]
    f = ''.join(f'<figure><img src="/assets/fotos/{d}" alt="{c} — Shooting bei einem SHK-Betrieb" loading="lazy"><figcaption>{c}</figcaption></figure>' for d, c in fotos)
    return f'''<section class="praxis" id="praxis">
  <div class="wrap"><div class="sec-kopf"><div><p class="kick rv">Aus der Praxis</p><h2 class="d rv">Wir kennen deine <span class="em k">Baustellen.</span></h2></div><p class="lead rv">Heizungskeller, Lager, Baustelle: Hier entstehen die Fotos für die Kampagnen. Wir kommen dafür zu dir in den Betrieb.</p></div></div>
  <div class="streifen">{f}</div>
</section>'''

def galerie(oben_buendig=True):
    fotos = [('bad-wanne.jpg', 'Waschtisch mit Lichtspiegeln', False), ('bad-dusche.jpg', 'Bodengleiche Dusche', False), ('wp-haus.jpg', 'Wärmepumpe am Einfamilienhaus', False), ('bad-marmor.jpg', 'Eckwanne in Marmoroptik', False), ('wp-garten.jpg', 'Wärmepumpe im Garten', False), ('wp-herbst.jpg', 'Wärmepumpe am Altbau', False)]
    f = ''.join(f'<figure class="rv{" quer" if q else ""}" data-d="{i+1}"><img src="/assets/projekte/{d}" alt="{c} — Projekt eines Kunden" loading="lazy"><figcaption>{c}</figcaption></figure>' for i, (d, c, q) in enumerate(fotos))
    return f'''<section class="sec" id="projekte"{' style="padding-top:0"' if oben_buendig else ''}>
  <div class="wrap"><div class="sec-kopf"><div><p class="kick w rv">Wofür das alles läuft</p><h2 class="d rv">Bäder und Wärmepumpen, <span class="em w">fertig gebaut.</span></h2></div><p class="lead rv">Bäder und Wärmepumpen aus Projekten unserer Kunden. Genau solche Aufträge holen die Kampagnen rein.</p></div>
  <div class="galerie">{f}</div></div>
</section>'''

# ── Seiten ────────────────────────────────────────────────────────────────
def seite_start():
    h = kopf('Mehr Aufträge & Mitarbeiter für SHK-Betriebe | HandwerksManufaktur',   # 05.12.2026 Noah: Branchenpartner statt Agentur (JM Vision, David-Call); Suchwörter Recruiting/Marketing bleiben im Titel
         'Monteure und Bad-Anfragen, die nur du bekommst: Anzeigen mit deinen Leuten im eigenen Umkreis, Filterfragen vor jeder Bewerbung. 150+ Betriebe, 5,0 auf Google.', '/', schema_extra=faq_schema(FAQ_START))
    hero = f'''<section class="hero" id="start">
  <div class="wrap">
    <p class="kick rv">Spezialisiert auf SHK-Betriebe</p>
    <h1 class="h-xl hero-h1 zwei"><span class="zl" aria-hidden="true"><span>Mehr</span></span><span class="zl wz" aria-hidden="true"><span><span class="wechsel fest" data-takt="2600"><span class="an">Monteure</span><span>Bad-Aufträge</span><span>Heizungs-Aufträge</span><i class="wechsel-lauf"></i></span></span></span><span class="zl" aria-hidden="true"><span>aus deinem Umkreis.</span></span><span class="zl" aria-hidden="true"><span class="em w glut">Mit Garantie.</span></span><span class="sr">Mehr Monteure und Aufträge aus deinem Umkreis. Mit Garantie.</span></h1>
    <p class="lead rv" data-d="2">Anzeigen mit deinen Leuten, nur in deinem Einzugsgebiet, Filterfragen vor jeder Bewerbung und Anfrage. Du führst nur noch die Gespräche, den Rest machen wir.</p>
    <div class="hero-cta rv" data-d="3"><a class="btn btn-ink btn-lg" href="{u('/potenzialanalyse/')}">{ic('target','ic')}Potenzialanalyse für meinen Umkreis</a><a class="btn btn-white btn-lg" href="#fallstudien">{ic('play','ic')}Fallstudien ansehen</a></div>
    <div class="rv" data-d="4">{trust()}</div>
  </div>
  <div class="wrap weit buehne-wrap"><div class="buehne feed still"><div class="raster" aria-hidden="true"></div>
    <div class="feed-innen still">
      {phone('/assets/funnels/erwin-schmidt-jobs-full.jpg', 'Recruiting · Erwin Schmidt &amp; Sohn', '#1E90E8', 'p2')}
      {reel_phone('kunden-szenen', 'Gedreht bei unseren Kunden', 'p3', 'kunden-szenen-poster.jpg')}   
      {phone('/assets/funnels/sussmann-leadgen-hero.jpg', 'Badsanierung · Sussmann GmbH', '#F5762B', 'p4')}
    </div>
  </div></div>
</section>'''
    # Vorher/Nachher-Reiter raus (Noah, 14.11.2026: „zu kompliziert … zu schwer zugreifbar“): Wege-Plan nach Hista + einfache Tafel; vergleich() bleibt als Funktion liegen
    body = hero + logo_band() + leiter() + vergleich_tafel() + system(kurz=True) + hebel() + fallstudien_teaser() + stimmen(h2='Wir lassen unsere <span class="em k">Kunden sprechen.</span>', kick='Die Zusammenarbeit') + ueber_offen() + statement('„Werbung macht man nicht nur, <em>wenn es gut läuft.“</em>', mitte=True, von='Benjamin Senftleben · Inhaber, Senftleben Haustechnik, Ehingen', kopf='/assets/fotos/benjamin-kopf.jpg') + faq() + kontakt()
    return h + body + fuss()

def hebel_drei():
    """Drei Einstiege statt zwei: Monteure · Aufträge · Website, jede Karte führt auf ihre Unterseite (Noah, 14.11.2026: Startseite muss Website, Leadgen und Recruiting abdecken, roter Faden)."""
    k = [('', '/monteure/', 'users', 'Leistung 1 · Monteure', 'Gute Monteure.', ['Bewerber aus deinem Umkreis', 'Vorab individuell qualifiziert', 'Fotos und Videos aus deinem Betrieb', 'Dein Betrieb als Arbeitgeber sichtbar'], 'Monteure finden', '/assets/fotos/klass-hebel-monteure.jpg', 'Monteur von Heizung Sanitär Klaß am Firmenwagen', 1920, 1277, '62% 40%'),
         (' w', '/auftraege/', 'bath', 'Leistung 2 · Aufträge', 'Lukrative Aufträge.', ['Für die Leistung, die du willst', 'Jede Anfrage gehört dir allein', 'Vorab individuell qualifiziert', 'Aufträge aus deinem Umkreis'], 'Aufträge gewinnen', '/assets/fotos/fischer-team-wagen.jpg', 'Das Team der Fischer GmbH vor den Firmenwagen, vorne zwei mit verschränkten Armen', 1600, 1062, '56% 42%'),
         (' web', '/webdesign/', 'globe', 'Leistung 3 · Website', 'Starke Website.', ['Für Google und ChatGPT optimiert', 'Mehr Anfragen über deine Seite', 'Jobs-Seite mit Bewerbung am Handy', 'Jobs-Seite inklusive'], 'Websites ansehen', '/assets/webdesign/entenmann-start-desk.jpg', 'Startseite von Entenmann Haustechnik', 1200, 3200, '50% 0%')]   # Fischer-Teamfoto statt Klaß-Planung, Entenmann statt Irlbacher (bei Irlbacher lag das Menü über dem Logo), Noah 15.11.2026
    karten = ''.join(f'<a class="hebel-karte{kl} rv" data-d="{i}" href="{u(href)}"><div class="txt"><span class="chip">{ic(icn)}{chip}</span><h3>{h3}</h3><ul>' + ''.join(f'<li>{ic("checkmark")}{x}</li>' for x in pts) + f'</ul><span class="btn btn-white">{btn} <span aria-hidden="true">→</span></span></div><div class="bild"><img src="{img}" alt="{alt}" loading="lazy" width="{w}" height="{h}" style="object-position:{pos}"></div></a>' for i, (kl, href, icn, chip, h3, pts, btn, img, alt, w, h, pos) in enumerate(k))
    return f'''<section class="hebel" id="hebel">
  <div class="wrap">
    <div class="sec-kopf mitte"><p class="kick rv">Unsere Leistungen</p><h2 class="d rv">Drei Baustellen übernehmen wir <span class="em k">für SHK-Betriebe.</span></h2><p class="lead rv">Damit du dich auf dein Handwerk konzentrieren kannst.</p></div>
    <div class="hebel-grid drei">{karten}</div>
  </div>
</section>'''

# Wechselwörter im Hero (Noah, 05.12.2026: „PV … oder Heizung oder Klima … Monteure, Anlagenmechaniker“); bei Kunden belegt: PV, Heizung, Klima, Anlagenmechaniker
WECHSEL_WOERTER = ['Monteure', 'Bad-Aufträge', 'Anlagenmechaniker', 'Heizungs-Aufträge', 'PV-Aufträge', 'Klima-Aufträge']

def seite_start_neu(pfad='/start-neu/', versteckt=True):
    """Entwurf der Startseite mit rotem Faden über Monteure, Aufträge und Website (Noah, 14.11.2026). Versteckt unter /start-neu/, noindex; die Live-Startseite bleibt, bis Noah abnimmt."""
    h = kopf('Mehr Aufträge & Mitarbeiter für SHK-Betriebe | HandwerksManufaktur', 'Wir bringen deinem SHK-Betrieb planbar Aufträge und Mitarbeiter aus deinem Umkreis, vorab individuell qualifiziert. Wir garantieren Ergebnisse.', pfad, dunkel=True, schema_extra=faq_schema(FAQ_START), noindex=versteckt)
    # Hero-Handys (Noah, 15.11.2026): links Bad-Funnel Fischer, Mitte Video, rechts Monteur-Funnel Irlbacher. Beide mit ganzem Logo unter der Kamera-Aussparung; „Du verdienst mehr“ und die abgeschnittene Entenmann-Website sind raus.
    # 4. Einstellung: Fischer-Team steht schon im Bus und lächelt raus, nicht das Reinspringen (Noah, 05.12.2026)
    # Hero = Vorschlag 2 „Vollbild-Film aus Fischer und Entenmann“ (Noah, 05.12.2026: „ja es wird slide nummer 2, passt“). Handy-Bühne raus.
    hero = f'''<section class="hero film-hero" id="start">
  <video class="film" autoplay muted loop playsinline preload="metadata" poster="/assets/hero/film-poster-c4b2a637.jpg" aria-hidden="true"><source src="/assets/hero/film-bd5675e7.mp4" type="video/mp4"></video><div class="film-schleier" aria-hidden="true"></div>
  <div class="wrap">
    <p class="kick gross rv">Branchenpartner für SHK-Betriebe im DACH-Raum</p>
    <h1 class="h-xl hero-h1 zwei"><span class="zl wz" aria-hidden="true"><span>Mehr {wechsel_alt(WECHSEL_WOERTER)}</span></span><span class="zl" aria-hidden="true"><span>aus deinem Umkreis.</span></span><span class="zl" aria-hidden="true"><span class="em w glut">Mit Garantie.</span></span><span class="sr">Mehr Monteure und Aufträge aus deinem Umkreis. Mit Garantie.</span></h1>
    <p class="lead rv" data-d="2">Wir sorgen dafür, dass dein Betrieb unabhängig von Mundpropaganda planbar neue Mitarbeiter und Aufträge gewinnt.</p>
    <div class="hero-cta rv" data-d="3"><a class="btn btn-white btn-lg" href="#kontakt">{ic('calendar','ic')}Erstgespräch vereinbaren</a><a class="btn btn-glas btn-lg" href="#fallstudien">{ic('play','ic')}Fallstudien ansehen</a></div>
    <div class="rv" data-d="4">{trust()}</div>
  </div>
</section>'''
    # Handy-Bühne aus dem alten Hero (Bad-Funnel Fischer · Kunden-Szenen · Monteur-Funnel Irlbacher) als eigener Abschnitt unter dem Film
    # (Noah, 05.12.2026: „der absatz mit funnel etc. den wir da davor drin hatten, hätte schon drin bleiben können auch!“)
    buehne = f'''<section class="funnel-buehne" aria-label="Funnels und Kunden-Szenen">
  <div class="wrap weit buehne-wrap"><div class="buehne feed still"><div class="raster" aria-hidden="true"></div>
    <div class="feed-innen still">
      {phone(bildschirm_oben('/assets/funnels/fischer-leadgen-full.jpg'), 'Aufträge', '#F5762B', 'p2')}
      {reel_phone('kunden-szenen', 'Gedreht bei unseren Kunden', 'p3', 'kunden-szenen-poster.jpg')}
      {phone(bildschirm_oben('/assets/funnels/irlbacher-jobs-full.jpg'), 'Monteure', '#1E90E8', 'p4')}
    </div>
  </div></div>
</section>'''
    zeilen = VERGLEICH + [('web', IK['globe'], 'Seite von früher', 'Wer dich googelt, findet eine Seite von früher.', 'Eine Seite je Leistung, dazu die Jobs-Seite.')]
    # Aufbau Firma → Leistungen → Ergebnisse (Noah, 14.11.2026: „die startseite soll uns als firma zeigen, die leistungen, die ergebnisse“); Wege-Plan und Fünf-Schritte-Block gehören auf die Unterseiten
    body = (hero + buehne + logo_band() + hebel_drei()
            + vergleich_tafel(zeilen, kick='Vorher und nachher', lead='Sechs Situationen aus Gesprächen mit SHK-Inhabern.')
            + fallstudien_teaser()
            + stimmen(h2='Wir lassen unsere <span class="em k">Kunden sprechen.</span>', kick='Die Zusammenarbeit') + ueber_offen()
            + statement('„Werbung macht man nicht nur, <em>wenn es gut läuft.“</em>', mitte=True, von='Benjamin Senftleben · Inhaber, Senftleben Haustechnik, Ehingen', kopf='/assets/fotos/benjamin-kopf.jpg') + faq() + kontakt())
    h = h.replace('<main>', '<main class="takt">', 1)   # einheitliche Abstände (Noah, 15.11.2026), Regeln in styles.css „Takt“
    return h + body + fuss()

RAT_MONTEURE = ['anlagenmechaniker-finden', 'social-recruiting-shk', 'kosten-mitarbeitergewinnung', 'passende-bewerber', 'bewerber-schnell-zurueckrufen', 'headhunter-oder-social-recruiting']
RAT_AUFTRAEGE = ['badsanierung-anfragen', 'waermepumpen-anfragen', 'anfragen-durch-werbung', 'bad-anfragen-nachfassen', 'ausgelastet-werbung', 'handwerker-leads-kaufen']
RAT_START = ['social-recruiting-shk', 'badsanierung-anfragen', 'kosten-mitarbeitergewinnung']
def ratgeber_weiter(slugs, h2, farbe='k', regionen=False):
    # Interne Links von den Leistungsseiten in den Ratgeber (07.11.2026): vorher gab es nur den Menüpunkt, Google sah die Artikel als Nebensache
    nach = {x['slug']: x for x in WISSEN}
    karten = ''.join(wx_karte(nach[s]) for s in slugs if s in nach)
    if not karten: return ''
    quer = ''.join(f'<a class="btn btn-white" href="{u("/" + s + "/")}">{ic("pin", "ic")}{t}</a>' for s, t in (('bayern', 'SHK in Bayern'), ('muenchen', 'SHK im Raum München'), ('baden-wuerttemberg', 'SHK in Baden-Württemberg'))) if regionen else ''
    quer += f'<a class="btn btn-white" href="{u("/wissen/")}">{ic("docs", "ic")}Alle Ratgeber</a>'
    return f'''<section class="sec wx-weiter"><div class="wrap"><div class="sec-kopf"><div><p class="kick {farbe} rv">Ratgeber</p><h2 class="d rv">{h2}</h2></div></div>
  <div class="wx-raster">{karten}</div>
  <nav class="region-quer rv" aria-label="Weitere Seiten">{quer}</nav></div></section>'''

def uhero(kick, h1, lead, cta_text, cta_href, cta_klasse, phones, warm=False, cta_ic='target', zweit=('Fallstudie ansehen', '#fallstudie'), drei_fest=False):
    drei = ' drei' if drei_fest or phones.count('class="phone ') >= 3 else ''   # drei Funnels oben (Noah, 24.10.2026)
    return f'''<section class="uhero{' w' if warm else ''}"><div class="raster" aria-hidden="true"></div>
  <div class="wrap">
    <div class="txt"><p class="kick rv">{kick}</p><h1 class="h-xl rv" data-d="1">{h1}</h1><p class="lead rv" data-d="2">{lead}</p>
      <div class="hero-cta rv" data-d="3"><a class="btn {cta_klasse} btn-lg" href="{cta_href}" target="_blank" rel="noopener">{ic(cta_ic,'ic')}{cta_text}</a><a class="btn btn-glass btn-lg" href="{zweit[1]}">{zweit[0]}</a></div>
      <div class="rv" data-d="4">{trust()}</div></div>
    <div class="buehne-phones rv{drei}" data-d="2">{phones}</div>
  </div>
</section>'''

def seite_monteure():
    fr = [FAQ_ALLE[0], FAQ_ALLE[7], FAQ_ALLE[3], FAQ_ALLE[2], FAQ_ALLE[1]]
    h = kopf('Mitarbeiter einstellen: Monteure für SHK-Betriebe', 'Anlagenmechaniker und Kundendiensttechniker über Anzeigen im Umkreis: Bewerbung in 60 Sekunden, vorqualifiziert. Fallstudie: 25 Bewerbungen in 4 Wochen.', '/monteure/', dunkel=True, schema_extra='')
    body = uhero('Für SHK-Betriebe, die einen Monteur suchen', 'Monteure, die anfangen wollen. <span class="em k">Aus deinem Umkreis.</span>', 'Die guten Monteure suchen nicht, sie sind in Arbeit. Sie wechseln, wenn das richtige Angebot vor ihnen liegt. Wir bringen deins dorthin, wo sie jeden Abend sind: in ihren Feed. Du führst nur noch die Gespräche.', 'Monteure besprechen', CAL_REC, 'btn-kalt',
        phone(bildschirm_oben('/assets/funnels/irlbacher-jobs-full.jpg'), 'Recruiting · Irlbacher GmbH', '#1E90E8', 'links', '2s') + phone(bildschirm_oben('/assets/funnels/senftleben-jobs-full.jpg'), 'Recruiting · Senftleben Haustechnik', '#1E90E8', 'mitte', '1s') + phone(bildschirm_oben('/assets/funnels/erwin-schmidt-jobs-full.jpg'), 'Recruiting · Erwin Schmidt &amp; Sohn', '#1E90E8', 'rechts', '0s'))
    body += f'''<section class="sec" id="vorteile"><div class="wrap">
  <div class="sec-kopf"><div><p class="kick k rv">Was anders läuft</p><h2 class="d rv">Bewerbungen von Leuten, die <span class="em k">gerade nicht suchen.</span></h2></div><p class="lead rv">Social Recruiting erreicht Anlagenmechaniker SHK und Kundendiensttechniker dort, wo sie ohnehin sind: auf Instagram und Facebook, nicht auf Stellenportalen, die nur aktiv Suchende sehen.</p></div>
  {vorteile_bild([('', v_phone('/assets/funnels/erwin-schmidt-jobs-full.jpg'), 'Bewerbung in 60 Sekunden, ohne Lebenslauf', 'Ein paar Fragen im Handy, fertig. Wer sich abends auf der Couch bewirbt, lädt keinen Lebenslauf hoch.'), ('', tickets(TICKETS_REC[:2]), 'Vorqualifiziert: Gewerk, Erfahrung, Führerschein', 'Filterfragen vor der Bewerbung. Bei dir kommt an, wer zur Stelle passt, mit Kontaktdaten.'), ('', '<img src="/assets/fotos/fischer-team-wagen.jpg" alt="" loading="lazy" width="1600" height="1062" style="object-position:50% 45%">', 'Dein Betrieb als Marke', 'Mit Fotos aus deinem Betrieb: dein Team, dein Lager, deine Baustellen. Kein Stockbild, das jeder hat.')])}
</div></section>'''
    body += leiter(WEGE_ALLE[:4], 'Was du wahrscheinlich schon probiert hast', 'Vier Wege, die <span class="em k">kalt</span> bleiben.', 'Aufkleber, Portal, eigene Seite, Mundpropaganda: Alles erreicht nur die, die schon suchen. Und wer sich über ein Portal bewirbt, ist oft nach ein paar Monaten wieder weg.')
    body += f'''<section class="sec" id="fallstudie"><div class="wrap"><div class="sec-kopf"><div><p class="kick rv">Fallstudie · Recruiting</p><h2 class="d rv">„Wir haben nur nicht gedacht, dass es <span class="em k">so viele</span> sind.“</h2></div><p class="lead rv">Erwin Schmidt &amp; Sohn, Sindelfingen. Ein Anlagenmechaniker gesucht, 25 Bewerbungen bekommen, Stelle besetzt.</p></div>{FALL_ESS()}
  <div class="fall-abstand">{FALL_SEN_REC()}</div>
  <div class="fall-abstand">{FALL_KLASS()}</div></div></section>'''
    body += kaskade('ess') + reels() + statement('„… der war schon eine Woche bei uns, der ist <em>echt gut.“</em>', mitte=True, von='Florian Schmidt · Geschäftsführer, Erwin Schmidt &amp; Sohn, über den Monteur aus der Kampagne', kopf='/assets/fotos/florian-kopf.jpg') + ratgeber_weiter(RAT_MONTEURE, 'Monteure finden: <span class="em k">zum Nachlesen.</span>') + kontakt('Such dir den Termin aus, <span class="em k">der passt.</span>')
    return h + body + fuss()

def seite_auftraege():
    fr = [FAQ_ALLE[0], FAQ_ALLE[5], FAQ_ALLE[1], FAQ_ALLE[4], FAQ_ALLE[2]]
    h = kopf('Aufträge gewinnen: Bad- und Wärmepumpen-Anfragen für SHK', 'Bad- und Wärmepumpen-Anfragen aus deinem Umkreis, nur für deinen Betrieb, vorqualifiziert nach Objekt und Eigentum. Fallstudie: 21 Anfragen in 2 Monaten.', '/auftraege/', dunkel=True, schema_extra='')
    body = uhero('Für SHK-Betriebe, die Bäder und Wärmepumpen bauen', 'Bad-Aufträge, die nur du bekommst. <span class="em w">Aus deinem Umkreis.</span>', 'Anzeigen auf deinen Namen, nur in deinem Einzugsgebiet, Filterfragen vor jeder Anfrage. Jede Anfrage gehört dir allein, nicht vier Wettbewerbern gleichzeitig. Du fährst nur noch zum Termin.', 'Potenzial durchrechnen', '#rechner-auf', 'btn-warm',
        phone(bildschirm_oben('/assets/funnels/fischer-leadgen-full.jpg'), 'Aufträge · Fischer GmbH', '#F5762B', 'links', '2s') + phone(bildschirm_oben('/assets/funnels/sussmann-leadgen-hero.jpg'), 'Aufträge · Sussmann GmbH', '#F5762B', 'mitte', '1s') + phone(bildschirm_oben('/assets/funnels/senftleben-leadgen-full.jpg'), 'Aufträge · Senftleben Haustechnik', '#F5762B', 'rechts', '0s'), warm=True)
    body += f'''<section class="sec" id="vorteile"><div class="wrap">
  <div class="sec-kopf"><div><p class="kick w rv">Was anders läuft</p><h2 class="d rv">Bäder und Wärmepumpen, <span class="em w">wenn du sie brauchst.</span></h2></div><p class="lead rv">Ein Komplettbad oder eine Wärmepumpe bringt 20.000 bis 50.000 €. Über Mundpropaganda kommen die Projekte, wann sie wollen. Über deinen eigenen Kanal kommen sie, wenn du Kapazität hast.</p></div>
  {vorteile_bild([('w', vgl_bild('portal', True), 'Exklusiv für deinen Betrieb', 'Keine Portal-Leads, die parallel an vier Betriebe gehen. Deine Fotos, dein Gebiet, deine Anfragen.'), ('w', tickets(TICKETS_LEAD[:2]), 'Vorqualifiziert: Objekt, Baujahr, Eigentum, Zeitrahmen', 'Filterfragen vor der Anfrage. Eine Anfrage ohne Adresse und Rückrufnummer zählt bei uns nicht als Anfrage.'), ('w', vgl_bild('last', True), 'Regelbar', 'Auf Wunsch auch nur ein, zwei Aufträge im Monat. Du bekommst Anfragen in dem Tempo, das dein Team stemmen kann.')])}
</div></section>'''
    body += galerie()
    body += f'''<section class="sec" id="fallstudie"><div class="wrap"><div class="sec-kopf"><div><p class="kick w rv">Fallstudie · Auftrags-Funnel Badsanierung</p><h2 class="d rv">„Dass so schnell so viele Anfragen kommen, <span class="em w">hätte ich nicht gedacht.</span>“</h2></div><p class="lead rv">Senftleben Haustechnik, Ehingen. Ausgelastet, und trotzdem laufen die Anzeigen weiter, damit der Name im Kopf bleibt.</p></div>{FALL_SEN()}
  <div class="fall-abstand">{FALL_SUS()}</div>
  <div class="fall-abstand">{FALL_STI()}</div>
</div></section>'''
    body += kaskade('senftleben') + reels() + statement('„Wieso macht Coca‑Cola Werbung? … Weil der Name sich in die Köpfe <em>einbrennen soll.“</em>', mitte=True, von='Benjamin Senftleben · Inhaber, Senftleben Haustechnik, Ehingen', kopf='/assets/fotos/benjamin-kopf.jpg') + ratgeber_weiter(RAT_AUFTRAEGE, 'Bad und Wärmepumpe: <span class="em w">zum Nachlesen.</span>', 'w') + kontakt('Such dir den Termin aus, <span class="em w">der passt.</span>')
    return h + body + fuss()

def seite_fallstudien():
    h = kopf('Fallstudien: Recruiting und Auftrags-Funnel für SHK-Betriebe', 'Erwin Schmidt & Sohn: 25 Bewerbungen in 4 Wochen. Senftleben Haustechnik: 21 Bad-Anfragen in 2 Monaten. Beide Inhaber im Video, mit den Zahlen aus den ersten Wochen.', '/fallstudien/')
    body = f'''<section class="hero" id="start" style="padding-bottom:0"><div class="wrap"><p class="kick rv">Fallstudien</p><h1 class="h-xl rv" data-d="1">Sechs Kampagnen, <span class="em w">sechs SHK-Betriebe.</span></h1><p class="lead rv" data-d="2">Mit den Zahlen aus den Kampagnen und den Inhabern vor der Kamera. Keine Hochrechnung, kein „bis zu".</p></div></section>
<section class="sec" id="fallstudie"><div class="wrap"><div class="sec-kopf"><div><p class="kick k rv">Recruiting · Erwin Schmidt &amp; Sohn, Sindelfingen</p><h2 class="d rv">Ein Anlagenmechaniker gesucht. <span class="em k">25 Bewerbungen.</span></h2></div></div>{FALL_ESS()}</div></section>
<section class="sec" id="senftleben" style="padding-top:0"><div class="wrap"><div class="sec-kopf"><div><p class="kick w rv">Auftrags-Funnel · Senftleben Haustechnik, Ehingen</p><h2 class="d rv">Ausgelastet, und trotzdem <span class="em w">21 Bad-Anfragen.</span></h2></div></div>{FALL_SEN()}</div></section>
<section class="sec" id="sussmann" style="padding-top:0"><div class="wrap"><div class="sec-kopf"><div><p class="kick w rv">Auftrags-Funnel · Erich Sussmann GmbH, Kirchheim bei München</p><h2 class="d rv">Erster Auftrag <span class="em w">nach gut zwei Wochen.</span></h2></div></div>{FALL_SUS()}</div></section>
<section class="sec" id="stimpfle" style="padding-top:0"><div class="wrap"><div class="sec-kopf"><div><p class="kick w rv">Auftrags-Funnel · Stimpfle Sanitär &amp; Heizung, Stadtbergen</p><h2 class="d rv">„Die Auftragslage ist <span class="em w">deutlich hochgegangen.</span>“</h2></div></div>{FALL_STI()}</div></section>
<section class="sec" id="senftleben-recruiting" style="padding-top:0"><div class="wrap"><div class="sec-kopf"><div><p class="kick k rv">Recruiting · Senftleben Haustechnik, Ehingen</p><h2 class="d rv">Eine Bürostelle, <span class="em k">21 Bewerbungen.</span></h2></div></div>{FALL_SEN_REC()}</div></section>
<section class="sec" id="klass" style="padding-top:0"><div class="wrap"><div class="sec-kopf"><div><p class="kick k rv">Recruiting · Heizung-Sanitär Klaß, Türkenfeld</p><h2 class="d rv">Ein Heizungsbauer gesucht. <span class="em k">35 Bewerbungen.</span></h2></div></div>{FALL_KLASS()}</div></section>'''
    body += reels() + stimmen()
    return h + body + fuss()

def ueber_werdegang():
    """Über-uns-Seite: eigener Block, keine Kopie von „Du beherrschst dein Handwerk" (Noah, 28.09.2026: „der Text da ist richtig
    scheiße"). Seit 29.09.2026 ohne Zeitstrahl und ohne Kundenzahlen, Foto nur mit Noah (Noah: „25 Bewerbungen, 21 Badanfragen
    … hat bei ‚Über uns' überhaupt nichts verloren" · „einfach nur ein Foto von mir")."""
    return f'''<section class="sec werdegang" id="werdegang"><div class="wrap"><div class="werdegang-grid">
  <figure class="werdegang-bild rv"><img src="/assets/fotos/noah-buero.jpg" alt="Noah Seelau am Schreibtisch" loading="lazy" width="1234" height="946" style="object-position:50% 30%"></figure>
  <div class="werdegang-text">
    <p class="kick rv">Der Inhaber</p>
    <h2 class="d rv">Wer hinter der <span class="em w">HandwerksManufaktur steht.</span></h2>
    <p class="lead rv">Servus, ich bin Noah, Inhaber der HandwerksManufaktur. Dass wir nur fürs Handwerk arbeiten, kommt nicht von ungefähr.</p>
    <p class="rv werdegang-satz">Meine drei Brüder haben alle im Handwerk gelernt. Zwei davon sind Meister. Zusätzlich haben wir in der Familie mehrere Handwerksbetriebe. Dadurch habe ich schon von klein auf täglich mitgekriegt, wie es im Handwerk wirklich zugeht.</p><p class="rv werdegang-satz">Über 150 Handwerksbetriebe vertrauen uns. Dadurch wissen wir mittlerweile ganz genau, was ein Handwerksbetrieb online braucht, damit Kunden und Bewerber bei ihm landen.</p>
    <p class="rv werdegang-name"><b>Noah Seelau</b><small>Inhaber der HandwerksManufaktur</small></p>
  </div>
</div></div></section>'''

def v_logos():
    # 9 SHK-Betriebe, 3 × 3 (Noah, 05.12.2026: „da bei logos nimmst du 9 logos mit rein, alle von shk generell“)
    namen = ['erwin-schmidt', 'senftleben', 'sussmann', 'klass', 'suessmeier', 'entenmann', 'gallenberger', 'hannes-schmidt', 'lanzinger']
    return '<div class="v-logos">' + ''.join(f'<span><img src="/assets/logos-box/{n}.png" alt="" loading="lazy"></span>' for n in namen) + '</div>'

def v_kurve():
    """Planbar mehr Anfragen und Bewerbungen: Kurve geht nach oben (Noah, 05.12.2026: „nicht dashboard nach unten mit kosten pro anfrage, sondern planbar mehr - muss nach oben gehen“). Illustration ohne Zahlen."""
    pkt = ((20, 112), (70, 100), (120, 90), (170, 70), (220, 56), (280, 34))
    linie = ' '.join(f'{x},{y}' for x, y in pkt)
    return ('<svg class="vb v-kurve" viewBox="0 0 300 150" aria-hidden="true"><text x="14" y="22">Anfragen und Bewerbungen</text>'
            '<line class="achse" x1="14" y1="128" x2="288" y2="128"/>'
            f'<path class="flaeche" d="M20 112 ' + ' '.join(f'L{x} {y}' for x, y in pkt[1:]) + ' L280 128 L20 128 Z"/>'
            f'<polyline class="linie" points="{linie}"/>'
            + ''.join(f'<circle class="punkt" cx="{x}" cy="{y}" r="4.5"/>' for x, y in pkt)
            + '</svg>')   # keine Zeitachse („Start/Woche 6“), das wäre ein Zeitversprechen (Noah, 05.12.2026: „nicht woche 6“)

def v_kachelwand():
    """Kachelwand 3 × 2 aus den SHK-Shootings statt eines einzelnen Kundenfotos (Noah, 15.11.2026). Startbild je Betrieb einmal
    (Klaß, Erwin Schmidt, Senftleben, Fischer, Stimpfle, Irlbacher), danach wechseln die Felder langsam wie in der Kontakt-Collage."""
    # angesehen 15.11.2026: raus k53 (Köpfe am Rand), k49 und k41 (nur Gebäude), k43 (liegende Person)
    wand = [7, 34, 37, 50, 54, 57, 15, 42, 47, 51, 52, 55, 17, 35, 38, 58, 18, 40, 36, 44, 45, 46, 48, 56]
    return (f'<div class="collage kachelwand" data-pool=\'{json.dumps([f"/assets/collage/k{i:02d}.webp" for i in wand])}\'>'
            + ''.join(f'<img src="/assets/collage/k{i:02d}.webp" alt="" width="320" height="320" loading="lazy" decoding="async">' for i in wand[:6]) + '</div>')

def seite_ueber():
    h = kopf('Über uns: HandwerksManufaktur, Marketing nur fürs Handwerk', 'Seit 2019 nur Handwerk, über 150 Betriebe vertrauen uns, 5,0 auf Google. Wer hinter den Kampagnen für SHK-Betriebe steht und wie wir arbeiten.', '/ueber-uns/')
    body = f'''<section class="hero" id="start" style="padding-bottom:0"><div class="wrap"><p class="kick rv">Über uns</p><h1 class="h-xl rv ueber-h1" data-d="1">Du beherrschst<br>dein Handwerk.<br><span class="em w">Wir unseres.</span></h1><p class="lead rv" data-d="2">Wer wir sind, wie wir arbeiten<br>und warum wir das Handwerk so gut kennen.</p></div></section>
'''
    body += ueber_werdegang() + team()
    # Wachstumspartner-Framing nach JM Vision (Branchenpartner, planbar, messbar), nie „bleiben dran, solange dein Betrieb wächst“ (Noah, 05.12.2026)
    body += f'''<section class="sec" id="wie"><div class="wrap">
  <div class="sec-kopf"><div><p class="kick k rv">Wie wir arbeiten</p><h2 class="d rv">Dein Partner <span class="em k">fürs Wachstum.</span></h2></div><p class="lead rv">Als Branchenpartner für SHK-Betriebe gewinnen wir für dich planbar Aufträge und Monteure, und du siehst jede Zahl dahinter.</p></div>
  {vorteile_bild([('', v_logos(), 'Spezialisiert auf SHK', 'Wir wissen, was einen Monteur zum Wechseln bringt und was ein Kunde vor dem Badumbau wissen will.'), ('', v_kachelwand(), 'Persönlich und authentisch', 'Deine Anzeigen zeigen dein Team und deine Arbeit. So sehen Kunden und Monteure, mit wem sie es zu tun haben.'), ('', v_kurve(), 'Planbar mehr Anfragen', 'Wir sehen, was jede Anfrage und jede Bewerbung kostet. Läuft etwas nicht, regeln wir nach.')])}
</div></section>'''
    body += stimmen(h2='Wir lassen unsere <span class="em k">Kunden sprechen.</span>', kick='Die Zusammenarbeit')
    h = h.replace('<main>', '<main class="takt">', 1)   # einheitliche Abstände wie auf den anderen Seiten (Noah, 15.11.2026)
    return h + body + fuss()

def seite_potenzial():
    h = kopf('Potenzialanalyse für SHK-Betriebe: in 30 Minuten durchgerechnet', 'Wir rechnen in 30 Minuten durch, was in deiner Region an Bewerbungen oder Bad- und Wärmepumpen-Anfragen drin ist. Termin online aussuchen.', '/potenzialanalyse/')
    body = f'''<section class="hero" id="start" style="padding-bottom:0"><div class="wrap"><p class="kick rv">Potenzialanalyse</p><h1 class="h-xl rv start-gross" data-d="1">Was ist in deiner Region <span class="em w">drin?</span></h1><p class="lead rv" data-d="2">Wir rechnen durch, was in deinem Umkreis an Bewerbungen oder Bad-Anfragen drin ist. Das Gespräch dauert 30 Minuten und kostet nichts.</p></div></section>
{kontakt('Such dir den Termin aus, <span class="em w">der passt.</span>')}
'''
    body += '<style>main.takt>section#kontakt.kontakt{padding-top:40px!important;padding-bottom:0!important}@media(max-width:760px){main.takt>section#kontakt.kontakt{padding-top:40px!important}}</style>'   # engerer Abstand Hero → Kasten → Fragen (Noah, 15.11.2026)
    body += faq([('Was passiert in der Potenzialanalyse?', 'Wir rechnen in 30 Minuten durch, was in deinem Umkreis an Bewerbungen oder Bad- und Wärmepumpen-Anfragen drin ist. Danach weißt du, ob sich eine Kampagne für dich lohnt.'), ('Kostet die Potenzialanalyse etwas?', 'Nein, die Potenzialanalyse ist kostenlos.'), FAQ_ALLE[2], FAQ_ALLE[1], FAQ_ALLE[0], FAQ_ALLE[4], FAQ_ALLE[6]], 'Vor dem <span class="em k">Termin.</span>')
    h = h.replace('<main>', '<main class="takt">', 1)   # einheitliche Abstände wie auf den anderen Seiten (Noah, 15.11.2026)
    return h + body + fuss()

RECHT = {'/impressum/': ('Impressum', 'Impressum der HandwerksManufaktur LTD: Anschrift, Registernummer, Umsatzsteuer-ID und Kontakt.'),
         '/datenschutz/': ('Datenschutzerklärung', 'Datenschutzerklärung der HandwerksManufaktur: welche Daten wir erheben, wofür und welche Rechte du hast.'),
         '/agb/': ('Allgemeine Geschäftsbedingungen', 'Allgemeine Geschäftsbedingungen der HandwerksManufaktur LTD für Kampagnen, Recruiting und Webdesign.')}
def seite_recht(pfad):
    """Impressum, Datenschutz, AGB im Design der Seite (28.09.2026 — vorher alte dunkle Einzeldateien mit Google Fonts und
    „USt-ID wird nachgetragen"). Text = Stand der Hauptseite, abgelegt in neu/recht/."""
    titel, beschr = RECHT[pfad]
    text = (HIER / 'recht' / (pfad.strip('/') + '.html')).read_text(encoding='utf-8')
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    return kopf(f'{titel} · HandwerksManufaktur', beschr, pfad) + f'<section class="recht-seite"><div class="wrap"><article class="recht-text">{text}</article></div></section>' + fuss()

# ── Wissen / Ratgeber (Noah, 29.09.2026: „healthflow-group.de/wissen … so eine Art Blog-Beiträge … die häufigsten Fragen …
#    10, 20 Seiten … cleane Statistiken … FAQ … bei KI weit oben … verlinken unten im Footer, nicht oben").
#    Je Artikel eine JSON-Datei in neu/wissen-daten/*.json (gleiches Format wie der Ratgeber der Hauptseite, kunden/handwerksmanufaktur/
#    konzept/ratgeber/). Aufbau für KI-Antworten (marketing/ratgeber/recherche/geo-ki-sichtbarkeit.md): eine Frage je Seite, Antwort
#    in den ersten 40–60 Wörtern („Kurz gesagt"), H2 als Fragen, Zahlen mit Quelle und Jahr, Tabelle, FAQ, Autor + Datum im HTML,
#    Article + FAQPage + BreadcrumbList. URL: /wissen/<slug>/.
WX_KAT = ['Monteure finden', 'Aufträge gewinnen', 'Fallstudien', 'Kosten & Ablauf']
WX_KAT_IC = {'Monteure finden': 'users', 'Aufträge gewinnen': 'bath', 'Fallstudien': 'chart', 'Kosten & Ablauf': 'calculator'}
WX_STAND = '2026-09-29'
# Querlinks auf den Ratgeber der Hauptseite (handwerksmanufaktur.digital/wissen/, gebaut im Chat „HWM Website Überarbeitung"):
# gewerkeübergreifende Fassung desselben Themas — gegenseitig verlinkt statt doppelt geschrieben.
WX_HWM = 'https://gewerke.handwerksmanufaktur.digital'
WX_QUER = {'Monteure finden': [('gesellen-monteure-finden', 'Wie findest du Gesellen und Monteure, wenn sich keiner bewirbt?'), ('stellenanzeige-bringt-nichts', 'Deine Stellenanzeige bringt nichts: Was funktioniert stattdessen?')],
           'Aufträge gewinnen': [('groessere-auftraege-statt-kleinkram', 'Wie komme ich als Handwerker an größere Aufträge und weg vom Kleinkram?'), ('bringt-werbung-fuer-handwerker-etwas', 'Bringt Werbung für Handwerker etwas?')],
           'Kosten & Ablauf': [('kosten-mitarbeitergewinnung-social-media', 'Was kostet Mitarbeitergewinnung über Facebook und Instagram?'), ('bringt-werbung-fuer-handwerker-etwas', 'Bringt Werbung für Handwerker etwas?')]}
WX_LEISTUNG = {'monteure': ('/monteure/', 'users', 'Monteure gewinnen'), 'auftraege': ('/auftraege/', 'bath', 'Aufträge gewinnen'), 'potenzial': ('/potenzialanalyse/', 'target', 'Potenzialanalyse')}

def wx_laden():
    arts = [json.loads(p.read_text(encoding='utf-8')) for p in sorted((HIER / 'wissen-daten').glob('*.json')) if not p.name.startswith('_')]
    pflicht = ('slug', 'titel', 'h1', 'beschreibung', 'kategorie', 'teaser', 'kurzantwort', 'lesezeit', 'abschnitte', 'faq', 'leistung')
    for a in arts:
        fehlt = [f for f in pflicht if not a.get(f)]
        if fehlt: raise SystemExit(f'wissen/{a.get("slug")}.json: Feld fehlt {fehlt}')
        if a['kategorie'] not in WX_KAT: raise SystemExit(f'wissen/{a["slug"]}.json: Kategorie unbekannt {a["kategorie"]}')
        if len(a['titel']) > 65: raise SystemExit(f'wissen/{a["slug"]}.json: Titel über 65 Zeichen ({len(a["titel"])})')
        if len(a['beschreibung']) > 160: raise SystemExit(f'wissen/{a["slug"]}.json: Beschreibung über 160 Zeichen ({len(a["beschreibung"])})')
    # Zeitgesteuert (Noah, 29.09.2026: „mach automatisierte veröffentlichungen"): live nur, was sein Datum erreicht hat;
    # die Vorschau /neu/ zeigt alles, Geplantes mit Vermerk. Täglich baut system/scripts/wissen_veroeffentlichen.sh neu.
    import datetime as _dt
    heute = os.environ.get('WISSEN_HEUTE') or _dt.date.today().isoformat()   # WISSEN_HEUTE=JJJJ-MM-TT nur für Tests (Simulation eines späteren Tags)
    for a in arts:
        a['geplant'] = a.get('veroeffentlicht', WX_STAND) > heute
    if LIVE: arts = [a for a in arts if not a['geplant']]
    arts.sort(key=lambda a: (WX_KAT.index(a['kategorie']), a.get('reihe', 50), a['slug']))
    return arts
WISSEN = wx_laden()

def wx_datum(d):
    j, m, t = d.split('-'); return f'{t}.{m}.{j}'

def wx_anker(h):
    s = html.unescape(re.sub('<[^>]+>', '', h)).lower().translate(str.maketrans({'ä': 'ae', 'ö': 'oe', 'ü': 'ue', 'ß': 'ss'}))
    return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', s)).strip('-')[:60]

def wx_karten_titel(h):
    """Endet ein Kartentitel auf ein Bindestrich-Wort („an Wärmepumpen-Anfragen?"), steht es sonst allein in der letzten Zeile:
    Wort davor und Bindestrich binden (Sichtprüfung 29.09.2026). Nur auf Karten — in der Artikel-H1 wäre die Gruppe am Handy zu breit."""
    return re.sub(r' (\S+)-(\S+)$', lambda m: f'&nbsp;{m.group(1)}&#8209;{m.group(2)}' if len(m.group(0)) <= 26 else m.group(0), h)

def wx_karte(a, gross=False, chip=True):
    k = 'k' if a['kategorie'] == 'Monteure finden' else ('w' if a['kategorie'] == 'Aufträge gewinnen' else 'n')
    kat = f'<span class="wx-kat">{ic(WX_KAT_IC[a["kategorie"]])}{a["kategorie"]}</span>' if chip else ''
    geplant = f'<span class="wx-geplant">geplant am {wx_datum(a["veroeffentlicht"])}</span>' if a.get('geplant') else ''
    return (f'<a class="wx-karte{" gross" if gross else ""} {k} rv" href="{u("/wissen/" + a["slug"] + "/")}">{kat}'
            f'<h3>{wx_karten_titel(a["h1"])}</h3><p>{a["teaser"]}</p><span class="wx-lese">{ic("clock")}{a["lesezeit"]} Min. Lesezeit{geplant}<span class="wx-pfeil" aria-hidden="true">{ic("arrow")}</span></span></a>')

def wx_zahlen(z):
    if not z: return ''
    def quelle(x):
        q = x.get('quelle', '')
        return f'<a class="wx-q-link" href="{x["url"]}" target="_blank" rel="noopener">{q}</a>' if x.get('url') else q
    def einheit(e):
        e = (e or '').strip()
        if not e: return ''
        return f'<small class="{"wort" if re.search(r"[A-Za-zÄÖÜäöü]", e) else "zeichen"}">{e}</small>'
    k = ''.join(f'<figure class="wx-zahl rv"><b>{x["zahl"]}{einheit(x.get("einheit"))}</b>'
                f'<figcaption>{x["text"]}<span class="wx-quelle">Quelle: {quelle(x)}</span></figcaption></figure>' for x in z)
    return f'<div class="wx-zahlen n{len(z)}">{k}</div>'

def wx_tabelle(t):
    kopfz = ''.join(f'<th scope="col">{h}</th>' for h in t['kopf'])
    lab = [html.escape(re.sub('<[^>]+>', '', h), quote=True) for h in t['kopf']]   # Spaltenname je Zelle: am Handy stapeln sich die Zeilen als Karten
    zeilen = ''.join('<tr>' + ''.join((f'<th scope="row">{c}</th>' if i == 0 else f'<td data-label="{lab[i] if i < len(lab) else ""}">{c}</td>') for i, c in enumerate(z)) + '</tr>' for z in t['zeilen'])
    unter = f'<caption>{t["titel"]}</caption>' if t.get('titel') else ''
    quelle = f'<p class="wx-tab-quelle">{t["quelle"]}</p>' if t.get('quelle') else ''
    return f'<div class="wx-tabelle rv"><div class="wx-tab-roll"><table>{unter}<thead><tr>{kopfz}</tr></thead><tbody>{zeilen}</tbody></table></div>{quelle}</div>'

WX_BILD_GESPERRT = ('sussmann-empfang-nah', 'sussmann-empfang-quer', '/noah-')

def wx_bild(b):
    """Echtes Foto aus einem Kunden-Shooting (assets/fotos), mit Bildunterschrift."""
    # Umarmung am Empfang (Sussmann) nie in Fallstudien/Artikeln — Noah, 29.09.2026: „nicht, wo sie so kuscheln"
    if any(x in b['src'] for x in WX_BILD_GESPERRT): raise SystemExit(f'Wissen: gesperrtes Foto {b["src"]}')
    pfad = REPO / b['src'].lstrip('/')
    try:
        with Image.open(pfad) as im: w, h = im.size
    except Exception:
        raise SystemExit(f'Wissen: Bild fehlt {b["src"]}')
    unter = f'<figcaption>{b["unter"]}</figcaption>' if b.get('unter') else ''
    return (f'<figure class="wx-bild rv"><img src="{b["src"]}" alt="{html.escape(b["alt"], quote=True)}" loading="lazy" width="{w}" height="{h}"'
            f' style="object-position:{b.get("pos", "50% 40%")}">{unter}</figure>')

def wx_balken(bk):
    """Balkenvergleich für Zahlen mit Quelle (z. B. 242 Tage Handwerk gegen 167 alle Berufe)."""
    hoch = max(float(w[1]) for w in bk['werte']) or 1
    zeilen = ''.join(f'<div class="wx-balken-zeile{" hervor" if (len(w) > 3 and w[3]) else ""}"><span class="wx-balken-l">{w[0]}</span>'
                     f'<span class="wx-balken-spur"><i style="--w:{max(4, round(float(w[1]) / hoch * 100))}%"></i></span><b>{w[2]}</b></div>' for w in bk['werte'])
    quelle = f'<p class="wx-tab-quelle">{bk["quelle"]}</p>' if bk.get('quelle') else ''
    return f'<figure class="wx-balken rv"><figcaption>{bk["titel"]}</figcaption><div class="wx-balken-reihe">{zeilen}</div>{quelle}</figure>'

def wx_cta(titel, satz, ziel):
    l = WX_LEISTUNG.get(ziel, WX_LEISTUNG['potenzial'])
    zweit = '' if ziel == 'potenzial' else f'<a class="btn btn-glass" href="{u(l[0])}">{ic(l[1], "ic")}{l[2]}</a>'
    return (f'<section class="wx-cta"><div class="wrap"><div class="wx-cta-karte rv"><div><p class="kick">Potenzialanalyse</p><h2 class="d">{titel}</h2><p class="lead">{satz} Das Gespräch dauert 30&nbsp;Minuten und kostet nichts.</p></div>'
            f'<div class="wx-cta-rechts"><div class="wx-cta-knoepfe"><a class="btn btn-warm" data-cta="wissen-ende" href="{u("/potenzialanalyse/")}">{ic("target", "ic")}Termin aussuchen</a>{zweit}</div>'
            f'<a class="wx-cta-noah" data-cta="wissen-telefon" href="{TEL_HREF}"><img src="/assets/team/noah.jpg" alt="" width="480" height="480"><span><b>Lieber gleich reden?</b><small>Noah direkt: {TEL}</small></span></a></div></div></div></section>')

def wx_voll(liste):
    """Jede Reihe voll, bei jeder Anzahl (Hausregel: keine halb leeren Kachelreihen). 6er-Raster: Karten belegen 2 Spalten (3 je Reihe);
    bleiben am Ende 2 übrig, belegen sie je 3, bleibt 1, belegt sie alle 6. Bei 4 Karten 2 + 2 statt 3 + 1."""
    n = len(liste)
    spans = [2] * n
    if n == 4: spans = [3] * 4
    elif n % 3 == 1: spans[-1] = 6
    elif n % 3 == 2: spans[-2:] = [3, 3]
    return ''.join(wx_karte(a, chip=False).replace('<a class="wx-karte', f'<a style="--span:{sp}" class="wx-karte', 1) for a, sp in zip(liste, spans))

def seite_wissen():
    # Keine Einstiegskarte über den Gruppen: sie ließ die Reihen darunter halb leer (3 + 2, 3 + 1). Jede Gruppe füllt ihre
    # Reihen voll: 3er-Raster bei 3/6/9 Artikeln, sonst 2er (4 = 2 + 2). Kein Kategorie-Chip auf Karten innerhalb der Gruppe.
    gruppen = ''
    for kname in WX_KAT:
        liste = [a for a in WISSEN if a['kategorie'] == kname]
        if not liste: continue
        gruppen += (f'<section class="wx-gruppe" id="{wx_anker(kname)}"><h2 class="wx-gruppe-titel rv">{ic(WX_KAT_IC[kname])}{kname}</h2>'
                    f'<div class="wx-raster wx-voll">{wx_voll(liste)}</div></section>')
    sprung = ''.join(f'<a href="#{wx_anker(k)}">{ic(WX_KAT_IC[k])}{k}</a>' for k in WX_KAT if any(a['kategorie'] == k for a in WISSEN))
    schema = [{"@type": "CollectionPage", "name": "Wissen für SHK-Betriebe", "url": f"{DOMAIN}/wissen/", "inLanguage": "de-DE",
               "hasPart": [{"@type": "Article", "headline": html.unescape(a['h1']), "url": f"{DOMAIN}/wissen/{a['slug']}/"} for a in WISSEN]},
              {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Start", "item": f"{DOMAIN}/"},
                                                              {"@type": "ListItem", "position": 2, "name": "Wissen", "item": f"{DOMAIN}/wissen/"}]}]
    h = kopf('Wissen für SHK-Betriebe: Monteure finden, Aufträge gewinnen', 'Ratgeber für SHK-Betriebe: wie du Anlagenmechaniker findest, woher Bad- und Wärmepumpen-Anfragen kommen und was Recruiting und Anzeigen kosten.', '/wissen/', schema_extra=schema)
    body = (f'<section class="hero wx-hero" id="start" style="padding-bottom:0"><div class="wrap"><p class="kick rv">Wissen</p>'
            f'<h1 class="h-xl rv" data-d="1">Was SHK&#8209;Betriebe<br> <span class="em k">am häufigsten fragen.</span></h1>'
            f'<p class="lead rv" data-d="2">{WX_HUB_LEAD}</p></div></section>'
            f'<section class="sec wx-uebersicht"><div class="wrap"><nav class="wx-sprung rv" aria-label="Themen">{sprung}</nav>{gruppen}</div></section>')
    body += wx_cta('Deine Frage war <span class="em w">nicht dabei?</span>', 'In 30 Minuten klären wir, was in deinem Umkreis an Bewerbungen oder Anfragen drin ist. Die Antworten bekommst du von Noah.', 'potenzial')
    return h + body + fuss()
WX_HUB_LEAD = 'Die Fragen aus unseren Gesprächen mit SHK-Inhabern: wie du Monteure findest, woher Bad- und Wärmepumpen-Anfragen kommen und was das kostet. Mit Zahlen aus unseren Kampagnen und amtlichen Statistiken.'

WX_MITTE = {'Monteure finden': ('Wie viele Bewerbungen sind in deinem Umkreis drin?', 'users'),
            'Aufträge gewinnen': ('Wie viele Bad-Anfragen sind in deinem Umkreis drin?', 'bath'),
            'Fallstudien': ('Was wäre bei deinem Betrieb drin?', 'chart'),
            'Kosten & Ablauf': ('Was wäre in deinem Umkreis drin?', 'calculator')}
def wx_mitte(kat):
    t, i = WX_MITTE.get(kat, WX_MITTE['Kosten & Ablauf'])
    return (f'<aside class="wx-mitte rv"><span class="wx-mitte-ic">{ic(i)}</span><div><b>{t}</b><p>In der Potenzialanalyse rechnen wir es für deinen Umkreis durch. Das Gespräch dauert 30 Minuten und kostet nichts.</p></div>'
            f'<a class="btn btn-warm" data-cta="wissen-mitte" href="{u("/potenzialanalyse/")}">{ic("calendar", "ic")}Termin aussuchen</a></aside>')

def seite_wissen_artikel(a):
    nach_slug = {x['slug']: x for x in WISSEN}
    abschnitte, inhalt = '', ''
    for ab in a['abschnitte']:
        an = wx_anker(ab['h2'])
        inhalt += f'<li><a href="#{an}">{ab["h2"]}</a></li>'
        teil = f'<h2 id="{an}">{ab["h2"]}</h2>{ab["html"]}'
        if ab.get('bild'): teil += wx_bild(ab['bild'])
        if ab.get('balken'): teil += wx_balken(ab['balken'])
        if ab.get('zahlen'): teil += wx_zahlen(ab['zahlen'])
        if ab.get('tabelle'): teil += wx_tabelle(ab['tabelle'])
        if ab.get('zitat'): teil += f'<blockquote class="wx-zitat rv"><p>„{ab["zitat"]["text"]}“</p><cite>{ab["zitat"]["wer"]}</cite></blockquote>'
        abschnitte += f'<section class="wx-teil">{teil}</section>'
        if len(abschnitte) and ab is a['abschnitte'][min(1, len(a['abschnitte']) - 1)]:
            abschnitte += wx_mitte(a['kategorie'])   # Handlungsaufforderung mitten im Artikel, öffnet den kurzen Rechner (Noah, 29.09.2026: „teils call to action oder kurzem Kontaktformular")
    inhalt += '<li><a href="#fragen">Häufige Fragen</a></li>'
    fragen = ''.join(f'<details class="faq-item"{" open" if i == 0 else ""}><summary>{q}<i aria-hidden="true">+</i></summary><div class="a"><p>{x}</p></div></details>' for i, (q, x) in enumerate(a['faq']))
    l = WX_LEISTUNG.get(a['leistung'], WX_LEISTUNG['potenzial'])
    verwandt = [nach_slug[s] for s in a.get('verwandt', []) if s in nach_slug and s != a['slug']][:3]
    for x in [x for x in WISSEN if x['kategorie'] == a['kategorie']] + WISSEN:
        if len(verwandt) >= 3: break
        if x is not a and x not in verwandt: verwandt.append(x)
    quellen = a.get('quellen', [])
    qliste = ''.join(f'<li><a href="{q["url"]}" target="_blank" rel="noopener">{q["name"]}</a></li>' for q in quellen)
    kopfteil = (f'<section class="wx-kopf"><div class="wrap wx-schmal"><nav class="wx-brot" aria-label="Brotkrumen"><a href="{u("/")}">Start</a><span aria-hidden="true">›</span><a href="{u("/wissen/")}">Wissen</a><span aria-hidden="true">›</span><span>{a["kategorie"]}</span></nav>'
                f'<p class="kick">{a["kategorie"]}</p><h1 class="wx-h1">{a["h1"]}</h1><p class="lead">{a["teaser"]}</p>'
                f'<div class="wx-meta"><img src="/assets/team/noah.jpg" alt="Noah Seelau" width="480" height="480"><span class="wx-autor"><b>Noah Seelau</b><small>Inhaber der HandwerksManufaktur, seit 2019 nur Handwerk</small></span>'
                f'<span class="wx-meta-rest"><span>{ic("calendar")}Aktualisiert {wx_datum(a.get("aktualisiert") or a.get("veroeffentlicht", WX_STAND))}</span><span>{ic("clock")}{a["lesezeit"]} Min. Lesezeit</span></span></div></div></section>')
    kern = (f'<section class="wx-inhalt"><div class="wrap wx-raster-artikel"><aside class="wx-seite"><nav class="wx-toc" aria-label="Inhalt"><p>Inhalt</p><ol>{inhalt}</ol></nav>'
            f'<a class="wx-leistung" data-cta="wissen-leistung" href="{u(l[0])}">{ic(l[1])}<span><small>Passende Leistung</small><b>{l[2]}</b></span></a></aside>'
            f'<article class="wx-text"><div class="wx-kurz rv"><b>Kurz gesagt</b><p>{a["kurzantwort"]}</p></div>{wx_bild(a["bild"]) if a.get("bild") else ""}{wx_zahlen(a.get("zahlen"))}{abschnitte}'
            f'<section class="wx-teil wx-fragen" id="fragen"><h2>Häufige Fragen</h2><div class="faq-liste">{fragen}</div></section>'
            + (f'<section class="wx-teil wx-quellen"><h2>Quellen</h2><ol>{qliste}</ol></section>' if qliste else '')
            + '<section class="wx-teil wx-quer"><h2>Für alle Gewerke</h2><p>Dieselben Fragen aus Sicht aller Handwerksbetriebe, im Ratgeber der HandwerksManufaktur:</p><ul>' + ''.join(f'<li><a href="{WX_HWM}/{sl}/">{t}</a></li>' for sl, t in WX_QUER.get(a['kategorie'], [])) + f'<li><a href="{WX_HWM}/wissen/">Alle Ratgeber für Handwerksbetriebe</a></li></ul></section>'
            + '<p class="wx-entstehung">Grundlage sind unsere Gespräche mit SHK-Inhabern und die Zahlen aus unseren Kampagnen, ergänzt um die genannten Quellen. Geschrieben von Noah Seelau mit Unterstützung von KI, jede Zahl ist geprüft.</p>'
            + '</article></div></section>')
    weiter = (f'<section class="sec wx-weiter"><div class="wrap"><div class="sec-kopf"><div><p class="kick rv">Weiterlesen</p><h2 class="d rv">Das fragen Betriebe <span class="em k">als Nächstes.</span></h2></div></div>'
              f'<div class="wx-raster">{"".join(wx_karte(x) for x in verwandt)}</div></div></section>')
    url = f"{DOMAIN}/wissen/{a['slug']}/"
    autor = {"@type": "Person", "name": "Noah Seelau", "jobTitle": "Inhaber", "url": f"{DOMAIN}/ueber-uns/", "image": f"{DOMAIN}/assets/team/noah.jpg",
             "worksFor": {"@id": "https://handwerksmanufaktur.digital/#organization"}}
    art = {"@type": "Article", "headline": html.unescape(a['h1']), "description": a['beschreibung'], "author": autor, "publisher": {"@id": "https://handwerksmanufaktur.digital/#organization"},
           "datePublished": a.get('veroeffentlicht', WX_STAND), "dateModified": a.get('aktualisiert') or a.get('veroeffentlicht', WX_STAND), "mainEntityOfPage": url, "inLanguage": "de-DE",
           "image": f"{DOMAIN}/og-shk-0512.jpg", "about": a['kategorie'], "audience": {"@type": "BusinessAudience", "audienceType": "SHK-Betriebe (Sanitär, Heizung, Klima)"}}
    if quellen: art["citation"] = [q['url'] for q in quellen]
    schema = [art] + faq_schema(a['faq']) + [
              {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Start", "item": f"{DOMAIN}/"},
                                                              {"@type": "ListItem", "position": 2, "name": "Wissen", "item": f"{DOMAIN}/wissen/"},
                                                              {"@type": "ListItem", "position": 3, "name": html.unescape(a['h1']), "item": url}]}]
    h = kopf(a['titel'], a['beschreibung'], f"/wissen/{a['slug']}/", schema_extra=schema)
    cta_t = a.get('cta_titel') or 'Was ist in deinem <span class="em w">Umkreis drin?</span>'
    cta_s = a.get('cta_satz') or 'In 30 Minuten rechnen wir durch, was bei dir an Bewerbungen oder Anfragen drin ist.'
    return h + kopfteil + kern + weiter + wx_cta(cta_t, cta_s, a['leistung']) + fuss()

# ── Regionen (30.09.2026) ──────────────────────────────────────────────────
# Noah, 30.09.2026: „… mit Unterseiten … regional oder in Bayern … dasselbe Prinzip anwenden [wie die Stadt-/Gewerkseiten der
# Hauptseite] … die bestehenden Seiten … nichts mehr unbedingt anfassen“. Prinzip (systeme/stadt-und-gewerkseiten.md): eigene Sätze je
# Seite, nur belegte Zahlen und Namen (Senftleben, Erwin Schmidt & Sohn, Sussmann, Klaß; alle anderen anonym), Ortstext mit Substanz,
# FAQ in Aussageform, Querverweise, nicht im Menü (nur Sitemap, llms.txt, eine Zeile im Fuß). Keine Klima-Seite: kein Kunde, kein Beleg.
# Belege: Kundenzahlen aus clickup_kunden (121 Betriebe, 109 mit bayerischer PLZ; 38 im Umkreis von 40 km um München, 5 davon SHK),
# Zitate aus den Close-Transkripten (voc_mine.py), Fallzahlen aus neu/wissen-daten/fallstudie-*.json.
REGIONEN = [
  {'slug': 'bayern', 'name': 'Bayern', 'krumen': 'Bayern',
   'titel': 'SHK-Betriebe in Bayern: Monteure und Aufträge aus dem Umkreis',
   'beschreibung': 'Monteure und Bad-Anfragen für SHK-Betriebe in Bayern: Anzeigen im eigenen Umkreis, Fotos aus dem Betrieb. Mit Zahlen aus Türkenfeld und Kirchheim.',
   'gebiet': [{"@type": "State", "name": "Bayern"}],
   'kick': 'Für SHK-Betriebe in Bayern', 'warm': False,
   'h1': 'Monteure und Bad&#8209;Aufträge für SHK&#8209;Betriebe <span class="em k">in Bayern.</span>',
   'lead': 'Wir drehen in deinem Betrieb, und die Anzeigen sehen nur Leute rund um deinen Firmensitz. Vor jeder Bewerbung und Anfrage stehen Filterfragen. So läuft es in Türkenfeld, in Kirchheim bei München und in der Oberpfalz.',
   'phones': [('/assets/funnels/sussmann-leadgen-hero.jpg', 'Aufträge · Sussmann GmbH', '#F5762B', 'rechts', '0s')],
   'ort_kick': 'Bayern aus unserer Arbeit', 'ort_h2': 'Neun von zehn unserer Kunden sitzen <span class="em k">in Bayern.</span>',
   'ort_lead': 'Seit 2019 arbeiten wir mit Handwerksbetrieben, die meisten davon zwischen Augsburg und München. Für SHK-Betriebe suchen wir hier Monteure und holen Bad-Anfragen, direkt vor München genauso wie auf dem Land in der Oberpfalz.',
   'karten': [('pin', 'Nur rund um deinen Betrieb', 'Bei Sussmann sehen die Anzeigen nur Leute im Umkreis von 30&nbsp;km um Kirchheim. Beim Betrieb in der Oberpfalz sind es ebenfalls 30&nbsp;km um den Firmensitz. Wie groß dein Kreis sein muss, rechnen wir für deine Postleitzahl aus.'),
              ('camera', 'Fotos aus deinem Betrieb', 'In Türkenfeld standen die eigenen Monteure am Firmenwagen, in Kirchheim Patrick und Mirjana im Lager. Wer die Anzeige sieht, erkennt einen Betrieb aus seiner Gegend.'),
              ('users', 'Wer passt, zeigt sich vorher', 'Klaß hat vor jeder Bewerbung gefragt, ob jemand schon im Heizungsbau, in der Anlagenmechanik oder Elektrik gearbeitet hat. 16 von 35 Bewerbern sagten Ja.')],
   'fall_kick': 'Drei Betriebe aus Bayern', 'fall_h2': '35 Bewerbungen in Türkenfeld, <span class="em w">ein Bad-Auftrag in Kirchheim.</span>',
   'fall_lead': 'Ein Obermonteur für die Baustelle, Bad-Anfragen aus dem Osten von München und aus Stadtbergen bei Augsburg. Die Zahlen stammen aus den Kampagnen selbst.',
   'faelle': ['klass', 'sussmann', 'stimpfle'],
   'fall_text': {'klass': 'Türkenfeld liegt im Landkreis Fürstenfeldbruck, zwischen Ammersee und München. Gesucht war 2024 ein Anlagenmechaniker, der als Obermonteur auch die Bauleitung übernimmt. Die Anzeigen liefen rund um Türkenfeld und zeigten eigene Projekte, ein festes Team und die 4-Tage-Woche. 16 der 35 Bewerber hatten schon im Fach gearbeitet.',
                 'sussmann': 'Die Erich Sussmann GmbH in Kirchheim bei München wirbt seit dem 4. September für Badsanierung, im Umkreis von 30&nbsp;km. In den Anzeigen stehen Patrick und Mirjana Wähnl selbst. Der erste Auftrag über 12.000&nbsp;€ kam nach gut zwei Wochen. Als Nächstes plant der Betrieb eine eigene Strecke für Wärmepumpe und Klima.',
                 'stimpfle': 'Stimpfle Sanitär- und Heizungstechnik sitzt in Stadtbergen, direkt westlich von Augsburg. Bis dahin lief viel über Hausverwaltungen. Seit Ende Oktober laufen Anzeigen für Badsanierung im Umkreis, mit Yannick Stimpfle selbst vor der Kamera. „Sie haben mich halt in Instagram gesehen, haben sich die Webseite angeschaut und haben das gut gefunden“, sagt er über die neuen Kunden.'},
   'extra_kick': 'Abseits der Städte', 'extra_h2': 'Du musst nicht zahlen <span class="em k">wie in München.</span>',
   'extra': '<p>Diesen Gedanken hören wir oft von Betrieben auf dem Land. Der Inhaber eines Metallbaubetriebs sagte uns im September: „(…) wir sind im ländlichen Raum, da verdient man natürlich auch nicht so viel wie in München oder in Stuttgart.“</p><p>Monteure wechseln trotzdem, wenn der Alltag passt. Klaß hat mit eigenen Projekten, festem Team und 4-Tage-Woche geworben. Im Landkreis Schwandorf in der Oberpfalz haben wir im September bei einem SHK-Betrieb gedreht. Dort suchen wir einen Anlagenmechaniker, mit dem eigenen Team im Bild und im Umkreis von 30&nbsp;km.</p>',
   'mitte': ('Wie viele Monteure oder Bad-Anfragen sind in deinem Landkreis drin?', 'users'),
   'fragen': [('Wir sitzen in Bayern, ihr in Paphos.', 'Unser Firmensitz ist Paphos auf Zypern. Für Fotos und Videos kommt unser Fotograf zu dir in den Betrieb, so wie nach Türkenfeld und Kirchheim bei München. Das Erstgespräch läuft am Telefon oder per Video.'),
              ('Bei uns auf dem Land ist der Umkreis zu klein.', 'Das rechnen wir vor dem Start durch. In der Potenzialanalyse schauen wir für deine Postleitzahl, wie viele Leute im Umkreis erreichbar sind. Reicht es nicht, sagen wir es dir, bevor du einen Euro ausgibst.'),
              ('Wir zahlen keine Münchner Löhne.', 'Für die Anzeige musst du das auch nicht. Ein Monteur schaut darauf, wer im Team ist, wie weit die Baustellen weg sind und wann Feierabend ist. Genau das zeigen wir mit deinen Leuten im Bild.'),
              ('Wir wollen bald starten.', 'Zwischen Erstgespräch und erster Anzeige liegen rund zwei Wochen, dazwischen der Fototermin bei dir. Bewerbungen kommen oft schon in den ersten 24 Stunden nach dem Start.'),
              ('Ich will erst die Zahl für meinen Umkreis sehen.', 'Dann such dir einen Termin für die Potenzialanalyse aus. In 30 Minuten rechnen wir für deine Postleitzahl durch, was in deinem Umkreis drin ist.')],
   'lesen': ['anlagenmechaniker-finden', 'attraktiv-fuer-monteure', 'badsanierung-anfragen'], 'lesen_h2': 'Monteure und Bäder <span class="em k">zum Nachlesen.</span>',
   'nachbarn': ['muenchen', 'baden-wuerttemberg'],
   'schluss': ('Wie viel geht in deinem <span class="em w">Landkreis?</span>', 'In 30 Minuten rechnen wir für deine Postleitzahl durch, wie viele Monteure oder Bad-Anfragen im Umkreis erreichbar sind.')},

  {'slug': 'muenchen', 'name': 'Raum München', 'krumen': 'Raum München',
   'titel': 'SHK-Marketing München: Monteure und Bad-Aufträge im Umland',
   'beschreibung': 'Für SHK-Betriebe in München, im Landkreis München und rund um Fürstenfeldbruck: Monteure und Bad-Anfragen aus dem Umkreis, den du anfahren willst.',
   'gebiet': [{"@type": "City", "name": "München"}, {"@type": "AdministrativeArea", "name": "Landkreis München"}, {"@type": "AdministrativeArea", "name": "Landkreis Fürstenfeldbruck"}],
   'kick': 'Für SHK-Betriebe im Raum München', 'warm': True,
   'h1': 'Monteure und Bad&#8209;Aufträge im <span class="em w">Raum München.</span>',
   'lead': 'Für SHK-Betriebe in der Stadt, im Landkreis München und rund um Fürstenfeldbruck. Die Anzeigen laufen nur so weit, wie du zum Kunden fahren willst, und zeigen deine eigenen Leute.',
   'phones': [('/assets/funnels/sussmann-leadgen-hero.jpg', 'Badsanierung · Sussmann GmbH', '#F5762B', 'rechts', '0s')],
   'ort_kick': 'Was im Raum München anders ist', 'ort_h2': 'Um jeden guten Monteur <span class="em k">wird geworben.</span>',
   'ort_lead': 'Ein SHK-Inhaber aus München erzählte uns im März: „(…) hier in München gibt es Kopfgelder, bis zu 5000 Euro werden geboten (…)“. Wer hier sucht, braucht Leute, die gerade nicht suchen. Die erreichen wir abends am Handy, im Umkreis deines Betriebs.',
   'karten': [('pin', 'Umkreis nach Fahrzeit', 'Patrick Wähnl von Sussmann: „Wenn es jetzt nur fünf Minuten weg ist, dann kann man das mal spontaner machen, als wenn es eine halbe Stunde weg ist.“ Seitdem fragt sein Formular nach Postleitzahl und Ort.'),
              ('map', '38 Betriebe rund um München', 'Mit 38 Betrieben im Umkreis von 40&nbsp;km um München haben wir schon gearbeitet, fünf davon SHK. Von Türkenfeld im Westen bis Kirchheim im Osten.'),
              ('bath', 'Anfragen, die nur dir gehören', 'Eine Anfrage aus deiner Kampagne geht an deinen Betrieb und an keinen zweiten. Bei Sussmann wurde rund jede zweite Anfrage zum Termin vor Ort.')],
   'fall_kick': 'Aus dem Münchner Umland', 'fall_h2': 'Kirchheim im Osten, <span class="em w">Türkenfeld im Westen.</span>',
   'fall_lead': 'Zwei SHK-Betriebe, rund 15 und rund 35 Kilometer vom Marienplatz entfernt. Der eine holt Bäder, der andere suchte einen Obermonteur.',
   'faelle': ['sussmann', 'klass'],
   'fall_text': {'sussmann': 'Kirchheim liegt östlich von München, der Umkreis von 30&nbsp;km reicht bis in die Stadt. Seit dem 4. September laufen dort Anzeigen für Badsanierung, mit Patrick und Mirjana Wähnl vor der Kamera. „Am Anfang war es extrem“, sagt Patrick über die ersten Tage. An einem einzigen Tag der ersten Woche gingen sechs Anfragen ein.',
                 'klass': 'Heizung-Sanitär Klaß sitzt in Türkenfeld, am westlichen Rand des Landkreises Fürstenfeldbruck. Für die Stelle als Obermonteur mit Bauleitung zeigten die Anzeigen das eigene Team am Firmenwagen. Vor jeder Bewerbung stand die Frage nach Erfahrung im Heizungsbau, in der Anlagenmechanik oder Elektrik.'},
   'extra_kick': '', 'extra_h2': '', 'extra': '',
   'mitte': ('Wie viele Bad-Anfragen sind rund um deinen Betrieb drin?', 'bath'),
   'fragen': [('In München sucht jeder Betrieb Monteure.', 'Deshalb zählt, wen du erreichst. Die Anzeigen sehen auch Monteure, die in Arbeit sind und keine Stellenportale öffnen. Vor der Bewerbung klären Filterfragen Erfahrung, Führerschein und Entfernung.'),
              ('Ich will keine Anfragen aus der ganzen Stadt.', 'Der Umkreis richtet sich nach deiner Fahrzeit. Bei Sussmann sind es 30&nbsp;km um Kirchheim, und das Formular fragt nach Postleitzahl und Ort. So weißt du vor dem Rückruf, wie weit der Kunde weg wohnt.'),
              ('Ihr kennt die Gegend doch gar nicht.', 'Mit 38 Betrieben im Umkreis von 40&nbsp;km um München haben wir schon gearbeitet, im Landkreis Fürstenfeldbruck seit 2024 auch mit SHK-Betrieben. Für die Fotos kommt unser Fotograf zu dir.'),
              ('Wir haben gerade genug Aufträge.', 'Dann läuft die Kampagne klein, auf Wunsch mit ein, zwei Aufträgen im Monat. So kennen dich die Leute im Umkreis schon, wenn das nächste Bad ansteht.'),
              ('Wir brauchen die Leute schnell.', 'Vom Erstgespräch bis zur ersten Anzeige vergehen rund zwei Wochen. Bei Sussmann stand der erste Auftrag über 12.000&nbsp;€ nach gut zwei Wochen Kampagne.')],
   'lesen': ['kosten-mitarbeitergewinnung', 'passende-bewerber', 'waermepumpen-anfragen'], 'lesen_h2': 'Was Betriebe im Umland <span class="em k">noch fragen.</span>',
   'nachbarn': ['bayern', 'baden-wuerttemberg'],
   'schluss': ('Wie weit willst du <span class="em w">fahren?</span>', 'Sag uns deine Postleitzahl und wie weit du zum Kunden fährst. In 30 Minuten rechnen wir durch, was in diesem Umkreis an Monteuren und Bädern drin ist.')},

  {'slug': 'baden-wuerttemberg', 'name': 'Baden-Württemberg', 'krumen': 'Baden-Württemberg',
   'titel': 'SHK-Betriebe in Baden-Württemberg: Monteure und Bad-Aufträge',
   'beschreibung': 'Recruiting und Bad-Anfragen für SHK-Betriebe in Baden-Württemberg: Senftleben in Ehingen und Erwin Schmidt & Sohn in Sindelfingen mit ihren Zahlen.',
   'gebiet': [{"@type": "State", "name": "Baden-Württemberg"}],
   'kick': 'Für SHK-Betriebe in Baden-Württemberg', 'warm': True,
   'h1': 'Bad&#8209;Anfragen und Monteure <span class="em w">in Baden-Württemberg.</span>',
   'lead': 'Senftleben Haustechnik in Ehingen holt so Bad-Anfragen aus 25&nbsp;km Umkreis. Erwin Schmidt &amp; Sohn in Sindelfingen hat so einen Anlagenmechaniker für den Kundendienst gefunden. Beide Inhaber erzählen es im Video.',
   'phones': [(bildschirm_oben('/assets/funnels/erwin-schmidt-jobs-full.jpg'), 'Monteure · Erwin Schmidt &amp; Sohn', '#1E90E8', 'links', '0s'),
              (bildschirm_oben('/assets/funnels/senftleben-leadgen-full.jpg'), 'Aufträge · Senftleben Haustechnik', '#F5762B', 'rechts', '0s')],
   'ort_kick': 'Zwei Lagen, ein Aufbau', 'ort_h2': 'Von der Donau bis <span class="em k">vor Stuttgart.</span>',
   'ort_lead': 'Ehingen liegt im Alb-Donau-Kreis, Sindelfingen im Landkreis Böblingen. Meike Bürkle von Erwin Schmidt &amp; Sohn beschreibt ihre Lage so: „Stuttgart ist 20 Kilometer von hier weg, also wir sind hier nicht auf dem Dorf.“ Rund um Ehingen ist es ländlich, und trotzdem kamen in 25&nbsp;km Umkreis 125.000 Aufrufe zusammen.',
   'karten': [('pin', '25 km um Ehingen', 'So weit laufen die Bad-Anzeigen von Senftleben. Eine Anfrage wurde abgesagt, weil sie über eine halbe Stunde entfernt lag. Der Umkreis richtet sich danach, wie weit du fahren willst.'),
              ('van', 'Vorher: QR-Code am Firmenwagen', 'Erwin Schmidt &amp; Sohn hatte es mit Aufklebern auf den Firmenwagen und der Stelle auf der eigenen Webseite versucht. Florian Schmidt: „Hat aber nicht so wirklich was gebracht.“'),
              ('users', 'Fragen vor der Bewerbung', 'In Sindelfingen fragte der Funnel nach Ausbildung, Führerschein und Vollzeit. So wusste der Betrieb vor dem ersten Anruf, mit wem er spricht.')],
   'fall_kick': 'Zwei Betriebe aus Baden-Württemberg', 'fall_h2': 'Ausgelastet in Ehingen, <span class="em k">gesucht in Sindelfingen.</span>',
   'fall_lead': 'Ein Betrieb mit vollem Kalender, der trotzdem wirbt, und einer, der einen Anlagenmechaniker für den Kundendienst brauchte. Beide Inhaber im Video.',
   'faelle': ['senftleben', 'ess'],
   'fall_text': {'senftleben': 'Senftleben Haustechnik ist Meisterbetrieb in dritter Generation in Ehingen an der Donau. Seit Juli 2026 laufen Anzeigen für Badsanierung im Umkreis von 25&nbsp;km, mit Benjamin Senftleben selbst vor der Kamera. Nach zwei Monaten standen 21 Bad-Anfragen und über 10 Vor-Ort-Termine. Danach ging der Betrieb denselben Weg für eine Bürostelle: 21 Bewerbungen in 18 Tagen.',
                 'ess': 'Erwin Schmidt &amp; Sohn in Sindelfingen suchte im Sommer 2026 einen Anlagenmechaniker SHK, der allein zum Kunden fährt und Störungen findet. Die Anzeigen liefen im Juli vier Wochen lang rund um Sindelfingen, mit dem eigenen Team im Bild. Der neue Kollege hat Mitte August im Kundendienst angefangen.'},
   'extra_kick': '', 'extra_h2': '', 'extra': '',
   'mitte': ('Wie viele Bewerbungen sind rund um deinen Betrieb drin?', 'users'),
   'fragen': [('Die meisten eurer Kunden sitzen in Bayern.', 'Stimmt, neun von zehn. Gearbeitet wird überall gleich: Fotos in deinem Betrieb, Anzeigen in deinem Umkreis. In Ehingen und Sindelfingen lief es genau so, mit den Zahlen auf dieser Seite.'),
              ('Wir sitzen nah an Stuttgart, da ist der Markt leer.', 'In Sindelfingen kamen trotzdem 25 Bewerbungen in 4 Wochen. Dort zählt, dass man den Betrieb in der Anzeige erkennt, mit dem eigenen Team am Firmenwagen.'),
              ('Wir sind ausgelastet.', 'Benjamin Senftleben auch. „Aufträge haben wir jetzt aktuell genügend“, sagt er, und wirbt weiter, damit der Name im Kopf bleibt, wenn das nächste Bad ansteht. Die Menge regeln wir, auf Wunsch ein, zwei Aufträge im Monat.'),
              ('Die Stelle ist im Büro, nicht auf der Baustelle.', 'Das geht genauso. Senftleben hat so eine Stelle in Lohn- und Buchhaltung besetzt, mit 21 Bewerbungen in 18 Tagen.'),
              ('Wie läuft der Start?', 'Nach dem Erstgespräch kommt der Fototermin bei dir, die ersten Anzeigen laufen nach rund zwei Wochen.')],
   'lesen': ['ausgelastet-werbung', 'anfragen-durch-werbung', 'kosten-offene-stelle'], 'lesen_h2': 'Weiter im <span class="em k">Ratgeber.</span>',
   'nachbarn': ['bayern', 'muenchen'],
   'schluss': ('Was geht in deinem <span class="em k">Umkreis?</span>', 'In 30 Minuten rechnen wir für deinen Ort durch, wie viele Bewerbungen oder Bad-Anfragen realistisch sind. Reicht es nicht, sagen wir es dir.')},
]
REGION_SLUGS = {r['slug']: r for r in REGIONEN}

def region_fall(art, absatz):
    """Fallstudie mit eigenem Absatz je Regionsseite (Zahlen gleich, Sätze eigen — Prinzip der Stadtseiten)."""
    if art == 'klass':
        return fall_gross(KLASS_LOGO, 'Heizung-Sanitär Klaß GmbH', 'Türkenfeld · Monteure 2024', 'Heizung-Sanitär Klaß', '/assets/fotos/klass-werkbank.jpg', '', '', '35 Bewerbungen für einen Heizungsbauer.', absatz, [('35', 'Bewerbungen'), ('16', 'mit Erfahrung im Fach'), ('SHK', 'Stelle: Anlagenmechaniker')], 'k', 'Zwei Monteure von Heizung-Sanitär Klaß am Firmenwagen', '50% 30%')
    if art == 'sussmann':
        return fall_gross(SUS_LOGO, 'Patrick Wähnl', 'Geschäftsführer, Erich Sussmann GmbH, Kirchheim bei München', 'Erich Sussmann GmbH', '/assets/fotos/sussmann-lager-scharf.jpg', '/assets/testimonial/sussmann-testimonial.mp4', '2:57', '„Ich habe gedacht, ja gut, es werden wahrscheinlich schon so 10, 15 Anfragen sein, aber was es dann tatsächlich war, war ja dann viel, viel mehr.“', absatz, [('39', 'Bad-Anfragen in 2 Monaten'), ('14', 'Vor-Ort-Termine'), ('12.000&nbsp;€', 'Erster Auftrag nach gut 2 Wochen')], 'w', 'Patrick und Mirjana Wähnl im Lager der Erich Sussmann GmbH', '40% 35%')
    if art == 'stimpfle':
        return fall_gross(STI_LOGO, 'Yannick Stimpfle', 'Inhaber, Stimpfle Sanitär- und Heizungstechnik, Stadtbergen', 'Stimpfle Sanitär & Heizung', '/assets/fotos/stimpfle-team-werkstatt.jpg', '/assets/testimonial/stimpfle-testimonial.mp4', '2:03', '„Seit wir es geschaltet haben, ist die Auftragslage deutlich hochgegangen.“', absatz, [('27', 'Bad-Anfragen in 7 Wochen'), ('8', 'Vor-Ort-Termine'), ('31.000&nbsp;€', 'Größtes Angebot, ca.')], 'w', 'Yannick Stimpfle mit zwei Monteuren in der Werkstatt in Stadtbergen', '50% 25%', anker='fallstudie-stimpfle')
    if art == 'senftleben':
        return fall_gross(SEN_LOGO, 'Benjamin Senftleben', 'Inhaber, Senftleben Haustechnik, Ehingen', 'Senftleben Haustechnik', '/assets/testimonial/senftleben-testimonial-poster.jpg', '/assets/testimonial/senftleben-testimonial.mp4', '1:59', '„Dass so schnell so viele Anfragen kommen, hätte ich nicht gedacht.“', absatz, [('125.000', 'Aufrufe im 25-km-Umkreis'), ('21', 'Bad-Anfragen über den Funnel'), ('10<span class="plus">+</span>', 'Vor-Ort-Termine in 2 Monaten')], 'w', 'Fallstudie Senftleben Haustechnik, Ehingen: 21 Bad-Anfragen in 2 Monaten')
    return fall_gross(ESS_LOGO, 'Florian Schmidt', 'Geschäftsführer, Erwin Schmidt &amp; Sohn GmbH, Sindelfingen', 'Erwin Schmidt & Sohn', '/assets/testimonial/ess-testimonial-poster.jpg', '/assets/testimonial/ess-testimonial.mp4', '2:20', '„Wir haben nur nicht gedacht, dass es so viele sind.“', absatz, [('25', 'Bewerbungen'), ('4', 'Wochen Kampagnen-Laufzeit'), ('1', 'Stelle besetzt: Anlagenmechaniker SHK')], '', 'Fallstudie Erwin Schmidt & Sohn, Sindelfingen: 25 Bewerbungen in 4 Wochen')

def seite_region(r):
    url = f"{DOMAIN}/{r['slug']}/"
    schema = [{"@type": "Service", "name": f"Recruiting und Auftragsgewinnung für SHK-Betriebe: {r['name']}", "serviceType": "Marketing für SHK-Betriebe (Recruiting von Monteuren, Anfragen für Badsanierung und Wärmepumpe)",
               "provider": {"@id": "https://handwerksmanufaktur.digital/#organization"}, "areaServed": r['gebiet'], "url": url, "description": r['beschreibung'],
               "audience": {"@type": "BusinessAudience", "audienceType": "SHK-Betriebe (Sanitär, Heizung, Klima)"}}] + faq_schema(r['fragen']) + [
              {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Start", "item": f"{DOMAIN}/"},
                                                              {"@type": "ListItem", "position": 2, "name": r['krumen'], "item": url}]}]
    h = kopf(r['titel'], r['beschreibung'], f"/{r['slug']}/", dunkel=True, schema_extra=schema)
    telefone = ''.join(phone(*p) for p in r['phones'])
    body = uhero(r['kick'], r['h1'], r['lead'], 'Termin aussuchen', u('/potenzialanalyse/'), 'btn-warm' if r['warm'] else 'btn-kalt', telefone, warm=r['warm']).replace('target="_blank" rel="noopener">', 'data-cta="region-hero">', 1)
    body += f'''<section class="sec" id="region"><div class="wrap">
  <div class="sec-kopf"><div><p class="kick k rv">{r['ort_kick']}</p><h2 class="d rv">{r['ort_h2']}</h2></div><p class="lead rv">{r['ort_lead']}</p></div>
  {vorteile([('', ic(k), t, p) for k, t, p in r['karten']])}
</div></section>'''
    faelle = ''.join(f'<div class="fall-abstand">{region_fall(a, r["fall_text"][a])}</div>' if i else region_fall(a, r['fall_text'][a]) for i, a in enumerate(r['faelle']))
    t, i = r['mitte']
    mitte = (f'<aside class="wx-mitte rv"><span class="wx-mitte-ic">{ic(i)}</span><div><b>{t}</b><p>In der Potenzialanalyse rechnen wir es für deine Postleitzahl durch. Das Gespräch dauert 30 Minuten und kostet nichts.</p></div>'
             f'<a class="btn btn-warm" data-cta="region-mitte" href="{u("/potenzialanalyse/")}">{ic("calendar", "ic")}Termin aussuchen</a></aside>')
    body += f'''<section class="sec" id="fallstudie" style="padding-top:0"><div class="wrap"><div class="sec-kopf"><div><p class="kick w rv">{r['fall_kick']}</p><h2 class="d rv">{r['fall_h2']}</h2></div><p class="lead rv">{r['fall_lead']}</p></div>{faelle}{mitte}</div></section>'''
    if r['extra']:
        body += f'''<section class="sec region-extra" style="padding-top:0"><div class="wrap"><div class="sec-kopf"><div><p class="kick k rv">{r['extra_kick']}</p><h2 class="d rv">{r['extra_h2']}</h2></div><div class="lead rv region-text">{r['extra']}</div></div></div></section>'''
    body += faq(r['fragen'], f'{r["krumen"].replace("Raum ", "")}: kurz <span class="em k">gefragt.</span>')
    nach = {x['slug']: x for x in WISSEN}
    karten = ''.join(wx_karte(nach[s]) for s in r['lesen'] if s in nach)
    quer = ''.join(f'<a class="btn btn-white" href="{u("/" + s + "/")}">{ic("pin", "ic")}SHK-Betriebe {"im " + REGION_SLUGS[s]["name"] if s == "muenchen" else "in " + REGION_SLUGS[s]["name"]}</a>' for s in r['nachbarn'])
    quer += f'<a class="btn btn-white" href="{u("/monteure/")}">{ic("users", "ic")}Monteure gewinnen</a><a class="btn btn-white" href="{u("/auftraege/")}">{ic("bath", "ic")}Aufträge gewinnen</a>'
    body += f'''<section class="sec wx-weiter"><div class="wrap"><div class="sec-kopf"><div><p class="kick rv">Weiterlesen</p><h2 class="d rv">{r['lesen_h2']}</h2></div></div>
  <div class="wx-raster">{karten}</div>
  <nav class="region-quer rv" aria-label="Weitere Seiten">{quer}</nav></div></section>'''
    tt, satz = r['schluss']
    body += (f'<section class="wx-cta"><div class="wrap"><div class="wx-cta-karte rv"><div><p class="kick">Potenzialanalyse</p><h2 class="d">{tt}</h2><p class="lead">{satz} Das Gespräch dauert 30&nbsp;Minuten und kostet nichts.</p></div>'
             f'<div class="wx-cta-rechts"><div class="wx-cta-knoepfe"><a class="btn btn-warm" data-cta="region-termin" href="{u("/potenzialanalyse/")}">{ic("calendar", "ic")}Termin aussuchen</a></div>'
             f'<a class="wx-cta-noah" data-cta="region-telefon" href="{TEL_HREF}"><img src="/assets/team/noah.jpg" alt="" width="480" height="480"><span><b>Lieber gleich reden?</b><small>Noah direkt: {TEL}</small></span></a></div></div></div></section>')
    return h + body + fuss()

# ── Schreiben ─────────────────────────────────────────────────────────────
# /fallstudien/ ist ausgeblendet (Noah, 27.09.2026: „die Seite Fallstudien können wir aktuell noch rausnehmen“) — die alte Adresse leitet auf die Fallstudien der Startseite
# ── /webdesign/ — Websites für SHK-Betriebe (29.10.2026, versteckt) ───────────
# Noah: „In diesem Stil will ich jetzt das Thema Website … mit reinbringen, einfach für SHK-Firmen … Entenmann Haustechnik
# und Irlbacher als zwei Vorzeigeprojekte … noch irgendwo so, dass die Seite theoretisch noch versteckt ist.“
# Copy nach copywriting (gute-copy.md, hwm-stimme.md): nur belegte Zahlen (20.000–50.000 € je Bad/Wärmepumpe, 25 Bewerbungen
# in 4 Wochen bei Erwin Schmidt & Sohn, 2–3 Wochen bis zur Seite); Preis-Antwort und Ablauf-Sätze 1:1 von der abgenommenen
# HWM-Leistungsseite (firma/website/websites, /website-shk). Bewertungen wörtlich, Kürzungen mit (…).
# 🔴 Vor dem Sichtbarmachen: „Seite ansehen“-Links auf die Kundendomains stellen (heute Vorschau-Adressen) und VERSTECKT leeren.
STIMMEN_WEB = [
    ('Lanzinger GmbH', 'Sanitär · Heizung · Klimatechnik', '„(…) Alle gewünschten Details wurden super umgesetzt. Vielen Dank für die einwandfreie Zusammenarbeit, gerne wieder.“'),
    ('Benjamin Senftleben', 'Senftleben Haustechnik, Ehingen', '„(…) Wir sind sehr zufrieden! Auch der Kontakt mit Noah ist immer freundlich. (…)“'),
    ('Franz Gallenberger', 'Sanitär · Heizung · Klimatechnik', '„(…) Vom ersten Kontakt bis zur Umsetzung hat wirklich alles wunderbar funktioniert. (…) Das Ergebnis hat unsere Erwartungen (…) sogar übertroffen. (…)“'),
    ('Hannes Schmidt GmbH', 'Sanitär-Heizung-Klima', '„(…) verlief die Umsetzung reibungslos und zu unserer vollen Zufriedenheit. (…) Wir können die Zusammenarbeit definitiv weiterempfehlen.“'),
    ('Andrea Süßmeier', 'Süßmeier Heizungstechnik · SHK', '„Zusammenarbeit mit Hr. Seelau der HandwerksManufaktur ist nur zu empfehlen! Immer angenehm mit ihm zu schreiben oder zu telefonieren. (…)“'),
]
FAQ_WEB = [
    ('Was kostet eine Website bei euch?', 'Einmalig, mit Karriereseite und Anfrage-Strecke. Die genaue Zahl steht nach dem Erstgespräch im Angebot, mit allen Posten im Klartext.'),
    ('Wie lange dauert das?', 'Zwei bis drei Wochen vom Gespräch bis die Seite online ist, wenn du mitziehst: Shooting-Termin zügig, Rückmeldung zum Entwurf innerhalb weniger Tage. Wartet die Seite auf dich, dauert es entsprechend länger.'),
    ('Was passiert mit meiner alten Seite?', 'Die bleibt online, bis die neue steht. Alte Adressen leiten wir weiter, damit du bei Google nichts verlierst.'),
    ('Kann ich später selbst etwas ändern?', 'Ja. Du bekommst einen Zugang, mit dem du Texte und Fotos selbst tauschst. Oder du schreibst uns in einem Satz, was anders soll, und wir setzen es um.'),
    ('Brauche ich eine Karriereseite?', 'Bei SHK fast immer. Anlagenmechaniker bewerben sich am Handy oder gar nicht, eine Mailadresse reicht ihnen nicht. Bei Erwin Schmidt &amp; Sohn kamen über unsere Bewerbungsstrecke 25 Bewerbungen in vier Wochen, die Stelle ist besetzt.'),
    ('Und wenn nach dem Livegang etwas hakt?', 'Wir bleiben dran. Updates und Sicherheit laufen über uns, kleine Änderungen auch. Du erreichst uns direkt, ohne Warteschleife.'),
]

# Rundgang als Film im Browser-Rahmen (Noah, 20.11.2026: Entenmann ist Vorzeigeprojekt, „dass das Video durchläuft“):
# Hero-Film läuft, dann fährt die Seite durch. Aufnahme: system/apps/audit/_ent_rundgang.mjs → assets/webdesign/<slug>-film.mp4
WEB_FILM = {s_ for s_ in ('entenmann', 'irlbacher', 'erwin-schmidt') if (REPO / f'assets/webdesign/{s_}-film.mp4').exists()}
def web_film(img, hero=False):
    """hero=True: nur der stehende Hero-Film <slug>-hero.mp4 (Hero-Stapel, Noah 22.11.2026: „im hero muss es gar nicht scrollen“)."""
    slug = img.rsplit('/', 1)[-1].split('-start-')[0]
    datei = f'{slug}-hero.mp4' if hero else f'{slug}-film.mp4'
    if hero and not (REPO / 'assets/webdesign' / datei).exists(): return ''
    return f'<video class="b-film" muted loop playsinline preload="none" data-src="/assets/webdesign/{datei}" aria-hidden="true" tabindex="-1"></video>' if slug in WEB_FILM or hero else ''

def browser(img, titel):
    """Browser-Rahmen mit Seiten-Screenshot, der von selbst durchscrollt, sobald er im Bild ist (wie die Handys; main.js setzt --bh)."""
    k = img[:-4]
    return f'<div class="browser"><div class="b-leiste" aria-hidden="true"><i></i><i></i><i></i><span>{titel}</span></div><div class="scroller"><img src="{k}-600.jpg" srcset="{k}-600.jpg 600w, {img} 1200w" sizes="(max-width: 1180px) 70vw, 36vw" alt="{html.escape(titel)}, Startseite" width="1200" height="3200" loading="lazy">{web_film(img)}</div></div>'

def web_phone(img):
    return f'<div class="phone klein"><div class="scroller"><img src="{img[:-4]}-240.jpg" srcset="{img[:-4]}-240.jpg 240w, {img} 480w" sizes="(max-width: 1180px) 24vw, 12vw" alt="" width="480" height="3400" loading="lazy"></div></div>'

def web_stapel(slugs, titel, in_buehne=False):
    """Hero-Bühne: drei Startseiten als Browser-Stapel, der vordere scrollt (Noah, 31.10.2026: Handy oben war „komisch positioniert“ → kein Handy mehr im Hero)."""
    teile = []
    for i, s in reversed(list(enumerate(slugs))):
        lazy = ' loading="lazy" fetchpriority="low"' if i else ' fetchpriority="high"'
        k = f'/assets/webdesign/{s}-start-desk'
        teile.append(f'<div class="browser s{i+1}"><div class="b-leiste" aria-hidden="true"><i></i><i></i><i></i><span>{titel[i]}</span></div><div class="scroller"><img src="{k}-600.jpg" srcset="{k}-600.jpg 600w, {k}.jpg 1200w" sizes="(max-width: 900px) 86vw, 40vw" alt="{html.escape(titel[i])}, Startseite" width="1200" height="3200"{lazy}>{web_film(k + ".jpg", hero=True)}</div></div>')  # Film in jedem Rahmen, der einen hat (Noah, 22.11.2026: Erwin Schmidt „da müsste jz das video zu sehen sein“)
    if in_buehne: return '<div class="web-stapel">' + ''.join(teile) + '</div>'   # in der Hero-Bühne der Unterseiten (.buehne-phones trägt rv)
    return '<div class="web-stapel rv" data-d="2">' + ''.join(teile) + '</div>'

def web_projekt(slug, name, kick, text, punkte, titel, url, farbe, d=0):
    pts = ''.join(f'<li><span class="ic" aria-hidden="true">{IK[i]}</span><span>{t}</span></li>' for i, t in punkte)
    return (f'<article class="web-projekt {farbe}{" gespiegelt" if d % 2 else ""} rv" data-d="{d}" id="{slug}">'
            f'<div class="web-schirm"><div class="raster" aria-hidden="true"></div><div class="web-duo">{web_phone(f"/assets/webdesign/{slug}-start-mobil.jpg")}{browser(f"/assets/webdesign/{slug}-start-desk.jpg", titel)}</div></div>'
            f'<div class="web-text"><span class="lg"><img src="/assets/logos-box/{slug}.png" alt="{name}" width="336" height="120"></span><p class="kick {farbe}">{kick}</p><h3>{name}</h3><p>{text}</p><ul class="web-punkte">{pts}</ul>'
            f'<a class="btn btn-ink" href="{url}" target="_blank" rel="noopener">{ic("monitor","ic")}Seite ansehen</a></div></article>')

def web_ablauf(kick='So läuft es', h2='Vom Gespräch bis online: <span class="em w">zwei bis drei Wochen.</span>', lead='Du brauchst dafür ein Gespräch, einen Termin fürs Shooting und einen Blick auf den Entwurf. Den Rest machen wir.', schritte=None):
    s = schritte or [('k', 'speech', 'Gespräch', 'Welche Aufträge die Seite bringen soll und wo dich die alte Seite heute Anfragen kostet. Danach bekommst du ein Angebot mit allen Posten im Klartext.', '30 Minuten'),
         ('w', 'camera', 'Shooting und Entwurf', 'Wir kommen mit der Kamera zu dir in den Betrieb und fotografieren dein Team im Lager und auf der Baustelle. Der Entwurf kommt danach als Link aufs Handy und du sagst uns, was anders soll.', 'Ein Termin bei dir'),
         ('k', 'rocket', 'Online', 'Alte Adressen leiten weiter, das Google-Profil zeigt auf die neue Seite. Updates und Sicherheit bleiben bei uns, kleine Änderungen auch.', 'Zwei bis drei Wochen nach dem Gespräch')]
    k = ''.join(f'<article class="schritt-web {f} rv" data-d="{i+1}"><span class="nr">0{i+1}</span><div class="ic" aria-hidden="true">{IK[ik]}</div><h3>{t}</h3><p>{p}</p>' + (f'<span class="dauer">{ic("clock")}{dauer}</span>' if dauer else '') + '</article>' for i, (f, ik, t, p, dauer) in enumerate(s))
    return ('<section class="sec" id="ablauf"><div class="wrap">'
            f'<div class="sec-kopf"><div><p class="kick rv">{kick}</p><h2 class="d rv">{h2}</h2></div><p class="lead rv">{lead}</p></div>'
            f'<div class="web-schritte">{k}</div></div></section>')

def web_hero(h1='Eine Website, die Bäder bringt. <span class="em w">Und Monteure.</span>', lead='Jede Leistung bekommt ihre eigene Seite mit deinem Ort. Die Anfrage fragt Baujahr und Eigentum ab, bevor du zurückrufst. Dazu eine Karriereseite, auf der sich Monteure in 60 Sekunden bewerben. Gebaut mit Fotos aus deinem Betrieb, online in zwei bis drei Wochen.'):
    return ('<section class="uhero w web-hero"><div class="raster" aria-hidden="true"></div><div class="wrap">'
            '<div class="txt"><p class="kick rv">Websites für SHK-Betriebe</p><h1 class="h-xl rv" data-d="1">' + h1 + '</h1>'
            '<p class="lead rv" data-d="2">' + lead + '</p>'
            f'<div class="hero-cta rv" data-d="3"><a class="btn btn-warm btn-lg" href="{CAL_WEB}" target="_blank" rel="noopener">{ic("monitor","ic")}Website besprechen</a><a class="btn btn-glass btn-lg" href="#projekte">{"Drei" if ERWIN_DA else "Zwei"} Seiten ansehen</a></div>'
            f'<div class="rv" data-d="4">{trust()}</div></div>'
            + web_stapel(['entenmann', 'irlbacher'] + (['erwin-schmidt'] if ERWIN_DA else []), ['Entenmann Haustechnik · Weilheim i.OB', 'Irlbacher GmbH · Fensterbach', 'Erwin Schmidt & Sohn · Sindelfingen'])
            + '</div></section>')

def web_vorteile(kick='Was die Seite können muss', lead='Ein Komplettbad oder eine Wärmepumpe bringt 20.000 bis 50.000 €. Die Seite muss genau dafür gefunden werden und die Anfrage vorsortieren, bevor du losfährst.'):
    vort = vorteile_bild([
        ('w', '<div class="browser klein"><div class="b-leiste" aria-hidden="true"><i></i><i></i><i></i><span>Entenmann · Heizung &amp; Wärmepumpe</span></div><div class="scroller"><img src="/assets/webdesign/entenmann-heizung.jpg" alt="Leistungsseite Heizung und Wärmepumpe der Entenmann Haustechnik" width="1200" height="750" loading="lazy"></div></div>', 'Eine Seite je Leistung, mit Ort', 'Jede Leistung bekommt ihre eigene Seite mit deinem Ort im Titel, die Wärmepumpe genauso wie das Bad. Wer „Wärmepumpe Weilheim“ sucht, landet auf genau dieser Seite.'),
        ('w', tickets(TICKETS_LEAD[:2]), 'Anfragen, die vorsortiert ankommen', 'Das Formular fragt nach Baujahr und Heizungsart und ob der Anrufer Eigentümer ist. Das weißt du, bevor du zurückrufst, und fährst nicht mehr zu Kunden, bei denen es schon am Baujahr scheitert.'),
        ('', v_phone('/assets/funnels/irlbacher-jobs-full.jpg'), 'Karriereseite, Bewerbung in 60 Sekunden', 'Ein paar Fragen am Handy, kein Lebenslauf. Die Jobs-Seite von Irlbacher führt direkt in die Bewerbungsstrecke, in der auch die Anzeigen laufen.')])
    return ('<section class="sec" id="vorteile"><div class="wrap">'
            f'<div class="sec-kopf"><div><p class="kick w rv">{kick}</p><h2 class="d rv">Gebaut für die Aufträge, <span class="em w">die du willst.</span></h2></div><p class="lead rv">{lead}</p></div>'
            f'{vort}</div></section>')

def web_projekte(kick=None, lead=None):
    p1 = web_projekt('entenmann', 'Entenmann Haustechnik', 'Heizung · Bad · Wärmepumpe · Weilheim i.OB', 'Meisterbetrieb seit 1969, vom Diplom-Ingenieur geplant. Oben auf jeder Seite läuft ein Film vom Drehtag im Betrieb, und der Wärmekreis aus dem Logo zieht sich als Linie durch die ganze Seite.',
                     [('monitor', 'Eine Seite je Leistung: Heizung &amp; Wärmepumpe, Bad &amp; Sanitär, Anlagentechnik, Wartung &amp; Notdienst'), ('users', 'Jobs-Seite für Anlagenmechaniker SHK'), ('camera', 'Foto- und Filmtag im Betrieb: Team, Lager, Fahrzeuge, Technikraum')],
                     'Entenmann Haustechnik · Weilheim i.OB', 'https://entenmann-preview.pages.dev/', 'w', 0)
    p2 = web_projekt('irlbacher', 'Irlbacher GmbH', 'Sanitär · Heizung · Lüftung · Fensterbach bei Schwandorf', 'Josef Irlbacher und sein Team vor der Kamera, Fotos vom Shooting im Betrieb. Die drei Bögen aus dem Logo laufen als Ring durch Hero und Unterseiten.',
                     [('monitor', 'Sechs Leistungsseiten: Bad, Heizung, Wärmepumpe, Lüftung &amp; Klima, Solar, Kundendienst'), ('users', 'Jobs-Seite mit Video aus dem Betrieb und Bewerbung in 60 Sekunden'), ('camera', 'Shooting bei Irlbacher: Team, Werkstatt, Fahrzeuge')],
                     'Irlbacher GmbH · Fensterbach', 'https://irlbacher-vorschau.handwerksmanufaktur.workers.dev/', 'k', 1)
    p3 = web_projekt('erwin-schmidt', 'Erwin Schmidt &amp; Sohn', 'Sanitär · Heizung · Energie · Sindelfingen', 'Familienbetrieb seit 1954, geführt von Meike Bürkle und Florian Schmidt in dritter Generation. Die Marke mit dem blauen Dach bleibt, die Seite wird neu aufgebaut: das Dach aus dem Logo zeichnet sich im Hero, 58 Fotos aus dem Betrieb statt Stock, eine Seite je Leistung und eine Jobs-Seite, die in die laufende Bewerbungsstrecke führt.',
                     [('monitor', 'Drei Leistungsseiten: Sanitär, Heizung, Erneuerbare Energien'), ('users', 'Jobs-Seite mit Bewerbung in 60 Sekunden, 25 Bewerbungen in vier Wochen'), ('search', 'Umkreis 30 km um Sindelfingen als Karte auf jeder Seite')],
                     'Erwin Schmidt &amp; Sohn · Sindelfingen', ERWIN_URL, 'w', 2) if ERWIN_DA else ''
    n = 'drei' if ERWIN_DA else 'zwei'
    orte = 'Weilheim in Oberbayern, Fensterbach in der Oberpfalz und Sindelfingen bei Stuttgart' if ERWIN_DA else 'Weilheim in Oberbayern und Fensterbach in der Oberpfalz'
    return ('<section class="sec" id="projekte" style="padding-top:0"><div class="wrap">'
            f'<div class="sec-kopf"><div><p class="kick k rv">{kick or f"{n.capitalize()} Betriebe, {n} Seiten"}</p><h2 class="d rv">So sieht das bei <span class="em k">{n} SHK-Betrieben aus.</span></h2></div><p class="lead rv">{lead or f"{orte}. Jede Seite scrollt von selbst durch, sobald sie im Bild ist."}</p></div>'
            f'<div class="web-projekte">{p1}{p2}{p3}</div></div></section>')

WEB_WAHL = f'<a class="w" href="{CAL_WEB}" target="_blank" rel="noopener">{ic("monitor","ic")}<span><h3>Website besprechen</h3><small>Termin aussuchen, 30 Minuten am Telefon</small></span><span class="pfeil" aria-hidden="true">→</span></a>'

def seite_webdesign():
    h = kopf('Websites für SHK-Betriebe: Bäder, Wärmepumpen, Monteure', 'Websites, die Bad- und Wärmepumpen-Anfragen bringen, und Monteure dazu: eine Seite je Leistung mit Ort, Karriereseite mit Bewerbung in 60 Sekunden.', '/webdesign/', dunkel=True, schema_extra=faq_schema(FAQ_WEB))
    body = web_hero() + web_vorteile() + web_projekte()
    body += stimmen(STIMMEN_WEB, 'Was Betriebe über <span class="em k">ihre Seite schreiben.</span>')   # Stimmen zwischen Projektkarten und Ablauf: nie drei Kartenbänder hintereinander (os_regeln kartenFolge)
    body += web_ablauf()
    body += statement('„Reibungsloser Ablauf bis zur Fertigstellung der Homepage. Alle gewünschten Details wurden <em>super umgesetzt.“</em>', mitte=True, von='Lanzinger GmbH · Sanitär, Heizung, Klimatechnik, Google-Bewertung')   # Leitsatz zwischen Ablauf und FAQ; nur SHK-Stimmen (Noah, 02.11.2026: „es darf doch kein zitat von ner nicht shk firma da rein“)
    body += faq(FAQ_WEB, 'Bevor du <span class="em w">fragst.</span>', 'Preis, Dauer, was mit der alten Seite passiert. Das fragen fast alle, hier die kurzen Antworten.')
    body += kontakt('Welche Aufträge soll <span class="em w">deine Seite bringen?</span>', kick='Erstgespräch', satz='Wir schauen uns vorher an, was es von dir im Netz gibt, und sagen dir, wo du bei Google heute stehst.', wahl=WEB_WAHL)
    return h + body + fuss()

# ── Entwurf der Unterseiten (Noah, 14.11.2026): jede zündet nur auf ihre eine Leistung ──────────────────────────
# „Die Unterseiten gehen dann speziell auf die Dinge ein“: Wege-Plan, Vorher/Nachher und Fünf-Schritte-Block von der Startseite,
# je Leistung verteilt. Kette der kleinen Zeilen: Das Problem → Die Lösung → So läuft es → Die Ergebnisse → … → Dein nächster Schritt.
FAQ_REC = [FAQ_ALLE[0],
           ('Wie schnell kommen die ersten Bewerbungen?', 'Das hängt von der Stelle und vom Einzugsgebiet ab. Die ersten Bewerbungen kommen oft schon in den ersten Tagen, nachdem die Anzeigen laufen.'),
           FAQ_ALLE[7], FAQ_ALLE[3], FAQ_ALLE[2], FAQ_ALLE[6]]
FAQ_LEAD = [('Ich habe schon eine Agentur bezahlt, und es kam nichts.', 'Das hören wir öfter. Wir haben einige Kunden, bei denen es davor mit einer anderen Agentur nicht funktioniert hat. Wir sind auf SHK-Betriebe spezialisiert und wissen deshalb ganz genau, was im Markt funktioniert und was nicht. Für jeden Betrieb arbeiten wir eine individuelle Strategie aus und garantieren Ergebnisse.'),
            ('Wie schnell kommen die ersten Anfragen?', 'Das hängt von der Leistung und vom Einzugsgebiet ab. Die ersten Anfragen kommen oft schon in den ersten Tagen, nachdem die Anzeigen laufen.'),
            FAQ_ALLE[5], FAQ_ALLE[4],
            ('Ich habe keine Zeit für Social Media.', 'Brauchst du auch nicht. Die meisten Betriebe haben sowieso genug zu tun. Deswegen haben wir den meisten Aufwand und du so wenig wie möglich. Wir kümmern uns um komplett alles. Du rufst nur noch die Kunden an, die bei dir anfragen.'),
            FAQ_ALLE[6]]

def fall_sektion(kick, h2, lead, inhalt):
    return f'''<section class="sec" id="fallstudie"><div class="wrap"><div class="sec-kopf"><div><p class="kick rv">{kick}</p><h2 class="d rv">{h2}</h2></div><p class="lead rv">{lead}</p></div>{inhalt}</div></section>'''

def drei_schritte(kick, h2, lead, schritte, farbe='k'):
    """Einfacher Block „Das übernehmen wir“: drei Karten mit Nummer, Titel und einem Satz (Noah, 14.11.2026: Unterseiten so simpel wie die Startseite)."""
    k = ''.join(f'<article class="schritt-web {farbe} rv" data-d="{i+1}"><span class="nr">0{i+1}</span><div class="ic" aria-hidden="true">{IK[ik]}</div><h3>{t}</h3><p>{p}</p>' + (f'<span class="dauer">{dauer}</span>' if dauer else '') + '</article>' for i, (ik, t, p, dauer) in enumerate(schritte))
    return ('<section class="sec" id="ablauf"><div class="wrap">'
            f'<div class="sec-kopf"><div><p class="kick {farbe} rv">{kick}</p><h2 class="d rv">{h2}</h2></div><p class="lead rv">{lead}</p></div>'
            f'<div class="web-schritte">{k}</div></div></section>')

# Beispiel-Karten im Vorteile-Raster: die ganze Karte ist der Link, oben die Seite im Browser-Rahmen, optional das Handy davor.
def bsp_karten(karten, farbe=''):
    """karten = [(Rahmentitel, Bild am Bildschirm, Handy-Bild oder '', Alt-Text, Titel, Satz, Adresse, Linktext)]; fremde Adressen öffnen neu."""
    k = ''
    for i, (leiste, desk, mobil, alt, titel, satz, url, mehr) in enumerate(karten):
        neu_tab = ' target="_blank" rel="noopener"' if url.startswith('http') else ''
        handy = f'<div class="mini-phone v-phone"><img src="{mobil}" alt="{alt} am Handy" width="390" height="844" loading="lazy"></div>' if mobil else ''
        k += (f'<a class="vorteil mit-bild bsp {farbe} rv" data-d="{i+1}" href="{url}"{neu_tab}><div class="v-bild duo{"" if mobil else " solo"}">'
              f'<div class="browser"><div class="b-leiste" aria-hidden="true"><i></i><i></i><i></i><span>{leiste}</span></div><div class="scroller"><img src="{desk}" alt="{alt}" width="800" height="500" loading="lazy"></div></div>{handy}</div>'
              f'<h3>{titel}</h3><p>{satz}</p><span class="mehr">{mehr} <span aria-hidden="true">→</span></span></a>')
    return f'<div class="vorteile bilder-v bsp-reihe">{k}</div>'

# Karriereseite als Teil des Pakets (Noah, 05.12.2026: „die jobs und karriereseite kommen dann als beispiele auch u.a. als sektion rein bei mitarbeiter einstellen“).
# Drei von uns gebaute Karriereseiten; Vorschau-Adressen, deshalb keine Aussage „live“ und keine Zahlen dazu. Bilder: assets/karriere-beispiele/.
KARRIERE_BSP = [('irlbacher', 'Irlbacher GmbH', 'Im Film spricht der Chef selbst.', 'https://irlbacher-vorschau.handwerksmanufaktur.workers.dev/jobs'),
                ('entenmann', 'Entenmann Haustechnik', 'Für Monteure und Azubis.', 'https://entenmann-preview.pages.dev/jobs'),
                ('senftleben', 'Senftleben Haustechnik', 'Mit einem Film von den Kollegen.', 'https://senftleben-vorschau.handwerksmanufaktur.workers.dev/jobs')]
def karriere_beispiele():
    karten = [(f'{name.split()[0]} · Jobs', f'/assets/karriere-beispiele/{s}-desk-800.jpg', f'/assets/karriere-beispiele/{s}-mobil.jpg', f'Karriereseite {name}', name, satz, url, 'Seite ansehen') for s, name, satz, url in KARRIERE_BSP]
    return ('<section class="sec" id="karriereseite"><div class="wrap">'
            '<div class="sec-kopf"><div><p class="kick k rv">Karriereseite</p><h2 class="d rv">Wo sich dein nächster Monteur <span class="em k">bewirbt.</span></h2></div>'
            '<p class="lead rv">Sie steht auf deiner eigenen Website. Ein Monteur bewirbt sich dort in 60 Sekunden, ohne Lebenslauf.</p></div>'
            f'{bsp_karten(karten)}</div></section>')

# Website, Google und KI-Suche als Teil des Pakets (Noah, 05.12.2026: „bei aufträge gewinnen gehen wir halt auch voll auf thema SEO, geo … dass wirs auf der seite einfach mit dabei haben“).
# Zahl „auf Seite 1“ nur aus neu/recherche/seite1-messung-2026-12-05.md; ohne Messung bleibt SEITE1_SATZ leer.
SEITE1_SATZ = ''
def website_google():
    karten = [('Website Entenmann', '/assets/webdesign/entenmann-heizung-800.jpg', '', 'Leistungsseite Heizung und Wärmepumpe von Entenmann Haustechnik', 'Eine Seite je Leistung', 'Bad und Wärmepumpe bekommen je eine eigene Seite, mit deinem Ort drin.', u('/webdesign/') + '#entenmann', 'Website ansehen'),
              ('Website Irlbacher', '/assets/webdesign/irlbacher-leistungen-800.jpg', '', 'Leistungsübersicht der Irlbacher GmbH', 'Dein Google-Profil', 'Mit Leistungen und Fotos, damit dich die Karte zeigt.', u('/webdesign/') + '#irlbacher', 'Website ansehen'),
              ('Website Erwin Schmidt', '/assets/webdesign/erwin-schmidt-start-kopf-800.jpg', '', 'Startseite von Erwin Schmidt &amp; Sohn', 'Auch bei ChatGPT', 'Fragt jemand ChatGPT nach einem Heizungsbauer in deinem Ort, soll dein Name fallen.', u('/webdesign/') + '#erwin-schmidt', 'Website ansehen')]
    return ('<section class="sec" id="website"><div class="wrap">'
            '<div class="sec-kopf"><div><p class="kick w rv">Website</p><h2 class="d rv">Wo dein nächster Kunde <span class="em w">landet.</span></h2></div>'
            f'<p class="lead rv">Dein nächster Kunde tippt „Badsanierung“ und seinen Ort bei Google ein und ruft den an, der oben steht.{SEITE1_SATZ}</p></div>'
            f'{bsp_karten(karten, "w")}</div></section>')

FAQ_REC5 = [FAQ_REC[i] for i in (0, 1, 2, 3, 5)]
FAQ_LEAD5 = [FAQ_LEAD[i] for i in (0, 1, 2, 3, 5)]
FAQ_WEB5 = FAQ_WEB[:5]

def seite_entwurf_monteure(pfad='/start-neu/monteure/', versteckt=True):
    h = kopf('Mitarbeiter einstellen: Monteure für SHK-Betriebe', 'Anlagenmechaniker und Kundendiensttechniker über Anzeigen im Umkreis: Bewerbung in 60 Sekunden, vorqualifiziert. Fallstudie: 25 Bewerbungen in 4 Wochen.', pfad, dunkel=True, schema_extra=faq_schema(FAQ_REC5), noindex=versteckt)
    body = uhero('Monteure für SHK-Betriebe', f'Wir finden deinen<br>{wechsel_alt(["Anlagenmechaniker", "Monteur", "Heizungsbauer"])}<br>aus der Umgebung.<span class="sr">Wir finden deinen Anlagenmechaniker, Monteur oder Heizungsbauer aus der Umgebung.</span>', 'Wir bringen dein Angebot zu den Monteuren im Umkreis, die gerade in Arbeit sind, und du führst nur noch die Gespräche.', 'Monteure besprechen', CAL_REC, 'btn-kalt',
        # Mitte Irlbacher (Monteur-Stelle); Senftleben nur mit dem Abschnitt „So läuft deine Bewerbung“, nie mit dem Hero der Buchhaltungs-Stelle (Noah, 15.11.2026)
        phone(hero_bild('/assets/funnels/senftleben-jobs-bewerbung.jpg'), 'Bewerbung', '#1E90E8', 'links', '2s') + phone(hero_bild('/assets/funnels/irlbacher-jobs-full.jpg'), 'Monteure', '#1E90E8', 'mitte', '1s') + phone(hero_bild('/assets/funnels/erwin-schmidt-jobs-full.jpg'), 'Anlagenmechaniker', '#1E90E8', 'rechts', '0s'))
    body = body.replace('class="uhero', 'class="uhero kurz', 1)
    zeilen = [z for z in VERGLEICH if z[0] in ('team', 'zeit', 'umkreis')]
    body += vergleich_tafel(zeilen, kick='Vorher und nachher', lead='Drei Situationen aus Gesprächen mit SHK-Inhabern.')
    body += drei_schritte('Das übernehmen wir', 'Drei Schritte bis zur <span class="em k">Bewerbung.</span>', 'Du brauchst dafür ein Gespräch und einen Fototermin.', [
        ('camera', 'Dreh bei dir', 'Wir drehen bei dir im Betrieb, mit deinen Leuten vor der Kamera.', ''),
        ('eye', 'Nur dein Umkreis', 'Die Anzeigen laufen auf deinen Namen und nur in deinem Umkreis.', ''),
        ('inbox', 'Bewerbung am Handy', 'Anlagenmechaniker bewerben sich in 60 Sekunden, vorher mit Filterfragen.', '')])
    body += karriere_beispiele()
    body += fall_sektion('Die Ergebnisse', '25 Bewerbungen in <span class="em k">4 Wochen.</span>', 'Erwin Schmidt &amp; Sohn suchte einen Anlagenmechaniker und bekam 25 Bewerbungen, die Stelle ist besetzt.',
                         f'{FALL_ESS()}<div class="fall-abstand">{FALL_SEN_REC()}</div><div class="fall-abstand">{FALL_KLASS()}</div>')
    body += stimmen(h2='Wir lassen unsere <span class="em k">Kunden sprechen.</span>', kick='Die Zusammenarbeit')
    body += faq(FAQ_REC5, 'Bevor du <span class="em k">fragst.</span>', 'Was Inhaber vor dem Start fast immer wissen wollen, kurz beantwortet.')
    body += kontakt('Such dir den Termin aus, <span class="em k">der passt.</span>', kick='Dein nächster Schritt', satz='Im Gespräch rechnen wir durch, wie viele Bewerbungen in deinem Umkreis drin sind. Reicht es nicht, sagen wir es dir.',
                    wahl=f'<a href="{CAL_REC}" target="_blank" rel="noopener">{ic("users","ic")}<span><h3>Monteure finden</h3><small>Monteur-Potenzial deiner Region</small></span><span class="pfeil" aria-hidden="true">→</span></a>')
    h = h.replace('<main>', '<main class="takt">', 1)   # einheitliche Abstände (Noah, 15.11.2026), Regeln in styles.css „Takt“
    return h + body + fuss()

def seite_entwurf_auftraege(pfad='/start-neu/auftraege/', versteckt=True):
    h = kopf('Aufträge gewinnen: Bad- und Wärmepumpen-Anfragen für SHK', 'Bad- und Wärmepumpen-Anfragen aus deinem Umkreis, nur für deinen Betrieb, vorqualifiziert nach Objekt und Eigentum. Fallstudie: 21 Anfragen in 2 Monaten.', pfad, dunkel=True, schema_extra=faq_schema(FAQ_LEAD5), noindex=versteckt)
    body = uhero('Aufträge für SHK-Betriebe', f'Mehr<br>{wechsel_alt(["Badsanierungen", "Wärmepumpen", "Badumbauten"])}<br>aus deinem Umkreis.<span class="sr">Mehr Badsanierungen, Wärmepumpen und Badumbauten aus deinem Umkreis.</span>', 'Wir schalten Anzeigen auf deinen Namen in deinem Einzugsgebiet, jede Anfrage gehört dir allein und du fährst nur noch zum Termin.', 'Aufträge besprechen', CAL_LEAD, 'btn-warm',
        phone(hero_bild('/assets/funnels/fischer-leadgen-full.jpg'), 'Barrierearmes Bad', '#F5762B', 'links', '2s') + phone(hero_bild('/assets/funnels/sussmann-leadgen-hero.jpg'), 'Badsanierung', '#F5762B', 'mitte', '1s') + phone(hero_bild('/assets/funnels/senftleben-leadgen-full.jpg'), 'Badsanierung', '#F5762B', 'rechts', '0s'), warm=True)
    body = body.replace('class="uhero', 'class="uhero kurz', 1)
    zeilen = [z for z in VERGLEICH if z[0] in ('portal', 'last', 'umkreis')]
    body += vergleich_tafel(zeilen, kick='Vorher und nachher', lead='Drei Situationen aus Gesprächen mit SHK-Inhabern.', farbe='w')
    body += drei_schritte('Das übernehmen wir', 'Drei Schritte bis zur <span class="em w">Anfrage.</span>', 'Du brauchst dafür ein Gespräch und einen Fototermin.', [
        ('camera', 'Dreh bei dir', 'Wir drehen bei dir im Betrieb, mit dir und deinem Team vor der Kamera.', ''),
        ('eye', 'Nur dein Umkreis', 'Die Anzeigen laufen auf deinen Namen und nur in deinem Umkreis.', ''),
        ('inbox', 'Anfragen fürs Bad', 'Anfragen für Bad und Wärmepumpe, vorab nach Eigentum gefiltert.', '')], farbe='w')
    body += website_google()
    body += fall_sektion('Die Ergebnisse', '21 Bad-Anfragen in <span class="em w">2 Monaten.</span>', 'Senftleben Haustechnik in Ehingen, Anzeigen im Umkreis von 25 km.',
                         f'{FALL_SEN()}<div class="fall-abstand">{FALL_SUS()}</div><div class="fall-abstand">{FALL_STI()}</div>')
    body += stimmen(h2='Wir lassen unsere <span class="em k">Kunden sprechen.</span>', kick='Die Zusammenarbeit')
    body += faq(FAQ_LEAD5, 'Bevor du <span class="em w">fragst.</span>', 'Was Inhaber vor dem Start fast immer wissen wollen, kurz beantwortet.')
    body += kontakt('Such dir den Termin aus, <span class="em w">der passt.</span>', kick='Dein nächster Schritt', satz='Im Gespräch rechnen wir durch, wie viele Bad- und Wärmepumpen-Anfragen in deinem Umkreis drin sind. Reicht es nicht, sagen wir es dir.',
                    wahl=f'<a class="w" href="{CAL_LEAD}" target="_blank" rel="noopener">{ic("bath","ic")}<span><h3>Aufträge gewinnen</h3><small>Bad- und Wärmepumpen-Potenzial</small></span><span class="pfeil" aria-hidden="true">→</span></a>')
    h = h.replace('<main>', '<main class="takt">', 1)   # einheitliche Abstände (Noah, 15.11.2026), Regeln in styles.css „Takt“
    return h + body + fuss()

WEB_ZEILEN = [('web', IK['globe'], 'Seite von früher', 'Wer dich googelt, findet eine Seite von früher.', 'Eine Seite je Leistung, dazu die Jobs-Seite.'),
              ('anfrage', IK['inbox'], 'Leere Anfragen', 'Du fährst raus, und es scheitert am Baujahr.', 'Das Formular fragt Baujahr und Eigentum ab.'),
              ('bewerbung', IK['users'], 'Nur per Mail', 'Per Mail bewirbt sich kaum ein Monteur.', 'Bewerbung in 60 Sekunden, ohne Lebenslauf.')]

def seite_entwurf_webdesign(pfad='/start-neu/webdesign/', versteckt=True):
    h = kopf('Websites für SHK-Betriebe: Bäder, Wärmepumpen, Monteure', 'Websites, die Bad- und Wärmepumpen-Anfragen bringen, und Monteure dazu: eine Seite je Leistung mit Ort, Karriereseite mit Bewerbung in 60 Sekunden.', pfad, dunkel=True, schema_extra=faq_schema(FAQ_WEB5), noindex=versteckt)
    # Website-Hero auf demselben Raster wie Monteure/Aufträge (Noah, 15.11.2026: „reingepresst“): uhero, rechts der Seiten-Stapel in derselben Bühne.
    # Suche nur dezent als Lupe in der Wortfarbe, kein weißes Suchfeld mehr.
    body = uhero('Websites für SHK-Betriebe', f'Wer im Umkreis nach<br><span class="such-wort">{ic("search", "lupe")}{wechsel_alt(["Badsanierung", "Wärmepumpe", "Heizungsbauer"])}</span><br>sucht, findet dich.<span class="sr">Wer im Umkreis nach Badsanierung, Wärmepumpe oder Heizungsbauer sucht, findet dich.</span>',
                 'Jede Leistung bekommt ihre eigene Seite mit deinem Ort, dazu kommt eine Karriereseite, gebaut mit Fotos aus deinem Betrieb.', 'Website besprechen', CAL_WEB, 'btn-warm',
                 web_stapel(['entenmann', 'irlbacher'] + (['erwin-schmidt'] if ERWIN_DA else []), ['Entenmann Haustechnik · Weilheim i.OB', 'Irlbacher GmbH · Fensterbach', 'Erwin Schmidt & Sohn · Sindelfingen'], in_buehne=True),
                 warm=True, cta_ic='monitor', zweit=(f'{"Drei" if ERWIN_DA else "Zwei"} Seiten ansehen', '#projekte'), drei_fest=True)
    body = body.replace('class="uhero', 'class="uhero kurz', 1)
    body += vergleich_tafel(WEB_ZEILEN, kick='Vorher und nachher', h2='Die alte Seite kostet dich <span class="em w">Anfragen.</span>', kopf_heute='Heute · alte Seite', kopf_morgen='Morgen · neue Seite', farbe='w',
                            lead='Drei Stellen, an denen eine alte Seite SHK-Betriebe Aufträge und Bewerber kostet.')
    body += web_ablauf(kick='Das übernehmen wir', h2='Drei Schritte bis zur <span class="em w">neuen Seite.</span>', lead='Du brauchst dafür ein Gespräch, einen Termin fürs Shooting und einen Blick auf den Entwurf.', schritte=[
        ('k', 'speech', 'Kurzes Gespräch', 'In 30 Minuten klären wir, welche Aufträge deine Seite bringen soll.', ''),
        ('w', 'camera', 'Fotos bei dir', 'Wir fotografieren dein Team im Betrieb, den Entwurf siehst du am Handy.', ''),
        ('k', 'rocket', 'Seite geht online', 'Je eine Seite für Bad, Heizung und Wärmepumpe, dazu die Jobs-Seite.', '')])
    body += web_projekte(kick='Die Ergebnisse', lead='Jede Seite scrollt von selbst durch, sobald sie im Bild ist.')
    body += stimmen(STIMMEN_WEB, 'Wir lassen unsere <span class="em k">Kunden sprechen.</span>', kick='Die Zusammenarbeit')
    body += faq(FAQ_WEB5, 'Bevor du <span class="em w">fragst.</span>', 'Preis, Dauer und was mit der alten Seite passiert, kurz beantwortet.')
    body += kontakt('Welche Aufträge soll <span class="em w">deine Seite bringen?</span>', kick='Dein nächster Schritt', satz='Wir schauen uns vorher an, was es von dir im Netz gibt, und sagen dir, wo du bei Google heute stehst.', wahl=WEB_WAHL)
    h = h.replace('<main>', '<main class="takt">', 1)   # einheitliche Abstände (Noah, 15.11.2026), Regeln in styles.css „Takt“
    return h + body + fuss()

# Seit 14.11.2026 live: die einfache Fassung (Firma → Leistungen → Ergebnisse; Unterseiten je 7 Sektionen). Die alten Funktionen seite_start/seite_monteure/seite_auftraege/seite_webdesign bleiben als Archiv im Code.
SEITEN = {'/': lambda: seite_start_neu('/', False), '/monteure/': lambda: seite_entwurf_monteure('/monteure/', False), '/auftraege/': lambda: seite_entwurf_auftraege('/auftraege/', False), '/ueber-uns/': seite_ueber, '/potenzialanalyse/': seite_potenzial, '/webdesign/': lambda: seite_entwurf_webdesign('/webdesign/', False), '/start-neu/': entwurf(seite_start_neu),
          '/start-neu/monteure/': entwurf(seite_entwurf_monteure), '/start-neu/auftraege/': entwurf(seite_entwurf_auftraege), '/start-neu/webdesign/': entwurf(seite_entwurf_webdesign)}
for _p in RECHT: SEITEN[_p] = (lambda p: lambda: seite_recht(p))(_p)
from karriere_seite import seite_karriere   # Karriereseite mit drei Stellen (Noah, 05.12.2026), Inhalt in neu/karriere_seite.py
SEITEN['/jobs/'] = lambda: seite_karriere(kopf, fuss, faq, ic, u, DOMAIN)
if WISSEN:
    SEITEN['/wissen/'] = seite_wissen
    for _a in WISSEN: SEITEN[f'/wissen/{_a["slug"]}/'] = (lambda x: lambda: seite_wissen_artikel(x))(_a)
for _r in REGIONEN: SEITEN[f'/{_r["slug"]}/'] = (lambda x: lambda: seite_region(x))(_r)
import shutil
for _d in (AUS / 'wissen').glob('*/') if (AUS / 'wissen').exists() else []:   # alte Artikel-Ordner weg, wenn die JSON gelöscht ist
    if _d.is_dir() and _d.name not in {x['slug'] for x in WISSEN}: shutil.rmtree(_d); print('− alt entfernt', _d.relative_to(REPO))
NICHT_SHK = ('Kirchner', 'Ressle', 'Isabella Rauch')   # kein Zitat, kein Logo, kein Name eines Nicht-SHK-Betriebs auf der SHK-Seite (Noah, 27.09. + 02.11.2026)
def nicht_shk_wache():
    seiten = [AUS / pfad.strip('/') / 'index.html' if pfad != '/' else AUS / 'index.html' for pfad in SEITEN]   # nur die gebauten Seiten; alt-v2/ (Archiv) und praesentation/ (noindex-Verkaufsdeck mit Ressle-Recruiting-Stimme) sind keine Website-Seiten
    treffer = [(str(h.relative_to(REPO)), n) for h in seiten if h.exists() for n in NICHT_SHK if n in h.read_text(encoding='utf-8', errors='ignore')]
    if treffer: raise SystemExit('🔴 Nicht-SHK-Betrieb auf der SHK-Seite: ' + ', '.join(f'{f} ({n})' for f, n in treffer))
AUS.mkdir(parents=True, exist_ok=True)
(AUS/'version.json').write_text('{"v":"%s"}\n' % V, encoding='utf-8')
for pfad, fn in SEITEN.items():
    ziel = AUS / pfad.strip('/') / 'index.html' if pfad != '/' else AUS / 'index.html'
    ziel.parent.mkdir(parents=True, exist_ok=True)
    ziel.write_text(optimieren(fn(), pfad=u(pfad)), encoding='utf-8')
    print('✓', ziel.relative_to(REPO))
_weg = AUS / 'fallstudien' / 'index.html'
_weg.parent.mkdir(parents=True, exist_ok=True)
_weg.write_text(f'<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={u("/")}#fallstudien"><link rel="canonical" href="{u("/")}"><title>Fallstudien</title></head><body><a href="{u("/")}#fallstudien">Zu den Fallstudien</a></body></html>\n', encoding='utf-8')
if LIVE:
    # Eigene 404-Seite (07.11.2026): vorher GitHub-Standardseite ohne Rückweg
    _h404 = kopf('Seite nicht gefunden', 'Diese Seite gibt es nicht (mehr). Hier geht es zu Monteure, Aufträge und Ratgeber.', '/404/', noindex=True)
    _h404 = re.sub(r'<link rel="canonical"[^>]*>\n', '', _h404)
    _b404 = (f'<section class="hero" id="start" style="padding-bottom:clamp(72px,10vw,128px)"><div class="wrap"><p class="kick rv">Fehler 404</p><h1 class="h-xl rv" data-d="1">Diese Seite <span class="em k">gibt es nicht.</span></h1>'
             f'<p class="lead rv" data-d="2">Vielleicht ist der Link veraltet. Hier findest du, was SHK-Betriebe bei uns suchen.</p>'
             f'<div class="hero-cta rv" data-d="3"><a class="btn btn-ink btn-lg" href="/monteure/">{ic("users","ic")}Monteure gewinnen</a><a class="btn btn-white btn-lg" href="/auftraege/">{ic("bath","ic")}Aufträge gewinnen</a><a class="btn btn-white btn-lg" href="/wissen/">{ic("docs","ic")}Ratgeber</a></div></div></section>')
    (REPO / '404.html').write_text(optimieren(_h404 + _b404 + fuss(), pfad='/404/'), encoding='utf-8')
    print('✓ 404.html')
    _wx_mod = {f'/wissen/{x["slug"]}/': x.get('aktualisiert') or x.get('veroeffentlicht', WX_STAND) for x in WISSEN}
    if WISSEN: _wx_mod['/wissen/'] = max(_wx_mod.values())
    for _r in REGIONEN: _wx_mod[f'/{_r["slug"]}/'] = '2026-09-30'   # Regionsseiten (30.09.2026)
    sm = ''.join(f'<url><loc>{DOMAIN}{p}</loc>' + (f'<lastmod>{_wx_mod[p]}</lastmod>' if p in _wx_mod else '') + f'<changefreq>monthly</changefreq><priority>{"1.0" if p == "/" else ("0.7" if p.startswith("/wissen/") and p != "/wissen/" else "0.8")}</priority></url>' for p in SEITEN if p not in RECHT and p not in VERSTECKT)
    (REPO/'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n', encoding='utf-8')
    print('✓ sitemap.xml')
if LIVE and WISSEN:
    # llms.txt: Abschnitt „Wissen" aus den Artikeln (Ratgeber für KI-Suchen auffindbar, 29.09.2026)
    _llms = (REPO / 'llms.txt').read_text(encoding='utf-8')
    _block = '## Wissen (Ratgeber für SHK-Betriebe)\n' + ''.join(f'- [{html.unescape(x["h1"])}]({DOMAIN}/wissen/{x["slug"]}/): {html.unescape(x["teaser"])}\n' for x in WISSEN) + '\n'
    _llms = re.sub(r'## Wissen \(Ratgeber für SHK-Betriebe\)\n.*?\n(?=## |\Z)', '', _llms, flags=re.S)
    _llms = _llms.replace('## Rechtliches', _block + '## Rechtliches') if '## Rechtliches' in _llms else _llms.rstrip() + '\n\n' + _block
    # Regionen (30.09.2026): eigener Abschnitt vor „Wissen“, ersetzt sich bei jedem Livebau selbst
    _reg = '## Regionen (SHK-Betriebe nach Gebiet)\n' + ''.join(f'- [{r["titel"]}]({DOMAIN}/{r["slug"]}/): {r["beschreibung"]}\n' for r in REGIONEN) + '\n'
    _llms = re.sub(r'## Regionen \(SHK-Betriebe nach Gebiet\)\n.*?\n(?=## |\Z)', '', _llms, flags=re.S)
    _llms = _llms.replace('## Wissen (Ratgeber', _reg + '## Wissen (Ratgeber', 1)
    (REPO / 'llms.txt').write_text(_llms, encoding='utf-8')
    print('✓ llms.txt (Wissen, Regionen)')

nicht_shk_wache()
