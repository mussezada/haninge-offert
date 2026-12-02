/* Haninge Måleri & Bygg – offertformulär, en fråga i taget.
   Alla förfrågningar sparas och skickas vidare. "lead_qualified" styr vilken
   konvertering som räknas i Google Ads (se README). */
(function () {
  var I = {
    sander: '<rect x="4" y="11" width="16" height="7" rx="2"/><path d="M9 11V6h6v5M3 21h18"/>',
    parquet: '<path d="M4 8l4-4 4 4-4 4zM12 8l4-4 4 4-4 4zM8 16l4-4 4 4-4 4z"/>',
    stairs: '<path d="M3 21h5v-5h5v-5h5V6h3"/>',
    crack: '<path d="M4 4l5 6-3 3 6 7M14 4l2 5 4 1"/>',
    polish: '<circle cx="12" cy="12" r="8"/><path d="M8 12a4 4 0 0 1 4-4"/>',
    bath: '<path d="M4 12h16v3a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M6 12V6a2 2 0 0 1 4 0M7 20l-1 2M17 20l1 2"/>',
    roof: '<path d="M2 13L12 4l10 9"/><path d="M5 11v9h14v-9"/>',
    ext: '<path d="M3 20h18M4 20V10l6-5 6 5v10"/><path d="M16 12h5v8"/><path d="M8 20v-5h4v5"/>',
    hammer: '<path d="M14 6l4 4M12 8l6-6 4 4-6 6"/><path d="M13 11L4 20l-1-1 9-9"/>',
    help: '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .8-1 1.5V14M12 17.5h.01"/>',
    ruler: '<path d="M3 17L17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/>',
    tile: '<rect x="4" y="4" width="16" height="16" rx="1"/><path d="M4 12h16M12 4v16"/>',
    sheet: '<path d="M3 7h18M3 12h18M3 17h18"/>',
    drop: '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/>',
    house: '<path d="M3 11l9-7 9 7M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    deck: '<path d="M3 14h18M3 17h18M5 17v4M19 17v4M12 17v4"/><path d="M6 14V8l6-4 6 4v6"/>',
    cabin: '<path d="M3 20h18M5 20V11l7-6 7 6v9"/><path d="M9 20v-5h6v5"/><path d="M8 3v4"/>',
    up: '<path d="M4 20V11l8-6 8 6v9z"/><path d="M12 9v7M9 12l3-3 3 3"/>',
    kitchen: '<rect x="3" y="10" width="18" height="10" rx="1"/><path d="M3 14h18M8 10V5h8v5M12 17h.01"/>',
    walls: '<path d="M4 4h16v16H4z"/><path d="M12 4v10M4 14h16"/>',
    building: '<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2"/>',
    key: '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3"/>',
    door: '<path d="M5 21V4a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v17M3 21h18"/><path d="M15 12h.01"/>',
    zap: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    cal: '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    cal3: '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M8 14h2M14 14h2M8 17h2"/>',
    search: '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
    check: '<path d="M5 12l5 5 9-10"/>',
    grind: '<circle cx="12" cy="10" r="6"/><path d="M12 10h.01M8 10a4 4 0 0 1 4-4M3 21h18M12 16v5"/>',
    roller: '<rect x="3" y="3" width="15" height="6" rx="1.5"/><path d="M18 6h3v5h-9v3"/><rect x="10.5" y="14" width="3" height="7" rx="1"/>',
    brush: '<path d="M14 3l7 7-7 7-4-4z"/><path d="M10 13l-5 5a2 2 0 0 0 3 3l5-5"/>',
    room: '<rect x="3" y="4" width="18" height="16" rx="1"/><path d="M3 10h8v10"/>',
    garage: '<path d="M3 21V9l9-5 9 5v12"/><path d="M7 21v-8h10v8M7 16h10"/>'
  };
  function svg(n) { return '<svg viewBox="0 0 24 24" aria-hidden="true">' + (I[n] || "") + "</svg>"; }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  var SERVICE = { id: "tjanst", label: "Tjänst", title: "Vad vill du ha hjälp med?", list: true, svc: true, options: [
    { v: "Inomhusmålning", t: "Inomhusmålning", d: "Väggar, tak, snickerier", i: "roller", k: "inomhusmalning" },
    { v: "Fasadmålning", t: "Fasadmålning", d: "Fasad, fönster och dörrar", i: "house", k: "fasadmalning" },
    { v: "Renovering", t: "Renovering med måleri", d: "Ej badrumsrenovering", i: "hammer", k: "renovering" },
    { v: "Annat måleri", t: "Annat måleri", d: "T.ex. dörrar eller specialmålning", i: "brush", k: "annat" }
  ] };

  var OBJECT = {
    inomhusmalning: { id: "objekt", label: "Omfattning", title: "Hur mycket ska målas?", options: [
      { v: "1 rum", t: "1 rum", i: "room" }, { v: "2–3 rum", t: "2–3 rum", i: "room" },
      { v: "Hela bostaden", t: "Hela bostaden", i: "house" }, { v: "Vet inte", t: "Vet inte än", i: "help" }] },
    fasadmalning: { id: "objekt", label: "Huset", title: "Vilket hus gäller det?", options: [
      { v: "Villa", t: "Villa", i: "house" }, { v: "Radhus eller parhus", t: "Radhus / parhus", i: "house" },
      { v: "Flerbostadshus eller BRF", t: "Flerbostadshus / BRF", i: "building" }, { v: "Annat (garage, staket, fönster)", t: "Annat", i: "help" }] },
    renovering: { id: "objekt", label: "Projektet", title: "Vad ska renoveras och målas?", options: [
      { v: "Lägenhet", t: "Lägenhet", i: "building" }, { v: "Villa eller radhus", t: "Villa / radhus", i: "house" },
      { v: "Enstaka rum", t: "Enstaka rum", i: "room" }, { v: "Lokal eller fastighet", t: "Lokal / fastighet", i: "building" }] },
    annat: { id: "objekt", label: "Jobbet", title: "Vad gäller det?", options: [
      { v: "Dörrar och snickerier", t: "Dörrar och snickerier", i: "door" }, { v: "Specialmålning", t: "Specialmålning", i: "brush" },
      { v: "Lokal eller kontor", t: "Lokal / kontor", i: "building" }, { v: "Annat", t: "Annat", i: "help" }] }
  };

  var TIMING = { id: "tidsplan", label: "Tidsplan", title: "När vill du att jobbet görs?", sub: "Så kan vi planera in jobbet och ge ett realistiskt besked.", list: true, options: [
    { v: "Så snart som möjligt", t: "Så snart som möjligt", d: "Inom 1 månad", i: "zap", q: true },
    { v: "Inom 1–3 månader", t: "Inom 1–3 månader", i: "cal", q: true },
    { v: "Inom 3–6 månader", t: "Inom 3–6 månader", i: "cal3", q: true },
    { v: "Kollar bara priser", t: "Kollar bara priser just nu", i: "search", q: false }] };

  function owner() {
    return { id: "agande", label: "Fastigheten", title: "Vem gäller förfrågan?", sub: "Så vet vi vad som gäller för jobbet.", list: true, options: [
      { v: "Villa eller radhus som jag äger", t: "Villa eller radhus som jag äger", i: "key", q: true },
      { v: "Bostadsrätt som jag äger", t: "Bostadsrätt som jag äger", i: "building", q: true },
      { v: "BRF, fastighetsägare eller företag", t: "BRF, fastighetsägare eller företag", i: "building", q: true },
      { v: "Hyresrätt", t: "Jag hyr bostaden", i: "door", q: true }] };
  }


  // Källa för annonsleads: sparas i 30 dagar (senaste annonsklick vinner)
  var ATTR = (function () {
    var p = {}, src = "", q = new URLSearchParams(location.search);
    ["gclid", "gbraid", "wbraid", "fbclid", "utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term"].forEach(function (k) { var v = q.get(k); if (v) p[k] = v.slice(0, 200); });
    var s = (p.utm_source || "").toLowerCase(), m = (p.utm_medium || "").toLowerCase(), ref = (document.referrer || "").toLowerCase();
    if (p.gclid || p.gbraid || p.wbraid || (/^(google|adwords|googleads)$/.test(s) && /(cpc|ppc|paid)/.test(m))) src = "Google Ads";
    else if (p.fbclid || /^(facebook|fb|instagram|ig|meta|msg|messenger|an)$/.test(s)) src = (/^(instagram|ig)$/.test(s) || (!s && ref.indexOf("instagram") > -1)) ? "Instagram" : "Facebook";
    try {
      if (src) localStorage.setItem("hmb_attr", JSON.stringify({ src: src, p: p, ts: Date.now() }));
      var a = JSON.parse(localStorage.getItem("hmb_attr") || "null");
      if (a && a.src && Date.now() - a.ts < 30 * 864e5) return a;
    } catch (e) { if (src) return { src: src, p: p }; }
    return null;
  })();

  var dl = (window.dataLayer = window.dataLayer || []);

  document.querySelectorAll("[data-quiz]").forEach(function (root) {
    var preset = root.getAttribute("data-quiz") || "";
    var loc = root.getAttribute("data-loc") || "quiz";
    var st = { step: 0, svc: preset, a: {}, c: {}, started: false, sending: false };

    function steps() {
      var s = [];
      if (!preset) s.push(SERVICE);
      if (st.svc) s.push(OBJECT[st.svc]);
      else s.push({ id: "objekt", ph: true });
      s.push(TIMING, owner(), { id: "beskrivning" }, { id: "kontakt" });
      return s;
    }

    function render(focus) {
      var S = steps(), total = S.length, q = S[st.step], inner;
      if (q.id === "beskrivning") {
        inner = '<p class="q-label">Projektet</p><h3 class="q">Berätta kort om ditt projekt</h3>' +
          '<p class="q-sub">Ju mer vi vet, desto bättre förslag och mer träffsäker offert kan vi ge.</p>' +
          '<form class="q-fields q-desc" novalidate>' +
          '<textarea name="meddelande" rows="5" placeholder="T.ex. vilka rum eller ytor som ska målas, ungefär hur stort det är och om något behöver lagas eller spacklas först">' + esc(st.c.meddelande) + '</textarea>' +
          '<p class="form-msg" role="alert"></p>' +
          '<button class="btn btn-red q-cta" type="submit">Nästa →</button>' +
          '</form>';
      } else if (q.id === "kontakt") {
        inner = '<p class="q-label">Sista steget</p><h3 class="q">Vart ska vi höra av oss?</h3>' +
          '<p class="q-sub">Vi ringer upp och pratar igenom jobbet. Ingen säljpress.</p>' +
          '<form class="q-fields" novalidate>' +
          '<label>Namn<input name="namn" autocomplete="name" required value="' + esc(st.c.namn) + '"></label>' +
          '<div class="q-row"><label>Telefon<input name="telefon" type="tel" inputmode="tel" autocomplete="tel" required value="' + esc(st.c.telefon) + '"></label>' +
          '<label>E-post<input name="epost" type="email" autocomplete="email" required value="' + esc(st.c.epost) + '"></label></div>' +
                    '<div class="q-row q-row-zip"><label>Postnummer<input name="postnr" required inputmode="numeric" autocomplete="postal-code" value="' + esc(st.c.postnr) + '"></label>' +
          '<label>Ort<input name="ort" required autocomplete="address-level2" value="' + esc(st.c.ort) + '"></label></div>' +
          '<label class="hp" aria-hidden="true">Lämna tomt<input name="webbplats" tabindex="-1" autocomplete="off"></label>' +
          '<p class="form-msg" role="alert"></p>' +
          '<button class="btn btn-red q-cta" type="submit">Få min kostnadsfria offert →</button>' +
          '<p class="fine">Vi använder dina uppgifter för att kontakta dig om förfrågan. <a href="/integritetspolicy/">Integritetspolicy</a></p>' +
          "</form>";
      } else {
        inner = '<p class="q-label">' + esc(q.label) + '</p><h3 class="q">' + esc(q.title) + "</h3>" +
          (q.sub ? '<p class="q-sub">' + esc(q.sub) + "</p>" : "") +
          '<div class="q-opts' + (q.list ? " list" : "") + (q.svc ? " svc" : "") + '">' +
          q.options.map(function (o) {
            var sel = (q.id === "tjanst" ? st.svc === o.k : st.a[q.id] && st.a[q.id].v === o.v) ? " sel" : "";
            return '<button type="button" class="q-opt' + sel + '" data-v="' + esc(o.v) + '">' + svg(o.i) +
              "<span>" + esc(o.t) + (o.d ? "<small>" + esc(o.d) + "</small>" : "") + "</span></button>";
          }).join("") + "</div>";
      }
      root.innerHTML =
        '<div class="q-top"><button type="button" class="q-back"' + (st.step === 0 ? " hidden" : "") + '>← Tillbaka</button>' +
        "<span>Steg " + (st.step + 1) + " av " + total + "</span></div>" +
        '<div class="q-bar"><i style="width:' + Math.round(((st.step + 1) / total) * 100) + '%"></i></div>' +
        '<div class="q-step">' + inner + "</div>";

      root.querySelector(".q-back").onclick = function () { saveContact(); st.step--; render(true); };
      root.querySelectorAll(".q-opt").forEach(function (b) { b.onclick = function () { pick(q, b.getAttribute("data-v")); }; });
      var f = root.querySelector("form");
      if (f && q.id === "beskrivning") {
        f.onsubmit = function (e) {
          e.preventDefault(); saveContact();
          if ((st.c.meddelande || "").trim().length < 10) {
            f.querySelector(".form-msg").textContent = "Beskriv jobbet med några ord, till exempel vad som ska målas och ungefär hur stort det är.";
            f.meddelande.focus(); return;
          }
          next("beskrivning");
        };
      } else if (f) f.onsubmit = submit;
      if (focus) {
        var t = root.querySelector(".q");
        if (t) { t.setAttribute("tabindex", "-1"); t.focus({ preventScroll: true }); }
        var r = root.getBoundingClientRect();
        if (r.top < 0 || r.top > window.innerHeight * 0.6) root.scrollIntoView({ behavior: "smooth", block: "start" });
      }
    }

    function pick(q, v) {
      var o = q.options.filter(function (x) { return x.v === v; })[0];
      if (!st.started) { st.started = true; dl.push({ event: "form_start", form_location: loc }) }
      if (q.id === "tjanst") { if (st.svc !== o.k) delete st.a.objekt; st.svc = o.k; }
      else st.a[q.id] = { v: o.v, q: o.q };
      dl.push({ event: "form_step", form_location: loc, step_name: q.id, step_value: v });
      root.querySelectorAll(".q-opt").forEach(function (b) { b.classList.toggle("sel", b.getAttribute("data-v") === v); });
      setTimeout(function () { st.step++; render(true); }, 170);
    }

    function next(id, skipped) {
      dl.push({ event: "form_step", form_location: loc, step_name: id, step_value: skipped ? "hoppade över" : "ifyllt" });
      st.step++; render(true);
    }

    function saveContact() {
      var f = root.querySelector("form");
      if (!f) return;
      ["namn", "telefon", "epost", "adress", "postnr", "ort", "meddelande"].forEach(function (n) { if (f[n]) st.c[n] = f[n].value; });
    }

    function submit(e) {
      e.preventDefault();
      if (st.sending) return;
      saveContact();
      var f = e.target, msg = f.querySelector(".form-msg"), btn = f.querySelector("button[type=submit]");
      var tel = (st.c.telefon || "").replace(/[^\d+]/g, "");
      if ((st.c.namn || "").trim().length < 2) { msg.textContent = "Skriv ditt namn."; f.namn.focus(); return; }
      if (tel.replace(/\D/g, "").length < 7) { msg.textContent = "Skriv ett telefonnummer vi kan nå dig på."; f.telefon.focus(); return; }
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test((st.c.epost || "").trim())) { msg.textContent = "Skriv en giltig e-postadress."; f.epost.focus(); return; }
      if ((st.c.postnr || "").replace(/\D/g, "").length !== 5) { msg.textContent = "Skriv ett postnummer med fem siffror."; f.postnr.focus(); return; }
      if ((st.c.ort || "").trim().length < 2) { msg.textContent = "Skriv orten."; f.ort.focus(); return; }
      var svc = SERVICE.options.filter(function (o) { return o.k === st.svc; })[0];
      var qualified = !!(st.a.agande && st.a.agande.q) && !!(st.a.tidsplan && st.a.tidsplan.q);
      var fd = new FormData();
      fd.append("namn", st.c.namn.trim()); fd.append("telefon", st.c.telefon.trim());
      fd.append("adress", (st.c.adress || "").trim()); fd.append("postnr", (st.c.postnr || "").trim()); fd.append("ort", (st.c.ort || "").trim()); fd.append("epost", (st.c.epost || "").trim());
      fd.append("meddelande", (st.c.meddelande || "").trim()); fd.append("webbplats", f.webbplats.value);
      fd.append("tjanst", svc ? svc.v : ""); fd.append("objekt", st.a.objekt ? st.a.objekt.v : "");
      fd.append("tidsplan", st.a.tidsplan ? st.a.tidsplan.v : ""); fd.append("agande", st.a.agande ? st.a.agande.v : "");
      fd.append("kvalificerad", qualified ? "1" : "0");
      var eventId = "lead_" + Date.now().toString(36) + Math.random().toString(36).slice(2, 8);
      var consent = ""; try { consent = localStorage.getItem("hmb_consent_v1") || ""; } catch (x) {}
      function ck(n) { var m = document.cookie.match(new RegExp("(?:^|; )" + n + "=([^;]*)")); return m ? decodeURIComponent(m[1]) : ""; }
      fd.append("event_id", eventId); fd.append("samtycke", consent === "all" ? "1" : "0");
      fd.append("sida", location.pathname); var up = new URLSearchParams(ATTR ? ATTR.p : {}); if (ATTR) up.set("kalla", ATTR.src); fd.append("utm", up.toString());
      st.sending = true; btn.disabled = true; btn.textContent = "Skickar …"; msg.textContent = "";
      fetch("/api/lead", { method: "POST", body: fd, headers: { Accept: "application/json" } })
        .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (res) {
          if (!res.ok || !res.j.ok) throw new Error(res.j && res.j.error);
          try {
            var e164 = tel.indexOf("0") === 0 ? "+46" + tel.slice(1) : tel;
            sessionStorage.setItem("hmb_lead", JSON.stringify({
              tjanst: svc ? svc.v : "", kalla: ATTR ? ATTR.src : "Hemsidan", kvalificerad: qualified, fornamn: st.c.namn.trim().split(" ")[0], event_id: eventId,
              ort: (st.c.ort || "").trim(), postnr: (st.c.postnr || "").trim(),
              email: (st.c.epost || "").trim().toLowerCase(), phone: e164
            }));
          } catch (x) {}
          location.href = "/tack/";
        })
        .catch(function (err) {
          st.sending = false; btn.disabled = false; btn.textContent = "Få min kostnadsfria offert →";
          msg.textContent = (err && err.message) || "Något gick fel. Ring oss gärna på 072-007 38 07.";
        });
    }

    render(false);
  });
})();
