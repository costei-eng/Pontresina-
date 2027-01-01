# Gästeseiten Pontresina und Männedorf

Statische Gästeseiten (GitHub Pages), Sprache der Arbeit: Deutsch (Schweizer Schreibweise, kein ß).

| Seite | Datei | Live |
|---|---|---|
| Chesa Romana Pontresina | `index.html` | https://pontresina.aava.ch/ |
| Weiterleitung Männedorf | `maennedorf/index.html`, `Maennedorf/index.html` | leiten auf https://maennedorf.aava.ch/ weiter (eigenes Repo `costei-eng/Maennedorf`, Entscheid 29.11.2026) – nicht löschen, alte Links zeigen darauf |

## Regeln
- Veröffentlicht wird aus Branch `main` (Ordner `/`). Änderungen sind erst live, wenn sie in `main` sind; danach 1–2 Minuten warten und die Live-Seite prüfen.
- Jeder Text steht in vier Sprachen (DE, EN, IT, FR) – immer alle vier gleich ändern.
- Kontakt: nur über das Anfrageformular. Keine Telefonnummern (auch nicht von Hauswartung), kein WhatsApp-Link, keine Mailadresse als Text auf öffentlichen Seiten (Entscheid 30.11.2026). Telefonnummern gibt Bertram den Gästen bei der Ankunft separat.
- `Maennedorf/` und `maennedorf/` unterscheiden sich nur in der Gross-/Kleinschreibung. Auf einem Mac (Dateisystem ohne Unterscheidung) nie `git commit -a` oder `git add -A` verwenden, sonst überschreibt die Gästeseite die Weiterleitung. Nur die geänderte Datei einzeln hinzufügen.
- Geschützte Gäste-Infos (Telefonnummern, Nachbar, WLAN; JSON {"kontakte":[...],"wlan":[Netz,Passwort]}) stehen nur verschlüsselt in `index.html` (`LOCKED`, AES-GCM, Schlüssel aus dem Gäste-Code). Gäste erhalten den Code mit dem Zugangscode. Ändern: mit `tools/kontakte_entschluesseln.mjs` auslesen, anpassen, mit `tools/kontakte_verschluesseln.mjs` neu verschlüsseln. Code und Klartext nie ins Repo (Code steht in Bertrams OneDrive-Notiz).
- Türvideos (Karte «Schiebetür Wohnzimmer»): nur verlinken, nicht ins Repo kopieren (4B verlangt laut Impressum schriftliche Zustimmung). Der 4B-Knopf nutzt den Download-Link von https://www.4-b.ch/de/service/bedienungs-und-wartungsvideos/ (zweites Video, 720p); spielt er nicht mehr, dort den neuen Link holen.
- Bilder liegen in `img/` (Pontresina). `maennedorf/img/` ist Altbestand.
- Männedorf wird nur noch im Repo `costei-eng/Maennedorf` gepflegt (Seite, Kalender, Secrets).
- Gästeseiten Pontresina (`index.html`) und Männedorf (`gaeste/index.html` im Repo Maennedorf) haben denselben Funktionsumfang (Entscheid 09.12.2026): WLAN/Kontakte mit Gäste-Code, Geräte, Einkaufen, Restaurants, Ausflüge mit Filter und Favoriten, Wetter & Fahrplan, Notfall, Abreise. Neue Funktion immer in beiden einbauen.
- Plattform-Modus (Entscheid 09.12.2026): Standard-Link = Plattformgäste (Airbnb, Booking, Vrbo, Interhome, auch iPad in der Wohnung) – ohne «Wiederkommen»/10 %-Direktbuchung, ohne Feedbackformular (Airbnb-Regel gegen Abwerben und externe Bewertungen). Direktbucher erhalten den Link mit `?direkt`. Gesteuert über `var DIREKT` in beiden Gästeseiten (Gerät merkt sich `?direkt` 60 Tage in localStorage `aava_direkt`, damit die installierte App im Direkt-Modus bleibt; `?plattform` setzt zurück); Direktbuchungs-Hinweise immer an DIREKT koppeln.
- Installierbar (PWA, Entscheid 12.12.2026): `gaestebuch.webmanifest` (Gästebuch), `pontresina/buchen.webmanifest` (Buchung), Symbole in `icons/` (Foto Balkon, Gästebuch mit i-Zeichen), `sw.js` = Offline-Speicher (zuerst Netz). Gleich aufgebaut im Repo Maennedorf. Bei grösseren Änderungen `C` in `sw.js` hochzählen.
- Kontakt- und Feedbackformular: Block `var GF = …` (Web3Forms) ist in beiden Gästeseiten identisch – Änderungen in beiden übernehmen. Mail an Bertram immer Deutsch.

## Welcher Link für wen (Entscheid 12.12.2026) – Airbnb-Regeln nie verletzen
- Interessenten, Freunde, Bekannte, Anfragen per Mail/Website (noch nicht gebucht): https://pontresina.aava.ch/mieten (leitet auf die Startseite `/pontresina/`, oben beginnend).
- Plattformgäste (Airbnb, Booking, Vrbo, Interhome) und iPad: nur https://pontresina.aava.ch/ – nie `/mieten`, `/pontresina/`, `/direkt` oder `?direkt`, auch nicht per Mail/Nachricht.
- Direktbucher während des Aufenthalts: https://pontresina.aava.ch/direkt (leitet auf `/?direkt`). Weitergegebene Links immer ohne «?»: Sprache wählt die Seite selbst nach Handy-Sprache.
- Online-Check-in (Nuki-Mail/WhatsApp): `/checkin` (Plattformgäste), `/checkin-airbnb` (Airbnb, ohne Telefon/Mail-Abfrage), `/checkin-direkt` (Direktbucher). Das Nuki-Programm wählt den Link nach `quelle` in buchungen_manuell.csv.
- In Airbnb-/Plattform-Inseraten und -Nachrichten nie Links auf die eigene Website.

