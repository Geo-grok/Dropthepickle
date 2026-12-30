"""How to beat a banger guide: /guides/how-to-beat-a-banger.

Block volley from USA Pickleball's defensive vs offensive volleys tips and The Dink's write-up of Better Pickleball (coach CJ).
The 4-step drive defense from The Dink's write-up of Mari Humberg Pickleball. Out-ball reads, keeping bangers deep, the backhand
target and the seesaw read from PlayPickleball (Barrett and Danea Bass). Body-hit fault from USA Pickleball 2027 Official Rulebook, rule 10.C.3 (effective January 1, 2027). All read on CHECKED. We did not test anything. No numbers of our own.
"""
import datetime as _dt

CHECKED = "2026-12-30"
USAP_VOL = "https://usapickleball.org/blog/defensive-vs-offensive-volleys-at-the-kitchen/"
DINK_CJ = "https://www.thedinkpickleball.com/how-to-beat-a-banger-in-pickleball-2-key-fixes/"
DINK_MH = "https://www.thedinkpickleball.com/mari-humberg-how-to-handle-drives-and-beat-bangers-in-4-steps/"
PP_7 = "https://www.playpickleball.com/tips-to-beat-a-banger-pickleball/"
USAP_R27 = "https://usapickleball.org/wp-content/uploads/usa-pickleball-official-rulebook-2027.pdf"

FAQ = [
    ("What is a banger in pickleball?",
     "A banger is a player who drives almost every ball hard instead of dropping or dinking. PlayPickleball describes bangers as players who keep driving the ball back at you and try to bully their way from the baseline to the kitchen line."),
    ("How do you beat a banger in pickleball?",
     "Don't try to out-hit them. Split step as they swing, block or punch the drive with a short motion out in front, let drives above your belly button go, and keep your returns low at their feet so they can't drive again. The Dink's write-up of coach CJ (Better Pickleball) puts it simply: hitting back with pace just feeds the banger."),
    ("Should I let a banger's drives go out?",
     "Often, yes. In The Dink's write-up of Mari Humberg, most hard drives that arrive above your belly button are going out. PlayPickleball adds three reads: the hitter is close to the net, they hit up from a low contact point, or they are running forward. Under USA Pickleball's fault rules, once you touch the ball, or it touches you, the rally is yours to lose."),
    ("What if a hard drive hits me?",
     "You lose the rally. USA Pickleball rule 10.C.3 (2027 Official Rulebook, effective January 1, 2027) makes it a fault on the player if the ball hits that player or anything they wear or carry, unless it hits the paddle or a hand below the wrist joint that is in contact with the paddle. Standing outside the court doesn't help: the ball has to land out before it touches you."),
    ("How do you hit a block volley?",
     "USA Pickleball's tips: keep a loose grip, point the paddle tip at the incoming ball and don't swing. The Dink's write-up of coach CJ adds weight forward on the balls of your feet, arms out in front and the paddle face square to the ball, so its pace slows down instead of popping up."),
    ("Should I block or counter a hard drive?",
     "Coaches differ. USA Pickleball and The Dink's write-up of coach CJ teach a soft block that resets the ball into the kitchen. PlayPickleball and Mari Humberg suggest a short, compact punch aimed deep or low, because softening a hard drive takes a lot of touch. Either way, keep the motion short and out in front of you."),
]


