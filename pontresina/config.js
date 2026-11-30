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

  // Kontakt für Anfragen (öffentlich sichtbar)
  kontaktEmail: "bertram.henning@outlook.com",

  // Buchungs-Links (öffnen am Handy direkt die App). Leer = Knopf wird nicht angezeigt.
  airbnbUrl: "https://www.airbnb.ch/rooms/37875180",
  bookingUrl: "https://www.booking.com/hotel/ch/apartment-chesa-romana-by-interhome.de.html",  // Inserat läuft über Interhome
  interhomeUrl: "https://www.interhome.ch/rental/dca0b20d5dc90b10e34cd81c583a6fb7",

  // Preise: auf Anfrage, wie Männedorf. Keine Beträge auf der Seite.
  preise: {
    hinweise: [
      "Preise auf Anfrage.",
      "Bestpreis bei Direktbuchung: rund 10 % günstiger als auf Airbnb und Booking.com.",
      "Kurtaxe, Bettwäsche, Handtücher, Energie und Cheminée-Holz inbegriffen.",
      "Kostenlose Stornierung bis 30 Tage vor Anreise (Direktbuchung, mit Kaution)."
    ],
    minNaechte: 7,   // An- und Abreise in der Regel am Samstag
    maxNaechte: 28
  },

  // Fotos: Dateien in den Ordner /fotos hochladen und hier eintragen.
  // Erstes Foto = Titelbild. Reihenfolge = Reihenfolge in der Galerie.
  fotos: [
    { datei: "fotos/11_balkon_liegestuhl.webp", text: "Liegestuhl auf dem Südbalkon" },
    { datei: "fotos/16_kaffee_balkon.webp", text: "Morgenkaffee auf dem Balkon" },
    { datei: "fotos/10_wohnraum.webp", text: "Wohnraum mit Fensterfront zum Balkon" },
    { datei: "fotos/01_balkon.webp", text: "Blick vom Südbalkon auf Bach, Lärchenwald und Bernina Express" },
    { datei: "fotos/12_schlafzimmer.webp", text: "Schlafzimmer mit Doppelbett und Blick ins Grüne" },
    { datei: "fotos/13_sitzecke.webp", text: "Sitzecke mit Blick auf den Balkon" },
    { datei: "fotos/02_kueche.webp", text: "Küche mit Jura-Kaffeevollautomat und Holzdecke" },
    { datei: "fotos/14_zimmer_einzelbett.webp", text: "Zimmer mit Einzelbett unter der Holzdecke" },
    { datei: "fotos/15_treppe.webp", text: "Holztreppe ins obere Geschoss" },
    { datei: "fotos/03_haus_winter.webp", text: "Chesa Romana im Winter" },
    { datei: "fotos/04_bernina_winter.webp", text: "Bernina-Linie im Winter, direkt beim Haus" },
    { datei: "fotos/05_steinbock.webp", text: "Steinböcke oberhalb von Pontresina" },
    { datei: "fotos/06_abendrot.webp", text: "Abendrot über Pontresina" },
    { datei: "fotos/07_garage.jpg", text: "Reservierter Platz in der Tiefgarage" },
  ]
};
