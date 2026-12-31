"""Best men's pickleball shoes (/best-mens-pickleball-shoes).

Every shoe, spec and price comes from the maker's own US product page, fetched on December 31, 2026
(each product URL returned HTTP 200). DropThePickle has no shoe catalog and has not wear-tested any shoe.
No scores, ratings, rankings or review claims. Shoes are listed alphabetically by brand, then model.
"""

CHECKED = "December 31, 2026"

DAPS_LOW_URL = "https://daps.fit/products/daps-desi-low-black-mens-pickleball-shoes"
DAPS_MID_URL = "https://daps.fit/products/daps-desi-mid-black-mens-pickleball-shoes"
DIADEM_BURST_URL = "https://diademsports.com/products/diadem-court-burst-white-black"
JOOLA_R4LLY_URL = "https://joola.com/products/joola-r4lly-mens-pickleball-shoes"
KSWISS_KFRAME_URL = "https://kswiss.com/products/09491-006-m"
SELKIRK_ALLDAY_URL = "https://www.selkirk.com/products/selkirk-mens-all-day-pickleball-shoe"
SELKIRK_CS3_URL = "https://www.selkirk.com/products/selkirk-mens-courtstrike-pro-3-pickleball-shoe"
SELKIRK_LEGACY_CLASSIC_URL = "https://www.selkirk.com/products/limited-edition-selkirk-legacy-classic-mens-pickleball-shoe"
SELKIRK_LEGACY_PRO_URL = "https://www.selkirk.com/products/selkirk-legacy-pro-mens-pickleball-shoe"

# Shoes we checked that did not meet the rule, or whose maker page we could not confirm.
KSWISS_ELP2_URL = "https://kswiss.com/products/04902-074-m"
KSWISS_CEP_URL = "https://kswiss.com/products/08552-032-m"
KSWISS_SUPREME_URL = "https://kswiss.com/products/07916-472-m"
BABOLAT_JET_URL = "https://www.babolat.com/us/jet-mach-pickleball-men/4113-3A0S26B932.html"
DIADEM_FLO_URL = "https://diademsports.com/products/diadem-court-flo-black-teal"
STRIA_G1_URL = "https://striasport.com/products/g1-pro-pure"


