"""Pickleball forehand guide: /guides/pickleball-forehand.

Technique comes from USA Pickleball, The Dink and PlayPickleball (Barrett and Danea Bass).
All read on CHECKED. We did not test anything.
"""
import datetime as _dt

CHECKED = "2026-12-31"
USAP = "https://usapickleball.org/blog/forehand-vs-backhand-in-pickleball/"
DINK = "https://www.thedinkpickleball.com/how-to-hit-a-forehand-in-pickleball-grip-swing/"
PP = "https://playpickleball.com/5-pickleball-forehand-drive-techniques/"

FAQ = [
    ("What is a forehand in pickleball?",
     "USA Pickleball says a forehand is hit from your dominant side: the right side for right-handed players and the left side for left-handed players. During a forehand, your palm faces toward the net at contact."),
    ("What grip should you use for a pickleball forehand?",
     "The Dink says the continental grip is the starting point, and that many players find the eastern grip gives them better topspin. It advises against the western grip in pickleball, because the lower bounce and smaller court make low balls harder to handle."),
    ("How do you hit a forehand in pickleball for beginners?",
     "The Dink's beginner advice: start with the continental grip, keep the backswing short, and focus on the contact point, out in front of your body at waist height. Swing low to high and let the follow-through carry to shoulder level. It says not to worry about power early."),
    ("Why does my forehand keep going into the net?",
     "The Dink says this usually means the contact point is too far back, the paddle face is angled downward at impact, or you are decelerating at contact. It suggests recording your swing from the side to check where the paddle face points at contact."),
    ("How is the pickleball forehand different from a tennis forehand?",
     "The Dink says the pickleball forehand uses a shorter, more compact swing because the court is smaller and rallies are faster at the net, and that tennis players often overswing when they switch. It says the backswing should stop at hip level rather than winding up behind the shoulder."),
    ("What forehand drills can you do?",
     "The Dink suggests wall rallies from eight to ten feet away, crosscourt forehand-to-forehand rallies, and a feed-and-drive drill where a partner at the kitchen feeds balls to your forehand and you drive them back crosscourt from the baseline."),
]


