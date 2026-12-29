"""Pickleball speed-up guide: /guides/pickleball-speed-up.

Technique comes from USA Pickleball, The Dink (October 1, 2026) and PlayPickleball
(Barrett and Danea Bass, March 20, 2024). All read on CHECKED. We did not test anything.
No numbers of our own.
"""
import datetime as _dt

CHECKED = "2026-12-29"
USAP = "https://usapickleball.org/pickleball-skills/level-three/what-is-a-speedup-and-when-to-use-a-speedup/"
DINK = "https://www.thedinkpickleball.com/how-to-hit-a-speed-up-in-pickleball-advanced-pickleball-tips/"
PP = "https://playpickleball.com/pickleball-speed-up-shot-drills/"

FAQ = [
    ("What is a speed up in pickleball?",
     "USA Pickleball says a speedup is when you are at the kitchen and you hit the ball hard at your opponents instead of dinking it back. It can be hit off the bounce or out of the air. The Dink describes it as a sudden change of pace from a soft kitchen exchange, usually aimed at the opponent's body or hip."),
    ("When should you speed up the ball?",
     "USA Pickleball says the best chances are when the ball rises above the net, when your feet are set at the kitchen line, and when opponents leave a hole down the line or through the middle. It says to avoid balls that peak halfway down the net or lower. PlayPickleball says to look for a passive dink, a deeper dink, and a ball that bounces high."),
    ("How do you hit a speed up?",
     "PlayPickleball says to keep the swing short and compact, use topspin with the paddle tip starting down, and hit at about 60 percent rather than a full swing. The Dink says the shot should look like your dink until the last moment, with no big backswing, and contact out in front between the waist and the chest."),
    ("Where should you aim a speed up?",
     "The Dink says to aim at the body, especially the paddle-side shoulder or the hip, not the open court. PlayPickleball says a useful target is between the opponent's right hip area and the forehand side, so they have to guess between a backhand and a forehand."),
    ("What should you do after you speed up?",
     "The Dink says to expect the ball to come back. A straight speed up tends to come back straight, and a crosscourt speed up tends to come back on the diagonal. Get the paddle up and out front before the follow-through finishes. If you are the one defending, The Dink says to use soft hands and block the ball back into the kitchen rather than trying to out-hit it."),
    ("Should beginners learn the speed up first?",
     "The Dink says attacking is a skill you add on top of a reliable soft game. It suggests being able to dink twenty balls in a row crosscourt without popping one up before you lean on the speed up."),
]


