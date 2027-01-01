"""PPA Tour 2027 schedule: /guides/ppa-2027-schedule.

Every event, date, location and event label comes from the official PPA Tour
events calendar, read on CHECKED. No ticket prices or invented broadcast times.
"""
import datetime as _dt

CHECKED = "2027-01-01"
CAL = "https://www.ppatour.com/events/"
MASTERS = "https://www.ppatour.com/events/2027/carvana-pickleball-masters/"
WATCH = "https://www.ppatour.com/watch/"
TV = "https://www.ppatour.com/watch/tv/"

# (start, end, name, location, type, points)
TOUR = [
    ("01-11", "01-17", "Carvana Pickleball Masters", "Rancho Mirage, CA", "Major", 2000),
    ("01-18", "01-24", "Minneapolis Indoor Open", "Lakeville, MN", "Open", 500),
    ("02-01", "02-07", "Cape Coral Open", "Cape Coral, FL", "Open", 1000),
    ("02-15", "02-21", "Carvana Mesa Cup", "Mesa, AZ", "Cup", 1500),
    ("03-01", "03-07", "Newport Beach Open", "Newport Beach, CA", "Open", 1000),
    ("03-08", "03-14", "Texas Open", "McKinney, TX", "Open", 500),
    ("03-22", "03-28", "Greater Zion Cup", "St. George, UT", "Cup", 1500),
    ("04-05", "04-11", "Sacramento Open", "Sacramento, CA", "Open", 500),
    ("04-12", "04-18", "Mojo Energy Pouches Ohio Open", "Columbus, OH", "Open", 500),
    ("04-26", "05-02", "Veolia Pickleball Players Championships", "Atlanta, GA", "Major", 2000),
    ("05-10", "05-16", "PPA Finals", "San Clemente, CA", "Championship", 2000),
]

CHALLENGERS = [
    ("01-08", "01-10", "Mojo Energy Pouches Jacksonville PPA Challenger", "Orange Park, FL", "Challenger", 125),
    ("01-22", "01-24", "Gilbert PPA Challenger", "Gilbert, AZ", "Challenger", 125),
    ("01-27", "01-31", "PPA Asia 500 Bangkok Open 2027", "Bangkok", "Challenger (Asia)", 500),
    ("02-05", "02-07", "Peachtree Corners PPA Challenger", "Peachtree Corners, GA", "Challenger", 250),
    ("02-11", "02-14", "PPA Asia 125 Helios Cup 2027", "Pasig City", "Challenger (International)", 125),
    ("02-18", "02-21", "PPA125 - Melbourne", "Melbourne, Vic, Australia", "Challenger (Australia)", 125),
    ("02-19", "02-21", "PPA Asia 125 Gapyeong Korea Herald Challenge Cup 2027", "Gapyeong-gun", "Challenger (International)", 125),
    ("03-05", "03-07", "Houston PPA Challenger", "Atascocita, TX", "Challenger", 125),
    ("03-18", "03-21", "PPA250 Sydney Season Finale", "Sydney, NSW, Australia", "Challenger (Australia)", 250),
    ("04-16", "04-18", "Auburn-Opelika PPA Challenger", "Opelika, AL", "Challenger", 250),
    ("04-30", "05-02", "Black Desert PPA Challenger", "Ivins, UT", "Challenger", 125),
    ("05-07", "05-09", "Wilson PPA Challenger", "Wilson, NC", "Challenger", 125),
    ("05-21", "05-23", "Fort Collins PPA Challenger", "Fort Collins, CO", "Challenger", 125),
    ("06-04", "06-06", "Chicago PPA Challenger", "Northbrook, IL", "Challenger", 125),
    ("07-09", "07-11", "Minneapolis PPA Challenger", "Chanhassen, MN", "Challenger", 125),
    ("07-23", "07-25", "Macon PPA Challenger", "Macon, GA", "Challenger", 250),
    ("08-06", "08-08", "Seattle PPA Challenger", "Seattle, WA", "Challenger", 125),
    ("08-20", "08-22", "Newport Beach PPA Challenger", "Newport Beach, CA", "Challenger", 250),
    ("09-10", "09-12", "Richmond PPA Challenger", "Glen Allen, VA", "Challenger", 125),
    ("09-24", "09-26", "Punta Gorda PPA Challenger", "Punta Gorda, FL", "Challenger", 250),
    ("10-22", "10-24", "Harbour Island PPA Challenger", "Tampa, FL", "Challenger", 125),
]

