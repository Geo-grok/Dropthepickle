"""Pickleball injuries guide: /guides/pickleball-injuries.

Statistics and prevention tips come only from the linked studies and medical organizations, each read on CHECKED.
Emergency department numbers and the player survey measure different things, so the page keeps them apart.
No treatment plans and no rates of our own.
"""
import datetime as _dt

CHECKED = "2026-12-24"
ED = "https://pmc.ncbi.nlm.nih.gov/articles/PMC12259589/"
SURVEY = "https://pubmed.ncbi.nlm.nih.gov/40847179/"
SENIOR = "https://pmc.ncbi.nlm.nih.gov/articles/PMC8091689/"
HAND = "https://pmc.ncbi.nlm.nih.gov/articles/PMC10314735/"
ACH = "https://pubmed.ncbi.nlm.nih.gov/41202173/"
SMD = "https://www.sportsmd.com/pickleball-injury-statistics/"
SCRIPPS = "https://www.scripps.org/news_items/7561-how-to-prevent-pickleball-injuries-7-safety-tips"
AAOS_PR = "https://www.prnewswire.com/news-releases/new-study-identifies-increased-fracture-risk-for-older-pickleball-players-302058911.html"
O_WRIST = "https://orthoinfo.aaos.org/en/diseases--conditions/distal-radius-fractures-broken-wrist/"
O_ELBOW = "https://orthoinfo.aaos.org/en/diseases--conditions/tennis-elbow-lateral-epicondylitis/"
O_ACH = "https://orthoinfo.aaos.org/en/diseases--conditions/achilles-tendon-rupture-tear/"
AHA = "https://www.heart.org/en/health-topics/heart-attack/warning-signs-of-a-heart-attack"

# Table 2 of ED: share of estimated U.S. emergency department visits, 2014-2023 (weighted national estimates).
BODY = [("Trunk (including hip)", "24.7%"), ("Leg, knee and foot", "20.1%"), ("Head and neck", "17.6%"),
        ("Hand and wrist", "14.6%"), ("Shoulder, arm and elbow", "13.2%"), ("Ankle", "5.1%"), ("Other", "4.8%")]
# Abstract of SURVEY: 12-month injury prevalence by body area.
SURV = [("Knee", "29.1%"), ("Thigh, lower leg and foot", "26.9%"), ("Shoulder", "22.2%"), ("Back", "19.9%"), ("Elbow", "18.4%")]

FAQ = [
    ("What is the most common pickleball injury?",
     "It depends on who is counting. In a 2025 survey of 1,758 U.S. players, the knee was the most often injured area (29.1%). In emergency departments from 2014 to 2023, fractures (26.4%) and strains or sprains (24.0%) were the most common named diagnoses."),
    ("How many people get hurt playing pickleball each year?",
     "A peer-reviewed study estimated 24,461 U.S. emergency department visits for pickleball injuries in 2023, with a wide margin of error. A newer SportsMD analysis of the same federal database estimated 31,515 visits in 2025. Neither counts injuries treated at urgent care, a doctor's office or at home."),
    ("What percentage of pickleball players get injured?",
     "In a survey of 1,758 U.S. players published in 2025, 68.5% reported some physical complaint from the past 12 months, and 40.8% reported an injury that stopped them playing for at least a day. Those are self-reported answers, not medical diagnoses."),
    ("Why does my wrist hurt after pickleball?",
     "We can't diagnose it. Scripps Health says poor swing form can lead to wrist tendinitis, while a fall onto an outstretched hand can break the wrist. Get prompt care after a fall if the wrist is swollen, bent or very painful, and go to the emergency room right away if your fingers feel numb."),
    ("Are pickleball injuries more common in seniors?",
     "Most emergency visits involve older players: 73.8% were aged 60 to 79 in the 2014 to 2023 study. That partly reflects who was playing. SportsMD's analysis found the share aged 65 and older fell from 74% in 2019 to 47% in 2025."),
    ("How can I prevent pickleball injuries?",
     "Scripps Health suggests court shoes with side-to-side support, a 5 to 10 minute warm-up, building up playing time gradually, strength and balance work, drinking water, and stopping when something hurts. It also says to try not to backpedal for the ball."),
]


