"""Fertige Meldungen ans Handy (ntfy): Antippen öffnet WhatsApp oder kopiert den Text für das Portal.

Aufruf: python3 tools/meldung.py <vorlage> <anreise JJJJ-MM-TT> <abreise JJJJ-MM-TT> [--test] [--zeigen]
Öffentliches Repo: nie Gastnamen, Mailadressen, Telefonnummern oder Codes in Vorlagen und Eingaben.
Gesendet wird nur an Bertram. WhatsApp und Portalnachrichten schickt er selbst ab.
"""
import json, os, sys, urllib.parse, urllib.request
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

WT = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
AIRBNB = "https://www.airbnb.ch/hosting/messages"

# Vorlage: (Titel, Empfänger, Text). Empfänger «Gast» = Text kopieren und im Portal einfügen.
VORLAGEN = {
    "neu": ("Neue Buchung Pontresina", "Ana",
            "Wir haben eine Buchung vom {an}–{ab_j}.\nBitte um Reinigung am {ab_tag}."),
    "storno": ("Storno Pontresina", "Ana",
               "Die Buchung vom {an}–{ab_j} wurde storniert.\nDie Reinigung am {ab_tag} entfällt."),
    "verschoben": ("Buchung Pontresina verschoben", "Ana",
                   "Eine Buchung hat sich geändert, neu vom {an}–{ab_j}.\nBitte um Reinigung am {ab_tag}."),
    "nuki_fehler": ("Nuki-Störung Pontresina", "Ana",
                    "Das Nuki-Schloss in Pontresina hat eine Störung. Am {an_tag} kommen ab 15:00 neue Gäste. "
                    "Kannst du bitte kurz nachschauen und den Ersatzschlüssel bereithalten?"),
    "ohne_app": ("Gast ohne Nuki-App", "Ana",
                 "Am {an_tag} kommen Gäste ohne Nuki-App. Ich öffne ihnen die Tür aus der Ferne. "
                 "Bitte leg nach der Reinigung den Schlüssel gut sichtbar ins Körbchen in der Wohnung."),
    "mail_fehlt": ("Mailadresse fehlt", "Gast",
                   "Bald ist es so weit, am {an_tag} seid ihr bei uns in Pontresina. Möchtet ihr die Wohnung mit der "
                   "Nuki-App öffnen? Dann schickt uns bitte heute noch eure E-Mail-Adresse. Ohne App geht es auch: "
                   "Ruft uns bei der Ankunft kurz an, dann öffnen wir euch die Tür.\nHerzliche Grüsse\nBertram und Samira"),
    "checkin_fehlt": ("Online-Check-in fehlt", "Gast",
                      "Am {an_tag} seid ihr bei uns in Pontresina. Für die Gästemeldung an die Gemeinde fehlen uns noch "
                      "eure Angaben, das dauert 2 Minuten: https://pontresina.aava.ch/checkin-airbnb\n"
                      "Alternativ füllt ihr bitte vor Ort die Formulare im Block im Regal von Hand aus.\n"
                      "Herzliche Grüsse\nBertram und Samira"),
}


def bauen(vorlage, an, ab, test=False):
    titel, wer, text = VORLAGEN[vorlage]
    reinigung = ab + timedelta(days=1) if ab.weekday() == 6 else ab  # nie am Sonntag
    tag = lambda d: f"{WT[d.weekday()]}, {d:%d.%m.%Y}"
    text = text.format(an=f"{an:%d.%m.}", ab_j=f"{ab:%d.%m.%Y}", an_tag=tag(an), ab_tag=tag(reinigung))
    m = {"title": ("TEST – " if test else "") + f"{titel} ({an:%d.%m.}–{ab:%d.%m.})", "message": text}
    if wer == "Gast":
        m["tags"] = ["envelope"]
        m["actions"] = [{"action": "copy", "label": "Text kopieren", "value": text},
                        {"action": "view", "label": "Airbnb öffnen", "url": AIRBNB}]
    else:
        link = "https://wa.me/?text=" + urllib.parse.quote(text)
        m["tags"] = ["warning" if vorlage == "nuki_fehler" else "broom"]
        m["click"] = link
        m["actions"] = [{"action": "view", "label": f"WhatsApp an {wer}", "url": link}]
    if vorlage == "nuki_fehler":
        m["priority"] = 5
    return m


def faellig(vorlage, an, heute):
    """«Check-in fehlt» nur einmal, 2 Tage vor der Anreise (Entscheid 01.01.2027). Alles andere immer."""
    return vorlage != "checkin_fehlt" or (an - heute).days == 2


def main(a):
    m = bauen(a[0], date.fromisoformat(a[1]), date.fromisoformat(a[2]), "--test" in a)
    if "--zeigen" in a:
        print(json.dumps(m, ensure_ascii=False, indent=1))
        return
    if "--test" not in a and not faellig(a[0], date.fromisoformat(a[1]), datetime.now(ZoneInfo("Europe/Zurich")).date()):
        print("nicht gesendet: Check-in-Erinnerung nur 2 Tage vor der Anreise")
        return
    m["topic"] = os.environ["NTFY_TOPIC"].strip()
    req = urllib.request.Request("https://ntfy.sh", data=json.dumps(m).encode(), method="POST",
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        print("gesendet", r.status)


if __name__ == "__main__":
    main(sys.argv[1:])