def make_page(page, e, faq, sources, money_links, more):
    checked = _dt.date.fromisoformat(CHECKED).strftime("%B %-d, %Y")
    faq_html, faq_ld = faq(FAQ)
    x = lambda u, t: f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'
    body = f'''<h1>How to hit a forehand in pickleball</h1>
<p class="meta">Technique from {x(USAP, "USA Pickleball")}, {x(DINK, "The Dink")} and {x(PP, "PlayPickleball")}. All read {checked}.</p>
<h2>The short answer</h2>
<ul>
<li><b>Grip:</b> start with a continental grip and keep your grip pressure relaxed until contact.</li>
<li><b>Swing:</b> keep the backswing short, swing low to high, and meet the ball out in front at about waist height.</li>
<li><b>Finish:</b> follow through to about shoulder height, then bring the paddle back to a ready position in front of you.</li>
<li><b>Feet:</b> split step before the shot and stay on the balls of your feet so you can move into position.</li>
</ul>
<h2>What a forehand is</h2>
<p>{x(USAP, "USA Pickleball")} says every shot in pickleball, whether a dink, drop, drive, volley or overhead, is either a forehand or a backhand. A forehand is hit from your dominant side: the right side if you are right-handed, and the left side if you are left-handed. During a forehand, your palm faces toward the net at contact. USA Pickleball says this natural motion allows for more power and control, and that forehands typically generate more power than backhands. The matching shot on the other side is covered in <a href="pickleball-backhand.html">how to hit a backhand in pickleball</a>.</p>
<h2>Grip for a pickleball forehand</h2>
<p>{x(DINK, "The Dink's forehand guide")}, published June 27, 2026, says the continental grip is the baseline starting point, and that many players find the eastern grip gives them better topspin. To find the continental, it says to hold the paddle as if shaking hands with it, so the V between your thumb and index finger sits on the top bevel of the handle. The eastern forehand grip rotates slightly from there, which puts your palm more behind the handle and squares the paddle face more naturally at contact.</p>
<p>The Dink advises against the western grip for pickleball. It says that grip works in tennis with a longer swing, but on a smaller court with a lower bounce it limits your range and makes low balls nearly impossible to handle cleanly.</p>
<p>Grip pressure matters too. The Dink says to keep the grip loose and tighten only at the moment of contact, because squeezing hard hurts your touch. For handle size, see <a href="pickleball-grip-size.html">pickleball grip size</a>.</p>
<h2>The forehand swing path</h2>
<p>The Dink describes the swing in one line: a proper forehand travels from low to high, makes contact out in front of the body at waist height, and finishes at shoulder level. It says most players swing sideways instead of upward. A sideways swing gives a flat ball with little margin over the net and no spin, while a low-to-high swing brushes the back of the ball, creates topspin and pulls the ball down into the court after it clears the net.</p>
<p>The Dink says the pickleball drive compresses this swing into a shorter motion than a tennis swing. You do not have room for a full windup, so the backswing goes back to roughly your hip pocket, then drives forward as your whole body rotates into the shot. It says body rotation does most of the work, with the core, hips and shoulder as the engine and the arm as the delivery system, and that players who muscle the ball with the arm alone end up inconsistent and tired. By the finish, it says, your belt buckle should point toward your target.</p>
<p><b>Contact point.</b> The Dink says to make contact out in front every time. If the ball is getting to your hip or behind your body, you are late. Step into position early, set your feet, and meet the ball where you can swing forward into it.</p>
<h2>Stance, wrist and footwork on the forehand drive</h2>
<p>{x(PP, "PlayPickleball")}, in an August 6, 2025 article by Barrett and Danea Bass, lists five techniques for the forehand drive:</p>
<ul>
<li><b>Open stance.</b> PlayPickleball says many beginners close their stance, which adds difficulty with footwork. It recommends an open stance with your weight on your paddle-side foot, which gives a balance point for rotational power. When a ball is shallow you may have to step in with the opposite foot and be a little more closed, but it says to keep the stance open when possible.</li>
<li><b>Opposite arm.</b> Letting the non-dominant arm hang to the side can make you overcompensate for balance and lose control. PlayPickleball says to use a strong opposite arm so your torso and core get involved.</li>
<li><b>Loose wrist.</b> PlayPickleball says many beginners grip the paddle hard to generate power, but that power on the forehand drive comes from a whipping motion with the wrist, which a firm wrist prevents.</li>
<li><b>Short, compact drive.</b> The acceleration phase of a drive is short and fast, unlike a dink, where the paddle moves at a similar speed throughout. PlayPickleball says to think of a short line of acceleration and let the follow-through go. The closer you are to the net, the shorter that line needs to be.</li>
<li><b>Active feet.</b> Stay light on your feet to get into position. PlayPickleball says flat feet or inactive feet lead to errors, reaching and overextending.</li>
</ul>
<p>The Dink describes the stance a little differently: it calls the ideal forehand setup a semi-open or closed stance with the non-dominant foot stepped slightly forward, which lets the hips rotate fully, and says a squared-up or open stance limits hip turn and forces you to compensate with the arm. PlayPickleball recommends an open stance for the drive. Both agree that your feet and hips set up the swing. The Dink adds two footwork habits: split step before every shot, and stay on the balls of your feet. See <a href="pickleball-split-step.html">the pickleball split step</a> and <a href="pickleball-footwork.html">pickleball footwork drills</a>.</p>
<h2>Forehand drive vs forehand reset</h2>
<p>The Dink says the forehand drive and the forehand reset are technically the same stroke, executed with different intent, swing speed and contact.</p>
<ul>
<li><b>Forehand drive.</b> The aggressive shot: full swing, full rotation, contact out in front and a high follow-through. The Dink says you hit it when the ball sits up in the transition zone and you have an opening.</li>
<li><b>Forehand reset.</b> Soft hands, a shortened swing and a slightly open face absorb pace and redirect the ball softly into the kitchen. Grip pressure drops, the arm slows down, and the follow-through barely reaches waist height. The Dink compares it to a controlled catch rather than a swing.</li>
</ul>
<p>The Dink says that if your drive and reset look identical until contact, you are doing it right, and that if they look different from the start of the backswing, opponents will read you early. For the soft defensive shot, see <a href="pickleball-reset.html">the pickleball reset</a> and <a href="pickleball-transition-zone.html">the pickleball transition zone</a>.</p>
<h2>Follow-through</h2>
<p>The Dink says the follow-through finishes with the paddle at or above shoulder height, pointing roughly toward the target. If the paddle ends down by your hip or wrapped around your back, something broke down earlier. It treats the finish as a check: a high, clean finish shows you swung through the ball, while a low, choppy finish means you slowed down at contact, which costs power and spin.</p>
<p>After the follow-through, the Dink says the paddle should return to a neutral ready position in front of your body, because a paddle that ends up wrapped around your side takes too long to reset.</p>
<h2>Adding topspin to the forehand</h2>
<p>The Dink says topspin comes from brushing up the back of the ball, which creates forward rotation that pulls the ball down after it peaks, and that more topspin means more net clearance with the same depth. To add it, accelerate the paddle upward through contact, with a slightly closed face, tilted slightly downward at the top, combined with the upward swing path. It says to keep contact out in front so you have room to swing upward through the ball. More detail is in <a href="pickleball-topspin.html">how to hit topspin in pickleball</a>.</p>
<h2>Common forehand mistakes</h2>
<ul>
<li><b>Swinging sideways</b> instead of low to high, which The Dink says produces a flat ball with little margin.</li>
<li><b>Late contact,</b> at the hip or behind the body.</li>
<li><b>A big backswing.</b> The Dink says the backswing should stop around hip level.</li>
<li><b>Decelerating at contact,</b> which shows up as a low, choppy finish.</li>
<li><b>Flat or inactive feet,</b> which PlayPickleball links to reaching and errors.</li>
<li><b>Gripping too hard,</b> which both sources advise against.</li>
</ul>
<h2>Forehand drills</h2>
<p>The Dink says isolated, repetitive drilling with immediate feedback improves the forehand faster than just playing games, because games hide weaknesses and drills expose them. It suggests three drills:</p>
<ol>
<li><b>Wall rallies.</b> Hit forehand drives against a wall from eight to ten feet away. The wall forces quick recovery and setup. Aim for a target zone on the wall to work on accuracy.</li>
<li><b>Crosscourt forehand-to-forehand rallies.</b> Both players hit only forehands crosscourt, which forces you to move sideways to find your contact point.</li>
<li><b>Feed and drive.</b> A partner at the kitchen line feeds balls to your forehand side, and you drive each one back crosscourt from the baseline, focusing on contact point and swing path.</li>
</ol>
<p>The Dink also suggests a follow-through drill: hit ten forehand drives and hold the finish position for two seconds after each one. If you cannot hold it, you were not committed to it. More practice ideas are in <a href="pickleball-drills.html">pickleball drills</a>, and the soft forehand shot at the kitchen is covered in <a href="how-to-dink.html">how to dink</a>.</p>
{money_links()}
{faq_html}
{sources([("USA Pickleball: Forehand vs. backhand in pickleball", USAP, f"published April 7, 2026; definition of the forehand; read {CHECKED}"),
          ("The Dink: How to hit a forehand in pickleball, grip, swing and follow-through", DINK, f"June 27, 2026; grip, swing path, contact point, follow-through, footwork and drills; read {CHECKED}"),
          ("PlayPickleball: 5 forehand drive techniques every pickleball player must know", PP, f"Barrett and Danea Bass, August 6, 2025; stance, opposite arm, wrist, compact drive and footwork; read {CHECKED}")])}
{more("guides/pickleball-forehand.html")}'''
    page("guides/pickleball-forehand.html", "How to Hit a Forehand in Pickleball: Grip, Swing and Follow-Through", body,
         "How to hit a forehand in pickleball: continental or eastern grip, a short low-to-high swing, contact out in front, follow-through, drive vs reset, mistakes and drills.",
         fresh={"checked": CHECKED, "faq": FAQ}, schema=[faq_ld])
