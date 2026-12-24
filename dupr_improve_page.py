"""How to improve your DUPR rating guide (/guides/how-to-improve-your-dupr).

Sourced from DUPR's own published guidance (read 2026-12-24):
- Top 5 ways to improve your DUPR rating, ranked by impact (Nov 4, 2026)
- Why Did My DUPR Rating Change? Your Algorithm Questions, Answered (Nov 24, 2026, updated Dec 2026)
No invented rating formulas, timelines, or point-gain estimates.
"""

CHECKED = "December 24, 2026"
DUPR_TOP5 = "https://www.dupr.com/post/top-5-ways-to-improve-your-dupr-rating-ranked-by-impact"
DUPR_ALGO = "https://www.dupr.com/post/dupr-algorithm-update-when-a-win-wont-change-your-rating"


def make_page(page, e, faq, sources, money_links, more):
    def ext(u, label):
        return f'<a href="{e(u)}" target="_blank" rel="noopener">{e(label)}</a>'

    rows = [
        ("1. Get a coach", "Highest impact (DUPR #1)",
         "Identifies hidden habits like kitchen-line footwork, inconsistent third-shot drops or transition errors and turns them into a focused plan. Credentialed DUPR Coaches can also issue a Coach-Assigned DUPR Rating to eligible unrated players."),
        ("2. Play verified club matches and tournaments", "High impact (DUPR #2)",
         "Verified club, league and tournament results carry more weight in DUPR than self-posted rec games. Pressure exposes weaknesses that casual play hides, and every point counts toward expected score."),
        ("3. Play regular open play against varied opponents", "Steady impact (DUPR #3)",
         "Rotating partners and opponents exposes you to different speeds, spins and strategies. Log eligible matches in DUPR; DUPR recommends at least 10 to 15 recorded matches before fully trusting your rating."),
        ("4. Watch pro matches with a focus", "Moderate impact (DUPR #4)",
         "Study one player's positioning, third-shot choices, return depth and resets across several rallies, then bring one specific habit into your next practice session."),
        ("5. Upgrade gear only when needed", "Lowest direct impact (DUPR #5)",
         "A paddle will not automatically raise your DUPR. Replace a paddle when it is worn out or does not fit your game, not to chase a rating jump."),
    ]
    plan_rows = "".join(
        f'<tr><th scope="row">{e(step)}</th><td>{e(rank)}</td><td>{e(desc)}</td></tr>'
        for step, rank, desc in rows
    )

    scenario_rows_data = [
        ("4.0 / 4.0 beats 3.3 / 3.3 (11-9)", "0.70 (>= 0.5)", "No change for all four players",
         "Under DUPR's November 4, 2026 rule, when the higher-rated team average is at least 0.5 higher and wins, ratings stay the same regardless of score."),
        ("4.0 / 4.0 loses to 3.3 / 3.3 (7-11)", "0.70 (>= 0.5)", "Underdog rises; favorite drops",
         "Upsets still count. The 0.5 protection only applies when the higher-rated team wins."),
        ("4.0 / 4.0 beats 3.7 / 3.7 (11-8)", "0.30 (< 0.5)", "Moves vs. expected share of points",
         "Because the team-average gap is under 0.5, the normal expected-score rule applies. Beating expectation raises your rating; winning by less than expected can lower it."),
    ]
    scen_rows = "".join(
        f'<tr><th scope="row">{e(m)}</th><td>{e(g)}</td><td>{e(o)}</td><td>{e(w)}</td></tr>'
        for m, g, o, w in scenario_rows_data
    )

    dupr_faq = [
        ("What is the fastest way to improve your DUPR rating?",
         "DUPR says the fastest path is fixing weaknesses through coaching or targeted practice, then applying those skills in verified club, league or tournament matches where you outperform your expected score."),
        ("Why did my DUPR go down after I won a match?",
         "When the two teams' average ratings are within 0.5 of each other, DUPR compares your actual score to your expected score. If you win by fewer points than expected (for example, 11-8 when expected to win 11-3), your rating can drop."),
        ("How does the November 2026 DUPR 0.5 rule affect raising my rating?",
         "Since November 4, 2026, if your team average is at least 0.5 higher than your opponents and you win, all four players' ratings stay unchanged regardless of the score. To move up, you need to outperform expectations against teams within 0.5 of your team average or upset higher-rated teams."),
        ("Do recreational self-posted games count toward DUPR?",
         "Yes. DUPR says eligible self-posted recreational matches count, though verified club, league and tournament results generally carry more weight, and recent matches count more than older ones."),
        ("How many matches do I need for a reliable DUPR rating?",
         "DUPR recommends recording at least 10 to 15 eligible matches before fully trusting your rating. Logging more verified results helps raise your reliability score."),
        ("Will buying a new paddle raise my DUPR rating?",
         "Not directly. DUPR notes that a paddle can improve comfort or consistency if your current one is worn out or poorly matched to your game, but ratings only move based on eligible match performance."),
    ]
    faq_html, faq_ld = faq(dupr_faq)

    body = f'''<h1>How to improve your DUPR rating</h1>
<p class="meta">Practical steps from DUPR's own published rating guidance and November 2026 algorithm rules, read {CHECKED}. No invented rating formulas or promised timelines.</p>
<p>Raising your DUPR rating takes two things working together: playing better pickleball, and logging the right kinds of matches so the algorithm sees that improvement. DUPR updates your rating by comparing your actual score against the score you were expected to post based on everyone's ratings on the court ({ext(DUPR_ALGO, "DUPR algorithm FAQ")}).</p>
<p>If you want the full scale, reliability score and percentile breakdown first, read <a href="how-to-read-dupr-ratings.html">how to read DUPR ratings</a> and <a href="pickleball-skill-levels.html">pickleball skill levels</a>.</p>

<h2>How DUPR actually moves your number</h2>
<ul>
<li><b>Performance against expectation drives changes.</b> Score a higher share of points than expected and your rating can go up, even in a loss. Underperform expectations in a close matchup and it can dip, even in a win ({ext(DUPR_TOP5, "DUPR")}).</li>
<li><b>Verified matches carry more weight.</b> DUPR states that verified club, league and tournament results carry more weight than self-posted recreational games, and recent matches count more than older ones.</li>
<li><b>The November 4, 2026 0.5 rule protects favorites, not farming.</b> When the higher-rated team's average rating is at least 0.5 above the opponents' average and the favorite wins, all four players' ratings stay unchanged, whether the score is 11-0 or 11-9. Upsets still count normally ({ext(DUPR_ALGO, "DUPR")}).</li>
<li><b>Doubles uses team averages.</b> In doubles, DUPR compares each team's average rating rather than individual gaps, so a strong partner can bring two teams within 0.5 even if one player is rated higher.</li>
</ul>

<div class="tbl"><table><caption>Official DUPR match examples under the November 2026 0.5 rule (source: dupr.com)</caption>
<thead><tr><th>Matchup and score</th><th>Team-average gap</th><th>Rating effect</th><th>Why</th></tr></thead>
<tbody>{scen_rows}</tbody></table></div>

<h2>DUPR's 5 ways to improve your rating, ranked by impact</h2>
<p>In its November 4, 2026 guide ({ext(DUPR_TOP5, "Top 5 ways to improve your DUPR rating")}), DUPR ranked five actions from lowest to highest impact:</p>
<div class="tbl"><table><caption>DUPR's ranked improvement steps (source: dupr.com, read {CHECKED})</caption>
<thead><tr><th>Step</th><th>DUPR impact rank</th><th>How it helps your rating</th></tr></thead>
<tbody>{plan_rows}</tbody></table></div>

<h2>Actionable match and practice habits that move the needle</h2>
<h3>1. Build your reliability score with 10 to 15+ logged matches</h3>
<p>DUPR recommends recording at least 10 to 15 eligible matches before fully trusting your rating. If your reliability score is low because you only log an occasional tournament, start entering weekly club DUPR sessions or rated leagues so recent play accurately reflects your current level.</p>
<h3>2. Schedule competitive matchups within 0.5 (or play up)</h3>
<p>Because beating a team rated 0.5 or more below your team average no longer moves your rating, farming lower brackets will not raise your DUPR. Enter divisions near your current team average or play slightly up, where beating your expected point share directly rewards you. DUPR also recommends checking the Forecast and DUPR Impact tools in the DUPR app before rated events so you know whether you are favored or the underdog.</p>
<h3>3. Fight for every point, even when ahead or behind</h3>
<p>In matchups within 0.5, point margin matters. Letting off the gas at 9-3 and winning 11-8 can cost you rating points if DUPR expected a wider win. Likewise, fighting from 3-9 to lose 8-11 against a stronger team can still help if you beat your expected point share.</p>
<h3>4. Fix the shots that leak points under pressure</h3>
<p>Tournaments and verified club nights punish unforced errors more than open play. Spend structured drill time on the shots that decide tight games: <a href="third-shot-drop.html">third-shot drops</a>, <a href="pickleball-reset.html">transition resets</a>, <a href="how-to-stop-popping-up-pickleball.html">stopping pop-ups</a>, and <a href="pickleball-return-of-serve.html">deep returns of serve</a>. See our <a href="pickleball-drills.html">10 pickleball drills</a> for partner and solo sessions.</p>

<h2>Common DUPR mistakes to avoid</h2>
<ul>
<li><b>Expecting a win to always raise your number.</b> Against a team within 0.5 of your rating, a narrow win below expectation can still lower your rating.</li>
<li><b>Playing only the same foursome.</b> DUPR notes that rotating opponents exposes you to different speeds, spins and patterns that prepare you for rated play.</li>
<li><b>Entering only lower-rated brackets.</b> Under the 0.5 rule, winning heavily favored matches leaves your rating flat while an upset drops it.</li>
<li><b>Chasing a paddle upgrade instead of practice.</b> Gear only helps if your current paddle is worn out or mismatched to your game. If you do need a replacement, compare specs on <a href="../paddles.html">our paddle database</a> and check <a href="../discount-codes.html">verified discount codes</a> or <a href="../deals.html">today's paddle deals</a>.</li>
</ul>

{money_links()}
{faq_html}
{sources([
    ("DUPR: Top 5 ways to improve your DUPR rating, ranked by impact", DUPR_TOP5, f"November 4, 2026, read {CHECKED}"),
    ("DUPR: Why Did My DUPR Rating Change? Your Algorithm Questions, Answered", DUPR_ALGO, f"November 24, 2026 (updated December 2026), read {CHECKED}"),
])}
{more("guides/how-to-improve-your-dupr.html")}'''

    page(
        "guides/how-to-improve-your-dupr.html",
        "How to Improve Your DUPR Rating: Official Rules and Steps (2026)",
        body,
        "How to raise your DUPR rating using DUPR's own guidance and Nov 2026 0.5 rule: verified club matches, reliability score, point margin, coaching and matchups.",
        fresh={"checked": CHECKED, "faq": dupr_faq},
        schema=[faq_ld],
    )
