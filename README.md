# Haninge Måleri & Bygg – offert.haningemaleri.se

Landningssida för Google Ads (byggd av Elevate Systems). `python3 build.py` bygger `site/`.
Cloudflare Pages (build output `site`), Pages Function `functions/api/lead.js` sparar leads i D1 `haninge-leads`
och skickar dem till Elevate Portalen (secret `PORTAL_FORM_KEY`). Leads märks med källa (Google Ads / Facebook / Instagram / Hemsidan).
Bilder: kundens egna (Drive), stockfoton används inte.
