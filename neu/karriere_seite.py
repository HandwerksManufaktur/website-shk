"""Karriereseite der SHK-Seite /karriere/ (Noah, 05.12.2026: „karriereseite noch bei shk … mit jobs … bisschen, nicht krass,
weil wir haben noch lange noch nicht so viel stuff … an karriereseite von jm vision hangeln … alles was so auf freelancer
lifestyle hindeutet weg … mit den 3 stellen die wir auf der gewerke seite drauf haben“).

Aufbau nach jmvision.de/karriere, schlank: Hero → Wer wir sind (Story + drei Zahlen) → Offene Stellen → Gute Gründe →
Remote mit Struktur → So läuft die Bewerbung → Fragen → Bewerben. Kein Teamfoto-Band, keine Gehaltsbeispiele (haben wir nicht).
Texte wie der Opener-Funnel (firma/sales-funnel/korrektur-2026-12-01-*.md): Story seit 2019, über 150 Betriebe vertrauen
uns, Setup 7–17 Uhr flexibel, Kultur-Satz, warme Leads, ungedeckelte Provision zu 100 % ausgezahlt (David Hock, 01.12.),
Entwicklung Opener → Setter → Closer → Teamleiter. Kurs Agentur Consulting „Karriere Seite Aufbau“: offene Stellen, Werte,
konkrete Benefits, echte Fotos aus der Arbeit, Schnellbewerbung ohne Lebenslauf.
Stellen = firma/website/start-neu/karriere.py (gewerke.), für SHK umgeschrieben. Opener bewirbt sich im Opener-Funnel,
Account Manager, Backoffice und Initiativ über das kurze Formular (Web3Forms an info@, wie auf gewerke.).
Fotos nur aus firma/sales-funnel/assets/Arbeit/ (Büro, Handschlag, Arbeitsplatz, Weiterbildung), alle angesehen; keine
Strand-, Pool-, Palmen- oder Reisebilder.
"""

FUNNEL = 'https://jobs.handwerksmanufaktur.digital/'
W3F_KEY = '9a4e6ba4-58e9-4782-8953-e53eed867640'   # derselbe Schlüssel wie das Bewerbungsformular auf gewerke./karriere/

STELLEN = [
    {"id": "opener", "bereich": "Vertrieb", "titel": "Opener (m/w/d)", "kurz": "Opener", "fakten": ["Remote", "Vollzeit", "ab sofort"],
     "satz": "Du sprichst mit Inhabern von SHK-Betrieben und legst Termine für unser Sales-Team.",
     "punkte": ["Hauptsächlich warme Leads und ein Produkt, das funktioniert",
                "Fixum plus 40 € für jeden gelegten, qualifizierten Termin, dazu Provision bei jedem Abschluss",
                "Provision nach oben nicht gedeckelt, zu 100 % ausgezahlt",
                "Erfahrung im Vertrieb ist schön, aber kein Muss"],
     "knopf": "Als Opener bewerben", "href": FUNNEL, "extern": True},
    {"id": "account", "bereich": "Kundenbetreuung", "titel": "Account Manager / Media Buyer (m/w/d)", "kurz": "Account Manager", "fakten": ["Remote", "Vollzeit", "ab sofort"],
     "satz": "Du betreust unsere SHK-Betriebe und sorgst dafür, dass ihre Anzeigen Bewerbungen und Anfragen bringen.",
     "punkte": ["Kampagnen im Meta-Werbeanzeigenmanager aufsetzen und nachregeln",
                "Fester Ansprechpartner der Betriebe, vom Start bis zum Kampagnen-Review",
                "Erfahrung mit Meta-Ads oder in der Kundenbetreuung einer Agentur",
                "Feste Vergütung, die Höhe klären wir im Gespräch"],
     "knopf": "Als Account Manager bewerben", "href": "#bewerben", "extern": False},
    {"id": "backoffice", "bereich": "Backoffice", "titel": "Backoffice & Administration (m/w/d)", "kurz": "Backoffice", "fakten": ["Remote", "Teilzeit möglich", "ab sofort"],
     "satz": "Du hältst uns den Rücken frei: Kundenakten, Termine, Rechnungen und Postfach.",
     "punkte": ["Neue Betriebe aufnehmen: Unterlagen, Zugänge, Termine für Drehtag und Start",
                "Rechnungen vorbereiten, Belege ordnen, Zahlungen abgleichen",
                "Du arbeitest ordentlich und vergisst nichts",
                "Feste Vergütung, die Höhe klären wir im Gespräch"],
     "knopf": "Als Backoffice bewerben", "href": "#bewerben", "extern": False},
]

