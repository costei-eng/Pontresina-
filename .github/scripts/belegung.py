"""Holt die iCal-Kalender (Airbnb, Booking, Interhome, Vrbo) und schreibt nur die belegten Tage als JSON.

Männedorf hat eigenes Repo (costei-eng/Maennedorf) mit eigenem Kalender.
Die Links stehen als GitHub-Secrets (z. B. ICAL_PONTRESINA_AIRBNB) und erscheinen nie im Repo.
Ausgabe: <ordner>/belegung.json  ->  {"stand": "...", "belegt": ["2026-12-01", ...]}
"""
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone

OBJEKTE = {
    "pontresina": ["ICAL_PONTRESINA_AIRBNB", "ICAL_PONTRESINA_BOOKING", "ICAL_PONTRESINA_INTERHOME", "ICAL_PONTRESINA_VRBO"],
}
TAGE_VORAUS = 400


def lade(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Belegungskalender)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def datum(wert):
    m = re.search(r"(\d{8})", wert)
    return datetime.strptime(m.group(1), "%Y%m%d").date() if m else None


def aufenthalte(ics):
    """Liste (start, ende) je Kalendereintrag; ende = Abreisetag."""
    out = []
    text = ics.replace("\r\n ", "").replace("\n ", "")
    for block in text.split("BEGIN:VEVENT")[1:]:
        start = ende = None
        for zeile in block.splitlines():
            if zeile.startswith("DTSTART"):
                start = datum(zeile.split(":", 1)[-1])
            elif zeile.startswith("DTEND"):
                ende = datum(zeile.split(":", 1)[-1])
        if start:
            out.append((start, ende or start + timedelta(days=1)))
    return out


def belegte_tage(ics):
    tage = set()
    text = ics.replace("\r\n ", "").replace("\n ", "")
    for block in text.split("BEGIN:VEVENT")[1:]:
        start = ende = None
        for zeile in block.splitlines():
            if zeile.startswith("DTSTART"):
                start = datum(zeile.split(":", 1)[-1])
            elif zeile.startswith("DTEND"):
                ende = datum(zeile.split(":", 1)[-1])
        if start:
            ende = ende or start + timedelta(days=1)
            t = start
            while t < ende:  # Abreisetag bleibt frei
                tage.add(t)
                t += timedelta(days=1)
    return tage


def zusammenfassen(quellen, heute):
    """Aufenthalte aus allen Kalendern, ohne Doppelte.
    quellen = Liste je Kalender in Rangfolge (Airbnb, Booking, Interhome, Vrbo). Ein Eintrag aus einem
    späteren Kalender zählt nur für Nächte, die noch kein früherer Kalender abdeckt (importierte
    Sperren decken oft mehrere Buchungen am Stück ab und dürfen sie nicht zusammenhängen).
    Reststücke von höchstens 2 Nächten direkt an einem Aufenthalt sind Puffer-Sperren und entfallen."""
    def gueltig(s, e):
        return (e > heute and (e - s).days <= 60 and (s - heute).days < 330
                and not (s <= heute and (e - s).days <= 1))
    fertig = []
    for roh in quellen:
        for s, e in sorted((s, e) for s, e in roh if gueltig(s, e)):
            stuecke = [(s, e)]
            for a, b in fertig:
                neu = []
                for x, y in stuecke:
                    if y <= a or x >= b:
                        neu.append((x, y))
                        continue
                    if x < a:
                        neu.append((x, a))
                    if y > b:
                        neu.append((b, y))
                stuecke = neu
            for x, y in stuecke:
                if y <= heute:  # Reststück liegt ganz in der Vergangenheit (Sammelsperre über beendete Aufenthalte)
                    continue
                angrenzend = any(x == b or y == a for a, b in fertig)
                if angrenzend and (y - x).days <= 2:
                    continue
                fertig.append((x, y))
    return [[s, e] for s, e in sorted(fertig)]


def melden(titel, text, klick):
    thema = os.environ.get("NTFY_TOPIC", "").strip()
    if not thema:
        return
    req = urllib.request.Request(f"https://ntfy.sh/{thema}", data=text.encode("utf-8"), method="POST",
                                 headers={"Title": titel.encode("utf-8").decode("latin-1", "replace"),
                                          "Click": klick, "Tags": "broom"})
    try:
        urllib.request.urlopen(req, timeout=20)
    except Exception as e:
        print(f"Push nicht gesendet ({type(e).__name__})")


