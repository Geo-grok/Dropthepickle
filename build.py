#!/usr/bin/env python3
"""Render data/*.json + config.json into a static site in dist/."""
import json, pathlib, shutil, html, urllib.parse, datetime, re, hashlib, os
from zoneinfo import ZoneInfo
ROOT = pathlib.Path(__file__).parent; DIST = ROOT / "dist"
C = json.loads((ROOT / "config.json").read_text())
# Web fonts are self-hosted from assets/fonts (Anton, Bebas Neue, Inter, Oswald; SIL OFL, see assets/fonts/OFL.txt), copied
# from Google Fonts' latin + latin-ext files with the same @font-face rules (weights, unicode-range, display=swap).
# Same origin = no extra DNS/TLS to fonts.googleapis.com + fonts.gstatic.com on a phone, and the font request no
# longer waits on a third-party CSS file. Each URL carries ?v=<content hash> so the Worker can cache it for a year.
# Inter's variable axis is trimmed to wght 400-800 (the only weights fonts.css declares) by scripts/trim_fonts.py: same glyphs,
# features and look, ~11KB less on the preloaded inter-latin file. Re-run it if the Inter files are ever replaced.
# Page speed (2026-12-29): scripts/split_fonts.py splits Inter and Oswald latin into preloaded core files (common characters)
# and remainder files loaded only for rarer characters. Original latin files remain published for cached stylesheets.
FONT_DIR = ROOT / "assets" / "fonts"
FONT_V = {f.name: hashlib.sha256(f.read_bytes()).hexdigest()[:10] for f in sorted(FONT_DIR.glob("*.woff2"))}
def font_url(name): return f"/fonts/{name}?v={FONT_V[name]}"
FONT_CSS = re.sub(r"url\(/fonts/([\w.-]+\.woff2)\)", lambda m: f"url({font_url(m.group(1))})", (FONT_DIR / "fonts.css").read_text())
# Preload the two latin faces every page paints above the fold: Inter (body, home h1) and Oswald (h1-h3).
FONT_PRELOAD = "".join(f'<link rel="preload" as="font" type="font/woff2" href="{font_url(n)}" crossorigin>' for n in ("inter-latin-core.woff2", "oswald-latin-core.woff2"))

def D(n):
    p = ROOT / "data" / n
    return json.loads(p.read_text()) if p.exists() else {"items": []}
e = lambda s: html.escape(str(s or ""), quote=True)
NAV = [("index.html","Home"),("tournaments.html","Tournaments"),("reviews.html","Reviews"),("buzz.html","Buzz"),
       ("pros.html","Pros"),("pro-paddles.html","Pro paddles"),("creators.html","Creators"),("podcasts.html","Podcasts"),("compare.html","Compare"),("paddle-quiz.html","Paddle quiz"),("price-tracker.html","Price tracker"),("science.html","Science"),("shop.html","Merch"),("community.html","Marketplace")]
