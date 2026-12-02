import json, os, html

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
BASE = "https://offert.haningemaleri.se"
GTM_ID = ""  # fylls i när Tag Manager-containern finns
TEL, TEL_H = "+46720073807", "072-007 38 07"
MAIL = "info@haningemaleri.se"
FIRMA = "Haninge Måleri & Bygg AB"
ORGNR = "559531-6612"
ADR = ("Lodjurets gata 305", "136 64", "Haninge")
HOURS = "Mån–fre 8–18, lör 10–16"
LASTMOD = "2026-12-02"
E = html.escape

def ico(paths):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg>'

ICON_PHONE = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.2 15.2 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.6a1 1 0 01-.25 1z"/></svg>'
ICON_CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
P = {
  "roller": '<rect x="3" y="3" width="15" height="6" rx="1.5"/><path d="M18 6h3v5h-9v3"/><rect x="10.5" y="14" width="3" height="7" rx="1"/>',
  "house": '<path d="M3 11l9-7 9 7M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
  "hammer": '<path d="M14 6l4 4M12 8l6-6 4 4-6 6"/><path d="M13 11L4 20l-1-1 9-9"/>',
  "tag": '<path d="M3 12V4a1 1 0 011-1h8l9 9-9 9z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
  "card": '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/>',
  "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
  "doc": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
  "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
  "star": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
  "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
}

AREAS = ["Haninge", "Handen", "Tyresö", "Nacka", "Värmdö", "Huddinge", "Farsta", "Södermalm", "Stockholm innerstad", "Bromma",
         "Solna", "Sundbyberg", "Täby", "Danderyd", "Lidingö", "Sollentuna", "Järfälla", "Botkyrka", "Södertälje", "Nynäshamn"]

USP = [
  ("tag", "Prisgaranti", "Vi matchar alla rimliga offerter, så att du får ett bra pris."),
  ("card", "3 månaders räntefri delbetalning", "Dela upp betalningen utan ränta i tre månader."),
  ("shield", "2 års garanti", "Två års garanti på allt måleriarbete för din trygghet."),
  ("star", "Över 15 års erfarenhet", "Noggrant utfört måleri med släta och snygga ytor."),
]