def make_page(page, e, faq, sources, money_links, more):
    checked = _dt.date.fromisoformat(CHECKED).strftime("%B %-d, %Y")
    faq_html, faq_ld = faq(FAQ)
    x = lambda u, t: f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'
    body = f'''<h1>How to hit a speed up in pickleball</h1>
<p class="meta">Technique from {x(USAP, "USA Pickleball")}, {x(DINK, "The Dink")} and {x(PP, "PlayPickleball")}. All read {checked}.</p>
<h2>The short answer</h2>
<ul>
<li><b>What is it?</b> A hard shot from the kitchen line, hit instead of a dink, off the bounce or out of the air.</li>
<li><b>When?</b> When the ball is high enough, your feet are set, and you are not stretched out.</li>
<li><b>How?</b> Keep the swing compact, disguise it, and aim at the body rather than the open court.</li>
<li><b>Then what?</b> Expect a counter. Get your paddle up, or reset the ball if you are the one defending.</li>
</ul>
<h2>What a speed up is</h2>
<p>{x(USAP, "USA Pickleball")} says a speedup is when you are at the kitchen and you choose to hit the ball hard at your opponents instead of dinking it back. You can do it off the bounce or out of the air. The name comes from taking a ball that was hit soft and speeding it up. USA Pickleball calls it a way to change the pace and catch opponents who are planning to keep dinking.</p>
<p>{x(DINK, "The Dink")} describes the same shot as a sudden gear change from the kitchen line: you are dinking, the ball sits up, and you accelerate it at the opponent's body or hip to force a rushed reply. The Dink says the speed up almost never ends the rally by itself. It is used to start a hands battle, and it quotes PPA pro Ava Ignatowich as saying the shot is designed to force a weak reply you can put away on the next ball.</p>
<h2>When to speed up</h2>
<p>USA Pickleball says a speedup is only as good as the decision behind it. It lists three things to look for:</p>
<ul>
<li><b>Height of the ball.</b> The higher the ball, the easier it is to speed up. The best chances are when the ball rises above the net. Off the bounce, wait at least for a ball that comes close to that. Avoid balls that peak halfway down the net or lower.</li>
<li><b>Your positioning.</b> Speed up only if you are at the kitchen line with your feet set. If you are still moving, the shot is harder, and you will be out of position if the opponent counters.</li>
<li><b>Openings.</b> A hole down the line or through the middle is a good chance to speed up.</li>
</ul>
<p>{x(PP, "PlayPickleball")}, in a March 20, 2024 article by Barrett and Danea Bass, says you should not speed up every dink. It names three kinds of balls:</p>
<ul>
<li><b>Passive, not aggressive.</b> An aggressive dink that pushes you around or pulls you off balance is a poor ball to speed up. A slower dink with little spin is easier.</li>
<li><b>Deeper, not shallow.</b> A shallow dink that pulls you close to the net is hard to speed up, because the ball often goes into the net or out. A deeper dink that pushes you back is easier.</li>
<li><b>A higher bounce.</b> A ball that barely bounces is hard to speed up from down low. Look for a dink that bounces higher.</li>
</ul>
<p>The Dink adds a height rule of its own: off the bounce, do not attack a ball below the knee, and treat waist height or higher as the window. Out of the air, it calls anything below hip level in front of you a trap. It also says balance matters as much as height. If you are stretched wide or still recovering, reset instead. For that soft defensive shot, see <a href="pickleball-reset.html">the pickleball reset</a>.</p>
<p>Our <a href="pickleball-doubles-strategy.html">doubles strategy</a> guide uses The Dink's speed-up rule from Michael Loyd: attack only when the ball is above net height.</p>
<h2>How to hit a speed up</h2>
<p>PlayPickleball says the swing should be short and compact. Because you are at the kitchen line, it says to hit topspin so the ball drops in: start with the paddle tip down, and let the tip rotate from about 5 o'clock toward 1 or 2 o'clock as you hit through. It says a big backswing often sends the ball out, and that you should use about 60 percent pace rather than a full swing.</p>
<p>The Dink says disguise matters more than power. The speed up should look like your dink until late in the motion. Keep the same setup and paddle path, then snap, with no backswing. If the opponent sees the elbow load up, they can step into the counter. Contact should be out in front, between the waist and the chest. The Dink says the backhand flick helps here because the motion is shorter and easier to hide. Forehand speed ups can be powerful, but it says they telegraph more because of the bigger takeback.</p>
<h2>Where to aim</h2>
<p>The Dink says to aim at the body, specifically the hip or the paddle-side shoulder, not the open court. It says the open court is where the opponent's paddle already is. Its targets, in the order it ranks them:</p>
<ol>
<li><b>Paddle-side shoulder.</b> The Dink says this forces the chicken wing and produces the most pop-ups.</li>
<li><b>Hip and belly button.</b> Little room to swing.</li>
<li><b>Dominant foot.</b> The Dink calls this useful against players who stand tall.</li>
</ol>
<p>PlayPickleball describes four zones around the opponent: the backhand side, in front of the body, the right side of the body while they still defend with the backhand, and the forehand hand. It says a good place to aim is between the right side of the body and the forehand hand, so the opponent has to guess. It also says the right hip can force the paddle arm into a chicken wing. For a harder ball aimed at the body, it describes about 80 percent pace as a higher-risk choice, because the ball can go out if the opponent gets out of the way.</p>
<h2>After the speed up, and how to defend one</h2>
<p>The Dink says to assume the ball is coming back. If you speed up straight ahead, the counter tends to come back straight. If you speed up crosscourt, the counter tends to come back on the diagonal. Have the paddle up and out front, around chest height, before the follow-through finishes.</p>
<p>If you are defending a speed up, The Dink says to keep the paddle up and out front, use soft hands, and block the ball back into the kitchen rather than trying to out-hit it. Reset it and make the opponent do it again. That is the reset shot: <a href="pickleball-reset.html">how to hit a pickleball reset</a>. Pop-ups after a rushed block are covered in <a href="how-to-stop-popping-up-pickleball.html">how to stop popping up the ball</a>.</p>
<p>The reset guide covers the compact block used to take pace off a hard ball.</p>
<h2>Speed-up drills</h2>
<p><b>Half-court game, from PlayPickleball.</b> Both players start at the kitchen line. The serve and the return both have to bounce in the kitchen. Dink until one player has a ball worth speeding up, then aim at one of the four zones.</p>
<p><b>Random high ball, from The Dink.</b> Dink crosscourt. Your partner randomly feeds one ball slightly high every eight to ten dinks. Attack only that ball, and dink the rest. Then add the next ball: after you speed up, your partner blocks it back and you play the point out.</p>
<p>More kitchen patterns, including dink, dink, bang, reset, are in <a href="pickleball-drills.html">pickleball drills</a>. For the soft shot that sets this up, see <a href="how-to-dink.html">how to dink</a>.</p>
{money_links()}
{faq_html}
{sources([("USA Pickleball: What is a pickleball speedup and when to use a speedup", USAP, f"published January 1, 2025; ball height, positioning and openings; read {CHECKED}"),
          ("The Dink: How to hit a speed up in pickleball", DINK, f"October 1, 2026; disguise, targets, counters and drills; read {CHECKED}"),
          ("PlayPickleball: When to speed up the ball in pickleball", PP, f"Barrett and Danea Bass, March 20, 2024; passive vs aggressive dinks, depth, bounce height, compact swing and aim; read {CHECKED}")])}
{more("guides/pickleball-speed-up.html")}'''
    page("guides/pickleball-speed-up.html", "How to Hit a Speed Up in Pickleball: When, Where to Aim and Drills", body,
         "How to hit a speed up in pickleball: when the ball is high enough, a compact swing, where to aim, what to do after the counter, and two drills from USA Pickleball, The Dink and PlayPickleball.",
         fresh={"checked": CHECKED, "faq": FAQ}, schema=[faq_ld])
