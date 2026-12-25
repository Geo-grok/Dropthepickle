"""Paddle tuning guide: /guides/pickleball-paddle-tuning.

Placement effects come from the linked guides and one published test (Pickleball Central, 2023). Rules come from the
USA Pickleball rulebook and equipment manual and the UPA-A specifications. All read on CHECKED.
We did not test any setup. The only math of our own is unit conversion.
"""
import datetime as _dt

CHECKED = "2026-12-25"
PCENTRAL = "https://pickleballcentral.com/blog/lab-breakdown-ultimate-guide-to-using-weighted-tape/"
PEFFECT = "https://pickleballeffect.com/resources/paddle-tuning-guide/"
KITCHEN = "https://thekitchenpickle.com/blogs/gear/pickleball-paddle-weight-guide-add-more-power-stability-hand-speed/"
E1124 = "https://11six24.com/blogs/pickleball/where-to-put-tungsten-tape-on-a-pickleball-paddle"
RULES27 = "https://usapickleball.org/wp-content/uploads/usa-pickleball-official-rulebook-2027.pdf"
ESM = "https://equipment.usapickleball.org/docs/Equipment-Standards-Manual.pdf"
USAP_WT = "https://usapickleball.org/ref-notices/aftermarket-paddle-weights-and-aftermarket-grip-aids/"
UPAA = "https://upaa.unitedpickleball.com/wp-content/uploads/2026/07/UPA-A-Paddle-Specifications-and-Testing-Requirements-V26.6-7.28.26.pdf"
EPA = "https://www.epa.gov/lead/protect-your-family-sources-lead"
CRBN = "https://crbnpickleball.com/pages/resource-center"
JOOLA = "https://joola.com/pages/warranty"

# PCENTRAL: one VERSIX RAW, 0.2 oz of tape per side, HEAD 4-in-1 machine.
TEST = [("No tape", 86.8, 6.1), ("Throat and bottom corners", 87.9, 6.7), ("Sides (3 and 9 o'clock)", 90.3, 6.9), ("Top corners", 94.3, 6.7)]
OZ = 28.3495

FAQ = [
    ("Is lead tape legal in pickleball?",
     "Yes. USA Pickleball's 2027 rulebook lists weighted tape as an allowed alteration (Rule 3.D.4.b). Tape on the paddle face can't reach more than 0.5 inch inside the outer edge, or inside the edge guard if there is one. The paddle still has to meet every other spec."),
    ("Where should I put lead tape on my pickleball paddle?",
     "Start with your goal. The sides at 3 and 9 o'clock add the most stability on off-center hits. The top adds the most power but slows your hands. The throat and bottom corners add stability with little extra swing weight."),
    ("How much weight should I add to a pickleball paddle?",
     "Start small. Pickleball Effect says a few grams is enough to feel and that most of its own setups add 5 to 6 grams in total. For the sides, it suggests 2 to 3 grams on each side. Change one thing at a time."),
    ("Is tungsten tape better than lead tape?",
     "A gram is a gram, so either one adds the same weight in the same spot. Tungsten is lead-free, which makes it safer to handle, and it is denser, so a strip can be more compact. Lead tape is cheap and easy to cut."),
    ("Does adding lead tape void a paddle warranty?",
     "It depends on the brand. CRBN says edge guard weights, overgrips and edge guard tape won't affect its warranty. JOOLA excludes paddles modified by anyone it hasn't authorized, and its warranty page doesn't mention weighted tape. Ask the maker before you add any."),
    ("Is there a weight limit for pickleball paddles?",
     "USA Pickleball has no paddle weight limit. UPA-A, which sets paddle specs for pro events such as the PPA Tour and MLP, caps a paddle at 10 ounces, including the grip and any added weight."),
]


