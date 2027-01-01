#!/usr/bin/env python3
"""Price tracker: reads each paddle's price from its maker's own product page (Shopify product JSON at <url>.js),
only where robots.txt allows. Appends to data/price_history.json and flags drops,
then syncs data/price-tracker.json from it (scripts/sync_tracker.py).
 - drop: today's price is lower than the last different price we recorded
 - sale: maker shows a compare-at (was) price higher than today's price
Usage: python3 scripts/track_prices.py   (update.py runs it; the daily GitHub Action commits the result to main, and the site shows it after the next manual wrangler deploy)"""
import json, pathlib, datetime, urllib.parse as up, urllib.robotparser as rp
import requests
R = pathlib.Path(__file__).parent.parent
UA = "DropThePickleBot"; H = {"User-Agent": f"Mozilla/5.0 (compatible; {UA}/1.0; daily price check; +https://dropthepickle.com/about.html)"}
TODAY = datetime.date.today().isoformat()
PD = json.loads((R / "data/paddles.json").read_text())
HF = R / "data/price_history.json"
hist = json.loads(HF.read_text()) if HF.exists() else {"paddles": {}}
robots = {}
def allowed(url):
    p = up.urlparse(url); base = f"{p.scheme}://{p.netloc}"
    if base not in robots:
        r = rp.RobotFileParser()
        try: r.parse(requests.get(base + "/robots.txt", headers=H, timeout=15).text.splitlines())
        except Exception: r = None
        robots[base] = r
    return bool(robots[base]) and robots[base].can_fetch(UA, url)
def kept_last_good(rec):
    """True if rec holds a price from an earlier successful check, so a failed/skipped check today must not erase it."""
    # status "ok", or an older record whose latest check failed/was skipped but which still holds the earlier good price.
    st = str(rec.get("status") or "")
    return ((st == "ok" or st.startswith(("failed:", "skipped:")))
            and isinstance(rec.get("current"), (int, float)) and bool(rec.get("checked")))
ok = skipped = failed = 0
for p in PD["paddles"]:
    key = f'{p["brand"]} {p["model"]}'
    rec = hist["paddles"].setdefault(key, {"source_url": p["source_url"], "currency": p["currency"], "history": []})
    js = p["source_url"].split("?")[0] + ".js"
    if not (allowed(js) and allowed(p["source_url"])):
        # Keep the last good price (and its own checked date) instead of dropping the paddle from verified lists.
        if kept_last_good(rec): rec["last_check"] = "skipped: robots.txt disallows"
        else: rec["status"] = "skipped: robots.txt disallows"
        skipped += 1; continue
    try:
        j = requests.get(js, headers=H, timeout=20).json()
        price = round(j["price"] / 100, 2); was = j.get("compare_at_price")
        was = round(was / 100, 2) if was else None
        h = rec["history"]
        prev = next((x["price"] for x in reversed(h) if x["date"] != TODAY), None)
        h[:] = [x for x in h if x["date"] != TODAY] + [{"date": TODAY, "price": price, "compare_at": was, "available": j.get("available")}]
        img = j.get("featured_image") or ""
        img = ("https:" + img) if img.startswith("//") else img
        rec.pop("last_check", None)  # a fresh successful check replaces any earlier failed-check note
        rec.update(image=img, current=price, compare_at=was, available=j.get("available"), checked=TODAY, status="ok",
                   previous=prev, drop=bool(prev and price < prev), sale=bool(was and was > price),
                   low=min(x["price"] for x in h))
        ok += 1
    except Exception as ex:
        # A failed check is not a new price. Keep the previous good price, its original checked date and source,
        # and leave status "ok" so pages that only list verified prices keep showing it with that older date.
        # The failure itself is recorded in "last_check" (and printed below), and "checked" is never moved forward.
        if kept_last_good(rec): rec["last_check"] = f"failed: {str(ex)[:80]}"
        else: rec["status"] = f"failed: {str(ex)[:80]}"
        failed += 1
if ok: hist["updated"] = TODAY  # the site's "Prices last checked" date: only move it when at least one price was verified
HF.write_text(json.dumps(hist, indent=1, ensure_ascii=False))
print(f"prices: {ok} ok, {skipped} skipped by robots, {failed} failed; drops: {sum(v.get('drop',False) for v in hist['paddles'].values())}, on sale: {sum(v.get('sale',False) for v in hist['paddles'].values())}")
# Keep data/price-tracker.json in step with what was just verified (same step, same run; see sync_tracker.py).
import sys; sys.path.insert(0, str(R / "scripts")); import sync_tracker; sync_tracker.main()
