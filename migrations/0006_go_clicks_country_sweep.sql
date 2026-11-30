-- /go/<slug> bot labelling v4: distributed multi-country sweeps (see logClick in src/worker.js).
-- country_sweep: 10 or more distinct countries appear among /go clicks within +/- 30 minutes
-- (any slug or source page). Growth's Nov 28-29 sweep (~201 clicks from 56 countries between
-- 2026-11-29 05:30 and 10:00 UTC, 11:30 PM CT Nov 28 to 3:46 AM CT Nov 29) walked
-- /discount-codes and a few other pages one slug at a time. Each country stayed under the
-- same-country burst threshold, and pair_burst (same slug, different country, 5 seconds)
-- caught only 2 of those 201 rows, so 182 stayed is_bot_v2 = 0. A second wave the same
-- afternoon (~18:45-21:00 UTC) had the same shape.
-- Labels only; clicks are never blocked or redirected differently.
-- The worker looks back 30 minutes at write time and best-effort back-flags earlier rows.
-- This view looks both ways, so the first clicks of a sweep, simultaneous inserts, and
-- historical rows are flagged too. Keep 30 minutes and the 10-country floor in sync with
-- SWEEP_WINDOW_MIN and SWEEP_MIN_COUNTRIES in src/worker.js.
-- Replaces the go_clicks_classified view from 0005 (same columns, plus r_country_sweep
-- folded into is_bot_v2 / bot_reason_v2). Not idempotent past the DROP/CREATE VIEW.
-- The created_at index speeds up the site-wide window lookup; IF NOT EXISTS so a
-- hand-applied rerun of only that statement is safe.
CREATE INDEX IF NOT EXISTS go_clicks_created_at ON go_clicks (created_at);
DROP VIEW IF EXISTS go_clicks_classified;
CREATE VIEW go_clicks_classified AS
WITH b AS (
  SELECT g.*,
    CASE WHEN g.country IS NULL THEN 0 ELSE (
      SELECT COUNT(*) FROM go_clicks h
      WHERE h.country = g.country
        AND julianday(h.created_at) BETWEEN julianday(g.created_at) - 10.0/1440 AND julianday(g.created_at) + 10.0/1440
    ) END AS burst_n
  FROM go_clicks g
), r AS (
  SELECT b.*,
    (b.user_agent LIKE '%OS 13\_%like Mac OS X%' ESCAPE '\'
       AND (b.user_agent LIKE '%iPhone%' OR b.user_agent LIKE '%iPad%' OR b.user_agent LIKE '%iPod%')) AS r_ios13,
    (b.referer_path IS NULL) AS r_no_referer,
    (b.burst_n >= CASE WHEN b.country IN ('SG','BR','IN','GB') THEN 3 ELSE 10 END) AS r_burst,
    (b.country IS NOT NULL AND EXISTS (
      SELECT 1 FROM go_clicks p
      WHERE p.slug = b.slug
        AND p.id != b.id
        AND p.country IS NOT NULL
        AND p.country != b.country
        AND julianday(p.created_at) BETWEEN julianday(b.created_at) - 5.0/86400 AND julianday(b.created_at) + 5.0/86400
    )) AS r_pair_burst,
    ((
      SELECT COUNT(DISTINCT s.country) FROM go_clicks s
      WHERE s.country IS NOT NULL
        AND julianday(s.created_at) BETWEEN julianday(b.created_at) - 30.0/1440 AND julianday(b.created_at) + 30.0/1440
    ) >= 10) AS r_country_sweep
  FROM b
)
SELECT id, slug, referer_path, country, created_at, user_agent, is_bot, bot_reason, burst_n,
  r_ios13, r_no_referer, r_burst, r_pair_burst, r_country_sweep,
  CASE WHEN is_bot = 1 OR r_ios13 OR r_no_referer OR r_burst OR r_pair_burst OR r_country_sweep THEN 1 ELSE 0 END AS is_bot_v2,
  NULLIF(trim(
    COALESCE(CASE WHEN is_bot = 1 THEN COALESCE(bot_reason, 'ua_bot') END, '')
    || CASE WHEN r_ios13 AND instr(COALESCE(bot_reason,''),'ios13') = 0 THEN ',ios13' ELSE '' END
    || CASE WHEN r_no_referer AND instr(COALESCE(bot_reason,''),'no_referer') = 0 THEN ',no_referer' ELSE '' END
    || CASE WHEN r_burst AND instr(COALESCE(bot_reason,''),'burst') = 0 THEN ',burst' ELSE '' END
    || CASE WHEN r_pair_burst AND instr(COALESCE(bot_reason,''),'pair_burst') = 0 THEN ',pair_burst' ELSE '' END
    || CASE WHEN r_country_sweep AND instr(COALESCE(bot_reason,''),'country_sweep') = 0 THEN ',country_sweep' ELSE '' END, ','), '') AS bot_reason_v2
FROM r;
