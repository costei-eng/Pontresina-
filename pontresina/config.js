/*
 * ============================================================
 *  EINSTELLUNGEN – die einzige Datei, die Bertram anpassen muss
 *  (am Handy: GitHub-App oder github.com → Datei → Stift-Symbol)
 *  Aufbau gleich wie Gartenstudio Männedorf (Repo Maennedorf).
 *  Alles mit «PLATZHALTER» ist noch offen.
 * ============================================================
 */
window.SITE_CONFIG = {
  objektName: "Ferienwohnung Chesa Romana",

  // Adresse, an die das Anfrageformular die Mail richtet (wird nicht als Text angezeigt)
  kontaktEmail: "",   // leer: Anfragen laufen über Web3Forms, Adresse bleibt verborgen

  // Web3Forms-Schlüssel (web3forms.com). Ist er gesetzt, geht die Anfrage direkt per Web3Forms
  // an Bertram, die Mailadresse bleibt verborgen und kontaktEmail kann leer bleiben.
  // Impressum (Seite rechtliches.html). Gesetzlich nötig: Name und Postadresse.
  impressum: { name: "Bertram Henning", strasse: "Glärnischstrasse 123", ort: "8708 Männedorf" },

  // Gratis-Storno bei Direktbuchung (Tage vor Anreise), erscheint auf der Danke-Seite
  stornoTage: 30,

  web3formsKey: "41301d19-b551-4ef5-968a-095491fa10aa",

  // Buchungs-Links (öffnen am Handy direkt die App). Leer = Knopf wird nicht angezeigt.
  airbnbUrl: "https://www.airbnb.ch/rooms/37875180",
  bookingUrl: "",     // bewusst leer (Entscheid 30.11.2026: nur Airbnb)
  interhomeUrl: "",   // bewusst leer (Entscheid 30.11.2026: nur Airbnb)

  // Preise: Wochenpreise kommen aus tools/preise.json (Entscheid 30.12.2026, vorher «auf Anfrage»).
  preise: {
    liste: "preise.json",   // Tabelle «Freie Wochen»; leer = keine Beträge
    hinweise: [
      "Direktpreis je freie Woche siehe Tabelle, alles inbegriffen. Verbindlich ist unser Angebot.",
      "Bestpreis bei Direktbuchung: rund 10 % günstiger als der reguläre Preis auf Airbnb und Booking.com.",
      "Endreinigung, Kurtaxe, Bettwäsche, Handtücher, Energie und Cheminée-Holz inbegriffen.",
      "Kostenlose Stornierung bis 30 Tage vor Anreise.",
      "Direktbuchung: Anzahlung 30 % bei Buchung, Kaution CHF 500 (wird nach der Abreise zurückbezahlt)."
    ],
    minNaechte: 7,   // An- und Abreise in der Regel am Samstag
    maxNaechte: 28
  },

  // Fotos: Dateien in den Ordner /fotos hochladen und hier eintragen.
  // Quelle: Fotos von Isabelle (29.11.) und Airbnb-Inserat (30.11.).
  // Erstes Foto = Titelbild. Reihenfolge = Reihenfolge in der Galerie.
  fotos: [
    { datei: "fotos/11_balkon_liegestuhl.webp", text: "Liegestuhl auf dem Südbalkon" },
    { datei: "fotos/16_kaffee_balkon.webp", text: "Morgenkaffee auf dem Balkon" },
    { datei: "fotos/10_wohnraum.webp", text: "Wohnraum mit Fensterfront zum Balkon" },
    { datei: "fotos/01_balkon.webp", text: "Blick vom Südbalkon auf Bach, Lärchenwald und Bernina Express" },
    { datei: "fotos/12_schlafzimmer.webp", text: "Schlafzimmer mit Doppelbett und Blick ins Grüne" },
    { datei: "fotos/13_sitzecke.webp", text: "Sitzecke mit Blick auf den Balkon" },
    { datei: "fotos/17_cheminee.webp", text: "Wohnzimmer mit Cheminée und TV" },
    { datei: "fotos/18_wohnen_essen.webp", text: "Wohnen und Essen, Blick zur Küche" },
    { datei: "fotos/02_kueche.webp", text: "Küche mit Jura-Kaffeevollautomat und Holzdecke" },
    { datei: "fotos/14_zimmer_einzelbett.webp", text: "Zimmer mit Einzelbett unter der Holzdecke" },
    { datei: "fotos/19_bad.webp", text: "Bad mit Badewanne" },
    { datei: "fotos/20_gaeste_wc.webp", text: "Gäste-WC mit Waschmaschine und Tumbler" },
    { datei: "fotos/15_treppe.webp", text: "Holztreppe ins obere Geschoss" },
    { datei: "fotos/21_balkon_winter.webp", text: "Winterblick vom Balkon" },
    { datei: "fotos/22_bach_sommer.webp", text: "Der Bach vor dem Haus im Sommer" },
    { datei: "fotos/23_haus_sommer.webp", text: "Chesa Romana im Sommer" },
    { datei: "fotos/03_haus_winter.webp", text: "Chesa Romana im Winter" },
    { datei: "fotos/04_bernina_winter.webp", text: "Bernina-Linie im Winter, direkt beim Haus" },
    { datei: "fotos/05_steinbock.webp", text: "Steinböcke oberhalb von Pontresina" },
    { datei: "fotos/06_abendrot.webp", text: "Abendrot über Pontresina" },
    { datei: "fotos/07_garage.jpg", text: "Reservierter Platz in der Tiefgarage" },
  ]
};
