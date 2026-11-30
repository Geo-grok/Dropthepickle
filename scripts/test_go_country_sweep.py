#!/usr/bin/env python3
"""Unit tests for the go_clicks_classified country_sweep rule (migration 0006).

Rebuilds the go_clicks schema in an in-memory SQLite database, inserts sample
clicks, and checks that 10 distinct countries within 30 minutes are flagged
on every row in the window, while 9 countries, a 31-minute gap, and many
clicks from one country are not. Also checks that src/worker.js stays in sync
(SWEEP_WINDOW_MIN = 30, SWEEP_MIN_COUNTRIES = 10, country_sweep label) and
that handleGo still returns a 302. Existing pair_burst and same-country burst
rules must still work after migration 0006 replaces the view.
"""
from __future__ import annotations

import sqlite3
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WINDOW_MIN = 30
MIN_COUNTRIES = 10
fail = 0

# 10 ISO country codes used to build a sweep. None of SG/BR/IN/GB so a 3-click
# group does not also trip the tighter same-country burst rule.
SWEEP_CC = ["US", "DE", "FR", "MX", "JP", "AU", "ZA", "KE", "BD", "MA"]


def ok(msg: str) -> None:
    print("ok  ", msg)


def bad(msg: str) -> None:
    global fail
    fail += 1
    print("FAIL", msg)


def exec_script(db: sqlite3.Connection, path: Path) -> None:
    db.executescript(path.read_text())


def schema() -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")
    db.row_factory = sqlite3.Row
    for name in (
        "0002_go_clicks.sql",
        "0003_go_clicks_ua.sql",
        "0004_go_clicks_bot_reason.sql",
        "0005_go_clicks_pair_burst.sql",
        "0006_go_clicks_country_sweep.sql",
    ):
        exec_script(db, ROOT / "migrations" / name)
    return db


def insert(
    db: sqlite3.Connection,
    slug: str,
    country: str | None,
    created_at: str,
    *,
    referer_path: str | None = "/discount-codes",
    user_agent: str | None = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36",
    is_bot: int = 0,
    bot_reason: str | None = None,
) -> int:
    cur = db.execute(
        "INSERT INTO go_clicks (slug, referer_path, country, created_at, user_agent, is_bot, bot_reason) "
        "VALUES (?, ?, ?, ?, ?, ?, ?)",
        (slug, referer_path, country, created_at, user_agent, is_bot, bot_reason),
    )
    return int(cur.lastrowid)


def classified(db: sqlite3.Connection, row_id: int) -> sqlite3.Row:
    row = db.execute("SELECT * FROM go_clicks_classified WHERE id = ?", (row_id,)).fetchone()
    if row is None:
        raise AssertionError(f"no classified row for id={row_id}")
    return row


def expect_sweep(db: sqlite3.Connection, row_id: int, label: str) -> None:
    row = classified(db, row_id)
    if row["r_country_sweep"] and row["is_bot_v2"] == 1 and "country_sweep" in (row["bot_reason_v2"] or ""):
        ok(label)
    else:
        bad(
            f"{label}: r_country_sweep={row['r_country_sweep']} is_bot_v2={row['is_bot_v2']} "
            f"reason={row['bot_reason_v2']!r}"
        )


def expect_not_sweep(db: sqlite3.Connection, row_id: int, label: str) -> None:
    row = classified(db, row_id)
    if row["r_country_sweep"]:
        bad(f"{label}: unexpectedly country_sweep reason={row['bot_reason_v2']!r}")
    else:
        ok(label)


def iso(dt: datetime) -> str:
    return dt.strftime("%Y-%m-%dT%H:%M:%S.000Z")