GRUENDE = [
    ("euro", "Fixum plus ungedeckelte Provision", "Im Vertrieb verdienst du bei jedem Termin und jedem Abschluss mit. Nach oben nicht gedeckelt, und jede verdiente Provision wird zu 100 % ausgezahlt."),
    ("phone", "Warme Leads", "Du rufst hauptsächlich Betriebe an, die sich schon für uns interessiert haben. Dazu ein Skript, das funktioniert, und ein klarer Ablauf."),
    ("rocket", "Deine Entwicklung", "Wir bauen gerade aktiv unser Sales-Team auf. Du kannst dich vom Opener zum Setter und später zum Closer weiterentwickeln. Wer dabei gut performt, kann bei uns Teamleiter werden."),
    ("target", "Persönliches Sales-Coaching", "Noah arbeitet dich selbst ein. 1:1-Feedback und enge Betreuung, mit Wissen aus fünfstelligen Coachings."),
    ("handshake", "Ein Produkt, hinter dem du stehst", "Du bietest SHK-Betrieben etwas an, das ihnen wirklich Monteure und Aufträge bringt. Echte Lösungen für gestandene Unternehmen."),
    ("chart", "Viel läuft automatisch", "CRM, Automationen und eigene KI-Werkzeuge nehmen dir Kleinkram ab. Du kümmerst dich um die Gespräche."),
]

STRUKTUR = [
    ("Remote in Vollzeit", "Von deinem Schreibtisch zu Hause. Ruhiger Arbeitsplatz und stabiles Internet."),
    ("Mo bis Fr, 7 bis 17 Uhr", "Deine Stunden planst du in diesem Zeitfenster flexibel."),
    ("Feste Abläufe", "Skripte, Tagesziele und ein CRM, in dem jeder Anruf sauber steht."),
    ("Enge Abstimmung", "Kurze Wege zu Noah und zum Team, Feedback am selben Tag."),
]

ABLAUF = [
    ("Bewerbung", "Ein paar kurze Fragen, ohne Anschreiben und Lebenslauf."),
    ("Kurzes Video", "Du stellst dich in etwa einer Minute vor."),
    ("Gespräch", "Wir gehen die Stelle zusammen durch, du stellst deine Fragen."),
    ("Start", "Du wirst eingearbeitet und legst los."),
]

FRAGEN = [
    ("Brauche ich Erfahrung?", "Als Opener nicht, du wirst eingearbeitet. Im Account Management hilft Erfahrung mit Meta-Ads, im Backoffice Erfahrung im Büro."),
    ("Wo und wann arbeite ich?", "Remote, von zu Hause. Deine Stunden planst du montags bis freitags zwischen 7 und 17 Uhr flexibel. Während der Arbeitszeit brauchst du einen ruhigen Arbeitsplatz und stabiles Internet."),
    ("Wie wird bezahlt?", "Als Opener bekommst du ein Fixum plus 40 € für jeden gelegten, qualifizierten Termin und eine Provision bei jedem Abschluss. Die Provision ist nach oben nicht gedeckelt und wird zu 100 % ausgezahlt. Account Management und Backoffice haben eine feste Vergütung, die Höhe klären wir im Gespräch."),
    ("Muss ich einen Lebenslauf schicken?", "Nein. Ein paar kurze Fragen reichen, den Rest klären wir im Gespräch."),
    ("Wird meine Bewerbung vertraulich behandelt?", "Ja. Deine Angaben sieht nur Noah, und wir nutzen sie nur für deine Bewerbung."),
    ("Kann ich mich initiativ bewerben?", "Ja. Wähl im Formular unten „Initiativ“ und schreib kurz, was du mitbringst."),
]