import own_codes
import urls  # extensionless canonical/sitemap/href helpers
OWN = own_codes.own_codes(C)  # DropThePickle's own codes (config.json OWN_CODES); refresh-codes never touches config.json
CSS = r"""
:root{--navy:#0b1630;--navy2:#111d36;--navy3:#16264a;--neon:#c6f432;--neon2:#a8d61c;--warm:#ff7a45;--ink:#0d1526;--mut:#4a5878;--bg:#f4f6fa;--card:#fff;--line:#e3e8f0;--r:18px;--sh:0 1px 2px rgba(11,20,38,.06),0 8px 24px rgba(11,20,38,.08);--sh2:0 2px 4px rgba(11,20,38,.08),0 18px 40px rgba(11,20,38,.16)}
*{box-sizing:border-box}html{scroll-behavior:smooth;overflow-x:hidden;max-width:100%}
body{margin:0;font:16px/1.6 Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--ink);background:var(--bg);-webkit-font-smoothing:antialiased;overflow-x:hidden;max-width:100%}
a{color:#2453c7;text-underline-offset:3px}img{max-width:100%;height:auto;display:block}
h1,h2,h3,.display{font-family:Oswald,"Bebas Neue",Impact,sans-serif;letter-spacing:.01em;line-height:1.1;text-transform:uppercase}
h1{font-size:clamp(2rem,5vw,3.2rem);margin:.4rem 0 .6rem;font-weight:700}
h2{font-size:clamp(1.4rem,3vw,1.9rem);margin:2.4rem 0 1rem;font-weight:700;display:flex;align-items:center;flex-wrap:wrap;gap:.6rem;scroll-margin-top:5rem}
h2::before{content:"";width:6px;height:1.1em;background:var(--neon);border-radius:3px;box-shadow:0 0 0 2px var(--navy) inset}
h3{font-size:1.15rem;margin:.2rem 0 .4rem;font-weight:600;text-transform:none;font-family:Inter,system-ui,sans-serif;letter-spacing:-.01em;line-height:1.3}
h3 a{color:inherit;text-decoration:none}h3 a:hover{color:#2453c7}
.meta{color:var(--mut);font-size:.94rem}.note{font-size:.94rem;color:var(--mut)}
/* header */
header{position:sticky;top:0;z-index:50;background:#0b1630;border-bottom:1px solid rgba(255,255,255,.06)}
.bar{display:flex;align-items:center;flex-wrap:nowrap;gap:.75rem;max-width:1200px;margin:auto;padding:.4rem 1.1rem}
.logo{display:flex;align-items:center;gap:.45rem;text-decoration:none;line-height:1;flex:none;min-width:0;color:#fff}
.logo picture{display:block;line-height:0;flex:none}
.logo img{width:60px;height:60px;max-width:none;border-radius:50%;object-fit:cover;flex:none}
.logo b{font-family:Inter,system-ui,sans-serif;font-weight:800;font-size:22px;letter-spacing:-0.03em;color:#fff;white-space:nowrap;line-height:1;text-transform:none}
.logo b span{color:#7cff4f}.bn{text-transform:none}
.nav{display:flex;gap:.1rem;margin-left:auto;align-items:center;min-width:0;overflow-x:auto;scrollbar-width:none}.nav::-webkit-scrollbar{display:none}
.nav a{color:#c9d3e6;text-decoration:none;padding:.45rem .55rem;border-radius:10px;font-size:.94rem;font-weight:600;white-space:nowrap;transition:.2s}
.nav a:hover{color:#fff;background:rgba(255,255,255,.07)}.nav a.on{color:var(--navy);background:var(--neon)}
.join{margin-left:.4rem}
.burger{display:none;margin-left:auto;background:none;border:0;width:42px;height:42px;border-radius:10px;cursor:pointer;color:#fff}
.burger span{display:block;width:22px;height:2px;background:#fff;margin:5px auto;border-radius:2px;transition:.3s}
.navopen .burger span:nth-child(1){transform:translateY(7px) rotate(45deg)}.navopen .burger span:nth-child(2){opacity:0}.navopen .burger span:nth-child(3){transform:translateY(-7px) rotate(-45deg)}
@media(max-width:1320px){.burger{display:block;flex:none}.join{display:inline-flex;flex:none;white-space:nowrap}
 .nav{position:fixed;inset:80px 0 auto 0;flex-direction:column;align-items:stretch;background:var(--navy);padding:.8rem 1rem 1.4rem;gap:.2rem;transform:translateY(-120%);transition:transform .35s cubic-bezier(.2,.8,.2,1);box-shadow:0 20px 40px rgba(0,0,0,.35);max-height:calc(100vh - 80px);overflow:auto}
 .nav a{font-size:1.05rem;padding:.75rem 1rem}.navopen .nav{transform:none}}
/* always-visible primary tabs (pills) */
.bar{min-height:60px;padding-top:0;padding-bottom:0}.logo img{width:40px;height:40px}
.btn.join{white-space:nowrap;font-size:16px;font-weight:800;padding:10px 14px;flex:none}
.tabs{display:flex;gap:8px;max-width:1200px;margin:auto;padding:4px 16px 12px;overflow-x:auto;overscroll-behavior-x:contain;-webkit-overflow-scrolling:touch;scrollbar-width:none;background:#0b1630}.tabs::-webkit-scrollbar{display:none}
.tabs a{flex:none;display:flex;align-items:center;min-height:44px;padding:10px 16px;border-radius:999px;font:700 16px/1 Inter,system-ui,sans-serif;color:#e6ecf5;text-decoration:none;background:#16264a;white-space:nowrap}
.tabs a:hover{background:#1f3360}.tabs a.on{background:#c6f432;color:#0b1630}
/* homepage: navy frame, hero strip, Top 5 */
.topwrap{background:#0b1630;padding:16px 0 20px}.topwrap .in{max-width:760px;margin:auto}
.hstrip{display:flex;gap:14px;align-items:center;margin:0 16px 16px;padding:16px;border-radius:16px;background:#16264a;box-sizing:border-box}
.hstrip .dill{flex:none;width:76px;height:76px;border-radius:50%;background:#c6f432;display:grid;place-items:center;overflow:hidden}.hstrip .dill img{width:68px;height:68px;border-radius:50%}
.hstrip h1{margin:0;font:800 22px/1.15 Inter,system-ui,sans-serif;color:#fff;letter-spacing:0;text-transform:none}.hstrip h1 em{font-style:normal;color:#c6f432}
.hstrip p{margin:4px 0 0;color:#d5deeb;font-size:15px;line-height:1.3}.hstrip .eyebrow,.hstrip .updated{display:none}
.topwrap h2{color:#fff;margin:0 16px 12px;font-size:22px}.topwrap h2::before{display:none}.topwrap .seemore{color:#c6f432;font-size:16px}
.top5{list-style:none;margin:0;padding:0}
.top5 li{display:flex;gap:14px;padding:14px;margin:0 16px 12px;background:#fff;border-radius:16px;box-shadow:0 2px 8px rgba(0,0,0,.25)}
.top5 .th{flex:none;position:relative;width:84px;height:84px;border-radius:12px;background:#e8edf6;overflow:hidden;display:grid;place-items:center}.top5 .th img,.top5 .th svg{width:100%;height:100%;object-fit:cover}
.top5 .rk{position:absolute;top:4px;left:4px;min-width:26px;height:26px;border-radius:999px;background:#0b1630;color:#c6f432;display:grid;place-items:center;font:800 15px/1 Inter,system-ui,sans-serif}
.top5 .bd{min-width:0;flex:1}.top5 h3{margin:0 0 4px;font:800 18px/1.25 Inter,system-ui,sans-serif;color:#0b1630}.top5 h3 a{color:#0b1630;text-decoration:none}
.top5 .fr{font-size:15px;color:#4a5878;margin:0 0 6px}
.top5 .px{font-size:20px;font-weight:800;color:#0b1630;display:flex;flex-wrap:wrap;align-items:center;gap:6px}.top5 .px s{color:#6b7a99;font-weight:600;font-size:16px}
.top5 .off{background:#c6f432;color:#0b1630;font-size:14px;font-weight:800;padding:3px 8px;border-radius:6px}
.top5 .go{display:inline-flex;margin-top:8px;min-height:44px;padding:10px 16px;font-size:16px}
.topwrap .more{margin:4px 16px 0;color:#d5deeb;font-size:16px}.topwrap .more a{color:#c6f432;font-weight:700}
/* buttons, badges */
.btn{display:inline-flex;align-items:center;gap:.45rem;background:var(--neon);color:var(--navy);font-weight:800;padding:.8rem 1.25rem;border-radius:12px;text-decoration:none;border:0;cursor:pointer;font-size:.98rem;transition:transform .15s,box-shadow .2s,background .2s;box-shadow:0 6px 18px rgba(198,244,50,.28)}
.btn:hover{transform:translateY(-2px);background:#d4ff45;box-shadow:0 10px 26px rgba(198,244,50,.4)}
.btn.ghost{background:transparent;color:#fff;box-shadow:inset 0 0 0 2px rgba(255,255,255,.35)}.btn.ghost:hover{box-shadow:inset 0 0 0 2px var(--neon);color:var(--neon)}
.btn.sm{padding:.45rem .85rem;font-size:.94rem;border-radius:10px}.btn.warm{background:var(--warm);color:#fff;box-shadow:0 6px 18px rgba(255,122,69,.3)}
.tag,.badge{display:inline-flex;align-items:center;gap:.25rem;font-size:.94rem;font-weight:800;letter-spacing:0;text-transform:uppercase;padding:.22rem .55rem;border-radius:6px;background:#eef2f8;color:var(--navy3);vertical-align:middle}
.b-sale{background:var(--warm);color:#fff}.b-drop{background:var(--neon);color:var(--navy)}.b-power{background:#ffe1d3;color:#b23d0c}.b-control{background:#dde8ff;color:#1d3f9a}.b-out{background:#eee;color:#777}.b-pub{background:var(--navy);color:var(--neon)}
/* layout */
main{max-width:1200px;margin:auto;padding:1.4rem 1.1rem 3rem}
.grid{display:grid;gap:1.1rem;grid-template-columns:repeat(auto-fill,minmax(min(270px,100%),1fr));min-width:0}
.card{position:relative;background:var(--card);border-radius:var(--r);padding:1.15rem;box-shadow:var(--sh);border:1px solid var(--line);transition:transform .25s cubic-bezier(.2,.8,.2,1),box-shadow .25s;overflow:hidden}
.card:hover{transform:translateY(-4px);box-shadow:var(--sh2)}
.card ul{padding-left:1.1rem;margin:.4rem 0}.card li{margin:.25rem 0}
.disc{background:linear-gradient(90deg,#fff7e6,#fffdf5);border:1px solid #ffe0a8;padding:.7rem .9rem;border-radius:12px;font-size:.94rem;margin:.6rem 0}
/* video cards */
.vid{position:relative;padding-top:56.25%;border-radius:12px;overflow:hidden;background:#000;margin:-.2rem -.2rem .7rem}.vid iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.thumb{position:relative;display:block;margin:-1.15rem -1.15rem .85rem;aspect-ratio:16/9;background:var(--navy) center/cover no-repeat;overflow:hidden}
.thumb img{width:100%;height:100%;object-fit:cover;transition:transform .5s}.card:hover .thumb img{transform:scale(1.05)}
.thumb::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 50%,rgba(11,20,38,.55))}
.play{position:absolute;z-index:2;left:50%;top:50%;width:58px;height:58px;margin:-29px;border-radius:50%;background:rgba(198,244,50,.95);display:grid;place-items:center;box-shadow:0 8px 24px rgba(0,0,0,.35);transition:transform .2s}.card:hover .play{transform:scale(1.1)}
.play::before{content:"";border-left:16px solid var(--navy);border-top:10px solid transparent;border-bottom:10px solid transparent;margin-left:4px}
.chan{position:absolute;z-index:2;left:.7rem;bottom:.6rem;color:#fff;font-size:.94rem;font-weight:700}
/* hero */
.hero{position:relative;overflow:hidden;background:radial-gradient(1200px 500px at 85% -10%,rgba(198,244,50,.18),transparent 60%),radial-gradient(800px 400px at -10% 110%,rgba(255,122,69,.22),transparent 60%),linear-gradient(160deg,#0b1426 0%,#132550 100%);color:#fff;margin:0 0 0}
.hero .court{position:absolute;inset:0;width:100%;height:100%;opacity:.16}
.hero .in{position:relative;max-width:1200px;margin:auto;padding:clamp(3rem,9vw,6.5rem) 1.1rem clamp(3rem,8vw,5.5rem);display:grid;gap:2rem;grid-template-columns:1.25fr .9fr;align-items:center}
.hero h1{font-size:clamp(2.7rem,8vw,5.6rem);line-height:.95;margin:.6rem 0 1rem;font-family:"Bebas Neue",Oswald,Impact,sans-serif;font-weight:400;letter-spacing:.01em}
.hero h1 em{font-style:normal;color:var(--neon);text-shadow:0 0 40px rgba(198,244,50,.35)}
.hero p{color:#c9d3e6;font-size:clamp(1rem,2vw,1.18rem);max-width:560px;margin:0 0 1.6rem}
.eyebrow{display:inline-flex;gap:.5rem;align-items:center;font-size:.94rem;font-weight:800;letter-spacing:0;text-transform:uppercase;color:var(--neon);background:rgba(198,244,50,.1);border:1px solid rgba(198,244,50,.3);padding:.35rem .7rem;border-radius:99px}
.eyebrow i{width:8px;height:8px;border-radius:50%;background:var(--neon);box-shadow:0 0 0 0 rgba(198,244,50,.6);animation:pulse 2s infinite}
@keyframes pulse{70%{box-shadow:0 0 0 10px rgba(198,244,50,0)}100%{box-shadow:0 0 0 0 rgba(198,244,50,0)}}
.ctas{display:flex;flex-wrap:wrap;gap:.7rem}
.stats{display:flex;gap:1.6rem;margin-top:2rem;flex-wrap:wrap}.stats b{display:block;font-family:Oswald,"Arial Narrow",Arial,sans-serif;font-size:1.9rem;color:#fff;line-height:1}.stats span{font-size:.94rem;color:#d5deeb;text-transform:uppercase;letter-spacing:0}
.heroart{position:relative;justify-self:center;width:min(380px,80vw);aspect-ratio:1;animation:float 6s ease-in-out infinite}
@keyframes float{50%{transform:translateY(-12px) rotate(2deg)}}
@media(max-width:820px){.hero .in{grid-template-columns:1fr}.heroart{display:none}}
.phero{background:linear-gradient(160deg,#0b1426,#162a57);color:#fff;border-radius:24px;padding:clamp(1.2rem,4vw,2.4rem);display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(1rem,4vw,2.5rem);align-items:center;position:relative;overflow:hidden;box-shadow:var(--sh2);margin:.4rem 0 1.4rem}
.phero h1{color:#fff;margin-top:.3rem}.phero .meta{color:#a9b6cf}.phero .meta a{color:var(--neon)}
.phero .img{background:radial-gradient(circle at 50% 40%,#fff,#e9eef7);border-radius:20px;aspect-ratio:1;display:grid;place-items:center;padding:1rem;overflow:hidden;min-width:0;max-width:100%}
.phero .img img{width:100%;height:100%;max-width:100%;max-height:100%;min-width:0;min-height:0;object-fit:contain;transform:none;filter:drop-shadow(0 18px 24px rgba(0,0,0,.25))}
.price{font-family:Oswald,"Arial Narrow",Arial,sans-serif;font-size:2.4rem;font-weight:700;line-height:1;color:var(--neon)}.price s{font-size:1.1rem;color:#8796b3;margin-left:.4rem;font-weight:400}
@media(max-width:720px){.phero{grid-template-columns:1fr}}
.saverow{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 4px}.saverow a{flex:1 1 120px;display:flex;align-items:center;justify-content:center;min-height:52px;padding:10px 8px;border-radius:14px;background:#16264a;color:#fff;font:800 17px/1.2 Inter,system-ui,sans-serif;text-decoration:none;text-align:center;box-shadow:inset 0 0 0 2px #c6f432}.saverow a.hot{flex-basis:100%;background:#c6f432;color:#0b1630}.saverow a:hover{background:#1f3360}.saverow a.hot:hover{background:#d6ff4a}
.pagehead{background:linear-gradient(160deg,#0b1426,#162a57);color:#fff;border-radius:24px;padding:clamp(1.4rem,4vw,2.6rem);margin:.4rem 0 1.2rem;position:relative;overflow:hidden;box-shadow:var(--sh2)}
.pagehead h1{color:#fff;margin:0 0 .5rem}.pagehead p,.pagehead .meta{color:#b5c1d8;margin:.3rem 0;max-width:820px}.pagehead a{color:var(--neon)}
.pagehead::after{content:"";position:absolute;right:-60px;top:-60px;width:220px;height:220px;border-radius:50%;background:radial-gradient(circle,rgba(198,244,50,.35),transparent 70%)}
/* paddle cards */
.pcard{display:flex;flex-direction:column;padding:0;min-width:0;max-width:100%}.pcard .pimg{background:radial-gradient(circle at 50% 35%,#fff,#eef2f8);aspect-ratio:4/3;display:grid;place-items:center;padding:1rem;position:relative;overflow:hidden;min-width:0;max-width:100%}
.pcard .pimg img{width:100%;height:100%;max-width:100%;max-height:100%;min-width:0;min-height:0;object-fit:contain;transform:none;filter:drop-shadow(0 10px 14px rgba(0,0,0,.15))}
.pcard .badges{position:absolute;top:.7rem;left:.7rem;display:flex;gap:.3rem;flex-wrap:wrap}
.pcard .body{padding:1rem 1.1rem 1.15rem;display:flex;flex-direction:column;gap:.35rem;flex:1}
.pcard .pp{font-family:Oswald,"Arial Narrow",Arial,sans-serif;font-size:1.5rem;font-weight:700}.pcard .pp s{font-size:.95rem;color:var(--mut);font-weight:400;margin-left:.3rem}
.pcard .brand{font-size:.94rem;font-weight:800;letter-spacing:0;text-transform:uppercase;color:var(--mut)}
.credit{font-size:.94rem;color:#94a0b5;position:absolute;right:.6rem;bottom:.4rem}
.rail{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(250px,1fr);gap:1.1rem;overflow-x:auto;scroll-snap-type:x mandatory;padding:.3rem .2rem 1rem;scrollbar-width:thin}
.rail>*{scroll-snap-align:start}
@media(min-width:1100px){.rail{grid-auto-columns:calc(25% - .83rem)}}
/* tables */
.tbl{overflow-x:auto;border-radius:16px;border:1px solid var(--line);box-shadow:var(--sh);background:#fff}
table{width:100%;border-collapse:collapse;font-size:.94rem}th,td{padding:.75rem .9rem;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
tr:last-child td,tr:last-child th{border-bottom:0}thead th,tr:first-child th:not([scope]){background:var(--navy);color:#fff;font-family:Oswald,"Arial Narrow",Arial,sans-serif;text-transform:uppercase;letter-spacing:0;font-weight:500}
thead th a,tr:first-child th:not([scope]) a{color:var(--neon)}tbody tr:hover{background:#f8faff}
.vs td.win{background:linear-gradient(90deg,rgba(198,244,50,.25),rgba(198,244,50,.08));font-weight:700;position:relative}
.vs td.win::after{content:"✓ edge";margin-left:.4rem;font-size:.94rem;font-weight:800;color:var(--navy);background:var(--neon);padding:.08rem .4rem;border-radius:5px;text-transform:uppercase}
.vs th[scope=row]{background:#f4f6fa;color:var(--navy3);width:22%}
.vshead{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);gap:1rem;align-items:center;text-align:center}
.vshead .vsimg{background:#fff;border-radius:18px;aspect-ratio:1;display:grid;place-items:center;padding:.8rem;max-width:min(220px,100%);margin:auto;overflow:hidden;min-width:0}
.vshead .vsimg img{width:100%;height:100%;max-width:100%;max-height:100%;min-width:0;min-height:0;object-fit:contain;transform:none}
.vsbadge{font-family:"Bebas Neue",Oswald,sans-serif;font-size:2.4rem;width:68px;height:68px;border-radius:50%;background:var(--neon);color:var(--navy);display:grid;place-items:center;box-shadow:0 0 0 6px rgba(198,244,50,.2)}
.vshead h3{color:#fff;margin-top:.6rem}
/* tournaments strip, news, sections */
.strip{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(260px,1fr);gap:1rem;overflow-x:auto;padding-bottom:.6rem}
.tcard{background:var(--navy2);color:#fff;border:1px solid rgba(255,255,255,.08)}.tcard h3{color:#fff}.tcard .meta{color:#a9b6cf}.tcard a{color:var(--neon)}
.date{display:inline-flex;flex-direction:column;align-items:center;justify-content:center;width:58px;height:62px;border-radius:12px;background:var(--neon);color:var(--navy);font-family:Oswald,"Arial Narrow",Arial,sans-serif;line-height:1;float:right;margin:0 0 .4rem .6rem}.date b{font-size:1.5rem}.date small{font-size:.94rem;font-weight:700;text-transform:uppercase}
.band{background:var(--navy);color:#fff;border-radius:26px;padding:clamp(1.4rem,4vw,2.6rem);margin:2.6rem 0 0;position:relative;overflow:hidden}
.band h2{color:#fff;margin-top:0}.band p{color:#b5c1d8}.band .meta{color:#d5deeb}
.dark{background:var(--navy);color:#fff;margin:2.4rem -1.1rem 0;padding:1rem 1.1rem 2.6rem}
.dark h2{color:#fff}.dark .meta{color:#a9b6cf}
.dark .in{max-width:1200px;margin:auto;padding:0 1.1rem}
.newscard .pub{margin-bottom:.5rem}
.seemore{font-weight:700;text-decoration:none;font-size:.94rem;margin-left:auto;font-family:Inter,system-ui,sans-serif;text-transform:none;letter-spacing:0;color:#2453c7}.dark .seemore{color:var(--neon)}
.pros{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:.8rem}
.pro{display:flex;gap:.8rem;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:.8rem;box-shadow:var(--sh);transition:.2s}.pro:hover{transform:translateY(-3px)}
.pro .av{width:44px;height:44px;flex:none;border-radius:50%;background:var(--navy);color:var(--neon);display:grid;place-items:center;font-family:Oswald,"Arial Narrow",Arial,sans-serif;font-weight:700}
.grid.proscons{grid-template-columns:repeat(auto-fit,minmax(270px,1fr))}.proscons .card:first-child{border-top:4px solid var(--neon)}.proscons .card:last-child{border-top:4px solid var(--warm)}
/* forms */
form{display:flex;flex-wrap:wrap;gap:.6rem;margin:.6rem 0;position:relative}.hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
input[type=email]{padding:.85rem 1rem;border-radius:12px;border:1px solid rgba(255,255,255,.2);background:rgba(255,255,255,.08);color:#fff;font-size:1rem;flex:1;min-width:min(220px,100%);max-width:380px}
main input[type=email]{border-color:var(--line);background:#fff;color:var(--ink)}.band input[type=email]{border-color:rgba(255,255,255,.2);background:rgba(255,255,255,.08);color:#fff}
input::placeholder{color:#d5deeb}
/* footer */
footer{background:#070d1a;color:#d5deeb;padding:3rem 1.1rem 2rem;font-size:.94rem}
.fin{max-width:1200px;margin:auto;display:grid;grid-template-columns:minmax(0,1.3fr) repeat(4,minmax(0,1fr));gap:1.4rem}
footer h2{color:#fff;font-family:Oswald,"Arial Narrow",Arial,sans-serif;text-transform:uppercase;letter-spacing:0;margin:0 0 .7rem;font-size:.95rem;font-weight:700;line-height:inherit;display:block;scroll-margin-top:0}footer h2::before{display:none}
footer a{color:#c9d3e6;text-decoration:none;display:block;margin:.3rem 0}footer a:hover{color:var(--neon)}
.legal{max-width:1200px;margin:2rem auto 0;padding-top:1.2rem;border-top:1px solid rgba(255,255,255,.08);font-size:.94rem}
@media(max-width:980px){.fin{grid-template-columns:1fr 1fr}.fin>div:first-child{grid-column:1/-1}}
@media(max-width:700px){.logo{gap:.32rem}.logo img{width:52px;height:52px}.logo b{font-size:26px}}
@media(max-width:520px){.tcard .date{float:none;margin:0 0 .6rem}.stats{gap:.75rem 1rem}.stats b{font-size:1.45rem}.hero h1{font-size:2.35rem}.bar{padding:.3rem .5rem;gap:.35rem}.burger{width:36px}.btn.join{margin-left:.15rem}.nav{inset:66px 0 auto 0;max-height:calc(100vh - 66px)}}
/* mobile: bigger footer text + thumb-size tap targets (footer links, Join, menu) */
@media(max-width:720px){footer,.legal{font-size:1rem}footer h2{font-size:1.05rem}footer a:not(.logo){display:flex;align-items:center;min-height:44px;margin:0;font-size:1rem}.btn.sm.join{min-height:44px;font-size:1rem;padding:.5rem .75rem}.burger{width:44px;height:44px}}
.faq{background:#fff;border:1px solid var(--line);border-radius:14px;padding:.85rem 1rem;margin:.45rem 0;box-shadow:var(--sh)}.faq summary{font-weight:800;cursor:pointer}.faq p{margin:.45rem 0 0}
.vgrid{display:grid;gap:1rem;grid-template-columns:repeat(auto-fill,minmax(min(240px,100%),1fr))}
.vgrid .vid.short{padding-top:177.78%;margin:0 0 .7rem}
.socials{display:flex;flex-wrap:wrap;gap:.5rem;margin:.8rem 0 1.2rem}
.spot{display:grid;gap:1rem;grid-template-columns:minmax(0,220px) minmax(0,1fr);align-items:center}
@media(max-width:640px){.spot{grid-template-columns:1fr}}
.spot img{width:100%;border-radius:14px;background:#0b1426}
.dill{display:flex;gap:1rem;align-items:center;background:#fff;border:1px solid var(--line);border-radius:18px;padding:1rem 1.15rem;box-shadow:var(--sh);margin:1.2rem 0}
.dill picture{flex:none;line-height:0}
.dill img{width:88px;height:88px;max-width:none;border-radius:50%;object-fit:cover;background:#0b1426}
.dill h2{margin:0 0 .35rem;font-size:1.35rem}
.dill p{margin:0}
@media(max-width:520px){.dill{align-items:flex-start}.dill img{width:72px;height:72px}}
/* reveal */
.rv{opacity:0;transform:translateY(16px);transition:opacity .6s,transform .6s cubic-bezier(.2,.8,.2,1)}.rv.in{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.rv{opacity:1;transform:none}}
.secs{grid-template-columns:repeat(auto-fill,minmax(200px,1fr))}.secs a{text-decoration:none;color:inherit}
.tbl table td a{font-weight:600}
.codes-best{display:flex;flex-wrap:wrap;gap:.5rem;margin:.6rem 0 1rem}.codes-best a{background:var(--navy);color:var(--neon);text-decoration:none;font-weight:800;padding:.5rem .8rem;border-radius:99px;font-size:.94rem}
.cbrand{margin-top:1.8rem}
/* /discount-codes is ~100,000px tall on phones (95 brand sections): let the browser skip layout/paint of brand sections until they scroll near. "auto" remembers each section's real height once seen. Side/bottom padding keeps card shadows from being clipped by paint containment; the h2 top margin moves onto the section (containment stops margin collapsing) so gaps stay 2.4rem. */
.cbrand{content-visibility:auto;contain-intrinsic-size:auto 700px;padding:0 16px 24px;margin:calc(2.4rem - 24px) -16px 0}.cbrand>h2{margin-top:0}
html.cvall .cbrand{content-visibility:visible}
.cbrand h2 a{color:inherit;text-decoration:none}.cbrand h2 a:hover{text-decoration:underline}
.crumbs{font-size:.9rem;margin:.4rem 0 1rem;color:#5b6475}.crumbs a{color:inherit}
.ctype{font-size:.8rem;text-transform:uppercase;letter-spacing:.04em}.ccard{display:flex;flex-direction:column;gap:.55rem}.ccard .cdisc{font-family:Anton,Impact,sans-serif;font-size:2rem;line-height:1;color:var(--navy);letter-spacing:.01em}
.ccard .ccond{color:var(--mut);font-size:.95rem;margin:0}.crow{display:flex;gap:.5rem;align-items:stretch}
.ccode{flex:1;min-width:0;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:1.35rem;font-weight:800;letter-spacing:0;background:var(--navy);color:var(--neon);border:2px dashed var(--neon);border-radius:12px;padding:.85rem .7rem;cursor:pointer;text-align:center;overflow-wrap:anywhere;min-height:56px}
.ccopy{min-width:88px;min-height:56px;font-size:1rem}.ccopy.ok{background:#fff;color:var(--navy);box-shadow:inset 0 0 0 2px var(--navy)}
.ccard .cshop{font-weight:800;color:var(--navy);font-size:1rem;padding:.35rem 0}.ccard .cmeta{font-size:.94rem;color:var(--mut)}.ccard .cmeta a{color:var(--mut)}
/* discount-codes email nudge (mobile-first) */
.nudge{background:#0b1630;border:2px solid #c6f432;border-radius:18px;padding:22px 18px;margin:18px 0 24px;color:#e6ecf5;font-size:16px;line-height:1.5}
.nudge h2{margin:0 0 8px;color:#fff;font-size:26px;line-height:1.15}.nudge h2::before{box-shadow:none}
.nudge p{margin:0 0 14px;font-size:17px;color:#e6ecf5}
.nudge form{display:flex;flex-direction:column;gap:10px;margin:0}.nudge form[hidden]{display:none}
.nudge .nudge-in{display:block;font-family:inherit;width:100%;max-width:none;min-width:0;box-sizing:border-box;min-height:56px;padding:14px 16px;font-size:18px;border-radius:12px;border:2px solid #16264a;background:#fff;color:#0b1630}
.nudge .nudge-in:focus{outline:3px solid #c6f432;outline-offset:2px}
.nudge .nudge-btn{justify-content:center;font-family:inherit;min-height:56px;padding:14px 20px;font-size:19px;font-weight:800;background:#c6f432;color:#0b1630;border-radius:12px;box-shadow:none}
.nudge .nudge-btn:disabled{opacity:.7;cursor:wait}
.nudge .nudge-msg{margin:10px 0 0;font-size:16px;font-weight:700;min-height:0}.nudge .nudge-msg:empty{display:none}
.nudge .nudge-msg.ok{color:#c6f432}.nudge .nudge-msg.err{color:#ffb4a8}
.nudge .nudge-note{margin:10px 0 0;font-size:15px;color:#b8c4dc}.nudge .nudge-note a{color:#c6f432}
.nudge .sr{position:absolute;width:1px;height:1px;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media (min-width:560px){.nudge{padding:22px 24px}.nudge form{flex-direction:row}.nudge .nudge-in{flex:1}.nudge .nudge-btn{flex:none}}
.codewarn{background:#fff8e6;border:1px solid #f3d27a;border-radius:12px;padding:.8rem 1rem;color:#5a4300;font-size:.95rem}
.b-unconf{background:#ffe1d3;color:#b23d0c;border:1px solid #ff7a45}.b-conf{background:#e6f9c2;color:#3b5a00}
.buzzcard .srcs{font-size:.94rem;margin:.5rem 0 0}.buzzcard .srcs a{margin-right:.6rem}
.buzzcard .watch{margin:.4rem 0 0;font-weight:700}.buzzx{margin:.6rem 0}.buzzx .twitter-tweet{margin:.5rem 0!important}

.pt-grid{display:grid;gap:1rem;grid-template-columns:1fr}@media(min-width:720px){.pt-grid{grid-template-columns:1fr 1fr}}
.ptcard{background:var(--card);border-radius:var(--r);box-shadow:var(--sh);padding:1.15rem;border-left:8px solid var(--neon);display:flex;flex-direction:column;gap:.5rem}
.ptcard h3{font-size:1.3rem;margin:0;line-height:1.2}.ptcard .ptbrand{font-weight:800;color:var(--mut);font-size:1rem;text-transform:uppercase}
.ptcard .ptprice{display:flex;align-items:baseline;gap:.7rem;flex-wrap:wrap}.ptcard .ptnow{font-family:Anton,Impact,sans-serif;font-size:2.3rem;color:var(--navy);line-height:1}
.ptcard .ptlist{font-size:1.1rem;color:var(--mut);text-decoration:line-through}.ptcard .ptoff{background:var(--neon);color:var(--navy);font-weight:900;font-size:1.1rem;padding:.25rem .6rem;border-radius:8px}
.ptcard .ptoff.zero{background:#eef2f8;color:var(--navy3)}.ptcard .ptstamp{font-size:1rem;font-weight:700;color:var(--navy3)}
.ptcard .btn{justify-content:center;min-height:52px;font-size:1.1rem}.receipts{background:var(--navy);color:#fff;border-radius:var(--r);padding:1.2rem;margin:1.6rem 0;font-size:1.1rem}.receipts h2{color:#fff}.receipts a{color:var(--neon);font-weight:800}
.sci-grid{display:grid;gap:1.4rem;grid-template-columns:1fr}@media(min-width:720px){.sci-grid{grid-template-columns:1fr 1fr}}
.scicard{background:var(--navy);color:#fff;border-radius:var(--r);padding:1rem;box-shadow:var(--sh2)}.scicard video{width:100%;border-radius:12px;background:#000;display:block;max-height:80vh}
.scicard h3{color:var(--neon);font-size:1.5rem;margin:.8rem 0 .3rem}.scicard p{font-size:1.1rem;margin:0;color:#dfe6f3}

/* own affiliate code callout (own_codes.py) */
.owncode{background:#f4ffd6;border:3px solid var(--navy);border-left:10px solid var(--neon);border-radius:16px;padding:14px 16px;margin:12px 0;display:flex;flex-direction:column;gap:.5rem;color:var(--navy)}.owncode .owntag{display:inline-block;align-self:flex-start;background:var(--navy);color:var(--neon);font-weight:900;font-size:.8rem;letter-spacing:.04em;text-transform:uppercase;padding:3px 10px;border-radius:999px;margin:0}.owncode .ownhead{font-size:1.25rem;font-weight:800;margin:0;line-height:1.25}.owncode .cshop{font-weight:800;color:var(--navy)}.owncode .ownhow{font-size:1.05rem;margin:0}.owncode .owndet{align-self:stretch;text-align:center;min-height:48px;display:flex;align-items:center;justify-content:center;font-size:1.05rem;line-height:1.25;padding:.7rem 1rem}.owncode .ccode{white-space:nowrap;font-size:clamp(1.25rem,5.2vw,1.5rem);padding-left:.6rem;padding-right:.6rem;flex:1 0 auto}.owncode .crow{flex-wrap:wrap}.owncode .ccopy{flex:1 0 auto;min-height:48px}.owncode .ownnote{font-size:1.05rem;margin:0;background:#fff3c4;border-radius:10px;padding:8px 10px}.owncode .owndisc{font-size:.92rem;color:#3d4a63;margin:0}.owncode .owndisc a{color:inherit}
"""
import gift_pages; CSS += gift_pages.CSS  # .holi holiday callout
import volair_page; CSS += volair_page.CSS  # dedicated /discount-codes/volair page
import save_gear; CSS += save_gear.CSS
import bf_card; CSS += bf_card.CSS  # Black Friday entry card (homepage + /deals, through Dec 1 CT)
import worlds_card; CSS += worlds_card.CSS  # homepage PPA Worlds main-draw card (Nov 3-8 CT)  # "Save on gear" CTA row (Buzz, news, guides, events, articles)
CSS += """
.evwk{background:#0b1426;border-bottom:2px solid #c6f432;color:#fff;contain:layout}
.evwk[hidden]{display:none}
.evwk-in{max-width:1100px;margin:0 auto;padding:8px 12px;display:grid;gap:6px}
.evwk-h{margin:0;font:700 13px/18px Inter,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#c6f432;height:18px}
.evwk-evs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}
.evwk-evs.n2{grid-template-columns:repeat(2,minmax(0,1fr))}.evwk-evs.n1{grid-template-columns:1fr}
.evwk-ev{display:flex;flex-direction:column;justify-content:center;height:52px;min-width:0;padding:0 8px;border:1px solid #c6f432;border-radius:10px;color:#fff;text-decoration:none;background:#13213d}
.evwk-ev b{font:700 15px/20px Inter,system-ui,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.evwk-ev span{font:600 14px/18px Inter,system-ui,sans-serif;color:#c6f432;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.evwk-code>span{overflow:hidden;text-overflow:ellipsis}
.evwk-code{display:flex;align-items:center;justify-content:center;height:44px;padding:0 10px;border-radius:10px;background:#c6f432;color:#0b1426;font:700 16px/20px Inter,system-ui,sans-serif;text-decoration:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.evwk-watch[hidden]{display:none}
.evwk-watch{grid-column:1/-1;display:block;height:20px;color:#c6f432;font:700 14px/20px Inter,system-ui,sans-serif;text-decoration:underline;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.evwk-ev:focus-visible,.evwk-code:focus-visible,.evwk-watch:focus-visible{outline:3px solid #fff;outline-offset:2px}
@media(min-width:760px){.evwk-in{grid-template-columns:auto 1fr auto;align-items:center;gap:12px}.evwk-ev{flex-direction:row;gap:8px;align-items:center;justify-content:flex-start;height:44px}}
"""

