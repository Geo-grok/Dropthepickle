"""Lob serve guide: /guides/lob-serve-pickleball.

Rules come from the USA Pickleball 2027 Official Rulebook (Section 7). Technique comes from The Dink's write-ups of
coach Austin Hardy (hitting it) and Zane Navratil (returning it), and USA Pickleball's serve tips. All read on CHECKED.
We did not test anything. No numbers of our own.
"""
import datetime as _dt

CHECKED = "2026-12-28"
RULES27 = "https://usapickleball.org/wp-content/uploads/usa-pickleball-official-rulebook-2027.pdf"
DINK_ALW = "https://www.thedinkpickleball.com/how-to-hit-the-anna-leigh-waters-lob-serve/"
DINK_SOCK = "https://www.thedinkpickleball.com/jack-sock-demonstrates-how-to-demolish-the-lob-serve/"
USAP_TIPS = "https://usapickleball.org/pickleball-skills/level-three/pickleball-serve-tips/"
PU_SERVE = "https://pickleballunion.com/legal-pickleball-serve/"

FAQ = [
    ("Is the lob serve legal in pickleball?",
     "Yes. USA Pickleball's 2027 rulebook has no limit on how high a serve can travel. A lob serve is legal if it uses a legal motion: a volley serve with a clear upward paddle arc, the paddle head clearly not above the wrist and contact clearly no higher than the waist (Rule 7.C), or a drop serve (Rule 7.D). It must land in the diagonal service court past the kitchen (Rule 7.E)."),
    ("Did the lob serve rules change for 2027?",
     "No. The serve rules in the 2027 USA Pickleball rulebook, which takes effect January 1, 2027, are the same volley serve and drop serve rules as 2026. Pickleball Union's December 2026 update also says the serve rules did not change for 2027."),
    ("How do you hit a lob serve?",
     "Coach Austin Hardy, via The Dink, says to open the paddle face and brush up under the ball, keeping the whole motion on one side of your body. Point the paddle face toward the side fence, toss the ball in front of you, swing down, out and up, and finish with your arm flexed. Aim for the last 2 to 3 feet before the baseline."),
    ("Why does Anna Leigh Waters use the lob serve?",
     "Hardy says a high, deep lob serve pushes the returner back, so they reach the kitchen late and the serving team can attack the next ball. He noticed Waters uses it far more from the odd (left) side, where it pulls a right-handed returner wide to the backhand, and against teams that stack. She mixes it with fast serves so it stays a surprise."),
    ("How do you return a lob serve?",
     "Zane Navratil's breakdown of Jack Sock, via The Dink: move forward and take the ball on the rise instead of backing up, swing outward with a slightly closed paddle face rather than chopping down, keep the backswing compact, and attack it, because a lob serve gives you a ball to be aggressive with."),
    ("Is a lob serve a good idea for beginners?",
     "Use it as a change-up, not your main serve. USA Pickleball's serve tips say to build a consistent serve first, then add variations such as a lob serve, because a missed serve is a free point for your opponents."),
]


