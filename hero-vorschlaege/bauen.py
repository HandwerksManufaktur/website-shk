#!/usr/bin/env python3
"""Fünf Hero-Vorschläge für die Hauptseite (SHK-Branchenpartner), eine noindex-Seite unter /hero-vorschlaege/.

Noah, 05.12.2026: „mach mal ne extra seite wo du mir nochmal 5 verschiedene vorschläge für den hero schickst, sodass der hero
theoretisch ähnlich ist wie bei der alten hwm seite etc. mit diesen 3 säulen oder so oder vielleicht nicht mal unbedingt so
sondern einfach komplett videos im hintergrund, da können wir dann z.b. fischer und entenmann einfach die video cuts mit reinnehmen“

Texte = die Texte, die heute live im Hero stehen (keine neuen Sätze). Clips in v/ (geschnitten aus Entenmann- und Fischer-Material).
    python3 bauen.py
"""
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER.parent / "neu"))
from optimierung import fonts_css  # noqa: E402

V = "/hero-vorschlaege/v/"
KICK = "Branchenpartner für SHK-Betriebe"
LEAD = "Wir bringen dir Monteure und Aufträge für Bad und Wärmepumpe aus deinem Umkreis und bauen die Website dazu."
CTA = '<a class="btn" href="/potenzialanalyse/">Erstgespräch vereinbaren <span aria-hidden="true">→</span></a>'
GOOGLE = '<p class="google"><span class="sterne" aria-hidden="true">★★★★★</span> <b>5,0</b> bei Google</p>'
# Wechselwort in eigener Zeile; alle Wörter liegen übereinander im selben Feld, die Zeile ist so breit wie das längste Wort (Noah, 05.12.2026: „nicht jedes mal nen Bruch“)
H1 = 'Mehr<br><span class="wechsel"><span class="an">Monteure</span><span>Bad-Aufträge</span><span>Anlagenmechaniker</span><span>Heizungs-Aufträge</span><span>PV-Aufträge</span><span>Klima-Aufträge</span></span><br>aus deinem Umkreis.'
LIVE = '<span class="live">Live in unter 2 Wochen.</span>'


def vid(clips, cls="", lauf=False):
    """Ein Video; mehrere Clips laufen nacheinander (data-folge)."""
    erst = clips[0]
    folge = "|".join(clips)
    return (f'<video class="{cls}" muted playsinline {"loop " if lauf or len(clips) == 1 else ""}preload="none" '
            f'poster="{V}{erst}.jpg" data-folge="{folge}" data-quelle="{V}{erst}.mp4"></video>')


def kopf(hell=True, n=1, titel=""):
    logo = "logo-hm-quer-schwarz.svg" if hell else "logo-hm-quer-weiss.svg"
    return (f'<div class="nr" aria-hidden="true"><b>{n}</b>{titel}</div>'
            f'<header class="leiste"><img src="/assets/{logo}" alt="HandwerksManufaktur" width="170" height="46">'
            f'<nav><span>Monteure</span><span>Aufträge</span><span>Websites</span><span>Über uns</span>'
            f'<span class="nav-cta">Potenzialanalyse</span></nav></header>')


def v1():
    saeulen = [
        ("Monteure.", "Bewerbungen aus deinem Umkreis", ["e-speicher", "f-monteur", "e-heizung"], "s1"),
        ("Aufträge.", "Bad &amp; Wärmepumpe", ["f-bad", "f-sanierung", "e-bad"], "s2"),
        ("Website.", "Gebaut für dein Gewerk", ["e-inhaber", "e-wagen", "f-team"], "s3"),
    ]
    s = "".join(f'<figure class="saeule {c}">{vid(cl)}<figcaption><b>{t}</b><small>{u}</small></figcaption></figure>' for t, u, cl, c in saeulen)
    return f'''<section class="var v1 dunkel">{kopf(False, 1, "Drei Säulen, wie auf der alten HWM-Seite")}
  <div class="saeulen">{s}</div>
  <div class="text"><p class="kick">{KICK}</p><h1>{H1}</h1><p class="lead">{LEAD}</p><div class="cta">{CTA}</div>{GOOGLE}</div>
</section>'''


