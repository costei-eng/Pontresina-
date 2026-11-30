(function () {
  "use strict";
  var C = window.SITE_CONFIG || {};
  var $ = function (s) { return document.querySelector(s); };

  function fill(sel, items) {
    var ul = $(sel);
    (items || []).forEach(function (t) { var li = document.createElement("li"); li.textContent = t; ul.appendChild(li); });
  }

  /* ---------- Galerie ---------- */
  var fotos = C.fotos || [];
  var gallery = $("#gallery");
  if (fotos.length) {
    $("#hero").style.backgroundImage =
      "linear-gradient(180deg, rgba(0,0,0,.05) 25%, rgba(0,0,0,.65)), url('" + fotos[0].datei + "')";
    fotos.forEach(function (f, i) {
      var b = document.createElement("button");
      b.type = "button";
      b.innerHTML = '<img loading="' + (i < 3 ? "eager" : "lazy") + '" alt="">';
      b.querySelector("img").src = f.datei;
      b.querySelector("img").alt = f.text || "Foto Hymer B654";
      b.addEventListener("click", function () { openLightbox(f); });
      gallery.appendChild(b);
    });
  }
  var lb = $("#lightbox");
  function openLightbox(f) {
    lb.querySelector("img").src = f.datei;
    lb.querySelector("img").alt = f.text || "";
    lb.querySelector(".lb-caption").textContent = f.text || "";
    if (lb.showModal) lb.showModal();
  }
  lb.addEventListener("click", function (e) { if (e.target === lb || e.target.tagName === "IMG") lb.close(); });

  /* ---------- Listen ---------- */
  fill("#facts", C.eckdaten);
  fill("#highlights", C.highlights);
  if (C.zustand && C.zustand.length) fill("#zustand-list", C.zustand);
  else document.querySelectorAll('[data-needs="zustand"]').forEach(function (el) { el.hidden = true; });

  /* ---------- Preis ---------- */
  var preis = (C.preis || "").trim();
  $("#price").textContent = preis || "Preis auf Anfrage";
  $("#hero-price").textContent = preis ? preis + (C.preisZusatz ? " · VB" : "") : "";
  $("#hero-price").hidden = !preis;
  if (C.preisZusatz) $("#price-extra").textContent = C.preisZusatz; else $("#price-extra").remove();

  /* ---------- Kontakt ---------- */
  var objekt = C.objektName || "Hymer B654";
  // Kontakt nur über das Formular (keine Telefonnummer, kein WhatsApp).

  /* ---------- Anfrage ---------- */
  var form = $("#form"), msg = $("#form-msg");
  var d = new Date();
  form.termin.min = d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2);

  /* Versand: mit Web3Forms (Mailadresse bleibt verborgen), sonst Mailprogramm */
  function senden(subject, body) {
    var btn = form.querySelector('button[type="submit"]');
    var mail = form.email ? form.email.value.trim() : "";
    if (C.web3formsKey) {
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(mail)) { msg.textContent = "Bitte eine gültige E-Mail-Adresse angeben."; msg.className = "form-msg err"; return; }
      if (form.botcheck && form.botcheck.checked) return;
      btn.disabled = true; msg.textContent = "Wird gesendet …"; msg.className = "form-msg";
      fetch("https://api.web3forms.com/submit", {
        method: "POST",
        headers: { "Content-Type": "application/json", "Accept": "application/json" },
        body: JSON.stringify({ access_key: C.web3formsKey, subject: subject, from_name: "Website " + (C.objektName || ""),
          name: form.name.value.trim(), email: mail, message: body + "\n\nE-Mail: " + mail })
      }).then(function (r) { return r.json(); }).then(function (j) {
        if (!j.success) throw new Error("nok");
        msg.textContent = "Vielen Dank! Ihre Anfrage ist angekommen. Wir antworten Ihnen per E-Mail.";
        msg.className = "form-msg"; form.reset();
      }).catch(function () {
        msg.textContent = "Senden hat leider nicht geklappt. Bitte versuchen Sie es später nochmals.";
        msg.className = "form-msg err";
      }).then(function () { btn.disabled = false; });
      return;
    }
    msg.textContent = "Ihr E-Mail-Programm öffnet sich mit der fertigen Anfrage.";
    msg.className = "form-msg";
    location.href = "mailto:" + C.kontaktEmail + "?subject=" + encodeURIComponent(subject) +
      "&body=" + encodeURIComponent(body);
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!form.name.value.trim()) { msg.textContent = "Bitte Ihren Namen angeben."; msg.className = "form-msg err"; return; }
    var termin = form.termin.value
      ? new Date(form.termin.value + "T12:00").toLocaleDateString("de-CH", { weekday: "long", day: "numeric", month: "long", year: "numeric" })
      : "";
    var body = "Guten Tag\n\nIch interessiere mich für Ihren " + objekt + ".\n" +
      (termin ? "Wunschtermin für eine Besichtigung: " + termin + "\n" : "") +
      (form.tel.value.trim() ? "Telefon: " + form.tel.value.trim() + "\n" : "") + "\n" +
      (form.text.value.trim() ? form.text.value.trim() + "\n\n" : "") +
      "Freundliche Grüsse\n" + form.name.value.trim();
    senden("Anfrage " + objekt, body);
  });
})();
