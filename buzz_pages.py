"""Pickleball Buzz: one page per story at /buzz/<date>-<slug>, plus the /buzz hub that links to them.

Data: data/buzz.json (hand-curated; update.py never writes it). Story URLs must not move when a headline is edited, so
the first slug issued for a story is kept in data/buzz_slugs.json, keyed by date + first source URL (falling back to the
title). Two stories that share that key (same day, same first source) get a second key of date|source|next source URL,
and that slug is saved too. That file only grows. Unknown /buzz/<x> URLs are sent to the hub by the Worker.
Stories whose summary is shorter than MIN_WORDS still get a page (the hub links to it) but are noindex and stay out of
the sitemap, as are items not marked confirmed.
"""
import json, re, pathlib
ROOT = pathlib.Path(__file__).parent
SLUGS = ROOT / "data" / "buzz_slugs.json"
MIN_WORDS = 60
# Dec 21, 2026 indexing audit (P0): one-paragraph Buzz summaries are noindex,follow unless the story body (the summary
# text, the same count the audit used) reaches INDEX_MIN_WORDS. They stay live and linked from /buzz and the archive.
INDEX_MIN_WORDS = 200

def body_words(b):
    """Story body words: whitespace-separated words of the summary, excluding the template around it."""
    return len((b.get("summary") or "").split())

def body_paragraphs(b):
    return len([x for x in re.split(r"\n\s*\n", (b.get("summary") or "").strip()) if x.strip()])

def _source_urls(b):
    return [s.get("url") for s in b.get("sources", []) if s.get("url")]
def _key(b):
    src = _source_urls(b)[:1] or [b.get("title", "")]
    return f'{b.get("date", "")}|{src[0]}'
def _dup_key(b):
    """A second story with the same date and first source. The next source URL stays put when the headline is edited."""
    urls = _source_urls(b)
    extra = urls[1] if len(urls) > 1 else b.get("title", "")
    return f"{_key(b)}|{extra}"

def _slugify(b):
    words = re.sub(r"[^a-z0-9]+", " ", b["title"].lower().replace("'", "")).split()
    stop = {"a", "an", "the", "and", "of", "to", "in", "on", "for", "at", "is", "as", "with", "by", "from"}
    keep = [w for w in words if w not in stop][:8] or words[:8]
    return f'{b.get("date", "undated")}-' + "-".join(keep)

def _mint(b, used):
    base = _slugify(b); s = base; n = 2
    while s in used: s = f"{base}-{n}"; n += 1
    used.add(s)
    return s
def assign_slugs(items):
    try: reg = json.loads(SLUGS.read_text())
    except Exception: reg = {}
    used = set(reg.values()); out = []; seen_base = set(); keys = []
    for b in items:
        base = _key(b)
        k = base if base not in seen_base else _dup_key(b)
        n = 2
        while k in keys:  # same date, same first two sources: still one saved slug per story
            k = f"{_dup_key(b)}|{n}"; n += 1
        seen_base.add(base); keys.append(k)
        s = reg.get(k)
        if not s:
            s = _mint(b, used); reg[k] = s
        else:
            used.add(s)
        out.append(s)
    if len(set(out)) != len(out):  # registry handed two stories one slug: split the later one and save it
        seen = set()
        for i, s in enumerate(out):
            if s in seen:
                s2 = _mint(items[i], used); out[i] = s2; reg[keys[i]] = s2
            seen.add(out[i])
    SLUGS.write_text(json.dumps(reg, indent=1, sort_keys=True, ensure_ascii=False) + "\n")
    return out

def excerpt(text, limit=220):
    first = re.split(r"(?<=[.!?])\s+", text.strip(), maxsplit=1)[0]
    if len(first) <= limit: return first
    return text[:limit].rsplit(" ", 1)[0].rstrip(",;:") + "…"

def describe(text, limit=155):
    t = re.sub(r"\s+", " ", text).strip()
    return t if len(t) <= limit else t[:limit].rsplit(" ", 1)[0].rstrip(",;:.") + "…"