FAQ = [
    ("When does the 2027 PPA Tour season start?",
     "The first event on the PPA Tour's 2027 calendar is the Mojo Energy Pouches Jacksonville PPA Challenger, January 8–10, 2027, in Orange Park, Florida. The first main-tour stop is the Carvana Pickleball Masters, January 11–17, 2027, in Rancho Mirage, California."),
    ("When and where are the 2027 PPA Finals?",
     "The PPA Finals are May 10–16, 2027, in San Clemente, California. The PPA lists the Finals as a 2,000-point Championship event."),
    ("Which PPA events are Majors in 2027?",
     "The PPA calendar labels two 2027 events as Majors: the Carvana Pickleball Masters (January 11–17, Rancho Mirage, California) and the Veolia Pickleball Players Championships (April 26–May 2, Atlanta, Georgia). Each is listed as worth 2,000 points."),
    ("Are there PPA events after the 2027 Finals?",
     "Yes. The official calendar lists Challenger events from May 21–23, 2027, in Fort Collins, Colorado, through October 22–24, 2027, in Tampa, Florida. As of January 1, 2027, it lists no events after the Harbour Island PPA Challenger in Tampa."),
    ("Where can I watch the 2027 PPA Tour?",
     "The PPA says PickleballTV streams every round of every event and that select tournaments are broadcast on national television. The Carvana Pickleball Masters page says every court streams live on PickleballTV; as of January 1, 2027, its broadcast windows had not been announced."),
    ("Which 2027 PPA events are in Texas and Florida?",
     "In Texas: the Houston PPA Challenger in Atascocita (March 5–7) and the Texas Open in McKinney (March 8–14). In Florida: the Jacksonville PPA Challenger in Orange Park (January 8–10), the Cape Coral Open (February 1–7), the Punta Gorda PPA Challenger (September 24–26) and the Harbour Island PPA Challenger in Tampa (October 22–24)."),
]


def _date(md):
    return _dt.date.fromisoformat("2027-" + md)


def _span(start, end):
    a, b = _date(start), _date(end)
    if a.month == b.month:
        return f"{a.strftime('%b')} {a.day}–{b.day}"
    return f"{a.strftime('%b')} {a.day}–{b.strftime('%b')} {b.day}"