def test_source_sync() -> None:
    worker = (ROOT / "src" / "worker.js").read_text()
    mig = (ROOT / "migrations" / "0006_go_clicks_country_sweep.sql").read_text()
    if f"const SWEEP_WINDOW_MIN = {WINDOW_MIN};" in worker:
        ok("worker.js SWEEP_WINDOW_MIN = 30")
    else:
        bad("worker.js missing `const SWEEP_WINDOW_MIN = 30;`")
    if f"const SWEEP_MIN_COUNTRIES = {MIN_COUNTRIES};" in worker:
        ok("worker.js SWEEP_MIN_COUNTRIES = 10")
    else:
        bad("worker.js missing `const SWEEP_MIN_COUNTRIES = 10;`")
    if 'reasons.push("country_sweep")' in worker:
        ok("worker.js labels a click as country_sweep")
    else:
        bad("worker.js does not push country_sweep")
    if "country_sweep backflag" in worker or "country_sweep') > 0" in worker:
        ok("worker.js back-flags earlier clicks in the sweep window")
    else:
        bad("worker.js has no country_sweep backflag")
    if "status: 302" in worker and "return new Response(null, {" in worker:
        ok("worker.js handleGo still returns 302")
    else:
        bad("worker.js handleGo 302 response missing")
    if "never blocks or alters the redirect" in worker or "Labelling never blocks or alters the redirect" in worker:
        ok("worker.js still documents that labelling does not change the redirect")
    else:
        bad("worker.js lost the 'labelling does not change the redirect' note")
    if "30.0/1440" in mig and ">= 10" in mig and "country_sweep" in mig and "DROP VIEW IF EXISTS go_clicks_classified" in mig:
        ok("migration 0006 view uses +/- 30 min, 10 countries, and country_sweep")
    else:
        bad("migration 0006 missing 30.0/1440, >= 10, country_sweep, or DROP VIEW")
    if "r_country_sweep" in mig and "go_clicks_created_at" in mig:
        ok("migration 0006 adds r_country_sweep and a created_at index")
    else:
        bad("migration 0006 missing r_country_sweep or created_at index")


