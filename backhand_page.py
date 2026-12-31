"""Pickleball backhand guide: /guides/pickleball-backhand.

Technique comes from USA Pickleball, The Dink (Universal Rackets and Aylex Pickleball Academy
breakdowns) and PlayPickleball (Barrett and Danea Bass). All read on CHECKED. We did not test anything.
"""
import datetime as _dt

CHECKED = "2026-12-31"
USAP = "https://usapickleball.org/blog/forehand-vs-backhand-in-pickleball/"
DINK = "https://www.thedinkpickleball.com/the-complete-guide-for-a-better-backhand-in-pickleball/"
DINK3 = "https://www.thedinkpickleball.com/how-to-hit-the-pickleball-backhand-3-step-guide/"
PP = "https://playpickleball.com/pickleball-backhand-strategy-return-dinks-drive-shots/"

FAQ = [
    ("What is a backhand in pickleball?",
     "USA Pickleball says a backhand is hit from your non-dominant side: the left side for right-handed players and the right side for left-handed players. At contact, the back of your hand faces the net."),
    ("What grip should you use for a pickleball backhand?",
     "The Dink's 3-step backhand guide, based on Aylex Pickleball Academy, describes a two-handed backhand where the non-dominant hand sits near the top of the grip and leads the motion, with the dominant hand below it for stability. PlayPickleball says to choke up and put a finger up on the paddle for the two-handed backhand return and drive."),
    ("Where should you make contact on a backhand?",
     "Out in front of your body. The Dink's complete backhand guide says to make contact away from your torso, and its 3-step guide says the contact point should be slightly in front of your body, not tight against it."),
    ("Is a one-handed or two-handed backhand better in pickleball?",
     "It depends on your background. In The Dink's complete backhand guide, instructor Tyler of Universal Rackets recommends two hands for most players, especially beginners, because of the added control and stability, but says players who spent years hitting a one-handed backhand in tennis or racquetball should stick with it."),
    ("How do you stop popping up a backhand dink?",
     "The Dink's complete backhand guide says to turn only your upper shoulder, keep your lower body square, keep the paddle in front of your wrist, open the paddle face and avoid manipulating the shot with your wrist."),
    ("How can you practice your pickleball backhand?",
     "The Dink's complete backhand guide describes a kitchen to baseline drill: hit a backhand dink, step back each time it lands in, keep going to the baseline, then work back toward the kitchen. PlayPickleball covers the backhand return, dink and drive as separate shots to practice."),
]