def v2():
    return f'''<section class="var v2 dunkel">{kopf(False, 2, "Vollbild-Film aus Fischer und Entenmann")}
  {vid(["film"], "hinten", lauf=True)}<div class="schleier"></div>
  <div class="text mitte"><p class="kick">{KICK}</p><h1>{H1}</h1>{LIVE}<p class="lead">{LEAD}</p><div class="cta">{CTA}</div>{GOOGLE}</div>
  <p class="quelle">Im Film: Entenmann Haustechnik · FISCHER Bad Heizung Solar</p>
</section>'''


def v3():
    band = [["f-team"], ["e-flex"], ["f-bad"], ["e-wagen"], ["f-heizung"], ["e-speicher"], ["f-wagen"]]
    b = "".join(f'<figure class="kachel k{i}">{vid(c, lauf=True)}</figure>' for i, c in enumerate(band))
    return f'''<section class="var v3 hell">{kopf(True, 3, "Heller Hero, darunter Filmband")}
  <div class="text mitte"><p class="kick">{KICK}</p><h1>{H1}</h1>{LIVE}<p class="lead">{LEAD}</p><div class="cta">{CTA}</div></div>
  <div class="band">{b}</div>
</section>'''


def v4():
    return f'''<section class="var v4 hell">{kopf(True, 4, "Text links, Kacheln mit Filmen rechts")}
  <div class="geteilt">
    <div class="text"><p class="kick">{KICK}</p><h1>{H1}</h1>{LIVE}<p class="lead">{LEAD}</p><div class="cta">{CTA}</div>{GOOGLE}</div>
    <div class="bento">
      <figure class="b-gross">{vid(["f-team", "f-wagen"])}<figcaption>FISCHER · Chemnitz</figcaption></figure>
      <figure class="b-a">{vid(["e-flex", "e-speicher"])}</figure>
      <figure class="b-b">{vid(["f-bad", "f-sanierung"])}</figure>
      <figure class="b-c">{vid(["e-inhaber", "e-wagen"])}<figcaption>Entenmann · Weilheim</figcaption></figure>
    </div>
  </div>
</section>'''


def v5():
    saeulen = [(["f-monteur", "e-heizung"], "p1", "Monteure"), (["f-bad", "e-bad"], "p2", "Aufträge"), (["e-wagen", "f-team"], "p3", "Website")]
    s = "".join(f'<figure class="pfeiler {c}">{vid(cl)}<figcaption>{t}</figcaption></figure>' for cl, c, t in saeulen)
    return f'''<section class="var v5 hell">{kopf(True, 5, "Drei Säulen wie im Logo, heller Grund")}
  <div class="geteilt">
    <div class="text"><p class="kick">{KICK}</p><h1>{H1}</h1>{LIVE}<p class="lead">{LEAD}</p><div class="cta">{CTA}</div>{GOOGLE}</div>
    <div class="pfeiler-reihe">{s}</div>
  </div>
</section>'''


