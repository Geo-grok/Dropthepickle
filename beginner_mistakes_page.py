"""Common beginner pickleball mistakes guide (/guides/beginner-pickleball-mistakes).

Practical court-tested fixes for new players, cross-linked to each DropThePickle rules and technique guide.
No invented statistics or unverified claims.
"""

CHECKED = "December 24, 2026"
USAP_RULES = "https://usapickleball.org/rules/"


def make_page(page, e, faq, sources, money_links, more):
    rows_data = [
        ("1. Staying back at the baseline", "Leaves open angles at your feet and gives opponents easy volleys",
         "Move forward to the non-volley zone line after your return or third-shot drop", "pickleball-doubles-strategy.html", "Doubles strategy"),
        ("2. Moving while swinging (no split step)", "Off-balance contact causes wild misses and pop-ups",
         "Pause with a balanced split step just as your opponent makes contact", "pickleball-split-step.html", "Split step guide"),
        ("3. Swinging too hard and popping the ball up", "High balls at the net turn into easy put-aways for opponents",
         "Shorten your backswing, loosen your grip and aim over the net with compact strokes", "how-to-stop-popping-up-pickleball.html", "Stop popping up"),
        ("4. Forgetting the two-bounce rule", "Automatic fault when the serving team volleys the return",
         "Stay behind the baseline until the return bounces before advancing", "pickleball-rules-for-beginners.html", "Rules for beginners"),
        ("5. Hitting short returns and rushing serves", "Short returns hand the serving team an easy third shot",
         "Aim serves in safely and hit deep, higher returns so you have time to reach the kitchen line", "pickleball-return-of-serve.html", "Return of serve"),
        ("6. Death-gripping the paddle or using the wrong grip size", "Kills touch on dinks and resets and tires your forearm",
         "Relax to about a 3 or 4 out of 10 grip pressure on soft shots and verify grip circumference", "pickleball-grip-size.html", "Grip size guide"),
        ("7. Going for winners from defensive positions", "Low-percentage rips from mid-court go long or into the net",
         "Reset hard shots softly into the kitchen to neutralize the rally first", "pickleball-reset.html", "Reset shot guide"),
        ("8. Skipping partner calls and open-play etiquette", "Middle balls go untouched and line calls create friction",
         "Call 'mine' or 'yours' early and follow standard open-play rotation and line-call manners", "pickleball-etiquette.html", "Pickleball etiquette"),
    ]
    tbl_rows = "".join(
        f'<tr><th scope="row">{e(m)}</th><td>{e(why)}</td><td>{e(fix)}</td><td><a href="{e(href)}">{e(lbl)}</a></td></tr>'
        for m, why, fix, href, lbl in rows_data
    )

    bm_faq = [
        ("What is the number one mistake pickleball beginners make?",
         "Staying back at the baseline after returning serve instead of advancing to the non-volley zone (kitchen) line. Playing from the back court gives opponents sharper angles and forces you to hit uphill defensive shots."),
        ("Why do beginners keep popping the pickleball up?",
         "Long backswings, tight grips and hitting while still running forward all lift the ball too high. Shortening your swing, stopping with a split step before contact and relaxing your grip immediately lower your ball trajectory."),
        ("How hard should I hold a pickleball paddle?",
         "Most coaches teach a relaxed grip, roughly 3 to 4 out of 10 pressure on dinks and resets, tightening slightly on drives and overheads. A tight death grip makes the ball rebound too far off the paddle face."),
        ("Why do I keep faulting on the two-bounce rule?",
         "Many new players rush toward the net right after serving and volley the return out of the air. Under USA Pickleball rules, the return must bounce on the serving team's side before they hit the third shot."),
        ("Should a beginner buy an expensive paddle to fix mistakes?",
         "No. Footwork, court positioning and compact swings fix far more errors than gear. If you need a forgiving starter paddle with a wide sweet spot, compare options on our best paddles for beginners list first."),
    ]
    faq_html, faq_ld = faq(bm_faq)

    body = f'''<h1>Common beginner pickleball mistakes (and how to fix them)</h1>
<p class="meta">Eight habits that cost new players the most points, with concrete fixes and links to the step-by-step guide for each skill. Updated {CHECKED}.</p>
<p>Most points in beginner pickleball end on unforced errors rather than clean winners. Fixing a handful of repeatable habits, especially where you stand, when you stop moving and how hard you swing, will raise your consistency faster than learning fancy trick shots.</p>

<div class="tbl"><table><caption>Quick summary of common beginner pickleball mistakes</caption>
<thead><tr><th>Mistake</th><th>Why it costs points</th><th>Quick fix</th><th>Guide</th></tr></thead>
<tbody>{tbl_rows}</tbody></table></div>

<h2>1. Hanging back at the baseline</h2>
<p>After hitting a return of serve, many beginners watch their shot from the baseline. That leaves the entire front half of the court open and forces you to defend at your ankles while your opponents volley downward from the net.</p>
<p><b>The fix:</b> As soon as you hit your return of serve, jog smoothly to the non-volley zone (kitchen) line. If you are serving, wait for the return to bounce (the two-bounce rule), hit a controlled third shot, then work your way forward behind a drop or reset. See <a href="pickleball-doubles-strategy.html">pickleball doubles strategy</a> and <a href="pickleball-kitchen-rules.html">pickleball kitchen rules</a>.</p>

<h2>2. Swinging while still running</h2>
<p>Rushing toward the net is good, but hitting the ball while sprinting forward sends your contact point off-balance and leads to pop-ups and balls flying long.</p>
<p><b>The fix:</b> Use a <a href="pickleball-split-step.html">pickleball split step</a>. Plant both feet shoulder-width apart with knees slightly bent right as your opponent's paddle strikes the ball. Stop, hit balanced, then take your next step forward.</p>

<h2>3. Swinging too hard and popping the ball up</h2>
<p>Players coming from tennis or racquetball often take big backswings at the kitchen line. Because a pickleball is light and the court is only 44 feet long, big swings lift the ball into the opponent's strike zone.</p>
<p><b>The fix:</b> Keep your paddle in front of your body, shorten your backswing and lift gently from the shoulder instead of flicking your wrist. Practice soft arcs with our <a href="how-to-dink.html">how to dink</a> guide and <a href="how-to-stop-popping-up-pickleball.html">how to stop popping up the ball</a>.</p>

<h2>4. Forgetting the two-bounce rule</h2>
<p>Under the <a href="{USAP_RULES}" target="_blank" rel="noopener">USA Pickleball official rules</a>, the serve must bounce once on the receiver's side, and the return of serve must bounce once on the server's side before either team may volley. Beginners frequently charge in after serving and volley the third shot by reflex, giving away an immediate fault.</p>
<p><b>The fix:</b> Stay behind the baseline after you serve until you see the return bounce in front of you. Review every core rule in <a href="pickleball-rules-for-beginners.html">pickleball rules for beginners</a>.</p>

<h2>5. Hitting short returns and rushing serves</h2>
<p>A short return lets the serving team step inside the court and attack immediately. On the serve, rushing your toss or aiming right for the lines causes free giveaways.</p>
<p><b>The fix:</b> Aim serves safely deep into the service box with margin above the net (<a href="how-to-serve-in-pickleball.html">how to serve in pickleball</a>). On the return, hit a higher, deeper ball toward the back third of the court to buy yourself time to reach the kitchen line (<a href="pickleball-return-of-serve.html">pickleball return of serve</a>).</p>

<h2>6. Holding a death grip or playing the wrong grip size</h2>
<p>Squeezing the handle at 10 out of 10 tension turns soft dinks and blocks into hard rebounds that pop up. A handle that is too thick or too thin also encourages wrist flicking and forearm fatigue.</p>
<p><b>The fix:</b> Soften your grip to about 3 or 4 out of 10 when dinking or resetting, and check your handle circumference with our <a href="pickleball-grip-size.html">pickleball grip size guide</a>.</p>

<h2>7. Trying to hit winners from defensive spots</h2>
<p>When you are stretched out wide or caught in mid-court (the transition zone), swinging harder rarely wins the rally. Most low-percentage drives from below net height go into the tape or sail out past the baseline.</p>
<p><b>The fix:</b> Use a soft <a href="pickleball-reset.html">pickleball reset shot</a> or <a href="third-shot-drop.html">third-shot drop</a> to take pace off the ball, neutralize the rally and earn your way back to the net.</p>

<h2>8. Skipping partner communication and open-play etiquette</h2>
<p>In doubles, letting a ball drop straight down the middle because neither player called it is one of the easiest mistakes to eliminate. New players also sometimes walk behind active courts or hesitate on line calls.</p>
<p><b>The fix:</b> Call "mine" or "yours" early on middle balls, remember that the forehand player in the middle usually takes it unless called off, and read <a href="pickleball-etiquette.html">pickleball etiquette</a> before your next open-play session.</p>

<h2>Check your paddle only after your basics are steady</h2>
<p>Good fundamentals matter more than any paddle, though an overly narrow or heavy power paddle can make learning control harder. If you are shopping for a forgiving starter paddle, compare specs on <a href="../best-paddles-for-beginners.html">best paddles for beginners</a>, check <a href="../discount-codes.html">verified discount codes</a> and browse <a href="../deals.html">today's paddle deals</a>.</p>

{money_links()}
{faq_html}
{sources([
    ("USA Pickleball: Official Rules", USAP_RULES, f"two-bounce rule and non-volley zone rules, read {CHECKED}"),
])}
{more("guides/beginner-pickleball-mistakes.html")}'''

    page(
        "guides/beginner-pickleball-mistakes.html",
        "8 Common Beginner Pickleball Mistakes and How to Fix Them",
        body,
        "Fix the 8 most common beginner pickleball mistakes: staying back, no split step, popping up balls, two-bounce faults, tight grips and rushing returns.",
        fresh={"checked": CHECKED, "faq": bm_faq},
        schema=[faq_ld],
    )