def make(page, e, fmt, C, B, *, nudge, NUDGEJS, XLAZY, SIGNUP_TITLE, SIGNUP_BLURB, holiday_note, canon):
    items = B.get("items", [])
    slugs = assign_slugs(items)
    base = C["BASE_URL"].rstrip("/")
    def fn_of(s): return f"buzz/{s}.html"
    def sbadge(b): return '<span class="tag b-unconf">⚠ Unconfirmed</span>' if b.get("status") != "confirmed" else '<span class="tag b-conf">Confirmed</span>'
    def indexable(b):
        if b.get("status") != "confirmed" or body_words(b) < MIN_WORDS: return False
        # A one-paragraph story needs INDEX_MIN_WORDS body words to be indexable.
        return body_paragraphs(b) > 1 or body_words(b) >= INDEX_MIN_WORDS
    def tcard(b, s, *, rel=""):
        """Hub/teaser card: headline links to the story page; no embeds, no source list (those live on the story page)."""
        links = "".join(f'<p class="watch"><a href="{e(l["href"])}">{e(l["label"])} →</a></p>' for l in b.get("links", []))
        return (f'<div class="card buzzcard"><div class="pub">{sbadge(b)}</div><h3><a href="{rel}buzz/{s}">{e(b["title"])}</a></h3>'
                f'<div class="meta"><time datetime="{e(b.get("date", ""))}">{fmt(b.get("date"))}</time></div><p>{e(excerpt(b["summary"]))}</p>'
                f'{links}<p class="watch"><a href="{rel}buzz/{s}">Read the story and sources →</a></p></div>')
    teaser = (f'<h2>Pickleball Buzz <a class="seemore" href="buzz.html">All buzz →</a></h2><div class="grid">'
              + "".join(tcard(b, s) for b, s in list(zip(items, slugs))[:3]) + '</div>') if items else ""
    # story pages
    for i, (b, s) in enumerate(zip(items, slugs)):
        fn = fn_of(s); url = canon(fn)
        srcs = "".join(f'<li><a href="{e(x["url"])}" target="_blank" rel="noopener">{e(x["label"])}</a></li>' for x in b.get("sources", []))
        emb = "".join(f'<blockquote class="twitter-tweet" data-dnt="true"><a href="{e(u)}">View post on X</a></blockquote>' for u in b.get("embeds", []))
        if b.get("video_id"): emb += f'<div class="vid"><iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/{e(b["video_id"])}" title="{e(b["title"])}" allowfullscreen></iframe></div>'
        tags = " ".join(f'<span class="tag">{e(t)}</span>' for t in b.get("tags", []))
        links = "".join(f'<p class="watch"><a href="{e(l["href"])}">{e(l["label"])} →</a></p>' for l in b.get("links", []))
        mine = set(b.get("tags", []))
        rel = [(x, xs) for x, xs in zip(items, slugs) if xs != s and mine & set(x.get("tags", []))][:4]
        if len(rel) < 4: rel += [(x, xs) for x, xs in zip(items, slugs) if xs != s and (x, xs) not in rel][:4 - len(rel)]
        more = "".join(f'<li><a href="{e(xs)}">{e(x["title"])}</a> <span class="meta">({fmt(x.get("date"))})</span></li>' for x, xs in rel)
        paras = "".join(f"<p>{e(p)}</p>" for p in re.split(r"\n\s*\n", b["summary"].strip()) if p.strip())
        body = (f'<article><nav class="crumbs" aria-label="Breadcrumb"><a href="../index.html">Home</a> › <a href="../buzz.html">Buzz</a> › <span>Story</span></nav>'
                f'<h1>{e(b["title"])}</h1><p class="meta">Pickleball Buzz · <time datetime="{e(b.get("date", ""))}">{fmt(b.get("date"))}</time> · {sbadge(b)} {tags}</p>'
                f'{paras}{links}<h2>Sources</h2><ul class="srcs ll">{srcs or "<li>No source recorded.</li>"}</ul>'
                f'{f"<div class={chr(34)}buzzx{chr(34)}>{emb}</div>" if emb else ""}'
                f'<p class="meta">DropThePickle summarizes what the linked sources report. Items marked Unconfirmed have no official confirmation.</p>'
                f'<h2>More from Pickleball Buzz</h2><ul class="ll">{more}</ul><p class="ll1"><a href="../buzz.html">All Pickleball Buzz stories →</a></p></article>'
                f'{XLAZY if b.get("embeds") else ""}')
        art = {"@type": "NewsArticle", "headline": b["title"][:110], "datePublished": b.get("date"), "description": describe(b["summary"]),
               "url": url, "mainEntityOfPage": url, "image": [base + "/og-1200x630.png"],
               "author": {"@type": "Organization", "name": C["SITE_NAME"], "url": base + "/"},
               "publisher": {"@id": base + "/#organization"},
               "isBasedOn": [x["url"] for x in b.get("sources", []) if x.get("url")]}
        if b.get("tags"): art["keywords"] = ", ".join(b["tags"])
        crumbs = [{"name": "Home", "url": base + "/"}, {"name": "Pickleball Buzz", "url": canon("buzz.html")}, {"name": b["title"], "url": url}]
        page(fn, b["title"], body, describe(b["summary"]),
             fresh={k: b.get(k) for k in ("title", "summary", "status", "date", "sources", "embeds", "links", "tags", "video_id")},
             schema=[art], crumbs=crumbs, noindex=not indexable(b))
    # hub
    # Dec 21, 2026 indexing audit (P0): the hub repeated most of every story's text. It now shows the latest LATEST_DAYS
    # story dates as cards with a short headline-length teaser, links the older stories by headline in a dated list on the
    # hub, and links a full dated archive at /buzz/archive. Every story stays linked. The title is evergreen instead of
    # data/buzz.json seo_title, which named one Dec 13 story.
    LATEST_DAYS = 3
    pairs = list(zip(items, slugs))
    dates = sorted({b.get("date", "") for b in items}, reverse=True)
    latest_dates = set(dates[:LATEST_DAYS])
    latest = [(b, s) for b, s in pairs if b.get("date", "") in latest_dates]
    older = [(b, s) for b, s in pairs if b.get("date", "") not in latest_dates]
    def hcard(b, s, rel=""):
        return (f'<div class="card buzzcard"><div class="pub">{sbadge(b)}</div><h3><a href="{rel}buzz/{s}">{e(b["title"])}</a></h3>'
                f'<div class="meta"><time datetime="{e(b.get("date", ""))}">{fmt(b.get("date"))}</time></div>'
                f'<p class="watch"><a href="{rel}buzz/{s}">Read the story and sources →</a></p></div>')
    def dated_list(group, rel=""):
        out = []
        for d in sorted({b.get("date", "") for b, _s in group}, reverse=True):
            lis = "".join(f'<li><a href="{rel}buzz/{s}">{e(b["title"])}</a>{"" if b.get("status") == "confirmed" else " (Unconfirmed)"}</li>'
                          for b, s in group if b.get("date", "") == d)
            out.append(f'<h3><time datetime="{e(d)}">{fmt(d)}</time></h3><ul class="ll">{lis}</ul>')
        return "".join(out)
    hub_title = "Pickleball Buzz: Daily Pro Tour, Gear and Industry News"
    il = {"@type": "ItemList", "name": "Pickleball Buzz stories", "numberOfItems": len(items), "itemListElement": [
        {"@type": "ListItem", "position": i, "url": canon(fn_of(s)), "name": b["title"]} for i, (b, s) in enumerate(pairs, 1)]}
    older_html = (f'<h2 id="earlier">Earlier stories</h2><p class="meta">Older Buzz stories, newest first. '
                  f'The <a href="buzz/archive.html">full Buzz archive</a> lists every story by date.</p>{dated_list(older)}') if older else \
                 '<p class="meta">Every story so far is listed above. The <a href="buzz/archive.html">full Buzz archive</a> lists every story by date.</p>'
    page("buzz.html", hub_title,
         f'<h1>Pickleball Buzz</h1><p class="meta">Daily pickleball news from the pro tours, the gear world and the industry (updated {e(B.get("updated", ""))}). Each story has its own page with its sources and any official posts. Items marked <b>Unconfirmed</b> are rumors or chatter with no official confirmation.</p>'
         f'{nudge("buzz", "buzz", SIGNUP_TITLE, SIGNUP_BLURB)}{holiday_note("buzz")}'
         f'<h2>Latest stories</h2><div class="grid">{"".join(hcard(b, s) for b, s in latest) or "<p>No buzz right now.</p>"}</div>'
         f'{older_html}'
         f'{nudge("buzz-bottom", "buzzb", "Like the buzz? Get codes by email", SIGNUP_BLURB)}{NUDGEJS}',
         "Daily pickleball news: PPA, APP and MLP results, paddle and gear launches, rules changes and industry news, each story linked to its sources.",
         schema=[il],
         fresh={"items": [(b.get("title"), b.get("status"), b.get("date"), s) for b, s in pairs]})
    # archive: every story, grouped by date, headline links only
    afn = "buzz/archive.html"
    page(afn, "Pickleball Buzz Archive: Every Story by Date",
         f'<article><nav class="crumbs" aria-label="Breadcrumb"><a href="../index.html">Home</a> › <a href="../buzz.html">Buzz</a> › <span>Archive</span></nav>'
         f'<h1>Pickleball Buzz archive</h1><p class="meta">Every Pickleball Buzz story still on the site, grouped by date, newest first. '
         f'Each headline opens the story page with its sources. For the latest stories, go back to <a href="../buzz.html">Pickleball Buzz</a>.</p>'
         f'{dated_list(pairs, "../")}</article>',
         "Every Pickleball Buzz story by date: pro tour results, gear launches, rules changes and industry news, each linked to its sources.",
         crumbs=[{"name": "Home", "url": base + "/"}, {"name": "Pickleball Buzz", "url": canon("buzz.html")}, {"name": "Archive", "url": canon(afn)}],
         fresh={"items": [(b.get("title"), b.get("status"), b.get("date"), s) for b, s in pairs]})
    return teaser, {"stories": len(items), "indexed": sum(1 for b in items if indexable(b))}
