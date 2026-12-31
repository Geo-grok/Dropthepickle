"""Playing pickleball in the wind guide: /guides/pickleball-in-the-wind.

Advice comes from The Dink and Pickleball Union. All read on CHECKED. We did not test anything.
"""
import datetime as _dt

CHECKED = "2026-12-31"
DINK = "https://www.thedinkpickleball.com/playing-pickleball-in-the-wind-tips-that-actually-work/"
DINK_OUT = "https://www.thedinkpickleball.com/how-to-handle-wind-while-playing-pickleball-outdoors/"
UNION = "https://pickleballunion.com/how-to-play-pickleball-in-the-wind/"

FAQ = [
    ("How do you play pickleball in the wind?",
     "The Dink says to shrink your shot menu and raise your margin. Pickleball Union says to keep shots lower, aim for bigger targets, and adjust power to the wind direction: hit harder into the wind and ease off with the wind behind you."),
    ("Is it better to play with the wind or against it in pickleball?",
     "The Dink says a headwind can be an advantage, because it holds the ball up and brings drops down, while a tailwind carries balls long. It cites a 2024 modeling study that found playing against the wind is often preferable, and notes the study is a mathematical model, not a controlled match."),
    ("How should you serve in the wind?",
     "The Dink says to serve to the middle and take the lines off the table. With a tailwind, it says to flatten the serve and aim shorter than feels comfortable, and into the wind, to add pace. Pickleball Union suggests a lower toss if the wind is strong."),
    ("Should you lob in the wind?",
     "It depends on direction. The Dink calls a well-disguised lob into a headwind an underused weapon, because the headwind holds the lob up and drops it short. Pickleball Union lists avoiding lobs among its advice for challenging winds of 15 to 20 mph."),
    ("When is it too windy to play pickleball?",
     "The Dink says a National Weather Service wind advisory or high-wind warning is a reason to postpone outdoor activity, because of loose debris, fences and tree limbs around the court. It says there is no specific wind rule in the official USA Pickleball rulebook. Lightning means getting inside."),
    ("Does wind affect serves and lobs more than other shots?",
     "The Dink says wind affects every shot, but serves and lobs feel it most because they spend the longest time in the air, while dinks and drives are affected over a shorter flight."),
]