CSS = r"""
:root{--ink:#0B1424;--sub:#4A5666;--kalt:#1E90E8;--warm:#F5762B;--night:#0B1424;--night-sub:#9AA8BC;--paper:#F5F7FA;
--regler:linear-gradient(90deg,#1E90E8 0%,#7A7EC8 50%,#F5762B 100%);--f:'Inter',system-ui,sans-serif;--fh:'Archivo','Inter',sans-serif}
*{box-sizing:border-box;margin:0}
html{background:var(--paper)}
body{font-family:var(--f);color:var(--ink);background:var(--paper);-webkit-font-smoothing:antialiased;overflow-x:clip}
.einleitung{max-width:1240px;margin:0 auto;padding:40px 24px 24px}
.einleitung h2{font-family:var(--fh);font-weight:800;font-size:clamp(26px,3vw,36px);letter-spacing:-.03em}
.einleitung p{color:var(--sub);margin-top:8px;font-size:16px}
.var{position:relative;min-height:100svh;overflow:hidden;display:flex;flex-direction:column;border-top:1px solid rgba(11,20,36,.08)}
.var.dunkel{background:#0E1320;color:#fff}
.var.hell{background:linear-gradient(180deg,#EEF4FB 0%,#F7F4F1 100%)}
.nr{position:absolute;left:16px;bottom:16px;z-index:20;display:flex;align-items:center;gap:10px;background:#fff;color:var(--ink);
 font-size:14px;font-weight:600;padding:6px 14px 6px 6px;border-radius:999px;box-shadow:0 6px 24px -8px rgba(0,0,0,.35)}
.nr b{display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:var(--ink);color:#fff;font-size:15px}
.leiste{position:relative;z-index:10;display:flex;align-items:center;justify-content:space-between;max-width:1240px;width:100%;margin:0 auto;padding:22px 24px}
.leiste img{height:34px;width:auto}
.leiste nav{display:flex;gap:26px;align-items:center;font-size:15px;font-weight:600}
.leiste .nav-cta{background:var(--ink);color:#fff;padding:11px 20px;border-radius:999px}
.dunkel .leiste .nav-cta{background:#fff;color:var(--ink)}
.text{container-type:inline-size;width:100%}
.kick{display:inline-flex;align-items:center;gap:10px;font-size:clamp(15px,1.35vw,19px);font-weight:650;color:var(--ink);padding:9px 18px 9px 16px;
 border-radius:999px;background:rgba(255,255,255,.75);box-shadow:0 0 0 1px rgba(11,20,36,.09),0 6px 18px -10px rgba(11,20,36,.25);margin-bottom:22px}
.kick::before{content:"";width:30px;height:3px;border-radius:2px;background:var(--regler)}
.dunkel .kick{background:rgba(255,255,255,.1);color:#fff;box-shadow:0 0 0 1px rgba(255,255,255,.18);backdrop-filter:blur(10px)}
h1{font-family:var(--fh);font-weight:800;letter-spacing:-.045em;line-height:.98;font-size:min(clamp(40px,6.2vw,92px),calc(100cqi / 9.4))}
.wechsel{display:inline-grid;white-space:nowrap;color:var(--kalt)}
.wechsel>span{grid-area:1/1;opacity:0;transform:translateY(.25em);transition:opacity .45s,transform .45s}
.wechsel>span.an{opacity:1;transform:none}
.text:not(.mitte) .wechsel>span{justify-self:start}.text.mitte .wechsel>span{justify-self:center}
.dunkel .wechsel{color:#6CB9F5}
.live{display:block;font-family:'Instrument Serif',serif;font-style:italic;font-weight:400;color:var(--warm);font-size:clamp(34px,4.6vw,68px);letter-spacing:-.01em;line-height:1.1;margin-top:6px}
.lead{font-size:clamp(17px,1.4vw,20px);line-height:1.55;color:var(--sub);max-width:600px;margin-top:22px}
.dunkel .lead{color:#C9D2DE}
.cta{margin-top:30px;display:flex;gap:12px;flex-wrap:wrap}
.btn{display:inline-flex;align-items:center;gap:10px;background:var(--ink);color:#fff;font-weight:650;font-size:17px;padding:17px 28px;border-radius:999px;text-decoration:none;transition:transform .2s,box-shadow .2s}
.btn:hover{transform:translateY(-2px);box-shadow:0 14px 30px -12px rgba(11,20,36,.5)}
.dunkel .btn{background:#fff;color:var(--ink)}
.google{margin-top:22px;font-size:15px;color:var(--sub)}.dunkel .google{color:#C9D2DE}
.sterne{color:#F2B33D;letter-spacing:2px}
.text.mitte{text-align:center;margin:0 auto;display:flex;flex-direction:column;align-items:center}
.text.mitte .lead{margin-left:auto;margin-right:auto}
.text.mitte .cta{justify-content:center}
video{display:block;width:100%;height:100%;object-fit:cover;background:#1a2233}
figure{margin:0}

/* 1 Drei Säulen dunkel */
.v1 .saeulen{position:absolute;top:0;bottom:0;right:0;left:46%;display:flex;gap:18px;align-items:flex-end;justify-content:flex-end;padding:0 48px 0 0}
.v1::before{content:"";position:absolute;inset:0;z-index:4;pointer-events:none;background:linear-gradient(90deg,#0E1320 0%,#0E1320 36%,rgba(14,19,32,.55) 45%,rgba(14,19,32,0) 50%)}
.v1 .saeule{position:relative;width:33%;overflow:hidden;border-radius:18px 18px 0 0;transform-origin:bottom;animation:hoch 1.1s cubic-bezier(.2,.8,.2,1) both}
.v1 .s1{height:62%;clip-path:polygon(0 12%,100% 0,100% 100%,0 100%);animation-delay:.05s}
.v1 .s2{height:78%;clip-path:polygon(0 12%,100% 0,100% 100%,0 100%);animation-delay:.2s}
.v1 .s3{height:92%;clip-path:polygon(0 10%,100% 0,100% 100%,0 100%);animation-delay:.35s}
.v1 .saeule::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,19,32,.15) 0%,rgba(14,19,32,.05) 40%,rgba(14,19,32,.85) 100%)}
.v1 figcaption{position:absolute;left:24px;top:18%;z-index:2;color:#fff;display:flex;flex-direction:column;gap:2px}
.v1 figcaption b{font-size:17px}.v1 figcaption small{font-size:14px;color:#D6DDE7}
.v1 .text{position:relative;z-index:5;margin:auto 0;padding:24px 24px 96px max(24px,calc((100vw - 1240px)/2 + 24px));max-width:760px}
.v1 h1,.v4 h1,.v5 h1{font-size:min(clamp(40px,5vw,78px),calc(100cqi / 9.4))}
.v1 h1{text-shadow:0 2px 30px rgba(0,0,0,.45)}
@keyframes hoch{from{transform:translateY(40%);opacity:0}to{transform:none;opacity:1}}

/* 2 Vollbild-Film */
.v2 .hinten{position:absolute;inset:0;z-index:0}
.v2 .schleier{position:absolute;inset:0;z-index:1;background:radial-gradient(ellipse at 50% 55%,rgba(10,14,24,.55) 0%,rgba(10,14,24,.78) 70%),linear-gradient(180deg,rgba(10,14,24,.5),rgba(10,14,24,.2) 40%,rgba(10,14,24,.8))}
.v2 .text{position:relative;z-index:2;margin:auto;padding:24px 24px 110px;max-width:1000px}
.v2 .quelle{position:absolute;right:24px;bottom:22px;z-index:3;font-size:13px;color:#B7C2D1}

/* 3 Hell + Filmband */
.v3 .text{padding:5vh 24px 0;max-width:1000px}
.v3 .band{display:flex;gap:16px;justify-content:center;align-items:flex-end;margin-top:auto;padding:48px 0 0;width:118%;margin-left:-9%}
.v3 .kachel{flex:1;overflow:hidden;border-radius:20px 20px 0 0;height:230px;box-shadow:0 20px 40px -20px rgba(11,20,36,.35)}
.v3 .k1,.v3 .k5{height:290px}.v3 .k3{height:330px}.v3 .k0,.v3 .k6{height:200px}

/* 4 Geteilt + Bento */
.geteilt{display:grid;grid-template-columns:1.02fr 1fr;gap:48px;align-items:center;max-width:1240px;width:100%;margin:auto;padding:24px 24px 96px}
.v4 .bento{display:grid;grid-template-columns:1fr 1fr 1fr;grid-template-rows:280px 190px;gap:14px}
.v4 .bento figure{position:relative;overflow:hidden;border-radius:22px;box-shadow:0 24px 50px -28px rgba(11,20,36,.45)}
.v4 .b-gross{grid-row:1;grid-column:1/4}
.v4 figcaption{position:absolute;left:14px;bottom:12px;background:rgba(255,255,255,.92);color:var(--ink);font-size:13px;font-weight:600;padding:5px 12px;border-radius:999px}

/* 5 Säulen wie im Logo */
.v5 .pfeiler-reihe{display:flex;gap:16px;align-items:flex-end;height:560px}
.v5 .pfeiler{position:relative;flex:1;overflow:hidden;border-radius:16px;animation:hoch 1.1s cubic-bezier(.2,.8,.2,1) both;box-shadow:0 30px 60px -30px rgba(11,20,36,.5)}
.v5 .p1{height:58%;animation-delay:.05s}.v5 .p2{height:79%;animation-delay:.2s}.v5 .p3{height:100%;animation-delay:.35s}
.v5 figcaption{position:absolute;left:12px;bottom:12px;background:#fff;color:var(--ink);font-size:14px;font-weight:650;padding:6px 13px;border-radius:999px}

@media (max-width:900px){
 .leiste nav span:not(.nav-cta){display:none}
 .leiste img{height:28px}
 .geteilt{grid-template-columns:1fr;gap:32px;padding-bottom:90px}
 .v1 .saeulen{position:relative;inset:auto;left:auto;height:300px;padding:0 16px;gap:10px;margin-top:8px}
 .v1::before{display:none}
 .v1 .saeule{width:33%}
 .v1 figcaption{left:12px;top:16%}.v1 figcaption b{font-size:14px}.v1 figcaption small{display:none}
 .v1 .text{padding:28px 20px 96px}
 .v3 .band{width:150%;margin-left:-25%;gap:10px}.v3 .kachel{height:150px}.v3 .k3{height:200px}.v3 .k1,.v3 .k5{height:175px}.v3 .k0,.v3 .k6{height:130px}
 .v4 .bento{grid-template-rows:210px 120px}
 .v5 .pfeiler-reihe{height:340px;gap:10px}
 .v5 figcaption{font-size:12px;padding:4px 10px}
 .v2 .quelle{left:16px;right:auto;bottom:auto;top:84px}
 .v4 figcaption{font-size:11px;padding:4px 9px;white-space:nowrap;left:8px;bottom:8px}
}
@media (prefers-reduced-motion:reduce){.v1 .saeule,.v5 .pfeiler{animation:none}}
"""