def test_sweeps() -> None:
    db = schema()
    t0 = datetime(2026, 11, 29, 5, 30, tzinfo=timezone.utc)

    # 1. Classic sweep: 10 countries, different slugs and source pages, spread over 20 minutes.
    # Every click in the window is flagged, including the first.
    ids_classic = []
    pages = ["/", "/discount-codes", "/discount-codes/volair", "/deals", "/best-paddles-for-tennis-players"]
    for i, cc in enumerate(SWEEP_CC):
        rid = insert(
            db,
            f"brand-{cc.lower()}-home",
            cc,
            iso(t0 + timedelta(minutes=2 * i)),
            referer_path=pages[i % len(pages)],
        )
        ids_classic.append(rid)
    for rid, cc in zip(ids_classic, SWEEP_CC):
        expect_sweep(db, rid, f"classic 10-country sweep flags {cc} (including the first click)")

    # 2. Nine countries in 20 minutes is not a sweep.
    t9 = datetime(2026, 11, 19, 12, 0, tzinfo=timezone.utc)
    ids_nine = []
    for i, cc in enumerate(SWEEP_CC[:9]):
        ids_nine.append(insert(db, f"nine-{cc.lower()}", cc, iso(t9 + timedelta(minutes=2 * i))))
    for rid, cc in zip(ids_nine, SWEEP_CC[:9]):
        expect_not_sweep(db, rid, f"9 countries is not a sweep ({cc})")
        if classified(db, rid)["is_bot_v2"] == 0:
            ok(f"9-country cluster stays is_bot_v2=0 ({cc})")
        else:
            bad(f"9-country cluster unexpectedly flagged {cc}: {classified(db, rid)['bot_reason_v2']!r}")

    # 3. Inclusive 30-minute boundary: 9 countries at t0, 10th exactly 30 minutes later.
    t_edge = datetime(2026, 11, 21, 8, 0, tzinfo=timezone.utc)
    ids_edge = []
    for i, cc in enumerate(SWEEP_CC[:9]):
        ids_edge.append(insert(db, f"edge-{cc.lower()}", cc, iso(t_edge)))
    tenth = insert(db, "edge-tenth", SWEEP_CC[9], iso(t_edge + timedelta(minutes=30)))
    for rid in ids_edge:
        expect_sweep(db, rid, "pair at exactly 30 min is flagged (early click)")
    expect_sweep(db, tenth, "pair at exactly 30 min is flagged (10th country)")

    # 4. Just outside the window: 9 at t0, 10th at 31 minutes.
    t_gap = datetime(2026, 11, 21, 14, 0, tzinfo=timezone.utc)
    ids_gap = []
    for cc in SWEEP_CC[:9]:
        ids_gap.append(insert(db, f"gap-{cc.lower()}", cc, iso(t_gap)))
    late = insert(db, "gap-tenth", SWEEP_CC[9], iso(t_gap + timedelta(minutes=31)))
    for rid in ids_gap:
        expect_not_sweep(db, rid, "31-minute gap is not a sweep (early click)")
    expect_not_sweep(db, late, "31-minute gap is not a sweep (late click)")

    # 5. Ten clicks from one country in 20 minutes are not country_sweep
    # (the same-country burst rule may still flag US at 10).
    t_same = datetime(2026, 11, 22, 9, 0, tzinfo=timezone.utc)
    ids_same = [
        insert(db, f"same-us-{i}", "US", iso(t_same + timedelta(minutes=2 * i)), referer_path="/")
        for i in range(10)
    ]
    for rid in ids_same:
        expect_not_sweep(db, rid, "10 clicks from one country are not country_sweep")

    # 6. Lone human click, far from any sweep.
    lone = insert(db, "udrippin-home", "US", "2026-11-27T15:00:00.000Z", referer_path="/discount-codes/udrippin")
    expect_not_sweep(db, lone, "a lone US click is not a sweep")
    if classified(db, lone)["is_bot_v2"] == 0:
        ok("lone browser click stays is_bot_v2=0")
    else:
        bad(f"lone browser click was flagged: {classified(db, lone)['bot_reason_v2']!r}")

    # 7. pair_burst still works after 0006 (same slug, SG then BR 2s later).
    a = insert(db, "selkirk-labs-project-boomstik", "SG", "2026-11-20T12:00:00.000Z", referer_path="/")
    b = insert(db, "selkirk-labs-project-boomstik", "BR", "2026-11-20T12:00:02.000Z", referer_path="/")
    for rid, name in ((a, "first"), (b, "second")):
        row = classified(db, rid)
        if row["r_pair_burst"] and row["is_bot_v2"] == 1 and "pair_burst" in (row["bot_reason_v2"] or ""):
            ok(f"pair_burst still flags the {name} click after 0006")
        else:
            bad(f"pair_burst missed the {name} click after 0006: {row['bot_reason_v2']!r}")
        if row["r_country_sweep"]:
            bad(f"two-country pair should not also be country_sweep ({name})")

    # 8. Same-country SG burst (3 clicks / 10 min) still works and is not country_sweep.
    r1 = insert(db, "burst-one", "SG", "2026-11-20T20:00:00.000Z")
    r2 = insert(db, "burst-two", "SG", "2026-11-20T20:01:00.000Z")
    r3 = insert(db, "burst-three", "SG", "2026-11-20T20:02:00.000Z")
    for rid, name in ((r1, "first"), (r2, "second"), (r3, "third")):
        row = classified(db, rid)
        if row["r_burst"] and row["is_bot_v2"] == 1 and "burst" in (row["bot_reason_v2"] or ""):
            ok(f"same-country SG burst still flags the {name} click after 0006")
        else:
            bad(f"SG burst missed the {name} click after 0006: r_burst={row['r_burst']} reason={row['bot_reason_v2']!r}")
        if row["r_country_sweep"]:
            bad(f"SG burst click {name} should not also be country_sweep")

    # 9. A null-country click sitting inside a 10-country window is still flagged.
    t_null = datetime(2026, 11, 23, 3, 0, tzinfo=timezone.utc)
    ids_null = [
        insert(db, f"nullwin-{cc.lower()}", cc, iso(t_null + timedelta(minutes=i)))
        for i, cc in enumerate(SWEEP_CC)
    ]
    null_id = insert(db, "nullwin-unknown", None, iso(t_null + timedelta(minutes=5)), referer_path=None)
    for rid in ids_null:
        expect_sweep(db, rid, "null-country companion: country row in the window is flagged")
    expect_sweep(db, null_id, "a null-country click inside a 10-country window is flagged")

    # 10. Optional reclassify backfill copies country_sweep onto stored is_bot / bot_reason.
    before = db.execute("SELECT is_bot, bot_reason FROM go_clicks WHERE id = ?", (ids_classic[0],)).fetchone()
    db.executescript((ROOT / "scripts" / "reclassify_go_clicks.sql").read_text())
    after = db.execute("SELECT is_bot, bot_reason FROM go_clicks WHERE id = ?", (ids_classic[0],)).fetchone()
    if before["is_bot"] == 0 and after["is_bot"] == 1 and "country_sweep" in (after["bot_reason"] or ""):
        ok("reclassify_go_clicks.sql backfills country_sweep onto stored rows")
    else:
        bad(f"reclassify did not backfill country_sweep: before={tuple(before)} after={tuple(after)}")

    db.close()


def main() -> int:
    test_source_sync()
    test_sweeps()
    if fail:
        print(f"{fail} country_sweep check(s) failed")
        return 1
    print("country_sweep checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
