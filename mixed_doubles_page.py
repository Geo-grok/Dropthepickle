"""Mixed doubles strategy guide: /guides/mixed-doubles-pickleball-strategy.

Rules come from the 2027 USA Pickleball Official Rulebook. Strategy comes from The Dink's
breakdowns of pro advice from Rachel Rohrabacher and from Mari Humberg and Ryan Fu.
All read on CHECKED. We did not test anything.
"""
import datetime as _dt

CHECKED = "2026-12-31"
RULES = "https://usapickleball.org/wp-content/uploads/usa-pickleball-official-rulebook-2027.pdf"
RACHEL = "https://www.thedinkpickleball.com/mixed-doubles-strategy-rachel-rohrabachers-guide/"
PATTERN = "https://www.thedinkpickleball.com/mixed-doubles-strategy-the-pro-pattern-that-works/"

FAQ = [
    ("What is mixed doubles in pickleball?",
     "Rule 15.A.3.a of the 2027 USA Pickleball Official Rulebook says a mixed doubles team must consist of one male player and one female player. Mixed doubles is listed as a doubles event category."),
    ("Are the rules different in mixed doubles?",
     "The 2027 rulebook defines mixed doubles by who is on the team, one male and one female player, and lists it under doubles. The strategy differences described by pros are about positioning, shot selection and communication, not separate rules."),
    ("Who takes the middle ball in mixed doubles?",
     "Rachel Rohrabacher, in a masterclass summarized by The Dink, says the man should be taking the middle and looking to be aggressive, while the woman can still be aggressive but more selectively. The Dink's FAQ on her guide suggests agreeing before the match who takes the middle ball on the third shot."),
    ("What should mixed doubles partners discuss before a match?",
     "The Dink's FAQ on Rohrabacher's guide lists who will take the middle ball on the third shot, how far the man should come over, each player's comfort level with attacking, and any tendencies or weaknesses to address."),
    ("What is the crosscourt, middle, behind pattern?",
     "The Dink describes a three-shot pattern taught by PPA pros Mari Humberg and Ryan Fu for when you are being targeted in a crosscourt rally: hit one ball crosscourt, the next down the middle, and the third behind the opponents."),
    ("Where should you reset in mixed doubles?",
     "Rohrabacher says she likes resetting crosscourt to the woman, because there is more room for the ball to drop and the woman generally has less reach than the man."),
]