def make_page(page, e, faq, sources, money_links, more):
    checked = _dt.date.fromisoformat(CHECKED).strftime("%B %-d, %Y")
    faq_html, faq_ld = faq(FAQ)
    x = lambda u, t: f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'
    body = f'''<h1>How to beat a banger in pickleball</h1>
<p class="meta">From USA Pickleball, The Dink and PlayPickleball coaching write-ups. All read {checked}.</p>
<h2>The short answer</h2>
<ul>
<li><b>Don't match their power.</b> Pace back is exactly what a banger wants.</li>
<li><b>Get set before they swing.</b> Move in after every return and split step as they hit.</li>
<li><b>Let high drives go.</b> A hard ball above your belly button is often going out.</li>
<li><b>Block or punch, short and out in front.</b> No big backswing.</li>
<li><b>Keep the ball low at their feet</b> so they have to hit up, not drive.</li>
</ul>
<h2>Why bangers win, and why hitting harder doesn't work</h2>
<p>In {x(DINK_CJ, "The Dink's write-up")} of coach CJ from Better Pickleball, a banger's whole game depends on pace. When you send the ball back hard, they just redirect what you gave them, and you get pushed further back until one goes into the net or long. The fix is shot choice, not muscle: take the pace off, and let their misses be their problem.</p>
<h2>Step 1: Move in and split step as they hit</h2>
<p>The Dink's {x(DINK_MH, "write-up of Mari Humberg Pickleball")} says the most common mistake is standing at the baseline after your return. Go in after every return, even a bad one. A weak return is more reason to move up, not less.</p>
<p>How you move matters just as much. Stop with a <a href="pickleball-split-step.html">split step</a> the moment your opponent makes contact, weight on the balls of your feet and paddle in front at chest height. You don't need to be at the kitchen line yet. A couple of feet behind it is fine, as long as you're balanced when they swing. If a hard ball reaches you before you get there, block it back soft with a <a href="pickleball-reset.html">reset</a> and keep moving up.</p>
<h2>Step 2: Let the out balls go</h2>
<p>Mari Humberg's rule of thumb, via The Dink: most hard drives that come at you above your belly button are going out. Players say it's too fast to react, but often they're swinging at balls that were never in. {x(PP_7, "PlayPickleball")} (Barrett and Danea Bass) lists three reads that a drive is likely out:</p>
<ul>
<li><b>Where they are.</b> A big swing from the middle of the court or closer has less room to land in than one from behind the baseline. The Dink's write-up of coach CJ makes the same call: once a banger steps two or three feet inside the baseline, more of their drives sail.</li>
<li><b>Where they make contact.</b> A hard swing at a low ball has to go up, so it's more likely to fly long. A high contact point lets them hit down with topspin and keep it in.</li>
<li><b>Their momentum.</b> A player sprinting toward the net while driving is more likely to hit it out.</li>
</ul>
<p>Commit early. The Dink's advice is to either play the ball or let it go, never half-swing. And step out of the way: under rule 10.C.3 in the {x(USAP_R27, "USA Pickleball 2027 Official Rulebook")} (effective January 1, 2027), a ball that hits you before it lands is your fault, even if you're standing outside the court, unless it hits the paddle or a hand below the wrist joint that is in contact with the paddle.</p>
<h2>Step 3: Block or punch, don't swing</h2>
<p>{x(USAP_VOL, "USA Pickleball's block volley tips")}: keep a loose, relaxed grip, point the paddle tip at the incoming ball and don't swing. A tight grip sends it long, and any extra motion pushes it past the kitchen. Use the banger's power instead of fighting it.</p>
<p>The Dink's write-up of coach CJ adds three checkpoints:</p>
<ol>
<li><b>Weight forward.</b> On your heels, the paddle face opens and the ball goes up.</li>
<li><b>Arms out in front.</b> A paddle tucked against your chest has no room to absorb anything.</li>
<li><b>Paddle face square to the ball.</b> Let the face slow the ball down. No punch, no shoulder turn.</li>
</ol>
<p><b>Soft block or short punch?</b> Coaches split here. Mari Humberg, via The Dink, says softening a hard drive takes elite touch and recommends a short punch or block out in front, aimed middle and low. PlayPickleball suggests a short, compact counter driven deep, using the tricep and keeping the rest quiet. Pick the one you can hit reliably. Both have a short motion. More on soft defense: <a href="pickleball-reset.html">the reset shot</a>. If your blocks float up, see <a href="how-to-stop-popping-up-pickleball.html">how to stop popping up the ball</a>.</p>
<h2>Step 4: Keep the banger deep and low</h2>
<ul>
<li><b>Hit at their feet.</b> PlayPickleball's point: a banger wants to move forward, where they have the power advantage. A ball landing at their feet is very hard to drive hard again. A good <a href="third-shot-drop.html">third shot drop</a> or <a href="how-to-dink.html">low dink</a> does the same job.</li>
<li><b>Go to the backhand.</b> Many bangers favor the forehand drive. PlayPickleball suggests aiming returns and counters at the backhand, which is usually less powerful.</li>
<li><b>Use the seesaw.</b> When they hit up from a low position, get your paddle up to hit down. When they're about to hit down, drop your paddle and defend low.</li>
</ul>
<h2>Drills to practice against bangers</h2>
<ol>
<li><b>Let-it-go drill.</b> From The Dink's write-up of Mari Humberg. Have a partner drive balls at you, and don't swing at anything. Just watch where each ball lands. After ten balls you'll have a clearer idea of which ones were going in.</li>
<li><b>Block wall.</b> Use our drills guide's Fast Hands and wall drills to get your paddle out in front faster, then practice a loose-grip block with no swing.</li>
<li><b>Dink, dink, dink, bang, reset.</b> PlayPickleball's pattern from our drills guide: three dinks, a speed-up, then a soft block reset.</li>
</ol>
<p>All of these are in our <a href="pickleball-drills.html">pickleball drills guide</a>. Big drives often come off the serve return, so see <a href="pickleball-return-of-serve.html">return of serve</a> for where to aim. Whole-point plan: <a href="pickleball-doubles-strategy.html">doubles strategy</a>.</p>
{money_links()}
{faq_html}
{sources([("USA Pickleball: Defensive vs. offensive volleys at the kitchen", USAP_VOL, f"block volley tips; read {CHECKED}"),
          ("The Dink: Why you keep losing to bangers (and how to stop it)", DINK_CJ, f"September 15, 2026, from Better Pickleball's video (coach CJ); read {CHECKED}"),
          ("The Dink: Why you keep getting beat by bangers (and the 4-step fix)", DINK_MH, f"August 31, 2026, from Mari Humberg Pickleball's video; read {CHECKED}"),
          ("PlayPickleball: 7 tips to beat a pickleball banger", PP_7, f"April 11, 2024, Barrett and Danea Bass; read {CHECKED}"),
          ("USA Pickleball 2027 Official Rulebook (PDF)", USAP_R27, f"rule 10.C.3, ball contacting a player; published December 18, 2026; effective January 1, 2027; read {CHECKED}")])}
{more("guides/how-to-beat-a-banger.html")}'''
    page("guides/how-to-beat-a-banger.html", "How to Beat a Banger in Pickleball: Block, Let It Go", body,
         "How to beat a banger in pickleball: split step, let high drives go out, block hard drives with a loose grip, keep the ball at their feet, plus drills and FAQ.",
         fresh={"checked": CHECKED, "faq": FAQ}, schema=[faq_ld])