SERVICES = {
  "inomhusmalning": dict(
    name="Inomhusmålning", short="Inomhusmålning", icon="roller", img="inomhus", alt="Nymålat rum med burspråk och ljusrosa väggar",
    title="Målare i Stockholm för inomhusmålning | Haninge Måleri & Bygg",
    desc="Målare i Stockholm för inomhusmålning. Vi målar väggar, tak, snickerier och hela lägenheter och villor. Prisgaranti och 2 års garanti. Begär kostnadsfri offert.",
    h1="Inomhusmålning i Stockholm, vi målar om lägenhet och villa",
    lead="Fräscha väggar och tak gör hela hemmet nytt. Vi spacklar, förbereder och målar så att ytorna blir släta och snygga, från ett rum till hela bostaden.",
    card="Väggar, tak, dörrar och snickerier. Vi målar om ett rum eller hela lägenheten eller villan.",
    incl=["Målning av väggar och tak", "Spackling och förarbete", "Dörrar, lister och snickerier", "Måla om hela lägenheten", "Villor och radhus", "Specialmålning och effekter"],
    body=["Ett bra resultat börjar med förarbetet. Vi skyddar golv och möbler, spacklar och slipar ytorna och målar sedan med rätt färg för rummet.",
          "Berätta vad som ska målas och ungefär hur stort det är, så återkommer vi med en kostnadsfri offert."],
    faq=[("Vad kostar det att måla om en lägenhet?", "Priset beror på hur många rum och hur stora ytor det är, och hur mycket förarbete som behövs. Du får en kostnadsfri offert innan vi börjar, och med vår prisgaranti matchar vi rimliga offerter."),
         ("Kan ni måla om hela lägenheten?", "Ja. Vi målar allt från enstaka rum till hela lägenheter och villor, inklusive tak, dörrar och snickerier."),
         ("Hur lång tid tar det att måla om?", "Det beror på omfattningen. Vi planerar jobbet tillsammans med dig och strävar alltid efter effektivitet och kvalitet.")],
    h2_incl="Det här ingår i inomhusmålningen",
    sections=[("Måla om lägenhet i Stockholm", ["Ska lägenheten säljas, har ni flyttat in eller är väggarna bara slitna? Vi målar om ett eller flera rum eller hela lägenheten och tar hand om spackling och förarbete så att ytorna blir jämna."]),
              ("Vad kostar inomhusmålning?", ["Kostnaden beror på ytor, antal rum och hur mycket förarbete som behövs. Du får alltid en kostnadsfri offert innan arbetet börjar. Vi har prisgaranti och erbjuder 3 månaders räntefri delbetalning."])],
    area_h2="Målare i Haninge, Stockholm och hela länet",
    area_p="Vi utgår från Haninge och målar i lägenheter, villor och radhus i hela Stockholmsområdet.",
    cta_h2="Begär offert på inomhusmålning"),
  "fasadmalning": dict(
    name="Fasadmålning & utomhusmålning", short="Fasadmålning", icon="house", img="fasad", alt="Nymålad vit villa med veranda och byggnadsställning",
    title="Fasadmålning i Stockholm, måla om huset | Haninge Måleri & Bygg",
    desc="Fasadmålning och utomhusmålning i Stockholm. Vi målar om fasader, villor och byggnader med hållbar färg som skyddar mot väder. Prisgaranti. Begär kostnadsfri offert.",
    h1="Fasadmålning i Stockholm, vi målar om ditt hus",
    lead="En nymålad fasad skyddar huset mot väder och vind och ger det nytt liv. Vi tvättar, skrapar och förbereder och målar med hållbar färg för fasader och byggnader.",
    card="Fasader, villor och byggnader. Hållbar målning som skyddar mot väderpåverkan.",
    incl=["Målning av träfasad", "Förarbete: tvätt, skrapning, grundning", "Fönster, dörrar och vindskivor", "Villor och radhus", "Flerbostadshus och BRF"],
    body=["Fasadens hållbarhet avgörs av förarbetet. Vi tar bort lös färg, tvättar och grundar där det behövs innan vi målar, så att färgen fäster och håller länge.",
          "Berätta vilket hus det gäller och vad som ska målas, så återkommer vi med en kostnadsfri offert."],
    faq=[("Vad kostar det att måla om huset?", "Det beror på fasadens storlek och material, husets höjd och hur mycket förarbete som behövs. Du får en kostnadsfri offert innan vi börjar, och vi matchar rimliga offerter med vår prisgaranti."),
         ("När på året målar man fasad?", "Fasader målas bäst när det är torrt och inte för kallt, oftast vår till tidig höst. Hör av dig i god tid så att vi kan planera in jobbet."),
         ("Målar ni flerbostadshus och BRF?", "Ja, vi målar åt både privatpersoner och företag, bostadsrättsföreningar och fastighetsägare.")],
    h2_incl="Det här ingår i fasadmålningen",
    sections=[("Måla om fasad och hus", ["Flagnande färg, sprickor och blekta ytor är tecken på att det är dags att måla om. Vi bedömer fasadens skick, gör det förarbete som behövs och målar med färg som passar underlaget."]),
              ("Vad kostar fasadmålning?", ["Priset beror på fasadens yta och material, husets höjd och hur mycket förarbete som krävs. Du får en kostnadsfri offert innan arbetet börjar. Vi har prisgaranti och erbjuder 3 månaders räntefri delbetalning."])],
    area_h2="Fasadmålning i Haninge, Tyresö, Nacka och hela Stockholm",
    area_p="Vi målar fasader på villor, radhus och flerbostadshus i hela Stockholmsområdet, från Haninge och Tyresö till Nacka, Värmdö och norrort.",
    cta_h2="Begär offert på fasadmålning"),
  "renovering": dict(
    name="Renovering med måleri", short="Renovering", icon="hammer", img="renovering", alt="Renoverat kök med vita luckor och köksö",
    title="Renovering och måleri i Stockholm | Haninge Måleri & Bygg",
    desc="Renovering och måleri i Stockholm. Vi tar renoverings- och byggprojekt tillsammans med måleriet, så att du har en firma för hela jobbet. Begär kostnadsfri offert.",
    h1="Renovering och måleri i Stockholm, en firma för hela jobbet",
    lead="Ska du renovera och måla om samtidigt? Vi tar renoveringen och byggarbetet tillsammans med måleriet, så att du slipper samordna flera firmor.",
    card="Renovering och byggarbeten tillsammans med måleriprojektet. En kontakt för hela jobbet.",
    incl=["Renovering i samband med målning", "Förnyelse av rum och ytor", "Underhåll av hus och lägenhet", "Mindre byggarbeten", "Spackling, lagning och förarbete", "Målning som avslutning"],
    body=["Vi tar renoverings- och byggprojekt som görs tillsammans med måleri, till exempel när en lägenhet eller ett hus ska fräschas upp. Badrumsrenovering ingår inte.",
          "Berätta vad som ska göras, så återkommer vi med ett upplägg och en kostnadsfri offert."],
    faq=[("Gör ni renovering utan måleri?", "Vi tar renoverings- och byggprojekt i samband med måleriarbete. Berätta vad du planerar så ger vi besked."),
         ("Renoverar ni badrum?", "Nej, badrumsrenovering ingår inte i våra tjänster."),
         ("Vad kostar renoveringen?", "Det beror på vad som ska göras. Du får en kostnadsfri offert innan arbetet börjar.")],
    h2_incl="Det här hjälper vi till med",
    sections=[("Renovera och måla om samtidigt", ["När renoveringen och måleriet görs av samma firma blir planeringen enklare och resultatet mer enhetligt. Du har en kontaktperson från start till färdigt resultat."]),
              ("Underhåll och förnyelse", ["Vi hjälper till med underhåll och förnyelse av hem och fastigheter, med måleriet som grund. Du får en kostnadsfri offert innan vi börjar."])],
    area_h2="Renovering och måleri i Haninge, Stockholm och hela länet",
    area_p="Vi utgår från Haninge och tar renoverings- och måleriprojekt i hela Stockholmsområdet.",
    cta_h2="Begär offert på renovering och måleri"),
}

