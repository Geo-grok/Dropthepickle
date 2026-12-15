// Serves dist/ through env.ASSETS, stores email signups in D1 (binding DB),
// and handles /go/<slug> outbound redirects (counted in D1 table go_clicks,
// with user_agent and an is_bot flag, including same-country bursts, cross-country
// same-slug pairs within a few seconds, and multi-country sweeps; HEAD requests
// are redirected but not logged).
import GO from "./go-links.json";
import PAGE_REDIRECTS from "./page-redirects.json";
const WORLDS_301 = new Set(["/events/ppa-worlds-2026", "/events/ppa-worlds-2026.html", "/events/ppa-worlds-2026/"]);
const RETIRED_301 = PAGE_REDIRECTS.redirects;
export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.pathname === "/api/signup" && request.method === "POST") {
      return handleSignup(request, env);
    }
    if (url.pathname.startsWith("/go/")) {
      return handleGo(request, env, ctx, url);
    }
    if (url.pathname.startsWith("/media/")) {
      return handleMedia(request, env);
    }
    // /discount-codes/Volair etc.: brand pages are lowercase slugs, so send case variants to the real page instead of a 404.
    // Strip .html and a trailing slash in this same hop. A lowercase-only redirect left /Volair.html and /Volair/
    // one step short of the clean URL, so Google saw two redirects.
    if (url.pathname.startsWith("/discount-codes/") && url.pathname !== url.pathname.toLowerCase()) {
      url.pathname = cleanPath(url.pathname.toLowerCase());
      return permanent(url.toString());
    }
    // Duplicate Worlds page merged into the refreshed event page.
    if (WORLDS_301.has(url.pathname)) {
      return Response.redirect(new URL("/events/opendoor-pickleball-world-championships", url).toString(), 301);
    }
    // /best-paddles-under-100 was a second under-$100 list (self canonical, also in the sitemap).
    // It now 301s in one hop to the guide, including .html, trailing-slash and www variants, query string kept.
    if (cleanPath(url.pathname) === "/best-paddles-under-100") {
      if (url.hostname.startsWith("www.")) {
        url.hostname = url.hostname.slice(4);
        url.protocol = "https:";
      }
      url.pathname = "/guides/best-paddles-under-100";
      return permanent(url.toString());
    }
    // Five retired URLs that had Search Console impressions and were 404ing.
    // Path-exact after cleanPath (so .html and trailing slash are one hop). /go/ is handled above and is never in this map.
    const retiredTo = RETIRED_301[cleanPath(url.pathname)];
    if (retiredTo) {
      if (url.hostname.startsWith("www.")) {
        url.hostname = url.hostname.slice(4);
        url.protocol = "https:";
      }
      url.pathname = retiredTo;
      return permanent(url.toString());
    }
    // www -> apex in one permanent hop, straight to the clean URL (only runs if a www request ever reaches the Worker).
    if (url.hostname.startsWith("www.")) {
      url.hostname = url.hostname.slice(4);
      url.protocol = "https:";
      url.pathname = cleanPath(url.pathname);
      return permanent(url.toString());
    }
    return canonicalize(request, env, url);
  },
};

// Static-asset HTML handling ("auto-trailing-slash") answers /foo.html and /foo/ with a TEMPORARY 307 to /foo.
// Search engines treat 307 as "keep the old URL", so every such redirect is re-issued as a single permanent 301
// to the same target, query string kept. Real 404s stay 404 (the asset layer returns 404 directly for unknown
// paths, so an unknown .html never becomes a 301 -> 404 chain).
const PERMANENT_FROM = new Set([302, 303, 307, 308]);
async function canonicalize(request, env, url) {
  const res = await env.ASSETS.fetch(request);
  if (res.status === 200) {
    const cc = staticCacheControl(url);
    if (cc) {
      const out = new Response(res.body, res);
      out.headers.set("cache-control", cc);
      return out;
    }
  }
  // A Buzz story URL that no longer exists (story dropped from data/buzz.json) goes to the Buzz hub.
  if (res.status === 404 && /^\/buzz\/[^/]+$/.test(url.pathname)) return permanent(new URL("/buzz", url).toString());
  if (!PERMANENT_FROM.has(res.status)) return res;
  const loc = res.headers.get("location");
  if (!loc) return res;
  const target = new URL(loc, url);
  if (target.origin !== url.origin) return res;
  if (!target.search && url.search) target.search = url.search;
  return permanent(target.toString());
}

