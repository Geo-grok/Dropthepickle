"""Pickleball etiquette guide: /guides/pickleball-etiquette.

Official rulebook items are kept apart from court manners, which are not rules. Every statement was read on the linked
source on CHECKED. City rows quote each city's own page; courts change their rules, so the page says to read the sign.
"""
import datetime as _dt

CHECKED = "2026-12-23"
RB = "https://usapickleball.org/wp-content/uploads/usa-pickleball-official-rulebook-2027.pdf"
SG = "https://usapickleball.org/sportsmanship-guide/"
KIT = "https://thekitchenpickle.com/blogs/instruction/pickleball-etiquette-interacting-with-opponents"
PBC = "https://pickleball.com/docs/en/article/pickleball-etiquette-the-unwritten-rules-every-player-should-know"

# (city, url, who comes off when players are waiting, game or time limit, also on the page)
CITIES = [
    ("San Carlos, CA", "https://www.cityofsancarlos.org/city_hall/departments_and_divisions/parks_and_recreation/sports/pickleball.php",
     "All four players. If fewer than four are waiting, the winners stay to fill in.", "One game to 11, win by 2 (to 9 if more than 12 are waiting)",
     "During priority pickleball hours: one-minute warm-up, no drilling while players wait, no extra paddle to save a spot."),
    ("San Mateo, CA", "https://www.cityofsanmateo.org/DocumentCenter/View/96531",
     "All four players", "One game to 11, win by 2 (to 9 if more than 12 are waiting)",
     "One-minute warm-up. Don't cross behind any court while a rally is in play."),
    ("Escondido, CA", "https://www.escondido.gov/DocumentCenter/View/10086/Pickleball-Court-Rules_Web-RFS?bidId=",
     "All four on open play courts. On challenge courts 4 and 8, winners stay for up to two wins in a row.", "Games to 11",
     "No warm-ups when players are waiting. No amplified music."),
    ("Wilton Manors, FL (Hagen Park)", "https://www.wiltonmanors.gov/977",
     "All four on courts 1 to 3. On challenge courts 4 and 5, winners stay and losers rotate off.", "Games to 11, win by 2 (win by 1 on challenge courts)",
     "Doubles only at peak times when courts are full. Paddles left by absent players are removed."),
    ("Raleigh, NC", "https://raleighnc.gov/parks-and-recreation/services/pickleball/raleigh-parks-pickleball-guidelines",
     "All four players", "Games to 11, win by 2",
     "Sign up or place your paddle in a group of four. Finish your game before signing up for another."),
    ("Sandy Springs, GA", "https://sandyspringsga.gov/pickleball-open-play-rules",
     "All players, winners and losers", "One game",
     "One paddle per player in a rack. Advanced courts use separate winners' and losers' racks."),
    ("Apex, NC", "https://apexnc.org/1877/Pickleball",
     "The whole group", "One game to 11 or 30 minutes, whichever comes first",
     "General guideline when all courts are full. The town recommends the paddle system to hold each group's place."),
]

FAQ = [
    ("What is the etiquette for pickleball when courts are full?",
     "Put your paddle in the line, wait your turn, play one game and come off. USA Pickleball's Sportsmanship Guide says to rotate on and off courts fairly and in accordance with local practice, and not to start a second game to avoid leaving the court. Each court sets its own system, so read the posted sign first."),
    ("Do winners stay on the court in pickleball open play?",
     "It depends on the court. In our check of seven city pages, regular open play courts generally send everyone off after one game when others are waiting. Escondido, CA and Wilton Manors, FL also have challenge courts where winners stay on, and Escondido caps that at two wins in a row."),
    ("Who calls the ball out in pickleball?",
     "The players on the side where the ball lands. Under USA Pickleball's 2027 rulebook, players call the lines on their end of the court and either doubles partner can make the call. You can only call a ball out if you clearly see space between the line and the ball when it lands. If partners disagree, the ball is in."),
    ("What do you do when a ball rolls onto your pickleball court?",
     "Call it right away. A stray ball that affects play is a hinder, any player can call one, and if it is called before the ball is dead the rally is replayed (Rule 9.C, 2027 rulebook). Then make eye contact with the owner and roll or toss the ball back without disrupting other courts."),
    ("Is it rude to hit at a player's body in pickleball?",
     "It is legal: a ball in play that hits a player is a fault against that player. But in social play USA Pickleball's Sportsmanship Guide asks stronger players not to slam the ball directly at others or hit excessively to a weaker player. If you do hit someone, say sorry."),
    ("Should you give advice to other players during open play?",
     "Only if they ask. USA Pickleball's Sportsmanship Guide says to provide coaching and advice only when requested, and Pickleball.com lists unsolicited coaching as something to avoid."),
    ("What do you say after a pickleball game?",
     "Meet at the net, tap paddles and say something simple like \"good game\" or \"thank you for the game.\" USA Pickleball's Sportsmanship Guide says to meet the other players at the net after each game and acknowledge them in a positive way."),
]


