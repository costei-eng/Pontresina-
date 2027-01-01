"""Startet den Claude-Auftrag auch für das Gartenstudio Männedorf (Journal, Outlook-Kalender).

Das Repo Maennedorf erkennt Buchungen selbst und meldet sie Samira. Hier wird nur seine öffentliche
aufenthalte.json gelesen und mit tools/maennedorf_start.json verglichen, damit ein einziger Auftrag mit
einem einzigen Schlüssel für beide Wohnungen genügt (Entscheid 01.01.2027). Nur Daten, keine Namen.
Ein gescheiterter Start wird beim nächsten Lauf wiederholt.
"""
import json
import os
import sys
from datetime import date, datetime
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import belegung

QUELLE = "https://raw.githubusercontent.com/costei-eng/Maennedorf/main/aufenthalte.json"
STAND = os.path.join("tools", "maennedorf_start.json")


def abgleich(jetzt, stand, heute, start):
    """jetzt = [(an, ab)], stand = bisheriger Stand oder None (Ausgangslage), start = Funktion. Gibt neuen Stand."""
    if stand is None:
        return {"bekannt": sorted(list(x) for x in jetzt), "anreise": []}
    bekannt = {tuple(x) for x in stand["bekannt"]}
    anreise = {tuple(x) for x in stand["anreise"]}
    h = heute.isoformat()
    neu = sorted(x for x in jetzt if x not in bekannt and x[0] >= h)
    weg = sorted(x for x in bekannt if x not in jetzt and x[0] > h)
    if len(neu) + len(weg) > 2:  # Kalender-Umstellung, keine echten Buchungen
        belegung.melden({"title": "Männedorf: viele Kalenderänderungen, bitte prüfen", "tags": ["warning"],
                         "message": "Claude wurde nicht gestartet. Bitte in Claude «Buchungen Männedorf prüfen» schreiben."})
        bekannt = (bekannt - set(weg)) | set(neu)
    else:
        for x in neu:
            if start("neu", *x):
                bekannt.add(x)
        for x in weg:
            if start("storno", *x):
                bekannt.discard(x)
    for x in sorted(bekannt & set(jetzt)):  # am Vortag Check-in und Gastdaten übernehmen
        tage = (date.fromisoformat(x[0]) - heute).days
        if tage in (0, 1) and x not in anreise and start("anreise", *x):
            anreise.add(x)
    return {"bekannt": sorted(list(x) for x in bekannt if x[1] >= h),
            "anreise": sorted(list(x) for x in anreise if x[1] >= h)}


def main():
    if os.environ.get("MAENNEDORF_AN") != "ja":
        print("Männedorf: noch nicht eingeschaltet")
        return
    daten = json.loads(belegung.lade(QUELLE))
    jetzt = {(a["an"], a["ab"]) for a in daten["aufenthalte"]}
    try:
        with open(STAND, encoding="utf-8") as f:
            stand = json.load(f)
    except FileNotFoundError:
        stand = None
    heute = datetime.now(ZoneInfo("Europe/Zurich")).date()
    neu = abgleich(jetzt, stand, heute, lambda *a: belegung.claude_starten(*a, objekt="Maennedorf"))
    if neu != stand:
        with open(STAND, "w", encoding="utf-8") as f:
            json.dump(neu, f, indent=1)
    print(f"Männedorf: {len(jetzt)} Aufenthalte geprüft")


if __name__ == "__main__":
    main()