def reinigung(ordner, quellen, heute):
    """Schreibt <ordner>/aufenthalte.json für die Seite reinigung.html und meldet neue/stornierte
    Aufenthalte per Push (ntfy). Keine Namen, nur Daten."""
    pfad = os.path.join(ordner, "aufenthalte.json")
    try:
        with open(pfad, encoding="utf-8") as f:
            alt = json.load(f)
    except (OSError, ValueError):
        alt = None
    jetzt = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    alte = {(a["an"], a["ab"]): a for a in (alt or {}).get("aufenthalte", [])}
    neu = []
    for s, e in zusammenfassen(quellen, heute):
        # Laufender Aufenthalt: Portale kürzen den Beginn täglich (vergangene Nächte fallen weg).
        # Gleiche Abreise und früherer Beginn bekannt -> ursprüngliches Anreisedatum behalten, keine Meldung.
        if s <= heute:
            frueher = [an for an, ab in alte if ab == e.isoformat() and an < s.isoformat()]
            if frueher:
                s = date.fromisoformat(min(frueher))
        k = (s.isoformat(), e.isoformat())
        neu.append({"an": k[0], "ab": k[1], "neu_seit": alte[k]["neu_seit"] if k in alte else (jetzt if alt else None)})
    neue_keys = {(a["an"], a["ab"]) for a in neu}
    storniert = [a for k, a in alte.items() if k not in neue_keys and date.fromisoformat(a["an"]) > heute]
    for a in (alt or {}).get("storniert", []):  # Stornos 14 Tage lang anzeigen
        if (a["an"], a["ab"]) not in neue_keys and a.get("seit", jetzt) >= (datetime.now(timezone.utc) - timedelta(days=14)).strftime("%Y-%m-%dT%H:%MZ"):
            storniert.append(a)
    storniert = [{"an": a["an"], "ab": a["ab"], "seit": a.get("seit", jetzt)} for a in storniert]
    storniert = list({(a["an"], a["ab"]): a for a in storniert}.values())
    daten = {"stand": jetzt, "aufenthalte": neu, "storniert": storniert}
    if alt and alt.get("aufenthalte") == neu and alt.get("storniert") == storniert:
        return
    with open(pfad, "w", encoding="utf-8") as f:
        json.dump(daten, f, ensure_ascii=False, indent=1)
    if alt is None:
        print(f"{ordner}: {len(neu)} Aufenthalte als Ausgangslage gespeichert (keine Meldung)")
        return
    d = lambda x: date.fromisoformat(x).strftime("%d.%m.")
    dy = lambda x: date.fromisoformat(x).strftime("%d.%m.%Y")
    wa = lambda t: "https://wa.me/?text=" + urllib.parse.quote(t)
    gruss = "\nLiebe Grüsse\nBertram"
    # Beginn in der Vergangenheit = nie eine neue Buchung, nur Rest einer Kalendersperre -> keine Meldung
    neue = [a for a in neu if (a["an"], a["ab"]) not in alte and a["an"] >= heute.isoformat()]
    stornos = [a for a in storniert if (a["an"], a["ab"]) in alte]
    if len(neue) + len(stornos) > 2:  # sieht nach Kalender-Umstellung aus, nicht nach echten Buchungen
        zeilen = [f"neu {d(a['an'])}-{dy(a['ab'])}" for a in neue] + [f"weg {d(a['an'])}-{dy(a['ab'])}" for a in stornos]
        melden("Pontresina: viele Kalenderänderungen - NICHT an Ana senden, bitte prüfen",
               "\n".join(zeilen), "https://pontresina.aava.ch/pontresina/reinigung.html")
        return
    for a in neue:
        text = f"Hallo Ana\nWir haben eine Buchung vom {d(a['an'])}-{dy(a['ab'])}\nBitte um Reinigung am {dy(a['ab'])}{gruss}"
        melden("Neue Buchung Pontresina - an Ana senden", text, wa(text))
    for a in stornos:
        text = f"Hallo Ana\nDie Buchung vom {d(a['an'])}-{dy(a['ab'])} wurde storniert. Die Reinigung am {dy(a['ab'])} entfällt.{gruss}"
        melden("Storno Pontresina - an Ana senden", text, wa(text))


def main():
    heute = date.today()
    grenze = heute + timedelta(days=TAGE_VORAUS)
    fehler = 0
    for ordner, secrets in OBJEKTE.items():
        urls = [os.environ.get(s, "").strip() for s in secrets]
        urls = [u for u in urls if u]
        if not urls:
            print(f"{ordner}: kein Kalender-Link hinterlegt, übersprungen")
            continue
        tage, quellen = set(), []
        for u in urls:
            try:
                ics = lade(u)
                tage |= belegte_tage(ics)
                quellen.append(aufenthalte(ics))
            except Exception as e:  # Link nie ausgeben
                fehler += 1
                print(f"{ordner}: ein Kalender konnte nicht geladen werden ({type(e).__name__})")
        if not fehler:  # nur mit vollständigen Daten, sonst falsche «Stornos»
            reinigung(ordner, quellen, heute)
        liste = sorted(t.isoformat() for t in tage if heute <= t <= grenze)
        os.makedirs(ordner, exist_ok=True)
        pfad = os.path.join(ordner, "belegung.json")
        try:
            with open(pfad, encoding="utf-8") as f:
                if json.load(f).get("belegt") == liste:
                    print(f"{ordner}: unverändert ({len(liste)} belegte Tage)")
                    continue
        except (OSError, ValueError):
            pass
        with open(pfad, "w", encoding="utf-8") as f:
            json.dump({"stand": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "belegt": liste}, f, indent=0)
        print(f"{ordner}: {len(liste)} belegte Tage")
    sys.exit(1 if fehler else 0)


if __name__ == "__main__":
    main()
