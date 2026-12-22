/* SHK-Seite v3 — Messung: was geklickt wird, wie weit gelesen wird, welcher Knopf den Termin bringt.
   GA4 (G-STBDT88H69) + Contentsquare/Hotjar (Heatmaps, Klick-Karten, Sitzungsaufzeichnung) lädt der Kopf
   verzögert (erste Berührung oder 3,5 s nach dem Laden), damit PageSpeed nicht leidet. Hier hängen nur die
   Ereignisse dran; bis die Skripte da sind, sammelt dataLayer alles. Eingebaut 27.09.2026 (Noah). */
(function () {
  // Ratgeber: jedes Ereignis trägt den Artikel mit, damit sich Wissensseiten einzeln auswerten lassen (29.09.2026)
  const artikel = (location.pathname.match(/\/wissen\/([^/]+)\//) || [])[1] || (/\/wissen\/$/.test(location.pathname) ? 'uebersicht' : '');
  const g = (name, p) => { try { window.gtag && gtag('event', name, Object.assign({ seite: location.pathname }, artikel ? { artikel } : {}, p || {})); } catch (e) {} };
  const kurz = s => (s || '').replace(/\s+/g, ' ').trim().slice(0, 90);

  // Wo auf der Seite: Navigation, Fuß, Menü oder die Sektion (id, sonst erste Überschrift)
  const bereich = el => {
    if (el.closest('.nav')) return 'navigation';
    if (el.closest('.mobilmenu')) return 'menue-mobil';
    if (el.closest('.fuss')) return 'fusszeile';
    const s = el.closest('main > section, main > div > section, section');
    if (!s) return 'sonstiges';
    if (s.matches('.hero, .uhero')) return 'hero';
    if (s.id) return s.id;
    const h = s.querySelector('h1, h2, .kick');
    return kurz(h && h.textContent).slice(0, 50) || (s.className.split(' ')[0] || 'sektion');
  };

  // Calendly bekommt die Herkunft mit — steht dann im Termin (Calendly + Close): welche Seite, welcher Knopf
  const mitHerkunft = (a, wo) => {
    try {
      const url = new URL(a.href);
      url.searchParams.set('utm_source', 'shk-website');
      url.searchParams.set('utm_medium', 'website');
      url.searchParams.set('utm_campaign', (location.pathname.replace(/^\/neu/, '').replace(/\//g, '') || 'start'));
      url.searchParams.set('utm_content', wo);
      a.href = url.toString();
    } catch (e) {}
  };

  // Ratgeber: welche Handlungsaufforderung zieht (Mitte/Ende/Seitenleiste) und welcher Querlink zur Hauptseite
  document.addEventListener('click', e => {
    const c = e.target.closest('[data-cta]');
    if (c) g('wissen_cta', { position: c.dataset.cta, link_text: kurz(c.textContent) });
    const q = e.target.closest('.wx-quer a, .wx-karte');
    if (q) g(q.matches('.wx-karte') ? 'wissen_weiter' : 'wissen_quer', { ziel: q.getAttribute('href') });
  }, { capture: true, passive: true });

  // Ratgeber: „gelesen" = 75 % des Artikeltexts im Bild und mindestens 30 Sekunden auf der Seite
  const text = document.querySelector('.wx-text');
  if (text) {
    const start = Date.now(); let gemeldet = false;
    const pruef = () => {
      if (gemeldet) return;
      const r = text.getBoundingClientRect();
      const gelesen = (innerHeight - r.top) / r.height;
      if (gelesen >= 0.75 && Date.now() - start >= 30000) { gemeldet = true; g('wissen_gelesen', { sekunden: Math.round((Date.now() - start) / 1000) }); }
    };
    addEventListener('scroll', pruef, { passive: true }); setInterval(pruef, 5000);
  }

  document.addEventListener('click', e => {
    const a = e.target.closest('a[href]');
    const b = e.target.closest('button');
    if (a) {
      const href = a.getAttribute('href') || '';
      const wo = bereich(a);
      const p = { link_text: kurz(a.textContent), link_url: a.href, bereich: wo, knopf: a.matches('.btn, .nav-cta') ? 'ja' : 'nein' };
      if (/calendly\.com/.test(href)) { mitHerkunft(a, wo); g('termin_klick', p); }
      else if (href.startsWith('tel:')) g('telefon_klick', p);
      else if (href.startsWith('mailto:')) g('mail_klick', p);
      else if (/potenzialanalyse/.test(href)) g('cta_klick', p);
      else if (href.startsWith('#')) g('sprung_klick', p);
      else if (a.host && a.host !== location.host) g('extern_klick', p);
      else g(a.matches('.btn, .nav-cta') ? 'cta_klick' : 'navigation_klick', p);
      return;
    }
    if (b) {
      if (b.matches('.play')) { const k = b.closest('.fall-karte, article, section'); g('video_start', { video: kurz(k && (k.querySelector('h2, h3, .erg') || {}).textContent), bereich: bereich(b) }); }
      else if (b.matches('.burger')) g('menue_klick', { offen: b.getAttribute('aria-expanded') !== 'true' ? 'ja' : 'nein' });
      else if (b.matches('.ton')) g('reel_ton', { bereich: bereich(b) });
      else g('knopf_klick', { link_text: kurz(b.getAttribute('aria-label') || b.textContent), bereich: bereich(b) });
    }
  }, { capture: true, passive: true });

  // FAQ: welche Frage wird aufgeklappt
  document.querySelectorAll('details.faq-item').forEach(d => d.addEventListener('toggle', () => { if (d.open) g('faq_offen', { frage: kurz(d.querySelector('summary') && d.querySelector('summary').textContent) }); }));

  // Lesetiefe 25/50/75/100 % (GA4 misst von sich aus nur 90 %)
  const marken = [25, 50, 75, 100]; const erreicht = new Set();
  const tiefe = () => {
    const h = document.documentElement.scrollHeight - innerHeight;
    const pz = h > 0 ? (scrollY / h) * 100 : 100;
    marken.forEach(m => { if (pz >= m - 1 && !erreicht.has(m)) { erreicht.add(m); g('scroll_tiefe', { prozent: m }); } });
  };
  let t; addEventListener('scroll', () => { clearTimeout(t); t = setTimeout(tiefe, 200); }, { passive: true });

  // Welche Sektion wirklich gesehen wurde (erreicht die Bildmitte, gilt auch für Sektionen höher als der Bildschirm) — zeigt, wo die Leute aussteigen
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { g('sektion_gesehen', { bereich: bereich(e.target), nr: String(e.target.dataset.nr) }); io.unobserve(e.target); } }), { rootMargin: '-45% 0px -45% 0px', threshold: 0 });
  document.querySelectorAll('main > section, main > div > section').forEach((s, i) => { s.dataset.nr = i + 1; io.observe(s); });
})();

/* Cookieloser Seitenzähler (Worker seiten-zaehler, D1 zaehler-db — gebaut im Chat „HWM Website Überarbeitung", 29.09.2026).
   Nichts im Browser gespeichert, keine IP, keine Nutzer-Kennung → keine Einwilligung nötig. Zählt Aufrufe, Klicks (Knopftext),
   Formulare (Ereignis 'hwm:lead') und Lesetiefe für die Montags-Mail (web_wochenbericht.py, Block „Seitenzähler").
   11.11.2026 (Noah: „Tracking genauer … granularer … messen, wenn jemand von Skael kommt … MUSS ausgeklammert werden, wenn ich,
   Claude oder Hetzner die Seite aufruft"): Klickposition (x ‰ der Breite, y px, Element-Pfad) für die eigene Klick-Karte im Cockpit,
   Betrieb aus dem Skael-Link (utm_content), Marke „hwm-ich" (einmal ?hwm-ich=1 → dieser Browser zählt in jedem Netz als eigener Besuch). */
(() => { if (!/(^|\.)handwerksmanufaktur\.digital$/.test(location.hostname)) return;
const Z='https://seiten-zaehler.handwerksmanufaktur.workers.dev/z', id=Math.random().toString(36).slice(2,12), g=innerWidth<768?'m':'d';
let I=0,L='';try{const q=new URLSearchParams(location.search);if(q.has('hwm-ich')){if(q.get('hwm-ich')==='0')localStorage.removeItem('hwm-ich');else localStorage.setItem('hwm-ich','1');const hw=document.createElement('div');hw.textContent=q.get('hwm-ich')==='0'?'Dieser Browser zählt wieder mit.':'✓ Dieser Browser zählt nicht mit (eigener Besuch).';hw.style.cssText='position:fixed;left:50%;bottom:24px;transform:translateX(-50%);z-index:99999;background:#111;color:#fff;font:15px/1.4 system-ui,sans-serif;padding:12px 18px;border-radius:10px';addEventListener('load',()=>{document.body.appendChild(hw);setTimeout(()=>hw.remove(),4000)})}I=localStorage.getItem('hwm-ich')==='1'?1:0;L=(q.get('hwm_lead')||(q.get('utm_source')==='skael'?q.get('utm_content'):'')||(/^\/termin-bestaetigt\//.test(location.pathname)?new URLSearchParams(window.__TQ||location.search).get('invitee_uuid'):'')||(/^\/gespraech\//.test(location.pathname)&&/^\d{10}$/.test(q.get('t')||'')?'gs'+q.get('t')+'-'+(q.get('b')||'').toLowerCase().replace(/[^a-z0-9]+/g,'-').slice(0,24):'')||'').replace(/[^\w-]/g,'').slice(0,40)}catch(e){}
const s=(t,x)=>{const d=JSON.stringify(Object.assign({t,s:location.hostname,p:location.pathname,g,id,w:innerWidth,i:I},L?{lead:L}:{},x||{}));try{if(!(navigator.sendBeacon&&navigator.sendBeacon(Z,new Blob([d],{type:'text/plain'}))))fetch(Z,{method:'POST',body:d,keepalive:true,mode:'no-cors'})}catch(e){}};
let r='direkt';try{const q=new URLSearchParams(location.search);if(q.get('utm_source'))r='utm:'+q.get('utm_source');else if(document.referrer){const h=new URL(document.referrer).hostname.replace(/^www\./,'');if(h&&h!==location.hostname)r=h}}catch(e){}
s('v',{r});
window.hwmZaehler={s,id};
// Video-Messung (23.12.2026, Noah: „wie lange bleiben die auf den Videos“): je Video nur mit Ton — Start, 25/50/75/100 % und Sekunden mit Ton (art w, ziel „<video>:<marke>“)
(function(S){var V=new WeakMap(),mk=function(v){if(!V.has(v))V.set(v,{n:(v.id||v.getAttribute('data-name')||'video').slice(0,30),sek:0,t0:0,m:{}});return V.get(v)},ist=function(v){return v&&v.tagName==='VIDEO'},
an=function(v){var o=mk(v);if(!o.t0)o.t0=Date.now();if(!o.m.s){o.m.s=1;S('w',{z:o.n+':start'})}},stop=function(v){var o=mk(v);if(o.t0){o.sek+=(Date.now()-o.t0)/1000;o.t0=0}};
document.addEventListener('play',function(e){if(ist(e.target)&&!e.target.muted)an(e.target)},true);
document.addEventListener('volumechange',function(e){var v=e.target;if(!ist(v))return;if(v.muted)stop(v);else if(!v.paused)an(v)},true);
document.addEventListener('pause',function(e){if(ist(e.target))stop(e.target)},true);
document.addEventListener('timeupdate',function(e){var v=e.target;if(!ist(v)||v.muted||!v.duration)return;var o=mk(v),p=v.currentTime/v.duration*100;[25,50,75,100].forEach(function(q){if(p>=(q===100?97:q)&&!o.m[q]){o.m[q]=1;S('w',{z:o.n+':'+q})}})},true);
var ende=function(){document.querySelectorAll('video').forEach(function(v){if(!V.has(v))return;var o=V.get(v),lief=!!o.t0;stop(v);if(lief)o.t0=Date.now();var k=Math.round(o.sek);if(k>0&&k!==o.g){o.g=k;S('w',{z:o.n+':sek:'+k})}})};
document.addEventListener('visibilitychange',function(){if(document.visibilityState==='hidden')ende()});addEventListener('pagehide',ende)})(s);
try{const pl=document.createElement('script');pl.async=true;pl.src='https://seiten-zaehler.handwerksmanufaktur.workers.dev/plus.js';document.head.appendChild(pl)}catch(e){}
const ep=n=>{const t=[];for(let i=0;n&&n.nodeType===1&&i<4;i++){let k=n.tagName.toLowerCase();if(n.id){t.unshift(k+'#'+n.id);break}const c=(n.getAttribute('class')||'').trim().split(/\s+/)[0];t.unshift(c?k+'.'+c:k);n=n.parentElement}return t.join('>').slice(0,160)};
document.addEventListener('click',e=>{const a=e.target.closest('a,button,summary');if(!a)return;const t=(a.getAttribute('aria-label')||a.textContent||'').trim().replace(/\s+/g,' ').slice(0,70);const h=a.getAttribute('href')||'';const de=document.documentElement;s('k',{z:t+(h.startsWith('tel:')?' → Anruf':h.startsWith('mailto:')?' → Mail':/calendly/.test(h)?' → Termin':''),x:Math.round(e.pageX/Math.max(1,de.scrollWidth)*1000),y:Math.round(e.pageY),el:ep(a)})},{capture:true});
document.addEventListener('hwm:lead',e=>s('f',{z:(e.detail&&e.detail.formular)||'formular'}));
// Verweildauer (09.11.2026): sichtbare Sekunden je Aufruf, gemeldet beim Verstecken/Verlassen (Summe bisher, der Zähler nimmt den größten Wert)
let sz=0,sa=document.visibilityState==='visible'?Date.now():0;const sd=()=>{if(sa){sz+=Date.now()-sa;sa=0}const k=Math.round(sz/1000);if(k>0)s('d',{z:String(k)})};document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='hidden')sd();else sa=Date.now()});addEventListener('pagehide',sd);
const m=[25,50,75,100],done=new Set();let l=false;addEventListener('scroll',()=>{if(l)return;l=true;requestAnimationFrame(()=>{l=false;const h=document.documentElement.scrollHeight-innerHeight;if(h<=0)return;const p=Math.round(scrollY/h*100);m.forEach(x=>{if(p>=x-2&&!done.has(x)){done.add(x);s('l',{z:String(x)})}})})},{passive:true});
})();