## Direktbuchung `pontresina/` (seit 08.12.2026 in 4 Sprachen)
- Deutsch in `pontresina/index.html` + `config.js`, EN/IT/FR in `pontresina/assets/i18n.js` (Schlüssel `t..` = `data-i18n`). Deutsche Änderung → alle drei Sprachen nachführen.
- `pontresina/assets/app.js` ist identisch mit `Maennedorf/assets/app.js` im Repo Maennedorf – Änderungen in beiden übernehmen.
- Google: Strukturdaten + og:-Tags im Kopf, `sitemap.xml` im Repo-Hauptordner (in der Search Console einreichen).
- Layout (12.12.2026): Menü `#topnav` im Titelbild, Steuerung per kleinem Script am Ende von index.html (nicht in app.js); Rechner ab 900 px breit (max. 1180 px) und zweispaltig (Titel links). Formular am Seitenende, kein fixer Anfrage-Knopf (zu aufdringlich). Gleich in Pontresina und Männedorf halten.
- Nach jeder Änderung an CSS/JS die Versionsnummer `?v=JJJJMMTT` in index.html erhöhen (sonst zeigen Browser die alte Fassung aus dem Zwischenspeicher).

## KI-Assistenten (Entscheid 30.12.2026)
- `tools/ki_dateien.py` (gleich in beiden Repos) schreibt aus `tools/ki_fakten.json` und `belegung.json` die Dateien `llms.txt`, `mieten/index.html` und den Text zwischen den Marken `KI-FREI`/`KI-PREIS` der Startseite. Läuft im Workflow «Belegung aktualisieren». Diese Stellen nie von Hand ändern.
- Ändern sich Fakten oder Preishinweise (`config.js`), auch `tools/ki_fakten.json` nachführen und das Skript laufen lassen.
- Direktpreise (Entscheid 30.12.2026, ersetzt «auf Anfrage»): einzige Quelle `tools/preise.json` (Airbnb-Nachtpreise). `ki_dateien.py` rechnet je freie Woche (Nächte + Endreinigung + 3. Gast) minus 10 % und schreibt `pontresina/preise.json`, llms.txt und Texte. Bei jeder Preisänderung auf Airbnb `tools/preise.json` nachführen. Männedorf bleibt «auf Anfrage».
- Anfrage-Link mit Reisedaten: `?von=JJJJ-MM-TT&bis=JJJJ-MM-TT&gaeste=N` füllt nur das Formular, gesendet wird vom Gast. Nur für KI-Assistenten; Bertram gibt weiterhin `/mieten` ohne «?» weiter. Nie an Plattformgäste.

## Google-Suche (30.12.2026)
- Zielsuchen: «Ferienwohnung Pontresina von privat» bzw. «Unterkunft Männedorf von privat». Die Begriffe stehen bewusst in Titel, Beschreibung, Zeile über der H1, H1 und Gastgeber-Text (alle vier Sprachen) – beim Umformulieren erhalten.
- In `#gallery` stehen 8 Fotos als normale Bilder für Google; `app.js` ersetzt sie sofort durch die Galerie. Ändern sich die ersten Fotos in `config.js`, auch dort und in den Strukturdaten (`image`) nachführen.

## Buchungsprozess (Entscheid 01.01.2027)
- `.github/scripts/belegung.py` erkennt neue, stornierte und anstehende Aufenthalte und startet damit den Claude-Auftrag (Secret `CLAUDE_TOKEN`): `neu`, `storno`, `zugang` (2 Tage vor Anreise, am Vortag als Kontrolle). Gemerkt in `pontresina/aufenthalte.json`, Feld `zugang`. Test: Workflow «Claude-Start testen».
- Meldungen ans Handy nur über `tools/meldung.py` (ntfy, sieben Vorlagen) bzw. Workflow «Meldung ans Handy». Öffentliches Repo: nie Gastnamen, Mailadressen oder Codes in Eingaben, Texten oder Protokollen.
- «Check-in fehlt» meldet `tools/meldung.py` nur 2 Tage vor der Anreise, am Vortag nicht mehr (Entscheid 01.01.2027). Ist die Mailadresse bekannt, legt der Lauf 2 Tage vorher zugleich die Zugangsmail als Outlook-Entwurf ab; sie enthält denselben Check-in-Hinweis (Vorlagen im OneDrive-Nuki-Ordner).
- Männedorf läuft über denselben Claude-Auftrag und Schlüssel: `.github/scripts/maennedorf.py` liest die öffentliche `aufenthalte.json` des Repos Maennedorf, merkt den Stand in `tools/maennedorf_start.json` und startet `neu`, `storno`, `anreise` mit `OBJEKT=Maennedorf`. Ein/aus: `MAENNEDORF_AN` in `belegung.yml`.