def make_page(page, e, faq, sources, money_links, more):
    checked = _dt.date.fromisoformat(CHECKED).strftime("%B %-d, %Y")
    faq_html, faq_ld = faq(FAQ)
    x = lambda u, t: f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'
    body = f'''<h1>How to hit a backhand in pickleball</h1>
<p class="meta">Technique from {x(USAP, "USA Pickleball")}, {x(DINK, "The Dink")} and {x(PP, "PlayPickleball")}. All read {checked}.</p>
<h2>The short answer</h2>
<ul>
<li><b>Turn:</b> turn your shoulders before you swing, so your body does the work instead of your arm.</li>
<li><b>Set up:</b> get your feet in place early and meet the ball slightly in front of your body.</li>
<li><b>Swing:</b> on a drive, drop the paddle, swing forward through the ball and keep extending after contact.</li>
<li><b>Hands:</b> on a two-handed backhand, let the non-dominant hand lead the motion.</li>
</ul>
<h2>What a backhand is</h2>
<p>{x(USAP, "USA Pickleball")} says every shot in pickleball, whether a dink, drop, drive, volley or overhead, is either a forehand or a backhand. A backhand is hit from your non-dominant side: the left side if you are right-handed, and the right side if you are left-handed. At contact, the back of your hand faces the net. USA Pickleball says the backhand can feel less natural at first, but that a strong backhand is essential for handling shots that come across your body. It also says forehands typically generate more power, while backhands are critical for control and coverage on your non-dominant side.</p>
<p>{x(DINK, "The Dink's complete backhand guide")}, published May 11, 2026, summarizes a breakdown by Tyler, the instructor at Universal Rackets. It says many players avoid the backhand, run around it and refuse to hit it, and that the less you practice it, the worse it gets.</p>
<h2>The shoulder turn</h2>
<p>The Dink's summary of Tyler's breakdown says the shoulder turn is what separates players with a solid backhand from those who struggle. Two positions matter before the swing: your body should be sideways, and your paddle should be back. The point is not a huge backswing. It is getting your body into position so the swing uses rotation and leverage instead of arm strength alone. Without the turn, the guide says, you get jammed and have no choice but to arm the ball.</p>
<p>The same guide lists three common backhand mistakes Tyler identifies: running around the backhand instead of hitting it, arming the ball instead of using the body, and panicking and slowing down the swing.</p>
<h2>Grip and which hand leads</h2>
<p>{x(DINK3, "The Dink's 3-step backhand guide")}, published May 8, 2026, credits Aylex Pickleball Academy with three foundations: footwork, grip and knowing which hand drives the motion. For a two-handed backhand, it says the non-dominant hand should lead. That hand sits near the top of the grip, and many players place one or two fingers off the paddle for more room and stability. The dominant hand slots in below, and a small gap between the hands is fine.</p>
<p>The guide says the non-dominant hand should feel like it is doing most of the work, and that when the dominant hand takes over, the shot becomes inconsistent. {x(PP, "PlayPickleball")}, in a March 26, 2025 article by Barrett and Danea Bass, gives the same advice for the two-handed backhand counter: the non-dominant hand does the majority of the work and the dominant hand stabilizes. For the two-handed return and drive, PlayPickleball says to choke up on the paddle and put your finger up on the paddle face, which it says gives much more control than holding the paddle at the top of the handle.</p>
<p>For how handle size affects your hold, see <a href="pickleball-grip-size.html">pickleball grip size</a>.</p>
<h2>Footwork and contact point</h2>
<p>The Dink's 3-step guide says everything starts with the feet. For a two-handed backhand, it describes a setup where one foot stays behind you for balance and power, and the front foot is placed so your arms can extend fully at contact. It says the contact point should be slightly in front of your body, not tight against it: too close and you lose leverage and control, too far and you cannot generate power. It also says amateurs often make contact late, which forces them to compensate with the wrist or arm, while stronger players make contact early and out in front.</p>
<p>The complete backhand guide agrees: make contact out in front of your body, away from your torso. Getting set before the ball arrives starts with the split step, covered in <a href="pickleball-split-step.html">the pickleball split step</a>, and with the shuffles and small steps in <a href="pickleball-footwork.html">pickleball footwork drills</a>.</p>
<h2>The backhand drive, step by step</h2>
<p>The Dink's complete backhand guide lays out five checkpoints for the backhand drive:</p>
<ol>
<li><b>Takeback.</b> Point the paddle back toward the back fence. This is positioning, not a big motion.</li>
<li><b>Drop.</b> After the takeback, drop the paddle downward so you can get under the ball and lift it, which the guide says creates topspin and control. Skipping this and coming over the top of the ball leads to weak shots or errors.</li>
<li><b>Contact.</b> Meet the ball out in front of your body, away from your torso.</li>
<li><b>Extension.</b> Keep swinging forward after contact rather than swinging up and stopping. The guide's image is hitting through three balls instead of one.</li>
<li><b>Follow-through.</b> The guide describes a finish with the paddle toward your back, the paddle tip facing up and the elbows pointing forward, which it says happens naturally if the first four steps are right.</li>
</ol>
<p>PlayPickleball's two-handed backhand drive adds: get really low and step into the shot, low enough to brush the bottom of the ball, and do not pull the paddle too far back. Its image is a brick wall behind you, with the paddle pulled back only to the backside hip. It says the ball should dip with more topspin so it gets down and forces opponents to hit up on it.</p>
<h2>The backhand dink</h2>
<p>The Dink's complete backhand guide says the backhand dink still needs a shoulder turn, but not a full body turn. Keep your lower body square and turn only the upper shoulder. It says this keeps the paddle from going back behind your wrist, which it calls the number one reason players get jammed and pop the ball up at the kitchen. After the turn, open the paddle face, and do not try to manipulate the shot with your wrist.</p>
<p>PlayPickleball describes two main backhand dinks:</p>
<ul>
<li><b>Backhand slice dink.</b> This puts backspin on the ball. PlayPickleball says the backspin makes the ball jump toward the net, which throws off the opponent's timing, and that it can give you time to reset if you are off balance. To hit it: keep the paddle tip up and the wrist locked, swing high to low and finish high, and do not chop at the ball, because a little spin goes a long way.</li>
<li><b>Two-handed backhand dink, or roll dink.</b> This is a topspin dink. Get low, almost as if sitting in a seat, so you can see the bottom half of the ball, and let the non-dominant hand brush up on the ball with a low-to-high motion.</li>
</ul>
<p>For the basics of the soft game, see <a href="how-to-dink.html">how to dink</a>.</p>
<h2>The backhand return</h2>
<p>PlayPickleball describes two main backhand returns:</p>
<ul>
<li><b>Backhand slice return.</b> PlayPickleball says the spin makes it a difficult ball for opponents to drop, but the backspin can make it an easy ball for opponents with a strong topspin drive. To hit it, imagine a backward check-mark shape: hinge the wrist and keep it still, swing down and then up, and keep forward momentum so the ball has pace.</li>
<li><b>Two-handed backhand return.</b> PlayPickleball says many players use this return because the second hand adds stability and control. Get low and keep your shoulders level with the ball. If the ball does not bounce high, pull the paddle back to your backside hip or just above it. Use your legs and rotate. It says you do not need a big follow-through, and you can finish right in front of your body. It lists a flat, deep return as an advantage, and notes the shot is hard to hit when you are off balance, for example when the serve pushes you wide or deep.</li>
</ul>
<p>More on depth and placement is in <a href="pickleball-return-of-serve.html">pickleball return of serve</a>.</p>
<h2>The backhand drop</h2>
<p>The Dink's complete backhand guide says the backhand drop uses the same preparation as the drive: shoulder turn, paddle back, paddle tip slightly up. The difference is direction. The drive swings forward, while the drop swings upward, and the more upward the swing, the less distance the ball travels. Tyler describes the drive path as a C shape and the drop path as a U shape. The guide also says Tyler prefers one hand for the drop because it gives him more control, and that he recommends allowing some height on the drop at first, because a slightly higher drop is better than a ball in the net. See <a href="third-shot-drop.html">the third shot drop</a> for the shot itself.</p>
<h2>One-handed vs two-handed backhand</h2>
<div class="tbl"><table>
<thead><tr><th>Question</th><th>What the sources say</th></tr></thead>
<tbody>
<tr><td>Which is easier for most new players?</td><td>In The Dink's complete backhand guide, Tyler recommends two hands for most players, especially beginners, for more control and stability.</td></tr>
<tr><td>Who should stay one-handed?</td><td>The same guide says players with years of one-handed backhands in tennis or racquetball should stick with it.</td></tr>
<tr><td>Which hand goes where?</td><td>Tyler says the dominant hand goes on the bottom and the non-dominant hand on top.</td></tr>
<tr><td>When is one hand preferred?</td><td>Tyler prefers one hand for the backhand drop, for control.</td></tr>
</tbody>
</table></div>
<h2>Common backhand mistakes</h2>
<ul>
<li><b>Running around the backhand.</b> Listed by Tyler in The Dink's complete backhand guide.</li>
<li><b>Arming the ball.</b> Swinging with the arm instead of turning the shoulders and using the body.</li>
<li><b>Slowing down the swing when you panic.</b> The guide says players who expect to miss tense up and slow the swing.</li>
<li><b>Late contact.</b> The Dink's 3-step guide says late contact forces you to compensate with the wrist or arm.</li>
<li><b>Letting the dominant hand take over</b> on a two-handed backhand.</li>
<li><b>Turning the whole body on a backhand dink,</b> which lets the paddle go behind the wrist.</li>
</ul>
<p>More habits that cost beginners points are in <a href="beginner-pickleball-mistakes.html">beginner pickleball mistakes</a>.</p>
<p>The shot on your dominant side is covered in <a href="pickleball-forehand.html">how to hit a forehand in pickleball</a>.</p>
<h2>Backhand drills</h2>
<p><b>Kitchen to baseline, from The Dink's complete backhand guide.</b> Start at the kitchen and hit a backhand dink. Each time it lands in, take a step back, and keep going until you reach the baseline. Then reverse it and work your way back to the kitchen. The guide says this teaches the feel of the backhand drop and builds consistency.</p>
<p><b>Non-dominant hand only, from The Dink's 3-step guide.</b> Hit backhand drives with only your non-dominant hand on the paddle. The guide suggests at least 50 shots before adding the dominant hand back, held lightly at first.</p>
<p><b>Top-hand forehand, from The Dink's complete backhand guide.</b> Hit forehands using only your non-dominant hand to learn what the top hand should do, then add the bottom hand for a few shadow swings.</p>
<p>More practice ideas, including wall drills, are in <a href="pickleball-drills.html">pickleball drills</a>.</p>
{money_links()}
{faq_html}
{sources([("USA Pickleball: Forehand vs. backhand in pickleball", USAP, f"published April 7, 2026; definitions and key differences; read {CHECKED}"),
          ("The Dink: The complete guide for a better backhand in pickleball", DINK, f"May 11, 2026; summary of Universal Rackets instructor Tyler's breakdown: shoulder turn, drive checkpoints, dink, drop, one vs two hands, drills; read {CHECKED}"),
          ("The Dink: How to hit a backhand like a 5.0, a 3-step guide", DINK3, f"May 8, 2026; footwork, grip and which hand leads, citing Aylex Pickleball Academy; read {CHECKED}"),
          ("PlayPickleball: Pickleball backhand 101", PP, f"Barrett and Danea Bass, March 26, 2025; backhand returns, dinks, drive and counter; read {CHECKED}")])}
{more("guides/pickleball-backhand.html")}'''
    page("guides/pickleball-backhand.html", "How to Hit a Backhand in Pickleball: Grip, Footwork and Drills", body,
         "How to hit a backhand in pickleball: the shoulder turn, grip, contact point, backhand dink, drive, drop and return, one vs two hands, mistakes and drills.",
         fresh={"checked": CHECKED, "faq": FAQ}, schema=[faq_ld])