def make_page(page, e, faq, sources, money_links, more):
    checked = _dt.date.fromisoformat(CHECKED).strftime("%B %-d, %Y")
    faq_html, faq_ld = faq(FAQ)
    x = lambda u, t: f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'
    b_sw, b_tw = TEST[0][1:]
    diff = lambda v, b: "" if v == b else f" (+{v - b:.1f})"
    test_rows = "".join(f'<tr><th scope="row">{e(n)}</th><td>{s}{diff(s, b_sw)}</td><td>{t}{diff(t, b_tw)}</td></tr>' for n, s, t in TEST)
    gram_rows = "".join(f'<tr><th scope="row">{g} g</th><td>{g * 2} in</td><td>{g} in</td><td>{2 * g} g ({2 * g / OZ:.2f} oz)</td></tr>' for g in (1, 2, 3))
    body = f'''<h1>Pickleball paddle tuning: where to put lead or tungsten tape</h1>
<p class="meta">Placement advice comes from the linked guides, and rules from USA Pickleball and UPA-A. All read {checked}. We didn't test these setups ourselves.</p>
<h2>The short answer</h2>
<ul>
<li><b>Paddle twists on mishits?</b> Add tape to the sides, at 3 and 9 o'clock.</li>
<li><b>Want more power?</b> Add a little at the top. Your hands will be slower.</li>
<li><b>Want stability but keep fast hands?</b> Use the throat and bottom corners.</li>
<li><b>Feels head-heavy?</b> Add weight at the end of the handle.</li>
<li><b>How much?</b> Start with 2 to 3 grams on each side, then play before you add more.</li>
<li><b>Is it legal?</b> Yes, if the tape stays near the edge. <a href="#rules">See the rules</a>.</li>
</ul>
<h2>Where to put weighted tape on a pickleball paddle</h2>
<p>Picture the paddle face as a clock, with 12 at the tip. {x(PEFFECT, "Pickleball Effect")} sums it up this way: higher adds swing weight, wider adds twist weight, and lower moves the balance toward your hand.</p>
<p><b>Swing weight</b> is how heavy the paddle feels when you swing it. <b>Twist weight</b> is how well it resists turning on off-center hits. Our <a href="pickleball-swing-weight.html">swing weight guide</a> explains both and lists numbers from paddle makers.</p>
<div class="tbl"><table><thead><tr><th>Spot</th><th>What you gain</th><th>What you give up</th></tr></thead><tbody>
<tr><th scope="row">Sides (3 and 9)</th><td>The most stability, so a more forgiving paddle</td><td>Some hand speed</td></tr>
<tr><th scope="row">Throat and bottom corners</th><td>Stability with little added swing weight</td><td>You won't gain much power</td></tr>
<tr><th scope="row">Top corners (10 and 2)</th><td>Power and stability</td><td>More hand speed than the sides</td></tr>
<tr><th scope="row">Top (12)</th><td>The most power per gram</td><td>The most hand speed, for little extra forgiveness</td></tr>
<tr><th scope="row">End of the handle</th><td>A quicker, less head-heavy feel</td><td>Swing weight doesn't drop. Only the balance moves</td></tr>
</tbody></table></div>
<p>This table combines advice from Pickleball Effect, {x(KITCHEN, "The Kitchen")} and {x(PCENTRAL, "Pickleball Central")}.</p>
<h2>What one test found</h2>
<p>In 2023, Pickleball Central put 0.2 ounces of tape on each side of one paddle, a VERSIX RAW. That's about 11 grams in total. It then measured the same amount of tape in three places.</p>
<div class="tbl"><table><thead><tr><th>Tape position</th><th>Swing weight</th><th>Twist weight</th></tr></thead><tbody>{test_rows}</tbody></table></div>
<p>The top corners added about seven times as much swing weight as the throat, for the same gain in twist weight. The sides added the most twist weight.</p>
<p>It was one paddle on one machine, so expect the same pattern on yours, not the same numbers.</p>
<h2>How much weight to add</h2>
<p>Pickleball Effect's starting points:</p>
<ul>
<li><b>Sides:</b> 2 to 3 grams per side.</li>
<li><b>Lower corners:</b> 3 to 6 grams per side.</li>
<li><b>High on the sides:</b> 0.5 to 1.5 grams per side.</li>
<li><b>Top:</b> 1 to 3 grams in total.</li>
</ul>
<p>Paddle maker {x(E1124, "11SIX24")} also suggests about 6 grams in total to start. It warns that jumping straight to 12 to 15 grams can slow your hands and tire your wrist or elbow. If your arm already hurts, talk to a doctor before you make your paddle heavier.</p>
<h3>Grams to inches of tape</h3>
<p>Weighted tape is often sold by grams per inch. Check the label, then cut equal strips.</p>
<div class="tbl"><table><thead><tr><th>Weight per side</th><th>0.5 g per inch tape</th><th>1 g per inch tape</th><th>Added to the paddle</th></tr></thead><tbody>{gram_rows}</tbody></table></div>
<h2>How to add lead tape to a pickleball paddle</h2>
<ol>
<li><b>Pick one goal.</b> It tells you where the tape goes.</li>
<li><b>Weigh the paddle</b> if you have a small scale, so you know where you started.</li>
<li><b>Clean and dry the edge guard.</b></li>
<li><b>Cut two equal strips</b> if you're taping both sides.</li>
<li><b>Press them on firmly</b> at matching spots along the edge guard.</li>
<li><b>Cover them with edge guard tape.</b> It helps protect the strips from scrapes.</li>
<li><b>Play a full session.</b> Try the shots you wanted to fix, plus some fast exchanges at the kitchen.</li>
<li><b>Change one thing.</b> Too slow? Move the tape lower or take some off. Still twisting? Add a little to the sides.</li>
</ol>
<h2>Lead tape vs tungsten tape</h2>
<p>Both add weight. The big difference is safety: lead is toxic, and tungsten tape is lead-free.</p>
<p>If you use lead tape:</p>
<ul>
<li>Keep it away from children and pets.</li>
<li>Don't touch food, your mouth or your face while you handle it.</li>
<li>Wash your hands before you eat or drink.</li>
</ul>
<p>The hand-washing and food advice is from {x(EPA, "the EPA's guidance on lead at home")}.</p>
<h2 id="rules">Is lead tape legal in pickleball?</h2>
<h3>USA Pickleball events</h3>
<ul>
<li><b>Weighted tape is allowed.</b> It's Rule 3.D.4.b in the {x(RULES27, "2027 rulebook")}, which takes effect January 1, 2027. The 2026 rulebook allows it too (Rule 3.D.6).</li>
<li><b>Keep it near the edge.</b> Tape on the face can't go more than 0.5 inch inside the outer edge, or inside the edge guard if there is one (Rule 3.D.5).</li>
<li><b>There's no weight limit.</b> The {x(ESM, "Equipment Standards Manual")} says so in section 2.E.4.</li>
<li><b>Other add-on weights are allowed too.</b> {x(USAP_WT, "A USA Pickleball notice")} treats properly installed aftermarket weights the same as weighted tape.</li>
</ul>
<p>The paddle also has to be on the approved list. Here's <a href="usap-approved-paddles.html">how to check yours</a>.</p>
<h3>PPA Tour and MLP events</h3>
<p>{x(UPAA, "UPA-A's paddle specifications")} cover pro events, including PPA main draws and qualifiers, and they're stricter:</p>
<ul>
<li>Only flat, weighted tape can go around the outside edge.</li>
<li>Weight on the handle or butt cap must be securely fixed.</li>
<li>No other way of adding weight is allowed.</li>
<li>The whole paddle can't weigh more than 10 ounces, including the grip and anything you add.</li>
</ul>
<p>Clip-on weights are handy for testing a spot, but swap them for tape before you play under these rules.</p>
<h2>Check your warranty first</h2>
<p>Brands treat tape differently. {x(CRBN, "CRBN")} says edge guard weights, overgrips and edge guard tape are fine. {x(JOOLA, "JOOLA")} excludes paddles modified by anyone it hasn't authorized, and doesn't say whether tape counts. If your brand's page isn't clear, ask before you tape.</p>
<h2>When tape won't fix it</h2>
<p>Tape can only add weight. It won't lower your paddle's swing weight, bring back a worn surface or turn a power paddle into a control paddle.</p>
<ul>
<li><b>Already too heavy?</b> Compare <a href="../best-lightweight-paddles.html">lightweight paddles</a>.</li>
<li><b>Want more forgiveness from the start?</b> Look at <a href="../best-widebody-paddles.html">widebody paddles</a>.</li>
<li><b>Suddenly plays differently?</b> See the <a href="is-my-paddle-dead.html">signs of a dead paddle</a>.</li>
</ul>
{money_links()}
{faq_html}
{sources([("Pickleball Central: Ultimate guide to using weighted tape", PCENTRAL, f"test of one paddle, September 14, 2023; read {CHECKED}"),
          ("Pickleball Effect: Paddle tuning guide", PEFFECT, f"updated December 17, 2026; the site sells tuning tape; read {CHECKED}"),
          ("The Kitchen: Pickleball paddle weight guide", KITCHEN, f"August 10, 2026; read {CHECKED}"),
          ("11SIX24: Where to put tungsten tape", E1124, f"December 12, 2026; the brand sells tungsten tape; read {CHECKED}"),
          ("USA Pickleball: 2027 Official Rulebook", RULES27, f"Rules 3.D.4 and 3.D.5; read {CHECKED}"),
          ("USA Pickleball: Equipment Standards Manual", ESM, f"sections 2.E.4 and 2.E.5; read {CHECKED}"),
          ("USA Pickleball: Aftermarket paddle weights and grip aids", USAP_WT, f"read {CHECKED}"),
          ("UPA-A: Paddle specifications and testing requirements, version 26.6", UPAA, f"sections 3.1.4, 3.1.5 and 3.4.3; read {CHECKED}"),
          ("EPA: Protect your family from sources of lead", EPA, f"read {CHECKED}"),
          ("CRBN: Warranty policy", CRBN, f"read {CHECKED}"),
          ("JOOLA: Warranty", JOOLA, f"read {CHECKED}")])}
{more("guides/pickleball-paddle-tuning.html")}'''
    page("guides/pickleball-paddle-tuning.html", "Lead Tape on a Pickleball Paddle: Where to Put It", body,
         "Where to put lead or tungsten tape on a pickleball paddle for power, stability or faster hands, how many grams to start with, and the USAP and UPA-A rules.",
         fresh={"checked": CHECKED, "test": TEST, "faq": FAQ}, schema=[faq_ld])
