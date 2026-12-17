"""Karriereseite der SHK-Seite /karriere/ (Noah, 05.12.2026: „karriereseite noch bei shk … mit jobs … bisschen, nicht krass,
weil wir haben noch lange noch nicht so viel stuff … an karriereseite von jm vision hangeln … alles was so auf freelancer
lifestyle hindeutet weg … mit den 3 stellen die wir auf der gewerke seite drauf haben“).

Aufbau nach jmvision.de/karriere, schlank: Hero → Wer wir sind (Story + drei Zahlen) → Offene Stellen → Gute Gründe →
Remote mit Struktur → So läuft die Bewerbung → Fragen → Bewerben. Kein Teamfoto-Band, keine Gehaltsbeispiele (haben wir nicht).
Texte wie der Opener-Funnel (firma/sales-funnel/korrektur-2026-12-01-*.md): Story seit 2019, über 150 Betriebe vertrauen
uns, Setup 7–17 Uhr flexibel, Kultur-Satz. 🔴 Kein „Leads“ und keine Vertriebsmechanik im Text, Kunden lesen mit (Noah, 05.12.: „schreiben wir hier auch leads wenn das potentiell auch kunden sehen könnten?“). 🔴 Bilder so hoch wie die Textspalte daneben (Noah, 05.12.: „designregeln beim bild nicht eingehalten“). 🔴 Keine Vergütungsangaben (Fixum, Provision, Beträge) auf der Seite (Noah, 05.12.: „von wie die bezahlt werden muss da jetzt nichts genau mit drauf“),
Entwicklung Opener → Setter → Closer → Teamleiter. Kurs Agentur Consulting „Karriere Seite Aufbau“: offene Stellen, Werte,
konkrete Benefits, echte Fotos aus der Arbeit, Schnellbewerbung, Lebenslauf per WhatsApp.
Stellen = firma/website/start-neu/karriere.py (gewerke.), für SHK umgeschrieben. Opener bewirbt sich im Opener-Funnel,
Account Manager und Operations Manager (Funnel-Adresse /operations-manager seit 17.12.2026) in ihren eigenen Funnels (jobs.handwerksmanufaktur.digital/account-manager bzw. /operations-manager (bis 17.12.2026 /backoffice)), Initiativ über das kurze Formular (Web3Forms an info@, wie auf gewerke.).
Fotos nur aus firma/sales-funnel/assets/Arbeit/ (Büro, Handschlag, Arbeitsplatz, Weiterbildung), alle angesehen; keine
Strand-, Pool-, Palmen- oder Reisebilder. Hero = Foto Noah + Joshua (Noah, 05.12.: „teil unseres teams kannst das bild von mir und joshua reinmachen ganz oben“).
"""

FUNNEL = 'https://jobs.handwerksmanufaktur.digital/'
W3F_KEY = '9a4e6ba4-58e9-4782-8953-e53eed867640'   # derselbe Schlüssel wie das Bewerbungsformular auf gewerke./karriere/

STELLEN = [
    {"id": "opener", "bereich": "Vertrieb", "titel": "Opener (m/w/d)", "kurz": "Opener", "fakten": ["Remote", "Vollzeit", "ab sofort"],
     "satz": "Du führst die ersten Gespräche mit Inhabern von SHK-Betrieben.",
     "punkte": ["Du sprichst jeden Tag mit vielen Betrieben am Telefon",
                "Du legst qualifizierte Termine in den Kalender unseres Sales-Teams",
                "Du hältst jeden Anruf sauber im CRM fest",
                "Du bleibst dran, auch wenn mal ein Nein kommt"],
     "knopf": "Jetzt bewerben", "href": FUNNEL, "extern": True},
    {"id": "account", "bereich": "Kundenbetreuung", "titel": "Account Manager (m/w/d)", "kurz": "Account Manager", "fakten": ["Remote", "Teilzeit, Vollzeit möglich", "ab sofort"],
     "satz": "Du betreust unsere SHK-Betriebe und ihre Anzeigen.",
     "punkte": ["Du setzt Kampagnen in Meta auf und regelst nach",
                "Du bist der feste Ansprechpartner der Betriebe",
                "Du planst mit, was am Drehtag gefilmt wird",
                "Du kennst Meta-Ads oder die Kundenbetreuung einer Agentur"],
     "knopf": "Jetzt bewerben", "href": FUNNEL + "account-manager", "extern": True},
    {"id": "backoffice", "bereich": "Operations", "titel": "Operations Manager (m/w/d)", "kurz": "Operations Manager", "fakten": ["Remote", "Teilzeit möglich", "ab sofort"],
     "satz": "Du bist unser Allrounder im Tagesgeschäft und packst überall mit an.",
     "punkte": ["Du unterstützt uns überall im Tagesgeschäft",
                "Du hilfst bei Planung und Organisation",
                                "Du arbeitest ordentlich und vergisst nichts"],
     "knopf": "Jetzt bewerben", "href": FUNNEL + "operations-manager", "extern": True},
]