def make_page(page, e, faq, sources, money_links, more):
    checked = _dt.date.fromisoformat(CHECKED).strftime("%B %-d, %Y")
    faq_html, faq_ld = faq(FAQ)
    x = lambda u, t: f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'
    rows = lambda items: "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a, b in items)
    body = f'''<h1>Pickleball injuries: the most common ones and how to prevent them</h1>
<p class="meta">Numbers come from published studies, and prevention tips from medical organizations. All read {checked}. This page is general information, not medical advice.</p>
<h2>The short answer</h2>
<ul>
<li><b>Falls cause the most emergency visits.</b> They were behind 51.3% of them from 2014 to 2023.</li>
<li><b>Knees and legs bother players most.</b> The knee led a survey of 1,758 players.</li>
<li><b>Wrists break in falls,</b> and women are affected more often than men.</li>
<li><b>Being new raises the odds.</b> So does playing more often each week.</li>
<li><b>The basics help:</b> court shoes, a warm-up, a gradual start and no backpedaling.</li>
</ul>
<h2>Get help now if you notice these</h2>
<ul>
<li><b>Chest pain or pressure, or shortness of breath:</b> stop and call 911. These are {x(AHA, "heart attack warning signs")}, according to the American Heart Association.</li>
<li><b>A possible broken bone or concussion:</b> go to the emergency room, says {x(SCRIPPS, "Scripps Health")}.</li>
<li><b>Numb fingers after a wrist injury:</b> go to an emergency room right away, says {x(O_WRIST, "the American Academy of Orthopaedic Surgeons (AAOS)")}.</li>
<li><b>Severe pain or swelling, a joint that looks deformed, or a leg that won't take weight:</b> get prompt medical care (Scripps Health).</li>
</ul>
<h2>What are the most common pickleball injuries?</h2>
<p>Two kinds of data give two different answers. Emergency rooms see falls and breaks. Surveys also pick up the sore knees and elbows that players live with.</p>
<h3>What players report</h3>
<p>Researchers {x(SURVEY, "surveyed 1,758 U.S. players")} with an average age of 62.7. Over 12 months, 68.5% had some physical complaint and 40.8% had an injury that kept them from playing for at least a day.</p>
<div class="tbl"><table><thead><tr><th>Body area</th><th>Players reporting an injury in the past 12 months</th></tr></thead><tbody>{rows(SURV)}</tbody></table></div>
<p>When players named their most serious injury, 35.3% described an overuse or chronic problem, 23.8% a joint or ligament sprain and 20.7% a muscle strain or pull.</p>
<h3>What emergency rooms see</h3>
<p>A {x(ED, "study of federal injury data")} covered U.S. emergency department visits from 2014 to 2023.</p>
<div class="tbl"><table><thead><tr><th>Body area</th><th>Share of emergency visits</th></tr></thead><tbody>{rows(BODY)}</tbody></table></div>
<p>By diagnosis, 26.4% were fractures and 24.0% were strains or sprains. By cause, 51.3% were falls and 42.3% were overexertion. Being hit by something accounted for 3.3%.</p>
<h2>Pickleball injury statistics by year</h2>
<p>The same study estimated 1,313 emergency visits in 2014 and 24,461 in 2023. The 2023 range is wide, from 3,837 to 45,086, because the figures are scaled up from a sample of about 100 hospitals.</p>
<p>{x(SMD, "SportsMD's own analysis")} of that database, updated December 21, 2026, runs through 2025. It isn't a peer-reviewed paper, and its counting method gives slightly different totals.</p>
<div class="tbl"><table><thead><tr><th>Year</th><th>Estimated U.S. emergency visits (SportsMD)</th></tr></thead><tbody>{rows([("2019", "11,286"), ("2020", "9,051"), ("2021", "15,145"), ("2022", "17,456"), ("2023", "25,294"), ("2024", "33,123"), ("2025", "31,515")])}</tbody></table></div>
<p>More people are playing too, so a higher count doesn't mean each game got riskier. SportsMD says visits fell about 5% in 2025 while the number of players grew.</p>
<h2>Wrist and hand injuries</h2>
<p>AAOS says the most common cause of a broken wrist is a fall onto an outstretched arm. That fits what hand surgeons see. In {x(HAND, "one group of 204 pickleball and paddleball patients")}, the wrist was the most common injury site (44.7%), and a fall or dive for the ball was the most common cause (41.2%).</p>
<p>In the emergency department study, women had about three times the odds of a hand or wrist injury that men had. AAOS says osteoporosis, which weakens bones, means even a minor fall can break a wrist. If that's a concern for you, ask your doctor about bone health.</p>
<p>Not every sore wrist comes from a fall. Scripps Health lists wrist tendinitis among the problems that poor swing form can cause.</p>
<h2>Knee, calf and Achilles injuries</h2>
<p>Quick starts, stops and lunges load the lower body. Scripps Health lists ankle sprains, calf and hamstring strains, Achilles injuries and knee sprains as common, and says pickleball can aggravate knee arthritis.</p>
<p>The Achilles deserves extra care when you're new. In {x(ACH, "a small study of 28 players who tore theirs")}, 68% said it happened within their first month of pickleball, and 32% were playing for the first time. Only 47% returned to the sport. AAOS says {x(O_ACH, "signs of a tear")} can include a popping noise, severe pain near the heel and trouble standing on your toes.</p>
<h2>Pickleball elbow and shoulder pain</h2>
<p>"Pickleball elbow" is usually a nickname for tennis elbow. AAOS describes {x(O_ELBOW, "tennis elbow")} as pain or burning on the outer elbow, often with a weak grip, that builds slowly over weeks and months. It is often linked to overuse of a forearm muscle.</p>
<p>AAOS says about 80% to 95% of patients do well without surgery, and that rest is the first step. It also says a doctor may suggest having your equipment checked for fit. If you're checking your gear, see our <a href="../best-paddles-for-tennis-elbow.html">paddle list for tennis elbow</a> and <a href="pickleball-grip-size.html">grip size guide</a>. Those pages compare specs. They don't promise that any paddle prevents or treats elbow pain.</p>
<p>For shoulders, Scripps Health lists rotator cuff injuries and tendinitis, and links them to poor form on swings and serves.</p>
<h2>Eye and head injuries</h2>
<p>Head and neck injuries made up 17.6% of emergency visits in the 2014 to 2023 study. For eye injury numbers and what to look for in goggles, read our <a href="pickleball-eye-protection.html">pickleball eye protection guide</a>.</p>
<h2>Pickleball injuries in seniors</h2>
<ul>
<li><b>Falls matter most.</b> In {x(SENIOR, "a study of players 60 and older")} from 2010 to 2019, slips, trips, falls and dives caused 63.3% of emergency-treated injuries.</li>
<li><b>Women break bones more often.</b> In that study, women's odds of a fracture were 3.7 times men's.</li>
<li><b>Men strain muscles more often.</b> Their odds of a strain or sprain were 3.5 times women's.</li>
<li><b>Some visits aren't injuries at all.</b> Heart-related events made up 11.1% of pickleball cases in that age group.</li>
</ul>
<p>{x(AAOS_PR, "An AAOS news release")} on fractures suggests asking your doctor about your own risk and choosing weight-bearing activities to build bone.</p>
<h2>How to prevent pickleball injuries</h2>
<p>These steps come from {x(SCRIPPS, "Scripps Health's July 2026 guide")}, with links to our own guides.</p>
<ol>
<li><b>Wear court shoes.</b> Pickleball or tennis shoes give better side-to-side support than walking or running shoes. Replace them when the tread wears down. See <a href="how-to-choose-pickleball-shoes.html">how to choose pickleball shoes</a>.</li>
<li><b>Warm up for 5 to 10 minutes.</b> Do light cardio, then leg swings, arm circles, walking lunges and side shuffles. Our <a href="pickleball-warmup.html">warm-up routine</a> puts one in order.</li>
<li><b>Try not to backpedal.</b> Turn and move sideways or forward to reach the ball. It's a good habit to practice for <a href="how-to-lob-in-pickleball.html">lobs</a>.</li>
<li><b>Build up slowly.</b> Start with shorter games and leave time to recover between sessions.</li>
<li><b>Train off the court.</b> Work on your legs, hips, core and balance.</li>
<li><b>Fix your form.</b> A lesson can help with footwork and paddle technique. The <a href="pickleball-split-step.html">split step</a> is a good place to start.</li>
<li><b>Drink water</b> before, during and after you play.</li>
<li><b>Stop when it hurts.</b> Normal soreness is fine. Sharp or lasting pain is not.</li>
</ol>
<p>We'd add one: clear loose balls before every rally so nobody steps on one.</p>
<h2>Who is more likely to get hurt?</h2>
<p>In the survey of 1,758 players, higher odds of injury went with being male, playing more often each week, having played for less than five years and rating injury prevention as less important. Longer sessions and a higher body mass index did not significantly raise the odds. A survey can show a link, but it can't prove a cause.</p>
{money_links()}
{faq_html}
{sources([("Sports Health: The epidemiology of pickleball injuries presenting to US emergency departments", ED, f"2014 to 2023 federal data; read {CHECKED}"),
          ("Sports Medicine - Open: Injury patterns and predictors in 1,758 pickleball players", SURVEY, f"2025 survey, abstract; read {CHECKED}"),
          ("Senior pickleball and tennis injuries treated in US emergency departments, 2010 to 2019", SENIOR, f"players 60 and older; read {CHECKED}"),
          ("Pickleball- and paddleball-related injuries to the upper extremity", HAND, f"204 patients; read {CHECKED}"),
          ("Pickleball and the return to sport after Achilles tendon rupture", ACH, f"28 patients, abstract; read {CHECKED}"),
          ("SportsMD: Pickleball injury statistics", SMD, f"analysis of federal data through 2025; read {CHECKED}"),
          ("Scripps Health: How to prevent pickleball injuries", SCRIPPS, f"July 14, 2026; read {CHECKED}"),
          ("AAOS: Increased fracture risk for older pickleball players", AAOS_PR, f"February 12, 2024; read {CHECKED}"),
          ("AAOS OrthoInfo: Broken wrist", O_WRIST, f"read {CHECKED}"),
          ("AAOS OrthoInfo: Tennis elbow", O_ELBOW, f"read {CHECKED}"),
          ("AAOS OrthoInfo: Achilles tendon rupture", O_ACH, f"read {CHECKED}"),
          ("American Heart Association: Warning signs of a heart attack", AHA, f"read {CHECKED}")])}
{more("guides/pickleball-injuries.html")}'''
    page("guides/pickleball-injuries.html", "Pickleball Injuries: Common Types and Prevention", body,
         "The most common pickleball injuries, from knees and wrists to the Achilles, with injury statistics by year, senior risks and prevention tips.",
         fresh={"checked": CHECKED, "body": BODY, "survey": SURV, "faq": FAQ}, schema=[faq_ld])
