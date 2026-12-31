"""Pickleball footwork guide: /guides/pickleball-footwork.

Technique comes from USA Pickleball, Pickleball.com (Michael Loyd) and The Dink.
All read on CHECKED. We did not test anything.
"""
import datetime as _dt

CHECKED = "2026-12-31"
USAP = "https://usapickleball.org/strategies/basic-kitchen-line-footwork-to-move-more-efficiently/"
USAP_SS = "https://usapickleball.org/pickleball-skills/level-four/how-to-master-the-split-step-for-faster-reactions/"
PBC = "https://pickleball.com/learn/a-closer-look-at-pickleball-footwork-with-michael-loyd"
DINK = "https://www.thedinkpickleball.com/how-to-improve-pickleball-footwork-5-pro-drills/"

FAQ = [
    ("What is proper footwork in pickleball?",
     "Stay low and balanced, split step as your opponent hits, shuffle sideways near the kitchen, and take small adjustment steps as you reach the ball. USA Pickleball recommends a wide, low stance with bent knees. Michael Loyd, in Pickleball.com's footwork lesson, adds that you should bend at the knees rather than the waist and move your feet before you swing."),
    ("What are the best pickleball footwork drills for beginners?",
     "The Dink suggests the split step activation drill and the figure-8 shuffle for beginners. The first pairs a small hop with a cue, then two side shuffles. The second builds sideways movement around two cones or water bottles. Neither needs a ball."),
    ("Should you cross your feet when moving sideways in pickleball?",
     "Usually no. USA Pickleball says to shuffle side to side at the kitchen and not to cross your feet when moving laterally, except for a quick crossover on your backhand side if absolutely necessary. Michael Loyd advises side shuffling at the kitchen so your hips, paddle and eyes stay toward the net."),
    ("Can you practice pickleball footwork drills at home without a court?",
     "Yes. The Dink says the shadowing drill, lateral shuffles and the split step drill can be done in any open space, such as a driveway, a gym floor or a living room. For the split step drill, your own voice can serve as the cue if you are alone."),
    ("How do you recover after a wide shot in pickleball?",
     "Michael Loyd says to recover diagonally toward the center after a wide shot, because that cuts off more angles than running straight back. In doubles, he says both partners should shuffle back toward the center together while keeping an eye on each other."),
    ("What shoes should you wear for pickleball footwork drills?",
     "The Dink recommends court-specific shoes with lateral reinforcement and a non-marking rubber outsole. It says running shoes are not a substitute because they bend mostly along the length of the foot rather than supporting side-to-side movement."),
]