def make_page(page, e, faq, sources, money_links, more):
    checked = _dt.date.fromisoformat(CHECKED).strftime("%B %-d, %Y")
    faq_html, faq_ld = faq(FAQ)
    x = lambda u, t: f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'
    body = f'''<h1>The lob serve in pickleball: is it legal, how to hit it and how to return it</h1>
<p class="meta">Rules from the {x(RULES27, "USA Pickleball 2027 Official Rulebook")}. Technique from The Dink and USA Pickleball. All read {checked}.</p>
<h2>The short answer</h2>
<ul>
<li><b>Is it legal?</b> Yes. No rule limits how high a serve can go. The motion just has to be a legal volley serve or drop serve. <a href="#rules">See the rules</a>.</li>
<li><b>What is it?</b> A high, slow serve that lands deep, within the last 2 to 3 feet before the baseline.</li>
<li><b>Why use it?</b> It pushes the returner back and makes them late to the kitchen, so you can attack the next ball.</li>
<li><b>How to beat it?</b> Step in, take it on the rise and attack. Don't back up.</li>
</ul>
<h2 id="rules">Lob serve rules (2027 USA Pickleball rulebook)</h2>
<p>The rulebook doesn't mention lob serves at all. It sets rules for the motion and where the ball lands, not for how high it flies. A lob serve has to meet the same rules as any other serve:</p>
<div class="tbl"><table><thead><tr><th>Rule</th><th>Volley lob serve</th><th>Drop lob serve</th></tr></thead><tbody>
<tr><th scope="row">Swing path</th><td>Paddle moving in a clear upward arc at contact (7.C.1)</td><td>No arc rule</td></tr>
<tr><th scope="row">Paddle head</th><td>Highest point clearly not above your wrist joint (7.C.2)</td><td>No paddle-head rule</td></tr>
<tr><th scope="row">Contact height</th><td>Ball clearly no higher than your waist (7.C.3)</td><td>No height rule</td></tr>
<tr><th scope="row">Release</th><td colspan="2">One hand or the paddle only, no spin added on the release (7.B.1, 7.B.2). The drop serve must also be dropped from a natural height, not tossed or pushed (7.D.1, 7.D.2).</td></tr>
<tr><th scope="row">Landing</th><td colspan="2">Diagonal service court, past the kitchen. Touching the net on the way is fine (7.E).</td></tr>
</tbody></table></div>
<p>The rulebook also says the receiver has to be able to see your release (7.B.3). On a high toss, make sure your partner isn't blocking the view. If they are, the receiver can ask for a re-serve before returning it.</p>
<p>These rules didn't change for 2027. The 2027 rulebook takes effect January 1, 2027, and {x(PU_SERVE, "Pickleball Union")} says the serve rules are the same as 2026. For every 2027 change, see our <a href="pickleball-rules-cheat-sheet-2026.html">2027 rules cheat sheet</a>.</p>
<h2>How to hit a lob serve</h2>
<p>The Dink broke down the serve Anna Leigh Waters made popular, with coach Austin Hardy of Pickleball Playbook ({x(DINK_ALW, "The Dink, January 28, 2026")}). Hardy's steps:</p>
<ol>
<li>Point your paddle face toward the side fence.</li>
<li>Toss the ball in front of you, in your strike zone.</li>
<li>Swing down, out and up with an open paddle face, brushing up and back toward your body. Hardy compares it to petting a medium-sized dog.</li>
<li>Finish with your arm flexed, as if showing off your bicep.</li>
<li>Aim for the last 2 to 3 feet before the baseline. The higher the ball, the harder it is to time.</li>
</ol>
<p>Keep your volley serve legal while you brush upward. The paddle head still has to stay clearly below your wrist, and contact still has to stay at or below your waist. If that feels cramped, try the lob as a drop serve, which has no swing rules.</p>
<h2>When to use it</h2>
<ul>
<li><b>As a change-up.</b> Hardy says Waters doesn't use it on every point. She mixes it with fast serves, deep and short, so returners can't sit on it.</li>
<li><b>From the odd (left) side.</b> Hardy noticed she lobs much more often from the left. That angle pulls a right-handed returner wide to the backhand. From the right, the ball goes toward the forehand, so it's easier to run around and attack.</li>
<li><b>Against stacking teams.</b> Hardy says the timing change hurts more when the other team is stacking. New to stacking? See <a href="pickleball-stacking.html">pickleball stacking</a>.</li>
<li><b>Once your basic serve is reliable.</b> {x(USAP_TIPS, "USA Pickleball")} lists the lob serve as a variation to add after you have a consistent serve. Missed serves are free points.</li>
</ul>
<h2>How to return a lob serve</h2>
<p>The Dink's Zane Navratil broke down how Jack Sock handled Waters' sky lob serve in a mixed doubles match ({x(DINK_SOCK, "The Dink, January 20, 2026")}):</p>
<ol>
<li><b>Take it on the rise.</b> Step in and hit it on the way up, instead of backing up and waiting for it to come down.</li>
<li><b>Swing out, not down.</b> Swing outward with the paddle face slightly closed. Let the face angle bring the ball down instead of chopping at it.</li>
<li><b>Keep the backswing short.</b> Power comes from accelerating forward, and a short backswing is easier to time on a rising ball.</li>
<li><b>Attack it.</b> A lob serve gives you a ball you can hit hard. Use it, then follow your return to the kitchen.</li>
</ol>
<p>More on returns: <a href="pickleball-return-of-serve.html">pickleball return of serve</a>. For lobs during a rally, see <a href="how-to-lob-in-pickleball.html">how to lob in pickleball</a> and <a href="how-to-smash-in-pickleball.html">how to smash</a>. For every serve rule and the basic motion, see <a href="how-to-serve-in-pickleball.html">how to serve in pickleball</a>.</p>
{money_links()}
{faq_html}
{sources([("USA Pickleball: 2027 Official Rulebook", RULES27, f"Rules 7.B to 7.E; effective January 1, 2027; read {CHECKED}"),
          ("The Dink: How to hit the Anna Leigh Waters lob serve", DINK_ALW, f"January 28, 2026, coach Austin Hardy; read {CHECKED}"),
          ("The Dink: Jack Sock demonstrates how to demolish the lob serve", DINK_SOCK, f"January 20, 2026, Zane Navratil; read {CHECKED}"),
          ("USA Pickleball: Top 7 pickleball serve tips", USAP_TIPS, f"September 30, 2025; read {CHECKED}"),
          ("Pickleball Union: Pickleball serve rules (2027)", PU_SERVE, f"updated December 18, 2026; read {CHECKED}")])}
{more("guides/lob-serve-pickleball.html")}'''
    page("guides/lob-serve-pickleball.html", "Lob Serve in Pickleball: Is It Legal? How to Hit and Return It", body,
         "Is the lob serve legal in pickleball? The 2027 USA Pickleball serve rules, how to hit Anna Leigh Waters' lob serve, when to use it and how to return it.",
         fresh={"checked": CHECKED, "faq": FAQ}, schema=[faq_ld])