def make_page(page, e, faq, sources, money_links, more):
    checked = _dt.date.fromisoformat(CHECKED).strftime("%B %-d, %Y")
    faq_html, faq_ld = faq(FAQ)
    x = lambda u, t: f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'
    body = f'''<h1>Playing pickleball in the wind</h1>
<p class="meta">Advice from {x(DINK, "The Dink")} and {x(UNION, "Pickleball Union")}. All read {checked}.</p>
<h2>The short answer</h2>
<ul>
<li><b>Read the wind first:</b> check its direction before you start and keep watching it, because it can shift.</li>
<li><b>Keep the ball lower:</b> high shots spend more time in the air and get pushed around more.</li>
<li><b>Adjust to direction:</b> into the wind you can swing more freely, while with the wind behind you, take pace off.</li>
<li><b>Aim for margin:</b> serve and aim toward the middle rather than close to the lines.</li>
</ul>
<h2>How wind changes the ball</h2>
<p>{x(DINK, "The Dink's wind guide")}, published October 4, 2026, says wind changes the ball's speed relative to the air around it, not just its direction, and that the same swing and contact point can produce a different landing spot. It defines three cases: a headwind blows into your face and holds the ball up, a tailwind pushes from behind you and carries the ball deep, and a crosswind moves the ball sideways across the court. It notes that most outdoor courts give you some mix of all three, and that the mix changes when you switch ends.</p>
<p>{x(UNION, "Pickleball Union")}, in an article by Ana Nodilo updated October 26, 2026, says wind affects ball speed, trajectory, shot power, control and even how players move. It suggests checking the wind direction before you start and watching it during the game, using a windsock or flag, or tossing up some grass if the wind is subtle.</p>
<p>The Dink frames wind as a margin problem rather than a technique problem, and says better shot decisions are available right away. Its summary: shrink your shot menu and raise your margin.</p>
<h2>With the wind or into it</h2>
<p>The Dink says a headwind can give you permission to swing, add shape to your ball and bring drops down inside the kitchen, while a tailwind carries balls deep. It cites a 2024 modeling study published in the International Journal of Racket Sports Science that found playing against the wind is often preferable to playing with it, and notes that the study is a mathematical model, not a controlled match. Its practical takeaway: into the wind, you can be aggressive, and with the wind, you have to be precise.</p>
<p>Pickleball Union's adjustments by direction:</p>
<ul>
<li><b>Wind in your face:</b> hit harder than usual, aim lower and use topspin to keep the ball down, because the wind slows the ball.</li>
<li><b>Wind at your back:</b> go easy on the power, because the wind carries your shots. It says topspin helps here too.</li>
<li><b>Crosswind:</b> aim closer to the center of the court so balls that drift stay in play.</li>
</ul>
<p>For topspin technique, see <a href="pickleball-topspin.html">how to hit topspin in pickleball</a>.</p>
<h2>Serving and returning in the wind</h2>
<p>The Dink says to serve to the middle and take the lines off the table, because a crosswind can turn a good wide serve into a fault. It notes that a serve still has to clear the non-volley zone and land in the correct diagonal court under the USA Pickleball rulebook, whatever the weather. With a tailwind, it says to flatten the serve and aim shorter than feels comfortable. Into the wind, add pace and let the air help keep the ball in.</p>
<p>Pickleball Union says that if you serve into the wind you can be more aggressive because the wind slows the ball, and that if you serve with the wind you should be careful not to send the ball out. It suggests a lower toss if the wind is strong, to make the serve easier to control. Serve basics are in <a href="how-to-serve-in-pickleball.html">how to serve in pickleball</a>.</p>
<p>For returns, The Dink says a deep return is still the goal, but with the wind behind you a flat return sails long fast, so add topspin instead of pace. If your topspin return is still developing, it says a slice return that stays low also works, because low balls spend less time in the air. See <a href="pickleball-return-of-serve.html">pickleball return of serve</a>.</p>
<h2>Drops, drives and dinks</h2>
<p>The Dink says the drop gets much harder downwind and slightly easier upwind. Downwind, it suggests not forcing the perfect drop, driving more, and getting to the kitchen off a shorter fifth shot reset. Upwind, it says the air holds the ball up and an aggressive third shot drop lands softer. See <a href="third-shot-drop.html">the third shot drop</a>.</p>
<p>For dinks, The Dink says to keep every dink lower and shorter than your instinct says, because a crosswind can turn a sloppy high dink into a free attack for the other team. It says placement beats power on windy days, and that when a ball does pop up, your reset matters more than your counter. See <a href="how-to-dink.html">how to dink</a> and <a href="pickleball-reset.html">the pickleball reset</a>.</p>
<p>Pickleball Union says to focus on shorter, controlled shots in strong winds, because long, powerful shots can fall short or be carried past the lines. It also says to aim lower, just over the net, and to target areas with more margin, at least a foot inside the sidelines.</p>
<h2>Lobs in the wind</h2>
<p>The Dink calls a well-disguised lob hit into a headwind one of the most underused weapons on a breezy day, because the headwind holds the lob up and drops it short. Pickleball Union, on the other hand, lists avoiding lobs in its description of challenging winds of 15 to 20 mph, and says a lob with the wind at your back may be hard for your opponent to recover. Direction and wind strength both matter, so watch how lobs behave during warm-ups. Lob technique is in <a href="how-to-lob-in-pickleball.html">how to lob in pickleball</a>.</p>
<p>The Dink adds that overhead defense in wind is different: let the ball bounce more often than you would like, and move your feet early.</p>
<h2>Positioning and communication</h2>
<p>Pickleball Union suggests watching how the wind affects the ball and adjusting your position, using a low, balanced stance, and keeping steps short and quick so you can adjust to sudden changes. {x(DINK_OUT, "The Dink's guide to handling wind outdoors")} says wind is rarely uniform across a court, especially near fences, buildings or open sidelines where gusts funnel and swirl, and suggests watching which way the ball drifts during warm-ups.</p>
<p>The Dink's wind guide suggests that if one partner handles overheads better than the other, stacking can keep that player on the side the wind pushes lobs toward. See <a href="pickleball-stacking.html">pickleball stacking</a>. It also says to call "mine" louder and earlier than usual, because wind swallows sound.</p>
<h2>Balls and gear</h2>
<p>Outdoor balls are the customary choice on outdoor courts, where wind is a factor. Our <a href="indoor-vs-outdoor-pickleball-balls.html">indoor vs outdoor pickleball balls</a> guide explains the hole differences and how to pick a ball. Pickleball Union suggests a grip enhancer such as a tacky overgrip if your hands get sweaty, and fitted clothing rather than loose clothes that can catch the wind.</p>
<h2>When is it too windy to play?</h2>
<p>The Dink says a National Weather Service wind advisory or high-wind warning is a reason to postpone outdoor activity, mostly because of loose debris, fences and tree limbs around the court. It says there is no specific wind rule in the official USA Pickleball rulebook, and that some casual groups make their own local rules for extreme gusts. It also says lightning is non-negotiable: get inside, and wait 30 minutes after the last thunder.</p>
<p>Below that level, The Dink says playing in wind is a preference call, and that most recreational players start to struggle past about 20 mph. Pickleball Union describes winds under 10 mph as ideal, 10 to 14 mph as manageable with adjustments, 15 to 20 mph as challenging, and 20 mph and up as extreme. These are the publishers' own descriptions, not official limits.</p>
<p>The Dink also notes that a breeze can mask heat, so hot-weather play still calls for the same hydration as a still day. For cold and windy days, see <a href="pickleball-in-cold-weather.html">pickleball in cold weather</a>, which covers wind chill.</p>
{money_links()}
{faq_html}
{sources([("The Dink: Playing pickleball in the wind, tips that actually work", DINK, f"October 4, 2026; wind types, serves, returns, drops, dinks, lobs and when to stop; read {CHECKED}"),
          ("The Dink: How to handle wind while playing pickleball outdoors", DINK_OUT, f"July 13, 2026; uneven wind across a court and reading drift in warm-ups; read {CHECKED}"),
          ("Pickleball Union: How to play pickleball in the wind", UNION, f"Ana Nodilo, updated October 26, 2026; wind speed descriptions, direction adjustments, positioning and gear; read {CHECKED}")])}
{more("guides/pickleball-in-the-wind.html")}'''
    page("guides/pickleball-in-the-wind.html", "Playing Pickleball in the Wind: Serves, Lobs and Shot Choices", body,
         "Playing pickleball in the wind: how wind changes the ball, serves and returns, drops, dinks and lobs, positioning, gear, and when it is too windy to play.",
         fresh={"checked": CHECKED, "faq": FAQ}, schema=[faq_ld])