def make_page(page, e, faq, sources, money_links, more):
    checked = _dt.date.fromisoformat(CHECKED).strftime("%B %-d, %Y")
    faq_html, faq_ld = faq(FAQ)
    x = lambda u, t: f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'
    body = f'''<h1>Pickleball footwork drills for beginners</h1>
<p class="meta">Technique from {x(USAP, "USA Pickleball")}, {x(PBC, "Pickleball.com")} and {x(DINK, "The Dink")}. All read {checked}.</p>
<h2>The short answer</h2>
<ul>
<li><b>Ready:</b> keep a low, balanced stance and split step as your opponent hits the ball.</li>
<li><b>Move:</b> shuffle sideways at the kitchen line, then use small steps to get the right distance from the ball.</li>
<li><b>Hit and recover:</b> set your feet before you swing, then work back toward the center.</li>
<li><b>Practice:</b> start with no-ball drills on your own, then add a partner's feeds.</li>
</ul>
<h2>Proper pickleball footwork</h2>
<p>Good footwork gets you to the ball early and in balance. {x(DINK, "The Dink")} describes it as quick, low steps on the balls of your feet, with your knees slightly bent. {x(USAP, "USA Pickleball")} notes that many players at the kitchen line rely on their arms when the ball is below net height. It recommends a wide, low stance with bent knees instead, which helps with resets, volleys and dinks and makes it less likely that you will lose your balance and step into the kitchen after contact.</p>
<p>In {x(PBC, "a Pickleball.com lesson with Michael Loyd")}, Loyd says to bend at the knees, not at the waist. That keeps your head up so you can see the court, and it lowers your center of gravity for changes of direction. His cue for the order of a shot is feet first, hands second: move before you swing.</p>
<h2>Which step to use</h2>
<div class="tbl"><table>
<thead><tr><th>Situation</th><th>Movement</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Your opponent is hitting the ball</td><td>Split step</td><td>A small, balanced hop that lets you push off in any direction.</td></tr>
<tr><td>The ball goes to either side of you at the kitchen</td><td>Side shuffle</td><td>Keeps your chest and paddle facing the net.</td></tr>
<tr><td>You are almost at the ball</td><td>Small adjustment steps</td><td>Sets the spacing so you do not have to lunge.</td></tr>
<tr><td>You are moving from the baseline toward the kitchen</td><td>Move forward, stop and split step</td><td>Leaves you balanced when the opponent hits.</td></tr>
<tr><td>You have just hit a wide shot</td><td>Recover diagonally toward the center</td><td>Covers more of the angles your opponents can use.</td></tr>
</tbody>
</table></div>
<h2>Split step timing</h2>
<p>{x(USAP_SS, "USA Pickleball's split step lesson")} says to begin a small hop just before your opponent hits. Be in the air as their paddle meets the ball, and land the moment the ball leaves their paddle. The split step also stops your forward momentum when you are moving up to the kitchen, and USA Pickleball says you cannot hit an effective reset while you are still in motion.</p>
<p>The sources describe weight on the feet slightly differently. USA Pickleball says to stay on your toes so you are not caught flat-footed. Loyd says to keep your weight on the balls of your feet, not on your toes or heels. The Dink also puts the weight on the balls of the feet. All three agree that you should not wait flat-footed. For more on timing and landing, read <a href="pickleball-split-step.html">the pickleball split step</a>.</p>
<h2>Shuffling at the kitchen line</h2>
<p>USA Pickleball calls the side-to-side shuffle the most effective way to stay centered at the kitchen, keep the ball in front of you and keep your swings compact. It advises against crossing your feet during lateral movement, with one exception: a quick crossover to your backhand side if it is absolutely necessary. Crossing your feet toward your forehand side slows you down and upsets your balance, according to USA Pickleball.</p>
<p>Loyd gives the same default advice: do not turn your hips away from the net at the kitchen, because it costs you vision and balance. He also prefers micro adjustments to lunging. Large steps cover ground, but they can leave you off balance if the ball ends up too close.</p>
<p>If your momentum carries you into the kitchen during a volley, that can be a fault. See <a href="pickleball-kitchen-rules.html">pickleball kitchen rules</a>.</p>
<h2>Moving forward and recovering</h2>
<p>Loyd says not to sprint through the transition zone without stopping. Stop, split step and set your feet every time your opponent contacts the ball, and keep facing forward. Our <a href="pickleball-transition-zone.html">transition zone guide</a> covers where to stand and when to move up, and <a href="pickleball-reset.html">the pickleball reset</a> covers the soft shot you hit from mid-court.</p>
<p>After a wide shot, Loyd recommends recovering diagonally toward the center. He says that cuts off more angles than running straight back. In doubles, keep your partner in your peripheral vision and recover together. <a href="pickleball-doubles-strategy.html">Doubles strategy</a> explains how partners divide the court.</p>
<h2>Pickleball footwork drills you can do alone</h2>
<p>Before these drills, use our <a href="pickleball-warmup.html">pickleball warm-up routine</a> to loosen up.</p>
<h3>1. Split step and shuffle</h3>
<p>The Dink suggests this as a starting drill for beginners. Stand at the kitchen line in your ready position. Have a partner call a direction, or call one yourself. On the cue, make a small hop and land on both feet, shuffle two steps that way, and recover to the center. The Dink's version is 15 to 20 repetitions on each side, with the focus on timing rather than speed.</p>
<h3>2. Figure-8 shuffle</h3>
<p>From The Dink: place two cones or water bottles about 10 feet apart at the kitchen line. Shuffle sideways around them in a figure-8, staying low with your paddle ready. Keep your chest toward the net and do not cross your feet. The Dink suggests 30-second intervals with 15 seconds of rest, for three to five rounds.</p>
<h3>3. Move forward and stop</h3>
<p>The Dink's transition drill starts at the baseline. Move quickly forward, stop at mid-court with both feet down, your weight balanced and your knees bent, and make a practice volley or dink. Return to the baseline and repeat. The Dink uses a fast start and a hard stop for 10 to 12 repetitions. To practice Loyd's version with a partner, stop and split step each time your partner hits a ball.</p>
<h3>4. Shadow movement</h3>
<p>Also from The Dink: at the kitchen line, call out a sequence such as left, right, back, forward, stop, left, recover, and move through it without a ball. Use sequences of 8 to 10 movements, then rest.</p>
<h2>Pickleball footwork drills with a partner</h2>
<p>These come from Michael Loyd's Pickleball.com lesson.</p>
<h3>5. Land on the call</h3>
<p>Your partner stands across the net and calls out every time they swing. Try to land your split step at that exact moment.</p>
<h3>6. Random kitchen shuffles</h3>
<p>Stand at the kitchen line while your partner feeds balls to random sides. Shuffle to each ball along the kitchen line without crossing your feet.</p>
<h3>7. Low rallies</h3>
<p>Rally with a partner while staying low, as if you were about to sit down in a chair. This practices the bent-knee stance while you are actually hitting.</p>
<h3>8. Micro-step rallies</h3>
<p>Your partner feeds balls in, and you play them without taking any step longer than the length of your shoe. That forces you to make small adjustments before every shot. Once you are comfortable, use the same spacing in a cooperative <a href="how-to-dink.html">dink</a> rally.</p>
<h3>9. Recover as a pair</h3>
<p>Bring in another player so the two of you stand together at the kitchen line. After every wide shot, shuffle back toward the center together.</p>
<p>The Dink and Loyd differ on reaching for wide balls. The Dink includes a lateral lunge-and-recover drill, in which you step wide, reach toward an imagined ball and push straight back to the center. Loyd advises against lunging and teaches small adjustment steps instead. If you practice wide reaches, start slowly; The Dink says that if your knee drifts inward, slow down and shorten the reach before speeding up.</p>
<h2>Common pickleball footwork mistakes</h2>
<ul>
<li><b>Standing flat-footed.</b> The Dink says to get your weight onto the balls of your feet so you can react.</li>
<li><b>Crossing your feet on routine sideways moves.</b> Shuffle to keep a wide base and stay able to change direction.</li>
<li><b>Hitting while still moving forward.</b> Stop and split step before the ball arrives.</li>
<li><b>Staying out wide after a shot.</b> The Dink lists failing to recover toward the center as a common mistake, and Loyd's recovery is diagonal.</li>
<li><b>Letting your feet slow down when you are tired.</b> Loyd says footwork is the first thing to go when you are tired. When that happens, he reminds himself to use soft hands and quick feet.</li>
</ul>
<p>For shoe fit and the difference between court shoes and running shoes, see <a href="how-to-choose-pickleball-shoes.html">how to choose pickleball shoes</a>. To combine movement with hitting practice, try our <a href="pickleball-drills.html">pickleball drills</a>.</p>
{money_links()}
{faq_html}
{sources([("USA Pickleball: Basic kitchen line footwork to move more efficiently", USAP, f"published October 1, 2024; shuffling, crossing feet and low stance; read {CHECKED}"),
          ("USA Pickleball: How to master the split step for faster reactions", USAP_SS, f"published October 1, 2024; split step purpose and timing; read {CHECKED}"),
          ("Pickleball.com: A closer look at pickleball footwork with Michael Loyd", PBC, f"Victoria Radnothy, October 22, 2025; stance, spacing, transitions, recovery and partner drills; read {CHECKED}"),
          ("The Dink: How to improve pickleball footwork", DINK, f"May 10, 2026; solo and beginner drills, common mistakes and shoes; read {CHECKED}")])}
{more("guides/pickleball-footwork.html")}'''
    page("guides/pickleball-footwork.html", "Pickleball Footwork Drills for Beginners: Solo & Partner", body,
         "Learn pickleball footwork drills for beginners: split steps, shuffles and recovery, with solo and partner drills and fixes for common mistakes.",
         fresh={"checked": CHECKED, "faq": FAQ}, schema=[faq_ld])
