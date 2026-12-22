"""/guides/pickleball-round-robin: ready-made rotating-partner doubles charts plus a small in-browser generator.

data/round-robin.json holds one schedule per group size (4 to 16 players): rounds -> courts -> [a, b, c, d], meaning
player a and b play c and d (0-based). check() re-verifies every schedule at build time, and every count printed on the
page is computed from the same data, so the text can't drift from the charts. Rules follow USA Pickleball's 2027 rulebook.
"""
import json
from collections import Counter
from itertools import combinations
from pathlib import Path

FN = "guides/pickleball-round-robin.html"
CHECKED, CHECKED_TXT = "2026-12-22", "December 22, 2026"
RULEBOOK = "https://usapickleball.org/wp-content/uploads/usa-pickleball-official-rulebook-2027.pdf"
CAPTAIN = "https://picklecaptain.com/pickleball-round-robin-formats/"
HEADS = "https://www.pickleheads.com/guides/pickleball-round-robin"
SHOWN = (4, 5, 6, 7, 8, 9, 10, 12, 16)


def check(n, rounds):
    """Fail the build unless no partnership repeats, courts are full and sit-outs stay within one at every point."""
    partners, sits = Counter(), [0] * n
    opponents = Counter()
    for r in rounds:
        on = [p for g in r for p in g]
        if len(r) != n // 4 or len(on) != len(set(on)) or not set(on) <= set(range(n)):
            raise SystemExit(f"round-robin.json: bad round for {n} players: {r}")
        for a, b, c, d in r:
            partners.update([frozenset((a, b)), frozenset((c, d))])
            opponents.update(frozenset((x, y)) for x in (a, b) for y in (c, d))
        for p in set(range(n)) - set(on):
            sits[p] += 1
        if max(sits) - min(sits) > 1:
            raise SystemExit(f"round-robin.json: uneven sit-outs for {n} players")
    if max(partners.values()) > 1 or max(sits) != min(sits):
        raise SystemExit(f"round-robin.json: repeated partners or uneven sit-outs for {n} players")
    return {"n": n, "courts": n // 4, "rounds": len(rounds), "sits": sits[0], "games": len(rounds) - sits[0],
            "all": len(partners) == n * (n - 1) // 2,
            "opp": max(opponents[frozenset(p)] for p in combinations(range(n), 2))}


