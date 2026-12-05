# Seite-1-Messung SHK-Website-Kunden, 05.12.2026

Auftrag (Noah, 05.12.2026): auf /auftraege/ beiläufig erwähnen, „dass x Kunden bei uns auf Seite 1 sind“. Regel: nur mit Messung, sonst weglassen.

## Ergebnis

**Keine Zahl auf der Seite.** Die Messung von heute ist nicht sauber genug, um eine Zahl zu tragen:

- Zwei Läufe derselben 24 Suchen im Abstand von zehn Minuten liefern verschiedene Plätze: nur 9 von 24 Suchen haben in beiden Läufen denselben Platz (bzw. beide Male keinen).
- Lauf 1: 4 von 11 Kunden mit mindestens einer der zwei Suchen auf Seite 1 (Goldacker Gebäudetechnik, Lanzinger GmbH, Erwin Schmidt & Sohn GmbH, Irlbacher GmbH).
- Lauf 2: 8 von 11 (Senftleben Haustechnik, Hannes Schmidt GmbH, Kramer Heizungsbau, Süßmeier Heizungstechnik GmbH, Goldacker Gebäudetechnik, Yannick Stimpfle SHK, Erwin Schmidt & Sohn GmbH, Irlbacher GmbH).
- In beiden Läufen auf Seite 1: 3 (Goldacker Gebäudetechnik, Erwin Schmidt & Sohn GmbH, Irlbacher GmbH).
- Lauf 1 zeigt viele Verzeichnisse, die ein Nutzer in Deutschland so kaum sieht (mapquest.com, es.cybo.com); Lauf 2 liegt nah am Register vom 23.09./19.10.2026 (`system/config/rankings.yaml`, Google.de mit `hl=de&gl=de`, die Nachmessung am 19.10. in Noahs Chrome). Apify schickt die Suche offenbar über wechselnde Standorte, `countryCode: de` reicht dafür nicht.
- Die Zahl hinge also daran, welchen Lauf man nimmt (4 oder 8 von 11). Das ist geschätzt, nicht gemessen. Deshalb steht auf /auftraege/ keine Zahl.

**Andere Wege, heute geprüft:**
- Serper (5 Schlüssel in `.env`): alle „Not enough credits“.
- Google.de im echten Browser vom Hetzner-Server (Standort Deutschland): sofort Captcha (`/sorry/`), nach der ersten Suche abgebrochen, nicht wiederholt.
- Chrome-Erweiterung in Noahs Chrome (der Weg, der am 19.10.2026 ging): kein Browser verbunden.
- Search Console: heute nicht abgefragt. Sie zeigt nur Domains, die in Noahs Google-Konto bestätigt sind, und nennt Durchschnittsplätze statt des Platzes für eine Suche.

**So wird es sauber:** dieselben Suchen einmal in Noahs Chrome über die Erweiterung (google.de, `hl=de&gl=de&pws=0`, Treffer aus `#rso a h3`), Ergebnis ins Register `system/config/rankings.yaml`. Steht die Zahl dort frisch, kommt sie als ein Satz in die Einleitung des Abschnitts (`SEITE1_SATZ` in `neu/build.py`).

## Wer gezählt würde (Website von uns gebaut und live)

| Kunde | Domain | Beleg, dass die Live-Seite von uns ist |
|---|---|---|
| Senftleben Haustechnik | richard-senftleben.de | Grundlage: Linie Webdesign · Google-Bewertung „Noah hat unsere Homepage erstellt und betreut diese“ |
| Hannes Schmidt GmbH | heizung-schmidt-kruen.de | Grundlage: Linie Webdesign (Onepager abgeschlossen) · Hinweis im Fuß der Seite |
| Kramer Heizungsbau | kramer-heizungsbau.de | Grundlage: Linie Webdesign (Onepager abgeschlossen); kein Hinweis im Fuß |
| Süßmeier Heizungstechnik GmbH | suessmeier-heizung-solar.de | Grundlage: Webdesign · Wartung · unser Vermerk im Seitencode |
| Goldacker Gebäudetechnik | goldacker-gebaeudetechnik.de | Grundlage: Webdesign (Onepager abgeschlossen) · Hinweis im Fuß |
| Yannick Stimpfle SHK | stimpfle-sanitaer.de | Grundlage: Webdesign (Onepager abgeschlossen) · Hinweis im Fuß |
| Haustechnik Buchschmid | haustechnik-buchschmid.de | Grundlage: Linie Webdesign; kein Hinweis im Fuß |
| Lanzinger GmbH | lanzinger-gmbh.de | Grundlage: Webdesign · Wartung · Hinweis im Fuß |
| Gallenberger SHK | gallenberger-shk.de | Grundlage: Linie Webdesign · Hinweis im Fuß |
| Erwin Schmidt & Sohn GmbH | erwin-schmidt-sohn.de | Grundlage: Multipager abgeschlossen, live_url erwin-schmidt-sohn.de · Hinweis im Fuß |
| Irlbacher GmbH | hs-irlbacher.de | Grundlage: Website abgeschlossen 21.10.2026 · „Erstellt von“-Hinweis im Fuß |
| Entenmann Haustechnik | entenmann-haustechnik.de | NICHT gezählt: neue Seite von uns ist noch Vorschau (Grundlage: „bereit zur Abnahme“), unter der Domain läuft die alte Seite |

Nicht dabei: FISCHER Chemnitz (Website nicht von uns, `system/config/rankings.yaml` → nicht_auf_hwm_website), Erich Sussmann GmbH (nur Aufträge-Kampagne, keine Website von uns), Heizung-Sanitär Klaß (nur Monteure-Kampagne).