GEN_FAQ = [
  ("Erbjuder ni kostnadsfria offerter?", "Ja. Du får en kostnadsfri offert, och med vår prisgaranti matchar vi rimliga offerter från andra."),
  ("Finns det garanti på ert arbete?", "Ja, vi ger 2 års garanti på allt måleriarbete, och vi har Nöjd-kund-garanti från Måleriföretagen."),
  ("Kan jag dela upp betalningen?", "Ja, vi erbjuder 3 månaders räntefri delbetalning."),
  ("Vilka områden arbetar ni i?", "Vi utgår från Haninge och tar uppdrag i hela Stockholmsområdet, bland annat Tyresö, Nacka, Värmdö, Huddinge, Stockholms innerstad, Bromma, Solna och Täby."),
  ("Målar ni åt företag och BRF?", "Ja. Vi erbjuder inomhus- och utomhusmåleri för privatpersoner och företag."),
]

def head(title, desc, path, extra_ld=None, noindex=False, preload_img=None):
    url = BASE + path
    ld = [{
      "@context": "https://schema.org", "@type": "HousePainter", "@id": BASE + "/#foretag",
      "name": FIRMA, "url": BASE + "/", "telephone": TEL, "email": MAIL, "image": BASE + "/assets/img/og.jpg",
      "logo": BASE + "/assets/img/logo-300.webp",
      "address": {"@type": "PostalAddress", "streetAddress": ADR[0], "postalCode": ADR[1], "addressLocality": ADR[2], "addressRegion": "Stockholms län", "addressCountry": "SE"},
      "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:00", "closes": "18:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "16:00"}],
      "areaServed": [{"@type": "AdministrativeArea", "name": "Stockholms län"}] + [{"@type": "City", "name": a} for a in AREAS[:10]],
      "knowsAbout": ["Inomhusmålning", "Utomhusmålning", "Fasadmålning", "Specialmålning", "Renovering"],
      "taxID": ORGNR, "sameAs": ["https://haningemaleri.se"]}]
    if extra_ld: ld += extra_ld
    gtm = ""
    if GTM_ID:
        gtm = ("<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
               "var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;"
               "j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','%s');</script>" % GTM_ID)
    pre = ""
    if preload_img:
        pre = f'<link rel="preload" as="image" href="/assets/img/{preload_img}-1000.webp" imagesrcset="/assets/img/{preload_img}-600.webp 600w, /assets/img/{preload_img}-1000.webp 1000w" imagesizes="100vw" fetchpriority="high">\n'
    return f"""<!doctype html>
<html lang="sv">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
{'<meta name="robots" content="noindex, nofollow">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">'}
<meta property="og:type" content="website"><meta property="og:locale" content="sv_SE">
<meta property="og:site_name" content="{E(FIRMA)}"><meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/img/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Haninge Måleri &amp; Bygg, målare i Stockholm">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#14263a">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/InterDisplay-ExtraBold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/Inter-Regular.woff2" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="/assets/site.css?v=1">
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',functionality_storage:'granted',security_storage:'granted',wait_for_update:500}});
gtag('set','ads_data_redaction',true);gtag('set','url_passthrough',true);</script>
{gtm}
<script type="application/ld+json">{json.dumps(ld if len(ld) > 1 else ld[0], ensure_ascii=False)}</script>
</head>"""

