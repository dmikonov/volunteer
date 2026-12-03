"""Ministry of Health bathing-warning listener for the daily sea story.

Dima 03.12: the story said "go surf" while the Ministry of Health had banned
bathing on the whole Mediterranean coast since 02.12 (sewage runoff after the
rain). Rule: every story checks the ban itself, nobody has to remember.

Source: Google News RSS (gov.il itself refuses robots with 403, we do not get
around that). Every warning and every lift is reported there within hours by
JDN, ice, mivzaklive, local city sites.

Logic, safe side first:
  * warning headline for a place (or "the whole Mediterranean") -> that place
    is closed from the article date;
  * a lift headline newer than the warning reopens only the place it names;
  * no lift found -> the ban holds for MAX_DAYS, then the story stops showing it
    and the run prints STALE so the Director re-checks by hand;
  * Kinneret, Dead Sea, Eilat and pools are ignored (not our spots).
Network down -> returns None and the caller keeps the last known state.

  python3 forecast/bathing_watch.py           # print state as JSON
  python3 forecast/bathing_watch.py --text    # print the banner text only
"""
import datetime as dt
import email.utils
import json
import re
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

MAX_DAYS = 14
QUERIES = ['אזהרת רחצה', 'הוסרה אזהרת הרחצה', 'בוטלה אזהרת הרחצה', 'הותרה הרחצה בחופי']

# our 9 story spots (names as /api/story/forecast returns them) -> words that
# mean that beach in a Hebrew headline
SPOTS = {
    'Haifa - Bat Galim': ['חיפה', 'בת גלים', 'חוף הכרמל'],
    'Caesarea': ['קיסריה', 'שדות ים'],
    'Givat Olga - Hadera': ['חדרה', 'גבעת אולגה', 'כפר הים'],
    'Tel Aviv - Hilton': ['תל אביב', 'הילטון'],
    'Tel Aviv - Dolphinarium': ['תל אביב', 'דולפינריום'],
    'Tel Aviv - Maravi': ['תל אביב', 'מערבי'],
    'Bat Yam': ['בת ים'],
    'Ashdod - The Lighthouse': ['אשדוד'],
    'Ashkelon - Delilah Beach': ['אשקלון'],
}
PLACE_HE = {'Haifa - Bat Galim': 'חיפה', 'Caesarea': 'קיסריה', 'Givat Olga - Hadera': 'חדרה',
            'Tel Aviv - Hilton': 'תל אביב', 'Tel Aviv - Dolphinarium': 'תל אביב',
            'Tel Aviv - Maravi': 'תל אביב', 'Bat Yam': 'בת ים',
            'Ashdod - The Lighthouse': 'אשדוד', 'Ashkelon - Delilah Beach': 'אשקלון'}
ALL_WORDS = ['הים התיכון', 'ים התיכון', 'כל חופי הים', 'כל החופים', 'חופי הארץ', 'גורפת', 'בכל הארץ']
NOT_OURS = ['כנרת', 'כינרת', 'ים המלח', 'אילת', 'בריכ', 'מעיין', 'נחל ']
LIFT = re.compile(r'הוסר|בוטל|הותר|הסרת|ביטול|חזר[הו]? .{0,12}רחצה|מותר שוב|נפתח|נפתחו')
WARN = re.compile(r'אזהרת רחצה|אזהרה|אסור להיכנס|אסורה הרחצה|סגירת חופ|נסגר')
DAYS_HE = ['שני', 'שלישי', 'רביעי', 'חמישי', 'שישי', 'שבת', 'ראשון']


def _fetch(q):
    url = ('https://news.google.com/rss/search?q=' + urllib.parse.quote(f'"{q}"')
           + '+when:21d&hl=he&gl=IL&ceid=IL:he')
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    root = ET.fromstring(urllib.request.urlopen(req, timeout=20).read())
    for it in root.iter('item'):
        yield (it.findtext('title') or '', it.findtext('pubDate') or '', it.findtext('link') or '')


def classify(title):
    """-> (kind 'warn'|'lift'|None, set of our spot names it covers)."""
    t = title.rsplit(' - ', 1)[0]  # drop " - SiteName"
    if any(w in t for w in NOT_OURS) and not any(w in t for w in ALL_WORDS):
        return None, set()
    kind = 'lift' if LIFT.search(t) else ('warn' if WARN.search(t) else None)
    if not kind:
        return None, set()
    if any(w in t for w in ALL_WORDS):
        return kind, set(SPOTS)
    return kind, {s for s, words in SPOTS.items() if any(w in t for w in words)}


def check(now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    events = []
    try:
        seen = set()
        for q in QUERIES:
            for title, pub, link in _fetch(q):
                if title in seen:
                    continue
                seen.add(title)
                kind, spots = classify(title)
                if not kind or not spots:
                    continue
                when = email.utils.parsedate_to_datetime(pub)
                if (now - when).days > 21:
                    continue
                events.append({'kind': kind, 'spots': sorted(spots), 'at': when.isoformat(),
                               'title': title, 'link': link})
    except Exception as e:  # noqa: BLE001 - network or feed format: caller keeps last state
        print(f'bathing_watch: fetch failed: {e}', file=sys.stderr)
        return None
    events.sort(key=lambda e: e['at'])
    state, stale = {}, []
    for e in events:  # oldest first, so the newest event per spot wins
        for s in e['spots']:
            state[s] = e
    closed = {}
    for s, e in state.items():
        if e['kind'] != 'warn':
            continue
        age = (now - dt.datetime.fromisoformat(e['at'])).days
        if age > MAX_DAYS:
            stale.append(s)
            continue
        closed[s] = e
    return {'checked_at': now.isoformat(), 'closed': closed, 'stale': stale,
            'text': banner(closed), 'events': events[-12:]}


def banner(closed):
    if not closed:
        return ''
    since = min(dt.datetime.fromisoformat(e['at']) for e in closed.values())
    since = since.astimezone(dt.timezone(dt.timedelta(hours=2)))
    day = f'מיום {DAYS_HE[since.weekday()]} {since.day}.{since.month}'
    if len(closed) == len(SPOTS):
        return (f'אזהרת רחצה של משרד הבריאות בכל חופי הים התיכון, {day} ועד הודעה חדשה. '
                'לא נכנסים למים.')
    places = []
    for s in SPOTS:
        if s in closed and PLACE_HE[s] not in places:
            places.append(PLACE_HE[s])
    where = ', '.join(places[:-1]) + ' ו' + places[-1] if len(places) > 1 else places[0]
    return f'אזהרת רחצה של משרד הבריאות בחופי {where}, {day} ועד הודעה חדשה. שם לא נכנסים למים.'


if __name__ == '__main__':
    st = check()
    if st is None:
        sys.exit(2)
    if '--text' in sys.argv:
        print(st['text'])
    else:
        print(json.dumps(st, ensure_ascii=False, indent=1))
    if st['stale']:
        print('STALE: ban older than %d days, no lift found: %s' % (MAX_DAYS, ', '.join(st['stale'])),
              file=sys.stderr)
