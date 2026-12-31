"""How to get better at pickleball guide: /guides/how-to-get-better-at-pickleball.

Advice comes from The Dink (skill order and practice plan articles), Pickleball.com (Zane Navratil)
and USA Pickleball's skill level descriptions. All read on CHECKED. We did not test anything.
The weekly routine below is our own suggested routine, not a sourced rule.
"""
import datetime as _dt

CHECKED = "2026-12-31"
DINK_ORDER = "https://www.thedinkpickleball.com/how-to-improve-at-pickleball-the-right-skill-order/"
DINK_PLAN = "https://www.thedinkpickleball.com/how-to-improve-at-pickleball-a-smarter-practice-plan/"
PBC = "https://pickleball.com/learn/seventeen-ways-to-level-up-your-pickleball-game-according-to-zane-navratil"
USAP = "https://usapickleball.org/skill-level/"

FAQ = [
    ("How do you get better at pickleball?",
     "The Dink says improving means building skills in a sequence where each one supports the next: grip and contact, then returning deep and getting to the kitchen line, then the soft game, then the third shot. It suggests picking one layer, drilling it, and only then moving up."),
    ("What should a beginner practice first?",
     "The Dink's practice plan article says serve, return and dink, in that order, because those three shots decide the majority of recreational points and can be practiced against a wall or with one partner."),
    ("How do you get better at pickleball by yourself?",
     "The Dink says a wall counts, and that solo work is where contact quality gets built. Its practice plan suggests using a wall twice a week and pairing it with solo drills. Our drills guide includes wall drills from pro Ava Ignatowich."),
    ("Is playing more games enough to improve?",
     "The Dink says no: games reward the skills you already have and rarely force you to practice the ones you do not. Zane Navratil, in Pickleball.com, puts it as play games for competition and drill for development."),
    ("How do you know what to work on next?",
     "The Dink suggests tracking your errors for three sessions, writing down which shot you missed and where you were standing, and working on whatever shows up most."),
    ("How do you measure improvement?",
     "The Dink suggests measuring something you control, such as unforced errors per game, how many third shots you land soft, or drill success rate, rather than weekly rating swings. For how ratings work, see our DUPR guides."),
]