HAKEN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 4 4L19 7"/></svg>'


def seite_karriere(kopf, fuss, faq, ic, u, domain):
    def stelle(i, s):
        fakten = ''.join(f'<span>{f}</span>' for f in s['fakten'])
        punkte = ''.join(f'<li>{HAKEN}<span>{p}</span></li>' for p in s['punkte'])
        ziel = f' target="_blank" rel="noopener"' if s['extern'] else f' data-stelle="{s["kurz"]}"'
        return (f'<article class="kr-stelle rv" data-d="{i + 1}" id="stelle-{s["id"]}"><span class="kr-bereich">{s["bereich"]}</span>'
                f'<h3>{s["titel"].replace("&", "&amp;")}</h3><p class="kr-satz">{s["satz"]}</p><div class="kr-fakten">{fakten}</div>'
                f'<ul>{punkte}</ul><a class="btn btn-ink kr-knopf" href="{s["href"]}"{ziel}>{s["knopf"]} <span aria-hidden="true">→</span></a></article>')

    stellen = ''.join(stelle(i, s) for i, s in enumerate(STELLEN))
    gruende = ''.join(f'<article class="kr-grund rv" data-d="{i % 3 + 1}"><span class="kr-ic" aria-hidden="true">{ic(k)}</span><h3>{t}</h3><p>{x}</p></article>'
                      for i, (k, t, x) in enumerate(GRUENDE))
    struktur = ''.join(f'<li class="rv" data-d="{i + 1}"><b>{t}</b><span>{x}</span></li>' for i, (t, x) in enumerate(STRUKTUR))
    ablauf = ''.join(f'<li class="kr-schritt rv" data-d="{i + 1}"><span class="kr-nr">{i + 1}</span><h3>{t}</h3><p>{x}</p></li>' for i, (t, x) in enumerate(ABLAUF))
    wahl = ''.join(f'<option value="{s["titel"]}">{s["kurz"]}</option>' for s in STELLEN[1:]) + '<option value="Initiativbewerbung">Initiativ</option>'

    schema = [{"@type": "JobPosting", "title": s['titel'], "description": f"<p>{s['satz']}</p><ul>" + ''.join(f'<li>{p}</li>' for p in s['punkte']) + "</ul>",
               "datePosted": "2026-12-05", "employmentType": "PART_TIME" if s['id'] == 'backoffice' else "FULL_TIME", "jobLocationType": "TELECOMMUTE",
               "applicantLocationRequirements": {"@type": "Country", "name": "Deutschland"},
               "hiringOrganization": {"@type": "Organization", "name": "HandwerksManufaktur", "sameAs": f"{domain}/", "logo": f"{domain}/assets/logo-hm-quer-schwarz-1024.png"},
               "directApply": not s['extern'], "url": f"{domain}/karriere/#stelle-{s['id']}"} for s in STELLEN]

    h = kopf('Karriere bei der HandwerksManufaktur: Jobs im Vertrieb, Remote',
             'Offene Stellen: Opener im Vertrieb, Account Manager und Backoffice. Remote, Fixum plus ungedeckelte Provision, warme Leads. Bewerbung ohne Lebenslauf.',
             '/karriere/', schema_extra=schema)
    h = h.replace('<main>', '<main class="takt kr-seite">', 1)

    body = f'''<section class="hero kr-hero" id="start"><div class="wrap"><div class="kr-hero-grid">
  <div class="kr-hero-text"><p class="kick rv">Karriere · Remote · Vollzeit</p><h1 class="h-xl rv" data-d="1">Werde Teil <span class="em k">unseres Teams.</span></h1>
  <p class="lead rv" data-d="2">Wir bauen gerade unser Sales-Team auf. Fixum plus ungedeckelte Provision, hauptsächlich warme Leads und ein kleines Kernteam, das Vollgas gibt.</p>
  <div class="hero-cta rv" data-d="3"><a class="btn btn-ink btn-lg" href="#stellen">Offene Stellen ansehen <span aria-hidden="true">→</span></a></div></div>
  <figure class="kr-hero-bild rv" data-d="2"><img src="/assets/karriere/buero-noah-1400.webp" srcset="/assets/karriere/buero-noah-800.webp 800w, /assets/karriere/buero-noah-1400.webp 1400w" sizes="(max-width:900px) 100vw, 48vw" alt="Noah Seelau am Schreibtisch im Büro" width="1400" height="933" fetchpriority="high" style="object-position:62% 40%"></figure>
</div></div></section>
<section class="sec kr-wir" id="wir"><div class="wrap"><div class="kr-wir-grid">
  <figure class="kr-wir-bild rv"><img src="/assets/karriere/handschlag-1400.webp" srcset="/assets/karriere/handschlag-800.webp 800w, /assets/karriere/handschlag-1400.webp 1400w" sizes="(max-width:900px) 100vw, 46vw" alt="Noah begrüßt einen Kunden auf dem Betriebshof" width="1400" height="933" loading="lazy" style="object-position:55% 50%"></figure>
  <div class="kr-wir-text"><p class="kick rv">Wer wir sind</p><h2 class="d rv">Branchenpartner für <span class="em k">SHK-Betriebe.</span></h2>
  <p class="rv">Seit 2019 arbeiten wir ausschließlich für Handwerksbetriebe. Für SHK-Betriebe gewinnen wir Monteure und Aufträge für Bad und Wärmepumpe aus ihrem Umkreis.</p>
  <p class="rv">Wir bauen ein Team aus Leuten, die wirklich Bock haben: durchzuziehen, zu wachsen, sich weiterzubilden und das Beste aus ihrem Leben zu machen.</p>
  <div class="kr-zahlen rv"><div><b>2019</b><span>gegründet</span></div><div><b>150+</b><span>Betriebe vertrauen uns</span></div><div><b>5,0</b><span>auf Google</span></div></div></div>
</div></div></section>
<section class="sec kr-stellen-sek" id="stellen"><div class="wrap">
  <div class="sec-kopf"><div><p class="kick rv">Offene Stellen</p><h2 class="d rv">Hier steigst <span class="em k">du ein.</span></h2></div><p class="lead rv">Drei Stellen, alle remote. Lebenslauf brauchst du nicht, ein paar kurze Fragen reichen.</p></div>
  <div class="kr-stellen">{stellen}</div>
  <p class="kr-initiativ rv">Nichts Passendes dabei? <a href="#bewerben" data-stelle="Initiativ">Initiativ bewerben <span aria-hidden="true">→</span></a></p>
</div></section>
<section class="sec kr-gruende-sek" id="gruende"><div class="wrap">
  <div class="sec-kopf"><div><p class="kick rv">Was wir bieten</p><h2 class="d rv">Gute Gründe <span class="em k">für uns.</span></h2></div><p class="lead rv">Wer bei uns liefert, bekommt mehr zurück als ein Gehalt.</p></div>
  <div class="kr-gruende">{gruende}</div>
</div></section>
<section class="sec kr-remote" id="remote"><div class="wrap"><div class="kr-remote-grid">
  <div><p class="kick rv">So arbeiten wir</p><h2 class="d rv">Remote. Aber <span class="em k">mit Struktur.</span></h2>
  <p class="lead rv">Ein fester Job im Team, mit klarem Rhythmus und kurzen Wegen.</p><ul class="kr-struktur">{struktur}</ul></div>
  <div class="kr-remote-bilder"><figure class="rv"><img src="/assets/karriere/arbeitsplatz-800.webp" alt="Arbeitsplatz mit Bildschirm und Laptop" width="800" height="1067" loading="lazy"></figure><figure class="rv" data-d="1"><img src="/assets/karriere/weiterbildung-800.webp" alt="Team bei einer Weiterbildung im Besprechungsraum" width="800" height="1067" loading="lazy"></figure></div>
</div></div></section>
<section class="sec kr-ablauf-sek" id="ablauf"><div class="wrap">
  <div class="sec-kopf"><div><p class="kick rv">Die Bewerbung</p><h2 class="d rv">So kommst du <span class="em k">zu uns.</span></h2></div><p class="lead rv">Vom ersten Klick bis zum Start dauert es meist nur ein paar Tage.</p></div>
  <ol class="kr-ablauf">{ablauf}</ol>
</div></section>
'''
    body += faq(FRAGEN, 'Was Bewerber <span class="em k">oft fragen.</span>', 'Die Fragen, die fast jeder Bewerber stellt, kurz beantwortet.')
    body += f'''<section class="sec kr-bewerben" id="bewerben"><div class="wrap"><div class="kr-bew-grid">
  <div class="kr-bew-text"><p class="kick rv">Bewerben</p><h2 class="d rv">Bewirb dich in <span class="em w">zwei Minuten.</span></h2>
  <p class="lead rv">Für Account Management, Backoffice oder initiativ. Noah meldet sich persönlich bei dir.</p>
  <p class="kr-opener rv">Du willst als Opener starten? <a href="{FUNNEL}" target="_blank" rel="noopener">Hier geht es zur Opener-Bewerbung <span aria-hidden="true">→</span></a></p></div>
  <form class="kr-form rv" data-d="1" action="https://api.web3forms.com/submit" method="post">
    <input type="hidden" name="access_key" value="{W3F_KEY}"><input type="hidden" name="subject" value="Neue Bewerbung über die SHK-Seite"><input type="hidden" name="from_name" value="SHK-Seite · Bewerbung"><input type="hidden" name="redirect" value="{domain}/karriere/?danke=1#bewerben"><input type="checkbox" name="botcheck" class="kr-honig" tabindex="-1" autocomplete="off" aria-hidden="true">
    <label>Stelle<select name="stelle" required>{wahl}</select></label>
    <label>Name<input type="text" name="name" autocomplete="name" placeholder="Vor- und Nachname" required></label>
    <div class="kr-zwei"><label>Telefon<input type="tel" name="telefon" autocomplete="tel" inputmode="tel" placeholder="0170 1234567" required></label><label>E-Mail<input type="email" name="email" autocomplete="email" placeholder="name@beispiel.de" required></label></div>
    <label>Was bringst du mit? (optional)<textarea name="nachricht" rows="3" placeholder="Ein, zwei Sätze reichen."></textarea></label>
    <button class="btn btn-ink btn-lg" type="submit">Bewerbung absenden <span aria-hidden="true">→</span></button>
    <p class="kr-danke" hidden><b>Danke, deine Bewerbung ist da.</b> Noah meldet sich persönlich bei dir.</p>
    <p class="kr-ds">Wir nutzen deine Angaben nur für deine Bewerbung. Mehr in der <a href="{u('/datenschutz/')}">Datenschutzerklärung</a>.</p>
  </form>
</div></div></section>
<script>(function(){{if(/danke=1/.test(location.search)){{var d=document.querySelector('.kr-danke');if(d)d.hidden=false}}document.querySelectorAll('a[data-stelle]').forEach(function(a){{a.addEventListener('click',function(){{var s=document.querySelector('.kr-form select');if(!s)return;for(var i=0;i<s.options.length;i++){{if(s.options[i].text===a.dataset.stelle)s.selectedIndex=i}}}})}})}})()</script>
<style>{STIL}</style>
'''
    return h + body + fuss()


