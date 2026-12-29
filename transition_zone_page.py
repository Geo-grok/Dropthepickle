"""Transition zone guide: /guides/pickleball-transition-zone.

Definition from USA Pickleball's transition area tips. The zone system comes from The Dink's write-up of Richard Pickleball's
3-zone video, the traffic-light reads and two drills from PlayPickleball (Barrett and Danea Bass), and the ladder drill from
The Dink's write-up of a Selkirk TV video. All read on CHECKED. We did not test anything. No numbers of our own.
"""
import datetime as _dt

CHECKED = "2026-12-29"
USAP_TZ = "https://usapickleball.org/pickleball-skills/level-four/pickleball-transition-area-and-reset-tips/"
DINK_3Z = "https://www.thedinkpickleball.com/pickleball-transition-zone-3-keys-to-master-it/"
PP_TZ = "https://www.playpickleball.com/pickleball-transition-zone-drills/"
DINK_LAD = "https://www.thedinkpickleball.com/master-the-pickleball-transition-zone-with-this-ladder-drill/"

FAQ = [
    ("What is the transition zone in pickleball?",
     "It's the part of the court between the kitchen (non-volley zone) and the baseline, also called no man's land. USA Pickleball describes it as the space from about a foot or two behind the kitchen to a foot or two in front of the baseline. You have to pass through it to get from the baseline to the kitchen line."),
    ("Why is the transition zone called no man's land?",
     "Because it's one of the hardest places to play from. USA Pickleball says opponents can easily drive the ball down at your feet there, which leaves you few good shots. The Dink's write-up of Richard Pickleball adds that in the middle of the court a fast ball at your chest and a slow ball at your feet are both live, so you can't rule anything out."),
    ("How do you get through the transition zone?",
     "Move forward after good shots and stop when you're under pressure. PlayPickleball's traffic-light read: if your opponent's paddle is below the waist, move up; between waist and chest, move with caution; at shoulder height or above, hold your ground. USA Pickleball's advice is to stay low, hit controlled shots and move with purpose."),
    ("Should you reset or attack from the transition zone?",
     "It depends on the ball. PlayPickleball's rule of thumb: attack a high ball that isn't going out, attack a hip-to-chest ball only if you're balanced, and reset anything at thigh height or below. A reset softens the ball into the kitchen so you can keep moving forward."),
    ("Where should you hold your paddle in the transition zone?",
     "In Richard Pickleball's system, as written up by The Dink, it depends on where you are. One to two steps inside the baseline, keep the paddle low and play short hops. One to two steps behind the kitchen line, keep the paddle up, because a ball hit at your feet from that close can't carry much pace."),
    ("What is a good transition zone drill?",
     "Try the ladder drill from Selkirk TV, as described by The Dink. A partner feeds from the kitchen while you start at the baseline. Hit each ball at about 50 to 60 percent pace, take two or three steps forward after contact, and aim to reach the kitchen line by the fourth ball."),
]