def header():
    return f"""<header class="top"><div class="wrap">
<a class="logo" href="/" aria-label="{E(FIRMA)}, startsida"><img src="/assets/img/logo-300.webp" alt="{E(FIRMA)}" width="300" height="200"></a>
<nav class="nav" aria-label="Huvudmeny"><a href="/inomhusmalning/">Inomhusmålning</a><a href="/fasadmalning/">Fasadmålning</a><a href="/renovering/">Renovering</a><a href="/#fragor">Frågor</a></nav>
<div class="top-cta"><a class="btn btn-navy" href="tel:{TEL}" data-loc="header">{ICON_PHONE}{TEL_H}</a><a class="btn btn-red" href="#offert">Få offert</a></div>
</div></header>"""

def form(loc, preset=None, heading="Få en kostnadsfri offert"):
    opts = "".join(f'<option value="{E(s["short"])}"{" selected" if k == preset else ""}>{E(s["name"])}</option>' for k, s in SERVICES.items())
    n = 5 if preset else 6
    return f"""<div class="form-card" id="offert">
<div class="fc-head"><h2 class="fc-title">{E(heading)}</h2><p class="sub">Svara på {n - 1} snabba frågor. Det tar ungefär 30 sekunder.</p></div>
<div class="quiz" data-quiz="{preset or ''}" data-loc="{loc}">
<noscript><form class="lead-fallback" action="/api/lead" method="post">
<label>Namn<input name="namn" autocomplete="name" required></label>
<label>Telefon<input name="telefon" type="tel" autocomplete="tel" required></label>
<label>E-post<input name="epost" type="email" autocomplete="email" required></label>
<label>Postnummer<input name="postnr" inputmode="numeric" autocomplete="postal-code" required></label>
<label>Ort<input name="ort" autocomplete="address-level2" required></label>
<label>Vad gäller det?<select name="tjanst">{opts}</select></label>
<label>Berätta om jobbet<textarea name="meddelande" rows="3" required minlength="10"></textarea></label>
<button class="btn btn-red" type="submit">Skicka förfrågan</button></form></noscript>
</div>
<div class="form-trust"><span>{ICON_CHECK}Kostnadsfri offert</span><span>{ICON_CHECK}Prisgaranti</span><span>{ICON_CHECK}2 års garanti</span></div>
</div>"""

def trust():
    return f"""<div class="trust"><div class="wrap">
<p class="label">Målare i Haninge och hela Stockholm</p>
<div class="trust-points">
<span>{ico(P["tag"])}Prisgaranti</span>
<span>{ico(P["card"])}3 mån räntefri delbetalning</span>
<span>{ico(P["shield"])}2 års garanti</span>
<span>{ico(P["star"])}Över 15 års erfarenhet</span>
</div></div></div>"""

GAL = [("Nymålat rum med burspråk och rosa väggar", "Inomhusmålning"), ("Målade köksluckor i grågrön kulör", "Målade köksluckor"), ("Nymålad villa med veranda", "Fasadmålning"),
       ("Trappräcke och snickerier målade i vitt", "Snickerier"), ("Nymålat svart fritidshus med altan", "Utomhusmålning"), ("Ljust nymålat rum med spröjsade fönster", "Inomhusmålning"),
       ("Fasadmålning pågår på byggnadsställning", "Fasad under arbete"), ("Renoverat och målat kök", "Renovering")]

def gallery(h2="Några av våra jobb", n=8):
    items = "".join(f'<figure><img src="/assets/img/jobb{i+1}-600.webp" srcset="/assets/img/jobb{i+1}-600.webp 600w, /assets/img/jobb{i+1}-1000.webp 1000w" sizes="(max-width:700px) 50vw, 290px" alt="{E(a)}" width="600" height="400" loading="lazy"><figcaption>{E(c)}</figcaption></figure>' for i, (a, c) in enumerate(GAL[:n]))
    return f"""<section id="jobb" style="padding-top:0"><div class="wrap">
<div class="sec-head"><p class="eyebrow">Våra jobb</p><h2>{E(h2)}</h2><p class="lead">Bilder från uppdrag vi har gjort, inomhus och utomhus.</p></div>
<div class="gal">{items}</div>
</div></section>"""

