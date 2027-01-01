"""Paddle detail, comparison, best-of, deals and pro-paddle pages. Specs/prices come only from data/paddles.json
(maker pages) and data/price_history.json (maker-page price checks). Pros/cons are our own spec-based notes, never test results."""
import urls
import re
import quiet_paddles_page
import kids_paddles_page, json, pathlib
import mens_shoes_page
ROOT = pathlib.Path(__file__).parent
# Search-tuned <title>/description for vs pages already near Google page 1.
# Title is the stem; build.py appends " · DropThePickle" unless the stem already has the site name.
# Keep the stem short so the full <title> stays near 60 characters. Optional h1 overrides the default
# "{brand} {model} vs {brand} {model}" heading for query wording. Prices/specs are filled at build time
# from paddles.json and price_history.json — never hardcoded here.
# Thin-page Phase 1 (Geo approved 2026-11-12): these 9 zero-impression vs pages stay live
# with robots noindex,follow and are omitted from the sitemap via page(..., noindex=True).
NOINDEX_VS = {
    "vs-crbn-crbn1-trufoam-barrage-vs-crbn-crbn1-x-series.html",
    "vs-crbn-crbn1-trufoam-genesis-vs-crbn-crbn1-x-series.html",
    "vs-crbn-crbn3-trufoam-waves-vs-crbn-crbn1-trufoam-barrage.html",
    "vs-crbn-crbn3-trufoam-waves-vs-crbn-crbn1-x-series.html",
    "vs-joola-hyperion-pro-v-vs-joola-perseus-3s-dual-16mm.html",
    "vs-joola-hyperion-pro-v-vs-joola-scorpeus-pro-v.html",
    "vs-joola-kosmos-pro-v-vs-joola-scorpeus-pro-v.html",
    "vs-six-zero-black-opal-14mm-vs-six-zero-double-black-diamond-control.html",
    "vs-six-zero-black-opal-14mm-vs-six-zero-ruby.html",
}
VS_SEO = {
    "vs-selkirk-omni-vs-selkirk-slk-era-power.html": {
        "title": "Selkirk Era vs Omni: Specs & Prices",
        "h1": "Selkirk Era vs Omni",
        "query": "selkirk era vs omni",
    },
    "vs-selkirk-labs-project-boomstik-vs-selkirk-omni.html": {
        "title": "Selkirk Omni vs Boomstik: Price & Specs",
        "h1": "Selkirk Omni vs Boomstik Price",
        "query": "omni vs boomstick price",
    },
    "vs-joola-perseus-pro-v-vs-selkirk-labs-project-boomstik.html": {
        "title": "Boomstik vs Perseus Pro V: Specs",
        "h1": "Boomstik vs Perseus Pro V",
        "query": "boomstik vs perseus pro v",
    },
}

def slug(p): return "paddle-" + re.sub(r"[^a-z0-9]+", "-", f'{p["brand"]} {p["model"]}'.lower().replace("¹","1").replace("³","3")).strip("-") + ".html"
def cores(p): return [float(x) for x in re.findall(r"(\d+(?:\.\d+)?)\s*mm", p["core"])]
def weights(p):
    """Ounce numbers from the maker's weight text. Millimetre tokens such as '(16mm)' are not weights.
    Integer ounces ('8 oz') count; a blank field means the maker did not publish one."""
    text = re.sub(r"\d+(?:\.\d+)?\s*mm", " ", p.get("weight") or "", flags=re.I)
    return [float(x) for x in re.findall(r"\d+(?:\.\d+)?", text)]
GENERIC = {"pro","v","elongated","power","control","hybrid","series","air","edition","dual","the","slk","labs","project","gen-3","(gen-3)","m1","2026","14mm","16mm","(infinigrit)","(durable","grit)","3s","crbn¹","crbn³","x","x2","8e","c","era","omni","ruby"}
KEYS = {"X2 Elongated": [r"engage x2\b"], "OMNI": [r"selkirk omni|\bomni\b"], "SLK ERA Power": [r"\bera power\b|slk era"], "Ruby": [r"six ?zero ruby|\bruby\b"], "Pressure X 8E": [r"pressure ?x"],
        "CRBN¹ X Series": [r"crbn ?1? ?x series|crbn x\b"], "GX2 Power Hybrid": [r"gx2"], "GBX Power Elongated (Gen-3)": [r"gbx"]}
def keys(p):
    if p["model"] in KEYS: return KEYS[p["model"]]
    words = [w for w in re.split(r"\s+", p["model"]) if w.lower() not in GENERIC and len(w) > 2]
    return [re.escape(" ".join(words[:2])).replace(r"\ ", r"\s*")] if words else []
def videos(p, R):
    ks = keys(p); out = []
    for v in R.get("all_items") or R.get("items", []):
        if ks and any(re.search(k, v["title"], re.I) for k in ks): out.append(v)
    return out[:6]
def money(p, amt=None):
    a = p["price"] if amt is None else amt
    return ("$" if p["currency"] == "USD" else "A$") + f"{a:,.2f}"
FRESH_DAYS = 2   # "(checked recently)" only while the newest price check is this many calendar days old or less
STALE_DAYS = 7   # past this, add "Prices may have changed since then."
STALE_NOTE = " Prices may have changed since then."
# Runs in the visitor's browser against the real current date, so a page that never gets rebuilt or redeployed stops
# claiming freshness on its own. Every price-date stamp is <span class="pchk" data-checked="YYYY-MM-DD">.
# Age = whole calendar days between the check date and the visitor's local today.
# Without JS the static text is just the plain date (plus "(checked recently)" only if fresh at build time).
FRESHJS = ("<script>(function(){var n=new Date(),t=Date.UTC(n.getFullYear(),n.getMonth(),n.getDate());"
           "document.querySelectorAll('.pchk[data-checked]').forEach(function(el){"
           "var m=/^(\\d{4})-(\\d{2})-(\\d{2})$/.exec(el.getAttribute('data-checked')||''),"
           "a=m?Math.round((t-Date.UTC(+m[1],m[2]-1,+m[3]))/864e5):NaN;"
           "if(!(a>=0&&a<=%d))el.querySelectorAll('.pfresh').forEach(function(x){x.remove()});"
           "if(a>%d&&!el.querySelector('.pstale')){var s=document.createElement('span');s.className='pstale';s.textContent=%s;el.appendChild(s)}"
           "})})()</script>") % (FRESH_DAYS, STALE_DAYS, json.dumps(STALE_NOTE))
def price_age(iso):
    import datetime
    try: return (datetime.date.today() - datetime.date.fromisoformat(str(iso)[:10])).days
    except Exception: return None
def price_checked(iso, fmt, e, html=True, label="Prices last checked"):
    """'<label> <date>.' Build adds ' (checked recently)' only when the date is <= FRESH_DAYS old and
    ' Prices may have changed since then.' when it is > STALE_DAYS old. FRESHJS re-checks both in the browser.
    Never says 'today'."""
    if not iso: return "Price check date not recorded."
    d = str(iso)[:10]; age = price_age(d)
    if not html: return f"{label} {fmt(d)}." + (STALE_NOTE if age is not None and age > STALE_DAYS else "")
    soft = '<span class="pfresh"> (checked recently)</span>' if age is not None and 0 <= age <= FRESH_DAYS else ""
    stale = f'<span class="pstale">{STALE_NOTE}</span>' if age is not None and age > STALE_DAYS else ""
    return f'<span class="pchk" data-checked="{e(d)}">{label} <time datetime="{e(d)}">{fmt(d)}</time>{soft}.{stale}</span>'
def notes(p, ph):
    """Spec-based pros/cons in our own words. General characteristics only; no performance claims."""
    pro, con = [], []
    c, w, s, m = cores(p), weights(p), p["shape"].lower(), p["model"].lower()
    if len(set(c)) > 1: pro.append(f"Comes in more than one core thickness ({p['core']}), so you can pick the feel you prefer.")
    if c and max(c) >= 16: pro.append("A 16mm+ core option. Thicker cores are generally described as softer and more control-friendly.")
    if c and min(c) <= 14.3: pro.append("A thinner core option. Thinner cores are generally associated with a crisper, poppier response.")
    if "elongated" in s: pro.append("Elongated shape gives extra reach and leverage on serves and drives."); con.append("Elongated faces are narrower, so off-center hits on the sides are less forgiving.")
    if "widebody" in s or "hybrid" in s or "max" in s: pro.append("Wider or hybrid face options give a larger hitting area side to side.")
    if w and max(w) >= 8.2: pro.append("Heavier spec (up to %.1f oz) adds mass behind the ball." % max(w)); con.append("The heavier end of the range can feel slower in fast hand battles.")
    if w and min(w) <= 7.8: pro.append("Lighter spec (from %.1f oz) favors quick hands at the kitchen." % min(w))
    if not (p.get("weight") or "").strip(): con.append("The maker doesn't publish a weight on its product page.")
    if not p["shape"]: con.append("The maker doesn't clearly state the shape on its product page.")
    if "power" in m: pro.append("The maker positions this model for power.")
    if "control" in m: pro.append("The maker positions this model for control.")
    if p["currency"] != "USD": con.append("Priced in AUD on the maker's site. Shipping and exchange costs for US buyers vary.")
    if p["currency"] == "USD" and p["price"] <= 130: pro.append(f"Budget-friendly list price ({money(p)}).")
    if p["currency"] == "USD" and p["price"] >= 280: con.append(f"Premium list price ({money(p)}).")
    if ph.get("sale"): pro.append(f"At our last check, below the maker's compare-at price ({money(p, ph['compare_at'])}).")
    if ph.get("available") is False: con.append("Shown as unavailable on the maker's site at our last check.")
    return pro or ["Nothing stands out from the published specs alone."], con or ["No obvious spec drawbacks. Watch the linked reviews for on-court impressions."]
def _labelled(v):
    """'114 (14mm) / 120 (16mm)' -> {'14mm': 114.0, '16mm': 120.0}; '4.15 in' -> {'': 4.15}. Unparseable -> {}."""
    v = v or ""; out = {}
    for part in v.split("/"):
        m = re.search(r"(\d+(?:\.\d+)?)", part)
        if not m: continue
        lab = re.search(r"\((\d+(?:\.\d+)?\s*mm)\)", part)
        out[lab.group(1).replace(" ", "") if lab else ""] = float(m.group(1))
    return out
def _cmp_labelled(a, b):
    """Shared-label numbers for two spec strings, or None when they can't be compared like for like."""
    x, y = _labelled(a), _labelled(b)
    common = sorted(set(x) & set(y))
    if not common: return None
    return [(k, x[k], y[k]) for k in common]
def verdict(A, B, cur, ph, money):
    """'Which one fits you' bullets built only from published spec fields and our dated maker price checks.
    Returns (summary_sentence, reasons_for_A, reasons_for_B). No performance claims beyond the general spec
    characteristics already used in notes()."""
    ra, rb, lead = [], [], []
    wa, wb = weights(A), weights(B)
    if wa and wb:
        ma, mb = (min(wa) + max(wa)) / 2, (min(wb) + max(wb)) / 2
        if abs(ma - mb) >= 0.1 - 1e-9:
            lt, hv, rl, rh = (A, B, ra, rb) if ma < mb else (B, A, rb, ra)
            rl.append(f'a lighter listed weight ({lt["weight"]} vs {hv["weight"]}), which generally favors quick hands at the kitchen')
            rh.append(f'more listed mass ({hv["weight"]} vs {lt["weight"]}) behind drives and serves')
            lead.append((abs(ma - mb) / 0.3, f'listed weight ({lt["model"]} is lighter)'))
    ca, cb = cores(A), cores(B)
    if ca and cb and max(ca) != max(cb):
        th, tn, rt, rn = (A, B, ra, rb) if max(ca) > max(cb) else (B, A, rb, ra)
        rt.append(f'a thicker core option ({max(cores(th)):g}mm vs {max(cores(tn)):g}mm), generally described as softer and more control-friendly')
        rn.append(f'a thinner core ({min(cores(tn)):g}mm), generally associated with a crisper, poppier response')
        lead.append((1.0, f'core thickness ({th["model"]} offers {max(cores(th)):g}mm)'))
    elif ca and cb and len(set(ca)) != len(set(cb)):
        mo, ra_ = (A, ra) if len(set(ca)) > len(set(cb)) else (B, rb)
        ra_.append(f'a choice of core thicknesses ({mo["core"]})')
    ea, eb = "elongated" in (A.get("shape") or "").lower(), "elongated" in (B.get("shape") or "").lower()
    if ea != eb and A.get("shape") and B.get("shape"):
        el, ot, re_, ro = (A, B, ra, rb) if ea else (B, A, rb, ra)
        re_.append(f'an elongated face ({el["shape"]}) for extra reach on serves and drives')
        ro.append(f'a {ot["shape"].lower()} face, which is wider than an elongated one and more forgiving on off-center hits')
        lead.append((1.2, f'shape ({el["model"]} is elongated)'))
    if A["currency"] == B["currency"]:
        pa, pb = cur(A), cur(B)
        if pa != pb:
            lo, hi, rl = (A, B, ra) if pa < pb else (B, A, rb)
            diff = abs(pa - pb); pct = round(100 * diff / max(pa, pb))
            when = (ph(lo).get("checked") or "")[:10]
            rl.append(f'to spend less: {money(lo, cur(lo))} vs {money(hi, cur(hi))} at our latest maker price check{" (" + when + ")" if when else ""}, {pct}% lower')
            lead.append((pct / 10, f'price ({lo["model"]} is {money(lo, diff)} lower at our latest check)'))
    for key, label, low_good in (("swing_weight", "swing weight", True), ("twist_weight", "twist weight", False)):
        pairs = _cmp_labelled(A.get(key), B.get(key))
        if not pairs: continue
        da = sum(x for _, x, _ in pairs); db = sum(y for _, _, y in pairs)
        if da == db: continue
        txt = "; ".join(f'{k + ": " if k else ""}{x:g} vs {y:g}' for k, x, y in pairs)
        win_a = (da < db) if low_good else (da > db)
        (ra if win_a else rb).append(
            f'a {"lower" if low_good else "higher"} published {label} ({txt}, {A["model"]} first)'
            + (", which makers describe as easier to swing" if low_good else ", the figure makers use for stability on off-center hits"))
    for key, label, why in (("length", "length", "for reach"), ("width", "width", "for a wider hitting area side to side")):
        pairs = _cmp_labelled(A.get(key), B.get(key))
        if not pairs or all(x == y for _, x, y in pairs): continue
        big, small, rr = (A, B, ra) if pairs[0][1] > pairs[0][2] else (B, A, rb)
        rr.append(f'more published {label} ({big[key]} vs {small[key]}) {why}')
    for key, label in (("face", "face material"), ("core_material", "core material")):
        if A.get(key) and B.get(key) and A[key].lower() != B[key].lower():
            ra.append(f'a {A[key]} {label} (the {B["model"]} lists {B[key]})')
    for p, rr in ((A, ra), (B, rb)):
        h = ph(p)
        if h.get("sale") and h.get("compare_at"): rr.append(f'a model that was below its compare-at price ({money(p, h["compare_at"])}) at our last check')
    summary = ""
    if lead:
        lead.sort(key=lambda x: -x[0])
        summary = "The biggest published difference is " + lead[0][1] + (", then " + lead[1][1] if len(lead) > 1 else "") + "."
    elif not ra and not rb:
        same = []
        if A.get("weight") and A["weight"] == B.get("weight"): same.append(f'weight ({A["weight"]})')
        if A.get("core") and A["core"] == B.get("core"): same.append(f'core ({A["core"]})')
        if A.get("shape") and A["shape"] == B.get("shape"): same.append(f'shape ({A["shape"]})')
        if A["currency"] == B["currency"] and cur(A) == cur(B): same.append(f'latest maker price ({money(A, cur(A))})')
        gaps = [f'{p["model"]} has no published {f}' for p in (A, B) for f in ("weight", "shape") if not (p.get(f) or "").strip()]
        summary = ("In our file these two list the same " + ", ".join(same) + ". " if same else "Nothing in the published fields we track separates these two. ") + \
                  (" ".join(g + "." for g in gaps) + " " if gaps else "") + "The maker pages linked above are where the remaining differences (face, shape and feel details) are described."
    else:
        summary = "The published specs for these two are close; the differences below are small."
    return summary, ra, rb
def badge(ph, p=None):
    b = ""
    if ph.get("drop"): b += '<span class="tag b-drop">⬇ Price drop</span> '
    if ph.get("sale"): b += '<span class="tag b-sale">Sale</span> '
    if p is not None:
        if "power" in p["model"].lower() or p["model"] in ("Pressure X 8E", "LABS Project Boomstik", "Cannon XPP M1"): b += '<span class="tag b-power">Power</span> '
        if "control" in p["model"].lower(): b += '<span class="tag b-control">Control</span> '
    if ph.get("available") is False: b += '<span class="tag b-out">Unavailable</span>'
    return b