def make_page(page, e, faq, sources, money_links, more):
    checked = _dt.date.fromisoformat(CHECKED).strftime("%B %-d, %Y")
    faq_html, faq_ld = faq(FAQ)
    x = lambda u, t: f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'

    def table(rows):
        body = "".join(
            f'<tr><td>{_span(s, en)}</td><td>{e(n)}</td><td>{e(loc)}</td><td>{e(t)}</td><td>{p:,}</td></tr>'
            for s, en, n, loc, t, p in rows)
        return ('<div class="tbl"><table><thead><tr><th scope="col">Dates (2027)</th><th scope="col">Event</th>'
                '<th scope="col">Location</th><th scope="col">Type</th><th scope="col">Points</th></tr></thead>'
                f'<tbody>{body}</tbody></table></div>')

    all_events = sorted(TOUR + CHALLENGERS)
    states = []
    for code, name in [("CA", "California"), ("FL", "Florida"), ("GA", "Georgia"), ("MN", "Minnesota"),
                       ("TX", "Texas"), ("UT", "Utah"), ("AZ", "Arizona")]:
        hits = [ev for ev in all_events if ev[3].endswith(", " + code)]
        items = "; ".join(f"{e(ev[2])} ({e(ev[3][:-4])}, {_span(ev[0], ev[1])})" for ev in hits)
        states.append(f"<li><b>{name} ({len(hits)}):</b> {items}.</li>")

    body = f"""<h1>PPA Tour 2027 schedule: dates, cities and Challengers</h1>
<p class="meta">From the {x(CAL, "official Carvana PPA Tour events calendar")}, read {checked}. Dates and locations can change, so confirm on the PPA's site before you book travel.</p>
<h2>The short answer</h2>
<ul>
<li><b>First event:</b> the Jacksonville PPA Challenger, January 8–10, 2027, in Orange Park, Florida.</li>
<li><b>First main-tour stop:</b> the Carvana Pickleball Masters, January 11–17, 2027, in Rancho Mirage, California.</li>
<li><b>PPA Finals:</b> May 10–16, 2027, in San Clemente, California.</li>
<li><b>Last listed event:</b> the Harbour Island PPA Challenger, October 22–24, 2027, in Tampa, Florida.</li>
<li><b>Total:</b> {len(all_events)} events on the calendar as of {checked}: {len(TOUR)} main-tour stops, including the Finals, and {len(CHALLENGERS)} Challengers, including international events.</li>
</ul>
<h2>PPA 2027 main tour: Majors, Cups, Opens and the Finals</h2>
<p>The PPA describes every Carvana PPA Tour stop as part of the race to the PPA Finals and of a player's standing in the World Pickleball Rankings. Types and point values below are the ones printed on the PPA calendar.</p>
{table(TOUR)}
<h2>PPA 2027 Challenger and international schedule</h2>
<p>The PPA labels these events as Challengers. Some overlap with main-tour weeks: for example, the Gilbert PPA Challenger runs January 22–24, during the Minneapolis Indoor Open (January 18–24).</p>
{table(CHALLENGERS)}
<p class="meta">The two tables together include every upcoming event on the PPA calendar when we read it. For the latest details, use the {x(CAL, "PPA calendar")}.</p>
<h2>States with more than one 2027 PPA event</h2>
<ul>
{''.join(states)}
</ul>
<h2>The opening weeks in January</h2>
<p>The Carvana Pickleball Masters runs at Mission Hills Country Club. According to the {x(MASTERS, "official Masters event page")}, January 11 is for amateur and junior brackets, January 12 has the Senior Open and pro qualifying, and the pro main draw starts January 13. The finals are on Sunday, January 17. A PPA Major title is worth 2,000 ranking points in every division.</p>
<p>The Minneapolis Indoor Open follows the next week, January 18–24, at Life Time in Lakeville, Minnesota.</p>
<h2>How to watch the 2027 PPA Tour</h2>
<p>The PPA's {x(TV, "TV schedule")} says PickleballTV streams every round of every event, while select tournaments are broadcast nationwide. The PPA also lists its {x(WATCH, "YouTube channel")} for highlights, replays and featured-court coverage. As of {checked}, the Masters event page said its broadcast windows would be announced closer to the event, so check the PPA TV schedule before each event.</p>
<p>For streaming and TV details, read our guide to <a href="how-to-watch-pro-pickleball.html">how to watch pro pickleball</a>. For team competition, see the <a href="mlp-2027-schedule.html">MLP 2027 schedule</a>. Venue and ticket links for the main-tour stops are on our <a href="../tournaments.html">upcoming pro tournaments</a> page, which also lists directories for finding amateur tournaments. New to watching? Start with <a href="how-to-keep-score-in-pickleball.html">how to keep score in pickleball</a>.</p>
<p>Curious about the equipment you'll see on court? See <a href="../pro-paddles.html">what paddles the pros use</a> and our guide to <a href="usap-approved-paddles.html">USA Pickleball approved paddles</a>.</p>
{money_links()}
{faq_html}
{sources([("Carvana PPA Tour: Events", CAL, f"all {len(all_events)} upcoming 2027 events, dates, locations, types and Minneapolis Indoor Open venue; read {checked}"),
          ("Carvana PPA Tour: Carvana Pickleball Masters 2027", MASTERS, f"Masters venue, daily sessions, Major ranking points and streaming; read {checked}"),
          ("Carvana PPA Tour: TV Schedule", TV, f"PickleballTV and national broadcasts; read {checked}"),
          ("Carvana PPA Tour: How to Watch Pro Pickleball on TV & Streaming", WATCH, f"viewing options and YouTube coverage; read {checked}")])}
{more("guides/ppa-2027-schedule.html")}"""

    events_ld = {"@type": "ItemList", "name": "PPA Tour 2027 schedule", "numberOfItems": len(all_events),
                 "itemListElement": [
                     {"@type": "ListItem", "position": i + 1, "item": {
                         "@type": "SportsEvent", "name": n if "2027" in n else n + " 2027",
                         "startDate": "2027-" + s, "endDate": "2027-" + en,
                         "sport": "Pickleball",
                         "location": {"@type": "Place", "name": loc, "address": loc},
                         "organizer": {"@type": "SportsOrganization", "name": "Carvana PPA Tour", "url": "https://www.ppatour.com/"},
                         "url": CAL}}
                     for i, (s, en, n, loc, t, p) in enumerate(all_events)]}

    page("guides/ppa-2027-schedule.html", "PPA Tour 2027 Schedule: Dates, Cities & Challengers", body,
         "The 2027 PPA Tour schedule: 32 events from the Jan 8 Jacksonville Challenger to the PPA Finals and fall Challengers, with dates, cities and points.",
         fresh={"checked": CHECKED, "faq": FAQ}, schema=[faq_ld, events_ld])
