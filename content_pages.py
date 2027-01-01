"""Beginner guides and the Ryan Morneau spotlight.

Prices, specs, and video IDs come from data files or his public YouTube feed.
Rule statements follow the USA Pickleball rulebook. Nothing here is a playtest ranking.
"""
from paddle_pages import slug, weights, cores, money
import gift_pages
import round_robin
import etiquette_page
import injuries_page
import ppa_2027_page
import paddle_tuning_page
import lob_serve_page
import beat_banger_page
import transition_zone_page
import speed_up_page
import footwork_page
import wind_page
import mixed_doubles_page
import get_better_page
import topspin_page
import forehand_page
import backhand_page
import dupr_improve_page
import beginner_mistakes_page

# Newest uploads on https://www.youtube.com/@pickleball_breakdowns as of 2026-10-16.
# A post titled "Test V44" from that same feed is left out.
VIDEOS = [
    ("Q7zUZLXK_gE", "The Most Important Singles Shots", "2026-10-15"),
    ("XvMXZBd6QM0", "Break Ankles like Jorja", "2026-10-14"),
    ("zaoPkv7HNB4", "Fast Hands = More Footwork", "2026-10-12"),
    ("27EpGzlVMS4", "Forehand Takes Middle = Fake News", "2026-10-11"),
    ("9ddM0uj-07Q", "Biggest Upset in PPA History?", "2026-10-09"),
    ("26DRfs221zo", "How to Beat Tall People", "2026-10-06"),
]
DINK_VIDEO = ("wjjT2aJeLeQ", "The Secret to Never Missing Dinks", "2026-09-29")
YT = "https://www.youtube.com/@pickleball_breakdowns"
IG = "https://instagram.com/pickleball_breakdowns"
TT = "https://tiktok.com/@pickleball_breakdowns"
FB = "https://www.facebook.com/pickleballbreakdowns"
JMU = "https://www.jmu.edu/news/2026/05/11-ryan-morneau-feature.shtml"
RULES = "https://usapickleball.org/docs/rules/USAP-Official-Rulebook.pdf"
RULES_SUM = "https://usapickleball.org/docs/rules/USAP-Rules-Summary.pdf"

GUIDES = [
    ("guides/how-to-choose-a-paddle.html", "How to choose a paddle"),
    ("guides/best-paddles-under-100.html", "Best paddles under $100"),
    ("guides/pickleball-rules-for-beginners.html", "Pickleball rules for beginners"),
    ("guides/beginner-pickleball-mistakes.html", "Beginner pickleball mistakes"),
    ("guides/pickleball-terms.html", "Pickleball terms glossary"),
    ("guides/how-to-dink.html", "How to dink"),
    ("guides/how-to-stop-popping-up-pickleball.html", "How to stop popping up the ball"),
    ("guides/paddle-weight-and-core.html", "Paddle weight and core"),
    ("guides/14mm-vs-16mm-pickleball-paddles.html", "14mm vs 16mm pickleball paddles"),
    ("guides/elongated-vs-standard-paddle.html", "Elongated vs standard paddle"),
    ("guides/usap-approved-paddles.html", "USA Pickleball approved paddles"),
    ("guides/franklin-whip-paddle.html", "Franklin WHIP paddle"),
    ("guides/is-my-paddle-dead.html", "Is my paddle dead? Core crush signs"),
    ("guides/pickleball-rules-cheat-sheet-2026.html", "2027 pickleball rules cheat sheet"),
    ("guides/how-to-read-dupr-ratings.html", "How to read DUPR ratings"),
    ("guides/how-to-improve-your-dupr.html", "How to improve your DUPR rating"),
    ("guides/pickleball-skill-levels.html", "Pickleball skill levels"),
    ("guides/pickleball-paddles-under-30.html", "Pickleball paddles under $30"),
    ("guides/six-zero-paddle-review.html", "Six Zero paddle lineup and prices"),
    ("guides/indoor-vs-outdoor-pickleball-balls.html", "Indoor vs outdoor pickleball balls"),
    ("guides/how-to-choose-pickleball-shoes.html", "How to choose pickleball shoes"),
    ("guides/pickleball-court-dimensions.html", "Pickleball court dimensions"),
    ("guides/pickleball-grip-size.html", "Pickleball grip size and regrip"),
    ("guides/pickleball-drills.html", "Pickleball drills"),
    ("guides/pickleball-warmup.html", "Pickleball warm-up routine"),
    ("guides/pickleball-split-step.html", "Pickleball split step"),
    ("guides/pickleball-footwork.html", "Pickleball footwork drills"),
    ("guides/pickleball-in-the-wind.html", "Playing pickleball in the wind"),
    ("guides/mixed-doubles-pickleball-strategy.html", "Mixed doubles pickleball strategy"),
    ("guides/how-to-get-better-at-pickleball.html", "How to get better at pickleball"),
    ("guides/pickleball-topspin.html", "How to hit topspin in pickleball"),
    ("guides/pickleball-forehand.html", "How to hit a forehand in pickleball"),
    ("guides/pickleball-backhand.html", "How to hit a backhand in pickleball"),
    ("guides/pickleball-kitchen-rules.html", "Pickleball kitchen rules"),
    ("guides/how-to-keep-score-in-pickleball.html", "How to keep score in pickleball"),
    ("guides/pickleball-round-robin.html", "Pickleball round robin charts"),
    ("guides/pickleball-etiquette.html", "Pickleball etiquette"),
    ("guides/third-shot-drop.html", "Third shot drop"),
    ("guides/pickleball-stacking.html", "Pickleball stacking"),
    ("guides/pickleball-doubles-strategy.html", "Pickleball doubles strategy"),
    ("guides/singles-pickleball-strategy.html", "Singles pickleball strategy"),
    ("guides/pickleball-reset.html", "Pickleball reset shot"),
    ("guides/how-to-beat-a-banger.html", "How to beat a banger"),
    ("guides/pickleball-transition-zone.html", "Pickleball transition zone"),
    ("guides/pickleball-return-of-serve.html", "Pickleball return of serve"),
    ("guides/how-to-serve-in-pickleball.html", "How to serve in pickleball"),
    ("guides/how-to-lob-in-pickleball.html", "How to lob in pickleball"),
    ("guides/lob-serve-pickleball.html", "Lob serve in pickleball"),
    ("guides/pickleball-speed-up.html", "Pickleball speed up"),
    ("guides/how-to-smash-in-pickleball.html", "How to smash in pickleball"),
    ("guides/pickleball-erne.html", "What is an erne in pickleball"),
    ("guides/tennis-vs-pickleball.html", "Tennis vs pickleball"),
    ("guides/pickleball-swing-weight.html", "Pickleball swing weight"),
    ("guides/pickleball-paddle-tuning.html", "Pickleball paddle tuning"),
    ("guides/pickleball-eye-protection.html", "Pickleball eye protection"),
    ("guides/pickleball-injuries.html", "Pickleball injuries"),
    ("guides/pickleball-in-cold-weather.html", "Pickleball in cold weather"),
    ("guides/how-to-watch-pro-pickleball.html", "How to watch pro pickleball"),
    ("guides/mlp-2027-schedule.html", "MLP 2027 schedule"),
    ("guides/ppa-2027-schedule.html", "PPA Tour 2027 schedule"),
    ("guides/pickleball-gift-guide-2026.html", "Pickleball gift guide 2026"),
]
RULES_CHANGES = "https://usapickleball.org/docs/rules/USAP-Rulebook-Change-Document.pdf"
RULES_CHANGES_VIEW = "https://rules.usapickleball.org/view/rule-changes-view-all/"
RULES_HUB = "https://usapickleball.org/rules/"
RULES_2027 = "https://usapickleball.org/wp-content/uploads/usa-pickleball-official-rulebook-2027.pdf"
RULES_2027_NEWS = "https://usapickleball.org/usap-news/usa-pickleball-releases-the-2027-official-pickleball-rulebook/"


def make(page, e, fmt, PP, cur, ph):
    by = {p["model"]: p for p in PP}

    def P(model):
        return by[model]

    def href(p):
        return "../" + slug(p)

    def alink(p, label=None):
        return f'<a href="{href(p)}">{e(label or (p["brand"] + " " + p["model"]))}</a>'

    def faq(pairs):
        body = "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in pairs)
        schema = {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}
        return f'<h2>Questions</h2>{body}', schema

    def sources(items):
        lis = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>{(" — " + e(n)) if n else ""}</li>' for t, u, n in items)
        return f'<h2>Sources</h2><ul class="ll">{lis}</ul>'

    def money_links():
        return ('<p>Shopping for gear? Check today\'s <a href="../discount-codes.html">pickleball discount codes</a> '
                'and the <a href="../deals.html">paddle deals</a> before you pay full price.</p>')

    def more(current):
        links = "".join(f'<li><a href="../{fn}">{e(title)}</a></li>' for fn, title in GUIDES if fn != current)
        links += '<li><a href="../price-index.html">Paddle price index</a></li><li><a href="../tournaments.html">Pro events</a></li><li><a href="../events/opendoor-pickleball-world-championships.html">PPA Worlds 2026 guide</a></li><li><a href="../events/mlp-nations-cup-2026.html">MLP Nations Cup 2026: how to watch</a></li><li><a href="../events/usa-pickleball-nationals-2026.html">USA Pickleball Nationals 2026: schedule and how to watch</a></li><li><a href="../creators/ryan-morneau.html">Ryan Morneau spotlight</a></li>'
        return f'<h2>Keep going</h2><ul class="ll">{links}</ul>'

    def embed(vid, title, short=True):
        klass = "vid short" if short else "vid"
        return (f'<div class="card"><div class="{klass}"><iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/{e(vid)}" '
                f'title="{e(title)}" allowfullscreen></iframe></div><h3><a href="https://www.youtube.com/watch?v={e(vid)}" '
                f'target="_blank" rel="noopener">{e(title)}</a></h3></div>')

    usd = [p for p in PP if p["currency"] == "USD"]
    u100 = sorted([p for p in usd if cur(p) <= 100], key=cur)
    near = sorted([p for p in usd if 100 < cur(p) <= 150], key=cur)
    priced = sorted(usd, key=cur)
    weighted = [(min(weights(p)), max(weights(p)), p) for p in PP if weights(p)]
    light = min(weighted, key=lambda t: (t[0], t[2]["brand"], t[2]["model"]))
    heavy = max(weighted, key=lambda t: (t[1], t[2]["brand"], t[2]["model"]))
    heavy_ties = [t for t in weighted if t[1] == heavy[1]]

    halo, luxx, perseus, bantam = P("SLK HALO Power"), P("LUXX Control Air (InfiniGrit)"), P("Perseus Pro V"), P("Bantam TKO-C")
    boom = P("LABS Project Boomstik")

    # ----- spotlight -----
    clips = "".join(embed(vid, title) for vid, title, _d in VIDEOS)
    social = (f'<a class="btn sm" href="{YT}" target="_blank" rel="noopener">YouTube</a>'
              f'<a class="btn sm" href="{IG}" target="_blank" rel="noopener">Instagram</a>'
              f'<a class="btn sm" href="{TT}" target="_blank" rel="noopener">TikTok</a>'
              f'<a class="btn sm" href="{FB}" target="_blank" rel="noopener">Facebook</a>')
    spot = f'''<h1>Ryan Morneau</h1>
<p class="meta">Pickleball Breakdowns · match breakdowns and strategy tips</p>
<p>Pickleball Breakdowns is Ryan Morneau's channel. On the channel he says he watches how the best players in the world make decisions, then breaks that down so you can use it in your next match. In his own channel bio, he calls himself the No. 1 collegiate singles player in the country when he graduated from James Madison University, and says he won a college national title along the way. <a href="{JMU}" target="_blank" rel="noopener">James Madison University</a> reported that he was the No. 1-ranked collegiate pickleball player in the United States, held that ranking for more than a year, and became the first collegiate singles national champion.</p>
<p>The clips below are six of his latest uploads from the channel's public feed on October 16, 2026. A post from that feed titled "Test V44" is not included. The videos are his. We embed them here and link each one back to YouTube.</p>
<div class="socials">{social}</div>
<div class="vgrid">{clips}</div>
<p class="note">Credit: Ryan Morneau, Pickleball Breakdowns. <a href="{YT}" target="_blank" rel="noopener">youtube.com/@pickleball_breakdowns</a></p>
<h2>Use this with the guides</h2>
<ul class="ll">
<li><a href="../guides/how-to-dink.html">How to dink</a> — his September 29, 2026 clip "The Secret to Never Missing Dinks" is embedded there.</li>
<li><a href="../guides/pickleball-rules-for-beginners.html">Pickleball rules for beginners</a></li>
<li><a href="../guides/how-to-choose-a-paddle.html">How to choose a paddle</a></li>
<li><a href="../guides/paddle-weight-and-core.html">Paddle weight and core</a></li>
</ul>'''
    videos_ld = [{
        "@type": "VideoObject", "name": title,
        "url": f"https://www.youtube.com/watch?v={vid}",
        "embedUrl": f"https://www.youtube-nocookie.com/embed/{vid}",
        "thumbnailUrl": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg",
        "uploadDate": date,
        "creator": {"@type": "Person", "name": "Ryan Morneau", "url": YT},
    } for vid, title, date in VIDEOS]
    person = {"@type": "Person", "name": "Ryan Morneau", "url": YT,
              "sameAs": [YT, IG, TT, FB],
              "alumniOf": {"@type": "CollegeOrUniversity", "name": "James Madison University", "url": JMU}}
    page("creators/ryan-morneau.html", "Ryan Morneau, Pickleball Breakdowns", spot,
         "Ryan Morneau's Pickleball Breakdowns channel: match breakdowns and strategy tips, with six of his latest YouTube clips embedded.",
         fresh={"videos": VIDEOS, "links": [YT, IG, TT, FB, JMU]},
         schema=[person, *videos_ld])

    # ----- how to choose -----
    lo, hi = priced[0], priced[-1]
    choose_faq = [
        # Dec 16, 2026 intent pass: approved target "how much should I spend on a pickleball paddle" (targets.md).
        # Prices come from the same lo/hi maker prices the budget section above already shows.
        ("How much should I spend on a pickleball paddle?",
         f"It depends on how often you play, and a higher price does not guarantee a better fit. At our latest check, the USD maker prices in our database ran from {money(lo, cur(lo))} for the {lo['brand']} {lo['model']} to {money(hi, cur(hi))} for the {hi['brand']} {hi['model']}. If you want to stay at $100 or less, our under-$100 guide lists only paddles whose current maker price is actually at or under $100. Then compare shape, core thickness and weight before you buy."),
        ("What should a beginner decide first?",
         "Start with budget, then shape, then core thickness, then weight. Those are the fields the makers publish on the paddles in our database."),
        ("Does DropThePickle rank the best paddle?",
         "No. These pages filter published specs and the latest checked maker prices. They are not a playtest and not a rating."),
        ("Where are the prices from?",
         "Each price is the maker's own price from our latest check of the maker page, in the currency on that maker's page. We do not invent a street price."),
    ]
    faq_html, faq_ld = faq(choose_faq)
    choose = f'''<h1>How to choose a pickleball paddle</h1>
<p class="meta">A beginner and intermediate walkthrough using the specs and maker prices already in our database. Not a ranking.</p>
<p>You do not need a pro's paddle to start. You do need to know which published number you are buying. Work through budget, shape, core, and weight, then open the paddle page and read the maker's specs.</p>
<h2>1. Set a budget</h2>
<p>In our database the lowest USD maker price at our latest check is {money(lo, cur(lo))} for the {alink(lo)}, and the highest is {money(hi, cur(hi))} for the {alink(hi)}. Six Zero models are listed in AUD, so they are not in that dollar range. The <a href="../price-index.html">price index</a> tracks every recorded maker price. If you want to stay at $100, use the <a href="best-paddles-under-100.html">under-$100 guide</a>, which only includes paddles whose current maker price is actually at or under $100.</p>
<h2>2. Pick a shape</h2>
<p>An elongated face is longer and usually narrower. On our spec pages we describe that as extra reach, with less room on the sides when you miss the middle. A wider face, including shapes makers call Max, Widebody, or Hybrid, gives more side-to-side area. The <a href="../best-elongated-paddles.html">elongated filter</a> lists every paddle whose shape field includes elongated. For the full trade-off, see <a href="elongated-vs-standard-paddle.html">elongated vs standard paddles</a>. Two real examples: the {alink(perseus)} is listed as elongated, and the {alink(halo)} is listed as Max or XL.</p>
<h2>3. Pick a core thickness</h2>
<p>Core thickness is the millimetre number in the core field, such as 13mm, 14mm, 16mm, or 19mm. Thicker cores are generally described as softer. Thinner cores are generally described as crisper. That is a description of the spec, not a test result from us. The <a href="paddle-weight-and-core.html">weight and core guide</a> shows which thicknesses our paddles actually publish, with a link to each example.</p>
<h2>4. Check the weight</h2>
<p>Makers that publish a weight in our files land between {light[0]:.1f} oz ({alink(light[2])}) and {heavy[1]:.1f} oz ({alink(heavy[2])}{", maker price in AUD" if heavy[2]["currency"] != "USD" else ""}). Lighter published weights are easier to swing at the kitchen. Heavier published weights put more mass behind the ball and can feel slower in a fast exchange. Some makers leave weight blank. If it is blank on the paddle page, we do not guess it.</p>
<h2>5. Read one spec page before you buy</h2>
<p>Open the <a href="../paddles.html">paddle database</a> or <a href="../compare.html">compare two paddles</a> from the same brand. Each paddle page repeats the maker's core, shape, weight, and latest checked price, and links to the maker's product page. Before you buy, measure your hand with our <a href="pickleball-grip-size.html">grip size guide</a>. Playing sanctioned tournaments? Check the model on the official list first: see <a href="usap-approved-paddles.html">USA Pickleball approved paddles</a>.</p>
<div class="saverow"><a href="../best-pickleball-paddles.html">📋 Best pickleball paddles 2026 by category</a></div>
{faq_html}
{more("guides/how-to-choose-a-paddle.html")}'''
    page("guides/how-to-choose-a-paddle.html", "How to choose a pickleball paddle", choose,
         "How to choose a pickleball paddle: how much to spend, then published shape, core, weight and maker price. Not a scored ranking.",
         fresh={"low": [lo["brand"], lo["model"], cur(lo)], "high": [hi["brand"], hi["model"], cur(hi)],
                "weight": [light[0], heavy[1]], "faq": choose_faq},
         schema=[faq_ld])

    # ----- under $100 -----
    def verified(p):
        h = ph(p)
        # status "ok" = the latest check succeeded. If a later check failed or was skipped, track_prices.py keeps the
        # last good price with its original checked date; older data may instead carry status "failed: ..." on that
        # kept price. Either way the stored price is a real earlier maker check, shown with its own checked date.
        st = str(h.get("status") or "")
        kept = st.startswith(("failed:", "skipped:")) or str(h.get("last_check") or "").startswith(("failed:", "skipped:"))
        return (p["currency"] == "USD" and (st == "ok" or kept) and h.get("available") is True
                and isinstance(h.get("current"), (int, float)) and bool(h.get("checked")))
    ok_under = sorted([p for p in PP if verified(p) and ph(p)["current"] < 100], key=lambda p: (ph(p)["current"], p["brand"], p["model"]))
    ok_near = sorted([p for p in PP if verified(p) and 100 <= ph(p)["current"] <= 150], key=lambda p: (ph(p)["current"], p["brand"], p["model"]))
    aud = [p for p in PP if p["currency"] != "USD"]
    unverified = [p for p in PP if p["currency"] == "USD" and not verified(p)]

    def row(p):
        h = ph(p)
        spec = " · ".join(x for x in [p.get("core"), p.get("shape"), p.get("weight")] if x) or "not published by the maker"
        sale = f' (maker compare-at {money(p, h["compare_at"])})' if h.get("sale") and h.get("compare_at") else ""
        return f'<tr><th scope="row">{alink(p)}</th><td>{money(p, h["current"])}{e(sale)}</td><td>{e(fmt(h["checked"]))}</td><td>{e(spec)}</td></tr>'

    def table(rows):
        return ('<div class="tbl"><table><thead><tr><th>Paddle</th><th>Maker price</th><th>Price checked</th><th>Published specs</th></tr></thead><tbody>'
                + "".join(row(p) for p in rows) + '</tbody></table></div>')

    if ok_under:
        under_table = table(ok_under)
        under_lead = f"{len(ok_under)} paddle{'s' if len(ok_under) != 1 else ''} in our database {'have' if len(ok_under) != 1 else 'has'} a verified current maker price under $100."
    else:
        under_table = "<p><b>None right now.</b> No paddle in our database has a verified current maker price under $100.</p>"
        under_lead = "No paddle in our database has a verified current maker price under $100 right now."
    near_table = table(ok_near) if ok_near else "<p>None.</p>"
    at100 = [p for p in ok_near if ph(p)["current"] == 100]
    at100_txt = "".join(f" The {p['brand']} {p['model']} is exactly {money(p, 100)}, which is not under $100, so it is excluded." for p in at100)
    excl = [f"{p['brand']} {p['model']}: exactly {money(p, 100)} at the last check, not under $100." for p in at100]
    if aud:
        excl.append(f"{len(aud)} Six Zero paddle{'s are' if len(aud) != 1 else ' is'} priced in AUD on the maker's site. We do not convert currencies, so {'they are' if len(aud) != 1 else 'it is'} left out.")
    if unverified:
        excl.append(f"{len(unverified)} USD paddle{'s' if len(unverified) != 1 else ''} had no successful, in-stock price check, so {'they are' if len(unverified) != 1 else 'it is'} left out.")
    names = ", ".join(f"{p['brand']} {p['model']}" for p in ok_under)
    checked_dates = sorted({ph(p)["checked"] for p in PP if verified(p)})
    last_check = fmt(checked_dates[-1]) if checked_dates else "not recorded"
    cheapest = ok_under[0] if ok_under else None
    cheapest_txt = (
        f"At our latest check, the lowest verified maker price under $100 is {money(cheapest, ph(cheapest)['current'])} "
        f"for the {cheapest['brand']} {cheapest['model']} (checked {fmt(ph(cheapest)['checked'])})."
        if cheapest else
        "None right now. See the $100 to $150 table for the closest verified prices."
    )
    u100_faq = [
        ("Which pickleball paddles are under $100?",
         under_lead + (f" They are: {names}." if ok_under else " The cheapest verified prices in our file are $100 or more, and they are shown in a separate table.")),
        ("What is the cheapest paddle under $100 on this page?",
         cheapest_txt),
        ("Where do these prices come from?",
         f"Each price is the maker's own price from our latest check of the maker page, saved with the date it was checked. The latest check date on this page is {last_check}. We do not invent street or coupon prices."),
        ("Why is a $100.00 paddle not on the list?",
         "This list only includes paddles priced under $100. A paddle at exactly $100.00 does not meet that rule, so it is shown in the $100 to $150 table instead."),
        ("Is this a ranking of the best paddles?",
         "No. Here, best means the paddle passed the price rule. We do not playtest or score power, control, or spin."),
        ("Are under-$100 paddles good for beginners?",
         "A low price does not automatically mean a beginner paddle. Use this page for the budget filter, then check published shape and weight on how to choose a paddle and the beginners paddles filter."),
    ]
    faq_html, faq_ld = faq(u100_faq)
    _OWN = __import__("own_codes").own_codes(__import__("json").load(open(__import__("pathlib").Path(__file__).with_name("config.json"))))
    _voc = _OWN.get("Volair")
    vol_under = [p for p in ok_under if p["brand"] == "Volair"]

    def vrow(p):
        h = ph(p)
        ex = " Volair doesn't tag this paddle as included in its discounts, so the code may not apply. Check the total before you pay." if p.get("code_excluded") else ""
        spec = ", ".join(x for x in [p.get("shape"), p.get("core"), p.get("face")] if x)
        return (f'<li><b>{alink(p)}</b>: {money(p, h["current"])} on volair.com (checked {e(fmt(h["checked"]))}). {e(spec)}.{e(ex)} '
                f'<a href="{e(p["buy_url"])}" rel="sponsored noopener" target="_blank">Shop at Volair →</a></li>')
    vol_html = ""
    if vol_under and _voc:
        vol_html = (f'<h2>Volair paddles under $100 with code {e(_voc["code"])}</h2>'
                    f'<p>{"Every paddle" if len(vol_under) == len(ok_under) else f"{len(vol_under)} of the {len(ok_under)} paddles"} that passed our under-$100 rule {"is a Volair" if len(vol_under) == len(ok_under) else "are Volairs"}. Our code <b>{e(_voc["code"])}</b> takes {e(_voc["discount"])} at checkout on volair.com. '
                    f'Volair doesn\'t publish whether the code stacks with sale prices, so check your cart total. {e(__import__("own_codes").earn_line(_voc))}</p>'
                    f'<ul class="vol">{"".join(vrow(p) for p in vol_under)}</ul>'
                    f'<p class="meta">Full code details: <a href="../discount-codes/volair.html">Volair promo code</a> · <a href="best-volair-paddles.html">Best Volair paddle by player type</a></p>')
    u100_faq += [
        ("Is there a discount code for paddles under $100?",
         (f"Yes for Volair: our code {_voc['code']} takes {_voc['discount']} at checkout on volair.com. " if _voc else "") + "Some paddles may be excluded from discounts (including some sale models). Every code we track is on our discount codes page."),
        ("Are there holiday sales on paddles under $100?",
         "Maybe, if a brand publishes one. We only list a holiday sale once the brand publishes it. Our holiday deals page tracks the December paddle sales brands have published, and our price tracker shows if a recorded price really dropped. Every price on this page shows the date it was checked."),
    ]
    faq_html, faq_ld = faq(u100_faq)
    # SERP polish (approved P1): at-a-glance criteria, buyer FAQs, internal links.
    # Keep Web Dev's short title stem; build.py appends " · DropThePickle". Prices stay
    # data-driven from price_history checks — no invented scores or codes.
    under = f'''<h1>Best Pickleball Paddles Under $100 (2026)</h1>
<p class="meta">Verified maker prices from our own paddle file (latest check {e(last_check)}). Not a playtest and not a ranking. Built for the 2026 shopping season.</p>
{__import__("own_codes").volair_link(__import__("own_codes").own_codes(__import__("json").load(open(__import__("pathlib").Path(__file__).with_name("config.json")))), "Shopping Volair?")}
<p>{under_lead} The rule is strict: the paddle needs a successful, in-stock price check on the maker's own page, in US dollars, and the current price must be below $100. Every price on this page shows the date it was checked.</p>
<h2>How this under-$100 list works</h2>
<ul>
<li><b>Strict under-$100 rule:</b> current maker price must be below $100 (a paddle at exactly $100.00 goes in the near table).</li>
<li><b>Verified only:</b> USD, in stock, with a check date on the maker's own page. We do not invent street or coupon prices.</li>
<li><b>"Best" means the filter:</b> we do not playtest or score power, control, or spin.</li>
<li><b>Near $100:</b> verified prices from $100 to $150 sit in a separate table so you can see the next step up.</li>
<li><b>Codes:</b> when a Volair under-$100 paddle is eligible, our code applies at checkout; some models are excluded. Full list on <a href="/discount-codes">discount codes</a>.</li>
</ul>
<h2>Under $100 right now (verified maker prices)</h2>
{under_table}
{vol_html}
<h2>Near $100: verified prices $100 to $150</h2>
<p>These paddles cost $100 or more, so they are <b>not</b> under-$100 picks. They are here so you can see where the cheapest verified prices actually sit.{e(at100_txt)}</p>
{near_table}
<h2>What we left out</h2>
<ul>{"".join(f"<li>{e(x)}</li>" for x in excl) or "<li>Nothing else.</li>"}</ul>
<p>Our database is a short list of major-brand models with specs copied from the maker. It is not a catalog of every budget paddle on the market. See every recorded price on the <a href="../price-index.html">price index</a>. New to buying? Start with <a href="how-to-choose-a-paddle.html">how to choose a paddle</a> or the <a href="../best-paddles-for-beginners.html">best paddles for beginners</a> filter.</p>
<p class="meta">Shopping now? <a href="/discount-codes"><b>Discount codes →</b></a> · <a href="../discount-codes/volair.html"><b>Volair code →</b></a> · <a href="../deals.html"><b>Paddle deals →</b></a> · <a href="pickleball-gift-guide-2026.html"><b>Gift guide 2026 →</b></a> · <a href="../deals/holiday-pickleball-deals-2026.html"><b>Holiday deals 2026 →</b></a> · <a href="../best-paddles-for-beginners.html">Beginners paddles</a> · <a href="pickleball-paddles-under-30.html">Paddles under $30</a></p>
<div class="saverow"><a href="../best-pickleball-paddles.html">📋 Best pickleball paddles 2026: one pick per category</a></div>
{money_links()}
{faq_html}
{sources([(f"{p['brand']} {p['model']} (maker product page)", p["source_url"], f"price checked {fmt(ph(p)['checked'])}") for p in ok_under + ok_near])}
{more("guides/best-paddles-under-100.html")}'''
    def item_list_u100(ps, name):
        # Product/ItemList ported from the dropped /best-paddles-under-100 spec-filter page, using this guide's lists.
        if not ps:
            return None
        import urls
        base = __import__("json").load(open(__import__("pathlib").Path(__file__).with_name("config.json")))["BASE_URL"]
        els = []
        for i, p in enumerate(ps, 1):
            h = ph(p)
            offer = {"@type": "Offer", "url": p["buy_url"], "priceCurrency": p["currency"], "price": f"{h['current']:.2f}",
                     "itemCondition": "https://schema.org/NewCondition"}
            if h.get("available") is True:
                offer["availability"] = "https://schema.org/InStock"
            elif h.get("available") is False:
                offer["availability"] = "https://schema.org/OutOfStock"
            node = {"@type": "Product", "name": f'{p["brand"]} {p["model"]}', "brand": {"@type": "Brand", "name": p["brand"]},
                    "category": "Pickleball paddle", "url": urls.canon(base, slug(p)), "offers": offer}
            if h.get("image"):
                node["image"] = h["image"]
            els.append({"@type": "ListItem", "position": i, "name": node["name"], "url": node["url"], "item": node})
        return {"@type": "ItemList", "name": name, "numberOfItems": len(ps), "itemListElement": els}
    u100_lists = [x for x in (item_list_u100(ok_under, "Under $100 (verified)"),
                              item_list_u100(ok_near, "Closest verified prices, $100 to $150")) if x]
    page("guides/best-paddles-under-100.html", "Best Pickleball Paddles Under $100 (2026)", under,
         "Best pickleball paddles under $100 with verified maker prices, our Volair code DROPTHEPICKLE where it applies, and the closest $100–$150 picks. Strict under-$100 filter. No playtest scores.",
         fresh={"under": [(p["brand"], p["model"], ph(p)["current"]) for p in ok_under],  # no daily "checked" stamp
                "near": [(p["brand"], p["model"], ph(p)["current"]) for p in ok_near], "faq": u100_faq},
         schema=[faq_ld, *u100_lists], raw_title=True)

    # ----- rules -----
    # Beginner hub (SEO target approved 2026-11-05): keep the short rec-game reading, strengthen
    # title/meta, add an at-a-glance + next-steps hub to cheat sheet / drills / court / dink.
    # Facts stay paraphrases of the USA Pickleball Official Rulebook; no invented rule numbers.
    rules_faq = [
        ("Who can score a point?",
         "In standard scoring, a point is scored by serving the ball and winning the rally. If the receiving side wins the rally, it does not get a point. Rally scoring, where either side can score, is a separate option in the rulebook."),
        ("What is the kitchen?",
         "The non-volley zone, called the kitchen, is the 7-foot area on each side of the net. You may not volley the ball while you, or anything you are wearing or carrying, are touching that zone, including its lines. Your momentum after a volley counts too."),
        ("What is the two-bounce rule?",
         "The receiver must let the serve bounce, and the serving side must let the return bounce. After those two bounces, either side may volley or play a groundstroke. Hitting the ball before the required bounce is a fault."),
        ("How do you call the score in doubles?",
         "Call three numbers: serving team's score, receiving team's score, then the server number (1 or 2). A doubles game starts at zero-zero-two, because the first server of the game is treated as the second server. In singles, call only two numbers: server's score, then receiver's score."),
        ("What happens if the serve clips the net?",
         "Under the USA Pickleball rulebook, the serve must clear the kitchen and land in the correct service court, with or without touching the net. A serve that lands in the kitchen is a fault. A pro tour can publish its own deviations, so check that event's sheet before you play it."),
    ]
    faq_html, faq_ld = faq(rules_faq)
    rules = f'''<h1>Pickleball rules for beginners: court, serve, kitchen and scoring (2026)</h1>
<p class="meta">A short reading of the 2026 USA Pickleball Official Rulebook, in our words. The rulebook wins if we ever disagree. No named reviewer; send corrections from the <a href="../about.html">about page</a>.</p>
<p>The official text is the <a href="{RULES}" target="_blank" rel="noopener">USA Pickleball Official Rulebook</a> (PDF). The <a href="{RULES_SUM}" target="_blank" rel="noopener">basic rules summary</a> is the short version of the same organization. This page is the handful of rules that decide a rec game. For a one-page quick reference, use the <a href="pickleball-rules-cheat-sheet-2026.html">2026 rules cheat sheet</a>.</p>
<h2>At a glance</h2>
<ul>
<li><b>Court:</b> 20 by 44 feet for singles and doubles; kitchen 7 feet deep; net 36 inches at the sidelines and 34 at the center.</li>
<li><b>Serve:</b> diagonal into the opposite service court; must clear the kitchen; legal volley serve or drop serve.</li>
<li><b>Two-bounce rule:</b> the serve and the return must each bounce before anyone can volley.</li>
<li><b>Kitchen:</b> you may stand in it; you may not volley while touching it, including its lines.</li>
<li><b>Scoring:</b> in standard scoring, only the serving side scores; a typical game is to 11, win by 2.</li>
</ul>
<h2>The court and the net</h2>
<p>A standard court is 20 feet wide and 44 feet long for singles and doubles. The net is 36 inches high at the sidelines and 34 inches high at the center. Each end has a non-volley zone 7 feet deep. All lines that bound that zone are part of the zone. Full measurements, space needed and layout tips: <a href="pickleball-court-dimensions.html">pickleball court dimensions</a>.</p>
<h2>The serve</h2>
<p>You serve diagonally into the opposite service court. The ball has to clear the kitchen and land in the correct box. On a volley serve, the paddle has to be moving upward, the paddle head must not be above your wrist, and the ball must not be above your waist when you hit it. A drop serve is the other legal motion: you drop the ball and hit it after it bounces, without propelling the ball on the way down. In singles, you start on the right when your score is even, and on the left when it is odd. Full serve rules, technique and targets: <a href="how-to-serve-in-pickleball.html">how to serve in pickleball</a>. Solo practice for this: <a href="pickleball-drills.html">Serving From a Basket</a> in our drills guide.</p>
<h2>Two bounces, then anything</h2>
<p>The receiver has to let the serve bounce. The serving side then has to let that return bounce. After those two bounces, either side may volley or play a groundstroke. Hitting the ball before the required bounce is a fault. Letting the ball bounce twice on your side is a fault. Where to stand and aim when you receive: <a href="pickleball-return-of-serve.html">pickleball return of serve</a>.</p>
<h2>The kitchen</h2>
<p>You can stand in the kitchen. You cannot hit a volley while touching it. If you volley from behind the line and your momentum carries you, your paddle, or your hat into the zone, that is still a fault, even if the ball is already dead. A ball that lands on a line is in, except a serve that lands on the kitchen line, which is short. Full NVZ faults walk-through: <a href="pickleball-kitchen-rules.html">pickleball kitchen rules</a>. The <a href="how-to-dink.html">dink guide</a> is the soft shot people hit into this zone once the two bounces are done.</p>
<h2>Scoring</h2>
<p>Standard scoring gives a point only to the serving side, and only if that side wins the rally. A typical game in the rulebook's introduction is the first to 11, with a lead of at least 2. Tournament sections also list games to 15 or 21, still win by two. Call two numbers in singles: server's score, then receiver's score. The game starts at zero-zero. Call three numbers in doubles: serving team's score, receiving team's score, then the server number. A doubles game starts at zero-zero-two, because the first server of the game is treated as the second server. When in doubt, ask before the serve. The rulebook says a player may ask who the correct server or receiver is before the ball is hit. Rally scoring and other 2026 updates are summarized on the <a href="pickleball-rules-cheat-sheet-2026.html">2026 rules cheat sheet</a>. Step-by-step doubles and singles examples: <a href="how-to-keep-score-in-pickleball.html">how to keep score in pickleball</a>.</p>
<h2>What to practice next</h2>
<ul>
<li><a href="pickleball-rules-cheat-sheet-2026.html">2026 rules cheat sheet</a> — one-page quick reference, including confirmed 2026 changes.</li>
<li><a href="pickleball-kitchen-rules.html">Pickleball kitchen rules</a> — NVZ faults, paddle-touch, momentum and the kitchen line.</li>
<li><a href="how-to-keep-score-in-pickleball.html">How to keep score in pickleball</a> — the three-number doubles call, 0-0-2, singles and rally scoring.</li>
<li><a href="pickleball-stacking.html">How to stack in pickleball</a> — legal doubles positioning on the serve and return.</li>
<li><a href="pickleball-drills.html">Pickleball drills</a> — USA Pickleball's four beginner drills, plus partner and solo wall work.</li>
<li><a href="pickleball-court-dimensions.html">Pickleball court dimensions</a> — court size, kitchen depth, net height and layout tolerances.</li>
<li><a href="how-to-dink.html">How to dink</a> — the soft kitchen shot after the two bounces.</li>
<li><a href="pickleball-etiquette.html">Pickleball etiquette</a> — paddle lines, line calls and court manners for your first open play.</li>
<li><a href="how-to-choose-a-paddle.html">How to choose a paddle</a> — specs from our database once the rules make sense. Or browse <a href="../best-paddles-for-beginners.html">best paddles for beginners</a>.</li>
</ul>
<p>Ready to clean up early court habits? Read <a href="beginner-pickleball-mistakes.html">common beginner pickleball mistakes and how to fix them</a>. Want the calendar after that? See <a href="../tournaments.html">which pro events are upcoming</a>.</p>
{money_links()}
{faq_html}
{more("guides/pickleball-rules-for-beginners.html")}'''
    page("guides/pickleball-rules-for-beginners.html", "Pickleball Rules for Beginners: Serve, Kitchen and Scoring (2026)", rules,
         "Pickleball rules for beginners from the 2026 USA Pickleball rulebook: court, serve, two-bounce rule, kitchen, and how scoring works. Not a substitute for the official book.",
         fresh={"source": RULES, "faq": rules_faq, "reviewer": "none named"},
         schema=[faq_ld])

    # ----- dink -----
    # SERP polish (approved P2, 2026-11-05): stronger title/meta for "how to dink in
    # pickleball", snippet-friendly at-a-glance, FAQs from facts already on this page,
    # kitchen-rules + beginners + drills links. Retain video embed and drill cross-links.
    vid, vtitle, vdate = DINK_VIDEO
    dink_faq = [
        ("What is a dink?",
         "A dink is a soft shot that drops into the opponent's non-volley zone. It is not a winner. It keeps the rally going until someone gives you a ball you can attack."),
        ("Can I step into the kitchen to dink?",
         "Yes, if the ball bounces first. The kitchen fault is for a volley, not for standing there. If you swing before the bounce, or your momentum from a volley carries you in, it is a fault."),
        ("Where should a beginner aim a dink?",
         "Crosscourt. The kitchen is 20 feet wide and 7 feet deep, so the diagonal gives you a longer landing area than a straight-ahead dink."),
        ("Why do my dinks float or pop up?",
         "Two habits on this page cause that: a big backswing (it turns a dink into a pop-up) and standing up as you hit (the usual way a dink floats). Keep the swing short and stay down."),
        ("When should I dink in a point?",
         "After the serve and the return have bounced. Most intermediate points are then decided at the kitchen, and a dink is the soft ball that lands in the opponent's kitchen so they cannot attack it."),
    ]
    faq_html, faq_ld = faq(dink_faq)
    dink = f'''<h1>How to dink in pickleball: soft kitchen shot, technique and drills</h1>
<p class="meta">How to dink in pickleball after the two-bounce rule: short-swing technique, crosscourt aim, kitchen/NVZ fault to avoid, a Ryan Morneau clip, and drills. Not a certified coaching lesson and not a claim about what wins matches.</p>
<h2>Dink at a glance</h2>
<ul>
<li><b>What it is:</b> a soft, unhurried shot that lands in the opponent's kitchen (non-volley zone) so they cannot attack it.</li>
<li><b>When:</b> after the serve and the return have bounced. Then most intermediate points are decided at the kitchen.</li>
<li><b>Motion:</b> paddle in front, short swing, meet the ball out front, aim crosscourt when you can, stay down.</li>
<li><b>Kitchen / NVZ:</b> you may step in after a bounce; volleying while touching the zone (or letting volley momentum carry you in) is a fault.</li>
<li><b>Practice:</b> watch the clip below, then run the Down the Link Dink Game in our drills guide.</li>
</ul>
<p>After the serve and the return have bounced, most intermediate points are decided at the kitchen. A dink is the unhurried ball that lands in the opponent's kitchen so they cannot attack it. The <a href="pickleball-rules-for-beginners.html">rules for beginners</a> guide covers why you cannot volley that ball if you are touching the zone; the full NVZ walk-through is <a href="pickleball-kitchen-rules.html">pickleball kitchen rules</a>. The kitchen is 7 feet deep and 20 feet wide; see <a href="pickleball-court-dimensions.html">pickleball court dimensions</a> for the full layout.</p>
<h2>The motion</h2>
<ul>
<li>Hold the paddle in front of you, not beside your hip. Meet the ball out in front of your body.</li>
<li>Use a short swing. Lift the ball just over the net. A big backswing turns a dink into a pop-up.</li>
<li>Aim crosscourt when you can. You have more court on the diagonal than straight ahead.</li>
<li>If the ball is dropping at your feet, let it bounce and then lift it. Reaching in and taking it out of the air is the kitchen fault.</li>
<li>Stay down. Standing up as you hit is the usual way a dink floats.</li>
</ul>
<h2>What to watch</h2>
<p>Ryan Morneau posted "{e(vtitle)}" on his Pickleball Breakdowns channel on {fmt(vdate)}. It is his clip, embedded here so you can watch the idea from a player who breaks down pro points. More of his recent clips are on the <a href="../creators/ryan-morneau.html">spotlight page</a>.</p>
{embed(vid, vtitle)}
<p>To build the habit, run the dink drills in our <a href="pickleball-drills.html">pickleball drills guide</a>, starting with the Down the Link Dink Game. When the other team speeds the ball up, the soft answer is a <a href="pickleball-reset.html">reset shot</a>, the same touch under more pressure. If your dinks keep floating high, see <a href="how-to-stop-popping-up-pickleball.html">how to stop popping up the ball</a> for four targeted drills.</p>
<h2>The paddle is the smaller part</h2>
<p>A published light weight is easier to reset in a fast exchange. In our file the lightest listed number is {light[0]:.1f} oz, on the {alink(light[2])}. That is a spec, not a promise that the paddle dinks better. Read <a href="paddle-weight-and-core.html">weight and core</a> before you buy a new face to fix a swing.</p>
{faq_html}
{more("guides/how-to-dink.html")}'''
    page("guides/how-to-dink.html", "How to Dink in Pickleball: Soft Kitchen Shot, Technique and Drills", dink,
         "How to dink in pickleball: the soft kitchen shot after the two-bounce rule, short-swing technique, common pop-up mistakes, kitchen/NVZ fault, plus a Ryan Morneau clip and drills.",
         fresh={"video": DINK_VIDEO, "light": [light[2]["brand"], light[2]["model"], light[0]], "faq": dink_faq},
         schema=[faq_ld, {"@type": "VideoObject", "name": vtitle, "uploadDate": vdate,
                          "url": f"https://www.youtube.com/watch?v={vid}",
                          "embedUrl": f"https://www.youtube-nocookie.com/embed/{vid}",
                          "thumbnailUrl": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg",
                          "creator": {"@type": "Person", "name": "Ryan Morneau", "url": YT}}])

    # ----- weight and core -----
    thick = {}
    for p in PP:
        for mm in cores(p):
            thick.setdefault(mm, []).append(p)
    thick_bits = []
    for mm in sorted(thick):
        sample = sorted(thick[mm], key=lambda p: (p["brand"].lower(), p["model"].lower()))[0]
        n = len(thick[mm])
        thick_bits.append(f'<li>{mm:g} mm, for example the {alink(sample)}. {n} paddle{"s" if n != 1 else ""} in the file {"list" if n != 1 else "lists"} this thickness.</li>')
    def heavy_label(t):
        aud = ", maker price in AUD" if t[2]["currency"] != "USD" else ""
        return alink(t[2]) + f" (up to {t[1]:.1f} oz{aud})"
    heavy_names = " and ".join(heavy_label(t) for t in sorted(heavy_ties, key=lambda t: (t[2]["brand"], t[2]["model"])))
    wt_faq = [
        ("What weights are actually published?",
         f"Among paddles that publish a weight, the lowest number in our file is {light[0]:.1f} oz and the highest is {heavy[1]:.1f} oz. If a maker leaves weight blank, the paddle page says so. We do not fill it in."),
        ("Is 16mm the control core?",
         "We do not rank cores. A 16mm or thicker option is generally described as softer than a thinner core in the same family. The paddle page tells you which thicknesses that model lists."),
        ("Should I add lead tape?",
         "The USA Pickleball rulebook allows weighted tape inside the stated limits. We do not tell you how much to add. Change one thing at a time and write down the published stock weight first."),
    ]
    faq_html, faq_ld = faq(wt_faq)
    weight = f'''<h1>Paddle weight and core, explained</h1>
<p class="meta">What the ounce and millimetre numbers on a spec page mean, using only paddles in our database.</p>
<p>Two numbers do most of the work when you compare paddles on this site: weight in ounces, and core thickness in millimetres. Both come from the maker's page. A blank field means the maker did not state it clearly when we copied the spec.</p>
<h2>Weight</h2>
<p>The lowest published weight in our file is {light[0]:.1f} oz, on the {alink(light[2])} ({e(light[2]["weight"])}). The high end of a published range reaches {heavy[1]:.1f} oz on {heavy_names}. A lighter paddle is easier to move at the kitchen. A heavier paddle carries more mass into the ball and can feel slower when the rally gets fast. Those are the usual descriptions of the number, not a lab test we ran.</p>
<p>Some listings are a range because the maker sells more than one shape. The {alink(P("SLK ERA Power"))} publishes {e(P("SLK ERA Power")["weight"])}. Read the shape that matches the paddle you are holding.</p>
<h2>Core thickness</h2>
<p>The core is the layer in the middle of the face. Makers list it in millimetres. Thicker cores are generally described as softer and more control-friendly. Thinner cores are generally described as crisper and poppier. A model can list more than one thickness. The {alink(halo)} lists {e(halo["core"])}. The {alink(perseus)} lists {e(perseus["core"])}. The {alink(luxx)} lists {e(luxx["core"])}, the thickest single number in our file. The {alink(bantam)} lists {e(bantam["core"])}.</p>
<ul>{"".join(thick_bits)}</ul>
<p>The <a href="../best-16mm-paddles.html">16mm filter</a> is every paddle whose core field includes 16mm. It is not an ordered list of the softest paddles. Choosing between the two common thicknesses? See <a href="14mm-vs-16mm-pickleball-paddles.html">14mm vs 16mm pickleball paddles</a>.</p>
<h2>What to do with the numbers</h2>
<p>If you mishit on the sides, look at a wider shape before you look at a heavier weight. If the ball feels too lively, look at a thicker published core before you <a href="pickleball-paddle-tuning.html">add lead or tungsten tape</a>. Then open <a href="how-to-choose-a-paddle.html">how to choose a paddle</a> and the <a href="../compare.html">comparison pages</a>, which put two spec sheets side by side. The third number to check is grip circumference: see the <a href="pickleball-grip-size.html">pickleball grip size chart</a>. Two paddles with the same ounces can still swing very differently; see <a href="pickleball-swing-weight.html">pickleball swing weight</a> for what that number means and a chart of maker figures.</p>
{faq_html}
{more("guides/paddle-weight-and-core.html")}'''
    page("guides/paddle-weight-and-core.html", "Paddle weight and core explained", weight,
         "What pickleball paddle weight and core thickness mean, using the ounce and millimetre figures makers publish in our database.",
         fresh={"light": [light[2]["brand"], light[2]["model"], light[2]["weight"]],
                "heavy": [(t[2]["brand"], t[2]["model"], t[2]["weight"]) for t in heavy_ties],
                "cores": sorted(thick), "faq": wt_faq},
         schema=[faq_ld])

    # ----- is my paddle dead -----
    SELKIRK = "https://www.selkirk.com/blogs/paddles-and-product-education/what-is-core-crushing-in-pickleball-everything-you-need-to-know"
    SLABS = "https://www.selkirklabs.com/blogs/news/the-anatomy-of-pickleball-paddle-core-crushing-what-happens-beneath-the-surface"
    PBSCI = "https://pickleballscience.org/thermoformed-paddle-delamination-revisited/"
    DINK_CC = "https://www.thedinkpickleball.com/how-to-check-your-pickleball-paddle-for-core-crushing/"
    USAP_FIELD = "https://usapickleball.org/usap-news/equipment-news/usa-pickleball-and-pickleball-instruments-to-launch-paddle-field-testing-program-at-golden-ticket-events/"
    USAP_EQ = "https://equipment.usapickleball.org/"
    dead_faq = [
        ("What is core crush?",
         "Core crush is when the honeycomb core inside a paddle collapses or breaks down, so the face no longer stays rigid. Selkirk says it can come from a manufacturing problem or from gradual wear after many hard hits."),
        ("How do I test my paddle for core crush at home?",
         "Use three quick checks. Tap the face with a knuckle or a hard plastic handle and listen for a dull thud instead of a crisp, even sound. Drop a ball on different spots and look for spots where it barely bounces. Press firmly with your thumbs in the center and listen for a crackle or crunch. Do not press near the edge guard, where foam can crunch on its own."),
        ("Does a dead paddle hit softer or harder?",
         "It can feel either way. Selkirk describes dead spots and lost power. The Dink says a crushed core can also get a stronger trampoline effect, which can push a paddle out of spec for sanctioned play."),
        ("When should I replace my paddle?",
         "Replace it when the tap, bounce, or crunch test finds a problem in the hitting area, or when you see cracks or face separation. As a rough guide, Selkirk says heavy competitive players often replace paddles every 3 to 6 months and recreational players can often go a year or longer."),
        ("Is core crush covered by warranty?",
         "Sometimes. Coverage depends on the maker's warranty terms. Record a short video of the tap and press tests before you contact the maker."),
    ]
    faq_html, faq_ld = faq(dead_faq)
    dead = f'''<h1>Is my paddle dead? Core crush signs</h1>
<p class="meta">Symptoms, three quick tests, and when to replace a pickleball paddle. Based on maker and USA Pickleball sources, not our own lab.</p>
<p>A paddle that feels "dead" usually has a problem in the core, the honeycomb layer between the two faces. <a href="{SELKIRK}" target="_blank" rel="noopener">Selkirk</a> describes core crushing as the core collapsing so it no longer stays rigid, either from a manufacturing problem or from wear after many hard hits. It is different from delamination, where the face separates from the core, but the two can show similar signs.</p>
<h2>Symptoms</h2>
<ul>
<li><b>Dull sound.</b> Hits sound flat or hollow, especially in the sweet spot.</li>
<li><b>Dead spots.</b> The ball comes off some parts of the face with much less pop than others.</li>
<li><b>Less power or more effort.</b> You swing harder for the same depth.</li>
<li><b>A sudden "hot" feel.</b> <a href="{DINK_CC}" target="_blank" rel="noopener">The Dink</a> reports that a crushed core can also give a stronger trampoline effect, so a paddle can feel livelier as it fails.</li>
<li><b>Visible wear.</b> Cracks near the edge, discoloration, or shiny worn patches, per Selkirk.</li>
</ul>
<h2>How to test it</h2>
<ol>
<li><b>Tap test.</b> Tap across the face with a knuckle or the hard plastic end of a screwdriver handle. <a href="{PBSCI}" target="_blank" rel="noopener">Pickleball Science</a> found that undamaged areas give a high "ping" and damaged areas give a low "thud."</li>
<li><b>Bounce test.</b> Hold the paddle flat and drop a ball on different spots. A spot where the ball barely rebounds is likely a dead zone, per <a href="{SLABS}" target="_blank" rel="noopener">Selkirk LABS</a>.</li>
<li><b>Press test.</b> Press firmly with your thumbs in the center or just above it. A crackle, crunch, or a face that gives inward points to a weakened core. Stay away from the edge guard, where foam can crunch normally.</li>
</ol>
<p>These are field checks, not a lab result. USA Pickleball runs its own <a href="{USAP_FIELD}" target="_blank" rel="noopener">paddle field-testing program at Golden Ticket events</a>, and approved models are listed in the <a href="{USAP_EQ}" target="_blank" rel="noopener">USA Pickleball equipment database</a>. If you play sanctioned events, a worn paddle could fail testing even if the model is approved.</p>
<h2>When to replace it</h2>
<ul>
<li>Any of the three tests finds a problem in the hitting area.</li>
<li>You see cracks, a split edge guard, or the face lifting.</li>
<li>It has been heavy use for a long time. Selkirk's rough guide is every 3 to 6 months for heavy competitive players and a year or longer for recreational players.</li>
</ul>
<p>To make a paddle last longer, Selkirk advises keeping it out of hot cars and off wet courts. Before you buy a new one, read <a href="paddle-weight-and-core.html">paddle weight and core</a>, then compare <a href="best-paddles-under-100.html">paddles under $100</a>.</p>
{money_links()}
{faq_html}
{sources([("Selkirk: What is core crushing in pickleball?", SELKIRK, "manufacturer"),
          ("Selkirk LABS: The anatomy of paddle core crushing", SLABS, "manufacturer"),
          ("USA Pickleball: paddle field-testing program at Golden Ticket events", USAP_FIELD, "governing body"),
          ("USA Pickleball approved equipment database", USAP_EQ, "governing body"),
          ("Pickleball Science: Thermoformed paddle delamination revisited", PBSCI, "independent testing"),
          ("The Dink: How to check your paddle for core crushing", DINK_CC, "")])}
{more("guides/is-my-paddle-dead.html")}'''
    page("guides/is-my-paddle-dead.html", "Is my pickleball paddle dead? Core crush signs and tests", dead,
         "Core crush signs in a pickleball paddle: dull sound, dead spots, the tap, bounce and press tests, and when to replace it. Cited to Selkirk and USA Pickleball.",
         fresh={"faq": dead_faq, "links": [SELKIRK, SLABS, USAP_FIELD, USAP_EQ, PBSCI, DINK_CC]},
         schema=[faq_ld])

    # ----- rules cheat sheet 2027 (URL kept at /guides/pickleball-rules-cheat-sheet-2026) -----
    # Refreshed 2026-12-21 after USA Pickleball published the 2027 Official Pickleball Rulebook
    # on December 18, 2026 (effective January 1, 2027; 2026 rulebook remains in effect through
    # December 31, 2026). Every rule number and statement below was verified directly against
    # RULES_2027 on 2026-12-21.
    cheat_faq = [
        ("When do the 2027 USA Pickleball rules take effect?",
         "USA Pickleball published the 2027 Official Pickleball Rulebook on December 18, 2026. The 2026 rulebook stays in effect through December 31, 2026, and the 2027 rulebook takes effect January 1, 2027 for USA Pickleball sanctioned play."),
        ("What are the biggest 2027 pickleball rule changes for open play?",
         "The main rec-play updates are a new rule for rallies when no score is called (Rule 6.G), a unified return-of-serve deadline for stopping play on server/receiver or position errors (Rule 5.C.1), a before-the-next-score-call deadline for calling faults or deferring line calls (Rules 8.J, 9.B.2, 9.B.3.a), a fault for blowing or waving at the ball from the kitchen (Rule 10.C.6), and permission to hand back a partner's dropped paddle as long as you do not hit the ball while holding two (Rule 12.A)."),
        ("What happens in 2027 if nobody calls the score before a serve?",
         "Under new Rule 6.G, any player may stop the rally to ask for a score call before the return of serve is hit and before the ball becomes dead, whichever comes first, and the rally is replayed with the correct score called (6.G.1). Stopping play after the return of serve is a fault on the player who stopped it (6.G.2). If nobody stops play and the rally finishes, the result stands (6.G.3)."),
        ("Did pickleball serve rules change for 2027?",
         "The core volley serve and drop serve mechanics did not change. The volley serve still requires a clear upward paddle arc, paddle head clearly not above the wrist, and contact clearly no higher than the waist (Rule 7.C.1 to 7.C.3), and the drop serve still has no bounce limit (Rule 7.D). One clarification was added for hidden releases: a receiver can request a re-serve before the return only if the server or the server's partner blocks the view of the release, not the receiver's own partner (Rule 7.B.3.a)."),
        ("Did the kitchen line rule change on the serve in 2027?",
         "No. Under Rule 8.D of the 2027 Official Rulebook, a served ball that lands on the non-volley zone line is still out (a fault on the server)."),
        ("Is rally scoring mandatory in 2027?",
         "No. Rally scoring remains a provisionally approved option (Rule 14.A) where whoever wins each rally scores a point, including on game point. Under Rule 15.C.2, tournament directors may choose rally scoring except in double-elimination doubles events, all 2027 USA Pickleball Golden Ticket events, and the 2027 USA Pickleball National Championships."),
    ]
    faq_html, faq_ld = faq(cheat_faq)
    cheat = f'''<h1>2027 pickleball rules cheat sheet &amp; official rule changes</h1>
<p class="meta">One-page summary of the 2027 USA Pickleball Official Rulebook (published December 18, 2026; effective January 1, 2027). The 2026 rulebook remains in effect through December 31, 2026. Rulebook text verified December 21, 2026; the official PDF wins if we ever disagree. No named reviewer; send corrections from the <a href="../about.html">about page</a>.</p>
<p>USA Pickleball <a href="{RULES_2027_NEWS}" target="_blank" rel="noopener">released the 2027 Official Pickleball Rulebook</a> on December 18, 2026. Every rule number below is checked directly against the <a href="{RULES_2027}" target="_blank" rel="noopener">2027 USA Pickleball Official Rulebook</a> (PDF). Pro tours can publish their own deviations, so check an event's rules before you play.</p>
<h2>Confirmed 2027 rule changes for open play</h2>
<ul>
<li><b>No score called before the serve (new Rule 6.G).</b> If nobody calls the score, any player may stop the rally to ask for a score call <em>before</em> the return of serve is hit and before the ball becomes dead, whichever comes first, and the rally is replayed with the correct score called (6.G.1). Stop play after the return of serve and it is a fault against you (6.G.2). If the rally finishes without being stopped, the result stands (6.G.3). Serving while the score is still being called remains a fault on the server (6.C.1).</li>
<li><b>Stopping play for server, receiver, or position errors (Rule 5.C.1).</b> Any player may stop a rally to claim an incorrect server, incorrect receiver, or incorrect player position before the return of serve is hit and before the ball becomes dead, whichever comes first. A correct claim replays the rally (5.C.1.a); an incorrect claim is a fault against the player who stopped play (5.C.1.b). Calling an incorrect receiver when players started in their correct positions must be made before the score call starts for the next serve (5.C.1.c).</li>
<li><b>10-second serve rule and irretrievable ball replay (Rule 6.D, 6.D.1).</b> The server still has 10 seconds to serve after the score call is completed (6.D), with the general-rules fault removed from Section 6. Under new Rule 6.D.1, if the server mishandles the ball after the score call and outside interference or a physical obstruction prevents retrieving it, the score is re-called to restart the 10-second clock.</li>
<li><b>Fault-call and line-call deadlines (Rules 8.J, 9.B.2, 9.B.3, 9.C).</b> Players are now <em>required</em> to call faults on themselves or their partner as soon as committed or detected, before the score call starts for the next serve (9.B.2). Non-volley zone faults and service foot faults remain the only faults you can call on an opponent, and they also must be called before the score call starts for the next serve (9.B.3, 9.B.3.a); team disagreements replay the rally (9.B.3.b). Asking your opponent to make a line call on your side follows the same deadline (8.J), and the old Section 8 sentence about not consulting spectators was removed (line calls stay with the players). Hinders must be called before the ball becomes dead (9.C).</li>
<li><b>No blowing or waving at the ball in the kitchen (Rule 10.C.6).</b> You must return the ball with your paddle or paddle hand below the wrist while in contact with the paddle (10.C). Rule 10.C.6 makes it a fault to alter or attempt to alter a live ball's flight by blowing toward it or waving a paddle, hat, or anything else while inside the non-volley zone or its imaginary extension beyond the sidelines.</li>
<li><b>Handing back a partner's dropped paddle (Rule 12.A).</b> You must start each rally with no more than one paddle and may not switch paddles mid-rally. You may retrieve and return a partner's dropped paddle, but striking the ball while holding or carrying more than one paddle is a fault.</li>
<li><b>Hidden serve release (Rule 7.B.3.a).</b> The receiver may call for a re-serve before the return of serve (and before the ball is dead) only if the <em>server or the server's partner</em> obscures the view of the ball release — not if the receiver's own partner blocks the view.</li>
<li><b>Kitchen contact during a volley (Rule 11.A.1).</b> If a volleying player — or anything that has or had contact with the volleying player during the act of volleying, including a partner or dropped gear — contacts the non-volley zone, it is a fault.</li>
<li><b>Crossing the net on a backspin ball (Rules 13.H.2, 13.I.2).</b> When a ball bounces on your side and spins back across the net, you may cross over, under, or around the net to hit it once it crosses back (13.I.2), and opponents must not impede you (13.H.2). If that ball contacts any part of the net support system inside the court boundary or the crossbar before bouncing or hitting a permanent object, the rally is replayed (13.I.2.b).</li>
</ul>
<h2>2027 tournament and officiated-play updates</h2>
<ul>
<li><b>No opponent fault calls in officiated matches (Rule 17.D.8).</b> In officiated matches, the referee calls rule violations; players must not call faults on their opponent.</li>
<li><b>Line-call appeals (Rule 19.D, 19.D.1).</b> Any player may appeal a rally-ending shot regardless of any (or no) prior line call by a player or line judge, as long as the appeal is made before the score call starts for the next serve.</li>
<li><b>Non-compliant paddles before a match (Rule 16.R).</b> In USA Pickleball sanctioned play, if a paddle not on the USA Pickleball Approved Paddle List or not compliant with Rule 3.D is discovered before a match starts, the Tournament Director takes possession of the paddle until the player finishes playing in the event. Check models first on our <a href="usap-approved-paddles.html">USA Pickleball approved paddles</a> guide.</li>
<li><b>Rally scoring in 2027 events (Rules 14.A, 15.C.2).</b> Rally scoring remains a provisionally approved option (1 game or best 2-of-3 to 11, 15, or 21). Tournament Directors may use it <em>except</em> in double-elimination doubles events, all 2027 USA Pickleball Golden Ticket events, and the 2027 USA Pickleball National Championships.</li>
</ul>
<h2>What did not change in 2027</h2>
<p>Several widely discussed rule proposals did not enter the published 2027 rulebook. These core rules remain unchanged:</p>
<ul>
<li><b>Serve on the kitchen line is still out (Rule 8.D).</b> A served ball landing on the non-volley zone line remains a fault.</li>
<li><b>Volley serve rules (Rule 7.C).</b> Still the same three "clearly" checks: clear upward paddle arc (7.C.1), highest point of the paddle head clearly not above the wrist joint (7.C.2), and ball clearly no higher than the waist at contact (7.C.3). Serve spin (7.B.2) is unchanged: no spin added on release except natural rotation or rolling off the paddle face; spin may be applied on paddle contact.</li>
<li><b>Drop serve (Rule 7.D).</b> Unchanged — release from a natural (unaided) height without propelling the ball, with no limit on bounces before contact. Full breakdown: <a href="how-to-serve-in-pickleball.html">how to serve in pickleball</a>.</li>
<li><b>Doubles start and NVZ momentum (Rules 6.B, 11.A.2).</b> Doubles still starts at 0-0-2, and momentum carrying a volleying player into the non-volley zone remains a fault even after the ball becomes dead.</li>
<li><b>Two-bounce rule and double hits (Rules 10.A, 10.D).</b> The serve and return must each bounce before being volleyed, and a double hit is still legal only in one continuous, single-direction stroke by one player.</li>
</ul>
<h2>The basics at a glance</h2>
<ul>
<li><b>Court:</b> 20 by 44 feet for singles and doubles, with a 7-foot non-volley zone (the kitchen) on each side of the net. Full measurements: <a href="pickleball-court-dimensions.html">pickleball court dimensions</a>.</li>
<li><b>Serve (Section 7):</b> diagonal, into the opposite service court, using a legal volley serve or drop serve.</li>
<li><b>Two-bounce rule (10.A) &amp; double bounce (10.B):</b> the serve and return must each bounce once; every shot must be returned before its second bounce.</li>
<li><b>Kitchen / NVZ (Section 11):</b> you may stand in it, but you may not volley while touching it or let volley momentum carry you in. Deep dive: <a href="pickleball-kitchen-rules.html">pickleball kitchen rules</a> and <a href="pickleball-rules-for-beginners.html">rules for beginners</a>.</li>
<li><b>Standard scoring (Section 4 &amp; 6):</b> only the serving side scores; standard games go to 11, win by 2. Worked examples: <a href="how-to-keep-score-in-pickleball.html">how to keep score in pickleball</a>.</li>
</ul>
<p>Once the rules click, see <a href="how-to-dink.html">how to dink</a>, <a href="pickleball-stacking.html">how to stack in doubles</a> (legal under Section 5 position rules) and <a href="how-to-read-dupr-ratings.html">how to read DUPR ratings</a>.</p>
{money_links()}
{faq_html}
{sources([("USA Pickleball 2027 Official Rulebook (PDF)", RULES_2027, "published December 18, 2026; effective January 1, 2027; read 2026-12-21"),
          ("USA Pickleball: Releases the 2027 Official Pickleball Rulebook", RULES_2027_NEWS, "December 18, 2026"),
          ("USA Pickleball rules hub", RULES_HUB, ""),
          ("USA Pickleball rule changes archive", RULES_CHANGES_VIEW, ""),
          ("USA Pickleball 2026 Rulebook Change Document (PDF)", RULES_CHANGES, "published December 17, 2025; prior-year reference")])}
{more("guides/pickleball-rules-cheat-sheet-2026.html")}'''
    page("guides/pickleball-rules-cheat-sheet-2026.html", "2027 pickleball rules cheat sheet & official rule changes", cheat,
         "2027 pickleball rules cheat sheet from the USA Pickleball 2027 Official Rulebook (effective Jan 1, 2027): new no-score-call rule, call deadlines, serves and NVZ.",
         fresh={"source": [RULES_2027, RULES_2027_NEWS], "faq": cheat_faq, "reviewer": "none named"},
         schema=[faq_ld])

    # ----- DUPR -----
    # SERP polish (approved P1, 2026-11-05): stronger title/meta for "how to read DUPR /
    # DUPR scale / DUPR explained", snippet-friendly at-a-glance, club-facing FAQs.
    # Percentiles and scale numbers stay from DUPR + The Dink sources already on this page.
    DUPR_HOW = "https://www.dupr.com/how-it-works"
    DUPR_CALC = "https://www.dupr.com/post/how-your-dupr-rating-is-calculated"
    DUPR_ALGO = "https://www.dupr.com/post/dupr-algo-update-win-or-lose-your-rating-can-go-up"
    DUPR_PCT = "https://www.dupr.com/post/dupr-rating-percentiles-see-how-your-rating-stacks-up-2"
    DINK_PCT = "https://www.thedinkpickleball.com/dupr-rating-percentiles-where-does-your-rating-rank/"
    # Nov 25, 2026 update: DUPR's half-point rule (live Nov 4, explained Nov 24) and sandbagging / match validation.
    # Every rule, date and example below was read on the linked DUPR / WPM page on 2026-11-25. No invented thresholds.
    DUPR_HALF = "https://www.dupr.com/post/dupr-algorithm-update-when-a-win-wont-change-your-rating"
    WPM_HALF = "https://worldpickleballmagazine.com/dupr-algorithm-update-playing-down-half-point-rule/"
    DUPR_INTEG = "https://www.dupr.com/post/upa-integration-and-dupr-algorithm-faqs---all-you-need-to-know"
    DUPR_VALID = "https://www.dupr.com/post/ensuring-fair-play-the-importance-of-match-validation-on-dupr"
    HALF_ROWS = [("4.0/4.0 beats 3.3/3.3, 11-9", "0.7", "Higher-rated team won", "All four ratings stay the same"),
                 ("4.0/4.0 loses to 3.3/3.3, 7-11", "0.7", "Upset", "Lower-rated team goes up, higher-rated team goes down"),
                 ("4.0/4.0 beats 3.7/3.7, 11-8", "0.3", "Gap under 0.5", "Normal math: beat the expected score to go up")]
    PCT = [("3.0", "31st", "Top 69%"), ("3.5", "60th", "Top 40%"), ("4.0", "84th", "Top 16%"), ("4.5", "95th", "Top 5%"), ("5.0", "99th", "Top 1%")]
    DIST_ROWS = [("2.000 to 2.499", "11%"), ("2.500 to 2.999", "20%"), ("3.000 to 3.499", "29%"), ("3.500 to 3.999", "24%"), ("4.000 to 4.499", "11%"), ("4.500 to 4.999", "4%"), ("5.000+", "1%")]
    dupr_faq = [
        ("What is the DUPR scale?",
         "DUPR ratings run from 2.000 to 8.000. New players start as NR, meaning not rated, until they have enough results."),
        ("Can my DUPR go up if I lose?",
         "Yes, when the teams are within 0.5 of each other. Since July 8, 2025, DUPR moves your rating on performance against the expected score, so scoring more points than expected can raise it even in a loss. But since November 4, 2026, if the other side is rated 0.5 or more higher and they win, all ratings stay unchanged, however close you kept it."),
        ("Can winning lower my DUPR?",
         "Only in a close matchup. Since DUPR's November 4, 2026 update, if your team's average rating is 0.5 or more above your opponents' and you win, all four ratings stay unchanged regardless of the score. When the teams are within 0.5, a win by fewer points than expected can still lower your rating."),
        ("What is DUPR's 0.5 (half-point) rule?",
         "When the average ratings of the two doubles teams are 0.5 or more apart and the higher-rated team wins, none of the four ratings change, whatever the score. DUPR says it went live November 4, 2026 and applies to singles and doubles, traditional and rally scoring, tournament and self-posted matches. Upsets still count."),
        ("What is sandbagging in DUPR?",
         "Sandbagging means deliberately playing below your real level to enter events against players you expect to beat. DUPR says its rating system works to identify and flag sandbagging to event organizers and tournament directors, and its Community Guidelines bar manipulating ratings or results."),
        ("What percentile is a 4.0 DUPR?",
         "About the 84th percentile, so roughly the top 16% of active DUPR doubles players. That comes from a DUPR snapshot dated September 22, 2026, reported by DUPR and The Dink."),
        ("What is the DUPR reliability score?",
         "It is a 1 to 100% number on your profile that shows how much recent match data your rating is based on. A low score means the rating rests on old or thin data."),
        ("What is a typical or average DUPR rating?",
         "There is no single average published as a mean. In the September 22, 2026 doubles snapshot from DUPR and The Dink, the biggest band is 3.000 to 3.499 (29% of active doubles players), and 53% of active doubles players are somewhere in the 3s."),
        ("Are singles and doubles DUPR ratings the same?",
         "No. DUPR gives separate ratings for singles, gender doubles, and mixed doubles. Players in the 50 to 65+ bracket can also have an age-group rating. Compare like with like."),
    ]
    faq_html, faq_ld = faq(dupr_faq)
    pct_rows = "".join(f'<tr><th scope="row">{r}</th><td>{p}</td><td>{t}</td></tr>' for r, p, t in PCT)
    dist_rows = "".join(f'<tr><th scope="row">{r}</th><td>{s_}</td></tr>' for r, s_ in DIST_ROWS)
    half_rows = "".join(f'<tr><th scope="row">{m}</th><td>{g}</td><td>{w}</td><td>{r}</td></tr>' for m, g, w, r in HALF_ROWS)
    dupr = f'''<h1>How to read DUPR ratings: scale, calculation, the 0.5 rule and percentiles</h1>
<p class="meta">DUPR explained without the app: the 2.000 to 8.000 scale, how a rating moves, the November 2026 half-point rule, sandbagging, the reliability score, and 2026 doubles percentiles. Sourced from DUPR, World Pickleball Magazine and The Dink.</p>
<h2>DUPR at a glance</h2>
<ul>
<li><b>Scale:</b> 2.000 to 8.000. New players start as <b>NR</b> (not rated) until they have enough results.</li>
<li><b>Separate numbers:</b> singles, gender doubles, and mixed doubles each get their own rating; 50 to 65+ players can also get an age-group rating.</li>
<li><b>Reliability score:</b> 1 to 100% on your profile. Higher means the rating rests on fresher, thicker match data.</li>
<li><b>Four factors:</b> performance vs. expectation, type of match, recency, and volume.</li>
<li><b>Half-point rule (since November 4, 2026):</b> if your team is rated 0.5 or more higher and wins, nobody's rating changes. Upsets still count.</li>
<li><b>Quick percentile:</b> a 4.0 doubles rating is about the 84th percentile (top 16%) in the September 22, 2026 snapshot.</li>
</ul>
<h2>The scale</h2>
<p>According to <a href="{DUPR_HOW}" target="_blank" rel="noopener">DUPR</a>, every new player starts as <b>NR</b> (not rated), then gets a rating on a scale from <b>2.000 to 8.000</b>. You get separate ratings for singles, gender doubles, and mixed doubles, and players in the 50 to 65+ bracket also get an age-group rating.</p>
<p>Your profile shows two numbers: the <b>DUPR rating</b> and a <b>reliability score</b> from 1 to 100%. A higher reliability score means the rating is more likely to reflect your current level. A low one means it rests on old or thin match data.</p>
<h2>How a rating is calculated</h2>
<p>DUPR lists four factors on its <a href="{DUPR_HOW}" target="_blank" rel="noopener">How it works</a> page and in its post <a href="{DUPR_CALC}" target="_blank" rel="noopener">How your DUPR rating is calculated</a>:</p>
<ol>
<li><b>Performance vs. expectation.</b> Every match has an expected score based on everyone's rating. Beat it and your rating can rise. Fall short and it can drop.</li>
<li><b>Type of match.</b> Verified club, league, and tournament matches count more than self-posted rec games.</li>
<li><b>Recency.</b> Recent matches count the most.</li>
<li><b>Volume.</b> More matches make your rating more stable, so one result moves it less.</li>
</ol>
<p>In doubles, the team rating is the average of both players' ratings, and that drives the expected score. Since <a href="{DUPR_ALGO}" target="_blank" rel="noopener">DUPR's July 8, 2025 update</a>, a win does not guarantee a rise: beat the expected score and your rating can go up, even in a loss. DUPR's 2025 example was a 3.5 expected to lose 5-11 to a 4.0 who instead loses 9-11. That is a gap of exactly 0.5, so under the November 2026 rule below, read as published, the 4.0's win now leaves both ratings unchanged (a point <a href="{WPM_HALF}" target="_blank" rel="noopener">World Pickleball Magazine</a> also made).</p>
<h2 id="half-point-rule">DUPR's half-point rule: when a win won't change your rating</h2>
<p>DUPR explained the change in <a href="{DUPR_HALF}" target="_blank" rel="noopener">a November 24, 2026 post</a>; it went live on <b>November 4, 2026</b>. In DUPR's words: when the average ratings of the two doubles teams are <b>0.5 or more apart</b> and the higher-rated team wins, all four players' ratings stay unchanged, regardless of the score. Win 11-0 or 11-9, nothing moves.</p>
<ul>
<li><b>It covers every match type:</b> singles and doubles, traditional and rally scoring, tournament and self-posted matches.</li>
<li><b>Upsets still count:</b> if the lower-rated side wins, it goes up and the favorite goes down.</li>
<li><b>Close matchups are unchanged:</b> when teams are within 0.5, the margin still matters, and a win by fewer points than expected can lower your rating.</li>
<li><b>It uses team averages:</b> in doubles, compare the two teams' average ratings, not the strongest player's number.</li>
<li><b>Forecast tool:</b> DUPR said on November 24 it hoped to update the app's Forecast tool for the change within 7 to 10 days.</li>
</ul>
<div class="tbl"><table><thead><tr><th>DUPR's example</th><th>Gap</th><th>What applies</th><th>Result</th></tr></thead><tbody>{half_rows}</tbody></table></div>
<p>What it means in practice: in a half-point mismatch, the favorite's rating can only move if they lose, and the underdog's can only move if they win. DUPR says it made the change because many players told it they were hesitant to play or record matches, worried that a win could lower their DUPR.</p>
<h2 id="sandbagging">Sandbagging, self-posted games and match validation</h2>
<p><b>Sandbagging</b> is deliberately playing below your real level so you can enter events against players you expect to beat. DUPR says in <a href="{DUPR_INTEG}" target="_blank" rel="noopener">its integrity FAQ</a> that its rating system works to identify and flag sandbagging to event organizers and tournament directors, that it happens more often at events that rely on self-ratings instead of checking DUPR, and that players who manipulate ratings or results can be restricted or suspended under its Community Guidelines.</p>
<ul>
<li><b>Self-posted games count, but less:</b> verified club, league, and tournament matches carry more weight than self-posted rec games (<a href="{DUPR_HOW}" target="_blank" rel="noopener">DUPR</a>).</li>
<li><b>Every player must validate a rec match:</b> a self-posted match only affects ratings once all players confirm it. If anyone rejects it, it is removed (<a href="{DUPR_VALID}" target="_blank" rel="noopener">DUPR</a>).</li>
<li><b>Organizers:</b> checking DUPR ratings instead of self-ratings at sign-up is the step DUPR itself points to.</li>
</ul>
<h2>What percentile is your DUPR?</h2>
<p>DUPR shared a snapshot of doubles ratings dated September 22, 2026, covering players worldwide with at least one result in the previous 12 months. <a href="{DINK_PCT}" target="_blank" rel="noopener">The Dink</a> reported it on October 7, 2026, and DUPR published the same figures in <a href="{DUPR_PCT}" target="_blank" rel="noopener">its own post</a>. Percentages are rounded, so percentiles are approximate.</p>
<div class="tbl"><table><thead><tr><th>DUPR rating</th><th>Percentile</th><th>Where that puts you</th></tr></thead><tbody>{pct_rows}</tbody></table></div>
<div class="tbl"><table><thead><tr><th>Rating range</th><th>Share of active doubles players</th></tr></thead><tbody>{dist_rows}</tbody></table></div>
<p>The biggest band is 3.000 to 3.499, and 53% of active players are somewhere in the 3s. The data covers active DUPR doubles players only, not singles and not everyone who plays.</p>
<h2>Reading your own number</h2>
<ul>
<li>Check the reliability score first. A low score means the rating may not match how you play today.</li>
<li>Compare like with like. Your singles and doubles ratings are separate.</li>
<li>Log verified matches. Club, league, and tournament results count more than self-posted games.</li>
</ul>
<p>For clubs and captains: the same three checks are the useful ones before you place someone in a bracket. This page does not invent a bracket formula; it restates how DUPR describes the rating itself.</p>
<p>Ready to move your number up? Read <a href="how-to-improve-your-dupr.html">how to improve your DUPR rating</a> for DUPR's ranked steps and match strategy. Need a rules refresher before a rated match? Use the <a href="pickleball-rules-cheat-sheet-2026.html">2026 rules cheat sheet</a>, <a href="pickleball-rules-for-beginners.html">rules for beginners</a>, or <a href="pickleball-kitchen-rules.html">kitchen / NVZ rules</a>.</p>
{money_links()}
{faq_html}
{sources([("DUPR: How it works", DUPR_HOW, ""),
          ("DUPR: How your DUPR rating is calculated", DUPR_CALC, ""),
          ("DUPR: Algo update, win or lose your rating can go up", DUPR_ALGO, "July 8, 2025"),
          ("DUPR: Important algorithm update that protects your wins", DUPR_HALF, "November 24, 2026 (rule live November 4, 2026)"),
          ("World Pickleball Magazine: DUPR's new rule makes playing up free", WPM_HALF, "Chris Beaumont, November 25, 2026"),
          ("DUPR: Integration, integrity, and info (sandbagging FAQ)", DUPR_INTEG, "May 9, 2024"),
          ("DUPR: The importance of match validation", DUPR_VALID, "March 19, 2024"),
          ("DUPR: DUPR rating percentiles", DUPR_PCT, "snapshot September 22, 2026"),
          ("The Dink: DUPR rating percentiles, where does your rating rank?", DINK_PCT, "Thomas Shields, October 7, 2026")])}
{more("guides/how-to-read-dupr-ratings.html")}'''
    page("guides/how-to-read-dupr-ratings.html", "How to Read DUPR Ratings: Scale, 0.5 Rule and Percentiles", dupr,
         "DUPR explained: the 2.000 to 8.000 scale, how ratings move, the Nov 2026 0.5 rule (when a win won't change your rating), sandbagging and percentiles.",
         fresh={"pct": PCT, "dist": DIST_ROWS, "faq": dupr_faq, "half": HALF_ROWS},
         schema=[faq_ld])

    # ----- Keyword pages, Oct 23, 2026 -----
    # Every price, date and venue fact below was read on the linked page on CHECKED.
    # Nothing here claims hands-on testing.
    import json as _json, pathlib as _pl, datetime as _dt
    CHECKED = "2026-10-23"
    checked = _dt.date.fromisoformat(CHECKED).strftime("%B %-d, %Y")
    ext = lambda u, t: f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'

    # ----- Paddles under $30 -----
    SW_AMZ = "https://www.amazon.com/dp/B0GLYWT2VN"
    SW_INV = "https://theinventory.com/smartway-pickleball-paddles-set-of-2-usapa-approved-fiberglass-rackets-56ce1dfb"
    SW_INV_AUG = "https://theinventory.com/smartway-two-paddle-pickleball-set-deal"
    usd_prices = sorted(cur(p) for p in usd)
    cheapest = priced[0] if priced else None
    u30_faq = [
        ("Can you get a decent pickleball paddle for under $30?",
         f"We found one listing we could confirm under $30 on {checked}: a Smartway set of 2 fiberglass paddles with 4 balls and a carry bag at $29.99 on Amazon, list price $36.99. That is a beginner set, not a performance paddle. We have not played with it."),
        ("Is the Smartway 2-pack really $29.99?",
         f"It was on {checked}, for the Frost Nova blue and white color on Amazon, sold by SMARTWAY SPORT and shipped by Amazon. The Inventory also reported it at $29.99, and at $29.96 on August 31, 2026. Amazon prices change often and can differ by color, so check the price before you buy."),
        ("Why are there so few paddles on this page?",
         "Because we only list prices we could confirm on the retailer's own page, with the date we checked. Plenty of cheap paddles exist, but we did not find other sub-$30 prices we could verify for this page."),
        ("What is the cheapest paddle in the DropThePickle paddle list?",
         (f"The cheapest US-dollar price in our paddle list is ${usd_prices[0]:,.2f}, so nothing in that list is under $30." if usd_prices else "Our paddle list has no US-dollar prices right now.")),
    ]
    u30_faq_html, u30_faq_ld = faq(u30_faq)
    u30 = f'''<h1>Pickleball paddles under $30</h1>
<p class="meta">Only prices we confirmed on the retailer's page, with the date. Checked {checked}. The evidence is thin: we confirmed one listing.</p>
<h2>The short answer</h2>
<p>Under $30 you are buying a <b>beginner set</b>, usually two fiberglass paddles with balls and a bag. On {checked} we could confirm one listing at that price on the retailer's own page. We have not played with it, and this is not a ranking.</p>
<div class="tbl"><table><thead><tr><th>Listing</th><th>Price seen</th><th>What's included</th><th>Checked</th></tr></thead><tbody>
<tr><th scope="row">{ext(SW_AMZ, "Smartway Pickleball Paddles Set of 2 (Amazon)")}</th><td>$29.99 (list $36.99), Frost Nova blue/white</td><td>2 fiberglass paddles, 4 balls, 1 carry bag</td><td>{checked}</td></tr>
</tbody></table></div>
<h2>What the listing says</h2>
<ul>
<li>Sold by SMARTWAY SPORT, ships from Amazon, 30-day returns.</li>
<li>Fiberglass face and polypropylene honeycomb core, 16.53 x 7.67 inches, 4 1/4 inch grip.</li>
<li>Weight: the listing says 8 oz in its bullet points and 7.5 oz in its spec table, so treat weight as approximate.</li>
<li>Marketed as USAPA approved. Check the <a href="https://equipment.usapickleball.org/paddle-list/" target="_blank" rel="noopener">USA Pickleball approved paddle list</a> before using it in a sanctioned event.</li>
<li>4.6 out of 5 stars from 29 ratings on Amazon on {checked}.</li>
</ul>
<p>The deal was reported by {ext(SW_INV, "The Inventory")} at $29.99. It also covered the same set at $29.96 on {ext(SW_INV_AUG, "August 31, 2026")}. Amazon prices move daily and can differ by color, so the price you see may not match.</p>
<h2>Where the evidence is thin</h2>
<p>One confirmed listing is not a market survey. We did not find other sub-$30 prices we could confirm on a retailer page for this update, so we left them out instead of guessing. {"Our own paddle list starts at $" + format(usd_prices[0], ",.2f") + " in US dollars" if usd_prices else "Our own paddle list has no US-dollar prices"}, so none of the paddles we track are under $30.</p>
<p>If you can stretch your budget, the <a href="best-paddles-under-100.html">best paddles under $100</a> guide lists verified maker prices, and <a href="how-to-choose-a-paddle.html">how to choose a paddle</a> explains what you give up at the low end.</p>
{money_links()}
{u30_faq_html}
{sources([("Amazon: Smartway Pickleball Paddles Set of 2 (ASIN B0GLYWT2VN)", SW_AMZ, f"$29.99, list $36.99, checked {checked}"),
          ("The Inventory: 2-Pack USAPA Pickleball Paddles Just $30 on Amazon", SW_INV, f"$29.99, seen {checked}"),
          ("The Inventory: This $30 Two-Paddle Pickleball Set Is Perfect for Beginners", SW_INV_AUG, "$29.96, August 31, 2026"),
          ("USA Pickleball approved paddle list", "https://equipment.usapickleball.org/paddle-list/", "")])}
{more("guides/pickleball-paddles-under-30.html")}'''
    page("guides/pickleball-paddles-under-30.html", "Pickleball paddles under $30: verified prices (Oct 2026)", u30,
         f"Pickleball paddles under $30, with only retailer-confirmed prices: a Smartway 2-paddle set at $29.99 on Amazon, checked {checked}. What it includes and where the evidence is thin.",
         fresh={"checked": CHECKED, "faq": u30_faq},
         schema=[u30_faq_ld])

    # ----- Six Zero lineup -----
    SZ_US = "https://us.sixzeropickleball.com/collections/paddles"
    SZ_LINEUP = [  # (model, US price as shown, note) from SZ_US on CHECKED
        ("Coral 16mm", "$200.00", ""), ("Coral 16mm Lightweight", "$200.00", ""), ("Coral Pro 16mm", "from $220.00", ""),
        ("Coral 'Rainbow' Edition 16mm", "$200.00", "edition"), ("Black Opal 14mm", "$220.00", ""),
        ("Black Opal 14mm Elongated", "$180.00", ""), ("Black Opal 'Year of the Horse' Edition 14mm", "$220.00", "edition"),
        ("Boulder Opal 14mm", "$220.00", ""), ("Ruby Pro 14mm", "$220.00", ""),
        ("Ruby Pro 'Dick's Sporting Goods' Edition 14mm", "$225.00", "edition"),
        ("Double Black Diamond \"Gold\" Limited Edition", "$180.00", "limited edition"),
        ("Double Black Diamond Control", "no price shown", ""), ("Quartz", "out of stock", ""),
    ]
    sz_ours = [p for p in PP if p["brand"] == "Six Zero"]
    try:
        _dc = _json.loads((_pl.Path(__file__).parent / "data/discount-codes.json").read_text())
        sz_codes = [c for c in _dc.get("codes", []) if c.get("brand") == "Six Zero"]
    except Exception:
        sz_codes = []
    sz_last = max((c.get("verified") or "" for c in sz_codes), default="")
    sz_code_line = (f"Our code tracker lists {len(sz_codes)} Six Zero code{'s' if len(sz_codes) != 1 else ''}, last checked {fmt(sz_last)}."
                    if sz_codes else "Our code tracker has no working Six Zero code right now.")
    def sz_row(p):
        pr = money(p) if p.get("price") else "not listed"
        return (f'<tr><th scope="row">{alink(p, p["model"])}</th><td>{e(p["core"]) or "not published"}</td>'
                f'<td>{e(p["weight"]) or "not published"}</td><td>{e(p["shape"]) or "not published"}</td><td>{e(pr)}</td></tr>')
    lineup_rows = "".join(f'<tr><th scope="row">{e(m)}</th><td>{e(pr)}</td><td>{e(n)}</td></tr>' for m, pr, n in SZ_LINEUP)
    sz_faq = [
        ("Did DropThePickle test Six Zero paddles?",
         "No. This page is a lineup overview built from Six Zero's own US site and the specs in our paddle list. We have not playtested these paddles, so there are no performance scores here."),
        ("How much do Six Zero paddles cost?",
         f"On Six Zero's US site on {checked}, regular models were listed from $180.00 to $220.00, and a Dick's Sporting Goods edition of the Ruby Pro was $225.00. Prices can change."),
        ("Which Six Zero paddles come in 14mm and 16mm?",
         "On the US site, the Black Opal, Boulder Opal and Ruby Pro models are listed as 14mm, and the Coral models as 16mm."),
        ("Is there a Six Zero discount code?", sz_code_line + " Codes are on our discount codes page with the date each was checked."),
    ]
    sz_faq_html, sz_faq_ld = faq(sz_faq)
    sz = f'''<h1>Six Zero paddle review: the 2026 lineup, specs and prices</h1>
<p class="meta">A lineup overview from Six Zero's US site and our paddle data, checked {checked}. Not a hands-on review: we have not playtested these paddles.</p>
<h2>What this page is</h2>
<p>People searching for a Six Zero paddle review usually want to know which models exist, how they differ, and what they cost. This page answers that from the maker's own listings. For opinions on how they play, watch the independent reviewers in our <a href="../reviews.html">paddle review roundup</a>.</p>
<h2>The US lineup on {checked}</h2>
<p>Prices as shown on {ext(SZ_US, "Six Zero's US paddle page")}, in US dollars.</p>
<div class="tbl"><table><thead><tr><th>Model</th><th>US price shown</th><th>Note</th></tr></thead><tbody>{lineup_rows}</tbody></table></div>
<p>The names carry the core thickness: the Coral models are 16mm, and the Black Opal, Boulder Opal and Ruby Pro are 14mm. Thicker cores are usually softer and more controlled, thinner cores more poppy; see <a href="paddle-weight-and-core.html">paddle weight and core</a>.</p>
<h2>What Six Zero says about its build</h2>
<ul>
<li>Six Zero says its paddles use its own Carbon Fusion Edge Technology: foam injection, then a lightweight carbon seam that fuses the top and bottom faces.</li>
<li>It describes the Ruby as having a 100% aramid fiber face with a textured 3K weave surface.</li>
<li>It offers a 12-month structural warranty.</li>
</ul>
<p>Those are the maker's claims, not our measurements.</p>
<h2>Specs in our paddle list</h2>
<p>These four Six Zero paddles are in our paddle list, with specs and prices from Six Zero's Australian site, so the prices are in Australian dollars.</p>
<div class="tbl"><table><thead><tr><th>Paddle</th><th>Core</th><th>Weight</th><th>Shape</th><th>Price</th></tr></thead><tbody>{"".join(sz_row(p) for p in sz_ours)}</tbody></table></div>
<p>Compare them with other brands on <a href="../best-six-zero-paddles.html">best Six Zero paddles</a> or the <a href="../compare.html">compare page</a>.</p>
<h2>Codes and deals</h2>
<p>{e(sz_code_line)} See the <a href="../discount-codes.html">discount codes page</a> and current <a href="../deals.html">paddle deals</a>.</p>
{sz_faq_html}
{sources([("Six Zero US: Pickleball Paddles", SZ_US, f"prices and model names, checked {checked}")] +
         [(f"Six Zero: {p['model']}", p["source_url"], "AUD specs in our paddle list") for p in sz_ours])}
{more("guides/six-zero-paddle-review.html")}'''
    page("guides/six-zero-paddle-review.html", "Six Zero paddle review 2026: lineup, specs and prices", sz,
         f"Six Zero paddle lineup for 2026: every model on Six Zero's US site with prices ($180 to $225) checked {checked}, specs from our paddle list, and Six Zero codes. Not a hands-on test.",
         fresh={"checked": CHECKED, "lineup": SZ_LINEUP, "ours": [(p["model"], p.get("price"), p["currency"]) for p in sz_ours], "codes": len(sz_codes), "faq": sz_faq},
         schema=[sz_faq_ld])

    # ----- Indoor vs outdoor pickleball balls (Oct 28, 2026) -----
    # Every spec below was read on the linked page on Oct 28, 2026. No prices, no playtest claims.
    B_ESM = "https://equipment.usapickleball.org/docs/Equipment-Standards-Manual.pdf"
    B_LIST = "https://equipment.usapickleball.org/view/ball-list/"
    B_X40 = "https://franklinsports.com/x-40-outdoor-pickleball-packs"
    B_X26 = "https://franklinsports.com/x-26-indoor-pickleball-packs"
    B_LT_PPA = "https://www.ppatour.com/lt-pro-48-pickleball-named-official-ball-of-carvana-ppa-tour/"
    B_LT_MLP = "https://www.prnewswire.com/news-releases/life-times-lt-pro-48-pickleball-named-official-ball-of-major-league-pickleball-2026-season-kicks-off-in-dallas-may-22-302757035.html"
    B_LT_SPEC = "https://pickleballcentral.com/life-time-lt-pro-48-pickleball/"
    B_APP = "https://stories.franklinsports.com/franklin-x40-named-official-ball-of-app-tour"
    B_PPA_BLOG = "https://www.ppatour.com/ppa-blog/how-to-pick-the-perfect-pickleball/"
    BALL_SPEC = [
        ("Diameter", "2.87 to 2.97 in (7.29 to 7.54 cm), out-of-round no more than +/-0.020 in", "2.D.3"),
        ("Weight", "0.78 to 0.935 oz (22.1 to 26.5 g)", "2.D.4"),
        ("Bounce", "30 to 34 in (76.2 to 86.4 cm) to the top of the ball, dropped from 78 in (198.1 cm) onto a granite plate at 70°F +/- 5°F", "2.D.5"),
        ("Compression", "Average under 43 lbf (ASTM F1888-09 test)", "2.D.6"),
        ("Hardness", "40 to 50 Durometer D, recorded for data only and no longer a pass/fail requirement", "2.D.7"),
        ("Holes", "26 to 40 circular holes", "2.D.8"),
        ("Surface", "Smooth, no texturing, one uniform color; a slight seam ridge is allowed", "2.D.1"),
    ]
    BALLS = [
        ("Franklin X-26", "26", "Two-piece", "Indoor", "Franklin: approved for indoor tournament play by USA Pickleball", B_X26),
        ("Franklin X-40", "40", "One-piece polyethylene, machine-drilled holes", "Outdoor", "Franklin: official ball of the US Open Pickleball Championships and of USA Pickleball", B_X40),
        ("Life Time LT Pro 48", "48", "Two-piece, injection molded; 26 g, 2.9 in", "Indoor and outdoor (seller)", "Official ball of the PPA Tour (since Aug. 2025) and MLP (2026 season)", B_LT_SPEC),
    ]
    ball_faq = [
        ("What is the difference between indoor and outdoor pickleball balls?",
         "Hole size and count. The 2026 USA Pickleball rulebook says the ball with larger holes is customarily used indoors and the ball with smaller holes is customarily used outdoors. Franklin's X-26 indoor ball has 26 holes and its X-40 outdoor ball has 40."),
        ("Can you use an outdoor pickleball indoors?",
         "Yes. Rule 3.C.1 of the 2026 USA Pickleball rulebook says all approved balls are acceptable for indoor or outdoor play. Indoor and outdoor are customary uses, not a rule."),
        ("How many holes does a pickleball have?",
         "USA Pickleball's Equipment Standards Manual (Rev. 3.0, January 2025) calls for 26 to 40 circular holes. Franklin's X-26 has 26 and its X-40 has 40. Life Time's LT Pro 48, the PPA Tour and MLP ball, has 48."),
        ("What ball do the pros use?",
         "The PPA Tour named the Life Time LT Pro 48 its exclusive ball on August 1, 2025, and Major League Pickleball named it its official ball on April 29, 2026. Franklin says its X-40 is the official ball of the US Open Pickleball Championships, and the APP Tour named the X-40 its exclusive ball in March 2024."),
        ("What are the official pickleball ball size and weight?",
         "USA Pickleball's Equipment Standards Manual sets a diameter of 2.87 to 2.97 inches, a weight of 0.78 to 0.935 ounces (22.1 to 26.5 grams), and a bounce of 30 to 34 inches when dropped from 78 inches onto granite."),
        ("Which ball do I need for a USA Pickleball sanctioned tournament?",
         "Whatever the tournament director picks. Under the Equipment Standards Manual (2.D.2), the director chooses the tournament ball, and it must be on USA Pickleball's approved ball list."),
    ]
    ball_faq_html, ball_faq_ld = faq(ball_faq)
    spec_rows = "".join(f'<tr><th scope="row">{e(k)}</th><td>{e(v)}</td><td>{e(r)}</td></tr>' for k, v, r in BALL_SPEC)
    ball_rows = "".join(f'<tr><th scope="row"><a href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a></th><td>{e(h)}</td><td>{e(c)}</td><td>{e(use)}</td><td>{e(note)}</td></tr>' for n, h, c, use, note, u in BALLS)
    balls = f'''<h1>Indoor vs outdoor pickleball balls</h1>
<p class="meta">What actually separates an indoor ball from an outdoor ball, the official USA Pickleball specs, and which balls the pro tours use. From the 2026 USA Pickleball rulebook, the Equipment Standards Manual and the makers' own pages, read October 28, 2026.</p>
<h2>The short answer</h2>
<ul>
<li><b>Indoor balls have fewer, larger holes.</b> Franklin's <a href="{B_X26}" target="_blank" rel="noopener">X-26</a> indoor ball has 26.</li>
<li><b>Outdoor balls have more, smaller holes.</b> Franklin's <a href="{B_X40}" target="_blank" rel="noopener">X-40</a> outdoor ball has 40.</li>
<li><b>Either one is legal on either surface.</b> Rule 3.C.1 of the <a href="{RULES}" target="_blank" rel="noopener">2026 USA Pickleball rulebook</a> says all approved balls are acceptable for indoor or outdoor play. The rulebook's Figure 3-2 only says the larger-hole ball is <i>customarily</i> used indoors and the smaller-hole ball outdoors.</li>
</ul>
<h2>Official ball specs</h2>
<p>The 2026 rulebook (Rule 3.C) covers the basics: one uniform color, a maker's name or logo on the ball, and a smooth, untextured surface. The numbers live in USA Pickleball's <a href="{B_ESM}" target="_blank" rel="noopener">Equipment Standards Manual</a> (Revision 3.0, January 2025), section 2.D:</p>
<div class="tbl"><table><thead><tr><th>Spec</th><th>Requirement</th><th>ESM rule</th></tr></thead><tbody>{spec_rows}</tbody></table></div>
<p>Under 2.D.2, the tournament director chooses the ball for a sanctioned event, and it must be on USA Pickleball's <a href="{B_LIST}" target="_blank" rel="noopener">approved ball list</a>. That list labels each ball <b>Out</b> (outdoor), <b>Ind</b> (indoor) or <b>I/O</b> (both). The newest listings we saw on October 28, 2026 were dated October 22, 2026, including the AMP Easy Rally 40 and Drip (Out) and the GUNICA G-Pro1 and MINGLR MX40 (I/O).</p>
<h2>Three balls, side by side</h2>
<p>Facts as each maker or seller publishes them. We have not lab-tested or play-tested these balls.</p>
<div class="tbl"><table><thead><tr><th>Ball</th><th>Holes</th><th>Construction</th><th>Made for</th><th>Notable</th></tr></thead><tbody>{ball_rows}</tbody></table></div>
<p>The LT Pro 48 has more holes than the 26-to-40 range in the Equipment Standards Manual's ball section. If you are entering a USA Pickleball sanctioned tournament, use the ball the tournament director names from the approved list.</p>
<h2>What ball do the pros use?</h2>
<ul>
<li><b>PPA Tour:</b> the <a href="{B_LT_PPA}" target="_blank" rel="noopener">PPA announced on August 1, 2025</a> that the Life Time LT Pro 48 would be the exclusive ball of all its tournaments and events, starting in Bristol, Tenn. The announcement says the ball has symmetrically spaced holes with chamfered edges to reduce cracking.</li>
<li><b>Major League Pickleball:</b> <a href="{B_LT_MLP}" target="_blank" rel="noopener">Life Time and MLP named the LT Pro 48 MLP's official ball on April 29, 2026</a>, ahead of the 2026 season.</li>
<li><b>US Open and USA Pickleball:</b> <a href="{B_X40}" target="_blank" rel="noopener">Franklin says</a> the X-40 was chosen as the official ball of the US Open Pickleball Championships and of USA Pickleball.</li>
<li><b>APP Tour:</b> the APP named the Franklin X-40 the <a href="{B_APP}" target="_blank" rel="noopener">exclusive ball of the APP Tour and APP Next Gen Series</a> in March 2024.</li>
</ul>
<p>Watching the pros this fall? See the <a href="../events/opendoor-pickleball-world-championships.html">PPA Worlds 2026 guide</a> and <a href="../events/usa-pickleball-nationals-2026.html">USA Pickleball Nationals 2026</a>.</p>
<h2>How to pick one</h2>
<ul>
<li><b>Gym floor or indoor court:</b> a larger-hole indoor ball is the customary choice. The PPA Tour's <a href="{B_PPA_BLOG}" target="_blank" rel="noopener">ball guide</a> (January 2024) says the Jugs indoor ball's wider holes mean less skipping on a gym floor, but notes that ball is not USA Pickleball approved; it points indoor tournament players to the approved Onix Pure 2.</li>
<li><b>Concrete or asphalt outdoors:</b> a 40-hole outdoor ball is the customary choice. Franklin describes the X-40's one-piece polyethylene build as made to resist denting and cracking on outdoor courts.</li>
<li><b>Want to practice with the tour ball:</b> the PPA Tour and MLP use the LT Pro 48.</li>
<li><b>Playing a sanctioned event:</b> check the event's named ball, then confirm it on the <a href="{B_LIST}" target="_blank" rel="noopener">USA Pickleball ball list</a>.</li>
<li><b>New player:</b> the same PPA guide calls the Onix Dura Fast 40 a "fast" ball that is not ideal for beginners or indoor surfaces.</li>
</ul>
<p>Buying balls with a new paddle? Check <a href="../discount-codes/franklin.html">Franklin discount codes</a> and <a href="../discount-codes/onix.html">Onix discount codes</a>.</p>
{money_links()}
{ball_faq_html}
{sources([("USA Pickleball: 2026 Official Rulebook", RULES, "Rule 3.C and Figure 3-2"),
          ("USA Pickleball: Equipment Standards Manual", B_ESM, "Revision 3.0, January 2025, section 2.D"),
          ("USA Pickleball: Approved ball list", B_LIST, "read October 28, 2026"),
          ("Franklin Sports: X-40 Outdoor Pickleballs", B_X40, "read October 28, 2026"),
          ("Franklin Sports: X-26 Indoor Pickleballs", B_X26, "read October 28, 2026"),
          ("PPA Tour: LT Pro 48 named official ball of the Carvana PPA Tour", B_LT_PPA, "August 1, 2025"),
          ("Life Time via PR Newswire: LT Pro 48 named official ball of Major League Pickleball", B_LT_MLP, "April 29, 2026"),
          ("Pickleball Central: Life Time LT Pro 48 specifications", B_LT_SPEC, "read October 28, 2026"),
          ("Franklin Sports: X-40 named official ball of APP Tour", B_APP, "March 19, 2024"),
          ("PPA Tour: How to pick the perfect pickleball", B_PPA_BLOG, "Andrew Gilman, January 25, 2024")])}
{more("guides/indoor-vs-outdoor-pickleball-balls.html")}'''
    page("guides/indoor-vs-outdoor-pickleball-balls.html", "Indoor vs outdoor pickleball balls: holes, specs and pro balls (2026)", balls,
         "Indoor vs outdoor pickleball balls: 26 vs 40 holes, official USA Pickleball size, weight and bounce specs, and the balls the PPA Tour, MLP and US Open use.",
         fresh={"spec": BALL_SPEC, "balls": BALLS, "faq": ball_faq},
         schema=[ball_faq_ld])

    # ----- How to choose pickleball shoes (Nov 2, 2026) -----
    # Evergreen. Every claim is paraphrased or quoted from a source read on SH_CHECKED. No shoe rankings, prices or codes are invented;
    # the brand list below is built from data/discount-codes.json at build time (brands whose tracked code conditions mention shoes).
    SH_CHECKED = "2026-11-02"
    sh_checked = _dt.date.fromisoformat(SH_CHECKED).strftime("%B %-d, %Y")
    SH_AAOS = "https://www.orthoinfo.org/staying-healthy/athletic-shoes/"
    SH_AAPSM = "https://www.aapsm.org/sport-shoes.html"
    SH_AMA = "https://www.ama-assn.org/public-health/prevention-wellness/what-doctors-want-patients-know-about-preventing-pickleball"
    SH_CSMR = "https://pubmed.ncbi.nlm.nih.gov/33031206/"
    SH_ASICS = "https://www.asics.com/us/en-us/blog/a-guide-to-pickleball-shoes/"
    SH_SELKIRK = "https://www.selkirk.com/blogs/paddles-and-product-education/pickleball-shoe-faq"
    import json as _json, pathlib as _pl, re as _re
    try:
        _dc = _json.loads((_pl.Path(__file__).parent / "data" / "discount-codes.json").read_text())
    except Exception:
        _dc = {}
    shoe_brands = sorted({c["brand"] for c in _dc.get("codes", []) if "shoe" in (c.get("conditions") or "").lower()}, key=str.lower)
    _sb = lambda b: _re.sub(r"[^a-z0-9]+", "-", b.lower()).strip("-")
    shoe_links = ", ".join(f'<a href="../discount-codes/{_sb(b)}.html">{e(b)}</a>' for b in shoe_brands)
    SH_CMP = [
        ("Built for", "Quick cuts, side-to-side movement and sudden stops (AAPSM, AAOS)", "Forward, heel-to-toe motion (AAPSM)"),
        ("Sides and upper", "Built up on the inside and outside edges for stability; firmer sides (AAPSM, AMA)", "Less lateral support (AMA, ASICS)"),
        ("Sole", "Solid tread (AAOS), wider soles that flare past the upper (AAPSM), firmer outsoles (AMA)", "Softer, more cushioned (AMA)"),
        ("Main job", "Help keep the foot from rolling during lateral moves (AAPSM)", "Absorb repeated impact when running (AAPSM)"),
    ]
    shoe_faq = [
        ("Can you wear running shoes for pickleball?",
         "It is not recommended. The American Academy of Podiatric Sports Medicine says running shoes are designed for heel-to-toe movement and not for side-to-side movement, pivoting or spinning. A 2020 review in Current Sports Medicine Reports says proper court shoes are a must and that running sneakers, built for linear movement, do not give enough support for other directions."),
        ("Can I wear tennis shoes for pickleball?",
         "Yes. Selkirk's shoe FAQ says that if you do not wear a pickleball-specific shoe, tennis shoes are the best option because both sports use similar side-to-side movement. In an American Medical Association Q&A, sports medicine physician Christopher Wu, MD, also suggests a tennis shoe with firm sides and grip."),
        ("What is the difference between indoor and outdoor pickleball shoes?",
         "The rubber. Selkirk says indoor pickleball shoes use softer materials such as gum rubber to protect the floor, while outdoor shoes use harder rubber to stand up to surfaces such as asphalt and concrete. ASICS says the tough rubber of outdoor shoes can scuff hardwood, and that soft indoor soles wear down faster on asphalt."),
        ("Do I really need pickleball-specific shoes?",
         "Not necessarily, but you do want a court shoe. The AAOS says that if you play one sport more than two times a week, you should buy a shoe designed for that sport, and the AAPSM says regular pickleball players should consider a sport-specific shoe. Any court shoe built for lateral movement, including a tennis shoe, fits that advice."),
        ("How long do pickleball shoes last?",
         "There is no fixed number. Selkirk says it depends on how often and how long you play, your style and whether you play indoors or outdoors, and that pickleball shoes can last anywhere from a few months to a few years."),
        ("How should pickleball shoes fit?",
         "The AAOS suggests trying shoes on at the end of the day in the socks you play in, leaving at least a half inch between your longest toe and the tip of the shoe, making sure the heel counter grips your heel, and lacing them up fully before you judge the fit."),
    ]
    shoe_faq_html, shoe_faq_ld = faq(shoe_faq)
    cmp_rows = "".join(f'<tr><th scope="row">{e(k)}</th><td>{e(a)}</td><td>{e(b)}</td></tr>' for k, a, b in SH_CMP)
    shoes = f'''<h1>How to choose pickleball shoes: court shoes vs running shoes</h1>
<p class="meta">Can you play pickleball in running shoes? What separates a court shoe, and do you need separate indoor and outdoor pairs? Answers from sports medicine groups and shoe makers, read {sh_checked}. We have not wear-tested or ranked any shoe.</p>
<h2>The short answer</h2>
<ul>
<li><b>Wear a court shoe, not a running shoe.</b> The <a href="{SH_AAPSM}" target="_blank" rel="noopener">American Academy of Podiatric Sports Medicine</a> (AAPSM) says running shoes are built for heel-to-toe movement and are not designed for side-to-side movement, pivoting or spinning. A <a href="{SH_CSMR}" target="_blank" rel="noopener">2020 review in <i>Current Sports Medicine Reports</i></a> says proper court shoes are a must for pickleball.</li>
<li><b>A pickleball shoe or a tennis shoe both work.</b> <a href="{SH_SELKIRK}" target="_blank" rel="noopener">Selkirk</a> calls tennis shoes the best option if you skip pickleball-specific shoes, because the movements are similar.</li>
<li><b>Match the sole to the court.</b> Softer gum-rubber soles for indoor floors, harder rubber for outdoor asphalt and concrete (Selkirk, ASICS).</li>
</ul>
<h2>Court shoes vs running shoes</h2>
<p>Pickleball is played in short bursts: shuffles along the kitchen line, lunges for dinks and quick stops. The AAPSM lists the features that make court shoes different. The <a href="{SH_AAOS}" target="_blank" rel="noopener">American Academy of Orthopaedic Surgeons</a> (AAOS) adds that court shoes have a solid tread and are designed to provide stability in all directions.</p>
<div class="tbl"><table><thead><tr><th></th><th>Court shoe (pickleball, tennis)</th><th>Running shoe</th></tr></thead><tbody>{cmp_rows}</tbody></table></div>
<p>In an <a href="{SH_AMA}" target="_blank" rel="noopener">American Medical Association Q&amp;A</a>, Atlantic Health sports medicine physician Christopher Wu, MD, says tennis shoes have firmer outsoles for cutting and pivoting, while a running shoe "likely will have more cushioning, but not as much support, especially when you're making lateral movements." He also says that "most importantly, a shoe should be comfortable."</p>
<p>The <i>Current Sports Medicine Reports</i> review (Vitale and Liu, 2020) notes there are no evidence-based equipment studies for pickleball yet, so its advice comes from the authors' clinical experience. It still recommends court shoes, not running sneakers, for all players because of injury risk.</p>
<h2>Indoor vs outdoor pickleball shoes</h2>
<ul>
<li><b>Indoor (gym floors, hardwood):</b> Selkirk says indoor shoes use softer materials such as gum rubber, which grips while protecting the floor. <a href="{SH_ASICS}" target="_blank" rel="noopener">ASICS</a> says the tough rubber on outdoor shoes is likely to leave scuff marks on hardwood.</li>
<li><b>Outdoor (asphalt, concrete):</b> both makers say outdoor shoes use harder, stronger rubber to handle gritty court surfaces.</li>
<li><b>One pair for both?</b> ASICS says you can wear indoor shoes outside, but the soft rubber wears down faster on asphalt. Selkirk says two pairs are worth considering depending on how much you play, but a pickleball-specific shoe can handle both.</li>
</ul>
<p>Balls change indoors and outdoors too. See <a href="indoor-vs-outdoor-pickleball-balls.html">indoor vs outdoor pickleball balls</a>.</p>
<h2>What to look for</h2>
<ul>
<li><b>Lateral support:</b> a supportive upper or reinforced side walls (ASICS); sides built up on the inside and outside of the shoe (AAPSM).</li>
<li><b>Traction that fits your court:</b> see indoor vs outdoor above.</li>
<li><b>Cushioning:</b> ASICS points to shock absorption for the running, jumping and turning in a match.</li>
<li><b>A heel that stays put:</b> the AAOS says the heel counter, the back of the shoe, should grip your heel.</li>
<li><b>Fit and comfort:</b> Selkirk's checklist covers toe room, heel fit, width and weight.</li>
</ul>
<h2>How to try them on</h2>
<p>From the AAOS shoe-buying tips:</p>
<ul>
<li>Shop at the end of the day or after a workout, because feet swell during the day.</li>
<li>Wear the socks you play in.</li>
<li>Leave at least a half inch between your longest toe and the tip of the shoe, with room to wiggle your toes.</li>
<li>Lace them up fully, try on both shoes and walk on more than one surface.</li>
<li>If you play one sport more than two times a week, buy a shoe made for that sport.</li>
</ul>
<h2>When to replace them</h2>
<p>Selkirk says there is no single answer: it depends on how often and how long you play, your playing style and whether you play indoors or outdoors, so pickleball shoes can last from a few months to a few years. The AAOS adds that cushioning can become less effective over time, even in shoes that have sat unused on a shelf.</p>
<p>Shopping for men's models? See <a href="../best-mens-pickleball-shoes.html">best men's pickleball shoes</a>, a list of men's pickleball shoes chosen from maker product pages, with dated maker list prices.</p>
<h2>Shoe discount codes</h2>
<p>{f"These brands have a tracked discount code whose terms mention shoes: {shoe_links}. Each brand page shows the code, its source and the terms." if shoe_links else "Check the brand pages on our discount code list for codes that cover shoes."} Check the terms before you buy.</p>
<p>New player? Start with <a href="pickleball-rules-for-beginners.html">pickleball rules for beginners</a>, <a href="how-to-dink.html">how to dink</a> and <a href="how-to-choose-a-paddle.html">how to choose a paddle</a>. USA Pickleball pairs court shoes with eye protection in its safety tips: see <a href="pickleball-eye-protection.html">pickleball eye protection</a>.</p>
{money_links()}
{shoe_faq_html}
{sources([("AAPSM: Footwear – Court Sport Shoes", SH_AAPSM, f"American Academy of Podiatric Sports Medicine, read {sh_checked}"),
          ("AAOS OrthoInfo: Athletic Shoes", SH_AAOS, f"American Academy of Orthopaedic Surgeons, read {sh_checked}"),
          ("AMA: What doctors want patients to know about preventing pickleball injuries", SH_AMA, "Sara Berg, with Christopher Wu, MD"),
          ("Vitale K, Liu S. Pickleball: Review and Clinical Recommendations for this Fast-growing Sport", SH_CSMR, "Current Sports Medicine Reports, 2020;19(10):406-413"),
          ("ASICS: A Guide to Pickleball Shoes", SH_ASICS, "August 15, 2024"),
          ("Selkirk: Pickleball shoe FAQ", SH_SELKIRK, "Jaclyn Brandt, August 6, 2024")])}
{more("guides/how-to-choose-pickleball-shoes.html")}'''
    page("guides/how-to-choose-pickleball-shoes.html", "How to choose pickleball shoes: court vs running shoes", shoes,
         "Can you play pickleball in running shoes? Court shoes vs running shoes, indoor vs outdoor soles, and fit tips, from the AAOS, AAPSM, AMA and shoe makers.",
         fresh={"cmp": SH_CMP, "faq": shoe_faq, "brands": shoe_brands},
         schema=[shoe_faq_ld])

    # ----- Pickleball court dimensions (Nov 3, 2026) -----
    # Evergreen. Measurements come from the 2026 USA Pickleball Official Rulebook (Section 3), USA Pickleball's
    # court construction page and its court layout diagram, and the ITF 2026 Rules of Tennis, all read on CD_CHECKED.
    # Square-foot totals and the tennis comparison are our own arithmetic from those numbers.
    CD_CHECKED = "2026-11-03"
    cd_checked = _dt.date.fromisoformat(CD_CHECKED).strftime("%B %-d, %Y")
    CD_CONSTR = "https://usapickleball.org/construction/"
    CD_DIAGRAM = "https://usapickleball.org/wp-content/uploads/2025/09/court-construction-layout-diagram.jpg"
    CD_MANUAL = "https://usapickleball.org/construction/manual/"
    CD_ITF = "https://www.itftennis.com/media/7221/2026-rules-of-tennis-english.pdf"
    CD_SPEC = [
        ("Court (singles and doubles)", "20 ft x 44 ft", "6.10 m x 13.41 m", "Rule 3.A.1"),
        ("Non-volley zone (kitchen), each side", "7 ft deep x 20 ft wide", "2.13 m deep", "Rule 3.A.4.c"),
        ("Service court, each", "10 ft wide x 15 ft deep", "", "USA Pickleball court diagram"),
        ("Line width", "2 in", "5.08 cm", "Rule 3.A.4.e"),
        ("Net height at the sidelines", "36 in (+/- 1/4 in)", "91.44 cm", "Rule 3.B.6"),
        ("Net height at the center", "34 in (+/- 1/4 in)", "86.36 cm", "Rule 3.B.7"),
        ("Net post spacing (inside to inside)", "22 ft (+/- 1 in)", "6.71 m", "Rule 3.B.2"),
        ("Net post diameter (max)", "3 in", "7.62 cm", "Rule 3.B.2"),
        ("Net length (min)", "21 ft 9 in", "6.63 m", "Rule 3.B.3"),
        ("Net height, bottom edge to top (min)", "30 in", "76.2 cm", "Rule 3.B.3"),
        ("Corner-to-corner diagonal", "48 ft 4 in (+/- 3/4 in)", "", "USA Pickleball court diagram"),
    ]
    CD_AREA = [
        ("The court itself", "20 x 44 ft", "6.10 x 13.41 m", "880"),
        ("Minimum playing surface", "30 x 60 ft", "9.14 x 18.29 m", "1,800"),
        ("New construction (recommended)", "34 x 64 ft", "10.36 x 19.5 m", "2,176"),
        ("Tournament play (recommended)", "34 x 64 ft", "10.36 x 19.5 m", "2,176"),
        ("Stadium court (recommended)", "50 x 80 ft", "15.24 x 24.38 m", "4,000"),
    ]
    CD_TOL = [
        ("Net line to outside of the kitchen line", "7 ft", "+/- 1/8 in"),
        ("Net line to outside of the baseline", "22 ft", "+/- 1/4 in"),
        ("Outside sideline to outside sideline", "20 ft", "+/- 1/4 in"),
        ("Outside sideline to the centerline", "10 ft", "+/- 1/8 in"),
        ("Diagonal, to the outside of the lines", "48 ft 4 in", "+/- 3/4 in"),
    ]
    CD_TENNIS = [
        ("Court length", "44 ft", "78 ft"),
        ("Court width", "20 ft (singles and doubles)", "27 ft singles, 36 ft doubles"),
        ("Net height at center", "34 in", "3 ft (36 in)"),
        ("Net height at the posts/sidelines", "36 in at the sidelines", "3 1/2 ft (42 in) at the posts"),
        ("Front zone", "7 ft non-volley zone (kitchen)", "No volley restriction"),
    ]
    cd_faq = [
        ("What are the dimensions of a pickleball court?",
         "A pickleball court is 20 feet wide and 44 feet long (6.10 m by 13.41 m) for both singles and doubles, per Rule 3.A.1 of the 2026 USA Pickleball Official Rulebook. Measurements are taken to the outside edge of the lines."),
        ("How big is the kitchen on a pickleball court?",
         "The non-volley zone, or kitchen, is 7 feet deep and 20 feet wide on each side of the net (Rule 3.A.4.c). All lines that bound it are part of the zone, so a foot on the kitchen line counts as being in the kitchen."),
        ("How much space do you need for a pickleball court?",
         "The 2026 rulebook sets the minimum playing surface at 30 by 60 feet (about 1,800 square feet). It recommends 34 by 64 feet for new construction and tournament play, and 50 by 80 feet for a stadium court."),
        ("How high is a pickleball net?",
         "36 inches at the sidelines and 34 inches at the center, each within a quarter inch, per Rules 3.B.6 and 3.B.7. If the net has a center strap, the 34-inch measurement includes the strap."),
        ("Are singles and doubles pickleball courts the same size?",
         "Yes. Unlike tennis, pickleball uses the same 20 by 44 foot court for singles and doubles. Mini-singles is also played on a standard court, with only one half of each end in play during a rally."),
        ("How do I check that a court I taped out is square?",
         "Measure the diagonal. USA Pickleball's court layout diagram gives the corner-to-corner diagonal as 48 feet 4 inches, plus or minus 3/4 inch, measured to the outside of the lines. If both diagonals match that, the rectangle is square."),
        ("How does a pickleball court compare to a tennis court?",
         "A tennis court is 78 feet long and 36 feet wide for doubles, per the ITF Rules of Tennis, versus 20 by 44 feet for pickleball. The tennis net is 3 feet high at the center, 2 inches higher than a pickleball net's 34 inches."),
    ]
    cd_faq_html, cd_faq_ld = faq(cd_faq)
    cd_spec_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c) or "—"}</td><td>{e(d)}</td></tr>' for a, b, c, d in CD_SPEC)
    cd_area_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td><td>{e(d)}</td></tr>' for a, b, c, d in CD_AREA)
    cd_tol_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in CD_TOL)
    cd_ten_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in CD_TENNIS)
    court = f'''<h1>Pickleball court dimensions: size, kitchen, net height and layout (2026)</h1>
<p class="meta">Every measurement on this page is from the <a href="{RULES}" target="_blank" rel="noopener">2026 USA Pickleball Official Rulebook</a> (Section 3, Court and Equipment) and USA Pickleball's <a href="{CD_CONSTR}" target="_blank" rel="noopener">court construction page</a> and layout diagram, read {cd_checked}. Square-foot totals are our own math. If you are building a permanent court, use a professional court builder.</p>
<h2>The short answer</h2>
<ul>
<li><b>Court:</b> 20 feet wide by 44 feet long, the same for singles and doubles (Rule 3.A.1).</li>
<li><b>Kitchen:</b> 7 feet deep on each side of the net, the full 20-foot width (Rule 3.A.4.c).</li>
<li><b>Net:</b> 36 inches high at the sidelines, 34 inches at the center (Rules 3.B.6 and 3.B.7).</li>
<li><b>Space you need:</b> at least 30 by 60 feet of playing surface; 34 by 64 feet is recommended for new courts (Rule 3.A.3).</li>
</ul>
<h2>Court measurements</h2>
<p>All measurements are made to the <b>outside edge</b> of the perimeter and kitchen lines (Rule 3.A.2), so the lines are part of the 20 by 44 foot court. The <a href="{CD_DIAGRAM}" target="_blank" rel="noopener">USA Pickleball court diagram</a> shows each service court as 10 feet wide and 15 feet deep: the 22 feet from the net to the baseline, minus the 7-foot kitchen.</p>
<div class="tbl"><table><thead><tr><th>Part</th><th>Imperial</th><th>Metric</th><th>Source</th></tr></thead><tbody>{cd_spec_rows}</tbody></table></div>
<h2>The lines and areas</h2>
<ul>
<li><b>Baselines</b> run parallel to the net at each end. <b>Sidelines</b> run the length of the court (Rules 3.A.4.a and b).</li>
<li><b>The kitchen (non-volley zone)</b> is the 7 by 20 foot area next to the net on each side. All lines that bound it are part of the zone, and the rulebook says it is two-dimensional: it does not extend above the playing surface (Rule 3.A.4.c).</li>
<li><b>The centerline</b> runs from the kitchen line to the baseline and splits the right and left service courts (Rule 3.A.4.d). It does not run through the kitchen.</li>
<li><b>Service courts</b> include their baseline, sideline and the centerline, so a serve landing on any of those lines is in. Because the kitchen line belongs to the kitchen, a serve that lands on it is short (see our <a href="pickleball-rules-for-beginners.html">rules for beginners</a>).</li>
<li><b>Lines</b> should be 2 inches wide and all one color that clearly contrasts with the court (Rule 3.A.4.e).</li>
</ul>
<h2>The net</h2>
<p>The net sits 2 inches lower in the middle than at the sidelines: <b>36 inches</b> where it crosses the outer edge of the sidelines and <b>34 inches</b> at the center, each within a quarter inch. A center strap, placed 10 feet from the outside edge of the sidelines, may be used to pull it down to 34 inches, and the center measurement includes the strap (Rules 3.B.5 to 3.B.7).</p>
<p>The posts should be 22 feet apart, inside to inside, within an inch, and no more than 3 inches in diameter. The net itself should be at least 21 feet 9 inches long and at least 30 inches from bottom edge to top, with a 2-inch white tape binding over a cord or cable along the top (Rules 3.B.2 to 3.B.4). USA Pickleball's diagram recommends the posts sit 12 inches outside each sideline.</p>
<h2>How much space you need</h2>
<p>The court is 880 square feet, but players need room to run behind the baseline and outside the sidelines. Rule 3.A.3 sets the minimum playing surface and lists recommended sizes:</p>
<div class="tbl"><table><thead><tr><th>Purpose</th><th>Feet</th><th>Meters</th><th>Square feet (our math)</th></tr></thead><tbody>{cd_area_rows}</tbody></table></div>
<p>By our math, the minimum 30 by 60 foot area leaves 5 feet on each side of the court and 8 feet behind each baseline. For orientation, USA Pickleball's <a href="{CD_CONSTR}" target="_blank" rel="noopener">construction page</a> says outdoor courts should run north to south so players don't look straight into the sun in the morning or late afternoon.</p>
<h2>Laying out a court: check your measurements</h2>
<p>Taping a temporary court in a gym or driveway? Use the tolerances from USA Pickleball's <a href="{CD_DIAGRAM}" target="_blank" rel="noopener">court layout diagram</a>, all measured to the outside of the lines:</p>
<div class="tbl"><table><thead><tr><th>Measure</th><th>Target</th><th>Tolerance</th></tr></thead><tbody>{cd_tol_rows}</tbody></table></div>
<p>The diagonal is the quick way to check the court is square: if both corner-to-corner measurements come out at 48 feet 4 inches, the corners are right angles. Tape or paint 2-inch lines, then measure the net at the sidelines and the center before you play.</p>
<h2>Pickleball court vs tennis court</h2>
<p>Tennis numbers are from the <a href="{CD_ITF}" target="_blank" rel="noopener">ITF 2026 Rules of Tennis</a>.</p>
<div class="tbl"><table><thead><tr><th></th><th>Pickleball</th><th>Tennis</th></tr></thead><tbody>{cd_ten_rows}</tbody></table></div>
<p>By our math, a pickleball court (880 square feet) is under a third of a doubles tennis court (78 by 36 feet, 2,808 square feet). For the rest of the differences, from the serve to scoring, see <a href="tennis-vs-pickleball.html">tennis vs pickleball</a>. Planning to convert tennis courts? USA Pickleball and the American Sports Builders Association publish a <a href="{CD_MANUAL}" target="_blank" rel="noopener">court construction and maintenance manual</a> with a section on tennis conversions.</p>
<h2>Gear for your court</h2>
<p>Court surface changes the ball you should use: see <a href="indoor-vs-outdoor-pickleball-balls.html">indoor vs outdoor pickleball balls</a>. Gym floor or asphalt also changes your shoes: see <a href="how-to-choose-pickleball-shoes.html">how to choose pickleball shoes</a>. Then learn the shot that lives in that 7-foot zone in <a href="how-to-dink.html">how to dink</a>, and check the <a href="pickleball-rules-cheat-sheet-2026.html">2026 rules cheat sheet</a>.</p>
{money_links()}
{cd_faq_html}
{sources([("USA Pickleball: 2026 Official Rulebook", RULES, f"Section 3, Court and Equipment (Rules 3.A and 3.B), read {cd_checked}"),
          ("USA Pickleball: Pickleball court construction, lighting and shading", CD_CONSTR, f"court dimensions and north-south orientation, read {cd_checked}"),
          ("USA Pickleball: Court construction layout diagram", CD_DIAGRAM, "service court size, line tolerances, diagonal and net post placement"),
          ("USA Pickleball: Court construction and maintenance manual", CD_MANUAL, "USA Pickleball and ASBA manual, 2023 edition"),
          ("ITF: 2026 Rules of Tennis", CD_ITF, f"Rule 1, The Court, read {cd_checked}")])}
{more("guides/pickleball-court-dimensions.html")}'''
    page("guides/pickleball-court-dimensions.html", "Pickleball Court Dimensions: Size, Kitchen and Net Height (2026)", court,
         "Pickleball court dimensions from the 2026 USA Pickleball rulebook: 20 x 44 ft court, 7 ft kitchen, 36/34 in net, 30 x 60 ft minimum space, layout tolerances and tennis comparison.",
         fresh={"checked": CD_CHECKED, "spec": CD_SPEC, "area": CD_AREA, "tol": CD_TOL, "tennis": CD_TENNIS, "faq": cd_faq},
         schema=[cd_faq_ld])

    # ----- Pickleball grip size (Nov 4, 2026) -----
    # Evergreen. Sizing methods and grip options are from Selkirk's grip-size article and grip guide and ARTI's grip-size guide;
    # the grip-alteration rules are from the 2026 USA Pickleball Official Rulebook (Rule 3.D); the Volair table is built from
    # data/paddles.json (maker specs, re-read on volair.com on GR_CHECKED). Nothing here is a playtest or our own sizing chart.
    GR_CHECKED = "2026-11-04"
    gr_checked = _dt.date.fromisoformat(GR_CHECKED).strftime("%B %-d, %Y")
    GR_SLK = "https://www.selkirk.com/blogs/pickleball-education/how-do-i-know-my-pickleball-grip-size"
    GR_SLK_GUIDE = "https://www.selkirk.com/pages/selkirk-grip-guide"
    GR_ARTI = "https://www.playwitharti.com/blogs/news/pickleball-paddle-grip-size-guide-circumference"
    # Regrip section (Dec 17, 2026, Growth-approved target "how to regrip a pickleball paddle"): signs and steps paraphrase
    # Selkirk's "How to replace the grip on a pickleball paddle", read on GR_RG_CHECKED. Overgrip size is ARTI's (above).
    GR_RG_CHECKED = "2026-12-17"
    gr_rg_checked = _dt.date.fromisoformat(GR_RG_CHECKED).strftime("%B %-d, %Y")
    GR_SLK_RG = "https://www.selkirk.com/blogs/selkirk-university/how-to-replace-the-grip-on-a-pickleball-paddle"
    GR_HEIGHT = [("Below 5 ft 3 in (160 cm)", "4 in (10.2 cm)"), ("5 ft 3 in to 5 ft 8 in (160-173 cm)", "4.25 in (10.8 cm)"), ("Above 5 ft 8 in (173 cm)", "4.5 in (11.4 cm)")]
    GR_ARTI_CHART = [("Under 4 in", "4 1/8 in"), ("4 to 4 1/4 in", "4 1/4 in"), ("4 1/4 to 4 1/2 in", "4 3/8 in")]
    GR_SLK_GRIPS = [("Thin Grip", "4 in", "Small hands; about 0.2 oz lighter than the Comfort Grip"),
                    ("Comfort Grip", "4.25 in", "Selkirk's standard grip, \"preferred by most people\""),
                    ("Contour Grip", "4.25 in", "Same size as Comfort, with ridges; recommended for beginners"),
                    ("Double Grip", "4.5 in", "Very large hands; a Comfort Grip over another Comfort Grip, about 0.4 oz heavier on average")]
    gr_vol = [p for p in PP if p["brand"] == "Volair" and p.get("grip")]
    gr_vol.sort(key=lambda p: (p["grip"], p["model"]))
    gr_faq = [
        ("How do I measure my pickleball grip size?",
         "Hold your playing hand palm up with the fingers extended and together. Measure from the middle of the three palm creases to the tip of your ring finger. Selkirk and ARTI both say that number, in inches, is about your grip circumference."),
        ("What is the most common pickleball grip size?",
         "4 1/4 inches. Selkirk's standard Comfort Grip is 4.25 inches and \"preferred by most people\", and ARTI calls 4 1/4 inches the most widely used size."),
        ("Should I size up or down if I'm between grip sizes?",
         "Go smaller. ARTI says to choose the smaller grip and add overgrip, because overgrip can only make a handle bigger. There is no practical way to shrink a grip that is too large."),
        ("How much does an overgrip add?",
         "ARTI says one layer of standard overgrip adds about 1/16 inch to the circumference. Selkirk's Double Grip, a full Comfort Grip wrapped over another, takes its 4.25-inch grip to 4.5 inches."),
        ("Does the index finger test work for pickleball?",
         "Selkirk calls it a myth for pickleball. It says the tennis rule of thumb, fitting an index finger between your fingertips and palm, tends to push players into a bigger grip than is most comfortable."),
        ("Can I change my grip size and still play in sanctioned events?",
         "Yes. The 2026 USA Pickleball rulebook lists changing grip size with inserts, adding or replacing grip wrap, and replacing OEM interchangeable grips as allowed alterations (Rule 3.D.6). The altered paddle must still meet all specifications."),
        ("How do I regrip a pickleball paddle?",
         "Selkirk's steps: cut along the old grip and peel it off, remove leftover adhesive, wipe the handle clean, then start the new grip at the bottom of the handle with its tapered end and wrap it in a spiral, overlapping each layer slightly and pulling it snug. Trim the excess and secure the end with the finishing tape."),
        ("What is the difference between an overgrip and a replacement grip?",
         "An overgrip is a thin wrap that goes on top of the grip already on your paddle. ARTI says one layer adds about 1/16 inch to the circumference. A replacement grip swaps out the cushioned base grip itself, so you remove the old one first."),
        ("When should I replace my pickleball grip?",
         "Selkirk's signs: cracks, tears or worn spots, discoloration or residue, less cushioning, or a paddle that slips or that you keep readjusting in your hand."),
        ("Can I use my height to pick a grip size?",
         "Selkirk publishes a height chart: under 5 ft 3 in, a 4-inch grip; 5 ft 3 in to 5 ft 8 in, 4.25 inches; over 5 ft 8 in, 4.5 inches. It says this is less accurate than measuring your hand."),
    ]
    gr_faq_html, gr_faq_ld = faq(gr_faq)
    gr_h_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a, b in GR_HEIGHT)
    gr_a_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a, b in GR_ARTI_CHART)
    gr_s_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in GR_SLK_GRIPS)
    gr_v_rows = "".join(f'<tr><th scope="row">{alink(p, p["model"])}</th><td>{e(p["grip"])}</td><td>{e(p.get("handle") or "not published")}</td><td>{e(p.get("shape") or "")}</td></tr>' for p in gr_vol)
    _gr_own = __import__("own_codes").own_codes(__import__("json").load(open(__import__("pathlib").Path(__file__).with_name("config.json")))).get("Volair")
    gr_code = (f'<p>Our own Volair code <b>{e(_gr_own["code"])}</b> takes {e(_gr_own["discount"])} at checkout on volair.com. '
               f'{e(__import__("own_codes").earn_line(_gr_own))} Details: <a href="../discount-codes/volair.html">Volair promo code</a>.</p>') if _gr_own else ""
    gr_vol_html = (f'''<h2>Grip sizes on Volair paddles</h2>
<p>Most makers list a single stock grip size, so check the spec before you buy. Volair publishes grip circumference and handle length for each paddle. These are the paddles in our database, with the numbers from each paddle's page on volair.com (re-read {gr_checked}):</p>
<div class="tbl"><table><thead><tr><th>Volair paddle</th><th>Grip circumference</th><th>Handle length</th><th>Shape</th></tr></thead><tbody>{gr_v_rows}</tbody></table></div>
<p>By that list, the Forza paddles and the V.1F/ XL-W list 4.15 inches and the CMD paddles 4.125, just under the common 4 1/4. Smaller grips like these can be built up with overgrip. The Pro and Mach 2 paddles list 4.25 inches in 14mm and 4.3 inches in 16mm.</p>
{gr_code}''') if gr_vol else ""
    grip = f'''<h1>Pickleball grip size: how to measure your hand, pick a grip and regrip your paddle (2026)</h1>
<p class="meta">Sizing methods and charts are from paddle makers <a href="{GR_SLK}" target="_blank" rel="noopener">Selkirk</a> and <a href="{GR_ARTI}" target="_blank" rel="noopener">ARTI</a>. Grip alteration rules are from the <a href="{RULES}" target="_blank" rel="noopener">2026 USA Pickleball Official Rulebook</a>. All read {gr_checked}. Regrip steps are from <a href="{GR_SLK_RG}" target="_blank" rel="noopener">Selkirk</a>, read {gr_rg_checked}. This is not medical advice. If you have arm pain, see a doctor.</p>
<h2>The short answer</h2>
<ul>
<li><b>Measure:</b> palm up, fingers together. Measure from the middle palm crease to the tip of your ring finger. That number, in inches, is about your grip circumference (Selkirk, ARTI).</li>
<li><b>Most players:</b> 4 1/4 inches is the common starting size.</li>
<li><b>Between sizes:</b> go smaller and add overgrip (ARTI).</li>
<li><b>Legal:</b> grip wrap and grip-size inserts are allowed alterations under the 2026 rulebook (Rule 3.D.6).</li>
<li><b>Regrip:</b> cut off the old grip, clean the handle, wrap the new one from the bottom with a slight overlap, then trim and tape (Selkirk).</li>
</ul>
<h2>Why grip size matters</h2>
<p>Grip size is the <b>circumference</b> of the handle, measured around it in inches. Selkirk says a grip that is too small makes you squeeze the paddle harder than you need to, and one that is too big makes you strain for control. Over time, either one can tire your hand and arm. ARTI adds that an oversized grip limits the wrist movement you use for spin and soft shots at the kitchen.</p>
<h2>How to measure your grip size (the ruler test)</h2>
<ol>
<li>Hold your playing hand palm up, fingers extended and pressed together.</li>
<li>Find the <b>middle</b> of the three palm creases. Selkirk calls it the bottom lateral crease. ARTI calls it the horizontal line across the center of your palm, <i>not</i> the crease just below your fingers.</li>
<li>Measure from that crease to the tip of your <b>ring finger</b> with a ruler marked in inches.</li>
</ol>
<p>Selkirk says the result "will be somewhere between 4 and 5 inches" and should be your grip circumference. ARTI turns it into a size with this chart:</p>
<div class="tbl"><table><thead><tr><th>Your measurement</th><th>ARTI's suggested grip</th></tr></thead><tbody>{gr_a_rows}</tbody></table></div>
<p>ARTI calls its chart "a starting point, not a verdict." Selkirk says the best check is court time with the paddle.</p>
<h2>No ruler? Selkirk's height chart</h2>
<div class="tbl"><table><thead><tr><th>Height</th><th>Grip size</th></tr></thead><tbody>{gr_h_rows}</tbody></table></div>
<p>Selkirk says height is less accurate than measuring your hand.</p>
<h2>Skip the index finger test</h2>
<p>Tennis players are often told to fit their other index finger between the fingertips and palm while holding the handle. Selkirk calls this a myth for pickleball: it tends to push players into a bigger grip than is most comfortable. Coming from tennis, a slightly bigger grip may still feel right to you.</p>
<h2>Grip size names: small, medium, large</h2>
<p>Size names aren't standard, so go by the number. Selkirk's grip options:</p>
<div class="tbl"><table><thead><tr><th>Selkirk grip</th><th>Circumference</th><th>Notes</th></tr></thead><tbody>{gr_s_rows}</tbody></table></div>
<p>ARTI lists 4 1/8 inches as small, 4 1/4 as medium and 4 3/8 as large. It says a 4 1/2-inch grip is uncommon in pickleball.</p>
<h2>Overgrips: the easy way to size up</h2>
<p>ARTI says one layer of standard overgrip adds about 1/16 inch to the circumference. It also absorbs sweat and is cheap to replace. That only works in one direction: you can build a small grip up, but you can't make a big grip smaller. That's why ARTI says to go smaller when you're between sizes. Selkirk adds that grips change size over time as they wear down or swell with moisture, so check yours now and then.</p>
<p>Under the <a href="{RULES}" target="_blank" rel="noopener">2026 USA Pickleball rulebook</a>, adding or replacing grip wrap (Rule 3.D.6.h), changing grip size with inserts (3.D.6.g) and replacing OEM interchangeable grips (3.D.6.d) are allowed alterations. The altered paddle still has to meet all specifications. The rulebook also says decals and tape on the paddle face can't extend more than 1 inch above the top of the grip (Rule 3.D.7).</p>
<h2>How to regrip a pickleball paddle</h2>
<p>There are two ways to refresh a handle. An <b>overgrip</b> is a thin wrap that goes on top of the grip that's already there, so there's nothing to remove, and ARTI says each layer adds about 1/16 inch. A <b>replacement grip</b> swaps out the cushioned base grip itself. Use it when the original is worn out, or when you want to start over at the stock size.</p>
<p><a href="{GR_SLK_RG}" target="_blank" rel="noopener">Selkirk</a> lists the signs that a grip needs replacing:</p>
<ul>
<li>Cracks, tears or worn spots, especially where your hand sits, or discoloration and leftover residue.</li>
<li>Less cushioning, so long sessions feel less comfortable.</li>
<li>A paddle that slips in your hand, or that you keep readjusting.</li>
</ul>
<h3>Replacing the grip, step by step</h3>
<p>These are Selkirk's steps for a replacement grip:</p>
<ol>
<li><b>Remove the old grip.</b> Cut along its length with a utility knife or scissors and peel it off. Clear away any chunks of adhesive so the new grip sits flat.</li>
<li><b>Clean the handle.</b> Wipe off dirt, sweat and debris with a damp cloth.</li>
<li><b>Prepare the new grip.</b> Take off any plastic wrapping and stickers, and roll it out flat so it isn't twisted or creased.</li>
<li><b>Find the tapered end.</b> Many replacement grips have one. That's the end you start with.</li>
<li><b>Wrap it.</b> Peel off the protective strip, start at the bottom of the handle and wrap in a spiral, overlapping each layer slightly and keeping firm, even pressure.</li>
<li><b>Trim the excess</b> at the top and bottom. Selkirk suggests angling the top cut so it's parallel to the bottom of the handle for a cleaner finish.</li>
<li><b>Tape the end</b> with the finishing tape that comes in the package.</li>
</ol>
<p>If a section goes on uneven, Selkirk says to pull the grip back and redo it. After you're done, check the size: a new base grip brings the handle back to roughly stock size, and every overgrip layer on top adds about 1/16 inch (ARTI). Under the 2026 rulebook, adding or replacing grip wrap is an allowed alteration (Rule 3.D.6.h).</p>
<h2>Handle length is a separate number</h2>
<p>Circumference is how thick the handle is. Handle length is how long it is. Selkirk says handles are usually around 4.5 inches long, and a longer handle helps if you hit two-handed shots. The paddle as a whole is capped by Rule 3.D.2: length plus width can't exceed 24 inches, and length can't exceed 17 inches, so a longer handle means less face. For the rest of the spec sheet, see <a href="paddle-weight-and-core.html">paddle weight and core</a> and <a href="how-to-choose-a-paddle.html">how to choose a paddle</a>.</p>
{gr_vol_html}
<h2>Next steps</h2>
<p>Still choosing a paddle? Try the <a href="../paddle-quiz.html">paddle quiz</a> or the <a href="best-paddles-under-100.html">best paddles under $100</a>. If your paddle feels different than it used to, check <a href="is-my-paddle-dead.html">core crush signs</a>.</p>
{money_links()}
{gr_faq_html}
{sources([("Selkirk: How do I find my pickleball paddle grip size?", GR_SLK, f"ruler test, height chart, sizing effects, handle length, read {gr_checked}"),
          ("Selkirk: Grip guide", GR_SLK_GUIDE, f"Thin, Comfort, Contour and Double Grip sizes and weights, index finger test, read {gr_checked}"),
          ("Selkirk: How to replace the grip on a pickleball paddle", GR_SLK_RG, f"signs of a worn grip, seven regrip steps, read {gr_rg_checked}"),
          ("ARTI Pickleball: Pickleball paddle grip size guide", GR_ARTI, f"measurement chart, size names, overgrip adds about 1/16 inch, read {gr_checked}"),
          ("USA Pickleball: 2026 Official Rulebook", RULES, f"Rules 3.D.2 (dimensions), 3.D.6 (allowable alterations) and 3.D.7, read {gr_checked}"),
          ("Volair product pages (one per paddle, linked from each paddle page)", "https://volair.com/", f"grip circumference and handle length for each paddle listed, re-read {gr_checked}")])}
{more("guides/pickleball-grip-size.html")}'''
    page("guides/pickleball-grip-size.html", "Pickleball Grip Size Chart: Measure, Overgrip and Regrip (2026)", grip,
         "Find your pickleball grip size with the ruler test and sizing charts, then regrip your paddle step by step: overgrip vs replacement grip, and the grip rules.",
         fresh={"checked": GR_CHECKED, "regrip": GR_RG_CHECKED, "height": GR_HEIGHT, "arti": GR_ARTI_CHART, "selkirk": GR_SLK_GRIPS,
                "volair": [[p["model"], p["grip"], p.get("handle")] for p in gr_vol], "faq": gr_faq},
         schema=[gr_faq_ld])

    # ----- Pickleball drills (Nov 5, 2026) -----
    # Evergreen. Every drill below is described from the linked source page, read on DR_CHECKED: USA Pickleball's
    # "Top Four Pickleball Drills Anyone Can Do" and third-shot article, PlayPickleball's 2-person drills (Barrett and Danea Bass),
    # and pickleball.com's wall-drill piece with pro Ava Ignatowich. Wall tape heights come from the 2026 rulebook (our court guide).
    # No invented rep targets: counts appear only where the source gives them.
    DR_CHECKED = "2026-11-05"
    dr_checked = _dt.date.fromisoformat(DR_CHECKED).strftime("%B %-d, %Y")
    DR_USAP = "https://usapickleball.org/pickleball-skills/level-one/top-four-pickleball-drills/"
    DR_USAP3 = "https://usapickleball.org/pickleball-skills/level-three/mastering-the-third-shot-in-pickleball/"
    DR_PP = "https://playpickleball.com/pickleball-drills-2-people/"
    DR_WALL = "https://pickleball.com/learn/the-best-pickleball-wall-drills-with-ava-ignatowich"
    DR_TABLE = [
        ("Down the Link Dink Game", "2", "Dink control, patience, when to attack", "USA Pickleball"),
        ("Two Tap Drill", "2", "Soft hands, volley control", "USA Pickleball"),
        ("Cross Court Drops", "2", "Third shot drop from the baseline", "USA Pickleball"),
        ("Serving From a Basket", "1", "Serve consistency and depth", "USA Pickleball"),
        ("Dink Dink Bang", "2", "Dinks, speed-ups, resets", "PlayPickleball"),
        ("Fast Hands", "2", "Hand speed at the net", "PlayPickleball"),
        ("Slinky", "2", "Shots from every part of the transition zone", "PlayPickleball"),
        ("Work-Up", "2", "Getting from the baseline to the kitchen", "PlayPickleball"),
        ("Skinny Singles", "2", "Game play on half the court", "PlayPickleball"),
        ("Wall dinks, fast hands and drives", "1", "Feel, reflexes, cardio", "Ava Ignatowich via pickleball.com"),
    ]
    dr_faq = [
        ("What are the best pickleball drills for beginners?",
         "USA Pickleball's four drills \"anyone can do\" are the Down the Link Dink Game, the Two Tap Drill, Cross Court Drops and Serving From a Basket. Together they cover dinking, soft hands, the third shot drop and the serve."),
        ("How do you do the Two Tap Drill?",
         "Stand at the kitchen line across from a partner and volley back and forth. Each time the ball comes to you, tap it up to yourself once, then hit it back. USA Pickleball says it builds soft hands, ball control, reaction time and volley consistency."),
        ("How many drop shots should I hit in a row?",
         "In USA Pickleball's Cross Court Drops drill, the goal is 10 to 20 successful drops in a row from behind the baseline before you switch sides with your partner. Don't move forward after the drop during the drill."),
        ("Can I practice pickleball alone?",
         "Yes. USA Pickleball's Serving From a Basket drill needs only you and a basket of balls. A wall works too: pro Ava Ignatowich told pickleball.com she gets far more reps at a wall and spends most of that time on fast hands, alternating forehands and backhands."),
        ("What is the Skinny Singles drill?",
         "It's singles played on half of each side of the court, scored like a regular game to 11. PlayPickleball calls it the drill that's most like a real game when you only have two people."),
        ("How high should the net line be for wall practice?",
         "The 2026 USA Pickleball rulebook sets the net at 36 inches at the sidelines and 34 inches at the center, so a strip of tape at 34 to 36 inches is a fair stand-in. See our court dimensions guide for the full layout."),
    ]
    dr_faq_html, dr_faq_ld = faq(dr_faq)
    dr_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td><td>{e(d)}</td></tr>' for a, b, c, d in DR_TABLE)
    drills = f'''<h1>Pickleball drills: 10 drills for beginners, partners and solo practice (2026)</h1>
<p class="meta">Each drill is described from its source: <a href="{DR_USAP}" target="_blank" rel="noopener">USA Pickleball</a>, <a href="{DR_PP}" target="_blank" rel="noopener">PlayPickleball</a> (Barrett and Danea Bass) and <a href="{DR_WALL}" target="_blank" rel="noopener">pickleball.com</a> (pro Ava Ignatowich). All read {dr_checked}. Rep targets appear only where the source gives one.</p>
<h2>The short answer</h2>
<ul>
<li><b>New to drilling:</b> start with USA Pickleball's four basics: a dink game, the Two Tap Drill, cross-court drops and serving from a basket.</li>
<li><b>Two players, more pace:</b> add Dink Dink Bang, Fast Hands, Slinky, Work-Up and Skinny Singles.</li>
<li><b>No partner:</b> serve from a basket, or hit against a wall.</li>
</ul>
<p>USA Pickleball says drilling is "the fastest and most effective way to improve," and that even a few minutes of drills before games can make a noticeable difference.</p>
<h2>All 10 drills at a glance</h2>
<div class="tbl"><table><thead><tr><th>Drill</th><th>Players</th><th>What it works on</th><th>Source</th></tr></thead><tbody>{dr_rows}</tbody></table></div>
<h2>USA Pickleball's four drills anyone can do</h2>
<h3>1. Down the Link Dink Game</h3>
<p>Stand at the kitchen line directly across from your partner and play on half the court only. One player feeds a dink, and the return must also be a dink. After that, anything goes: speed-ups, lobs, volleys or more dinks, as long as the ball stays on your half. USA Pickleball suggests playing best two out of three games to 5 points, then switching sides. It builds dink control and teaches when to attack. New to the shot? Read <a href="how-to-dink.html">how to dink</a> first.</p>
<h3>2. Two Tap Drill</h3>
<p>From the kitchen line, volley back and forth with your partner. When the ball comes to you, tap it up to yourself once before you send it back. The goal is a steady rally at a pace you control. USA Pickleball lists soft hands, ball control, reaction time and volley consistency as what it improves.</p>
<h3>3. Cross Court Drops</h3>
<p>Your partner stands at the kitchen line. You stand behind the baseline, cross-court. Hit drop shots to your partner, who returns the ball deep to your baseline. The key rule: don't move forward after your shot. Stay back and keep hitting drops. Aim for 10 to 20 good drops in a row, then switch. In a game, the drop is the soft third shot that buys you time to move up. USA Pickleball's <a href="{DR_USAP3}" target="_blank" rel="noopener">third shot guide</a> suggests going cross-court because that path crosses the lowest part of the net. Full technique, drop vs drive and more drills: <a href="third-shot-drop.html">third shot drop guide</a>.</p>
<h3>4. Serving From a Basket</h3>
<p>Take a basket of balls and serve from one side until it's empty, focusing on consistency and placement. Collect the balls and repeat from the other side. This is the one you can do alone. Need a refresher on where a legal serve has to land? See the <a href="pickleball-rules-for-beginners.html">rules for beginners</a>, or our guide on <a href="how-to-serve-in-pickleball.html">how to serve in pickleball</a> for technique and where to aim.</p>
<h2>Five 2-person drills from PlayPickleball</h2>
<h3>5. Dink Dink Bang</h3>
<p>Both players at the kitchen line. Hit three dinks, then the fourth shot is a speed-up and the fifth is a reset, then go back to dinking. The pattern is "dink, dink, dink, bang, reset," and PlayPickleball says it covers almost every kitchen-line shot. For the soft block after the bang, see <a href="pickleball-reset.html">how to hit a reset</a>. Facing hard hitters in games? See <a href="how-to-beat-a-banger.html">how to beat a banger</a>.</p>
<h3>6. Fast Hands</h3>
<p>Volley back and forth from the kitchen line, aiming at each other's hips. Both players then step one step into the kitchen and keep volleying, adding a step at a time until someone faults. It's a drill, not a game: in a real point, you can't volley while you're touching the kitchen. PlayPickleball says the ball seems much slower once you're back at the line.</p>
<h3>7. Slinky</h3>
<p>Your partner stays put at the kitchen line. You hit three dinks, step back, hit three more shots, and keep stepping back three shots at a time until you reach the baseline. Then work your way forward the same way. The point is to hit from every part of the transition zone.</p>
<h3>8. Work-Up</h3>
<p>One player at the kitchen line feeds to the other at the baseline. The baseline player tries to work up to the kitchen while the net player tries to keep them back, then they play out the point. Start over after each fault. PlayPickleball says it works your drives, drops and speed-ups. Moving up is also the time to practice your <a href="pickleball-split-step.html">split step</a>.</p>
<h3>9. Skinny Singles</h3>
<p>Play singles using only half of each side of the court, scored like a regular game to 11. PlayPickleball calls it the drill that's most like a real game when there are just two of you.</p>
<h2>10. Solo: wall drills from a pro</h2>
<p>Pro Ava Ignatowich told pickleball.com that at a wall she gets far more reps than in practice play, where she feels she hits "only about 25% of the shots." Her routine, as pickleball.com describes it:</p>
<ul>
<li><b>Dinks first.</b> Hit low, soft shots to warm up, watching the ball hit the sweet spot. You can't see where the balls would land, so this is about feel.</li>
<li><b>Speed-ups and resets.</b> In the middle of a dink rally, speed up into the wall, then block the return so it comes back soft.</li>
<li><b>Fast hands.</b> Most of her wall time goes here: alternate forehand and backhand. Step closer to make it faster, or back to make it easier.</li>
<li><b>Drives for cardio.</b> Get low and hit through the ball, aiming slightly left or right so you have to move sideways.</li>
</ul>
<p>For a net line, put tape on the wall between 34 and 36 inches high. The 2026 rulebook sets the net at 36 inches at the sidelines and 34 at the center (see <a href="pickleball-court-dimensions.html">pickleball court dimensions</a>).</p>
<h2>Gear for practice</h2>
<p>A handful of balls is all most drills need, but match them to your court: <a href="indoor-vs-outdoor-pickleball-balls.html">indoor vs outdoor balls</a>. Court shoes matter more when you're moving side to side for an hour: see <a href="how-to-choose-pickleball-shoes.html">how to choose pickleball shoes</a>. If your hand tires fast, check your <a href="pickleball-grip-size.html">grip size</a>.</p>
{money_links()}
{dr_faq_html}
{sources([("USA Pickleball: Top Four Pickleball Drills Anyone Can Do", DR_USAP, f"Down the Link Dink Game, Two Tap Drill, Cross Court Drops, Serving From a Basket, read {dr_checked}"),
          ("USA Pickleball: Mastering the Third Shot in Pickleball", DR_USAP3, f"drop vs drive, cross-court drops over the lowest part of the net, read {dr_checked}"),
          ("PlayPickleball: 5 simple pickleball drills for 2 people (Barrett and Danea Bass)", DR_PP, f"Dink Dink Bang, Fast Hands, Slinky, Work-Up, Skinny Singles, read {dr_checked}"),
          ("pickleball.com: The best pickleball wall drills with Ava Ignatowich", DR_WALL, f"wall dinks, speed-ups and resets, fast hands, drives, read {dr_checked}"),
          ("USA Pickleball: 2026 Official Rulebook", RULES, f"net height and the non-volley zone (kitchen) volley rule, read {dr_checked}")])}
{more("guides/pickleball-drills.html")}'''
    page("guides/pickleball-drills.html", "Pickleball Drills: 10 Drills for Beginners, Partners and Solo (2026)", drills,
         "10 pickleball drills from USA Pickleball, PlayPickleball and pro Ava Ignatowich: dinking, Two Tap, cross-court drops, serving, Skinny Singles and solo wall drills.",
         fresh={"checked": DR_CHECKED, "table": DR_TABLE, "faq": dr_faq},
         schema=[dr_faq_ld])

    # ----- Pickleball kitchen / NVZ rules (Nov 6, 2026) -----
    # Evergreen deep-dive for the approved P3 target. Every rule number and paraphrase below was read from the
    # 2026 USA Pickleball Official Rulebook PDF, the Basic Rules Summary PDF, and USA Pickleball's rules-summary
    # and how-to-play pages on KV_CHECKED. Court size cross-checks our court-dimensions guide (Rule 3.A.4.c).
    KV_CHECKED = "2026-11-06"
    kv_checked = _dt.date.fromisoformat(KV_CHECKED).strftime("%B %-d, %Y")
    KV_SUM_PAGE = "https://usapickleball.org/rules/summary/"
    KV_HOW = "https://usapickleball.org/pickleball-skills/level-one/how-to-play-pickleball/"
    KV_FAULTS = [
        ("Contact while volleying", "11.A.1", "You, your paddle, clothing, or anything else touching you (including your partner) touches the NVZ during the volley"),
        ("Momentum after a volley", "11.A.2", "The volley's momentum carries you into contact with the NVZ, or into something already touching it, even after the ball is dead"),
        ("Volley before exiting", "11.A.3", "After you touched the NVZ, you volley again before both feet are completely outside it on the playing surface"),
        ("Serve into the kitchen", "7.E.2 / 8.C", "A serve that lands in the NVZ, or on the NVZ line, is short and a fault"),
    ]
    kv_faq = [
        ("What are the pickleball kitchen rules?",
         "The kitchen is the non-volley zone: 7 feet deep by 20 feet wide on each side of the net (Rule 3.A.4.c). You may stand in it. You may not volley while you, or anything in contact with you, are touching it. Momentum from a volley that carries you into the zone is also a fault (Section 11)."),
        ("Can you stand in the kitchen in pickleball?",
         "Yes. USA Pickleball's rules summary says a player may legally be in the non-volley zone any time other than when volleying a ball. After a bounce, you can step in to play the ball. Standing there while not volleying is legal; volleying while touching it is not."),
        ("Is the kitchen line part of the kitchen?",
         "Yes. Rule 3.A.4.c says all lines that bound the non-volley zone are part of the zone. A toe on the kitchen line counts as being in the kitchen for a volley."),
        ("Is a paddle touch in the kitchen a fault?",
         "Yes, if it happens during the act of volleying. Rule 11.A.1 faults a volleying player when anything that has contact with that player — paddle, clothing, hat, or partner — contacts the non-volley zone."),
        ("Does momentum into the kitchen count after the ball is dead?",
         "Yes. Rule 11.A.2 says a volleying player's momentum that causes contact with the non-volley zone is a fault even after the ball becomes dead. Rule 9.B.1 calls out this momentum exception to the usual live-ball-only fault rule."),
        ("Is a serve that lands on the kitchen line in or out?",
         "Out. The rules summary and Rule 8.C say a serve that contacts the non-volley zone line is short and a fault. Other balls that touch a line are in."),
        ("Do I have to leave the kitchen before I can volley again?",
         "Yes. Rule 11.A.3: after contacting the non-volley zone, you may not volley until both feet have contacted the playing surface completely outside the zone."),
    ]
    kv_faq_html, kv_faq_ld = faq(kv_faq)
    kv_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in KV_FAULTS)
    kitchen = f'''<h1>Pickleball kitchen rules: NVZ faults, paddle touch and momentum (2026)</h1>
<p class="meta">Paraphrased from the <a href="{RULES}" target="_blank" rel="noopener">2026 USA Pickleball Official Rulebook</a>, the <a href="{RULES_SUM}" target="_blank" rel="noopener">Basic Rules Summary</a>, and USA Pickleball's <a href="{KV_SUM_PAGE}" target="_blank" rel="noopener">rules summary</a> and <a href="{KV_HOW}" target="_blank" rel="noopener">how to play</a> pages, all read {kv_checked}. The rulebook wins if we ever disagree.</p>
<h2>The short answer</h2>
<ul>
<li><b>What it is:</b> the non-volley zone (NVZ), nicknamed the kitchen — 7 feet deep by 20 feet wide on each side of the net (Rule 3.A.4.c).</li>
<li><b>The real rule:</b> you may stand in it. You may not volley while touching it, including its lines.</li>
<li><b>Connected contact counts:</b> paddle, clothing, hat, or partner contact during a volley is the same fault (Rule 11.A.1).</li>
<li><b>Momentum counts:</b> if a volley carries you into the kitchen, it is a fault even after the ball is dead (Rule 11.A.2).</li>
<li><b>Serve short:</b> a serve that lands in the kitchen or on the kitchen line is a fault (Rules 7.E.2 and 8.C).</li>
</ul>
<h2>What the kitchen is</h2>
<p>Rule 3.A.4.c defines each non-volley zone as the 7-foot by 20-foot (2.13 m by 6.08 m) area next to the net. The NVZ lines run parallel to the net, 7 feet out, between the sidelines. <b>All lines that bound the zone are part of the zone</b>, so a foot or paddle on the kitchen line is contact with the kitchen. The rulebook also says the zone is two-dimensional: it does not extend above the playing surface. Full court layout: <a href="pickleball-court-dimensions.html">pickleball court dimensions</a>.</p>
<p>USA Pickleball's how-to-play page calls the NVZ the 14-foot area around the net (7 feet on each side) and notes the nickname "Kitchen." Beginner overview: <a href="pickleball-rules-for-beginners.html">pickleball rules for beginners</a>.</p>
<h2>When standing in the kitchen is legal</h2>
<p>The Basic Rules Summary is blunt: a player may legally be in the non-volley zone any time other than when volleying a ball. After the ball has bounced on your side, you can step in (or stay in) to hit it. That is how dinks and erases work at the net — see <a href="how-to-dink.html">how to dink</a>. Standing idle in the kitchen is legal; it is just usually bad position because you cannot take the next ball out of the air until you re-establish outside.</p>
<h2>The three NVZ faults in Section 11</h2>
<p>Section 11 opens with Rule 11.A: all volleys must be initiated outside the non-volley zone. A player, or anything in contact with the player, may contact the zone at any time <b>except during the act of volleying</b>.</p>
<div class="tbl"><table><thead><tr><th>Fault</th><th>Rule</th><th>What triggers it</th></tr></thead><tbody>{kv_rows}</tbody></table></div>
<h3>Paddle touch and anything connected to you</h3>
<p>Rule 11.A.1 faults a volleying player when that player, or anything that has contact with the volleying player — including the player's partner — contacts the non-volley zone. The Basic Rules Summary says the same in plain language: it is a fault if, when volleying, the player steps on the NVZ, including the line, or when the player's momentum causes them or anything they are wearing or carrying to touch the zone. So a paddle tip, a hat brim, a sleeve, or leaning on a partner who is in the kitchen can all finish the fault.</p>
<h3>Momentum after the volley</h3>
<p>The rulebook defines momentum as the property that keeps a player moving after contacting the ball. The act of volleying produces momentum that ends when the player regains balance and control, or stops moving toward the non-volley zone. Rule 11.A.2: when a volleying player's momentum causes the player to contact anything (including the player's partner) that is in contact with the NVZ, <b>even after the ball becomes dead</b>, it is a fault. Rule 9.B.1 makes the same point: faults normally require a live ball, except for non-volley zone violations involving momentum.</p>
<p>Practical read: if you volley a winner and then stumble onto the kitchen line, you still lose the rally. Stopping yourself by grabbing a partner who is standing in the kitchen is the same problem.</p>
<h3>Re-establishing both feet outside before the next volley</h3>
<p>Rule 11.A.3: after contacting the non-volley zone, when a player volleys a ball before both feet contact the playing surface completely outside the zone, it is a fault. You cannot hop from inside the kitchen and volley in the air without first planting both feet outside. Once both feet are clear, you may volley again from outside the line. The same rule governs the <a href="pickleball-erne.html">erne</a>, the volley hit from beside the kitchen.</p>
<h2>Serve: kitchen and kitchen line are short</h2>
<p>Rule 7.E says the served ball must clear the opponent's non-volley zone and land in the correct service court. Rule 7.E.2: a served ball that lands in the non-volley zone is a fault against the server. Rule 8.C and the rules summary add the line call: a serve that contacts the non-volley zone line is "out" — short and a fault. Other balls that touch a line are in. One-page reminder: <a href="pickleball-rules-cheat-sheet-2026.html">pickleball rules cheat sheet 2026</a>.</p>
<h2>Common kitchen arguments, settled</h2>
<ul>
<li><b>"My paddle only brushed the line after I hit."</b> If it was part of the act of volleying or the momentum from that volley, Rules 11.A.1 and 11.A.2 still apply.</li>
<li><b>"The ball was already dead."</b> Momentum into the kitchen is the exception; the fault still counts (Rules 11.A.2 and 9.B.1).</li>
<li><b>"I was just standing there."</b> Standing is fine. Volleying while touching the zone is not. Hitting a ball that has bounced first is fine.</li>
<li><b>"The kitchen line is in for a serve."</b> No. For a serve, the kitchen line is short. For other shots, a ball on the kitchen line is in — but your foot on that line during a volley is still NVZ contact.</li>
</ul>
<h2>Practice the line without the fault</h2>
<p>Soft hands at the kitchen are a skill, not a loophole. Use the dink and Two Tap work in our <a href="pickleball-drills.html">pickleball drills</a> guide, and keep your toes behind the line until the bounce. When you do step in after a bounce, remember Rule 11.A.3 before the next volley: both feet outside first.</p>
{money_links()}
{kv_faq_html}
{sources([("USA Pickleball: 2026 Official Rulebook", RULES, f"Rules 3.A.4.c, 7.E.2, 8.C, 9.B.1, Section 11 (11.A–11.A.3), Momentum and Non-Volley Zone definitions, read {kv_checked}"),
          ("USA Pickleball: Basic Rules Summary (PDF)", RULES_SUM, f"Non-Volley Zone and Line Calls summary, Rev. 1/1/2026, read {kv_checked}"),
          ("USA Pickleball: Essential Pickleball Rules Summary", KV_SUM_PAGE, f"NVZ, kitchen nickname, momentum and line-call bullets, read {kv_checked}"),
          ("USA Pickleball: How to Play Pickleball", KV_HOW, f"Kitchen rule overview, standing vs volleying, serve must clear the kitchen, read {kv_checked}")])}
{more("guides/pickleball-kitchen-rules.html")}'''
    page("guides/pickleball-kitchen-rules.html", "Pickleball Kitchen Rules: NVZ Faults, Paddle Touch and Momentum (2026)", kitchen,
         "Pickleball kitchen rules from the 2026 USA Pickleball rulebook: NVZ size, paddle-touch and momentum faults, standing after a bounce, kitchen line on the serve, and FAQ.",
         fresh={"checked": KV_CHECKED, "faults": KV_FAULTS, "faq": kv_faq},
         schema=[kv_faq_ld])

    # ----- Third shot drop (Nov 9, 2026) -----
    # Evergreen technique page for the approved P3 target. Every tip below paraphrases the linked USA Pickleball
    # and Pickleball.com pages read on TS_CHECKED. No invented stats, heights or percentages beyond what they say.
    TS_CHECKED = "2026-11-09"
    ts_checked = _dt.date.fromisoformat(TS_CHECKED).strftime("%B %-d, %Y")
    TS_USAP_DD = "https://usapickleball.org/pickleball-skills/level-three/mastering-the-third-shot-in-pickleball/"
    TS_USAP_BASICS = "https://usapickleball.org/pickleball-skills/level-three/basics-of-the-third-shot-drop/"
    TS_USAP_L3 = "https://usapickleball.org/skill-level/level-three/"
    TS_PBCOM = "https://pickleball.com/learn/drop-or-drive-mastering-the-third-shot-decision"
    TS_CHOICE = [
        ("Low return that is hard to attack", "Drop", "USA Pickleball"),
        ("Deep return that pushes you back", "Drop", "USA Pickleball, Pickleball.com"),
        ("Short return that bounces high", "Drive", "USA Pickleball, Pickleball.com"),
        ("You are balanced and stepping in", "Drive", "Pickleball.com"),
        ("Off balance and need a simpler ball", "Drive (then drop on the fifth)", "USA Pickleball"),
    ]
    ts_faq = [
        ("What is a third shot drop in pickleball?",
         "It is a soft, controlled shot hit by the serving team on the third shot of the rally, after the serve and return, that lands in the opponent's kitchen. USA Pickleball describes it as like a longer dink hit from the baseline. Because it lands low in the kitchen, the net team has to let it bounce or hit up, which gives the serving team time to move forward."),
        ("Why is it called the third shot?",
         "The serve is shot one and the return is shot two. Under the two-bounce rule the serving team must let the return bounce, so they usually start the third shot from the baseline while the receivers are already at the kitchen line. The third shot is the serving team's first chance to get to the net."),
        ("Should I drop or drive the third shot?",
         "USA Pickleball's level-three tip is simple: drop low balls, drive high balls, and follow your shot in. Drop when the return is low or deep and pushes you back. Drive when the return is short with a high bounce and you are balanced. A drive can also set up an easier drop on the fifth shot."),
        ("How hard should I grip the paddle for a third shot drop?",
         "Loosely. USA Pickleball suggests about a three on a one-to-ten grip pressure scale. A tighter grip sends the ball farther."),
        ("Where should I aim a third shot drop?",
         "Into the opponent's kitchen. USA Pickleball suggests crosscourt because that path crosses the lowest part of the net, and also lists the opponent's backhand, the middle of the court, and the returner as smart targets. Pickleball.com suggests a soft arc that clears the net by no more than about a foot."),
        ("Should I run to the net after a third shot drop?",
         "Only after a good one. Both USA Pickleball and Pickleball.com say to move up once you know the drop is quality. If it is high or short, hold back, defend, and try to get in on the fifth shot."),
    ]
    ts_faq_html, ts_faq_ld = faq(ts_faq)
    ts_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in TS_CHOICE)
    tsd = f'''<h1>Third shot drop: how to hit it, when to drop vs drive, and drills</h1>
<p class="meta">Built from USA Pickleball's <a href="{TS_USAP_BASICS}" target="_blank" rel="noopener">third shot drop basics</a> and <a href="{TS_USAP_DD}" target="_blank" rel="noopener">drop vs drive</a> lessons, its <a href="{TS_USAP_L3}" target="_blank" rel="noopener">level three skills page</a>, and <a href="{TS_PBCOM}" target="_blank" rel="noopener">Pickleball.com's third-shot decision guide</a>, all read {ts_checked}. No coaching stats are made up here.</p>
<h2>The short answer</h2>
<ul>
<li><b>What it is:</b> a soft shot the serving team hits on shot three that lands in the opponent's kitchen, like a long dink from the baseline.</li>
<li><b>Why it matters:</b> the two-bounce rule keeps the serving team back while the receivers reach the kitchen line. A good drop lets you move up without eating a hard volley.</li>
<li><b>How to hit it:</b> semi-open stance, paddle in front of you, grip pressure around 3 out of 10, gentle low-to-high lift with your legs, short follow-through.</li>
<li><b>Where:</b> into the kitchen, often crosscourt over the lowest part of the net.</li>
<li><b>Drop or drive:</b> drop low or deep returns; drive short, high ones when you are balanced.</li>
</ul>
<h2>Why the third shot is the hard one</h2>
<p>A rally starts with the serve and the return, and both must bounce (<a href="pickleball-rules-for-beginners.html">two-bounce rule</a>). That means the returning team can walk up to the <a href="pickleball-kitchen-rules.html">kitchen line</a> while the serving team waits at the baseline (the receiving side of that race: <a href="pickleball-return-of-serve.html">return of serve</a>). USA Pickleball calls the third shot one of the most important and toughest shots in the game because it is the serving team's bridge from the baseline to the kitchen, where most points are won. Court layout and kitchen depth: <a href="pickleball-court-dimensions.html">pickleball court dimensions</a>.</p>
<h2>How to hit a third shot drop</h2>
<ol>
<li><b>Stay back and get set.</b> Wait behind the baseline for the return, then take small steps so you hit the ball out in front of you (USA Pickleball).</li>
<li><b>Semi-open stance.</b> Halfway between facing the net and facing the sideline. USA Pickleball says it keeps the stroke compact and stops an oversized backswing.</li>
<li><b>Paddle in front.</b> USA Pickleball's picture: a brick wall right behind your legs, and the paddle never swings past it.</li>
<li><b>Soft grip.</b> About a 3 on a 1 to 10 pressure scale. Squeeze harder and the ball flies farther.</li>
<li><b>Lift, don't slap.</b> Pickleball.com: a gentle low-to-high motion, paddle face slightly open, legs doing the work instead of the wrist.</li>
<li><b>Soft arc.</b> Pickleball.com suggests the ball clear the net by no more than about a foot and land in the kitchen so opponents have to hit up.</li>
<li><b>Earn the walk forward.</b> Move up only after a quality drop. If it floats high or lands short, hold your ground and look for the fifth shot.</li>
</ol>
<p>Same soft hands as a dink, just from farther back. If dinks still feel stiff, start with <a href="how-to-dink.html">how to dink</a>. For why a high, soft arc lands short and slows down, watch our Big Dill Science short on <a href="../science.html">the physics of the third shot drop</a>.</p>
<h2>Drop or drive: a quick read</h2>
<p>USA Pickleball's level-three rule of thumb is "drop low balls, drive high balls, and follow your shot in." The table puts the sources' cues side by side.</p>
<div class="tbl"><table><thead><tr><th>What the return gives you</th><th>Usual choice</th><th>Source</th></tr></thead><tbody>{ts_rows}</tbody></table></div>
<p>A drive does not need to win the point. Pickleball.com says a heavy drive can force pop-ups and set up the fifth shot, and suggests aiming at the hip area rather than the shoulders.</p>
<h2>Where to aim</h2>
<ul>
<li><b>Crosscourt:</b> USA Pickleball notes the crosscourt path takes the ball over the lowest part of the net and gives you more room.</li>
<li><b>The backhand:</b> usually the weaker side.</li>
<li><b>The middle:</b> more margin for error, and it can cause confusion between partners.</li>
<li><b>The returner:</b> often still moving forward after the return.</li>
</ul>
<h2>Common third shot drop mistakes</h2>
<ul>
<li><b>Too much backswing.</b> The brick-wall cue fixes it.</li>
<li><b>Death grip.</b> Tension adds distance; relax toward a 3 out of 10.</li>
<li><b>Wristy flick.</b> Lift with the legs instead.</li>
<li><b>Running in behind a bad drop.</b> A high drop plus a rushing serving team is how points get lost. Stay back and <a href="pickleball-reset.html">reset</a>.</li>
<li><b>Only one shot.</b> USA Pickleball says to practice both the drop and the drive and learn when to use each.</li>
</ul>
<h2>Third shot drop drills</h2>
<p>USA Pickleball's "Cross Court Drops" drill is in our <a href="pickleball-drills.html">pickleball drills</a> guide: your partner stands at the kitchen line, you hit drops crosscourt from the baseline, they feed it back deep, and you stay back until you string 10 to 20 good drops together. Two easy add-ons, both following the sources' tips:</p>
<ul>
<li><b>Drop and step.</b> Hit a drop, take a few steps forward only if it landed in the kitchen, then split-step and reset back to the baseline.</li>
<li><b>Call it.</b> Your partner feeds a random mix of low, deep and short, high balls. Call "drop" or "drive" before you hit, then hit that shot.</li>
</ul>
<p>USA Pickleball's level-three page suggests tracking one focus number each game, for example the share of your drops that were quality ones. A paddle with a softer, more controlled feel can help this shot; see <a href="paddle-weight-and-core.html">paddle weight and core</a> and <a href="how-to-choose-a-paddle.html">how to choose a paddle</a>.</p>
{money_links()}
{ts_faq_html}
{sources([("USA Pickleball: Basics of the Third Shot Drop", TS_USAP_BASICS, f"definition, semi-open stance, paddle in front, grip pressure about 3 of 10, read {ts_checked}"),
          ("USA Pickleball: Mastering the Third Shot, Drop vs. Drive", TS_USAP_DD, f"when to drop vs drive, keys to the third shot, placement and crosscourt tip, read {ts_checked}"),
          ("USA Pickleball: Skill Level Three", TS_USAP_L3, f"third-shot rule of thumb and one-focus-metric tip, read {ts_checked}"),
          ("Pickleball.com: Drop or drive? Mastering the third shot decision", TS_PBCOM, f"low-to-high lift, net clearance, drive cues and targets, read {ts_checked}")])}
{more("guides/third-shot-drop.html")}'''
    page("guides/third-shot-drop.html", "Third Shot Drop in Pickleball: How to Hit It, Drop vs Drive and Drills", tsd,
         "How to hit a pickleball third shot drop: stance, grip pressure, low-to-high lift, where to aim, when to drop vs drive, common mistakes and drills, from USA Pickleball tips.",
         fresh={"checked": TS_CHECKED, "choice": TS_CHOICE, "faq": ts_faq},
         schema=[ts_faq_ld])

    # ----- Pickleball stacking (Nov 10, 2026) -----
    # Evergreen doubles-tactics page for the approved P3 target. Rule numbers are from the 2026 USA Pickleball
    # Official Rulebook PDF (Section 5, 6.D.2, 7.A, 7.E.4, 14.A, 18.C), read on SK_CHECKED. Tactics paraphrase the
    # linked Pickleheads, The Kitchen and USA Pickleball pages read the same day. No invented stats or rule numbers.
    SK_CHECKED = "2026-11-10"
    sk_checked = _dt.date.fromisoformat(SK_CHECKED).strftime("%B %-d, %Y")
    SK_USAP_SKILL = "https://usapickleball.org/skill-level/"
    SK_USAP_STRAT = "https://usapickleball.org/pickleball-skills/level-three/how-to-develop-a-strategy-to-identify-a-players-strengths-or-weaknesses/"
    SK_PH = "https://www.pickleheads.com/guides/what-is-stacking-in-pickleball"
    SK_KITCHEN = "https://thekitchenpickle.com/blogs/tips/stacking-in-pickleball-basics-how-to-stack/"
    SK_RULES = [
        ("5.B.1", "The correct server must serve from the correct serving area, and the correct receiver must receive the serve."),
        ("5.B.2", "After each side out, the first server is the player correctly positioned on the right side for the team's score."),
        ("5.B.3", "The starting server's correct position is the right side when the team's score is zero or even, the left when it is odd. The partner is on the opposite side."),
        ("5.B.4", "Except while serving and receiving, there is no restriction on where players stand, on or off the court, as long as they are on their own end of the net."),
        ("5.C", "Before the serve, you may ask your opponent who the correct server or receiver is, or whether players are in the correct positions. They must answer."),
        ("5.C.1.c", "If positions are correct and the wrong player returns the serve, it is a fault against that player, even if the rally is finished. It must be called before the next serve."),
        ("7.E.4", "A serve that hits the server or the server's partner is a fault against the server."),
    ]
    sk_faq = [
        ("What is stacking in pickleball?",
         "Stacking is a doubles tactic where both partners line up on the same side of the court before the serve or the return, then move to their preferred sides once the ball is in play. The serving and receiving rules still decide who serves, who receives and from which side. Stacking only changes where the other partner waits and where each player ends up."),
        ("Is stacking legal in pickleball?",
         "Yes. In the 2026 USA Pickleball rulebook, the correct server must serve from the correct serving area and the correct receiver must receive the serve (rule 5.B.1). Except while serving and receiving, rule 5.B.4 puts no restriction on where players stand, on or off the court, as long as they stay on their own end of the net."),
        ("What is the difference between a half stack and a full stack?",
         "Pickleheads calls stacking only when your team is serving a half stack, because it is easier than stacking on the return. Stacking on both your serve and your return is what players usually call a full stack. The return stack takes more movement and usually a hand signal."),
        ("Why do righty and lefty teams stack?",
         "When a right-handed and a left-handed player line up the traditional way, one arrangement puts both backhands in the middle. Stacking lets the team switch sides only on the points where the score puts them in that alignment, so both forehands cover the middle, as The Kitchen and Pickleheads both explain."),
        ("What are the hand signals for stacking?",
         "Pickleheads describes the common system: the partner at the kitchen line signals behind their back so the other team cannot see. An open hand means switch, a closed fist means stay, and some teams add a signal for a fake switch."),
        ("What happens if we end up in the wrong position while stacking?",
         "Under the 2026 USA Pickleball rulebook, if the correct server or receiver is out of position when the score is called and someone stops the rally to point it out correctly, the rally is replayed (5.C.1.a). If the rally is completed first, the result stands (5.C.2). If positions are correct but the wrong player returns the serve, that is a fault (5.C.1.c). Stopping play with an incorrect claim is a fault against the player who stopped it (5.C.1.b)."),
    ]
    sk_faq_html, sk_faq_ld = faq(sk_faq)
    sk_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a, b in SK_RULES)
    stk = f'''<h1>How to stack in pickleball: serve and return stacking explained</h1>
<p class="meta">Rules from the <a href="{RULES}" target="_blank" rel="noopener">2026 USA Pickleball Official Rulebook</a> (PDF). Tactics from <a href="{SK_PH}" target="_blank" rel="noopener">Pickleheads</a>, <a href="{SK_KITCHEN}" target="_blank" rel="noopener">The Kitchen</a> and USA Pickleball's <a href="{SK_USAP_SKILL}" target="_blank" rel="noopener">skill levels</a>, all read {sk_checked}. The rulebook wins if we ever disagree. No coaching stats are made up here.</p>
<h2>The short answer</h2>
<ul>
<li><b>What it is:</b> both partners line up on the same side before the serve or return, then slide to their preferred sides once the ball is in play.</li>
<li><b>Why:</b> keep both forehands in the middle (especially righty/lefty teams), or keep the stronger player on the side they play best.</li>
<li><b>Is it legal:</b> yes. The correct server serves from the correct side and the correct receiver receives. The other two players can stand anywhere on their own end, on or off the court (rule 5.B.4).</li>
<li><b>Half stack:</b> stack only when your team serves. <b>Full stack:</b> stack on the return too, usually with a hand signal.</li>
<li><b>What it never changes:</b> who serves, who receives, or the score.</li>
</ul>
<h2>What stacking is</h2>
<p>In traditional doubles, partners split the court: each player starts on one side of the centerline and stays roughly there. The score decides those starting sides. The Kitchen puts the key idea simply: the rules decide where you start, not where you play. Stacking means the partner who is not serving or receiving waits on the same side as the server or receiver, often near or beyond the sideline. After the serve or return, the team slides so each player ends up on the side they want.</p>
<p>New to how the score sets your side? In doubles, the starting server is on the right when the team's score is zero or even and on the left when it is odd, and the partner is on the other side (rule 5.B.3). Pickleheads calls these each player's "even side" and "odd side." Serving and scoring basics: <a href="pickleball-rules-for-beginners.html">pickleball rules for beginners</a>.</p>
<h2>Why teams stack</h2>
<ul>
<li><b>Forehands in the middle.</b> The middle is a favorite target because it can cause confusion and force a backhand. For a right-handed and a left-handed partner, one traditional alignment puts both backhands in the middle. Stacking fixes it on those points (The Kitchen, Pickleheads).</li>
<li><b>A stronger player on one side.</b> For two righties or two lefties, someone's forehand is already in the middle, so stacking is optional. It still helps when one player has a much stronger forehand or prefers one side (The Kitchen, Pickleheads).</li>
<li><b>Hiding a weakness.</b> USA Pickleball's strategy tips list stacking or switching to get more forehands on the ball as one way to adjust when opponents keep attacking a weak shot.</li>
<li><b>Changing the picture.</b> Pickleheads also lists keeping momentum and unsettling opponents who are not adapting to your movement.</li>
</ul>
<p>USA Pickleball's <a href="{SK_USAP_SKILL}" target="_blank" rel="noopener">skill level descriptions</a> treat stacking as an intermediate strategy: basic knowledge of it at one level, a solid understanding of when and how to use it at the next, and partners who "easily stack" court positions above that.</p>
<h2>How to stack on the serve</h2>
<ol>
<li><b>Server goes where the score says.</b> The correct server stands in the correct serving area for the score, with at least one foot touching that serving area behind the baseline and neither foot on the court (rules 7.A.1 to 7.A.3).</li>
<li><b>Partner lines up on the same side.</b> If the score already puts you both on your preferred sides, line up normally. If it does not, the partner waits beside the server, toward the sideline, instead of crossing to the other half.</li>
<li><b>Stay out of the serve's way.</b> A serve that hits the server's partner is a fault against the server (rule 7.E.4). Pickleheads stresses standing where you do not impede the serve.</li>
<li><b>Slide after the serve.</b> Once the ball is served, both players move to their preferred sides and play the point from there.</li>
</ol>
<p>The serve stack is the easier half because the serving team stays back for the return anyway (the two-bounce rule), so there is time to move. The Kitchen suggests starting with serve-only stacking in rec games.</p>
<h2>How to stack on the return</h2>
<ol>
<li><b>Receiver goes where the score says.</b> The correct receiver stands in the service court for the score and must be the one to return the serve (rules 5.B.1, 5.C.1.c).</li>
<li><b>Partner waits at the kitchen line on the same side.</b> Pickleheads describes the non-receiver standing at the kitchen line, often just outside the sideline on the receiver's side.</li>
<li><b>Return deep with some arc.</b> Pickleheads suggests a deep return with less pace and a little arc, and The Kitchen a deep return with some loft. Both buy time for the switch. Pickleheads also suggests returning to the opponent straight across rather than crosscourt, for a little more time.</li>
<li><b>Switch on contact.</b> After the return, the partner slides across to their side of the kitchen line, covering the middle on the way, while the returner moves up to the kitchen line on the side the partner left.</li>
</ol>
<p>Because the receiving team switches during a live ball, the return stack is the one that needs communication, and the one where a slow move costs points.</p>
<h2>Half stack vs full stack</h2>
<p>Pickleheads calls stacking only when serving a "half stack," since stacking on the return is harder. Stacking on both serve and return is often called a full stack. Many teams also mix in "switch or stay" on the return point by point instead of switching every time, which The Kitchen notes as an option.</p>
<h2>The position rules that matter</h2>
<p>From the 2026 USA Pickleball Official Rulebook (rule numbers are the 2026 numbering):</p>
<div class="tbl"><table><thead><tr><th>Rule</th><th>What it says, in our words</th></tr></thead><tbody>{sk_rows}</tbody></table></div>
<p>A few more that come up when stacking:</p>
<ul>
<li><b>Out of position, rally stopped (5.C.1.a):</b> if the correct server or receiver was not in the correct position when the score was called and a player correctly stops the rally, the rally is replayed.</li>
<li><b>Out of position, rally finished (5.C.2):</b> if nobody stopped it, the result of the rally stands.</li>
<li><b>Wrong claim (5.C.1.b):</b> stopping a rally with an incorrect position claim is a fault against the player who stopped it.</li>
<li><b>Changing serving areas after the score call (6.D.2):</b> the server must let all players reposition, then re-call the score to restart the 10-second count.</li>
<li><b>Tournaments (18.C):</b> starting servers in doubles must wear the identification the Tournament Director requires, which helps everyone track who belongs where.</li>
<li><b>Rally scoring (14.A):</b> in the provisional rally-scoring option, only one player serves per side out, and service still begins with the player correctly positioned on the right for the team's score (14.A.4, 14.A.5).</li>
</ul>
<p>Kitchen rules do not change when you stack: <a href="pickleball-kitchen-rules.html">pickleball kitchen rules</a>. One-page rule summary: <a href="pickleball-rules-cheat-sheet-2026.html">2026 rules cheat sheet</a>.</p>
<h2>How to signal</h2>
<p>The serve stack needs no signal. On the return, Pickleheads describes the common system: the partner at the kitchen line signals behind their back so the other team cannot see it.</p>
<ul>
<li><b>Open hand:</b> switch.</li>
<li><b>Closed fist:</b> stay.</li>
<li><b>Fake:</b> some teams add a signal for a fake switch to keep opponents guessing (Pickleheads, The Kitchen).</li>
</ul>
<p>You can also just talk to your partner, but Pickleheads points out that the other team hears it too. Agree on the signals before the game.</p>
<h2>Common stacking mistakes</h2>
<ul>
<li><b>Losing track of the score or server.</b> Stacking never changes who serves or the score, so The Kitchen suggests one partner tracks positions. If unsure, ask before the serve (rule 5.C).</li>
<li><b>The wrong player returns.</b> When positions are correct, a return by the wrong player is a fault (5.C.1.c).</li>
<li><b>Standing in the serve's path.</b> A serve that hits the server's partner is a fault against the server (7.E.4).</li>
<li><b>A lazy or late switch.</b> The Kitchen warns that a slow switch can leave a gap worse than not stacking at all. Pickleheads warns that strong drivers will hit into any open space while you move.</li>
<li><b>A fast, low return.</b> It gives you no time to switch. Go deep with some arc.</li>
<li><b>Running through your shot.</b> Pickleheads: be ready to stop and split step to hit, then keep moving into position.</li>
<li><b>Both reaching for the middle.</b> Once you are set, agree who takes the middle ball (The Kitchen).</li>
</ul>
<h2>When not to stack</h2>
<ul>
<li><b>When it puts a weak backhand in the middle,</b> or both backhands, unless that is your strength (Pickleheads).</li>
<li><b>When it takes a strong forehand away</b> by forcing that player to a side where they hit more backhands (Pickleheads).</li>
<li><b>When it causes more errors than it saves.</b> Pickleheads calls stacking an advanced concept: work on fundamentals and practice it before relying on it.</li>
<li><b>When opponents keep punishing the switch.</b> The Kitchen suggests signaling to stay put for a while.</li>
</ul>
<h2>How to practice it</h2>
<p>Start with the serve stack in casual games, expect a few mix-ups, and fix them before the next serve (The Kitchen). Then add the return stack with a deep, lofted return, which is the same soft control you build with <a href="third-shot-drop.html">third shot drops</a> and <a href="how-to-dink.html">dinks</a>. Partner warm-ups: <a href="pickleball-drills.html">pickleball drills</a>. The bigger game plan: <a href="pickleball-doubles-strategy.html">pickleball doubles strategy</a>. Court layout and where the sidelines are: <a href="pickleball-court-dimensions.html">pickleball court dimensions</a>.</p>
{money_links()}
{sk_faq_html}
{sources([("USA Pickleball 2026 Official Rulebook (PDF)", RULES, f"rules 5.B.1 to 5.B.4, 5.C, 5.C.1.a to 5.C.1.c, 5.C.2, 6.D.2, 7.A, 7.E.4, 14.A.4, 14.A.5, 18.C, read {sk_checked}"),
          ("USA Pickleball: Skill levels", SK_USAP_SKILL, f"where stacking sits in the skill descriptions, read {sk_checked}"),
          ("USA Pickleball: How to develop a strategy to identify a player's strengths or weaknesses", SK_USAP_STRAT, f"stacking or switching to get more forehands on the ball, read {sk_checked}"),
          ("Pickleheads: What is stacking in pickleball?", SK_PH, f"serve and return setups, half stacking, hand signals, when not to stack, read {sk_checked}"),
          ("The Kitchen: How stacking in pickleball helps you own the middle", SK_KITCHEN, f"righty/lefty teams, switch/stay/fake, easing into it, read {sk_checked}")])}
{more("guides/pickleball-stacking.html")}'''
    page("guides/pickleball-stacking.html", "How to Stack in Pickleball: Serve and Return Stacking Explained", stk,
         "How to stack in pickleball doubles: half stack vs full stack, serve and return setups, hand signals, the USA Pickleball position rules, common faults and when not to stack.",
         fresh={"checked": SK_CHECKED, "rules": SK_RULES, "faq": sk_faq},
         schema=[sk_faq_ld])

    # ----- Pickleball doubles strategy (Nov 30, 2026) -----
    # Evergreen strategy page for the approved P2 target "pickleball doubles strategy" (The Dink competitor gap, Nov 23).
    # Every tip paraphrases the linked USA Pickleball, The Dink and Pickleheads pages read on DS_CHECKED. Pros named
    # (Shea Underwood, Michael Loyd) are credited as The Dink credits them. No invented stats, quotes or rule numbers.
    DS_CHECKED = "2026-11-30"
    ds_checked = _dt.date.fromisoformat(DS_CHECKED).strftime("%B %-d, %Y")
    DS_USAP_TIPS = "https://usapickleball.org/pickleball-skills/level-three/pickleball-doubles-strategy-tips/"
    DS_USAP_POS = "https://usapickleball.org/pickleball-skills/level-two/pickleball-basics-positioning-tips/"
    DS_USAP_POACH = "https://usapickleball.org/pickleball-skills/level-four/pickleball-poaching-planned-vs-opportunistic-strategy/"
    DS_DINK_FIX = "https://www.thedinkpickleball.com/8-pickleball-doubles-strategy-fixes-to-become-a-real-threat/"
    DS_DINK_MIS = "https://www.thedinkpickleball.com/10-pickleball-doubles-strategy-mistakes-beginners-make/"
    DS_PH = "https://www.pickleheads.com/guides/pickleball-strategy-doubles"
    DS_PHASES = [
        ("Serve (shot 1)", "Serve deep, toward the weaker side (often the backhand), with margin. A missed serve is a free point.", "USA Pickleball"),
        ("Return (shot 2)", "Return deep, to the middle or the weaker player, then follow it to the kitchen line. Your partner starts at the line.", "USA Pickleball"),
        ("Third shot (serving team)", "Both start back because of the two-bounce rule. Drop or drive, then move up only if the shot was good.", "USA Pickleball, Pickleheads"),
        ("Partner of the third-shot hitter", "Watch your partner's shot, not the opponents. Call \"go\" if it lands at their feet, \"back\" if it floats chest-high.", "The Dink (Shea Underwood)"),
        ("Both at the kitchen line", "Dink crosscourt, use the middle, move as a unit about 6 to 8 feet apart, and wait for a ball to attack.", "USA Pickleball, The Dink"),
        ("Under pressure", "Reset into the kitchen instead of forcing an attack. Only speed up a ball above net height.", "The Dink (Michael Loyd)"),
    ]
    ds_faq = [
        ("What is the most important pickleball doubles strategy?",
         "Get both partners to the kitchen (non-volley zone) line together. USA Pickleball says most doubles points are won at the kitchen line and that advancing together keeps you aligned, closes down angles and puts pressure on your opponents. The Dink's beginner-mistakes piece, built on pro Michael Loyd's tips, says that if one partner is at the kitchen and the other is at the baseline, you're losing that point."),
        ("Who takes the ball down the middle in doubles?",
         "The Dink's rule from Michael Loyd: forehands take the middle. If both players have backhands in the middle, someone calls it early. Pickleheads says to practice saying \"mine\" or \"yours\" so balls between you don't turn into hesitation and lost points."),
        ("How far apart should doubles partners stand?",
         "USA Pickleball says to stay linked with your partner at about 6 to 8 feet apart so you don't leave open gaps. Pickleheads adds that you should keep a consistent distance and move together: when your partner moves left, you move left."),
        ("When should the serving team move up to the kitchen line?",
         "After the third shot. Because of the two-bounce rule the serving team stays back for the return, then works forward. In The Dink's fixes from coach Shea Underwood, the partner watches the third shot: if it lands at the opponents' feet, call \"go\" and move up; if it floats up around chest height, call \"back\" and stay or retreat."),
        ("Where should the returner's partner stand in doubles?",
         "At the kitchen line. USA Pickleball says only the player receiving the serve should start behind the baseline; the non-receiving partner should already be at the kitchen line. The serving team's players both start back at the baseline."),
        ("When should you speed up the ball in doubles?",
         "The Dink, citing Michael Loyd, says to speed up only when the ball is above net height, your opponents are leaning or reaching, and you have balance and space. If you're hitting up on the ball, or you're back or moving up while your opponents are at the kitchen line, don't attack. Reset instead."),
        ("What is poaching in pickleball?",
         "Poaching is moving onto your partner's side of the court to cut off a shot. USA Pickleball describes planned poaches, set up with signals (an open hand behind the back means poach, a closed hand means stay), and opportunistic poaches on high, slow balls headed to a partner who is still in the backcourt. If the poacher goes far into the other side, the partner in back calls \"switch.\""),
    ]
    ds_faq_html, ds_faq_ld = faq(ds_faq)
    ds_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in DS_PHASES)
    dbl = f'''<h1>Pickleball doubles strategy: positioning, the middle and partner calls</h1>
<p class="meta">Tips from USA Pickleball's <a href="{DS_USAP_TIPS}" target="_blank" rel="noopener">doubles strategy tips</a>, <a href="{DS_USAP_POS}" target="_blank" rel="noopener">positioning basics</a> and <a href="{DS_USAP_POACH}" target="_blank" rel="noopener">poaching</a> lessons, The Dink's <a href="{DS_DINK_FIX}" target="_blank" rel="noopener">8 doubles fixes</a> (from coach Shea Underwood) and <a href="{DS_DINK_MIS}" target="_blank" rel="noopener">10 doubles mistakes</a> (from pro Michael Loyd), and <a href="{DS_PH}" target="_blank" rel="noopener">Pickleheads</a>, all read {ds_checked}. No coaching stats are made up here.</p>
<h2>The short answer</h2>
<ul>
<li><b>Get to the kitchen line together.</b> USA Pickleball says most doubles points are won there.</li>
<li><b>Serve and return deep,</b> toward the weaker side or the middle.</li>
<li><b>Move as a unit:</b> about 6 to 8 feet apart, sliding together toward the ball.</li>
<li><b>Own the middle:</b> forehands take it, and call it early (The Dink).</li>
<li><b>Dink crosscourt, hit low, be patient.</b> Only speed up a ball above net height.</li>
<li><b>Talk before the serve:</b> who takes lobs, who takes the middle, whether you stack.</li>
</ul>
<h2>Doubles strategy, shot by shot</h2>
<div class="tbl"><table><thead><tr><th>Moment</th><th>What to do</th><th>Source</th></tr></thead><tbody>{ds_rows}</tbody></table></div>
<h2>Getting to the kitchen line together</h2>
<p>USA Pickleball's rule of thumb is to work your way up to the kitchen (non-volley zone) line as soon as possible, whether you are serving or receiving. The <a href="pickleball-rules-for-beginners.html">two-bounce rule</a> shapes how each team gets there:</p>
<ul>
<li><b>Returning team.</b> Only the receiver starts behind the baseline. The partner is already at the kitchen line, and the receiver follows a deep <a href="pickleball-return-of-serve.html">return of serve</a> forward (USA Pickleball). Pickleheads adds that standing a few feet behind the baseline to receive gives you more time to react.</li>
<li><b>Serving team.</b> Both players stay back for the return, then work forward after the <a href="third-shot-drop.html">third shot</a>. USA Pickleball says you can move up aggressively right after the third shot or methodically only after a strong one.</li>
<li><b>Read the third shot.</b> In The Dink's fixes from Shea Underwood, the partner of the player hitting the third shot watches that shot, not the opponents. If it lands around the opponents' feet, call "go." If it floats up around chest height, call "back." The earlier the call, the sooner your partner can move.</li>
<li><b>Stay ready to go either way.</b> While you wait for that read, Underwood's tip is to turn toward your partner and shuffle sideways instead of running straight at the net, then <a href="pickleball-split-step.html">split step</a> after every move so you arrive balanced.</li>
<li><b>Don't stall in the middle.</b> USA Pickleball calls the area between the baseline and the kitchen line the transition zone, or "no man's land." It's easy for opponents to hit hard, downward shots at your feet there, so move through it. If you get caught there, a <a href="pickleball-reset.html">reset</a> buys you time. When to move up and when to hold: <a href="pickleball-transition-zone.html">the transition zone</a>.</li>
</ul>
<p>You don't have to be perfectly in sync. The Dink, citing Michael Loyd, says one partner moving up a little ahead of the other is fine; what loses points is one player at the kitchen and the other stuck at the baseline, which opens a big gap in the middle.</p>
<h2>Who covers what</h2>
<ul>
<li><b>Move as a unit.</b> When the ball goes to one side, both partners slide that way. Underwood's point is that you react to where you hit the ball, not just where the opponent hits it, because every shot you send to one side opens a gap on the other (The Dink). USA Pickleball's spacing is about 6 to 8 feet apart.</li>
<li><b>The middle: forehands take it.</b> Loyd's rule via The Dink. If both of you have backhands in the middle, someone calls it early. His "X" idea: when the ball is going to your partner's side, you worry about the middle and your partner worries about their line.</li>
<li><b>Your sideline is yours.</b> Underwood says never let a ball go down your sideline and trust your partner with the middle. If you keep creeping toward the center, you leave the line open.</li>
<li><b>Paddle up, tracking the ball.</b> Underwood's cue is a "laser pointer" on the paddle tip that always points at the ball. A right-hander shades slightly to the left of the ball, a left-hander to the right, because the backhand covers more ground across the body.</li>
<li><b>Lobs and overheads.</b> Decide before the point who takes lobs. Loyd's example: if one partner has a much better overhead, that player takes the ball every time (The Dink).</li>
</ul>
<h2>Where to hit it</h2>
<ul>
<li><b>Down the middle.</b> USA Pickleball: "down the middle solves the riddle." Middle shots reduce sharp angles, force opponents to communicate and often find their backhands. Pickleheads adds that once they pinch in to protect the middle, the sideline opens.</li>
<li><b>Crosscourt dinks.</b> USA Pickleball calls the crosscourt <a href="how-to-dink.html">dink</a> one of the most reliable doubles shots: it crosses the lowest part of the net, gives more margin and pulls opponents wide. Mix in middle and straight dinks. The Dink adds a caveat: don't give so much angle that you open yourself to an attack.</li>
<li><b>Feet, not faces.</b> Aim at your opponents' feet (Pickleheads, The Dink). Low balls force pop-ups. Aiming at the body risks hitting long.</li>
<li><b>At weaknesses.</b> Look for a poor backhand, limited mobility or a weak third shot, and work with your partner to target it, while avoiding the other team's best shots (USA Pickleball).</li>
</ul>
<h2>When to attack and when to reset</h2>
<p>The Dink's speed-up rule, from Michael Loyd: attack only when the ball is above net height, your opponents are leaning or reaching, and you have balance and space. If you are hitting up on the ball, or you're back or still moving up while they're at the kitchen line, don't attack. Loyd calls resets a smart play, not a bailout: a soft block into the kitchen lets you survive pressure, slow the game down and get back to the line. His last point is the boring one: most points are lost with errors, not won with winners, so keep the ball in play and make one fewer mistake than the other team.</p>
<h2>Communication</h2>
<ul>
<li><b>Before the serve.</b> Loyd's checklist via The Dink: who takes lobs, who covers the middle, whether you're stacking, whether you're targeting one player, and who prefers drops or drives on the third shot.</li>
<li><b>During the point.</b> "Mine" or "yours" on balls between you (Pickleheads). "Go" or "back" on the third shot (The Dink). "Switch" when the player in back wants partners to swap sides, said early because the player in front can't see you (USA Pickleball).</li>
<li><b>Out balls.</b> Pickleheads suggests calling "no" for your partner when you have a better view of a ball heading out.</li>
</ul>
<h2>Advanced doubles tactics: stacking and poaching</h2>
<p><b>Stacking</b> keeps each player on their preferred side, often to put both forehands in the middle. Pickleheads and The Dink both treat it as something to learn once the basics are solid. Full walkthrough with the position rules: <a href="pickleball-stacking.html">how to stack in pickleball</a>.</p>
<p><b>Poaching</b> means crossing onto your partner's side to cut off a shot. USA Pickleball describes two kinds. A planned poach is set up before the point, usually by the receiving team: the player at the kitchen line signals behind the back (open hand to poach, closed hand to stay) and crosses once the opponent commits to a crosscourt shot. An opportunistic poach picks off a high, slow ball headed to a partner who is still in the backcourt. Time the move to the moment the hitter commits, don't overdo it, and if you cross well into the other side, the partner in back should call "switch."</p>
<h2>Common doubles mistakes</h2>
<ul>
<li><b>One up, one back.</b> Move up together (USA Pickleball, The Dink).</li>
<li><b>Charging in on a bad third shot.</b> Watch it, then call "go" or "back" (The Dink).</li>
<li><b>Giving away the middle.</b> Forehands take it, and someone calls it early (The Dink).</li>
<li><b>Hugging the center and leaving your sideline open</b> (The Dink).</li>
<li><b>Speeding up a ball below the net.</b> Wait for a ball above net height (The Dink).</li>
<li><b>Talking only mid-point.</b> Settle roles before the serve (The Dink).</li>
</ul>
<h2>Doubles drills</h2>
<p>These are our partner drills built on the tips above, not an official program:</p>
<ul>
<li><b>Go/back calls.</b> One player hits third-shot drops from the baseline while a partner stands nearby; the partner calls "go" or "back" on every ball and both move on the call.</li>
<li><b>Unit slides.</b> Both partners at the kitchen line; opponents dink to different spots and you both slide toward each ball, keeping about the same gap.</li>
<li><b>Middle calls.</b> Opponents feed balls between you; the player with the forehand in the middle takes it and says "mine" every time.</li>
</ul>
<p>More: <a href="pickleball-drills.html">pickleball drills</a>, <a href="pickleball-kitchen-rules.html">kitchen rules</a> (so your volleys at the line are legal), and the shots that make the plan work: <a href="third-shot-drop.html">third shot drop</a>, <a href="how-to-dink.html">how to dink</a> and <a href="pickleball-reset.html">the reset</a>. Playing one-on-one instead? See <a href="singles-pickleball-strategy.html">singles pickleball strategy</a>.</p>
{money_links()}
{ds_faq_html}
{sources([("USA Pickleball: Top 7 pickleball doubles strategy tips", DS_USAP_TIPS, f"deep serve and return, kitchen line together, crosscourt dinks, the middle, play to strengths, read {ds_checked}"),
          ("USA Pickleball: Positioning, patience and kitchen line strategy", DS_USAP_POS, f"two-bounce positioning, 6 to 8 feet spacing, split step, transition zone, read {ds_checked}"),
          ("USA Pickleball: Pickleball poaching, planned vs opportunistic", DS_USAP_POACH, f"poach signals, timing, the switch call, read {ds_checked}"),
          ("The Dink: 8 pickleball doubles strategy fixes (Shea Underwood)", DS_DINK_FIX, f"go/back calls, lateral shuffle, moving as a unit, sideline, paddle tracking, read {ds_checked}"),
          ("The Dink: 10 pickleball doubles strategy mistakes beginners make (Michael Loyd)", DS_DINK_MIS, f"forehands take the middle, pre-serve talk, speed-up rule, resets, read {ds_checked}"),
          ("Pickleheads: Best pickleball doubles strategies", DS_PH, f"return position, feet, middle, mine/yours, out-ball calls, read {ds_checked}")])}
{more("guides/pickleball-doubles-strategy.html")}'''
    page("guides/pickleball-doubles-strategy.html", "Pickleball Doubles Strategy: Positioning, Middle and Partner Calls", dbl,
         "Pickleball doubles strategy: getting to the kitchen line together, who covers the middle, where to hit, when to speed up or reset, partner calls, stacking and poaching, with FAQs.",
         fresh={"checked": DS_CHECKED, "phases": DS_PHASES, "faq": ds_faq},
         schema=[ds_faq_ld])

    # ----- How to serve in pickleball (Dec 1, 2026) -----
    # Evergreen how-to page for the approved P1 target "how to serve in pickleball" (PickleTip competitor gap, Nov 30).
    # Rules quote the 2026 USA Pickleball rulebook, referee casebook, change document and rules summary, all read on
    # SV_CHECKED. Technique paraphrases the linked USA Pickleball, PickleTip and The Dink pages read the same day.
    # No invented stats, quotes or rule numbers.
    SV_CHECKED = "2026-12-01"
    sv_checked = _dt.date.fromisoformat(SV_CHECKED).strftime("%B %-d, %Y")
    SV_CASES = "https://usapickleball.org/docs/referee/usa-pickleball-referee-casebook-2026-r1.pdf"
    SV_USAP_TIPS = "https://usapickleball.org/pickleball-skills/level-three/pickleball-serve-tips/"
    SV_USAP_POWER = "https://usapickleball.org/pickleball-skills/level-four/how-to-get-max-power-on-pickleball-serve/"
    SV_PT_MECH = "https://pickletip.com/pickleball-serve/"
    SV_PT_BEG = "https://pickletip.com/pickleball-serves-for-beginners/"
    SV_DINK = "https://www.thedinkpickleball.com/pickleball-serving-strategy-spin-and-speed/"
    SV_VIDEO = ("CqYegrbnoFY", "Pickleball Service Rule Clarification with Steve Paranto")
    SV_COMPARE = [
        ("How you hit it", "Out of the air, after releasing the ball", "After the ball bounces"),
        ("Swing path", "Paddle moving in a clear upward arc at contact (7.C.1)", "No arc rule"),
        ("Paddle head", "Clearly not above the top of your wrist joint at contact (7.C.2)", "No paddle-head rule"),
        ("Contact height", "Ball clearly no higher than your waist (7.C.3)", "No height rule"),
        ("The release", "One hand or only the paddle, visible, no added spin (7.B)", "Same, plus a natural (unaided) height and no throwing it down or up (7.D.1, 7.D.2)"),
        ("Bounces before contact", "None, it is a volley", "Any number, anywhere (7.D.3, 7.D.4)"),
        ("Forehand or backhand", "Either (7.C.4)", "Either (7.D.5)"),
    ]
    sv_faq = [
        ("What are the rules for a legal pickleball serve in 2026?",
         "Under the 2026 USA Pickleball rulebook, stand behind the baseline in the correct serving area with at least one foot on the ground and neither foot touching the court (Rule 7.A). Release the ball with one hand or only the paddle, without adding spin (7.B). On a volley serve, the paddle must move in a clear upward arc, the paddle head must clearly not be above your wrist, and the ball must clearly be no higher than your waist at contact (7.C). Serve diagonally so the ball clears the non-volley zone and lands in the correct service court (7.E)."),
        ("What is the difference between a volley serve and a drop serve?",
         "A volley serve is hit out of the air. A drop serve is dropped and hit after it bounces. The drop serve does not have the volley serve's upward-arc, paddle-below-wrist and below-waist rules, but you must release the ball from a natural height without propelling it (Rules 7.D.1 and 7.D.2), and it can bounce any number of times, anywhere, before you hit it."),
        ("Can you put spin on a pickleball serve?",
         "Yes, with the paddle. Rule 7.B.2 says you must not add spin to the ball with your hand, body or paddle while releasing it, but spin may be applied when the paddle contacts the ball. USA Pickleball's 2026 change document calls this one of the most misunderstood rules."),
        ("Do you get a second serve in pickleball?",
         "No. USA Pickleball's rules summary says only one serve attempt is allowed per server. A serving fault ends the rally. In doubles, the serve passes to your partner, or to the other team if your partner has already served (Rules 5.B.5 and 5.B.6)."),
        ("Is a serve that hits the net a let in pickleball?",
         "No. There are no lets on the serve. Rule 7.E says the served ball must clear the opponent's non-volley zone, with or without touching the net, and land in the correct service court. A serve that clips the net and lands in is in; one that lands in the kitchen or on the kitchen line is a fault."),
        ("Can my foot touch the baseline when I serve?",
         "No. Rule 7.A.2 says neither foot may touch the court when the serve is hit, and the baseline is part of the court. USA Pickleball's 2026 referee casebook treats a foot touching the baseline as a service foot fault. You also can't step outside the imaginary extensions of the sideline or centerline (7.A.3)."),
        ("Where should I aim my serve?",
         "Deep. USA Pickleball says a deep serve is generally most effective and suggests aiming 2 to 3 feet inside the baseline, often toward the receiver's backhand. Beginners can aim at the middle of the service box first, as PickleTip coach Sid Parfait suggests, and add depth once the serve is reliable."),
    ]
    sv_faq_html, sv_faq_ld = faq(sv_faq)
    sv_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in SV_COMPARE)
    srv = f'''<h1>How to serve in pickleball: the 2026 rules, the motion and where to aim</h1>
<p class="meta">Rules from the <a href="{RULES}" target="_blank" rel="noopener">2026 USA Pickleball Official Rulebook</a>, the <a href="{SV_CASES}" target="_blank" rel="noopener">2026 referee casebook</a>, the <a href="{RULES_CHANGES}" target="_blank" rel="noopener">2026 change document</a> and the <a href="{RULES_SUM}" target="_blank" rel="noopener">rules summary</a>. Technique from USA Pickleball's <a href="{SV_USAP_TIPS}" target="_blank" rel="noopener">serve tips</a> and <a href="{SV_USAP_POWER}" target="_blank" rel="noopener">serve power</a> lessons, PickleTip's <a href="{SV_PT_BEG}" target="_blank" rel="noopener">beginner serve</a> and <a href="{SV_PT_MECH}" target="_blank" rel="noopener">serve mechanics</a> guides (coach Sid Parfait), and <a href="{SV_DINK}" target="_blank" rel="noopener">The Dink</a> (Eric Roddy), all read {sv_checked}.</p>
<h2>The short answer</h2>
<ul>
<li><b>Stand</b> behind the baseline on the correct side, with no foot touching the court or the baseline when you hit (Rule 7.A).</li>
<li><b>Release</b> the ball with one hand or only the paddle, and don't spin it as you let go (7.B).</li>
<li><b>Swing</b> either a volley serve (upward arc, paddle head below the wrist, contact below the waist) or a drop serve (drop it, let it bounce, then hit it).</li>
<li><b>Aim</b> diagonally. The ball has to clear the kitchen and land in the correct service court (7.E). Clipping the net is fine.</li>
<li><b>One try.</b> Only one serve attempt is allowed per server (USA Pickleball rules summary).</li>
<li><b>Go deep,</b> about 2 to 3 feet inside the baseline, often toward the backhand (USA Pickleball).</li>
</ul>
<h2>Pickleball serve rules for 2026</h2>
<p>These come from the 2026 USA Pickleball rulebook. Section 7 covers the serve.</p>
<h3>Where you stand (7.A)</h3>
<ul>
<li><b>Behind the baseline.</b> At least one foot must be on the ground in the correct serving area when you hit (7.A.1), neither foot may touch the court (7.A.2), and neither foot may touch outside that serving area (7.A.3). The serving areas run behind the baseline between the imaginary extensions of the sideline and the centerline (3.A.4.g).</li>
<li><b>The baseline counts as court.</b> The casebook treats a foot touching the baseline during the serve as a service foot fault (Case 1-21). Once you have hit the ball, you can step in.</li>
<li><b>The correct side.</b> In singles you serve from the right when your score is even and from the left when it is odd (5.A.1). In doubles, each side out starts with the player correctly positioned on the right for the team's score (5.B.2). Not sure? You may ask your opponent who the correct server is before the serve (5.C).</li>
</ul>
<h3>Calling the score and the 10-second rule (6.C, 6.D)</h3>
<p>The whole score must be called before you hit the serve; serving while it is still being called is a fault (6.C.1). After the call you have 10 seconds to serve (6.D). How to call the three numbers in doubles: <a href="pickleball-rules-for-beginners.html">pickleball rules for beginners</a>.</p>
<h3>The release (7.B)</h3>
<ul>
<li><b>One hand or only the paddle</b> (7.B.1). The casebook says holding the ball against the paddle face with your other hand, then letting go with both, is illegal (Case 2-24).</li>
<li><b>No spin from the release</b> (7.B.2). Some natural rotation is expected, and you may let the ball roll off the paddle face by gravity. You can add spin with the paddle at contact. If the receiver thinks you spun the release, they may call a replay before returning (7.B.2.a).</li>
<li><b>Visible.</b> The receiver has to be able to see the release, or they may call a replay before the return (7.B.3).</li>
</ul>
<h3>Volley serve vs drop serve (7.C, 7.D)</h3>
<div class="tbl"><table><thead><tr><th>Rule</th><th>Volley serve</th><th>Drop serve</th></tr></thead><tbody>{sv_rows}</tbody></table></div>
<p>On the drop serve, the casebook's shorthand is "Stop and Drop": at the moment of release the ball must be motionless relative to the court, with gravity the only force on it. Walking forward while you drop the ball counts as propelling it and is illegal (Case 2-26).</p>
<h3>Where it has to land (7.E)</h3>
<ul>
<li>Serve to the service court diagonally opposite you. The ball must clear the opponent's non-volley zone, <b>with or without touching the net</b>, and land in the correct service court. There are no lets.</li>
<li>A serve that lands in the kitchen is a fault (7.E.2), and so is one that lands on the kitchen line (8.C). The rules summary says a ball touching any other line is in.</li>
<li>It's a fault if the serve hits a permanent object before landing (7.E.3), your partner or you (7.E.4), or the net post or net support system (13.B.1). If it hits the receiver or the receiver's partner before landing, the fault is on the receiving team (7.E.5).</li>
<li>Then the <a href="pickleball-rules-for-beginners.html">two-bounce rule</a> applies: the receiver must let the serve bounce (10.A).</li>
</ul>
<h3>How many serves you get</h3>
<p>One attempt per server (rules summary). In standard doubles scoring, the first server keeps serving, switching sides after each point, until the team loses a rally; then the partner serves (5.B.5, 5.B.6). At the start of each game only one player on the serving team serves before the side out (5.B). Under the provisional rally scoring option, only one player serves before a side out (14.A.5). Server numbers and the score call: <a href="pickleball-rules-cheat-sheet-2026.html">2026 rules cheat sheet</a>.</p>
<h3>What changed in 2026</h3>
<p>USA Pickleball's 2026 change document lists two serve changes. The word "clearly" was added to the volley serve rules (7.C.1 to 7.C.3), which it says makes them stronger and more enforceable. And the spin rule (7.B.2) now says outright that spin may be applied at paddle contact. In tournaments with a referee, the referee calls service faults and may call a replay before the return when unsure whether a serve requirement was met (20.E). The same document says the 2027 rulebook is due on or about December 15, 2026, so check back then.</p>
<h2>How to hit a pickleball serve, step by step</h2>
<ol>
<li><b>Pick one serve.</b> PickleTip's Sid Parfait tells beginners to choose whichever of the volley or drop serve gives the most repeatable contact. The drop serve gives you an extra moment and removes the volley-serve swing restrictions.</li>
<li><b>Use a routine.</b> USA Pickleball suggests the same pre-serve rhythm each time, such as bouncing the ball or tapping it with the paddle.</li>
<li><b>Set a stable base.</b> A relaxed athletic stance with a little room behind the baseline. For a right-hander, Parfait likes the left foot slightly forward.</li>
<li><b>Grip like a handshake,</b> firm enough that the paddle face stays predictable but without a death grip (PickleTip).</li>
<li><b>Control the ball.</b> On a volley serve, USA Pickleball says to lift the ball slightly before release so it isn't too low at contact. On a drop serve, release from a comfortable height just in front of you on your paddle side.</li>
<li><b>Swing from the shoulder, low to high.</b> USA Pickleball's cue is a pendulum from the shoulder rather than a wrist flick or bent elbow. PickleTip's is "up and over beats hard and flat."</li>
<li><b>Finish through the ball</b> and stay balanced for the return (PickleTip).</li>
</ol>
<h3>Video: volley serve vs drop serve rules</h3>
<div class="vgrid">{embed(SV_VIDEO[0], SV_VIDEO[1], short=False)}</div>
<p class="meta">Steve Paranto on the Pickleball Fountain of Youth channel walks through the volley serve's three elements and the drop serve release, including the 2026 "clearly" wording. The rulebook text above is what counts.</p>
<h2>Where to aim and which serve to hit</h2>
<ul>
<li><b>Deep serve.</b> USA Pickleball says a deep serve is generally most effective: it pushes the returner back and often forces a weaker return. Aim 2 to 3 feet inside the baseline for safety. The Dink's Eric Roddy calls depth the most important feature a serve can have.</li>
<li><b>Toward the backhand,</b> or away from the receiver. USA Pickleball's power lesson suggests making the returner take a step or two sideways, so they can't move forward into the return and reach the kitchen line as easily.</li>
<li><b>Topspin over raw speed.</b> Roddy uses topspin to roll the serve deeper and says a higher, looping topspin serve that lands deep can be as effective as a fast one. Don't overspin it, or you'll miss in the net, wide or long.</li>
<li><b>Slice as a change-up.</b> In singles, Roddy keeps the slice serve as an occasional mix-up because overusing it helps the returner.</li>
<li><b>Variety once you're consistent.</b> USA Pickleball lists drive, lob, inside-out and wide serves as variations to add after the basic serve is reliable. Rules and technique for the high one: <a href="lob-serve-pickleball.html">the lob serve</a>.</li>
<li><b>Beginners: aim at the middle.</b> Parfait's first target is the middle of the service box, which leaves room for small misses. Add depth later.</li>
</ul>
<p>Doubles vs singles: Roddy's advice is a consistent, unattackable serve in doubles and a more aggressive, deep serve in singles, where shorter returns set up easier third shots. After the serve, the serving team stays back for the return because of the two-bounce rule. What comes next: <a href="third-shot-drop.html">the third shot drop</a> and <a href="pickleball-doubles-strategy.html">doubles strategy</a>. The other side of the rally: <a href="pickleball-return-of-serve.html">pickleball return of serve</a>.</p>
<h2>Generating more power</h2>
<p>USA Pickleball's power lesson says serve power starts in the legs, not the arm: start in a closed stance, open the hips before the arm swings, rotate so your chest faces the net at contact, follow through over your shoulder and stay relaxed. PickleTip's Sid Parfait adds a test: hit 5 easy, 5 normal and 5 slightly faster serves, and if the fastest set breaks down, train near the speed where the motion still holds up.</p>
<h2>Common serve mistakes</h2>
<ul>
<li><b>Stepping on the baseline.</b> A service foot fault (7.A.2).</li>
<li><b>Contact above the waist or paddle head above the wrist</b> on a volley serve. Switch to a drop serve if that keeps happening.</li>
<li><b>Tossing or pushing a drop serve</b>, or walking forward as you drop it. Stop and drop (Case 2-26).</li>
<li><b>Spinning the ball out of your hand.</b> Add spin with the paddle, not the release (7.B.2).</li>
<li><b>Serving before the score is fully called</b> (6.C.1).</li>
<li><b>Swinging harder after one good serve.</b> PickleTip says a hard, flat shove is where many beginner serves fall apart; slow down and swing up.</li>
<li><b>Aiming at the lines.</b> A missed serve is a free point (USA Pickleball). Give yourself margin.</li>
</ul>
<h2>Serve practice drills</h2>
<ul>
<li><b>30-serve test.</b> PickleTip's beginner benchmark (a coaching line, not an official standard): make 24 of 30 legal serves with the same routine, twice, before adding depth.</li>
<li><b>Basket of balls.</b> The Dink's Roddy makes 25 serves on each side, with a cone or water bottle as a target, mixing topspin and slice.</li>
<li><b>One-variable drill.</b> Hit 10 normal serves, change one thing (stance, contact point, swing direction), hit 10 more and compare (PickleTip).</li>
</ul>
<p>More: <a href="pickleball-drills.html">pickleball drills</a>, the <a href="pickleball-kitchen-rules.html">kitchen rules</a> and the <a href="pickleball-court-dimensions.html">court dimensions</a> (so you know where the service courts are).</p>
{money_links()}
{sv_faq_html}
{sources([("USA Pickleball: 2026 Official Rulebook (PDF)", RULES, f"rules 3.A.4.g, 5.A.1, 5.B, 5.B.2, 5.B.5, 5.B.6, 5.C, 6.C, 6.D, 7.A to 7.E, 8.C, 10.A, 13.B.1, 14.A.5, 20.E, read {sv_checked}"),
          ("USA Pickleball: 2026 Official Referee Casebook (PDF)", SV_CASES, f"cases 1-21, 2-24 and 2-26, read {sv_checked}"),
          ("USA Pickleball: 2026 Rulebook Change Document (PDF)", RULES_CHANGES, f"entries 2156 (serve spin) and 2299 (volley serve, clearly), 2027 rulebook timing, read {sv_checked}"),
          ("USA Pickleball: Basic Rules Summary (PDF, rev. 1/1/2026)", RULES_SUM, f"one serve attempt per server, read {sv_checked}"),
          ("USA Pickleball: Top 7 pickleball serve tips", SV_USAP_TIPS, f"routine, pendulum swing, toss and drop, deep to the backhand, 2 to 3 feet inside, variations, read {sv_checked}"),
          ("USA Pickleball: How to get max power on your pickleball serve", SV_USAP_POWER, f"closed stance, hips, rotation, serving away from the returner, read {sv_checked}"),
          ("PickleTip: Pickleball serve for beginners (Sid Parfait)", SV_PT_BEG, f"choosing a serve, stance, grip, middle-box target, 30-serve test, read {sv_checked}"),
          ("PickleTip: Pickleball serve mechanics (Sid Parfait)", SV_PT_MECH, f"contact, path, finish, three-speed test, one-variable drill, read {sv_checked}"),
          ("The Dink: Pickleball serving strategy, spin and speed (Eric Roddy)", SV_DINK, f"depth, topspin, slice, singles vs doubles, basket drill, read {sv_checked}"),
          ("YouTube: Pickleball Service Rule Clarification with Steve Paranto (Pickleball Fountain of Youth)", f"https://www.youtube.com/watch?v={SV_VIDEO[0]}", f"embedded video, checked {sv_checked}")])}
{more("guides/how-to-serve-in-pickleball.html")}'''
    page("guides/how-to-serve-in-pickleball.html", "How to Serve in Pickleball: 2026 Serve Rules", srv,
         "How to serve in pickleball: 2026 USA Pickleball rules for the volley and drop serve, feet, spin and net serves, plus technique, deep targets and drills.",
         fresh={"checked": SV_CHECKED, "compare": SV_COMPARE, "faq": sv_faq},
         schema=[sv_faq_ld])

    # ----- Pickleball reset shot (Nov 11, 2026) -----
    # Evergreen technique page for the approved P2 target "pickleball reset shot". Every tip paraphrases the linked
    # USA Pickleball, The Kitchen and Pickleheads pages read on RS_CHECKED. No invented stats, heights or percentages.
    RS_CHECKED = "2026-11-11"
    rs_checked = _dt.date.fromisoformat(RS_CHECKED).strftime("%B %-d, %Y")
    RS_USAP1 = "https://usapickleball.org/pickleball-skills/level-one/pickleball-reset-technique-to-keep-the-ball-down/"
    RS_USAP2 = "https://usapickleball.org/pickleball-skills/level-two/pro-level-pickleball-reset-strategy/"
    RS_K_AVR = "https://thekitchenpickle.com/blogs/tips/attack-vs-reset-in-pickleball-decision-making/"
    RS_K_TZ = "https://thekitchenpickle.com/blogs/tips/pickleball-instruction-winning-the-transition-zone-resets-drop-shots/"
    RS_PH = "https://news.joinpickleheads.com/p/hit-perfect-resets-with-these-3-pointers"
    RS_CHOICE = [
        ("Off balance: leaning or losing your footing", "Reset", "The Kitchen"),
        ("Outstretched: reaching wide for the ball", "Reset", "The Kitchen"),
        ("Off court: running or scrambling", "Reset", "The Kitchen"),
        ("You just popped one up and they are swinging down", "Step back, then reset", "USA Pickleball"),
        ("Their paddle is below the net, so they must hit up", "Paddle up, ready to counter", "USA Pickleball"),
    ]
    rs_faq = [
        ("What is a reset in pickleball?",
         "A reset is a soft, defensive shot you hit when the other team is attacking you, usually in the transition zone or at the kitchen line. Instead of hitting back hard, you absorb the pace and land the ball low in the opponents' kitchen so they cannot keep attacking, which slows the rally back down to dinks."),
        ("How tight should I grip the paddle for a reset?",
         "Very loose. USA Pickleball suggests about a 2 or 3 on a 1 to 10 grip pressure scale, the same as a dink, so the paddle absorbs the ball's power. The Kitchen warns that a tight grip will send the ball flying."),
        ("Why do my resets pop up?",
         "USA Pickleball says resets often pop up when you are leaning one way or moving while you hit. Get behind the ball, stop, and hit from a low, balanced stance with your feet a little wider than your shoulders. For low balls out wide, Pickleheads suggests a more sideways paddle face instead of tip-down."),
        ("When should I reset instead of attack?",
         "The Kitchen's rule of thumb is the three O's: reset when you are off balance, outstretched, or off court. A mediocre third shot is also a cue to stay in the transition zone and be ready to reset rather than force an attack."),
        ("Where should a reset land?",
         "Low in the opponents' kitchen, so they have to let it bounce or hit up. The Kitchen says to aim low into the kitchen and keep the motion small."),
        ("How do I practice resets?",
         "The Kitchen's drill: stand in the transition zone and have a partner hit hard balls at your feet while you soften them back into the kitchen. Start slow, then let your partner speed up."),
    ]
    rs_faq_html, rs_faq_ld = faq(rs_faq)
    rs_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in RS_CHOICE)
    rst = f'''<h1>Pickleball reset shot: how to hit it and when to reset vs attack</h1>
<p class="meta">Built from USA Pickleball's <a href="{RS_USAP1}" target="_blank" rel="noopener">reset technique</a> and <a href="{RS_USAP2}" target="_blank" rel="noopener">pro-level reset strategy</a> tips, The Kitchen's <a href="{RS_K_AVR}" target="_blank" rel="noopener">attack-or-reset checklist</a> and <a href="{RS_K_TZ}" target="_blank" rel="noopener">transition zone lesson</a>, and a <a href="{RS_PH}" target="_blank" rel="noopener">Pickleheads reset tip</a>, all read {rs_checked}. No coaching stats are made up here.</p>
<h2>The short answer</h2>
<ul>
<li><b>What it is:</b> a soft, defensive shot that takes the pace off an attack and lands low in the opponents' kitchen, turning a fast exchange back into a dink rally.</li>
<li><b>Grip:</b> loose, about 2 or 3 out of 10, the same as a dink (USA Pickleball).</li>
<li><b>Body:</b> stop, get low, feet a little wider than your shoulders, weight even.</li>
<li><b>Swing:</b> small and compact, paddle out in front. Absorb the ball rather than swing at it.</li>
<li><b>When:</b> off balance, outstretched or off court, reset instead of attacking (The Kitchen).</li>
</ul>
<h2>Why the reset matters</h2>
<p>After the serve and return, the serving team has to work forward through the transition zone, the area between the baseline and the <a href="pickleball-kitchen-rules.html">kitchen</a>, while the other team is already at the line. The Kitchen points out that the trip is rarely a straight line: the <a href="third-shot-drop.html">third shot drop</a> gets the attention, but the fifth- and seventh-shot drops and resets are often what actually get you to the kitchen. The Kitchen also says the reset is not giving up. It is a tactical choice to get control back.</p>
<h2>How to hit a reset</h2>
<ol>
<li><b>Loosen your grip.</b> USA Pickleball puts reset grip pressure around 2 or 3 on a 1 to 10 scale so the paddle soaks up the pace. Getting attacked makes everyone tense up, so this takes practice.</li>
<li><b>Stop and get balanced.</b> Feet a little over shoulder-width apart, weight even, body still. USA Pickleball says resets pop up when you lean or move as you hit.</li>
<li><b>Lower your body, not just the paddle.</b> In the mid-court, get low and compact instead of standing tall (Pickleheads).</li>
<li><b>Keep it compact.</b> No big swing. The Kitchen says to keep the motion small and controlled, with the paddle out in front like a dink.</li>
<li><b>Use two hands on low, fast balls.</b> Pickleheads suggests a two-handed reset when the ball comes in below your knees, for stability.</li>
<li><b>Turn the face sideways out wide.</b> On a wide ball, a more sideways paddle face, not tip-down, keeps the ball from popping up (Pickleheads).</li>
<li><b>Aim low into the kitchen.</b> The goal is a ball the other team has to let bounce or hit up.</li>
</ol>
<p>If soft hands at the line still feel strange, start with <a href="how-to-dink.html">how to dink</a>. A reset is the same touch under more pressure.</p>
<h2>Reset or attack: a quick read</h2>
<p>The Kitchen's "three O's" checklist and USA Pickleball's "see-saw" cue side by side:</p>
<div class="tbl"><table><thead><tr><th>What you see</th><th>Usual choice</th><th>Source</th></tr></thead><tbody>{rs_rows}</tbody></table></div>
<p>USA Pickleball's see-saw idea: if the opponent's paddle goes up, they are about to swing down, so lower your paddle and get ready to block or reset. If their paddle is below the net, they have to hit up, so raise yours and get ready to counter.</p>
<h2>After you pop one up</h2>
<p>USA Pickleball notes that pros almost always take a big step back right after hitting a ball a little high. The extra distance buys reaction time and room to soften the next ball. Then get low, bend your knees, put your weight behind the paddle and reset into the kitchen instead of trying to counterattack a hard shot.</p>
<h2>Moving forward after a reset</h2>
<p>The Kitchen's advice for the transition zone: after each shot your opponents can't put away, take one or two small steps forward, and <a href="pickleball-split-step.html">split step</a> before they hit so you land balanced. Do not charge the net. If the drop comes back, hit another drop or reset and keep inching in.</p>
<h2>Common reset mistakes</h2>
<ul>
<li><b>Death grip.</b> A tight grip makes the ball fly. Relax toward 2 or 3 out of 10.</li>
<li><b>Hitting on the move.</b> Leaning or moving at contact is how resets pop up. Stop first (see <a href="how-to-stop-popping-up-pickleball.html">how to stop popping up the ball</a> for more fixes and drills).</li>
<li><b>Big swings.</b> Keep it a short block or push, not a stroke.</li>
<li><b>Standing tall in the mid-court.</b> Get your whole body low, not just the paddle.</li>
<li><b>Tip-down on wide balls.</b> Turn the face more sideways.</li>
<li><b>Trying to win the point from a bad spot.</b> If you are off balance, outstretched or off court, reset first.</li>
</ul>
<h2>Reset drills</h2>
<ul>
<li><b>Feet feed (The Kitchen).</b> Stand in the transition zone. Your partner at the kitchen line hits hard balls at your feet, and you soften each one back into the kitchen.</li>
<li><b>Step back and reset.</b> Same setup, but your partner sends you a high ball first. Following USA Pickleball's tip, take a big step back, get low, and reset the next ball.</li>
<li><b>Dink, dink, bang, reset.</b> The kitchen-line pattern from our <a href="pickleball-drills.html">pickleball drills</a> guide includes a reset after every speed-up.</li>
</ul>
<p>A paddle with a softer, more controlled feel can help this shot. See <a href="../best-paddles-for-control.html">best control paddles</a>, <a href="paddle-weight-and-core.html">paddle weight and core</a> and <a href="how-to-choose-a-paddle.html">how to choose a paddle</a>, then check recent prices on the <a href="../price-tracker.html">paddle price tracker</a>.</p>
{money_links()}
{rs_faq_html}
{sources([("USA Pickleball: Pickleball reset technique to keep the ball down", RS_USAP1, f"grip pressure 2 to 3 of 10, balance and a still body, read {rs_checked}"),
          ("USA Pickleball: Pro level pickleball reset strategy", RS_USAP2, f"step back after a pop-up, the see-saw theory, read {rs_checked}"),
          ("The Kitchen: Attack or reset? Memorize this checklist", RS_K_AVR, f"three O's rule, how to reset, feet-feed drill, read {rs_checked}"),
          ("The Kitchen: How to win the transition zone", RS_K_TZ, f"fifth- and seventh-shot drops, small steps forward, split step, read {rs_checked}"),
          ("Pickleheads: Hit perfect resets with these 3 pointers", RS_PH, f"two hands on low balls, sideways paddle face out wide, get low, read {rs_checked}")])}
{more("guides/pickleball-reset.html")}'''
    page("guides/pickleball-reset.html", "Pickleball Reset Shot: How to Hit It and When to Use It", rst,
         "How to hit a pickleball reset shot: loose grip, balanced stance, compact block, when to reset vs attack, what to do after a pop-up, common mistakes and drills.",
         fresh={"checked": RS_CHECKED, "choice": RS_CHOICE, "faq": rs_faq},
         schema=[rs_faq_ld])

    # ----- Pickleball split step (Nov 16, 2026) -----
    # Evergreen footwork page for the approved P3 target "split step pickleball". Every tip paraphrases the linked
    # USA Pickleball, The Kitchen, Pickleheads and Sarah Ansboury pages read on SS_CHECKED. No invented stats or quotes.
    SS_CHECKED = "2026-11-16"
    ss_checked = _dt.date.fromisoformat(SS_CHECKED).strftime("%B %-d, %Y")
    SS_USAP1 = "https://usapickleball.org/pickleball-skills/level-four/how-to-master-the-split-step-for-faster-reactions/"
    SS_USAP2 = "https://usapickleball.org/pickleball-skills/level-two/pickleball-basics-positioning-tips/"
    SS_K1 = "https://thekitchenpickle.com/blogs/tips/split-step-pickleball-instruction/"
    SS_K2 = "https://thekitchenpickle.com/blogs/tips/pickleball-positioning-strategy-basics/"
    SS_PH1 = "https://www.pickleheads.com/guides/beginner-pickleball-mistakes"
    SS_PH2 = "https://news.joinpickleheads.com/p/is-it-time-to-wear-eye-guards-in-pickleball"
    SS_PH3 = "https://news.joinpickleheads.com/p/return-serves-perfectly-like-this"
    SS_SA = "https://sarahansbourypickleballacademy.com/pickleball-split-step-not-split-stop/"
    SS_WHEN = [
        ("Returning serve", "Just as the server is about to make contact with the serve", "Pickleheads"),
        ("Moving up after your return or third shot", "Just before your opponents hit, wherever you are on the way in", "USA Pickleball, The Kitchen"),
        ("In the transition zone", "Before every opponent shot. Don't be moving while they hit at your feet", "The Kitchen (James Ignatowich)"),
        ("At the kitchen line", "As your opponent is about to hit, so you can move sideways for dinks and passes", "Pickleheads, USA Pickleball"),
    ]
    ss_faq = [
        ("What is a split step in pickleball?",
         "A small hop you take just as your opponent makes contact with the ball. You land on the balls of your feet with your feet about shoulder-width apart, knees slightly bent and paddle ready, so you can move in any direction (USA Pickleball, The Kitchen)."),
        ("When should you split step?",
         "Time it to your opponent's contact. USA Pickleball says to start the hop just before they hit, be in the air as their paddle meets the ball, and land as the ball leaves their paddle. The Kitchen's pro James Ignatowich says split-stepping before every shot is critical."),
        ("How big should a split step be?",
         "Small. The Kitchen says you don't need a big jump, and a small hop or a shuffle both work. Coach Sarah Ansboury sees many players jump too big and land hard, jarring their feet, ankles and knees. Land softly."),
        ("Is a split step the same as stopping?",
         "Not quite. It stops your forward momentum (USA Pickleball), but Sarah Ansboury calls it a split step, not a split stop: the goal is a balanced, ready position you can push off from in any direction, not freezing in place, which she says can leave you stuck and popping the ball up."),
        ("Should you split step at the kitchen line?",
         "Yes. USA Pickleball says the split step is useful in every phase of the game, from the baseline to the kitchen line. Pickleheads says the stable base helps you move sideways to cover dinks and passes."),
        ("How do you practice the split step?",
         "Pickleheads suggests running from the baseline toward the kitchen line and doing a split step about halfway, at mid-court. Then add a partner at the kitchen line and time your hop to their contact."),
    ]
    ss_faq_html, ss_faq_ld = faq(ss_faq)
    ss_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in SS_WHEN)
    ss = f'''<h1>Split step in pickleball: when to hop, how to land, and drills</h1>
<p class="meta">Built from USA Pickleball's <a href="{SS_USAP1}" target="_blank" rel="noopener">split step lesson</a> and <a href="{SS_USAP2}" target="_blank" rel="noopener">positioning basics</a>, The Kitchen's <a href="{SS_K1}" target="_blank" rel="noopener">split step guide</a> and <a href="{SS_K2}" target="_blank" rel="noopener">positioning tips from James Ignatowich</a>, Pickleheads tips on <a href="{SS_PH1}" target="_blank" rel="noopener">footwork</a>, <a href="{SS_PH2}" target="_blank" rel="noopener">split stepping</a> and the <a href="{SS_PH3}" target="_blank" rel="noopener">return</a>, and coach <a href="{SS_SA}" target="_blank" rel="noopener">Sarah Ansboury</a>, all read {ss_checked}. No coaching stats are made up here.</p>
<h2>The short answer</h2>
<ul>
<li><b>What:</b> a small hop that lands you balanced on the balls of your feet, ready to move any direction.</li>
<li><b>When:</b> timed to your opponent's contact. Start just before they hit and land as the ball leaves their paddle (USA Pickleball).</li>
<li><b>Landing:</b> feet about shoulder-width apart, knees slightly bent, paddle ready (The Kitchen).</li>
<li><b>Size:</b> small and soft. It is not a jump.</li>
<li><b>Where:</b> everywhere, from the return to the kitchen line, but it matters most while you move forward.</li>
</ul>
<h2>What a split step is</h2>
<p>USA Pickleball describes the split step as a small hop you take just as your opponent makes contact with the ball, putting you on your toes with your weight evenly balanced. The Kitchen points out that tennis players do the same quick hop as the serve is struck. Coach Sarah Ansboury notes the move was originally taught in tennis as "split and step in the direction of the ball," which is a good way to think about it: the hop gets you balanced, and the step takes you to the ball.</p>
<h2>Why it matters</h2>
<ul>
<li><b>It stops you running through the shot.</b> Pickleheads says one of the most common beginner footwork mistakes is still moving forward while swinging, which adds energy that sends the ball long. The Kitchen says hitting on the move is how shots sail long, pop up or lose control.</li>
<li><b>It lets you change direction.</b> USA Pickleball says the split step absorbs your momentum so you can move the other way fast if the ball goes away from where you were running.</li>
<li><b>It sets up resets.</b> USA Pickleball's point: you can't hit an effective <a href="pickleball-reset.html">reset</a> if you are still in motion. The split step gives you a wide, balanced base to hit from.</li>
<li><b>It helps at the line, too.</b> Pickleheads says the stable base makes it easier to move sideways across the kitchen to cover passes and dinks.</li>
</ul>
<h2>How to split step</h2>
<ol>
<li><b>Watch your opponent's paddle.</b> The Kitchen says to time the hop to the moment they hit.</li>
<li><b>Hop lightly.</b> Small hop or a quick shuffle, whichever keeps you light on your feet (The Kitchen).</li>
<li><b>Land balanced.</b> Feet about shoulder-width apart, knees slightly bent, weight forward on the balls of your feet, paddle up and ready.</li>
<li><b>Push off toward the ball.</b> Once you see where it is going, step to it. Sarah Ansboury's reminder: it is a split step, not a split stop.</li>
</ol>
<h2>Timing: the hard part</h2>
<p>USA Pickleball says the movement is easy and the timing is what separates good movers from great ones. Begin the hop just before your opponent hits, be in the air as their paddle makes contact, and land the moment the ball leaves their paddle. That way you are on the ground and ready to push off as soon as you know where the ball is going. USA Pickleball adds that this matters even more against bangers who hit fast drives.</p>
<div class="tbl"><table><thead><tr><th>Where you are</th><th>When to split step</th><th>Source</th></tr></thead><tbody>{ss_rows}</tbody></table></div>
<h2>Using it on the way to the kitchen</h2>
<p>USA Pickleball lists the split step as one of three keys for moving from the baseline to the kitchen line, along with following the ball and staying linked with your partner. The Kitchen's picture is the same: after your return or <a href="third-shot-drop.html">drop</a>, you move forward, and just as your opponent is about to hit, you hop and land ready instead of overrunning the ball.</p>
<p>Pro James Ignatowich, writing for The Kitchen, says too many players fly through the transition zone as if it were a race to the kitchen. Get there quickly, but not at the cost of balance: you do not want to be moving while your opponent is hitting at your feet. He also says to react with your feet first, getting behind the ball instead of stabbing at it with your paddle.</p>
<p>On the return of serve, a Pickleheads tip from coach Tanner Tomassi says to split step just as the server is about to hit, which helps move your weight forward. More on that shot: <a href="pickleball-return-of-serve.html">pickleball return of serve</a>.</p>
<h2>Split step, not split stop</h2>
<p>Sarah Ansboury says many players hear "stop before you hit" and freeze completely. She sees two problems: a big jump that lands hard and jars the feet, ankles and knees, and a full stop that leaves players stuck and popping the ball up. What you want is dynamic stability: a small hop, a soft landing, and a position you can step out of in any direction. USA Pickleball's version of the same idea: stop your forward momentum, then be ready to push off.</p>
<h2>Common split step mistakes</h2>
<ul>
<li><b>Jumping too big.</b> Sarah Ansboury sees players land hard after a big jump. Keep it small and soft.</li>
<li><b>Bad timing.</b> USA Pickleball's target: in the air as their paddle makes contact, landing as the ball leaves it, so you are grounded and ready to push off.</li>
<li><b>Running through the ball.</b> Moving forward while you swing adds energy you didn't plan for.</li>
<li><b>Freezing.</b> Stopping dead instead of staying ready to step to the ball.</li>
<li><b>Paddle before feet.</b> Reaching with the paddle when your feet could have gotten you behind the ball.</li>
</ul>
<h2>Split step drills</h2>
<ul>
<li><b>Baseline to mid-court (Pickleheads).</b> Run from the baseline toward the kitchen line and split step about halfway, at mid-court. Repeat until the hop feels automatic.</li>
<li><b>Contact call.</b> Our variation: a partner at the kitchen line feeds balls as you walk in from the baseline. Split step each time their paddle meets the ball, then move to the ball and hit it soft.</li>
<li><b>Work-Up.</b> The Work-Up drill in our <a href="pickleball-drills.html">pickleball drills</a> guide has you working forward from the baseline while a net player tries to keep you back. Split step before every one of their shots.</li>
</ul>
<p>All that hopping and pushing off is easier in proper court shoes: see <a href="how-to-choose-pickleball-shoes.html">how to choose pickleball shoes</a>. A paddle that suits your game: <a href="how-to-choose-a-paddle.html">how to choose a paddle</a>.</p>
<p>For shuffling, spacing and recovery, see <a href="pickleball-footwork.html">pickleball footwork drills for beginners</a>.</p>
{money_links()}
{ss_faq_html}
{sources([("USA Pickleball: How to master the split step for faster reactions", SS_USAP1, f"definition, stopping momentum, changing direction, timing to the opponent's contact, read {ss_checked}"),
          ("USA Pickleball: Pickleball basics, positioning and kitchen line strategy", SS_USAP2, f"split step as one of three keys for moving up, read {ss_checked}"),
          ("The Kitchen: How to use the split step and stay balanced", SS_K1, f"small hop as the opponent hits, landing stance, tennis comparison, read {ss_checked}"),
          ("The Kitchen: Pickleball positioning strategy basics (James Ignatowich)", SS_K2, f"split step before every shot, feet first, don't fly through the transition zone, read {ss_checked}"),
          ("Pickleheads: 7 pickleball mistakes beginners make", SS_PH1, f"running through the shot, split step fix, baseline to mid-court drill, read {ss_checked}"),
          ("Pickleheads newsletter: Whether it's singles or doubles, split step", SS_PH2, f"stable base, moving sideways at the kitchen, read {ss_checked}"),
          ("Pickleheads newsletter: Return serves perfectly like this (Tanner Tomassi)", SS_PH3, f"split step as the server makes contact, read {ss_checked}"),
          ("Sarah Ansboury Pickleball Academy: Pickleball split step, not a split stop", SS_SA, f"small hop, soft landing, dynamic stability vs a full stop, read {ss_checked}")])}
{more("guides/pickleball-split-step.html")}'''
    page("guides/pickleball-split-step.html", "Split Step in Pickleball: Timing, Footwork and Drills", ss,
         "How to split step in pickleball: what it is, how to time the hop to your opponent's contact, how to land, using it on the way to the kitchen, mistakes, drills and FAQs.",
         fresh={"checked": SS_CHECKED, "when": SS_WHEN, "faq": ss_faq},
         schema=[ss_faq_ld])

    # ----- Pickleball return of serve (Nov 12, 2026) -----
    # Evergreen page for the approved P2 target "pickleball return of serve". Rules come from the 2026 USA Pickleball
    # rulebook (RULES); every tip paraphrases the linked USA Pickleball, The Kitchen and Pickleheads pages read on
    # RT_CHECKED. No invented stats, percentages or quotes.
    RT_CHECKED = "2026-11-12"
    rt_checked = _dt.date.fromisoformat(RT_CHECKED).strftime("%B %-d, %Y")
    RT_USAP1 = "https://usapickleball.org/pickleball-skills/level-three/return-of-serve-tips/"
    RT_USAP2 = "https://usapickleball.org/pickleball-skills/level-three/how-to-return-and-run-to-kitchen-and-keeping-the-ball-low/"
    RT_K = "https://thekitchenpickle.com/blogs/tips/returning-serves-pickleball-strategies/"
    RT_PH1 = "https://news.joinpickleheads.com/p/the-secret-to-a-killer-return-of-serve"
    RT_PH2 = "https://news.joinpickleheads.com/p/a-footwork-fix-for-better-returns"
    RT_OPTIONS = [
        ("Deep and flat", "Against a big server or a team that loves third-shot drives", "Too short and it is easy to attack; can sail long"),
        ("High and lofted", "When you need more time to reach the kitchen", "Better players can punish a high ball; can sail long"),
        ("Down the middle", "Against partners who hesitate over who takes the middle", "A mis-hit opens up both sides"),
        ("Topspin or slice", "Against players who struggle with spin", "Needs precision, or it sits up"),
        ("At the weaker player", "When one opponent has the shakier third shot", "Gets predictable if it is all you do"),
        ("Lob", "When you are struggling to move forward", "Risky against advanced players and in wind"),
    ]
    rt_faq = [
        ("Does the return of serve have to bounce?",
         "Yes, both ways. Under the two-bounce rule in the USA Pickleball rulebook (Rule 10.A), the receiver must let the serve bounce before hitting it, and the serving team must let the return bounce before hitting it. Volleying either ball before it bounces is a fault."),
        ("Where should I stand to return serve?",
         "USA Pickleball suggests the returner stands 2 to 3 feet behind the baseline, which gives you more time to react, while your partner waits at the kitchen line. The correct receiver lines up on the side set by your team's score."),
        ("Where should I aim my return of serve?",
         "Deep and through the middle, slightly toward the opponents' backhands, is USA Pickleball's bread-and-butter return. Aim 2 to 3 feet inside the baseline rather than at the line so the ball does not sail long."),
        ("Should I run to the kitchen after I return?",
         "Yes. USA Pickleball's return-and-run tip says to move up right after the return, because the serving team has to stay back and let your return bounce. Pickleheads adds that you should step into the ball as you hit rather than running through the shot, so you stay balanced."),
        ("When should I hit a high or lob return?",
         "When you need more time to get to the kitchen line. USA Pickleball and The Kitchen both say a higher, slower return buys time, but a high ball gives better players something to attack, and lobs are risky in wind."),
        ("Is it a fault if the serve hits my partner at the kitchen line?",
         "Yes. Under Rule 7.E.5, a serve that hits the receiver or the receiver's partner is a fault against the receiving team, so your partner at the kitchen line should stay clear of the ball."),
    ]
    rt_faq_html, rt_faq_ld = faq(rt_faq)
    rt_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in RT_OPTIONS)
    rtn = f'''<h1>Pickleball return of serve: rules, where to aim and how to get to the kitchen</h1>
<p class="meta">Rules from the <a href="{RULES}" target="_blank" rel="noopener">2026 USA Pickleball Official Rulebook</a>. Tips from USA Pickleball's <a href="{RT_USAP1}" target="_blank" rel="noopener">return of serve tips</a> and <a href="{RT_USAP2}" target="_blank" rel="noopener">return and run</a> lessons, The Kitchen's <a href="{RT_K}" target="_blank" rel="noopener">return options breakdown</a>, and two Pickleheads footwork tips, all read {rt_checked}. No coaching stats are made up here.</p>
<h2>The short answer</h2>
<ul>
<li><b>Rule:</b> let the serve bounce before you hit it. The serving team then has to let your return bounce (Rule 10.A).</li>
<li><b>Stand:</b> 2 to 3 feet behind the baseline, partner at the kitchen line (USA Pickleball).</li>
<li><b>Aim:</b> deep and through the middle, a little toward the backhands, 2 to 3 feet inside the baseline.</li>
<li><b>Swing:</b> short backswing, step into the ball as you hit.</li>
<li><b>Then:</b> move up to the kitchen line before the third shot arrives.</li>
</ul>
<h2>Return of serve rules</h2>
<p>The <a href="pickleball-rules-for-beginners.html">two-bounce rule</a> is the one that shapes every return. Rule 10.A of the 2026 USA Pickleball rulebook says the serve and the return of serve must each bounce before being returned. If the receiver hits the serve out of the air, it is a fault against the receiver (10.A.1). If the server or the server's partner hits the return before it bounces, it is a fault against the serving side (10.A.2). After those two bounces, either side can volley.</p>
<p>The return also has to land in: a ball that first lands outside the opponents' end of the court is a fault (10.C.1), and you cannot let it bounce twice on your side (10.B). Unlike the serve, the return does not have to land in a particular box or past the kitchen. Anywhere in the opponents' court counts.</p>
<p>In doubles, the correct receiver is set by your team's score (Rule 5.B.3), and the rulebook lets a player ask who the correct server or receiver is before the serve. If the serve hits you or your partner, that is a fault against your team (7.E.5), so the partner waiting at the kitchen line should stay out of the ball's path. Teams that want a particular player on a particular side can <a href="pickleball-stacking.html">stack</a> within those position rules.</p>
<h2>Why the return matters</h2>
<p>USA Pickleball points out that the receiving team starts the rally with an edge: because the serving team must wait for the return to bounce, the returner can move up to the <a href="pickleball-kitchen-rules.html">kitchen line</a> while the servers are still at the baseline. The Kitchen calls getting to the kitchen as quickly and efficiently as possible the number one goal of the receiving team. A good return keeps the servers back and makes their <a href="third-shot-drop.html">third shot drop</a> harder.</p>
<h2>Where to stand</h2>
<p>USA Pickleball's starting setup: the returner stands 2 to 3 feet behind the baseline and the partner stands at the kitchen line. Starting back gives you more time to read the serve and set up. Most players like to return with a forehand. USA Pickleball says to move your feet to get there if you can, but if the serve is on your backhand and you can't get around it, hit the backhand rather than stretching.</p>
<h2>How to hit the return</h2>
<ol>
<li><b>Short backswing, eyes on the ball.</b> USA Pickleball says compact swings give more control and fewer errors.</li>
<li><b>Step into the ball as you hit.</b> Pickleheads' tip is to time your first step and your swing together, so your body weight goes into the shot and your momentum carries you toward the kitchen.</li>
<li><b>Don't run through it.</b> The same Pickleheads coach says a common mistake is running through the return to get to the kitchen sooner. With your feet not planted, you lose control. Step, hit, then go.</li>
<li><b>Keep moving forward.</b> Right after contact, head for the kitchen line (USA Pickleball).</li>
</ol>
<h2>Where to aim: the return options</h2>
<p>USA Pickleball's default is deep and through the middle, slightly toward the opponents' backhands. A middle return makes the two servers decide who takes it and cuts down their angles on the third shot. Aim 2 to 3 feet inside the baseline instead of at the line itself: consistency is worth more than painting the line. The Kitchen breaks the options down like this:</p>
<div class="tbl"><table><thead><tr><th>Return</th><th>When to use it</th><th>The risk</th></tr></thead><tbody>{rt_rows}</tbody></table></div>
<p>A few notes from The Kitchen: a deep, flat return keeps the servers hitting their third shot from near or behind the baseline, which limits their options. On spin, The Kitchen says the traditional choice below the 4.5 level is a slice return, but many pros now recommend a flat or topspin return. Whatever you pick, The Kitchen's point is that the return does not need to be a winner. It needs to get you and your partner to the kitchen line.</p>
<h2>Buying time with a higher return</h2>
<p>If you keep getting caught halfway to the kitchen, hit the return higher and slower. USA Pickleball suggests a lob return or a return with more arc to buy time, and The Kitchen says a high, lofted return gives you time to set up at the kitchen even if the servers get a comfortable third shot. The trade-off: better players can punish high balls, and wind makes lobs risky. Technique and aiming: <a href="how-to-lob-in-pickleball.html">how to lob in pickleball</a>.</p>
<h2>After the return: get to the kitchen</h2>
<p>USA Pickleball's "return and run" tip: the two-bounce rule keeps the servers at the baseline for the third shot, so train yourself to return and immediately move forward. With your team at the kitchen and the servers stuck at the baseline, you have a major advantage. If a hard ball comes at you before you get there, block it back soft with a <a href="pickleball-reset.html">reset</a> and keep moving up. Once both teams are at the line, the rally usually turns into <a href="how-to-dink.html">dinks</a>.</p>
<h2>Common return of serve mistakes</h2>
<ul>
<li><b>Volleying the serve.</b> The serve has to bounce first. Hitting it out of the air is a fault.</li>
<li><b>Aiming at the baseline.</b> Aim 2 to 3 feet inside it. Long returns give the point away.</li>
<li><b>Short returns.</b> The Kitchen warns that a return that isn't deep is easier for the servers to attack.</li>
<li><b>Big backswing.</b> Keep it compact for control.</li>
<li><b>Running through the shot.</b> Step into it with planted feet, then move.</li>
<li><b>Admiring the return.</b> Start moving forward right after contact instead of watching where it lands.</li>
<li><b>Lobbing every time.</b> High returns buy time but give strong players an easy ball, and the wind can take them.</li>
</ul>
<h2>Return of serve drills</h2>
<p>These are our partner drills built on the tips above, not an official program:</p>
<ul>
<li><b>Deep target.</b> Put a towel or cones 2 to 3 feet inside the baseline, a little toward the middle. Your partner serves, and you count how many returns land near the target without going long.</li>
<li><b>Return and run.</b> Your partner serves and then plays the third shot. Return deep and get to the kitchen line before they hit. If you are still moving when they hit, split step and go again next ball.</li>
<li><b>Step and swing.</b> Following the Pickleheads cue, say "step" as the ball comes and make your first step and your swing happen together. Start slow and build up.</li>
<li><b>High-arc return.</b> Alternate one deep, flat return with one higher, slower return, and notice how much farther forward the high one lets you get.</li>
</ul>
<p>More partner and solo work: <a href="pickleball-drills.html">pickleball drills</a>. The serving team's side of the same rally: <a href="how-to-serve-in-pickleball.html">how to serve</a> and the <a href="third-shot-drop.html">third shot drop</a>. A paddle that suits your game: <a href="how-to-choose-a-paddle.html">how to choose a paddle</a>.</p>
{money_links()}
{rt_faq_html}
{sources([("USA Pickleball: 2026 Official Rulebook", RULES, "Rules 5.B.3, 7.E.5, 10.A, 10.B and 10.C.1"),
          ("USA Pickleball: Return of serve tips, 8 strategies", RT_USAP1, f"stand 2 to 3 feet back, short backswing, deep and middle, aim 2 to 3 feet inside, lob for time, read {rt_checked}"),
          ("USA Pickleball: Return and run and keeping the ball low", RT_USAP2, f"two-bounce rule and moving up after the return, read {rt_checked}"),
          ("The Kitchen: Returning serves in pickleball, all your options", RT_K, f"deep, lofted, middle, spin, weaker player and lob returns, read {rt_checked}"),
          ("Pickleheads: The secret to a killer return of serve", RT_PH1, f"time your first step with your swing, read {rt_checked}"),
          ("Pickleheads: A footwork fix for better returns", RT_PH2, f"don't run through the shot, keep the swing compact, read {rt_checked}")])}
{more("guides/pickleball-return-of-serve.html")}'''
    page("guides/pickleball-return-of-serve.html", "Pickleball Return of Serve: Rules, Strategy and Drills", rtn,
         "How to return serve in pickleball: the two-bounce rule, where to stand, deep and middle targets, high returns, getting to the kitchen, mistakes and drills.",
         fresh={"checked": RT_CHECKED, "options": RT_OPTIONS, "faq": rt_faq},
         schema=[rt_faq_ld])

    # ----- How to lob in pickleball (Nov 13, 2026) -----
    # Evergreen page for the approved P2 target "how to lob in pickleball". Every tip paraphrases the linked
    # USA Pickleball, The Kitchen and Pickleball.com pages read on LB_CHECKED. No invented stats or quotes beyond
    # what those pages say.
    LB_CHECKED = "2026-11-13"
    lb_checked = _dt.date.fromisoformat(LB_CHECKED).strftime("%B %-d, %Y")
    LB_USAP1 = "https://usapickleball.org/pickleball-skills/level-three/pickleball-lob-shots/"
    LB_USAP2 = "https://usapickleball.org/pickleball-skills/level-three/where-to-hit-overheads-and-where-to-lob/"
    LB_USAP3 = "https://usapickleball.org/pickleball-skills/level-three/how-to-recover-a-lob-that-goes-over-your-head-and-keys-to-hitting-an-overhead-slam/"
    LB_K1 = "https://thekitchenpickle.com/blogs/tips/how-to-lob-in-pickleball-technique-strategies-counters/"
    LB_K2 = "https://thekitchenpickle.com/blogs/tips/pickleball-instruction-defending-against-lobs/"
    LB_PB = "https://pickleball.com/docs/en/article/how-to-hit-a-pickleball-lob"
    LB_TYPES = [
        ("Offensive lob", "From the kitchen line, over opponents who are also at the line and expecting a dink or drive", "Too short gives them an overhead; too long is out. Only 15 feet from kitchen line to baseline"),
        ("Defensive lob", "From deep or wide, when you or your partner need time to get back into position", "Opponents may smash it; USA Pickleball notes a drop can be the safer approach shot"),
        ("Topspin lob", "When you can brush up the back of the ball", "Harder to control; a flat lob sits up after it lands and is easier to chase down"),
        ("Lob return of serve", "When you keep getting caught short of the kitchen after returning", "High balls give strong players something to attack, and wind can push it long"),
    ]
    lb_faq = [
        ("When should you lob in pickleball?",
         "USA Pickleball says the offensive lob works best when both opponents are at the kitchen line expecting a dink or a drive, because surprise is what makes it work. The Kitchen adds the cues: an opponent leaning forward with shoulders toward the net, feet not set, or still recovering after you moved them around."),
        ("When should you not lob?",
         "The Kitchen says to skip it when opponents are off the kitchen line or in the transition zone, when an opponent is very tall or quick, or when a speed-up would win the point. Lobbing too often also kills the surprise, per USA Pickleball."),
        ("Where should you aim a lob?",
         "Deep, near the baseline, and toward the opponent's backhand. USA Pickleball says a backhand overhead is much weaker than a forehand one. Pro James Ignatowich, quoted by The Kitchen, says a cross-court lob has more court to land in, and a down-the-line lob should go over the front opponent's backhand side."),
        ("How do you disguise a lob?",
         "Make it look like your dink: same stance, same small backswing. USA Pickleball says it is the last-second wrist flick and follow-through that turn a dink into a lob, and Pickleball.com says to brush up through the ball and finish high."),
        ("Should a lob have topspin?",
         "Ideally, yes. The Kitchen says a flat lob sits up after it lands, while a topspin lob keeps moving forward after the bounce, so it is harder to run down."),
        ("How do you defend a lob?",
         "Anticipate it, then turn and run instead of backpedaling. USA Pickleball says to get under or slightly behind the ball and hit an overhead out of the air when you can. If it clears you, its question-mark footwork gets you behind the ball so you can hit a drop and move back up."),
    ]
    lb_faq_html, lb_faq_ld = faq(lb_faq)
    lb_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in LB_TYPES)
    lob = f'''<h1>How to lob in pickleball: when, where to aim, and how to defend it</h1>
<p class="meta">Tips from USA Pickleball's <a href="{LB_USAP1}" target="_blank" rel="noopener">lob shots</a>, <a href="{LB_USAP2}" target="_blank" rel="noopener">where to lob</a> and <a href="{LB_USAP3}" target="_blank" rel="noopener">recovering a lob</a> lessons, The Kitchen's <a href="{LB_K1}" target="_blank" rel="noopener">lob technique</a> and <a href="{LB_K2}" target="_blank" rel="noopener">lob defense</a> guides, and <a href="{LB_PB}" target="_blank" rel="noopener">Pickleball.com</a>, all read {lb_checked}. No coaching stats are made up here.</p>
<h2>The short answer</h2>
<ul>
<li><b>When:</b> both opponents are at the kitchen line, leaning in and expecting a dink (USA Pickleball, The Kitchen).</li>
<li><b>How:</b> set up like a dink, then brush up through the ball and finish high.</li>
<li><b>Where:</b> deep, near the baseline, over the opponent's backhand.</li>
<li><b>Spin:</b> topspin if you can; a flat lob sits up.</li>
<li><b>How often:</b> rarely. Surprise is the whole shot.</li>
</ul>
<h2>What a lob is</h2>
<p>USA Pickleball defines the lob as a lofted shot that sends the ball high overhead and deep. It has two jobs. The offensive lob goes over opponents at the <a href="pickleball-kitchen-rules.html">kitchen line</a> to catch them off guard. The defensive lob buys time: if you or your partner get pulled wide or deep, a high, deep ball gives you time to get back into position.</p>
<div class="tbl"><table><thead><tr><th>Type</th><th>When to use it</th><th>The risk</th></tr></thead><tbody>{lb_rows}</tbody></table></div>
<h2>How to hit a lob</h2>
<ol>
<li><b>Look like a dink.</b> Same stance, same short backswing. The Kitchen warns that a big backswing gives the lob away. The best time is mid-<a href="how-to-dink.html">dink</a> exchange.</li>
<li><b>Open the face and brush up.</b> Pickleball.com says to get slightly under the ball and brush upward through contact. USA Pickleball says the last-second wrist flick and follow-through are what turn a dink into a lob.</li>
<li><b>Finish high.</b> A low follow-through makes a flat ball that is easy to smash (Pickleball.com). USA Pickleball's cue is a full follow-through with the paddle at least head high.</li>
<li><b>Add topspin when you can.</b> The Kitchen says a topspin lob dips and keeps moving after it lands; a flat one sits up.</li>
</ol>
<h2>Where to aim</h2>
<p>Deep. USA Pickleball points out there are only 15 feet from the kitchen line to the baseline, so the margin is small: short sets up an overhead, long loses the point. Pickleball.com says to aim for the back third of the court.</p>
<p>Then the backhand. USA Pickleball's "where to lob" lesson says forehand overheads are the most powerful shots in pickleball, while most players can't wind up or reach as well on the backhand side, so a lob over the backhand can even get away with less height. On direction, pro James Ignatowich tells The Kitchen that cross-court gives the ball more room to land, so you can hit it harder, and that a down-the-line lob should go over the front opponent's backhand side.</p>
<h2>When to lob, and when not to</h2>
<p>The Kitchen's checklist for a good moment: your opponent is leaning forward and taking balls out of the air, their shoulders are down toward the net, their feet aren't set, or you have just moved them around the kitchen. Skip the lob when they are back in the transition zone, when an opponent is very tall or fast, or when a speed-up is the better play. USA Pickleball's warning: lob too often and you lose the surprise, and a lob your opponent sees coming is just a couple of side steps and an overhead.</p>
<p>The defensive lob is a different call. When you are pinned deep and both opponents are at the kitchen, a deep lob gives you time to recover. The Kitchen suggests lobbing it back in that spot. When you do get a short or weak reply, use a <a href="third-shot-drop.html">drop</a> or a <a href="pickleball-reset.html">reset</a> to get back to the line.</p>
<h2>The lob return of serve</h2>
<p>If you keep getting caught halfway to the kitchen after returning, USA Pickleball suggests a lob or higher-arc return to buy time. The trade-off is that better players can attack a high ball, and wind makes it risky. More on that choice: <a href="pickleball-return-of-serve.html">pickleball return of serve</a>.</p>
<h2>How to defend a lob</h2>
<ul>
<li><b>Anticipate it.</b> USA Pickleball says it is nearly impossible to lob someone who is ready for it. When your partner is in a dink exchange, you watch for the lob. The Kitchen says to stay low in your dink stance so you can get back.</li>
<li><b>Read the setup.</b> An opponent leaning back or opening up to lift the ball is a cue (The Kitchen). Pickleball.com says an upward brush at contact signals a lob.</li>
<li><b>Turn and run, don't backpedal.</b> All three sources say it: turn sideways and move, because backpedaling is slow and unsafe.</li>
<li><b>Take it in the air if you can.</b> USA Pickleball says letting it bounce gives up the overhead and lets opponents move up. Let it bounce only if you lose it in the sun, can't get under it, or think it is going out.</li>
<li><b>If it clears you, use the question mark.</b> USA Pickleball's footwork: pivot to face the baseline, run straight back watching the ball, then curl around behind it to face the net and hit a drop.</li>
<li><b>Call it.</b> Say "mine" or "yours" early so you and your partner don't collide (Pickleball.com).</li>
</ul>
<p>An overhead is a volley, so the <a href="pickleball-kitchen-rules.html">kitchen rules</a> apply if you are close to the line when you hit it. Technique, footwork and where to aim: <a href="how-to-smash-in-pickleball.html">how to smash in pickleball</a>.</p>
<h2>Lob drills</h2>
<p>These are our partner drills built on the tips above, not an official program:</p>
<ul>
<li><b>Dink, dink, lob.</b> Dink cross-court with a partner. On a call, hit the lob with the same setup as your dink. Your partner tells you whether they saw it coming.</li>
<li><b>Back-third target.</b> Put a towel in the back third of the court near the backhand corner and count how many lobs land past the kitchen-to-baseline midpoint without going long.</li>
<li><b>Turn-and-run.</b> One player stands at the kitchen line, the other feeds lobs over them. The player at the line turns, runs, and either hits an overhead or lets it bounce and hits a drop.</li>
</ul>
<p>More partner and solo work: <a href="pickleball-drills.html">pickleball drills</a>. A paddle that suits your game: <a href="how-to-choose-a-paddle.html">how to choose a paddle</a>.</p>
{money_links()}
{lb_faq_html}
{sources([("USA Pickleball: Pickleball lob shots", LB_USAP1, f"offensive and defensive lob, disguise, 15 feet of margin, returning the lob, read {lb_checked}"),
          ("USA Pickleball: Where to hit overheads and where to lob", LB_USAP2, f"lob to the backhand side, read {lb_checked}"),
          ("USA Pickleball: How to recover a lob that goes over your head", LB_USAP3, f"question-mark footwork, no backpedaling, read {lb_checked}"),
          ("The Kitchen: How to lob in pickleball", LB_K1, f"disguise, topspin, cross-court vs down the line, when and when not to lob, read {lb_checked}"),
          ("The Kitchen: How to defend against the lob", LB_K2, f"reading the setup, turn and move, lobbing back from deep, read {lb_checked}"),
          ("Pickleball.com: How to hit a pickleball lob", LB_PB, f"brush up, finish high, back-third depth, calling the ball, read {lb_checked}")])}
{more("guides/how-to-lob-in-pickleball.html")}'''
    page("guides/how-to-lob-in-pickleball.html", "How to Lob in Pickleball: Technique, Strategy and Defense", lob,
         "How to lob in pickleball: when to lob, how to disguise it, where to aim, topspin, the lob return, how to defend a lob, plus drills and FAQs.",
         fresh={"checked": LB_CHECKED, "types": LB_TYPES, "faq": lb_faq},
         schema=[lb_faq_ld])

    # ----- How to smash in pickleball (Nov 27, 2026) -----
    # Evergreen page for the Growth-approved P2 target "how to smash in pickleball" (The Dink competitor gap, Nov 23).
    # Every tip paraphrases the linked USA Pickleball, PickleballMAX and The Dink pages read on SM_CHECKED. The Rule
    # 11.A.2 momentum point repeats what the live kitchen-rules guide already cites. No invented stats or quotes.
    SM_CHECKED = "2026-11-27"
    sm_checked = _dt.date.fromisoformat(SM_CHECKED).strftime("%B %-d, %Y")
    SM_USAP1 = "https://usapickleball.org/pickleball-skills/level-three/pickleball-overhead-shots/"
    SM_USAP2 = "https://usapickleball.org/pickleball-skills/level-three/how-to-recover-a-lob-that-goes-over-your-head-and-keys-to-hitting-an-overhead-slam/"
    SM_USAP3 = "https://usapickleball.org/pickleball-skills/level-three/where-to-hit-overheads-and-where-to-lob/"
    SM_MAX = "https://www.pickleballmax.com/pickleball-overhead-smash/"
    SM_DINK = "https://www.thedinkpickleball.com/overhead-smash-pickleball-technique-the-complete-guide/"
    SM_SPOTS = [
        ("Short, soft lob and you are set", "Hit it out of the air, at an opponent's feet or into open court", "USA Pickleball"),
        ("Lob drifting deep, or you need time", "Let it bounce, then set up the overhead", "USA Pickleball"),
        ("Opponents pinned at the baseline", "Angle it off the side of the court; take some pace off if you need to", "USA Pickleball, PickleballMAX"),
        ("Ball on your backhand side", "Expect less power; place it rather than trying to blast it", "USA Pickleball"),
        ("Ball dropping below your shoulder, or you're still moving back off balance", "Skip the smash and reset", "The Dink"),
        ("Lob is over your head", "Question-mark footwork, let it bounce, hit a drop", "USA Pickleball"),
    ]
    sm_faq = [
        ("How do you hit an overhead smash in pickleball?",
         "Turn sideways as soon as you see the lob, move back with side shuffles or crossover steps, and get into the trophy position: paddle arm bent at about 90 degrees with the triceps parallel to the ground, other arm pointing up at the ball (USA Pickleball). Contact the ball high and slightly in front of your hitting shoulder, snap the wrist, and follow through down and across your body (PickleballMAX, The Dink)."),
        ("Where should you aim an overhead in pickleball?",
         "At an opponent's feet or into open space, per USA Pickleball, rather than straight at a player. If your opponents are back at the baseline, USA Pickleball says to angle the overhead off the court even if you take some pace off, because strong players handle pace."),
        ("Should you let a lob bounce before smashing it?",
         "Take it out of the air when you can, for the most pressure. USA Pickleball says to let it bounce if you need more time to set up or the ball is drifting deep. If it goes over your head, use the question-mark footwork, let it bounce and hit a drop."),
        ("Why do my overheads go long or into the net?",
         "The Dink says overheads that sail long usually come from contact too far behind the shoulder with the paddle face tilted up, so move contact in front of you and snap the wrist down. PickleballMAX warns the opposite mistake: swinging only straight down puts the ball in the net, so swing out toward your target."),
        ("Is it OK to backpedal for an overhead?",
         "No. USA Pickleball and PickleballMAX both say never to backpedal for an overhead because you can fall backward. Turn sideways and side shuffle, which PickleballMAX calls the safest footwork, or use crossover steps, which are faster but take more practice."),
        ("Should you jump to hit a smash?",
         "The Dink says only if you are fully under control and the ball is out of reach flat-footed, and that most intermediate and advanced players keep both feet on the ground and reach up with a full arm extension instead."),
        ("Can an overhead be a kitchen fault?",
         "Yes. An overhead is a volley, so if you are touching the kitchen when you hit it, or your momentum carries you into the kitchen afterward, it is a fault even after the ball is dead (Rule 11.A.2)."),
    ]
    sm_faq_html, sm_faq_ld = faq(sm_faq)
    sm_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in SM_SPOTS)
    smash = f'''<h1>How to smash in pickleball: overhead technique, footwork and where to aim</h1>
<p class="meta">Tips from USA Pickleball's <a href="{SM_USAP1}" target="_blank" rel="noopener">overhead shots</a>, <a href="{SM_USAP2}" target="_blank" rel="noopener">overhead slam</a> and <a href="{SM_USAP3}" target="_blank" rel="noopener">where to hit overheads</a> lessons, <a href="{SM_MAX}" target="_blank" rel="noopener">PickleballMAX</a> (Todd Jungling, IPTPA-certified instructor) and <a href="{SM_DINK}" target="_blank" rel="noopener">The Dink</a>, all read {sm_checked}. No coaching stats are made up here.</p>
<h2>The short answer</h2>
<ul>
<li><b>Feet first:</b> turn sideways and side shuffle back. Never backpedal (USA Pickleball).</li>
<li><b>Load:</b> trophy position, with the paddle arm at about 90 degrees and the other arm pointing up at the ball.</li>
<li><b>Contact:</b> high, with a straight arm, slightly in front of your hitting shoulder.</li>
<li><b>Swing:</b> compact, snap the wrist, follow through down and across your body.</li>
<li><b>Aim:</b> feet or open court, not the opponent's paddle. Placement beats pace.</li>
</ul>
<h2>What a smash is</h2>
<p>The overhead, or smash, is a hard shot hit from above your head, usually off a weak <a href="how-to-lob-in-pickleball.html">lob</a> or a high, floating ball. USA Pickleball calls it one of the most powerful shots in the game. It is also easy to miss: PickleballMAX points out that a plastic pickleball doesn't fly as far or as fast as a tennis ball, so an overhead is much harder to put away on a pickleball court than on a tennis court. That is why every source here puts footwork and placement ahead of power.</p>
<h2>Footwork: get behind the ball</h2>
<ol>
<li><b>Split step, then turn.</b> PickleballMAX starts with a <a href="pickleball-split-step.html">split step</a> as your opponent hits, then a pivot so your shoulders are sideways to the net.</li>
<li><b>Move back sideways.</b> USA Pickleball: turn sideways and side shuffle if you have to move back, and never backpedal, because it's dangerous. PickleballMAX lists three patterns: the side shuffle (safest but slowest), the crossover step (quicker, takes more practice), or crossovers first and shuffles for the last couple of steps.</li>
<li><b>Behind it, not under it.</b> The Dink's target is a spot where the ball will come down about one to two feet in front of your hitting shoulder. Standing right under it cramps the swing.</li>
<li><b>Weight moving forward.</b> At contact your weight should be shifting from your back foot to your front foot (PickleballMAX, The Dink). Drifting backward means you're late.</li>
</ol>
<h2>The swing</h2>
<ol>
<li><b>Trophy position.</b> USA Pickleball's version: paddle arm at a 90-degree angle with the triceps parallel to the ground, and your non-hitting arm stretched straight up. USA Pickleball and PickleballMAX both say to point at the ball with the free hand to track it and keep your balance.</li>
<li><b>Get the paddle up early.</b> The Dink says a late backswing is the most common reason overheads go long or wide.</li>
<li><b>Contact with a straight arm.</b> USA Pickleball calls this one of the most underrated power tips: hitting with a bent arm keeps you from using your full kinetic chain. The Dink adds that you reach up and forward, not straight up, with the paddle face angled slightly down.</li>
<li><b>Keep it compact and snap.</b> Overheads don't need a huge wind-up (USA Pickleball). Snap the wrist at contact; The Dink says that adds topspin, which keeps a hard ball in the court. PickleballMAX leads with the paddle edge and pronates the forearm just before contact.</li>
<li><b>Finish across.</b> Follow through down and slightly across your body (PickleballMAX), toward your non-dominant hip (The Dink).</li>
</ol>
<h2>Where to aim, and which overhead to hit</h2>
<p>USA Pickleball's rule of thumb: pace doesn't faze strong players, so beat them with placement. Aim at their feet or open space. If both opponents are back at the baseline, don't hit it right at them. Angle it off the side of the court, and it's fine to take some pace off to get the angle. An easy way to learn it is to stagger your stance toward where you want the ball to go, even though that tips off your target. PickleballMAX likes an angle that lands near the kitchen line and runs off the court.</p>
<div class="tbl"><table><thead><tr><th>The ball you get</th><th>What to hit</th><th>Source</th></tr></thead><tbody>{sm_rows}</tbody></table></div>
<p>The backhand side is the hard one. USA Pickleball says forehand overheads are the most powerful shots in pickleball, while most players can't wind up, snap or reach as well on a backhand overhead. That's also why good lobbers aim there.</p>
<h2>Common mistakes</h2>
<ul>
<li><b>Backpedaling.</b> Slow and unsafe. Turn and shuffle.</li>
<li><b>Hitting it long.</b> Usually contact behind your shoulder with the face tilted up (The Dink). Move contact in front and snap down.</li>
<li><b>Hitting it into the net.</b> Swinging only straight down. Swing out toward the target (PickleballMAX).</li>
<li><b>Going for pure power.</b> USA Pickleball says aim at feet or open space instead.</li>
<li><b>Smashing a ball you shouldn't.</b> If it's dropping below shoulder height or you're still backing up off balance, The Dink says to <a href="pickleball-reset.html">reset</a> instead.</li>
<li><b>Stepping into the kitchen.</b> An overhead is a volley. If your momentum carries you into the kitchen afterward, it's a fault even after the ball is dead (Rule 11.A.2; see <a href="pickleball-kitchen-rules.html">kitchen rules</a>).</li>
</ul>
<h2>Smash drills</h2>
<p>The first two are The Dink's; the third is our partner drill built on USA Pickleball's footwork, not an official program:</p>
<ul>
<li><b>Feed and smash.</b> A partner or ball machine feeds lobs from mid-court. Go slowly: footwork first, speed second (The Dink).</li>
<li><b>Hit to a target.</b> Put a cone or towel near where an opponent's feet would be and aim your overheads at it (The Dink).</li>
<li><b>Shuffle and recover.</b> Start at the kitchen line. Your partner lobs over you; turn, shuffle back, then either smash it or, if it clears you, let it bounce and hit a drop. Return to the line after every rep.</li>
</ul>
<p>More drills: <a href="pickleball-drills.html">pickleball drills</a>. The other side of the shot: <a href="how-to-lob-in-pickleball.html">how to lob</a>. Picking a paddle for your game: <a href="pickleball-swing-weight.html">swing weight</a> and <a href="how-to-choose-a-paddle.html">how to choose a paddle</a>.</p>
{money_links()}
{sm_faq_html}
{sources([("USA Pickleball: Pickleball overhead shots", SM_USAP1, f"when to hit it, letting it bounce, compact swing, aim at feet or open space, read {sm_checked}"),
          ("USA Pickleball: Keys to hitting an overhead slam", SM_USAP2, f"no backpedaling, trophy position, straight-arm contact, question-mark footwork, read {sm_checked}"),
          ("USA Pickleball: Where to hit overheads and where to lob", SM_USAP3, f"angle it off the court, staggered stance, backhand overheads are weaker, read {sm_checked}"),
          ("PickleballMAX: Pickleball overhead smash", SM_MAX, f"split step, three footwork patterns, pronation, plastic ball vs tennis, angles near the kitchen line, read {sm_checked}"),
          ("The Dink: Overhead smash pickleball technique", SM_DINK, f"behind not under, contact in front, why overheads go long, jumping, drills, read {sm_checked}")])}
{more("guides/how-to-smash-in-pickleball.html")}'''
    page("guides/how-to-smash-in-pickleball.html", "How to Smash in Pickleball: Overhead Technique and Aim", smash,
         "How to hit an overhead smash in pickleball: footwork, the trophy position, contact, where to aim, when to let it bounce, common mistakes, drills and FAQs.",
         fresh={"checked": SM_CHECKED, "spots": SM_SPOTS, "faq": sm_faq},
         schema=[sm_faq_ld])

    # ----- What is an erne in pickleball (Dec 7, 2026) -----
    # Evergreen shot-and-rules page for the Growth-approved P2 target "what is an erne in pickleball" (PickleTip gap,
    # Nov 30). Rules quote the 2026 USA Pickleball Official Rulebook (3.A.4.c, 11.A-11.A.3, 13.G, 13.H, 13.I.1).
    # Technique and history paraphrase PickleballMAX, DUPR and the PPA Tour's Tyler Loong interview, read ER_CHECKED.
    # Separate from /discount-codes/erne (the ERNE ball-machine brand). No invented stats or quotes.
    ER_CHECKED = "2026-12-07"
    er_checked = _dt.date.fromisoformat(ER_CHECKED).strftime("%B %-d, %Y")
    ER_MAX = "https://www.pickleballmax.com/pickleball-erne-shot/"
    ER_DUPR = "https://www.dupr.com/post/what-is-an-erne-in-pickleball"
    ER_PPA = "https://www.ppatour.com/ppa-blog/what-is-an-erne-in-pickleball/"
    ER_RULES = [
        ("Volley while touching the kitchen or its line", "Fault", "11.A.1; lines are part of the zone (3.A.4.c)"),
        ("Volley after stepping in, before both feet land outside", "Fault", "11.A.3"),
        ("Momentum carries you into the kitchen after the hit", "Fault, even after the ball is dead", "11.A.2"),
        ("Touch the net or net post while the ball is live", "Fault", "13.G"),
        ("Touch the opponent's court while the ball is live", "Fault", "13.H"),
        ("Cross the plane of the net before you hit the ball", "Fault", "13.I.1.a"),
        ("Cross the plane of the net right after you hit it", "Allowed", "13.I.1"),
        ("Hit it in the air while jumping over the kitchen corner, never touching the zone", "Allowed", "11.A; the zone is two-dimensional (3.A.4.c)"),
    ]
    er_faq = [
        ("What is an erne in pickleball?",
         "An erne is a volley hit close to the net from outside the kitchen, usually from beside the sideline, by running around or jumping over the corner of the non-volley zone. PickleballMAX says it usually answers a dink hit straight ahead near the sideline, and lets you hit down on a ball you would otherwise have to hit up."),
        ("Is the erne legal?",
         "Yes. The 2026 USA Pickleball rulebook says all volleys must be initiated outside the non-volley zone (Rule 11.A), and the zone is a two-dimensional area bounded by its lines (Rule 3.A.4.c). Standing outside the sideline next to the net, or hitting the ball in the air while jumping over the corner, is legal as long as you never touch the zone or its lines when volleying."),
        ("Can you run through the kitchen to hit an erne?",
         "Yes, but you can't volley until both feet have touched the playing surface completely outside the kitchen. Hitting it before that is a fault under Rule 11.A.3."),
        ("Why is it called an erne?",
         "It's named after Erne Perry. PickleballMAX says videographer Jeff Shank coined the name at the 2010 USAPA Nationals in Buckeye, Arizona, after watching Perry win rallies with it. Perry didn't invent the shot, which is why it's spelled erne, not ernie."),
        ("What is the difference between an erne and a bert?",
         "PPA pro Tyler Loong describes a bert as the same move made on your partner's side of the court, jumping in front of your partner. He says it takes more commitment because you travel farther."),
        ("How do you defend against an erne?",
         "PickleballMAX says the best defense is to avoid giving one: when you see an opponent moving for it, dink crosscourt or into the middle of their kitchen, where they can't reach without a fault, or lob."),
        ("Should beginners try the erne?",
         "DUPR says it's usually used by players rated 4.0 and above because a mistimed erne leaves you out of position. Tyler Loong told the PPA Tour that 3.0 to 3.5 players should try it and practice it, so long as their partner is ready to cover."),
    ]
    er_faq_html, er_faq_ld = faq(er_faq)
    er_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in ER_RULES)
    erne = f'''<h1>What is an erne in pickleball? Rules, how to hit it and how to stop it</h1>
<p class="meta">Rules from the <a href="{RULES}" target="_blank" rel="noopener">2026 USA Pickleball Official Rulebook</a>. Technique from <a href="{ER_MAX}" target="_blank" rel="noopener">PickleballMAX</a> (Todd Jungling, certified instructor), <a href="{ER_DUPR}" target="_blank" rel="noopener">DUPR</a> and the <a href="{ER_PPA}" target="_blank" rel="noopener">PPA Tour's interview with Tyler Loong</a>, all read {er_checked}. Looking for the ERNE ball machine instead? See <a href="../discount-codes/erne.html">ERNE discount codes</a>.</p>
<h2>The short answer</h2>
<ul>
<li><b>What it is:</b> a volley hit right next to the net from outside the kitchen, usually from beside the sideline.</li>
<li><b>Why it's legal:</b> volleys must start outside the non-volley zone, and the zone is flat. It doesn't extend outside the sidelines or into the air (Rules 11.A, 3.A.4.c).</li>
<li><b>Two ways in:</b> jump over the kitchen corner and hit it in the air, or run through the kitchen and plant both feet outside before you hit (PickleballMAX, DUPR).</li>
<li><b>When:</b> off a dink hit straight ahead near your sideline.</li>
<li><b>Don't:</b> touch the kitchen line, the net or post, or the other side of the court while the ball is live.</li>
</ul>
<h2>Why it's called an erne</h2>
<p>It's named after Erne Perry. PickleballMAX says videographer Jeff Shank coined the term at the 2010 USAPA National tournament in Buckeye, Arizona, after watching Perry win rallies with it again and again. Perry didn't invent the shot, but he made it popular, and because it's named after a person it's spelled "erne," not "ernie."</p>
<h2>Why it works</h2>
<p>A dink near the sideline is usually unattackable: you let it bounce and hit up. PickleballMAX says the erne lets you take that ball near its peak, above the net, and hit down instead. Tyler Loong told the PPA Tour that it cuts off the angle the ball would have had after bouncing and takes time away from your opponent. Even the threat matters: Loong says a known erne player changes what opponents hit, and PickleballMAX adds that the indecision causes unforced errors.</p>
<h2>The erne rules, line by line</h2>
<p>All rule numbers are from the 2026 USA Pickleball Official Rulebook. The kitchen's lines count as part of the kitchen (Rule 3.A.4.c).</p>
<div class="tbl"><table><thead><tr><th>What you do</th><th>Ruling</th><th>Rule</th></tr></thead><tbody>{er_rows}</tbody></table></div>
<p>More on the zone itself: <a href="pickleball-kitchen-rules.html">pickleball kitchen rules</a>.</p>
<h2>How to hit an erne</h2>
<ol>
<li><b>Set it up with your dinks.</b> PickleballMAX suggests mixing the location and depth of your dinks to the player in front of you, then dinking deep toward their sideline. From there the crosscourt angle is hard, so they tend to dink straight ahead, which is the ball you want. Loong looks for a dink down the line, or one your partner hits crosscourt in front of you.</li>
<li><b>Move at their contact.</b> Go just as your opponent hits the ball and is looking down at it, not before (PickleballMAX). DUPR says to get to the edge of the kitchen before the ball crosses the net.</li>
<li><b>Go around, not through, if you can.</b> Jump the corner and hit it in the air without touching the zone, or run through the kitchen and land with both feet outside first (DUPR).</li>
<li><b>Hit at the peak, hit down.</b> DUPR's tip is to time your lunge or jump to hit the ball at its peak.</li>
<li><b>Don't touch anything.</b> No net, no net post, no opponent's court while the ball is live. You may cross the plane of the net only after you hit it (Rules 13.G, 13.H, 13.I.1).</li>
<li><b>Tell your partner.</b> PickleballMAX says your partner has to be ready to cover the spot you just left in case the erne doesn't win the point.</li>
</ol>
<h2>How to defend against an erne</h2>
<ul>
<li><b>Don't feed it.</b> If you see the player across from you sliding toward the sideline, dink crosscourt or into the middle of their kitchen. They can't reach it without a fault (PickleballMAX).</li>
<li><b>Lob.</b> PickleballMAX also lists a <a href="how-to-lob-in-pickleball.html">lob</a> over a player who has committed to the sideline.</li>
<li><b>Watch for patterns.</b> Loong says good players defend ernes well now, which is why an attempt can leave the attacker out of position.</li>
</ul>
<h2>Erne drill</h2>
<p>This is our partner drill built on the tips above, not an official program: one player dinks only straight ahead near the sideline. The other alternates a normal dink with an erne attempt, calling "around" or "through" before moving, and a third player or a phone video checks the feet for kitchen and line contact on every rep. More drills: <a href="pickleball-drills.html">pickleball drills</a> and <a href="how-to-dink.html">how to dink</a>.</p>
{money_links()}
{er_faq_html}
{sources([("USA Pickleball: 2026 Official Rulebook", RULES, f"Rules 3.A.4.c, 11.A-11.A.3, 13.G, 13.H, 13.I.1, read {er_checked}"),
          ("PickleballMAX: Pickleball erne shot", ER_MAX, f"definition, name history, setup, timing, rules, defense, read {er_checked}"),
          ("DUPR: What is an erne in pickleball?", ER_DUPR, f"three legal ways to hit it, 4.0+ note, practice tips, read {er_checked}"),
          ("PPA Tour: What is an erne? (Tyler Loong interview)", ER_PPA, f"erne vs bert, why it works, when to try it, read {er_checked}")])}
{more("guides/pickleball-erne.html")}'''
    page("guides/pickleball-erne.html", "What Is an Erne in Pickleball? Rules and How to Hit It", erne,
         "What an erne is in pickleball, why it's legal under the 2026 rulebook, the kitchen and net rules, how to set it up and hit it, how to defend it, and FAQs.",
         fresh={"checked": ER_CHECKED, "rules": ER_RULES, "faq": er_faq},
         schema=[er_faq_ld])

    # ----- 14mm vs 16mm pickleball paddles (Dec 8, 2026) -----
    # Evergreen comparison for the Growth-approved P2 target "14mm vs 16mm pickleball paddle" (Pickleball Effect gap,
    # Dec 7 pass). The pair table is built only from data/paddles.json: models whose maker publishes a weight for both
    # a 14mm and a 16mm version (plus Volair's per-thickness swing weights). Thickness guidance paraphrases Selkirk,
    # ONIX, Eleven Zero and RPM (maker blogs, attributed as such), read TH_CHECKED. No feel tests, no rankings, no prices.
    from paddle_pages import _labelled
    TH_CHECKED = "2026-12-08"
    th_checked = _dt.date.fromisoformat(TH_CHECKED).strftime("%B %-d, %Y")
    TH_SLK_POWER = "https://www.selkirk.com/blogs/paddles-and-product-education/the-best-pickleball-paddles-for-power"
    TH_SLK_CTRL = "https://www.selkirk.com/blogs/paddles-and-product-education/control-or-power-which-pickleball-paddle-is-best-for-you"
    TH_ONIX = "https://www.onixpickleball.com/blogs/learn-pickleball/14mm-vs-16mm-pickleball-paddles"
    TH_EZ = "https://elevenzerosports.com/blogs/blog/14mm-vs-16mm-pickleball-paddles-what-players-feel"
    TH_RPM = "https://rpmpb.com/blogs/rpm-blog/the-core-power-shift-why-rpmpbs-16mm-core-dominates-the-modern-game"
    th_retrieved = _json.loads((_pl.Path(__file__).resolve().parent / "data" / "paddles.json").read_text()).get("retrieved", "")
    th_pairs = []
    for p in sorted(PP, key=lambda p: (p["brand"].lower(), p["model"].lower())):
        w, sw = _labelled(p.get("weight")), _labelled(p.get("swing_weight"))
        if "14mm" in w and "16mm" in w:
            th_pairs.append((p, w["14mm"], w["16mm"], sw.get("14mm"), sw.get("16mm")))
    th_wdiff = sorted({round(b - a, 2) for _p, a, b, _s, _t in th_pairs})
    th_swd = sorted({int(t - s) for _p, _a, _b, s, t in th_pairs if s is not None and t is not None})
    th_sw_n = sum(1 for *_x, s, t in th_pairs if s is not None and t is not None)
    th_heavier = all(b > a for _p, a, b, _s, _t in th_pairs)
    th_has = lambda p, mm: any(abs(c - mm) < 0.05 for c in cores(p))
    th_n14 = sum(1 for p in PP if th_has(p, 14))
    th_n16 = sum(1 for p in PP if th_has(p, 16))
    th_both = sorted([p for p in PP if th_has(p, 14) and th_has(p, 16)], key=lambda p: (p["brand"].lower(), p["model"].lower()))
    def th_oz(x): return f"{x:g} oz"
    def th_rng(v, unit): return (f"{v[0]:g}{unit}" if len(v) == 1 else f"{v[0]:g}{unit} to {v[-1]:g}{unit}") if v else ""
    th_rows = "".join(
        f'<tr><th scope="row">{alink(p)}</th><td data-label="14mm weight">{th_oz(a)}</td><td data-label="16mm weight">{th_oz(b)}</td>'
        f'<td data-label="14mm swing weight">{f"{s:g}" if s is not None else "Not published"}</td><td data-label="16mm swing weight">{f"{t:g}" if t is not None else "Not published"}</td></tr>'
        for p, a, b, s, t in th_pairs)
    th_dates = sorted({str(p.get("checked") or th_retrieved) for p, *_r in th_pairs})
    th_dates_txt = " and ".join(fmt(d) for d in th_dates if d)
    th_weight_line = (f"In all {len(th_pairs)} pairs, the maker lists the 16mm version as the heavier one, by {th_rng(th_wdiff, ' oz')}."
                      if th_heavier and th_pairs else f"The weight gap between versions in these {len(th_pairs)} pairs ranges by model.")
    th_sw_line = (f" The {th_sw_n} pairs that publish swing weight list a higher number on the 16mm version, by {th_rng(th_swd, '')} points."
                  if th_sw_n and th_swd and th_swd[0] > 0 else "")
    th_faq = [
        ("Is a 14mm or 16mm pickleball paddle better?",
         "Neither is better for everyone. Selkirk describes thinner cores (about 13mm or less) as power cores and thicker cores (about 16mm or more) as control cores, because a thicker core absorbs more of the ball and keeps it on the face longer. For a polymer honeycomb paddle, 14mm usually means more pop and 16mm more touch. Pick the one that fixes the points you lose."),
        ("Should a beginner get a 14mm or 16mm paddle?",
         "ONIX says 16mm is often the safer recommendation for new and intermediate players, because the thicker core tends to give a bigger sweet spot, less sting on off-center hits and more control on dinks, drops and resets. The trade-off is that you supply more of your own pace."),
        ("Does a 16mm paddle weigh more than a 14mm paddle?",
         (f"Not automatically: ONIX notes that total weight depends on the core and face together. But in our database, every model whose maker publishes a weight for both versions lists the 16mm one as heavier, by {th_rng(th_wdiff, ' oz')}." if th_heavier and th_pairs else
          "Not automatically: ONIX notes that total weight depends on the core and face together. Check the listed weight for the exact version you buy.")),
        ("Is a 16mm paddle always softer and less powerful?",
         "No. That rule of thumb was written for polymer honeycomb cores. Eleven Zero says it flips in EPP foam paddles, where the 16mm is the more powerful version and the 14mm the softer one. RPM says its own thermoformed 16mm Elongated carries a higher USA Pickleball PBCoR rating (.44) than its 14mm Elongated (.43). Check the core material on the spec sheet before you read the thickness."),
        ("What about 12mm or 13mm paddles?",
         "Selkirk groups cores of about 13mm or less with power paddles: a stiffer, thinner core gives up some control for pop. Our database has models listed at 13mm (the Selkirk SLK HALO Power, also sold in 16mm) and 12.7mm and 14.3mm (the Paddletek Bantam TKO-C)."),
        ("Can I switch thickness and keep the same paddle?",
         f"Often, yes. Many models come in both thicknesses with the same shape and face, which ONIX says is the cleanest way to compare thickness alone. Our database has {len(th_both)} models listed in both 14mm and 16mm."),
    ]
    th_faq_html, th_faq_ld = faq(th_faq)
    th_both_links = ", ".join(alink(p) for p in th_both[:8])
    halo_p = P("SLK HALO Power")
    thickness = f'''<h1>14mm vs 16mm pickleball paddles: what changes and which to pick</h1>
<p class="meta">Thickness guidance from maker education pages by <a href="{TH_SLK_POWER}" target="_blank" rel="noopener">Selkirk</a>, <a href="{TH_ONIX}" target="_blank" rel="noopener">ONIX</a>, <a href="{TH_EZ}" target="_blank" rel="noopener">Eleven Zero</a> and <a href="{TH_RPM}" target="_blank" rel="noopener">RPM</a>, read {th_checked}. Weights and swing weights come from each maker's product page in our database. We don't playtest or rank paddles.</p>
<h2>The short answer</h2>
<ul>
<li><b>What the number means:</b> the thickness of the core between the two faces, in millimetres. It isn't the paddle's length, width or weight class (ONIX).</li>
<li><b>14mm, in a honeycomb core:</b> stiffer and livelier, with more pop on drives, counters and speed-ups.</li>
<li><b>16mm, in a honeycomb core:</b> absorbs more of the ball, so it plays softer, with more touch on dinks, drops and resets (Selkirk, ONIX).</li>
<li><b>Foam can flip it:</b> Eleven Zero says that in EPP foam paddles the 16mm is the more powerful version. Read the core material first.</li>
<li><b>Not sure?</b> ONIX calls 16mm the safer pick for new and intermediate players.</li>
</ul>
<h2>Why two millimetres matter</h2>
<p>Selkirk explains it as dwell time. The longer the ball stays on the face, the more force the paddle absorbs. A thick core has more room to absorb the ball, which adds control but takes away some of the speed it leaves with. A thin core absorbs less, so the ball comes off faster. Selkirk puts the dividing lines at roughly 13mm or less for power paddles and 16mm or more for control paddles. ONIX adds that mishits are felt more on a thinner core, while a thicker core tends to enlarge the sweet spot and cut down the sting of off-center hits.</p>
<h2>14mm vs 16mm at a glance</h2>
<p>This is a summary of how these makers describe a polymer honeycomb core. It's not our own test.</p>
<div class="tbl"><table><thead><tr><th></th><th>14mm</th><th>16mm</th></tr></thead><tbody>
<tr><th scope="row">Feel</th><td>Firmer, crisper, more feedback</td><td>Softer, more dampened</td></tr>
<tr><th scope="row">Pop on short swings</th><td>More built-in pop</td><td>You supply more of the pace</td></tr>
<tr><th scope="row">Soft game</th><td>Resets need softer hands</td><td>Easier dinks, drops and resets</td></tr>
<tr><th scope="row">Off-center hits</th><td>Felt more</td><td>More forgiving</td></tr>
<tr><th scope="row">Often suggested for</th><td>Players who win with drives, counters and speed-ups</td><td>Newer players and patient, control-first doubles players</td></tr>
</tbody></table></div>
<h2>Check the core material first</h2>
<p>Most 14mm vs 16mm advice was written for polymer honeycomb cores. Eleven Zero says EPP foam runs the other way: the 16mm version plays plush, stable and more powerful, and the 14mm hits softer, with easier resets and quicker counters. RPM makes a similar case for its own thermoformed paddles, which have a foam-injected perimeter: it says the old thin-means-power rule no longer holds and that its 16mm Elongated has a higher USA Pickleball PBCoR rating (.44) than its 14mm Elongated (.43). These are makers describing their own paddles, so treat them as a reason to read the spec sheet, not as a rule for every foam paddle. Franklin's new EPP foam <a href="franklin-whip-paddle.html">WHIP paddle</a> is one example sold in both thicknesses. More on foam builds: <a href="../best-full-foam-paddles.html">full foam paddles</a> and <a href="is-my-paddle-dead.html">core crush signs</a>.</p>
<h2>Same paddle, two thicknesses: what makers publish</h2>
<p>The cleanest comparison is one model sold in both thicknesses, so the shape and face stay the same. These are the models in our database whose maker lists a weight for both the 14mm and the 16mm version, copied from the maker's product page ({th_dates_txt}). Swing weight is shown only where the maker publishes it. We re-checked the JOOLA Perseus Pro V and Volair Pro 1 pages on {th_checked}, and their numbers still match.</p>
<div class="tbl stk"><table><thead><tr><th>Paddle</th><th>14mm weight</th><th>16mm weight</th><th>14mm swing weight</th><th>16mm swing weight</th></tr></thead><tbody>{th_rows}</tbody></table></div>
<p>{th_weight_line}{th_sw_line} That's what these makers publish for these models, not a law: ONIX points out that thicker doesn't automatically mean heavier, because total weight depends on the core and face together. Swing weight is explained in <a href="pickleball-swing-weight.html">pickleball swing weight</a>.</p>
<h2>What's in our database</h2>
<p>{th_n14} paddles in our database list a 14mm core option and {th_n16} list a 16mm option. {len(th_both)} are sold in both, including the {th_both_links}. Thinner options exist too: the {alink(halo_p)} lists {e(halo_p["core"])}, and the {alink(bantam)} lists {e(bantam["core"])}. Browse every 16mm option on the <a href="../best-16mm-paddles.html">16mm paddle filter</a>, or see how ounces and millimetres fit together in <a href="paddle-weight-and-core.html">paddle weight and core</a>. To compare 16mm and thicker cores with foam builds, see our <a href="../best-paddles-for-tennis-elbow.html">tennis elbow paddle spec filter</a>.</p>
<h2>How to choose</h2>
<ol>
<li><b>Find the core material.</b> Honeycomb or foam changes which way the thickness rule points (Eleven Zero).</li>
<li><b>Start from the points you lose.</b> Eleven Zero's rule: if you lose points on resets, go to the softer option in your core (16mm in honeycomb, 14mm in EPP foam). If your drives and attacks don't finish the rally, go the other way.</li>
<li><b>Check the weight of the exact version.</b> The table above shows the 16mm version can be listed heavier even in the same model.</li>
<li><b>Look at shape next.</b> If you mishit on the sides, a wider face may help more than a thicker core. See <a href="elongated-vs-standard-paddle.html">elongated vs standard paddles</a>, <a href="how-to-choose-a-paddle.html">how to choose a paddle</a> and the <a href="../best-elongated-paddles.html">elongated paddle filter</a>.</li>
<li><b>Feel both if you can.</b> ONIX says holding both versions of the same model is the most reliable test.</li>
</ol>
{money_links()}
{th_faq_html}
{sources([("Selkirk: The best pickleball paddles for power", TH_SLK_POWER, f"thick vs thin core, ~13mm power / ~16mm control, dwell time, read {th_checked}"),
          ("Selkirk: Control or power, which paddle is best for you?", TH_SLK_CTRL, f"core thickness for power and control paddles, read {th_checked}"),
          ("ONIX: 14mm vs 16mm pickleball paddles", TH_ONIX, f"what thickness measures, feel, who each fits, weight myth, read {th_checked}"),
          ("Eleven Zero: 14mm vs 16mm pickleball paddles, the real difference", TH_EZ, f"honeycomb vs EPP and MPP foam, choosing rule, read {th_checked}"),
          ("RPM: 16mm vs 14mm core, why the thicker paddle is now more powerful", TH_RPM, f"thermoforming argument and RPM's stated PBCoR figures for its own 14mm and 16mm Elongated, read {th_checked}")])}
{more("guides/14mm-vs-16mm-pickleball-paddles.html")}'''
    page("guides/14mm-vs-16mm-pickleball-paddles.html", "14mm vs 16mm Pickleball Paddles: Which Core Thickness to Pick", thickness,
         "14mm vs 16mm pickleball paddles: how core thickness changes pop, control and feel, why foam cores can flip the rule, maker weights for both versions, and FAQs.",
         fresh={"checked": TH_CHECKED, "pairs": [(p["brand"], p["model"], a, b, s, t) for p, a, b, s, t in th_pairs],
                "counts": [th_n14, th_n16, len(th_both)], "faq": th_faq},
         schema=[th_faq_ld])

    # ----- USA Pickleball approved paddles (Dec 9, 2026) -----
    # Evergreen explainer for the Growth-approved P2 target "usa pickleball approved paddles" (PickleTip gap, Nov 30 pass),
    # with the Dec 8 PPA/MLP blackout-paddle change as the news hook. Every rule and date below was read on the linked
    # page on AP_CHECKED. We link the official lists and never say whether any specific paddle is approved.
    # The USA Pickleball Equipment Standards Manual PDF returned a captcha page on Dec 9, so nothing here cites it.
    AP_CHECKED = "2026-12-09"
    ap_checked = _dt.date.fromisoformat(AP_CHECKED).strftime("%B %-d, %Y")
    AP_USAP_EQ = "https://equipment.usapickleball.org/"
    AP_USAP_LIST = "https://equipment.usapickleball.org/paddle-list/"
    AP_UPAA_LIST = "https://upaa.unitedpickleball.com/approved-paddles/"
    AP_UPAA_DELISTED = "https://upaa.unitedpickleball.com/de-listed-paddles/"
    AP_UPAA_REPORT = "https://upaa.unitedpickleball.com/report-paddle/"
    AP_UPAA_FAQ = "https://upaa.unitedpickleball.com/about-us/"
    AP_UPAA_BLACKOUT = "https://upaa.unitedpickleball.com/update-blackout-paddles/"
    AP_WPM_BLACKOUT = "https://worldpickleballmagazine.com/ppa-mlp-paddle-broadcast-media-license-blackout-paddles-2027/"
    AP_WPM_EUROPE = "https://worldpickleballmagazine.com/ppa-europe-upa-a-paddle-certification-usap-stamp-loophole/"
    AP_WPM_VIETNAM = "https://worldpickleballmagazine.com/vietnam-national-games-pickleball-approved-sticker-forfeit-cand-four-golds/"
    AP_BAD = "https://www.badpickleball.com/news/2026-12-08"
    def ap_x(url, label): return f'<a href="{url}" target="_blank" rel="noopener">{label}</a>'
    ap_faq = [
        ("Where is the USA Pickleball approved paddle list?",
         "On USA Pickleball's equipment site, equipment.usapickleball.org, under Approved Paddles. You can search it by brand name, model name, or both, and click a result for that paddle's details. The 2026 USA Pickleball rulebook says the complete list of approved paddles is posted there."),
        ("Is my paddle approved if it has the USA Pickleball Approved stamp?",
         "Not on the stamp alone. Rule 18.A of the 2026 rulebook says players must confirm that their paddle is approved and listed on the USA Pickleball Approved Paddle List. Search the list for your exact brand and model, not just the brand, because one brand can have models with different status."),
        ("What is the difference between USAP approved and UPA-A approved paddles?",
         "They are two separate certifications with two separate lists. USA Pickleball approval covers USA Pickleball sanctioned play. UPA-A is the testing body of the United Pickleball Association, which runs the PPA Tour and Major League Pickleball, and its certification is what professionals need at those events. UPA-A's FAQ says the two certifications are not the same."),
        ("Do amateurs need a UPA-A certified paddle at PPA events?",
         "No. UPA-A's FAQ says UPA-A certification is not required for amateur play, and that USA Pickleball approved paddles, even without UPA-A certification, are still permitted at all UPA-A amateur events."),
        ("What are blackout paddles?",
         "On the UPA-A approved list, a Blackout Only marking means the paddle must be used in a blacked-out version at professional PPA and MLP events. World Pickleball Magazine explains that this let a brand without a commercial deal with the tours get a certified paddle into pro play with its branding blacked out."),
        ("What changes for blackout paddles in 2027?",
         "UPA-A posted on December 8, 2026 that the PPA Tour and MLP will end the Blackout Paddle Program on January 1, 2027. From then, a paddle in US professional play must be on the UPA-A Approved Paddle List, and its maker must hold a PPA/MLP Broadcast & Media License or be an official PPA or MLP sponsor. Pro play in Asia, Australia, Canada and Europe follows on April 5, 2027. Blackout paddles already on the list or submitted by December 31, 2026 are grandfathered through 2027."),
        ("What happens if my paddle is not approved at a USA Pickleball tournament?",
         "Under Rule 18.A of the 2026 rulebook: found before the match, you switch to a compliant paddle with no penalty. Found during the match, a match forfeit is imposed. Found after the match, the result stands."),
        ("Can I still play with a paddle that is not on the list?",
         "In recreational play, yes. USA Pickleball's equipment FAQ says decertification only applies to sanctioned tournament play and that players can still use those paddles for recreational play."),
    ]
    ap_faq_html, ap_faq_ld = faq(ap_faq)
    approved = f'''<h1>USA Pickleball approved paddles: how to check the USAP and UPA-A lists</h1>
<p class="meta">Rules from the 2026 USA Pickleball rulebook, USA Pickleball's equipment site and UPA-A's own pages, plus the December 8, 2026 PPA/MLP blackout-paddle change. All read {ap_checked}. We link the official lists and don't say whether any paddle is approved: check the list yourself.</p>
<h2>The short answer</h2>
<ul>
<li><b>Two lists, two jobs.</b> The {ap_x(AP_USAP_LIST, "USA Pickleball (USAP) approved paddle list")} covers USA Pickleball sanctioned play. The {ap_x(AP_UPAA_LIST, "UPA-A certified paddles list")} covers professional play at PPA Tour and Major League Pickleball (MLP) events.</li>
<li><b>The list counts, not the logo.</b> The 2026 rulebook says players must confirm their paddle is listed on the USA Pickleball Approved Paddle List. Search your exact brand and model.</li>
<li><b>Amateurs at PPA events:</b> UPA-A says USAP approved paddles are still allowed at all UPA-A amateur events.</li>
<li><b>Pros from January 1, 2027:</b> the PPA Tour and MLP end the Blackout Paddle Program. A pro paddle must be on the UPA-A list, and its maker needs a PPA/MLP Broadcast &amp; Media License or an official sponsorship (Asia, Australia, Canada and Europe from April 5, 2027).</li>
<li><b>Rec play:</b> no list applies. USA Pickleball says decertification only affects sanctioned tournament play.</li>
</ul>
<h2>USAP approved vs UPA-A certified</h2>
<p>USA Pickleball is the governing body behind the official rulebook. Its {ap_x(AP_USAP_EQ, "equipment site")} hosts the approved paddle and ball lists and the manufacturer submission process. It says it has tested pickleball equipment since 2010, using Element U.S. Space &amp; Defense as its third-party lab.</p>
<p>UPA-A is the regulator set up by the United Pickleball Association, the parent company of the PPA Tour and MLP. Its {ap_x(AP_UPAA_FAQ, "FAQ")} says UPA-A certification is not the same as USA Pickleball certification. UPA-A tests performance directly: its lab partner Pickle Pro Labs measures coefficient of restitution, which UPA-A calls Paddle Efficiency Factor (PEF), capped at .385 new and .405 after an accelerated break-in, and spin, capped at 2,100 RPM. A UPA-A certification lasts 24 months from approval.</p>
<div class="tbl"><table><thead><tr><th></th><th>USA Pickleball (USAP)</th><th>UPA-A</th></tr></thead><tbody>
<tr><th scope="row">Covers</th><td>USA Pickleball sanctioned play</td><td>Professional divisions at UPA-A events (PPA Tour, PPA Challengers, MLP and more)</td></tr>
<tr><th scope="row">Official list</th><td>{ap_x(AP_USAP_LIST, "Approved Paddle List")}</td><td>{ap_x(AP_UPAA_LIST, "UPA-A Certified Paddles List")} and {ap_x(AP_UPAA_DELISTED, "De-Listed Paddles")}</td></tr>
<tr><th scope="row">Mark on the paddle</th><td>"USA Pickleball Approved" seal or text treatment (Rule 3.D.1)</td><td>The "UPA PRO CERTIFIED" stamp, plus brand, model name and model number on the face</td></tr>
<tr><th scope="row">Amateurs at PPA events</th><td>Allowed if currently on the USAP list</td><td>Also allowed</td></tr>
</tbody></table></div>
<p>This is a summary of each body's own published rules, read {ap_checked}. It's not a judgment on which test is better.</p>
<h2>How to check if your paddle is approved</h2>
<ol>
<li><b>Find the exact model.</b> Read the brand, model name and, if printed, the model number on the paddle face. Thickness counts: makers often sell 14mm and 16mm versions of one model (see <a href="14mm-vs-16mm-pickleball-paddles.html">14mm vs 16mm paddles</a>), and UPA-A says paddles with physical differences such as thickness must each be certified.</li>
<li><b>Search the USAP list.</b> On the {ap_x(AP_USAP_LIST, "Approved Paddle List")}, search by brand and/or model. USA Pickleball suggests typing only the first few letters if a search comes back empty, then clicking the result for details.</li>
<li><b>For pro events, search the UPA-A list too.</b> UPA-A's FAQ says to search its {ap_x(AP_UPAA_LIST, "Approved Paddle List")} by model and model number, and to check the {ap_x(AP_UPAA_DELISTED, "De-Listed Paddles")} page for models that have been removed. It also has a {ap_x(AP_UPAA_REPORT, "Report Paddle")} form.</li>
<li><b>Check the paddle itself.</b> Rule 3.D.5 bans holes, cracks or delamination that break the surface, rough texturing and sandpaper-like features. Rule 3.D.6 lists the only alterations allowed, such as edge guard tape, weighted tape and grip changes. UPA-A says to retire a paddle that cracks, crunches when you squeeze the face, or rattles. More on worn paddles: <a href="is-my-paddle-dead.html">core crush signs</a>.</li>
<li><b>Check again before a big event.</b> Lists change. USA Pickleball's FAQ says paddles can be decertified if they stop meeting the conditions of certification, and a paddle must comply throughout its whole lifecycle.</li>
</ol>
<h2>What happens with a non-approved paddle in a tournament</h2>
<p>Rule 18.A of the {ap_x(RULES, "2026 USA Pickleball rulebook")} puts the check on the player, and the penalty depends on timing:</p>
<ul>
<li><b>Before the match:</b> switch to a compliant paddle. No penalty (18.A.1).</li>
<li><b>During the match:</b> a match forfeit is imposed (18.A.2).</li>
<li><b>After the match:</b> the result stands (18.A.3).</li>
</ul>
<p>Paddles made before the seal or text requirement must still be on the approved list for sanctioned play (Rule 3.D.1).</p>
<h2>Why the sticker isn't enough: the Vietnam forfeit</h2>
<p>On December 9, 2026, a paddle check decided a women's doubles semifinal at Vietnam's National Sports Games. {ap_x(AP_WPM_VIETNAM, "World Pickleball Magazine reports")} that every paddle at the event had to pass a check and carry the Games' own APPROVED sticker. Referees found that the sticker on one Hải Phòng paddle had come from another paddle that had passed the check, and ruled the pair beaten 0-11, 0-11. The outlets that covered it disagree on the score when play stopped, so we don't give one. {ap_x(AP_BAD, "Bad Pickleball")} also reports the semifinal was awarded after the inspection found the equipment did not meet the rules.</p>
<p>The lesson carries over: a mark shows that some paddle passed, not that yours did. UPA-A's FAQ makes the same point. It says it found non-certified paddles sold in Vietnam in April 2026 bearing or implying UPA-A certification, and that only paddles on its list are certified.</p>
<h2>2027: PPA and MLP end the Blackout Paddle Program</h2>
<p>On December 8, 2026, UPA-A posted an {ap_x(AP_UPAA_BLACKOUT, "update on blackout paddles")} headed "Per PPA &amp; MLP". On the UPA-A list, a "Blackout Only" marking means the paddle must be used blacked out at pro PPA and MLP events. {ap_x(AP_WPM_BLACKOUT, "World Pickleball Magazine")} explains that this let a brand without a commercial relationship with the tours get a certified paddle into pro play with its branding blacked out.</p>
<p>From January 1, 2027, the post says, paddles in professional competition in the USA must:</p>
<ol>
<li>Meet UPA-A certification requirements and appear on the UPA-A Approved Paddle List.</li>
<li>Come from a manufacturer that holds a valid PPA/MLP Broadcast &amp; Media License or is an official sponsor of the PPA Tour or MLP.</li>
</ol>
<p>It applies to all levels of pro competition, including PPA Tour events, PPA Qualifiers, PPA Challengers and MLP. Pro play in Asia, Australia, Canada and Europe gets the same requirements from April 5, 2027.</p>
<p><b>Grandfathering:</b> blackout paddles already on the UPA-A list, or submitted for certification by December 31, 2026, can be used in pro play through all of 2027 without a license or sponsorship. New models submitted from January 1, 2027 that aren't covered need the license or sponsorship.</p>
<p>World Pickleball Magazine counted the UPA-A list on the morning of December 9: 294 paddle entries from 49 brands, with 65 entries from 24 brands marked Blackout Only. That's their snapshot. The list changes, so check it yourself. None of this changes amateur play: UPA-A's FAQ says amateurs at its events can still use USA Pickleball approved paddles on the current list.</p>
<h2>PPA Europe: UPA-A paddles for pros from January 1</h2>
<p>UPA-A's FAQ says that through December 31, 2026, any paddle on the USA Pickleball approved list is eligible at every level of PPA Europe, pro included. From January 1, 2027, UPA-A certification is required for all PPA Europe professional play. It also says paddles with the interim "UPA-A" stamp won't be eligible for pro competition at UPA-A events in 2027. {ap_x(AP_WPM_EUROPE, "World Pickleball Magazine")} covers what that means for European pros. Amateurs are not affected.</p>
<h2>Shopping for a tournament paddle</h2>
<p>Before you buy, look the exact model up on the list for the events you play. Then compare specs in the <a href="../paddles.html">paddle database</a>, read <a href="how-to-choose-a-paddle.html">how to choose a paddle</a> and <a href="paddle-weight-and-core.html">paddle weight and core</a>, or see what the pros use on <a href="../pro-paddles.html">pro paddles</a>. New to tournaments? Start with the <a href="pickleball-rules-for-beginners.html">rules for beginners</a> and the <a href="pickleball-rules-cheat-sheet-2026.html">2026 rules cheat sheet</a>.</p>
{money_links()}
{ap_faq_html}
{sources([("USA Pickleball: 2026 Official Rulebook", RULES, f"Rule 3.D paddle specifications, 3.D.1 seal, 3.D.5 surface features, 3.D.6 alterations, 18.A non-compliant paddles, read {ap_checked}"),
          ("USA Pickleball: Approved Paddle List", AP_USAP_LIST, f"official list and search instructions, read {ap_checked}"),
          ("USA Pickleball: Approved Equipment (equipment FAQ)", AP_USAP_EQ, f"testing since 2010, Element lab, decertification, lifecycle compliance, rec play, read {ap_checked}"),
          ("UPA-A: Certified Paddles List", AP_UPAA_LIST, f"official list and Blackout Only key, read {ap_checked}"),
          ("UPA-A: About us and FAQ", AP_UPAA_FAQ, f"USAP vs UPA-A, amateur rule, PEF and spin limits, pro eligibility, PPA Europe, interim stamp, how to check, read {ap_checked}"),
          ("UPA-A: Update Blackout Paddles (December 8, 2026)", AP_UPAA_BLACKOUT, f"2027 requirements, April 5 date, grandfathering, read {ap_checked}"),
          ("World Pickleball Magazine: PPA and MLP end blackout paddles (December 9, 2026)", AP_WPM_BLACKOUT, f"what blackout meant, list count, read {ap_checked}"),
          ("World Pickleball Magazine: PPA Europe UPA-A paddle rule (December 8, 2026)", AP_WPM_EUROPE, f"January 1 PPA Europe change, read {ap_checked}"),
          ("World Pickleball Magazine: Vietnam National Games sticker forfeit (December 9, 2026)", AP_WPM_VIETNAM, f"moved APPROVED sticker, 0-11, 0-11 ruling, read {ap_checked}"),
          ("Bad Pickleball: News, December 8, 2026", AP_BAD, f"blackout phase-out summary and the Vietnam paddle ruling, read {ap_checked}")])}
{more("guides/usap-approved-paddles.html")}'''
    page("guides/usap-approved-paddles.html", "USA Pickleball Approved Paddles: USAP vs UPA-A Lists", approved,
         "How to check if your paddle is USA Pickleball (USAP) or UPA-A approved, why the stamp alone isn't proof, and the PPA/MLP blackout paddle change for 2027.",
         fresh={"checked": AP_CHECKED, "faq": ap_faq},
         schema=[ap_faq_ld])

    # ----- Franklin WHIP paddle (Dec 10, 2026) -----
    # Growth-approved P1 target "franklin whip paddle" (Nov 30 pass). Launched Dec 9, 2026 (The Dink). Specs, price,
    # approvals and tech copied from Franklin's own WHIP page; lab numbers and verdicts attributed to Pickleball Effect;
    # launch history from The Dink. All read FW_CHECKED. Not in data/paddles.json, so no catalog links or price tracking.
    # No codes are claimed to work on the WHIP; the Franklin code page is linked as-is.
    FW_CHECKED = "2026-12-10"
    fw_checked = _dt.date.fromisoformat(FW_CHECKED).strftime("%B %-d, %Y")
    FW_STOCK_CHECKED = "2026-12-13"
    fw_stock_checked = _dt.date.fromisoformat(FW_STOCK_CHECKED).strftime("%B %-d, %Y")
    FW_FRANKLIN = "https://franklinsports.com/whip"
    FW_SHOP = "https://franklinsports.com/whip-paddle"
    FW_DINK = "https://www.thedinkpickleball.com/franklin-whip-paddle-anna-leigh-waters/"
    FW_PE_H14 = "https://pickleballeffect.com/paddles/franklin-whip-hybrid-14/"
    FW_PE_E14 = "https://pickleballeffect.com/paddles/franklin-whip-elongated-14/"
    FW_PE_E16 = "https://pickleballeffect.com/paddles/franklin-whip-elongated-16/"
    FW_SPECS = [  # (version, size, weight, maker swing weight, maker twist weight) from Franklin's WHIP page
        ("Hybrid 14mm", '16.4" x 7.5"', "7.6-8.0 oz", "111-112", "5.5"),
        ("Elongated 14mm", '16.4" x 7.6"', "7.6-8.0 oz", "112-113", "5.6"),
        ("Elongated 16mm", '16.4" x 7.6"', "7.8-8.1 oz", "117-118", "5.9"),
    ]
    FW_LAB = [  # (version, PE URL, static weight, swing weight, twist weight, spin RPM) from Pickleball Effect's test units
        ("Hybrid 14mm", FW_PE_H14, "7.65 oz", "108", "5.52", "2,231"),
        ("Elongated 14mm", FW_PE_E14, "7.84 oz", "117", "5.78", "2,218"),
        ("Elongated 16mm", FW_PE_E16, "8 oz", "118", "6.00", "2,240"),
    ]
    fw_spec_rows = "".join(f'<tr><th scope="row">{e(v)}</th><td data-label="Length x width">{e(s)}</td><td data-label="Weight">{e(w)}</td><td data-label="Swing weight">{e(sw)}</td><td data-label="Twist weight">{e(tw)}</td><td data-label="Handle">5.7"</td><td data-label="Grip">4.1"</td></tr>' for v, s, w, sw, tw in FW_SPECS)
    fw_lab_rows = "".join(f'<tr><th scope="row"><a href="{u}" target="_blank" rel="noopener">{e(v)}</a></th><td data-label="Static weight">{e(w)}</td><td data-label="Swing weight">{e(sw)}</td><td data-label="Twist weight">{e(tw)}</td><td data-label="Spin (RPM)">{e(r)}</td></tr>' for v, u, w, sw, tw, r in FW_LAB)
    fw_faq = [
        ("Is the Franklin WHIP Anna Leigh Waters' paddle?",
         "Yes. Franklin says the WHIP Series was built with Anna Leigh Waters and shaped by her testing. The Dink reports it is the blacked-out \"question mark\" paddle she has played since the 2026 MLP Finals in August, and that she plays the Hybrid 14mm."),
        ("When did the Franklin WHIP come out?",
         "It went on sale on December 9, 2026, according to The Dink. The same three versions had appeared on the UPA-A approved list in mid-August."),
        ("How much does the Franklin WHIP cost?",
         f"Franklin's WHIP page lists $259.99, and The Dink reports all three versions list at that price. On {fw_stock_checked} Franklin's product page showed the paddle in stock, starting at $259.99. The series page still showed sold out."),
        ("Is the Franklin WHIP USA Pickleball approved?",
         "Franklin says all three versions (Hybrid 14mm, Elongated 14mm and Elongated 16mm) are approved by USA Pickleball and the United Pickleball Association. Check your exact model on the official list before a sanctioned event."),
        ("Which Franklin WHIP should I get, 14mm or 16mm?",
         "The WHIP has an EPP foam core, so the usual rule that 16mm plays softer may not hold. Pickleball Effect called the Elongated 16mm the most playable of the three in its tests, with a more consistent response across the face than the 14mm versions. It found the Hybrid 14mm quick with excellent spin but a small sweet spot."),
        ("How much does the Franklin WHIP weigh?",
         "Franklin lists 7.6-8.0 oz for the Hybrid 14mm and Elongated 14mm, and 7.8-8.1 oz for the Elongated 16mm. Pickleball Effect's test units weighed 7.65 oz, 7.84 oz and 8 oz."),
        ("Is there a Franklin WHIP discount code?",
         "We list the Franklin codes that creators publish on our Franklin discount code page, but we have not confirmed that any of them work on the WHIP. Check the code's terms at checkout."),
    ]
    fw_faq_html, fw_faq_ld = faq(fw_faq)
    whip = f'''<h1>Franklin WHIP paddle: price, specs and which version to pick</h1>
<p class="meta">Specs and approvals from <a href="{FW_FRANKLIN}" target="_blank" rel="noopener">Franklin's WHIP page</a>, read {fw_checked}. Price and stock rechecked {fw_stock_checked}. Launch details from <a href="{FW_DINK}" target="_blank" rel="noopener">The Dink</a>. Lab numbers from Pickleball Effect. We don't playtest or rank paddles.</p>
<h2>The short answer</h2>
<ul>
<li><b>What it is:</b> Franklin's new foam-core paddle line, built with Anna Leigh Waters. The Dink reports it is her "question mark" paddle from the 2026 MLP Finals.</li>
<li><b>On sale:</b> December 9, 2026 (The Dink).</li>
<li><b>Price:</b> $259.99. On {fw_stock_checked} Franklin's <a href="{FW_SHOP}" target="_blank" rel="noopener">product page</a> showed it <b>in stock</b>, starting at that price. The <a href="{FW_FRANKLIN}" target="_blank" rel="noopener">series page</a> still showed sold out.</li>
<li><b>Versions:</b> Hybrid 14mm, Elongated 14mm and Elongated 16mm. The Dink reports Waters plays the Hybrid.</li>
<li><b>Approved:</b> Franklin says all three are approved by USA Pickleball and the United Pickleball Association.</li>
</ul>
<h2>What's inside</h2>
<p>Franklin describes four parts. <b>WHIPCORE</b> is a Japanese "TRI-BLEND" EPP foam core. <b>WHIPFLEX</b> is the face, which combines T700 carbon fiber with fiberglass layers. <b>WHIPCLOSURE</b> is the edge construction that works with the core. <b>GRITLOCK</b> is a textured surface for spin. Each paddle also has an NFC chip in the butt cap: tap it with a phone to register the paddle, check that it's genuine and activate the warranty. The Dink notes this is a big change from Franklin's C45 line, which uses a polypropylene honeycomb core.</p>
<h2>Franklin WHIP specs</h2>
<p>As listed on Franklin's WHIP page, {fw_checked}. Swing and twist weights are Franklin's figures.</p>
<div class="tbl stk g2"><table><thead><tr><th>Version</th><th>Length x width</th><th>Weight</th><th>Swing weight</th><th>Twist weight</th><th>Handle</th><th>Grip</th></tr></thead><tbody>{fw_spec_rows}</tbody></table></div>
<h2>What Pickleball Effect measured</h2>
<p>Pickleball Effect (Braydon Unsicker) lab-tests paddles. These are its numbers for its own test units, which can differ from Franklin's ranges. Its Hybrid 14mm, for example, measured a swing weight of 108, below Franklin's listed 111-112.</p>
<div class="tbl stk g2"><table><thead><tr><th>Version</th><th>Static weight</th><th>Swing weight</th><th>Twist weight</th><th>Spin (RPM)</th></tr></thead><tbody>{fw_lab_rows}</tbody></table></div>
<p>Its verdicts, in short: GRITLOCK held 94% of its texture in abrasion testing on every version. The Hybrid 14mm is quick and light with excellent spin, but its small sweet spot made it hard to control. The Elongated 14mm gets most of its offense from pop rather than drive speed. The Elongated 16mm was "the most playable Whip of the three", with a more consistent response across the face. Pickleball Effect still said most amateur players would find more forgiving options. That's one reviewer's opinion; The Dink also points to John Kew's video review, "I Like One of the 3".</p>
<h2>14mm or 16mm?</h2>
<p>The WHIP is an EPP foam paddle, so the honeycomb rule of thumb (16mm plays softer, 14mm has more pop) may not apply. Franklin points players who want more stability and forgiveness to the 16mm, per The Dink, and Pickleball Effect found it the most consistent. Franklin lists it a little heavier (7.8-8.1 oz vs 7.6-8.0 oz) with a higher swing weight (117-118 vs 111-113). Our <a href="14mm-vs-16mm-pickleball-paddles.html">14mm vs 16mm guide</a> explains why foam can flip the usual rule, and <a href="pickleball-swing-weight.html">pickleball swing weight</a> explains those numbers.</p>
<h2>Hybrid or elongated?</h2>
<p>Franklin says the Hybrid is slightly wider (7.5" vs 7.6" listed for the Elongated, at the same 16.4" length). Both have the same 5.7" handle and 4.1" grip. See <a href="how-to-choose-a-paddle.html">how to choose a paddle</a> and the <a href="../best-elongated-paddles.html">elongated paddle filter</a> for how shape changes reach and sweet spot.</p>
<h2>Before you buy</h2>
<p>At $259.99 this is a premium paddle, and it isn't in our price database yet, so we can't show price drops for it. Check the <a href="../discount-codes/franklin.html">Franklin discount codes</a> we track (we haven't confirmed any work on the WHIP), the wider <a href="../discount-codes.html">pickleball discount codes</a> list, and today's <a href="../deals.html">paddle deals</a> and <a href="../deals/holiday-pickleball-deals-2026.html">holiday paddle deals</a>. If you're switching from a honeycomb paddle, The Dink suggests demoing first. Curious what else the pros play? See <a href="../pro-paddles.html">pro paddles</a>.</p>
{fw_faq_html}
{sources([("Franklin Sports: WHIP Series", FW_FRANKLIN, f"price $259.99, series page still showed sold out, specs, tech, approvals and NFC, read {fw_stock_checked}"),
          ("Franklin Sports: WHIP product page", FW_SHOP, f"in stock, starting at $259.99, read {fw_stock_checked}"),
          ("The Dink: Franklin WHIP paddle, 5 things to know (Dec 9, 2026)", FW_DINK, f"launch date, question-mark paddle history, Waters' version, read {fw_checked}"),
          ("Pickleball Effect: Franklin Whip Hybrid 14 review", FW_PE_H14, f"lab weight, swing and twist weight, spin, verdict, read {fw_checked}"),
          ("Pickleball Effect: Franklin Whip Elongated 14 review", FW_PE_E14, f"lab weight, swing and twist weight, spin, verdict, read {fw_checked}"),
          ("Pickleball Effect: Franklin Whip Elongated 16 review", FW_PE_E16, f"lab weight, swing and twist weight, spin, verdict, read {fw_checked}")])}
{more("guides/franklin-whip-paddle.html")}'''
    page("guides/franklin-whip-paddle.html", "Franklin WHIP Paddle: Price, Specs, 14mm vs 16mm and Reviews", whip,
         "Franklin WHIP paddle, Anna Leigh Waters' foam-core paddle: $259.99, Hybrid 14mm and Elongated 14mm/16mm specs, USAP approval, lab test numbers and FAQs.",
         fresh={"checked": FW_CHECKED, "specs": FW_SPECS, "lab": [x[2:] for x in FW_LAB], "faq": fw_faq},
         schema=[fw_faq_ld])

    # ----- Tennis vs pickleball (Nov 17, 2026) -----
    # Evergreen comparison for the approved P2 target "tennis vs pickleball" (Pickleheads gap, Nov 16 pass).
    # Pickleball specs: 2026 USA Pickleball Official Rulebook + USA Pickleball rules summary. Tennis specs: ITF 2026
    # Rules of Tennis. Players: SFIA 2026 figures (2025 data) via SFIA and Pickleball.com. Coaching notes paraphrase
    # The Dink and Pickleball Warehouse. All read on TP_CHECKED. Square feet and inch gaps are our own arithmetic.
    TP_CHECKED = "2026-11-17"
    tp_checked = _dt.date.fromisoformat(TP_CHECKED).strftime("%B %-d, %Y")
    TP_USAP_RB = "https://usapickleball.org/docs/rules/USAP-Official-Rulebook.pdf"
    TP_USAP_SUM = "https://usapickleball.org/rules/summary/"
    TP_ITF = "https://www.itftennis.com/media/7221/2026-rules-of-tennis-english.pdf"
    TP_SFIA = "https://www.sfia.org/sports-fitness-industry-association/resources/sfia-releases-2026-pickleball-single-sport-report-team-sports-reports-to-follow"
    TP_PBCOM = "https://pickleball.com/news/sfia-report-confirms-over-24-million-americans-playing-pickleball"
    TP_DINK = "https://www.thedinkpickleball.com/3-mistakes-tennis-players-make-in-pickleball/"
    TP_PW = "https://www.pickleballwarehouse.com/learning_center/pickleball/from-tennis-to-pickleball.html"
    TP_CMP = [
        ("Court size", "20 x 44 ft for singles and doubles (Rule 3.A.1)", "78 ft long; 27 ft wide for singles, 36 ft for doubles (ITF Rule 1)"),
        ("Court area", "880 sq ft", "2,106 sq ft singles, 2,808 sq ft doubles"),
        ("Net height", "36 in at the sidelines, 34 in at the center (Rules 3.B.6-7)", "3 1/2 ft (42 in) at the posts, 3 ft (36 in) at the center"),
        ("What you hit with", "Solid paddle: length max 17 in, length + width max 24 in, no weight limit (Rule 3.D)", "Strung racket: max 29 in long and 12.5 in wide (ITF Appendix II)"),
        ("Ball", "Perforated, molded ball with a smooth surface (Rules 1, 3.C)", "Fabric-covered ball, 2.57-2.70 in and 56.0-59.4 g for standard types (ITF Appendix I)"),
        ("Serve", "Underhand: upward arc, contact no higher than the waist, or a drop serve; one attempt (Rule 7, rules summary)", "Ball released by hand and hit before it lands; a second service after a fault (ITF Rules 16, 20)"),
        ("Serve clips the net", "Played if it clears the kitchen and lands in the service court (Rule 7.E)", "A let: the serve is replayed (ITF Rule 22)"),
        ("Scoring", "Traditional: only the serving side scores; games to 11, win by 2. Rally scoring is a provisional option", "15, 30, 40, game, with deuce; sets to six games, win by two, tie-break at 6-all in a tie-break set"),
        ("Special zones", "7-ft non-volley zone (kitchen) on each side; two-bounce rule after the serve", "No no-volley zone; the receiver must let the serve bounce"),
        ("U.S. players in 2025 (SFIA)", "24.3 million", "27.3 million"),
    ]
    tp_faq = [
        ("What is the main difference between pickleball and tennis?",
         "Size and pace. A pickleball court is 20 by 44 feet for both singles and doubles (2026 USA Pickleball rulebook), while a doubles tennis court is 78 by 36 feet (ITF Rules of Tennis). Pickleball is played with a solid paddle and a perforated molded ball, has an underhand serve, and adds two rules tennis does not have: the two-bounce rule and the 7-foot non-volley zone, or kitchen."),
        ("How much smaller is a pickleball court than a tennis court?",
         "By our math, a pickleball court is 880 square feet, under a third of a doubles tennis court (2,808 square feet) and well under half of a singles tennis court (2,106 square feet). Pickleball uses the same court for singles and doubles; tennis singles uses a narrower 27-foot width."),
        ("Is a pickleball net lower than a tennis net?",
         "Yes. A pickleball net is 36 inches at the sidelines and 34 inches at the center (USA Pickleball rules 3.B.6 and 3.B.7). A tennis net is 3.5 feet (42 inches) at the posts and 3 feet (36 inches) at the center (ITF Rule 1), so the pickleball net is 2 inches lower in the middle."),
        ("How is pickleball scored compared to tennis?",
         "In traditional pickleball scoring, only the serving side scores, and games usually go to 11, win by 2 (USA Pickleball). Rally scoring, where every rally scores, is a provisional option. Tennis counts 15, 30, 40 and game, with deuce and advantage, and the first player to six games with a two-game lead wins the set (ITF Rules 5 and 6)."),
        ("Can you serve overhand in pickleball?",
         "No. The volley serve must be hit with the arm moving in an upward arc, with contact no higher than the waist and the paddle head not above the wrist. The alternative is a drop serve off the bounce. Each server also gets only one attempt, unlike tennis, which allows a second service (USA Pickleball rules summary, ITF Rule 20)."),
        ("Do more people play tennis or pickleball?",
         "Tennis still has more players. SFIA figures for 2025 put tennis at 27.3 million U.S. players and pickleball at 24.3 million, but pickleball grew 22.8% year over year versus 6.2% for tennis (as reported by Pickleball.com). SFIA calls pickleball the fastest-growing sport in the country for five straight years."),
        ("Do tennis skills transfer to pickleball?",
         "Many do. Pickleball Warehouse says groundstrokes, return of serve, slice volleys, lobs and overheads use similar motions. The habits to change are a big backswing, trying to hit through opponents from the baseline, and impatience in dink rallies, according to former college tennis coach and PPA pro Eric Roddy in The Dink."),
    ]
    tp_faq_html, tp_faq_ld = faq(tp_faq)
    tp_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in TP_CMP)
    tvp = f'''<h1>Tennis vs pickleball: court, net, rules, scoring and gear compared</h1>
<p class="meta">Pickleball numbers from the <a href="{TP_USAP_RB}" target="_blank" rel="noopener">2026 USA Pickleball Official Rulebook</a> and USA Pickleball's <a href="{TP_USAP_SUM}" target="_blank" rel="noopener">rules summary</a>; tennis numbers from the <a href="{TP_ITF}" target="_blank" rel="noopener">ITF 2026 Rules of Tennis</a>; player counts from <a href="{TP_SFIA}" target="_blank" rel="noopener">SFIA</a>. All read {tp_checked}. Square-foot and inch comparisons are our own arithmetic.</p>
<h2>The short answer</h2>
<ul>
<li><b>Court:</b> pickleball is 20 x 44 ft for singles and doubles; a doubles tennis court is 78 x 36 ft.</li>
<li><b>Net:</b> pickleball is 34 in at the center, tennis 36 in.</li>
<li><b>Gear:</b> a solid paddle and a perforated ball vs a strung racket and a felt ball.</li>
<li><b>Serve:</b> underhand, one try in pickleball; tennis gives you a second serve. More: <a href="how-to-serve-in-pickleball.html">how to serve in pickleball</a>.</li>
<li><b>Scoring:</b> games to 11, win by 2 (serving side scores) vs 15-30-40 games and six-game sets.</li>
<li><b>Rules tennis doesn't have:</b> the two-bounce rule and the 7-ft kitchen.</li>
</ul>
<h2>Side-by-side</h2>
<div class="tbl"><table><thead><tr><th></th><th>Pickleball</th><th>Tennis</th></tr></thead><tbody>{tp_rows}</tbody></table></div>
<h2>Court size</h2>
<p>The 2026 USA Pickleball rulebook (Rule 3.A.1) sets the court at 20 feet wide and 44 feet long, the same for singles and doubles. The ITF Rules of Tennis set a tennis court at 78 feet long, 27 feet wide for singles and 36 feet wide for doubles. By our math, the pickleball court is 880 square feet against 2,808 for doubles tennis, so it is under a third of the size. Full layout, kitchen and space numbers: <a href="pickleball-court-dimensions.html">pickleball court dimensions</a>.</p>
<p>Can you play pickleball on a tennis court? Yes, with pickleball lines and a net at pickleball height. The court dimensions guide links the USA Pickleball and American Sports Builders Association construction manual, which has a section on tennis conversions.</p>
<h2>Net height</h2>
<p>A pickleball net is 36 inches at the sidelines and 34 inches at the center (Rules 3.B.6 and 3.B.7). A tennis net is 3 1/2 feet at the posts and 3 feet at the center (ITF Rule 1). The center difference is just 2 inches, so if you are setting up pickleball on a tennis court, lowering the center strap matters more than you might think.</p>
<h2>Paddle vs racket, and the ball</h2>
<p>A pickleball paddle has no strings. The rulebook says it must be made of rigid, non-compressible material, the length can't exceed 17 inches, length plus width can't exceed 24 inches, and there is no weight limit (Rule 3.D). A tennis racket can be up to 29 inches long and 12.5 inches wide (ITF Appendix II). The balls are just as different: pickleball uses a perforated, molded ball with a smooth surface, while a standard tennis ball is fabric-covered, 2.57 to 2.70 inches across and 56.0 to 59.4 grams (ITF Appendix I). Pickleball Warehouse notes that tennis players are used to longer swings because of the bigger court, longer racquet and faster, heavier ball.</p>
<p>New to paddles? Start with <a href="how-to-choose-a-paddle.html">how to choose a paddle</a>, take the <a href="../paddle-quiz.html">paddle quiz</a>, or browse our <a href="../best-paddles-for-tennis-players.html">paddles for tennis players</a> filter (elongated, 16mm core).</p>
<h2>The serve</h2>
<p>This is where tennis players notice the difference first. In pickleball, the volley serve must be hit with an upward arc, contact can't be above the waist, and the paddle head can't be above the wrist. A drop serve, hit after the ball bounces, is also allowed. You serve diagonally, the ball has to clear the kitchen, and each server gets only one attempt (USA Pickleball rules summary). If the serve clips the net and still lands in the right box, it is in play (Rule 7.E).</p>
<p>In tennis, the server releases the ball and hits it before it lands, gets a second service after a fault, and a serve that touches the net and is otherwise good is a let and replayed (ITF Rules 16, 20 and 22). Pickleball Warehouse describes the pickleball serve as essentially a groundstroke from the hand or off the bounce, a lot like a tennis feed.</p>
<h2>Scoring</h2>
<p>Traditional pickleball uses side-out scoring: only the serving side scores, and games are normally played to 11, win by 2 (tournaments may play to 15 or 21). In doubles, both partners serve before the serve passes to the other team, except at the start of each game. Rally scoring, where a point is scored on every rally, is provisionally approved as an option. Tennis scores 15, 30, 40 and game, with deuce and advantage, and a set goes to the first player to win six games with a two-game margin, with a tie-break at six games all in a tie-break set (ITF Rules 5 and 6). The full rundown: <a href="pickleball-rules-for-beginners.html">pickleball rules for beginners</a>, and for the three-number doubles call, <a href="how-to-keep-score-in-pickleball.html">how to keep score in pickleball</a>.</p>
<h2>Two rules tennis doesn't have</h2>
<p><b>The two-bounce rule.</b> The serve and the return must each bounce before being hit (Rule 10.A). USA Pickleball says the rule eliminates the serve-and-volley advantage and extends rallies. Pickleball Warehouse adds that the serve-and-volley instinct is one of the easiest ways to spot a new tennis convert, and that in doubles the serving team usually starts with both players back, not one at the net.</p>
<p><b>The kitchen.</b> The non-volley zone extends 7 feet from the net on each side, and you can't volley while standing in it or let your momentum carry you into it after a volley. You can step in to play a ball that has bounced. Details and edge cases: <a href="pickleball-kitchen-rules.html">pickleball kitchen rules</a>.</p>
<h2>Strategy: why pickleball plays differently</h2>
<p>Former college tennis coach and PPA pro Eric Roddy, writing in <a href="{TP_DINK}" target="_blank" rel="noopener">The Dink</a>, says doubles pickleball is "more ping pong than tennis." Once players are at the kitchen there is almost no time for a big backswing. He also notes that winners hit straight through opponents, common in tennis, are much less common once the skill gap narrows, so placement and spin matter more than power. Tennis converts who drive from everywhere have to learn the <a href="third-shot-drop.html">third shot drop</a>, the <a href="pickleball-reset.html">reset</a> and patient <a href="how-to-dink.html">dinking</a>.</p>
<h2>Switching from tennis: what to keep, what to change</h2>
<ul>
<li><b>Keep:</b> groundstrokes, return of serve, slice volleys, lobs and overheads use similar motions, per <a href="{TP_PW}" target="_blank" rel="noopener">Pickleball Warehouse</a>. Roddy says players who liked drop shots, volleys and angles in tennis usually convert faster.</li>
<li><b>Shorten your swing.</b> Roddy's cue: imagine a hula hoop around your waist and keep the paddle inside it. Pickleball Warehouse says the closer you are to the kitchen, the shorter the swing.</li>
<li><b>Be patient at the line.</b> Wait for a ball near or above net height before attacking; Pickleball Warehouse says impatience in dink rallies is one of the biggest adjustments.</li>
<li><b>Stay open at the kitchen.</b> Use an open stance and shuffle or <a href="pickleball-split-step.html">split step</a> instead of crossing your feet (Pickleball Warehouse).</li>
<li><b>Roll your volleys.</b> Topspin volleys are standard at intermediate and higher levels of pickleball, far more than in tennis (Pickleball Warehouse).</li>
</ul>
<p>Footwear crosses over too: see <a href="how-to-choose-pickleball-shoes.html">how to choose pickleball shoes</a> for court shoes vs running shoes. Ready to practice? Try these <a href="pickleball-drills.html">pickleball drills</a>.</p>
<h2>Which sport has more players?</h2>
<p>Tennis, for now. <a href="{TP_PBCOM}" target="_blank" rel="noopener">Pickleball.com</a>, reporting SFIA's 2026 participation report, puts 2025 U.S. tennis participation at 27.3 million (up 6.2% year over year) and pickleball at 24.3 million (up 22.8%). SFIA says pickleball has been the fastest-growing sport in the country for five straight years and grew from 4.2 million players in 2020.</p>
{money_links()}
{tp_faq_html}
{sources([("USA Pickleball: 2026 Official Rulebook", TP_USAP_RB, f"court 3.A.1, net 3.B.6-7, paddle 3.D, ball 3.C, serve 7, two-bounce 10.A, scoring 4 and 14.A, read {tp_checked}"),
          ("USA Pickleball: Pickleball rules summary", TP_USAP_SUM, f"serve rules, one serve attempt, side-out and rally scoring, two-bounce rule, kitchen, read {tp_checked}"),
          ("ITF: 2026 Rules of Tennis", TP_ITF, f"court and net (Rule 1), racket (Appendix II), scoring (Rules 5-6), service and let (Rules 16, 20, 22), ball (Appendix I), read {tp_checked}"),
          ("SFIA: 2026 Pickleball Single Sport Report release", TP_SFIA, f"24.3 million players in 2025, 4.2 million in 2020, fastest-growing five years, read {tp_checked}"),
          ("Pickleball.com: SFIA report confirms over 24 million Americans playing pickleball", TP_PBCOM, f"pickleball +22.8%, tennis 27.3 million (+6.2%) in 2025, read {tp_checked}"),
          ("The Dink: 3 mistakes tennis players make in pickleball (Eric Roddy)", TP_DINK, f"backswing, power vs placement, shot selection, read {tp_checked}"),
          ("Pickleball Warehouse: From tennis to pickleball", TP_PW, f"shared strokes, swing length, open stance, two-bounce rule, read {tp_checked}")])}
{more("guides/tennis-vs-pickleball.html")}'''
    page("guides/tennis-vs-pickleball.html", "Tennis vs Pickleball: Court Size, Net, Rules and Scoring Compared", tvp,
         "Tennis vs pickleball side by side: court size (20x44 vs 78x36 ft), net height, paddle vs racket, serve, scoring, the kitchen, and tips for tennis converts.",
         fresh={"checked": TP_CHECKED, "cmp": TP_CMP, "faq": tp_faq},
         schema=[tp_faq_ld])

    # ----- How to keep score in pickleball (Nov 26, 2026) -----
    # Evergreen scoring guide, Growth-approved P2 "how to keep score in pickleball" (approved 2026-11-23; The Dink gap).
    # Every rule below was read on KS_CHECKED in the 2026 USA Pickleball Official Rulebook (Sections 1, 4, 5, 6, 14.A,
    # 15.C, 21.B, 21.F), the 2026 Rulebook Change Document (entries 2135, 2242, 2308) and two USA Pickleball how-to pages.
    # No tour (PPA/MLP) deviations claimed; no invented rule numbers or quotes.
    KS_CHECKED = "2026-11-26"
    ks_checked = _dt.date.fromisoformat(KS_CHECKED).strftime("%B %-d, %Y")
    KS_HOW = "https://usapickleball.org/pickleball-skills/level-one/how-to-keep-score-in-pickleball/"
    KS_SIDEOUT = "https://usapickleball.org/blog-category/pickleball-scoring-positioning-side-out-scoring/"
    ks_faq = [
        ("How do you keep score in pickleball doubles?",
         "Before each serve, call three numbers: the serving team's score, the receiving team's score, then the server number (1 or 2). Only the serving team can score a point, and it scores by winning the rally. Each game starts at 0-0-2. When the first server loses a rally, the partner serves; when the second server loses a rally, it's a side out and the other team serves."),
        ("Why does a pickleball game start at 0-0-2?",
         "To reduce the advantage of serving first, only one player on the starting team serves in the first service turn of each game. That player is treated as the second server, so the first lost rally is a side out. USA Pickleball's 2026 rulebook says the score is called \"zero - zero - two\" to start each game."),
        ("How do you keep score in pickleball singles?",
         "Call two numbers: the server's score, then the receiver's score, starting at 0-0. The server serves from the right when their own score is zero or even and from the left when it is odd, keeps serving while winning rallies, and loses the serve (a side out) when they lose a rally."),
        ("What score do you play to in pickleball?",
         "Usually 11, and you must lead by at least 2, so a game can go past 11. USA Pickleball's tournament formats also include games to 15 or 21, all win by two (team play may allow win by one)."),
        ("Is rally scoring allowed in pickleball in 2026?",
         "Yes, as a provisional option. In rally scoring, whoever wins the rally scores, even the receiving side, and the score is called with two numbers. New for 2026, the receiving side can win the game on a rally; in 2025 it couldn't. Sanctioned tournaments can't use it in double-elimination doubles events, 2026 Golden Ticket events or the 2026 National Championships."),
        ("What happens if someone calls the wrong score?",
         "Under the 2026 rulebook, a player may stop play to fix the score before the return of serve is hit; the rally is then replayed with the correct score. If you stop play to challenge a score that was actually correct, or wait until after the return of serve, it's a fault against you. If nobody stops the rally, its result stands and the score is fixed before the next serve."),
        ("How can I tell if the score is right?",
         "Use USA Pickleball's odd/even check: remember who served first for each team. When that player is on the right side, their team's score should be even; on the left side, it should be odd. If it doesn't line up, the score or the positions are off."),
    ]
    ks_faq_html, ks_faq_ld = faq(ks_faq)
    keep = f'''<h1>How to keep score in pickleball: doubles, singles and rally scoring (2026)</h1>
<p class="meta">Based on the <a href="{RULES}" target="_blank" rel="noopener">2026 USA Pickleball Official Rulebook</a> (Sections 4 to 6, 14 and 15), the <a href="{RULES_CHANGES}" target="_blank" rel="noopener">2026 Rulebook Change Document</a> and USA Pickleball's own <a href="{KS_HOW}" target="_blank" rel="noopener">how to keep score</a> guide. All read {ks_checked}. The rulebook wins if we ever disagree, and pro tours can publish their own rules.</p>
<h2>The short answer</h2>
<ul>
<li><b>Doubles:</b> call three numbers before every serve: serving team's score, receiving team's score, server number (1 or 2). Start at 0-0-2.</li>
<li><b>Singles:</b> call two numbers: server's score, then receiver's score. Start at 0-0.</li>
<li><b>Who scores:</b> in standard (side-out) scoring, only the serving side, by winning the rally.</li>
<li><b>Winning:</b> typically first to 11, leading by at least 2.</li>
<li><b>Rally scoring:</b> a provisional option where every rally scores; call two numbers, even in doubles.</li>
</ul>
<h2>Standard scoring in one paragraph</h2>
<p>Rule 4.A of the 2026 rulebook: "A point is scored by serving the ball and winning the rally." If the receiving side wins the rally, it gets no point; it only wins the serve back. The server alternates serving areas after each point and keeps serving until losing a rally. The rulebook's introduction says the first player or team to score 11 points with at least a 2-point lead typically wins, and USA Pickleball notes a game may run past the scheduled ending score to get that 2-point margin. The server normally calls the score, and the whole score must be called before the serve is hit (Rules 6.B and 6.C).</p>
<h2>How to keep score in doubles</h2>
<p>Call the score as three numbers (Rule 6.B.2): <b>serving team's score, receiving team's score, server number</b>. "4-2-1" means the serving team has 4, the receivers have 2, and the first server of this turn is serving.</p>
<ul>
<li><b>Start at 0-0-2.</b> Only the starting server serves in the opening turn of each game, as a "second server", so the first lost rally is a side out (Rules 5.B and 5.B.2). USA Pickleball says this minimizes the advantage of serving first.</li>
<li><b>Server 1, then server 2.</b> After a side out, the player on the right side for the team's score is server 1 for that turn. Server 1 keeps serving, switching sides with the partner after each point won, until the team loses a rally. Then server 2 serves until the team loses a rally, which is a side out (Rules 5.B.5 and 5.B.6).</li>
<li><b>The number is for that turn only.</b> Who is server 1 depends on who is on the right after the side out, so it can change from turn to turn. USA Pickleball calls assuming you keep the same server number all game a common beginner mistake.</li>
<li><b>Who moves:</b> the serving partners switch sides only after winning a point. The receiving team never switches sides (USA Pickleball).</li>
<li><b>Odd/even check:</b> the player who started the game on the right for each team (the starting server) must be on the right when that team's score is zero or even and on the left when it's odd, whether serving or receiving (Rule 5.B.3).</li>
</ul>
<h3>A worked example</h3>
<p>Team A serves first. A1 starts on the right, A2 on the left; across the net B1 is on the right, B2 on the left.</p>
<ol>
<li><b>"0-0-2."</b> A1 serves from the right and wins the rally. A gets a point, and A1 and A2 swap sides.</li>
<li><b>"1-0-2."</b> A1 serves from the left and loses the rally. A1 was a second server, so it's a side out.</li>
<li><b>"0-1-1."</b> B's score is 0, so B1 is on the right and is server 1 for this turn. B1 wins the rally, and B1 and B2 swap sides.</li>
<li><b>"1-1-1."</b> B1 serves from the left and loses. The serve passes to B2.</li>
<li><b>"1-1-2."</b> B2 serves from the right and loses: side out.</li>
<li><b>"1-1-1."</b> A's score is 1 (odd), so A1 is on the left and A2 is on the right. That makes <b>A2</b> server 1 this time, even though A1 served first in the game.</li>
</ol>
<h2>How to keep score in singles</h2>
<p>Call two numbers: server's score, then receiver's score, starting at "zero - zero" (Rule 6.B.1). Where you stand depends only on the server's score (Rule 5.A.1):</p>
<ul>
<li><b>Server's score zero or even:</b> serve from the right, into the opponent's right service court.</li>
<li><b>Server's score odd:</b> serve from the left, into the opponent's left service court.</li>
</ul>
<p>The receiver lines up by the server's score, not their own (USA Pickleball). The server keeps serving, alternating sides after each point won, until losing a rally; that's a side out, and the opponent serves (Rules 5.A.2 and 5.A.3). There is no server number in singles. For the half-court version, see Rule 14.B on mini-singles.</p>
<h2>Rally scoring in 2026</h2>
<p>Rally scoring is a <b>provisional</b> option in the 2026 rulebook (Rule 14.A), for singles and doubles. What changes from standard scoring:</p>
<ul>
<li><b>Every rally scores:</b> the player or team that wins the rally gets the point, serving or not (14.A.2).</li>
<li><b>Two numbers, even in doubles:</b> server's score, then receiver's score. No server number (14.A.3).</li>
<li><b>One server per side out in doubles:</b> after a side out, the player on the right for the team's score serves, switching sides after each point, and the serve goes to the opponents as soon as the serving team loses a rally (14.A.4, 14.A.5).</li>
<li><b>New for 2026, receivers can win on game point.</b> Under the 2025 rule, game point could only be scored when serving. USA Pickleball's change document says research and polling showed most players and spectators preferred a point on every rally, so in 2026 a receiving team with game point can win the rally and the game.</li>
<li><b>Not everywhere:</b> tournament directors may not use rally scoring in double-elimination doubles events, 2026 USA Pickleball Golden Ticket events or the 2026 National Championships (15.C.2).</li>
</ul>
<p>USA Pickleball says it will decide in 2027 whether to extend the provisional period, make rally scoring permanent, or stop using it in sanctioned tournaments.</p>
<h2>Tournament formats and switching ends</h2>
<p>All USA Pickleball tournament scoring options are win by two, except that team play may use win by one (Rule 15.C).</p>
<ul>
<li><b>Standard scoring (15.C.1):</b> best 2 of 3 games to 11; best 3 of 5 games to 11; one game to 15 or 21; or one game to 11 for round robins with six or more teams. Running your own? Use our <a href="pickleball-round-robin.html">round robin charts</a>.</li>
<li><b>Rally scoring (15.C.2):</b> one game, best 2 of 3, or best 3 of 5, each to 11, 15 or 21. For bad weather, the tournament director may approve games to 7 with an end change at 4.</li>
<li><b>End changes (21.B):</b> in a single game or tie-breaker game, players change ends when the first side reaches 6 (game to 11), 8 (game to 15) or 11 (game to 21). Play continues with the same server.</li>
<li><b>Between games (21.F.2):</b> players change ends, and initial service goes to the other side for the next game.</li>
</ul>
<h2>Calling the score: rules people miss</h2>
<ul>
<li><b>Finish the call before you serve.</b> Serving while the score is still being called is a fault on the server (6.C.1). USA Pickleball also suggests pausing briefly after the call so others can confirm or correct it.</li>
<li><b>10 seconds.</b> The server must serve within 10 seconds after the score call is completed (6.D).</li>
<li><b>Who calls it.</b> The server normally calls the score. If the server can't, the partner may, and the same player must call it for the whole game unless their voice becomes impaired (6.B and 6.B.2.a).</li>
<li><b>You can ask.</b> Before the serve, you may ask the opponent for the score, the correct server or receiver, or whether players are in the right positions, and they must answer (6.E.1, 5.C).</li>
<li><b>Fixing a wrong score.</b> Stop play before the return of serve and the rally is replayed with the correct score (6.F.1). Challenge a score that was actually right, or stop play after the return, and it's a fault against you (6.F.2, 6.F.3). If the rally finishes, its result stands and the score is corrected before the next serve (6.F.4).</li>
</ul>
<h2>Common scoring mistakes</h2>
<ul>
<li><b>Thinking you're server 1 all game.</b> The number resets every side out based on who is on the right (USA Pickleball).</li>
<li><b>Starting at 0-0-1.</b> Doubles games start at 0-0-2 (6.B.2).</li>
<li><b>Moving on the receiving side.</b> Receivers never switch sides; servers switch only after winning a point.</li>
<li><b>Using three numbers in rally scoring.</b> Rally scoring is called with two numbers in doubles too (14.A.3).</li>
<li><b>Stopping at 11-10.</b> You need a 2-point lead, except where team play allows win by one.</li>
<li><b>Losing track of positions.</b> Run the odd/even check on your starting server before each serve.</li>
</ul>
<p>Scoring is one part of the game. For the rest, start with <a href="pickleball-rules-for-beginners.html">pickleball rules for beginners</a> and the <a href="pickleball-rules-cheat-sheet-2026.html">2026 rules cheat sheet</a>, then the <a href="pickleball-kitchen-rules.html">kitchen rules</a> and <a href="pickleball-court-dimensions.html">court dimensions</a>. Doubles partners who want to switch sides legally should read <a href="pickleball-stacking.html">pickleball stacking</a>, and if you're tracking results, see <a href="how-to-read-dupr-ratings.html">how to read DUPR ratings</a>. Coming from tennis? <a href="tennis-vs-pickleball.html">Tennis vs pickleball</a> compares the two scoring systems.</p>
{money_links()}
{ks_faq_html}
{sources([("USA Pickleball: 2026 Official Rulebook (PDF)", RULES, f"Section 1 (typical game to 11, win by 2), 4.A-4.B, 5.A-5.C, 6.B-6.F, 14.A rally scoring, 15.C formats, 21.B and 21.F end changes, read {ks_checked}"),
          ("USA Pickleball: 2026 Rulebook Change Document (PDF, published Dec 17, 2025)", RULES_CHANGES, f"entries 2135 (winning the game), 2242 (rally scoring winning point) and 2308 (wrong score called), read {ks_checked}"),
          ("USA Pickleball: How to keep score in pickleball", KS_HOW, f"odd/even check, call the score before serving, pause after the call, read {ks_checked}"),
          ("USA Pickleball: Pickleball scoring and positioning, side-out scoring", KS_SIDEOUT, f"first server exception, server number per turn, receivers never switch, singles receiver positioning, win by two, read {ks_checked}")])}
{more("guides/how-to-keep-score-in-pickleball.html")}'''
    page("guides/how-to-keep-score-in-pickleball.html", "How to Keep Score in Pickleball: Scoring Rules (2026)", keep,
         "How to keep score in pickleball from the 2026 USA Pickleball rulebook: the doubles call, why games start 0-0-2, singles, rally scoring and common mistakes.",
         fresh={"checked": KS_CHECKED, "faq": ks_faq},
         schema=[ks_faq_ld])

    # ----- Pickleball swing weight (Nov 18, 2026) -----
    # Evergreen explainer for the approved P3 target "pickleball swing weight" (Geo, Growth chat, Nov 10).
    # Every swing/twist number below was copied from the maker's own product page on SW_CHECKED (linked per row).
    # Makers measure differently and say figures vary, so the chart is a list of published numbers, not a ranking.
    # Definitions/ranges: Pickleball Warehouse, Pickleball Effect (Nov 9, 2026 post), The Kitchen (paddles page,
    # calculator FAQ, weight guide). Volair CMD EL reads 115 on volair.com today (paddles.json still says 114, Oct 23).
    SW_CHECKED = "2026-11-18"
    sw_checked = _dt.date.fromisoformat(SW_CHECKED).strftime("%B %-d, %Y")
    SW_PW = "https://www.pickleballwarehouse.com/learning_center/pickleball/paddle-swingweight-explained.html"
    SW_PE = "https://pickleballeffect.com/resources/other/swing-weight-vs-twist-weight/"
    SW_TK = "https://thekitchenpickle.com/paddles/"
    SW_TK_CALC = "https://thekitchenpickle.com/swing-weight-calculator/"
    SW_TK_TAPE = "https://thekitchenpickle.com/blogs/gear/pickleball-paddle-weight-guide-add-more-power-stability-hand-speed/"
    # (catalog model, version as the maker labels it, swing weight as published, sort value, twist weight as published)
    SW_ROWS = [
        ("CMD WB 16mm", "Widebody, 16mm", "104", 104, "7.1"),
        ("Mach 2", "Widebody, 14mm", "105", 105, "6.88"),
        ("Pro 2", "Widebody, 14mm", "106", 106, "6.78"),
        ("Mach 2", "Widebody, 16mm", "107", 107, "6.93"),
        ("Mach 2 Forza", "Widebody, 14mm", "108", 108, "6.99"),
        ("Pro 2", "Widebody, 16mm", "109", 109, "7.12"),
        ("SLK ERA Power", "Widebody", "109 (average)", 109, "7.3"),
        ("LUXX Control Air (InfiniGrit)", "Epic", "109 (average)", 109, "6.6"),
        ("Mach 1 Forza", "14mm", "110", 110, "5.92"),
        ("CTRL 2 Forza", "Widebody, 16mm", "110", 110, "7.32"),
        ("Double Black Diamond Control", "14mm", "110", 110, "6.4"),
        ("Coral 16mm", "Widebody", "110", 110, "7.1"),
        ("CMD HYB 16mm (Dylan Frazier)", "Hybrid, 16mm", "111", 111, "6.4"),
        ("Mach 2 Forza", "Widebody, 16mm", "112", 112, "7.37"),
        ("OMNI", "Widebody", "112 +/- 2 (average, as sold)", 112, "7.9"),
        ("LABS Project Boomstik", "Widebody", "112 +/- 2 (average)", 112, "8.2"),
        ("Ruby", "14mm", "112", 112, "6.5"),
        ("Black Opal 14mm", "14mm", "113", 113, "6.6"),
        ("LUXX Control Air (InfiniGrit)", "Invikta", "113 (average)", 113, "6.0"),
        ("Pro 1", "Hybrid, 14mm", "114", 114, "5.82"),
        ("Double Black Diamond Control", "16mm, standard weight (light 112, pro-weight 116)", "114", 114, "6.8"),
        ("Coral 16mm", "Hybrid", "114", 114, "6.70"),
        ("CMD EL 16mm", "Elongated, 16mm", "115", 115, "6"),
        ("V.1F/ XL-W 16mm", "Widebody, 16mm", "115", 115, "7.03"),
        ("Ruby", "16mm", "115", 115, "6.8"),
        ("Honeyfoam TKO-X", "Elongated, 14mm", "115", 115, "about 6"),
        ("Bantam TKO-C", "Elongated, 12.7mm", "115-123", 115, "6.7-7.5"),
        ("CTRL 1 Forza", "16mm", "116", 116, "6.35"),
        ("Mach 1 Forza", "16mm", "117", 117, "6.41"),
        ("Coral 16mm", "Elongated", "117", 117, "5.9"),
        ("CRBN¹ TruFoam Barrage", "Elongated, long handle", "117-119", 117, "5.88"),
        ("SLK ERA Power", "Elongated", "118 (average)", 118, "6.6"),
        ("OMNI", "Elongated", "118 +/- 2 (average, as sold)", 118, "6.9"),
        ("LABS Project Boomstik", "Elongated", "118 +/- 2 (average)", 118, "7.2"),
        ("Double Black Diamond Control", "15mm (elongated)", "118", 118, "6.0"),
        ("CRBN¹ TruFoam Genesis", "Elongated, long handle", "118-120", 118, "5.75"),
        ("CRBN³ TruFoam Waves", "Elongated", "118-120", 118, "6.5"),
        ("Pro 1", "Hybrid, 16mm", "120", 120, "6.09"),
    ]
    sw_rows = sorted(SW_ROWS, key=lambda r: (r[3], P(r[0])["brand"], r[0], r[1]))
    sw_brands = sorted({P(r[0])["brand"] for r in SW_ROWS})
    sw_models = sorted({r[0] for r in SW_ROWS})
    sw_tbl = "".join(
        f'<tr><td>{alink(P(m))}</td><td>{e(v)}</td><td>{e(s)}</td><td>{e(t)}</td>'
        f'<td><a href="{e(P(m)["source_url"])}" target="_blank" rel="noopener">{e(P(m)["brand"])}</a></td></tr>'
        for m, v, s, _n, t in sw_rows)
    sw_faq = [
        ("What is swing weight in pickleball?",
         "Swing weight is how heavy a paddle feels when you swing it, not what it weighs on a scale. Pickleball Warehouse defines it as the paddle's resistance to swinging about an axis near the end of the handle. Total weight, balance and length all feed into it, so two 8-ounce paddles can swing very differently."),
        ("What is a good swing weight for a pickleball paddle?",
         "There is no single right number. Pickleball Effect's database calls 110 and below light, 111 to 116 mid and 117 or more heavy. The Kitchen says the paddles it has tested run 99 to 126, mostly 113 to 118. Lower suits fast hands at the kitchen; higher adds power on drives but reacts slower."),
        ("What is the difference between swing weight and twist weight?",
         "Swing weight is about how much effort it takes to swing and reposition the paddle. Twist weight is how much the paddle resists twisting when you hit the ball away from the center. Pickleball Effect says lower swing weight generally means easier maneuverability, and higher twist weight means more resistance to twisting on off-center hits."),
        ("Do elongated paddles have a higher swing weight?",
         "Usually. In Pickleball Effect's sample of 16mm paddles, elongated models averaged 117.6, hybrids 112.9 and widebodies 109.2, at almost the same static weight. Makers in our chart that list two shapes of one paddle, such as the Selkirk OMNI (118 vs 112) and Six Zero Coral (117 vs 110), show the same pattern."),
        ("Can you compare swing weights across brands?",
         "Carefully. Pickleball Warehouse notes that measuring machines grip the handle at different spots and no two paddles are identical, so published numbers vary. Selkirk lists some figures as averages that may vary by 2 points, and Six Zero calls some figures estimates from internal lab testing. A gap of a point or two may not mean much."),
        ("How do you change a paddle's swing weight?",
         "Add or move weight. The Kitchen says tape along the top raises swing weight a lot, tape at the throat raises twist weight with only a small swing-weight increase, and weight at the handle makes a paddle feel more maneuverable. Pickleball Effect suggests small changes, one at a time."),
    ]
    sw_faq_html, sw_faq_ld = faq(sw_faq)
    swg = f'''<h1>Pickleball swing weight: what it means, plus a chart of published paddle numbers</h1>
<p class="meta">Definitions from <a href="{SW_PW}" target="_blank" rel="noopener">Pickleball Warehouse</a>, <a href="{SW_PE}" target="_blank" rel="noopener">Pickleball Effect</a> and <a href="{SW_TK}" target="_blank" rel="noopener">The Kitchen</a>. Every paddle number in the chart was copied from that maker's own product page on {sw_checked}. We did not measure any paddle, and this is not a ranking.</p>
<h2>The short answer</h2>
<ul>
<li><b>What it is:</b> how heavy a paddle feels when you swing it, not its weight on a scale.</li>
<li><b>Lower number:</b> quicker hands in fast exchanges at the kitchen; you may need to swing harder for pace.</li>
<li><b>Higher number:</b> more plow-through on drives and serves, but slower to react.</li>
<li><b>Typical range:</b> The Kitchen's tested paddles run 99 to 126, and most sit between 113 and 118. The maker numbers in our chart run from 104 to 120 (one maker range reaches 123).</li>
<li><b>Shape matters:</b> elongated paddles usually swing heavier than widebodies of the same weight.</li>
</ul>
<h2>What swing weight measures</h2>
<p>Pickleball Warehouse defines swing weight as a paddle's resistance to swinging about an axis near the end of the handle. It is a dynamic number: the higher it is, the more effort it takes to get the paddle moving. The Kitchen describes it as the paddle's moment of inertia around the point where you hold it, typically 10 cm up from the butt cap, and stresses that it measures rotational inertia, not just mass. Total weight, balance (where the weight sits) and length all feed into it.</p>
<p>Pickleball Warehouse's easy way to feel it: swing a hammer by the handle, then flip it and hold the head. The hammer weighs the same both ways, but the effort to swing it changes completely. A paddle with more of its mass toward the tip works the same way.</p>
<h2>Swing weight vs static weight vs twist weight</h2>
<ul>
<li><b>Static weight</b> is the number on a scale, in ounces. It is the figure most spec pages lead with; see <a href="paddle-weight-and-core.html">paddle weight and core</a>.</li>
<li><b>Swing weight</b> is how heavy the paddle feels in motion. Pickleball Effect notes that two 8-ounce paddles can feel completely different if one carries more weight toward the tip.</li>
<li><b>Twist weight</b> is how much the paddle resists twisting when you hit the ball away from the center. Pickleball Effect's database calls below 6.0 low, 6.0 to 6.8 typical and above 6.8 high, and says a higher number doesn't by itself guarantee a bigger sweet spot.</li>
</ul>
<h2>What counts as light, medium or heavy?</h2>
<p>Sources draw the lines a little differently, so treat these as rough bands:</p>
<ul>
<li><a href="{SW_PE}" target="_blank" rel="noopener">Pickleball Effect</a> (database classification): 110 and below is light, 111 to 116 is mid, 117 and above is heavy.</li>
<li><a href="{SW_TK}" target="_blank" rel="noopener">The Kitchen</a> (paddles it has tested): 99 to 126, most between 113 and 118. Under 110 means quick hands at the kitchen line; 118 and up adds power on drives and serves but is slower to react.</li>
</ul>
<h2>How paddle shape changes swing weight</h2>
<p>Elongated paddles put more of the face farther from your hand. In Pickleball Effect's comparison of 16mm paddles, elongated models averaged a swing weight of 117.6, hybrids 112.9 and widebodies 109.2, while average static weight was almost identical (8.01 to 8.02 oz). Twist weight went the other way: 6.11, 6.45 and 6.85. The makers in our chart that sell two shapes of one paddle show the same pattern: the Selkirk SLK ERA Power lists 118 elongated vs 109 widebody, the Selkirk OMNI and LABS Project Boomstik 118 vs 112, and the Six Zero Coral 16mm 117 elongated, 114 hybrid and 110 widebody.</p>
<h2>Published swing weights for paddles in our catalog</h2>
<p>{len(SW_ROWS)} versions of {len(sw_models)} paddles from {len(sw_brands)} brands ({", ".join(sw_brands)}), lowest to highest. Each number is exactly as the maker lists it on its own product page, read {sw_checked}. Paddles whose makers don't publish a swing weight on the product page are left out rather than estimated.</p>
<div class="tbl"><table><thead><tr><th>Paddle</th><th>Version</th><th>Swing weight</th><th>Twist weight</th><th>Maker spec page</th></tr></thead><tbody>{sw_tbl}</tbody></table></div>
<p>Read the chart within a brand first. <a href="{SW_PW}" target="_blank" rel="noopener">Pickleball Warehouse</a> explains that machines grip the handle at different points and materials vary from paddle to paddle, so published numbers aren't always the same. Selkirk labels some figures as averages that may vary by 2 points, and Six Zero calls some of its figures estimates from internal lab testing. A one- or two-point gap between brands may not mean much.</p>
<h2>Which swing weight fits your game?</h2>
<ul>
<li><b>You play doubles at the kitchen and lose fast hand battles:</b> look lower. Pickleball Warehouse says a lighter-swinging paddle will probably feel more adept near the kitchen line.</li>
<li><b>You hit a lot of drives, play singles or come from tennis:</b> a higher number gives more plow-through. Pickleball Warehouse says higher swing weight adds easy power, especially from the backcourt, and Pickleball Effect suggests tennis players who like driving through the ball might test a heavier-swinging paddle.</li>
<li><b>You mishit off the edges:</b> compare twist weight, and look at a wider shape, before you chase a heavier swing.</li>
<li><b>You want to copy a paddle you already like:</b> this is where swing weight helps most, per Pickleball Warehouse. Match its number within the same brand when you can.</li>
</ul>
<p>Next steps: browse the <a href="../best-paddles-for-control.html">control paddles</a> or <a href="../best-paddles-for-power.html">power paddles</a> filters, see which makers make <a href="../best-paddles-for-spin.html">spin claims</a>, put two spec sheets side by side on the <a href="../compare.html">comparison pages</a>, check your <a href="pickleball-grip-size.html">grip size</a>, or take the <a href="../paddle-quiz.html">paddle quiz</a>.</p>
<h2>Changing swing weight with lead tape</h2>
<p>For starting amounts, steps and tournament rules, see <a href="pickleball-paddle-tuning.html">where to put lead tape on a pickleball paddle</a>.</p>
<p>The Kitchen's weight guide breaks down the common setups: tape across the top gives a very high increase in swing weight and a significant increase in power, which it says singles players often use; tape at the top corners (10 and 2 o'clock) gives a high twist-weight increase and a moderate swing-weight increase; tape at the throat, where it says many pros including Ben Johns add weight, raises twist weight with only a small swing-weight increase; and weight at the handle or end cap makes a paddle feel more maneuverable. Pickleball Effect adds that any added weight also raises total weight, so start small and change one thing at a time. Write down the maker's stock numbers first.</p>
<p>Want a rough number for your own paddle? The Kitchen's <a href="{SW_TK_CALC}" target="_blank" rel="noopener">swing weight calculator</a> estimates it from static weight, length and balance point, and says the result can be off by 5 to 10 points, so use it to compare paddles, not as an exact spec.</p>
{money_links()}
{sw_faq_html}
{sources([("Pickleball Warehouse: Pickleball paddle swingweight explained", SW_PW, f"definition, hammer test, what changes it, why published numbers differ, read {sw_checked}"),
          ("Pickleball Effect: Swing weight vs. twist weight (Matt Reny, Nov 9, 2026)", SW_PE, f"light/mid/heavy and twist bands, shape averages for 16mm paddles, customizing, read {sw_checked}"),
          ("The Kitchen: Compare every paddle we've tested", SW_TK, f"tested range 99 to 126, most 113 to 118, read {sw_checked}"),
          ("The Kitchen: Swing weight calculator", SW_TK_CALC, f"moment of inertia about a point about 10 cm from the butt cap, estimate accuracy, read {sw_checked}"),
          ("The Kitchen: Adding weight to your pickleball paddle", SW_TK_TAPE, f"tape placements and their effect on swing and twist weight, read {sw_checked}"),
          ("Maker product pages, linked per row in the chart (example: Volair Pro 1)", "https://volair.com/products/pro-1", f"swing and twist weights for every chart row, linked per row above, read {sw_checked}")])}
{more("guides/pickleball-swing-weight.html")}'''
    page("guides/pickleball-swing-weight.html", "Pickleball Swing Weight Explained (Chart of Paddle Numbers)", swg,
         f"What pickleball paddle swing weight means, how it differs from static and twist weight, light vs heavy ranges, and maker-published numbers for {len(SW_ROWS)} paddle versions.",
         fresh={"checked": SW_CHECKED, "rows": SW_ROWS, "faq": sw_faq},
         schema=[sw_faq_ld])

    # ----- Elongated vs standard pickleball paddle (Dec 14, 2026) -----
    # Evergreen comparison for the Growth-approved P2 target "elongated vs standard pickleball paddle" (Dec 7 pass).
    # Rule: 2026 USA Pickleball Official Rulebook 3.D.2 (read in the copy Pickleball Canada hosts, EV_CHECKED).
    # Shape guidance paraphrases Selkirk's shape guide and Paddletek's Aug 25, 2026 post (maker blogs, attributed).
    # The same-model table reuses SW_ROWS (maker-published swing/twist weights, read SW_CHECKED): models with an
    # elongated version and a wider version. Shape counts come from data/paddles.json. No feel tests, no rankings, no prices.
    EV_CHECKED = "2026-12-14"
    ev_checked = _dt.date.fromisoformat(EV_CHECKED).strftime("%B %-d, %Y")
    EV_RULES = "https://pickleballcanada.org/wp-content/uploads/2026/11/2026-Official-Rulebook-EN.pdf"
    EV_SLK = "https://www.selkirk.com/blogs/paddles-and-product-education/the-ultimate-guide-to-pickleball-paddle-shapes-find-your-match"
    EV_SLK_NEW = "https://www.selkirk.com/blogs/selkirk-university/introducing-selkirks-new-pickleball-paddle-shapes-widebody-and-elongated"
    EV_PT = "https://www.paddletek.com/blogs/news/paddle-shape-elongated-vs-standard"
    # (maker, shape name, length in, width in, handle in) as each maker publishes it
    EV_DIMS = [
        ("Selkirk", "Epic (standard)", 15.75, 8.0, 5.25),
        ("Selkirk", "Widebody", 15.95, 8.0, 5.6),
        ("Selkirk", "Invikta (elongated face)", 16.5, 7.375, 5.25),
        ("Selkirk", "Elongated", 16.5, 7.45, 5.8),
    ]
    ev_dims = "".join(
        f'<tr><th scope="row">{e(mk)} {e(sh)}</th><td data-label="Length">{l:g}"</td><td data-label="Width">{w:g}"</td>'
        f'<td data-label="Length + width">{l + w:g}"</td><td data-label="Handle">{h:g}"</td></tr>' for mk, sh, l, w, h in EV_DIMS)
    def ev_num(s):
        try:
            return float(s)
        except ValueError:
            return None
    ev_is_el = lambda v: "elongated" in v.lower() or "invikta" in v.lower()
    ev_is_wide = lambda v: any(k in v.lower() for k in ("widebody", "epic", "hybrid"))
    ev_models = []
    for r in SW_ROWS:
        if r[0] not in ev_models:
            ev_models.append(r[0])
    ev_pairs = []
    for mdl in ev_models:
        rows = [r for r in SW_ROWS if r[0] == mdl]
        els = [r for r in rows if ev_is_el(r[1]) and ev_num(r[4]) is not None]
        wides = [r for r in rows if ev_is_wide(r[1]) and not ev_is_el(r[1]) and ev_num(r[4]) is not None]
        for el in els:
            for wd in wides:
                ev_pairs.append((mdl, wd, el))
    ev_pairs.sort(key=lambda t: (P(t[0])["brand"].lower(), t[0].lower(), t[1][1]))
    ev_tbl = "".join(
        f'<tr><th scope="row">{alink(P(mdl))}</th><td data-label="Wider version">{e(wd[1])}: {e(wd[2])} / {e(wd[4])}</td>'
        f'<td data-label="Elongated version">{e(el[1])}: {e(el[2])} / {e(el[4])}</td></tr>' for mdl, wd, el in ev_pairs)
    ev_sw_up = all(el[3] > wd[3] for _m, wd, el in ev_pairs)
    ev_tw_dn = all(ev_num(el[4]) < ev_num(wd[4]) for _m, wd, el in ev_pairs)
    ev_n_models = len({m for m, _w, _l in ev_pairs})
    ev_pattern = (f"In all {len(ev_pairs)} pairs, the elongated version lists a higher swing weight and a lower twist weight than the wider version of the same paddle."
                  if ev_sw_up and ev_tw_dn and ev_pairs else "The gap between versions varies by model, so check the exact version you buy.")
    ev_shape = lambda p: (p.get("shape") or "").lower()
    ev_n_el = sum(1 for p in PP if "elongat" in ev_shape(p))
    ev_n_wide = sum(1 for p in PP if any(k in ev_shape(p) for k in ("widebody", "hybrid", "max", "epic", "standard")))
    ev_n_blank = sum(1 for p in PP if not ev_shape(p))
    ev_faq = [
        ("Is an elongated or standard pickleball paddle better?",
         "Neither is better for everyone. Selkirk and Paddletek both describe it as a trade: an elongated paddle gives more reach, leverage and handle room, and a standard or wider paddle gives a bigger, more forgiving sweet spot and quicker hands at the kitchen. Pick the shape that matches how you win points."),
        ("Why do elongated paddles have a smaller sweet spot?",
         "Because of the size limit. USA Pickleball rule 3.D.2 caps a paddle's combined length and width at 24 inches, and its length at 17 inches. A longer paddle has to be narrower, so there is less face on the sides, and Paddletek says the sweet spot also sits higher on the face."),
        ("What paddle shape is best for beginners?",
         "Paddletek recommends a standard or hybrid shape for beginners, and Selkirk points beginners and intermediates to its Widebody shape, because a wider face is more forgiving on off-center hits. An elongated paddle asks for cleaner contact."),
        ("Is an elongated paddle good for doubles?",
         "It can be. Paddletek says many top doubles players use elongated paddles, especially aggressive players who drive and take balls early. If your game is built on dinks, blocks and fast hands at the net, it suggests a standard or hybrid gives more margin."),
        ("What size is a standard pickleball paddle?",
         "Paddletek describes a standard paddle as roughly 16 by 8 inches, an elongated paddle as roughly 16.5 by 7.5 inches, and a hybrid as about 16.25 by 7.75 inches. Exact sizes vary by maker, so check the spec sheet."),
        ("Does an elongated paddle help a two-handed backhand?",
         "Usually, yes, because elongated paddles tend to have longer handles. Paddletek says most elongated paddles carry 5.5 to 5.75 inches of handle versus 5 to 5.25 inches on a standard, and Selkirk lists 5.8 inches on its Elongated shape. Some wide shapes, like Selkirk's Widebody at 5.6 inches, have long handles too."),
    ]
    ev_faq_html, ev_faq_ld = faq(ev_faq)
    elong = f'''<h1>Elongated vs standard pickleball paddle: which shape to pick</h1>
<p class="meta">Shape guidance from maker education pages by <a href="{EV_SLK}" target="_blank" rel="noopener">Selkirk</a> and <a href="{EV_PT}" target="_blank" rel="noopener">Paddletek</a> and the size limit from the 2026 USA Pickleball rulebook, read {ev_checked}. Swing and twist weights come from each maker's product page, read {sw_checked}. We don't playtest or rank paddles.</p>
<h2>The short answer</h2>
<ul>
<li><b>Elongated (about 16.5" x 7.5"):</b> more reach, more leverage on drives and serves, and usually a longer handle for a two-handed backhand. The trade is a narrower face with less forgiveness on the sides (Paddletek, Selkirk).</li>
<li><b>Standard or widebody (about 16" x 8"):</b> the widest face and the biggest, most centered sweet spot, with quicker hands in fast exchanges at the kitchen.</li>
<li><b>Hybrid (about 16.25" x 7.75"):</b> the middle ground. Paddletek suggests it if you don't yet know which way your game leans.</li>
<li><b>Why you can't have both:</b> USA Pickleball caps length plus width at 24 inches, so every extra inch of length costs width.</li>
</ul>
<h2>The 24-inch rule behind every shape</h2>
<p>Rule 3.D.2 of the 2026 USA Pickleball Official Rulebook says the combined length and width of a paddle, including any edge guard and butt cap, must not exceed 24 inches, and the length must not exceed 17 inches. There is no limit on thickness. That makes shape a trade-off, as Paddletek puts it: a longer paddle has to be narrower. Here is how Selkirk's published shapes use the 24 inches.</p>
<div class="tbl stk"><table><thead><tr><th>Shape (maker's name)</th><th>Length</th><th>Width</th><th>Length + width</th><th>Handle</th></tr></thead><tbody>{ev_dims}</tbody></table></div>
<p>All four sit at or just under the limit. Compared with the Epic, the two elongated shapes add three-quarters of an inch of length and give up a little over half an inch of width. Selkirk says its Invikta gives up some sweet spot for reach, while its newer Elongated shape adds a longer handle for two-handed backhands.</p>
<h2>What shape changes in how a paddle plays</h2>
<p>Paddletek explains it as where the mass sits. A wider face puts more mass out at the left and right edges, which raises twist weight, so the face resists turning on off-center hits and plays more forgiving. A longer face moves mass toward the tip, which raises swing weight: the paddle feels heavier in motion, adds leverage on drives and serves, and takes a little more effort to redirect at the net. Selkirk sums up the same split by player type: elongated for attacking, speeding up balls and driving; shorter and wider for drops, resets, counters and placement. If those terms are new, see <a href="pickleball-swing-weight.html">pickleball swing weight</a>.</p>
<h2>Elongated vs standard at a glance</h2>
<p>This is a summary of how Paddletek and Selkirk describe each shape. It's not our own test.</p>
<div class="tbl"><table><thead><tr><th></th><th>Standard / widebody</th><th>Hybrid</th><th>Elongated</th></tr></thead><tbody>
<tr><th scope="row">Typical size (Paddletek)</th><td>~16" x 8"</td><td>~16.25" x 7.75"</td><td>~16.5" x 7.5"</td></tr>
<tr><th scope="row">Sweet spot</th><td>Largest, centered</td><td>Mid-sized</td><td>Smallest, higher on the face</td></tr>
<tr><th scope="row">Reach</th><td>Shortest</td><td>Moderate</td><td>Longest</td></tr>
<tr><th scope="row">Handle (typical)</th><td>5-5.25"</td><td>5.25-5.5"</td><td>5.5-5.75"</td></tr>
<tr><th scope="row">Often suggested for</th><td>Beginners, doubles net play, players who want forgiveness</td><td>All-court players, players still finding their style</td><td>Singles, power hitters, tennis converts, two-handed backhands</td></tr>
</tbody></table></div>
<h2>Same paddle, two shapes: what makers publish</h2>
<p>The cleanest comparison is one model sold in two shapes, so the core and face are usually the same. These are the {ev_n_models} models in our <a href="pickleball-swing-weight.html">swing weight chart</a> whose maker publishes swing weight and twist weight for both an elongated version and a wider one, exactly as listed on the maker's product page ({sw_checked}). Each cell shows the maker's shape name, then swing weight / twist weight.</p>
<div class="tbl stk"><table><thead><tr><th>Paddle</th><th>Wider version (swing / twist)</th><th>Elongated version (swing / twist)</th></tr></thead><tbody>{ev_tbl}</tbody></table></div>
<p>{ev_pattern} That fits Paddletek's explanation, which gives its own example: its 8.0 oz Honeyfoam ESQ (standard) lists a swing weight of 108 and twist weight of 6.3, and the 8.0 oz Honeyfoam TKO-X (elongated) lists 115 and about 6.0. Makers measure differently, so compare versions within one brand, not across brands.</p>
<h2>What's in our database</h2>
<p>{ev_n_el} of the {len(PP)} paddles in our database list an elongated shape, and {ev_n_wide} list a widebody, hybrid, standard or similar wide shape (some models come in both). {ev_n_blank} don't publish a shape name, so we leave them out rather than guess. Browse them on the <a href="../best-elongated-paddles.html">elongated paddle filter</a> or the <a href="../best-widebody-paddles.html">widebody paddle filter</a>, or compare two spec sheets on the <a href="../compare.html">comparison pages</a>.</p>
<h2>How to choose</h2>
<ol>
<li><b>Start from where you win and lose points.</b> If you lose points on mishits, blocks and resets at the kitchen, a wider face gives you more margin. If you want more reach and pace on drives, serves and overheads, look at elongated (Selkirk, Paddletek).</li>
<li><b>Count your backhand hands.</b> Two-handed backhand players should check handle length first. It's usually longer on elongated paddles, but some widebody shapes have long handles too.</li>
<li><b>Not sure? Try a hybrid.</b> Paddletek suggests starting there and moving to a standard or elongated shape once your style shows itself.</li>
<li><b>Check the exact version's numbers.</b> The same model can swing quite differently in each shape, as the table above shows.</li>
<li><b>Then pick a core.</b> Shape and thickness work together; see <a href="14mm-vs-16mm-pickleball-paddles.html">14mm vs 16mm pickleball paddles</a> and <a href="how-to-choose-a-paddle.html">how to choose a paddle</a>.</li>
</ol>
{money_links()}
{ev_faq_html}
{sources([("USA Pickleball: 2026 Official Rulebook (copy hosted by Pickleball Canada)", EV_RULES, f"rule 3.D.2 paddle dimensions, read {ev_checked}"),
          ("Selkirk: The ultimate guide to pickleball paddle shapes", EV_SLK, f"shape by play style, Epic, Widebody, Invikta and Elongated dimensions, read {ev_checked}"),
          ("Selkirk: Introducing Selkirk's new paddle shapes, Widebody and elongated", EV_SLK_NEW, f"who each new shape is for, read {ev_checked}"),
          ("Paddletek: Elongated vs. standard paddle, what shape does to your game (Aug 25, 2026)", EV_PT, f"24-inch trade-off, typical sizes and handles, twist and swing weight, Honeyfoam example, read {ev_checked}")])}
{more("guides/elongated-vs-standard-paddle.html")}'''
    page("guides/elongated-vs-standard-paddle.html", "Elongated vs Standard Pickleball Paddle: Which Shape to Pick", elong,
         "Elongated vs standard pickleball paddles: reach vs sweet spot, the 24-inch rule, typical sizes and handles, maker swing and twist weights for both shapes, FAQs.",
         fresh={"checked": EV_CHECKED, "pairs": [(m, wd[1], wd[2], wd[4], el[1], el[2], el[4]) for m, wd, el in ev_pairs],
                "counts": [ev_n_el, ev_n_wide, ev_n_blank], "faq": ev_faq},
         schema=[ev_faq_ld])

    # ----- Pickleball eye protection (Nov 24, 2026) -----
    # Evergreen safety guide, Growth-approved P2 "pickleball eye protection" (news hook: BMJ Case Reports angle-recession
    # glaucoma case, covered by The Guardian and Medical Xpress Nov 23-24, 2026). All sources read on EP_CHECKED.
    # USA Pickleball: the 2026 Official Rulebook PDF has no eyewear rule (searched for eye/goggle/glasses); the Health &
    # Safety Hub "highly recommends" eye protection; rule-change 1383 (mandatory eyewear at sanctioned events) was disapproved.
    # Standard: ASTM F3164-24 (ASTM press release Dec 17, 2024 + ASTM store scope). No products, prices or brands named.
    EP_CHECKED = "2026-11-24"
    ep_checked = _dt.date.fromisoformat(EP_CHECKED).strftime("%B %-d, %Y")
    EP_GUARDIAN = "https://www.theguardian.com/society/2026/nov/24/pickleball-eye-injuries-disease-doctors-warn"
    EP_MX = "https://medicalxpress.com/news/2026-11-eye-trauma-high-velocity-pickleball.html"
    EP_BMJ = "https://doi.org/10.1136/bcr-2026-275922"
    EP_JAMA = "https://jamanetwork.com/journals/jamaophthalmology/fullarticle/2839640"
    EP_AAO = "https://www.aao.org/eye-health/tips-prevention/pickleball-eye-protection-black-eye"
    EP_EYENET = "https://www.aao.org/Assets/eac75ac6-cc8b-4397-a127-5f49fd17ba79/638441521548200000/march-2024-clinical-update-trauma-pdf"
    EP_USAP_HS = "https://usapickleball.org/health-and-safety-hub/"
    EP_USAP_1383 = "https://rules.usapickleball.org/view/rule-changes-view-all/entry/1383/"
    EP_USAP_RB = "https://usapickleball.org/docs/rules/USAP-Official-Rulebook.pdf"
    EP_ASTM_PR = "https://www.astm.org/news/press-releases/f3164-eye-protection"
    EP_ASTM = "https://store.astm.org/f3164-24.html"
    ep_faq = [
        ("Do you need eye protection for pickleball?",
         "It isn't required, but it is recommended. USA Pickleball's Health & Safety Hub says proper eye protection is highly recommended for all players, and the American Academy of Ophthalmology says eye protection may reduce the risk of injury. Its reviewing ophthalmologist, Raj Maturi, MD, calls polycarbonate safety goggles with front and side coverage the ideal protection."),
        ("Does USA Pickleball require eye protection?",
         "No. We found no rule requiring eyewear in the 2026 USA Pickleball Official Rulebook. A 2024 proposal to make protective eyewear mandatory at sanctioned tournaments was disapproved by both the USA Pickleball Rules Committee and Board, which said eye protection is a good idea and should be recommended but would be extremely difficult to enforce."),
        ("What standard should pickleball eye protection meet?",
         "ASTM F3164, the standard for racket-sport eye protectors. Its 2024 revision, F3164-24, added test methods for pickleball eyewear (ASTM, December 2024). It covers both non-prescription and prescription protectors, and it says polycarbonate is the most impact-resistant spectacle lens material and should be used."),
        ("Are regular glasses or sunglasses enough for pickleball?",
         "They are better than nothing, according to the American Academy of Ophthalmology, but wrap-around polycarbonate goggles give the most protection. Everyday frames are not the same as eye protectors made to ASTM F3164, the racket-sport standard, so look for that standard on the label or ask the seller or your optician."),
        ("What should I do if I get hit in the eye with a pickleball?",
         "The American Academy of Ophthalmology says to see an ophthalmologist right away if you notice a change or loss in vision or have substantial pain, bleeding or bruising, and to ask your doctor if you are unsure. In a 2026 BMJ Case Reports case, a player's symptoms seemed to be improving after emergency care, then worsened two weeks later, so keep any follow-up visits you are given."),
        ("How common are pickleball eye injuries?",
         "Still uncommon, but rising. A JAMA Ophthalmology study of U.S. emergency department data estimated 3,112 pickleball-related eye injuries from 2005 to 2024, including 1,262 in 2024 alone, and found the yearly number grew by an estimated 405 cases a year from 2021 to 2024. More of the injuries were in patients 50 or older than in younger patients."),
    ]
    ep_faq_html, ep_faq_ld = faq(ep_faq)
    eye = f'''<h1>Pickleball eye protection: do you need goggles?</h1>
<p class="meta">Based on the <a href="{EP_AAO}" target="_blank" rel="noopener">American Academy of Ophthalmology</a>, a <a href="{EP_JAMA}" target="_blank" rel="noopener">JAMA Ophthalmology</a> study, USA Pickleball's <a href="{EP_USAP_HS}" target="_blank" rel="noopener">Health &amp; Safety Hub</a> and the <a href="{EP_ASTM_PR}" target="_blank" rel="noopener">ASTM F3164-24</a> standard. All read {ep_checked}. This is general information, not medical advice.</p>
<h2>The short answer</h2>
<ul>
<li><b>Not required:</b> USA Pickleball's rules don't make eyewear mandatory, at any level.</li>
<li><b>Recommended:</b> USA Pickleball says proper eye protection is highly recommended for all players.</li>
<li><b>What to wear:</b> polycarbonate sports goggles with front and side coverage, made to ASTM F3164 (the 2024 version adds pickleball tests).</li>
<li><b>Regular glasses or sunglasses:</b> better than nothing, per the AAO, but not the same as rated eye protectors.</li>
<li><b>If you're hit:</b> see an ophthalmologist right away if your vision changes or you have real pain, bleeding or bruising.</li>
</ul>
<h2>Why it's in the news</h2>
<p>On November 23, 2026, doctors from UMass Chan Medical School in Worcester, Massachusetts, published a case in <a href="{EP_BMJ}" target="_blank" rel="noopener">BMJ Case Reports</a>: a woman in her early 50s, playing without protective eyewear, took a direct hit to her left eye. As reported by <a href="{EP_MX}" target="_blank" rel="noopener">Medical Xpress</a> and <a href="{EP_GUARDIAN}" target="_blank" rel="noopener">The Guardian</a>, she had immediate blurred vision, severe pain and light sensitivity, high pressure inside the eye, and bleeding in the front of the eye (hyphema). Her symptoms seemed to be easing after emergency treatment, then got worse two weeks later. Three months after the hit she had optic nerve damage and impaired vision from glaucoma, which persisted despite surgery. She had no glaucoma risk factors before the injury.</p>
<p>The authors stress it is one case, but they call it part of an emerging pattern and say "the development of sport-specific safety guidelines, similar to those established for other racket sports, may be warranted."</p>
<h2>Why your eyes are at risk on a pickleball court</h2>
<p>The <a href="{EP_AAO}" target="_blank" rel="noopener">AAO</a> says that by some estimates a pickleball can travel up to 40 miles per hour on a serve and takes less than half a second to get from one paddle to the other. The BMJ case authors add that modern paddles "can generate shots exceeding 60 miles per hour." Ophthalmologist Raj Maturi, MD, points to how close players stand to the net: "A ball directed to the eye can come faster than you have time to reflexively react to." In doubles, the most common format, two players are usually near the net with less time to duck. An eye can also be hit by a paddle, not just the ball.</p>
<p>The <a href="{EP_JAMA}" target="_blank" rel="noopener">JAMA Ophthalmology study</a> (Lacher, Koc and Tsui, published October 16, 2025) used the U.S. Consumer Product Safety Commission's NEISS emergency department sample. It estimated 3,112 pickleball-related eye injuries nationally from 2005 to 2024, with 1,262 in 2024 alone, and an increase of an estimated 405 cases a year from 2021 to 2024. Injuries came from being hit by the ball, being hit by a paddle, and falls. Severe injuries included retinal detachment, orbital fracture, globe trauma and hyphema. The AAO also lists corneal abrasions, Berlin's edema (damage to the retina's outer layers) and retinal tears.</p>
<p>For perspective: an AAO <a href="{EP_EYENET}" target="_blank" rel="noopener">EyeNet clinical update</a> (March 2024) cites a study of players 60 and older in which eye injuries made up 0.5% of pickleball injuries, mostly from being hit with the ball. Eye injuries are a small share of pickleball injuries, but they can be serious.</p>
<h2>Who is most at risk</h2>
<ul>
<li><b>Players 50 and older.</b> The JAMA study found more eye injuries among patients 50 or older than among younger patients. The AAO notes older players may not have the speed or agility to avoid a ball.</li>
<li><b>Mixed skill levels.</b> When players of different levels play together, as often happens in pickleball, less experienced players may be more prone to eye injury, Dr. Maturi says.</li>
<li><b>Doubles players at the kitchen line.</b> Less distance means less time to react (AAO).</li>
<li><b>People with existing eye conditions.</b> The AAO names myopia (nearsightedness) and previous eye surgery. In the EyeNet update, ophthalmologists add pre-existing retinal problems such as lattice degeneration, recent eye surgery and thin sclera, and say players on blood thinners may be more likely to have significant bleeding inside the eye after trauma. If that's you, ask your eye doctor which protection suits you.</li>
</ul>
<h2>What eye protection to look for</h2>
<ul>
<li><b>The ASTM F3164 standard.</b> F3164 is the standard specification for racket-sport eye protectors. ASTM's December 2024 revision, <a href="{EP_ASTM}" target="_blank" rel="noopener">F3164-24</a>, added test methods for pickleball eyewear, and its scope covers protection against impact from paddles and balls. Ophthalmologist Amy Coburn, MD, of Houston Methodist, quoted in EyeNet, recommends F3164 eyewear for pickleball. Check the label or product listing for the standard and, ideally, the 24 revision.</li>
<li><b>Polycarbonate lenses.</b> The F3164-24 scope says polycarbonate "is the most impact resistant spectacle lens material and should be used," and Dr. Maturi says "the ideal protection would be polycarbonate safety goggles."</li>
<li><b>Front and side coverage.</b> Wrap-around goggles give the maximum protection, per the AAO.</li>
<li><b>A frame that stays put.</b> Dr. Coburn notes that F3164 lenses are inserted from the front of the frame to keep the lens from dislodging on impact, and the frame is built to resist breaking and can be secured with a strap.</li>
<li><b>Your prescription.</b> F3164 covers both prescription and non-prescription protectors, and EyeNet notes prescription lenses can be fitted and tinted for UV and glare.</li>
</ul>
<p>The standard also notes that eye protectors protect only the eyes and the area around them, not the rest of the head.</p>
<h2>Regular glasses and sunglasses vs protective eyewear</h2>
<p>Dr. Maturi's advice, via the AAO: even sunglasses or regular glasses are better than nothing, and prescription lenses or an anti-glare coating can help you see the ball. But everyday frames are not racket-sport eye protectors. The standard written for a ball or paddle hitting your eyewear in play is ASTM F3164, so for rated protection, look for eyewear made to it. For outdoor play, USA Pickleball also recommends a hat and sunscreen to cut sun and glare.</p>
<h2>What USA Pickleball says</h2>
<p>USA Pickleball's <a href="{EP_USAP_HS}" target="_blank" rel="noopener">Health &amp; Safety Hub</a> says: "Proper eye protection is highly recommended for all players." It is not a rule. We found no eyewear requirement in the <a href="{EP_USAP_RB}" target="_blank" rel="noopener">2026 Official Rulebook</a>, and a rule-change proposal created March 2, 2024 (<a href="{EP_USAP_1383}" target="_blank" rel="noopener">ID 1383</a>) to require protective eyewear at sanctioned events was disapproved by the Rules Committee and the Board. The committee's reason: eye protection "is a good idea and should be recommended but it is not appropriate to mandate it," because it would be "extremely difficult logistically to enforce." The committee recommended the Board adopt a comprehensive eye-protection policy. The JAMA study authors note that, as of their writing, that guidance had not been issued. For the rules that are in the book, see our <a href="pickleball-rules-for-beginners.html">pickleball rules for beginners</a> and <a href="pickleball-rules-cheat-sheet-2026.html">2026 rules cheat sheet</a>.</p>
<h2>What to do if you're hit in the eye</h2>
<p>The <a href="{EP_AAO}" target="_blank" rel="noopener">AAO</a> says players hit in the eye should see an ophthalmologist right away if they notice a change or loss in vision, or if they have substantial pain, bleeding or bruising, and to ask a doctor if you're unsure what to do. The BMJ case is a reminder not to judge by the first day alone: that player's symptoms seemed to be resolving after emergency care, then worsened two weeks later, and glaucoma showed up at three months. Her doctors told her regular eye checks would be critically important. Keep any follow-up appointments you are given.</p>
<h2>Safer play, beyond eyewear</h2>
<p>Good positioning helps too. Learn <a href="how-to-dink.html">how to dink</a>, the <a href="pickleball-reset.html">reset shot</a> and the <a href="pickleball-kitchen-rules.html">kitchen rules</a>, and a good <a href="pickleball-split-step.html">split step</a> helps you get set before the ball arrives. USA Pickleball's safety tips pair eye protection with court shoes: see <a href="how-to-choose-pickleball-shoes.html">how to choose pickleball shoes</a>.</p>
{money_links()}
{ep_faq_html}
{sources([("BMJ Case Reports: Traumatic angle-recession glaucoma following pickleball injury (Teebagy, Matte, Teng; published Nov 23, 2026)", EP_BMJ, f"case details as summarized by Medical Xpress and The Guardian, read {ep_checked}"),
          ("Medical Xpress: Eye trauma from high-velocity pickleball may heighten glaucoma risk, doctors warn (Nov 23, 2026)", EP_MX, f"BMJ release: symptoms, hyphema, 60 mph quote, call for sport-specific guidelines, read {ep_checked}"),
          ("The Guardian: Soaring popularity of pickleball linked to eye injuries and disease, doctors warn (Nov 24, 2026)", EP_GUARDIAN, f"woman in her early 50s, no protective eyewear, glaucoma at three months, read {ep_checked}"),
          ("American Academy of Ophthalmology: Wear eye protection when playing pickleball (Mar 31, 2026)", EP_AAO, f"ball speed estimate, risk factors, injury types, polycarbonate goggles, glasses vs goggles, when to see an ophthalmologist, read {ep_checked}"),
          ("JAMA Ophthalmology: Pickleball-related ocular injuries among patients presenting to emergency departments (Oct 16, 2025)", EP_JAMA, f"NEISS estimates 2005-2024, 405 more cases a year 2021-2024, age 50+, mechanisms, read {ep_checked}"),
          ("AAO EyeNet: U.S. sport may pose ocular injury risks (Clinical Update, March 2024)", EP_EYENET, f"0.5% of injuries in players 60+, F3164 recommendation, frame and strap design, existing conditions, read {ep_checked}"),
          ("USA Pickleball: Health & Safety Hub", EP_USAP_HS, f"eye protection highly recommended for all players, read {ep_checked}"),
          ("USA Pickleball: Rule change 1383, Mandatory Eye Protection (created Mar 2, 2024)", EP_USAP_1383, f"disapproved by Rules Committee and Board, reason, read {ep_checked}"),
          ("USA Pickleball: 2026 Official Rulebook", EP_USAP_RB, f"no eyewear requirement found, read {ep_checked}"),
          ("ASTM: Sports equipment committee revises eye protector standard (Dec 17, 2024)", EP_ASTM_PR, f"F3164-24 adds pickleball test methods, read {ep_checked}"),
          ("ASTM F3164-24: Standard specification for eye protectors for racket sports", EP_ASTM, f"scope: paddles and balls, prescription and plano, polycarbonate, eyes and adnexa only, read {ep_checked}")])}
{more("guides/pickleball-eye-protection.html")}'''
    page("guides/pickleball-eye-protection.html", "Pickleball Eye Protection: Do You Need Goggles?", eye,
         "Pickleball eye protection explained: USA Pickleball's stance, the ASTM F3164 standard, goggles vs glasses, who's most at risk and what to do if you're hit.",
         fresh={"checked": EP_CHECKED, "faq": ep_faq},
         schema=[ep_faq_ld])

    # ----- Pickleball in cold weather (Dec 15, 2026) -----
    # Seasonal evergreen for Grok Bot's Dec 15 keyword idea "pickleball winter warm-up". Every claim is attributed to a
    # source read on CW_CHECKED: Pickleball.com (ball cracking), Mayo Clinic News Network (Q&A, Mar 2, 2023), ACE
    # (Cedric X. Bryant, Jan 5, 2018), USA Pickleball Health & Safety Hub, National Weather Service wind chill page.
    # No products, prices, brands, temperatures-to-play rules or test results of our own.
    CW_CHECKED = "2026-12-15"
    cw_checked = _dt.date.fromisoformat(CW_CHECKED).strftime("%B %-d, %Y")
    CW_PBC = "https://pickleball.com/docs/en/article/why-do-pickleball-balls-crack"
    CW_MAYO = "https://newsnetwork.mayoclinic.org/discussion/mayo-clinic-q-and-a-exercise-safety-in-cold-weather/"
    CW_ACE = "https://www.acefitness.org/resources/pros/expert-articles/6902/keeping-cold-weather-physical-activity-safe/"
    CW_USAP = "https://usapickleball.org/health-and-safety-hub/"
    CW_NWS = "https://www.weather.gov/safety/cold-wind-chill-chart"
    cw_faq = [
        ("Why do pickleballs crack in cold weather?",
         "Pickleball.com says the polymer plastic in a pickleball gets more brittle as the temperature drops, and that playing below roughly 50°F (10°C) dramatically increases the risk of cracking. Hard outdoor surfaces and repeated hard hits add to it. Cracks usually start as hairline fractures around the holes."),
        ("Can you fix a cracked pickleball?",
         "No. Pickleball.com says there is no practical way to repair one, because the ball's structure is already compromised. Replace it, since a cracked ball bounces and flies inconsistently and can shed small pieces."),
        ("How long should I warm up for pickleball in the cold?",
         "Longer than usual. A Mayo Clinic orthopedic surgeon advises doubling your warm-up time in the cold because muscles take longer to acclimate, and the American Council on Exercise suggests a warm-up and a cool-down of at least 10 to 15 minutes each."),
        ("What should I wear to play pickleball in cold weather?",
         "Layers you can take off one at a time. Mayo Clinic suggests warm materials such as wool or fleece, no cotton next to the skin because it stays wet and cold, and covering your hands, feet and head. ACE adds a hat and shoes with good traction."),
        ("How cold is too cold to play pickleball outside?",
         "There is no official pickleball cutoff. Mayo Clinic says air temperatures below 0°F or extreme wind chills may make outdoor exercise unsafe even with proper clothing, and that frostbite risk rises sharply below 5°F. Wind makes it feel colder: the National Weather Service says the wind chill applies at 50°F and below when the wind is over 3 mph."),
        ("Is cold-weather pickleball risky for older players?",
         "It can be. ACE says cold-weather exertion risk rises from middle age on and is highest for adults 65 and older, especially with diabetes, obesity, high blood pressure or heart disease. Talk to your doctor first, and stop and head inside right away if you get chest pain, lightheadedness, shortness of breath or a racing heart."),
    ]
    cw_faq_html, cw_faq_ld = faq(cw_faq)
    cold = f'''<h1>Pickleball in cold weather: balls, layers and a longer warm-up</h1>
<p class="meta">Based on <a href="{CW_PBC}" target="_blank" rel="noopener">Pickleball.com</a>, the <a href="{CW_MAYO}" target="_blank" rel="noopener">Mayo Clinic News Network</a>, the <a href="{CW_ACE}" target="_blank" rel="noopener">American Council on Exercise</a>, USA Pickleball's <a href="{CW_USAP}" target="_blank" rel="noopener">Health &amp; Safety Hub</a> and the <a href="{CW_NWS}" target="_blank" rel="noopener">National Weather Service</a>. All read {cw_checked}. This is general information, not medical advice.</p>
<h2>The short answer</h2>
<ul>
<li><b>Balls:</b> plastic gets brittle in the cold. Below roughly 50°F (10°C), cracking risk goes up sharply (Pickleball.com), so bring spares.</li>
<li><b>Warm-up:</b> make it about twice as long as usual (Mayo Clinic), at least 10 to 15 minutes (ACE), and do the moving part before you stretch.</li>
<li><b>Clothes:</b> thin layers you can peel off, wool or fleece, no cotton next to the skin, and cover hands, feet and head.</li>
<li><b>Water:</b> drink before, during and after. Cold air is dry and dehydration is harder to notice.</li>
<li><b>Know when to stay in:</b> extreme wind chill, rain, or any chest pain, dizziness or shortness of breath.</li>
</ul>
<h2>Why balls crack in winter</h2>
<p><a href="{CW_PBC}" target="_blank" rel="noopener">Pickleball.com</a> names three main causes of cracking: hard outdoor surfaces like asphalt and concrete, cold temperatures, and the stress of repeated hard hits. Its key cold-weather point: the polymer plastic becomes more brittle as the temperature drops, and playing below roughly 50°F (10°C) "dramatically increases cracking risk, even with otherwise normal play." Lower-quality balls tend to crack faster than premium balls from established makers.</p>
<p>Cracks almost always start as hairline fractures around the holes, the weakest points of the ball, and then spread. Once a ball cracks, its bounce and flight get inconsistent, and a badly cracked ball can shed small pieces, so take it out of play. There's no real way to repair one. Indoor balls crack less often, mostly because gym floors are smoother, but cold storage can still hurt them. For the difference between the two, see <a href="indoor-vs-outdoor-pickleball-balls.html">indoor vs outdoor pickleball balls</a>.</p>
<p>What that means on a cold morning: bring more balls than usual, check them between games, and swap any ball the moment you see a crack around a hole.</p>
<h2>Warm up longer than you think</h2>
<p>Dr. Kelechi Okoroha, an orthopedic surgeon at Mayo Clinic, writes in a <a href="{CW_MAYO}" target="_blank" rel="noopener">Mayo Clinic Q&amp;A</a> that a proper warm-up is essential in the cold and "warmup time should be doubled," because muscles take longer to acclimate. He says to do the aerobic part of the warm-up before static stretching, start at lower intensity and ramp up slowly, and finish with a cool-down. The <a href="{CW_ACE}" target="_blank" rel="noopener">American Council on Exercise</a> puts a number on it: warm up for at least 10 to 15 minutes, and cool down for at least 10 to 15 minutes at the end. USA Pickleball's <a href="{CW_USAP}" target="_blank" rel="noopener">safety tips</a> follow the same order: warm up first, then stretch, and stretch or take a slow walk after you play.</p>
<p>A simple court version, built from that advice (our <a href="pickleball-warmup.html">pickleball warm-up routine</a> has the full sequence):</p>
<ol>
<li><b>Get warm first.</b> Light jogging or side shuffles along the baseline until you're breathing a bit harder.</li>
<li><b>Footwork at low speed.</b> A few rounds of your <a href="pickleball-split-step.html">split step</a> and shuffles from the baseline to the kitchen.</li>
<li><b>Soft hitting.</b> <a href="how-to-dink.html">Dinks</a> cross-court, then <a href="third-shot-drop.html">drops</a> from mid-court, before any drives or overheads.</li>
<li><b>Then stretch</b>, once you're warm, and build up to full-speed points.</li>
</ol>
<p>For more partner and solo drills to use as a warm-up, see <a href="pickleball-drills.html">pickleball drills</a>.</p>
<h2>What to wear</h2>
<ul>
<li><b>Layers.</b> ACE: wear several layers so you can remove them one at a time as you warm up, which helps you avoid overheating, sweating and then getting colder. Put a layer back on between games.</li>
<li><b>Warm fabrics, no cotton next to the skin.</b> Mayo Clinic suggests wool or fleece and says cotton stays wet and cold.</li>
<li><b>Hands, feet and head.</b> In the cold, blood pools in your core, which leaves your hands, feet and head at risk of frostbite (Mayo Clinic). Gloves between games, warm socks and a hat help. ACE says to always wear a hat.</li>
<li><b>Court shoes with good grip.</b> ACE stresses traction in winter, and USA Pickleball says court shoes are a must because running shoes don't support pickleball's side-to-side movement. See <a href="how-to-choose-pickleball-shoes.html">how to choose pickleball shoes</a>.</li>
<li><b>Eye protection still counts.</b> USA Pickleball highly recommends it for all players. See <a href="pickleball-eye-protection.html">pickleball eye protection</a>.</li>
</ul>
<h2>Check the weather, including wind</h2>
<p>Mayo Clinic says to check the forecast before you go out: air temperatures below 0°F or extreme wind chills may make outdoor exercise unsafe even in proper clothing, frostbite risk rises sharply below 5°F, and you should avoid exercising in the rain because getting wet makes you more vulnerable to cold. Wind matters as much as the thermometer. The <a href="{CW_NWS}" target="_blank" rel="noopener">National Weather Service</a> says wind chill is how cold people actually feel outside, and it applies at 50°F and below when the wind is over 3 mph. Its example: at 0°F with a 15 mph wind, the wind chill is -19°F, and exposed skin can freeze in 30 minutes. A cold, windy day also affects the ball in flight, so expect lobs and drops to drift.</p>
<h2>Drink water, even if you're not thirsty</h2>
<p>Mayo Clinic says hydration in the cold is just as important as in warm weather, or more so, because cold air is drier, and the symptoms of dehydration are harder to notice. Drink before, during and after you play. For sessions over an hour, it suggests a drink with electrolytes. USA Pickleball also says to replenish electrolytes and eat appropriate snacks.</p>
<h2>Players 50 and older, and anyone with a heart condition</h2>
<p>The <a href="{CW_ACE}" target="_blank" rel="noopener">American Council on Exercise</a> explains that cold makes blood vessels constrict, which raises blood pressure and can reduce blood flow to the heart while exertion raises its demand. It says the risk rises from middle age on and is highest for adults 65 and older, especially with diabetes, obesity, high blood pressure or existing heart disease. Its advice: talk to your doctor, start low and build up slowly, don't play after a large meal or when you're sick with a fever, and head indoors right away if your chest hurts, you feel lightheaded or short of breath, or your heart starts racing. If you think you're having a heart attack, call 911. Mayo Clinic adds that people with Raynaud's disease, lung or heart disease, lupus or exercise-induced asthma should ask their care team about precautions, and that anyone with signs of hypothermia or frostbite should get out of the cold right away.</p>
<p>New to the game, or getting back into it after a break? Start with <a href="pickleball-rules-for-beginners.html">pickleball rules for beginners</a>.</p>
{money_links()}
{cw_faq_html}
{sources([("Pickleball.com: Why do pickleball balls crack? (last updated Jul 7, 2026)", CW_PBC, f"causes, the roughly 50°F threshold, cracks at the holes, no repair, indoor vs outdoor, read {cw_checked}"),
          ("Mayo Clinic News Network: Mayo Clinic Q and A: Exercise safety in cold weather (Mar 2, 2023)", CW_MAYO, f"Dr. Kelechi Okoroha: double the warm-up, below 0°F and 5°F, layers, no cotton, extremities, hydration, read {cw_checked}"),
          ("American Council on Exercise: Keeping cold-weather physical activity safe (Cedric X. Bryant, Jan 5, 2018)", CW_ACE, f"risk by age and condition, layers, hat, traction, 10 to 15 minute warm-up and cool-down, when to stop, read {cw_checked}"),
          ("USA Pickleball: Health & Safety Hub", CW_USAP, f"warm up then stretch, court shoes, eye protection, hydration and electrolytes, cool down, read {cw_checked}"),
          ("National Weather Service: Understanding wind chill", CW_NWS, f"definition, 50°F and 3 mph thresholds, 0°F with 15 mph example, read {cw_checked}")])}
{more("guides/pickleball-in-cold-weather.html")}'''
    page("guides/pickleball-in-cold-weather.html", "Pickleball in Cold Weather: Balls, Layers and Warm-Up", cold,
         "How to play pickleball in cold weather: why balls crack below about 50°F, how long to warm up, what to wear, wind chill, and safety tips for players 50+.",
         fresh={"checked": CW_CHECKED, "faq": cw_faq},
         schema=[cw_faq_ld])

    # ----- MLP 2027 schedule (Dec 16, 2026) -----
    # Grok Bot Dec 16 keyword "2027 MLP schedule". Every date, venue, host team and ticket date below was read on MLP's
    # own pages on M27_CHECKED (schedule, Dec 16 announcement, tickets, teams). No ticket prices, broadcast partners,
    # team schedules or rosters: MLP says those come "in the coming weeks".
    M27_CHECKED = "2026-12-16"
    m27_checked = _dt.date.fromisoformat(M27_CHECKED).strftime("%B %-d, %Y")
    M27_SCHED = "https://majorleaguepickleball.com/events"
    M27_PR = "https://majorleaguepickleball.com/news/registration-now-open-for-2027-pre-sale"
    M27_TIX = "https://majorleaguepickleball.com/tickets"
    M27_TEAMS = "https://majorleaguepickleball.com/teams"
    M27_HOU = "https://majorleaguepickleball.com/news/houston-hammers-to-join-major-league-pickleball-as-21st-team-for-2027-season"
    m27_rows = [
        ("May 20–23", "MLP Mesa (season opener)", "Mesa, AZ", "Arizona Athletic Grounds", ""),
        ("May 27–30", "MLP Boca Raton", "Boca Raton, FL", "Boca Paddle", "Palm Beach Royals"),
        ("May 27–30", "MLP San Diego", "San Diego, CA", "Barnes Tennis Center", ""),
        ("Jun 3–6", "MLP Houston", "Houston, TX", "Rice University Tudor Fieldhouse", "Houston Hammers"),
        ("Jun 10–13", "MLP Columbus", "Columbus, OH", "Pickle &amp; Chill", "Columbus Sliders"),
        ("Jun 17–20", "MLP New York", "New York, NY", "SPORTIME Randall's Island", "Brooklyn Pickleball Team"),
        ("Jun 17–20", "MLP Seattle", "Seattle, WA", "Sideout Tsunami", ""),
        ("Jun 24–27", "MLP Austin", "Austin, TX", "Rush Austin", "Texas Ranchers"),
        ("Jul 7–11", "Mid-Season Tournament", "Grand Rapids, MI", "Beer City Open, Belknap Park", ""),
        ("Jul 15–18", "MLP St. Petersburg", "St. Petersburg, FL", "St. Pete Athletic", "Florida Smash"),
        ("Jul 22–25", "MLP St. Louis", "St. Louis, MO", "Chaifetz Arena", "St. Louis Shock"),
        ("Jul 29–Aug 1", "MLP Orlando", "Kissimmee, FL", "ESPN Wide World of Sports Complex at Walt Disney World Resort", "Orlando Squeeze"),
        ("Aug 6–8", "Playoffs", "Dallas, TX", "Pickler Universe", ""),
        ("Aug 13–15", "Playoffs", "Newport Beach, CA", "Tennis &amp; Pickleball Club at Newport Beach", ""),
        ("Aug 27–29", "MLP Finals", "New York, NY", "CityPickle at Wollman Rink", ""),
    ]
    m27_table = "".join(f'<tr><td>{d}</td><td>{ev}</td><td>{city}</td><td>{venue}</td><td>{host or "—"}</td></tr>' for d, ev, city, venue, host in m27_rows)
    m27_faq = [
        ("When does the 2027 MLP season start?",
         "May 20–23, 2027, with the season opener at Arizona Athletic Grounds in Mesa, Arizona. MLP says all 2027 events run from May through August."),
        ("Where are the 2027 MLP Finals?",
         "New York City, August 27–29, 2027, at CityPickle at Wollman Rink, the same venue as the 2026 Final. Two playoff rounds come first: Dallas (Pickler Universe, August 6–8) and Newport Beach, California (August 13–15)."),
        ("When do 2027 MLP tickets go on sale?",
         "MLP says pre-sale tickets are available January 5–11, 2027, for fans who register for pre-sale information on its site, and all regular-season tickets go on sale January 12, 2027. MLP has not listed 2027 ticket prices yet."),
        ("Which cities host MLP in 2027?",
         "Regular-season events are in Mesa, Boca Raton, San Diego, Houston, Columbus, New York, Seattle, Austin, St. Petersburg, St. Louis and Orlando (Kissimmee), with the Mid-Season Tournament in Grand Rapids, playoffs in Dallas and Newport Beach, and the Finals in New York City."),
        ("What is new in the 2027 MLP schedule?",
         "For the first time, two cities host events in the same regular-season week: Boca Raton and San Diego on May 27–30, and New York and Seattle on June 17–20. Houston, home of the new Houston Hammers, hosts an MLP event for the first time."),
        ("How many teams are in MLP in 2027?",
         "21. The Houston Hammers join as MLP's 21st team for the 2027 season."),
        ("What days of the week are MLP events?",
         "MLP says regular-season events run Thursday to Sunday, the Mid-Season Tournament runs Wednesday to Sunday, and each playoff round runs Friday to Sunday."),
    ]
    m27_faq_html, m27_faq_ld = faq(m27_faq)
    m27_iso = [("05-20", "05-23"), ("05-27", "05-30"), ("05-27", "05-30"), ("06-03", "06-06"), ("06-10", "06-13"), ("06-17", "06-20"),
               ("06-17", "06-20"), ("06-24", "06-27"), ("07-07", "07-11"), ("07-15", "07-18"), ("07-22", "07-25"), ("07-29", "08-01"),
               ("08-06", "08-08"), ("08-13", "08-15"), ("08-27", "08-29")]
    assert len(m27_iso) == len(m27_rows)
    m27_events_ld = {"@type": "ItemList", "name": "2027 Major League Pickleball schedule",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {
            "@type": "SportsEvent", "name": (ev if ev.startswith("MLP") else f"MLP {ev}") + f" 2027 ({city})", "startDate": f"2027-{m27_iso[i][0]}", "endDate": f"2027-{m27_iso[i][1]}", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled", "location": {"@type": "Place", "name": venue.replace("&amp;", "&"), "address": city},
            "organizer": {"@type": "SportsOrganization", "name": "Major League Pickleball", "url": "https://majorleaguepickleball.com/"},
            "url": M27_SCHED}} for i, (d, ev, city, venue, host) in enumerate(m27_rows)]}
    m27 = f'''<h1>MLP 2027 schedule: dates, cities, venues and tickets</h1>
<p class="meta">From Major League Pickleball's <a href="{M27_SCHED}" target="_blank" rel="noopener">2027 schedule</a>, its <a href="{M27_PR}" target="_blank" rel="noopener">December 16, 2026 announcement</a> and its <a href="{M27_TIX}" target="_blank" rel="noopener">tickets page</a>, all read {m27_checked}. Dates can change: confirm on MLP's site before you book travel.</p>
<h2>The short answer</h2>
<ul>
<li><b>Season:</b> May 20 to August 29, 2027. Eleven regular-season events, a Mid-Season Tournament, two playoff rounds and the Finals.</li>
<li><b>Opener:</b> Mesa, Arizona, May 20–23.</li>
<li><b>Finals:</b> New York City, CityPickle at Wollman Rink, August 27–29.</li>
<li><b>Tickets:</b> pre-sale January 5–11, 2027. Everyone else from January 12.</li>
<li><b>Teams:</b> 21, with the new <a href="{M27_HOU}" target="_blank" rel="noopener">Houston Hammers</a>.</li>
</ul>
<h2>Full 2027 MLP schedule</h2>
<div class="tbl"><table><thead><tr><th scope="col">Dates (2027)</th><th scope="col">Event</th><th scope="col">City</th><th scope="col">Venue</th><th scope="col">Host team</th></tr></thead><tbody>{m27_table}</tbody></table></div>
<p class="meta">Host teams are the ones MLP lists on its schedule page. A dash means MLP doesn't name a host team there.</p>
<h2>What's new in 2027</h2>
<ul>
<li><b>Two cities in one week.</b> For the first time, MLP runs two regular-season events in the same week: Boca Raton and San Diego on May 27–30, and New York and Seattle on June 17–20.</li>
<li><b>Houston's first MLP event.</b> The Houston Hammers, MLP's 21st team, host at Rice University's Tudor Fieldhouse on June 3–6.</li>
<li><b>Same rhythm as before.</b> For the third season in a row, regular-season events run Thursday to Sunday. The Mid-Season Tournament in Grand Rapids runs Wednesday to Sunday, and each playoff round runs Friday to Sunday.</li>
<li><b>Jr. MLP.</b> Some 2027 events will include registered amateur junior competition. MLP says registration is open.</li>
</ul>
<h2>Texas and Florida: three stops each</h2>
<p>Texas has three 2027 MLP stops: Houston (June 3–6), Austin (June 24–27, hosted by the Texas Ranchers), and the first playoff round in Dallas at Pickler Universe (August 6–8). Florida also has three: Boca Raton (May 27–30), St. Petersburg (July 15–18) and Orlando in Kissimmee (July 29–August 1).</p>
<h2>How to get 2027 MLP tickets</h2>
<p>MLP's <a href="{M27_TIX}" target="_blank" rel="noopener">tickets page</a> says to sign up for an access code for the pre-sale, which runs January 5–11, 2027. All regular-season tickets go on sale January 12. It lists three ticket types:</p>
<ul>
<li><b>Courtside Pass:</b> bleacher seating at Championship Court, first come, first served (entry is guaranteed, a seat isn't), plus all match courts.</li>
<li><b>VIP Pass:</b> VIP seating on Championship Court and the VIP Lounge with lunch, snacks, soft drinks and two alcoholic drink tickets.</li>
<li><b>Hospitality &amp; Groups:</b> suites, courtside tables and company outings.</li>
</ul>
<p>MLP hasn't published 2027 ticket prices yet, so we don't list any. MLP also says team-by-team schedules, keepers and player moves will be shared "in the coming weeks."</p>
<h2>How to watch</h2>
<p>The announcement doesn't name 2027 broadcast partners. Until it does, our <a href="how-to-watch-pro-pickleball.html">how to watch pro pickleball</a> guide covers where PPA Tour and MLP matches stream now. For the off-season, see <a href="../tournaments.html">upcoming pro tournaments</a>.</p>
<h2>Gear up before the season</h2>
<p>Want the paddle a pro uses on the broadcast? Our <a href="../pro-paddles.html">pro paddles page</a> lists them. Then check the <a href="/discount-codes">pickleball discount codes</a> and today's <a href="/deals">paddle deals</a> before you pay full price. The <a href="usap-approved-paddles.html">2027 PPA/MLP paddle rules</a> don't affect rec play, but they explain which paddles you'll see on court.</p>
{m27_faq_html}
{sources([("Major League Pickleball: 2027 Schedule", M27_SCHED, f"all 15 events, dates, venues and host teams, read {m27_checked}"),
          ("Major League Pickleball: Major League Pickleball Announces Full 2027 May-August Season Schedule (December 16, 2026)", M27_PR, f"pre-sale and on-sale dates, two-city weeks, Houston's first event, event days, Jr. MLP, read {m27_checked}"),
          ("Major League Pickleball: Tickets", M27_TIX, f"pre-sale access code, ticket types, read {m27_checked}"),
          ("Major League Pickleball: Teams", M27_TEAMS, f"21 teams, Houston Hammers new for 2027, read {m27_checked}"),
          ("Major League Pickleball: Houston Hammers to join MLP as 21st team for 2027", M27_HOU, f"read {m27_checked}")])}
{more("guides/mlp-2027-schedule.html")}'''
    page("guides/mlp-2027-schedule.html", "MLP 2027 Schedule: Dates, Cities and Tickets", m27,
         "The full 2027 Major League Pickleball schedule: all 15 events from the May 20 Mesa opener to the Aug 27–29 NYC Finals, venues, host teams and ticket dates.",
         fresh={"checked": M27_CHECKED, "faq": m27_faq},
         schema=[m27_faq_ld, m27_events_ld])

    # ----- Pickleball skill levels (Dec 17, 2026) -----
    # Growth-approved target "pickleball skill levels / what is a 3.5 pickleball player" (approved 2026-12-17).
    # Every level description paraphrases USA Pickleball's Skill Level page and its 2.5 to 5.0 assessment sheets,
    # read on SL_CHECKED. The DUPR facts link to our own DUPR guide. No mapping between skill levels and DUPR is claimed.
    SL_CHECKED = "2026-12-17"
    sl_checked = _dt.date.fromisoformat(SL_CHECKED).strftime("%B %-d, %Y")
    SL_USAP = "https://usapickleball.org/skill-level/"
    SL_ROWS = [
        ("1.0", "The Rookies", "New to pickleball", "Little or no court experience. Leans heavily on instructions and the rules while learning the basics."),
        ("2.0 and 2.5", "The Kitchen Cruisers", "Beginner (2.5)", "Can sustain a short rally with players of equal ability and keep score. Hits medium-paced shots with little direction, avoids the backhand, and makes frequent unforced errors."),
        ("3.0", "The Dinkers", "Advanced beginner", "Gets most serves and returns in play, with limited control of depth. Sustains medium-length dink rallies, is developing the third shot drop, and moves up to the kitchen when there's a chance."),
        ("3.5", "The Dinkers", "Intermediate", "Places most serves and returns with varying depth and speed. Mixes soft shots with power shots, is starting to understand the block and reset volley, moves as a team with a partner and understands stacking."),
        ("4.0", "The Smashers", "Advanced intermediate", "Consistent forehand and backhand with pace and depth. Dinks with offensive intent, blocks hard volleys into the kitchen, hits overheads as put-aways, and is starting to use the ATP, erne, resets and counter-attacks."),
        ("4.5", "The Smashers", "Advanced", "Has mastered the dink and drop, drops and drives from both sides, turns defense into offense and uses deception. Rarely makes unforced errors."),
        ("5.0", "The Aces", "Expert", "A top caliber player whose performance and tournament wins speak for their ability."),
        ("5.5+", "The Aces", "Expert pro", "Skilled in all parts of the game and consistently executes advanced shots under pressure."),
    ]
    sl_rows = "".join(f'<tr><th scope="row">{e(lv)}</th><td data-label="Group">{e(gp)}</td><td data-label="Label">{e(lb)}</td><td data-label="What it looks like">{e(tx)}</td></tr>' for lv, gp, lb, tx in SL_ROWS)
    sl_faq = [
        ("What are the pickleball skill levels?",
         "USA Pickleball's scale, first set up in 2005, runs from 1.0 to 5.5+. It labels 2.5 as beginner, 3.0 as advanced beginner, 3.5 as intermediate, 4.0 as advanced intermediate, 4.5 as advanced, 5.0 as expert and 5.5+ as expert pro. Each level describes the shots and strategy a player can execute consistently."),
        ("What is a 3.5 pickleball player?",
         "USA Pickleball labels 3.5 as intermediate. Its 3.5 sheet describes a player who places most serves and returns with varying depth and speed, is developing patience at the kitchen and learning which balls are attackable, is starting to understand the block and reset volley, and moves as a team with a partner."),
        ("What makes someone a 4.0 pickleball player?",
         "On USA Pickleball's 4.0 sheet, the big changes are consistency and intent: dinks placed with offensive purpose, third shots that are hard to attack, hard volleys blocked back into the kitchen, overheads as put-aways, good footwork, and limited unforced errors. A 4.0 is also starting to use the ATP, erne, resets and counter-attacks."),
        ("Is a skill level the same as a DUPR rating?",
         "No. USA Pickleball says a skill level is based on what you can consistently do on court, while ratings and rankings are based on match results. DUPR is a results-based rating from 2.000 to 8.000. The numbers look similar, but a 3.5 skill level and a 3.500 DUPR are not guaranteed to match."),
        ("What level is a beginner in pickleball?",
         "On USA Pickleball's scale, a brand-new player is a 1.0, 2.0 and 2.5 are the Kitchen Cruisers, and 2.5 is labeled beginner. 3.0 is advanced beginner."),
        ("How do I find out my pickleball skill level?",
         "USA Pickleball has a free Player Skill Level Self Assessment on its skill level page. It has 12 questions and takes 3 to 5 minutes. Read the assessment sheets honestly, or ask a coach or a league organizer to watch you play."),
    ]
    sl_faq_html, sl_faq_ld = faq(sl_faq)
    skill = f'''<h1>Pickleball skill levels explained: 1.0 to 5.5+ and what a 3.5 looks like</h1>
<p class="meta">Level names and descriptions are from <a href="{SL_USAP}" target="_blank" rel="noopener">USA Pickleball's skill level page</a> and its assessment sheets, read {sl_checked}. We paraphrase them here. This is not an official rating.</p>
<h2>The short answer</h2>
<ul>
<li><b>The scale:</b> USA Pickleball set up the first nationwide skill level scale in 2005. It runs from 1.0 to 5.5+.</li>
<li><b>Labels:</b> 2.5 beginner, 3.0 advanced beginner, 3.5 intermediate, 4.0 advanced intermediate, 4.5 advanced, 5.0 expert, 5.5+ expert pro.</li>
<li><b>What it measures:</b> the shots and strategy you can execute consistently, not your match results.</li>
<li><b>Not DUPR:</b> a <a href="how-to-read-dupr-ratings.html">DUPR rating</a> comes from match results, so the two numbers can differ.</li>
</ul>
<h2>Pickleball skill levels chart</h2>
<p>USA Pickleball groups its levels into five named groups and publishes an assessment sheet for each level from 2.5 to 5.0. This chart sums up each one:</p>
<div class="tbl"><table><thead><tr><th>Level</th><th>Group</th><th>USA Pickleball label</th><th>What it looks like</th></tr></thead><tbody>{sl_rows}</tbody></table></div>
<p>USA Pickleball compares skill levels to a golf handicap: a way to know where you stand, find fair games and see what to work on next. It says the definitions are not official ratings.</p>
<h2>What is a 3.5 pickleball player?</h2>
<p>3.5 is the level USA Pickleball calls intermediate, and it's where a lot of rec players sit. Its 3.5 sheet describes a player who:</p>
<ul>
<li>Hits forehands consistently with depth and control, and has moderate success with the backhand.</li>
<li>Places a high majority of serves and returns, with varying depth and speed.</li>
<li>Dinks with more consistency, is developing patience and is beginning to understand which balls are attackable.</li>
<li>Mixes soft third shots with power shots, though the results are still inconsistent.</li>
<li>Volleys a variety of shots and is starting to understand the block and <a href="pickleball-reset.html">reset</a> volley.</li>
<li>Moves as a team with a partner, understands <a href="pickleball-stacking.html">stacking</a>, and is starting to spot an opponent's weaknesses and plan around them.</li>
</ul>
<p>The sheet also says a 3.5 has a moderate number of unforced errors per game and is beginning to seek out more competitive play.</p>
<h2>3.0 vs 3.5 vs 4.0: what changes</h2>
<ul>
<li><b>3.0 to 3.5:</b> the serve and return go from "in play" to placed. The <a href="third-shot-drop.html">third shot drop</a> goes from developing to a real choice, mixed with drives. Dinks get more patient.</li>
<li><b>3.5 to 4.0:</b> consistency becomes the weapon. A 4.0 dinks with offensive intent, blocks hard volleys back into the kitchen, hits overheads as put-aways and has limited unforced errors. The sheet also mentions the ATP, the <a href="pickleball-erne.html">erne</a>, resets and counter-attacks.</li>
<li><b>4.0 to 4.5:</b> a 4.5 has mastered the dink and drop, can drop and drive from both sides, turns defensive shots into offense, uses deception, and rarely makes unforced errors.</li>
</ul>
<h2>Skill level vs DUPR rating</h2>
<p>USA Pickleball separates the two ideas. A skill level is based on the knowledge and shots you can show. Ratings and rankings are based on match results. <a href="how-to-read-dupr-ratings.html">DUPR</a> is a results-based rating on a 2.000 to 8.000 scale, and our DUPR guide notes that 53% of active DUPR doubles players are somewhere in the 3s. The numbers use the same range, but they measure different things, so don't assume a 3.5 skill level equals a 3.500 DUPR. When a league, clinic or tournament asks for your level, ask which one it means.</p>
<h2>How to find your level</h2>
<ol>
<li><b>Take the self assessment.</b> <a href="{SL_USAP}" target="_blank" rel="noopener">USA Pickleball's Player Skill Level Self Assessment</a> has 12 questions and takes 3 to 5 minutes.</li>
<li><b>Read the sheet for your level and the one above.</b> Be honest about consistency. The sheets describe what you do most of the time, not your best shot of the day.</li>
<li><b>Play rated matches.</b> If you want a results-based number too, see <a href="how-to-read-dupr-ratings.html">how DUPR ratings work</a>.</li>
</ol>
<h2>How to move up a level</h2>
<p>The assessment sheets double as a practice list. Pick the skills on the next level's sheet and work on them: <a href="how-to-dink.html">dinking</a>, the <a href="third-shot-drop.html">third shot drop</a>, the <a href="pickleball-return-of-serve.html">return of serve</a>, the <a href="pickleball-reset.html">reset</a> and your <a href="pickleball-split-step.html">split step</a>. Our <a href="pickleball-drills.html">pickleball drills</a> guide has partner and solo drills for most of them, and the <a href="pickleball-doubles-strategy.html">doubles strategy</a> guide covers moving as a team.</p>
<p>Paddle shopping? New players can start with the <a href="../best-paddles-for-beginners.html">beginner paddle shortlist</a> or the <a href="../paddle-quiz.html">paddle quiz</a>. Around 3.5 and up, compare the <a href="../best-paddles-for-intermediate.html">best paddles for intermediate players</a>. At 4.5, which USA Pickleball labels advanced, see the <a href="../best-paddles-for-advanced.html">best paddles for advanced players</a>.</p>
{money_links()}
{sl_faq_html}
{sources([("USA Pickleball: Determining pickleball skill levels for every player", SL_USAP, f"2005 scale, five groups, level labels, 2.5 to 5.0 assessment sheets, 12-question self assessment, read {sl_checked}")])}
{more("guides/pickleball-skill-levels.html")}'''
    page("guides/pickleball-skill-levels.html", "Pickleball Skill Levels Explained: 2.0 to 5.0+ (USA Pickleball)", skill,
         "Pickleball skill levels explained: USA Pickleball's 1.0 to 5.5+ scale, what a 3.0, 3.5, 4.0 and 4.5 player can do, and how skill levels differ from DUPR.",
         fresh={"checked": SL_CHECKED, "rows": SL_ROWS, "faq": sl_faq},
         schema=[sl_faq_ld])

    # ----- PPA Tour 2027 schedule (Jan 1, 2027) -----
    ppa_2027_page.make_page(page, e, faq, sources, money_links, more)

    # ----- Pickleball warm-up routine (Dec 17, 2026) -----
    # Growth-approved target "pickleball warm up routine" (approved 2026-12-17). The four-part sequence, times and
    # stretch advice come from Pickleball.com's two HelpGuides articles (last updated June 30, 2026), read on WU_CHECKED.
    # The cold-weather line repeats the Mayo Clinic advice our cold-weather guide cites. The on-court ramp-up is a plain
    # ordering of shots we already explain in other guides. No medical claims of our own, no products, no prices.
    WU_CHECKED = "2026-12-17"
    wu_checked = _dt.date.fromisoformat(WU_CHECKED).strftime("%B %-d, %Y")
    WU_PBC = "https://pickleball.com/docs/en/article/how-do-you-warm-up-for-pickleball"
    WU_PBC_ST = "https://pickleball.com/docs/en/article/what-stretches-should-i-do-before-playing-pickleball"
    WU_MAYO = "https://newsnetwork.mayoclinic.org/discussion/mayo-clinic-q-and-a-exercise-safety-in-cold-weather/"
    WU_STEPS = [
        ("1. Light cardio", "2 to 3 min", "Brisk walking, light jogging in place or slow side shuffles along the baseline, to raise your heart rate and body temperature."),
        ("2. Dynamic lower body", "2 to 3 min", "Leg swings front to back and side to side, walking lunges, hip circles and ankle circles, to open up the hips, knees and ankles for lateral movement."),
        ("3. Dynamic upper body", "1 to 2 min", "Arm circles from small to large, shoulder rolls, gentle trunk rotations, and wrist and forearm circles, to get the shoulders, core and forearms ready to swing."),
        ("4. Dinking", "3 to 5 min", "Soft rallies at the kitchen line with a partner, or easy dinks against a wall, to wake up your touch and reactions."),
    ]
    wu_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td data-label="Time">{e(b)}</td><td data-label="What to do">{e(c)}</td></tr>' for a, b, c in WU_STEPS)
    wu_faq = [
        ("How long should I warm up before playing pickleball?",
         "Pickleball.com says about 5 to 10 minutes is enough for most recreational play. It suggests 10 to 15 minutes if it's cold, if you're older or if you have a history of injury."),
        ("Should I stretch before playing pickleball?",
         "Do dynamic stretches, not long static holds. Pickleball.com says holding a stretch for 30 seconds or more on cold muscles can temporarily reduce muscle power and may increase acute injury risk. Save static stretching for after you play."),
        ("What dynamic stretches are good for pickleball?",
         "Pickleball.com lists ankle circles, dynamic hip flexor lunges, torso rotations, wrist and forearm circles, and shoulder pendulums. Its warm-up article adds leg swings, walking lunges, hip circles, arm circles and shoulder rolls."),
        ("Can I skip the warm-up if I'm short on time?",
         "Pickleball.com advises against it. It says even a condensed 3 to 5 minute version with light cardio and a few dynamic stretches is much better than starting cold."),
        ("How should I warm up for pickleball in cold weather?",
         "Longer. A Mayo Clinic orthopedic surgeon advises doubling your warm-up time in the cold because muscles take longer to acclimate. Our cold-weather guide covers layers, cracked balls and wind chill."),
        ("What should I do after playing pickleball?",
         "Cool down and then stretch. Pickleball.com suggests static stretches once your muscles are warm, such as calf, quadriceps, forearm extensor and posterior shoulder stretches."),
    ]
    wu_faq_html, wu_faq_ld = faq(wu_faq)
    warm = f'''<h1>Pickleball warm-up routine: a 5 to 10 minute warm-up before you play</h1>
<p class="meta">Based on Pickleball.com's articles on <a href="{WU_PBC}" target="_blank" rel="noopener">how to warm up for pickleball</a> and <a href="{WU_PBC_ST}" target="_blank" rel="noopener">which stretches to do before playing</a>, read {wu_checked}. This is general information, not medical advice. If you have pain or a health condition, ask your doctor.</p>
<h2>The short answer</h2>
<ul>
<li><b>How long:</b> about 5 to 10 minutes for most rec play, and 10 to 15 if it's cold, you're older or you've been injured (Pickleball.com).</li>
<li><b>Order:</b> light cardio, dynamic lower body, dynamic upper body, then dinking.</li>
<li><b>Stretching:</b> moving stretches before you play, long static holds after.</li>
<li><b>Short on time:</b> 3 to 5 minutes of light cardio and a few dynamic moves still beats starting cold.</li>
</ul>
<h2>Why warm up for pickleball</h2>
<p>Pickleball asks for quick lateral steps, pivots and changes of direction from the very first point. <a href="{WU_PBC}" target="_blank" rel="noopener">Pickleball.com</a> says cold, unprepared muscles and tendons are much more prone to strains, sprains and tendon injuries under that kind of sudden load, and that a proper warm-up bridges the gap from rest to game speed.</p>
<h2>The 4-part warm-up</h2>
<p>This is the sequence Pickleball.com recommends, with its suggested times:</p>
<div class="tbl"><table><thead><tr><th>Step</th><th>Time</th><th>What to do</th></tr></thead><tbody>{wu_rows}</tbody></table></div>
<p>For the dynamic hip flexor lunge, Pickleball.com says to step forward into a lunge, hold for 1 to 2 seconds, return and switch sides. For shoulder pendulums, lean forward slightly and let one arm hang loose, swinging it in small circles.</p>
<h2>Then ramp up on court</h2>
<p>If you have a few more minutes before games start, build up in the same order a rally does, staying at medium pace until you feel loose:</p>
<ol>
<li><b>Dinks, crosscourt and straight.</b> Keep them soft and low. See <a href="how-to-dink.html">how to dink</a>.</li>
<li><b>Volleys.</b> Easy volleys back and forth from the kitchen line, then a few blocks.</li>
<li><b>Third shot drops.</b> One player moves back to the baseline and hits drops into the kitchen. See the <a href="third-shot-drop.html">third shot drop</a> guide.</li>
<li><b>Serves and returns.</b> A few of each, aiming deep. See <a href="how-to-serve-in-pickleball.html">how to serve</a> and the <a href="pickleball-return-of-serve.html">return of serve</a>.</li>
<li><b>Overheads last.</b> Only once your shoulder feels warm. See <a href="how-to-smash-in-pickleball.html">how to smash</a>.</li>
</ol>
<p>Add a few <a href="pickleball-split-step.html">split steps</a> as you go so your footwork is ready too. For longer practice sessions, use our <a href="pickleball-drills.html">pickleball drills</a>.</p>
<h2>Skip static stretching before you play</h2>
<p>Pickleball.com says static stretches held for 30 seconds or more are no longer recommended before play. On cold muscles they can temporarily reduce power and may increase acute injury risk. It suggests saving them for after play, when your muscles are warm: calf stretches, quadriceps stretches, forearm extensor stretches (it calls these particularly important for elbow health) and a posterior shoulder stretch.</p>
<h2>Warming up in the cold</h2>
<p>A Mayo Clinic orthopedic surgeon advises <a href="{WU_MAYO}" target="_blank" rel="noopener">doubling your warm-up time</a> in cold weather, because muscles take longer to acclimate. Pickleball.com also suggests 10 to 15 minutes when it's cold. For balls that crack, layers and wind chill, see <a href="pickleball-in-cold-weather.html">pickleball in cold weather</a>.</p>
<p>Want to know what usually gets hurt? See <a href="pickleball-injuries.html">common pickleball injuries and how to prevent them</a>.</p>
<p>Protecting your eyes is part of getting ready too. See <a href="pickleball-eye-protection.html">pickleball eye protection</a>, and make sure your <a href="how-to-choose-pickleball-shoes.html">shoes</a> are built for court movement.</p>
{money_links()}
{wu_faq_html}
{sources([("Pickleball.com: How do you warm up for pickleball? (last updated June 30, 2026)", WU_PBC, f"5 to 10 minutes, four-part sequence and times, static stretching warning, 10 to 15 minutes in cold or with injury history, condensed 3 to 5 minute version, read {wu_checked}"),
          ("Pickleball.com: What stretches should I do before playing pickleball? (last updated June 30, 2026)", WU_PBC_ST, f"dynamic stretches before play, static stretches after play, read {wu_checked}"),
          ("Mayo Clinic News Network: Mayo Clinic Q and A, exercise safety in cold weather", WU_MAYO, "double warm-up time in the cold, as cited in our cold-weather guide")])}
{more("guides/pickleball-warmup.html")}'''
    page("guides/pickleball-warmup.html", "Pickleball Warm-Up Routine: Dynamic Stretches and Dinking (5-10 Min)", warm,
         "A 5 to 10 minute pickleball warm-up: light cardio, dynamic leg and arm moves, a dinking ramp-up, then volleys and drops. Save static stretches for after.",
         fresh={"checked": WU_CHECKED, "steps": WU_STEPS, "faq": wu_faq},
         schema=[wu_faq_ld])

    # ----- Pickleball terms glossary (Dec 17, 2026) -----
    # Growth-approved target "pickleball terms / glossary" (approved 2026-12-17). Definitions paraphrase Pickleball.com's
    # A-Z glossary and Bounce's slang guide (June 20, 2026), both read on TM_CHECKED. Where they disagree (Bert, golden
    # pickle) we say so. Rule terms link to our rule guides, which cite the 2026 USA Pickleball rulebook.
    TM_CHECKED = "2026-12-17"
    tm_checked = _dt.date.fromisoformat(TM_CHECKED).strftime("%B %-d, %Y")
    TM_PBC = "https://pickleball.com/docs/en/article/pickleball-glossary-complete-az-guide-to-pickleball-terms.html"
    TM_BOUNCE = "https://www.bounce.game/blog/pickleball-slang-terms"
    # (term, meaning, related guide or "")
    TM_GROUPS = [
        ("Court terms", [
            ("Kitchen", "The informal name for the non-volley zone, the 7-foot area on each side of the net. You can stand in it, but you can't volley while touching it.", "pickleball-kitchen-rules.html"),
            ("Non-volley zone (NVZ)", "The official name for the kitchen. Coaches and rule-minded players say NVZ.", "pickleball-kitchen-rules.html"),
            ("Kitchen line", "The line at the front edge of the non-volley zone. Controlling it is a main goal in doubles.", "pickleball-doubles-strategy.html"),
            ("Centerline", "The line that splits each service area into left and right service boxes.", "pickleball-court-dimensions.html"),
            ("No man's land", "The area between the baseline and the kitchen line, also called the transition zone. You pass through it rather than stay in it.", "pickleball-reset.html"),
            ("T-zone", "Where the centerline meets the kitchen line. A ball there can split two players' coverage.", ""),
        ]),
        ("Rules and scoring terms", [
            ("Two-bounce rule", "After the serve, the ball must bounce once on each side before either team can volley. Also called the double bounce rule.", "pickleball-rules-for-beginners.html"),
            ("Volley", "Any shot hit out of the air before it bounces.", "pickleball-kitchen-rules.html"),
            ("Fault", "A rule violation that ends the rally.", "pickleball-rules-for-beginners.html"),
            ("Side out", "When the serve passes to the other team. In traditional scoring, only the serving team can score.", "how-to-keep-score-in-pickleball.html"),
            ("Zero-zero-two (0-0-2)", "The score call that starts a doubles game in traditional scoring, because the first server of the game is treated as the second server.", "how-to-keep-score-in-pickleball.html"),
            ("Rally scoring", "A format where every rally wins a point, whoever served.", "how-to-keep-score-in-pickleball.html"),
            ("Let", "A replay. Pickleball.com notes that service lets were eliminated in 2021, so a serve that clips the net and lands in is played.", "how-to-serve-in-pickleball.html"),
            ("Hinder", "Outside interference, like a ball rolling onto the court, that stops a legitimate shot, so the rally can be replayed.", ""),
            ("Volley llama", "A joke name for volleying while standing in the kitchen. The name is silly, but the fault is real.", "pickleball-kitchen-rules.html"),
            ("DUPR", "Dynamic Universal Pickleball Rating, a results-based rating from 2.000 to 8.000.", "how-to-read-dupr-ratings.html"),
            ("Skill level", "USA Pickleball's 1.0 to 5.5+ scale, based on the shots and strategy you can execute consistently.", "pickleball-skill-levels.html"),
        ]),
        ("Shots", [
            ("Dink", "A soft, controlled shot from near the kitchen line that lands in your opponent's kitchen.", "how-to-dink.html"),
            ("Drive", "A hard, fast shot hit with power and pace.", "third-shot-drop.html"),
            ("Third shot drop", "A soft shot from the baseline that lands in the kitchen, so the serving team can move up to the net.", "third-shot-drop.html"),
            ("Reset", "A soft defensive shot that takes the pace off a fast ball and gets the rally back to neutral.", "pickleball-reset.html"),
            ("Lob", "A high, arcing shot over opponents standing at the kitchen line.", "how-to-lob-in-pickleball.html"),
            ("Overhead (smash)", "A hard shot hit from above your head, usually to put away a high ball or a short lob.", "how-to-smash-in-pickleball.html"),
            ("Speedup", "A sudden attack during a slow dink exchange.", ""),
            ("Roll shot", "A low topspin shot that dips after it crosses the net.", ""),
            ("Punch volley", "A short, firm volley with almost no backswing.", ""),
            ("Body bag", "A shot aimed straight at an opponent's body to jam them. It's legal.", ""),
            ("Tweener", "A shot hit between the legs, usually a desperation play when chasing a lob.", ""),
            ("Falafel", "A weak, dead shot with almost no pace, often from an off-center hit.", ""),
        ]),
        ("Named shots", [
            ("Erne", "A volley hit near the net post after stepping or jumping outside the sideline, so you aren't in the kitchen.", "pickleball-erne.html"),
            ("Bert", "A variation of the erne. Bounce describes it as an erne hit on your partner's side of the court. Pickleball.com describes it as a variation hit from outside the sideline. Either way, it's riskier than an erne.", "pickleball-erne.html"),
            ("ATP (around the post)", "A shot hit around the outside of the net post instead of over the net. Because it doesn't cross the net, it has no height limit.", ""),
            ("Nasty Nelson", "A serve that hits the receiver's partner. Bounce notes it's legal under the rules, if irritating.", ""),
            ("Chainsaw serve", "A spin serve that used an exaggerated spinning motion on the ball before contact. It's now banned.", "how-to-serve-in-pickleball.html"),
        ]),
        ("Doubles and player terms", [
            ("Stacking", "A positioning strategy that keeps each player on their preferred side, whatever the score rotation says.", "pickleball-stacking.html"),
            ("Poaching", "Crossing into your partner's half to intercept a ball.", "pickleball-doubles-strategy.html"),
            ("Shake-n-Bake", "A two-player play: one partner drives the third shot and the other crashes forward to finish.", ""),
            ("Split step", "A small hop that lands you balanced just as your opponent hits.", "pickleball-split-step.html"),
            ("Firefight", "A fast volley exchange at the kitchen line.", ""),
            ("Banger", "A player who relies on hard drives and smashes instead of a soft, patient game.", ""),
            ("Dinker", "A player who wins with soft, patient kitchen play.", ""),
            ("Skinny singles", "Singles played on half the court width, often as a drill.", "pickleball-drills.html"),
        ]),
        ("Slang for the score", [
            ("Pickled", "Losing a game 11-0 without scoring a point.", ""),
            ("Pickle", "Slang for a shutout, winning a game 11-0.", ""),
            ("Golden pickle", "An 11-0 win. Bounce uses it for an 11-0 win where the first server never loses serve. Pickleball.com uses it for any 11-0 win.", ""),
            ("Pickler", "A pickleball player.", ""),
        ]),
    ]
    tm_n = sum(len(items) for _g, items in TM_GROUPS)
    def tm_row(t, m, g):
        more_link = f' <a href="{g}">More →</a>' if g else ""
        return f'<tr><th scope="row" id="{slug_id(t)}">{e(t)}</th><td data-label="Meaning">{e(m)}{more_link}</td></tr>'
    def slug_id(t):
        return "t-" + "".join(ch if ch.isalnum() else "-" for ch in t.lower()).strip("-").replace("--", "-")
    tm_jump = " · ".join(f'<a href="#g-{i}">{e(g)}</a>' for i, (g, _items) in enumerate(TM_GROUPS, 1))
    tm_tables = "".join(
        f'<h2 id="g-{i}">{e(g)}</h2><div class="tbl"><table><thead><tr><th>Term</th><th>Meaning</th></tr></thead><tbody>'
        + "".join(tm_row(t, m, gd) for t, m, gd in sorted(items, key=lambda x: x[0].lower())) + '</tbody></table></div>'
        for i, (g, items) in enumerate(TM_GROUPS, 1))
    tm_faq = [
        ("What does kitchen mean in pickleball?",
         "The kitchen is the informal name for the non-volley zone, the 7-foot area on each side of the net. You can stand in it, but you can't hit a volley while you're touching it."),
        ("What is the difference between an erne and a Bert?",
         "Both are volleys hit from outside the court near the net post. An erne is hit on your own side. Bounce describes a Bert as the same move on your partner's side of the court, which leaves your own side open, so it's riskier."),
        ("What does it mean to get pickled?",
         "Getting pickled means losing a game 11-0 without scoring a point. Some players use golden pickle for an 11-0 win where the first server never loses serve, while Pickleball.com uses it for any 11-0 win."),
        ("What is ATP in pickleball?",
         "ATP means around the post. It's a shot hit around the outside of the net post instead of over the net, usually when a wide ball pulls you off the court. It doesn't have to clear the net height."),
        ("What is a falafel in pickleball?",
         "A falafel is a weak, dead shot with almost no pace, usually from poor or off-center contact."),
        ("What does side out mean in pickleball?",
         "Side out is when the serve passes to the other team. In traditional scoring, only the serving team can win points, so a side out stops the other team's run."),
    ]
    tm_faq_html, tm_faq_ld = faq(tm_faq)
    terms = f'''<h1>Pickleball terms: a glossary of slang, shots and rules</h1>
<p class="meta">{tm_n} terms, with definitions based on <a href="{TM_PBC}" target="_blank" rel="noopener">Pickleball.com's A to Z glossary</a> and <a href="{TM_BOUNCE}" target="_blank" rel="noopener">Bounce's pickleball slang guide</a>, read {tm_checked}. Rule terms link to our guides, which follow the USA Pickleball rulebook.</p>
<h2>The terms to learn first</h2>
<ul>
<li><b>Kitchen (NVZ):</b> the 7-foot zone by the net where you can't volley.</li>
<li><b>Dink:</b> a soft shot into the kitchen.</li>
<li><b>Side out:</b> the serve passes to the other team.</li>
<li><b>Two-bounce rule:</b> the serve and the return must each bounce before anyone volleys.</li>
<li><b>Third shot drop:</b> the soft shot that lets the serving team get to the net.</li>
</ul>
<p>Jump to: {tm_jump}</p>
{tm_tables}
<h2>Keep learning</h2>
<p>New to the game? Start with <a href="pickleball-rules-for-beginners.html">pickleball rules for beginners</a> and <a href="how-to-keep-score-in-pickleball.html">how to keep score</a>, then see where you fit on the <a href="pickleball-skill-levels.html">pickleball skill levels</a> chart.</p>
{money_links()}
{tm_faq_html}
{sources([("Pickleball.com: Pickleball glossary, complete A to Z guide to pickleball terms", TM_PBC, f"court, rule, shot and slang definitions, read {tm_checked}"),
          ("Bounce: 45 pickleball slang terms explained (June 20, 2026)", TM_BOUNCE, f"slang, named shots, doubles terms, Bert and golden pickle wording, read {tm_checked}")])}
{more("guides/pickleball-terms.html")}'''
    page("guides/pickleball-terms.html", "Pickleball Terms: Glossary of Slang, Shots and Rules (A to Z)", terms,
         "Pickleball terms explained: kitchen, NVZ, dink, erne, Bert, ATP, stacking, third shot drop, falafel, pickled and more, with links to full guides.",
         fresh={"checked": TM_CHECKED, "groups": TM_GROUPS, "faq": tm_faq},
         schema=[tm_faq_ld, {"@type": "DefinedTermSet", "name": "Pickleball terms", "hasDefinedTerm": [
             {"@type": "DefinedTerm", "name": t, "description": m} for _g, items in TM_GROUPS for t, m, _l in items]}])

    # ----- Singles pickleball strategy (Dec 17, 2026) -----
    # Growth-approved target "singles pickleball strategy" (approved 2026-12-17). Strategy principles and scoring follow
    # Pickleball.com's singles guide (last updated Nov 17, 2026); serve, return, recovery and passing-shot detail follows
    # Mint Sport's singles guide (Oct 30, 2026). Both read on SG_CHECKED. Selkirk's singles weight line is the one quoted
    # on our lightweight list. No paddle picks, prices or stats of our own.
    SG_CHECKED = "2026-12-17"
    sg_checked = _dt.date.fromisoformat(SG_CHECKED).strftime("%B %-d, %Y")
    SG_PBC = "https://pickleball.com/docs/en/article/pickleball-singles-strategy-how-to-win-playing-alone"
    SG_MINT = "https://mintsport.com/blogs/mintsport/pickleball-singles-strategy"
    SG_VS = [
        ("Court to cover", "The whole 20-foot width, alone", "Half the court, shared with a partner"),
        ("Where you serve from", "Right side when your score is even, left when it's odd", "Set by the score and server rotation"),
        ("Score call", "Two numbers: your score, then your opponent's", "Three numbers, including server 1 or 2"),
        ("Kitchen line", "Come in when you have an advantage", "Both players work to get there and stay"),
        ("Main weapon", "Deep, consistent serves, returns and groundstrokes", "Dinks, resets and patience at the net"),
        ("Fitness", "A much bigger factor", "Work is shared with a partner"),
    ]
    sg_vs = "".join(f'<tr><th scope="row">{e(a)}</th><td data-label="Singles">{e(b)}</td><td data-label="Doubles">{e(c)}</td></tr>' for a, b, c in SG_VS)
    sg_faq = [
        ("Should I rush the net in singles pickleball?",
         "No. Pickleball.com says holding the kitchen line by default works in doubles because your partner covers the rest of the court, but in singles it leaves too much open space behind you. Come forward when you have a clear advantage, like a short ball or an opponent out of position."),
        ("Which side do I serve from in singles pickleball?",
         "From the right side when your score is even, including zero, and from the left side when it's odd. There is no second server, so the score is called with two numbers: yours, then your opponent's."),
        ("What is the most important shot in singles pickleball?",
         "Pickleball.com calls a deep, consistent serve and return arguably the most valuable shots in singles, because they set up the rest of the point. Consistency pays off more than power there."),
        ("Where should I stand in singles pickleball?",
         "Recover toward the center after every shot, usually near the baseline. Pickleball.com says that keeps you the same distance from your opponent's possible targets. Mint Sport adds that the best spot shifts slightly toward the side you just hit to."),
        ("How do I beat someone who comes to the net in singles?",
         "Mint Sport suggests low passing shots down the line or at their feet, and a well-placed lob if they crowd the net. Make them cover both sidelines on their own."),
        ("Does the two-bounce rule apply in singles?",
         "Yes. The serve must bounce before the receiver plays it, and the return must bounce before the server plays it, the same as in doubles."),
    ]
    sg_faq_html, sg_faq_ld = faq(sg_faq)
    singles = f'''<h1>Singles pickleball strategy: positioning, deep serves and passing shots</h1>
<p class="meta">Based on <a href="{SG_PBC}" target="_blank" rel="noopener">Pickleball.com's singles strategy guide</a> and <a href="{SG_MINT}" target="_blank" rel="noopener">Mint Sport's singles guide</a>, read {sg_checked}. Singles scoring follows the USA Pickleball rules.</p>
<h2>The short answer</h2>
<ul>
<li><b>Serve and return deep,</b> ideally to your opponent's backhand.</li>
<li><b>Recover to the center</b> after every shot.</li>
<li><b>Move your opponent side to side</b> with the full width of the court.</li>
<li><b>Come to the net only with an advantage,</b> not by default like in doubles.</li>
<li><b>Play the percentages.</b> Consistency wins more singles points than going for winners.</li>
</ul>
<h2>How singles differs from doubles</h2>
<p>In doubles, the main plan is to get both players to the kitchen line and win with dinks and patience (see our <a href="pickleball-doubles-strategy.html">doubles strategy</a> guide). <a href="{SG_PBC}" target="_blank" rel="noopener">Pickleball.com</a> says the much wider area you cover alone in singles changes that: camping at the kitchen line leaves too much court open behind you, so singles is built on consistent baseline play, smart positioning and picking your moments to attack.</p>
<div class="tbl"><table><thead><tr><th></th><th>Singles</th><th>Doubles</th></tr></thead><tbody>{sg_vs}</tbody></table></div>
<p>The court is the same 20 by 44 feet for both (see <a href="pickleball-court-dimensions.html">court dimensions</a>), and the <a href="pickleball-kitchen-rules.html">kitchen rules</a> and two-bounce rule still apply.</p>
<h2>Serving and scoring in singles</h2>
<p>You serve from the right side when your score is even and from the left when it's odd. Zero counts as even. With no second server, the score is two numbers, yours first, and when you lose a rally on your serve, the serve goes to your opponent. Full details: <a href="how-to-keep-score-in-pickleball.html">how to keep score in pickleball</a>.</p>
<h2>Serve deep, return deeper</h2>
<p>Pickleball.com says deep, high-percentage serves and returns, often to the backhand corner, work better in singles than power or trick shots, because there's no partner to bail you out. Mint Sport explains why depth matters even more than in doubles: a short return gives your opponent the whole open court to hit into. A deep serve keeps the receiver behind the baseline and buys you time for the third shot. After you return, move back toward the center of the baseline instead of staying where you hit. See <a href="how-to-serve-in-pickleball.html">how to serve</a> and the <a href="pickleball-return-of-serve.html">return of serve</a>.</p>
<h2>Hold the center</h2>
<p>Recover to a central spot after every shot, near the baseline or, when the point allows, the kitchen line. Pickleball.com says this keeps you the same distance from all of your opponent's likely targets. Mint Sport adds two details: <a href="pickleball-split-step.html">split step</a> as your opponent hits, and shade a little toward the side you just hit to, because that's where their best angle goes.</p>
<h2>Move your opponent side to side</h2>
<p>You have one opponent to beat, so make them run. Alternate deep crosscourt shots with shots down the line, and look for the open court when they're pulled wide. Mint Sport also points out that a ball hit behind a player who is running back to the center can win the point, because they have to stop and change direction. Placement matters more than pace.</p>
<h2>When to come to the net</h2>
<p>Pickleball.com says to advance to the kitchen line only with a clear advantage, like a short ball you can attack or an opponent out of position. Mint Sport suggests approaching behind a deep shot to a corner. Once you're there, stay central with your paddle up and expect a passing shot or a lob, because you're covering both sidelines yourself.</p>
<h2>Passing shots, lobs and drops</h2>
<ul>
<li><b>When your opponent comes in:</b> hit low passing shots down the line or at their feet. If they crowd the net, a well-placed <a href="how-to-lob-in-pickleball.html">lob</a> pushes them back (Mint Sport).</li>
<li><b>The third shot:</b> a soft <a href="third-shot-drop.html">third shot drop</a> can still help, and a deep drive that draws a short reply gives you a ball to attack. Use both selectively.</li>
<li><b>Under pressure:</b> go crosscourt. Mint Sport notes the diagonal is the longest shot on the court, so you have more room for error. Save down-the-line shots for when you're balanced.</li>
</ul>
<h2>Fitness and practice</h2>
<p>Pickleball.com says singles puts a much bigger premium on conditioning than doubles, so expect an adjustment if you're switching over. It suggests practicing deep serves, returns and groundstroke consistency against a wall or with a ball machine. With a partner, try <a href="pickleball-drills.html">Skinny Singles</a> and other drills, and warm up properly first with our <a href="pickleball-warmup.html">pickleball warm-up routine</a>.</p>
<p>Gear: Selkirk says many players pick a lightweight paddle for doubles and a midweight paddle for singles. That's the maker's guidance, not a rule. Compare weights on our <a href="../best-lightweight-paddles.html">lightweight list</a> and in <a href="paddle-weight-and-core.html">paddle weight and core</a>. For a coach's take, Ryan Morneau's <a href="../creators/ryan-morneau.html">Pickleball Breakdowns</a> has a video on <a href="https://www.youtube.com/watch?v={VIDEOS[0][0]}" target="_blank" rel="noopener">the most important singles shots</a>.</p>
{money_links()}
{sg_faq_html}
{sources([("Pickleball.com: Pickleball singles strategy, how to win one-on-one (last updated November 17, 2026)", SG_PBC, f"singles vs doubles, recover to center, deep serve and return, net timing, percentages, fitness, scoring, practice, read {sg_checked}"),
          ("Mint Sport: Pickleball singles strategy, serve deep, hold the center (October 30, 2026)", SG_MINT, f"short returns, recovery spot, behind-the-runner shots, approach, passing shots, crosscourt margin, read {sg_checked}")])}
{more("guides/singles-pickleball-strategy.html")}'''
    page("guides/singles-pickleball-strategy.html", "Singles Pickleball Strategy: Positioning, Serves and Passing Shots", singles,
         "Singles pickleball strategy: serve and return deep, recover to the center, move your opponent, pick your moments at the net, and how singles scoring works.",
         fresh={"checked": SG_CHECKED, "vs": SG_VS, "faq": sg_faq},
         schema=[sg_faq_ld])

    # ----- How to stop popping up the ball in pickleball (Dec 18, 2026) -----
    # Grok Bot Dec 18 morning keyword "how to stop popping up pickleball" / "pickleball pop up drill".
    # Four dink causes, two dink drills, no-paddle footwork drill and pop-up recovery follow Pickleball.com's
    # Nov 17, 2026 guide (PPA Tour pro Ava Ignatowich); wrist lock, shoulder swing and wide backhand crossover
    # follow USA Pickleball (Aug 1, 2024); mid-court reset habits follow The Dink's Jul 4, 2026 breakdown
    # (Coach Austin Hardy). All three read on PU_CHECKED. No invented prices, codes or stats.
    PU_CHECKED = "2026-12-18"
    pu_checked = _dt.date.fromisoformat(PU_CHECKED).strftime("%B %-d, %Y")
    PU_PBC = "https://pickleball.com/learn/how-to-stop-popping-up-your-dinks-in-pickleball-tips-drills-and-defensive-strategies"
    PU_USAP = "https://usapickleball.org/blog/tips-on-how-to-not-pop-up-your-dinks/"
    PU_DINK = "https://www.thedinkpickleball.com/3-pickleball-reset-fixes-that-stop-the-pop-up/"
    PU_FIXES = [
        ("Open paddle face", "Scooping underneath with the face tilted up", "Keep a neutral paddle face at contact (Pickleball.com)"),
        ("Late contact", "Letting the ball get beside or behind your body", "Move your feet behind the ball and meet it out in front (Pickleball.com)"),
        ("Oversized swing", "Long backswing or follow-through at the kitchen", "Shorten to a compact, controlled push (Pickleball.com)"),
        ("Wrist flick", "Snapping a small, fast muscle through the shot", "Lock the wrist and lift smoothly from the shoulder (USA Pickleball)"),
        ("Tight grip on resets", "Squeezing the handle when blocking a fast ball", "Loosen grip pressure and bend your knees to absorb pace (The Dink)"),
    ]
    pu_fixes = "".join(f'<tr><th scope="row">{e(a)}</th><td data-label="What happens">{e(b)}</td><td data-label="Fix">{e(c)}</td></tr>' for a, b, c in PU_FIXES)
    pu_faq = [
        ("Why do I keep popping up the ball in pickleball?",
         "Pickleball.com (citing PPA Tour pro Ava Ignatowich) names four main causes at the kitchen line: an open paddle face, late contact behind your body, an oversized swing and too much wrist. Poor footwork often drives all four, because failing to get behind the ball forces you to reach and scoop. On mid-court resets, The Dink notes that a tight grip also floats fast balls back up."),
        ("How do you fix a popped-up dink?",
         "Move your feet early so you contact the ball out in front of your body, keep the paddle face neutral instead of tilted toward the sky, shorten your swing, and lock your wrist so the motion comes smoothly from your shoulder (Pickleball.com, USA Pickleball)."),
        ("What is the best pickleball pop-up drill?",
         "Pickleball.com recommends two partner drills from Ava Ignatowich: the Dink Freeze Check (pause after every dink to verify your paddle is out in front, your swing is compact and your face is neutral) and the No-Out-of-the-Air Dink Game (both players start at 11; volleying a dink costs a point, letting it bounce and winning the rally gains a point, first to zero loses)."),
        ("Should you use your wrist when dinking in pickleball?",
         "No. USA Pickleball explains that the wrist is a small muscle that accelerates quickly, which is one of the most common reasons dinks pop up. Keep your wrist still and drive a compact, smooth motion from your shoulder."),
        ("What should you do right after you pop up a pickleball?",
         "Take a quick step back and split step to buy reaction time, get low with a wide base, and drop your paddle lower near your knees or feet so you can absorb the downward attack and reset the ball into the kitchen (Pickleball.com)."),
        ("Can a different paddle stop me from popping up the ball?",
         "Technique and footwork fix pop-ups first. Gear is secondary, though a thicker 16mm control-oriented core generally absorbs pace more softly than a thinner 14mm core if your resets are flying long."),
    ]
    pu_faq_html, pu_faq_ld = faq(pu_faq)
    pop_up = f'''<h1>How to stop popping up the ball in pickleball</h1>
<p class="meta">Fixes for dinks, resets and footwork, plus four drills and what to do after a pop-up. Checked {pu_checked}. Sources: <a href="{PU_PBC}" target="_blank" rel="noopener">Pickleball.com</a>, <a href="{PU_USAP}" target="_blank" rel="noopener">USA Pickleball</a> and <a href="{PU_DINK}" target="_blank" rel="noopener">The Dink</a>.</p>
<p>Popping the ball up above net height hands your opponents an easy attack and puts you on defense right away. The good news is that pop-ups come from a short list of fixable mechanics — and most of them start with your feet, not your hands.</p>
<div class="tbl"><table><thead><tr><th>Cause</th><th>What happens</th><th>Fix</th></tr></thead><tbody>{pu_fixes}</tbody></table></div>
<h2>Four reasons you pop up dinks at the kitchen line</h2>
<p>In <a href="{PU_PBC}" target="_blank" rel="noopener">Pickleball.com's dinking guide</a> (November 17, 2026), PPA Tour pro Ava Ignatowich points to four habits behind most kitchen-line pop-ups:</p>
<ul>
<li><b>Paddle face too open.</b> An upward-facing paddle sends the ball upward. Aim for a neutral paddle face at contact instead of scooping underneath the ball.</li>
<li><b>Contacting the ball too late.</b> Letting the ball get beside or behind you forces an upward lift just to clear the net. Move your feet to get behind the ball and make contact out in front of your body.</li>
<li><b>Swing too big.</b> Long swings leave too much room for inconsistent angles in a short space. Keep the kitchen-line motion compact and controlled.</li>
<li><b>Too much wrist.</b> <a href="{PU_USAP}" target="_blank" rel="noopener">USA Pickleball</a> explains that the wrist is a small muscle that accelerates very quickly — and players overuse it most when stretching wide or hitting behind their body. Lock the wrist still and push smoothly from the shoulder instead.</li>
</ul>
<p>For the full stroke and kitchen-line basics, see our <a href="how-to-dink.html">how to dink</a> guide.</p>
<h2>Footwork: the hidden cause of pop-ups</h2>
<p>Ignatowich calls poor footwork the underlying cause of most pop-ups: when you do not move behind the ball, you make late contact, open the face and flick your wrist to save it. Stay on your toes at the line so you can keep your shoulder swing compact (USA Pickleball).</p>
<p>USA Pickleball also flags one common footwork myth: while you normally shuffle at the kitchen, a <b>crossover step</b> (moving your dominant foot over your non-dominant foot) helps on very wide backhand dinks you cannot reach with a shuffle. Never cross over on the forehand side, because it pulls your dominant shoulder back instead of giving you reach.</p>
<h2>Why mid-court resets and blocks pop up</h2>
<p>Pop-ups do not happen only on dinks. In the transition zone, fast balls often float up when players tense up. In <a href="{PU_DINK}" target="_blank" rel="noopener">The Dink's reset breakdown</a> (July 4, 2026), Coach Austin Hardy points to three habits that keep resets low:</p>
<ul>
<li><b>Loosen your grip pressure.</b> A firm, tense grip rebounds pace back up into an easy putaway; a relaxed hand absorbs speed so the ball dies in the kitchen.</li>
<li><b>Get low before the ball arrives.</b> Bend your knees early on mid-court balls instead of standing tall and reaching down with just the paddle.</li>
<li><b>Assume the ball is coming hard.</b> Being ready to reset first is easier than expecting a soft ball and panicking when a drive comes at you.</li>
</ul>
<p>See our full <a href="pickleball-reset.html">pickleball reset shot</a> and <a href="third-shot-drop.html">third shot drop</a> guides for transition-zone mechanics.</p>
<h2>Four drills to stop popping up the ball</h2>
<ul>
<li><b>Dink Freeze Check (Pickleball.com).</b> Dink with a partner and briefly freeze your paddle after every shot to check three things: is the paddle out in front of your body, was the swing compact, and is the paddle face neutral after contact? Start slow, then add movement and direction changes.</li>
<li><b>The No-Out-of-the-Air Dink Game (Pickleball.com).</b> Both players start with 11 points. Taking your opponent's dink out of the air costs you a point; letting the ball bounce and winning the rally gains a point. First player to reach zero loses. It trains patience and keeps dinks low.</li>
<li><b>No-Paddle Footwork Catch (Pickleball.com).</b> Stand at the kitchen line without a paddle, <a href="pickleball-split-step.html">split step</a>, and have a partner toss balls to different spots. Move your feet to get behind every ball and catch it out in front of your body.</li>
<li><b>Soft-Hands Reset Feed.</b> Pair the dink drills above with the transition-zone feet-feed drill in our <a href="pickleball-reset.html">reset guide</a> and the kitchen games in <a href="pickleball-drills.html">pickleball drills</a>.</li>
</ul>
<h2>How to defend right after you pop one up</h2>
<p>Even pros pop balls up. Pickleball.com's recovery sequence gives you the best chance to stay in the rally:</p>
<ol>
<li><b>Step back and split step</b> the instant you see the ball float, buying extra space and reaction time before your opponent swings.</li>
<li><b>Get low with a wide base</b> and drop your paddle lower than usual — near your knees or feet rather than at chest height — because the attack is coming downward.</li>
<li><b>Absorb and reset</b> the smash softly back into the kitchen to neutralize the point.</li>
</ol>
<h2>Does your paddle matter?</h2>
<p>Fix your feet, contact point and grip pressure before blaming gear. That said, if your soft shots still jump off the face, a thicker 16mm control-oriented core typically absorbs pace more predictably than a thinner 14mm build. Compare builds in <a href="14mm-vs-16mm-pickleball-paddles.html">14mm vs 16mm paddles</a>, <a href="paddle-weight-and-core.html">paddle weight and core</a> and our <a href="../best-paddles-for-control.html">best control paddles</a> list.</p>
{money_links()}
{pu_faq_html}
{sources([("Pickleball.com: How to stop popping up your dinks in pickleball (November 17, 2026)", PU_PBC, f"Ava Ignatowich's four causes, Dink Freeze Check, No-Out-of-the-Air Dink Game, no-paddle footwork drill, step-back pop-up defense, read {pu_checked}"),
          ("USA Pickleball: Tips on how to not pop up your dinks (August 1, 2024)", PU_USAP, f"locking the wrist, shoulder swing, staying on your toes, wide backhand crossover step, read {pu_checked}"),
          ("The Dink: 3 pickleball reset fixes that stop the pop-up (July 4, 2026)", PU_DINK, f"Austin Hardy's loose grip pressure, bending knees early, expecting pace on resets, read {pu_checked}")])}
{more("guides/how-to-stop-popping-up-pickleball.html")}'''
    page("guides/how-to-stop-popping-up-pickleball.html", "How to Stop Popping Up the Ball in Pickleball: Fixes and Drills", pop_up,
         "How to stop popping up the ball in pickleball: fix open paddle faces, late contact, big swings, wrist flicks and tight grips, plus 4 drills and pop-up defense.",
         fresh={"checked": PU_CHECKED, "fixes": PU_FIXES, "faq": pu_faq},
         schema=[pu_faq_ld])

    # ----- Pickleball round robin charts and generator (Dec 22, 2026) -----
    round_robin.make_page(page, e, faq, sources, money_links, more)

    # ----- Pickleball etiquette (Dec 23, 2026) -----
    etiquette_page.make_page(page, e, faq, sources, money_links, more)

    # ----- Pickleball injuries (Dec 24, 2026) -----
    injuries_page.make_page(page, e, faq, sources, money_links, more)
    # ----- Paddle tuning and lead tape (Dec 25, 2026) -----
    paddle_tuning_page.make_page(page, e, faq, sources, money_links, more)
    # ----- Lob serve (Dec 28, 2026) -----
    lob_serve_page.make_page(page, e, faq, sources, money_links, more)
    # ----- How to beat a banger (Dec 30, 2026) -----
    beat_banger_page.make_page(page, e, faq, sources, money_links, more)
    # ----- Transition zone (Dec 29, 2026) -----
    transition_zone_page.make_page(page, e, faq, sources, money_links, more)

    # ----- Pickleball speed up (Dec 29, 2026) -----
    speed_up_page.make_page(page, e, faq, sources, money_links, more)

    # ----- Pickleball footwork (Dec 31, 2026) -----
    footwork_page.make_page(page, e, faq, sources, money_links, more)

    # ----- Pickleball in the wind (Dec 31, 2026) -----
    wind_page.make_page(page, e, faq, sources, money_links, more)

    # ----- Mixed doubles strategy (Dec 31, 2026) -----
    mixed_doubles_page.make_page(page, e, faq, sources, money_links, more)

    # ----- How to get better at pickleball (Dec 31, 2026) -----
    get_better_page.make_page(page, e, faq, sources, money_links, more)

    # ----- Pickleball topspin (Dec 31, 2026) -----
    topspin_page.make_page(page, e, faq, sources, money_links, more)

    # ----- Pickleball forehand (Dec 31, 2026) -----
    forehand_page.make_page(page, e, faq, sources, money_links, more)

    # ----- Pickleball backhand (Dec 31, 2026) -----
    backhand_page.make_page(page, e, faq, sources, money_links, more)

    # ----- How to improve your DUPR rating (Dec 24, 2026) -----
    dupr_improve_page.make_page(page, e, faq, sources, money_links, more)

    # ----- Beginner pickleball mistakes (Dec 24, 2026) -----
    beginner_mistakes_page.make_page(page, e, faq, sources, money_links, more)

    # ----- How to watch pro pickleball (Oct 29, 2026) -----
    # Every fact below was read on the linked official page on WT_CHECKED. Broadcast windows move; no invented times.
    WT_CHECKED = "2026-10-29"
    WT_CHECKED = "2026-11-17"  # Daytona refresh; leave the Oct 29 assignment above for patch context
    wt_checked = _dt.date.fromisoformat(WT_CHECKED).strftime("%B %-d, %Y")
    WT_PPA = "https://www.ppatour.com/watch/"
    WT_PPA_TV = "https://www.ppatour.com/watch/tv/"
    WT_PPA_EV = "https://www.ppatour.com/events/2026/proton-daytona-beach-open/"
    WT_PBTV = "https://pickleballtv.com/"
    WT_PLANS = "https://stream.pickleballtv.com/plans"
    WT_IOS = "https://apps.apple.com/us/app/pickleballtv/id6739588861"
    WT_PLAY = "https://play.google.com/store/apps/details?id=com.apppickleballtv"
    WT_YT_SC = "https://www.youtube.com/@PPAStreamedCourts"
    WT_YT_PPA = "https://www.youtube.com/@PPAtour"
    WT_UP_PRO = "https://worlds.unitedpickleball.com/ppa-tour"
    WT_MLP = "https://majorleaguepickleball.co/news/houston-hammers-to-join-major-league-pickleball-as-21st-team-for-2027-season/"
    WT_CBS = "https://pickleball.com/news/carvana-masters-broadcast-schedule-features-national-coverage-on-championship-sunday"
    WT_APP_CAL = "https://www.theapp.global/news/2026-app-tour-evolution-bigger-impact-more-scale-enhanced-pro-player-platform"
    WT_APP_DET = "https://www.theapp.global/news/detroit-preview-2026"
    WT_APP_OP = "https://www.theapp.global/news/sunday-broadcast-overland-park-2026"
    WT_UN_LIVE = "https://usapickleballnationals.com/livestream/"
    WT_NC_MLP = "https://majorleaguepickleball.co/news/match-schedule-for-mlp-nations-cup-released/"
    WT_NC_UP = "https://worlds.unitedpickleball.com/nations-cup"
    # Dec 2, 2026 refresh: APP Tour Championships (Dec 3-6) and MLP Asia Finals (Dec 11-12). Every fact read on the
    # linked official page on WT_DEC_CHECKED. APP watch rows sit in data-start attributes with no data-tz, which the APP's
    # own watch script reads as America/New_York (ET); Pickleballer's how-to-watch story also lists them as Eastern.
    # CT = ET minus one hour; MYT (Kuala Lumpur) = UTC+8, so 6 p.m. MYT = 5 a.m. ET = 4 a.m. CT (arithmetic only).
    WT_DEC_CHECKED = "2026-12-02"
    wt_dec_checked = _dt.date.fromisoformat(WT_DEC_CHECKED).strftime("%B %-d, %Y")
    WT_APP_EV = "https://theapp.global/tour-schedule/2026-app-tour-championships"
    WT_APP_AC = "https://theapp.global/tour-schedule/2026-app-atlantic-cup"
    WT_APP_ROS = "https://www.theapp.global/news/2026-atlantic-cup-rosters-announced"
    WT_APP_WAZ = "https://www.theapp.global/news/crowning-moments-ammar-wazir"
    WT_APP_X = "https://x.com/OfficialAPPTour/status/2127900858998300724"
    WT_APP_YT = "https://www.youtube.com/@TheAPPTour/streams"
    WT_AC_YT = "https://www.youtube.com/watch?v=KBL0fMyg5vg"
    WT_APP_PB = "https://pickleballer.world/stories/app-tour-championships-fort-lauderdale-how-to-watch/"
    WT_MA_BR = "https://mlp-asia.com/mlp-asia-finals-bracket-revealed/"
    WT_MA_TV = "https://mlp-asia.com/broadcast/"
    WT_MA_YT = "https://www.youtube.com/@PPAxMLPasia/streams"
    # Dec 11, 2026 refresh: PPA Veolia Malibu Showcase (Dec 14-20, Pepperdine University). Every fact read on the linked
    # official page on WT_MAL_CHECKED. Windows are the PPA's ET listings; CT = ET minus one hour (arithmetic only).
    # The event page lists Tennis Channel Thu-Sun; the PPA TV schedule page, read the same day, lists only Thu and Sat.
    WT_MAL_CHECKED = "2026-12-11"
    wt_mal_checked = _dt.date.fromisoformat(WT_MAL_CHECKED).strftime("%B %-d, %Y")
    WT_MAL_EV = "https://www.ppatour.com/events/2026/veolia-malibu-showcase/"
    WT_MAL_STORY = "https://www.ppatour.com/veolia-malibu-showcase-storylines/"
    # Dec 24, 2026 refresh: Carvana Pickleball Masters 2027 (Jan 11-17, Rancho Mirage) and Ares Pickleball Slam 5 (March 1, 2027 on ESPN).
    # Every fact read on the linked official pages on WT_2027_CHECKED. No invented broadcast windows.
    WT_2027_CHECKED = "2026-12-24"
    wt_2027_checked = _dt.date.fromisoformat(WT_2027_CHECKED).strftime("%B %-d, %Y")
    WT_MASTERS_EV = "https://www.ppatour.com/events/2027/carvana-pickleball-masters/"
    WT_SLAM5 = "https://thepickleballslam.com/"
    WT_MASTERS_DAYS = [
        ("Mon, Jan. 11", "Amateur and junior brackets", "Gates 8:00 a.m. PT", "9:00 a.m. PT (noon ET / 11:00 a.m. CT)"),
        ("Tue, Jan. 12", "Senior Open + pro qualifying", "Gates 8:00 a.m. PT", "9:00 a.m. PT (noon ET / 11:00 a.m. CT)"),
        ("Wed, Jan. 13", "Pro round of 32", "Gates 9:00 a.m. PT", "10:00 a.m. PT (1:00 p.m. ET / noon CT)"),
        ("Thu, Jan. 14", "Pro round of 16", "Gates 9:00 a.m. PT", "10:00 a.m. PT (1:00 p.m. ET / noon CT)"),
        ("Fri, Jan. 15", "Pro quarterfinals", "Gates 9:00 a.m. PT", "10:00 a.m. PT (1:00 p.m. ET / noon CT)"),
        ("Sat, Jan. 16", "Pro semifinals", "Gates 9:00 a.m. PT", "10:00 a.m. PT (1:00 p.m. ET / noon CT)"),
        ("Sun, Jan. 17", "Championship Sunday finals", "Gates 10:00 a.m. PT", "11:00 a.m. PT (2:00 p.m. ET / 1:00 p.m. CT)"),
    ]
    wt_masters_rows = "".join(
        f'<tr><th scope="row">{e(d)}</th><td>{e(r)}</td><td>{e(g)}</td><td>{e(fs)}</td></tr>'
        for d, r, g, fs in WT_MASTERS_DAYS
    )
    WT_MAL_DRAWS = "https://pickleball.com/news/draws-released-for-the-veolia-malibu-showcase"
    WT_MAL = [
        ("Mon Dec 14", "Amateur and junior brackets", "No stream or TV window published", "—"),
        ("Tue Dec 15", "Senior Open and pro qualifying", "No stream or TV window published", "—"),
        ("Wed Dec 16", "Pro round of 32", "No stream or TV window published", "—"),
        ("Thu Dec 17", "Pro round of 16", "PickleballTV", "3–11 p.m. ET (2–10 p.m. CT)"),
        ("Thu Dec 17", "Pro round of 16", "Tennis Channel", "4–11 p.m. ET (3–10 p.m. CT)"),
        ("Fri Dec 18", "Quarterfinals", "PickleballTV", "3–11 p.m. ET (2–10 p.m. CT)"),
        ("Fri Dec 18", "Quarterfinals", "Tennis Channel (event page only)", "4–11 p.m. ET (3–10 p.m. CT)"),
        ("Sat Dec 19", "Semifinals", "PickleballTV", "3–11 p.m. ET (2–10 p.m. CT)"),
        ("Sat Dec 19", "Semifinals", "Tennis Channel", "5–8 p.m. ET (4–7 p.m. CT)"),
        ("Sun Dec 20", "Championship Sunday (finals)", "PickleballTV", "1–6 p.m. ET (noon–5 p.m. CT)"),
        ("Sun Dec 20", "Championship Sunday (finals)", "Tennis Channel (event page only)", "1–6 p.m. ET (noon–5 p.m. CT)"),
    ]
    WT_MAL_SEEDS = [
        ("Men's singles", "1) John Lucian Goins, 2) Connor Garnett, 3) Grayson Goldin, 4) Luc Pham"),
        ("Women's singles", "1) Judit Castillo, 2) Kiora Kunimoto, 3) Isabella Dunlap, 4) Liz Truluck"),
        ("Men's doubles", "1) Will Howells / CJ Klinger, 2) Connor Garnett / Max Freeman, 3) Jaume Martinez Vich / Elliott Schupp, 4) Augie Ge / Caden Nemoff"),
        ("Women's doubles", "1) Alix Truong / Layne Sleeth, 2) Genie Erokhina / Lingwei Kong, 3) Kiora Kunimoto / Xiao Yi Wang-Beckvall, 4) Lauren Stratman / Judit Castillo"),
        ("Mixed doubles", "1) Layne Sleeth / Jaume Martinez Vich, 2) Judit Castillo / Augie Ge, 3) Kiora Kunimoto / CJ Klinger, 4) Isabella Dunlap / Will Howells"),
    ]
    WT_WHO = [
        ("PPA Tour", "PickleballTV streams every round of every event", "Select rounds on Tennis Channel, FS1 and FS2 in the PPA's 2026 schedule. Veolia Malibu Showcase: Tennis Channel Thursday–Sunday, Dec 17–20, per the PPA event page; CBS carried Championship Sunday at the Carvana Masters in January.", WT_MAL_EV),
        ("Major League Pickleball (MLP)", "PickleballTV", "MLP reports 2026 records on CBS (733K viewers, NYC Finals, Aug. 30) and FS1 (146K, Orlando, Aug. 1)", WT_MLP),
        ("APP Tour", "APPTV on YouTube (free, Chex Mix Players Court) and ESPN+ (Championship Court)", "Tour Championships: CBS airs the Atlantic Cup Dec 5; ESPN2 windows Dec 20 and 27", WT_APP_EV),
        ("MLP Asia", "PPA x MLP Asia on YouTube (global), plus regional partners", "Regional partners only: Migu and Youku (China), ViuTVsix (Hong Kong), TBS Sports (Japan), Tonton (Malaysia), True Visions Now (Thailand), FPT Play, SCTV and VTVcab (Vietnam). No US TV listed.", WT_MA_TV),
        ("USA Pickleball Nationals", "VS Sports livestreams and records every match", "None listed", WT_UN_LIVE),
    ]
    # Official APP event-page watch rows (ET), plus the APP's own Atlantic Cup post and CBS listing.
    WT_APP = [
        ("Thu Dec 3", "Event opens at The Fort", "No stream or TV window listed", "—"),
        ("Fri Dec 4", "Mixed doubles · Chex Mix Players Court", "YouTube (APPTV), free", "10 a.m.–4 p.m. ET (9 a.m.–3 p.m. CT)"),
        ("Fri Dec 4", "Atlantic Cup: USA vs. Europe, played live at The Fort", "APPTV YouTube stream scheduled for 6 p.m. ET", "6–7 p.m. ET (5–6 p.m. CT)"),
        ("Sat Dec 5", "Gender doubles · Chex Mix Players Court", "YouTube (APPTV), free", "8 a.m.–1 p.m. ET (7 a.m.–12 p.m. CT)"),
        ("Sat Dec 5", "Gender doubles gold-medal matches · Championship Court", "ESPN+", "2–6 p.m. ET (1–5 p.m. CT)"),
        ("Sat Dec 5", "Atlantic Cup, one-hour broadcast", "CBS", "4:30–5:30 p.m. ET (3:30–4:30 p.m. CT)"),
        ("Sun Dec 6", "Bronze-medal matches · Chex Mix Players Court", "YouTube (APPTV), free", "8 a.m.–12 p.m. ET (7–11 a.m. CT)"),
        ("Sun Dec 6", "Gold-medal matches · Championship Court", "ESPN+", "10 a.m.–4 p.m. ET (9 a.m.–3 p.m. CT)"),
        ("Sun Dec 20", "2026 APP Tour Championships on ESPN2", "ESPN2", "7–9 p.m. ET (6–8 p.m. CT)"),
        ("Sun Dec 27", "2026 APP Tour Championships on ESPN2", "ESPN2", "7–9 p.m. ET (6–8 p.m. CT)"),
    ]
    WT_MLPA = [
        ("Fri Dec 11", "Semifinals: Hong Kong Cannons vs. THE DOTS TOKYO, then Viet Panthers vs. Dragon Warriors", "PPA x MLP Asia YouTube (global); regional partners", "From 6 p.m. Kuala Lumpur time (5 a.m. ET / 4 a.m. CT Friday)"),
        ("Sat Dec 12", "Super Saturday: final and bronze-medal match", "PPA x MLP Asia YouTube (global); regional partners", "Start time not listed yet"),
    ]
    WT_NEXT_ALL = [
        ("2026-12-12", "Dec 11–12", "MLP Asia Finals, Kuala Lumpur, Malaysia", "PPA x MLP Asia YouTube and regional partners", WT_MA_TV),
        ("2026-12-20", "Dec 14–20", "PPA Veolia Malibu Showcase, Pepperdine University, Malibu, CA", "PickleballTV from the round of 16, Thu Dec 17, 3 p.m. ET; Tennis Channel Thu–Sun (Dec 17–20)", WT_MAL_EV),
        ("2026-12-27", "Dec 20 and 27", "APP Tour Championships on ESPN2", "ESPN2, 7–9 p.m. ET (6–8 p.m. CT)", WT_APP_EV),
    ]
    wt_who_rows = "".join(f'<tr><th scope="row">{e(t)}</th><td>{e(s)}</td><td>{e(n)}</td><td><a href="{e(u)}" target="_blank" rel="noopener">source</a></td></tr>' for t, s, n, u in WT_WHO)
    wt_app_rows = "".join(f'<tr><th scope="row">{e(d)}</th><td>{e(w)}</td><td>{e(c)}</td><td>{e(t)}</td></tr>' for d, w, c, t in WT_APP)
    wt_mlpa_rows = "".join(f'<tr><th scope="row">{e(d)}</th><td>{e(w)}</td><td>{e(c)}</td><td>{e(t)}</td></tr>' for d, w, c, t in WT_MLPA)
    wt_mal_rows = "".join(f'<tr><th scope="row">{e(d)}</th><td>{e(w)}</td><td>{e(c)}</td><td>{e(t)}</td></tr>' for d, w, c, t in WT_MAL)
    wt_mal_seed_rows = "".join(f'<li><b>{e(d)}:</b> {e(t)}</li>' for d, t in WT_MAL_SEEDS)
    wt_faq = [
        ("How can I watch the 2027 Carvana Pickleball Masters?",
         "The official PPA event page (read December 24, 2026) says every court streams live on PickleballTV, with marquee rounds on national TV, and that specific broadcast windows for the January 11 to 17, 2027 tournament will be announced closer to the event."),
        ("When and where is the 2027 PPA Masters?",
         "January 11 to 17, 2027, at Mission Hills Country Club in Rancho Mirage, California, per the official PPA Tour event page. Pro main-draw play begins Wednesday, January 13, and Championship Sunday finals have an 11:00 a.m. PT first serve on January 17."),
        ("How can I watch Pickleball Slam 5?",
         "Pickleball Slam 5 airs live on ESPN on Monday, March 1, 2027, at 2:00 p.m. PST (5:00 p.m. EST, 4:00 p.m. CST), from La Quinta Resort and Club in La Quinta, California, per thepickleballslam.com."),
        ("Who is playing in Pickleball Slam 5?",
         "The official Pickleball Slam 5 site lists Team Tiafoe (Frances Tiafoe, Parris Todd and Mardy Fish) against Team Paul (Tommy Paul, Anna Bright and James Blake) in a charity exhibition during Desert Smash."),
        ("How can I watch the PPA Malibu Showcase 2026?",
         "Every court streams on PickleballTV, per the PPA's event page, read December 11, 2026. Broadcast coverage starts Thursday, Dec. 17, with the round of 16: PickleballTV 3–11 p.m. ET Thursday through Saturday and 1–6 p.m. ET on Championship Sunday, Dec. 20. Tennis Channel carries part of each day Thursday through Sunday. CT is one hour earlier."),
        ("Is the Veolia Malibu Showcase on Tennis Channel?",
         "Yes. The PPA event page lists Tennis Channel Thursday, Dec. 17, 4–11 p.m. ET (round of 16); Friday, Dec. 18, 4–11 p.m. ET (quarterfinals); Saturday, Dec. 19, 5–8 p.m. ET (semifinals); and Sunday, Dec. 20, 1–6 p.m. ET (finals). The PPA's TV schedule page, read the same day, lists only the Thursday and Saturday Tennis Channel windows, so check your local listings on Friday and Sunday."),
        ("When and where is the 2026 Veolia Malibu Showcase?",
         "December 14–20, 2026, at Pepperdine University's Ralphs-Straus Tennis Center in Malibu, California. It is a PPA Tour Open worth 500 ranking points per division title, the tour's first visit to Malibu and its final tournament of 2026. Pros play the round of 32 Wednesday, the round of 16 Thursday, quarterfinals Friday, semifinals Saturday and finals Sunday; all finals are best two out of three."),
        ("Who are the top seeds at the Malibu Showcase?",
         "Per the PPA's storylines: John Lucian Goins (men's singles), Judit Castillo (women's singles), Will Howells and CJ Klinger (men's doubles), and Layne Sleeth, who is the No. 1 seed in women's doubles with Alix Truong and in mixed with Jaume Martinez Vich."),
        ("Can I watch the Malibu Showcase on Monday, Tuesday or Wednesday?",
         "The PPA has not published a stream or TV window for December 14–16 (amateur and junior brackets, the Senior Open and pro qualifying, and the pro round of 32). Its broadcast schedule starts with the round of 16 on Thursday, Dec. 17, at 3 p.m. ET on PickleballTV."),
        ("How can I watch the APP Tour Championships 2026?",
         "The APP lists free YouTube (APPTV) streams from the Chex Mix Players Court: mixed doubles Friday, Dec. 4, 10 a.m.–4 p.m. ET; gender doubles Saturday, Dec. 5, 8 a.m.–1 p.m. ET; and bronze-medal matches Sunday, Dec. 6, 8 a.m.–noon ET. Gold-medal matches on the Championship Court are on ESPN+, Saturday 2–6 p.m. ET and Sunday 10 a.m.–4 p.m. ET. CT is one hour earlier."),
        ("When and where are the 2026 APP Tour Championships?",
         "December 3–6, 2026, at The Fort in Fort Lauderdale, Florida, the APP's global headquarters, per the official event page. It is the APP Tour's season-ending event, with US$125,000 in listed prize money."),
        ("Is the APP Atlantic Cup on TV?",
         "Yes. USA plays Europe at The Fort on Friday, Dec. 4, from 6 to 7 p.m. ET, per the APP Tour. CBS airs it from 4:30 to 5:30 p.m. ET (3:30–4:30 p.m. CT) on Saturday, Dec. 5, per the APP. APPTV also has a YouTube stream scheduled for Friday at 6 p.m. ET."),
        ("How does the Atlantic Cup work?",
         "Two teams of six (three women, three men), all mixed doubles. Six eight-minute Sprints with rally scoring come first; each Sprint win is a starting point in a 24-minute Championship Relay with new pairings every four minutes. The team leading when the clock expires wins; if tied, the next rally wins the Cup."),
        ("Is the APP Tour Championships on ESPN2?",
         "Yes, later. The APP event page lists the 2026 APP Tour Championships on ESPN2 on Sunday, Dec. 20 and Sunday, Dec. 27, 7–9 p.m. ET (6–8 p.m. CT). Live gold-medal matches Dec. 5–6 are on ESPN+."),
        ("How can I watch the MLP Asia Finals?",
         "MLP Asia's broadcast page lists the PPA x MLP Asia YouTube channel for all regions, plus regional partners in China, Hong Kong, Japan, Malaysia, Thailand and Vietnam. It says all matches are broadcast live with replays on demand. No US TV channel is listed."),
        ("When are the MLP Asia Finals?",
         "Semifinals are Friday, Dec. 11, at Tomaz Pickleball Club in Kuala Lumpur from 6 p.m. local time (5 a.m. ET, 4 a.m. CT): Hong Kong Cannons vs. THE DOTS TOKYO, then Viet Panthers vs. Dragon Warriors. The final and bronze-medal match are on Super Saturday, Dec. 12; MLP Asia has not listed a start time for that day yet."),
        ("How much prize money is at the MLP Asia Finals?",
         "MLP Asia says the season's US$219,000 prize pool is shared across all six teams, with US$71,175 and MLP Asia 2026 championship rings for the champion."),
        ("Is PickleballTV free?",
         "Partly. PickleballTV's site, read November 17, 2026, bills a free 24/7 channel with no sign-up, also on Prime Video, The Roku Channel, Samsung TV Plus and more. Every court, full replays and DVR features need the paid PickleballTV app."),
        ("How much does the PickleballTV app cost?",
         "The official PickleballTV plans page, plus the App Store and Google Play listings, read November 17, 2026, list full access at $5.99 a month or $59.99 a year, with a 30-day free trial. Listings say the app streams up to six courts live per event, plus replays."),
        ("What channel is pro pickleball on?",
         "Most PPA and MLP pickleball streams on PickleballTV, with select PPA rounds on Tennis Channel, FS1 and FS2 (the Malibu Showcase is on PickleballTV and Tennis Channel); CBS aired the Carvana Masters final and MLP aired on CBS and FS1. The APP Tour uses free YouTube (APPTV), ESPN+, and some ESPN2 and CBS windows. MLP Asia streams on the PPA x MLP Asia YouTube channel."),
    ]
    wt_faq_html, wt_faq_ld = faq(wt_faq)
    import os as _os
    from zoneinfo import ZoneInfo as _ZI
    _bd = _os.environ.get("DTP_BUILD_DATE")
    build_day = _dt.date.fromisoformat(_bd) if _bd else _dt.datetime.now(_ZI("America/Chicago")).date()
    _built = build_day.strftime("%B %-d, %Y")
    _sat, _sun = _dt.date(2026, 11, 7), _dt.date(2026, 11, 8)  # used by the Worlds page below
    _a_start, _a_end = _dt.date(2026, 12, 3), _dt.date(2026, 12, 6)
    _m_start, _m_end = _dt.date(2026, 12, 11), _dt.date(2026, 12, 12)
    _v_start, _v_tv, _v_end = _dt.date(2026, 12, 14), _dt.date(2026, 12, 17), _dt.date(2026, 12, 20)
    _v_days = {
        _dt.date(2026, 12, 14): "amateur and junior brackets; the PPA lists no stream or TV window today",
        _dt.date(2026, 12, 15): "the Senior Open and pro qualifying; the PPA lists no stream or TV window today",
        _dt.date(2026, 12, 16): "the pro round of 32; the PPA lists no stream or TV window today, and broadcast coverage starts Thursday",
        _dt.date(2026, 12, 17): "the pro round of 16 on PickleballTV, 3–11 p.m. ET (2–10 p.m. CT), and Tennis Channel, 4–11 p.m. ET (3–10 p.m. CT)",
        _dt.date(2026, 12, 18): "the quarterfinals on PickleballTV, 3–11 p.m. ET (2–10 p.m. CT), and Tennis Channel, 4–11 p.m. ET (3–10 p.m. CT), per the event page",
        _dt.date(2026, 12, 19): "the semifinals on PickleballTV, 3–11 p.m. ET (2–10 p.m. CT), and Tennis Channel, 5–8 p.m. ET (4–7 p.m. CT)",
        _dt.date(2026, 12, 20): "Championship Sunday on PickleballTV and Tennis Channel, 1–6 p.m. ET (noon–5 p.m. CT); the APP's Tour Championships also air on ESPN2, 7–9 p.m. ET",
    }
    WT_NEXT = [(d, w, c, u) for end, d, w, c, u in WT_NEXT_ALL if build_day <= _dt.date.fromisoformat(end)]
    wt_next_rows = "".join(f'<tr><th scope="row">{e(d)}</th><td>{e(w)}</td><td>{e(c)}</td><td><a href="{e(u)}" target="_blank" rel="noopener">source</a></td></tr>' for d, w, c, u in WT_NEXT)
    _a_days = {
        _dt.date(2026, 12, 3): "the event opens at The Fort; the APP lists no stream or TV window today",
        _dt.date(2026, 12, 4): "mixed doubles free on YouTube (APPTV), 10 a.m.–4 p.m. ET (9 a.m.–3 p.m. CT), then the Atlantic Cup, 6–7 p.m. ET (5–6 p.m. CT)",
        _dt.date(2026, 12, 5): "gender doubles free on YouTube (APPTV), 8 a.m.–1 p.m. ET; gold-medal matches on ESPN+, 2–6 p.m. ET; the Atlantic Cup on CBS, 4:30–5:30 p.m. ET (3:30–4:30 p.m. CT)",
        _dt.date(2026, 12, 6): "bronze-medal matches free on YouTube (APPTV), 8 a.m.–noon ET, and gold-medal matches on ESPN+, 10 a.m.–4 p.m. ET (9 a.m.–3 p.m. CT)",
    }
    if build_day < _a_start:
        wt_lead = (f'<p><b>Page built {_built}.</b> Next up: the <b>2026 APP Tour Championships</b>, December 3–6 at The Fort in Fort Lauderdale, Florida, '
                   f'with the <b>APP Atlantic Cup</b> (USA vs. Europe) on Friday night, December 4. Then the <b>MLP Asia Finals</b>, December 11–12 in Kuala Lumpur. '
                   f'Windows are below in ET and CT. They can move, so confirm on the {ext(WT_APP_EV, "APP event page")} on the day.</p>')
        wt_bucket = "before-app"
    elif build_day <= _a_end:
        wt_lead = (f'<p><b>Page built {_built}.</b> This week is the <b>2026 APP Tour Championships</b> at The Fort in Fort Lauderdale (December 3–6). '
                   f'Today on the APP\'s published schedule: {_a_days[build_day]}. Confirm on the {ext(WT_APP_EV, "APP event page")}.</p>')
        wt_bucket = "during-app"
    elif build_day < _m_start:
        wt_lead = (f'<p><b>Page built {_built}.</b> The 2026 APP Tour Championships ended December 6; the APP lists ESPN2 windows on December 20 and 27. '
                   f'Next up: the <b>MLP Asia Finals</b>, December 11–12 at Tomaz Pickleball Club in Kuala Lumpur, on the PPA x MLP Asia YouTube channel.</p>')
        wt_bucket = "before-mlpa"
    elif build_day <= _m_end:
        wt_lead = (f'<p><b>Page built {_built}.</b> The <b>MLP Asia Finals</b> are on now at Tomaz Pickleball Club in Kuala Lumpur (December 11–12), '
                   f'streaming on the {ext(WT_MA_YT, "PPA x MLP Asia YouTube channel")}. Check the {ext(WT_MA_TV, "MLP Asia broadcast page")} for your region. '
                   f'Next up: the <b>PPA Veolia Malibu Showcase</b>, December 14–20 at Pepperdine University, with PickleballTV and Tennis Channel from Thursday, December 17 (<a href="#malibu-showcase">times below</a>).</p>')
        wt_bucket = "during-mlpa"
    elif build_day < _v_start:
        wt_lead = (f'<p><b>Page built {_built}.</b> Next up: the <b>PPA Veolia Malibu Showcase</b>, December 14–20 at Pepperdine University in Malibu, California, the PPA\'s last event of 2026. '
                   f'Broadcast coverage starts Thursday, December 17, with the round of 16 on PickleballTV at 3 p.m. ET (2 p.m. CT) and Tennis Channel Thursday through Sunday, per the {ext(WT_MAL_EV, "PPA event page")}.</p>')
        wt_bucket = "before-malibu"
    elif build_day <= _v_end:
        wt_lead = (f'<p><b>Page built {_built}.</b> This week is the <b>PPA Veolia Malibu Showcase</b> at Pepperdine University (December 14–20). '
                   f'Today on the PPA\'s published schedule: {_v_days[build_day]}. Windows can move, so confirm on the {ext(WT_MAL_EV, "PPA event page")}.</p>')
        wt_bucket = "during-malibu"
    else:
        _espn = (" The APP also lists an ESPN2 replay window for its 2026 Tour Championships on Sunday, December 27, 7 to 9 p.m. ET (6 to 8 p.m. CT)."
                 if build_day <= _dt.date(2026, 12, 27) else "")
        wt_lead = (f'<p><b>Page built {_built}.</b> Next major on the calendar: the <b>Carvana Pickleball Masters 2027</b>, January 11 to 17, 2027, at Mission Hills Country Club in Rancho Mirage, California. '
                   f'Every court streams on <b>PickleballTV</b>; national TV broadcast windows have not been announced yet as of {wt_2027_checked} ({ext(WT_MASTERS_EV, "PPA event page")}). '
                   f'Later in the winter, <b>Pickleball Slam 5</b> airs live on <b>ESPN</b> on Monday, March 1, 2027, at 5:00 p.m. ET (4:00 p.m. CT, 2:00 p.m. PT).{_espn}</p>')
        wt_bucket = "after-malibu"
    wt_mal_html = f'''<h2 id="malibu-showcase">How to watch the Veolia Malibu Showcase (Dec 14–20)</h2>
<p>The PPA's <b>Veolia Malibu Showcase</b> is December 14–20, 2026, at <b>Pepperdine University's Ralphs-Straus Tennis Center</b> in Malibu, California, per the {ext(WT_MAL_EV, "official event page")}. It is a PPA Tour Open worth <b>500 ranking points</b> per division title, the tour's first visit to Malibu and its final tournament of 2026 ({ext(WT_MAL_DRAWS, "Pickleball.com")}). The pro draw is progressive, one round per bracket per day with no bronze matches, and all finals are best two out of three ({ext(WT_MAL_STORY, "PPA storylines")}).</p>
<p>The event page says every court streams live on <b>PickleballTV</b>, with the marquee rounds on national TV. Broadcast coverage starts with the round of 16 on <b>Thursday, December 17</b>; no stream or TV window is published for December 14–16.</p>
<div class="tbl"><table><thead><tr><th>Day</th><th>Round</th><th>Where to watch</th><th>Published window</th></tr></thead><tbody>{wt_mal_rows}</tbody></table></div>
<p class="meta">Source: the broadcast section of the {ext(WT_MAL_EV, "PPA event page")}, read {wt_mal_checked}, in ET; CT is our arithmetic (one hour earlier). The {ext(WT_PPA_TV, "PPA TV schedule page")}, read the same day, matches the PickleballTV windows and the Thursday and Saturday Tennis Channel windows but does not list Tennis Channel on Friday or Sunday, so check your local listings for those two. {ext(WT_MAL_DRAWS, "Pickleball.com")} also says Tennis Channel covers Thursday through Sunday. The event page's daily first-serve times (noon from Thursday, 10 a.m. Sunday) are local Pacific time and can come before the broadcast starts.</p>
<p><b>Who to watch:</b> with many top players taking a holiday break, the PPA says Malibu could crown a first-time winner. Layne Sleeth is the No. 1 seed in two divisions, and John Lucian Goins is going for his third men's singles title of the season ({ext(WT_MAL_STORY, "PPA storylines")}). Top four seeds:</p>
<ul>{wt_mal_seed_rows}</ul>
<p>Spot a paddle you like on the broadcast? See what the pros use on our <a href="../pro-paddles.html">pro paddles page</a>, then check <a href="/discount-codes">pickleball discount codes</a> and <a href="/deals">today's paddle deals</a>.</p>
'''
    wt_2027_html = f'''<h2 id="ppa-masters-2027">How to watch the Carvana Pickleball Masters 2027 (Jan 11-17)</h2>
<p>The PPA Tour opens its 2027 major slate with the <b>Carvana Pickleball Masters</b>, January 11 to 17, 2027, at <b>Mission Hills Country Club</b> in Rancho Mirage, California, per the {ext(WT_MASTERS_EV, "official PPA event page")} (read {wt_2027_checked}). It is a <b>PPA Major</b> worth <b>2,000 ranking points</b> per division title, with <b>$1,648,641</b> in listed total payouts across five pro divisions (including appearance fees).</p>
<p><b>Streaming and TV:</b> the official event page states that every court streams live on <b>PickleballTV</b>, with marquee rounds on national TV. As of {wt_2027_checked}, the PPA has not published day-by-day TV channels or start times yet; its event page states that broadcast windows are "announced closer to the event." Check the {ext(WT_MASTERS_EV, "PPA Masters event page")} and the {ext(WT_PPA_TV, "PPA TV schedule")} before match week for the final TV windows and tickets.</p>
<div class="tbl"><table><thead><tr><th>Day</th><th>Session</th><th>Gates (local)</th><th>First serve</th></tr></thead><tbody>{wt_masters_rows}</tbody></table></div>
<p class="meta">Source: Daily Schedule and Session Times on the {ext(WT_MASTERS_EV, "Carvana Pickleball Masters event page")}, read {wt_2027_checked}. Local times are Pacific (PT); ET is three hours later and CT is two hours later. The PPA notes that first serve is when play begins on court and live broadcast coverage can start later.</p>
<h2 id="pickleball-slam-5">How to watch Pickleball Slam 5 (March 1, 2027 on ESPN)</h2>
<p>The fifth <b>Ares Pickleball Slam</b> is scheduled for <b>Monday, March 1, 2027, at 2:00 p.m. PST (5:00 p.m. EST / 4:00 p.m. CST)</b> from <b>La Quinta Resort and Club</b> in La Quinta, California, as part of Desert Smash, per the {ext(WT_SLAM5, "official Pickleball Slam site")} (read {wt_2027_checked}). It broadcasts <b>live on ESPN</b>.</p>
<p>The charity exhibition pits two three-player teams of tennis stars, Slam veterans and PPA pros against each other for a donation to the charity of the winning team's choice:</p>
<ul>
<li><b>Team Tiafoe:</b> Frances Tiafoe, Parris Todd and Mardy Fish</li>
<li><b>Team Paul:</b> Tommy Paul, Anna Bright and James Blake</li>
</ul>
<p>For the rest of the 2027 tour calendar, see <a href="../tournaments.html">upcoming pro tournaments</a> and our <a href="mlp-2027-schedule.html">MLP 2027 schedule guide</a>.</p>
<p>Every 2027 PPA date, including Challengers: see the <a href="ppa-2027-schedule.html">PPA Tour 2027 schedule</a>.</p>
'''
    watch = f'''<h1>How to watch pro pickleball in 2027: PPA Masters, Pickleball Slam 5 and PickleballTV</h1>
<p class="meta">Where the PPA Tour, Pickleball Slam 5, Major League Pickleball, the APP Tour, MLP Asia and USA Pickleball Nationals stream and air, from the events' own pages. Read {wt_2027_checked} for the Carvana Pickleball Masters 2027 and Pickleball Slam 5, {wt_mal_checked} for the Veolia Malibu Showcase, {wt_dec_checked} for the APP Tour Championships and MLP Asia Finals, and {wt_checked} for PickleballTV. Broadcast windows move, so confirm on the linked schedule before you tune in.</p>
{wt_lead}
<h2>The short answer</h2>
<ul>
<li><b>Carvana Pickleball Masters 2027 (Jan 11-17, Rancho Mirage, CA):</b> every court streams live on <b>PickleballTV</b>, with marquee rounds on national TV. Specific TV windows have not been posted yet as of {wt_2027_checked}, per the {ext(WT_MASTERS_EV, "PPA event page")}. <a href="#ppa-masters-2027">Daily session times</a>.</li>
<li><b>Pickleball Slam 5 (March 1, 2027, La Quinta, CA):</b> live on <b>ESPN</b> at 2:00 p.m. PST (5:00 p.m. EST / 4:00 p.m. CST), featuring Team Tiafoe vs. Team Paul, per {ext(WT_SLAM5, "thepickleballslam.com")}. <a href="#pickleball-slam-5">Teams and broadcast details</a>.</li>
<li><b>PPA Veolia Malibu Showcase (Dec 14–20, Malibu, CA):</b> every court on <b>PickleballTV</b>, from the round of 16 on Thursday, Dec. 17, 3–11 p.m. ET (2–10 p.m. CT), through Championship Sunday, Dec. 20, 1–6 p.m. ET (noon–5 p.m. CT). <b>Tennis Channel</b> has windows Thursday through Sunday, per the {ext(WT_MAL_EV, "PPA event page")}. <a href="#malibu-showcase">Day-by-day times</a>.</li>
<li><b>APP Tour Championships (Dec 3–6, Fort Lauderdale):</b> free <b>YouTube (APPTV)</b> streams from the Chex Mix Players Court Friday through Sunday, and <b>ESPN+</b> for gold-medal matches Saturday and Sunday, per the {ext(WT_APP_EV, "APP event page")}. The <b>Atlantic Cup</b> is Friday, Dec. 4, 6–7 p.m. ET, and airs on <b>CBS</b> Saturday, Dec. 5, 4:30–5:30 p.m. ET (3:30–4:30 p.m. CT). <a href="#app-tour-championships">Full schedule</a>.</li>
<li><b>MLP Asia Finals (Dec 11–12, Kuala Lumpur):</b> the {ext(WT_MA_TV, "MLP Asia broadcast page")} lists the <b>PPA x MLP Asia YouTube</b> channel worldwide, plus regional partners. Semifinals start at 6 p.m. local time Friday, Dec. 11 (4 a.m. CT). <a href="#mlp-asia-finals">Bracket and times</a>.</li>
<li><b>PPA Tour and MLP in general:</b> stream on <b>PickleballTV</b>. The PPA says PickleballTV streams every round of every Carvana PPA Tour event, with select rounds on national TV at some stops.</li>
<li><b>APP Tour Championships on ESPN2:</b> Sunday, Dec. 20 and Sunday, Dec. 27, 7–9 p.m. ET (6–8 p.m. CT), per the {ext(WT_APP_EV, "APP event page")}.</li>
<li><b>USA Pickleball Nationals 2026</b> (October 31–November 8): every match was livestreamed and recorded by <b>VS Sports</b>, per the {ext(WT_UN_LIVE, "official Nationals site")}.</li>
</ul>
{wt_2027_html}
{wt_mal_html}<h2>Who streams what</h2>
<div class="tbl"><table><thead><tr><th>Tour or event</th><th>Streaming</th><th>National TV</th><th>Source</th></tr></thead><tbody>{wt_who_rows}</tbody></table></div>
<p>The CBS window at the Carvana Masters ran 12 to 2 p.m. ET on Championship Sunday in January 2026, per {ext(WT_CBS, "Pickleball.com")}. MLP's viewer numbers are from its {ext(WT_MLP, "October 28, 2026 release")}. The APP posts exact channels and times for each stop, like its {ext(WT_APP_OP, "Overland Park Championship Sunday post")} (APPTV, ESPN+ and ESPN2).</p>
<h2>PickleballTV: free channel vs the app</h2>
<p><b>The free channel.</b> {ext(WT_PBTV, "PickleballTV")}, read {wt_checked}, bills itself as live, 24/7 and free, with no sign-up required, and says it is also on <b>Prime Video, The Roku Channel, Samsung TV Plus and more</b>. The app listings describe a free FAST channel that carries selected matches and original shows.</p>
<p><b>The paid app.</b> The official {ext(WT_PLANS, "PickleballTV plans page")}, plus the {ext(WT_IOS, "App Store")} and {ext(WT_PLAY, "Google Play")} listings, read {wt_checked}, say full access costs <b>$5.99 a month or $59.99 a year</b>, with a 30-day free trial. Paid access adds up to six live courts per event, full replays on demand, and pause and rewind. The listings say it covers more than 3,000 live hours from 32 PPA and MLP tournaments a year.</p>
<p>So if you only want the feature court, the free channel may be enough. If you want to follow one player on an outer court, or rewatch a match, you need the app. PickleballTV is for the PPA and MLP; the APP Tour streams on its own APPTV YouTube channel and ESPN+.</p>
<h2>Coming up</h2>
<div class="tbl"><table><thead><tr><th>Dates</th><th>Event</th><th>Coverage listed</th><th>Source</th></tr></thead><tbody>{wt_next_rows}</tbody></table></div>
<p>Full pro calendar: <a href="../tournaments.html">upcoming tournaments</a>.</p>
<h2 id="app-tour-championships">How to watch the APP Tour Championships 2026 (Dec 3–6)</h2>
<p>The 2026 APP Tour Championships are the APP Tour's season-ending event, December 3–6, 2026, at <b>The Fort</b> in Fort Lauderdale, Florida, the APP's global headquarters. The {ext(WT_APP_EV, "official event page")} lists <b>US$125,000</b> in prize money, and the program also includes AARP Champions, AARP Masters, the Humana Cup and USA Pickleball Golden Ticket play. The APP has not posted a full match-by-match schedule; the broadcast windows below are what it lists.</p>
<ol>
<li><b>Thursday, December 3:</b> the event opens. The APP lists no stream or TV window.</li>
<li><b>Friday, December 4:</b> mixed doubles from the Chex Mix Players Court, free on {ext(WT_APP_YT, "APPTV on YouTube")}, 10 a.m.–4 p.m. ET (9 a.m.–3 p.m. CT). The Atlantic Cup follows at night.</li>
<li><b>Saturday, December 5:</b> gender doubles free on YouTube, 8 a.m.–1 p.m. ET (7 a.m.–12 p.m. CT); gender doubles gold-medal matches on <b>ESPN+</b>, 2–6 p.m. ET (1–5 p.m. CT); the Atlantic Cup on <b>CBS</b>, 4:30–5:30 p.m. ET.</li>
<li><b>Sunday, December 6:</b> bronze-medal matches free on YouTube, 8 a.m.–noon ET (7–11 a.m. CT), and gold-medal matches on <b>ESPN+</b>, 10 a.m.–4 p.m. ET (9 a.m.–3 p.m. CT).</li>
<li><b>Later on ESPN2:</b> the APP lists the 2026 APP Tour Championships on ESPN2 Sunday, December 20 and Sunday, December 27, 7–9 p.m. ET (6–8 p.m. CT).</li>
</ol>
<div class="tbl"><table><thead><tr><th>Day</th><th>Session</th><th>Where to watch</th><th>Published window</th></tr></thead><tbody>{wt_app_rows}</tbody></table></div>
<p class="meta">Source: the watch schedule on the {ext(WT_APP_EV, "APP event page")}, read {wt_dec_checked}. The APP's page shows these times in Eastern by default, and {ext(WT_APP_PB, "Pickleballer")} lists the same windows in ET. CT is our arithmetic. The Atlantic Cup row is from the {ext(WT_APP_X, "APP Tour's December 1 post")} and the {ext(WT_AC_YT, "APPTV YouTube listing")}; the CBS row is from the {ext(WT_APP_AC, "Atlantic Cup page")}.</p>
<p><b>Who to watch:</b> the APP says men's singles pro Ammar Wazir, a dental student, is a perfect <b>6-0 in title matches</b> with zero silver medals, including 2026 golds in Sacramento, Chicago and Overland Park ({ext(WT_APP_WAZ, "APP profile")}).</p>
<h3 id="atlantic-cup">APP Atlantic Cup 2026: USA vs. Europe</h3>
<p>The 2026 APP Atlantic Cup presented by Discover is <b>Friday, December 4, 6–7 p.m. ET (5–6 p.m. CT)</b> at The Fort, per the {ext(WT_APP_X, "APP Tour")}; a Friday Tour Championships general admission ticket gets you in. <b>CBS airs it Saturday, December 5, 4:30–5:30 p.m. ET (3:30–4:30 p.m. CT)</b>, so the TV hour is the day after it is played ({ext(WT_APP_ROS, "APP roster announcement")}). The {ext(WT_APP_AC, "Atlantic Cup page")} says its own YouTube livestream link is still to be confirmed; APPTV has a {ext(WT_AC_YT, "YouTube stream")} scheduled for Friday at 6 p.m. ET.</p>
<ul>
<li><b>Teams:</b> USA and Europe, six players each (three women, three men). Every match is mixed doubles.</li>
<li><b>Six Sprints:</b> eight-minute mixed doubles games with a new pairing each time; every player plays exactly two. Rally scoring, and a tie goes to a Golden Rally.</li>
<li><b>Championship Relay:</b> each Sprint win is a starting point, so winning four Sprints means starting the Relay up 4–2. The Relay is a 24-minute mixed doubles match with new pairings every four minutes. Whoever leads when the clock runs out wins the Cup; if it is tied, the next rally wins.</li>
</ul>
<p>Rosters, ages and coaches are in the {ext(WT_APP_ROS, "APP's roster announcement")}.</p>
<h2 id="mlp-asia-finals">How to watch the MLP Asia Finals (Dec 11–12)</h2>
<p>The first MLP Asia Finals are at <b>Tomaz Pickleball Club in Kuala Lumpur</b>, Malaysia, per the {ext(WT_MA_BR, "official bracket announcement")}. The top two teams, Hong Kong Cannons and Viet Panthers, each drew an opponent at random from the third- and fourth-place teams.</p>
<ul>
<li><b>Semifinal 1:</b> Hong Kong Cannons (4-0 in the regular season, 11 points) vs. THE DOTS TOKYO. The two did not meet in the regular season.</li>
<li><b>Semifinal 2:</b> Viet Panthers vs. Dragon Warriors, a rematch of the Panthers' 4-0 sweep two weeks earlier.</li>
<li><b>Super Saturday, December 12:</b> the semifinal winners play the final and the losers play for bronze. Playoff matches go to the first team to win three games; at 2-2, a DreamBreaker decides it.</li>
<li><b>Purse:</b> the season's <b>US$219,000</b> prize pool is shared across all six teams, with <b>US$71,175</b> and MLP Asia 2026 championship rings for the champion.</li>
</ul>
<div class="tbl"><table><thead><tr><th>Day</th><th>Matches</th><th>Where to watch</th><th>Start</th></tr></thead><tbody>{wt_mlpa_rows}</tbody></table></div>
<p><b>Where to watch:</b> the {ext(WT_MA_TV, "MLP Asia broadcast page")} lists the {ext(WT_MA_YT, "PPA x MLP Asia YouTube channel")} for all regions, and says all matches are broadcast live with replays on demand. Regional partners: Migu and Youku (China), ViuTVsix (Hong Kong), TBS Sports (Japan), Tonton (Malaysia), True Visions Now (Thailand), and FPT Play, SCTV and VTVcab (Vietnam). No US TV channel is listed. Kuala Lumpur is 14 hours ahead of CT, so Friday's 6 p.m. start is 4 a.m. CT Friday morning. MLP Asia has not listed a Super Saturday start time yet, and says tickets go on sale soon.</p>
<p>More on the season in our <a href="../buzz.html">pickleball Buzz</a> feed.</p>
<h2>Recently completed</h2>
<p>The PPA's <b>Proton Daytona Beach Open</b> ran November 16–22, 2026, at Pictona at Holly Hill in Holly Hill, Florida, with the round of 16 through Championship Sunday on PickleballTV ({ext(WT_PPA_EV, "PPA event page")}). The <a href="../events/mlp-nations-cup-2026.html">MLP Nations Cup</a> final was Sunday, November 1, 2026 at Brookhaven Country Club in Farmers Branch, Texas. Team USA beat Latin America 3-0. Matches streamed on PickleballTV. <a href="../events/opendoor-pickleball-world-championships.html">PPA Worlds 2026</a> ran November 2–8 at the same club; the pro main draw streamed on PickleballTV, and the Celebrity Pro-Am aired on Tennis Channel and PickleballTV on November 5, 7 to 9 p.m. CT. <a href="../events/usa-pickleball-nationals-2026.html">USA Pickleball Nationals 2026</a> ran October 31–November 8 in San Diego, with every match on VS Sports.</p>
<h2>Tips</h2>
<ul>
<li><b>Check the time zone.</b> The APP and PPA list broadcast windows in ET; this page also shows CT, one hour earlier. Malibu is on Pacific time, three hours behind ET, so the PPA event page's local first-serve times read differently. MLP Asia lists Kuala Lumpur time, 13 hours ahead of ET and 14 ahead of CT in December.</li>
<li><b>Look for the official schedule on the day.</b> Order of play and court assignments come out shortly before each day, so a match you want may land on a court that only a YouTube stream or the paid app carries.</li>
<li><b>Replays:</b> APPTV says every APP stream and replay is free on YouTube, MLP Asia says its matches have replays on demand, and the PickleballTV app has on-demand replays for PPA and MLP.</li>
</ul>
<h2>Gear while you watch</h2>
<p>Seen a paddle you like on the broadcast? Our <a href="../pro-paddles.html">pro paddles page</a> lists what the pros use. Then check the <a href="/discount-codes">pickleball discount codes</a> and today's <a href="../deals.html">paddle deals</a> before you pay full price.</p>
{wt_faq_html}
{sources([("PPA Tour: Veolia Malibu Showcase", WT_MAL_EV, f"dates, venue, 500 points, daily session schedule, PickleballTV and Tennis Channel windows (ET), read {wt_mal_checked}"),
          ("PPA Tour: Storylines for the Veolia Malibu Showcase", WT_MAL_STORY, f"top four seeds in all five divisions, first visit to Malibu, progressive draw, best-of-three finals, December 10, 2026, read {wt_mal_checked}"),
          ("Pickleball.com: Draws released for the Veolia Malibu Showcase", WT_MAL_DRAWS, f"final PPA event of 2026, PickleballTV from Thu Dec 17 at 3 p.m. ET, Tennis Channel Thu–Sun, December 10, 2026, read {wt_mal_checked}"),
          ("APP: 2026 APP Tour Championships", WT_APP_EV, f"dates, The Fort, US$125,000 prize money, event program, YouTube/ESPN+/ESPN2 watch windows (ET), read {wt_dec_checked}"),
          ("APP: 2026 APP Atlantic Cup presented by Discover", WT_APP_AC, f"CBS Dec 5, 4:30–5:30 p.m. ET, format, Friday admission, YouTube link to be confirmed, read {wt_dec_checked}"),
          ("APP Tour on X: Atlantic Cup, Fri Dec 4, 6–7 pm ET", WT_APP_X, "official post, December 1, 2026"),
          ("APPTV on YouTube: 2026 APP Atlantic Cup, December 4", WT_AC_YT, f"scheduled stream, 6 p.m. ET, read {wt_dec_checked}"),
          ("APPTV on YouTube: streams", WT_APP_YT, "official APP streams and replays"),
          ("APP: Atlantic Cup rosters announced", WT_APP_ROS, f"USA vs. Europe Friday night Dec 4, CBS Saturday Dec 5, rosters, read {wt_dec_checked}"),
          ("APP: Crowning Moments, Ammar Wazir", WT_APP_WAZ, f"6-0 in title matches, read {wt_dec_checked}"),
          ("Pickleballer: APP Tour Championships, how to watch", WT_APP_PB, "same APP windows listed in Eastern, November 28, 2026"),
          ("MLP Asia: MLP Asia Finals bracket revealed", WT_MA_BR, f"semifinals, Super Saturday, format, US$219,000 pool and US$71,175 champion share, 6 p.m. local start, November 29, 2026, read {wt_dec_checked}"),
          ("MLP Asia: Broadcast", WT_MA_TV, f"PPA x MLP Asia YouTube and regional partners, read {wt_dec_checked}"),
          ("PPA Tour: TV schedule", WT_PPA_TV, f"Veolia Malibu Showcase PickleballTV windows and Thursday and Saturday Tennis Channel windows, read {wt_mal_checked}"),
          ("PPA Tour: Watch pro pickleball", WT_PPA, f"PickleballTV and YouTube, read {wt_checked}"),
          ("PPA Tour: Proton Daytona Beach Open", WT_PPA_EV, f"dates and venue, read {wt_checked}"),
          ("PPA Tour: Carvana Pickleball Masters 2027", WT_MASTERS_EV, f"Jan 11-17 dates, Mission Hills venue, daily session times and PickleballTV coverage, read {wt_2027_checked}"),
          ("The Pickleball Slam: Pickleball Slam 5", WT_SLAM5, f"March 1, 2027 ESPN broadcast time, La Quinta Resort venue and Team Tiafoe vs. Team Paul rosters, read {wt_2027_checked}"),
          ("PickleballTV", WT_PBTV, f"free 24/7 channel, no sign-up, Prime Video, The Roku Channel, Samsung TV Plus and more, read {wt_checked}"),
          ("PickleballTV plans", WT_PLANS, f"$5.99/month or $59.99/year, read {wt_checked}"),
          ("PickleballTV on the App Store", WT_IOS, f"app prices, 30-day trial and features, read {wt_checked}"),
          ("PickleballTV on Google Play", WT_PLAY, f"app prices, 30-day trial and features, read {wt_checked}"),
          ("Pickleball.com: Carvana Masters broadcast schedule", WT_CBS, "CBS window, January 13, 2026"),
          ("Major League Pickleball: Houston Hammers release", WT_MLP, "2026 CBS and FS1 viewership, October 28, 2026"),
          ("Major League Pickleball: Nations Cup match schedule", WT_NC_MLP, "semifinal and final times (CT) and PickleballTV, read October 31, 2026"),
          ("United Pickleball: MLP Nations Cup", WT_NC_UP, "PickleballTV windows for Sunday semifinals and final (CT), read October 31, 2026"),
          ("United Pickleball: Worlds pro play", WT_UP_PRO, "Worlds windows in CT"),
          ("APP: Championship Sunday from Overland Park", WT_APP_OP, "APPTV, ESPN+ and ESPN2, September 20, 2026"),
          ("USA Pickleball Nationals: Livestream", WT_UN_LIVE, "VS Sports livestream and recordings")])}
{gift_pages.holiday_note("watch")}
{more("guides/how-to-watch-pro-pickleball.html")}'''
    page("guides/how-to-watch-pro-pickleball.html", "How to watch pro pickleball 2027: PPA Masters, Pickleball Slam 5 and PickleballTV", watch,
         "Watch the 2027 Carvana Pickleball Masters (Jan 11-17, Rancho Mirage, PickleballTV) and Pickleball Slam 5 (March 1, 2027 live on ESPN), plus PPA, MLP and APP TV details.",
         fresh={"checked": WT_CHECKED, "dec_checked": WT_DEC_CHECKED, "mal_checked": WT_MAL_CHECKED, "checked_2027": WT_2027_CHECKED, "masters_days": WT_MASTERS_DAYS, "mal": WT_MAL, "mal_seeds": WT_MAL_SEEDS, "who": WT_WHO, "app": WT_APP, "mlpa": WT_MLPA, "next": WT_NEXT, "faq": wt_faq, "weekend_bucket": wt_bucket},
         schema=[wt_faq_ld])

    # ----- PPA Worlds 2026 -----
    PPA_EV = "https://www.ppatour.com/events/2026/pickleball-world-championships/"
    PPA_TODAY = "https://www.ppatour.com/events/2026/pickleball-world-championships/today/"
    UP_HOME = "https://worlds.unitedpickleball.com/"
    UP_SCHED = "https://worlds.unitedpickleball.com/schedule"
    UP_TIX = "https://worlds.unitedpickleball.com/tickets"
    FB_CITY = "https://discoverfarmersbranch.com/pickleball/"
    # /events/ppa-worlds-2026 merged into OW_FN; 301 in src/worker.js (WORLDS_301).
    # ----- Opendoor Pickleball World Championships 2026: full search-answer page (refresh of the event card) -----
    # Every fact read on the linked official pages (plus the cited Kitchen schedule) on OW_CHECKED. Times CT (UTC-6 after DST ends Nov 1).
    from urls import clean_path as _cp
    OW_CHECKED = "2026-11-01"
    ow_checked = _dt.date.fromisoformat(OW_CHECKED).strftime("%B %-d, %Y")
    OW_FN = "events/opendoor-pickleball-world-championships.html"
    PPA_WATCH, PPA_TV = "https://www.ppatour.com/watch/", "https://www.ppatour.com/watch/tv/"
    UP_PRO = "https://worlds.unitedpickleball.com/ppa-tour"
    PPA_CELEB = "https://www.ppatour.com/municipal-celebrity-pickleball-showdown-wahlberg/"
    KITCHEN = "https://thekitchenpickle.com/blogs/news/2026-pickleball-world-championships-schedule-events-dallas/"
    PBTV, PBTV_IOS = "https://pickleballtv.com/", "https://apps.apple.com/us/app/pickleballtv/id6739588861"
    OW_DAYS = [
        ("Fri Oct 30", "MLP Nations Cup: round-robin play (8 international teams)", "Pool play on PickleballTV 10 AM – 7 PM"),
        ("Sat Oct 31", "MLP Nations Cup: round-robin play", "Pool play on PickleballTV 10 AM – 7 PM"),
        ("Sun Nov 1", "MLP Nations Cup: single-elimination semifinals and final", "Semis 10 AM – 1 PM, finals 2 – 3:30 PM on PickleballTV"),
        ("Mon Nov 2", "PPA pro qualifying, all five pro events", "First serve 8 AM CT per United Pickleball and the PPA's Oct 28 X post (PPA event page still lists 11 AM); no stream window listed"),
        ("Tue Nov 3", "Main draw: round of 64", "First serve 11 AM; PickleballTV 11 AM – 7 PM"),
        ("Wed Nov 4", "Main draw: round of 32", "First serve 11 AM; PickleballTV 11 AM – 7 PM"),
        ("Thu Nov 5", "Main draw: round of 16. PPA Challenger Showdown singles pool play. Celebrity Pickleball Showdown at 7 PM", "PickleballTV 11 AM – 6 PM; Pro-Am 7 – 9 PM on Tennis Channel and PickleballTV"),
        ("Fri Nov 6", "Quarterfinals: singles and mixed (morning session), men's and women's doubles (evening session). Challenger Showdown doubles and mixed pool play", "First serve 11 AM; PickleballTV 11 AM – 7 PM"),
        ("Sat Nov 7", "Semifinals (men's and women's doubles in the evening session). Challenger Showdown semifinals and finals", "First serve 11 AM; PickleballTV 11 AM – 7 PM"),
        ("Sun Nov 8", "Championship Sunday: finals in all five pro events", "First serve 10 AM; PickleballTV 10 AM – 4 PM"),
    ]
    OW_TIX = [("Grounds Pass, any day", "$30.42"), ("Courtside Bleacher", "$46.66 – $92.03"), ("Courtside Chair", "$113.69 – $221.99"),
              ("VIP", "$276.13 – $438.58"), ("Box Suite, daily", "$3,254.23 – $9,751.90"), ("Weeklong Grounds Pass", "$113.69"),
              ("Weeklong Courtside, Chair, VIP and Box Suite", "Sold out")]
    OW_CHAMPS = [("Men's singles", "Federico Staksrud"), ("Women's singles", "Anna Leigh Waters"),
                 ("Men's doubles", "Hayden Patriquin and Federico Staksrud"), ("Women's doubles", "Anna Leigh Waters and Anna Bright"),
                 ("Mixed doubles", "Anna Leigh Waters and Ben Johns")]
    OW_WATCH = [  # United Pickleball pro page (CT) and PPA watch page / event page (ET, one hour later), read 2026-10-31
        ("Mon Nov 2", "Pro qualifying, all five pro events", "No stream window listed", "First serve 8 AM CT per United Pickleball and the PPA's Oct 28 X post (PPA event page still lists 11 AM)"),
        ("Tue Nov 3", "Main draw: round of 64", "PickleballTV", "11 AM – 7 PM"),
        ("Wed Nov 4", "Main draw: round of 32", "PickleballTV", "11 AM – 7 PM"),
        ("Thu Nov 5", "Main draw: round of 16", "PickleballTV", "11 AM – 6 PM"),
        ("Thu Nov 5", "Celebrity Pro-Am (MUNICIPAL Celebrity Pickleball Showdown)", "Tennis Channel and PickleballTV", "7 – 9 PM"),
        ("Fri Nov 6", "Quarterfinals", "PickleballTV", "11 AM – 7 PM"),
        ("Sat Nov 7", "Semifinals", "PickleballTV", "11 AM – 7 PM"),
        ("Sun Nov 8", "Championship Sunday: finals in all five pro events", "PickleballTV", "10 AM – 4 PM"),
    ]
    ow_watch_rows = "".join(f'<tr><th scope="row">{e(d)}</th><td>{e(w)}</td><td>{e(c)}</td><td>{e(t)}</td></tr>' for d, w, c, t in OW_WATCH)
    ow_day_rows = "".join(f'<tr><th scope="row">{e(d)}</th><td>{e(w)}</td><td>{e(t)}</td></tr>' for d, w, t in OW_DAYS)
    ow_tix_rows = "".join(f'<tr><th scope="row">{e(k)}</th><td>{e(v)}</td></tr>' for k, v in OW_TIX)
    ow_champ_rows = "".join(f'<tr><th scope="row">{e(k)}</th><td>{e(v)}</td></tr>' for k, v in OW_CHAMPS)
    ow_faq = [
        ("When is the 2026 Pickleball World Championships?",
         "The PPA Tour's Opendoor Pickleball World Championships run November 2 to 8, 2026, at Brookhaven Country Club, 3333 Golfing Green Dr, Farmers Branch, Texas. The published schedule puts semifinals on Saturday, November 7 (PickleballTV 11 a.m. to 7 p.m. CT) and Championship Sunday on November 8 (first serve 10 a.m. CT; PickleballTV lists coverage until 4 p.m. CT, which is a broadcast window, not a published event-end time). A November 7, 2026 reading of United Pickleball marked Monday through Friday completed. That reading is not a live board. United Pickleball bills the full Worlds week as October 30 to November 8 because the MLP Nations Cup opened it."),
        ("When are the PPA Worlds qualifiers?",
         "PPA Worlds qualifiers are on Monday, November 2, 2026, the first day of the PPA event, and Championship Sunday is November 8, per United Pickleball's week schedule. First serve is 8 a.m. CT per United Pickleball and the PPA's October 28 post on X; the PPA event page still lists 11 a.m. Check the Order of Play in the MATCHDAY app."),
        ("When does PPA Worlds qualifying start?",
         "Pro qualifying for all five pro events was Monday, November 2, 2026, and United Pickleball's pro page marked that day completed on a November 7, 2026 recheck. The first-serve time on the record is 8 a.m. CT per an earlier reading of United Pickleball and the PPA's October 28 post on X. The PPA event page still listed 11 a.m. on that November 7 recheck. This page does not drop either source."),
        ("Is Worlds qualifying streamed?",
         "No stream window is listed for Monday qualifying. The PPA event page shows no live channel for Monday, November 2, and United Pickleball's PickleballTV schedule starts with the round of 64 on Tuesday, November 3. The PPA's MATCHDAY app lists live scores, brackets and order of play."),
        ("Is the main draw November 2 to 8 or November 3 to 8?",
         "Both dates appear because they describe different things. November 2 to 8 is the whole PPA event, including Monday qualifying. The main draw starts with the round of 64 on Tuesday, November 3 and ends November 8."),
        ("Where is PPA Worlds 2026?",
         "Brookhaven Country Club, 3333 Golfing Green Dr, Farmers Branch, TX 75234. That is the address on the club's own contact page (invitedclubs.com, read November 7, 2026) and on the PPA at-the-event page. United Pickleball's Nations Cup page prints 3334 Golfing Green Drive for the same club; this page uses the club's number. Brookhaven is the club and Farmers Branch is the city. General parking is at Dallas College Brookhaven Campus, Lot P3, 3939 Valley View Lane, with free shuttles to the venue."),
        ("How can I watch Pickleball Worlds 2026?",
         "Every day of the main draw is live on PickleballTV, Tuesday, November 3 through Sunday, November 8. The Celebrity Pro-Am is on Tennis Channel and PickleballTV on Thursday, November 5 from 7 to 9 p.m. CT. PickleballTV's free 24/7 channel carries selected matches; every court and replays need the paid PickleballTV app."),
        ("Is Pickleball Worlds on TV?",
         "Yes, for one night. The Celebrity Pro-Am is on Tennis Channel on Thursday, November 5, from 7 to 9 p.m. CT, per the PPA Tour and United Pickleball. The pro main draw, Tuesday, November 3 through Championship Sunday, November 8, streams on PickleballTV; neither official schedule lists another TV channel for it."),
        ("What time does Worlds start each day?",
         "The published pattern is Monday qualifying at 8 a.m. CT per United Pickleball and the PPA's October 28 post on X, while the PPA event page still listed 11 a.m. on a November 7, 2026 recheck. Tuesday through Saturday are listed at 11 a.m. CT and Championship Sunday at 10 a.m. CT. PickleballTV coverage runs 11 a.m. to 7 p.m. CT Tuesday to Saturday (to 6 p.m. Thursday) and 10 a.m. to 4 p.m. CT Sunday, per United Pickleball. On November 7, United Pickleball's court board showed semifinals with Championship Court first up at 11:00 a.m. CT and court SC1 first up at 8:45 a.m. CT. Those are the times on the board at that reading, not a promise they stay put. Gate times had not been posted when we checked."),
        ("Are the PPA Worlds 2026 draws and seeds out?",
         "Yes. The PPA released the draws on October 31 with a draw reveal show on PPA Tour YouTube. The full seeded main draws are on the PPA event page and United Pickleball's pro page, which fill in scores as matches finish."),
        ("How much are tickets to the Pickleball World Championships in Dallas?",
         "These figures are not a live checkout price. United Pickleball's ticket page, re-read November 7, 2026, still prints a Grounds Pass at $30.42, Courtside Bleacher seats from $46.66 to $92.03, and a Weeklong Grounds Pass at $113.69, and it says those numbers are Tixr data from October 11, 2026, fees included. Prices vary by day and demand. Confirm the current total on Tixr before you pay."),
        ("How much prize money is at PPA Worlds 2026?",
         "The PPA Tour lists a total payout of $1,648,641 across the five pro divisions, including appearance fees. It is a PPA Major, worth 3,000 ranking points per division title."),
        ("Who is playing at PPA Worlds 2026?",
         "The PPA says every No. 1 seed is entered and highlights Anna Leigh Waters, Len Yang and Rachel Rohrabacher in the draw. The defending champions are Federico Staksrud (men's singles), Anna Leigh Waters (women's singles), Hayden Patriquin and Federico Staksrud (men's doubles), Anna Leigh Waters and Anna Bright (women's doubles), and Anna Leigh Waters and Ben Johns (mixed)."),
    ]
    ow_faq_html, ow_faq_ld = faq(ow_faq)
    BH_CONTACT = "https://www.invitedclubs.com/clubs/brookhaven-country-club/contact-us/"
    ow_event = {"@type": "SportsEvent", "name": "Opendoor Pickleball World Championships 2026",
                "description": "PPA pro event November 2 to 8, 2026 at Brookhaven Country Club, 3333 Golfing Green Dr, Farmers Branch, Texas, the address on the club's contact page. Qualifying first serve on this page is 8:00 a.m. CT from United Pickleball and the PPA's October 28 X post; the PPA event page listed 11:00 a.m. on a November 7, 2026 recheck. endDate is the published last day, November 8, with no clock time. PickleballTV's 4:00 p.m. CT Sunday window is a broadcast end, not a published event-end time.",
                "sport": "Pickleball", "startDate": "2026-11-02T08:00:00-06:00", "endDate": "2026-11-08",
                "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
                "url": PPA_EV, "organizer": {"@type": "Organization", "name": "Carvana PPA Tour", "url": "https://www.ppatour.com/"},
                "location": {"@type": "Place", "name": "Brookhaven Country Club",
                             "address": {"@type": "PostalAddress", "streetAddress": "3333 Golfing Green Dr", "addressLocality": "Farmers Branch",
                                         "addressRegion": "TX", "postalCode": "75234", "addressCountry": "US"}}}
    ow_go = [(_cp("events/mlp-nations-cup-2026.html"), "MLP Nations Cup 2026: teams and how to watch"),
             (_cp("guides/how-to-watch-pro-pickleball.html"), "How to watch pro pickleball: PickleballTV free vs app"),
             (_cp("pro-paddles.html"), "What paddles the pros use"),
             (_cp("discount-codes.html"), "Pickleball discount codes"),
             (_cp("guides/pickleball-gift-guide-2026.html"), "2026 pickleball gift guide"),
             (_cp("deals/black-friday-pickleball-deals-2026.html"), "Black Friday paddle deals hub")]
    ow_links = '<aside class="holi" aria-label="Related guides"><p><b>Plan the rest of Worlds week</b></p>' + "".join(f'<a class="holia" href="/{u}">{e(t)} →</a>' for u, t in ow_go) + "</aside>"
    OW_GEAR = [(_cp("paddle-volair-mach-1-forza.html"), "Volair Mach 1 Forza review"),
               (_cp("paddle-volair-mach-2-forza.html"), "Volair Mach 2 Forza review"),
               (_cp("paddle-volair-cmd-el-16mm.html"), "Volair CMD EL 16mm review"),
               (_cp("guides/pickleball-gift-guide-2026.html"), "2026 pickleball gift guide"),
               (_cp("discount-codes.html"), "Pickleball discount codes")]
    ow_gear = '<aside class="holi" aria-label="Gear up for Worlds"><p><b>Gear up for Worlds</b></p>' + "".join(f'<a class="holia" href="/{u}">{e(t)} →</a>' for u, t in OW_GEAR) + "</aside>"
    _sched = ("Saturday, November 7 is semifinals on the published schedule: PickleballTV 11 AM to 7 PM CT, and the PPA event page lists a first serve of 11:00 AM. "
              "Sunday, November 8 is Championship Sunday: first serve 10:00 AM CT, PickleballTV 10 AM to 4 PM CT. "
              "The 4 PM time is the published broadcast window, not an event-end clock.")
    if build_day == _sat:
        ow_h2 = "Built November 7, 2026: semifinals, then Championship Sunday"
        ow_lead = (f"<p id=\"ow-weekend-lead\"><b>This page was built on November 7, 2026.</b> {_sched} "
                   f"{ext(UP_PRO, 'United Pickleball')} that day marked Monday, November 2 through Friday, November 6 completed.</p>")
    elif build_day == _sun:
        ow_h2 = "Built November 8, 2026: Championship Sunday"
        ow_lead = ("<p id=\"ow-weekend-lead\"><b>This page was built on November 8, 2026.</b> Semifinals were Saturday, November 7. "
                   "Championship Sunday is November 8: first serve 10:00 AM CT, PickleballTV 10 AM to 4 PM CT. "
                   "The 4 PM time is the broadcast window, not an event-end clock. Semifinal winners are not listed on this build.</p>")
    elif build_day > _sun:
        ow_h2 = "PPA Worlds weekend: the published schedule"
        ow_lead = (f"<p id=\"ow-weekend-lead\"><b>This page was built on {_built}, after Championship Sunday.</b> "
                   "The event dates were November 2 to 8, 2026. The published windows were semifinals on Saturday, November 7 "
                   "(PickleballTV 11 AM to 7 PM CT) and Championship Sunday on November 8 (first serve 10:00 AM CT, PickleballTV 10 AM to 4 PM CT). "
                   "The 4 PM time is the broadcast window, not an event-end clock. This build does not list semifinal or final match winners.</p>")
    else:
        ow_h2 = "Weekend schedule: semifinals Saturday and Championship Sunday"
        ow_lead = f"<p id=\"ow-weekend-lead\"><b>Published schedule, not a live board.</b> This copy was built on {_built}. {_sched}</p>"
    ow_snapshot = (f'<p><b>Court board snapshot, read November 7, 2026:</b> {ext(UP_PRO, "United Pickleball\'s pro page")} showed semifinals with '
                   'Championship Court first up at 11:00 AM CT and court SC1 first up at 8:45 AM CT. That board is the reading from that date, not the order of play on a later day. '
                   f'The same reading did not include a final semifinal winner list, and the {ext(PPA_EV, "PPA event page")} labeled semifinals "Live · auto-updating." '
                   'This page does not list semifinal winners.</p>')
    ow_weekend_js = """<script>(function(){var h=document.getElementById("this-weekend"),p=document.getElementById("ow-weekend-lead");if(!h||!p)return;var n=Date.now();
if(n>=Date.UTC(2026,10,9,6)){h.textContent="PPA Worlds weekend: the published schedule";p.textContent="The event dates were November 2 to 8, 2026. Published windows: semifinals Saturday November 7, PickleballTV 11 AM to 7 PM CT. Championship Sunday November 8, first serve 10 AM CT, PickleballTV 10 AM to 4 PM CT. The 4 PM time is the broadcast window, not an event-end clock. Semifinal winners are not listed on this page.";}
else if(n>=Date.UTC(2026,10,8,6)){h.textContent="Championship Sunday, November 8, 2026";p.textContent="Semifinals were Saturday, November 7. Championship Sunday is November 8: first serve 10:00 AM CT, PickleballTV 10 AM to 4 PM CT. The 4 PM time is the broadcast window, not an event-end clock. Semifinal winners are not listed here.";}
})();</script>"""
    ow = f'''<h1>Pickleball World Championships 2026: schedule, how to watch and tickets</h1>
<p class="meta">The Carvana PPA Tour's Opendoor Pickleball World Championships ("PPA Worlds"), Farmers Branch, Texas (Dallas area). Schedule rechecked November 7, 2026 on the PPA event page and United Pickleball's pro page. The weekend lead below follows the date this page was built, so a later rebuild does not keep calling November 7 current. Earlier facts keep the date they were read. All times Central (CT). Times can move, so confirm on the official pages.</p>
<h2 id="this-weekend">{ow_h2}</h2>
{ow_lead}
{ow_snapshot}
{ow_weekend_js}
<h2 id="qualifying">Worlds qualifying Monday, Nov 2: schedule and how to follow</h2>
<p><b>What it is:</b> Monday, November 2 is pro qualifying for all five pro events (men's and women's singles, men's and women's doubles, and mixed), per the {ext(PPA_EV, "PPA event page")}. Qualifying is the day before the seeded main draw starts with the round of 64 on Tuesday.</p>
<ul>
<li><b>First serve on the record:</b> 8 AM CT per an earlier reading of {ext(UP_PRO, "United Pickleball's pro schedule")} and the PPA's <a href="https://x.com/PPAtour/status/2115563515494924594" target="_blank" rel="noopener">Oct 28 X post</a>. The {ext(PPA_EV, "PPA event page")} still listed 11 AM on November 7, 2026. United Pickleball marked Monday completed that day. Both times stay on this page.</li>
<li><b>Streaming:</b> no stream window is listed for Monday. The PPA event page shows no live channel for qualifying day, and United Pickleball's PickleballTV schedule starts Tuesday.</li>
<li><b>Where to follow:</b> the PPA's MATCHDAY app (iOS and Android) lists live scores, brackets, order of play and match alerts, per the {ext(PPA_WATCH, "PPA watch page")}. The PPA event page lists Grounds Pass tickets for Monday if you want to go.</li>
</ul>
<p><b>Then the main draw, November 3 to 8:</b> the round of 64 starts Tuesday at 11 AM CT, with PickleballTV every day through Championship Sunday. See <a href="#how-to-watch">how to watch Pickleball Worlds 2026</a> for the full day-by-day windows.</p>
{ow_gear}
<h2>Pickleball Worlds 2026 schedule: Worlds week vs the main draw</h2>
<ul>
<li><b>Worlds week: October 30 to November 8, 2026.</b> {ext(UP_HOME, "United Pickleball")} bills ten days of Worlds, opened by the MLP Nations Cup on October 30 to November 1.</li>
<li><b>PPA pro event: November 2 to 8.</b> The {ext(PPA_EV, "PPA Tour event page")} lists these dates. Monday, November 2 is pro qualifying.</li>
<li><b>Main draw: November 3 to 8.</b> The round of 64 starts Tuesday, November 3, and Championship Sunday is November 8, per the {ext(UP_PRO, "United Pickleball pro page")}.</li>
</ul>
<p>So "November 2 to 8" and "November 3 to 8" are both right: the first includes Monday qualifying, the second is the main draw only.</p>
<h2>Venue and parking</h2>
<p><b>Brookhaven Country Club</b>, 3333 Golfing Green Dr, <b>Farmers Branch, TX 75234</b>. That street address is on the {ext(BH_CONTACT, "club's own contact page")} (read November 7, 2026) and on the {ext(PPA_TODAY, "PPA's at-the-event page")}. {ext("https://worlds.unitedpickleball.com/nations-cup", "United Pickleball's Nations Cup page")} prints 3334 Golfing Green Drive for the same club; this page uses the club's number. General parking is at <b>Dallas College Brookhaven Campus, Lot P3</b>, 3939 Valley View Lane, with free shuttles from about 6:30 AM to 11 PM daily, October 30 to November 8. Rideshare drop-off is on Brookhaven Drive, just past Golfing Green Drive. Box Suite ticket holders get on-site parking. Overnight and RV parking is not allowed.</p>
<p>Brookhaven or Farmers Branch? Both names are right: Brookhaven is the club, Farmers Branch is the city. The {ext(FB_CITY, "City of Farmers Branch")} gives the same address and has a resident-only parking permit rule on streets near the club from October 30 to November 8, so use Lot P3.</p>
<h2>Day-by-day schedule (CT): PPA Worlds qualifiers to Championship Sunday</h2>
<div class="tbl"><table><thead><tr><th>Day</th><th>Pro events and divisions</th><th>Start and stream (CT)</th></tr></thead><tbody>{ow_day_rows}</tbody></table></div>
<p>Pro rounds and first-serve times are from the {ext(PPA_EV, "PPA event page")}; morning and evening session splits are from {ext(UP_TIX, "United Pickleball's ticket page")}; stream windows are from the {ext(UP_PRO, "United Pickleball pro page")} (CT) and match the {ext(PPA_WATCH, "PPA watch page")} (ET, one hour later). Nations Cup windows are converted from the PPA watch page's ET listing. The five pro events are men's and women's singles, men's and women's doubles, and mixed doubles. Amateur divisions run all week; your times are on your bracket at pickleballtournaments.com.</p>
<p><b>Monday start time, kept on the record:</b> 8 AM CT per an earlier reading of United Pickleball and the PPA's <a href="https://x.com/PPAtour/status/2115563515494924594" target="_blank" rel="noopener">Oct 28 X post</a>. The PPA event page still listed 11 AM on November 7, 2026, and United Pickleball marked Monday completed. Tuesday to Saturday are listed at 11 AM CT and Championship Sunday at 10 AM CT. More on <a href="#qualifying">Monday qualifying</a> and <a href="#this-weekend">this weekend</a>.</p>
<p>Off the pro courts: live music runs on the Pickleball Boulevard Stage every day from November 1 to 7, with Clayton Mullen on Friday, November 6 from 6:30 to 8 PM, per {ext(UP_SCHED, "United Pickleball's schedule")}. {ext(KITCHEN, "The Kitchen")} has the full daily list of clinics and socials.</p>
<h2 id="how-to-watch">How to watch Pickleball Worlds 2026</h2>
<p>The short answer: <b>PickleballTV every day of the main draw</b> (Tuesday, November 3 to Sunday, November 8), plus the <b>Celebrity Pro-Am on Tennis Channel</b> on Thursday, November 5 at 7 PM CT. All times Central (CT), from the {ext(UP_PRO, "United Pickleball pro page")}; the {ext(PPA_WATCH, "PPA watch page")} lists the same windows in ET, one hour later. Windows can move.</p>
<div class="tbl"><table><thead><tr><th>Date</th><th>What's on</th><th>Where to watch</th><th>Time (CT)</th></tr></thead><tbody>{ow_watch_rows}</tbody></table></div>
<p><b>Draws and seeds:</b> the PPA released the draws on October 31 (see the PPA's {ext("https://www.youtube.com/watch?v=DtWX52IoO2c", "draw reveal show")}). Seeded main draws, from 64-player singles to 32-team doubles and mixed, are on the {ext(PPA_EV, "PPA event page")} and {ext(UP_PRO, "United Pickleball")}. We don't list seeds here until we can read them from an official seed list.</p>
<ul>
<li><b>PickleballTV, every day of the main draw:</b> Tue Nov 3 to Sat Nov 7 from 11 AM, ending 7 PM (6 PM on Thursday), and Championship Sunday 10 AM – 4 PM CT, per {ext(UP_PRO, "United Pickleball")} and the {ext(PPA_TV, "PPA TV schedule")}.</li>
<li><b>Celebrity Pro-Am on Tennis Channel:</b> the MUNICIPAL Celebrity Pickleball Showdown, headlined by Mark Wahlberg, is <b>Thursday, November 5, 7 – 9 PM CT</b> on Tennis Channel and PickleballTV, per the {ext(PPA_CELEB, "PPA announcement")} and the PPA watch page (8 – 10 PM ET).</li>
<li><b>Free channel vs the app:</b> {ext(PBTV, "PickleballTV")}'s free 24/7 channel is on Fubo, Samsung TV Plus, Roku, Fire TV and Plex and carries selected matches. Every court, replays and DVR need the paid app; the {ext(PBTV_IOS, "App Store listing")} lists $5.99 a month or $59.99 a year with a 30-day free trial.</li>
</ul>
<p>Our <a href="../guides/how-to-watch-pro-pickleball.html">how to watch pro pickleball guide</a> has the full week of windows, including the Nations Cup and USA Pickleball Nationals.</p>
<h2>Tickets</h2>
<p><b>Not a live checkout price.</b> {ext(UP_TIX, "United Pickleball's ticket page")}, re-read November 7, 2026, still prints the figures below and says they are Tixr data from <b>October 11, 2026</b>, fees included. The page also says prices vary by day and demand. The ranges in this table are that October 11 snapshot, not a cart total we checked on November 7. Confirm the current price on Tixr before you pay.</p>
<div class="tbl"><table><thead><tr><th>Ticket</th><th>October 11, 2026 Tixr figure</th></tr></thead><tbody>{ow_tix_rows}</tbody></table></div>
<p>A Grounds Pass covers the outer courts, including select pro matches; Courtside, Chair and VIP add reserved seats on Championship Court. Nations Cup tickets (October 30 to November 1) are sold separately; see our <a href="mlp-nations-cup-2026.html">Nations Cup guide</a>.</p>
<h2>Format, prize money and points</h2>
<p>The {ext(PPA_EV, "PPA Tour")} lists Worlds as a <b>PPA Major worth 3,000 ranking points</b> per division title, with a <b>total payout of $1,648,641</b> across five pro divisions, including appearance fees. {ext(UP_PRO, "United Pickleball")} lists single-elimination main draws: 64 players in men's and women's singles, 32 teams in men's and women's doubles, and 32 teams in mixed. The PPA Challenger Showdown runs alongside it from Thursday to Saturday, with eight 2027 PPA Tour contracts on the line.</p>
<h2>Notable entrants and defending champions</h2>
<p>The PPA says every No. 1 seed is entered, and its event page highlights <b>Anna Leigh Waters</b>, <b>Len Yang</b> and <b>Rachel Rohrabacher</b> in the draw. Full seeded draws are on the {ext(UP_PRO, "United Pickleball pro page")}. Defending champions, per the PPA:</p>
<div class="tbl"><table><thead><tr><th>Event</th><th>2025 champion</th></tr></thead><tbody>{ow_champ_rows}</tbody></table></div>
{ow_links}
{ow_faq_html}
{sources([("PPA Tour: Opendoor Pickleball World Championships 2026", PPA_EV, f"dates, points, payout, schedule, entrants, champions, checked {ow_checked}"),
          ("PPA Tour: At the event", PPA_TODAY, f"address, parking, first serve, checked {ow_checked}"),
          ("PPA Tour: Watch", PPA_WATCH, f"PickleballTV and Tennis Channel windows (ET), checked {ow_checked}"),
          ("PPA Tour: TV schedule", PPA_TV, f"Worlds windows (ET), checked {ow_checked}"),
          ("PPA Tour: MUNICIPAL Celebrity Pickleball Showdown", PPA_CELEB, "Nov 5, 7 p.m. CT, Tennis Channel"),
          ("United Pickleball: Pickleball Worlds 2026", UP_HOME, f"Oct 30 to Nov 8 week, checked {ow_checked}"),
          ("United Pickleball: Pro play", UP_PRO, f"draw sizes, CT windows, checked {ow_checked}"),
          ("United Pickleball: Week schedule", UP_SCHED, f"qualifiers Mon Nov 2 to Championship Sunday Nov 8, music, Nations Cup, checked October 31, 2026"),
          ("United Pickleball: Tickets", UP_TIX, "Tixr snapshot dated October 11, 2026, still printed when re-read November 7, 2026; not a live cart price"),
          ("Brookhaven Country Club: contact", BH_CONTACT, "club address 3333 Golfing Green Dr, read November 7, 2026"),
          ("City of Farmers Branch: Pickleball", FB_CITY, "venue address, neighborhood parking"),
          ("PickleballTV", PBTV, "free channel platforms"),
          ("PickleballTV on the App Store", PBTV_IOS, "app price and trial"),
          ("The Kitchen: 2026 Worlds schedule of events", KITCHEN, "daily programming, updated Oct 29, 2026")])}
<p class="ll1"><a href="../tournaments.html">All tournaments</a></p>'''
    page(OW_FN, "Pickleball Worlds 2026: Schedule & TV", ow,
         "Pickleball Worlds 2026 in CT: semifinals Sat Nov 7 (PickleballTV 11 AM–7 PM), Championship Sunday Nov 8 (first serve 10 AM; 4 PM is the broadcast window). Qualifying Mon Nov 2 is on record at 8 AM CT; the PPA page lists 11 AM.",
         fresh={"checked": OW_CHECKED, "days": OW_DAYS, "tix": OW_TIX, "champs": OW_CHAMPS, "faq": ow_faq, "event": ow_event, "weekend_bucket": ("sat" if build_day == _sat else "sun" if build_day == _sun else "after" if build_day > _sun else "before")},
         schema=[ow_event, ow_faq_ld], raw_title=True)
    # MLP Nations Cup page. Every fact below was read on the linked official pages (and the cited preview) on NC_CHECKED.
    # Results are listed only once official MLP / United Pickleball pages post them as final.
    NC_CHECKED = "2026-11-01"
    nc_checked = _dt.date.fromisoformat(NC_CHECKED).strftime("%B %-d, %Y")
    NC_UP = "https://worlds.unitedpickleball.com/nations-cup"
    NC_MLP = "https://www.majorleaguepickleball.co/"
    NC_MLP_ROSTERS = "https://majorleaguepickleball.co/news/groups-rosters-and-captains-announced-for-inaugural-mlp-nations-cup-hosted-at-brookhaven-country-club-oct-30-nov-1/"
    NC_MLP_SCHED = "https://majorleaguepickleball.co/news/match-schedule-for-mlp-nations-cup-released/"
    NC_PPA_WATCH = "https://www.ppatour.com/watch/"
    NC_YAHOO = "https://sports.yahoo.com/articles/inaugural-major-league-nations-cup-124924340.html"
    NC_X_USA = "https://x.com/MajorLeaguePB/status/2115883868964196757"
    NC_X_COSTUME = "https://x.com/MajorLeaguePB/status/2115858704926908872"
    NC_X_TIX = "https://x.com/MajorLeaguePB/status/2115843605742977322"
    NC_X_RAIN = "https://x.com/MajorLeaguePB/status/2116184782254334407"
    NC_TEAMS = [  # MLP roster announcement, September 24, 2026; Asia International swap per MLP / United Pickleball / Yahoo Sports
        ("A", "USA", "Johnny Goldberg", "Tyra Black, Anna Bright, Kate Fahey, Ben Johns, CJ Klinger, Will Howells"),
        ("A", "Canada", "Steve Deakin", "Victoria DiMuzio, Blaine Hovenier, Armaan Jiwa Mawji, Layne Sleeth, Ryan Torresin, Angie Walker"),
        ("A", "Europe - West", "Chris Cantino", "Judit Castillo, Helena Jansen, Will MacKinnon, Theo Platel, Estee Widdershoven, DJ Young"),
        ("A", "Asia Domestic", "Geoffrey Nguyen and Jeff Tsao", "Augie Ge, Milan Rane, Jonathan Truong, Zoey Wang, Jamie Wei, Len Yang"),
        ("B", "Asia International", "Madeleine Lim", "Rika Fujiwara, Lingwei Kong, Jimmy Liong, Tama Shimabukuro, Jack Wong, Macy Ybañez"),
        ("B", "Australia", "Sange Carter", "Sarah Burr, Chris Crouch, Sahra Dennehy, Mitch Hargreaves, Danni-Elle Townsend, George Wall"),
        ("B", "Europe - East", "Caleb Garrard", "Andrei Daescu, Arwid Dahlin, Ivan Jakovljevic, Lina Padegimaite, Tina Pisnik, Daria Walczak"),
        ("B", "Latin America", "Juan Manuel Benitez", "Nico Acevedo, Mari Humberg, Rafa Lenhard, Eric Oncins, Alexa Schull, Charlie Trevino"),
    ]
    # Match order: MLP schedule release (Sep 29). Start times: United Pickleball match list (CT), read NC_CHECKED.
    NC_SCHED = [
        ("Fri Oct 30", "10:00 AM", "Group B", "Australia vs Asia International"),
        ("Fri Oct 30", "11:30 AM", "Group B", "Europe - East vs Latin America"),
        ("Fri Oct 30", "1:00 PM", "Group A", "Europe - West vs Asia Domestic"),
        ("Fri Oct 30", "2:30 PM", "Group A", "Canada vs USA"),
        ("Fri Oct 30", "4:00 PM", "Group B", "Australia vs Europe - East"),
        ("Fri Oct 30", "5:30 PM", "Group A", "Asia Domestic vs Canada"),
        ("Sat Oct 31", "10:00 AM", "Group B", "Latin America vs Asia International"),
        ("Sat Oct 31", "11:30 AM", "Group A", "USA vs Europe - West"),
        ("Sat Oct 31", "1:00 PM", "Group B", "Asia International vs Europe - East"),
        ("Sat Oct 31", "2:30 PM", "Group B", "Latin America vs Australia"),
        ("Sat Oct 31", "4:00 PM", "Group A", "USA vs Asia Domestic"),
        ("Sat Oct 31", "5:30 PM", "Group A", "Europe - West vs Canada"),
        ("Sun Nov 1", "10:00 AM", "Semifinal 1", "Asia Domestic (Group A No. 2) vs Latin America (Group B No. 1)"),
        ("Sun Nov 1", "11:30 AM", "Semifinal 2", "USA (Group A No. 1) vs Europe East (Group B No. 2)"),
        ("Sun Nov 1", "2:00 PM", "Final", "Semifinal winners"),
    ]
    # Results: only matches marked Final on the United Pickleball match list (official MLP results) are listed. Winner listed first; game scores winner-first.
    NC_RESULTS_AS_OF = "5:03 PM"
    NC_X_FINAL = "https://x.com/MajorLeaguePB/status/2117008397656863145"
    NC_X_SF2 = "https://x.com/MajorLeaguePB/status/2116984380857999747"
    NC_RESULTS = [  # (day, group, winner, loser, [(game, winner pts, loser pts), ...], games won-lost)
        ("Fri Oct 30", "Group B", "Australia", "Asia International", [("W", 11, 9), ("M", 12, 14), ("MX1", 11, 3), ("MX2", 11, 7)], "3-1"),
        ("Fri Oct 30", "Group B", "Europe East", "Latin America", [("W", 11, 6), ("M", 11, 7), ("MX1", 11, 8)], "3-0"),
        ("Fri Oct 30", "Group A", "Asia Domestic", "Europe West", [("W", 4, 11), ("M", 11, 9), ("MX1", 11, 1), ("MX2", 11, 9)], "3-1"),
        ("Fri Oct 30", "Group A", "USA", "Canada", [("W", 5, 11), ("M", 11, 4), ("MX1", 11, 0), ("MX2", 11, 1)], "3-1"),
        ("Fri Oct 30", "Group B", "Australia", "Europe East", [("W", 11, 9), ("M", 11, 2), ("MX1", 7, 11), ("MX2", 11, 4)], "3-1"),
        ("Fri Oct 30", "Group A", "Asia Domestic", "Canada", [("W", 12, 10), ("M", 11, 7), ("MX1", 11, 2)], "3-0"),
        ("Sat Oct 31", "Group B", "Latin America", "Asia International", [("W", 11, 8), ("M", 11, 5), ("MX1", 11, 4)], "3-0"),
        ("Sat Oct 31", "Group A", "USA", "Europe West", [("W", 11, 5), ("M", 11, 1), ("MX1", 11, 2)], "3-0"),
        ("Sat Oct 31", "Group B", "Europe East", "Asia International", [("W", 11, 2), ("M", 7, 11), ("MX1", 11, 4), ("MX2", 11, 7)], "3-1"),
        ("Sat Oct 31", "Group B", "Latin America", "Australia", [("W", 12, 10), ("M", 11, 2), ("MX1", 11, 5)], "3-0"),
        ("Sat Oct 31", "Group A", "USA", "Asia Domestic", [("W", 13, 11), ("M", 6, 11), ("MX1", 12, 14), ("MX2", 11, 4), ("DB", 21, 18)], "3-2"),
        ("Sat Oct 31", "Group A", "Europe West", "Canada", [("W", 11, 3), ("M", 2, 11), ("MX1", 12, 10), ("MX2", 11, 6)], "3-1"),
        ("Sun Nov 1", "Semifinal 1", "Latin America", "Asia Domestic", [("W", 11, 3), ("M", 9, 11), ("MX1", 11, 3), ("MX2", 11, 3)], "3-1"),
        ("Sun Nov 1", "Semifinal 2", "USA", "Europe East", [("W", 11, 3), ("M", 11, 6), ("MX1", 12, 14), ("MX2", 11, 7)], "3-1"),
        ("Sun Nov 1", "Final", "USA", "Latin America", [("W", 11, 9), ("M", 11, 1), ("MX1", 11, 6)], "3-0"),
    ]
    # Not final at NC_RESULTS_AS_OF (United Pickleball match list): (start CT, group, match, status)
    NC_PENDING = []  # all 12 group matches, both semifinals and the final marked Final (checked Nov 1, 5:03 PM CT)
    # Standings: United Pickleball "Two pools of four" tables (official MLP results), copied in the order shown, read Oct 31, 8:40 PM CT; unchanged on recheck Nov 1 at NC_RESULTS_AS_OF CT. Pool 1 = Group A, Pool 2 = Group B.
    NC_STAND = {"Pool 1 (Group A)": [("USA", 3, 0, "+6", "+52"), ("Asia Domestic", 2, 1, "+4", "+17"), ("Europe West", 1, 2, "−3", "−26"), ("Canada", 0, 3, "−7", "−43")],
                "Pool 2 (Group B)": [("Latin America", 2, 1, "+3", "+21"), ("Europe East", 2, 1, "+3", "+14"), ("Australia", 2, 1, "+1", "+9"), ("Asia International", 0, 3, "−7", "−44")]}
    NC_TV = [("Fri Oct 30", "Pool play", "10 AM – 7 PM CT", "11 AM – 8 PM ET"),
             ("Sat Oct 31", "Pool play", "10 AM – 7 PM CT", "11 AM – 8 PM ET"),
             ("Sun Nov 1", "Semifinals", "10 AM – 1 PM CT", "11 AM – 2 PM ET"),
             ("Sun Nov 1", "Final", "2 – 3:30 PM CT", "3 – 4:30 PM ET")]
    nc_team_rows = "".join(f'<tr><td>{e(g)}</td><th scope="row">{e(t)}</th><td>{e(c)}</td><td>{e(r)}</td></tr>' for g, t, c, r in NC_TEAMS)
    nc_sched_rows = "".join(f'<tr><th scope="row">{e(d)}</th><td>{e(t)}</td><td>{e(s)}</td><td>{"<b>" + e(m) + "</b>" if "USA" in m else e(m)}</td></tr>' for d, t, s, m in NC_SCHED)
    nc_tv_rows = "".join(f'<tr><th scope="row">{e(d)}</th><td>{e(w)}</td><td>{e(ct)}</td><td>{e(et)}</td></tr>' for d, w, ct, et in NC_TV)
    def nc_res_rows(day):
        return "".join(f'<tr><td>{e(g)}</td><th scope="row">{e(w)} def. {e(l)}, {e(gs)}</th><td>{e(", ".join(f"{n} {x}-{y}" for n, x, y in games))}</td></tr>' for d, g, w, l, games, gs in NC_RESULTS if d == day)
    nc_pending_rows = "".join(f'<li>{e(t)} CT ({e(g)}): {"<b>" + e(m) + "</b>" if "USA" in m else e(m)}, {e(st)} when we checked</li>' for t, g, m, st in NC_PENDING)
    nc_stand_html = "".join(f'<h3>{e(p)}</h3><div class="tbl"><table><thead><tr><th>Team</th><th>W</th><th>L</th><th>Game diff.</th><th>Point diff.</th></tr></thead><tbody>' + "".join(f'<tr><th scope="row">{e(t)}</th><td>{w}</td><td>{l}</td><td>{e(gd)}</td><td>{e(pd)}</td></tr>' for t, w, l, gd, pd in rows) + "</tbody></table></div>" for p, rows in NC_STAND.items())
    nc_faq = [
        ("When is the MLP Nations Cup 2026?",
         "Friday, October 30 to Sunday, November 1, 2026, at Brookhaven Country Club, 3333 Golfing Green Dr, Farmers Branch, Texas, the address on the club's contact page. United Pickleball's Nations Cup page prints 3334 Golfing Green Drive. Play started at 10 a.m. CT each day, and the final was Sunday, November 1 at 2 p.m. CT."),
        ("How can I watch the MLP Nations Cup 2026?",
         "MLP says all matches are available on PickleballTV and the PickleballTV app, and United Pickleball says Championship Court matches are livestreamed on PickleballTV. Coverage runs 10 a.m. to 7 p.m. CT on Friday and Saturday, with semifinals 10 a.m. to 1 p.m. CT and the final 2 to 3:30 p.m. CT on Sunday."),
        ("Who is on Team USA at the MLP Nations Cup?",
         "MLP lists Tyra Black, Anna Bright, Kate Fahey, Ben Johns, CJ Klinger and Will Howells, with captain Johnny Goldberg. Anna Leigh Waters is not on the roster."),
        ("When does Team USA play?",
         "Team USA won Group A at 3-0, beating Canada 3-1, Europe - West 3-0 and Asia Domestic 3-2 in a DreamBreaker. On Sunday, November 1 it beat Europe East 3-1 in the semifinal and Latin America 3-0 in the final. Champion: USA."),
        ("How does the MLP Nations Cup format work?",
         "Eight teams of six pros, 48 players in all, play MLP's coed team format in two groups of four. Each team plays the other three in its group on Friday and Saturday. The top two in each group reach Sunday's semifinals, where each group winner plays the other group's runner-up, and the winners meet in the final."),
        ("Are Nations Cup tickets the same as PPA Worlds tickets?",
         "No. United Pickleball says Nations Cup tickets are sold separately from Worlds week, on Tixr. MLP said on October 29 that last-minute tickets start at $25. Doors open one hour before the first matches."),
        ("Who won the MLP Nations Cup 2026?",
         "Team USA. USA beat Latin America 3-0 in the final on Sunday, November 1, 2026 (11-9, 11-1, 11-6), per the official MLP results on United Pickleball. In the semifinals, Latin America beat Asia Domestic 3-1 and USA beat Europe East 3-1."),
        ("Who was in the Nations Cup semifinals?",
         "USA, Asia Domestic, Latin America and Europe East. Pool play finished Saturday night: the official final tables show USA (3-0) and Asia Domestic (2-1) as the top two in Pool 1 (Group A), and Latin America and Europe East (both 2-1, ahead of Australia, also 2-1, on game and point differential) as the top two in Pool 2 (Group B). Semifinal 1 was Asia Domestic vs Latin America on Sunday, November 1 at 10 a.m. CT (Latin America won 3-1). Semifinal 2 was USA vs Europe East at 11:30 a.m. CT (USA won 3-1). The final was at 2 p.m. CT (USA beat Latin America 3-0), all on PickleballTV."),
        ("Where can I see Nations Cup results?",
         "United Pickleball's Nations Cup page posts the match list and pool standings from the official MLP results, and live scores and standings are on majorleaguepickleball.co during the event. Our standings and results section is dated with the time we last read them."),
    ]
    nc_faq_html, nc_faq_ld = faq(nc_faq)
    nc_place = {"@type": "Place", "name": "Brookhaven Country Club",
                "address": {"@type": "PostalAddress", "streetAddress": "3333 Golfing Green Dr", "addressLocality": "Farmers Branch",
                            "addressRegion": "TX", "postalCode": "75234", "addressCountry": "US"}}
    nc_event = {"@type": "SportsEvent", "name": "MLP Nations Cup 2026", "startDate": "2026-10-30T10:00:00-05:00", "endDate": "2026-11-01",
                "description": "The inaugural MLP Nations Cup, October 30 to November 1, 2026, at Brookhaven Country Club, 3333 Golfing Green Dr, Farmers Branch, Texas. Eight regional pro teams played Major League Pickleball's coed format. Team USA won the final, beating Latin America 3-0 on November 1. endDate is the last published day, with no clock time for the final ball.",
                "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
                "sport": "Pickleball", "url": NC_UP, "location": nc_place,
                "organizer": {"@type": "SportsOrganization", "name": "Major League Pickleball", "url": NC_MLP},
                "competitor": [{"@type": "SportsTeam", "name": f"Team {t}"} for _, t, _, _ in NC_TEAMS],
                "offers": {"@type": "Offer", "url": NC_UP}}
    nations = f'''<h1>MLP Nations Cup 2026: standings, results, schedule and how to watch</h1>
<p class="meta">Facts checked {nc_checked} against MLP's official roster and schedule announcements, the United Pickleball Nations Cup page and the PPA Tour watch page. All times Central (CT) unless noted. Times and rosters can change, so confirm on the official pages.</p>
<h2>The basics</h2>
<p>The inaugural <b>MLP Nations Cup</b> was <b>Friday, October 30 to Sunday, November 1, 2026</b> at <b>Brookhaven Country Club</b>, 3333 Golfing Green Dr, <b>Farmers Branch, Texas</b>. That is the address on the {ext(BH_CONTACT, "club's contact page")} (read November 7, 2026). {ext(NC_UP, "United Pickleball's Nations Cup page")} prints 3334 Golfing Green Drive; this page uses the club's number. United Pickleball called the event the official kickoff to the Opendoor Pickleball World Championships. Eight regional teams of six pros, <b>48 players</b> in all, played Major League Pickleball's coed team format. <b>Team USA won</b>, beating Latin America 3-0 in the final on Sunday, November 1 at 2 PM CT.</p>
<h2>MLP Nations Cup standings and results</h2>
<p class="meta">Final results. Standings and results are from the official MLP results on the {ext(NC_UP, "United Pickleball Nations Cup page")}; only matches marked Final are listed. For anything newer, see live scores on {ext(NC_MLP, "majorleaguepickleball.co")}.</p>
<p>Pool play is complete: all 12 group matches are marked Final. The top two in each pool reached Sunday's semifinals: <b>USA</b> and <b>Asia Domestic</b> from Pool 1, <b>Latin America</b> and <b>Europe East</b> from Pool 2. Standings are copied in the order the official table shows them; Pool 2's three 2-1 teams are separated by game and point differential, which knocked out Australia. USA then won the tournament.</p>
{nc_stand_html}
<p>Game key: W women's doubles, M men's doubles, MX mixed doubles, DB DreamBreaker. Game scores are listed winner first, from the official match list.</p>
<h3>Nations Cup pickleball results: Championship Sunday (November 1)</h3>
<div class="tbl"><table><thead><tr><th>Round</th><th>Result</th><th>Game scores</th></tr></thead><tbody>{nc_res_rows("Sun Nov 1")}</tbody></table></div>
<p><b>Team USA won the first MLP Nations Cup</b>, beating Latin America 3-0 in the final (11-9, 11-1, 11-6), per the official match list and {ext(NC_X_FINAL, "MLP")}.</p>
<h3>Nations Cup pickleball results: day 2 (Saturday, October 31)</h3>
<div class="tbl"><table><thead><tr><th>Group</th><th>Result</th><th>Game scores</th></tr></thead><tbody>{nc_res_rows("Sat Oct 31")}</tbody></table></div>
<p>Team USA beat Asia Domestic 3-2 in a DreamBreaker (21-18) to finish 3-0 and top Pool 1.</p>
<h3>Nations Cup pickleball results: day 1 (Friday, October 30)</h3>
<div class="tbl"><table><thead><tr><th>Group</th><th>Result</th><th>Game scores</th></tr></thead><tbody>{nc_res_rows("Fri Oct 30")}</tbody></table></div>
<p>Rain moved Friday's opener indoors with a {ext(NC_X_RAIN, "10:30 AM CT target start")}.</p>
<h2>Sunday, November 1: Nations Cup semifinals and final</h2>
<ul><li><b>Semifinal 1</b> (10:00 AM CT): Latin America def. Asia Domestic 3-1 (W 11-3, M 9-11, MX1 11-3, MX2 11-3)</li><li><b>Semifinal 2</b> (11:30 AM CT): <b>USA def. Europe East 3-1</b> (W 11-3, M 11-6, MX1 12-14, MX2 11-7), per the official match list and {ext(NC_X_SF2, "MLP")}</li><li><b>Final</b> (2:00 PM CT): <b>USA def. Latin America 3-0</b> (W 11-9, M 11-1, MX1 11-6). <b>Champion: USA.</b></li></ul>
<p>All three Sunday matches are marked Final on the {ext(NC_UP, "United Pickleball match list")} (official MLP results).</p>
<h2>Schedule</h2>
<p>Every match is on Championship Court. Match order is from {ext(NC_MLP_SCHED, "MLP's schedule release")}, and start times are from the {ext(NC_UP, "United Pickleball match list")}. Team USA matches are in bold.</p>
<div class="tbl"><table><thead><tr><th>Day</th><th>Start (CT)</th><th>Round</th><th>Match</th></tr></thead><tbody>{nc_sched_rows}</tbody></table></div>
<h2>How to watch Nations Cup pickleball</h2>
<p>MLP says <b>all matches are available on PickleballTV and the PickleballTV app</b>. United Pickleball says Championship Court matches are livestreamed on PickleballTV. These are the coverage windows from {ext(NC_UP, "United Pickleball")} (CT) and the {ext(NC_PPA_WATCH, "PPA Tour watch page")} (ET):</p>
<div class="tbl"><table><thead><tr><th>Day</th><th>Coverage</th><th>Central</th><th>Eastern</th></tr></thead><tbody>{nc_tv_rows}</tbody></table></div>
<p>Neither page lists any other TV broadcast, such as Tennis Channel, for the Nations Cup. For PickleballTV free vs paid and the rest of Worlds week, see <a href="../guides/how-to-watch-pro-pickleball.html">how to watch pro pickleball</a>.</p>
<h2>Team USA</h2>
<p>Team USA plays in Group A, with captain <b>Johnny Goldberg</b>. MLP's roster: <b>Ben Johns, CJ Klinger, Will Howells, Tyra Black, Anna Bright and Kate Fahey</b>. {ext(NC_X_USA, "MLP notes")} that St. Louis Shock teammates Bright and Fahey reunite on the USA squad. {ext(NC_YAHOO, "Yahoo Sports")} points out that <b>Anna Leigh Waters</b> is not on the team.</p>
<ul><li>Fri Oct 30, 2:30 PM CT: USA def. Canada 3-1</li><li>Sat Oct 31, 11:30 AM CT: USA def. Europe - West 3-0</li><li>Sat Oct 31, 4:00 PM CT: USA def. Asia Domestic 3-2 (DreamBreaker 21-18)</li><li>Sun Nov 1, 11:30 AM CT: USA def. Europe East 3-1 (semifinal)</li><li>Sun Nov 1, 2:00 PM CT: USA def. Latin America 3-0 (final), Nations Cup champions</li></ul>
<h2>Format</h2>
<p>The eight teams were split into two groups of four. Each team played the other three in its group across Friday and Saturday. The top two in each group advanced to Sunday's single-elimination bracket. Semifinal 1 was the Group A runner-up against the Group B winner, and Semifinal 2 was the Group A winner against the Group B runner-up. The two winners met in the final. USA won.</p>
<h2>Teams and rosters</h2>
<p>Groups, captains and players are from {ext(NC_MLP_ROSTERS, "MLP's September 24 roster announcement")}. Tama Shimabukuro has since replaced Hien Truong on Asia International, per the United Pickleball team list and Yahoo Sports. United Pickleball's team list (read {nc_checked}) also omits Ryan Torresin for Canada and Sarah Burr and Mitch Hargreaves for Australia. MLP hasn't announced a change, so check the official pages before match day.</p>
<div class="tbl"><table><thead><tr><th>Group</th><th>Team</th><th>Captain</th><th>Players</th></tr></thead><tbody>{nc_team_rows}</tbody></table></div>
<p>Want to see what the pros play? The <a href="../pro-paddles.html">pro paddles page</a> lists each player's paddle from their official PPA profile.</p>
<h2>Going in person</h2>
<p>Nations Cup tickets are sold separately from Worlds week, on Tixr. {ext(NC_X_TIX, "MLP said on October 29")} that last-minute tickets start at $25. United Pickleball lists a Courtside Pass (bleacher seating, first come, first served) and a VIP Pass. Doors open one hour before the first matches. Outside food and drink aren't allowed, and filming matches isn't permitted without MLP's written approval. On Saturday, October 31, {ext(NC_X_COSTUME, "MLP is holding a Halloween costume contest")} for fans, with prizes for the top 3 from DoorDash and VIP ticket upgrades for 10 more fans.</p>
<h2>Next up: PPA Worlds, November 2 to 8</h2>
<p>The PPA Tour's Opendoor Pickleball World Championships follow at the same venue from <b>November 2 to 8</b>, per United Pickleball. See our <a href="opendoor-pickleball-world-championships.html#this-weekend">Pickleball World Championships 2026 page</a> for the published weekend windows (semifinals November 7, Championship Sunday November 8; the lead there follows the build date), plus parking and the day-by-day schedule in CT. PPA pro qualifying was <b>Monday, November 2</b>. The first-serve time on the record is 8 AM CT from an earlier United Pickleball reading and the PPA's Oct 28 X post; the PPA event page still listed 11 AM on November 7, 2026.</p>
<p class="watch"><a href="opendoor-pickleball-world-championships.html#how-to-watch">Next up: Pickleball Worlds 2026 — how to watch →</a></p>
<h2>Gear before you go</h2>
{money_links()}
{nc_faq_html}
{sources([("Major League Pickleball: Groups, rosters and captains announced", NC_MLP_ROSTERS, "groups, captains, rosters, format; September 24, 2026"),
          ("Major League Pickleball: Match schedule released", NC_MLP_SCHED, "match order, Sunday times, PickleballTV; September 29, 2026"),
          ("United Pickleball: MLP Nations Cup", NC_UP, f"venue, match times, coverage windows, team list, tickets; read {nc_checked}"),
          ("PPA Tour: Watch pro pickleball", NC_PPA_WATCH, f"PickleballTV windows in ET; read {nc_checked}"),
          ("Yahoo Sports (Forbes): Inaugural Major League Nations Cup kicks off Worlds week", NC_YAHOO, "rosters, roster changes, Anna Leigh Waters not playing; by Todd Boss, October 28, 2026"),
          ("@MajorLeaguePB on X: Bright and Fahey reunite for USA", NC_X_USA, "October 29, 2026"),
          ("@MajorLeaguePB on X: tickets from $25", NC_X_TIX, "October 29, 2026"),
          ("@MajorLeaguePB on X: Halloween costume contest", NC_X_COSTUME, "October 29, 2026"),
          ("@MajorLeaguePB on X: rain moves first match indoors", NC_X_RAIN, "October 30, 2026"),
          ("United Pickleball: Nations Cup match list and pool standings (official MLP results)", NC_UP, f"pool standings, semifinal and final results; read November 1, 2026, {NC_RESULTS_AS_OF} CT"),
          ("@MajorLeaguePB on X: USA beats Europe East 3-1 to reach the final", NC_X_SF2, "November 1, 2026"),
          ("@MajorLeaguePB on X: USA are the 2026 Nations Cup champions", NC_X_FINAL, "November 1, 2026"),
          ("Major League Pickleball", NC_MLP, "live scores and standings")])}
<p><a href="../tournaments.html">All tournaments</a> · <a href="opendoor-pickleball-world-championships.html">PPA Worlds 2026</a> · <a href="../guides/how-to-watch-pro-pickleball.html">How to watch pro pickleball</a></p>'''
    page("events/mlp-nations-cup-2026.html", "MLP Nations Cup 2026 Standings & Results", nations,
         "MLP Nations Cup 2026 final results: USA beat Latin America 3-0 to win the first Nations Cup. Semifinal scores, final pool standings and every group result.",
         fresh={"checked": NC_CHECKED, "teams": NC_TEAMS, "sched": NC_SCHED, "tv": NC_TV, "results": NC_RESULTS, "pending": NC_PENDING, "stand": NC_STAND, "faq": nc_faq, "address": "3333 Golfing Green Dr"},
         schema=[nc_event, nc_faq_ld], raw_title=True)
    # USA Pickleball Nationals page. Every fact below was read on the official Nationals pages on UN_CHECKED.
    UN_CHECKED = "2026-10-27"
    un_checked = _dt.date.fromisoformat(UN_CHECKED).strftime("%B %-d, %Y")
    UN_HOME = "https://usapickleballnationals.com/"
    UN_TIX = "https://usapickleballnationals.com/tickets/"
    UN_SCHED = "https://usapickleballnationals.com/schedule/"
    UN_LIVE = "https://usapickleballnationals.com/livestream/"
    UN_FAQ = "https://usapickleballnationals.com/faqs/"
    UN_NEWS = "https://usapickleball.org/usap-news/nationals/usa-pickleball-national-championships-return-to-barnes-tennis-center-in-2026/"
    UN_DAYS = [
        ("Sat Oct 31", "Junior boys' and girls' doubles, APP Selkirk U.S. Collegiate Series Championships, wheelchair coed doubles, mixed doubles 65-85+"),
        ("Sun Nov 1", "Junior mixed doubles and singles, Collegiate Series Championships, wheelchair coed singles, men's doubles 65-80+, women's singles 65-80+"),
        ("Mon Nov 2", "Wheelchair hybrid doubles, men's singles 65-80+, women's doubles 65-80+"),
        ("Tue Nov 3", "Mixed doubles 50-64; Concert on the Court, 4:30 to 7:30 PM (separate ticket)"),
        ("Wed Nov 4", "Men's doubles 50-64, women's singles 50-64; pro mixed doubles, men's doubles and men's singles round of 32"),
        ("Thu Nov 5", "Men's singles 50-64, women's doubles 50-64; pro round of 16 in all five pro events"),
        ("Fri Nov 6", "Mixed doubles 19-49"),
        ("Sat Nov 7", "Women's singles 19-49, men's doubles 19-49; Champion and Masters pro doubles; pro men's doubles and men's singles semifinals"),
        ("Sun Nov 8", "Women's doubles 19-49, men's singles 19-49; Masters pro singles; gold and bronze medal matches in all five pro events"),
    ]
    UN_TIX_ROWS = [
        ("General Admission", "Free", "Every day, Oct 31 to Nov 8. Open Championship Court seating through Nov 3, then bleachers only from Nov 4."),
        ("Championship Court presented by QVC", "$20 Wednesday, $49 Thursday to Sunday", "Reserved Championship Court seating, Nov 4 to Nov 8"),
        ("VIP", "$139", "Reserved VIP seating on Championship Court, VIP Lounge, lite bites, four drink tickets"),
        ("Concert on the Court (Tue Nov 3)", "$10 GA, $60 VIP Experience", "Event entry only, not full-day Nationals admission"),
        ("On-site parking", "$50 per day", "Limited, no reentry, no RVs"),
        ("Off-site shuttle", "Free parking, $10 per group per day", "Lot just east of SeaWorld; shuttles about every 15 minutes from 6 AM"),
    ]
    un_day_rows = "".join(f'<tr><th scope="row">{e(d)}</th><td>{e(w)}</td></tr>' for d, w in UN_DAYS)
    un_tix_rows = "".join(f'<tr><th scope="row">{e(t)}</th><td>{e(p)}</td><td>{e(n)}</td></tr>' for t, p, n in UN_TIX_ROWS)
    un_faq = [
        ("When and where are the 2026 USA Pickleball National Championships?",
         "October 31 to November 8, 2026, at Barnes Tennis Center, 4490 West Point Loma Blvd., San Diego, California. USA Pickleball calls it the 2026 Oceanview USA Pickleball National Championships."),
        ("How can I watch USA Pickleball Nationals 2026 online?",
         "The official Nationals site says every match is livestreamed and recorded by VS Sports, so you can watch live or rewatch match recordings."),
        ("Is it free to watch Nationals in person?",
         "Yes. General Admission is free every day, but every non-player needs a single-day ticket for each day. Reserved Championship Court seats cost $20 on Wednesday and $49 Thursday to Sunday, and VIP is $139."),
        ("When are the pro medal matches at Nationals 2026?",
         "The official schedule lists pro men's doubles and men's singles semifinals on Saturday, November 7, and gold and bronze medal matches in pro mixed, men's and women's doubles and singles on Sunday, November 8."),
        ("Where do I park for Nationals?",
         "On-site parking at Barnes Tennis Center is $50 per day with no reentry. Or park free at the off-site lot just east of SeaWorld and ride the shuttle for $10 per group per day. All point-of-sale locations at the event are cashless."),
    ]
    un_faq_html, un_faq_ld = faq(un_faq)
    un_event = {"@type": "SportsEvent", "name": "2026 Oceanview USA Pickleball National Championships",
                "startDate": "2026-10-31", "endDate": "2026-11-08", "url": UN_HOME,
                "eventAttendanceMode": "https://schema.org/MixedEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled",
                "organizer": {"@type": "Organization", "name": "USA Pickleball", "url": "https://usapickleball.org/"},
                "location": {"@type": "Place", "name": "Barnes Tennis Center",
                             "address": {"@type": "PostalAddress", "streetAddress": "4490 W Point Loma Blvd", "addressLocality": "San Diego", "addressRegion": "CA", "postalCode": "92107", "addressCountry": "US"}},
                "offers": {"@type": "Offer", "url": UN_TIX, "price": "0", "priceCurrency": "USD", "name": "General Admission"}}
    nationals = f'''<h1>USA Pickleball Nationals 2026: schedule, tickets and how to watch</h1>
<p class="meta">From the official USA Pickleball Nationals site. Checked {un_checked}. Match times, courts and brackets come out closer to play, so confirm on the official pages.</p>
<h2>The basics</h2>
<p>The <b>2026 Oceanview USA Pickleball National Championships</b> run <b>Saturday, October 31 to Sunday, November 8</b> at <b>Barnes Tennis Center in San Diego</b>, the second straight year there, per {ext(UN_NEWS, "USA Pickleball")}. Play is spread across 54 courts, with junior, collegiate, amateur, wheelchair and pro divisions. Amateur players qualify through Golden Ticket tournaments and USA Pickleball's Tiered Point System.</p>
<h2>How to watch online</h2>
<p>The {ext(UN_LIVE, "official livestream page")} says every match is livestreamed and recorded by <b>VS Sports</b>, so you can follow players live or catch up on recordings later. Individual match times are posted through Pickleball Den closer to play, per the {ext(UN_FAQ, "Nationals FAQ")}.</p>
<p>Same week, different event: the Opendoor Pickleball World Championships run November 2 to 8 in Farmers Branch, Texas. See our <a href="opendoor-pickleball-world-championships.html">PPA Worlds 2026 guide</a> and <a href="mlp-nations-cup-2026.html">MLP Nations Cup 2026 how to watch</a>.</p>
<h2>Day-by-day schedule</h2>
<p>Divisions by day from the {ext(UN_SCHED, "official schedule")}:</p>
<div class="tbl"><table><thead><tr><th>Day</th><th>Who plays</th></tr></thead><tbody>{un_day_rows}</tbody></table></div>
<h2>Tickets and parking</h2>
<p>Prices from the {ext(UN_TIX, "official tickets page")}. Every non-player needs a single-day ticket for each day, children 5 and under get in free, all sales are final, and no outside food or drink is allowed except water. Players get venue access on the days they compete.</p>
<div class="tbl"><table><thead><tr><th>Ticket</th><th>Price</th><th>What you get</th></tr></thead><tbody>{un_tix_rows}</tbody></table></div>
<p>The event is cashless, including parking, the box office and concessions. Groups of 30 or more and military visitors can email tickets@usapickleball.org about discounts.</p>
<h2>Gear before you go</h2>
{money_links()}
{un_faq_html}
{sources([("USA Pickleball Nationals", UN_HOME, f"dates, venue, qualifying, checked {un_checked}"),
          ("Nationals schedule", UN_SCHED, f"divisions by day, checked {un_checked}"),
          ("Nationals tickets", UN_TIX, f"ticket prices, parking, shuttle, checked {un_checked}"),
          ("Nationals livestream", UN_LIVE, "VS Sports livestream and recordings"),
          ("Nationals FAQs", UN_FAQ, "courts, match times, cashless venue"),
          ("USA Pickleball: Nationals return to Barnes Tennis Center in 2026", UN_NEWS, "venue announcement")])}
<p><a href="../tournaments.html">All tournaments</a> · <a href="opendoor-pickleball-world-championships.html">PPA Worlds 2026</a> · <a href="mlp-nations-cup-2026.html">MLP Nations Cup 2026</a></p>'''
    page("events/usa-pickleball-nationals-2026.html", "USA Pickleball Nationals 2026: schedule, tickets and how to watch", nationals,
         "USA Pickleball Nationals 2026 runs Oct 31 to Nov 8 at Barnes Tennis Center, San Diego: VS Sports livestream, day-by-day schedule, pro medal matches, free GA tickets and parking.",
         fresh={"checked": UN_CHECKED, "days": UN_DAYS, "tix": UN_TIX_ROWS, "faq": un_faq},
         schema=[un_event, un_faq_ld])