# Mobile perf pass (2026-10-31): metric-matched local fallbacks (widths measured vs Arial/Arimo; caps text for the display faces) so the Google-font swap doesn't shift text (CLS),
# thumb-size tap targets and no sub-16px labels on phones. Sizes only grow; no copy changes.
CSS += """
@font-face{font-family:"Inter Fallback";font-weight:100 550;src:local("Arial"),local("ArialMT"),local("Helvetica"),local("Arimo"),local("Roboto");size-adjust:107.26%;ascent-override:90.32%;descent-override:22.49%;line-gap-override:0%}
@font-face{font-family:"Inter Fallback";font-weight:551 900;src:local("Arial Bold"),local("Arial-BoldMT"),local("Helvetica Bold"),local("Arimo Bold"),local("Roboto Bold"),local("Arial");size-adjust:103.4%;ascent-override:93.7%;descent-override:23.3%;line-gap-override:0%}
@font-face{font-family:"Oswald Fallback";font-weight:100 900;src:local("Arial Bold"),local("Arial-BoldMT"),local("Helvetica Bold"),local("Arimo Bold"),local("Roboto Bold"),local("Arial");size-adjust:79.53%;ascent-override:150%;descent-override:36.34%;line-gap-override:0%}
@font-face{font-family:"Bebas Neue Fallback";font-weight:100 900;src:local("Arial Bold"),local("Arial-BoldMT"),local("Helvetica Bold"),local("Arimo Bold"),local("Roboto Bold"),local("Arial");size-adjust:57.29%;ascent-override:157.09%;descent-override:52.36%;line-gap-override:0%}
@font-face{font-family:"Anton Fallback";font-weight:100 900;src:local("Arial Bold"),local("Arial-BoldMT"),local("Helvetica Bold"),local("Arimo Bold"),local("Roboto Bold"),local("Arial");size-adjust:69.8%;ascent-override:168.52%;descent-override:47.15%;line-gap-override:0%}
.spot img{height:auto}
@media(max-width:720px){
.meta,.tag,.badge,.seemore,.pagehead .meta,.ccard .cmeta{font-size:1rem}
.seemore,.topwrap .seemore{display:inline-flex;align-items:center;justify-content:center;min-height:44px;min-width:44px}
.ccard .cshop,.owncode .cshop{display:inline-flex;align-items:center;min-height:44px}
.owncode .owntag{font-size:1rem}.owncode .owndisc{font-size:1rem}
.evwk-h{font-size:16px;line-height:20px;height:20px}
.faq summary{display:flex;align-items:center;min-height:44px}
.twitter-tweet>a{display:inline-flex;align-items:center;min-height:44px}
.card h3 a,.top5 .bd h3 a,.card div.meta a{display:inline-block;padding:12px 0;margin:-12px 0}  /* 44px+ hit area, same layout */
}
/* <=360px phones: the header row (wordmark + menu + Join free) is ~375px wide; drop the small header mascot so Join free stays on screen. Text keeps its size. */
@media(max-width:360px){.bar>.logo picture,.bar>.logo img{display:none}.bar>.logo{min-height:44px;align-items:center}.bar{padding-left:6px;padding-right:6px}}
"""
# Mobile UX (2026-12-09): 4+ column data tables marked .tbl.stk (first: the 14mm vs 16mm same-model table, 5 columns, 462px wide)
# were cut off on 375px phones, hiding the swing weight columns behind a sideways scroll. On phones each row becomes a small card:
# the paddle name on top, then one "label: value" line per column (labels from data-label). Header row is kept for screen readers
# but visually hidden. Text stays 16px; desktop is unchanged.
CSS += """
@media(max-width:720px){
.tbl.stk table,.tbl.stk tbody,.tbl.stk tr{display:block;width:100%}
.tbl.stk thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.tbl.stk tbody tr{padding:.5rem .9rem .6rem;border-bottom:1px solid var(--line)}.tbl.stk tbody tr:last-child{border-bottom:0}
.tbl.stk tbody th{display:block;padding:0;border:0;font-size:1rem}.tbl.stk tbody th a{min-height:48px}
.tbl.stk tbody td{display:flex;justify-content:space-between;gap:1rem;padding:.35rem 0;border:0;font-size:1rem}
.tbl.stk tbody td::before{content:attr(data-label);color:var(--mut);font-weight:600}
}
"""
# Mobile UX (2026-12-14), phones only (<=720px):
# 1) The two Franklin WHIP spec tables (7 and 5 columns, 551px and 410px wide in a 338px box on a 375px phone) stack into
#    cards like the 14mm guide; .g2 lays each card out as two label/value columns so the cards stay short.
# 2) The 7-column maker-spec tables on the best-X paddle guides and the compare page (.pin, 620-740px wide) keep the paddle
#    name column pinned on the left while the specs scroll sideways. Stacking them would push the paddle cards (with the
#    store links) 2-4x further down, so these keep their table height.
CSS += """
@media(max-width:720px){
.tbl.stk.g2 tbody tr{display:grid;grid-template-columns:1fr 1fr;column-gap:14px}
.tbl.stk.g2 tbody th{grid-column:1/-1}
.tbl.stk.g2 tbody td{display:block;padding:.2rem 0;line-height:1.3;overflow-wrap:anywhere}.tbl.stk.g2 tbody td::before{display:block}
.tbl.pin tbody th,.tbl.pin thead th:first-child{position:sticky;left:0;z-index:1;min-width:9rem;max-width:44vw;box-shadow:1px 0 0 var(--line)}
.tbl.pin tbody th{background:#fff}
}
"""
# Mobile UX (2026-12-17), phones only (<=560px): the 3-column "side by side" spec table on the 72 paddle vs pages (.tbl.vs)
# was 22-97px wider than its box on 19-21 pages at 360-390px (the UNAVAILABLE tag, "✓ edge" badge and long words like
# "Polypropylene" set the column widths), so the second paddle's values were cut off behind a sideways scroll.
# On phones each row is now the spec name on its own line, then the two paddles' values side by side (50/50).
# Paddle-name header row stays on top; text stays 16px; links keep 48px tap height; desktop unchanged.
CSS += """
@media(max-width:560px){
.tbl.vs table,.tbl.vs tbody{display:block;width:100%}
.tbl.vs tr{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.tbl.vs tr>:first-child{grid-column:1/-1;width:auto;padding:.55rem .9rem .1rem;border-bottom:0}
.tbl.vs tr:first-child>:first-child:empty{display:none}
.tbl.vs tr>:not(:first-child){padding:.35rem .9rem .7rem}
.tbl.vs tr:first-child>*{padding:.75rem .9rem}
.tbl.vs tr>:first-child:not(:empty){background:#f4f6fa;color:var(--navy3);font-weight:700}
.tbl.vs td.win::after{display:inline-block;white-space:nowrap}
}
"""
# Mobile UX (2026-12-23), phones only (<=720px): the caption above each sideways-scrolling maker-spec table (.tbl.pin, on the
# best-X paddle lists, the new /best-pickleball-paddles hub and /compare) is as wide as the whole table (630-760px) and centered,
# so on 320-390px phones it read "Side-by-side maker st" / "Side-by-side maker specs. Not a p" with the rest cut off.
# The caption is now pinned to the left edge of the visible box, limited to the box width (container units) and left-aligned,
# so the full caption shows and wraps, and stays in view while the specs scroll sideways. Desktop unchanged.
CSS += """
@media(max-width:720px){
.tbl.pin{container-type:inline-size}
.tbl.pin caption{position:sticky;left:0;width:100cqi;box-sizing:border-box;text-align:left;padding:.45rem .9rem;white-space:normal}
}
"""
# Mobile UX (2026-12-30), phones only (<=720px): the /paddles database table was 810px wide in a 338px box at 375px,
# hiding every price and store link behind a sideways scroll. Each paddle is now a card: name, price and store link first,
# then the specs. Text stays at least 16px and links at least 48px tall; desktop is unchanged.
CSS += """
@media(max-width:720px){
.pdb,.pdb tbody{display:block;width:100%}
.pdb tr{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:.35rem .75rem;padding:.55rem .8rem .7rem;border-bottom:1px solid var(--line)}
.pdb tr:first-child{position:absolute;width:1px;height:1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
.pdb tr:last-child{border-bottom:0}
.pdb td{display:block;min-width:0;padding:0;border:0;font-size:16px;line-height:1.35;overflow-wrap:break-word}
.pdb td:first-child{grid-column:1/-1;order:0}
.pdb td:nth-child(5){grid-column:1;order:1;align-self:center}
.pdb td:nth-child(6){grid-column:2;order:2}
.pdb td:nth-child(2){grid-column:1/-1;order:3;margin-top:.2rem}
.pdb td:nth-child(3),.pdb td:nth-child(4){order:4}
.pdb td:nth-child(4){border-left:1px solid var(--line);padding-left:.75rem}
.pdb td[data-label]::before{content:attr(data-label) ": ";color:var(--mut);font-weight:600}
main .pdb td:first-child>a{display:inline-flex;flex-wrap:wrap;vertical-align:middle;max-width:100%;min-height:48px;min-width:48px;font-size:18px;line-height:1.3;color:var(--navy);font-weight:700;padding:.2rem 0;gap:0 .3em}
main .pdb td:first-child>a br{display:none}
.pdb td:first-child .tag{margin:.15rem .15rem .15rem 0}
.pdb td:nth-child(5)::before{display:block}
.pdb td:nth-child(5)>b{font-size:20px;font-weight:800;color:var(--navy)}
.pdb td:nth-child(6){align-self:stretch;display:grid;align-content:center;gap:.4rem}
.pdb td:nth-child(6)::before{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
main .pdb td:nth-child(6)>a{display:flex;align-items:center;justify-content:center;text-align:center;min-height:48px;min-width:48px;padding:.35rem .4rem;border-radius:10px;background:var(--navy);color:var(--neon);font-weight:700;text-decoration:none}
}
"""
# Mobile UX pass (2026-11-04): phone-only (<=720px). Event-week strip text was 14-15px and cut off with "..." on 320-390px phones
# (incl. the Volair code discount at 320px); now 16px and wraps instead. Thumb-size (44px) hit areas for the brand-page Shop link,
# code chips, breadcrumbs and Buzz "watch" links. Sizes only grow; no copy, price or link changes.
CSS += """
@media(max-width:720px){
.evwk-ev{height:auto;min-height:52px;padding:6px 8px}
.evwk-ev b,.evwk-ev span{font-size:16px;line-height:20px;white-space:normal;overflow:visible;text-overflow:clip;overflow-wrap:anywhere}
.evwk-code{height:auto;min-height:44px;padding:6px 10px;white-space:normal;text-align:center}
.evwk-watch{display:flex;align-items:center;height:auto;min-height:44px;font-size:16px;line-height:22px;white-space:normal}
.cshop{display:inline-flex;align-items:center;min-height:44px}
.codes-best a{display:inline-flex;align-items:center;min-height:44px;font-size:1rem}
.crumbs{font-size:1rem}.crumbs a{display:inline-block;padding:12px 0;margin:-12px 0}
.buzzcard .watch a{display:inline-block;padding:12px 0;margin:-12px 0}
}
"""
# Readability pass (2026-11-10): three text colors that were hard or impossible to read, worst on phones in daylight.
# - "Sale" badge: white on orange was 2.6:1 contrast; navy on the same orange is 6.9:1 (badge color unchanged).
# - Light-page ghost buttons (Volair code page "All discount codes", Volair vs guide "Pro 1 full specs") were white on
#   light gray (1.1:1, effectively invisible); now navy text + navy outline (16.6:1). Ghost buttons on dark heroes untouched.
# - (selector fix above) the first paddle-name link in body rows of best-* tables was neon on white (1.3:1) because the
#   header-only rule also matched row headers; it now only applies to navy header cells.
CSS += """
.b-sale{color:var(--navy)}
.vnext .btn.ghost,main p>.btn.ghost{color:var(--navy);box-shadow:inset 0 0 0 2px var(--navy)}
.vnext .btn.ghost:hover,main p>.btn.ghost:hover{background:var(--navy);color:#fff;box-shadow:inset 0 0 0 2px var(--navy)}
"""
# Tap-target pass (2026-11-11): phone-only (<=720px). On the discount-code hub and per-brand code pages, the per-card
# "Source:" link, the "<Brand> codes" section headings, disclosure links, "top of this page"/"All <Brand> codes" links and
# the link lists (no-code brands, brand paddles/comparisons, More ways to save) were plain inline text links ~20-30px tall.
# Each is now a 44px+ tall hit area with bold navy text (no neon on white). Layout and copy unchanged.
CSS += """
@media(max-width:720px){
.ccard .cmeta a{display:inline-flex;align-items:center;min-height:44px;padding:0 2px;font-weight:800;color:var(--navy);text-decoration:underline;text-underline-offset:3px}
.cbrand h2 a{display:inline-flex;align-items:center;min-height:44px;text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:5px}
.cbrand .meta a,#own-codes .meta a,.disc a,.owncode .owndisc a{display:inline-flex;align-items:center;min-height:44px;font-weight:800;color:var(--navy)}
.tapl a{display:inline-flex;align-items:center;min-height:44px;font-weight:700;color:var(--navy)}
.cshop{font-weight:800;color:var(--navy)}
}
"""
# Nov 18 mobile UX: link-only lists (guide "Keep going", Buzz story Sources / More from Buzz,
# compare-page lists, gift-guide picks) and links inside data tables were ~20px-tall tap targets
# on phones. Phone widths only: each list link becomes its own 44px+ row with a thin divider,
# and table links get a 44px hit area. Home Top-5 "-65%" badges go 14px -> 16px. Colors and copy unchanged.
CSS += """
@media(max-width:720px){
ul.ll{list-style:none;padding-left:0;margin-left:0}
ul.ll li{margin:0;border-bottom:1px solid var(--line)}
ul.ll li:last-child{border-bottom:0}
ul.ll a{display:flex;align-items:center;min-height:44px;padding:.3rem 0;font-weight:600}
ul.ll li>.meta{display:block;margin:-.25rem 0 .45rem}
.ll1 a,article p.watch a{display:inline-flex;align-items:center;min-height:44px;font-weight:700}
main table td a,main table th a{display:inline-flex;align-items:center;min-height:44px}
.top5 .off{font-size:16px}
}
"""
# Nov 26 mobile tap targets: the last ~20px-tall stand-alone links (paddle pages' "Compare paddles",
# article "More pickleball news", creator spotlight links) now use .ll1 (44px row on phones);
# the creator page social buttons get a 44px minimum height on phones too.
CSS += """
@media(max-width:720px){
.socials .btn.sm{display:inline-flex;align-items:center;min-height:44px}
}
"""
# Dec 1 mobile tap targets: the last ~20px-tall list links on phones. /podcasts episode lists, the /tournaments
# amateur directories and guide "Sources" lists now use the ul.ll 44px rows; the Volair list on
# /guides/best-paddles-under-100 gets 44px paddle-name links and its "Shop at Volair" link becomes its own 44px row;
# the signup "Notify me" button (43.6px) gets a 44px minimum. Phone widths only; desktop, copy and links unchanged.
CSS += """
@media(max-width:720px){
ul.vol b>a{display:inline-block;padding:12px 0;margin:-12px 0}
ul.vol li>a[rel~=sponsored]{display:flex;align-items:center;min-height:44px;font-weight:700}
#signup .btn{min-height:44px}
}
"""
# Nov 23 mobile readability (Black Friday week): on phones a lot of the small print was still 15px (0.94rem):
# price/spec tables on /price-index, the Black Friday deals table, code-card conditions, disclosures, card
# brand/credit lines, tags, buttons. Phone widths only (<=720px), it all becomes 16px (desktop unchanged).
# Also: home "Official event page"/"Tickets" links in event cards get a 44px tap area, and two gray texts that
# were under 4.5:1 contrast get darker (home Top-5 struck "was" price 4.3:1 -> 7.3:1, "Unavailable" tag 3.9:1 -> 6.3:1).
CSS += """
.top5 .px s{color:var(--mut)}.b-out{color:#555}
@media(max-width:720px){
table,caption,.meta,.note,.disc,.codewarn,.ccard .ccond,.ccard .cmeta,.pcard .brand,.pcard .pp s,.credit,.chan,.tag,.badge,.eyebrow,.btn,.btn.sm,.seemore,.date small,.top5 .fr,.top5 .rk,.nudge .nudge-note,.buzzcard .srcs,.stats span,.hstrip p{font-size:16px}
.tcard p a{display:inline-flex;align-items:center;min-height:44px}
}
"""
# Dec 10 mobile tap targets 44px -> 48px: every phone tap target the earlier passes sized to 44px (header menu + Join free,
# top tabs, footer links, code-page links and Shop buttons, FAQ questions, link-list rows, table links, See-all links, event
# links, holiday callout, Volair page, signup, event 'Next up' links) is now at least 48px tall on phones (Android/Material's 48dp guidance).
# Padding-based hit areas on card titles, breadcrumbs and Buzz watch links grow 12px -> 14px with matching negative margin,
# so text layout doesn't move. The header row is also made to fit (see Header fit below).
# Phone widths only (<=720px); desktop, copy, links and the event-week strip are unchanged.
CSS += """
@media(max-width:720px){
footer a:not(.logo),.btn.sm.join,.tabs a,.top5 .go,.seemore,.topwrap .seemore,.cshop,.ccard .cshop,.owncode .cshop,.faq summary,.twitter-tweet>a,
.codes-best a,.ccard .cmeta a,.cbrand h2 a,.cbrand .meta a,#own-codes .meta a,.disc a,.owncode .owndisc a,.tapl a,ul.ll a,.ll1 a,article p.watch a,
main table td a,main table th a,.socials .btn.sm,ul.vol li>a[rel~=sponsored],#signup .btn,#signup input[type=email],.tcard p a,main p.watch a,.holi .holia,.vrow h3 a,.vrow .vlinks a{min-height:48px}
main p.watch a{display:inline-flex;align-items:center}
.seemore,.topwrap .seemore{min-width:48px}
.burger{width:48px;height:48px}
.card h3 a,.top5 .bd h3 a,.card div.meta a,.crumbs a,.buzzcard .watch a,ul.vol b>a{padding:14px 0;margin:-14px 0}
}
@media(max-width:360px){.bar>.logo{min-height:48px}}
/* Header fit: on 361-405px phones (375px and 390-393px iPhones) the header row was ~398px wide, so the neon "Join free"
   button ran off the right edge ("Join fre" at 375px); on 320-340px phones it ran over by up to 15px. Header wordmark goes 26px -> 22px
   and the header mascot 52px -> 40px on these widths only, so the whole button shows. Footer logo unchanged. */
@media(max-width:405px){.bar>.logo img{width:40px;height:40px}.bar>.logo b{font-size:22px}}
"""
# Mobile UX (2026-12-31), phones only (<=600px): the nine-column /price-index table was 871px wide in a 338px box at 375px,
# hiding most prices and every maker link behind a sideways scroll. Each paddle is now a card; desktop and tablets are unchanged.
CSS += """
@media(max-width:600px){
.pidx,.pidx tbody{display:block;width:100%;box-sizing:border-box}
.pidx tr{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:.6rem .75rem;padding:0 .8rem .85rem;border-bottom:6px solid var(--bg);background:#fff;box-sizing:border-box}
.pidx tr:first-child{position:absolute;width:1px;height:1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
.pidx tr:last-child{border-bottom:0}
.pidx td{display:block;min-width:0;padding:0;border:0;font-size:16px;line-height:1.35;font-weight:700;color:var(--navy);overflow-wrap:break-word}
.pidx td[data-label]::before{display:block;content:attr(data-label);color:var(--mut);font-size:16px;font-weight:600}
.pidx td:first-child{grid-column:1/-1;order:0;margin:0 -.8rem;padding:.25rem .8rem;background:var(--navy);color:var(--neon);border-bottom:3px solid var(--neon);font-size:18px;font-weight:700}
main .pidx td:first-child>a{display:flex;align-items:center;width:100%;min-height:48px;min-width:48px;font-size:18px;line-height:1.3;color:var(--neon);font-weight:700;padding:.2rem 0;text-decoration:none}
.pidx td:nth-child(3){order:1;align-self:center;font-size:22px;font-weight:800}
.pidx td:nth-child(9){order:2;align-self:center}
.pidx td:nth-child(9):has(a)::before{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
main .pidx td:nth-child(9)>a{display:flex;align-items:center;justify-content:center;text-align:center;box-sizing:border-box;width:100%;min-height:48px;min-width:48px;padding:.35rem .4rem;border-radius:10px;background:var(--navy);color:var(--neon);font-size:16px;font-weight:700;text-decoration:none}
.pidx td:nth-child(4),.pidx td:nth-child(5),.pidx td:nth-child(6),.pidx td:nth-child(2),.pidx td:nth-child(7),.pidx td:nth-child(8){order:3}
}
"""
_FB = {"Inter": "Inter Fallback", "Oswald": "Oswald Fallback", '"Bebas Neue"': "Bebas Neue Fallback", "Anton": "Anton Fallback"}
def _with_fallbacks(css):
    # insert the metric-matched fallback right after each web font in every font/font-family stack
    for fam, fb in _FB.items():
        css = re.sub(r'(font(?:-family)?:[^;{}]*?(?<![\w"-])' + re.escape(fam) + r')(?=\s*,)', lambda m: m.group(1) + f',"{fb}"', css)
    return css