def make(page, e, fmt, buy, D, C, PD, R, P, X=None):
    import gift_pages  # holiday callout (lazy: gift_pages imports paddle_pages)
    X = X or {}
    import own_codes; OWN = own_codes.own_codes(C)  # our own affiliate codes (config.json OWN_CODES)
    NOAPPLY = "Volair doesn't tag this paddle as included in its discounts, so the code may not apply to it. Check the total before you pay."
    def owncall(p, js=True): return own_codes.callout(e, OWN[p["brand"]], js=js, note=NOAPPLY if p.get("code_excluded") else "", details=True) if p["brand"] in OWN else ""
    H = D("price_history.json").get("paddles", {})
    ph = lambda p: H.get(f'{p["brand"]} {p["model"]}', {})
    cur = lambda p: ph(p).get("current", p["price"])
    pros = P.get("pros", [])
    VS_SIZES = "(max-width:600px) calc(50vw - 110px), 194px"  # head-to-head photos: painted 44-183px on phones, 194px max (measured)
    HERO_SIZES = "(max-width:720px) calc(100vw - 100px), (max-width:1240px) 36vw, 440px"  # paddle page hero: painted 214-595px on phones, 256-440px wider (measured)
    def img(p, cls="", w=600, eager=False, hi=False, sizes="", ws=(300, 450, 600)):
        # w: pixel width asked from the maker's Shopify CDN (sized to the slot, ~2.4x for phones).
        # eager/hi: for above-the-fold images, skip lazy-loading so the main picture paints sooner (LCP).
        # sizes: upper bound of the painted width (card image box height, measured); adds a 300/450/600w srcset so most screens fetch a smaller file than 600w.
        u = ph(p).get("image")
        load = ('fetchpriority="high" ' if hi else "") + ("" if eager else 'loading="lazy" decoding="async" ')
        dim = f'width="{w}" height="{w}" ' if w <= 200 else ""  # top-5 thumbs sit in a fixed square box
        cdn = lambda n: e(u + ("&" if "?" in u else "?") + f"width={n}")
        ss = ('srcset="' + ", ".join(f"{cdn(n)} {n}w" for n in ws) + f'" sizes="{sizes}" ') if u and sizes and w == 600 else ""
        if u: return f'<img {load}{dim}{ss}src="{cdn(w)}" alt="{e(p["brand"])} {e(p["model"])} (image: {e(p["brand"])})">'
        return X.get("PADDLE_SVG", "")
    def credit(p): return f'<span class="credit">Image: {e(p["brand"])}</span>' if ph(p).get("image") else ""
    def pcard(p, why="", own=False):
        h = ph(p); was = f'<s>{money(p, h["compare_at"])}</s>' if h.get("sale") else ""
        return f'<div class="card pcard"><a class="pimg" href="{slug(p)}">{img(p, sizes="(max-width:600px) 62vw, (max-width:1280px) 250px, 180px")}<span class="badges">{badge(h, p)}</span>{credit(p)}</a><div class="body"><span class="brand">{e(p["brand"])}</span><h3><a href="{slug(p)}">{e(p["model"])}</a></h3><div class="meta">{" · ".join(x for x in [p["core"], p["shape"], p["weight"]] if x)}</div><div class="pp">{money(p, cur(p))}{was}</div>{f"<p class={chr(34)}meta{chr(34)}>{e(why)}</p>" if why else ""}{owncall(p, js=False) if own else ""}<div class="meta" style="margin-top:auto">{buy(p)}</div></div></div>' 
    PP = PD["paddles"]; by = {p["model"]: p for p in PP}
    base = C["BASE_URL"].rstrip("/")
    def absu(fn): return urls.canon(base, fn)
    def fresh_p(p):
        h = ph(p)
        return {"brand": p["brand"], "model": p["model"], "weight": p["weight"], "core": p["core"], "shape": p["shape"],
                "list": p["price"], "currency": p["currency"], "current": h.get("current"), "compare_at": h.get("compare_at"),
                "available": h.get("available"), "sale": h.get("sale"), "drop": h.get("drop"), "low": h.get("low"),
                "previous": h.get("previous"), "image": h.get("image") or ""}
    def product_node(p):
        h = ph(p)
        node = {"@type": "Product", "name": f'{p["brand"]} {p["model"]}', "brand": {"@type": "Brand", "name": p["brand"]},
                "category": "Pickleball paddle", "sku": slug(p)[:-5], "url": absu(slug(p)),
                "description": f'{p["brand"]} {p["model"]} pickleball paddle. Maker-listed weight: {p["weight"] or "not published"}. Core: {p["core"] or "not published"}. Shape: {p["shape"] or "not published"}.',
                "offers": {"@type": "Offer", "url": p["buy_url"], "priceCurrency": p["currency"], "price": f"{cur(p):.2f}",
                           "itemCondition": "https://schema.org/NewCondition"}}
        if h.get("available") is True: node["offers"]["availability"] = "https://schema.org/InStock"
        elif h.get("available") is False: node["offers"]["availability"] = "https://schema.org/OutOfStock"
        if h.get("image"): node["image"] = h["image"]
        return node
    def item_list(ps, name=None):
        node = {"@type": "ItemList", "numberOfItems": len(ps), "itemListElement": [
            {"@type": "ListItem", "position": i, "name": f'{p["brand"]} {p["model"]}', "url": absu(slug(p)), "item": product_node(p)}
            for i, p in enumerate(ps, 1)]}
        if name: node["name"] = name
        return node
    DISC = '<p class="disc">Some links are affiliate links. We may earn a commission at no extra cost to you. <a href="disclosure.html">Learn more</a>.</p>'
    SRC = f'<p class="meta">Specs and list prices come from the maker\'s own product page (retrieved {e(PD["retrieved"])}). The current price comes from our latest check of the maker page (date shown above). Pros and cons are our own notes based on published specs. They are not lab or on-court test results.</p>'
    def pro_users(p):
        ks = keys(p); return [x for x in pros if x.get("paddle") and x["paddle"].lower().startswith(p["brand"].lower().split()[0]) and ks and any(re.search(k, x["paddle"], re.I) for k in ks)]
    def pricecell(p):
        h = ph(p); s = f'<b>{money(p, cur(p))}</b>'
        if h.get("compare_at") and h.get("sale"): s += f' <s class="meta">{money(p, h["compare_at"])}</s>'
        return s + " " + badge(h)
    def vlist(p):
        vs = videos(p, R)
        if not vs: return '<p class="meta">No matching reviewer videos in our feeds yet. They refresh daily.</p>'
        return "<ul>" + "".join(f'<li><a href="{e(v["link"])}" target="_blank" rel="noopener">{e(v["title"])}</a> <span class="meta">({e(v["channel"])}, {fmt(v["date"])})</span></li>' for v in vs) + "</ul>"
    EXTRA = [("face", "Face"), ("core_material", "Core material"), ("length", "Length"), ("width", "Width"), ("handle", "Handle"), ("grip", "Grip circumference"), ("swing_weight", "Swing weight"), ("twist_weight", "Twist weight"), ("note", "Note")]
    def spec_lab(k, lab):
        if k == "swing_weight":
            return f'<a href="guides/pickleball-swing-weight.html">{lab}</a>'
        return lab
    def specs(p): return f'<table><tr><th scope="row">Weight</th><td>{e(p["weight"]) or "not published"}</td></tr><tr><th scope="row">Core</th><td>{e(p["core"]) or "not published"}</td></tr><tr><th scope="row">Shape</th><td>{e(p["shape"]) or "not published"}</td></tr>{"".join(f'<tr><th scope="row">{spec_lab(k, lab)}</th><td>{e(p[k])}</td></tr>' for k, lab in EXTRA if p.get(k))}<tr><th scope="row">List price</th><td>{money(p)}</td></tr><tr><th scope="row">Latest price</th><td>{pricecell(p)}</td></tr></table>'
    def pc(p):
        a, b = notes(p, ph(p)); return f'<div class="grid proscons"><div class="card"><h3>👍 Pros</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in a)}</ul></div><div class="card"><h3>👎 Cons</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in b)}</ul></div></div>'
    # Thumb-friendly "save money" row on every paddle page (social visitors land here on phones):
    # the brand's codes page (count from data/discount-codes.json), the price tracker and today's deals.
    DCODES = D("discount-codes.json").get("codes", [])
    ncodes = {}
    for c in DCODES: ncodes[c["brand"]] = ncodes.get(c["brand"], 0) + 1
    def saverow(p):
        b = p["brand"]; n = ncodes.get(b, 0); s = re.sub(r"[^a-z0-9]+", "-", b.lower()).strip("-")
        code = "" if b in OWN else (f'<a class="hot" href="/discount-codes/{s}">🏷️ {n} {e(b)} code{"s" if n != 1 else ""}</a>' if n else '<a class="hot" href="/discount-codes">🏷️ Discount codes</a>')
        return f'<nav class="saverow" aria-label="Ways to save">{code}<a href="price-tracker.html">📉 Price tracker</a><a href="deals.html">🔥 Deals</a></nav>'
    # comparisons: same brand, plus one cross-brand pair per brand combo that shares an elongated shape
    def shape_bucket(p):
        s = (p.get("shape") or "").lower()
        if "elongated" in s: return "elongated"
        if "hybrid" in s: return "hybrid"
        if "widebody" in s or "max" in s: return "wide"
        return ""
    def pair_key(a, b):
        x, y = sorted((a, b), key=lambda p: (p["brand"].lower(), p["model"].lower()))
        return (x["brand"], x["model"], y["brand"], y["model"])
    vs_pairs, seen_pairs = [], set()
    def add_pair(a, b):
        if a is b: return
        k = pair_key(a, b)
        if k in seen_pairs: return
        seen_pairs.add(k)
        left, right = (a, b) if (a["brand"], a["model"]) == (k[0], k[1]) else (b, a)
        vs_pairs.append((left, right))
    by_brand = {}
    for p in PP: by_brand.setdefault(p["brand"], []).append(p)
    for brand in sorted(by_brand):
        group = sorted(by_brand[brand], key=lambda p: p["model"].lower())
        for i in range(len(group)):
            for j in range(i + 1, len(group)): add_pair(group[i], group[j])
    elong = {}
    for p in PP:
        if shape_bucket(p) == "elongated": elong.setdefault(p["brand"], []).append(p)
    elong_brands = sorted(elong)
    for i in range(len(elong_brands)):
        for j in range(i + 1, len(elong_brands)):
            a = sorted(elong[elong_brands[i]], key=lambda p: p["model"].lower())[0]
            b = sorted(elong[elong_brands[j]], key=lambda p: p["model"].lower())[0]
            add_pair(a, b)
    if len(vs_pairs) > 70: vs_pairs = vs_pairs[:70]
    # Forced SEO pairs the one-per-brand-combo elongated matcher does not emit.
    def paddle_named(brand, model):
        hits = [p for p in PP if p["brand"] == brand and p["model"] == model]
        return hits[0] if hits else None
    _force_boom = paddle_named("Selkirk", "LABS Project Boomstik")
    _force_perseus = paddle_named("JOOLA", "Perseus Pro V")
    if _force_boom and _force_perseus:
        add_pair(_force_perseus, _force_boom)
    # paddle detail pages (built after the pair list so each one links to its own head-to-head pages)
    vs_of = {}
    for A, B in vs_pairs:
        fn = "vs-" + slug(A)[7:-5] + "-vs-" + slug(B)[7:-5] + ".html"
        vs_of.setdefault(id(A), []).append((fn, B)); vs_of.setdefault(id(B), []).append((fn, A))
    def vsrow(p):
        ls = vs_of.get(id(p), [])[:6]
        if not ls: return ""
        return f'<h2>Compare {e(p["model"])} head to head</h2><nav class="saverow" aria-label="Head-to-head comparisons">' + "".join(f'<a href="{fn}">⚔️ vs {e(o["model"] if o["brand"] == p["brand"] else o["brand"] + " " + o["model"])}</a>' for fn, o in ls) + '</nav>'
    # Dec 15, 2026: each paddle page links to the best-of lists it appears on (brand list, 16mm, elongated, foam...).
    # Those lists are built further down, so detail pages are written after them; lst() records membership in on_list.
    detail_pages, on_list = [], {}
    def onlists(p):
        ls = on_list.get(id(p), [])
        if not ls: return ""
        return (f'<h2>Lists that include the {e(p["model"])}</h2><nav class="saverow" aria-label="Best-of lists with this paddle">'
                + "".join(f'<a href="{fn}">📋 {e(t)}</a>' for fn, t in ls) + '</nav>')
    for p in PP:
        users = pro_users(p)
        pu = ("<h2>Pros who use it</h2><ul>" + "".join(f'<li><a href="{e(x["profile"])}" target="_blank" rel="noopener">{e(x["name"])}</a> ({e(x["paddle"])}, per PPA profile)</li>' for x in users) + "</ul>") if users else ""
        h = ph(p); was = f'<s>{money(p, h["compare_at"])}</s>' if h.get("sale") else ""
        hero = f'<section class="phero"><div class="img" style="position:relative">{img(p, eager=True, hi=True, sizes=HERO_SIZES)}{credit(p)}</div><div><span class="eyebrow"><i></i>{e(p["brand"])}</span><h1>{e(p["brand"])} {e(p["model"])}</h1><p>{badge(h, p)}</p><div class="price">{money(p, cur(p))}{was}</div><p class="meta">{price_checked(h.get("checked",""), fmt, e, label="Maker price checked")} Lowest we\'ve seen: {money(p, h.get("low", cur(p)))}.</p>{owncall(p)}<div class="ctas"><a class="btn" href="{e(p["buy_url"])}" rel="sponsored nofollow noopener" target="_blank">Check price at {e(p["brand"])} →</a><a class="btn ghost" href="compare.html">Compare</a></div>{saverow(p)}<p class="meta">Where to buy: {buy(p)} · <a href="{e(p["source_url"])}" target="_blank" rel="noopener">Maker spec page</a></p></div></section>'
        detail_pages.append(lambda p=p, hero=hero, pu=pu: page(slug(p), f'{p["brand"]} {p["model"]}', f'{hero}{DISC}{SRC}<h2>Maker-listed specs</h2><div class="tbl">{specs(p)}</div>{onlists(p)}<h2>Notes from those specs</h2><p class="meta">The notes below describe the published spec fields. DropThePickle has not playtested this paddle.</p>{pc(p)}{pu}<h2>Reviewer videos</h2>{vlist(p)}{gift_pages.holiday_note("paddle")}{vsrow(p)}<p class="ll1"><a href="compare.html">Compare paddles →</a></p>',
             f'{p["brand"]} {p["model"]} specs, maker price and links to independent reviewer videos. No DropThePickle rating.',
             fresh=fresh_p(p), schema=[product_node(p)], image=ph(p).get("image") or None))
    vs_links = []
    for A, B in vs_pairs:
        fn = "vs-" + slug(A)[7:-5] + "-vs-" + slug(B)[7:-5] + ".html"; t = f'{A["brand"]} {A["model"]} vs {B["brand"]} {B["model"]}'
        def win(k, A=A, B=B):
            if k == "Latest price" and A["currency"] == B["currency"] and cur(A) != cur(B): return "A" if cur(A) < cur(B) else "B"
            if k == "List price" and A["currency"] == B["currency"] and A["price"] != B["price"]: return "A" if A["price"] < B["price"] else "B"
            if k == "Core" and len(cores(A)) != len(cores(B)) and cores(A) and cores(B): return "A" if len(set(cores(A))) > len(set(cores(B))) else "B"
            return ""
        rows = "".join(f'<tr><th scope="row">{k}</th><td class="{"win" if win(k)=="A" else ""}">{f(A)}</td><td class="{"win" if win(k)=="B" else ""}">{f(B)}</td></tr>' for k, f in [("Weight", lambda p: e(p["weight"]) or "not published"), ("Core", lambda p: e(p["core"]) or "not published"), ("Shape", lambda p: e(p["shape"]) or "not published"), ("List price", money), ("Latest price", pricecell), ("Price checked", lambda p: e((ph(p).get("checked") or "not recorded")[:10])), ("Maker spec page", lambda p: f'<a href="{e(p["source_url"])}" target="_blank" rel="noopener">Maker page</a>' if p.get("source_url") else "not recorded"), ("Buy", buy)])
        diff = []
        ca, cb = cores(A), cores(B)
        if ca and cb and set(ca) != set(cb): diff.append(f'Core options differ: {A["model"]} lists {A["core"]}; {B["model"]} lists {B["core"]}.')
        if (A.get("shape") or "") != (B.get("shape") or ""): diff.append(f'Shape field: {A["model"]} is {A["shape"] or "not stated"}; {B["model"]} is {B["shape"] or "not stated"}.')
        if A["currency"] == B["currency"] and cur(A) != cur(B): lo, hi = (A, B) if cur(A) < cur(B) else (B, A); diff.append(f'{lo["model"]} is {money(lo, abs(cur(A) - cur(B)))} lower at the latest checked maker price than {hi["model"]}.')
        if A["weight"] == B["weight"] and A["weight"]: diff.append("The published weight text is identical.")
        same = []
        if A["brand"] == B["brand"]: same.append(f'same brand ({A["brand"]})')
        if shape_bucket(A) and shape_bucket(A) == shape_bucket(B): same.append(f'shape field includes {shape_bucket(A)}')
        seo = VS_SEO.get(fn)
        st = seo.get("title") if isinstance(seo, dict) else (seo[0] if seo else None)
        custom_h1 = seo.get("h1") if isinstance(seo, dict) else None
        vh = f'<section class="pagehead"><span class="eyebrow"><i></i>Head to head</span><h1 style="margin-top:.7rem">{e(custom_h1 or t)}</h1><div class="vshead"><div><a class="vsimg" href="{slug(A)}">{img(A, eager=True, sizes=VS_SIZES, ws=(200, 300, 450, 600))}</a><h3>{e(A["model"])}</h3><div class="price" style="font-size:1.6rem">{money(A, cur(A))}</div></div><div class="vsbadge">VS</div><div><a class="vsimg" href="{slug(B)}">{img(B, eager=True, sizes=VS_SIZES, ws=(200, 300, 450, 600))}</a><h3>{e(B["model"])}</h3><div class="price" style="font-size:1.6rem">{money(B, cur(B))}</div></div></div></section>'
        body = f'{vh}{DISC}{SRC}<p class="meta">The table is maker facts: published specs, the list price, and the latest checked maker price with its check date. Highlighted cells are the lower maker price or more listed core thicknesses. That highlight is not a playtest result and not a performance ranking.</p><h2>Maker facts side by side</h2><div class="tbl vs"><table><tr><th></th><th><a href="{slug(A)}">{e(A["model"])}</a></th><th><a href="{slug(B)}">{e(B["model"])}</a></th></tr>{rows}</table></div><h2>Differences in the published specs</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in diff) or "<li>The published spec fields shown here match.</li>"}</ul>'
        vsum, va, vb = verdict(A, B, cur, ph, money)
        def why(p, rs, other):
            if rs: return f'<li><b>Pick the {e(p["model"])}</b> if you want {"; ".join(e(r) for r in rs)}.</li>'
            return f'<li><b>{e(p["model"])}</b>: no edge over the {e(other["model"])} in these published fields.</li>'
        body += (f'<h2>Which one fits you</h2><p>{e(vsum)}</p>{f"<ul>{why(A, va, B)}{why(B, vb, A)}</ul>" if (va or vb) else ""}'
                 '<p class="meta">This verdict is read from the maker-published specs and our dated maker price checks above. It is not a playtest or a rating.</p>')
        for p in (A, B): body += f'<h2>{e(p["model"])}: notes from the specs</h2>{pc(p)}<h3>Reviewer videos</h3>{vlist(p)}'
        body += '<p class="meta">The notes under each model are our reading of those published fields. They are not lab or on-court test results.</p>'
        for ob in dict.fromkeys(x["brand"] for x in (A, B) if x["brand"] in OWN):  # our own code for a brand in this pair, once per brand
            ex = [x["model"] for x in (A, B) if x["brand"] == ob and x.get("code_excluded")]
            body += f'<h2>{e(ob)} promo code</h2>' + own_codes.callout(e, OWN[ob], js=True, note=(f"{ex[0]}: " + NOAPPLY) if ex else "", details=True)
        extra_schema = []
        if isinstance(seo, dict):
            # Per-page SERP polish only (at-a-glance, dated price line, FAQs, paddle + codes links).
            def _chk(p):
                return (ph(p).get("checked") or "not recorded")[:10]
            def _when(p):
                return fmt(_chk(p)) if _chk(p) != "not recorded" else "not recorded"
            def _price(p):
                h = ph(p)
                s = f'{money(p, cur(p))} (checked {_when(p)})'
                if h.get("sale") and h.get("compare_at"):
                    s += f', below its compare-at {money(p, h["compare_at"])}'
                return s
            pa, pb = cur(A), cur(B)
            if A["currency"] == B["currency"] and pa != pb:
                lo, hi = (A, B) if pa < pb else (B, A)
                gap = money(lo, abs(pa - pb))
                cheaper = f'The {lo["model"]} is {gap} lower than the {hi["model"]} at that check.'
            elif A["currency"] == B["currency"]:
                cheaper = f'Both list the same latest checked maker price ({money(A, pa)}).'
            else:
                cheaper = "The two prices are in different currencies, so we do not subtract them."
            price_line = (f'At our latest maker-price check, the {A["brand"]} {A["model"]} is {_price(A)}, '
                          f'and the {B["brand"]} {B["model"]} is {_price(B)}. {cheaper}')
            same_bits = []
            if A.get("core") and A.get("core") == B.get("core"):
                same_bits.append(f'core {A["core"]}')
            if A.get("shape") and A.get("shape") == B.get("shape"):
                same_bits.append(f'shape {A["shape"]}')
            same_txt = ("Both list the same " + " and ".join(same_bits) + "." if same_bits
                        else "Published core and shape fields are in the table below.")
            glance = (
                '<h2>At a glance</h2><ul>'
                f'<li><b>Price:</b> {e(price_line)}</li>'
                f'<li><b>Published specs:</b> {e(same_txt)} Weight: {e(A["model"])} {e(A.get("weight") or "not published")}; '
                f'{e(B["model"])} {e(B.get("weight") or "not published")}.</li>'
                f'<li><b>From the file:</b> {e(vsum)} This is not a playtest or a rating.</li>'
                '</ul>'
            )
            # FAQs use only file facts (prices, check dates, published fields, existing verdict).
            an, bn = f'{A["brand"]} {A["model"]}', f'{B["brand"]} {B["model"]}'
            faqs = [
                (f"What is the difference between the {A['model']} and the {B['model']}?",
                 f"{vsum} {same_txt} The full published fields are in the table below. This is a spec comparison, not a playtest."),
                (f"How much is the {A['model']} vs the {B['model']}?",
                 price_line + " We only report the maker's own price from our latest check; we do not invent street or coupon prices."),
            ]
            VS_BOOM_PER = "vs-joola-perseus-pro-v-vs-selkirk-labs-project-boomstik.html"
            if fn == VS_BOOM_PER:
                boom, per = (A, B) if "Boomstik" in A["model"] else (B, A)
                faqs = [
                    ("What is the difference between the Boomstik and the Perseus Pro V?",
                     f"Published fields differ: the Perseus Pro V lists core {per['core']} and shape {per['shape']}; "
                     f"the Boomstik lists core {boom['core']} and shape {boom['shape']}. "
                     "Weights and dated prices are in the table. This is not a playtest."),
                    ("How much is the Boomstik vs the Perseus Pro V?",
                     f"At our latest maker-price check, the Boomstik was {_price(boom)}. The Perseus Pro V was {_price(per)}. "
                     "We only report the maker's own price from that check, not a street or coupon price."),
                    ("Is the Selkirk Boomstik the same as Boomstick?",
                     "Yes. The maker lists this paddle as the Selkirk LABS Project Boomstik (no c). Searches for Boomstick vs Perseus refer to the same model."),
                    ("Which should I buy, the Boomstik or the Perseus Pro V?",
                     f"Compare the published fields: Perseus Pro V lists core {per['core']} and shape {per['shape']}; "
                     f"Boomstik lists core {boom['core']}, shape {boom['shape']}, and a lower checked maker price. "
                     "Choose from those file facts. This is not a playtest or a rating."),
                ]
            elif "boomstik" in fn:
                faqs.insert(0, (
                    "Is the Selkirk Boomstik the same as Boomstick?",
                    "Yes. The maker lists this paddle as the Selkirk LABS Project Boomstik (no c). Searches for Omni vs Boomstick price refer to the same model."
                ))
                faqs = faqs[:3]
            else:
                faqs.append((
                    f"Which should I buy, the {A['model']} or the {B['model']}?",
                    (("Pick the " + A["model"] + " if you want " + "; ".join(va) + ". " if va else "")
                     + ("Pick the " + B["model"] + " if you want " + "; ".join(vb) + ". " if vb else "")
                     + "That reading comes from the published specs and our maker price checks. It is not a playtest or a rating.")
                ))
            faq_html = "<h2>Questions</h2>" + "".join(
                f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faqs)
            extra_schema.append({"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
            also = ""
            if fn == "vs-selkirk-omni-vs-selkirk-slk-era-power.html":
                also = ' Also see <a href="vs-selkirk-labs-project-boomstik-vs-selkirk-omni.html">Selkirk Omni vs Boomstik price and specs</a>.'
            elif fn == "vs-selkirk-labs-project-boomstik-vs-selkirk-omni.html":
                also = ' Also see <a href="vs-selkirk-omni-vs-selkirk-slk-era-power.html">Selkirk Era vs Omni</a> and <a href="vs-joola-perseus-pro-v-vs-selkirk-labs-project-boomstik.html">Boomstik vs Perseus Pro V</a>.'
            elif fn == "vs-joola-perseus-pro-v-vs-selkirk-labs-project-boomstik.html":
                also = (' Also see <a href="vs-selkirk-labs-project-boomstik-vs-selkirk-omni.html">Selkirk Omni vs Boomstik</a>, '
                        '<a href="vs-joola-hyperion-pro-v-vs-joola-perseus-pro-v.html">Perseus Pro V vs Hyperion Pro V</a>, '
                        '<a href="best-selkirk-paddles.html">best Selkirk paddles</a> and '
                        '<a href="best-joola-paddles.html">best JOOLA paddles</a>. '
                        'Codes: <a href="discount-codes/joola.html">JOOLA</a> · <a href="discount-codes/selkirk.html">Selkirk</a>.')
            more = (f'<p class="meta">Paddle pages: <a href="{slug(A)}">{e(an)}</a> · <a href="{slug(B)}">{e(bn)}</a>. '
                    f'Shopping? <a href="/discount-codes">Discount codes</a> · <a href="discount-codes/selkirk.html">Selkirk codes</a> · '
                    f'<a href="compare.html">All comparisons</a>.{also}</p>')
            body = body.replace(vh, vh + glance, 1)
            # Keep a short standalone price line just under the glance for the "omni vs boomstick price" query.
            body = body.replace(glance, glance + f'<p>{e(price_line)}</p>', 1)
            if fn == "vs-joola-perseus-pro-v-vs-selkirk-labs-project-boomstik.html":
                steps = (
                    '<h2>How to compare them</h2><ol>'
                    '<li>Read the at-a-glance prices and published specs above. Those figures come from our dated maker-page checks, not a playtest.</li>'
                    '<li>Use the table for weight, core, shape and the latest checked price side by side.</li>'
                    f'<li>Open the <a href="{slug(A)}">{e(an)}</a> and <a href="{slug(B)}">{e(bn)}</a> pages for full spec sheets and reviewer videos, or see <a href="best-selkirk-paddles.html">best Selkirk paddles</a>.</li>'
                    '</ol>'
                )
                body = body.replace(f'<p>{e(price_line)}</p>', f'<p>{e(price_line)}</p>' + steps, 1)
            body += more + faq_html
            # Tight query-matching meta; prices and dates come from the same check used in the body.
            def _short(p):
                h = ph(p)
                s = money(p, cur(p))
                if h.get("sale") and h.get("compare_at"):
                    s += f" (compare-at {money(p, h['compare_at'])})"
                return s
            dates = sorted({_chk(A), _chk(B)})
            when = fmt(dates[-1]) if dates and dates[-1] != "not recorded" else "our latest check"
            if fn == "vs-joola-perseus-pro-v-vs-selkirk-labs-project-boomstik.html":
                boom, per = (A, B) if "Boomstik" in A["model"] else (B, A)
                sd = (f"Boomstik vs Perseus Pro V: Selkirk LABS Project Boomstik {_short(boom)} vs "
                      f"JOOLA Perseus Pro V {_short(per)} "
                      f"at our {when} maker-price check, plus published specs. Not a playtest.")
            elif "boomstik" in fn:
                boom, omni = (A, B) if "Boomstik" in A["model"] else (B, A)
                sd = (f"Omni vs Boomstik price: Selkirk OMNI {_short(omni)} vs "
                      f"LABS Project Boomstik {_short(boom)} "
                      f"at our {when} maker-price check. Also searched as Boomstick. Not a playtest.")
            else:
                era, omni = (A, B) if "ERA" in A["model"].upper() else (B, A)
                sd = (f"Selkirk Era vs Omni: SLK ERA Power {_short(era)} vs OMNI {_short(omni)} "
                      f"at our {when} maker-price check, plus published specs side by side. Not a playtest.")
        else:
            sd = f"{t}: maker specs and latest checked prices for a same-category pair. No score or rating from us."
        page(fn, st or t, body, sd, raw_title=bool(st),
             fresh=[fresh_p(A), fresh_p(B), {"verdict": [vsum, va, vb]}], schema=[item_list([A, B]), *extra_schema],
             noindex=fn in NOINDEX_VS); vs_links.append((fn, t))
    # best-of lists
    usd = [p for p in PP if p["currency"] == "USD"]
    list_links = []
    def spec_table(ps, caption="Side-by-side maker specs. Not a playtest."):
        if not ps: return ""
        body_rows = []
        for p in ps:
            h = ph(p)
            src = f'<a href="{e(p["source_url"])}" target="_blank" rel="noopener">Maker page</a>' if p.get("source_url") else "not recorded"
            body_rows.append(f'<tr><th scope="row"><a href="{slug(p)}">{e(p["brand"])} {e(p["model"])}</a></th><td>{money(p, cur(p))}</td><td>{e((h.get("checked") or "")[:10])}</td><td>{e(p.get("weight") or "not published")}</td><td>{e(p.get("core") or "not published")}</td><td>{e(p.get("shape") or "not published")}</td><td>{src}</td></tr>')
        # Dec 14, 2026: on phones these 7 columns are 620-740px wide in a 338px box; .pin keeps the paddle name column
        # pinned on the left while the specs scroll sideways, so each row stays readable. Desktop unchanged.
        return '<div class="tbl pin"><table><caption>' + e(caption) + '</caption><thead><tr><th>Paddle</th><th>Latest maker price</th><th>Price checked</th><th>Weight</th><th>Core</th><th>Shape</th><th>Source</th></tr></thead><tbody>' + "".join(body_rows) + '</tbody></table></div>'
    def lst(title, fn, intro, items, why, *, groups=None, desc=None, extra="", extra_schema=None):
        schema = []
        if groups:
            ordered, blocks = [], []
            for heading, blurb, subset in groups:
                subset = list(subset)
                ordered.extend(subset)
                cards = "".join(pcard(p, why(p)) for p in subset) or "<p>No paddles in our database match this filter.</p>"
                table = spec_table(subset)
                blocks.append(f"<h2>{e(heading)}</h2><p>{blurb}</p>{table}<div class=\"grid\">{cards}</div>")
                if subset: schema.append(item_list(subset, heading))
            mid = "".join(blocks)
        else:
            ordered = sorted(items, key=lambda p: (p["brand"].lower(), p["model"].lower()))
            cards = "".join(pcard(p, why(p)) for p in ordered)
            mid = f'<p class="meta">Alphabetical by brand and model. The table is maker facts. It is not a performance ranking.</p>{spec_table(ordered)}<div class="grid">{cards or "<p>No paddles in our database match this filter.</p>"}</div>'
            if ordered: schema.append(item_list(ordered))
        if not desc:
            desc = f"{title}: spec filter of paddles in our database, using published maker specs and the latest checked maker price. Not a playtest or a scored ranking."
        schema += list(extra_schema or [])
        for p in ordered: on_list.setdefault(id(p), []).append((fn, title))
        # Dec 24, 2026: the /best-pickleball-paddles hub had few inbound body links. Each best-of list built by lst()
        # (every /best-* paddle list except the hub itself) now links it once, with a .saverow button (52px min tap target).
        hub_link = ('<div class="saverow">'
                    '<a href="best-pickleball-paddles.html">📋 Best pickleball paddles 2026 by category</a></div>')
        page(fn, title, f'<h1>{e(title)}</h1>{DISC}<p>{intro}</p>{hub_link}{own_codes.volair_link(OWN, "Looking at a Volair paddle?")}{SRC}{mid}{extra}',
             desc, fresh={"desc": desc, "rows": [fresh_p(p) for p in ordered]}, schema=schema or None); list_links.append((fn, title))
    beg = sorted([p for p in usd if cur(p) <= 200 and (cores(p) and max(cores(p)) >= 16 or re.search("hybrid|widebody|max", p["shape"], re.I))], key=cur)[:8]
    lst("Best pickleball paddles for beginners", "best-paddles-for-beginners.html", "Our beginner shortlist uses three spec rules: a price of $200 or less, plus a 16mm core option or a wider or hybrid face. Both are generally considered more forgiving. It's a starting point based on specs, not a test ranking.", beg,
        lambda p: "Budget-friendly with a forgiving spec profile: " + ", ".join(x for x in [p["core"], p["shape"]] if x) + ".")
    pw = [p for p in PP if "power" in p["model"].lower() or p["model"] in ("Pressure X 8E", "LABS Project Boomstik", "Cannon XPP M1")]
    pw_intro = (
        "These are paddles their makers market for power, or that the reviewers in our feeds cover as power paddles. "
        "The list is alphabetical, not a price or performance ranking. Elongated shapes add leverage on drives and serves. "
        "Two Selkirk models on this list, the SLK ERA Power and the LABS Project Boomstik, also have head-to-head pages against the OMNI: "
        '<a href="vs-selkirk-omni-vs-selkirk-slk-era-power.html">Selkirk Era vs Omni</a> and '
        '<a href="vs-selkirk-labs-project-boomstik-vs-selkirk-omni.html">Selkirk Omni vs Boomstik price and specs</a>. '
        'For a cross-brand look at the Boomstik, see <a href="vs-joola-perseus-pro-v-vs-selkirk-labs-project-boomstik.html">Boomstik vs JOOLA Perseus Pro V</a>.'
    )
    lst("Best pickleball paddles for power", "best-paddles-for-power.html", pw_intro, sorted(pw, key=cur),
        lambda p: "Marketed for power" + (" · elongated option for extra leverage" if "elongated" in p["shape"].lower() else "") + ".")
    ct = [p for p in PP if "control" in p["model"].lower() or (cores(p) and max(cores(p)) >= 16 and re.search("hybrid", p["shape"], re.I))]
    lst("Best pickleball paddles for control", "best-paddles-for-control.html", "These are paddles their makers market for control, plus 16mm+ hybrids. Thicker cores are generally described as softer and more controlled. The list is alphabetical, not a price or performance ranking.", sorted(ct, key=cur),
        lambda p: "Control-leaning spec: " + ", ".join(x for x in [p["core"], p["shape"]] if x) + ".")
    def listed(p):
        bits = []
        if p.get("core"): bits.append(f"{p['core']} core")
        if p.get("shape"): bits.append(f"{p['shape']} shape")
        if p.get("weight"): bits.append(f"weight {p['weight']}")
        return f"{p['brand']} lists " + ", ".join(bits) + "." if bits else f"{p['brand']} does not publish core, shape, or weight."
    mm16 = [p for p in PP if 16.0 in cores(p)]
    lst("Best 16mm paddles", "best-16mm-paddles.html", f"Filter: the core field lists 16mm ({len(mm16)} paddles). Models that also list other thicknesses stay in. This is not a ranking of how those paddles play.", mm16, listed)
    elongated = [p for p in PP if "elongated" in (p.get("shape") or "").lower()]
    lst("Best elongated paddles", "best-elongated-paddles.html", f"Filter: the shape field includes elongated ({len(elongated)} paddles). A blank shape is left out, even if another field mentions an elongated option. Not a ranking.", elongated, listed)
    tennis = [p for p in elongated if 16.0 in cores(p)]
    # Dec 16, 2026 intent pass: the title/H1 said only "Best for tennis players", with no "pickleball" or "paddles".
    lst("Best pickleball paddles for tennis players", "best-paddles-for-tennis-players.html", f"Filter only: the shape field includes elongated and the core field lists 16mm ({len(tennis)} paddles). Our database has no tennis-player field, so this is not a playtest ranking and not a claim about who should buy them.", tennis, listed,
        desc=f"Best pickleball paddles for tennis players: a spec filter of elongated 16mm paddles in our database ({len(tennis)} paddles), with published maker specs and the latest checked maker price. Not a playtest.")
    # Spin: grouped only by what each maker's own product page says about spin (read Nov 23, 2026). We do not measure spin.
    # USA Pickleball spin rate test (2,100 RPM cap for paddles submitted from Oct 1, 2026):
    # usapickleball.org/usap-news/equipment-news/update-regarding-the-usa-pickleball-spin-rate-test-and-implementation-timeline/
    SPIN_SURF = {
        "LUXX Control Air (InfiniGrit)": "Selkirk: InfiniGrit surface for \u201c3x longer-lasting spin than raw carbon paddles\u201d.",
        "Coral 16mm": "Six Zero: Diamond Tough surface for \u201cexceptional spin generation and long-term texture life\u201d; it says the finish outperforms traditional raw carbon by more than four times.",
        "Black Opal 14mm": "Six Zero: patent-pending Diamond Tough face, \u201cengineered to maintain its texture and feel longer\u201d; it lists \u201cElite spin\u201d and \u201cNo drop-off over time\u201d.",
        "Double Black Diamond Control": "Six Zero: T700 carbon with a \u201cpermanent textured surface\u201d that it says provides maximum spin.",
        "Axiom Elongated (Durable Grit)": "Engage: patent-pending Durable Grit carbon fiber surface \u201cfor exceptional long-lasting spin\u201d.",
        "Pressure X 8E": "Gearbox: SpinLock combines surface texture, \u201cfriction-renewing particles\u201d and core support; Gearbox says it is certified under the 2026 spin rate test.",
        "Cannon XPP M1": "Luzz: green silicon carbide grit on the carbon face \u201cfor heavy topspin and sharp slice\u201d.",
        "CMD EL 16mm": "Volair: licensed HexGrit surface, which it says holds its roughness longer than peel-ply carbon faces.",
        "CMD WB 16mm": "Volair: licensed HexGrit surface, which it says holds its roughness longer than peel-ply carbon faces.",
        "CMD HYB 16mm (Dylan Frazier)": "Volair: licensed HexGrit surface, which it says holds its roughness longer than peel-ply carbon faces.",
        "Perseus Pro V": "JOOLA: \u201cThe carbon friction surface ensures long-lasting spin\u201d.",
    }
    SPIN_CORE = {
        "CRBN¹ TruFoam Genesis": "CRBN: spin \u201cis largely generated by the core\u201d, so it says it fades less than spin from surface grit alone.",
        "CRBN³ TruFoam Waves": "CRBN: \u201cthe spin comes from the core rather than surface grit\u201d, using TruFoam\u2019s longer dwell time.",
        "CRBN¹ TruFoam Barrage": "CRBN: spin \u201cis generated through TruFoam\u2019s internal dynamics rather than surface grit alone\u201d.",
        "Bantam Jolt": "Paddletek: scored-core technology \u201cdesigned to deliver exceptional bite and spin\u201d.",
    }
    SPIN_OTHER = {
        "Ruby": "Six Zero: \u201cThe textured 3K weave surface\u201d gives \u201cphenomenal spin capabilities\u201d.",
        "Bantam TKO-C": "Paddletek: PT-700 unidirectional raw carbon fiber for \u201cmax power and spin capability\u201d.",
        "Tempest Wave Pro-C": "Paddletek: PT-700 raw carbon with its more forgiving Tempest core for \u201cboth control and max spin capability\u201d.",
        "Tempest Veyra": "Paddletek: \u201cplush, responsive feel with exceptional spin and precision\u201d.",
        "Pursuit Pro2 Elongated 16mm": "Engage: \u201cRaw Carbon Fiber surface for spin and control\u201d.",
        "X2 Elongated": "Engage: \u201cThe Most Powerful & Spin-Generating Paddle We\u2019ve Ever Built\u201d.",
        "GX2 Power Hybrid": "Gearbox: extended ball contact \u201calso enhances spin\u201d.",
        "SLK ERA Power": "Selkirk: \u201cIts dwell time and spin help you place the ball\u201d in the soft game.",
        "CTRL 1 Forza": "Volair: \u201ctop-tier spin while still being lightweight\u201d, with an aramid fiber face.",
        "CTRL 2 Forza": "Volair: \u201ctop-tier spin while still being lightweight\u201d, with an aramid fiber face.",
    }
    SPIN_WHY = {**SPIN_SURF, **SPIN_CORE, **SPIN_OTHER}
    spin_by = lambda d: sorted([p for p in PP if p["model"] in d], key=lambda p: (p["brand"].lower(), p["model"].lower()))
    s_surf, s_core, s_other = spin_by(SPIN_SURF), spin_by(SPIN_CORE), spin_by(SPIN_OTHER)
    SPIN_USAP = "https://usapickleball.org/usap-news/equipment-news/update-regarding-the-usa-pickleball-spin-rate-test-and-implementation-timeline/"
    spin_faq = [
        ("What gives a pickleball paddle more spin?",
         "Makers credit two things. Most point to the face: grit, raw carbon or a textured weave that grips the ball. CRBN says its foam core generates spin through longer dwell time, and Paddletek credits the scored core of the Bantam Jolt. These are the makers\u2019 claims. We have not measured spin on any paddle."),
        ("Is there a limit on paddle spin?",
         "Yes, for new paddles. USA Pickleball says that beginning October 1, 2026, all paddles submitted for certification must measure 2,100 RPM or less on its Spin Rate Test. The old upper limits on surface roughness and coefficient of friction became a measurement of record. Paddles certified earlier must meet the standards in effect when they were certified."),
        ("Which paddle here says it passed the 2026 spin rate test?",
         "The Gearbox Pressure X 8E. Gearbox says it is USA Pickleball approved and certified under the 2026 spin rate test. The other makers on this list do not mention the spin rate test on the product pages we read."),
        ("Does paddle grit wear off?",
         "Makers say ordinary textures do. Volair says traditional peel-ply carbon faces lose texture over time. Selkirk claims 3x longer-lasting spin than raw carbon for InfiniGrit, and Six Zero says its Diamond Tough finish outperforms traditional raw carbon by more than four times. Those are maker claims, not our tests."),
        ("Is this a ranking?",
         "No. It lists the paddles in our database whose makers make a spin claim, grouped by where the maker says the spin comes from, with the latest maker price we checked. It is not a playtest or a spin measurement."),
    ]
    spin_left = sorted(p["brand"] + " " + p["model"] for p in PP if p["model"] not in SPIN_WHY)
    spin_extra = (
        '<h2>How we built this list</h2><p>We read the product page for every paddle in our database on November 23, 2026 and kept the ones whose maker makes a specific spin claim. Each paddle is grouped by where the maker says its spin comes from, and the card quotes or closely paraphrases the maker. '
        + f'{len(spin_left)} paddles in our database are left off because their product pages make no specific spin claim. That is not a judgment of how they play.</p>'
        + f'<h2>The 2026 spin rule</h2><p>Spin is now capped by a direct test. <a href="{SPIN_USAP}" target="_blank" rel="noopener">USA Pickleball</a> says that from October 1, 2026, every paddle submitted for certification must measure 2,100 RPM or less on its Spin Rate Test, built with Image Systems. Surface roughness and friction are still measured, but only as a measurement of record. Paddles certified before then are held to the standards in effect at the time. Check the <a href="https://equipment.usapickleball.org/paddle-list/" target="_blank" rel="noopener">USA Pickleball approved paddle list</a> if you play sanctioned events.</p>'
        + '<p>Spin also depends on the swing. A heavier or longer paddle changes how fast you can brush the ball, so compare the <a href="guides/pickleball-swing-weight.html">swing weight guide</a> and <a href="guides/paddle-weight-and-core.html">paddle weight and core</a>. For lists by other traits, see <a href="best-paddles-for-control.html">control paddles</a>, <a href="best-paddles-for-power.html">power paddles</a> and <a href="best-full-foam-paddles.html">full foam paddles</a>.</p>'
        + '<h2>Before you buy</h2><p>Check <a href="/discount-codes">pickleball discount codes</a> for Selkirk, Six Zero, Engage, Gearbox, Paddletek, Luzz, CRBN and Volair, and see <a href="deals.html">current paddle deals</a> for maker-site price drops. Not sure what you need? Take the <a href="paddle-quiz.html">paddle quiz</a>.</p>'
        + '<h2>Spin paddle FAQ</h2>' + "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in spin_faq)
    )
    spin_schema = [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in spin_faq]}]
    spin_intro = (f"These are the {len(s_surf) + len(s_core) + len(s_other)} paddles in our database whose makers make a specific spin claim on their own product pages, grouped by where the maker says the spin comes from: a durable grit or textured surface, the core, or the face material in general. "
                  "Claims and prices come from each brand's product page. We have not measured spin, so this is not a playtest or a spin ranking.")
    lst("Best pickleball paddles for spin (2026)", "best-paddles-for-spin.html", spin_intro, s_surf + s_core + s_other,
        lambda p: SPIN_WHY.get(p["model"], ""),
        groups=[("Durable grit or textured surface, per the maker", "The maker names a grit, texture or surface technology and says it holds spin longer.", s_surf),
                ("Spin from the core, per the maker", "The maker credits the core, not just the surface, for spin.", s_core),
                ("Other maker spin claims", "The maker pitches spin from a raw carbon, textured or aramid face, or from feel and dwell time.", s_other)],
        desc=("Best pickleball paddles for spin in 2026: Selkirk InfiniGrit, Six Zero Diamond Tough, Engage Durable Grit, Gearbox SpinLock, Volair HexGrit, CRBN TruFoam and more, "
              "grouped by each maker's spin claim, plus the 2,100 RPM rule. Not a playtest."),
        extra=spin_extra, extra_schema=spin_schema)
    # Full foam: grouped only by what each maker's own product page says about the core (checked Nov 19, 2026).
    # Tier 1 = the maker says 100% foam. Tier 2 = the maker names the core material as foam (often with an EVA/foam ring).
    FOAM_100 = {
        "CRBN¹ TruFoam Genesis": "CRBN: \u201c100% foam core\u201d, \u201cno honeycomb\u201d (it calls this Gen-4).",
        "CRBN³ TruFoam Waves": "CRBN: \u201c100% foam core\u201d, \u201cno honeycomb\u201d (Gen-4).",
        "CRBN¹ TruFoam Barrage": "CRBN: \u201c100% TruFoam Floating Core\u201d, multi-density, with a carbon-reinforced frame.",
        "X2 Elongated": "Engage: \u201c100% foam architecture\u201d with a quad-density foam core and an EVA foam ring.",
    }
    FOAM_CORE = {
        "OMNI": "Selkirk lists the core material as PureFoam: a PureFoam center and PureFoam ring inside an EVA Power Ring.",
        "LABS Project Boomstik": "Selkirk: BoomCore, \u201cPureFoam surrounded by an EVA Power Ring\u201d.",
        "Black Opal 14mm": "Six Zero: \u201cG4 Aerospace Solid Foam Core\u201d (14mm only).",
        "Coral 16mm": "Six Zero: \u201cTectonic Core with ProPulsion Foam\u201d.",
        "Honeyfoam TKO-X": "Paddletek: three-foam Honeyfoam core, an EPP foam core with EVA foam and a foam perimeter ring.",
        "Bantam Jolt": "Paddletek: FlexCore, \u201can EPP foam core with a precision-scored grid pattern\u201d.",
        "Cannon XPP M1": "Luzz: \u201cGen4 XPOP foam core\u201d, a modified foam made for rebound.",
        "CMD EL 16mm": "Volair: \u201cFull Floating EPP Foam Core\u201d surrounded by EVA foam.",
        "CMD WB 16mm": "Volair: \u201cFull Floating EPP Foam Core\u201d surrounded by EVA foam.",
        "CMD HYB 16mm (Dylan Frazier)": "Volair: \u201cFull Floating EPP Foam Core\u201d surrounded by EVA foam.",
    }
    FOAM_WHY = {**FOAM_100, **FOAM_CORE}
    byname = {p["model"]: p for p in PP}
    f100 = [byname[m] for m in FOAM_100 if m in byname]
    fcore = sorted([byname[m] for m in FOAM_CORE if m in byname], key=lambda p: (p["brand"].lower(), p["model"].lower()))
    def plink(model, label=None):
        p = byname.get(model)
        return f'<a href="{slug(p)}">{e(label or (p["brand"] + " " + p["model"]))}</a>' if p else e(label or model)
    not_full = (
        '<h2>Foam-enhanced, not full foam</h2>'
        '<p>These makers also mention foam, but on their own pages the main core is still honeycomb or polymer, with foam at the edges or walls. They are left off the list above.</p><ul>'
        f'<li>{plink("SLK ERA Power")}: Selkirk lists \u201cPolypropylene surrounded by EVA Foam\u201d.</li>'
        f'<li>{plink("Mach 1 Forza")} and {plink("Mach 2 Forza", "Mach 2 Forza")}: Volair lists \u201cPolypropylene Honeycomb, Foam Walls\u201d.</li>'
        f'<li>{plink("Axiom Elongated (Durable Grit)")}: Engage lists an \u201cOptimized Polymer Core with Dual Foam Wall Construction\u201d.</li>'
        f'<li>{plink("Ruby")}: Six Zero lists a \u201cpremium honeycomb polymer\u201d core.</li>'
        '</ul>'
    )
    foam_faq = [
        ("What is a full foam pickleball paddle?",
         "It is a paddle whose core is made of foam instead of a polypropylene honeycomb. CRBN, for example, calls its TruFoam paddles a \u201c100% foam core\u201d with \u201cno honeycomb\u201d and labels them Gen-4, versus Gen-3 paddles that add foam to a honeycomb core. Makers use different words, so this page quotes each one."),
        ("Which paddles on this list do the makers call 100% foam?",
         "CRBN\u00b9 TruFoam Genesis, CRBN\u00b3 TruFoam Waves and CRBN\u00b9 TruFoam Barrage (CRBN) and the Engage X2 Elongated (Engage). The other paddles have a core the maker names as foam, often with an EVA or foam ring, but the maker does not use the words 100% foam."),
        ("Are full foam paddles legal for tournaments?",
         "Foam is not banned. Approval is per model. CRBN's pages for Genesis, Waves and Barrage list USA Pickleball and UPA-A approval. For any other paddle, check the maker page and the USA Pickleball approved paddle list before a sanctioned event."),
        ("Do foam core paddles avoid core crush?",
         "Some makers say so. CRBN says its TruFoam paddles have no core crush and no break-in period, and Selkirk says the same of the Boomstik's BoomCore. Those are maker claims. We have not tested them. See our guide to core crush signs if your paddle feels dead."),
        ("Is this a ranking?",
         "No. Paddles are grouped by what each maker's product page says about the core, then listed with the latest maker price we checked. It is not a playtest or a scored ranking."),
    ]
    foam_extra = (
        '<h2>How we built this list</h2><p>We read the core description on each maker\'s own product page on November 19, 2026, and grouped the paddles in our database by that wording. Weights, shapes and prices in the tables come from the same maker pages and our latest price check. A paddle can play very differently from its spec sheet, so pair this with the <a href="guides/pickleball-swing-weight.html">swing weight guide</a> and <a href="guides/paddle-weight-and-core.html">paddle weight and core</a>.</p>'
        + not_full
        + '<h2>Before you buy</h2><p>Check <a href="/discount-codes">pickleball discount codes</a> for CRBN, Selkirk, Six Zero, Paddletek, Engage, Luzz and Volair, and see <a href="deals.html">current paddle deals</a> for maker-site price drops. Not sure a foam paddle is right? Take the <a href="paddle-quiz.html">paddle quiz</a> or read <a href="guides/is-my-paddle-dead.html">is my paddle dead?</a></p>'
        + '<h2>Full foam paddle FAQ</h2>' + "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in foam_faq)
    )
    foam_schema = [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in foam_faq]}]
    foam_intro = (f"Full foam paddles replace the usual polypropylene honeycomb core with foam. This list covers the {len(f100) + len(fcore)} paddles in our database whose makers describe the core itself as foam, split into two groups by the maker's own wording. "
                  "Quotes, specs and prices come from each brand's product page. It is not a playtest or a performance ranking.")
    lst("Best full foam pickleball paddles (2026)", "best-full-foam-paddles.html", foam_intro, f100 + fcore,
        lambda p: FOAM_WHY.get(p["model"], ""),
        groups=[("Makers say 100% foam", "The maker's own page uses the words 100% foam for the core.", f100),
                ("Foam core, per the maker", "The maker names the core material as foam, often with an EVA or foam ring, but does not say 100% foam.", fcore)],
        desc=("Best full foam pickleball paddles for 2026: CRBN TruFoam, Engage X2, Selkirk Boomstik and OMNI, Six Zero, Paddletek, Luzz and Volair CMD, "
              "grouped by each maker's own core wording, with latest maker prices. Not a playtest."),
        extra=foam_extra, extra_schema=foam_schema)
    # Lightweight: lightest published weight option at or under 7.8 oz, which is the top of Pickleball Central's
    # "Lightweight: 7.6 - 7.8" static-weight band (pickleballcentral.com/paddle-guide, read Nov 20, 2026). Maker weights re-read Nov 20, 2026.
    LIGHT_WHY = {
        "CMD EL 16mm": "Volair lists a 7.8 oz static weight, its only published weight.",
        "CMD WB 16mm": "Volair lists a 7.8 oz static weight, its only published weight.",
        "SLK HALO Power": "Selkirk lists a 7.7 - 8.0 oz weight range, so only the lighter end is in the 7.6 - 7.8 band.",
        "Double Black Diamond Control": "Six Zero sells a light-weight edition at 7.7 to 7.9 oz, next to standard (8.0-8.2) and pro-weight (8.3-8.5) editions.",
        "Bantam TKO-C": "Paddletek lists a 7.7 - 8.1 oz static weight.",
        "Tempest Wave Pro-C": "Paddletek lists a 7.8 - 8.2 oz static weight.",
        "Pro 1": "Volair lists 7.8 oz average for the 14mm and 8.1 oz for the 16mm.",
        "Pro 2": "Volair lists 7.7 oz average for the 14mm and 8 oz for the 16mm.",
        "Mach 2 Forza": "Volair lists 7.7 oz average for the 14mm and 8 oz for the 16mm.",
        "Mach 2": "Volair lists 7.8 oz average for the 14mm and 8.1 oz for the 16mm.",
    }
    def oz(p):
        return [float(x) for x in re.findall(r"(\d+(?:\.\d+)?)", p.get("weight") or "") if 6 < float(x) < 10]
    light = [p for p in PP if oz(p) and min(oz(p)) <= 7.8]
    light_all = sorted([p for p in light if max(oz(p)) <= 7.8], key=lambda p: (p["brand"].lower(), p["model"].lower()))
    light_some = sorted([p for p in light if max(oz(p)) > 7.8], key=lambda p: (min(oz(p)), p["brand"].lower(), p["model"].lower()))
    light_faq = [
        ("What weight counts as a lightweight pickleball paddle?",
         "There is no official cutoff, and charts disagree. Pickleball Central's paddle guide calls 7.5 oz and under featherweight, 7.6 to 7.8 oz lightweight, 7.9 to 8.2 oz mid-weight and 8.3 oz and over heavyweight. This page uses its 7.8 oz top end."),
        ("Which paddles here are light in every version?",
         "The Volair CMD EL 16mm and CMD WB 16mm. Volair publishes one static weight for each, 7.8 oz. The other paddles reach 7.8 oz or less only in a lighter version, such as a 14mm core, a light-weight edition or the low end of a weight range."),
        ("Is a lighter paddle better for doubles?",
         "Selkirk says its lightweight models allow quicker hands at the net, its midweight models generate more power, and that many players choose a lightweight paddle for doubles and a midweight paddle for singles. That is the maker's guidance, not a test by us."),
        ("Does a light static weight mean a light swing?",
         "Not always. Static weight is what the paddle weighs on a scale. Swing weight also depends on where the weight sits, so a long, head-heavy paddle can swing heavier than its static weight suggests. See our swing weight guide."),
        ("Is this a ranking?",
         "No. It is a filter of the paddles in our database by each maker's published weight, listed with the latest maker price we checked. It is not a playtest or a scored ranking."),
    ]
    light_extra = (
        '<h2>How we built this list</h2><p>We re-read the published weight on each maker\'s product page on November 20, 2026 and kept every paddle in our database whose lightest listed option is 7.8 oz or less, the top of the lightweight band in <a href="https://pickleballcentral.com/paddle-guide/" target="_blank" rel="noopener">Pickleball Central\'s paddle guide</a>. Makers mix static weight, average weight and ranges, and we show their wording as published. '
        + f'Just over the line: the {plink("CMD HYB 16mm (Dylan Frazier)", "Volair CMD HYB 16mm")} at 7.85 oz static and the {plink("Glider 2026 Hybrid", "Luzz Glider 2026 Hybrid")} at 7.94 oz average. Several paddles in our database have no published weight and are left out.</p>'
        + '<p>Light is not automatically better. Pickleball Central notes that a paddle that is too light can cost power and stability. Pair this list with the <a href="guides/pickleball-swing-weight.html">swing weight guide</a> and <a href="guides/paddle-weight-and-core.html">paddle weight and core</a>, and see <a href="best-paddles-for-tennis-players.html">elongated 16mm paddles</a> if you want reach more than hand speed.</p>'
        + '<h2>Before you buy</h2><p>Check <a href="/discount-codes">pickleball discount codes</a> for Volair, Selkirk, Six Zero and Paddletek, and see <a href="deals.html">current paddle deals</a> for maker-site price drops. Not sure what weight suits you? Take the <a href="paddle-quiz.html">paddle quiz</a>.</p>'
        + '<h2>Lightweight paddle FAQ</h2>' + "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in light_faq)
    )
    light_schema = [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in light_faq]}]
    light_intro = (f"These are the {len(light)} paddles in our database whose makers publish a weight of 7.8 oz or less for at least one version. "
                   "That is the lightweight band (7.6 to 7.8 oz) in Pickleball Central's paddle guide. None of them is under 7.6 oz, and most are light only in a 14mm or light-weight edition. "
                   "Weights and prices come from each brand's product page. It is not a playtest or a performance ranking.")
    lst("Best lightweight pickleball paddles (2026)", "best-lightweight-paddles.html", light_intro, light_all + light_some,
        lambda p: LIGHT_WHY.get(p["model"], "Maker weight: " + (p.get("weight") or "not published") + "."),
        groups=[("Light in every published version", "The maker publishes a single weight, and it is 7.8 oz or less.", light_all),
                ("Light in its lightest version", "A 14mm core, a light-weight edition or the low end of the maker's range is 7.8 oz or less. Heavier versions are also sold. Sorted lightest first.", light_some)],
        desc=("Lightweight pickleball paddles for 2026 at 7.8 oz or less by maker-published weight: Volair, Selkirk HALO Power, Six Zero, Paddletek. "
              "Latest maker prices. Not a playtest."),
        extra=light_extra, extra_schema=light_schema)
    # Intermediate: Growth-approved target "best pickleball paddles for intermediate players" (approved 2026-12-17).
    # Four published-spec rules, no playtest: a hybrid or widebody face option (Selkirk points beginners and intermediates
    # to its Widebody shape; quoted in our elongated vs standard guide, read Dec 14, 2026), a 16mm core option, a maker
    # weight touching Pickleball Central's 7.9 - 8.2 oz mid-weight band (pickleballcentral.com/paddle-guide, read Nov 20, 2026),
    # and a current USD maker price over $100 (at or under $100 is the under-$100 guide). AUD-priced paddles are left out.
    def mid_oz(p):
        w = oz(p)
        return bool(w) and (any(7.9 <= x <= 8.2 for x in w) or (min(w) < 7.9 and max(w) > 8.2))
    inter = [p for p in usd if cur(p) > 100 and re.search("hybrid|widebody", p.get("shape") or "", re.I)
             and cores(p) and max(cores(p)) >= 16 and mid_oz(p)]
    inter_key = lambda p: (p["brand"].lower(), p["model"].lower())
    inter_hyb = sorted([p for p in inter if re.search("hybrid", p["shape"], re.I)], key=inter_key)
    inter_wide = sorted([p for p in inter if p not in inter_hyb], key=inter_key)
    inter_faq = [
        ("What is the best pickleball paddle for an intermediate player?",
         "There is no single best paddle. This list uses spec cues for players moving past the beginner stage: a hybrid or widebody face, a 16mm core option and a mid-weight build, at a price above the under-$100 tier. Pick from it by shape and budget, then check the maker's spec sheet for the exact version."),
        ("What level is an intermediate pickleball player?",
         "USA Pickleball labels 3.5 as intermediate and 4.0 as advanced intermediate. Its 3.5 sheet describes a player who places most serves and returns, is developing patience at the kitchen and is starting to understand the block and reset volley. See our skill levels guide."),
        ("Should an intermediate player use an elongated paddle?",
         "It depends on your game. Selkirk and Paddletek describe it as a trade: an elongated paddle gives more reach and leverage, and a wider face is more forgiving on off-center hits. Selkirk points beginners and intermediates to its Widebody shape. If you drive a lot and take balls early, browse the elongated filter instead."),
        ("Is a 16mm or 14mm paddle better for intermediate players?",
         "Neither is better for everyone. Thicker cores are generally described as softer and more controlled. Every paddle on this list sells a 16mm option, and some also come in 14mm. Our 14mm vs 16mm guide compares the maker-published numbers."),
        ("Is this a ranking?",
         "No. It is a filter of the paddles in our database by published shape, core, weight and the latest maker price we checked. It is not a playtest or a scored ranking."),
    ]
    inter_extra = (
        '<h2>How we built this list</h2><p>USA Pickleball labels 3.5 as intermediate and 4.0 as advanced intermediate (see our <a href="guides/pickleball-skill-levels.html">pickleball skill levels</a> guide). Its 3.5 sheet describes a player who is developing patience at the kitchen and starting to learn the block and reset volley, so we kept specs that makers and our guides describe as forgiving and controlled. A paddle makes the list only if it meets all four rules:</p><ul>'
        '<li><b>Shape:</b> a hybrid or widebody face option. Selkirk points beginners and intermediates to its Widebody shape because a wider face is more forgiving on off-center hits (see <a href="guides/elongated-vs-standard-paddle.html">elongated vs standard paddles</a>).</li>'
        '<li><b>Core:</b> a 16mm option. Thicker cores are generally described as softer and more controlled (see <a href="guides/14mm-vs-16mm-pickleball-paddles.html">14mm vs 16mm</a>).</li>'
        '<li><b>Weight:</b> a published weight that touches 7.9 to 8.2 oz, the mid-weight band in <a href="https://pickleballcentral.com/paddle-guide/" target="_blank" rel="noopener">Pickleball Central\'s paddle guide</a>.</li>'
        '<li><b>Price:</b> a current maker price over $100. Anything at or under $100 is on the <a href="guides/best-paddles-under-100.html">under-$100 guide</a>. Six Zero lists prices in AUD, so its paddles are not in this price rule.</li></ul>'
        '<p>Because prices are rechecked daily, a paddle can move on or off this list when a maker runs a sale. Paddles with no published weight are left out rather than guessed.</p>'
        '<h2>Not what you need?</h2><p>Want more reach? Browse the <a href="best-elongated-paddles.html">elongated filter</a> or the <a href="best-paddles-for-tennis-players.html">tennis players list</a>. Want a lighter paddle for quick hands? See the <a href="best-lightweight-paddles.html">lightweight list</a>. Still early in the game? See the <a href="best-paddles-for-advanced.html">advanced players list</a>. Start with the <a href="best-paddles-for-beginners.html">beginner shortlist</a>.</p>'
        '<h2>Before you buy</h2><p>Check <a href="/discount-codes">pickleball discount codes</a> and <a href="deals.html">current paddle deals</a> for maker-site price drops. Not sure what suits you? Take the <a href="paddle-quiz.html">paddle quiz</a>.</p>'
        '<h2>Intermediate paddle FAQ</h2>' + "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in inter_faq)
    )
    inter_schema = [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in inter_faq]}]
    inter_intro = (f"These are the {len(inter)} paddles in our database that meet four published-spec rules for players moving past the beginner stage: a hybrid or widebody face option, a 16mm core option, a maker weight in the 7.9 to 8.2 oz mid-weight band, and a current maker price over $100. "
                   "Specs and prices come from each brand's product page. It is a spec filter, not a playtest or a performance ranking.")
    lst("Best pickleball paddles for intermediate players (2026)", "best-paddles-for-intermediate.html", inter_intro, inter_hyb + inter_wide,
        lambda p: f'{p["shape"]} shape, {p["core"]} core, maker weight {p["weight"]}.',
        groups=[("Hybrid face", "The maker calls the shape hybrid: a little longer than a widebody, a little wider than an elongated paddle.", inter_hyb),
                ("Widebody face", "The paddle is sold in a widebody shape, sometimes alongside an elongated version. Check that you order the widebody.", inter_wide)],
        desc=("Best pickleball paddles for intermediate players in 2026: hybrid and widebody paddles with a 16mm core and mid-weight build, by maker specs. Not a playtest."),
        extra=inter_extra, extra_schema=inter_schema)
    # Widebody: Growth-approved target "best widebody pickleball paddles" (approved 2026-12-17). Every paddle in our
    # database whose maker shape field includes "Widebody". Volair dimensions and swing/twist weights are from
    # data/paddles.json (volair.com, checked field). Selkirk's Widebody dimensions are from its shape guide (read Dec 14, 2026,
    # as in our elongated vs standard guide). Shape averages are Pickleball Effect's (read Nov 18, 2026, as in our swing weight guide).
    def wide_why(p):
        bits = []
        if p.get("length") and p.get("width"):
            bits.append(f'{p["brand"]} lists {p["length"]} long by {p["width"]} wide')
            if p.get("swing_weight"):
                bits.append(f'swing weight {p["swing_weight"]}, twist weight {p.get("twist_weight") or "not published"}')
            if p.get("checked"):
                bits.append(f'specs checked {p["checked"]}')
            return "; ".join(bits) + "."
        if p["brand"] == "Selkirk":
            return f'Sold as {p["shape"]}. Selkirk publishes its Widebody shape at 15.95 by 8.0 inches with a 5.6 inch handle. Maker weight: {p.get("weight") or "not published"}.'
        return f'Sold as {p["shape"]}. Maker weight: {p.get("weight") or "not published"}.'
    wide = [p for p in PP if "widebody" in (p.get("shape") or "").lower()]
    wide_key = lambda p: (p["brand"].lower(), p["model"].lower())
    wide_only = sorted([p for p in wide if (p.get("shape") or "").strip().lower() == "widebody"], key=wide_key)
    wide_multi = sorted([p for p in wide if p not in wide_only], key=wide_key)
    WIDE_PE = "https://pickleballeffect.com/resources/other/swing-weight-vs-twist-weight/"
    WIDE_SLK = "https://www.selkirk.com/blogs/paddles-and-product-education/the-ultimate-guide-to-pickleball-paddle-shapes-find-your-match"
    wide_faq = [
        ("What is a widebody pickleball paddle?",
         "A paddle with a wider, slightly shorter face than an elongated paddle. Selkirk publishes its Widebody shape at 15.95 by 8.0 inches, and Volair lists its widebody paddles at 15.88 by 8.12 inches. The extra width gives more face on the sides of the sweet spot."),
        ("Is a widebody paddle good for beginners?",
         "Often, yes. Selkirk points beginners and intermediates to its Widebody shape because a wider face is more forgiving on off-center hits, and Paddletek recommends a standard or hybrid shape for beginners. Elongated paddles ask for cleaner contact."),
        ("Widebody vs elongated: what's the difference?",
         "It's a trade made by the size rule. USA Pickleball rule 3.D.2 caps length plus width at 24 inches, so a wider paddle is shorter and an elongated paddle is narrower. In Pickleball Effect's comparison of 16mm paddles, widebodies averaged a swing weight of 109.2 and a twist weight of 6.85, against 117.6 and 6.11 for elongated paddles."),
        ("Widebody vs hybrid: which should I pick?",
         "A hybrid sits in between. Paddletek describes a hybrid as about 16.25 by 7.75 inches, a little longer and narrower than a widebody. Pickleball Effect's 16mm averages put hybrids between the two shapes for both swing weight (112.9) and twist weight (6.45)."),
        ("Is this a ranking?",
         "No. It lists every paddle in our database whose maker sells a widebody shape, with published specs and the latest maker price we checked. It is not a playtest or a scored ranking."),
    ]
    wide_extra = (
        '<h2>How we built this list</h2><p>We kept every paddle in our database whose maker shape name includes Widebody. Some come only in that shape. Others, like the Selkirk OMNI and LABS Project Boomstik, are sold in both an elongated and a widebody version, so check which one you order. Shapes that makers call Max, XL, Epic or Hybrid are left off, even though they are also wider than an elongated face.</p>'
        + '<h2>What widebody means in numbers</h2><p>USA Pickleball rule 3.D.2 caps a paddle at 24 inches for length plus width. Volair\'s widebody paddles list 15.88 by 8.12 inches, which adds up to exactly that 24-inch cap. <a href="' + WIDE_SLK + '" target="_blank" rel="noopener">Selkirk</a> lists its Widebody at 15.95 by 8.0 inches with a 5.6 inch handle. '
        + 'In <a href="' + WIDE_PE + '" target="_blank" rel="noopener">Pickleball Effect\'s</a> comparison of 16mm paddles, widebodies averaged a swing weight of 109.2 and a twist weight of 6.85, hybrids 112.9 and 6.45, and elongated paddles 117.6 and 6.11. Lower swing weight usually means quicker hands. Higher twist weight means more stability on off-center hits.</p>'
        + '<p>For the full trade-off, read <a href="guides/elongated-vs-standard-paddle.html">elongated vs standard paddles</a> and the <a href="guides/pickleball-swing-weight.html">swing weight guide</a>. Prefer reach? Browse the <a href="best-elongated-paddles.html">elongated filter</a>. Moving past the beginner stage? See the <a href="best-paddles-for-intermediate.html">intermediate list</a>.</p>'
        + '<h2>Before you buy</h2><p>Check <a href="/discount-codes">pickleball discount codes</a> for Volair, Selkirk, Six Zero and Paddletek, and see <a href="deals.html">current paddle deals</a> for maker-site price drops. Not sure which shape suits you? Take the <a href="paddle-quiz.html">paddle quiz</a>.</p>'
        + '<h2>Widebody paddle FAQ</h2>' + "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in wide_faq)
    )
    wide_schema = [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in wide_faq]}]
    wide_intro = (f"These are the {len(wide)} paddles in our database whose makers sell a widebody shape: {len(wide_only)} come only as a widebody and {len(wide_multi)} are sold in a widebody version next to other shapes. "
                  "A widebody trades a little length for a wider face. Specs and prices come from each brand's product page. It is not a playtest or a performance ranking.")
    lst("Best widebody pickleball paddles (2026)", "best-widebody-paddles.html", wide_intro, wide_only + wide_multi, wide_why,
        groups=[("Widebody only", "The maker sells this paddle in a widebody shape only.", wide_only),
                ("Sold in a widebody version", "The maker sells a widebody version alongside an elongated or hybrid shape. Check the shape before you order.", wide_multi)],
        desc=("Widebody pickleball paddles for 2026: Volair, Selkirk OMNI, ERA and Boomstik, Six Zero Coral and Paddletek, with maker dimensions and prices. Not a playtest."),
        extra=wide_extra, extra_schema=wide_schema)
    # Tennis elbow: Growth-approved target "best pickleball paddles for tennis elbow" (approved 2026-11-10).
    # Spec filter only, no playtest and no medical claim. Our database has no arm, elbow or vibration field, so the list
    # uses two documented build details: a core of 16mm or thicker (ONIX says a thicker core tends to cut down the sting of
    # off-center hits; Selkirk describes thicker cores as absorbing more of the ball, both as quoted in our 14mm vs 16mm guide),
    # and foam in the core or at the edges (maker core wording recorded on our full foam list, read Nov 19, 2026: FOAM_WHY
    # plus the foam-enhanced paddles). The 19mm LUXX Control Air is the thickest core in the database and gets its own group.
    TE_EDGE = {
        "SLK ERA Power": "Selkirk lists \u201cPolypropylene surrounded by EVA Foam\u201d.",
        "Axiom Elongated (Durable Grit)": "Engage lists an \u201cOptimized Polymer Core with Dual Foam Wall Construction\u201d.",
        "Mach 1 Forza": "Volair lists \u201cPolypropylene Honeycomb, Foam Walls\u201d.",
        "Mach 2 Forza": "Volair lists \u201cPolypropylene Honeycomb, Foam Walls\u201d.",
    }
    def te_specs(p):
        bits = []
        if p.get("handle"): bits.append(f'handle {p["handle"]}')
        if p.get("swing_weight"): bits.append(f'swing weight {p["swing_weight"]}')
        if p.get("twist_weight"): bits.append(f'twist weight {p["twist_weight"]}')
        return ("; " + p["brand"] + " lists " + ", ".join(bits) + f' (specs checked {p["checked"]})') if bits else ""
    def te_why(p):
        base_txt = FOAM_WHY.get(p["model"]) or TE_EDGE.get(p["model"]) or ""
        if p["model"] == "LUXX Control Air (InfiniGrit)":
            base_txt = f'Selkirk lists a {p["core"]} core, the thickest single number in our database.'
        return base_txt.rstrip(".") + te_specs(p) + "."
    te_key = lambda p: (p["brand"].lower(), p["model"].lower())
    te_thick = [p for p in PP if cores(p) and max(cores(p)) >= 16]
    te_foam = sorted([p for p in te_thick if p["model"] in FOAM_WHY], key=te_key)
    te_edge = sorted([p for p in te_thick if p["model"] in TE_EDGE], key=te_key)
    te_19 = sorted([p for p in PP if cores(p) and max(cores(p)) >= 19 and p["model"] not in FOAM_WHY and p["model"] not in TE_EDGE], key=te_key)
    te_all = te_foam + te_edge + te_19
    te_left = [p for p in te_thick if p not in te_all]
    te_faq = [
        ("What is the best pickleball paddle for tennis elbow?",
         "No paddle has been shown here to be best for tennis elbow, and we don't make that claim. This page is a spec filter: paddles with a 16mm or thicker core that their makers describe as having foam in the core or at the edges, plus the 19mm Selkirk LUXX Control Air. Use it to compare published specs and dated maker prices, and talk to a clinician about the pain itself."),
        ("Can a pickleball paddle cure or prevent tennis elbow?",
         "We don't claim that any paddle treats, cures or prevents tennis elbow or elbow pain, and a spec sheet can't tell you that. If elbow or arm pain lasts, keeps coming back or limits your play, have it checked by a clinician."),
        ("Is a 16mm paddle better than a 14mm paddle for the elbow?",
         "Not proven either way on this site. What makers do say about feel: ONIX says mishits are felt more on a thinner core, while a thicker core tends to enlarge the sweet spot and cut down the sting of off-center hits, and Selkirk says a thicker core has more room to absorb the ball. Those are descriptions of feel, not medical claims. Our 14mm vs 16mm guide compares the maker numbers."),
        ("Does paddle weight matter if my arm gets tired?",
         "Weight changes how a paddle feels to swing. Our paddle weight and core guide notes that a lighter paddle is easier to move at the kitchen, while a heavier paddle carries more mass into the ball. Swing weight describes how heavy a paddle feels in motion, so compare it too. Pick what feels comfortable for you, and stop and get advice if pain persists."),
        ("Why are some 16mm paddles not on this list?",
         f"{len(te_left)} paddles in our database list a 16mm or thicker core but are not described by their makers as having foam in the core or at the edges, so they are left off. You can see every 16mm option on our 16mm paddle filter."),
        ("Is this a ranking?",
         "No. It is a filter of the paddles in our database by published core thickness and each maker's own core wording, with the latest maker price we checked. It is not a playtest, a scored ranking or medical advice."),
    ]
    te_extra = (
        '<p><b>Not medical advice.</b> This page compares published paddle specs and dated maker prices. It does not say that any paddle treats, cures or prevents tennis elbow or elbow pain. If elbow or arm pain lasts, keeps coming back or limits your play, have it checked by a clinician.</p>'
        '<h2>How we built this list</h2><p>Our paddle database has no field for arm comfort, elbow or vibration, so we did not guess one. Instead we filtered on two build details that are written down in our data or quoted from maker pages, and that shoppers comparing paddles for arm fatigue often look at:</p><ul>'
        '<li><b>Core thickness:</b> the core field lists 16mm or thicker. ONIX says mishits are felt more on a thinner core, while a thicker core tends to enlarge the sweet spot and cut down the sting of off-center hits. Selkirk says a thicker core has more room to absorb the ball (see <a href="guides/14mm-vs-16mm-pickleball-paddles.html">14mm vs 16mm pickleball paddles</a>). These are maker descriptions of feel, not health claims.</li>'
        '<li><b>Foam build:</b> the maker describes the core itself as foam, or describes foam at the edges or walls of a honeycomb core. The wording comes from each maker\'s product page, as recorded on our <a href="best-full-foam-paddles.html">full foam paddles</a> list (read November 19, 2026).</li>'
        '<li><b>19mm core:</b> the Selkirk LUXX Control Air lists a 19mm core, the thickest single number in our database, so it is listed in its own group even though Selkirk does not describe it as a foam core.</li></ul>'
        f'<p>Paddles that list only a 14mm or thinner core are left out, even if the maker calls the core foam, such as the CRBN TruFoam paddles (14mm). {len(te_left)} paddles with a 16mm or thicker core but no maker foam wording are also left out; they are on the <a href="best-16mm-paddles.html">16mm paddle filter</a>. Six Zero lists prices in AUD, so its Coral 16mm shows an Australian dollar price.</p>'
        '<h2>Other specs to compare</h2><p>Core and foam are not the only numbers on a spec sheet. <b>Weight</b> in ounces and <b>swing weight</b> describe how heavy a paddle is and how heavy it feels to swing; see <a href="guides/paddle-weight-and-core.html">paddle weight and core</a> and the <a href="guides/pickleball-swing-weight.html">swing weight guide</a>. Lighter paddles are on the <a href="best-lightweight-paddles.html">lightweight list</a>. '
        '<b>Shape</b> changes the sweet spot: a wider face is more forgiving on off-center hits (see <a href="best-widebody-paddles.html">widebody paddles</a> and <a href="guides/elongated-vs-standard-paddle.html">elongated vs standard paddles</a>). '
        '<b>Grip size</b> changes how tightly you hold the handle; measure your hand with the <a href="guides/pickleball-grip-size.html">grip size chart</a>. Volair is the only brand in our database that publishes handle length, swing weight and twist weight, so those numbers appear on its cards only. A warm-up before play is covered in our <a href="guides/pickleball-warmup.html">pickleball warm-up routine</a>.</p>'
        '<h2>Before you buy</h2><p>If you can, hold the paddle or try a demo before you buy, because feel is personal. Check <a href="/discount-codes">pickleball discount codes</a> and <a href="deals.html">current paddle deals</a> for maker-site price drops. Not sure what suits you? Take the <a href="paddle-quiz.html">paddle quiz</a>.</p>'
        '<h2>Tennis elbow paddle FAQ</h2>' + "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in te_faq)
    )
    te_schema = [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in te_faq]}]
    te_intro = (f"These are {len(te_all)} paddles from our database: {len(te_foam) + len(te_edge)} with a 16mm or thicker core that their makers describe as having foam in the core or at the edges, plus the 19mm Selkirk LUXX Control Air. "
                "Players dealing with arm fatigue or elbow discomfort often compare these build details. This is a spec filter using maker-published specs and the latest checked maker prices. It is not a playtest, and it is not medical advice.")
    lst("Best pickleball paddles for tennis elbow (2026)", "best-paddles-for-tennis-elbow.html", te_intro, te_all, te_why,
        groups=[("Foam core and a 16mm core", "The maker describes the core itself as foam, and the core field lists 16mm.", te_foam),
                ("Foam at the edges, 16mm option", "The maker describes a honeycomb or polymer core with foam at the edges or walls, and sells a 16mm version.", te_edge),
                ("19mm core", "The thickest core in our database.", te_19)],
        desc=("Best pickleball paddles for tennis elbow (2026): a spec filter of 16mm and 19mm paddles with foam cores or foam edges, with dated maker prices. Not medical advice."),
        extra=te_extra, extra_schema=te_schema)
    # Advanced: Growth-approved target "best pickleball paddles for advanced players" (approved 2026-11-16).
    # Published-spec filter, no playtest. USA Pickleball labels 4.5 as advanced (our skill levels guide). Our intermediate list
    # keeps hybrid and widebody faces; advanced players more often trade forgiveness for reach, so this list keeps an elongated
    # shape option (Paddletek and Selkirk describe elongated as more reach and leverage, and elongated is "often suggested for"
    # singles, power hitters and tennis converts in our elongated vs standard guide). Plus a 16mm core option and a current USD
    # maker price of $150 or more. AUD-priced Six Zero paddles are left out of the price rule.
    adv = [p for p in usd if "elongated" in (p.get("shape") or "").lower() and 16.0 in cores(p) and cur(p) >= 150]
    adv_key = lambda p: (p["brand"].lower(), p["model"].lower())
    adv_only = sorted([p for p in adv if (p.get("shape") or "").strip().lower() == "elongated"], key=adv_key)
    adv_multi = sorted([p for p in adv if p not in adv_only], key=adv_key)
    adv_under = sorted([p for p in PP if "elongated" in (p.get("shape") or "").lower() and 16.0 in cores(p) and p not in adv], key=adv_key)
    def adv_why(p):
        bits = [f'{p["shape"]} shape', f'{p["core"]} core']
        if p.get("weight"): bits.append(f'maker weight {p["weight"]}')
        if p.get("swing_weight"): bits.append(f'swing weight {p["swing_weight"]}, twist weight {p.get("twist_weight") or "not published"}')
        return ", ".join(bits) + "."
    adv_faq = [
        ("What is the best pickleball paddle for advanced players?",
         "There is no single best paddle. This list uses spec cues that suit players who want reach and leverage: an elongated shape option and a 16mm core option, at a current maker price of $150 or more. Pick from it by shape, weight and budget, then check the maker's spec sheet for the exact version."),
        ("What level is an advanced pickleball player?",
         "USA Pickleball labels 4.5 as advanced, 4.0 as advanced intermediate and 5.0 as expert. Its chart describes a 4.5 as a player who has mastered the dink and drop, can drop and drive from both sides, turns defensive shots into offense and rarely makes unforced errors. See our skill levels guide."),
        ("Why does this list focus on elongated paddles?",
         "Paddletek and Selkirk describe an elongated paddle as giving more reach and leverage on drives and serves, usually with a longer handle for a two-handed backhand. The trade is a narrower face with less forgiveness on the sides. Advanced players who prefer a wider, more forgiving face can use our intermediate or widebody lists instead."),
        ("How is this different from the tennis players list?",
         f"Both start from elongated paddles with a 16mm core option. This list also requires a current USD maker price of $150 or more, which leaves out {len(adv_under)} elongated 16mm paddles that are cheaper or priced in AUD."),
        ("Is this a ranking?",
         "No. It is a filter of the paddles in our database by published shape, core and the latest maker price we checked. It is not a playtest or a scored ranking."),
    ]
    adv_extra = (
        '<h2>How we built this list</h2><p>USA Pickleball labels 4.5 as advanced and 4.0 as advanced intermediate (see our <a href="guides/pickleball-skill-levels.html">pickleball skill levels</a> guide). Our <a href="best-paddles-for-intermediate.html">intermediate list</a> keeps hybrid and widebody faces, which makers describe as more forgiving. For advanced players we kept the other side of that trade, reach and leverage. A paddle makes the list only if it meets all three rules:</p><ul>'
        '<li><b>Shape:</b> the maker shape field includes elongated. Paddletek and Selkirk describe an elongated paddle as giving more reach and leverage on drives and serves, and our <a href="guides/elongated-vs-standard-paddle.html">elongated vs standard guide</a> lists elongated as often suggested for singles, power hitters, tennis converts and two-handed backhands.</li>'
        '<li><b>Core:</b> the core field lists 16mm. Thicker cores are generally described as softer and more controlled (see <a href="guides/14mm-vs-16mm-pickleball-paddles.html">14mm vs 16mm</a>).</li>'
        '<li><b>Price:</b> a current maker price of $150 or more, which keeps the list to the upper price tier of our database. Six Zero lists prices in AUD, so its paddles are not in this price rule.</li></ul>'
        + '<p>Because prices are rechecked daily, a paddle can move on or off this list when a maker runs a sale. Paddles whose maker leaves the shape blank are left out rather than guessed'
        + (f'. The elongated 16mm paddles left out by the price rule or the AUD rule: {", ".join(plink(p["model"]) for p in adv_under)}.</p>' if adv_under else '.</p>')
        + '<h2>What to compare on these paddles</h2><p>Two paddles with the same listed ounces can swing very differently, so compare <a href="guides/pickleball-swing-weight.html">swing weight and twist weight</a>. A higher swing weight usually means more plow-through on drives, while a higher twist weight means more stability on off-center hits. Some models here, like the Selkirk OMNI, SLK ERA Power and LABS Project Boomstik, are sold in both an elongated and a widebody version, so check which shape you order. For a full-foam build, see the <a href="best-full-foam-paddles.html">full foam list</a>, and for spin claims see the <a href="best-paddles-for-spin.html">spin list</a>.</p>'
        + '<h2>Not what you need?</h2><p>Want a more forgiving face? See the <a href="best-paddles-for-intermediate.html">intermediate list</a> or the <a href="best-widebody-paddles.html">widebody list</a>. Want every elongated paddle regardless of price? Browse the <a href="best-elongated-paddles.html">elongated filter</a> or the <a href="best-paddles-for-tennis-players.html">tennis players list</a>. Still early in the game? Start with the <a href="best-paddles-for-beginners.html">beginner shortlist</a>.</p>'
        + '<h2>Before you buy</h2><p>Check <a href="/discount-codes">pickleball discount codes</a> and <a href="deals.html">current paddle deals</a> for maker-site price drops, and compare two spec sheets on the <a href="compare.html">comparison pages</a>. Not sure what suits you? Take the <a href="paddle-quiz.html">paddle quiz</a>.</p>'
        + '<h2>Advanced paddle FAQ</h2>' + "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in adv_faq)
    )
    adv_schema = [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in adv_faq]}]
    adv_intro = (f"These are the {len(adv)} paddles in our database that meet three published-spec rules for players who want reach and leverage: an elongated shape option, a 16mm core option and a current maker price of $150 or more. "
                 "Specs and prices come from each brand's product page. It is a spec filter, not a playtest or a performance ranking.")
    lst("Best pickleball paddles for advanced players (2026)", "best-paddles-for-advanced.html", adv_intro, adv_only + adv_multi, adv_why,
        groups=[("Elongated only", "The maker sells this paddle in an elongated shape only.", adv_only),
                ("Sold in an elongated version", "The maker sells an elongated version alongside a widebody shape. Check that you order the elongated.", adv_multi)],
        desc=("Best pickleball paddles for advanced players in 2026: elongated paddles with a 16mm core and a current maker price of $150 or more, by maker specs. Not a playtest."),
        extra=adv_extra, extra_schema=adv_schema)
    # Seniors: Growth-approved target "best pickleball paddles for seniors" (approved 2026-12-24).
    # Transparent mechanical spec filter over data/paddles.json (USD paddles): forgiving widebody, hybrid or Epic
    # standard face, 16mm or thicker core (including 19mm), and published maker weight starting at 8.0 oz or lighter.
    # No playtest, no invented scores, no medical claims.
    def _has_forgiving_shape(p):
        sh = (p.get("shape") or "").lower()
        return any(k in sh for k in ("widebody", "hybrid", "epic"))
    sen_all = [
        p for p in usd
        if _has_forgiving_shape(p)
        and cores(p) and max(cores(p)) >= 16.0
        and weights(p) and min(weights(p)) <= 8.0
    ]
    sen_key = lambda p: (p["brand"].lower(), p["model"].lower())
    sen_wb = sorted([p for p in sen_all if "widebody" in (p.get("shape") or "").lower() or "epic" in (p.get("shape") or "").lower()], key=sen_key)
    sen_hyb = sorted([p for p in sen_all if p not in sen_wb], key=sen_key)
    sen_ordered = sen_wb + sen_hyb
    def sen_why(p):
        bits = [f'{p["shape"]} shape', f'{p["core"]} core', f'maker weight {p["weight"]}']
        if p.get("swing_weight"):
            bits.append(f'swing weight {p["swing_weight"]}')
        if p.get("grip"):
            bits.append(f'grip {p["grip"]}')
        return ", ".join(bits) + "."
    sen_faq = [
        ("What makes a pickleball paddle good for senior players?",
         "Many senior players prioritize three mechanical specs: a lighter static weight or lower swing weight for quicker hands and less fatigue across long sessions, a wider or hybrid face for a more forgiving sweet spot, and a 16mm or thicker core for softer ball control."),
        ("How did DropThePickle select the paddles on this list?",
         "This page is a published-spec filter over our USD paddle database, not a playtest or medical recommendation. Every paddle included here has a widebody, hybrid or standard (Epic) shape option, a 16mm or thicker core option, and a maker-published weight starting at 8.0 oz or lighter."),
        ("Which paddles are excluded from this list?",
         "Elongated-only paddles, thin-core-only paddles under 16mm, paddles with no maker-published weight in our database, and AUD-priced Six Zero models are excluded by this filter."),
        ("Is a widebody or hybrid paddle better for seniors?",
         "Widebody paddles generally offer a wider face and lower swing weight for quick volleys at the net, while hybrid shapes add slightly more length for reach while staying wider than elongated paddles. Compare both groups in the tables above."),
        ("Can a pickleball paddle prevent or cure joint or elbow pain?",
         "No. A paddle is equipment, not medical treatment. This page only compares published mechanical specs such as shape, weight and core thickness. If you have persistent pain, talk with a qualified healthcare professional."),
    ]
    sen_extra = (
        '<h2>How we selected these paddles</h2>'
        '<p>Every paddle on this page comes from DropThePickle\'s USD paddle database and passes three transparent mechanical checks:</p>'
        '<ul>'
        '<li><b>Forgiving shape:</b> maker-published shape includes Widebody, Hybrid or standard (Epic), excluding elongated-only paddles that shift mass toward the tip.</li>'
        '<li><b>Control core thickness:</b> core field lists 16mm or thicker (including the 19mm Selkirk LUXX Control Air).</li>'
        '<li><b>Manageable static weight:</b> maker-published weight starts at 8.0 oz or lighter so the paddle stays easy to maneuver over multi-game sessions.</li>'
        '</ul>'
        '<p><b>What is excluded:</b> elongated-only models, thin-core-only paddles under 16mm, paddles without a published weight in our database, and AUD-priced Six Zero models. Prices are dated maker-site checks, not invented estimates. This is a spec filter, not a playtest and not medical advice.</p>'
        '<h2>Related paddle lists and guides</h2>'
        '<p>Looking specifically for the lightest options? See <a href="best-lightweight-paddles.html">best lightweight paddles</a> or <a href="best-widebody-paddles.html">best widebody paddles</a>. '
        'Comparing softer foam builds? See <a href="best-paddles-for-tennis-elbow.html">best paddles for tennis elbow</a> (spec filter, not medical advice). '
        'New to the sport? Start with <a href="best-paddles-for-beginners.html">best paddles for beginners</a>, browse all 43 tracked models in the <a href="paddles.html">paddle database</a>, or compare models side by side on <a href="compare.html">compare paddles</a>. '
        'You can also check <a href="guides/pickleball-grip-size.html">grip size and overgrips</a> and <a href="guides/pickleball-injuries.html">common pickleball injuries and prevention</a>.</p>'
        '<h2>Senior paddle FAQ</h2>' + "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in sen_faq)
    )
    sen_schema = [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in sen_faq]}]
    sen_intro = (
        f"These {len(sen_ordered)} paddles from our USD database pass three published-spec checks that many senior players look for: "
        f"a forgiving widebody, hybrid or standard (Epic) face, a 16mm or thicker core, and a maker-published weight starting at 8.0 oz or lighter. "
        f"All prices are dated maker-site checks. This page is a mechanical spec filter, not a playtest and not medical advice."
    )
    lst("Best pickleball paddles for seniors (2026)", "best-paddles-for-seniors.html", sen_intro, sen_ordered, sen_why,
        groups=[("Widebody or standard (Epic) shape, 16mm to 19mm core", "Wider faces with 16mm or 19mm cores and maker weights starting at 8.0 oz or lighter.", sen_wb),
                ("Hybrid shape, 16mm core", "Slightly longer than widebody while keeping a 16mm core and published weights starting at 8.0 oz or lighter.", sen_hyb)],
        desc="Best pickleball paddles for seniors (2026): spec filter of widebody, hybrid and Epic 16mm+ paddles starting at 8.0 oz or lighter, with dated maker prices. Not medical advice.",
        extra=sen_extra, extra_schema=sen_schema)
    # Women: Growth-approved target "best pickleball paddles for women" (approved 2026-11-23).
    # Spec filter only. The database has no gender field, and no maker in it labels a paddle as made for women.
    # Group 1: published grip circumference below 4.25 in. Only Volair publishes grip circumference in our database.
    # 4.25 in is Selkirk's standard Comfort Grip, which Selkirk calls preferred by most people.
    # Group 2: lightest published maker weight at or under 7.8 oz, the lightweight cutoff already used on
    # /best-lightweight-paddles (Pickleball Central's 7.6 to 7.8 oz band), and not already in group 1.
    # USD paddles only. No playtest and no invented scores.
    def _grip_vals(p):
        return [float(x) for x in re.findall(r"\d+(?:\.\d+)?", p.get("grip") or "")]
    women_key = lambda p: (p["brand"].lower(), p["model"].lower())
    women_grip = sorted(
        [p for p in usd if _grip_vals(p) and min(_grip_vals(p)) < 4.25],
        key=women_key)
    women_grip_ids = {id(p) for p in women_grip}
    women_light = sorted(
        [p for p in usd if id(p) not in women_grip_ids and weights(p) and min(weights(p)) <= 7.8],
        key=women_key)
    women_ordered = women_grip + women_light
    def women_why(p):
        bits = []
        if p.get("grip"):
            bits.append(f'published grip {p["grip"]}')
        else:
            bits.append("grip circumference not published in our database")
        if p.get("weight"):
            bits.append(f'maker weight {p["weight"]}')
        if p.get("core"):
            bits.append(f'core {p["core"]}')
        if p.get("shape"):
            bits.append(f'shape {p["shape"]}')
        return ", ".join(bits) + "."
    women_faq = [
        ("Are any of these paddles made for women?",
         "Not according to the maker data we store. Our paddle database has no gender field, and none of the specs we record describe the paddle as a women's paddle. This page is a spec filter for people searching for paddles for women, not a claim that a paddle was designed for women."),
        ("How did DropThePickle choose these paddles?",
         "Two published-spec checks on USD paddles. First, a published grip circumference below 4.25 inches. Only Volair publishes grip circumference in our database, and those grips are 4.15 or 4.125 inches. Second, a lightest published maker weight of 7.8 oz or less, the same lightweight cutoff as our lightweight list, if the paddle is not already in the grip group. A paddle is listed once."),
        ("Does grip size depend on gender?",
         "No. Grip size depends on the hand. Selkirk says to measure from the middle palm crease to the tip of the ring finger, and that the result is about your grip circumference. ARTI lists 4 1/8 inches as small and 4 1/4 inches as medium. Measure your hand, then compare the published grip where a maker lists one."),
        ("Why are some lighter paddles missing a grip size?",
         "Most makers in our database do not publish grip circumference. Those paddles can still appear if their lightest published weight is 7.8 oz or less. The card says when grip circumference is not published, rather than guessing a size."),
        ("Is this a ranking?",
         "No. It is a filter of published maker specs, listed with the latest maker price we checked and the date of that check. It is not a playtest or a scored ranking."),
    ]
    women_extra = (
        '<h2>How we selected these paddles</h2>'
        '<p>Searches for the best pickleball paddles for women also bring up small hands and lightweight paddles. '
        'Those are specs, not a gender category. Our database has no gender field, and none of the specs we record label a paddle as made for women. '
        'Grip size depends on the hand. <a href="guides/pickleball-grip-size.html">grip size chart</a> says to measure from the middle palm crease to the tip of the ring finger. '
        'Selkirk calls its 4.25 inch Comfort Grip the standard grip, preferred by most people. ARTI lists 4 1/8 inches as small and 4 1/4 inches as medium.</p>'
        '<p>A USD paddle is on this page if it meets at least one of these checks:</p>'
        '<ul>'
        '<li><b>Published grip below 4.25 inches.</b> The maker publishes a grip circumference under 4.25 inches. In our database, only Volair publishes grip circumference, at 4.15 or 4.125 inches.</li>'
        '<li><b>Lightweight published weight.</b> The lightest published maker weight is 7.8 oz or less, the top of Pickleball Central\'s 7.6 to 7.8 oz lightweight band, which our <a href="best-lightweight-paddles.html">lightweight list</a> already uses. A paddle that also has the smaller published grip stays in the grip group only.</li>'
        '</ul>'
        '<p><b>What is left out:</b> paddles with no published weight at or under 7.8 oz and no published grip under 4.25 inches, paddles with no published weight and no published grip, and Six Zero paddles, which are priced in AUD. '
        'Prices are dated maker-site checks. This is a spec filter, not a playtest and not a scored ranking.</p>'
        '<h2>Small hands and grip size</h2>'
        '<p>If you searched for paddles for women with small hands, start with the published grip, then measure your own hand. '
        'A grip that is too small or too big can tire the hand, according to Selkirk. You can add an overgrip to a smaller handle. You cannot make a larger grip smaller. '
        'See the <a href="guides/pickleball-grip-size.html">grip size chart</a> for the ruler test and overgrip steps.</p>'
        '<h2>Other lists</h2>'
        '<p>For every paddle with a light published weight, including AUD models, see <a href="best-lightweight-paddles.html">best lightweight pickleball paddles</a>. '
        'For a forgiving 16mm shape with a published weight starting at 8.0 oz or lighter, see <a href="best-paddles-for-seniors.html">best paddles for seniors</a>. '
        'Newer players can start with <a href="best-paddles-for-beginners.html">best paddles for beginners</a> or <a href="best-paddles-for-intermediate.html">best paddles for intermediate players</a>. '
        'Not sure what suits you? Take the <a href="paddle-quiz.html">paddle quiz</a>.</p>'
        '<h2>Paddles for women FAQ</h2>'
        + "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in women_faq)
    )
    women_schema = [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in women_faq]}]
    women_intro = (
        f"These {len(women_ordered)} USD paddles pass a published-spec filter for shoppers looking at paddles for women: "
        f"a published grip circumference below 4.25 inches, or a lightest published maker weight of 7.8 oz or less. "
        f"Our database has no gender field, and none of the specs we record describe the paddle as made for women. "
        f"Prices are dated maker-site checks. This is a spec filter, not a playtest."
    )
    lst("Best pickleball paddles for women (2026)", "best-paddles-for-women.html", women_intro, women_ordered, women_why,
        groups=[("Published grip circumference below 4.25 inches", "Only Volair publishes grip circumference in our database. These grips are 4.15 or 4.125 inches, below the 4.25 inch size Selkirk calls its standard grip.", women_grip),
                ("Lightest published weight 7.8 oz or less", "Lighter published weight, and not already listed above. Grip circumference is shown when the maker published it. Otherwise the card says it is not published.", women_light)],
        desc="Best pickleball paddles for women (2026): spec filter of published grips below 4.25 inches and lighter weights of 7.8 oz or less, with dated maker prices. Not a playtest.",
        extra=women_extra, extra_schema=women_schema)

    quiet_paddles_page.make_page(page, e)
    list_links.append(("best-quiet-pickleball-paddles.html", "Best quiet pickleball paddles (2026)"))
    kids_paddles_page.make_page(page, e)
    list_links.append(("best-pickleball-paddles-for-kids.html", "Best pickleball paddles for kids (2026)"))
    mens_shoes_page.make_page(page, e)
    brand_list_fns = set()
    for brand in ("CRBN", "Engage", "Gearbox", "JOOLA", "Luzz", "Paddletek", "Selkirk", "Six Zero"):
        items = [p for p in PP if p["brand"] == brand]
        slugb = re.sub(r"[^a-z0-9]+", "-", brand.lower()).strip("-")
        brand_list_fns.add(f"best-{slugb}-paddles.html")
        aud = " Maker prices for this brand are in AUD." if items and items[0]["currency"] != "USD" else ""
        intro = f"Filter: brand is {brand} ({len(items)} paddles in our database).{aud} Not a ranking of {brand} models."
        if brand == "JOOLA":
            intro += (' For a cross-brand comparison of the Perseus Pro V, see '
                      '<a href="vs-joola-perseus-pro-v-vs-selkirk-labs-project-boomstik.html">Boomstik vs Perseus Pro V</a>.')
        if brand == "Selkirk":
            intro += (' For a side-by-side look at two of them, see '
                      '<a href="vs-selkirk-omni-vs-selkirk-slk-era-power.html">Selkirk Era vs Omni</a>, '
                      '<a href="vs-selkirk-labs-project-boomstik-vs-selkirk-omni.html">Selkirk Omni vs Boomstik price and specs</a>, or '
                      '<a href="vs-joola-perseus-pro-v-vs-selkirk-labs-project-boomstik.html">Boomstik vs JOOLA Perseus Pro V</a>.')
        lst(f"Best {brand} paddles", f"best-{slugb}-paddles.html", intro, items, listed)
    # Overall "Best Pickleball Paddles 2026" hub (/best-pickleball-paddles, tracked keyword K01). Added 2026-12-17.
    # One pick per category. Every pick must be in our database AND on the site's own list for that category, and every
    # independent-review note must match the reviewer's own label (sources read 2026-12-17, listed under Sources).
    # Specs come from paddles.json; prices and check dates from price_history.json. Not a playtest or a scored ranking.
    BPP_CHECKED = "2026-12-17"
    BPP_PBE = "https://pickleballeffect.com/hot-list/"
    BPP_PH = "https://www.pickleheads.com/pickleball-gear/pickleball-paddles"
    BPP_PBC = "https://pickleballcentral.com/blog/best-pickleball-paddles/"
    BPP_USAP = "https://equipment.usapickleball.org/paddle-list/"
    bpp_lists = {fn: [p for p in PP if any(f == fn for f, _t in on_list.get(id(p), []))] for fn in
                 ("best-paddles-for-beginners.html", "best-paddles-for-control.html", "best-paddles-for-power.html",
                  "best-paddles-for-tennis-players.html")}
    def bpp_on(fn, model):
        return any(p["model"] == model for p in bpp_lists.get(fn, []))
    BPP_PICKS = [
        # category, list fn, list label, model, why, independent note (html) or ""
        ("Beginners", "best-paddles-for-beginners.html", "best paddles for beginners", "Pro 1",
         "On our beginner shortlist, which keeps paddles at $200 or less with a 16mm core option or a wider or hybrid face. Volair describes the Pro 1 as a hybrid shape, offers 14mm and 16mm cores, and says it is USAP-approved.", ""),
        ("Control", "best-paddles-for-control.html", "best paddles for control", "LUXX Control Air (InfiniGrit)",
         "On our control list, and Selkirk markets it for control (the product page headline reads “Ultimate control”). It has the thickest core in our database, 19mm; thicker cores are generally described as softer.", ""),
        ("Power", "best-paddles-for-power.html", "best paddles for power", "LABS Project Boomstik",
         "On our power list, which covers paddles their makers market for power.",
         f'Pickleball Central names the Boomstik Elongated 16mm its <a href="{BPP_PBC}" target="_blank" rel="noopener">best for power</a> pick (updated October 2026).'),
        ("Tennis players", "best-paddles-for-tennis-players.html", "best for tennis players", "Perseus Pro V",
         "On our tennis-player filter, which keeps paddles whose shape field includes elongated and whose core field lists 16mm. JOOLA describes the Perseus Pro V as having an elongated profile.",
         f'Pickleheads lists the “JOOLA Pro V” as its <a href="{BPP_PH}" target="_blank" rel="noopener">best pro</a> pick and notes that Ben Johns uses the Perseus Pro V (updated November 9, 2026).'),
        ("Under $100", "guides/best-paddles-under-100.html", "best paddles under $100", "GBX Power Elongated (Gen-3)",
         "On our under-$100 guide, which only includes paddles whose checked maker price is at or under $100. Gearbox lists an 8.0 oz weight, a 16mm core and an elongated shape.", ""),
        ("All-court value", "best-paddles-for-control.html", "best paddles for control", "Glider 2026 Hybrid",
         "On our control list: Luzz describes the Glider 2026 as a paddle for control and lists a hybrid shape and a 16mm core.",
         f'Pickleball Effect names the “LUZZ Glider 2026” <a href="{BPP_PBE}" target="_blank" rel="noopener">best value</a> on its all-court list and best all-court around $100 on its budget list (Hot List read December 17, 2026).'),
    ]
    bpp = []
    for cat, lfn, llab, model, why, note in BPP_PICKS:
        p = byname.get(model)
        if not p: continue
        if lfn != "guides/best-paddles-under-100.html" and not bpp_on(lfn, model): continue
        if lfn == "guides/best-paddles-under-100.html" and not (p["currency"] == "USD" and cur(p) <= 100): continue
        bpp.append((cat, lfn, llab, p, why, note))
    def bpp_specs(p):
        bits = []
        if p.get("weight"): bits.append(f'weight {p["weight"]}')
        if p.get("core"): bits.append(f'core {p["core"]}')
        if p.get("shape"): bits.append(f'shape {p["shape"]}')
        return f'{p["brand"]} lists ' + ", ".join(bits) + "." if bits else f'{p["brand"]} does not publish weight, core or shape.'
    bpp_cards = "".join(
        f'<div class="card"><h3>{e(cat)}: <a href="{slug(p)}">{e(p["brand"])} {e(p["model"])}</a></h3>'
        f'<p>{e(why)}</p><p class="meta">{e(bpp_specs(p))}</p>' + (f'<p class="meta">{note}</p>' if note else "")
        + f'<p class="meta">Full list: <a href="{lfn}">{e(llab)}</a> · Code page: <a href="discount-codes/{re.sub(r"[^a-z0-9]+", "-", p["brand"].lower()).strip("-")}.html">{e(p["brand"])} discount codes</a></p></div>'
        for cat, lfn, llab, p, why, note in bpp)
    bpp_ps = [p for _c, _f, _l, p, _w, _n in bpp]
    bpp_upd = D("price_history.json").get("updated", "")
    bpp_cats = [
        ("best-paddles-for-beginners.html", "Best paddles for beginners", "Spec shortlist: $200 or less, plus a 16mm core option or a wider or hybrid face."),
        ("best-paddles-for-control.html", "Best paddles for control", "Paddles their makers market for control, plus 16mm+ hybrids."),
        ("best-paddles-for-power.html", "Best paddles for power", "Paddles their makers market for power."),
        ("best-paddles-for-tennis-players.html", "Best pickleball paddles for tennis players", "Elongated shape and a 16mm core option."),
        ("guides/best-paddles-under-100.html", "Best paddles under $100", "Only paddles whose checked maker price is at or under $100."),
        ("best-elongated-paddles.html", "Best elongated paddles", "Every paddle whose shape field includes elongated."),
        ("best-16mm-paddles.html", "Best 16mm paddles", "Every paddle whose core field lists 16mm."),
        ("best-full-foam-paddles.html", "Best full foam paddles", "Paddles whose makers describe the core itself as foam."),
        # Dec 23, 2026 money page audit: link the live category lists the hub did not link when it was published on Dec 23.
        ("best-paddles-for-intermediate.html", "Best pickleball paddles for intermediate players", "Hybrid or widebody face, 16mm core option, mid-weight, current maker price over $100."),
        ("best-paddles-for-advanced.html", "Best pickleball paddles for advanced players", "Elongated shape option, 16mm core option, current maker price of $150 or more."),
        ("best-lightweight-paddles.html", "Best lightweight pickleball paddles", "Maker-published weight of 7.8 oz or less in at least one version."),
        ("best-widebody-paddles.html", "Best widebody pickleball paddles", "Every paddle whose maker sells a widebody shape."),
        ("best-paddles-for-spin.html", "Best pickleball paddles for spin", "Paddles whose makers make a specific spin claim, grouped by that claim."),
        ("best-paddles-for-tennis-elbow.html", "Best pickleball paddles for tennis elbow", "16mm or thicker cores with maker-described foam in the core or at the edges, plus the 19mm LUXX. Not medical advice."),
        ("best-paddles-for-seniors.html", "Best pickleball paddles for seniors", "Widebody, hybrid or Epic shape, 16mm+ core, and maker weight starting at 8.0 oz or lighter. Not medical advice."),
        ("best-paddles-for-women.html", "Best pickleball paddles for women", "Published grip below 4.25 inches, or lightest published weight of 7.8 oz or less. Not a claim that a paddle is made for women."),
        ("best-quiet-pickleball-paddles.html", "Best quiet pickleball paddles", "USA Pickleball Quiet Category certified paddles with dated prices and sourced quiet claims."),
        ("best-pickleball-paddles-for-kids.html", "Best pickleball paddles for kids", "Verified junior and youth paddles with maker specs, dated prices and age sizing."),
        ("pro-paddles.html", "What paddle do the pros use?", "Paddles listed on official PPA Tour player profiles."),
        ("paddle-quiz.html", "Paddle quiz", "Three questions, three spec-matched picks."),
        ("compare.html", "Compare paddles", "Head-to-head spec pages and every best-of list."),
        ("paddles.html", "Paddle database", "Every paddle we track, with maker specs and latest checked price."),
    ]
    bpp_faq = [
        ("What is the best pickleball paddle in 2026?",
         "There isn't one best paddle for everyone. Independent reviewers split their 2026 lists by playing style, and so do we. This page gives one pick per category from our own lists: beginners, control, power, tennis players, under $100 and all-court value. Start with the category that fits how you play."),
        ("How did DropThePickle choose these picks?",
         "Each pick is a paddle in our database that is already on our own list for that category. The specs shown are the maker's published weight, core and shape, and prices are the maker's own price from our latest check, with the check date. Where an independent reviewer labels the same paddle, we say so and link the review. We have not playtested these paddles and we do not give scores."),
        ("Where do the prices on this page come from?",
         "From each maker's own website, checked by us and dated in the table. Prices change, and some paddles are on sale, so confirm the price at checkout. Brand discount codes are on our discount codes pages."),
        ("Is a more expensive paddle always better?",
         "Not necessarily. Pickleball Effect says price doesn't guarantee better performance, and some of its Hot List winners cost less than other paddles. Pick the shape, core and weight that fit your game and budget."),
        ("Do I need a USA Pickleball approved paddle?",
         "For USA Pickleball sanctioned tournaments, check the exact model on the official USA Pickleball approved paddle list before you buy or play. Approval is per model, so check the version you plan to use."),
        ("Which paddle database is this based on?",
         "Our paddle database, a short list of major-brand models with specs copied from each maker. It is not a catalog of every paddle on the market, so a paddle missing here is not a judgment on it."),
    ]
    bpp_faq_html = '<h2>Best pickleball paddles FAQ</h2>' + "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in bpp_faq)
    bpp_sources = [
        ("Pickleball Effect: The Best Pickleball Paddles of 2026 (Hot List)", BPP_PBE, "lab and on-court tested; LUZZ Glider 2026 best value all-court; read " + BPP_CHECKED),
        ("Pickleheads: Best pickleball paddles in 2026", BPP_PH, "JOOLA Pro V best pro pick; updated November 9, 2026; read " + BPP_CHECKED),
        ("Pickleball Central: Best Pickleball Paddles of 2026", BPP_PBC, "Boomstik best for power; updated October 2026; read " + BPP_CHECKED),
        ("USA Pickleball: Approved Paddle List", BPP_USAP, "official list of USA Pickleball approved paddles; read " + BPP_CHECKED),
    ] + [(f'{p["brand"]} {p["model"]}: maker spec page', p["source_url"], "weight, core and shape") for p in bpp_ps if p.get("source_url")]
    bpp_src_html = '<h2>Sources</h2><ul class="ll">' + "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a> — {e(n)}</li>' for t, u, n in bpp_sources) + '</ul>'
    bpp_title = "Best Pickleball Paddles 2026 by Category"
    bpp_desc = "Best pickleball paddles 2026 by category: picks for beginners, control, power, tennis players and under $100, with maker specs and dated prices."
    bpp_body = (
        f'<h1>Best Pickleball Paddles 2026</h1>{DISC}'
        '<p>There is no single best pickleball paddle for 2026. The right one depends on your level, your budget and whether you want control, power or a mix. '
        f'This hub gives one pick for each kind of player, chosen from the paddles in our database and our own category lists, with the maker\'s published specs. Below the picks you can jump to the full list for your category. DropThePickle has not playtested these paddles, and this is not a scored ranking.</p>'
        f'{own_codes.volair_link(OWN, "Looking at a Volair paddle?")}'
        f'<p class="meta">Specs come from each maker\'s own product page. {price_checked(bpp_upd, fmt, e, label="Maker prices last checked")}</p>'
        f'<h2>Our picks by category</h2><div class="grid">{bpp_cards}</div>'
        + spec_table(bpp_ps, "Maker specs and latest checked maker price for each category pick. Not a playtest.") +
        '<h2>Browse by category</h2><ul class="ll">' + "".join(f'<li><a href="{f}">{e(t)}</a>: {e(d)}</li>' for f, t, d in bpp_cats) + '</ul>'
        '<h2>How we pick</h2><p>Every pick on this page is a paddle in our database that already appears on our own list for that category, such as the beginner shortlist, the control list or the under-$100 guide. '
        'Those lists are spec filters built from the makers\' published weight, core thickness and shape, and from our dated checks of each maker\'s price. '
        f'Where an independent reviewer gives the same paddle a category label, we note it and link the source: <a href="{BPP_PBE}" target="_blank" rel="noopener">Pickleball Effect\'s Hot List</a>, <a href="{BPP_PH}" target="_blank" rel="noopener">Pickleheads\' best paddles of 2026</a> and <a href="{BPP_PBC}" target="_blank" rel="noopener">Pickleball Central\'s best paddles of 2026</a>, all read on December 17, 2026. '
        'We do not copy their scores, and we do not claim to have tested any paddle ourselves. New to paddle specs? Read <a href="guides/how-to-choose-a-paddle.html">how to choose a paddle</a>.</p>'
        '<h2>Before you buy</h2><p>Check <a href="/discount-codes">pickleball discount codes</a> and <a href="deals.html">current paddle deals</a> before you pay full price. '
        'Playing sanctioned events? See <a href="guides/usap-approved-paddles.html">USA Pickleball approved paddles</a>. '
        'Still deciding? Take the <a href="paddle-quiz.html">paddle quiz</a> or put two paddles side by side on <a href="compare.html">compare paddles</a>.</p>'
        + bpp_faq_html + bpp_src_html
    )
    bpp_schema = [item_list(bpp_ps, "Best pickleball paddles 2026: picks by category"),
                  {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in bpp_faq]}]
    page("best-pickleball-paddles.html", bpp_title, bpp_body, bpp_desc,
         fresh={"desc": bpp_desc, "picks": [(c, p["brand"], p["model"]) for c, _f, _l, p, _w, _n in bpp], "rows": [fresh_p(p) for p in bpp_ps], "faq": bpp_faq},
         schema=bpp_schema)
    list_links.insert(0, ("best-pickleball-paddles.html", bpp_title))
    for p in bpp_ps: on_list.setdefault(id(p), []).append(("best-pickleball-paddles.html", bpp_title))
    for write in detail_pages: write()  # paddle detail pages, now that every best-of list is known
    # hub
    cmp_table = spec_table(sorted(PP, key=lambda p: (p["brand"].lower(), p["model"].lower())), "Every paddle in this database: maker price, check date, and published specs. Not a playtest.")
    page("compare.html", "Pickleball Paddle Comparisons: Head-to-Head", f'<h1>Compare pickleball paddles</h1><p class="meta">Head-to-head pages pair paddles that share a brand, or one elongated paddle from each of two brands. Best-of lists are spec filters. The table below is maker facts: latest checked price, the date of that check, weight, core, shape, and the maker spec page. Notes on a head-to-head page are our reading of those fields. None of these pages is a playtest or a performance ranking.</p>'
         # Dec 21, 2026 indexing audit (P0): editorial intro on how to compare paddles.
         '<h2>How to compare pickleball paddles</h2>'
         '<p>Start with shape and dimensions. Paddles are usually grouped as elongated, standard (sometimes called widebody) or hybrid, and makers often publish the length and width in inches. '
         'An elongated shape adds reach, while a wider shape usually gives a bigger sweet spot. '
         'Our <a href="guides/elongated-vs-standard-paddle.html">elongated vs standard paddle guide</a> explains that tradeoff and the rule that length plus width cannot exceed 24 inches.</p>'
         '<p>Next, look past the weight on a scale. Swing weight describes how heavy a paddle feels when you swing it, so two paddles with the same listed ounces can feel very different in the hand. '
         'Twist weight describes how much the paddle twists on off-center contact, which affects stability and forgiveness. '
         '<a href="guides/pickleball-swing-weight.html">Pickleball swing weight</a> explains both numbers and lists the maker figures we have recorded.</p>'
         '<p>Core thickness, listed in millimetres, changes how a paddle plays too. Thicker cores, such as 16mm, are often chosen for control and a softer feel, while thinner cores, such as 14mm, are often chosen for pop. '
         'See <a href="guides/14mm-vs-16mm-pickleball-paddles.html">14mm vs 16mm pickleball paddles</a> for how core thickness relates to feel and maker weights.</p>'
         '<p>Price is the last check. The table below shows the latest maker price we recorded for each paddle and the date of that check. '
         'Prices change, and a discount code or sale can change what you pay, so confirm the price before you buy.</p>'
         '<p>To compare two paddles, put their shapes, swing weight, twist weight, core thickness and latest checked price side by side. '
         'The head-to-head pages below do this for paired paddles, and the best-of lists filter paddles by spec. None of it is a playtest. '
         'If you are still working out what you want, start with <a href="guides/how-to-choose-a-paddle.html">how to choose a paddle</a>.</p>'
         f'<h2>Maker specs side by side</h2>{cmp_table}<h2>Head to head</h2><ul class="ll">{"".join(f"<li><a href={chr(34)}{f}{chr(34)}>{e(t)}</a></li>" for f, t in vs_links)}</ul><h2>Best-of lists</h2><ul class="ll">{"".join(f"<li><a href={chr(34)}{f}{chr(34)}>{e(t)}</a></li>" for f, t in list_links)}</ul><h2>All paddles</h2><ul class="ll">{"".join(f"<li><a href={chr(34)}{slug(p)}{chr(34)}>{e(p[chr(98)+chr(114)+chr(97)+chr(110)+chr(100)])} {e(p[chr(109)+chr(111)+chr(100)+chr(101)+chr(108)])}</a></li>" for p in PP)}</ul>',
         "Compare pickleball paddles head to head: Selkirk Era vs Omni and more, with maker specs and latest checked prices, plus best-of spec lists.",
         raw_title=True, fresh={"vs": [fn for fn, _t in vs_links], "lists": [fn for fn, _t in list_links]}, schema=[item_list(PP, "All paddles")])
    # deals
    deals = sorted([p for p in PP if ph(p).get("drop") or ph(p).get("sale")], key=lambda p: -(1 - cur(p) / (ph(p).get("compare_at") or ph(p).get("previous") or cur(p))))
    def dcard(p):
        h = ph(p); ref = h.get("compare_at") if h.get("sale") else h.get("previous"); pct = round(100 * (1 - cur(p) / ref)) if ref else 0
        return pcard(p, f"-{pct}% · " + ("Down from our last recorded price" if h.get("drop") else "vs. the maker's compare-at price") + f" · lowest we've seen {money(p, h.get('low', cur(p)))}", own=True)
    upd = D("price_history.json").get("updated", "")
    # Our own codes (stacking with sales is unconfirmed); one copy handler for the strip and any own-code brand cards.
    OWNSTRIP = (("<h2>Our own code</h2>" + "".join(own_codes.callout(e, oc, details=True) for _b, oc in sorted(OWN.items()))) + own_codes.COPY_JS) if OWN else ""
    # Link-only affiliate partners (config.json DEALS_AFFILIATE_FEATURES: [{name, go, blurb, logo?, active?}]). No code, no
    # discount or commission terms: just a neutral line and a shop button through the partner's /go/<slug> (src/go-links.json).
    # Empty or missing list (or every slug unknown) renders nothing.
    try: GOMAP = json.loads((pathlib.Path(__file__).parent / "src" / "go-links.json").read_text()).get("links", {})
    except Exception: GOMAP = {}
    def lpcard(f):
        url = (GOMAP.get(f.get("go") or "") or {}).get("url")
        if not (f.get("name") and url) or f.get("active") is False: return ""
        blurb = f'<p class="ownhow">{e(f["blurb"])}</p>' if f.get("blurb") else ""
        logo = (f'<img class="lplogo" src="{e(f["logo"])}" alt="{e(f["name"])} logo" width="120" height="40" loading="lazy" decoding="async">' if f.get("logo") else "")
        return (f'<div class="owncode lpfeat"><p class="owntag">Affiliate partner</p>{logo}<p class="ownhead">{e(f["name"])}</p>'
                f'{blurb}'
                f'<a class="btn lpshop" href="{e(url)}" target="_blank" rel="sponsored nofollow noopener">Shop {e(f["name"])} →</a>'
                f'<p class="owndisc"><b>Disclosure:</b> Affiliate link. We may earn a commission at no extra cost to you. <a href="disclosure.html">Details</a>.</p></div>')
    LPCARDS = "".join(lpcard(f) for f in (C.get("DEALS_AFFILIATE_FEATURES") or []))
    LPSTRIP = ('<style>.lpfeat .lpshop{align-self:stretch;min-height:48px;font-size:1.05rem}.lpfeat .lplogo{height:40px;width:auto}.lpfeat .owndisc{font-size:1rem}</style>'
               '<h2>Partner shops</h2>' + LPCARDS) if LPCARDS else ""
    page("deals.html", "Pickleball paddle deals & price drops", f'<h1>Pickleball paddle deals</h1>{DISC}{own_codes.volair_link(OWN)}{OWNSTRIP}{LPSTRIP}<p class="meta">{price_checked(upd, fmt, e)} We check each paddle\'s price on its maker\'s own site (only where robots.txt allows). A <b>price drop</b> means the price fell since our last check. <b>On sale</b> means the maker shows a higher compare-at price. Prices can change at any time, so confirm at checkout.</p>'
         # Dec 21, 2026 indexing audit (P0): editorial intro on how prices and codes are checked.
         '<h2>How we check pickleball paddle deals</h2>'
         '<p>Every price on this page comes from the paddle maker\'s own website, checked on the maker\'s product page where the site\'s robots.txt allows it. '
         'We do not post a sale that the maker\'s page does not show. '
         'Each deal card shows the current maker price, what it is compared with, and the lowest price we have recorded for that paddle.</p>'
         '<p>A <b>price drop</b> means the maker\'s price is lower than the price we recorded at our previous check. <b>On sale</b> means the maker shows a higher compare-at price next to the current price. '
         'The lowest price we have seen helps you judge a deal: if today\'s price is above that low, the paddle has been cheaper before. '
         'Confirm the price at checkout.</p>'
         '<p>Discount codes are tracked separately. Our <a href="discount-codes.html">pickleball discount codes</a> page lists the codes brands gave DropThePickle and the creator codes we track, '
         'with the date each code was last found on its source page. Codes that disappear from their source are removed. '
         'Most brands allow one code per order, and a brand may exclude sale items from a code, so a code and a sale price may not combine. Check your cart total before you pay.</p>'
         '<p>A lower price does not make a paddle the right fit. Before you buy, compare shape, core thickness, weight and grip size in <a href="guides/how-to-choose-a-paddle.html">how to choose a paddle</a>. '
         'The <a href="price-tracker.html">Paddle Price Tracker</a> shows popular paddles with their price history.</p>'
         f'{__import__("bf_card").html("deals", OWN)}<p class="meta"><a href="discount-codes.html"><b>See current discount codes →</b></a> · <a href="price-tracker.html"><b>Paddle Price Tracker →</b></a> · <a href="guides/pickleball-gift-guide-2026.html"><b>Pickleball gift guide 2026 →</b></a> · <a href="deals/holiday-pickleball-deals-2026.html"><b>Holiday paddle deals 2026 →</b></a> · <a href="guides/best-paddles-under-100.html"><b>Best paddles under $100 (2026) →</b></a> · Shopping for touch? See <a href="best-paddles-for-control.html"><b>best paddles for control</b></a>.</p><div class="saverow"><a href="best-pickleball-paddles.html">📋 Best pickleball paddles 2026 by category</a></div><div class="grid">{"".join(dcard(p) for p in deals) or "<p>No deals at our last check. Check back later.</p>"}</div>',
         f"Pickleball paddle price drops and maker-site sales, checked on each brand's own page. {price_checked(upd, fmt, e, html=False)}",
         fresh=[fresh_p(p) for p in deals], schema=[item_list(deals)] if deals else None)
    # paddle database (re-rendered with links + badges)
    # Dec 21, 2026: /paddles is the main Paddles tab hub but had 0 links to the 19 best-of lists.
    # Link every spec/playstyle list (plus under-$100) and every brand list (plus Volair) using .saverow (52px min tap targets).
    spec_lists = [(fn, t) for fn, t in list_links if fn not in brand_list_fns] + [("guides/best-paddles-under-100.html", "Best paddles under $100")]
    brand_lists = [(fn, t) for fn, t in list_links if fn in brand_list_fns] + [("guides/best-volair-paddles.html", "Best Volair paddles")]
    browse_lists = (
        '<h2 id="browse-lists">Browse paddles by playstyle &amp; spec</h2>'
        '<nav class="saverow" aria-label="Best-of paddle lists by playstyle and spec">'
        + "".join(f'<a href="{fn}">📋 {e(t)}</a>' for fn, t in spec_lists)
        + '</nav>'
        '<h2>Browse paddles by brand</h2>'
        '<nav class="saverow" aria-label="Best-of paddle lists by brand">'
        + "".join(f'<a href="{fn}">🏓 {e(t)}</a>' for fn, t in brand_lists)
        + '</nav>'
    )
    prow = "".join(f'<tr><td><a href="{slug(p)}"><b>{e(p["brand"])}</b><br>{e(p["model"])}</a> {badge(ph(p), p)}</td><td data-label="Weight">{e(p["weight"])}</td><td data-label="Core">{e(p["core"])}</td><td data-label="Shape">{e(p["shape"])}</td><td data-label="Latest price">{pricecell(p)}</td><td data-label="Where to buy">{buy(p)}</td></tr>' for p in PP)
    page("paddles.html", "Pickleball paddle database", f'<h1>Pickleball paddle database</h1>{DISC}<p><a class="btn" href="paddle-quiz.html" style="min-height:56px;font-size:1.1rem">🎯 Not sure? Take the 3-question paddle quiz →</a></p><p class="meta">Specs and list prices come from each manufacturer\'s own product page (retrieved {e(PD["retrieved"])}). {price_checked(upd, fmt, e)} Blank means the maker doesn\'t clearly publish it. Six Zero prices are in AUD. See <a href="deals.html">current deals</a>, <a href="compare.html">compare paddles</a>, the <a href="price-index.html">price index</a>, or <a href="#browse-lists">best-of lists by spec &amp; brand</a>.</p><div class="tbl"><table class="pdb"><tr><th>Paddle</th><th>Weight</th><th>Core</th><th>Shape</th><th>Latest price</th><th>Where to buy</th></tr>{prow}</table></div>{browse_lists}',
         f"Pickleball paddle specs, core thickness, shape and the latest maker price, sourced from each brand's product page. {price_checked(upd, fmt, e, html=False)}",
         fresh=[fresh_p(p) for p in PP], schema=[item_list(PP)])
    import csv, io
    hist = D("price_history.json"); rows_h = hist.get("paddles", {})
    by_name = {f'{p["brand"]} {p["model"]}': p for p in PP}
    buf = io.StringIO(); writer = csv.writer(buf)
    writer.writerow(["paddle", "currency", "date", "price", "compare_at", "available", "source_url"])
    for name in sorted(rows_h):
        rec = rows_h[name]
        for hrow in rec.get("history") or []:
            writer.writerow([name, rec.get("currency", ""), hrow.get("date", ""), hrow.get("price", ""), hrow.get("compare_at", ""), hrow.get("available", ""), rec.get("source_url", "")])
    (ROOT / "dist" / "price-index.csv").write_text(buf.getvalue())
    def mean(vals): return sum(vals) / len(vals) if vals else None
    def money_n(curcy, amt):
        if not isinstance(amt, (int, float)): return ""
        return ("$" if curcy == "USD" else "A$" if curcy == "AUD" else "") + f"{amt:,.2f}"
    usd_cur = [rec["current"] for rec in rows_h.values() if rec.get("currency") == "USD" and isinstance(rec.get("current"), (int, float))]
    aud_cur = [rec["current"] for rec in rows_h.values() if rec.get("currency") == "AUD" and isinstance(rec.get("current"), (int, float))]
    trs = []
    for name in sorted(rows_h):
        rec = rows_h[name]; p = by_name.get(name); curcy = rec.get("currency") or ""
        label = f'<a href="{slug(p)}">{e(name)}</a>' if p else e(name)
        current, previous = rec.get("current"), rec.get("previous")
        delta = ""
        if isinstance(current, (int, float)) and isinstance(previous, (int, float)):
            delta = money_n(curcy, current - previous)
        avail = "yes" if rec.get("available") is True else "no" if rec.get("available") is False else ""
        src = f'<a href="{e(rec["source_url"])}" target="_blank" rel="noopener">Maker page</a>' if rec.get("source_url") else ""
        trs.append(f'<tr><td>{label}</td><td data-label="Currency">{e(curcy)}</td><td data-label="Current">{money_n(curcy, current)}</td><td data-label="Previous">{money_n(curcy, previous)}</td><td data-label="Change">{delta}</td><td data-label="Low">{money_n(curcy, rec.get("low"))}</td><td data-label="Available">{avail}</td><td data-label="Checked">{e(rec.get("checked") or "")}</td><td data-label="Source">{src}</td></tr>')
    usd_avg, aud_avg = mean(usd_cur), mean(aud_cur)
    page("price-index.html", "Paddle Price Index", f'''<h1>Paddle Price Index</h1>{own_codes.volair_link(OWN, "Pricing a Volair?")}<p class="meta">Every paddle in our price records (updated {e(hist.get("updated", ""))}). The USD number is the unweighted mean of {len(usd_cur)} current USD maker prices ({money_n("USD", usd_avg)}). The AUD number is the unweighted mean of {len(aud_cur)} current AUD maker prices ({money_n("AUD", aud_avg)}). The two currencies are not converted. Change is current minus previous from those records.</p>
<p><a class="btn" href="price-index.csv">Download CSV</a></p>
<div class="tbl"><table class="pidx"><tr><th>Paddle</th><th>Currency</th><th>Current</th><th>Previous</th><th>Change</th><th>Low</th><th>Available</th><th>Checked</th><th>Source</th></tr>{"".join(trs)}</table></div>''',
         "Unweighted means of the current USD and AUD maker prices we have recorded, plus each recorded price and a CSV of the history rows.",
         fresh={"note": "recorded maker prices", "rows": {name: {k: rows_h[name].get(k) for k in ("currency", "current", "previous", "low", "compare_at", "available", "checked")} for name in sorted(rows_h)}})
    # pros' paddles
    def match(x):
        for p in PP:
            if x.get("paddle") and x["paddle"].lower().startswith(p["brand"].lower().split()[0]) and keys(p) and any(re.search(k, x["paddle"], re.I) for k in keys(p)): return p
    rows = ""; cnt = {}
    for x in pros:
        if not x.get("paddle"): continue
        p = match(x); cnt[x["paddle"].split()[0].upper()] = cnt.get(x["paddle"].split()[0].upper(), 0) + 1
        cell = f'<a href="{slug(p)}">{e(x["paddle"])}</a> {badge(ph(p), p)}<br><span class="meta">{pricecell(p)}</span>' if p else e(x["paddle"]) + '<br><span class="meta">not in our database yet</span>'
        rows += f'<tr><td><a href="{e(x["profile"])}" target="_blank" rel="noopener"><b>{e(x["name"])}</b></a></td><td>{cell}</td><td>{buy(p) if p else "-"}</td></tr>'
    brands = ", ".join(f"{k.title()} ({v})" for k, v in sorted(cnt.items(), key=lambda kv: -kv[1]))
    matched, seen = [], set()
    for x in pros:
        mp = match(x)
        if mp and slug(mp) not in seen:
            seen.add(slug(mp)); matched.append(mp)
    page("pro-paddles.html", "What paddle do the pros use?", f'<h1>What paddle do the pros use?</h1>{DISC}<p class="meta">From each player\'s official PPA Tour profile (retrieved {e(P.get("retrieved"))}). Pros often play custom or pre-release versions, and sponsorships change. Brands among these players: {e(brands)}.</p><div class="tbl"><table><tr><th>Player</th><th>Paddle (per profile)</th><th>Buy</th></tr>{rows}</table></div><p class="meta">Players whose profile lists no paddle are left out.</p>',
         "Which paddles top PPA pros list on their official profiles, linked to maker specs and latest checked prices.",
         fresh=[{"name": x.get("name"), "paddle": x.get("paddle")} for x in pros if x.get("paddle")],
         schema=[item_list(matched)] if matched else None)

    # ---------- home ----------
    T, N, tcard, ncard, rcard, signup = X["T"], X["N"], X["tcard"], X["ncard"], X["rcard"], X["signup"]
    nudge, NUDGEJS, ST, SB = X["nudge"], X["NUDGEJS"], X["SIGNUP_TITLE"], X["SIGNUP_BLURB"]
    teaser = [x for x in pros if x.get("paddle")][:8]
    def av(n): return "".join(w[0] for w in n.split()[:2]).upper()
    pt = "".join(f'<a class="pro" href="pro-paddles.html" style="text-decoration:none;color:inherit"><span class="av">{e(av(x["name"]))}</span><span><b>{e(x["name"])}</b><br><span class="meta">{e(x["paddle"])}</span></span></a>' for x in teaser)
    dl = deals or sorted(PP, key=cur)[:6]
    def top5row(i, p):
        h = ph(p); ref = h.get("compare_at") if h.get("sale") else h.get("previous"); pct = round(100 * (1 - cur(p) / ref)) if ref else 0
        was = f'<s>{money(p, ref)}</s>' if ref and ref > cur(p) else ""
        why = "price drop" if h.get("drop") else "on sale"
        return (f'<li><a class="th" href="{slug(p)}" aria-label="{e(p["brand"])} {e(p["model"])}">{img(p, w=200, eager=i <= 3)}<span class="rk">{i}</span></a><div class="bd">'
                f'<h3><a href="{slug(p)}">{e(p["brand"])} {e(p["model"])}</a></h3>'
                f'<p class="fr">{e(p["brand"])} store · {why} · checked {fmt(h.get("checked"))}</p>'
                f'<div class="px">{money(p, cur(p))}{was}{f"<span class={chr(34)}off{chr(34)}>-{pct}%</span>" if pct > 0 else ""}</div>'
                f'<a class="btn go" href="{e(p["buy_url"])}" rel="sponsored nofollow noopener" target="_blank">Get deal →</a></div></li>')
    top5 = (f'<h2 id="top5">Top 5 paddle deals <a class="seemore" href="deals.html">All →</a></h2><ol class="top5">{"".join(top5row(i, p) for i, p in enumerate(deals[:5], 1))}</ol><p class="more">Prices from makers\' own sites. {price_checked(upd, fmt, e)} Confirm at checkout.</p>{__import__("save_gear").html()}') if deals else ""  # Nov 19, 2026: full Save-on-gear row (codes, deals, tracker) replaces the small inline "Find a discount code" link under the home Top 5
    home = __import__('worlds_card').html() + f'''<section class="topwrap"><div class="in"><div class="hstrip"><span class="dill"><picture><source srcset="avatar.avif" type="image/avif"><source srcset="avatar.webp" type="image/webp"><img src="avatar.png" alt="Big Dill, the DropThePickle mascot" width="68" height="68"></picture></span><div><span class="eyebrow"><i></i>Updated daily</span><h1>Pickleball news, paddle prices and codes</h1><p>DropThePickle tracks pickleball paddle prices, discount codes and pro events. Compare maker-sourced specs and dated price checks, then follow the original tournament and review sources. We do not claim to have playtested the paddles. {len(deals)} paddle deals, prices checked {fmt(upd)}.</p></div></div>
{top5}</div></section>
<main>
{__import__("bf_card").html("home", OWN)}
{nudge("home", "home", ST, SB)}
{X.get("BUZZ_TEASER","")}
<h2 id="start">Start here</h2>
<p class="meta">New to the sport, or shopping for a paddle? These guides use the USA Pickleball rulebook and the maker specs already on this site. No invented prices.</p>
<div class="grid secs">
<a class="card" href="guides/pickleball-rules-for-beginners.html"><h3>Rules for beginners</h3><div class="meta">Serve, kitchen, scoring →</div></a>
<a class="card" href="guides/how-to-dink.html"><h3>How to dink</h3><div class="meta">The soft kitchen shot →</div></a>
<a class="card" href="guides/how-to-choose-a-paddle.html"><h3>Choose a paddle</h3><div class="meta">Budget, shape, core, weight →</div></a>
<a class="card" href="guides/paddle-weight-and-core.html"><h3>Weight and core</h3><div class="meta">Ounces and millimetres →</div></a>
<a class="card" href="guides/best-paddles-under-100.html"><h3>Under $100</h3><div class="meta">Only checked maker prices →</div></a>
<a class="card" href="price-index.html"><h3>Price index</h3><div class="meta">Every recorded maker price →</div></a>
<a class="card" href="tournaments.html"><h3>Pro events</h3><div class="meta">Dates from the PPA feed →</div></a>
</div>
<div class="card spot"><a href="creators/ryan-morneau.html"><img loading="lazy" decoding="async" width="480" height="360" src="https://i.ytimg.com/vi/Q7zUZLXK_gE/hqdefault.jpg" alt="The Most Important Singles Shots, a Pickleball Breakdowns clip"></a><div><span class="tag b-pub">Creator spotlight</span><h3><a href="creators/ryan-morneau.html">Ryan Morneau · Pickleball Breakdowns</a></h3><p>Match breakdowns and strategy tips. James Madison University reported him as the No. 1-ranked collegiate singles player.</p><p class="ll1"><a href="creators/ryan-morneau.html">Watch his latest clips</a></p></div></div>
<h2>Big Dill's Picks <a class="seemore" href="deals.html">All deals →</a></h2><p class="meta"><a href="discount-codes.html"><b>Pickleball discount codes →</b></a> Working coupon codes for Selkirk, CRBN, Six Zero, Gearbox and more, checked daily.</p>{own_codes.volair_link(OWN, "New:")}<div class="rail">{"".join(pcard(p) for p in dl[:8])}</div>
<h2>Latest reviews <a class="seemore" href="reviews.html">All reviews →</a></h2><div class="grid">{"".join(rcard(v, False) for v in R.get("items", [])[:6])}</div>
<section class="dark"><div class="in"><h2>Up next on tour <a class="seemore" href="tournaments.html">Full schedule →</a></h2><div class="strip">{"".join(tcard(t) for t in T.get("items", [])[:6])}</div></div></section>
<h2>Headlines <a class="seemore" href="news.html">All news →</a></h2><div class="grid">{"".join(ncard(n) for n in N.get("items", [])[:6])}</div>
<h2>What the pros play <a class="seemore" href="pro-paddles.html">See all →</a></h2><div class="pros">{pt}</div>
<h2>Find your paddle</h2><div class="grid secs"><a class="card" href="paddle-quiz.html"><h3>🎯 Take the paddle quiz</h3><div class="meta">3 questions, 3 picks →</div></a>{"".join(f'<a class="card" href="{f}"><h3>{e(t)}</h3><div class="meta">Spec filter →</div></a>' for f, t in list_links)}</div>
{nudge("home-bottom", "homeb", "Don't miss the next code", "New codes and price drops show up most days. Join the list and we'll email you when good ones land. Unsubscribe any time by emailing us.")}{NUDGEJS}
</main>'''
    page("index.html", "Pickleball news, paddle deals & prices", home,
         "Daily pickleball news, verified paddle discount codes and dated price checks. All things pickleball, free for everyone.",
         full=True,
         fresh={"h1": "Pickleball news, paddle prices and codes",
                "worlds_card": "semifinals Sat Nov 7; championship Sunday Nov 8",
                "deals": [fresh_p(p) for p in dl[:8]],
                "buzz": [(b.get("title"), b.get("status")) for b in D("buzz.json").get("items", [])[:3]],
                "start": ["guides/pickleball-rules-for-beginners.html", "guides/how-to-dink.html", "guides/how-to-choose-a-paddle.html", "guides/paddle-weight-and-core.html", "guides/best-paddles-under-100.html", "price-index.html", "tournaments.html", "creators/ryan-morneau.html"],
                "reviews": [(v.get("title"), v.get("date"), v.get("link")) for v in R.get("items", [])[:6]],
                "news": [(n.get("title"), n.get("date"), n.get("link")) for n in N.get("items", [])[:6]],
                "events": [(t.get("name"), t.get("start"), t.get("end"), t.get("location")) for t in T.get("items", [])[:6]],
                "pros": [(x.get("name"), x.get("paddle")) for x in teaser]},
         schema=[item_list(dl[:8])] if dl else None)
    gl = [("guides/how-to-choose-a-paddle.html","How to choose a paddle","Budget, shape, core, weight"),("guides/pickleball-gift-guide-2026.html","Pickleball gift guide 2026","Gifts by budget, dated prices"),("guides/pickleball-paddles-under-30.html","Pickleball paddles under $30","Retailer-confirmed prices only"),("guides/six-zero-paddle-review.html","Six Zero paddle lineup","Models, specs and US prices"),("events/opendoor-pickleball-world-championships.html","PPA Worlds 2026","Dates, venue, parking, tickets"),("guides/best-paddles-under-100.html","Best pickleball paddles under $100","Verified maker prices, dated"),("guides/pickleball-rules-for-beginners.html","Rules for beginners","Serve, kitchen, scoring"),("guides/pickleball-terms.html","Pickleball terms","Glossary of slang, shots and rules"),("guides/how-to-dink.html","How to dink","The soft kitchen shot"),("guides/how-to-stop-popping-up-pickleball.html","How to stop popping up the ball","5 fixes, 4 drills, pop-up defense"),("guides/pickleball-drills.html","Pickleball drills","10 drills for partners and solo"),("guides/pickleball-warmup.html","Pickleball warm-up routine","5 to 10 minutes, dynamic moves, dinking"),("guides/pickleball-kitchen-rules.html","Pickleball kitchen rules","NVZ faults, paddle touch, momentum"),("guides/pickleball-round-robin.html","Pickleball round robin charts","Generator and charts, 4 to 16 players"),("guides/how-to-keep-score-in-pickleball.html","How to keep score in pickleball","Doubles 0-0-2, singles, rally scoring"),("guides/third-shot-drop.html","Third shot drop","How to hit it, drop vs drive"),("guides/pickleball-stacking.html","Pickleball stacking","Serve and return stacks, the rules"),("guides/pickleball-doubles-strategy.html","Pickleball doubles strategy","Kitchen line, the middle, partner calls"),("guides/singles-pickleball-strategy.html","Singles pickleball strategy","Deep serves, the center, passing shots"),("guides/pickleball-reset.html","Pickleball reset shot","Soft defense, reset vs attack"),("guides/how-to-beat-a-banger.html","How to beat a banger","Block, let it go, keep it low"),("guides/pickleball-split-step.html","Pickleball split step","Timing, landing, footwork drills"),("guides/pickleball-return-of-serve.html","Pickleball return of serve","Rules, where to aim, drills"),("guides/how-to-serve-in-pickleball.html","How to serve in pickleball","2026 serve rules, technique, targets"),("guides/how-to-lob-in-pickleball.html","How to lob in pickleball","When, where to aim, defending it"),("guides/how-to-smash-in-pickleball.html","How to smash in pickleball","Overhead footwork, trophy position, aim"),("guides/pickleball-erne.html","What is an erne in pickleball","Rules, setup, how to defend it"),("guides/tennis-vs-pickleball.html","Tennis vs pickleball","Court, net, serve, scoring compared"),("guides/pickleball-eye-protection.html","Pickleball eye protection","Rules, ASTM F3164 goggles, if you're hit"),("guides/pickleball-in-cold-weather.html","Pickleball in cold weather","Cracked balls, warm-up, layers, wind chill"),("guides/pickleball-swing-weight.html","Pickleball swing weight","What it means, chart of maker numbers"),("guides/how-to-choose-pickleball-shoes.html","How to choose pickleball shoes","Court vs running shoes, indoor vs outdoor"),("best-mens-pickleball-shoes.html","Best men's pickleball shoes","Men's pickleball shoes from maker pages, dated list prices"),("guides/pickleball-court-dimensions.html","Pickleball court dimensions","Court size, kitchen, net height, space"),("guides/pickleball-grip-size.html","Pickleball grip size and regrip","Measure your hand, overgrip, regrip"),("guides/paddle-weight-and-core.html","Paddle weight and core","Ounces and millimetres"),("guides/14mm-vs-16mm-pickleball-paddles.html","14mm vs 16mm pickleball paddles","Core thickness, feel, maker weights"),("guides/elongated-vs-standard-paddle.html","Elongated vs standard paddle","Reach vs sweet spot, 24-inch rule"),("guides/franklin-whip-paddle.html","Franklin WHIP paddle","Price, specs, 14mm vs 16mm"),("guides/usap-approved-paddles.html","USA Pickleball approved paddles","USAP vs UPA-A lists, 2027 blackout rule"),("guides/is-my-paddle-dead.html","Is my paddle dead? Core crush signs","Symptoms, tests, when to replace"),("guides/pickleball-rules-cheat-sheet-2026.html","2027 pickleball rules cheat sheet","USA Pickleball 2027 rulebook & changes"),("guides/how-to-read-dupr-ratings.html","How to read DUPR ratings","Scale, calculation, percentiles"),("guides/pickleball-skill-levels.html","Pickleball skill levels","1.0 to 5.5+, what a 3.5 looks like"),("best-paddles-for-beginners.html","Best paddles for beginners","Spec filter"),("best-paddles-for-intermediate.html","Best paddles for intermediate players","Hybrid and widebody spec filter"),("best-widebody-paddles.html","Best widebody paddles","Every widebody shape in our database"),("best-paddles-for-tennis-elbow.html","Best paddles for tennis elbow","16mm+ cores with foam builds, spec filter"),("best-paddles-for-advanced.html","Best paddles for advanced players","Elongated 16mm spec filter, $150 and up"),("best-paddles-for-seniors.html","Best paddles for seniors","Forgiving 16mm+ spec filter, <=8.0 oz"),("best-paddles-for-women.html","Best paddles for women","Grip below 4.25 in or light weight spec filter"),("best-quiet-pickleball-paddles.html","Best quiet pickleball paddles","USAP Quiet Category certified list"),("best-pickleball-paddles-for-kids.html","Best pickleball paddles for kids","Junior specs, dated prices, age sizing"),("price-index.html","Paddle Price Index","Every recorded maker price")]
    # Dec 21, 2026 indexing audit (P0): the guides hub gets an editorial intro, section groupings, the 3 guides it did
    # not link (best Volair paddles, how to watch pro pickleball, indoor vs outdoor balls), a descriptive title and a
    # current meta description.
    gl = gl + [("guides/beginner-pickleball-mistakes.html", "Beginner pickleball mistakes", "8 common habits and how to fix them"),
               ("guides/how-to-improve-your-dupr.html", "How to improve your DUPR rating", "Verified play, 0.5 rule, coaching"),
               ("guides/pickleball-paddle-tuning.html", "Pickleball paddle tuning", "Where to put lead or tungsten tape"),
               ("guides/lob-serve-pickleball.html", "Lob serve in pickleball", "Is it legal, how to hit and return it"),
               ("guides/pickleball-transition-zone.html", "Pickleball transition zone", "Where to stand, when to move up or reset"),
               ("guides/pickleball-speed-up.html", "Pickleball speed up", "When to attack, compact swing, where to aim"),
               ("guides/pickleball-footwork.html", "Pickleball footwork drills", "Solo and partner drills for beginners"),
               ("guides/pickleball-in-the-wind.html", "Pickleball in the wind", "Serves, lobs and shot choices on windy days"),
               ("guides/mixed-doubles-pickleball-strategy.html", "Mixed doubles strategy", "Middle balls, roles, communication and patterns"),
               ("guides/how-to-get-better-at-pickleball.html", "How to get better at pickleball", "Skill order, practice plan and solo practice"),
               ("guides/pickleball-topspin.html", "Pickleball topspin", "Low-to-high brush, topspin shots and slice"),
               ("guides/pickleball-forehand.html", "Pickleball forehand", "Grip, swing path, follow-through and drills"),
               ("guides/pickleball-backhand.html", "Pickleball backhand", "Shoulder turn, grip, dink, drive and return"),
               ("guides/pickleball-injuries.html", "Pickleball injuries", "Common injuries, statistics, prevention"),
               ("guides/pickleball-etiquette.html", "Pickleball etiquette", "Open play, line calls, court manners"),
               ("guides/best-volair-paddles.html", "Best Volair paddle by player type", "Power, control, all-court, beginner"),
               ("guides/how-to-watch-pro-pickleball.html", "How to watch pro pickleball", "Where and when to watch the pros"),
               ("guides/indoor-vs-outdoor-pickleball-balls.html", "Indoor vs outdoor pickleball balls", "Holes, specs and pro balls")]
    cards = []
    for f, t, d in gl:
        cards.append((f, t, d))
        if f == "events/opendoor-pickleball-world-championships.html":
            cards.append(("guides/mlp-2027-schedule.html", "MLP 2027 schedule", "Dates, cities, venues and tickets"))
            cards.append(("guides/ppa-2027-schedule.html", "PPA Tour 2027 schedule", "Main tour and Challenger dates and cities"))
    GROUPS = [
        ("Start here: rules and basics", "New to pickleball? Start with the rules, the words players use and how scoring works.",
         ["guides/pickleball-rules-for-beginners.html", "guides/beginner-pickleball-mistakes.html", "guides/pickleball-terms.html", "guides/how-to-keep-score-in-pickleball.html",
          "guides/pickleball-kitchen-rules.html", "guides/pickleball-rules-cheat-sheet-2026.html", "guides/pickleball-etiquette.html",
          "guides/tennis-vs-pickleball.html",
          "guides/pickleball-court-dimensions.html", "guides/how-to-read-dupr-ratings.html", "guides/how-to-improve-your-dupr.html", "guides/pickleball-skill-levels.html"]),
        ("Shots and technique", "How to hit the main shots, from the serve and return to the dink, drop, reset and overhead.",
         ["guides/how-to-serve-in-pickleball.html", "guides/pickleball-return-of-serve.html", "guides/how-to-dink.html",
          "guides/third-shot-drop.html", "guides/pickleball-reset.html", "guides/how-to-beat-a-banger.html", "guides/how-to-stop-popping-up-pickleball.html",
          "guides/how-to-lob-in-pickleball.html", "guides/lob-serve-pickleball.html", "guides/pickleball-backhand.html", "guides/pickleball-forehand.html", "guides/pickleball-topspin.html", "guides/pickleball-speed-up.html", "guides/how-to-smash-in-pickleball.html", "guides/pickleball-erne.html"]),
        ("Strategy, footwork and practice", "Doubles and singles tactics, stacking, footwork, drills, warm-ups and round robin charts.",
         ["guides/pickleball-doubles-strategy.html", "guides/mixed-doubles-pickleball-strategy.html", "guides/singles-pickleball-strategy.html", "guides/pickleball-stacking.html",
          "guides/pickleball-split-step.html", "guides/pickleball-footwork.html", "guides/pickleball-transition-zone.html", "guides/pickleball-drills.html", "guides/how-to-get-better-at-pickleball.html", "guides/pickleball-warmup.html",
          "guides/pickleball-round-robin.html"]),
        ("Choosing a paddle", "Shape, core, weight, swing weight and grip size, plus budget picks and brand lineups.",
         ["guides/how-to-choose-a-paddle.html", "guides/paddle-weight-and-core.html", "guides/14mm-vs-16mm-pickleball-paddles.html",
          "guides/elongated-vs-standard-paddle.html", "guides/pickleball-swing-weight.html", "guides/pickleball-paddle-tuning.html", "guides/pickleball-grip-size.html",
          "guides/is-my-paddle-dead.html", "guides/usap-approved-paddles.html", "guides/best-paddles-under-100.html",
          "guides/pickleball-paddles-under-30.html", "best-paddles-for-beginners.html", "best-paddles-for-intermediate.html",
          "best-widebody-paddles.html", "best-paddles-for-tennis-elbow.html", "best-paddles-for-advanced.html", "best-paddles-for-seniors.html", "best-paddles-for-women.html", "best-quiet-pickleball-paddles.html", "best-pickleball-paddles-for-kids.html", "guides/six-zero-paddle-review.html", "guides/best-volair-paddles.html",
          "guides/franklin-whip-paddle.html", "price-index.html"]),
        ("Gear, health and playing conditions", "Shoes, balls, eye protection, injuries, cold weather and gifts.",
         ["guides/how-to-choose-pickleball-shoes.html", "best-mens-pickleball-shoes.html", "guides/indoor-vs-outdoor-pickleball-balls.html",
          "guides/pickleball-eye-protection.html", "guides/pickleball-injuries.html", "guides/pickleball-in-cold-weather.html", "guides/pickleball-in-the-wind.html", "guides/pickleball-gift-guide-2026.html"]),
        ("Watching pro pickleball", "Where to watch pro events, plus tournament dates and venues.",
         ["guides/how-to-watch-pro-pickleball.html", "guides/mlp-2027-schedule.html", "guides/ppa-2027-schedule.html", "events/opendoor-pickleball-world-championships.html"]),
    ]
    by_fn = {c[0]: c for c in cards}
    placed = [f for _h, _d, fs in GROUPS for f in fs]
    missing = [c[0] for c in cards if c[0] not in placed]
    dupes = [f for f in placed if placed.count(f) > 1 or f not in by_fn]
    if missing or dupes:
        raise SystemExit(f"guides hub grouping out of date: unplaced={missing} unknown_or_duplicate={sorted(set(dupes))}")
    def gcard(f):
        _f, t, d = by_fn[f]
        return f'<a class="card" href="{f}"><h3>{e(t)}</h3><div class="meta">{e(d)} →</div></a>'
    sections = "".join(f'<h2 id="g{i}">{e(h)}</h2><p class="meta">{e(d)}</p><div class="grid secs">{"".join(gcard(f) for f in fs)}</div>'
                       for i, (h, d, fs) in enumerate(GROUPS, 1))
    jump = " · ".join(f'<a href="#g{i}">{e(h)}</a>' for i, (h, _d, _fs) in enumerate(GROUPS, 1))
    intro = (
        '<p>These pickleball guides explain the rules, shots, strategy and paddle choices that come up on the court, in plain language. '
        'They are written for new players learning how a rally works and for players who want to tighten one shot or pick their next paddle.</p>'
        '<p>Each guide starts from published sources. Rules guides follow the USA Pickleball rulebook, and the rules cheat sheet notes what changed in the 2027 edition. '
        'Paddle guides use the specs and prices that makers publish on their own product pages, and they show the date a price was checked. '
        'Where a maker does not publish a spec, the guide says so instead of guessing. DropThePickle does not publish its own paddle ratings or playtest scores, '
        'so paddle guides describe specs, prices and who a paddle may suit rather than ranking how paddles feel.</p>'
        '<p>If you are new, start with <a href="guides/pickleball-rules-for-beginners.html">rules for beginners</a>, the <a href="guides/pickleball-terms.html">pickleball terms glossary</a> '
        'and <a href="guides/how-to-keep-score-in-pickleball.html">how to keep score</a>. To work on a shot, open the shot guides, then use the drills and warm-up routine to practice it. '
        'For doubles or singles tactics, see the strategy guides. If you are shopping, start with <a href="guides/how-to-choose-a-paddle.html">how to choose a paddle</a>, '
        'then compare shape, core thickness, swing weight and grip size in the paddle guides below. You can also put two paddles side by side on the <a href="compare.html">compare page</a>.</p>'
        f'<p class="meta">Jump to a section: {jump}</p>')
    page("guides.html", "Pickleball Guides: Rules, Shots, Strategy and Paddle Buying",
         '<h1>Pickleball guides</h1>' + intro + sections,
         "Plain-language pickleball guides: rules for beginners, scoring, dinks, drops and resets, doubles and singles strategy, and how to choose a paddle by shape, core, weight and grip.",
         schema=[{"@type": "ItemList", "name": "Pickleball guides", "numberOfItems": len(cards), "itemListElement": [
             {"@type": "ListItem", "position": i, "name": by_fn[f][1], "url": absu(f)} for i, f in enumerate(placed, 1)]}])
    import content_pages
    content_pages.make(page, e, fmt, PP, cur, ph)
    import gift_pages  # gift guide 2026 + Black Friday 2026 hub
    gift_pages.make(page, e, fmt, PP, cur, ph, buy, OWN, item_list, absu)