BADGES = ('<div class="badges"><img src="/assets/img/badge-kvalitet.webp" alt="Certifierad kvalitetspartner 2026" width="360" height="186" ">'
          '<img src="/assets/img/badge-garanti.webp" alt="Nöjd-kund-garanti från Måleriföretagen" width="240" height="240"></div>')

def cards(skip=None):
    out = []
    for k, s in SERVICES.items():
        if k == skip: continue
        out.append(f'<a class="card" href="/{k}/"><div class="ph"><img src="/assets/img/{s["img"]}-600.webp" alt="{E(s["alt"])}" width="600" height="400" loading="lazy"></div><div class="body"><h3>{E(s["name"])}</h3><p>{E(s["card"])}</p><span class="more">Läs mer →</span></div></a>')
    return "".join(out)

def usp():
    return '<div class="why-grid">' + "".join(f'<div>{ico(P[i])}<h3>{E(h)}</h3><p>{E(t)}</p></div>' for i, h, t in USP) + "</div>"

def process(h2="Så går det till, från förfrågan till färdigt resultat"):
    return f"""<section class="process"><div class="wrap">
<div class="sec-head"><p class="eyebrow" style="color:#ffb47a">Så går det till</p><h2>{E(h2)}</h2></div>
<div class="steps">
<div class="step"><h3>Du hör av dig</h3><p>Fyll i formuläret eller ring oss. Berätta kort vad som ska målas.</p></div>
<div class="step"><h3>Kostnadsfri offert</h3><p>Vi går igenom jobbet och lämnar en offert. Vi matchar rimliga offerter med vår prisgaranti.</p></div>
<div class="step"><h3>Vi målar</h3><p>Noggrant förarbete och släta, snygga ytor. 2 års garanti på måleriarbetet.</p></div>
</div></div></section>"""

def faq_html(items):
    return '<div class="faq">' + "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in items) + "</div>"

def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def areas():
    return '<ul class="areas">' + "".join(f"<li>{a}</li>" for a in AREAS) + "</ul>"

def cta(h2="Begär en kostnadsfri offert på måleri"):
    return f"""<section class="cta"><div class="wrap">
<h2>{E(h2)}</h2>
<div class="hero-actions"><a class="btn btn-white" href="#offert">Begär offert</a><a class="btn btn-ghost" href="tel:{TEL}" data-loc="cta">{ICON_PHONE}Ring {TEL_H}</a></div>
</div></section>"""

def footer():
    links = "".join(f'<li><a href="/{k}/">{E(s["name"])}</a></li>' for k, s in SERVICES.items())
    return f"""<footer class="foot"><div class="wrap">
<div><h3>{E(FIRMA)}</h3><p>{ADR[0]}, {ADR[1]} {ADR[2]}<br>Org.nr {ORGNR}<br><a href="tel:{TEL}" data-loc="footer">{TEL_H}</a> · <a href="mailto:{MAIL}">{MAIL}</a><br>{HOURS}</p></div>
<div><h3>Måleri i Stockholm</h3><ul>{links}</ul></div>
<div><h3>Mer</h3><ul><li><a href="https://haningemaleri.se">haningemaleri.se</a></li><li><a href="/integritetspolicy/">Integritetspolicy</a></li><li><a href="#" data-open-cookies>Cookie-inställningar</a></li></ul></div>
</div></footer>
<div class="mbar"><a class="btn btn-navy" href="tel:{TEL}" data-loc="mobilbar">{ICON_PHONE}Ring</a><a class="btn btn-red" href="#offert">Få offert</a></div>
<div class="cookie" id="cookie" role="dialog" aria-label="Cookies" hidden>
<p><b>Vi använder cookies</b> för att mäta hur sidan och våra annonser fungerar. Du väljer själv. <a href="/integritetspolicy/#cookies">Läs mer om cookies</a></p>
<div class="row"><button class="btn btn-plain" type="button" data-consent="necessary">Bara nödvändiga</button><button class="btn btn-red" type="button" data-consent="all">Godkänn alla</button></div>
</div>
<script src="/assets/quiz.js?v=1" defer></script>
<script src="/assets/site.js?v=1" defer></script>
</body></html>"""