def make_page(page, e, faq, sources, money_links, more):
    checked = _dt.date.fromisoformat(CHECKED).strftime("%B %-d, %Y")
    faq_html, faq_ld = faq(FAQ)
    x = lambda u, t: f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'
    rows = "".join(f'<tr><th scope="row">{x(u, c)}</th><td>{e(off)}</td><td>{e(lim)}</td><td>{e(also)}</td></tr>' for c, u, off, lim, also in CITIES)
    body = f'''<h1>Pickleball etiquette: open play, line calls and court manners</h1>
<p class="meta">Rules come from {x(RB, "USA Pickleball's 2027 rulebook")} (effective January 1, 2027). Manners come mainly from its {x(SG, "Sportsmanship Guide")}, and court rotation from seven city pages. All read {checked}.</p>
<h2>The short answer</h2>
<ul>
<li><b>Wait your turn.</b> Put your paddle in line and don't move anyone else's.</li>
<li><b>When people are waiting, play one game and come off,</b> unless the sign says otherwise.</li>
<li><b>Call the score before every serve,</b> once everyone is ready.</li>
<li><b>If you didn't clearly see it out, it's in.</b></li>
<li><b>Never walk behind a live rally.</b> Wait for play to stop.</li>
<li><b>Shout "ball!"</b> when yours rolls toward another court.</li>
<li><b>Don't coach unless asked,</b> and tap paddles at the end.</li>
</ul>
<h2>Which parts are actual rules?</h2>
<p>These are in the rulebook. The rest of this page is good manners or local court policy.</p>
<div class="tbl"><table><thead><tr><th>Situation</th><th>What the rulebook says</th><th>2027 rule</th></tr></thead><tbody>
<tr><th scope="row">Calling the score</th><td>Call the whole score before you hit the serve, when all players are (or should be) ready.</td><td>6.B, 6.C</td></tr>
<tr><th scope="row">Not ready</th><td>Before the score call starts, raise your paddle or free hand above your head, or turn your back fully to the net.</td><td>6.A.1</td></tr>
<tr><th scope="row">Line calls</th><td>Call the lines on your end. Call "out" only if you clearly see space between the line and the ball.</td><td>8.A, 8.F</td></tr>
<tr><th scope="row">Doubtful calls</th><td>Your opponent gets the benefit of the doubt. If partners disagree, the ball is in.</td><td>8.E, 8.I</td></tr>
<tr><th scope="row">Fixing a partner's call</th><td>You may overrule your partner's line call when it goes against your own team.</td><td>8.H</td></tr>
<tr><th scope="row">Calling faults</th><td>You must call your own and your partner's faults. On opponents, you may call only kitchen faults and service foot faults.</td><td>9.B.2, 9.B.3</td></tr>
<tr><th scope="row">Stray ball</th><td>Any player can call a hinder before the ball is dead, and the rally is replayed.</td><td>9.C</td></tr>
<tr><th scope="row">Distractions</th><td>Don't distract an opponent who is about to hit the ball. Loud noises and foot stomping are listed examples.</td><td>10.F</td></tr>
</tbody></table></div>
<p>New to the rules? Start with <a href="pickleball-rules-for-beginners.html">pickleball rules for beginners</a>, <a href="how-to-keep-score-in-pickleball.html">how to keep score</a> and the <a href="pickleball-rules-cheat-sheet-2026.html">rules cheat sheet</a>.</p>
<h2>When courts are full: how paddle lines work</h2>
<p>Many courts use a paddle rack or a line of paddles to show who plays next. Yours may use a sign-up sheet instead, so check the sign or ask someone when you arrive. USA Pickleball's Sportsmanship Guide covers the manners:</p>
<ul>
<li>Don't jump ahead of people who are waiting.</li>
<li>Don't move paddles so a friend can play with you. Move yourself back instead.</li>
<li>Don't call a lower score or start a second game to stay on the court.</li>
<li>Be ready to play when it's your turn.</li>
</ul>
<h3>What seven cities ask players to do</h3>
<p>These are examples, not national rules. We read each city's own page on {checked}.</p>
<div class="tbl"><table><thead><tr><th>City</th><th>Who comes off</th><th>Limit</th><th>Also on the page</th></tr></thead><tbody>{rows}</tbody></table></div>
<p>Organizing your own group? A <a href="pickleball-round-robin.html">round robin chart</a> gives everyone a set rotation, so nobody has to argue about who's next.</p>
<h2>Moving around the courts safely</h2>
<ul>
<li><b>Crossing a court.</b> Wait until play stops, then cross quickly in one group.</li>
<li><b>Your ball gets away.</b> Loudly call "ball" if it could put someone at risk. If it's rolling behind their court and isn't a danger, wait for the rally to end.</li>
<li><b>Someone else's ball reaches you.</b> Make eye contact with the owner and roll or toss it back.</li>
<li><b>Frustration.</b> Never throw your paddle or hit a ball in anger.</li>
</ul>
<p>Source: USA Pickleball's Sportsmanship Guide.</p>
<h2>How to treat opponents</h2>
<ul>
<li><b>Say hello.</b> Introduce yourself to players you don't know.</li>
<li><b>Own your faults.</b> Watch your own feet at the kitchen line and on the serve, and admit it if the ball touched you on its way out.</li>
<li><b>Question calls politely.</b> You can ask, but don't argue. If you ask your opponents to make a call, accept their answer.</li>
<li><b>Share the ball.</b> In social play, don't hit everything to the weaker player or slam it straight at someone.</li>
<li><b>Mixed levels.</b> Be willing to play with newer players sometimes, and ask nicely if you'd like to join stronger ones.</li>
</ul>
<p>Those come from the Sportsmanship Guide. Writing for {x(KIT, "The Kitchen")}, Payton Bond adds two easy habits: apologize if you hit someone, even lightly, and say "nice shot" to either side.</p>
<h2>What to say when your partner misses</h2>
<p>Keep it short and kind, or say nothing. The Sportsmanship Guide asks you to avoid criticism and negative body language, and to give advice only when your partner asks for it. Our suggestions:</p>
<ul>
<li>"Good idea, right shot."</li>
<li>"No worries, next one."</li>
<li>"Want to switch who takes the middle?" That's a plan, not a complaint.</li>
</ul>
<p>Agreeing on calls before the first serve helps too. See the partner calls in our <a href="pickleball-doubles-strategy.html">doubles strategy guide</a>.</p>
<h2>First time at open play? A quick checklist</h2>
<ol>
<li>Read the court sign and find the paddle line.</li>
<li>Ask which courts suit your level. Our <a href="pickleball-skill-levels.html">skill levels guide</a> can help you answer.</li>
<li>Warm up off the court when people are waiting. Try this <a href="pickleball-warmup.html">pickleball warm-up</a>.</li>
<li>Tell your group you're new. Pickleball.com says most experienced players are happy to explain the customs.</li>
<li>After the game, tap paddles, thank everyone and clear the court.</li>
</ol>
{money_links()}
{faq_html}
{sources([("USA Pickleball 2027 Official Rulebook (PDF)", RB, f"Sections 6, 8, 9 and 10; read {CHECKED}"),
          ("USA Pickleball: Sportsmanship Guide", SG, f"read {CHECKED}"),
          ("Pickleball.com: Pickleball etiquette", PBC, f"read {CHECKED}"),
          ("The Kitchen: Tips for interacting with opponents during open play", KIT, f"Payton Bond, April 25, 2025; read {CHECKED}")]
         + [(f"{c}: official pickleball court rules", u, f"read {CHECKED}") for c, u, *_ in CITIES])}
{more("guides/pickleball-etiquette.html")}'''
    page("guides/pickleball-etiquette.html", "Pickleball Etiquette: Open Play and Court Manners", body,
         "Pickleball etiquette for open play: paddle lines, full courts, line calls, stray balls and partner manners, plus how seven cities rotate players.",
         fresh={"checked": CHECKED, "cities": CITIES, "faq": FAQ}, schema=[faq_ld])