JS = r"""
// Wechselwort wie live (Bad-Aufträge → Monteure → Heizungs-Aufträge)
document.querySelectorAll('.wechsel').forEach(el=>{const w=[...el.children];let i=0;
 setInterval(()=>{w[i].classList.remove('an');i=(i+1)%w.length;w[i].classList.add('an')},2600)});
// Videos erst laden, wenn sichtbar; mehrere Clips nacheinander
const io=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;
 if(e.isIntersecting){if(!v.src){v.src=v.dataset.quelle}v.play().catch(()=>{})}else v.pause()}),{rootMargin:'200px'});
document.querySelectorAll('video[data-quelle]').forEach(v=>{io.observe(v);const f=v.dataset.folge.split('|');
 if(f.length>1){let i=0;v.addEventListener('ended',()=>{i=(i+1)%f.length;v.src='/hero-vorschlaege/v/'+f[i]+'.mp4';v.play().catch(()=>{})})}});
"""


def seite():
    return f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Hero-Vorschläge · HandwerksManufaktur</title>
<style>{fonts_css()}{CSS}</style></head><body>
<div class="einleitung"><h2>Fünf Vorschläge für den Hero</h2><p>Texte wie heute live. Filme aus Entenmann und FISCHER. Nummer unten links.</p></div>
{v1()}{v2()}{v3()}{v4()}{v5()}
<script>{JS}</script></body></html>
'''


if __name__ == "__main__":
    (HIER / "index.html").write_text(seite(), encoding="utf-8")
    print("✓ hero-vorschlaege/index.html")