STIL = """
.kr-hero{text-align:left;padding-bottom:clamp(40px,5vw,72px)}
.kr-hero-grid{display:grid;grid-template-columns:1.05fr .95fr;gap:clamp(32px,5vw,72px);align-items:center}
.kr-hero .kick{justify-content:flex-start}
.kr-hero h1{font-size:clamp(44px,6vw,88px)}
.kr-hero .lead{justify-self:start;max-width:44ch;margin:22px 0 0;text-align:left}
.kr-hero .hero-cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px;justify-content:flex-start}
.kr-hero-bild{margin:0;border-radius:var(--r-lg);overflow:hidden;aspect-ratio:4/3.4;box-shadow:var(--shadow-md)}
.kr-hero-bild,.kr-wir-bild,.kr-remote-bilder figure{position:relative}
.kr-hero-bild img,.kr-wir-bild img,.kr-remote-bilder img{position:absolute;inset:0;width:100%!important;height:100%!important;max-width:none;object-fit:cover;display:block;transition:transform .8s var(--ease)}
.kr-hero-bild:hover img,.kr-wir-bild:hover img,.kr-remote-bilder figure:hover img{transform:scale(1.03)}
.kr-wir-grid{display:grid;grid-template-columns:.95fr 1.05fr;gap:clamp(32px,5vw,72px);align-items:center}
.kr-wir-bild{margin:0;border-radius:var(--r-lg);overflow:hidden;aspect-ratio:4/3.2}
.kr-wir-text p:not(.kick){font-size:clamp(16px,1.2vw,18px);line-height:1.6;color:var(--sub);max-width:52ch;margin-top:16px}
.kr-zahlen{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:30px}
.kr-zahlen div{background:var(--card);border:1px solid var(--line);border-radius:var(--r-sm,16px);padding:18px 16px;display:grid;gap:4px;transition:transform .35s var(--spring),border-color .3s}
.kr-zahlen div:hover{transform:translateY(-3px);border-color:var(--kalt)}
.kr-zahlen b{font-family:var(--fh);font-weight:800;font-size:clamp(26px,2.4vw,34px);letter-spacing:-.04em;color:var(--ink);line-height:1}
.kr-zahlen span{font-size:14px;color:var(--sub);line-height:1.35}
.kr-stellen{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.kr-stelle{background:var(--card);border:1px solid var(--line);border-radius:var(--r-md);padding:30px 26px 28px;display:flex;flex-direction:column;gap:12px;transition:transform .4s var(--spring),box-shadow .4s var(--spring),border-color .3s}
.kr-stelle:hover{transform:translateY(-4px);box-shadow:var(--shadow-md);border-color:var(--kalt)}
.kr-bereich{font-size:13.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--kalt-deep)}
.kr-stelle h3{font-family:var(--fh);font-weight:800;font-size:clamp(21px,1.7vw,25px);letter-spacing:-.03em;line-height:1.15;margin:0}
.kr-satz{color:var(--sub);font-size:16px;line-height:1.5;margin:0}
.kr-fakten{display:flex;flex-wrap:wrap;gap:6px}
.kr-fakten span{padding:6px 12px;border-radius:var(--r-pill);background:var(--kalt-soft);color:var(--kalt-deep);font-size:13.5px;font-weight:600}
.kr-stelle ul,.kr-struktur{list-style:none;margin:6px 0 0;padding:0;display:grid;gap:10px}
.kr-stelle li{display:grid;grid-template-columns:20px 1fr;gap:10px;font-size:15.5px;line-height:1.5;color:var(--ink)}
.kr-stelle li svg{width:20px;height:20px;margin-top:2px;stroke:var(--kalt);fill:none;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.kr-stelle .kr-knopf{margin-top:auto;align-self:stretch}
.kr-stelle ul{margin-bottom:12px}
.kr-initiativ{margin-top:26px;text-align:center;color:var(--sub);font-size:16px}
.kr-initiativ a,.kr-opener a{color:var(--kalt-deep);font-weight:700;text-decoration:underline;text-underline-offset:3px}
.kr-gruende{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.kr-grund{background:var(--card);border:1px solid var(--line);border-radius:var(--r-md);padding:28px 26px;display:grid;align-content:start;gap:10px;transition:transform .4s var(--spring),box-shadow .4s var(--spring)}
.kr-grund:hover{transform:translateY(-4px);box-shadow:var(--shadow-md)}
.kr-ic{display:grid;place-items:center;width:48px;height:48px;border-radius:14px;background:var(--kalt-soft);color:var(--kalt-deep)}
.kr-ic svg{width:24px;height:24px}
.kr-grund h3{font-family:var(--fh);font-weight:800;font-size:clamp(19px,1.5vw,22px);letter-spacing:-.025em;line-height:1.2;margin:6px 0 0}
.kr-grund p{margin:0;color:var(--sub);font-size:15.5px;line-height:1.55}
.kr-remote{background:var(--ink);color:#fff}
.kr-remote .kick{color:var(--night-sub,#9FB0C6)}
.kr-remote h2{color:#fff}.kr-remote .em.k{color:#6FB8F5}
.kr-remote .lead{color:var(--night-sub,#B7C4D6);margin-top:18px}
.kr-remote-grid{display:grid;grid-template-columns:1.1fr .9fr;gap:clamp(32px,5vw,72px);align-items:center}
.kr-struktur{margin-top:28px;gap:0}
.kr-struktur li{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:16px;padding:16px 0;border-top:1px solid rgba(255,255,255,.12);font-size:16px;line-height:1.5}
.kr-struktur li b{color:#fff;font-weight:700}
.kr-struktur li span{color:var(--night-sub,#B7C4D6)}
.kr-remote-bilder{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.kr-remote-bilder figure{margin:0;border-radius:var(--r-md);overflow:hidden;aspect-ratio:3/4}
.kr-remote-bilder figure:last-child{margin-top:48px}
.kr-ablauf{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.kr-schritt{background:var(--card);border:1px solid var(--line);border-radius:var(--r-md);padding:26px 24px;display:grid;gap:8px;align-content:start;transition:transform .4s var(--spring),box-shadow .4s var(--spring)}
.kr-schritt:hover{transform:translateY(-4px);box-shadow:var(--shadow-md)}
.kr-nr{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:var(--ink);color:#fff;font-weight:800;font-size:16px}
.kr-schritt h3{font-family:var(--fh);font-weight:800;font-size:20px;letter-spacing:-.02em;margin:8px 0 0}
.kr-schritt p{margin:0;color:var(--sub);font-size:15.5px;line-height:1.5}
.kr-bew-grid{display:grid;grid-template-columns:.85fr 1.15fr;gap:clamp(32px,5vw,72px);align-items:start}
.kr-bew-text .lead{margin-top:18px;justify-self:start}
.kr-opener{margin-top:22px;font-size:16px;color:var(--sub)}
.kr-form{background:var(--card);border:1px solid var(--line);border-radius:var(--r-lg);padding:clamp(24px,3vw,36px);display:grid;gap:16px;box-shadow:var(--shadow-md)}
.kr-form label{display:grid;gap:7px;font-size:14.5px;font-weight:600;color:var(--ink)}
.kr-form small{font-weight:400;color:var(--sub);font-size:13.5px}
.kr-form input,.kr-form select,.kr-form textarea{font:inherit;font-weight:400;font-size:16px;padding:13px 15px;border:1.5px solid var(--line2);border-radius:14px;background:#fff;color:var(--ink);width:100%;box-sizing:border-box;transition:border-color .25s}
.kr-form input:focus,.kr-form select:focus,.kr-form textarea:focus{outline:none;border-color:var(--kalt)}
.kr-zwei{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.kr-form button{justify-self:start}
.kr-honig{position:absolute;left:-9999px;opacity:0}
.kr-danke{margin:0;padding:14px 16px;border-radius:14px;background:var(--kalt-soft);color:var(--ink);font-size:15.5px}
.kr-ds{margin:0;font-size:13.5px;color:var(--sub)}.kr-ds a{text-decoration:underline}
@media (max-width:1000px){.kr-stellen,.kr-gruende{grid-template-columns:1fr 1fr}.kr-ablauf{grid-template-columns:1fr 1fr}}
@media (max-width:900px){.kr-hero-grid,.kr-wir-grid,.kr-remote-grid,.kr-bew-grid{grid-template-columns:1fr}.kr-wir-bild{order:2}}
@media (max-width:640px){.kr-stellen,.kr-gruende,.kr-ablauf,.kr-zwei{grid-template-columns:1fr}.kr-zahlen{gap:8px}.kr-zahlen div{padding:14px 10px}.kr-zahlen span{font-size:13px}.kr-struktur li{grid-template-columns:1fr;gap:2px}.kr-remote-bilder figure:last-child{margin-top:28px}.kr-hero h1{font-size:clamp(40px,11vw,54px)}}
"""