def _h3_twins(css):
    """Card titles promoted from h3 to <h2 class="h3"> (see promote_h3) must look exactly like before:
    every rule that targets h3 also targets h2:where(.h3), which has exactly the h3 specificity, so the cascade is unchanged;
    then h2.h3 switches off the global h2 extras (flex row, neon bar, scroll margin) that no h3 rule sets."""
    tok = re.compile(r'(?<![\w.#-])h3(?![\w-])')
    def sel(m):
        s = m.group(1)
        if s.lstrip().startswith("@") or not tok.search(s): return m.group(0)
        parts = s.split(",")
        return ",".join(parts + [tok.sub("h2:where(.h3)", x) for x in parts if tok.search(x)]) + "{"
    css = re.sub(r'([^{}]+)\{', sel, css)
    return css + "\nh2.h3{display:block;gap:normal;scroll-margin-top:0}h2.h3::before{content:none;display:none}\n"
CSS = _h3_twins(CSS)
CSS = _with_fallbacks(CSS)
CSS = FONT_CSS + CSS  # self-hosted @font-face rules (see FONT_DIR above)
# Content hash for the stylesheet URL (style.css?v=...). The Worker caches versioned style.css for a year,
# so a CSS change gets a new URL and browsers never keep stale styles.
CSS_V = hashlib.sha256(CSS.encode("utf-8")).hexdigest()[:10]
# Buzz: load X's embed script only when the first embed nears the viewport (or on first interaction), not at page load (TBT).
XLAZY = ("<script>(function(){var d=0;function go(){if(d)return;d=1;var s=document.createElement('script');"
         "s.src='https://platform.twitter.com/widgets.js';s.async=true;s.charset='utf-8';document.body.appendChild(s)}"
         "var t=document.querySelector('.twitter-tweet');if(!t)return;if('IntersectionObserver'in window){var o=new IntersectionObserver(function(es){"
         "es.forEach(function(x){if(x.isIntersecting){o.disconnect();go()}})},{rootMargin:'800px 0px'});o.observe(t)}else go();"
         "['scroll','touchstart','keydown'].forEach(function(ev){addEventListener(ev,go,{once:true,passive:true})})})()</script>")

# Always-visible primary tabs (mobile-first). Codes uses the clean /discount-codes URL.
TABS = [("buzz.html","Buzz"),("deals.html","Deals"),("/discount-codes","Codes"),("paddles.html","Paddles"),("guides.html","Guides"),("news.html","News")]
TAB_ON = {"/discount-codes": ("discount-codes.html",), "guides.html": ("guides.html", "guides/"), "paddles.html": ("paddles.html", "paddle-")}
# Extra /links buttons added by later features: dicts with cls, icon, title, sub, href and optional "at" (position).
LINKS_EXTRA = [dict(at=1, cls="", icon="🎯", title="Find your paddle", sub="3-question paddle quiz", href="/paddle-quiz")]
# Dec 3, 2026: social visitors land on /links, which had codes, deals and the tracker but no button for the price index.
# The count is the paddles with a current maker price in data/price_history.json (the same records /price-index lists).
def _price_index_count():
    try: rows = json.loads((pathlib.Path(__file__).parent / "data" / "price_history.json").read_text()).get("paddles", {})
    except (OSError, ValueError): return 0
    return sum(1 for r in rows.values() if isinstance(r.get("current"), (int, float)))
_PI_N = _price_index_count()
LINKS_EXTRA.append(dict(cls="", icon="📊", title="Paddle price index", sub=f"Maker prices for {_PI_N} paddles" if _PI_N else "Every maker price we record", href="/price-index"))
# Central outbound map for /go/<slug>. build() fills it; write_go_map() saves src/go-links.json for the Worker.
GO = {}
GO_FILE = pathlib.Path(__file__).parent / "src" / "go-links.json"
def go_slug(url):
    for s, v in GO.items():
        if v["url"] == url: return s
    u = urllib.parse.urlparse(url)
    host = u.netloc.replace("www.", "").split(".")[0]
    last = [x for x in u.path.split("/") if x][-1:] or ["home"]
    base = re.sub(r"[^a-z0-9]+", "-", f"{host}-{last[0]}".lower()).strip("-")[:60].strip("-")
    s, i = base, 2
    while s in GO: s, i = f"{base}-{i}", i + 1
    GO[s] = {"url": url}
    return s
GO_A = re.compile(r'<a ([^>]*?)href="(https?://[^"]+)"([^>]*)>')
def golinks(doc):
    """Route outbound deal and shop links (rel=sponsored, or the Shop-brand links on codes) through /go/<slug>."""
    def sub(m):
        attrs = m.group(1) + m.group(3)
        if 'rel="sponsored' not in attrs and 'class="cshop"' not in attrs: return m.group(0)
        url = html.unescape(m.group(2))
        if "dropthepickle.com" in url: return m.group(0)
        return f'<a {m.group(1)}href="/go/{go_slug(url)}"{m.group(3)}>'
    return GO_A.sub(sub, doc)
# Deep-link templates may only point at these affiliate networks (keep in sync with AFF_HOSTS in src/worker.js).
AFF_HOSTS = ("awin1.com", "avantlink.com", "shareasale.com")
AFF_QS = re.compile(r"^[A-Za-z0-9_.~%+=&-]{1,200}$")
def aff_value_ok(prm):
    """True for a plain query string (ref=abc) or an https deep-link template on a known network containing {url}."""
    if prm.startswith("https://"):
        if prm.count("{url}") != 1: return False
        h = urllib.parse.urlparse(prm.replace("{url}", "x")).hostname or ""
        return any(h == d or h.endswith("." + d) for d in AFF_HOSTS)
    return bool(AFF_QS.match(prm.lstrip("?&")))
_AFF_WARNED = set()
def aff_param(url):
    """Approved brand affiliate query string from config BRAND_AFFILIATE_PARAMS, matched on the destination host (www. and subdomains allowed)."""
    host = (urllib.parse.urlparse(url).hostname or "").lower().removeprefix("www.")
    for dom, prm in (C.get("BRAND_AFFILIATE_PARAMS") or {}).items():
        prm = (prm or "").strip()
        if prm and (host == dom or host.endswith("." + dom)):
            if not aff_value_ok(prm):
                if dom not in _AFF_WARNED: _AFF_WARNED.add(dom); print(f"WARNING: ignoring BRAND_AFFILIATE_PARAMS[{dom!r}]: not a plain query string or a known-network https template with {{url}}")
                return ""
            return prm if prm.startswith("https://") else prm.lstrip("?&")
    return ""
# Hand-set per-slug tags already in src/go-links.json, keyed by destination URL, so disclosures/rel see them too.
try: HAND_TAGS = {v["url"]: v.get("affiliate_tag", "") for v in json.loads(GO_FILE.read_text()).get("links", {}).values() if v.get("affiliate_tag")}
except Exception: HAND_TAGS = {}
def is_tagged(url):
    """True when the /go/ redirect for this URL will carry an affiliate tag (config param or hand-set go-links tag)."""
    return bool(aff_param(url) or HAND_TAGS.get(url))
def write_go_map():
    old = {}
    if GO_FILE.exists():
        try: old = json.loads(GO_FILE.read_text()).get("links", {})
        except Exception: old = {}
    # config.json BRAND_AFFILIATE_PARAMS (approved programs) wins, so changing or clearing an ID there takes effect on
    # the next build; otherwise keep any per-slug affiliate_tag set by hand in go-links.json.
    def tag(s, v):
        prm = aff_param(v["url"])
        if prm: return prm if prm not in v["url"] else ""  # guard: never append a param the URL already has
        return (old.get(s) or {}).get("affiliate_tag", "")
    links = {s: {"url": v["url"], "affiliate_tag": tag(s, v)} for s, v in sorted(GO.items())}
    GO_FILE.write_text(json.dumps({"_note": "slug -> destination. affiliate_tag is an optional query string (e.g. ref=dtp) the Worker appends. Leave empty until joined.", "links": links}, indent=1) + "\n")
def logo_html(rel):
    """Round Mic Drop avatar plus a live text wordmark. The wide logo image stays out of the header."""
    return (f'<picture><source srcset="{rel("avatar.avif")}" type="image/avif"><source srcset="{rel("avatar.webp")}" type="image/webp">'
            f'<img src="{rel("avatar.png")}" alt="Big Dill, the DropThePickle mascot" width="60" height="60"></picture>'
            f'<b>DropThe<span>Pickle</span></b>')
PADDLE_SVG = '''<svg viewBox="0 0 200 260" width="70%" aria-label="Paddle illustration"><defs><linearGradient id="pg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#18284a"/><stop offset="1" stop-color="#0b1426"/></linearGradient></defs><rect x="40" y="10" width="120" height="160" rx="52" fill="url(#pg)"/><rect x="48" y="18" width="104" height="144" rx="46" fill="none" stroke="#c6f432" stroke-width="3" opacity=".7"/><path d="M60 120 L140 60" stroke="#ff7a45" stroke-width="6" stroke-linecap="round" opacity=".85"/><rect x="88" y="168" width="24" height="80" rx="8" fill="#0b1426"/><rect x="88" y="190" width="24" height="6" fill="#c6f432"/><rect x="88" y="208" width="24" height="6" fill="#c6f432"/><circle cx="150" cy="40" r="16" fill="#c6f432"/></svg>'''
COURT = '''<svg class="court" viewBox="0 0 1200 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g fill="none" stroke="#c6f432" stroke-width="3"><rect x="120" y="70" width="960" height="460"/><line x1="600" y1="70" x2="600" y2="530"/><line x1="460" y1="70" x2="460" y2="530"/><line x1="740" y1="70" x2="740" y2="530"/><line x1="120" y1="300" x2="460" y2="300"/><line x1="740" y1="300" x2="1080" y2="300"/></g><g stroke="#fff" stroke-width="2" stroke-dasharray="6 10" opacity=".6"><line x1="600" y1="40" x2="600" y2="560"/></g></svg>'''
HEROART = '''<svg class="heroart" viewBox="0 0 400 400" aria-hidden="true"><defs><radialGradient id="ballg" cx=".35" cy=".3"><stop offset="0" stop-color="#eaff8a"/><stop offset=".6" stop-color="#c6f432"/><stop offset="1" stop-color="#8db511"/></radialGradient><linearGradient id="pad" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff9a6b"/><stop offset="1" stop-color="#ff5f2e"/></linearGradient></defs><g transform="rotate(-24 200 200)"><rect x="110" y="40" width="170" height="220" rx="76" fill="url(#pad)"/><rect x="122" y="52" width="146" height="196" rx="66" fill="none" stroke="#fff" stroke-width="3" opacity=".45"/><rect x="178" y="252" width="34" height="110" rx="12" fill="#0b1426"/><rect x="178" y="280" width="34" height="8" fill="#c6f432"/><rect x="178" y="304" width="34" height="8" fill="#c6f432"/></g><circle cx="300" cy="110" r="62" fill="url(#ballg)"/><g fill="#0b1426" opacity=".85"><circle cx="280" cy="85" r="7"/><circle cx="315" cy="78" r="6"/><circle cx="335" cy="110" r="7"/><circle cx="300" cy="112" r="7.5"/><circle cx="270" cy="120" r="6"/><circle cx="292" cy="145" r="6.5"/><circle cx="325" cy="140" r="5.5"/></g><g stroke="#c6f432" stroke-width="4" stroke-linecap="round" opacity=".5"><line x1="210" y1="150" x2="150" y2="170"/><line x1="220" y1="120" x2="170" y2="125"/></g></svg>'''

FOOTCOLS = [("Explore",[("tournaments.html","Tournaments"),("reviews.html","Paddle reviews"),("news.html","News"),("buzz.html","Buzz"),("podcasts.html","Podcasts"),("creators.html","Creators"),("creators/ryan-morneau.html","Ryan Morneau")]),
            ("Learn",[("guides/how-to-choose-a-paddle.html","Choose a paddle"),("guides/best-paddles-under-100.html","Under $100 guide"),("guides/pickleball-rules-for-beginners.html","Rules"),("guides/how-to-dink.html","How to dink"),("guides/paddle-weight-and-core.html","Weight and core"),("guides/pickleball-rules-cheat-sheet-2026.html","2027 rules cheat sheet"),("guides/how-to-read-dupr-ratings.html","DUPR ratings"),("guides/is-my-paddle-dead.html","Core crush signs"),("science.html","Big Dill Science")]),
            ("Gear",[("paddles.html","Paddle database"),("paddle-quiz.html","Paddle quiz"),("compare.html","Compare paddles"),("deals.html","Deals"),("guides/pickleball-gift-guide-2026.html","Gift guide 2026"),("deals/holiday-pickleball-deals-2026.html","Holiday deals"),("discount-codes.html","Discount codes"),("price-index.html","Price index"),("price-tracker.html","Price tracker"),("pro-paddles.html","Pro paddles"),("guides/best-paddles-under-100.html","Under $100")]),
            ("Company",[("about.html","About"),("disclosure.html","Affiliate disclosure"),("privacy.html","Privacy"),("community.html","Join the community")])]