def gtm_noscript():
    return (f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>' if GTM_ID else "")

def write(path, content):
    p = os.path.join(OUT, path.strip("/"), "index.html") if path != "/" else os.path.join(OUT, "index.html")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(content)

def hero_bg(img, big):
    return (f'<div class="hero-bg"><img src="/assets/img/{img}-{big}.webp" srcset="/assets/img/{img}-600.webp 600w, /assets/img/{img}-1000.webp 1000w, /assets/img/{img}-{big}.webp {big}w" '
            f'sizes="100vw" alt="" width="1600" height="1066" fetchpriority="high"></div>')

# ---------- Startsida ----------
home_faq = [
  ("Vad kostar det att anlita en målare?", "Priset beror på ytor, antal rum, material och hur mycket förarbete som behövs. Du får en kostnadsfri offert innan vi börjar, och med vår prisgaranti matchar vi rimliga offerter."),
] + GEN_FAQ
home = head("Målare i Stockholm & Haninge | Haninge Måleri & Bygg",
            "Målare i Stockholm och Haninge för inomhusmålning, fasadmålning och renovering. Prisgaranti, 2 års garanti och räntefri delbetalning. Begär kostnadsfri offert.",
            "/", [faq_ld(home_faq)], preload_img="hero") + f"""
<body data-page="start">{gtm_noscript()}
{header()}
<main>
<section class="hero">{hero_bg("hero", 1600)}
<div class="wrap">
<div class="hero-copy">
<p class="eyebrow">Målerifirma i Haninge och Stockholm</p>
<h1>Målare i Stockholm för inomhusmålning och fasadmålning</h1>
<p class="lead">Vi målar om lägenheter, villor och fasader med noggrant förarbete och släta, snygga ytor. Renovering och byggarbete tar vi tillsammans med måleriet.</p>
<ul class="checks"><li>Prisgaranti, vi matchar rimliga offerter</li><li>3 månaders räntefri delbetalning</li><li>2 års garanti på allt måleriarbete</li></ul>
<div class="hero-actions"><a class="btn btn-red" href="#offert">Begär offert</a><a class="btn btn-ghost" href="tel:{TEL}" data-loc="hero">{ICON_PHONE}{TEL_H}</a></div>
{BADGES}
</div>
{form("start-hero")}
</div></section>
{trust()}
<section id="tjanster"><div class="wrap">
<div class="sec-head"><p class="eyebrow">Våra tjänster</p><h2>Måleri inomhus och utomhus i hela Stockholm</h2><p class="lead">Från ett rum som ska fräschas upp till en hel fasad. Välj tjänst för att läsa mer.</p></div>
<div class="cards">{cards()}</div>
</div></section>
{gallery()}
<section class="why"><div class="wrap">
<div class="sec-head"><p class="eyebrow">Därför Haninge Måleri &amp; Bygg</p><h2>Tryggt att anlita målare hos oss</h2></div>
{usp()}
</div></section>
{process()}
<section class="seo" id="pris"><div class="wrap seo-grid">
<div><h2>Vad kostar det att anlita en målare?</h2><p>Priset för måleri beror på hur stora ytorna är, hur många rum det gäller, material och hur mycket förarbete som behövs. Du får alltid en kostnadsfri offert innan vi börjar. Med vår prisgaranti matchar vi rimliga offerter, och du kan dela upp betalningen räntefritt i 3 månader.</p></div>
<div><h2>Måla om lägenhet eller villa</h2><p>Vi målar väggar, tak, dörrar och snickerier i lägenheter, villor och radhus. Vi spacklar och förbereder ytorna så att resultatet blir jämnt och snyggt. <a href="/inomhusmalning/">Läs mer om inomhusmålning</a>.</p></div>
<div><h2>Fasadmålning och måla om huset</h2><p>En nymålad fasad skyddar huset mot väder och vind. Vi målar fasader och byggnader med hållbar färg och tar hand om förarbetet. <a href="/fasadmalning/">Läs mer om fasadmålning</a>.</p></div>
<div><h2>Renovering tillsammans med måleri</h2><p>Ska du renovera och måla om samtidigt? Vi tar renoverings- och byggprojekt tillsammans med måleriet så att du har en firma för hela jobbet. <a href="/renovering/">Läs mer om renovering</a>.</p></div>
</div></section>
<section style="padding-top:0"><div class="wrap">
<div class="sec-head"><p class="eyebrow">Områden</p><h2>Målare i Haninge, Tyresö, Nacka och hela Stockholm</h2><p class="lead">Vi utgår från Haninge och tar uppdrag i hela Stockholmsområdet, bland annat här:</p></div>
{areas()}
</div></section>
<section id="fragor" style="padding-top:0"><div class="wrap">
<div class="sec-head"><p class="eyebrow">Vanliga frågor</p><h2>Vanliga frågor om att anlita målare</h2></div>
{faq_html(home_faq)}
</div></section>
{cta()}
</main>
{footer()}"""
write("/", home)

# ---------- Tjänstesidor ----------
for k, s in SERVICES.items():
    items = s["faq"] + GEN_FAQ[:3]
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": FIRMA, "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": s["name"], "item": f"{BASE}/{k}/"}]}
    svc = {"@context": "https://schema.org", "@type": "Service", "name": s["name"] + " i Stockholm", "serviceType": s["short"],
           "provider": {"@id": BASE + "/#foretag"}, "areaServed": {"@type": "AdministrativeArea", "name": "Stockholms län"}, "url": f"{BASE}/{k}/"}
    photo = f'<figure class="svc-photo"><img src="/assets/img/{s["img"]}-1000.webp" srcset="/assets/img/{s["img"]}-600.webp 600w, /assets/img/{s["img"]}-1000.webp 1000w" sizes="(max-width:900px) 100vw, 480px" alt="{E(s["alt"])}" width="1000" height="666" loading="lazy"></figure>'
    pic = f'<div class="side">{photo}<div class="note"><h3>Därför väljer kunder oss</h3><ul class="checks" style="color:var(--ink)"><li>Prisgaranti, vi matchar rimliga offerter</li><li>3 månaders räntefri delbetalning</li><li>2 års garanti på måleriarbetet</li><li>Över 15 års erfarenhet</li></ul></div></div>'
    page = head(s["title"], s["desc"], f"/{k}/", [crumbs, svc, faq_ld(items)], preload_img=s["img"]) + f"""
<body data-page="{k}">{gtm_noscript()}
{header()}
<main>
<section class="hero">{hero_bg(s["img"], 1600)}
<div class="wrap">
<div class="hero-copy">
<p class="crumbs"><a href="/">Haninge Måleri &amp; Bygg</a> / {E(s["name"])}</p>
<h1>{E(s["h1"])}</h1>
<p class="lead">{E(s["lead"])}</p>
<ul class="checks"><li>Kostnadsfri offert och prisgaranti</li><li>3 månaders räntefri delbetalning</li><li>2 års garanti på måleriarbetet</li></ul>
<div class="hero-actions"><a class="btn btn-ghost" href="tel:{TEL}" data-loc="hero">{ICON_PHONE}Ring {TEL_H}</a></div>
{BADGES}
</div>
{form(k + "-hero", preset=k, heading="Få en kostnadsfri offert på " + s["short"].lower())}
</div></section>
{trust()}
<section><div class="wrap split">
<div class="txt"><p class="eyebrow">Det här ingår</p><h2>{E(s["h2_incl"])}</h2>
{"".join(f"<p>{E(p)}</p>" for p in s["body"])}
<ul class="incl">{"".join(f"<li>{E(i)}</li>" for i in s["incl"])}</ul>
</div>
{pic}
</div></section>
<section class="seo" style="padding-top:0"><div class="wrap seo-grid">
{"".join("<div><h2>" + E(h) + "</h2>" + "".join("<p>" + E(x) + "</p>" for x in ps) + "</div>" for h, ps in s["sections"])}
</div></section>
{gallery("Bilder från våra jobb")}
{process()}
<section><div class="wrap">
<div class="sec-head"><p class="eyebrow">Vanliga frågor</p><h2>Vanliga frågor om {E(s["short"].lower())}</h2></div>
{faq_html(items)}
</div></section>
<section style="padding-top:0"><div class="wrap">
<div class="sec-head"><p class="eyebrow">Områden</p><h2>{E(s["area_h2"])}</h2><p class="lead">{E(s["area_p"])}</p></div>
{areas()}
</div></section>
<section style="padding-top:0"><div class="wrap">
<div class="sec-head"><p class="eyebrow">Fler tjänster</p><h2>Fler tjänster i Stockholm</h2></div>
<div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr))">{cards(skip=k)}</div>
</div></section>
{cta(s["cta_h2"])}
</main>
{footer()}"""
    write(f"/{k}/", page)

# ---------- Tack ----------
tack = head("Tack för din förfrågan | Haninge Måleri & Bygg", "Vi har tagit emot din förfrågan.", "/tack/", noindex=True) + f"""
<body data-page="tack">{gtm_noscript()}
{header()}
<main class="simple"><div class="wrap">
<p class="eyebrow">Förfrågan skickad</p>
<h1 id="tack-namn">Tack! Vi har tagit emot din förfrågan.</h1>
<p class="lead">Vi går igenom den och hör av oss för att prata om jobbet. Har du bråttom går det bra att ringa oss direkt.</p>
<div class="hero-actions"><a class="btn btn-red" href="tel:{TEL}" data-loc="tack">{ICON_PHONE}Ring {TEL_H}</a><a class="btn btn-navy" href="/">Till startsidan</a></div>
</div></main>
{footer()}"""
write("/tack/", tack)

# ---------- Integritetspolicy ----------
pol = head("Integritetspolicy | Haninge Måleri & Bygg AB", "Så hanterar Haninge Måleri & Bygg AB personuppgifter och cookies.", "/integritetspolicy/") + f"""
<body data-page="policy">{gtm_noscript()}
{header()}
<main class="simple"><div class="wrap">
<p class="eyebrow">Integritet</p>
<h1>Integritetspolicy</h1>
<p>{E(FIRMA)} (org.nr {ORGNR}), {ADR[0]}, {ADR[1]} {ADR[2]}, är personuppgiftsansvarig för de uppgifter som lämnas på den här webbplatsen. Har du frågor, kontakta oss på <a href="mailto:{MAIL}">{MAIL}</a> eller {TEL_H}.</p>
<h2>Uppgifter i formuläret</h2>
<p>När du skickar en förfrågan sparar vi namn, telefonnummer och de uppgifter du själv fyller i, till exempel e-post, postnummer, ort och beskrivning av jobbet. Vi använder uppgifterna för att kontakta dig och lämna offert. Den rättsliga grunden är vårt berättigade intresse av att besvara din förfrågan, och vid avtal fullgörande av avtal.</p>
<p>Uppgifterna sparas så länge det behövs för att hantera förfrågan och ett eventuellt uppdrag, och därefter så länge lagen kräver, till exempel bokföringslagen. Vi säljer aldrig dina uppgifter. Leverantörer som hjälper oss med webbplats, marknadsföring och kundhantering kan behandla uppgifterna för vår räkning.</p>
<h2 id="cookies">Cookies och mätning</h2>
<p>Vi använder cookies och liknande tekniker från Google (Google Analytics och Google Ads) för att mäta hur webbplatsen och våra annonser fungerar. Skickar du en förfrågan efter att ha godkänt cookies delar vi krypterade (hashade) kontaktuppgifter med Google för att mäta vilka annonser som ger förfrågningar. Sådana cookies används bara om du godkänner dem i cookie-rutan. Du kan när som helst ändra ditt val via <a href="#" data-open-cookies>Cookie-inställningar</a>.</p>
<h2>Dina rättigheter</h2>
<p>Du har rätt att begära information om vilka uppgifter vi har om dig, att få fel rättade och att få uppgifter raderade. Du kan också invända mot behandlingen. Är du missnöjd kan du kontakta Integritetsskyddsmyndigheten (IMY).</p>
</div></main>
{footer()}"""
write("/integritetspolicy/", pol)

# ---------- SEO-filer ----------
urls = ["/"] + [f"/{k}/" for k in SERVICES] + ["/integritetspolicy/"]
open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{LASTMOD}</lastmod></url>\n" for u in urls) + "</urlset>\n")
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nDisallow: /tack/\nDisallow: /api/\n\nSitemap: {BASE}/sitemap.xml\n")
open(os.path.join(OUT, "_headers"), "w").write("""/assets/*
  Cache-Control: public, max-age=31536000, immutable
/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
https://:project.pages.dev/*
  X-Robots-Tag: noindex
""")
open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(head("Sidan finns inte | Haninge Måleri & Bygg", "Sidan kunde inte hittas.", "/404", noindex=True) +
    f'<body data-page="404">{header()}<main class="simple"><div class="wrap"><h1>Sidan finns inte</h1><p class="lead">Gå till <a href="/">startsidan</a> eller ring oss på {TEL_H}.</p></div></main>{footer()}')
print("klart:", urls)