def make_page(page, e, faq, sources, money_links, more):
    checked = _dt.date.fromisoformat(CHECKED).strftime("%B %-d, %Y")
    faq_html, faq_ld = faq(FAQ)
    x = lambda u, t: f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'
    body = f'''<h1>How to get better at pickleball</h1>
<p class="meta">Advice from {x(DINK_ORDER, "The Dink")}, {x(PBC, "Pickleball.com")} and {x(USAP, "USA Pickleball")}. All read {checked}.</p>
<h2>The short answer</h2>
<ul>
<li><b>Build in order:</b> grip and contact first, then court position, then the soft game, then the third shot.</li>
<li><b>Fix one thing at a time:</b> find the weakness that costs you points, drill it, then test it in games.</li>
<li><b>Drill, do not just play:</b> games reward what you already do well.</li>
<li><b>Measure:</b> track errors and drill results, not just wins.</li>
</ul>
<h2>Build skills in the right order</h2>
<p>{x(DINK_ORDER, "The Dink's skill order guide")}, published September 7, 2026, says improving at pickleball means building skills in a sequence where each one supports the next, not collecting skills at random. It describes a stack: contact quality holds up footwork, footwork holds up the soft game, and the soft game holds up what you do from the transition zone. It says many players start with the third shot drop, which it calls three steps early, because the drop only works once you own contact, footwork and a soft touch at the line.</p>
<p>The order it lays out:</p>
<ol>
<li><b>Grip and contact point.</b> The Dink says that if your paddle face is wrong, nothing above it can be fixed, and suggests checking that you have a consistent grip through the serve, dink and volley, and a solid stance. See <a href="pickleball-grip-size.html">pickleball grip size</a>, <a href="pickleball-forehand.html">the forehand</a> and <a href="pickleball-backhand.html">the backhand</a>.</li>
<li><b>Return deep, then get to the line.</b> The Dink calls the return of serve the highest-value shot in the game: hit it deep, hit it high enough to give yourself time, and walk in behind it. See <a href="pickleball-return-of-serve.html">pickleball return of serve</a>.</li>
<li><b>Learn to slow the ball down.</b> Dinks and resets. The Dink says players who improve fast are often the ones who learned to keep a ball low for several exchanges without trying to win early. See <a href="how-to-dink.html">how to dink</a> and <a href="pickleball-reset.html">the pickleball reset</a>.</li>
<li><b>The third shot.</b> The Dink says the drop asks you to control depth, height and pace from the baseline while moving forward, and that it is easier once the first layers are built. It also says not to ignore the drive, because mixing drops and drives keeps opponents honest. See <a href="third-shot-drop.html">the third shot drop</a> and <a href="pickleball-transition-zone.html">the transition zone</a>.</li>
</ol>
<p>The Dink says your weakest layer sets your ceiling, and that a shot that is not working is often caused by a mistake one or two layers below, such as bad positioning.</p>
<h2>What each skill level looks like</h2>
<p>{x(USAP, "USA Pickleball's skill level page")} describes skill levels by the shots and strategy players can perform. A few points from its assessment sheets:</p>
<div class="tbl"><table>
<thead><tr><th>Level</th><th>USA Pickleball description, selected points</th></tr></thead>
<tbody>
<tr><td>2.5 beginner</td><td>Backhand: learning the basic shot, avoids it and lacks consistency. Serve and return: medium pace, lacks depth, direction and consistency. Strategy: learning proper court positioning.</td></tr>
<tr><td>3.0 advanced beginner</td><td>Backhand: starting to develop consistency but will avoid it if possible. Serve and return: consistently in play with limited depth control. Third shot: developing the drop shot to get to the net.</td></tr>
<tr><td>3.5 intermediate</td><td>Forehand: consistently hits with depth and control, still perfecting shot selection and timing. Third shot: selectively mixing soft shots with power shots, with inconsistent results. Volley: starting to understand the block and reset volley.</td></tr>
<tr><td>4.0 advanced intermediate</td><td>Third shot: consistently executes effective third shot strategies. Volley: blocks hard volleys and drops them into the kitchen. Strategy: good footwork, moves well with a partner.</td></tr>
</tbody>
</table></div>
<p>USA Pickleball notes that these definitions are not official ratings. More detail is in <a href="pickleball-skill-levels.html">pickleball skill levels</a>. For how DUPR ratings work and how to raise one, see <a href="how-to-improve-your-dupr.html">how to improve your DUPR rating</a>.</p>
<h2>Fix one weakness at a time</h2>
<p>{x(DINK_PLAN, "The Dink's practice plan")}, published September 9, 2026, says to diagnose a single weakness, drill it for two to three weeks, then test it in live games before moving on. It says picking one thing, not five, works better than adding skills. Zane Navratil, in {x(PBC, "Pickleball.com's list of 17 ways to level up")}, published September 11, 2026, gives the same advice: choose the one improvement that will have the biggest impact and focus on it until it becomes automatic.</p>
<p>To find that weakness, The Dink suggests tracking your errors for three sessions and writing down which shot you missed and where you were standing. It also describes deliberate practice as repetition aimed at a specific weakness, with feedback and a clear success target, such as counting how many crosscourt dinks land past the kitchen line.</p>
<h2>Drill, do not just play</h2>
<p>The Dink says games reward the skills you already have and rarely force you to practice the ones you do not. Navratil says some shots do not happen often enough in games to provide enough practice, and gives the third shot as an example, while drilling lets you repeat a shot dozens of times in a short period. His summary: play games for competition, drill for development. He also says to prioritize high-quality, intentional practice, because sloppy or distracted reps can reinforce bad habits.</p>
<p>The Dink's practice plan suggests a drill-to-play mix of roughly 60 percent play and 40 percent practice, with at least about 90 minutes of drilling per week, and says new players should mostly just play at first. It also says drilling only counts if it is uncomfortable, meaning you ask for the balls you find hard to hit. Our <a href="pickleball-drills.html">pickleball drills</a> guide notes that USA Pickleball calls drilling the fastest and most effective way to improve.</p>
<h2>A suggested weekly routine</h2>
<p>This routine is our own suggestion for organizing practice. It is not a rule from any source, but it follows the advice above: short, focused sessions on one skill, plus games.</p>
<div class="tbl"><table>
<thead><tr><th>Session</th><th>Focus</th><th>Guide to use</th></tr></thead>
<tbody>
<tr><td>Drill session 1, about 30 minutes</td><td>Your current layer, for example returns or dinks, with a target and a count</td><td><a href="pickleball-return-of-serve.html">Return of serve</a>, <a href="how-to-dink.html">how to dink</a></td></tr>
<tr><td>Drill session 2, about 30 minutes</td><td>Footwork and movement, or solo wall work if you have no partner</td><td><a href="pickleball-footwork.html">Footwork drills</a>, <a href="pickleball-drills.html">drills</a></td></tr>
<tr><td>Game days</td><td>Pick one job for the session, such as keeping every third shot soft</td><td><a href="third-shot-drop.html">Third shot drop</a></td></tr>
<tr><td>After each session</td><td>Write one line on what broke and when</td><td><a href="beginner-pickleball-mistakes.html">Beginner mistakes</a></td></tr>
</tbody>
</table></div>
<p>The Dink's skill order guide suggests a similar 30-minute block: ten minutes of contact work, fifteen minutes on your current layer, and five minutes of pressure with a partner trying to make you miss. It also suggests keeping a note after each session. For game days, The Dink's practice plan suggests giving yourself one job per game, and Navratil suggests asking after each rally why the point ended.</p>
<h2>How to get better at pickleball by yourself</h2>
<p>The Dink says a wall counts, and that solo work is where contact quality gets built. Its practice plan suggests using a wall twice a week and pairing it with solo drills you can run by yourself. It also suggests watching how pros build points to learn shot selection.</p>
<p>Our drills guide describes pro Ava Ignatowich's wall routine, as reported by pickleball.com: dinks for feel, speed-ups followed by blocks, fast hands alternating forehand and backhand, and drives. See <a href="pickleball-drills.html">pickleball drills</a>. Solo footwork drills that need no ball are in <a href="pickleball-footwork.html">pickleball footwork drills</a>.</p>
<h2>Make practice carry into games</h2>
<p>The Dink says practice skills can disappear under match pressure because players fall back on habit. It suggests running a new shot at about 70 percent intensity in live play until it feels normal, and picking one job before the first serve, accepting that you may lose a few games while you work on it.</p>
<p>Navratil suggests challenging yourself by hitting to the stronger player in practice, and finding advice that matches your current skill level rather than trying every new tip. He also recommends a dynamic warm-up and warming up on the court before playing. See <a href="pickleball-warmup.html">the pickleball warm-up routine</a>.</p>
<h2>How to know you are improving</h2>
<p>The Dink says ratings move slowly, so it suggests measuring something you control: count unforced errors per game, track how many third shots you land soft, and check drill success rates. It suggests checking rating movement quarterly rather than weekly. For rating details, see <a href="how-to-improve-your-dupr.html">how to improve your DUPR rating</a>.</p>
{money_links()}
{faq_html}
{sources([("The Dink: How to improve at pickleball by building skills in the right order", DINK_ORDER, f"September 7, 2026; skill order, practice structure and solo practice; read {CHECKED}"),
          ("The Dink: How to improve at pickleball faster with a smarter practice plan", DINK_PLAN, f"September 9, 2026; one weakness at a time, deliberate practice, drill-to-play mix and measuring; read {CHECKED}"),
          ("Pickleball.com: Seventeen ways to level up your pickleball game, according to Zane Navratil", PBC, f"September 11, 2026; quality reps, drilling, one priority and reviewing points; read {CHECKED}"),
          ("USA Pickleball: What are skill levels?", USAP, f"skill level descriptions and assessment sheets; read {CHECKED}")])}
{more("guides/how-to-get-better-at-pickleball.html")}'''
    page("guides/how-to-get-better-at-pickleball.html", "How to Get Better at Pickleball: Skill Order and Practice Plan", body,
         "How to get better at pickleball: build skills in order, fix one weakness at a time, drill as well as play, practice alone with a wall, and measure progress.",
         fresh={"checked": CHECKED, "faq": FAQ}, schema=[faq_ld])
