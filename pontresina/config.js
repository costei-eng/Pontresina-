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
  airbnbUrl: "",      // PLATZHALTER: Airbnb-Inserat Pontresina
  bookingUrl: "",     // PLATZHALTER: Booking.com-Inserat
  interhomeUrl: "",   // PLATZHALTER: Interhome-Inserat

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
    { datei: "fotos/01_balkon.webp", text: "Blick vom Südbalkon auf Bach, Lärchenwald und Bernina Express" },
    { datei: "fotos/02_kueche.webp", text: "Küche mit Jura-Kaffeevollautomat und Holzdecke" },
    { datei: "fotos/03_haus_winter.webp", text: "Chesa Romana im Winter" },
    { datei: "fotos/04_bernina_winter.webp", text: "Bernina-Linie im Winter, direkt beim Haus" },
    { datei: "fotos/05_steinbock.webp", text: "Steinböcke oberhalb von Pontresina" },
    { datei: "fotos/06_abendrot.webp", text: "Abendrot über Pontresina" },
    { datei: "fotos/07_garage.jpg", text: "Reservierter Platz in der Tiefgarage" },
  ]
};