def make_page(page, e, faq, sources, money_links, more):
    checked = _dt.date.fromisoformat(CHECKED).strftime("%B %-d, %Y")
    faq_html, faq_ld = faq(FAQ)
    x = lambda u, t: f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'
    body = f'''<h1>The pickleball transition zone: how to get through no man's land</h1>
<p class="meta">From USA Pickleball, The Dink and PlayPickleball coaching write-ups. All read {checked}.</p>
<h2>The short answer</h2>
<ul>
<li><b>What is it?</b> The middle of the court, between the baseline and the kitchen line. Also called no man's land.</li>
<li><b>Why is it hard?</b> Opponents can hit hard at your chest or soft at your feet, and both work.</li>
<li><b>What to do:</b> keep moving forward after good shots, stop and split step when you're under pressure, and reset low balls.</li>
<li><b>When to move up:</b> when your opponent's paddle is low. When it's up, hold your ground.</li>
</ul>
<h2>Where the transition zone is</h2>
<p>{x(USAP_TZ, "USA Pickleball")} defines no man's land, or the transition area, as the space from about a foot or two behind the kitchen to a foot or two in front of the baseline. Most points are won at the kitchen line, so players are taught to move through the middle quickly. You can't skip it, though. Every trip from the baseline to the kitchen passes through it. Court measurements: <a href="pickleball-court-dimensions.html">pickleball court dimensions</a>.</p>
<h2>Split it into three zones</h2>
<p>The Dink wrote up a three-zone system from coach Richard Pickleball ({x(DINK_3Z, "The Dink, August 26, 2026")}). Instead of one big middle, it treats the space as three areas, each with its own job:</p>
<div class="tbl"><table><thead><tr><th>Zone</th><th>Where</th><th>Paddle</th><th>Job</th></tr></thead><tbody>
<tr><th scope="row">T1</th><td>One to two steps inside the baseline</td><td>Low</td><td>Short hops. Let balls above your waist go, and push the ball deep if things go wrong.</td></tr>
<tr><th scope="row">No man's land</th><td>The middle, more than two steps from both lines</td><td>Nowhere is safe</td><td>Get through it. A ball at your chest and a ball at your feet are both live here.</td></tr>
<tr><th scope="row">T2</th><td>One to two steps behind the kitchen line</td><td>Up</td><td>Counter or reset. A ball hit at your feet from that close can't carry much pace.</td></tr>
</tbody></table></div>
<p>How far to move after your third shot depends on how good it was. In the same write-up, a great third shot means you go all the way to the kitchen, a decent one gets you to T2, a weak one keeps you in T1, and a pop-up means you back off and reset the point. Need a better third shot first? See <a href="third-shot-drop.html">the third shot drop</a>.</p>
<p>Richard Pickleball's T1 shortcut, as The Dink reports it, is that a ball still above your belly button when it reaches you there is going out. Treat that as a coach's rule of thumb, not a rulebook line. If you're unsure, play it.</p>
<h2>Traffic lights: when to move forward</h2>
<p>{x(PP_TZ, "PlayPickleball")} coaches Barrett and Danea Bass use two sets of traffic lights. The first one is about your opponent's paddle after you hit:</p>
<ul>
<li><b>Red:</b> their paddle is at shoulder height or above. Don't move forward. They're ready to attack.</li>
<li><b>Yellow:</b> their paddle is between waist and chest. They might drive it, so move with caution.</li>
<li><b>Green:</b> their paddle is below the waist. Move up to the kitchen line. They're unlikely to attack.</li>
</ul>
<p>The second set is about the ball coming to you:</p>
<ul>
<li><b>Green ball:</b> high and not going out. Attack it.</li>
<li><b>Yellow ball:</b> hip to chest height. Attack it only if your feet are set and you're balanced.</li>
<li><b>Red ball:</b> thigh height or lower. Don't attack. <a href="pickleball-reset.html">Reset</a> it into the kitchen.</li>
</ul>
<p>Whenever you stop, stop balanced. A <a href="pickleball-split-step.html">split step</a> as your opponent hits lets you go either way.</p>
<h2>Three transition zone drills</h2>
<ol>
<li><b>Ladder drill.</b> From a Selkirk TV video written up by {x(DINK_LAD, "The Dink (September 3, 2026)")}. Start at the baseline, paddle low, with a continental grip. A partner at the kitchen line feeds you. Hit each ball at about 50 to 60 percent pace, take two or three steps forward after contact, and aim to reach the kitchen line by the fourth ball. The point is to keep moving, not to hit perfect shots.</li>
<li><b>Work-up drill.</b> From PlayPickleball. Start at the baseline with your partner at the opposite kitchen line. They feed a return-like ball and you work your way up, reading their paddle each time to decide whether to move forward, stay or back up.</li>
<li><b>Reset drill.</b> Also from PlayPickleball. Stand in the middle of the court while your partner at the kitchen line hits speed-ups at you. Call each ball green, yellow or red and play it that way. Go for five minutes, then switch.</li>
</ol>
<p>More practice ideas, including the Slinky drill for shots from every depth, are in our <a href="pickleball-drills.html">pickleball drills guide</a>. How this fits into a whole doubles point: <a href="pickleball-doubles-strategy.html">doubles strategy</a>. If your soft shots keep floating, see <a href="how-to-stop-popping-up-pickleball.html">how to stop popping up the ball</a>.</p>
{money_links()}
{faq_html}
{sources([("USA Pickleball: Pickleball transition area and reset tips", USAP_TZ, f"September 30, 2025; read {CHECKED}"),
          ("The Dink: The 3-zone system that makes pickleball transitions easy", DINK_3Z, f"August 26, 2026, from Richard Pickleball's video; read {CHECKED}"),
          ("PlayPickleball: Pickleball transition zone, how to read your opponent", PP_TZ, f"April 25, 2024, Barrett and Danea Bass; read {CHECKED}"),
          ("The Dink: Master the pickleball transition zone with this ladder drill", DINK_LAD, f"September 3, 2026, from a Selkirk TV video; read {CHECKED}")])}
{more("guides/pickleball-transition-zone.html")}'''
    page("guides/pickleball-transition-zone.html", "Pickleball Transition Zone: How to Get Through No Man's Land", body,
         "What the pickleball transition zone (no man's land) is, where to stand and hold your paddle, when to move up or reset, and 3 drills to practice it.",
         fresh={"checked": CHECKED, "faq": FAQ}, schema=[faq_ld])
