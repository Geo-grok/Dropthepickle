"""Best pickleball paddles for kids (/best-pickleball-paddles-for-kids).

Sourced from official maker and authorized retailer product pages checked Dec 24, 2026.
DropThePickle's 43-paddle main database has no junior paddles; this page lists verified junior
paddle specs, dated prices, stock status as checked, and an age/sizing guide. Not a playtest.
"""

CHECKED = "December 24, 2026"
HEAD_MINIME_URL = "https://www.head.com/en_US/product/minime-2024-200094"
ONESHOT_JR_URL = "https://pickleballcentral.com/oneshot-pickleball-juniorshot-series-paddle/"
ONIX_ZJR_URL = "https://www.onixpickleball.com/products/onix-zjr-pickleball-paddle"
FRANKLIN_YOUTH_URL = "https://franklinsports.com/youth-rockstar-pickleball-paddles"
SELKIRK_KIDS_URL = "https://www.selkirk.com/blogs/pickleball-education/tips-for-teaching-pickleball-to-children"


def make_page(page, e):
    def ext(u, label):
        return f'<a href="{e(u)}" target="_blank" rel="noopener">{e(label)}</a>'

    picks = [
        ("HEAD MiniMe", "Toddlers up to age 5 (maker-stated)", "$39.95 (maker site, out of stock Dec 24)",
         "Maker-stated lightweight toddler build for tiny hands (exact oz/in not listed on product page)",
         "HEAD", HEAD_MINIME_URL),
        ("Oneshot Juniorshot Series (Toddler)", "Toddlers / very young beginners", "$44.99 (PickleballCentral, sold out Dec 24)",
         "5.3 oz avg, 12.4 in x 6.9 in, 3.4 in handle, 3.5 in grip circumference, fiberglass face, poly honeycomb core",
         "PickleballCentral", ONESHOT_JR_URL),
        ("Oneshot Juniorshot Series (Kids)", "Young kids", "$44.99 (PickleballCentral, sold out Dec 24)",
         "6.0 oz avg, 14.3 in x 7.4 in, 3.8 in handle, 4.0 in grip circumference, fiberglass face, poly honeycomb core",
         "PickleballCentral", ONESHOT_JR_URL),
        ("Onix Z Junior Composite", "Junior beginners", "$49.99 (maker site)",
         "6.2 to 6.8 oz, 14.5 in x 7.625 in, 4.5 in handle, 4.0 in grip circumference, composite face, poly honeycomb core",
         "Onix Pickleball", ONIX_ZJR_URL),
        ("Franklin Youth Rockstar", "Older kids / youth tournament play", "$39.99 starting price (maker site, in stock Dec 24)",
         "7.2 to 7.6 oz, 15.3 in x 7.5 in, 4.75 in handle, Max Grit fiberglass face, poly core, USAP approved",
         "Franklin Sports", FRANKLIN_YOUTH_URL),
    ]

    pick_rows = "".join(
        f'<tr><th scope="row">{e(name)}</th><td>{e(age)}</td><td>{e(price)}</td><td>{e(specs)}</td><td>{ext(url, src)}</td></tr>'
        for name, age, price, specs, src, url in picks
    )

    sizing_rows_data = [
        ("Toddlers (up to ~5)", "5.0 to 5.5 oz", "12 to 13 in", "3.5 in or smaller",
         "Shortest frame and smallest grip so very young children can swing without dragging the tip."),
        ("Young kids (~5 to 8)", "5.8 to 6.8 oz", "14 to 14.5 in", "3.75 to 4.0 in",
         "Reduced length and light weight make volleying and rallying easier to control."),
        ("Older kids (~8 to 11)", "7.0 to 7.6 oz", "14.5 to 15.5 in", "4.0 to 4.125 in",
         "Youth frames like the USAP-approved Franklin Youth Rockstar bridge into full-court rallies."),
        ("Tweens and teens (~11+)", "7.5 to 8.0 oz", "15.5 to 16 in (adult widebody/standard)", "4.0 to 4.15 in",
         "Most older kids with larger hands can move to a lightweight adult paddle with a small grip."),
    ]
    size_rows = "".join(
        f'<tr><th scope="row">{e(a)}</th><td>{e(w)}</td><td>{e(l)}</td><td>{e(g)}</td><td>{e(n)}</td></tr>'
        for a, w, l, g, n in sizing_rows_data
    )

    k_faq = [
        ("What size pickleball paddle should a child use?",
         "Match the paddle to the child's hand size and arm strength rather than age alone. Toddlers (up to age 5) do best with ultra-light 5 to 5.5 oz frames around 12 to 13 inches long, elementary-age kids typically use 6 to 6.8 oz paddles around 14 to 14.5 inches with a 4.0 inch grip, and older kids (8 to 11) often move to 7.2 to 7.6 oz youth paddles around 15.3 inches."),
        ("When should a kid switch to an adult pickleball paddle?",
         "When a child can swing a 7.5 to 8.0 oz paddle smoothly without dropping the paddle head and can comfortably wrap their hand around a 4.0 to 4.15 inch grip, usually around ages 10 to 12+, they can transition to a lightweight adult beginner paddle."),
        ("Are kids pickleball paddles USA Pickleball approved for tournaments?",
         "Some are, and some are recreational-only. For example, Franklin Sports lists its Youth Rockstar paddle as USA Pickleball (USAP) approved for tournament and competitive play, whereas toddler frames are built purely for recreational learning. Always check the maker spec sheet before a junior tournament."),
        ("How did DropThePickle select the paddles on this page?",
         "DropThePickle's 43-paddle main database does not track junior paddles, so we researched currently listed youth and toddler paddles directly on official maker and authorized retailer product pages on December 24, 2026. We excluded novelty mini gift paddles that makers label as not intended for actual play. This page is a sourced spec table, not a playtest."),
        ("What grip size should I look for on a kids paddle?",
         "Look for a small grip circumference, typically 3.5 inches for toddlers and 4.0 inches for elementary and youth players. A handle that is too thick makes it hard for small hands to control the paddle face. See our grip size guide to measure your child's hand."),
    ]
    faq_html = '<h2>Kids pickleball paddle FAQ</h2>' + "".join(
        f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in k_faq
    )
    faq_ld = {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in k_faq
        ],
    }

    body = f'''<h1>Best pickleball paddles for kids (2026)</h1>
<p class="meta">Junior and youth paddle specs and dated prices sourced directly from official maker and authorized retailer pages, checked {CHECKED}. DropThePickle has not playtested these paddles and does not publish invented ratings.</p>
<p>DropThePickle's 43-paddle main database covers adult models only, so for this guide we verified dedicated junior and toddler paddles directly on maker and authorized retailer pages on {CHECKED}. As {ext(SELKIRK_KIDS_URL, "Selkirk's guide to teaching pickleball to children")} notes, shorter, lighter paddles with a generous sweet spot make it much easier for kids to control the ball and enjoy early rallies.</p>

<h2>Verified kids and junior pickleball paddles ({CHECKED})</h2>
<div class="tbl"><table><caption>Junior paddles verified on maker and authorized retailer pages, checked {CHECKED}. Ordered from smallest/lightest to largest youth frame.</caption>
<thead><tr><th>Paddle</th><th>Intended age / size</th><th>Checked price ({CHECKED})</th><th>Published specs</th><th>Source</th></tr></thead>
<tbody>{pick_rows}</tbody></table></div>
<p class="meta">How we selected these picks: every model above is a real play paddle built specifically for toddlers, young kids or youth players, with specs and pricing read on {CHECKED}. We intentionally excluded novelty mini gift paddles (such as the Selkirk Riley Mini, which Selkirk labels as a novelty gift not intended for actual play or children). Stock status can change daily; where a site showed out of stock or sold out on {CHECKED}, we noted it plainly.</p>

<h2>Kids pickleball paddle sizing guide by age and hand size</h2>
<p>Age is only a rough starting point because hand size and strength vary widely. Use this chart alongside a quick hand measurement from our <a href="guides/pickleball-grip-size.html">pickleball grip size guide</a>:</p>
<div class="tbl"><table><caption>General junior paddle sizing ranges based on verified youth paddle specs</caption>
<thead><tr><th>Age group</th><th>Target weight</th><th>Paddle length</th><th>Grip circumference</th><th>What to look for</th></tr></thead>
<tbody>{size_rows}</tbody></table></div>

<h2>Moving up to a lightweight adult paddle (ages 10 to 12+)</h2>
<p>Once a junior player can swing a 7.5 to 7.9 oz paddle comfortably without wrist wobble, moving to a forgiving adult widebody or beginner paddle opens up far more choices and full tournament-legal options. Start with these DropThePickle spec filters:</p>
<ul>
<li><a href="best-lightweight-paddles.html">Best lightweight pickleball paddles</a> (lowest maker weights in our tracked database)</li>
<li><a href="best-paddles-for-beginners.html">Best pickleball paddles for beginners</a> (forgiving faces at $200 or less)</li>
<li><a href="guides/best-paddles-under-100.html">Best pickleball paddles under $100</a> (verified budget maker prices)</li>
<li><a href="guides/pickleball-grip-size.html">Pickleball grip size and regrip guide</a> (how to measure small hands and size overgrips)</li>
</ul>
<p>Buying for the family? Check <a href="discount-codes.html">verified pickleball discount codes</a> and <a href="deals.html">today's paddle deals</a> before checkout.</p>
{faq_html}
<div class="sources"><h2>Sources</h2><ul>
<li>{ext(HEAD_MINIME_URL, "HEAD: MiniMe Pickleball Paddle")} (toddler age guidance and $39.95 price, read {CHECKED})</li>
<li>{ext(ONESHOT_JR_URL, "PickleballCentral: Oneshot Juniorshot Series Paddle")} (Toddler and Kids specs and $44.99 price, read {CHECKED})</li>
<li>{ext(ONIX_ZJR_URL, "Onix Pickleball: Z Junior Composite Pickleball Paddle")} (specs and $49.99 price, read {CHECKED})</li>
<li>{ext(FRANKLIN_YOUTH_URL, "Franklin Sports: Youth Rockstar Pickleball Paddles")} (specs, USAP approval and $39.99 starting price, read {CHECKED})</li>
<li>{ext(SELKIRK_KIDS_URL, "Selkirk Sport: Tips for teaching pickleball to children")} (shorter, lightweight paddle and sweet spot guidance, read {CHECKED})</li>
</ul></div>'''

    page(
        "best-pickleball-paddles-for-kids.html",
        "Best Pickleball Paddles for Kids (2026): Junior Specs & Sizing",
        body,
        "Verified kids and junior pickleball paddles with maker specs, dated prices and an age/sizing chart (HEAD MiniMe, Oneshot Juniorshot, Onix Z Junior, Franklin Youth Rockstar).",
        fresh={"checked": CHECKED, "picks": [(n, p) for n, _a, p, _s, _src, _u in picks], "faq": k_faq},
        schema=[faq_ld],
    )