# Jede Aussage steht nur EINMAL auf der Seite (Noah, 05.12.: „paar sache müssten dir selber auffaleln“): Stellenkarten = Aufgaben,
# Gründe = was wir bieten, Struktur = wie gearbeitet wird, Fragen = nur, was oben noch nicht steht.
GRUENDE = [
    ("rocket", "Deine Entwicklung", "Du kannst dich vom Opener zum Setter und später zum Closer weiterentwickeln. Wer dabei gut performt, kann bei uns Teamleiter werden."),
    ("phone", "Warme Kontakte", "Im Vertrieb sprichst du hauptsächlich mit Betrieben, die sich schon für uns interessiert haben. Dazu ein klarer Ablauf und eine gute Einarbeitung."),
    ("target", "Persönliches Sales-Coaching", "1:1-Feedback, enge Betreuung und Wissen aus fünfstelligen Coaching-Invests. So wirst du von Woche zu Woche besser am Telefon."),
    ("users", "Ein Team, das sich pusht", "Wir bauen ein Team aus Leuten, die Bock haben und sich gegenseitig pushen. Feedback gibt es direkt und ehrlich."),
    ("handshake", "Ein ehrliches Produkt", "Du bietest SHK-Betrieben etwas an, das ihnen wirklich Monteure und Aufträge bringt. Du stehst hinter dem, was du anbietest, und das merkt man dir im Gespräch an."),
    ("globe", "100 % remote", "Aus Deutschland oder einem anderen europäischen Land. Du brauchst einen ruhigen Arbeitsplatz und stabiles Internet."),
]

ABLAUF = [
    ("Bewerbung", "Ein paar kurze Fragen, ohne Anschreiben."),
    ("Kurzer Anruf", "Noah ruft dich an, damit ihr euch kennenlernt."),
    ("Video-Gespräch", "Wir gehen die Stelle im Detail durch, du stellst deine Fragen."),
    ("Start", "Du wirst eingearbeitet und legst los."),
]

