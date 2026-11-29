"""Holt die iCal-Kalender (Airbnb, Booking) und schreibt nur die belegten Tage als JSON.

Männedorf hat eigenes Repo (costei-eng/Maennedorf) mit eigenem Kalender.
Die Links stehen als GitHub-Secrets (z. B. ICAL_PONTRESINA_AIRBNB) und erscheinen nie im Repo.
Ausgabe: <ordner>/belegung.json  ->  {"stand": "...", "belegt": ["2026-12-01", ...]}
"""
import json
import os
import re
import sys
import urllib.request
from datetime import date, datetime, timedelta, timezone

OBJEKTE = {
    "pontresina": ["ICAL_PONTRESINA_AIRBNB", "ICAL_PONTRESINA_BOOKING", "ICAL_PONTRESINA_INTERHOME"],
}
TAGE_VORAUS = 400


def lade(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Belegungskalender)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def datum(wert):
    m = re.search(r"(\d{8})", wert)
    return datetime.strptime(m.group(1), "%Y%m%d").date() if m else None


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
        tage = set()
        for u in urls:
            try:
                tage |= belegte_tage(lade(u))
            except Exception as e:  # Link nie ausgeben
                fehler += 1
                print(f"{ordner}: ein Kalender konnte nicht geladen werden ({type(e).__name__})")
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