## Messung 1 und 2 (Apify)

- Quelle: Apify-Actor `apify~google-search-scraper`, Eingabe `countryCode: de`, `languageCode: de`, ohne Anmeldung, nur organische Treffer (gleiche Methode wie `system/scripts/call_analyse.py`).
- Lauf 1: 2026-12-05T09:03:16.992Z (UTC), Lauf-ID `2IF09eHXqcpyCqHoH`, 2 Trefferseiten je Suche, Status **TIMED-OUT** (Zeitgrenze des Laufs erreicht; Seite 1 liegt für alle 24 Suchen vor, Seite 2 nicht für alle).
- Lauf 2 (Gegenprobe, gleiche 24 Suchen, 1 Trefferseite): 2026-12-05T09:13:02.035Z (UTC), Lauf-ID `t3cF7ZmntsoNJMkLC`, Status **SUCCEEDED**.
- Rohdaten mit den ersten zehn Domains je Suche: `seite1-messung-2026-12-05.json` (gleicher Ordner).

| Kunde | Suche | Lauf 1 | Lauf 2 | Register (Google.de im Browser) | Gefundene Adresse |
|---|---|---|---|---|---|
| Senftleben Haustechnik | haustechnik ehingen | nicht in den Treffern (von 19) | Platz 1 | Platz 1 am 23.09.2026 |  |
| Senftleben Haustechnik | heizung sanitär ehingen | nicht in den Treffern (von 19) | Platz 8 | nicht gemessen |  |
| Hannes Schmidt GmbH | heizung krün | Platz 11 (von 17) | Platz 1 | Platz 1 am 23.09.2026 | https://heizung-schmidt-kruen.de/impressum/ |
| Hannes Schmidt GmbH | sanitär krün | nicht in den Treffern (von 21) | nicht in den Treffern | nicht gemessen |  |
| Kramer Heizungsbau | heizungsbau kümmersbruck | nicht in den Treffern (von 20) | nicht in den Treffern | Platz 1 am 23.09.2026 |  |
| Kramer Heizungsbau | heizung kümmersbruck | nicht in den Treffern (von 20) | Platz 2 | nicht gemessen |  |
| Süßmeier Heizungstechnik GmbH | heizung moorenweis | nicht in den Treffern (von 18) | Platz 1 | Platz 1 am 23.09.2026 |  |
| Süßmeier Heizungstechnik GmbH | heizungsbauer moorenweis | nicht in den Treffern (von 17) | Platz 1 | nicht gemessen |  |
| Goldacker Gebäudetechnik | gebäudetechnik schöngeising | Platz 1 (von 18) | Platz 1 | Platz 1 am 23.09.2026 | https://goldacker-gebaeudetechnik.de/ |
| Goldacker Gebäudetechnik | heizung schöngeising | Platz 16 (von 17) | Platz 2 | nicht gemessen | https://goldacker-gebaeudetechnik.de/impressum/ |
| Yannick Stimpfle SHK | sanitär stadtbergen | nicht in den Treffern (von 10) | Platz 4 | Platz 3 am 23.09.2026 |  |
| Yannick Stimpfle SHK | heizung stadtbergen | nicht in den Treffern (von 19) | nicht in den Treffern | nicht gemessen |  |
| Haustechnik Buchschmid | haustechnik laaber | nicht in den Treffern (von 10) | nicht in den Treffern | Platz 4 am 23.09.2026 |  |
| Haustechnik Buchschmid | heizung laaber | nicht in den Treffern (von 10) | nicht in den Treffern | nicht gemessen |  |
| Lanzinger GmbH | heizung sanitär prittriching | nicht in den Treffern (von 8) | nicht in den Treffern | Platz 2 am 19.10.2026 |  |
| Lanzinger GmbH | heizung prittriching | Platz 2 (von 9) | nicht in den Treffern | nicht gemessen | https://lanzinger-gmbh.de/ |
| Gallenberger SHK | sanitär heizung erdweg | nicht in den Treffern (von 10) | nicht in den Treffern | Platz 18 am 23.09.2026 |  |
| Gallenberger SHK | heizung erdweg | nicht in den Treffern (von 10) | nicht in den Treffern | nicht gemessen |  |
| Erwin Schmidt & Sohn GmbH | heizung sanitär sindelfingen | Platz 6 (von 10) | Platz 7 | Platz 12 am 19.10.2026 | https://erwin-schmidt-sohn.de/ |
| Erwin Schmidt & Sohn GmbH | sanitär sindelfingen | Platz 1 (von 11) | Platz 8 | nicht gemessen | http://www.erwin-schmidt-sohn.de/ |
| Irlbacher GmbH | heizung fensterbach | Platz 4 (von 9) | nicht in den Treffern | nicht gemessen | https://www.hs-irlbacher.de/ |
| Irlbacher GmbH | sanitär fensterbach | nicht in den Treffern (von 9) | Platz 2 | nicht gemessen |  |
| Entenmann Haustechnik | haustechnik weilheim | Platz 6 (von 10) | nicht in den Treffern | Platz 4 am 23.09.2026 | http://www.entenmann-haustechnik.de/ |
| Entenmann Haustechnik | heizung weilheim | nicht in den Treffern (von 10) | Platz 10 | nicht gemessen |  |


Kosten der zwei Apify-Läufe: zusammen rund 0,26 USD (Gratis-Kontingent).