def make_page(page, e):
    def ext(u, label):
        return f'<a href="{e(u)}" target="_blank" rel="noopener">{e(label)}</a>'

    # name, maker, list price, maker's pickleball wording, maker's lateral wording, outsole and court, fit and width, url
    picks = [
        ("DAPS DESI Low (Men's)", "DAPS", "$159.99",
         "\"Designed specifically for pickleball, not retooled from tennis\"",
         "DAPS calls it \"built for fast lateral play\" and says the DESI is \"engineered for pickleball's cuts, stops and restarts, with a carbon fiber shank\"",
         "\"Non-marking rubber that grips through pushes and hard stops on any court\"",
         "Men's sizes 7 to 16. DAPS says it fits true to size",
         DAPS_LOW_URL),
        ("DAPS DESI Mid (Men's)", "DAPS", "$174.99",
         "\"Designed specifically for pickleball, not adapted from tennis\"",
         "DAPS says \"The DESI is engineered for pickleball's cuts, stops and restarts, with a carbon fiber shank\", and that the DESI Mid adds a higher collar \"for more hold and a locked-in feel\"",
         "\"Non-marking rubber\"; \"dependable traction on indoor and outdoor courts alike\"",
         "Men's sizes 7 to 16",
         DAPS_MID_URL),
        ("Diadem Court Burst", "Diadem", "$149.95",
         "Diadem calls it \"a go-to pickleball shoe and tennis shoe for both indoor and outdoor play\"",
         "\"Rebound X and Pro Stance X technologies deliver the lateral support and stability you need for quick cuts, hard stops\" (Diadem)",
         "\"High-abrasion, non-marking rubber outsole: reliable grip on indoor and outdoor courts\"",
         "Unisex sizing listed in men's and women's sizes. Width: Standard and Wide (2E)",
         DIADEM_BURST_URL),
        ("JOOLA R4LLy (Men's)", "JOOLA", "$179.95",
         "\"The first shoe engineered from the ground up for pickleball, not retrofitted from tennis or running\" (JOOLA)",
         "JOOLA says it keeps \"the stability you need for hard cuts, quick resets, and explosive lateral movement\", and that its carbon fiber shank gives \"a stable twist-free platform during quick pivots and lateral cuts\"",
         "\"Grippy outsole rated for indoor and outdoor courts\". JOOLA does not say non-marking on this page",
         "Men's sizes 6 to 13",
         JOOLA_R4LLY_URL),
        ("K-Swiss K-Frame Pickleball (Men's)", "K-Swiss", "$135.00",
         "K-Swiss sells it as the K-Frame Pickleball",
         "\"Its signature TPU K-Frame around the heel provides outstanding stability and lockdown for quick lateral moves\" (K-Swiss)",
         "Rubber outsole. K-Swiss does not say non-marking on this page",
         "Men's sizes 7 to 14",
         KSWISS_KFRAME_URL),
        ("Selkirk All Day (Men's)", "Selkirk", "$178.00",
         "\"The ultra-cushioned performance shoe engineered specifically for pickleball\" (Selkirk)",
         "Selkirk says its SurgeCell foam is used \"for lasting comfort, responsive rebound, and stable lateral movement\"",
         "\"High-abrasion-resistant rubber with Selkirk's signature 4-way grip design\" for \"all-court traction\". Selkirk does not say non-marking on this page",
         "Men's sizes 7 to 14. Selkirk lists weight 13.6 oz (men's size 9), drop 12 mm, and \"a slightly wider toe box\"",
         SELKIRK_ALLDAY_URL),
        ("Selkirk CourtStrike Pro 3.0 (Men's)", "Selkirk", "$127.99",
         "Selkirk calls it a \"lighter and cooler version of the CourtStrike pickleball shoe\"",
         "Selkirk says most lightweight court shoes lack \"the support needed for pickleball's side-to-side movements\", and lists an \"Ergonomic Heel Cockpit for Controlled Lateral Movement\"",
         "Selkirk backs it with a 6-month outsole warranty. Selkirk does not say non-marking on this page",
         "Men's sizes 7 to 14",
         SELKIRK_CS3_URL),
        ("Selkirk Legacy Classic (Men's, limited edition)", "Selkirk", "$138.00",
         "Selkirk calls it a \"Legacy Classic with InfiniGrip pickleball shoe\"",
         "Selkirk lists an \"Ergonomic Heel Cockpit for Controlled Lateral Movement\" that \"cradles the rear foot to improve stability during abrupt braking and lateral cuts\"",
         "\"InfiniGrip multi-surface grip system on the outsole\". Selkirk does not say non-marking on this page",
         "Men's sizes 7 to 14. Selkirk recommends ordering one-half size larger than your normal shoe size",
         SELKIRK_LEGACY_CLASSIC_URL),
        ("Selkirk Legacy Pro (Men's)", "Selkirk", "$158.00 (on sale for $99.00 on December 31, 2026)",
         "Selkirk calls it \"a true pickleball-engineered shoe\"",
         "Selkirk lists an \"Ergonomic Heel Cockpit for Controlled Lateral Movement\" that \"cradles the rear foot to improve stability during abrupt braking and lateral cuts\"",
         "\"InfiniGrip multi-surface grip system on the outsole\". Selkirk does not say non-marking on this page",
         "Men's sizes 7 to 14. Selkirk recommends ordering one-half size larger than your normal shoe size",
         SELKIRK_LEGACY_PRO_URL),
    ]

    rows = "".join(
        f'<tr><th scope="row">{e(name)}</th><td>{price}</td><td>{pb}</td><td>{lat}</td><td>{sole}</td><td>{fit}</td><td>{ext(url, maker)}</td></tr>'
        for name, maker, price, pb, lat, sole, fit, url in picks
    )

    faq = [
        ("How did DropThePickle choose these men's pickleball shoes?",
         "We read each maker's own US product page on December 31, 2026. A shoe is listed only if the maker sells it in men's sizes, the maker markets it as a pickleball shoe, and the maker describes lateral support or stability for lateral or side-to-side movement. DropThePickle has no shoe catalog and has not wear-tested these shoes, so the list uses published maker statements only."),
        ("Is this a ranking of the best men's pickleball shoes?",
         "No. The shoes are listed alphabetically by brand, then model. We do not score, rate or rank them, and we do not quote customer reviews."),
        ("Which of these shoes have a non-marking outsole?",
         "We only call an outsole non-marking when the maker says so. On December 31, 2026, DAPS described non-marking rubber on the DESI Low and DESI Mid, and Diadem described a non-marking rubber outsole on the Court Burst. The other makers on this list did not use the word non-marking on the product pages we read, so we do not claim it for them."),
        ("Are there wide men's pickleball shoes on this list?",
         "Diadem lists the Court Burst in Standard and Wide (2E) widths. K-Swiss sells a men's Express Light Pickleball 2 2E, but that model is not on this list because its product page does not describe lateral support. Fit varies, so check the maker's sizing notes."),
        ("Can I use one pair for indoor and outdoor courts?",
         "Some makers say their shoe works on both. Diadem says the Court Burst has reliable grip on indoor and outdoor courts, JOOLA says the R4LLy outsole is rated for indoor and outdoor courts, and DAPS says the DESI Mid has dependable traction on indoor and outdoor courts alike. Our shoes guide explains the difference between indoor and outdoor soles."),
        ("Where can I find discount codes for pickleball shoes?",
         "Our discount codes list tracks codes by brand, and some brand pages include codes whose terms mention shoes or court shoes. Check the terms on each brand page before you buy."),
    ]
    faq_html = '<h2>Men\'s pickleball shoes FAQ</h2>' + "".join(
        f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq
    )
    faq_ld = {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faq
        ],
    }

    body = f'''<h1>Best men's pickleball shoes (2026)</h1>
<p class="meta">Men's pickleball shoes chosen from each maker's own product page, with the maker's list price checked {CHECKED}. DropThePickle has not wear-tested these shoes and does not score or rank them.</p>
<p>This list is for men shopping for pickleball shoes. It uses only what each maker publishes. For court shoes vs running shoes, indoor vs outdoor soles and fit tips, start with <a href="guides/how-to-choose-pickleball-shoes.html">how to choose pickleball shoes</a>.</p>

<h2>How we chose these shoes</h2>
<p>DropThePickle has no shoe catalog, so we read maker product pages directly on {CHECKED}. A shoe is on this list only if all three of these are true on the maker's own page:</p>
<ul>
<li><b>Men's sizes.</b> The maker sells the shoe in men's sizes, either as a men's model or with unisex sizing that lists men's sizes.</li>
<li><b>Marketed for pickleball.</b> The maker names it a pickleball shoe or says it was designed or engineered for pickleball.</li>
<li><b>Lateral support.</b> The maker describes lateral support, or stability for lateral, side-to-side or cutting movement.</li>
</ul>
<p>We also note a non-marking outsole only when the maker says "non-marking". The shoes are listed alphabetically by brand, then model. This is not a ranking, and prices are the maker's list price in US dollars on {CHECKED}.</p>

<h2>Men's pickleball shoes that meet the rule ({CHECKED})</h2>
<div class="tbl"><table><caption>{len(picks)} men's pickleball shoes from maker product pages, checked {CHECKED}. Listed alphabetically by brand, then model, not ranked.</caption>
<thead><tr><th>Shoe</th><th>Maker list price ({CHECKED})</th><th>How the maker markets it</th><th>What the maker says about lateral support</th><th>Outsole and court</th><th>Sizes and fit notes</th><th>Maker page</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<p class="meta">Prices and stock change. The Selkirk Legacy Pro showed a list price of $158.00 and a sale price of $99.00 on {CHECKED}. Confirm the price and your size on the maker page before you buy.</p>

<h2>Men's pickleball shoes we checked but left out</h2>
<ul>
<li><b>K-Swiss Express Light Pickleball, Express Light Pickleball 2, Court Express Pickleball and Pickleball Supreme (men's).</b> These are men's pickleball shoes, but their K-Swiss product pages did not describe lateral support or stability for lateral movement on {CHECKED}.</li>
<li><b>Babolat Jet Mach Pickleball Men.</b> Babolat describes support and stability and quick changes of direction, but the page did not describe lateral support.</li>
<li><b>Diadem Court Flo.</b> Diadem lists a non-marking rubber outsole, but the page did not describe lateral support.</li>
<li><b>Stria Sport G1 Pro.</b> Stria describes ankle support and a wide, supportive base, but the page did not describe lateral support.</li>
<li><b>ASICS, HEAD, New Balance, adidas and Skechers.</b> We could not confirm that these maker product pages loaded normally on {CHECKED}, so we did not use them.</li>
</ul>

<h2>Indoor, outdoor and wide fit</h2>
<p>Diadem says the Court Burst outsole grips indoor and outdoor courts, JOOLA says the R4LLy outsole is rated for indoor and outdoor courts, and DAPS says the DESI Mid has traction on indoor and outdoor courts alike. Diadem lists the Court Burst in Standard and Wide (2E) widths. For how indoor and outdoor soles differ, see <a href="guides/how-to-choose-pickleball-shoes.html">how to choose pickleball shoes</a>.</p>

<h2>Shoe discount codes and deals</h2>
<p>Some brands on our <a href="discount-codes.html">pickleball discount codes</a> list have codes whose terms mention shoes or court shoes. Two brands on this page have brand code pages: <a href="discount-codes/daps.html">DAPS discount codes</a> and <a href="discount-codes/diadem.html">Diadem discount codes</a>. Check each code's terms before you buy. You can also check <a href="deals.html">today's pickleball deals</a>.</p>
<p>Court shoes are also part of staying safe on court. See <a href="guides/pickleball-injuries.html">common pickleball injuries</a> and <a href="guides/pickleball-footwork.html">pickleball footwork drills</a>.</p>
{faq_html}
<div class="sources"><h2>Sources</h2><ul>
<li>{ext(DAPS_LOW_URL, "DAPS: DESI Low Men's Pickleball Shoes")} (maker statements and $159.99 price, read {CHECKED})</li>
<li>{ext(DAPS_MID_URL, "DAPS: DESI Mid Men's Pickleball Shoes")} (maker statements and $174.99 price, read {CHECKED})</li>
<li>{ext(DIADEM_BURST_URL, "Diadem: Court Burst White/Black")} (maker statements, Standard and Wide (2E) widths, and $149.95 price, read {CHECKED})</li>
<li>{ext(JOOLA_R4LLY_URL, "JOOLA: R4LLy Men's Pickleball Shoes")} (maker statements and $179.95 price, read {CHECKED})</li>
<li>{ext(KSWISS_KFRAME_URL, "K-Swiss: K-Frame Pickleball, men's")} (maker statements and $135.00 price, read {CHECKED})</li>
<li>{ext(SELKIRK_ALLDAY_URL, "Selkirk: All Day Men's Pickleball Shoes")} (maker statements and $178.00 price, read {CHECKED})</li>
<li>{ext(SELKIRK_CS3_URL, "Selkirk: CourtStrike Pro 3.0 Men's Pickleball Shoe")} (maker statements and $127.99 price, read {CHECKED})</li>
<li>{ext(SELKIRK_LEGACY_CLASSIC_URL, "Selkirk: Legacy Classic Men's Pickleball Shoe, limited edition")} (maker statements and $138.00 price, read {CHECKED})</li>
<li>{ext(SELKIRK_LEGACY_PRO_URL, "Selkirk: Legacy Pro Men's Pickleball Shoe")} (maker statements, $158.00 list price and $99.00 sale price, read {CHECKED})</li>
<li>Checked but not listed: {ext(KSWISS_ELP2_URL, "K-Swiss Express Light Pickleball 2, men's")}, {ext(KSWISS_CEP_URL, "K-Swiss Court Express Pickleball, men's")}, {ext(KSWISS_SUPREME_URL, "K-Swiss Pickleball Supreme, men's")}, {ext(BABOLAT_JET_URL, "Babolat Jet Mach Pickleball Men")}, {ext(DIADEM_FLO_URL, "Diadem Court Flo")}, {ext(STRIA_G1_URL, "Stria Sport G1 Pro")} (read {CHECKED})</li>
</ul></div>'''

    page(
        "best-mens-pickleball-shoes.html",
        "Best Men's Pickleball Shoes (2026): Maker Specs and Dated Prices",
        body,
        "Men's pickleball shoes picked from maker product pages: sold in men's sizes, marketed for pickleball, with lateral support described by the maker. Dated maker list prices.",
        fresh={"checked": CHECKED, "picks": [(n, p) for n, _m, p, _pb, _l, _s, _f, _u in picks], "faq": faq},
        schema=[faq_ld],
    )