def chart(n, rounds):
    sit = n % 4
    head = "<th>Round</th>" + "".join(f"<th>Court {i + 1}</th>" for i in range(n // 4)) + ("<th>Sits out</th>" if sit else "")
    rows = ""
    for i, r in enumerate(rounds, 1):
        on = {p for g in r for p in g}
        cells = "".join(f"<td>{a + 1} &amp; {b + 1} <i>vs</i> {c + 1} &amp; {d + 1}</td>" for a, b, c, d in r)
        off = f'<td>{", ".join(str(p + 1) for p in range(n) if p not in on)}</td>' if sit else ""
        rows += f"<tr><td><b>{i}</b></td>{cells}{off}</tr>"
    return f'<div class="tbl rrt" tabindex="0" role="region" aria-label="{n}-player round robin chart"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'


CSS = """<style>.rrt td,.rrt th{white-space:nowrap;padding:.55rem .7rem}#rrout td{white-space:normal;min-width:6.5rem}#rrout td:first-child{min-width:0}.rrs th{white-space:normal}.rrs th,.rrs td{padding:.5rem}.rrt i{color:var(--mut);font-size:.88em}
.rrg{background:#fff;border:1px solid var(--line);border-radius:16px;padding:1rem;box-shadow:var(--sh);margin:1rem 0}
.rrg label{display:block;font-weight:800;margin:.7rem 0 .3rem}.rrg select,.rrg textarea{width:100%;max-width:420px;font:inherit;font-size:16px;padding:.6rem .7rem;border:1px solid #8a97b1;border-radius:10px;background:#fff;color:var(--ink)}
.rrg select{min-height:44px}.rrb{display:flex;flex-wrap:wrap;gap:.6rem;margin:1rem 0}.rrb button{min-height:44px;font-family:inherit}
#rrsheet{display:none}@media print{body.rrp>*:not(#rrsheet){display:none!important}body.rrp #rrsheet{display:block;padding:0}body.rrp #rrsheet .tbl{overflow:visible;box-shadow:none}body.rrp #rrsheet td{white-space:normal}}</style>"""

JS = r"""<script>(()=>{const D=JSON.parse(document.getElementById('rrdata').textContent),$=i=>document.getElementById(i),box=$('rrgen'),N=$('rrn'),T=$('rrnames'),O=$('rrout'),M=$('rrmsg');let ord=null;
const el=(t,x)=>{const n=document.createElement(t);if(x!=null)n.textContent=x;return n};
const typed=()=>T.value.split('\n').map(s=>s.trim()).filter(Boolean);
function draw(){const n=+N.value,R=D[n],t=typed();if(!ord||ord.length!==n)ord=[...Array(n).keys()];
const base=[...Array(n).keys()].map(i=>t[i]||'Player '+(i+1)),nm=i=>base[ord[i]],k=Math.floor(n/4);
M.textContent=t.length>16?'These charts go up to 16 players. Only the first 16 names are used.':n+' players, '+k+(k>1?' courts, ':' court, ')+R.length+' rounds.';
const w=el('div');w.className='tbl rrt';w.tabIndex=0;w.setAttribute('role','region');w.setAttribute('aria-label','Your round robin schedule');const tb=el('table'),h=el('thead'),hr=el('tr'),b=el('tbody');hr.append(el('th','Round'));for(let c=1;c<=k;c++)hr.append(el('th','Court '+c));if(n%4)hr.append(el('th','Sits out'));h.append(hr);
R.forEach((r,i)=>{const tr=el('tr'),on=new Set(r.flat());tr.append(el('td',i+1));r.forEach(g=>tr.append(el('td',nm(g[0])+' & '+nm(g[1])+' vs '+nm(g[2])+' & '+nm(g[3]))));if(n%4)tr.append(el('td',[...Array(n).keys()].filter(p=>!on.has(p)).map(nm).join(', ')));b.append(tr)});
tb.append(h,b);w.append(tb);O.replaceChildren(w)}
N.addEventListener('change',()=>{ord=null;draw()});
T.addEventListener('input',()=>{const c=Math.min(16,typed().length);if(c>=4&&c!==+N.value){N.value=c;ord=null}draw()});
$('rrshuf').addEventListener('click',()=>{const n=+N.value;ord=[...Array(n).keys()];for(let i=n-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[ord[i],ord[j]]=[ord[j],ord[i]]}draw()});
$('rrprint').addEventListener('click',()=>{let s=$('rrsheet');if(!s){s=el('div');s.id='rrsheet';document.body.append(s)}s.replaceChildren(el('h2','Pickleball round robin'),O.firstChild.cloneNode(true),el('p','dropthepickle.com/guides/pickleball-round-robin'));document.body.classList.add('rrp');window.print()});
window.addEventListener('afterprint',()=>document.body.classList.remove('rrp'));
box.hidden=false;draw()})()</script>"""


def make_page(page, e, faq, sources, money_links, more):
    raw = json.loads((Path(__file__).resolve().parent / "data" / "round-robin.json").read_text())
    data = {int(k): v for k, v in raw.items()}
    st = {n: check(n, r) for n, r in data.items()}
    full = [n for n in sorted(st) if st[n]["all"]]
    full_txt = ", ".join(map(str, full[:-1])) + f" or {full[-1]}"

    def plural(k, w):
        return f"{k} {w}" + ("" if k == 1 else "s")

    summary = "".join(
        f'<tr><td><a href="#players-{n}">{n}</a></td><td>{s["courts"]}</td><td>{s["rounds"]}</td><td>{s["games"]}</td><td>{s["sits"]}</td><td>{"Yes" if s["all"] else "No"}</td></tr>'
        if n in SHOWN else
        f'<tr><td>{n}</td><td>{s["courts"]}</td><td>{s["rounds"]}</td><td>{s["games"]}</td><td>{s["sits"]}</td><td>{"Yes" if s["all"] else "No"}</td></tr>'
        for n, s in sorted(st.items()))
    charts = ""
    for n in SHOWN:
        s = st[n]
        who = "Everyone partners everyone else exactly once" if s["all"] else "No partnership repeats, though not every pair gets to play together"
        sit = f' and sits out {plural(s["sits"], "round")}' if s["sits"] else " with no sit-outs"
        charts += (f'<h3 id="players-{n}">{n} players, {plural(s["courts"], "court")}</h3>'
                   f'<p>{s["rounds"]} rounds. Each player gets {s["games"]} games{sit}. {who}, and no two players face each other more than {s["opp"]} times.</p>'
                   + chart(n, data[n]))
    opts = "".join(f'<option value="{n}"{" selected" if n == 8 else ""}>{n} players</option>' for n in sorted(data))
    teams = "".join(f"<tr><td>{t}</td><td>{t - 1 if t % 2 == 0 else t}</td><td>{t - 1}</td><td>{t * (t - 1) // 2}</td></tr>" for t in range(3, 9))
    s8, s5, s6 = st[8], st[5], st[6]
    qa = [
        ("How does a pickleball round robin work?",
         "Everyone plays a set list of games instead of being knocked out after a loss. In a rotating-partner round robin you get a new partner each round and count your own wins. In a fixed-partner round robin, each team plays every other team."),
        ("How many rounds do you need for 8 players?",
         f"{s8['rounds']} rounds on 2 courts. Each player then partners each of the other seven players once and faces each of them twice, with nobody sitting out."),
        ("Can you run a round robin with 5 or 6 players on one court?",
         f"Yes. With 5 players, {s5['rounds']} rounds give everyone {s5['games']} games and one sit-out. With 6 players, two sit out each round, and {s6['rounds']} rounds give everyone {s6['games']} games and {s6['sits']} sit-outs."),
        ("How long does a pickleball round robin take?",
         f"Pickle Captain estimates 12 to 15 minutes per round for games to 11. At that pace, the {s8['rounds']}-round chart for 8 players takes about {s8['rounds'] * 12} to {s8['rounds'] * 15} minutes. Timed or shorter games finish sooner."),
        ("How do you break a tie in a round robin?",
         "For players or teams that all play each other, USA Pickleball's 2027 rulebook ranks by matches won, then head-to-head record, then point differential across all games. Casual rotating-partner groups can use individual wins, then point differential, as long as you announce it first."),
        ("What if someone leaves early?",
         "Switch to the chart for the new number of players and start it from round 1, knowing some partners may repeat. Keep the wins already earned, and compare win percentage if players end up with different numbers of games."),
    ]
    faq_html, faq_ld = faq(qa)
    blob = json.dumps(data, separators=(",", ":"))
    body = f'''<h1>Pickleball round robin charts and generator</h1><p class="meta">Free rotating-partner doubles schedules for 4 to 16 players. Rules read {CHECKED_TXT}.</p>{CSS}
<p><b>Quick answer:</b> pick the chart that matches your group, give each player a number and play the rounds in order. With {full_txt} players, the full chart pairs everyone with everyone else exactly once. Other group sizes get no repeat partners and an equal number of games.</p>
<div class="rrg" id="rrgen" hidden><h2 style="margin-top:0">Round robin generator</h2>
<label for="rrn">How many players?</label><select id="rrn">{opts}</select>
<label for="rrnames">Names, one per line (optional)</label><textarea id="rrnames" rows="6" autocomplete="off" spellcheck="false"></textarea>
<p class="meta">Names stay in your browser. We don't save or send them.</p>
<div class="rrb"><button type="button" class="btn sm" id="rrshuf">Shuffle players</button><button type="button" class="btn sm" id="rrprint">Print schedule</button></div>
<p id="rrmsg" class="meta" aria-live="polite"></p><div id="rrout"></div></div>
<h2>Which chart do you need?</h2>
<p>These are full-length schedules. You can stop after any round: sit-outs never differ by more than one between players.</p>
<div class="tbl rrt rrs" tabindex="0" role="region" aria-label="Round robin sizes"><table><thead><tr><th>Players</th><th>Courts</th><th>Rounds</th><th>Games each</th><th>Sit-outs each</th><th>Partner everyone?</th></tr></thead><tbody>{summary}</tbody></table></div>
<h2>How to run a round robin</h2>
<ol>
<li><b>Count players and courts.</b> Each court takes four. The charts use every full court your group can fill. If you have fewer courts, play each round in waves.</li>
<li><b>Number the players.</b> Draw numbers at random, or use the generator to add names and shuffle.</li>
<li><b>Set the game length.</b> A game to 11 is a common choice. If courts are waiting on each other, play timed rounds instead.</li>
<li><b>Agree on the winner first.</b> Decide whether you're counting wins or total points, and how you'll split ties.</li>
<li><b>Post the chart and record scores.</b> Each player on the winning side gets one win. Write down the score too, so you have point differential for ties.</li>
</ol>
<p>New to the score call? See <a href="how-to-keep-score-in-pickleball.html">how to keep score in pickleball</a>. If you change partners every round, agree on <a href="pickleball-doubles-strategy.html">who covers the middle</a> before the first serve.</p>
<h2>Printable round robin charts by group size</h2>
<p>"1 &amp; 2 vs 3 &amp; 4" means players 1 and 2 are partners against players 3 and 4. For 11, 13, 14 or 15 players, use the generator above. On a phone, swipe wide charts sideways.</p>
{charts}
<h2>Fixed-partner round robin</h2>
<p>If partners stay together, every team plays every other team once. With an odd number of teams, one team rests each round. These round counts assume you have enough courts for all the matches in a round.</p>
<div class="tbl rrt" tabindex="0" role="region" aria-label="Fixed-partner round robin sizes"><table><thead><tr><th>Teams</th><th>Rounds</th><th>Matches per team</th><th>Total matches</th></tr></thead><tbody>{teams}</tbody></table></div>
<h2>Tournament rules and tie-breakers</h2>
<p>Under <a href="{RULEBOOK}" target="_blank" rel="noopener">USA Pickleball's 2027 rulebook</a>, which takes effect January 1, 2027, the round robin winner is the player or team with the most matches won. Rule 15.B.4 breaks ties in this order:</p>
<ol>
<li>Best head-to-head record among the tied teams.</li>
<li>Best point differential in all games played.</li>
<li>Best point differential in head-to-head games.</li>
<li>Best point differential against the team with the next-highest number of matches won.</li>
<li>Most points scored across all round robin matches.</li>
</ol>
<p>The second and fifth tie-breakers don't apply across pools of different sizes. With standard scoring, one game to 11 is a tournament option only for round robins with six or more teams (Rule 15.C.1.d). For a casual night, your group can set its own format.</p>
<h2>Round robin or king of the court?</h2>
<p>A round robin sets the whole schedule in advance, so it suits a social group. For a wide mix of levels, <a href="{CAPTAIN}" target="_blank" rel="noopener">Pickle Captain</a> suggests Up &amp; Down the River, also called King of the Court: winners move up a court, losers move down, and partners split each round. <a href="{HEADS}" target="_blank" rel="noopener">Pickleheads</a> describes several more variations in its app. To sort players first, use our guide to <a href="pickleball-skill-levels.html">pickleball skill levels</a>.</p>
{money_links()}
{faq_html}
{sources([("USA Pickleball: 2027 Official Rulebook (PDF)", RULEBOOK, f"rules 15.B.4 and 15.C.1, round robin standings, tie-breakers and scoring options, read {CHECKED_TXT}"),
          ("Pickle Captain: Pickleball round robin formats", CAPTAIN, f"time per round and Up & Down the River, read {CHECKED_TXT}"),
          ("Pickleheads: How to run a pickleball round robin", HEADS, f"format variations, read {CHECKED_TXT}")])}
<p class="meta">DropThePickle made the charts. A script checks each one for repeat partners and uneven sit-outs every time the site is built.</p>
{more(FN)}
<script type="application/json" id="rrdata">{blob}</script>{JS}'''
    page(FN, "Pickleball Round Robin Charts & Generator: 4 to 16 Players", body,
         "Free pickleball round robin charts and generator for 4 to 16 players. Rotating partners, fair sit-outs, names, printing and tie-breaker rules.",
         fresh={"checked": CHECKED, "data": data, "faq": qa}, schema=[faq_ld])