def make_page(page, e, faq, sources, money_links, more):
    checked = _dt.date.fromisoformat(CHECKED).strftime("%B %-d, %Y")
    faq_html, faq_ld = faq(FAQ)
    x = lambda u, t: f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'
    body = f'''<h1>Mixed doubles pickleball strategy</h1>
<p class="meta">Rules from the {x(RULES, "2027 USA Pickleball Official Rulebook")}. Strategy from {x(RACHEL, "The Dink")}. All read {checked}.</p>
<h2>The short answer</h2>
<ul>
<li><b>Same rules:</b> mixed doubles is a doubles event for a team of one male and one female player.</li>
<li><b>Agree on the middle:</b> decide before the match who takes middle balls and how far each partner comes over.</li>
<li><b>Communicate:</b> call balls early, especially when one partner moves across to take a ball.</li>
<li><b>Have a pattern:</b> when you are being targeted, a planned sequence can help you take back control of the rally.</li>
</ul>
<h2>What mixed doubles is</h2>
<p>The {x(RULES, "2027 USA Pickleball Official Rulebook")} lists Mixed: Doubles among its tournament event categories in Section 15. Rule 15.A.3.a says a mixed doubles team must consist of one male player and one female player. The rulebook does not set separate shot or scoring rules for mixed doubles, so the general rules and doubles basics still apply. For those, see <a href="pickleball-rules-for-beginners.html">pickleball rules for beginners</a> and <a href="pickleball-doubles-strategy.html">pickleball doubles strategy</a>.</p>
<p>This guide covers decisions that come up specifically in mixed doubles, based on pro advice summarized by The Dink. The advice below describes how those pros play. It is not a rule, and every partnership can agree on its own roles.</p>
<h2>Roles and the middle</h2>
<p>{x(RACHEL, "The Dink's summary of a mixed doubles masterclass")} by top 10 player Rachel Rohrabacher with Kyle Koszuta, published May 7, 2026, says Rohrabacher breaks down the roles this way: the man should be taking the middle and looking to be aggressive, while the woman can still be aggressive but within reason, meaning more selectively. She describes her own role as a supporting one, moving balls to set up her partner for aggressive chances.</p>
<p>Rohrabacher says the reason the man comes over is to put pressure on the opposing woman's dinks, and that if he is not actively moving and looking to attack, the other player can dink without pressure. She also notes that men sometimes come over too far, screening their own partner or taking balls they should not. Her answer is communication: she says that as long as partners communicate, she is prepared to be faked out, and that as the backup player she is always ready for her partner to come over and then pull out if needed.</p>
<p>Our doubles strategy guide covers the general middle rule from Michael Loyd, via The Dink: forehands take the middle, and if both players have backhands in the middle, someone calls it early.</p>
<h2>Talk before the match</h2>
<p>The Dink's FAQ on Rohrabacher's guide suggests discussing these points with your partner before a match:</p>
<ul>
<li>Who will take the middle ball on the third shot.</li>
<li>How far the man should come over.</li>
<li>Each player's comfort level with attacking.</li>
<li>Any specific tendencies or weaknesses you want to address.</li>
</ul>
<p>Switching sides to keep a preferred side is covered in <a href="pickleball-stacking.html">pickleball stacking</a>.</p>
<h2>Setting up your partner</h2>
<p>Rohrabacher says every shot should have a purpose: creating pressure, baiting an attack or setting up your partner. Examples she gives:</p>
<ul>
<li><b>Roll dink hit wide.</b> Start with a dink at the opposing woman's feet, then move her wider, which she says creates pressure that can force a pop-up or a rushed shot.</li>
<li><b>Deeper dinks.</b> Make deep dinks deeper, so the opponent either tries to speed up at her partner, who is ready, or is less comfortable.</li>
<li><b>Behind the man.</b> If the opposing man creeps too far into the middle, hit a speed-up down the line to keep him honest.</li>
</ul>
<p>For the speed-up itself, see <a href="pickleball-speed-up.html">how to hit a speed up</a>.</p>
<h2>Reading movement</h2>
<p>Rohrabacher says she watches the opposing man's movement right before she hits, because just before she hits is when opponents take a step, and that is when she may need to change her mind quickly. She says she watches the man because his movement tells her where the ball is going.</p>
<h2>When to attack and when to reset</h2>
<p>Rohrabacher says she attacks only when she is comfortable with the ball, and that she will not take too risky a speed-up. She looks for balls that are bouncing and not too high, because a high ball can be smashed. She also looks to make the opposing man reach on his backhand, which she says is a tough ball for him to hurt her with.</p>
<p>When the other team attacks, her first instinct is to reset. She says she likes resetting crosscourt to the woman, because there is more room to get the ball down and the man has more reach. If the ball is low and she is too far back to counter, she resets, but if she is in position to counter, she may drive from the baseline instead. See <a href="pickleball-reset.html">the pickleball reset</a>.</p>
<h2>Moving forward and back</h2>
<p>Rohrabacher says she does not stay in one spot. She may step back, even as far as the baseline, against a strong opponent protecting the middle, then move back up once she hits a good shot. The Dink's FAQ sums this up: move forward when you have momentum and step back when you need to defend. For the area between the baseline and the kitchen, see <a href="pickleball-transition-zone.html">the pickleball transition zone</a>.</p>
<h2>Targeting</h2>
<p>When working to get to the kitchen, Rohrabacher says the safest bet for her is usually to hit to the woman, because the crosscourt angle gives more room for the ball to drop, and the woman generally has less reach than the man she plays with. In general doubles, USA Pickleball's advice, covered in our doubles strategy guide, is to look for a weakness such as a poor backhand and work with your partner to target it.</p>
<h2>A three-shot pattern when you are being targeted</h2>
<p>{x(PATTERN, "The Dink's mixed doubles pattern article")}, published May 4, 2026, describes a pattern taught by PPA pros Mari Humberg and Ryan Fu for when one player is being targeted and stuck in a crosscourt rally:</p>
<ol>
<li><b>Crosscourt.</b> Hit the ball crosscourt to keep the rally alive and buy time.</li>
<li><b>Middle.</b> Hit the next ball down the middle, which makes the opponents decide who takes it.</li>
<li><b>Behind.</b> Hit the third ball behind the opponents, which The Dink says forces them to turn and reset.</li>
</ol>
<p>The Dink says to use the pattern when you are being targeted in a crosscourt rally, when you have time to set up, and when your partner is at the net ready for a weak reply. It says not to use it when you are already at the net, when the opponent hits a weak ball you can attack right away, or when you are out of position. It also says the pattern is not a guaranteed winner, but a way to regain control of the rally.</p>
<p><b>Practice.</b> The Dink suggests starting with feeds from the crosscourt position and hitting the sequence ten times in a row, then adding pressure by having opponents try to hit the ball back.</p>
{money_links()}
{faq_html}
{sources([("USA Pickleball: 2027 Official Rulebook", RULES, f"Section 15, rule 15.A.3.a, mixed doubles team definition; read {CHECKED}"),
          ("The Dink: Mixed doubles strategy, Rachel Rohrabacher's guide to court positioning", RACHEL, f"May 7, 2026; roles, middle coverage, communication, attacking, resets and targeting; read {CHECKED}"),
          ("The Dink: Mixed doubles pickleball, the pro pattern that works", PATTERN, f"May 4, 2026; crosscourt, middle, behind pattern from Mari Humberg and Ryan Fu; read {CHECKED}")])}
{more("guides/mixed-doubles-pickleball-strategy.html")}'''
    page("guides/mixed-doubles-pickleball-strategy.html", "Mixed Doubles Pickleball Strategy: Middle Balls, Roles and Patterns", body,
         "Mixed doubles pickleball strategy: what the rules say, agreeing on middle balls, communication, when to attack or reset, targeting and a three-shot pattern.",
         fresh={"checked": CHECKED, "faq": FAQ}, schema=[faq_ld])