# Last content-change date per page. A date is recorded only when `fresh` differs from the hash stored in data/page_dates.json.
_PREV, _NEXT, CATALOG = {}, {}, {}
def canon(fn): return urls.canon(C["BASE_URL"], fn)
clean_hrefs = lambda doc: urls.clean_hrefs(C["BASE_URL"], doc)
def fingerprint(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()
# Freshness payloads carry daily "last checked" stamps: "checked"/"verified" date fields, and dates written into text
# ("price check (2026-11-09)", "last checked Nov 09, 2026", the checked-date column in price tables). The daily refresh
# moves those even when nothing else on the page changes, so they are left out of the freshness hash. A field that is
# only a date (a story's date, an event's start/end) is kept, so a real date change still counts.
_DATE_RX = re.compile(r"\b(?:20\d\d-\d\d-\d\d(?:[T ][0-9:.+\-Z]*)?|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\.? \d{1,2}, 20\d\d)")
_STAMP_KEYS = {"checked", "verified", "last_checked"}
def _stable(o):
    if isinstance(o, dict):
        return {k: _stable(v) for k, v in o.items() if not (k in _STAMP_KEYS and isinstance(v, str) and _DATE_RX.fullmatch(v.strip()))}
    if isinstance(o, (list, tuple)): return [_stable(v) for v in o]
    if isinstance(o, str) and not _DATE_RX.fullmatch(o.strip()): return _DATE_RX.sub("<date>", o)
    return o
# Sitemap <lastmod> and the visible "Updated" stamp come from here, so they must move only when the page's own content
# changes. Payloads must leave out volatile values such as the daily "verified"/"last checked" stamp.
# FRESH_V marks the payload format. An entry written under an older format keeps its recorded date (the backfilled real
# content-change date, see scripts/backfill_lastmod.py) and only has its hash re-baselined, so a format change never
# makes every page look changed today. A brand-new page is dated the day it first appears.
FRESH_V = 3  # 3: daily check-date stamps left out of the hash (_stable)
_TODAY = datetime.date.today().isoformat()
def _fresh_date(fn, h):
    prev = _PREV.get(fn)
    if not prev: return _TODAY if _PREV else None   # new page: first published today (no store yet: unknown)
    if prev.get("v") != FRESH_V: return prev.get("updated")
    if prev.get("hash") == h: return prev.get("updated")
    return _TODAY
def note_fresh(fn, payload):
    """ISO date of this page's last real content change (None only when it is genuinely unknown)."""
    if payload is None: return None
    h = fingerprint(_stable(payload)); _NEXT[fn] = h
    return _fresh_date(fn, h)
def save_fresh():
    store = {}
    for fn, h in sorted(_NEXT.items()):
        store[fn] = {"hash": h, "updated": _fresh_date(fn, h), "v": FRESH_V}
    (ROOT / "data" / "page_dates.json").write_text(json.dumps(store, indent=1, sort_keys=True) + "\n")
def body_fresh(title, desc, body):
    """Default freshness payload for pages without a data payload: the visible text, minus scripts and markup."""
    t = re.sub(r"<(script|style)\b.*?</\1>", " ", body, flags=re.S)
    return {"title": title, "desc": desc, "text": re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()}
def publish_brand():
    """Copy Mic Drop files into dist. Header logo and favicons are the generated sizes; originals stay under /brand/."""
    brand = ROOT / "assets" / "brand"
    web = ROOT / "assets"
    (DIST / "brand").mkdir(parents=True, exist_ok=True)
    for p in brand.iterdir():
        if p.is_file(): shutil.copyfile(p, DIST / "brand" / p.name)
    for name in ("icon-512.png", "og-1200x630.png", "dtp-avatar.png"):
        shutil.copyfile(brand / name, DIST / name)
    for name in ("logo-full.png", "logo-full.webp", "avatar.png", "avatar.webp", "avatar.avif", "favicon.ico", "favicon-32.png", "apple-touch-icon.png"):
        shutil.copyfile(web / name, DIST / name)
    (DIST / "fonts").mkdir(parents=True, exist_ok=True)
    for name in [*FONT_V, "OFL.txt"]:
        shutil.copyfile(FONT_DIR / name, DIST / "fonts" / name)
def publish_media():
    """Public files under media/, including media/receipts/. Served at /media/<path>."""
    src = ROOT / "media"
    if not src.is_dir(): return
    dest = DIST / "media"
    for p in src.rglob("*"):
        if not p.is_file(): continue
        out = dest / p.relative_to(src)
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(p, out)
def crumbs_for(fn, title, url):
    base = C["BASE_URL"].rstrip("/") + "/"
    home = {"name": "Home", "url": base}
    if fn == "index.html": return [home]
    crumbs = [home]
    if fn.startswith("events/"): crumbs.append({"name": "Tournaments", "url": canon("tournaments.html")})
    elif fn.startswith("guides/"): crumbs.append({"name": "Guides", "url": canon("guides.html")})
    elif fn.startswith("deals/"): crumbs.append({"name": "Deals", "url": canon("deals.html")})
    elif fn.startswith("articles/"): crumbs.append({"name": "News", "url": canon("news.html")})
    elif fn.startswith("creators/"): crumbs.append({"name": "Creators", "url": canon("creators.html")})
    elif fn.startswith("paddle-") or fn == "price-index.html": crumbs.append({"name": "Paddles", "url": canon("paddles.html")})
    elif fn.startswith(("vs-", "best-")): crumbs.append({"name": "Compare", "url": canon("compare.html")})
    crumbs.append({"name": title, "url": url})
    return crumbs
def ld_graph(title, desc, url, crumbs, updated, extra):
    base = C["BASE_URL"].rstrip("/")
    org, site = base + "/#organization", base + "/#website"
    web = {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc,
           "isPartOf": {"@id": site}, "publisher": {"@id": org}, "breadcrumb": {"@id": url + "#breadcrumb"}, "inLanguage": "en"}
    if updated: web["dateModified"] = updated
    graph = [
        {"@type": "Organization", "@id": org, "name": C["SITE_NAME"], "url": base + "/", "email": C["CONTACT_EMAIL"],
         "alternateName": ["Drop the Pickle", "dropthepickle.com"],
         "description": "All things pickleball: daily pickleball news, verified paddle discount codes, dated maker price checks and beginner guides. Free for everyone.",
         "slogan": C["TAGLINE"],
         "areaServed": {"@type": "Country", "name": "United States"},
         "knowsAbout": ["Pickleball", "Pickleball paddles", "Pickleball rules", "Pickleball news", "Pickleball discount codes"],
         "sameAs": ["https://www.youtube.com/@dropthepickle", "https://www.tiktok.com/@dropthepickle", "https://www.instagram.com/dropthepickle/", "https://www.threads.com/@dropthepickle"],
         "logo": {"@type": "ImageObject", "url": base + "/brand/logo-full.png", "width": 2000, "height": 800}},
        {"@type": "WebSite", "@id": site, "name": C["SITE_NAME"], "alternateName": "dropthepickle.com", "url": base + "/",
         "description": C["TAGLINE"], "publisher": {"@id": org}, "inLanguage": "en"},
        web,
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": c["name"], "item": c["url"]} for i, c in enumerate(crumbs, 1)]},
    ]
    graph.extend(n for n in (extra or []) if n)
    return {"@context": "https://schema.org", "@graph": graph}
def emit_crawl_files():
    base = C["BASE_URL"].rstrip("/")
    save_fresh()
    pages = [CATALOG[fn] for fn in CATALOG if fn != "404.html" and not CATALOG[fn].get("noindex")]
    pages.sort(key=lambda p: (p["fn"] != "index.html", p["fn"]))
    # Per-template child sitemaps, with sitemap.xml as the index. Grouping is by
    # URL pattern / generator so GSC can show indexed vs submitted per template.
    # Hubs stay with their template (guides.html, discount-codes.html, buzz.html).
    # Remaining hubs, articles, best-of, events and similar go in sitemap-pages.xml.
    def sitemap_bucket(fn):
        if fn == "guides.html" or fn.startswith("guides/"):
            return "guides"
        if fn == "discount-codes.html" or fn.startswith("discount-codes/"):
            return "codes"
        if fn == "buzz.html" or fn.startswith("buzz/"):
            return "buzz"
        # Model pages are paddle-<brand>-.... Exclude /paddle-quiz (a tool, not a model page).
        if fn.startswith("paddle-") and "/" not in fn and fn != "paddle-quiz.html":
            return "paddles"
        if fn.startswith("vs-") and "/" not in fn:
            return "vs"
        return "pages"
    SITEMAP_ORDER = ("guides", "codes", "buzz", "paddles", "vs", "pages")
    buckets = {name: [] for name in SITEMAP_ORDER}
    for p in pages:
        buckets[sitemap_bucket(p["fn"])].append(p)
    def urlset_xml(items):
        urls = []
        for p in items:
            last = f"\n    <lastmod>{p['updated']}</lastmod>" if p.get("updated") else ""
            urls.append(f"  <url>\n    <loc>{html.escape(canon(p['fn']))}</loc>{last}\n  </url>")
        return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n"
    index_entries = []
    for name in SITEMAP_ORDER:
        items = buckets[name]
        if not items:
            continue
        child = f"sitemap-{name}.xml"
        (DIST / child).write_text(urlset_xml(items))
        lastmods = [p["updated"] for p in items if p.get("updated")]
        last = f"\n    <lastmod>{max(lastmods)}</lastmod>" if lastmods else ""
        index_entries.append(f"  <sitemap>\n    <loc>{html.escape(base + '/' + child)}</loc>{last}\n  </sitemap>")
    (DIST / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(index_entries) + "\n</sitemapindex>\n"
    )
    bots = ["*", "GPTBot", "ChatGPT-User", "OAI-SearchBot", "Google-Extended", "GoogleOther", "anthropic-ai", "ClaudeBot",
            "Claude-SearchBot", "PerplexityBot", "Perplexity-User", "CCBot", "Bytespider", "Applebot-Extended", "Amazonbot",
            "meta-externalagent", "FacebookBot", "cohere-ai", "Diffbot", "AI2Bot", "DuckAssistBot", "MistralAI-User"]
    (DIST / "robots.txt").write_text("\n".join(f"User-agent: {b}\nAllow: /\nDisallow: /go/\n" for b in bots) + f"\nSitemap: {base}/sitemap.xml\n")
    # IndexNow key file. The body is the key and nothing else, served at /<key>.txt.
    key = (ROOT / "data" / "indexnow-key.txt").read_text().strip()
    if not re.fullmatch(r"[0-9a-f]{32}", key):
        raise SystemExit("data/indexnow-key.txt must be 32 lowercase hex characters")
    (DIST / f"{key}.txt").write_text(key)
    def bullet(p): return f"- [{p['title']}]({canon(p['fn'])}): {p['desc']}"
    main_names = {"index.html", "tournaments.html", "reviews.html", "news.html", "buzz.html", "pros.html", "pro-paddles.html", "creators.html", "podcasts.html", "paddles.html", "compare.html", "deals.html", "discount-codes.html", "price-tracker.html", "science.html"}
    mains = [p for p in pages if p["fn"] in main_names]
    guides = [p for p in pages if p["fn"].startswith(("guides/", "creators/"))]
    paddles = [p for p in pages if p["fn"].startswith(("paddle-", "vs-", "best-"))]
    codes = [p for p in pages if p["fn"].startswith("discount-codes/")]
    rest = [p for p in pages if p not in mains and p not in paddles and p not in guides and p not in codes]
    llms = [f"# {C['SITE_NAME']}", "", f"> {C['TAGLINE']}", "",
            f"{C['SITE_NAME']} is all things pickleball, free for everyone: news, paddles, prices, pros, tournaments, videos and guides, all in one place. It lists pro tournament dates, manufacturer paddle specs, maker prices, news headlines, beginner guides, and links to creator videos and podcasts. Specs and prices come from the makers. This site does not publish its own ratings or reviews.",
            "", "## Main", *[bullet(p) for p in mains], "", "## Guides", *[bullet(p) for p in guides], "", "## Paddles", *[bullet(p) for p in paddles], "", "## Discount codes by brand", *[bullet(p) for p in codes], "", "## Optional", *[bullet(p) for p in rest], ""]
    (DIST / "llms.txt").write_text("\n".join(llms))
def pagehead(body):
    m = re.match(r'(<h1>.*?</h1>)((?:<p class="(?:meta|disc)">.*?</p>)*)', body, re.S)
    if not m: return body
    parts = re.findall(r'<p class="(meta|disc)">(.*?)</p>', m.group(2), re.S)
    head = m.group(1) + "".join(f'<p>{t}</p>' for k, t in parts if k == "meta")
    disc = "".join(f'<p class="disc">{t}</p>' for k, t in parts if k == "disc")
    return f'<section class="pagehead">{head}</section>{disc}' + body[m.end():]
# Brand code pages already near Google page 1 (GSC export 2026-10-27): short query-matching <title> when every code shares one discount.
CODE_SEO_BRANDS = {"RPM", "Bodhi", "Pickle Poppers"}

def promote_h3(body):
    """Heading order (a11y): h3 card titles that sit between the page h1 and its first h2 become <h2 class="h3">,
    so the outline never jumps h1 -> h3. Looks identical (style.css gives h2.h3 the h3 rules). Scripts are left alone."""
    i = body.find("<h1")
    if i < 0: return body
    j = body.find("<h2", i); j = len(body) if j < 0 else j
    def tag(m):
        a = m.group(1) or ""
        if 'class="' in a: return "<h2" + a.replace('class="', 'class="h3 ', 1) + ">"
        return '<h2 class="h3"' + a + ">"
    seg = re.split(r"(<script\b.*?</script>)", body[i:j], flags=re.S)
    seg = [x if x.startswith("<script") else re.sub(r"</h3>", "</h2>", re.sub(r"<h3(\s[^>]*)?>", tag, x)) for x in seg]
    return body[:i] + "".join(seg) + body[j:]

def page(fn, title, body, desc="", full=False, *, fresh=None, schema=None, crumbs=None, image=None, raw_title=False, noindex=False):
    """noindex=True: the page stays reachable (links keep working) but carries <meta name="robots" content="noindex,follow">
    and is left out of the sitemaps and llms.txt."""
    prefix = "../" * fn.count("/")
    rel = lambda h: h if h.startswith(("http://", "https://", "mailto:", "#", "/")) else prefix + h
    nav = "".join(f'<a href="{rel(h)}" class="{"on" if h==fn else ""}">{t}</a>' for h, t in NAV)
    tabs = "".join(f'<a href="{rel(h)}"{" class=" + chr(34) + "on" + chr(34) + " aria-current=" + chr(34) + "page" + chr(34) if any(fn.startswith(x) for x in TAB_ON.get(h, (h,))) else ""}>{t}</a>' for h, t in TABS)
    n = C["SITE_NAME"]
    mark = logo_html(rel)
    doc_title = title if (raw_title and n in title) else f"{title} · {n}"
    if not desc: desc = f"{title} on {n}: {C['TAGLINE']}."
    url = canon(fn)
    if fresh is None and fn != "404.html": fresh = body_fresh(title, desc, body)
    updated = note_fresh(fn, fresh)
    img = C["BASE_URL"].rstrip("/") + "/og-1200x630.png"
    stamp = f'<p class="meta updated">Updated {fmt(updated)}</p>' if updated else ""
    if not full: body = f"<main>{save_gear.insert(fn, pagehead(body))}{stamp}</main>"
    elif stamp: body = body.replace('<span class="eyebrow"><i></i>Updated daily</span>', f'<span class="eyebrow"><i></i>Updated daily</span>{stamp}', 1)
    body = promote_h3(body)
    ld = json.dumps(ld_graph(doc_title, desc, url, crumbs or crumbs_for(fn, title, url), updated, schema), ensure_ascii=False).replace("<", "\\u003c")
    cols = "".join(f'<div><h2>{h}</h2>{"".join(f"<a href={chr(34)}{rel(u)}{chr(34)}>{t}</a>" for u, t in ls)}</div>' for h, ls in FOOTCOLS)
    fjs = __import__("paddle_pages").FRESHJS if 'class="pchk"' in body else ""  # browser-side price-freshness check
    doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(doc_title)}</title><meta name="description" content="{e(desc)}"><meta name="theme-color" content="#0b1426">{'<meta name="robots" content="noindex,follow">' if noindex else ""}