FRAGEN = [
    ("Brauche ich Erfahrung?", "Als Opener nicht, du wirst eingearbeitet. Im Account Management hilft Erfahrung mit Meta-Ads, als Operations Manager Erfahrung in Organisation und Büro."),
    ("Geht auch Teilzeit?", "Als Operations Manager und im Account Management ja, ab 20 Stunden pro Woche. Den Vertrieb besetzen wir in Vollzeit."),
    ("Muss ich einen Lebenslauf schicken?", "Ja, nach deiner Bewerbung per WhatsApp, zusammen mit einer kurzen Sprachnachricht oder einem Video. Ein Anschreiben brauchst du nicht."),
    ("Wird meine Bewerbung vertraulich behandelt?", "Ja. Wir nutzen deine Angaben nur für deine Bewerbung."),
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
    def grund(i, k, t, x):
        extra = ''
        if k == 'rocket':
            stufen = ['Opener', 'Setter', 'Closer', 'Team&shy;leiter']
            extra = '<ol class="kr-leiter" aria-label="Dein Weg">' + ''.join(f'<li style="--h:{40 + j * 20}%"><span>{st}</span></li>' for j, st in enumerate(stufen)) + '</ol>'
        if k == 'globe':
            extra = '<p class="kr-gross">100 %<small>remote</small></p>'
        return (f'<article class="kr-karte kr-k-{k} rv" data-d="{i % 3 + 1}"><span class="kr-kic" aria-hidden="true">{ic(k)}</span>'
                f'<h3>{t}</h3><p>{x}</p>{extra}</article>')
    gruende = ''.join(grund(i, k, t, x) for i, (k, t, x) in enumerate(GRUENDE))
    ablauf = ''.join(f'<li class="kr-schritt rv" data-d="{i + 1}"><span class="kr-nr">{i + 1}</span><h3>{t}</h3><p>{x}</p></li>' for i, (t, x) in enumerate(ABLAUF))
    wahl = ''.join(f'<option value="{s["titel"]}">{s["kurz"]}</option>' for s in STELLEN[1:]) + '<option value="Initiativbewerbung">Initiativ</option>'

    schema = [{"@type": "JobPosting", "title": s['titel'], "description": f"<p>{s['satz']}</p><ul>" + ''.join(f'<li>{p}</li>' for p in s['punkte']) + "</ul>",
               "datePosted": "2026-12-05", "employmentType": "PART_TIME" if s['id'] == 'backoffice' else (["PART_TIME", "FULL_TIME"] if s['id'] == 'account' else "FULL_TIME"), "jobLocationType": "TELECOMMUTE",
               "applicantLocationRequirements": {"@type": "Country", "name": "Deutschland"},
               "hiringOrganization": {"@type": "Organization", "name": "HandwerksManufaktur", "sameAs": f"{domain}/", "logo": f"{domain}/assets/logo-hm-quer-schwarz-1024.png"},
               "directApply": not s['extern'], "url": f"{domain}/jobs/#stelle-{s['id']}"} for s in STELLEN]

    h = kopf('Jobs bei der HandwerksManufaktur: Karriere im Vertrieb, Remote',
             'Offene Stellen: Opener im Vertrieb, Account Manager und Operations Manager. Remote, warme Kontakte und ein Team, das sich pusht. Kurze Bewerbung, Lebenslauf per WhatsApp.',
             '/jobs/', schema_extra=schema)
    h = h.replace('<main>', '<main class="takt kr-seite">', 1)

    body = f'''<section class="hero kr-hero" id="start"><div class="wrap"><div class="kr-hero-grid">
  <div class="kr-hero-text"><p class="kick rv">Jobs</p><h1 class="h-xl rv" data-d="1">Wachse mit uns.<br><span class="em k">Fürs Handwerk.</span></h1>
  <p class="lead rv" data-d="2">Wir bauen ein Team mit Leuten auf, die richtig Gas geben und Bock haben, über sich hinauszuwachsen.</p>
  <div class="hero-cta rv" data-d="3"><a class="btn btn-ink btn-lg" href="#stellen">Offene Stellen ansehen <span aria-hidden="true">→</span></a></div></div>
  <figure class="kr-hero-bild rv" data-d="2"><img src="/assets/karriere/noah-joshua-1400.webp" srcset="/assets/karriere/noah-joshua-800.webp 800w, /assets/karriere/noah-joshua-1400.webp 1400w" sizes="(max-width:900px) 100vw, 48vw" alt="Noah und Joshua arbeiten gemeinsam am Laptop" width="1400" height="933" fetchpriority="high" style="object-position:50% 45%"></figure>
</div></div></section>
<section class="sec kr-stellen-sek" id="stellen"><div class="wrap">
  <div class="sec-kopf"><div><p class="kick rv">Offene Stellen</p><h2 class="d rv">Hier steigst <span class="em k">du ein.</span></h2></div></div>
  <div class="kr-stellen">{stellen}</div>
  <p class="kr-initiativ rv">Nichts Passendes dabei? <a href="#bewerben" data-stelle="Initiativ">Initiativ bewerben <span aria-hidden="true">→</span></a></p>
</div></section>
<section class="sec kr-wir" id="wir"><div class="wrap"><div class="kr-wir-grid">
  <div class="kr-wir-text"><p class="kick rv">Wer wir sind</p><h2 class="d rv">Partner für <span class="em k">SHK-Betriebe.</span></h2>
  <p class="rv">Seit 2019 arbeiten wir ausschließlich für Handwerksbetriebe. Heute gewinnen wir für SHK-Betriebe Monteure und Aufträge für Bad und Wärmepumpe aus ihrem Umkreis.</p>
  <p class="rv">Wir bauen ein Team aus Leuten, die wirklich Bock haben: durchzuziehen, zu wachsen, sich weiterzubilden und das Beste aus ihrem Leben zu machen.</p></div>
  <div class="kr-zahlen rv" data-d="1"><div><b>150</b><span>Betriebe vertrauen uns</span></div><div><b>5,0</b><span>Sterne auf Google</span></div><div><b>SHK</b><span>darauf sind wir spezialisiert</span></div></div>
</div></div></section>
<section class="sec kr-gruende-sek" id="gruende"><div class="wrap">
  <div class="sec-kopf"><div><p class="kick rv">Was wir bieten</p><h2 class="d rv">Was dich bei uns <span class="em k">erwartet.</span></h2></div></div>
  <div class="kr-bento">{gruende}</div>
</div></section>
<section class="sec kr-bewerben" id="bewerben"><div class="wrap"><div class="kr-bew-grid">
  <div class="kr-bew-text"><p class="kick rv">Bewerben</p><h2 class="d rv">So kommst du <span class="em k">zu uns.</span></h2>
  <ol class="kr-ablauf">{ablauf}</ol>
  <p class="kr-opener rv">Du willst als Opener starten? <a href="{FUNNEL}" target="_blank" rel="noopener">Zur Opener-Bewerbung <span aria-hidden="true">→</span></a></p></div>
  <form class="kr-form rv" data-d="1" action="https://api.web3forms.com/submit" method="post">
    <input type="hidden" name="access_key" value="{W3F_KEY}"><input type="hidden" name="subject" value="Neue Bewerbung über die SHK-Seite"><input type="hidden" name="from_name" value="SHK-Seite · Bewerbung"><input type="hidden" name="redirect" value="{domain}/jobs/?danke=1#bewerben"><input type="checkbox" name="botcheck" class="kr-honig" tabindex="-1" autocomplete="off" aria-hidden="true">
    <p class="kr-form-kopf">Account Management, Operations oder initiativ</p>
    <label>Stelle<select name="stelle" required><option value="" disabled selected>Bitte wählen</option>{wahl}</select></label>
    <label>Name<input type="text" name="name" autocomplete="name" placeholder="Vor- und Nachname" required></label>
    <div class="kr-zwei"><label>Telefon<input type="tel" name="telefon" autocomplete="tel" inputmode="tel" placeholder="0170 1234567" required></label><label>E-Mail<input type="email" name="email" autocomplete="email" placeholder="name@beispiel.de" required></label></div>
    <label>Was bringst du mit? (optional)<textarea name="nachricht" rows="3" placeholder="Ein, zwei Sätze reichen."></textarea></label>
    <button class="btn btn-ink btn-lg" type="submit">Bewerbung absenden <span aria-hidden="true">→</span></button>
    <p class="kr-danke" hidden><b>Danke, deine Bewerbung ist da.</b> Noah meldet sich persönlich bei dir.</p>
    <p class="kr-ds">Wir nutzen deine Angaben nur für deine Bewerbung. Mehr in der <a href="{u('/datenschutz/')}">Datenschutzerklärung</a>.</p>
  </form>
</div></div></section>
'''
    body += faq(FRAGEN, 'Bevor du <span class="em k">fragst.</span>', 'Was Bewerber uns am häufigsten fragen.')
    body += f'''<script>(function(){{if(/danke=1/.test(location.search)){{var d=document.querySelector('.kr-danke');if(d)d.hidden=false}}document.querySelectorAll('a[data-stelle]').forEach(function(a){{a.addEventListener('click',function(){{var s=document.querySelector('.kr-form select');if(!s)return;for(var i=0;i<s.options.length;i++){{if(s.options[i].text===a.dataset.stelle)s.selectedIndex=i}}}})}})}})()</script>
<style>{STIL}</style>
'''
    return h + body + fuss()


STIL = """
.kr-wir-grid{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(32px,6vw,96px);align-items:center}
.kr-wir-text p:not(.kick){font-size:clamp(16px,1.2vw,18px);line-height:1.6;color:var(--sub);max-width:54ch;margin-top:16px}
.kr-wir .kr-zahlen{display:grid;grid-template-columns:1fr!important;gap:0;margin:0;background:var(--card);border:1px solid var(--line);border-radius:var(--r-lg);padding:8px clamp(22px,3vw,36px);box-shadow:var(--shadow-md)}
.kr-wir .kr-zahlen div{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);align-items:center;gap:18px;background:none;border:0;border-radius:0;border-top:1px solid var(--line);padding:24px 0}
.kr-wir .kr-zahlen div:first-child{border-top:0}
.kr-wir .kr-zahlen div:hover{transform:translateX(4px)}
.kr-wir .kr-zahlen b{font-size:clamp(40px,4vw,58px);color:var(--kalt-deep)}
.kr-wir .kr-zahlen span{white-space:normal;font-size:16px;color:var(--ink);font-weight:600}
.kr-bento{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.kr-karte{position:relative;overflow:hidden;background:var(--card);border:1px solid var(--line);border-radius:var(--r-md);padding:28px 26px;display:flex;flex-direction:column;gap:10px;transition:transform .4s var(--spring),box-shadow .4s var(--spring),border-color .3s}
.kr-karte:hover{transform:translateY(-4px);box-shadow:var(--shadow-md);border-color:var(--kalt)}
.kr-kic{color:var(--kalt-deep);display:block;line-height:0}.kr-kic svg{width:30px;height:30px}
.kr-karte h3{font-family:var(--fh);font-weight:800;font-size:clamp(19px,1.5vw,22px);letter-spacing:-.025em;line-height:1.2;margin:8px 0 0}
.kr-karte p{margin:0;color:var(--sub);font-size:15.5px;line-height:1.55}
.kr-k-rocket{grid-column:span 2}
.kr-k-rocket p{max-width:46ch}
.kr-leiter{list-style:none;margin:auto 0 0;padding:22px 0 0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;align-items:end;height:170px}
.kr-leiter li{height:var(--h);border-radius:12px 12px 4px 4px;background:var(--kalt-soft);display:flex;align-items:flex-end;padding:10px 12px;transition:background .3s}
.kr-leiter li:last-child{background:var(--kalt);}
.kr-leiter li:last-child span{color:#fff}
.kr-leiter span{font-size:14px;font-weight:700;color:var(--kalt-deep)}
.kr-karte:hover .kr-leiter li:not(:last-child){background:color-mix(in srgb,var(--kalt) 22%,#fff)}
.kr-k-globe{grid-column:span 2;background:var(--ink);border-color:var(--ink);display:grid;grid-template-columns:minmax(0,1fr) auto;column-gap:24px;align-items:center}
.kr-k-globe>*:not(.kr-gross){grid-column:1}
.kr-k-globe .kr-gross{grid-column:2;grid-row:1/span 3}
.kr-k-globe h3{color:#fff}.kr-k-globe p{color:#C9D3E1}.kr-k-globe .kr-kic{color:#8FC2FF}
.kr-k-globe:hover{border-color:var(--ink)}
.kr-karte .kr-gross{margin:0;font-family:var(--fh);font-weight:800;font-size:clamp(56px,6vw,88px);letter-spacing:-.05em;line-height:.9;color:#fff!important;text-align:right}
.kr-gross small{display:block;font-size:16px;letter-spacing:.04em;font-weight:700;color:#8FC2FF;margin-top:8px}
@media (max-width:1000px){.kr-bento{grid-template-columns:repeat(2,minmax(0,1fr))}.kr-wir-grid{grid-template-columns:1fr}}
@media (max-width:640px){.kr-bento{grid-template-columns:1fr}.kr-k-rocket,.kr-k-globe{grid-column:auto}.kr-k-globe{grid-template-columns:1fr}.kr-k-globe .kr-gross{grid-column:1;grid-row:auto;text-align:left;margin-top:10px}.kr-leiter{height:150px;gap:6px}.kr-leiter span{font-size:13px;letter-spacing:-.02em}.kr-leiter li{padding:8px 0;justify-content:center}.kr-wir .kr-zahlen div{grid-template-columns:1fr;gap:4px;padding:18px 0}}
.kr-hero{text-align:left;padding-bottom:0!important}
.kr-hero-grid{display:grid;grid-template-columns:1.05fr .95fr;gap:clamp(32px,5vw,72px);align-items:center}
.kr-hero .kick{justify-content:flex-start}
.kr-hero h1{font-size:clamp(44px,5.4vw,80px)}
.kr-hero .lead{justify-self:start;max-width:44ch;margin:22px 0 0;text-align:left}
.kr-hero .hero-cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px;justify-content:flex-start}
.kr-hero-bild{margin:0;border-radius:var(--r-lg);overflow:hidden;aspect-ratio:4/3.4;box-shadow:var(--shadow-md)}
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
.kr-struktur{margin-top:28px;gap:0}
.kr-struktur li{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:16px;padding:16px 0;border-top:1px solid rgba(255,255,255,.12);font-size:16px;line-height:1.5}
.kr-struktur li b{color:#fff;font-weight:700}
.kr-struktur li span{color:var(--night-sub,#B7C4D6)}
.kr-opener{margin-top:22px;font-size:16px;color:var(--sub)}
.kr-form{background:var(--card);border:1px solid var(--line);border-radius:var(--r-lg);padding:clamp(24px,3vw,36px);display:grid;gap:16px;box-shadow:var(--shadow-md)}
.kr-form label{display:grid;gap:7px;font-size:14.5px;font-weight:600;color:var(--ink)}
.kr-form small{font-weight:400;color:var(--sub);font-size:13.5px}
.kr-form input,.kr-form select,.kr-form textarea{font:inherit;font-weight:400;font-size:16px;padding:13px 15px;border:1.5px solid var(--line2);border-radius:14px;background:#fff;color:var(--ink);width:100%;box-sizing:border-box;transition:border-color .25s}
.kr-form input:focus,.kr-form select:focus,.kr-form textarea:focus{outline:none;border-color:var(--kalt)}
.kr-form select{-webkit-appearance:none;appearance:none;min-height:50px;padding-right:44px;background:#fff url("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 24 24%27 fill=%27none%27 stroke=%27%230B1424%27 stroke-width=%272.2%27 stroke-linecap=%27round%27%3E%3Cpath d=%27m6 9 6 6 6-6%27/%3E%3C/svg%3E") no-repeat right 14px center/18px}
.kr-zwei{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.kr-form button{justify-self:start}
.kr-honig{position:absolute;left:-9999px;opacity:0}
.kr-danke{margin:0;padding:14px 16px;border-radius:14px;background:var(--kalt-soft);color:var(--ink);font-size:15.5px}
.kr-ds{margin:0;font-size:13.5px;color:var(--sub)}.kr-ds a{text-decoration:underline}
.kr-hero-bild,.kr-duo-bild{position:relative}
.kr-hero-bild img,.kr-duo-bild img{position:absolute;inset:0;width:100%!important;height:100%!important;max-width:none;object-fit:cover;display:block;transition:transform .8s var(--ease)}
.kr-hero-bild:hover img,.kr-duo-bild:hover img{transform:scale(1.03)}
.kr-duo-bild.kr-duo-hoch{aspect-ratio:16/9;width:100%;align-self:center}

.kr-liste{list-style:none;margin:28px 0 0;padding:0;display:grid}
.kr-liste li{display:grid;grid-template-columns:minmax(0,.75fr) minmax(0,1.25fr);gap:18px;padding:16px 0;border-top:1px solid var(--line);font-size:16px;line-height:1.5;transition:padding-left .3s var(--ease)}
.kr-liste li:last-child{border-bottom:1px solid var(--line)}
.kr-liste li:hover{padding-left:6px}
.kr-liste li b{color:var(--ink);font-weight:700}
.kr-liste li span{color:var(--sub)}
.kr-duo-bild.kr-duo-breit{aspect-ratio:auto;min-height:340px}
.kr-liste-zwei{grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:clamp(32px,5vw,72px);margin-top:0}
.kr-liste-zwei li{display:grid;grid-template-columns:28px minmax(0,1fr);column-gap:14px;padding:22px 0}
.kr-liste-zwei li>span:last-child{grid-column:2}
.kr-lic{grid-row:span 2;color:var(--kalt-deep);padding-top:2px}
.kr-lic svg{width:24px;height:24px}
.kr-duo,.kr-hero-grid{align-items:stretch}
.kr-hero-text{align-self:center}
.kr-wir .kr-duo-bild,.kr-hero-bild{align-self:stretch;height:auto}
.kr-hero-bild{aspect-ratio:auto!important;min-height:340px}
.kr-duo-text{align-self:start}
.kr-liste-zwei li:nth-last-child(2){border-bottom:1px solid var(--line)}
.kr-liste-zwei li b{display:block;font-family:var(--fh);font-weight:800;font-size:19px;letter-spacing:-.02em;margin-bottom:6px}
.kr-zahlen{grid-template-columns:minmax(0,1.4fr) minmax(0,1fr) minmax(0,1fr)}.kr-zahlen span{white-space:nowrap}
.kr-duo{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(32px,5vw,72px);align-items:center}
.kr-duo-bild{margin:0;border-radius:var(--r-lg);overflow:hidden;aspect-ratio:4/3}
.kr-duo-text p:not(.kick){font-size:clamp(16px,1.2vw,18px);line-height:1.6;color:var(--sub);max-width:52ch;margin-top:16px}
.kr-struktur li{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:16px;padding:16px 0;border-top:1px solid var(--line);font-size:16px;line-height:1.5}
.kr-struktur li:last-child{border-bottom:1px solid var(--line)}
.kr-struktur li b{color:var(--ink);font-weight:700}
.kr-struktur li span{color:var(--sub)}
.kr-struktur{margin-top:28px;gap:0}
.kr-bew-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(32px,5vw,72px);align-items:start}
.kr-ablauf{list-style:none;margin:28px 0 0;padding:0;display:grid;gap:12px}
.kr-schritt{display:grid;grid-template-columns:40px 1fr;column-gap:16px;align-items:start;background:var(--card);border:1px solid var(--line);border-radius:var(--r-md);padding:18px 20px;transition:transform .35s var(--spring),border-color .3s}
.kr-schritt:hover{transform:translateX(4px);border-color:var(--kalt)}
.kr-nr{grid-row:span 2;display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:var(--ink);color:#fff;font-weight:800;font-size:16px}
.kr-schritt h3{font-family:var(--fh);font-weight:800;font-size:18px;letter-spacing:-.02em;margin:0;line-height:1.3}
.kr-schritt p{margin:4px 0 0;color:var(--sub);font-size:15.5px;line-height:1.5}
.kr-form-kopf{margin:0;font-size:13.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--kalt-deep)}
@media (max-width:1000px){.kr-stellen,.kr-gruende{grid-template-columns:1fr 1fr}}
@media (max-width:900px){.kr-hero-grid,.kr-duo,.kr-bew-grid{grid-template-columns:1fr}.kr-duo:not(.kr-duo-um) .kr-duo-bild{order:2}}
@media (max-width:640px){.kr-stellen,.kr-gruende,.kr-zwei{grid-template-columns:1fr}.kr-zahlen{gap:8px}.kr-zahlen div{padding:14px 10px}.kr-zahlen{grid-template-columns:repeat(3,minmax(0,1fr))}.kr-zahlen span{font-size:13px;white-space:normal}.kr-struktur li,.kr-liste li{grid-template-columns:1fr;gap:2px}.kr-liste-zwei{grid-template-columns:1fr}.kr-hero-bild{aspect-ratio:4/3!important;min-height:0}.kr-liste-zwei li{grid-template-columns:28px minmax(0,1fr)}.kr-duo-bild.kr-duo-breit{min-height:0;aspect-ratio:16/9}.kr-liste-zwei li:nth-last-child(2){border-bottom:0}.kr-duo-bild.kr-duo-hoch{min-height:0;aspect-ratio:4/3}.kr-hero h1{font-size:clamp(40px,11vw,54px)}.kr-form button{justify-self:stretch}.kr-leiter span{hyphens:manual;text-align:center;line-height:1.15}}
"""
