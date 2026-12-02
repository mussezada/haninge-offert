// Tar emot förfrågningar från formuläret.
// Sparar i D1 (bindning DB), skickar till Elevate Portalen (PORTAL_URL, PORTAL_ANON, PORTAL_FORM_KEY)
// och vidare till LEAD_WEBHOOK_URL om den är satt.
const clip = (v, n) => (v == null ? "" : String(v).trim().slice(0, n));
export async function onRequestPost({ request, env }) {
  const wantsJson = (request.headers.get("accept") || "").includes("application/json");
  const reply = (ok, error, status) =>
    wantsJson
      ? new Response(JSON.stringify(ok ? { ok: true } : { ok: false, error }), {
          status: status || (ok ? 200 : 400),
          headers: { "content-type": "application/json; charset=utf-8" },
        })
      : ok
      ? Response.redirect(new URL("/tack/", request.url).toString(), 303)
      : new Response(error, { status: status || 400, headers: { "content-type": "text/plain; charset=utf-8" } });

  let f;
  try { f = await request.formData(); } catch { return reply(false, "Formuläret kunde inte läsas."); }
  if (clip(f.get("webbplats"), 200)) return reply(true); // honungsfälla för spam

  const lead = {
    namn: clip(f.get("namn"), 120),
    telefon: clip(f.get("telefon"), 40),
    epost: clip(f.get("epost"), 160),
    adress: clip(f.get("adress"), 160),
    ort: clip(f.get("ort"), 80),
    postnr: clip(f.get("postnr"), 12),
    objekt: clip(f.get("objekt"), 80),
    tidsplan: clip(f.get("tidsplan"), 60),
    agande: clip(f.get("agande"), 60),
    kvalificerad: f.get("kvalificerad") === "1" ? 1 : 0,
    tjanst: clip(f.get("tjanst"), 80),
    meddelande: clip(f.get("meddelande"), 3000),
    sida: clip(f.get("sida"), 200),
    utm: clip(f.get("utm"), 600),
    event_id: clip(f.get("event_id"), 60),
    samtycke: f.get("samtycke") === "1",
    skapad: new Date().toISOString(),
    ip_land: request.cf && request.cf.country ? request.cf.country : "",
  };
  if (lead.namn.length < 2) return reply(false, "Skriv ditt namn.");
  if (lead.telefon.replace(/\D/g, "").length < 7) return reply(false, "Skriv ett telefonnummer vi kan nå dig på.");
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(lead.epost)) return reply(false, "Skriv en giltig e-postadress.");
  if (lead.postnr.replace(/\D/g, "").length !== 5 || lead.ort.length < 2) return reply(false, "Fyll i postnummer och ort.");
  if (lead.meddelande.length < 10) return reply(false, "Beskriv jobbet med några ord.");

  let saved = false, sent = false;
  if (env.DB) {
    try {
      await env.DB.prepare(
        "INSERT INTO leads (skapad,namn,telefon,epost,adress,ort,postnr,tjanst,objekt,tidsplan,agande,kvalificerad,meddelande,sida,utm,ip_land) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)"
      ).bind(lead.skapad, lead.namn, lead.telefon, lead.epost, lead.adress, lead.ort, lead.postnr, lead.tjanst, lead.objekt, lead.tidsplan, lead.agande, lead.kvalificerad, lead.meddelande, lead.sida, lead.utm, lead.ip_land).run();
      saved = true;
    } catch (e) { console.log("D1-fel", e && e.message); }
  }
  if (env.LEAD_WEBHOOK_URL) {
    try {
      const r = await fetch(env.LEAD_WEBHOOK_URL, {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ ...lead, kalla: "offert.haningemaleri.se", foretag: "Haninge Måleri & Bygg AB" }),
      });
      sent = r.ok;
    } catch (e) { console.log("Webhook-fel", e && e.message); }
  }
  // Elevate Portalen: lägg in som lead hos kunden (kundhantering)
  let portal = false;
  if (env.PORTAL_URL && env.PORTAL_ANON && env.PORTAL_FORM_KEY) {
    try {
      const rows = [
        ["Tjänst", lead.tjanst], ["Detaljer", lead.objekt], ["Tidsplan", lead.tidsplan], ["Fastighet", lead.agande],
              ].filter((r) => r[1]).map((r) => r[0] + ": " + r[1]);
      if (lead.meddelande) rows.push("", "Om projektet:", lead.meddelande);
      const utm = {};
      try { new URLSearchParams(lead.utm).forEach((v, k) => { utm[k] = v.slice(0, 200); }); } catch {}
      // Källa: bara "Google Ads", "Facebook" och "Instagram" godkänns, och bara med spårparametrar
      const hasTrack = !!(utm.gclid || utm.gbraid || utm.wbraid || utm.fbclid || utm.utm_source);
      const kalla = hasTrack && ["Google Ads", "Facebook", "Instagram"].includes(utm.kalla) ? utm.kalla : "Hemsidan";
      utm.kalla = kalla;
      utm.utm_campaign = kalla + (kalla !== "Hemsidan" && utm.utm_campaign ? " · " + utm.utm_campaign : kalla === "Hemsidan" ? " (organisk)" : "");
      const r = await fetch(env.PORTAL_URL + "/rest/v1/rpc/submit_website_lead", {
        method: "POST",
        headers: { "content-type": "application/json", apikey: env.PORTAL_ANON, authorization: "Bearer " + env.PORTAL_ANON },
        body: JSON.stringify({
          p_key: env.PORTAL_FORM_KEY, p_name: lead.namn, p_phone: lead.telefon, p_email: lead.epost || null,
          p_address: lead.adress || null, p_postal_code: lead.postnr || null, p_city: lead.ort || null,
          p_service: [lead.tjanst, lead.objekt].filter(Boolean).join(" – ") || null,
          p_message: rows.join("\n") || null,
          p_page_url: "https://offert.haningemaleri.se" + (lead.sida || "/"), p_utm: utm, p_website: "",
        }),
      });
      const j = await r.json().catch(() => ({}));
      portal = r.ok && j && j.success === true;
      if (!portal) console.log("Portal-fel", r.status, JSON.stringify(j));
    } catch (e) { console.log("Portal-fel", e && e.message); }
  }


  // Meta Conversions API: Lead från servern, dedupliceras mot pixelns Lead via event_id.
  // Skickas bara om besökaren godkänt alla cookies (samma regel som pixeln i GTM).
  if (env.META_PIXEL_ID && env.META_CAPI_TOKEN && lead.samtycke && lead.event_id) {
    try {
      const sha = async (v) => {
        if (!v) return undefined;
        const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(v));
        return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join("");
      };
      const cookies = Object.fromEntries((request.headers.get("cookie") || "").split(/;\s*/).filter(Boolean).map((c) => { const i = c.indexOf("="); return [c.slice(0, i), decodeURIComponent(c.slice(i + 1))]; }));
      const up = new URLSearchParams(lead.utm);
      let fbc = cookies._fbc;
      if (!fbc && up.get("fbclid")) fbc = "fb.1." + Date.now() + "." + up.get("fbclid");
      let ph = lead.telefon.replace(/\D/g, "");
      if (ph.startsWith("0")) ph = "46" + ph.slice(1);
      const namn = lead.namn.toLowerCase().split(/\s+/);
      const ud = {
        em: [await sha(lead.epost.toLowerCase())], ph: [await sha(ph)],
        fn: [await sha(namn[0])], ln: namn.length > 1 ? [await sha(namn[namn.length - 1])] : undefined,
        zp: [await sha(lead.postnr.replace(/\D/g, ""))], ct: [await sha(lead.ort.toLowerCase().replace(/[^a-zåäö]/g, ""))],
        country: [await sha("se")],
        client_ip_address: request.headers.get("cf-connecting-ip") || undefined,
        client_user_agent: request.headers.get("user-agent") || undefined,
        fbp: cookies._fbp || undefined, fbc: fbc || undefined,
      };
      Object.keys(ud).forEach((k) => ud[k] === undefined && delete ud[k]);
      const body = { data: [{
        event_name: "Lead", event_time: Math.floor(Date.now() / 1000), event_id: lead.event_id,
        action_source: "website", event_source_url: "https://offert.haningemaleri.se" + (lead.sida || "/"),
        user_data: ud, custom_data: { content_name: lead.tjanst || "Offert", lead_kvalificerad: lead.kvalificerad ? "ja" : "nej" },
      }] };
      if (env.META_TEST_EVENT_CODE) body.test_event_code = env.META_TEST_EVENT_CODE;
      const r = await fetch("https://graph.facebook.com/v21.0/" + env.META_PIXEL_ID + "/events?access_token=" + encodeURIComponent(env.META_CAPI_TOKEN), {
        method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(body),
      });
      if (!r.ok) console.log("CAPI-fel", r.status, await r.text());
    } catch (e) { console.log("CAPI-fel", e && e.message); }
  }

  if (env.DB && saved) {
    try { await env.DB.prepare("UPDATE leads SET portal = ? WHERE skapad = ? AND telefon = ?").bind(portal ? 1 : 0, lead.skapad, lead.telefon).run(); } catch {}
  }

  if (!saved && !sent && !portal) return reply(false, "Något gick fel. Ring oss gärna på 072-007 38 07.", 500);
  return reply(true);
}