<meta property="og:type" content="website"><meta property="og:site_name" content="{e(n)}"><meta property="og:title" content="{e(doc_title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{e(url)}"><meta property="og:image" content="{e(img)}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="DropThePickle">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(doc_title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{e(img)}">
<link rel="icon" href="{rel("favicon.ico")}" sizes="48x48"><link rel="icon" type="image/png" href="{rel("favicon-32.png")}" sizes="32x32"><link rel="apple-touch-icon" href="{rel("apple-touch-icon.png")}" sizes="180x180">{FONT_PRELOAD}
<link rel="stylesheet" href="{rel("style.css")}?v={CSS_V}"><link rel="canonical" href="{e(url)}"><link rel="sitemap" type="application/xml" title="Sitemap" href="/sitemap.xml">
<script type="application/ld+json">{ld}</script>
<script async src="https://aromatic-caribou-889.convex.site/api/a/am_WGwXq9YSwrdbKKse"></script></head>
<body><header><div class="bar"><a class="logo" href="{rel("index.html")}" aria-label="{e(n)} home">{mark}</a>
<button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button><nav class="nav">{nav}</nav><a class="btn sm join" href="{rel("community.html")}#signup">Join free</a></div><nav class="tabs" aria-label="Main sections">{tabs}</nav></header>
{EVWK_MARK if evwk_page(fn) else ""}{body}
{fjs}
<footer><div class="fin"><div><a class="logo" href="{rel("index.html")}" aria-label="{e(n)} home">{mark}</a><p>The all-in-one pickleball hub: tournaments, paddle reviews, deals, news and pro gear, refreshed daily from public sources.</p></div>{cols}</div>
<div class="legal">© {datetime.date.today().year} {e(n)}. Headlines, videos, product images and event info belong to their publishers and makers and link to the original source. Some links are affiliate links; as an Amazon Associate we may earn from qualifying purchases.</div></footer>
<script>
(()=>{{const b=document.querySelector('.burger');b.addEventListener('click',()=>{{const o=document.body.classList.toggle('navopen');b.setAttribute('aria-expanded',o)}});
const tab=document.querySelector('.tabs a.on');if(tab){{const go=()=>tab.scrollIntoView({{inline:'nearest',block:'nearest'}});if('IntersectionObserver'in window){{const to=new IntersectionObserver(es=>{{to.disconnect();if(es[0].intersectionRatio<.99)go()}},{{root:tab.parentNode,threshold:1}});to.observe(tab)}}else go()}}
if('IntersectionObserver'in window){{const io=new IntersectionObserver(es=>es.forEach(x=>{{if(x.isIntersecting){{x.target.classList.add('in');io.unobserve(x.target)}}}}),{{rootMargin:'0px 0px -40px 0px'}});
document.querySelectorAll('main .card,main .pro,.band').forEach(el=>{{el.classList.add('rv');io.observe(el)}})}}
document.querySelectorAll('form[action$="/api/signup"]:not(.nudge-form)').forEach(f=>f.addEventListener('submit',async ev=>{{ev.preventDefault();const btn=f.querySelector('button');if(btn)btn.disabled=true;let ok=false,msg="Thanks! You're on the list.";try{{const res=await fetch(f.action,{{method:'POST',body:new FormData(f),headers:{{Accept:'application/json'}}}});const data=await res.json().catch(()=>null);ok=!!(res.ok&&data&&data.ok);if(data&&data.message)msg=data.message;else if(!res.ok)msg='Something went wrong. Please try again.'}}catch(err){{msg='Could not reach the signup service. Please try again.'}}if(ok){{const p=document.createElement('p');p.textContent=msg;f.replaceWith(p)}}else{{if(btn)btn.disabled=false;let p=f.querySelector('.signup-msg');if(!p){{p=document.createElement('p');p.className='signup-msg meta';f.append(p)}}p.textContent=msg}}}}))}})()
</script>
</body></html>"""
    dest = DIST / fn
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(clean_hrefs(golinks(doc)))
    CATALOG[fn] = {"fn": fn, "title": doc_title, "desc": desc, "updated": updated, "noindex": bool(noindex)}

def buy(p):
    # Brand affiliate params are applied once, at the /go/ redirect (write_go_map -> go-links.json affiliate_tag),
    # so query-string params and network deep-link templates both work and nothing is appended twice.
    url = p["buy_url"]
    out = f'<a href="{e(url)}" rel="sponsored nofollow noopener" target="_blank">{e(p["brand"])} store</a>'
    tag = C.get("AMAZON_ASSOCIATES_TAG") or C.get("AFFILIATE_TAG")
    if tag:
        q = urllib.parse.quote_plus(f'{p["brand"]} {p["model"]} pickleball paddle')
        out += f' · <a href="https://www.amazon.com/s?k={q}&tag={e(tag)}" rel="sponsored nofollow noopener" target="_blank">Amazon</a>'
    return out

def signup(src):
    ep = C.get("SIGNUP_ENDPOINT") or "/api/signup"
    return f'<form id="signup" action="{e(ep)}" method="post"><input type="hidden" name="source" value="{e(src)}"><input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true"><input type="email" name="email" required maxlength="254" placeholder="you@email.com" aria-label="Email"><button class="btn">Notify me</button></form><p class="note">We\'ll only email DropThePickle updates. See our <a href="privacy.html">privacy policy</a>.</p>'

def nudge(src, key, title="Get new codes first", blurb="New pickleball discount codes land here every day. Get them in your inbox before they expire. We only email when good new codes drop. No spam."):
    """Email signup panel. Posts to the same endpoint and subscribers table as signup(); source tags where it came from."""
    ep = C.get("SIGNUP_ENDPOINT") or "/api/signup"
    return (f'<section class="nudge" aria-labelledby="nudge-{key}-h"><h2 id="nudge-{key}-h">{e(title)}</h2><p>{e(blurb)}</p>'
            f'<form class="nudge-form" action="{e(ep)}" method="post" novalidate><input type="hidden" name="source" value="{e(src)}">'
            f'<input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">'
            f'<label class="sr" for="nudge-{key}-email">Email address</label>'
            f'<input class="nudge-in" id="nudge-{key}-email" type="email" name="email" required maxlength="254" autocomplete="email" inputmode="email" placeholder="you@email.com">'
            f'<button class="btn nudge-btn" type="submit">Get new codes</button></form>'
            f'<p class="nudge-msg" role="status" aria-live="polite"></p>'
            f'<p class="nudge-note">We\'ll only email DropThePickle code alerts and updates. See our <a href="privacy.html">privacy policy</a>.</p></section>')
SIGNUP_TITLE = "Get new codes and price drops by email"
SIGNUP_BLURB = ("We check brand and creator pages every day for new pickleball discount codes and paddle price drops. "
                "Join the list and we'll email you when good new ones land. No spam, and we never sell your email.")
NUDGEJS = """<script>document.querySelectorAll('form.nudge-form').forEach(f=>f.addEventListener('submit',async ev=>{ev.preventDefault();const box=f.closest('.nudge'),m=box.querySelector('.nudge-msg'),b=f.querySelector('button'),inp=f.querySelector('input[type=email]');const show=(ok,t)=>{m.textContent=t;m.className='nudge-msg '+(ok?'ok':'err')};if(!inp.value.trim()||!inp.checkValidity()){show(false,'Please enter a valid email address.');inp.focus();return}b.disabled=true;b.textContent='Sending…';let ok=false,msg='Something went wrong. Please try again.';try{const r=await fetch(f.action,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}});const d=await r.json().catch(()=>null);ok=!!(r.ok&&d&&d.ok);if(d&&d.message)msg=d.message}catch(err){msg='Could not reach the signup service. Please try again.'}if(ok){f.hidden=true;show(true,msg+' We’ll email you when new codes drop.')}else{b.disabled=false;b.textContent='Get new codes';show(false,msg)}}));</script>"""

def fmt(d):
    try: return datetime.date.fromisoformat(d).strftime("%b %d, %Y")
    except Exception: return e(d)

# ---- Event week strip (homepage, paddle pages, guides). Shown only through EVWK_END (CT). ----
EVWK_END = datetime.date(2026, 11, 8)
EVWK_MARK = "<!--EVWK-->"
EVWK_EVENTS = [("events/mlp-nations-cup-2026.html", "Nations Cup", "Oct 30–Nov 1"),
               ("events/usa-pickleball-nationals-2026.html", "Nationals", "Oct 31–Nov 8"),
               ("events/opendoor-pickleball-world-championships.html", "PPA Worlds", "Nov 2–8")]
def evwk_page(fn):
    return fn == "index.html" or fn.startswith("guides/") or (fn.startswith("paddle-") and "/" not in fn)
def evwk_build_date():
    v = os.environ.get("DTP_BUILD_DATE")  # override for testing, YYYY-MM-DD
    return datetime.date.fromisoformat(v) if v else datetime.datetime.now(ZoneInfo("America/Chicago")).date()
def event_watch_path(t):
    """Path of an event-scoped how-to-watch page, or None.

    Matched on this event's name or official link so unrelated tour cards stay
    plain. Hidden when the event's end (or start) date is before the build date
    in America/Chicago. Not stored in tournaments.json, which update.py rewrites
    from the PPA feed (past events also drop from that feed the day after they end).
    """
    blob = f'{t.get("name", "")} {t.get("link", "")}'.lower()
    if "daytona" not in blob:
        return None
    end = t.get("end") or t.get("start") or ""
    if end and end < evwk_build_date().isoformat():
        return None
    return "guides/how-to-watch-pro-pickleball.html"
def event_watch_suffix(t, rel=""):
    path = event_watch_path(t)
    return f' · <a href="{rel}{path}">How to watch</a>' if path else ""
def evwk_html():
    """Strip HTML, or "" if past EVWK_END or no linked event page exists in dist."""
    if evwk_build_date() > EVWK_END: return ""
    have = [ev for ev in EVWK_EVENTS if (DIST / ev[0]).is_file()]
    for ev in EVWK_EVENTS:
        if ev not in have: print(f"WARNING event-week: {ev[0]} missing from the build, not linked")
    if not have: return ""
    vol = OWN.get("Volair")  # active codes only; line drops if the code is retired
    links = "".join(f'<a class="evwk-ev" href="/{fn[:-5]}" aria-label="{e(t)} {e(d)}"><b>{e(t)}</b><span>{e(d)}</span></a>' for fn, t, d in have)
    code = (f'<a class="evwk-code" href="{e(vol["page"])}"><span>Volair code <b>{e(vol["code"])}</b>: {e(vol["discount"])}</span></a>' if vol else "")
    # Nations Cup final watch link, through Sun Nov 1 (CT); also hidden client-side from Nov 2 00:00 CST (06:00 UTC).
    watch = ('<a class="evwk-watch" id="evwk-ncf" href="/guides/how-to-watch-pro-pickleball#nations-cup-final">How to watch the Nations Cup final Sunday →</a>'
             '<script>if(Date.now()>=Date.UTC(2026,10,2,6))document.getElementById("evwk-ncf").hidden=true</script>') if evwk_build_date() <= datetime.date(2026, 11, 1) else ""
    # Worlds how-to-watch link from Sun Nov 1 (CT) through EVWK_END; client-side shown from Nov 1 00:00 CDT (05:00 UTC).
    if evwk_build_date() >= datetime.date(2026, 11, 1):
        if evwk_build_date() == datetime.date(2026, 11, 2):  # qualifying day; client-side swaps to how-to-watch from Nov 3 00:00 CST (06:00 UTC)
            watch += ('<a class="evwk-watch" id="evwk-pwq" href="/events/opendoor-pickleball-world-championships#qualifying">Worlds qualifying today, 8 AM CT (PPA page: 11 AM) →</a>'
                      '<script>if(Date.now()>=Date.UTC(2026,10,3,6)){var q=document.getElementById("evwk-pwq");q.href="/events/opendoor-pickleball-world-championships#how-to-watch";q.textContent="How to watch Pickleball Worlds 2026 →"}</script>')
        else:
            watch += '<a class="evwk-watch" href="/events/opendoor-pickleball-world-championships#how-to-watch">How to watch Pickleball Worlds 2026 →</a>'
    elif evwk_build_date() >= datetime.date(2026, 10, 31):
        watch += ('<a class="evwk-watch" id="evwk-pwc" href="/events/opendoor-pickleball-world-championships#how-to-watch" hidden>How to watch Pickleball Worlds 2026 →</a>'
                  '<script>if(Date.now()>=Date.UTC(2026,10,1,5))document.getElementById("evwk-pwc").hidden=false</script>')
    # Pages only rebuild on deploy, so also hide client-side once Nov 8 is over in Central Time (Nov 9 00:00 CST = 06:00 UTC).
    js = '<script>if(Date.now()>=Date.UTC(2026,10,9,6))document.getElementById("evwk").hidden=true</script>'
    return (f'<aside class="evwk" id="evwk" aria-label="Event week"><div class="evwk-in"><p class="evwk-h">Event week</p>'
            f'<div class="evwk-evs n{len(have)}">{links}</div>{code}{watch}</div></aside>{js}')
def evwk_apply():
    strip = evwk_html(); n = 0
    for f in DIST.rglob("*.html"):
        t = f.read_text()
        if EVWK_MARK in t:
            f.write_text(t.replace(EVWK_MARK, strip)); n += 1
    print(f"event-week strip: {'rendered' if strip else 'hidden'} on {n} pages")

def build():
    global _PREV, _NEXT, CATALOG
    _NEXT, CATALOG = {}, {}
    try: _PREV = json.loads((ROOT / "data" / "page_dates.json").read_text())
    except Exception: _PREV = {}
    if DIST.exists(): shutil.rmtree(DIST)
    DIST.mkdir(); (DIST / "style.css").write_text(CSS); publish_brand(); publish_media()
    T, R, N, P = D("tournaments.json"), D("reviews.json"), D("news.json"), D("pros.json")
    PD = json.loads((ROOT / "data/paddles.json").read_text())
    def dbadge(d):
        try: x = datetime.date.fromisoformat(d); return f'<span class="date"><b>{x.day}</b><small>{x:%b}</small></span>'
        except Exception: return ""
    def event_fn(t):
        return "events/" + re.sub(r"[^a-z0-9]+", "-", t["name"].lower()).strip("-") + ".html"
    def sports_event(t):
        """SportsEvent using only fields present on the tournament record."""
        ev = {"@type": "SportsEvent"}
        if t.get("name"): ev["name"] = t["name"]
        if t.get("start"): ev["startDate"] = t["start"]
        if t.get("end"): ev["endDate"] = t["end"]
        if t.get("link"): ev["url"] = t["link"]
        if t.get("location"): ev["location"] = event_place(t["location"])
        if t.get("source"):
            ev["organizer"] = {"@type": "Organization", "name": t["source"]}
            if "PPA" in t["source"]: ev["organizer"]["url"] = "https://www.ppatour.com/"
        # Pro tour stops are in-person events; the feed lists no cancellations or postponements.
        ev["eventAttendanceMode"] = "https://schema.org/OfflineEventAttendanceMode"
        ev["eventStatus"] = "https://schema.org/EventScheduled"
        if t.get("tickets"): ev["offers"] = {"@type": "Offer", "url": t["tickets"]}  # the feed has no ticket prices, so none are given
        return ev
    def event_place(loc):
        """'Venue, 123 Street, City, ST 12345' / 'Venue, City, ST' / 'City, ST' -> Place with a PostalAddress (US two-letter states)."""
        parts = [x.strip() for x in loc.split(",") if x.strip()]
        m = re.fullmatch(r"([A-Z]{2})(?:\s+(\d{5}))?", parts[-1]) if parts else None
        if not m or len(parts) < 2: return {"@type": "Place", "name": loc, "address": loc}
        addr = {"@type": "PostalAddress", "addressLocality": parts[-2], "addressRegion": m.group(1), "addressCountry": "US"}
        if m.group(2): addr["postalCode"] = m.group(2)
        rest = parts[:-2]
        if rest and re.match(r"\d", rest[-1]): addr["streetAddress"] = rest.pop()
        return {"@type": "Place", "name": ", ".join(rest) or parts[-2], "address": addr}
    tcard = lambda t: f'<div class="card tcard">{dbadge(t["start"]) if t.get("start") else ""}<span class="tag b-pub">{e(t["source"])}</span><h3><a href="{event_fn(t)}">{e(t["name"])}</a></h3><div class="meta">{(fmt(t["start"]) + " – " + fmt(t["end"])) if t.get("start") and t.get("end") else ""}{(" · " + e(t["location"])) if t.get("location") else ""}</div><p><a href="{e(t["link"])}" target="_blank" rel="noopener">Official event page</a>{(" · <a href="+chr(34)+e(t["tickets"])+chr(34)+" target=_blank rel=noopener>Tickets</a>") if t.get("tickets") else ""}{event_watch_suffix(t)}</p></div>'
    ncard = lambda n: f'<div class="card newscard"><div class="pub"><span class="tag b-pub">{e(n["source"])}</span></div><h3><a href="{e(n["link"])}" target="_blank" rel="noopener">{e(n["title"])}</a></h3><div class="meta">{e(n["summary"])}</div></div>'
    def rcard(v, embed=True):
        if not embed and v.get("video_id"):
            return f'<div class="card"><a class="thumb" href="{e(v["link"])}" target="_blank" rel="noopener" aria-label="Watch on YouTube"><img loading="lazy" decoding="async" width="320" height="180" src="https://i.ytimg.com/vi/{e(v["video_id"])}/mqdefault.jpg" alt=""><span class="play"></span><span class="chan">{e(v["channel"])}</span></a><h3><a href="{e(v["link"])}" target="_blank" rel="noopener">{e(v["title"])}</a></h3><div class="meta">{fmt(v["date"])} · <a href="{e(v["channel_url"])}" target="_blank" rel="noopener">{e(v["channel"])}</a></div></div>'
        em = f'<div class="vid"><iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/{e(v["video_id"])}" title="{e(v["title"])}" allowfullscreen></iframe></div>' if embed and v.get("video_id") else ""
        return f'<div class="card">{em}<h3><a href="{e(v["link"])}" target="_blank" rel="noopener">{e(v["title"])}</a></h3><div class="meta"><a href="{e(v["channel_url"])}" target="_blank" rel="noopener">{e(v["channel"])}</a> · {fmt(v["date"])}</div></div>'
    page("tournaments.html", "Upcoming pro pickleball tournaments", f'''<h1>Upcoming pro pickleball tournaments</h1><p class="meta">These cards are pro events from the official <a href="https://www.ppatour.com/events/" target="_blank" rel="noopener">Carvana PPA Tour</a> feed. Amateur signups are not in that feed; they are in the directories further down. Confirm dates, divisions, fees and availability with the organizer. DropThePickle does not add fees the feed does not list.</p>
<p>Going to Worlds? Read our <a href="events/opendoor-pickleball-world-championships.html">PPA Worlds 2026 guide</a> for dates, venue, parking and ticket prices. Watching the Oct 30 kickoff? See <a href="events/mlp-nations-cup-2026.html">MLP Nations Cup 2026 teams and how to watch</a>. Following amateurs and pros in San Diego? Read <a href="events/usa-pickleball-nationals-2026.html">USA Pickleball Nationals 2026: schedule, tickets and how to watch</a>.</p>
<div class="grid">{"".join(tcard(t) for t in T["items"]) or "<p>No events right now.</p>"}</div>
<h2>Find amateur tournaments near you</h2><p>These directories host signups for local and regional events (including West Texas). We link to them instead of copying their listings:</p>
<ul class="ll"><li><a href="https://pickleballtournaments.com/" target="_blank" rel="noopener">PickleballTournaments.com</a></li><li><a href="https://www.pickleballbrackets.com/" target="_blank" rel="noopener">PickleballBrackets.com</a></li><li><a href="https://usapickleball.org/" target="_blank" rel="noopener">USA Pickleball</a> (sanctioned events)</li></ul>''',
         "Upcoming Carvana PPA Tour pro pickleball events with dates, cities and links to the official event pages.",
         fresh=[{k: t.get(k) for k in ("name", "start", "end", "location", "link", "tickets", "source")} for t in T["items"]],
         schema=[sports_event(t) for t in T["items"]])
    for t in T["items"]:
        if event_fn(t) == "events/opendoor-pickleball-world-championships.html": continue  # full page built in content_pages.py
        bits = []
        if t.get("source"): bits.append(f'<p class="meta">Source: {e(t["source"])} event feed. DropThePickle does not run this event.</p>')
        when = " – ".join(fmt(t[k]) for k in ("start", "end") if t.get(k)) or "Not in the feed record"
        where = e(t["location"]) if t.get("location") else "Not in the feed record"
        reg = f'<a href="{e(t["link"])}" target="_blank" rel="noopener">Official event page</a>' if t.get("link") else "No official page link in the feed record"
        tix = f'<a href="{e(t["tickets"])}" target="_blank" rel="noopener">Ticket link from the feed</a>' if t.get("tickets") else "No ticket link in the feed record"
        bits.append('<h2>What the official feed lists</h2><div class="tbl"><table>'
                    f'<tr><th scope="row">Dates</th><td>{e(when)}</td></tr>'
                    f'<tr><th scope="row">Location</th><td>{where}</td></tr>'
                    f'<tr><th scope="row">Official event page</th><td>{reg}</td></tr>'
                    f'<tr><th scope="row">Registration</th><td>Not a separate field in this feed record. When an official event page is linked above, that is the organizer\'s page. DropThePickle does not call the ticket link registration.</td></tr>'
                    f'<tr><th scope="row">Tickets</th><td>{tix}</td></tr></table></div>')
        bits.append('<h2>What this page does not have</h2><p>Entry fees, the division list, and the registration deadline are not fields in this feed record. DropThePickle does not invent them. A ticket link, when the feed has one, is only a ticket link.</p>')
        if "World Championships" in t["name"] and (t.get("start") or "").startswith("2026"):
            bits.append('<p><a href="opendoor-pickleball-world-championships.html">PPA Worlds 2026 guide: dates, venue, parking and ticket prices</a></p>')
        wh = event_watch_path(t)
        if wh:
            bits.append(f'<p class="ll1"><a href="../{wh}">How to watch the {e(t["name"])}</a></p>')
        bits.append('<p class="ll1"><a href="../tournaments.html">All tournaments</a></p>')
        loc = t.get("location") or ""
        when_desc = " – ".join(t[k] for k in ("start", "end") if t.get(k))
        desc_bits = [t["name"]]
        if t.get("source"): desc_bits.append(t["source"])
        if when_desc: desc_bits.append(when_desc)
        if loc: desc_bits.append(loc)
        page(event_fn(t), t["name"], f'<h1>{e(t["name"])}</h1>' + "".join(bits),
             ". ".join(desc_bits) + ".",
             fresh={k: t.get(k) for k in ("name", "start", "end", "location", "link", "tickets", "source")},
             schema=[sports_event(t)], noindex=True)  # feed-only stub (~150 words): kept for visitors, not for the index
    page("reviews.html", "Pickleball paddle review videos", f'<h1>Pickleball paddle review videos</h1><p class="meta">The newest paddle videos from leading independent reviewers, pulled from their public YouTube feeds. All videos play on YouTube and belong to their creators. Go subscribe!</p><div class="grid">{"".join(rcard(v, False) for v in R["items"])}</div>',
         "Newest pickleball paddle videos from independent YouTube reviewers, with a link back to each creator's channel.",
         fresh=[{k: v.get(k) for k in ("channel", "title", "link", "date", "video_id")} for v in R["items"]])
    # Newsroom articles (hand-written data/articles.json; update.py never writes it). Every claim links to its source.
    ART = D("articles.json").get("items", []) if (ROOT / "data" / "articles.json").exists() else []
    for art in ART:
        page(f"articles/{art['slug']}.html", art.get("seo_title") or art["title"],
             f'<article><h1>{e(art["title"])}</h1><p class="meta">DropThePickle newsroom · {fmt(art["date"])} · Sources linked inline</p>{art["body"]}<p class="meta ll1"><a href="../news.html">More pickleball news</a></p></article>',
             art["desc"], raw_title=bool(art.get("seo_title")), fresh={k: art.get(k) for k in ("title", "date", "body")},
             schema=[{"@type": "NewsArticle", "headline": art["title"], "datePublished": art["date"], "description": art["desc"],
                      "url": canon(f"articles/{art['slug']}.html"), "publisher": {"@id": C["BASE_URL"].rstrip("/") + "/#organization"}}])
    newsroom = (f'<h2>From the newsroom</h2><div class="grid">' + "".join(
        f'<div class="card newscard"><div class="pub"><span class="tag b-pub"><span class="bn">DropThePickle</span></span></div><h3><a href="articles/{e(a["slug"])}.html">{e(a["title"])}</a></h3><div class="meta">{e(a["desc"])}</div></div>'
        for a in sorted(ART, key=lambda a: a["date"], reverse=True)) + '</div><h2>Headlines</h2>') if ART else ""
    page("news.html", "Pickleball news", f'<h1>Pickleball news</h1><p class="meta">Headlines from public RSS feeds: {", ".join(e(s) for s in C["NEWS_FEEDS"])}. Click through to read on the publisher\'s site.</p>{newsroom}<div class="grid">{"".join(ncard(n) for n in N["items"])}</div>',
         "Pickleball headlines from The Dink, Pickleball Union, Major League Pickleball, The Kitchen Pickle and Pickleball Kitchen.",
         fresh=[{k: n.get(k) for k in ("source", "title", "link", "date")} for n in N["items"]])
    # Pickleball Buzz (hand-curated data/buzz.json; update.py never writes it)
    B = D("buzz.json")
    import buzz_pages
    BUZZ_TEASER, BZ = buzz_pages.make(page, e, fmt, C, B, nudge=nudge, NUDGEJS=NUDGEJS, XLAZY=XLAZY, SIGNUP_TITLE=SIGNUP_TITLE,
                                      SIGNUP_BLURB=SIGNUP_BLURB, holiday_note=lambda k: gift_pages.holiday_note(k), canon=canon)
    print(f"buzz: {BZ['stories']} story pages, {BZ['indexed']} indexable")
    rows = "".join(f'<tr><td><a href="{e(p["profile"])}" target="_blank" rel="noopener"><b>{e(p["name"])}</b></a></td><td>{e(p["country"])}</td><td>{e(p["paddle"])}</td><td>{" ".join(f"<a href={chr(34)}{e(u)}{chr(34)} target=_blank rel=noopener>{k}</a>" for k,u in p["socials"].items())}</td></tr>' for p in P.get("pros", []))
    page("pros.html", "Pro pickleball players", f'<h1>Pro pickleball players</h1><p class="meta">Facts from each player\'s official PPA Tour profile (retrieved {e(P.get("retrieved"))}). Blank means the profile didn\'t list it.</p><div class="tbl"><table><tr><th>Player</th><th>Country</th><th>Paddle (per profile)</th><th>Socials</th></tr>{rows}</table></div>',
         "Country, paddle and social links for top pros, taken from each player's official PPA Tour profile.",
         fresh=[{k: p.get(k) for k in ("name", "country", "paddle", "profile", "socials")} for p in P.get("pros", [])])
    page("shop.html", "Merch", f'<h1>Merch shop</h1><div class="card"><h3>Coming soon 👕</h3><p>Shirts, hats and gear for dinkers. Get notified when we launch.</p>{signup("merch")}</div>',
         "DropThePickle merch is coming soon. Join the list to hear when shirts, hats and gear go on sale.", noindex=True)
    page("community.html", "Marketplace & forum", f'<h1>Marketplace & forum</h1><div class="grid"><div class="card"><h3>Used-paddle marketplace</h3><p>Buy and sell paddles and gear. Coming soon.</p></div><div class="card"><h3>Community forum</h3><p>Find partners, talk gear and swap tips. Coming soon.</p></div></div><h2>Be first in line</h2>{signup("community")}',
         "A used-paddle marketplace and community forum are on the way. Join the list to get in first.", noindex=True)
    page("about.html", "About", f'<h1>About <span class="bn">{e(C["SITE_NAME"])}</span></h1><p>{e(C["SITE_NAME"])} is an independent pickleball hub started by a player and fitness fan in Midland, Texas. We gather tournaments, reviews, news and gear specs from public sources into one fast page, and always link back to the original.</p><p>We aren\'t affiliated with the PPA Tour, MLP, USA Pickleball or any brand listed. Every headline, video and event belongs to its publisher. The site is refreshed automatically each day. Spot an error? Email <a href="mailto:{e(C["CONTACT_EMAIL"])}">{e(C["CONTACT_EMAIL"])}</a>.</p><h2>How the pages are checked</h2><p>Paddle specs are copied from each maker\'s product page. Maker prices are rechecked by a script where that site\'s robots.txt allows, and the check date is printed next to the price. News, reviewer videos and the pro event list are pulled from public feeds. Discount codes are refreshed from the creator and brand pages we track. Codes marked <b>Our own code</b> are ones a brand issued to {e(C["SITE_NAME"])}; the discount applies only if checkout accepts the code. These pages do not add a personal byline. Send corrections to <a href="mailto:{e(C["CONTACT_EMAIL"])}">{e(C["CONTACT_EMAIL"])}</a>. If a page and its linked source disagree, the source wins.</p><p>Affiliate links are labeled. Read the <a href="disclosure.html">affiliate disclosure</a>.</p><section class="dill"><picture><source srcset="avatar.avif" type="image/avif"><source srcset="avatar.webp" type="image/webp"><img src="avatar.png" alt="Big Dill, the DropThePickle mascot" width="88" height="88"></picture><div><h2>Meet Big Dill</h2><p>Big Dill is the Mic Drop pickle on the logo. He hangs around the deals, then gets out of the way. The site is still All Things Pickleball.</p></div></section>',
         "DropThePickle, from Midland, Texas, copies paddle specs from maker pages, dates each maker price check, and pulls news and events from public feeds. Corrections: geolobo@mail.grokbot.com.",
         fresh={"email": C["CONTACT_EMAIL"], "checks": "maker specs, dated prices, public feeds"})
    page("disclosure.html", "Affiliate disclosure", f'<h1>Affiliate disclosure</h1><p>{e(C["SITE_NAME"])} is reader-supported. Some links on this site, especially "where to buy" links in the paddle database, are <b>affiliate links</b>. If you click an affiliate link and buy something, we may earn a commission <b>at no extra cost to you</b>.</p><p>As an Amazon Associate, {e(C["SITE_NAME"])} earns from qualifying purchases. We may also take part in affiliate programs run by paddle brands and retailers.</p>{"<p><b>Our own discount codes.</b> Some brands give us our own code. When you use one, you get the stated discount and we earn a commission on that sale, at no extra cost to you. Links to these brands don\'t earn anything by themselves: we only earn when the code is used. Current own codes: " + "; ".join(e(f'{o["brand"]}: {o["code"]} ({o["discount"]}, we earn {o.get("commission") or "a commission"})') for o in OWN.values()) + ". They are marked <b>Our own code</b> wherever they appear.</p>" if OWN else ""}{"<p><b>Affiliate links.</b> We are approved affiliates of: " + ", ".join(e(d) for d, v in sorted((C.get("BRAND_AFFILIATE_PARAMS") or {}).items()) if (v or "").strip()) + ". Shop links to these stores go through a /go/ link that carries our referral tag and are marked <code>rel=\"sponsored\"</code>. If you buy after clicking, we may earn a commission at no extra cost to you.</p>" if any((v or "").strip() for v in (C.get("BRAND_AFFILIATE_PARAMS") or {}).values()) else ""}<p>Sponsored placements are clearly labeled <b>Sponsored</b>.</p><p>Editorial specs are never paid. Commissions and sponsorships do not change which products we list or the manufacturer specs we show. Specs come from the maker pages recorded in our data. We don\'t accept payment to add or alter a spec. Affiliate links are marked <code>rel="sponsored"</code>, and pages with them carry a notice near the top, in line with the U.S. FTC Endorsement Guides (16 CFR Part 255).</p>',
         "Affiliate links may earn a commission. Sponsored placements are labeled Sponsored. Editorial specs are never paid.")
    page("privacy.html", "Privacy policy", f'<h1>Privacy policy</h1><p class="meta">Effective October 15, 2026</p><h2>What we collect</h2><p>If you join the email list, your email is stored securely and used only for DropThePickle updates. We also store the page you signed up from, the time you signed up, and the country our host reports for that request. Unsubscribe on request at <a href="mailto:{e(C["CONTACT_EMAIL"])}">{e(C["CONTACT_EMAIL"])}</a>.</p><h2>Third parties</h2><p>Embedded YouTube videos use youtube-nocookie.com, but YouTube may still set cookies once you press play. Affiliate partners (such as Amazon) may use cookies to track referrals after you click a link. Our host may keep standard server logs.</p><p>We use Cloudflare Web Analytics, which is privacy-friendly and cookieless.</p><h2>Not sold</h2><p>We do not sell your personal information.</p><h2>Contact</h2><p>To ask about or delete your data, email <a href="mailto:{e(C["CONTACT_EMAIL"])}">{e(C["CONTACT_EMAIL"])}</a>.</p>',
         "Emails on the DropThePickle list are stored securely and used only for site updates. Unsubscribe on request at geolobo@mail.grokbot.com.",
         fresh={"email": C["CONTACT_EMAIL"], "effective": "2026-10-15", "list": "stored securely, DropThePickle updates only, unsubscribe on request", "analytics": "Cloudflare Web Analytics, cookieless"})
    # Creators & Podcasts directories from the living source registry (links only)
    SR = D("sources.json").get("sources", [])
    groups = [("Gear & paddle reviewers", lambda s: "review" in s.get("subtype","")), ("Coaches & instruction", lambda s: "instruction" in s.get("subtype","")),
              ("Pros", lambda s: s.get("subtype","").startswith("pro")), ("Media & entertainment", lambda s: s.get("subtype","") in ("media","entertainment","highlights","broadcast","podcast")),
              ("Health, fitness & PT", lambda s: "health" in s.get("subtype","")), ("Tours, leagues & orgs", lambda s: s.get("subtype","") in ("tour","league","governing body","ratings","brand"))]
    yts = [s for s in SR if s["type"] == "youtube" and s.get("flag") != "new"]
    def ccard(s):
        return f'<div class="card"><h3><a href="{e(s["url"])}" target="_blank" rel="noopener">{e(s["name"])}</a></h3><div class="meta">YouTube · {e(s["audience"]["value"])} subscribers</div></div>'
    used, csecs = set(), ""
    for title, fn in groups:
        items = [s for s in yts if fn(s) and s["id"] not in used]
        used.update(s["id"] for s in items)
        if items: csecs += f'<h2>{title}</h2><div class="grid">{"".join(ccard(s) for s in items)}</div>'
    socials = [s for s in SR if s["type"] in ("x","instagram")]
    srow = "".join(f'<li><a href="{e(s["url"])}" target="_blank" rel="noopener">{e(s["name"])}</a> on {"X" if s["type"]=="x" else "Instagram"} ({e(s["audience"]["value"])} followers)</li>' for s in socials)
    page("creators.html", "Pickleball Creators & YouTubers to Follow", f'<h1>Pickleball creators</h1><p class="meta">The pickleball YouTubers, coaches, reviewers and pros worth following. Subscriber counts come from each public channel page (checked {e(D("sources.json").get("updated",""))}). We only link out, so go support them on their own channels.</p><div class="card spot"><a href="creators/ryan-morneau.html"><img fetchpriority="high" decoding="async" width="480" height="360" src="https://i.ytimg.com/vi/Q7zUZLXK_gE/hqdefault.jpg" alt="The Most Important Singles Shots, a Pickleball Breakdowns clip"></a><div><span class="tag b-pub">Spotlight</span><h3><a href="creators/ryan-morneau.html">Ryan Morneau · Pickleball Breakdowns</a></h3><p>Match breakdowns and strategy tips. James Madison University reported him as the No. 1-ranked collegiate singles player. Six of his latest clips are embedded on his page.</p><p class="ll1"><a href="creators/ryan-morneau.html">Open the spotlight</a></p></div></div>{csecs}<h2>On X and Instagram</h2><ul>{srow}</ul>',
         "The pickleball creators and influencers worth following: YouTubers, coaches, gear reviewers and pros, with subscriber counts and a Ryan Morneau spotlight.", raw_title=True,
         fresh={"youtube": [(s["name"], s["url"], (s.get("audience") or {}).get("value")) for s in yts],
                "social": [(s["name"], s["url"], (s.get("audience") or {}).get("value")) for s in socials],
                "spotlight": "creators/ryan-morneau.html"})
    PC = D("podcasts.json")
    shows = [s for s in SR if s["type"] == "podcast" and s.get("flag") != "new"]
    latest = {}
    for ep in PC.get("items", []): latest.setdefault(ep["show"], []).append(ep)
    def pcard(s):
        eps = "".join(f'<li><a href="{e(x["link"])}" target="_blank" rel="noopener">{e(x["title"])}</a> <span class="meta">{fmt(x["date"])}</span></li>' for x in latest.get(s["name"], [])[:2])
        return f'<div class="card"><h3><a href="{e(s["url"])}" target="_blank" rel="noopener">{e(s["name"])}</a></h3><div class="meta">{e(s["audience"].get("episodes",""))} episodes · <a href="{e(s["feed"]["rss"])}" target="_blank" rel="noopener">RSS</a></div>{f"<ul class=\"ll\">{eps}</ul>" if eps else ""}</div>'
    page("podcasts.html", "Pickleball podcasts", f'<h1>Pickleball podcasts</h1><p class="meta">Shows ordered by episode count, with their newest episodes pulled from each public podcast feed. Listen on the show\'s own page.</p><div class="grid">{"".join(pcard(s) for s in sorted(shows, key=lambda s: -(s["audience"].get("episodes") or 0)))}</div>',
         "Pickleball podcasts ordered by episode count, with the newest episodes pulled from each public show feed.",
         fresh={"shows": [(s["name"], s["url"], (s.get("audience") or {}).get("episodes")) for s in shows],
                "episodes": [(ep.get("show"), ep.get("title"), ep.get("date"), ep.get("link")) for ep in PC.get("items", [])]})

    # discount codes (data/discount-codes.json, refreshed by scripts/refresh-codes)
    DC = D("discount-codes.json"); codes = DC.get("codes", [])
    DS = D("discount-sources.json")  # shop URLs + dead_shops for brands with no working code
    def slugb(b): return re.sub(r"[^a-z0-9]+", "-", b.lower()).strip("-")
    def earn_note(cs, include_all_own=False):
        # Must stay accurate: only claim no earnings while none of these shop links carries an approved affiliate param.
        if any(is_tagged(c.get("shop_url", "")) for c in cs):
            base = "DropThePickle may earn a commission when you use our Shop links, at no cost to you. We don\'t earn from the creators\' codes."
        else: base = "DropThePickle doesn\'t earn anything from these creator codes."
        own = [OWN[b] for b in sorted(({c["brand"] for c in cs} | (set(OWN) if include_all_own else set()))) if b in OWN]
        if own: base += " Exception: we earn a commission when you use our own " + " / ".join(f'{o["brand"]} code {o["code"]}' for o in own) + " (marked \u201cOur own code\u201d)."
        return base
    def score(c):
        m = re.search(r"(\d+)%", c["discount"]); n = re.search(r"\$(\d+)", c["discount"])
        return int(m.group(1)) if m else (int(n.group(1)) / 2 if n else 1)
    def ccard(c):
        cd = e(c["code"])
        exp = f' · Expires {fmt(c["expiry"])}' if c.get("expiry") else ""
        sd = f' (page dated {e(c["source_date"])})' if c.get("source_date") else ""
        return (f'<div class="card ccard"><div class="cdisc">{e(c["discount"])}</div><p class="ccond">{e(c["conditions"])}</p>'
                f'<div class="crow"><button class="ccode" data-code="{cd}" aria-label="Copy code {cd}">{cd}</button><button class="btn ccopy" data-code="{cd}">Copy</button></div>'
                f'<a class="cshop" href="{e(c["shop_url"])}" target="_blank" rel="{"sponsored nofollow noopener" if is_tagged(c["shop_url"]) else "nofollow noopener"}">Shop {e(c["brand"])} →</a>'
                f'<div class="cmeta">Last checked {fmt(c.get("verified"))}{exp} · Source: <a href="{e(c["source_url"])}" target="_blank" rel="noopener">{e(c["source"])}</a>{sd}</div></div>')
    # OWN_CODES brands (config.json) are included even with no creator codes, so our own code still gets a
    # /discount-codes/<slug> page and a section on the index. refresh-codes never touches config.json.
    brands = sorted({c["brand"] for c in codes} | set(OWN), key=str.lower)
    best = {}
    for c in codes:
        if c["brand"] not in best or score(c) > score(best[c["brand"]]): best[c["brand"]] = c
    for b, oc in OWN.items():  # own-only brands: jump chip uses our discount
        if b not in best: best[b] = {"discount": oc["discount"], "code": oc["code"]}
    jump = "".join(f'<a href="#{slugb(b)}">{e(b)} · {e(best[b]["discount"])}</a>' for b in brands)
    # .cbrand sections use content-visibility:auto (style.css). Estimated heights would make a jump to #brand land in the
    # wrong spot, so on a hash load or a tap on an in-page # link, render all sections first (html.cvall).
    cvjs = ('<script>(function(){var r=document.documentElement;if(location.hash)r.classList.add("cvall");'
            'document.addEventListener("click",function(v){var a=v.target.closest&&v.target.closest("a[href^=\'#\']");if(a)r.classList.add("cvall")},true)})()</script>')
    secs = cvjs + "".join(f'<section class="cbrand" id="{slugb(b)}"><h2><a href="/discount-codes/{slugb(b)}">{e(b)} codes</a></h2>{f'<p class="meta">★ Our own {e(b)} code <b>{e(OWN[b]["code"])}</b> ({e(OWN[b]["discount"])}) is at the <a href="#own-codes">top of this page</a>.</p>' if b in OWN else ""}{f'<p><a class="btn" href="/discount-codes/{slugb(b)}">{e(b)} promo code: how to use it + lineup →</a></p>' if b == "Volair" else ""}<div class="grid">{"".join(ccard(c) for c in sorted([c for c in codes if c["brand"]==b], key=lambda c: -score(c)))}</div></section>' for b in brands)
    nocode = "".join(f'<li><b><a href="/discount-codes/{slugb(b)}">{e(b)}</a>:</b> {e(t)}</li>' for b, t in DC.get("no_code", {}).items())
    nocode += "".join(f'<li><b><a href="/discount-codes/{slugb(b)}">{e(b)}</a>:</b> The code we were tracking was no longer shown on its source page, so we removed it.</li>'
                      for b in sorted({r["brand"] for r in DC.get("removed", [])} - {c["brand"] for c in codes} - set(DC.get("no_code", {})), key=str.lower))
    code_faq = [
        ("How often are these codes checked?", "Every code is re-checked each day on the creator or brand page that publishes it."),
        ("What happens to codes that expire?", "Codes that disappear get removed. Codes can also expire or change without notice, so check your cart total before you pay."),
        ("Can I stack more than one code?", "Most brands allow one code per order, and sale prices often beat a code. Check your cart total before you pay."),
        ("Where do these codes come from?", "Codes are published by the creators and brands linked on each card, and each card shows its source. We don't make up codes or post leaked ones."),
    ]
    faq_html = "<h2>Questions</h2>" + "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in code_faq)
    code_ld = [{"@type": "ItemList", "name": "Best code per brand", "numberOfItems": len(brands), "itemListElement": [
                   {"@type": "ListItem", "position": i, "name": f'{b} discount code: {best[b]["discount"]}', "url": canon("discount-codes.html") + "#" + slugb(b)}
                   for i, b in enumerate(brands, 1)]},
               {"@type": "FAQPage", "mainEntity": [
                   {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in code_faq]}]
    copyjs = """<script>document.addEventListener('click',ev=>{const b=ev.target.closest('[data-code]');if(!b)return;const c=b.dataset.code,done=()=>{const k=b.parentNode.querySelector('.ccopy');if(k){k.textContent='Copied!';k.classList.add('ok');setTimeout(()=>{k.textContent='Copy';k.classList.remove('ok')},1800)}};if(navigator.clipboard)navigator.clipboard.writeText(c).then(done,done);else{const t=document.createElement('textarea');t.value=c;document.body.appendChild(t);t.select();document.execCommand('copy');t.remove();done()}});</script>"""
    # Lead with DropThePickle's own codes (issued to us by the brand), then the creator codes we track.
    own_sorted = sorted(OWN.values(), key=lambda o: (o.get("approved") or "", o["brand"].lower()))
    own_block = (f'<section id="own-codes"><h2><span class="bn">DropThePickle</span>\'s own codes</h2><p class="meta">{len(OWN)} brands gave {e(C["SITE_NAME"])} its own code. '
                 f'These are listed from the brand\'s approval, not copied from another site. Each one shows the date the brand approved it.</p>'
                 + "".join(f'{own_codes.callout(e, o)}<p class="meta">{e(o["brand"])} approved this code {fmt(o.get("approved"))}. <a href="/discount-codes/{slugb(o["brand"])}">All {e(o["brand"])} codes →</a></p>' for o in own_sorted)
                 + '</section>') if OWN else ""
    page("discount-codes.html", "Pickleball Discount Codes & Paddle Coupons (Updated Daily)",
         f'<h1>Pickleball discount codes</h1><p class="meta">{len(OWN)} codes of our own, plus {len(codes)} creator codes for {len(brands)} paddle brands and retailers. '
         f'Our script last re-checked every creator and brand page on {fmt(DC.get("updated"))}. Each card shows the date its code was last found on its source page, '
         f'and the source page\'s own date when it prints one. Codes that disappear get removed.</p>'
         f'{own_block}{nudge("discount-codes", "top")}'
         f'{f"<p class=disc><b>Disclosure:</b> {earn_note(codes, include_all_own=True)} <a href=/disclosure>Details</a>.</p>" if any(is_tagged(c.get("shop_url", "")) for c in codes) or OWN else ""}'
         f'<p class="codewarn"><b>Heads up:</b> codes can expire or change without notice, and most brands allow one code per order (sale prices often beat a code). Check your cart total before you pay. We don\'t make up codes or post leaked ones.</p>'
         f'<p class="meta">Looking for price drops instead? See <a href="deals.html">Big Dill\'s paddle deals</a> or the <a href="price-tracker.html">Paddle Price Tracker</a>. Prefer soft hands at the kitchen? See <a href="best-paddles-for-control.html">best paddles for control</a>.</p>{gift_pages.holiday_note("codes")}<h2>Best code per brand</h2><div class="codes-best">{jump}</div>{secs}'
         f'{f"<h2>No working code right now</h2><ul class=tapl>{nocode}</ul>" if nocode else ""}<p class="disc">Codes are published by the creators and brands linked on each card. Many are affiliate codes, so the creator may earn a commission. {earn_note(codes, include_all_own=True)} <a href="disclosure.html">Disclosure</a>.</p>{faq_html}'
         f'{nudge("discount-codes-bottom", "bottom", "Don\'t miss the next code", "We re-check creator and brand pages every day. Join the list and hear about new codes first.")}{copyjs}{NUDGEJS}',
         f"{len(codes)} pickleball discount codes and paddle coupons for {', '.join(brands[:8])} and more, re-checked daily. Tap to copy.",
         fresh={"codes": [(c["brand"], c["code"], c["discount"]) for c in codes], "own": [(o["brand"], o["code"], o["discount"]) for o in OWN.values()]}, schema=code_ld)
    # Paddle Price Tracker (data/price-tracker.json, verified on each retailer's own product page) + public JSON for Receipts content
    PT = json.loads((ROOT / "data" / "price-tracker.json").read_text())
    try:  # the tracker should match the newest verified checks in price_history.json (scripts/sync_tracker.py)
        import importlib.util as _iu; _sp = _iu.spec_from_file_location("sync_tracker", ROOT / "scripts" / "sync_tracker.py"); _st = _iu.module_from_spec(_sp); _sp.loader.exec_module(_st)
        _chg, _ = _st.sync(json.loads(json.dumps(PT)), D("price_history.json"))
        if _chg: print(f"WARNING price-tracker.json is behind price_history.json ({len(_chg)} prices): run python3 scripts/sync_tracker.py")
    except Exception as ex: print("WARNING tracker sync check failed:", ex)
    (DIST / "data").mkdir(exist_ok=True); shutil.copyfile(ROOT / "data" / "price-tracker.json", DIST / "data" / "price-tracker.json")
    def ptday(d): return datetime.date.fromisoformat(d).strftime("%b %-d, %Y")
    def money(v, cur): return (f"A${v:,.2f}" if cur == "AUD" else f"${v:,.2f}")
    def ptcard(r):
        slug = r["go"].rsplit("/", 1)[-1]
        href = r["go"] if slug in json.loads(GO_FILE.read_text()).get("links", {}) else r["url"]
        off = r.get("pct_off", 0)
        lst = f'<span class="ptlist">{money(r["list_price"], r["currency"])}</span>' if r["list_price"] > r["current_price"] else ""
        return (f'<article class="ptcard"><span class="ptbrand">{e(r["brand"])} · {e(r["retailer"])}</span><h3>{e(r["paddle"])}</h3>'
                f'<div class="ptprice"><span class="ptnow">{money(r["current_price"], r["currency"])}</span>{lst}<span class="ptoff{"" if off else " zero"}">{f"{off}% off list" if off else "Full list price"}</span></div>'
                f'<span class="ptstamp">✓ Checked {ptday(r["checked"])}{" · prices in AUD" if r["currency"] == "AUD" else ""}</span>'
                f'<a class="btn" href="{e(href)}" rel="nofollow sponsored noopener" target="_blank">See it at {e(r["retailer"])} →</a></article>')
    ptrows = sorted(PT["rows"], key=lambda r: -r.get("pct_off", 0))
    page("price-tracker.html", "Paddle Price Tracker: Joola, Selkirk, CRBN, Six Zero prices checked",
         f'<h1>Paddle Price Tracker</h1><p class="meta">{len(ptrows)} popular paddles. Every price was read on the brand\'s own product page{" on " + ptday(PT["updated"]) if all(r["checked"] == PT["updated"] for r in PT["rows"]) else ", on the date shown on each card (oldest " + ptday(PT["updated"]) + ")"}. We list the lowest in-stock option. "% off list" compares to the crossed-out price the brand shows. No guesses: if we couldn\'t check it, it isn\'t here. Prices change fast, so confirm at checkout.</p>'
         f'<p class="meta"><a href="deals.html"><b>Paddle deals →</b></a> · <a href="discount-codes.html"><b>Find a discount code →</b></a></p>{own_codes.volair_link(OWN, "Pricing a Volair?")}'
         f'<div class="pt-grid">{"".join(ptcard(r) for r in ptrows)}</div>'
         f'<section class="receipts"><h2>From the Receipts series</h2><p>Big Dill keeps the receipts. When a Receipts post says a paddle is "on sale", these are the prices behind it, with the date we checked. Want the raw numbers? <a href="data/price-tracker.json">Download the price data (JSON)</a>.</p></section>'
         f'<p class="disc">Links may be affiliate links. <a href="disclosure.html">Disclosure</a>.</p>',
         f"Paddle Price Tracker: {len(ptrows)} Joola, Selkirk, CRBN, Six Zero and more paddle prices, checked on each brand's site {ptday(PT['updated'])}, with % off list.",
         fresh={"pt": [(r["paddle"], r["current_price"], r["list_price"]) for r in ptrows]})
    # Big Dill Science video hub (existing science explainers in media/)
    SCI = [("physics-topspin", "Why topspin dips", "The physics of topspin: how spin bends the ball down so you can hit hard and still land it."),
           ("physics-third-shot-drop", "The physics of the third shot drop", "Why a soft, high-arc third shot lands in the kitchen and buys you time to get to the net.")]
    # First published on this site in commit 3581c0a ("Publish Big Dill Science videos", 2026-10-20 16:45:23 UTC).
    SCI_UPLOADED = {"physics-topspin": "2026-10-20T11:45:23-05:00", "physics-third-shot-drop": "2026-10-20T11:45:23-05:00"}
    def sci_ld(slug, t, d):
        if not (ROOT / "media" / f"{slug}.mp4").exists(): return None
        b = C["BASE_URL"].rstrip("/")
        thumb = next((f"{b}/media/{slug}{x}" for x in (".jpg", ".png", ".webp") if (ROOT / "media" / f"{slug}{x}").exists()), None)
        node = {"@type": "VideoObject", "name": t, "description": d, "contentUrl": f"{b}/media/{slug}.mp4",
                "uploadDate": SCI_UPLOADED.get(slug), "publisher": {"@id": b + "/#organization"}}
        if thumb: node["thumbnailUrl"] = [thumb]
        return node if node["uploadDate"] and thumb else None
    def scicard(slug, t, d):
        # Dec 22, 2026: the <video poster> prefers a same-size AVIF copy (about 28-31 KB vs 117-120 KB JPEG).
        # The VideoObject thumbnailUrl above stays the .jpg, so search thumbnails are unchanged.
        poster = next((f"media/{slug}{x}" for x in (".avif", ".jpg", ".png", ".webp") if (ROOT / "media" / f"{slug}{x}").exists()), "")
        pa = f' poster="{poster}"' if poster else ""
        return f'<article class="scicard"><video controls playsinline preload="metadata"{pa} src="media/{slug}.mp4"></video><h3>{e(t)}</h3><p>{e(d)}</p></article>'
    page("science.html", "Big Dill Science: pickleball physics videos",
         f'<h1>Big Dill Science</h1><p class="meta">Short videos that explain the physics behind the shots. Tap play. Sound on.</p><div class="sci-grid">{"".join(scicard(*v) for v in SCI if (ROOT / "media" / f"{v[0]}.mp4").exists())}</div>'
         f'<p class="meta">Want to put it to work? Try <a href="guides/how-to-dink.html"><b>how to dink</b></a>, the <a href="guides/third-shot-drop.html"><b>third shot drop guide</b></a> or <a href="reviews.html"><b>paddle reviews</b></a>.</p>',
         "Big Dill Science: short pickleball physics videos on topspin and the third shot drop.", fresh={"sci": SCI}, schema=[sci_ld(*v) for v in SCI])
    import paddle_pages; paddle_pages.make(page, e, fmt, buy, D, C, PD, R, P, X=dict(tcard=tcard, ncard=ncard, rcard=rcard, signup=signup, nudge=nudge, NUDGEJS=NUDGEJS, SIGNUP_TITLE=SIGNUP_TITLE, SIGNUP_BLURB=SIGNUP_BLURB, T=T, N=N, BUZZ_TEASER=BUZZ_TEASER, COURT=COURT, HEROART=HEROART, PADDLE_SVG=PADDLE_SVG))
    import paddle_quiz; QUIZ = paddle_quiz.make(page, e, fmt, D, PD, go_slug, paddle_pages.slug, C=C)
    print(f"paddle quiz: {QUIZ['recommendable']} of {QUIZ['paddles']} paddles recommendable, {QUIZ['tracked']} with tracker prices")
    import links_page; links_page.make(C, e, canon, CATALOG, DIST, extra=LINKS_EXTRA)
    # Per-brand code pages: dist/discount-codes/<slug>.html, served at /discount-codes/<slug>. Built from data/discount-codes.json
    # on every build, so the daily refresh (scripts/refresh-codes --build, or update.py -> build.py) regenerates them.
    # Brands with no working code (no_code notes, or every tracked code removed) get a page that says so and points to deals.
    nc = DC.get("no_code", {})
    zero = sorted((set(nc) | {r["brand"] for r in DC.get("removed", [])}) - set(brands), key=str.lower)
    all_b = sorted(set(brands) | set(zero) | set(OWN), key=str.lower)
    by_src = {}
    for c in codes: by_src.setdefault(c["source"], set()).add(c["brand"])
    def otype(d):
        d = d.lower()
        if "%" in d: return "Percent off"
        if "$" in d: return "Dollar amount off"
        if "shipping" in d: return "Free shipping"
        if "gift" in d: return "Gift card"
        return "Store credit" if ("coupon" in d or "bucks" in d) else "Other"
    def ttl(name): return re.sub(r" · " + re.escape(C["SITE_NAME"]) + "$", "", CATALOG[name]["title"])
    def related(b):
        srcs = {c["source"] for c in codes + DC.get("removed", []) if c["brand"] == b}
        i = all_b.index(b)
        share = sorted({x for s in srcs for x in by_src.get(s, ())} - {b}, key=lambda x: ((all_b.index(x) - i) % len(all_b), x.lower()))
        near = [x for x in all_b[max(0, i - 2):i + 3] if x != b and x in brands]
        out = []
        for x in share[:3] + near:
            if x not in out: out.append(x)
        return out[:5]
    # Dec 21, 2026 indexing audit (P0): a brand page that lists exactly one code, where that code is a creator code
    # shared by SHARED_CODE_BRANDS or more brands, is noindex,follow and stays out of the sitemaps. Our own-code pages,
    # Selkirk, pages with 2+ codes and pages whose single code is not widely shared stay indexable. Pages stay live.
    SHARED_CODE_BRANDS = 5
    KEEP_INDEXABLE_BRANDS = {"Selkirk"}
    _code_brands = {}
    for c in codes: _code_brands.setdefault(c["code"].strip().upper(), set()).add(c["brand"])
    def shared_single_code(b, bc):
        if b in OWN or b in KEEP_INDEXABLE_BRANDS: return False
        listed = {c["code"].strip().upper() for c in bc}
        if len(listed) != 1: return False
        return len(_code_brands.get(next(iter(listed)), ())) >= SHARED_CODE_BRANDS
    shared_single_noindex = []
    for b in all_b:
        s = slugb(b); fn = f"discount-codes/{s}.html"; url = canon(fn)
        bc = sorted([c for c in codes if c["brand"] == b], key=lambda c: -score(c))
        when = max([c["verified"] for c in bc if c.get("verified")] or [DC["updated"]])
        month = datetime.date.fromisoformat(when).strftime("%b %Y")
        bp = [p for p in PD["paddles"] if p["brand"].lower() == b.lower()]
        stems = {paddle_pages.slug(p)[7:-5] for p in bp}
        plinks = [(paddle_pages.slug(p), ttl(paddle_pages.slug(p))) for p in bp if paddle_pages.slug(p) in CATALOG]
        def vs_key(f):
            return (0 if f in paddle_pages.VS_SEO else 1, f)
        vs = [(f, ttl(f)) for f in sorted((f for f in CATALOG if f.startswith("vs-") and set(f[3:-5].split("-vs-")) & stems), key=vs_key)][:6]
        bestf = f"best-{s}-paddles.html"
        if bestf in CATALOG: plinks.insert(0, (bestf, ttl(bestf)))
        gear = ""
        def lis(xs): return "".join(f'<li><a href="../{f}">{e(t)}</a></li>' for f, t in xs)
        if plinks: gear += f'<h2>{e(b)} paddles</h2><ul class="tapl">{lis(plinks)}</ul>'
        if vs: gear += f'<h2>{e(b)} paddle comparisons</h2><ul class="tapl">{lis(vs)}</ul>'
        rel_html = "".join(f'<a href="/discount-codes/{slugb(x)}">{e(x)} codes</a>' for x in related(b))
        crumbs = [{"name": "Home", "url": C["BASE_URL"].rstrip("/") + "/"}, {"name": "Discount codes", "url": canon("discount-codes.html")}, {"name": f"{b} codes", "url": url}]
        crumb_html = f'<nav class="crumbs" aria-label="Breadcrumb"><a href="../index.html">Home</a> › <a href="/discount-codes">Discount codes</a> › <span>{e(b)}</span></nav>'
        if b == "Volair":  # dedicated promo-code page (volair_page.py) instead of the generic brand page
            import volair_page
            def vcard(c): return ccard(c).replace('<div class="cdisc">', f'<div class="ctype meta">{e(otype(c["discount"]))}</div><div class="cdisc">', 1)
            volair_page.make(page, e, fmt, C, OWN, PD, D("price_history.json").get("paddles", {}), go_slug, paddle_pages.slug, "".join(vcard(c) for c in bc), copyjs, crumbs, crumb_html, canon,
                             None)  # freshness from the visible page text (daily check-date stamps ignored), so content edits move "Updated"
            import volair_guides  # Volair gap pages: best-by-player-type guide + Mach 2 Forza vs Pro 1
            volair_guides.make(page, e, fmt, OWN, PD, D("price_history.json").get("paddles", {}), paddle_pages.slug)
            continue
        thin = False  # code-less brand pages: kept for visitors, noindex + out of the sitemap (nothing unique to rank)
        if bc and shared_single_code(b, bc):
            thin = True; shared_single_noindex.append(b)
        if bc:
            title = f"{b} discount codes & promo codes (verified {month})"
            srcs = sorted({c["source"] for c in bc}, key=str.lower)
            src_txt = srcs[0] if len(srcs) == 1 else ", ".join(srcs[:-1]) + " and " + srcs[-1]
            n = len(bc); cw = "code" if n == 1 else "codes"
            types = sorted({otype(c["discount"]) for c in bc})
            listing = "; ".join(f'{c["code"]} ({c["discount"]}, {c["conditions"]})' for c in bc)
            faq_pairs = [
                (f"Is there a working {b} discount code?", f"As of {fmt(when)} we list {n} {b} {cw}: {listing}. {'It was' if n == 1 else 'Each was'} still shown on its source page when we last checked."),
                (f"Where do these {b} codes come from?", f"They are published by {src_txt}. Each card links to the page where the code appears."),
                (f"How current is this {b} code list?", f"Last checked {fmt(when)}. We re-check every code daily on the page that publishes it and remove codes that disappear. Codes can still expire or change without notice, so check your cart total before you pay."),
                (f"Can I use more than one {b} code?", "Most brands allow one code per order, and sale prices often beat a code. Check your cart total before you pay."),
            ]
            intro = (f'<p class="meta">{n} {b} {cw} published by {e(src_txt)}. Last checked {fmt(when)}: each code below was still shown on its source page. '
                     f'Offer {"type" if len(types) == 1 else "types"}: {e(", ".join(types).lower())}. We copy each code exactly as published and link to the page it came from.</p>')
            def brand_card(c): return ccard(c).replace('<div class="cdisc">', f'<div class="ctype meta">{e(otype(c["discount"]))}</div><div class="cdisc">', 1)
            oc = OWN.get(b)
            own_html = (f'<h2>Our featured {e(b)} code</h2>{own_codes.callout(e, oc, "../disclosure.html")}<h2>Creator codes</h2>') if oc else ""
            if oc: faq_pairs.insert(1, (f"Does DropThePickle have its own {b} code?", f'Yes: {oc["code"]} ({oc["discount"]}). {own_codes.earn_line(oc)}'))
            main = (f'{own_html}<div class="grid">{"".join(brand_card(c) for c in bc)}</div>'
                    f'<p class="codewarn"><b>Heads up:</b> codes can expire or change without notice, and most brands allow one code per order. Check your cart total before you pay.</p>')
            src_short = src_txt if len(srcs) <= 2 else f"{srcs[0]}, {srcs[1]} and {len(srcs) - 2} more"
            desc = (f'{b} discount codes: {n} working {cw} ({", ".join(dict.fromkeys(c["discount"] for c in bc))}) from {src_short}, last checked {fmt(when)}. Tap to copy, then shop {b}.')
            extra = [{"@type": "ItemList", "name": f"{b} discount codes", "numberOfItems": n, "itemListElement": [
                        {"@type": "ListItem", "position": i, "item": {"@type": "Offer", "name": f'{b} code {c["code"]}: {c["discount"]}', "description": c["conditions"],
                                                                      "url": c["shop_url"], "seller": {"@type": "Organization", "name": b}}}
                        for i, c in enumerate(bc, 1)]}]
            fresh = {"codes": [(c["code"], c["discount"], c["conditions"], c["source_url"]) for c in bc], "own": (OWN.get(b) or {}).get("code")}  # no daily "verified" stamp: it is not a content change
        else:
            oc = OWN.get(b)
            month = datetime.date.fromisoformat(DC["updated"]).strftime("%b %Y")
            if oc:  # own-only brand: our ambassador/affiliate code is the working offer
                title = f"{b} discount codes & promo codes (verified {month})"
                faq_pairs = [
                    (f"Is there a working {b} discount code?", f'Yes: DropThePickle\'s own code {oc["code"]} ({oc["discount"]}). {own_codes.earn_line(oc)}'),
                    (f"Does DropThePickle have its own {b} code?", f'Yes: {oc["code"]} ({oc["discount"]}). {own_codes.earn_line(oc)}'),
                    (f"Can I use more than one {b} code?", "Most brands allow one code per order, and sale prices often beat a code. Check your cart total before you pay."),
                ]
                intro = (f'<p class="meta">DropThePickle\'s own {e(b)} code. Last listed {fmt(oc.get("approved") or DC["updated"])}. '
                         f'We don\'t currently track third-party creator codes for {e(b)}.</p>')
                main = (f'<h2>Our featured {e(b)} code</h2>{own_codes.callout(e, oc, "../disclosure.html")}'
                        f'<p class="codewarn"><b>Heads up:</b> codes can expire or change without notice, and most brands allow one code per order. Check your cart total before you pay.</p>')
                desc = f'{b} discount code: {oc["code"]} ({oc["discount"]}) from DropThePickle. Tap to copy, then shop {b}.'
                extra = []
                fresh = {"own": (oc["code"], oc["discount"], oc.get("approved"))}
            else:
                title = f"{b} discount codes & promo codes (none working, {month})"
                why = nc.get(b) or "The code we were tracking was no longer shown on its source page, so we removed it."
                faq_pairs = [
                    (f"Is there a working {b} discount code?", f"Not in our list. As of {fmt(DC['updated'])} we list no working {b} code. {why}"),
                    (f"How can I save on {b} instead?", "Check our deals page for price drops, and our full discount code list for other brands."),
                ]
                intro = f'<p class="meta">We don\'t list a working {e(b)} code right now (list updated {fmt(DC["updated"])}). {e(why)} We won\'t post made-up or expired codes.</p>'
                # Tracked shop link for brands whose store is up (no link for stores listed under dead_shops in discount-sources.json).
                shop = "" if b in DS.get("dead_shops", {}) else DS.get("shops", {}).get(b, "")
                shop_a = f'<p><a class="cshop" href="{e(shop)}" target="_blank" rel="{"sponsored nofollow noopener" if is_tagged(shop) else "nofollow noopener"}">Shop {e(b)} →</a></p>' if shop else ""
                if shop and is_tagged(shop): shop_a += '<p class="disc">DropThePickle may earn a commission if you buy through this link, at no cost to you. <a href="../disclosure.html">Disclosure</a>.</p>'
                main = f'<p><a class="btn" href="../deals.html">See current paddle deals →</a> <a class="btn" href="/discount-codes">All discount codes →</a></p>{shop_a}'
                desc = f"No working {b} discount code as of {fmt(DC['updated'])}. Why, plus paddle deals and working codes for other pickleball brands."
                extra = []
                fresh = {"none": why}
                thin = True
        faq_html = "<h2>Questions</h2>" + "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq_pairs)
        extra.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_pairs]})
        disc = (f'<p class="disc">Codes are published by the creators and brands linked on each card. Many are affiliate codes, so the creator may earn a commission. {earn_note(bc)} <a href="../disclosure.html">Disclosure</a>.</p>'
                if bc else (f'<p class="disc"><b>Disclosure:</b> {own_codes.earn_line(OWN[b])} <a href="../disclosure.html">Details</a>.</p>' if b in OWN else ""))
        # Nov 25, 2026: indexed brand code pages (search landings for "<brand> discount code") get the big Save-on-gear row
        # (all codes, deals, price tracker) right after the codes, instead of a small text line near the bottom.
        # Code-less noindex pages (thin) keep their old layout.
        more = ('<h2>More ways to save</h2><p class="tapl"><a href="/discount-codes">All pickleball discount codes</a> · <a href="../deals.html">Paddle deals</a> · <a href="../price-tracker.html">Paddle Price Tracker</a></p>'
                if thin else "")
        body = (f'<h1>{e(b)} discount codes</h1>{intro}{disc}'
                f'{crumb_html}{main}{gift_pages.holiday_note("codes")}{"" if thin else save_gear.html()}{gear}'
                f'{more}'
                + (f'<h2>Related brands</h2><div class="codes-best">{rel_html}</div>' if rel_html else "") + faq_html + (copyjs if (bc or b in OWN) else ""))
        ds = list(dict.fromkeys(c["discount"] for c in bc))
        # Short query-matching title; the full <title> with " · SITE_NAME" stays <= 60 chars (drop the month if it would not fit).
        fit = lambda t: len(f"{t} · {C['SITE_NAME']}") <= 60
        short = next((t for t in (f"{b} Discount Codes: {ds[0].title()} ({month})", f"{b} Discount Codes: {ds[0].title()}") if fit(t)), "") if len(ds) == 1 and b in CODE_SEO_BRANDS else ""
        page(fn, short if short and len(short) <= 60 else title, body, desc, fresh=fresh, schema=extra, crumbs=crumbs, raw_title=bool(short and len(short) <= 60), noindex=thin)
    print(f"brand code pages: {len(shared_single_noindex)} single shared-code pages noindex")
    page("404.html", "Page not found", f'''<h1>Out of bounds</h1><p class="meta">That page isn't on the court. The point is over.</p>
<p><a class="btn" href="index.html">Back to {e(C["SITE_NAME"])}</a></p>''', "That page isn't on the court. Head back to the DropThePickle hub.")
    evwk_apply()
    emit_crawl_files()
    print("built", len(list(DIST.rglob("*.html"))), "pages ->", DIST)
build()
write_go_map()
