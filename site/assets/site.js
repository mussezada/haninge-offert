/* Haninge Måleri & Bygg – formulär, samtyckesruta och mätning */
(function () {
  var dl = (window.dataLayer = window.dataLayer || []);
  function gtag() { dl.push(arguments); }
  var KEY = "hmb_consent_v1";

  /* ---------- Samtycke (Google Consent Mode v2) ---------- */
  function applyConsent(all) {
    var v = all ? "granted" : "denied";
    gtag("consent", "update", {
      ad_storage: v, ad_user_data: v, ad_personalization: v, analytics_storage: v
    });
    dl.push({ event: "consent_update", consent_choice: all ? "all" : "necessary" });
  }
  var box = document.getElementById("cookie");
  var saved = null;
  try { saved = localStorage.getItem(KEY); } catch (e) {}
  if (saved === "all") applyConsent(true);
  else if (saved !== "necessary" && box) box.hidden = false;
  function choose(all) {
    try { localStorage.setItem(KEY, all ? "all" : "necessary"); } catch (e) {}
    applyConsent(all);
    if (box) box.hidden = true;
  }
  document.querySelectorAll("[data-consent]").forEach(function (b) {
    b.addEventListener("click", function () { choose(b.getAttribute("data-consent") === "all"); });
  });
  document.querySelectorAll("[data-open-cookies]").forEach(function (a) {
    a.addEventListener("click", function (e) { e.preventDefault(); if (box) box.hidden = false; });
  });

  /* ---------- Klick på telefonnummer ---------- */
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href^="tel:"]');
    if (a) {
      dl.push({ event: "phone_click", click_location: a.getAttribute("data-loc") || "page" });
    }
  });

  /* ---------- Tacksidan: konvertering ---------- */
  if (document.body.getAttribute("data-page") === "tack") {
    var lead = null;
    try { lead = JSON.parse(sessionStorage.getItem("hmb_lead") || "null"); sessionStorage.removeItem("hmb_lead"); } catch (e) {}
    if (lead) {
      var ud = {};
      if (lead.email) ud.email = lead.email;
      if (lead.phone) ud.phone_number = lead.phone;
      if (lead.ort || lead.postnr) ud.address = { city: lead.ort || "", postal_code: lead.postnr || "", country: "SE" };
      dl.push({ event: "generate_lead", event_id: lead.event_id || "", lead_source: lead.kalla || "Hemsidan", lead_service: lead.tjanst, lead_qualified: lead.kvalificerad ? "ja" : "nej", user_data: ud });
      var hi = document.getElementById("tack-namn");
      if (hi && lead.fornamn) hi.textContent = "Tack " + lead.fornamn + "!";
    }
  }
})();