// Browser caching for static files (the asset layer sends max-age=0, must-revalidate on everything, so each
// page view re-checked the stylesheet, logo and icons). HTML, XML, txt, csv and JSON keep the default.
// style.css?v=<content hash> (written by build.py) is immutable for a year: a CSS change gets a new URL.
// Unversioned /style.css keeps the default. Site images and icons are cached for a day, then served stale
// while revalidating for up to a week (file names are reused, so no immutable here). /media/ video is separate.
const IMG_EXT = /\.(png|webp|jpe?g|gif|svg|ico|avif)$/i;
function staticCacheControl(url) {
  if (url.pathname === "/style.css") return url.searchParams.has("v") ? "public, max-age=31536000, immutable" : null;
  if (IMG_EXT.test(url.pathname)) return "public, max-age=86400, stale-while-revalidate=604800";
  // Self-hosted web fonts: build.py links /fonts/<name>.woff2?v=<content hash>, so a font change gets a new URL.
  if (/^\/fonts\/[\w.-]+\.woff2$/.test(url.pathname)) return url.searchParams.has("v") ? "public, max-age=31536000, immutable" : "public, max-age=86400";
  return null;
}

function permanent(location) {
  return new Response(null, { status: 301, headers: { location, "cache-control": "public, max-age=3600" } });
}

// /foo.html -> /foo, /foo/ -> /foo, /dir/index.html -> /dir, /index.html -> /.
// Trailing slash is stripped too: the asset layer's clean URL for a page has no slash, and leaving it
// on a www hop made /buzz/ redirect to https://dropthepickle.com/buzz/ (a second hop).
function cleanPath(path) {
  let p = path;
  if (p.endsWith("/index.html")) p = p.slice(0, -"index.html".length);
  else if (p.endsWith(".html")) p = p.slice(0, -".html".length);
  if (p.length > 1 && p.endsWith("/")) p = p.slice(0, -1);
  return p || "/";
}

// Used by scripts/check_retired_redirects.mjs. Same hop the fetch handler returns.
export function retiredRedirect(href) {
  const url = new URL(href);
  if (url.pathname.startsWith("/go/")) return null;
  const dest = RETIRED_301[cleanPath(url.pathname)];
  if (!dest) return null;
  if (url.hostname.startsWith("www.")) {
    url.hostname = url.hostname.slice(4);
    url.protocol = "https:";
  }
  url.pathname = dest;
  return { status: 301, location: url.toString() };
}

// Public video files copied from media/ into dist/media by build.py. Served from static assets
// (content-type video/mp4, no redirect). If the asset layer answers a Range request with a full 200,
// slice it here so players can seek. Files stay under the 25 MiB asset limit, so buffering is fine.
async function handleMedia(request, env) {
  const res = await env.ASSETS.fetch(request);
  const range = request.headers.get("range");
  if (res.status !== 200 || !range || !["GET", "HEAD"].includes(request.method)) {
    if (res.status !== 200 || res.headers.has("accept-ranges")) return res;
    const out = new Response(res.body, res);
    out.headers.set("accept-ranges", "bytes");
    return out;
  }
  const buf = await res.arrayBuffer();
  const size = buf.byteLength;
  const m = /^bytes=(\d*)-(\d*)$/.exec(range.trim());
  let start, end;
  if (m && (m[1] || m[2])) {
    if (m[1]) { start = Number(m[1]); end = m[2] ? Math.min(Number(m[2]), size - 1) : size - 1; }
    else { start = Math.max(size - Number(m[2]), 0); end = size - 1; }
  }
  const headers = new Headers(res.headers);
  headers.set("accept-ranges", "bytes");
  if (start === undefined || start >= size || start > end) {
    headers.set("content-range", `bytes */${size}`);
    headers.delete("content-length");
    return new Response(null, { status: 416, headers });
  }
  headers.set("content-range", `bytes ${start}-${end}/${size}`);
  headers.set("content-length", String(end - start + 1));
  const body = request.method === "HEAD" ? null : buf.slice(start, end + 1);
  return new Response(body, { status: 206, headers });
}

function wantsJson(request) {
  const accept = request.headers.get("accept") || "";
  if (accept.includes("application/json")) return true;
  // fetch() sends Sec-Fetch-Dest: empty. A normal form navigation sends document.
  return (request.headers.get("sec-fetch-dest") || "") === "empty";
}

