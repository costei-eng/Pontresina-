/*
 * ============================================================
 *  EINSTELLUNGEN – die einzige Datei, die Bertram anpassen muss
 *  (am Handy: GitHub-App oder github.com → Datei → Stift-Symbol)
 *  Aufbau gleich wie Chesa Romana Pontresina und Gartenstudio Männedorf.
 *  Eine leere Liste [] blendet den Abschnitt aus.
 * ============================================================
 */
window.SITE_CONFIG = {
  objektName: "Hymer B654 (1997)",

  // Adresse, an die das Anfrageformular die Mail richtet (wird nicht als Text angezeigt).
  // Keine Telefonnummer, kein WhatsApp (Entscheid 30.11.2026).
  kontaktEmail: "",   // leer: Anfragen laufen über Web3Forms, Adresse bleibt verborgen

  // Web3Forms-Schlüssel (web3forms.com). Ist er gesetzt, geht die Anfrage direkt per Web3Forms
  // an Bertram, die Mailadresse bleibt verborgen und kontaktEmail kann leer bleiben.
  web3formsKey: "41301d19-b551-4ef5-968a-095491fa10aa",

  // Preis: leer = «Preis auf Anfrage». Beispiel: "CHF 14'900"
  preis: "CHF 29'800",
  preisZusatz: "Verhandlungsbasis · Barzahlung oder Überweisung bei Übergabe",

  // Kurze Eckdaten (Kacheln oben)
  eckdaten: [
    "Baujahr 1997 (1. Inverkehrsetzung 04/1997)",
    "Fiat Ducato 2.5 Turbodiesel",
    "ca. 197'000 km",
    "Länge ca. 6,80 m",
    "Vollintegriert (B-Klasse)",
    "Heckbett und Hubbett"
  ],

  // Was gemacht wurde (Häkchen-Liste)
  highlights: [
    "MFK, Abgas- und Gasprüfung 2024",
    "Zahnriemen und Wasserpumpe erneuert",
    "Gasanlage samt Brenner erneuert",
    "Stossdämpfer und Reifen ersetzt",
    "Unterboden entrostet, Kotflügel geschweisst (Juni 2026)",
    "Solaranlage mit Wechselrichter 230 V (500 W Sinus)",
    "3 Batterien: Starter, Aufbau, Wechselrichter",
    "Neuer Vinylboden mit 12-V-Fussbodenheizung",
    "Neue Matratzen, Gardinen, Polster und Bezüge",
    "Professionell gereinigt"
  ],

  // Ehrliche Angaben zum Zustand. Leere Liste [] = Abschnitt ausblenden.
  zustand: [
    "28 Jahre alt: Gebrauchsspuren an Möbelkanten und Aussenhaut.",
    "Duschwanne hat einen Riss (alte Reparatur), Ersatz oder Neubeschichtung empfohlen.",
    "Ablauf am Waschbecken muss neu eingedichtet werden.",
    "Feuchtigkeit an Kabeldurchführungen unter dem Fahrzeug, Ursache noch in Abklärung."
  ],

  // Fotos: Dateien in den Ordner /fotos hochladen und hier eintragen.
  // Erstes Foto = Titelbild. Reihenfolge = Reihenfolge in der Galerie.
  fotos: [
    { datei: "fotos/03_aussen_seite.webp", text: "Hymer B654, vollintegriert auf Fiat Ducato" },
    { datei: "fotos/01_aussen_front.webp", text: "Seitenansicht mit Aufbautür und Dachreling" },
    { datei: "fotos/04_wohnraum_blick.webp", text: "Blick durch den Wohnraum zum Heckbett" },
    { datei: "fotos/05_sitzgruppe.webp", text: "Sitzgruppe mit neuen Polstern" },
    { datei: "fotos/07_heckbett.webp", text: "Heckbett mit neuer Matratze und Oberschränken" },
    { datei: "fotos/08_bett_licht.webp", text: "Heckbett mit Gardinen und indirektem Licht" },
    { datei: "fotos/06_sitzgruppe_tisch.webp", text: "Tisch – auch als Homeoffice nutzbar" },
    { datei: "fotos/09_vinylboden.webp", text: "Neuer Vinylboden mit Fussbodenheizung" },
    { datei: "fotos/10_bad.webp", text: "Bad mit Waschbecken und Spiegelschrank" },
    { datei: "fotos/11_dusche_wc.webp", text: "Separate Dusche mit WC" },
    { datei: "fotos/12_solaranzeige_usb.webp", text: "Solaranzeige und USB-Steckdosen" }
  ]
};