function reply(request, ok, message, status) {
  if (wantsJson(request)) {
    return Response.json(
      { ok, message },
      { status, headers: { "cache-control": "no-store" } }
    );
  }
  const title = ok ? "You're on the list" : "Signup";
  const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>${escapeHtml(title)} — DropThePickle</title>
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#0b1426;color:#fff;font:16px/1.5 Inter,system-ui,sans-serif}main{max-width:32rem;margin:1.5rem;padding:1.6rem 1.4rem;background:#111d36;border-radius:18px}h1{font-family:Oswald,Impact,sans-serif;text-transform:uppercase;letter-spacing:.02em;margin:0 0 .6rem}a{color:#c6f432}</style></head>
<body><main><h1>${escapeHtml(title)}</h1><p>${escapeHtml(message)}</p><p><a href="/">Back to DropThePickle</a></p></main></body></html>`;
  return new Response(html, {
    status,
    headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store" },
  });
}

function escapeHtml(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

function validEmail(raw) {
  if (typeof raw !== "string") return "";
  const email = raw.trim().toLowerCase();
  if (email.length < 3 || email.length > 254) return "";
  if (!/^[a-z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)+$/.test(email)) return "";
  return email;
}

function cleanSource(raw) {
  const source = String(raw || "").trim().slice(0, 64);
  return source.replace(/[\u0000-\u001f\u007f]/g, "") || null;
}

function countryFrom(request) {
  const country = request.cf && request.cf.country;
  if (typeof country !== "string") return null;
  const code = country.trim().slice(0, 8);
  return code || null;
}

async function readFields(request) {
  const type = request.headers.get("content-type") || "";
  if (type.includes("application/json")) {
    const body = await request.json();
    return body && typeof body === "object" ? body : {};
  }
  const form = await request.formData();
  return {
    email: form.get("email"),
    source: form.get("source"),
    website: form.get("website"),
  };
}

async function handleSignup(request, env) {
  let fields;
  try {
    fields = await readFields(request);
  } catch {
    return reply(request, false, "That signup didn't come through. Please try again.", 400);
  }

  // Honeypot: humans never see this field. Pretend it worked and store nothing.
  if (String(fields.website || "").trim()) {
    return reply(request, true, "Thanks! You're on the list.", 200);
  }

  const email = validEmail(fields.email);
  if (!email) {
    return reply(request, false, "Please enter a valid email address.", 400);
  }

  const source = cleanSource(fields.source);
  const createdAt = new Date().toISOString();
  const country = countryFrom(request);

  try {
    // id is INTEGER PRIMARY KEY AUTOINCREMENT on subscribers. email is UNIQUE.
    await env.DB.prepare(
      "INSERT INTO subscribers (email, source, country, created_at) VALUES (?, ?, ?, ?) ON CONFLICT(email) DO NOTHING"
    ).bind(email, source, country, createdAt).run();
  } catch {
    return reply(request, false, "We couldn't save that just now. Please try again.", 500);
  }

  return reply(request, true, "Thanks! You're on the list.", 200);
}

// Builds the destination from src/go-links.json, appending affiliate_tag (a query string) when set.
// Network deep links (AvantLink, Awin, ShareASale) can't be a query string on the brand URL, so an affiliate_tag
// that is a full https:// URL containing {url} is used as a template, e.g.
// "https://www.awin1.com/cread.php?awinmid=124160&awinaffid=<ID>&ued={url}" -> {url} = encoded destination.
// Templates may only point at AFF_HOSTS (keep in sync with AFF_HOSTS in build.py); anything else falls back to
// the plain destination, so a bad or tampered go-links.json entry can't turn /go/ into a redirect to an arbitrary host.
export const AFF_HOSTS = ["awin1.com", "avantlink.com", "shareasale.com"];
const AFF_QS = /^[A-Za-z0-9_.~%+=&-]{1,200}$/;
function hostOk(host, list) {
  host = String(host || "").toLowerCase();
  return list.some((d) => host === d || host.endsWith("." + d));
}
function httpUrl(raw) {
  try {
    const u = new URL(raw);
    return u.protocol === "https:" || u.protocol === "http:" ? u : null;
  } catch { return null; }
}
export function goTarget(slug) {
  const entry = GO.links && Object.prototype.hasOwnProperty.call(GO.links, slug) ? GO.links[slug] : null;
  if (!entry || !/^https?:\/\//.test(entry.url) || !httpUrl(entry.url)) return null;
  const raw = String(entry.affiliate_tag || "").trim();
  if (/^https:\/\//i.test(raw)) {
    // Deep-link template: exactly one {url}, https, known affiliate network host.
    if (raw.split("{url}").length !== 2) return entry.url;
    const t = httpUrl(raw.replace("{url}", "x"));
    if (!t || t.protocol !== "https:" || !hostOk(t.hostname, AFF_HOSTS)) return entry.url;
    return raw.replace("{url}", encodeURIComponent(entry.url));
  }
  const tag = raw.replace(/^[?&]/, "");
  if (!tag || !AFF_QS.test(tag)) return entry.url;
  return entry.url + (entry.url.includes("?") ? "&" : "?") + tag;
}

// Likely non-human user agents: crawlers, link checkers, unfurl/preview fetchers, scripts, headless browsers.
// In-app browsers (Facebook FBAN, Instagram, LinkedInApp, Pinterest app) are real people and are NOT matched.
const BOT_UA = /bot\b|bot[\/;\-_ ]|crawl|spider|slurp|scrap|curl|wget|python|requests|aiohttp|httpx|go-http-client|okhttp|java\/|libwww|perl|ruby|php|node-fetch|axios|undici|got \(|postman|insomnia|headless|phantom|puppeteer|playwright|selenium|lighthouse|pagespeed|gtmetrix|pingdom|uptime|monitor|statuscake|preview|facebookexternalhit|facebookcatalog|meta-externalagent|facebot|slack-imgproxy|slackbot|twitterbot|discordbot|whatsapp|telegrambot|skypeuripreview|linkedinbot|pinterestbot|redditbot|embedly|quora link|vkshare|w3c_validator|validator|link ?check|linkcheck|checklink|xenu|screaming frog|ahrefs|semrush|mj12|dotbot|bingpreview|google-inspectiontool|feedfetcher|feed|rss|archive|wayback|httrack|scanner|nmap|masscan|zgrab|nikto|http-client|httpclient|fetch\b|^mozilla\/5\.0$/i;
// A real browser UA starts with Mozilla/5.0 (...) and names a rendering engine.
const BROWSER_UA = /^Mozilla\/5\.0 \(.+\) (AppleWebKit|Gecko|Chrome|Firefox|Safari)\b/i;

// Returns 1 for likely bots, 0 for likely browser clicks. HEAD requests are handled (not logged) by the caller.
export function isBot(request) {
  return botReasons(request).length ? 1 : 0;
}

// iOS 13 shipped in 2019; current traffic claiming it (often a frozen "iPhone OS 13_2_3" string with no referer)
// is overwhelmingly scripted. Matches iPhone/iPad/iPod "OS 13_x like Mac OS X".
const OLD_IOS_UA = /\b(?:iPhone|iPad|iPod)\b.*\bOS 13_\d+(?:_\d+)? like Mac OS X/i;

// Burst labelling: many /go/ clicks from one country in a short window. Countries that produced
// scripted-looking bursts in go_clicks (SG, BR, IN, GB) get a tighter threshold. Keep in sync with
// migrations/0004_go_clicks_bot_reason.sql (view go_clicks_classified).
const BURST_WINDOW_MIN = 10;
const BURST_WATCH = ["SG", "BR", "IN", "GB"];
const BURST_WATCH_MIN = 3;
const BURST_ANY_MIN = 10;
export function burstThreshold(country) {
  return BURST_WATCH.includes(String(country || "").toUpperCase()) ? BURST_WATCH_MIN : BURST_ANY_MIN;
}

// Cross-country same-slug pair: the same /go/<slug> hit from two different countries
// within a few seconds. Growth found a homepage sweep (Nov 16-22) where 349 of 365
// is_bot=0 clicks were the same paddle slug twice, about 2s apart, from Singapore plus
// another country (often Brazil). Those passed the same-country burst check.
// At write time the worker can only label the later click (and best-effort back-flags
// the earlier row). The go_clicks_classified view (migration 0005) labels both sides,
// including historical rows and simultaneous inserts the worker cannot see yet.
// Keep PAIR_WINDOW_SEC in sync with migrations/0005_go_clicks_pair_burst.sql.
const PAIR_WINDOW_SEC = 5;
export function pairWindowSec() {
  return PAIR_WINDOW_SEC;
}

// Multi-country sweep: 10+ distinct countries among /go clicks in 30 minutes,
// any slug or source page. Growth's Nov 28-29 sweep (~201 clicks, 05:30-10:00 UTC
// Nov 29 / 11:30 PM CT Nov 28 to 3:46 AM CT Nov 29) hit /discount-codes and a
// few other pages from 56 countries, one slug at a time, so pair_burst (same
// slug, 5s) and the same-country burst rule both missed it (182 of 201 stayed
// is_bot_v2 = 0). A second wave the same afternoon (~18:45-21:00 UTC) looked
// the same. Labels only; clicks are never blocked. At write time the worker
// looks back 30 minutes and best-effort back-flags earlier rows; the
// go_clicks_classified view (migration 0006) looks both ways so the first
// clicks of a sweep and historical rows are flagged too.
// Keep SWEEP_WINDOW_MIN and SWEEP_MIN_COUNTRIES in sync with
// migrations/0006_go_clicks_country_sweep.sql.
const SWEEP_WINDOW_MIN = 30;
const SWEEP_MIN_COUNTRIES = 10;
export function sweepWindowMin() {
  return SWEEP_WINDOW_MIN;
}
export function sweepMinCountries() {
  return SWEEP_MIN_COUNTRIES;
}

// Header-only reasons (no DB lookup). Each entry is a short label stored comma-joined in go_clicks.bot_reason.
export function botReasons(request) {
  const out = [];
  if (request.method === "HEAD") out.push("head");
  const ua = (request.headers.get("user-agent") || "").trim();
  if (!ua) out.push("no_ua");
  else {
    if (BOT_UA.test(ua)) out.push("ua_bot");
    if (OLD_IOS_UA.test(ua)) out.push("ios13");
  }
  const referer = request.headers.get("referer");
  if (!referer) {
    out.push("no_referer");
    if (ua && !BROWSER_UA.test(ua) && !out.includes("ua_bot")) out.push("ua_not_browser");
  }
  return out;
}

// Labels and logs one click. Never throws and never changes the redirect: labelling only.
async function logClick(env, request, slug, ref) {
  let country = null, ua = null, reasons = [];
  const now = Date.now();
  try {
    country = countryFrom(request);
    ua = (request.headers.get("user-agent") || "").slice(0, 512) || null;
    reasons = botReasons(request);
    if (ref === null && !reasons.includes("no_referer")) reasons.push("no_referer"); // unparsable referer
  } catch (e) {
    console.error("go_clicks: classify failed", slug, e && e.message);
  }
  // The burst lookup is best-effort: if it fails, the click is still inserted.
  if (country) {
    try {
      const since = new Date(now - BURST_WINDOW_MIN * 60000).toISOString();
      const row = await env.DB.prepare(
        "SELECT COUNT(*) AS n FROM go_clicks WHERE country = ? AND created_at >= ?"
      ).bind(country, since).first();
      if (row && Number(row.n) + 1 >= burstThreshold(country)) reasons.push("burst");
    } catch (e) {
      console.error("go_clicks: burst query failed", slug, country, e && e.message);
    }
    // Pair-burst lookback: earlier click of the same slug from a different country, within ~5s.
    try {
      const since = new Date(now - PAIR_WINDOW_SEC * 1000).toISOString();
      const row = await env.DB.prepare(
        "SELECT id FROM go_clicks WHERE slug = ? AND country IS NOT NULL AND country != ? AND created_at >= ? LIMIT 1"
      ).bind(slug, country, since).first();
      if (row) reasons.push("pair_burst");
    } catch (e) {
      console.error("go_clicks: pair_burst query failed", slug, country, e && e.message);
    }
  }
  // Country-sweep lookback: 10+ distinct countries in the last 30 minutes (any slug/page).
  // Runs even when this click has no country, so a row in the middle of a sweep is still labelled.
  // INDEXED BY go_clicks_created_at is deliberate: without it SQLite picks the covering index
  // go_clicks_country_time (country > ?) and scans EVERY non-null-country row in the table on every
  // click (about 6,100 rows per query on Dec 15 2026, which burned the D1 free-plan daily read cap).
  // With the created_at index it only reads the last 30 minutes. The un-hinted query is the fallback
  // for a database where that index is missing (migration 0006 not applied).
  try {
    const since = new Date(now - SWEEP_WINDOW_MIN * 60000).toISOString();
    const withCountry = (hint) => "SELECT COUNT(*) AS n FROM (SELECT country FROM go_clicks" + hint + " WHERE country IS NOT NULL AND created_at >= ? UNION SELECT ?)";
    const noCountry = (hint) => "SELECT COUNT(DISTINCT country) AS n FROM go_clicks" + hint + " WHERE country IS NOT NULL AND created_at >= ?";
    const run = (hint) => country
      ? env.DB.prepare(withCountry(hint)).bind(since, country).first()
      : env.DB.prepare(noCountry(hint)).bind(since).first();
    let row;
    try {
      row = await run(" INDEXED BY go_clicks_created_at");
    } catch (e) {
      console.error("go_clicks: country_sweep indexed query failed, retrying without the index hint", slug, e && e.message);
      row = await run("");
    }
    if (row && Number(row.n) >= SWEEP_MIN_COUNTRIES) reasons.push("country_sweep");
  } catch (e) {
    console.error("go_clicks: country_sweep query failed", slug, e && e.message);
  }
  const at = new Date(now).toISOString();
  const isBotFlag = reasons.length ? 1 : 0;
  let inserted = false;
  try {
    await env.DB.prepare(
      "INSERT INTO go_clicks (slug, referer_path, country, created_at, user_agent, is_bot, bot_reason) VALUES (?, ?, ?, ?, ?, ?, ?)"
    ).bind(slug, ref, country, at, ua, isBotFlag, reasons.join(",") || null).run();
    inserted = true;
  } catch (e) {
    console.error("go_clicks: insert with bot_reason failed, falling back to the old insert. Has migration 0004 run?", slug, e && e.message);
  }
  if (!inserted) {
    try {
      // Pre-0004 schema (no bot_reason column): keep the click; is_bot still records the flag.
      await env.DB.prepare(
        "INSERT INTO go_clicks (slug, referer_path, country, created_at, user_agent, is_bot) VALUES (?, ?, ?, ?, ?, ?)"
      ).bind(slug, ref, country, at, ua, isBotFlag).run();
      inserted = true;
    } catch (e) {
      console.error("go_clicks: CLICK LOST, fallback insert failed too", slug, e && e.message);
    }
  }
  // Back-flag the earlier click of a pair. Best-effort; the classified view also catches it.
  // Labelling never throws into the redirect path (logClick is already isolated, but stay quiet).
  if (inserted && reasons.includes("pair_burst") && country) {
    try {
      const since = new Date(now - PAIR_WINDOW_SEC * 1000).toISOString();
      await env.DB.prepare(
        "UPDATE go_clicks SET is_bot = 1, bot_reason = CASE WHEN bot_reason IS NULL OR bot_reason = '' THEN 'pair_burst' WHEN instr(bot_reason, 'pair_burst') > 0 THEN bot_reason ELSE bot_reason || ',pair_burst' END WHERE slug = ? AND country IS NOT NULL AND country != ? AND created_at >= ?"
      ).bind(slug, country, since).run();
    } catch (e) {
      console.error("go_clicks: pair_burst backflag failed", slug, e && e.message);
    }
  }
  // Back-flag earlier clicks in the 30-minute sweep window. Best-effort; the classified view also catches them.
  if (inserted && reasons.includes("country_sweep")) {
    try {
      const since = new Date(now - SWEEP_WINDOW_MIN * 60000).toISOString();
      await env.DB.prepare(
        "UPDATE go_clicks SET is_bot = 1, bot_reason = CASE WHEN bot_reason IS NULL OR bot_reason = '' THEN 'country_sweep' WHEN instr(bot_reason, 'country_sweep') > 0 THEN bot_reason ELSE bot_reason || ',country_sweep' END WHERE created_at >= ? AND (bot_reason IS NULL OR instr(bot_reason, 'country_sweep') = 0)"
      ).bind(since).run();
    } catch (e) {
      console.error("go_clicks: country_sweep backflag failed", slug, e && e.message);
    }
  }
}

async function handleGo(request, env, ctx, url) {
  let slug = "";
  try { slug = decodeURIComponent(url.pathname.slice(4)).replace(/\/+$/, "").toLowerCase(); } catch {}
  const target = /^[a-z0-9-]{1,80}$/.test(slug) ? goTarget(slug) : null;
  if (!target) return Response.redirect(new URL("/deals", url).toString(), 302);
  // HEAD (link checkers, unfurlers) still gets the redirect but is never logged.
  // Flagged GETs are logged with is_bot = 1 and bot_reason so nothing is lost; count real clicks with is_bot = 0.
  // Labelling never blocks or alters the redirect.
  if (env.DB && request.method !== "HEAD") {
    let ref = null;
    try { ref = new URL(request.headers.get("referer") || "").pathname.slice(0, 200); } catch {}
    const write = logClick(env, request, slug, ref);
    if (ctx && ctx.waitUntil) ctx.waitUntil(write); else await write;
  }
  return new Response(null, {
    status: 302,
    headers: { location: target, "cache-control": "no-store", "x-robots-tag": "noindex", "referrer-policy": "strict-origin-when-cross-origin" },
  });
}
