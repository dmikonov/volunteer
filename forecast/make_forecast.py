"""SurfTribe weekend forecast (Hebrew) for @surftribe_il, from the SurfTribe app's own forecast endpoint.
Usage: python3 make_forecast.py FRIDAY_YYYY-MM-DD OUTDIR [api_json_file]
The API token is read from env FORECAST_TOKEN or /mnt/files/forecast/token.txt (never commit it).
Renders 5 slides (1080x1350) + story (1080x1920), caption.txt, data.json.
"""
import sys, os, json, base64, datetime as dt, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
API = 'https://staging.surftribe.rest/api/story/forecast'
CYAN, CORAL, GREEN, FOAM, GREY, SUN = '#00CDFE', '#FF5150', '#68C090', '#F5F1F7', '#9A8F98', '#FFC857'
DAYS_HE = ['שני', 'שלישי', 'רביעי', 'חמישי', 'שישי', 'שבת', 'ראשון']
# Dima 06.11: the story stopped averaging the coast spots into one number,
# so the daily story now names each spot - Hebrew place names, not translated.
# 8-spot list (Director 07.11, Dima's permanent decision, north to south),
# easy to extend - add a key here whenever COAST_SPOTS in
# backend/routers/story_bridge.py grows. The two Tel Aviv additions' Hebrew
# is Director's own wording, verbatim - do not retranslate.
SPOT_HE = {
    'Haifa - Bat Galim': 'חיפה - בת גלים',
    'Caesarea': 'שדות ים',
    'Givat Olga - Hadera': 'גבעת אולגה - חדרה',
    'Tel Aviv - Hilton': 'תל אביב - הילטון',
    'Tel Aviv - Dolphinarium': 'תל אביב - דולפינריום',
    'Tel Aviv - Maravi': 'תל אביב - מערבי',
    'Bat Yam': 'בת ים',
    'Ashdod - The Lighthouse': 'אשדוד - המגדלור',
    'Ashkelon - Delilah Beach': 'אשקלון - דלילה',
}
def qk(f):
    w = (f.get('quality_word') or f.get('quality') or '').lower()
    # Dima 03.12: a 2 m sea was posted as "flat" because a poor score (onshore,
    # stormy) was mapped to flat. Flat only when the sea is actually small.
    if w in ('poor', 'flat'):
        return 'flat' if (f.get('wave_height_m') or 0) < 0.6 else 'rough'
    return w


Q = {'epic': ('אפי', CORAL, 3), 'good': ('טוב', GREEN, 2), 'fair': ('בינוני', SUN, 1), 'flat': ('פלאט', GREY, 0),
     'rough': ('סוער', GREY, 0)}
# Health Ministry bathing ban (Dima 03.12: "a listener that watches the
# pollution notices, always"). Every run asks bathing_watch.py (Google News
# feed of the ministry's warnings and lifts). While a ban is in force the story
# leads with a coral banner and closed spots lose the "best at" line.
# Manual override, wins over the listener: env BATHING_WARNING or a non-empty
# bathing_warning.txt next to this script (leave it EMPTY normally).
# Listener down (no network): the run says so on stderr and goes on without it.
_BW = Path(__file__).with_name('bathing_warning.txt')
BATHING_WARNING = (os.environ.get('BATHING_WARNING') or (_BW.read_text(encoding='utf-8') if _BW.exists() else '')).strip()
BATHING_CLOSED = None  # None = every spot when a banner is set; else set of spot names
if not BATHING_WARNING and not os.environ.get('NO_BATHING_WATCH'):
    sys.path.insert(0, str(Path(__file__).parent))
    try:
        import bathing_watch
        _st = bathing_watch.check()
    except Exception as _e:  # noqa: BLE001
        _st = None
        print(f'bathing_watch failed: {_e}', file=sys.stderr)
    if _st is None:
        print('WARNING: bathing ban NOT checked, verify by hand before posting', file=sys.stderr)
    else:
        BATHING_WARNING, BATHING_CLOSED = _st['text'], set(_st['closed'])
        if _st['stale']:
            print('STALE bathing ban, no lift found: ' + ', '.join(_st['stale']), file=sys.stderr)
WIND = {'offshore': ('אופשור', 2), 'cross-shore': ('רוח צד', 1), 'onshore': ('אונשור', 0)}


def token():
    t = os.environ.get('FORECAST_TOKEN')
    if not t and Path('/mnt/files/forecast/token.txt').exists():
        t = Path('/mnt/files/forecast/token.txt').read_text().strip()
    if not t: raise SystemExit('no FORECAST_TOKEN')
    return t


def fetch(start, days=2):
    url = f'{API}?token={token()}&days={days}&start={start}'
    with urllib.request.urlopen(url, timeout=40) as r:
        return json.loads(r.read().decode())


def b64(p):
    return base64.b64encode(Path(p).read_bytes()).decode()


def css():
    return (f"@font-face{{font-family:Rubik;src:url(data:font/ttf;base64,{b64(HERE / 'Rubik.ttf')})}}"
            "*{margin:0;padding:0;box-sizing:border-box}"
            f"body{{width:1080px;background:#2D242A;font-family:Rubik;color:{FOAM}}}"
            ".s{position:relative;width:1080px;overflow:hidden;background:linear-gradient(180deg,#2D242A,#3A2331)}"
            f".k{{font-size:30px;font-weight:700;color:{CYAN};letter-spacing:.5px}}"
            ".h{font-weight:900;line-height:1.02;letter-spacing:-1px}"
            ".mark{position:absolute;top:44px;right:80px;font-weight:800;font-size:32px}.mark b{color:#00CDFE}"
            ".cell{border-top:2px solid rgba(245,241,247,.14);padding:34px 0}"
            ".lbl{font-size:30px;opacity:.7}.val{font-size:74px;font-weight:800;margin-top:6px}")


# Director 06.11: a daily story must not run the same background two days
# running. The approved set lives under backgrounds/ (she fills it; starts
# empty, falls back to the original bg_lines.jpg). Picking by date ordinal
# mod len(bgs) guarantees adjacent days differ whenever there's more than one
# background - no state file needed.
BG_DIR = HERE / 'backgrounds'

def pick_bg(date_str):
    import datetime as _dt
    bgs = sorted(BG_DIR.glob('*.jpg')) if BG_DIR.is_dir() else []
    if not bgs:
        return HERE / 'bg_lines.jpg'
    day_ord = _dt.date.fromisoformat(date_str).toordinal()
    return bgs[day_ord % len(bgs)]


def page(body, idx, total, h=1350):
    ft = (f'<div dir=ltr style="position:absolute;left:44px;bottom:30px;font:500 23px Rubik;opacity:.82">'
          f'{idx}/{total}&nbsp;&nbsp;·&nbsp;&nbsp;@surftribe_il</div>') if idx else ''
    return (f'<!doctype html><html><head><meta charset=utf-8><style>{css()}</style></head><body style="height:{h}px">'
            f'<div class=s dir=rtl lang=he style="height:{h}px">{body}{ft}</div></body></html>')


MARK = '<div class=mark dir=ltr>Surf<b>Tribe</b></div>'
L = lambda x: f'<span dir=ltr>{x}</span>'


def wh(f):
    return '%.1f' % f['wave_height_m']


def label(d):
    return f'{DAYS_HE[dt.date.fromisoformat(d).weekday()]} {dt.date.fromisoformat(d):%d.%m}'


def rank(f):
    return (Q.get(qk(f), ('', '', 0))[2], WIND.get(f['wind_kind'], ('', 0))[1], -abs(f['wave_height_m'] - 1.0))


def pick_spot(day):
    """The API gives each day as 4 per-spot rows now (Dima 06.11: no averaging).
    The weekend/week carousels still show ONE headline number per day - take
    that day's best spot, by the same ranking as picking the best day."""
    return {**max(day['spots'], key=rank), 'date': day['date'], 'day': day['day']}


def build(friday, outdir, api_file=None):
    api = json.loads(Path(api_file).read_text(encoding='utf-8')) if api_file else fetch(friday)
    days = [pick_spot(d) for d in api['forecast']][:2]
    pick = max(days, key=rank)
    surfable = Q.get(qk(pick), ('', '', 0))[2] >= 1
    total = 5
    bg = b64(pick_bg(friday))
    pages = []
    pages.append(page(
        f'<div style="position:absolute;inset:0;background:url(data:image/jpeg;base64,{bg}) center/cover"></div>'
        '<div style="position:absolute;left:0;right:0;top:640px;bottom:0;background:linear-gradient(180deg,rgba(45,36,42,0),#2D242A 55%)"></div>'
        + MARK + '<div style="position:absolute;left:80px;right:80px;bottom:100px">'
        '<div class=h style="font-size:118px">תחזית לסופ״ש</div>'
        f'<div class=k style="font-size:40px;margin-top:26px">{" · ".join(label(f["date"]) for f in days)}</div>'
        '<div style="font-size:40px;margin-top:18px">מה מחכה בים, ומתי הכי כדאי לצאת</div></div>', 1, total))
    for i, f in enumerate(days):
        qn, qc, _ = Q.get(qk(f), (qk(f), FOAM, 0))
        wk = WIND.get(f['wind_kind'], (f['wind_kind'], 0))[0]
        uv = (f'<div style="margin-top:30px;font-size:34px;color:{SUN}">UV {L(f["uv_max"])}: קרם הגנה ולייקרה</div>'
              if (f.get('uv_max') or 0) >= 6 else '')
        grid = (
            '<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:60px;margin-top:40px">'
            f'<div class=cell><div class=lbl>גלים</div><div class=val>{L(wh(f))} מ׳</div></div>'
            f'<div class=cell><div class=lbl>פריוד</div><div class=val>{L(f["wave_period_s"])} שנ׳</div></div>'
            f'<div class=cell><div class=lbl>רוח</div><div class=val>{L(f["wind_kmh"])} קמ״ש</div><div style="font-size:32px;margin-top:6px">{wk}</div></div>'
            f'<div class=cell><div class=lbl>מים</div><div class=val>{L(str(f["water_temp_c"]) + "°C")}</div></div>'
            '</div>')
        pages.append(page(
            MARK + '<div style="position:absolute;left:80px;right:80px;top:110px;bottom:110px;display:flex;flex-direction:column;justify-content:center">'
            f'<div class=k style="font-size:36px">{label(f["date"])}</div>'
            f'<div class=h style="font-size:230px;color:{qc};margin-top:10px">{qn}</div>'
            f'<div style="font-size:42px;margin-top:10px">הכי טוב בסביבות {L(f["best_window"])}</div>'
            f'{grid}{uv}</div>', i + 2, total))
    if surfable:
        pk = (f'<div class=h style="font-size:150px;color:{CYAN};margin:16px 0 20px">{DAYS_HE[dt.date.fromisoformat(pick["date"]).weekday()]}</div>'
              f'<div style="font-size:44px;line-height:1.35">{L(wh(pick))} מ׳, {WIND.get(pick["wind_kind"], ("", 0))[0]}, '
              f'הכי טוב בסביבות {L(pick["best_window"])}</div>')
    else:
        pk = ('<div class=h style="font-size:110px;color:{0};margin:16px 0 20px">ים שקט</div>'.format(GREY) +
              '<div style="font-size:44px">יום טוב לאימון על הרצפה</div>')
    pages.append(page(
        MARK + '<div style="position:absolute;left:80px;right:80px;top:0;bottom:110px;display:flex;flex-direction:column;justify-content:center">'
        '<div class=k>הבחירה שלנו</div><div class=h style="font-size:84px;margin-top:12px">היום של הסופ״ש</div>'
        f'{pk}<div style="font-size:28px;margin-top:60px;opacity:.6">לפי ספוט נבחר בחוף המרכז, שעות היום. התחזית משתנה, בדקו שוב בבוקר</div></div>', 4, total))
    pages.append(page(
        MARK + '<div style="position:absolute;left:80px;right:80px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center">'
        '<div class=h style="font-size:92px">שמרו ובדקו שוב בבוקר</div>'
        '<div style="font-size:42px;margin-top:30px;line-height:1.3">תחזית חדשה כל יום חמישי. עקבו כדי לא לפספס</div>'
        '<div style="margin-top:44px"><span style="font-size:32px;font-weight:700;color:#2D242A;background:#00CDFE;padding:16px 28px;border-radius:999px">'
        f'עקבו אחרי {L("@surftribe_il")}</span></div>'
        '<div style="font-size:34px;margin-top:40px;opacity:.85">תחזית לחוף שלכם ולפי הרמה שלכם, שעה אחרי שעה, באפליקציית SurfTribe. הקישור בביו</div></div>', 5, total))
    rows = ''.join(
        f'<div style="margin-top:46px"><div class=k style="font-size:46px">{label(f["date"])}</div>'
        f'<div class=h style="font-size:130px;color:{Q.get(qk(f), ("", FOAM, 0))[1]};margin-top:6px">{Q.get(qk(f), (qk(f), "", 0))[0]}</div>'
        f'<div style="font-size:44px;margin-top:6px">{L(wh(f))} מ׳ · {WIND.get(f["wind_kind"], ("", 0))[0]} · {L(f["best_window"])}</div></div>' for f in days)
    story = page(
        f'<div style="position:absolute;inset:0;background:url(data:image/jpeg;base64,{bg}) center/cover;filter:brightness(.38)"></div>'
        '<div style="position:absolute;left:80px;right:80px;top:280px">'
        '<div class=h style="font-size:140px">תחזית לסופ״ש</div>' + rows +
        '<div style="font-size:54px;font-weight:700;margin-top:90px">כל הפרטים בפוסט האחרון</div>'
        f'<div style="font-size:46px;margin-top:20px">עקבו אחרי {L("@surftribe_il")}</div></div>', 0, 0, h=1920)
    from playwright.sync_api import sync_playwright
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch()
        for i, html in enumerate(pages, 1):
            pg = br.new_page(viewport={'width': 1080, 'height': 1350}); pg.set_content(html); pg.wait_for_timeout(300)
            pg.screenshot(path=str(out / f'HE_{i}.jpg'), type='jpeg', quality=92); pg.close()
        pg = br.new_page(viewport={'width': 1080, 'height': 1920}); pg.set_content(story); pg.wait_for_timeout(300)
        pg.screenshot(path=str(out / 'story.jpg'), type='jpeg', quality=92); br.close()
    lines = [f'תחזית לסופ״ש: {" ו".join(label(f["date"]) for f in days)}. מה מחכה בים?', '']
    for f in days:
        lines.append(f'{label(f["date"])}: {Q.get(qk(f), (qk(f),))[0]}. גלים {f["wave_height_m"]:.1f} מ׳, פריוד {f["wave_period_s"]} שנ׳, '
                     f'{WIND.get(f["wind_kind"], ("",))[0]} {f["wind_kmh"]} קמ״ש, מים {f["water_temp_c"]}°C. הכי טוב בסביבות {f["best_window"]}.')
    if surfable:
        lines += ['', f'הבחירה שלנו: {DAYS_HE[dt.date.fromisoformat(pick["date"]).weekday()]} בבוקר.']
    if any((f.get('uv_max') or 0) >= 6 for f in days):
        lines.append('UV גבוה, אל תשכחו קרם הגנה.')
    lines += ['', 'לפי ספוט נבחר בחוף המרכז. התחזית משתנה, בדקו שוב בבוקר.', '',
              'שמרו את הפוסט ושלחו לחבר שגולש איתכם.', 'עקבו אחרי @surftribe_il לתחזית חדשה כל יום חמישי.',
              'תחזית לחוף שלכם, שעה אחרי שעה, ב-SurfTribe. הקישור בביו.', '', 'התמונה נוצרה ב-AI', '',
              '#גלישה #תחזיתגלים #surfisrael #גלישהבישראל #surftribe_il']
    (out / 'caption.txt').write_text('\n'.join(lines), encoding='utf-8')
    (out / 'data.json').write_text(json.dumps({'days': days, 'pick': pick['date'] if surfable else None}, ensure_ascii=False), encoding='utf-8')


def build_today(day, outdir, api_file=None):
    """Daily morning story 1080x1920: today's sea."""
    api = json.loads(Path(api_file).read_text(encoding='utf-8')) if api_file else fetch(day, 1)
    f = api['forecast'][0]
    spots = f['spots']
    bg = b64(pick_bg(day))

    # 07.11 round 3 (Director): 6 spots -> 8 (two more Tel Aviv beaches). The
    # old 38px gap-only squeeze from round 2 has no room left for 2 more rows,
    # so this round compresses every spot row uniformly (fonts + both inner
    # margins + the border/padding above each row), plus the header/footer -
    # under two floors Director set for the 8-spot cap: the digit line (wave/
    # period/wind numbers) never below 44px, and the gap between spots (the
    # row's own margin-top) never below 24px. Measured via real Playwright
    # render (tune_8spots.py) at these exact values: bottom=1640px, under the
    # 1670 Instagram reply-field cap with ~30px to spare.
    def spot_row(s, first=False):
        qn, qc, _ = Q.get(qk(s), (qk(s), FOAM, 0))
        wk = WIND.get(s['wind_kind'], (s['wind_kind'], 0))[0]
        # 08.11 Dima: "make the daily story readable" - every text bigger (name 34,
        # numbers 48, best time 27; 9 spots since 08.11 at full opacity); room comes from one footer
        # line instead of two and a slightly smaller title. Floors kept: digits >= 44,
        # gap between spots >= 24 (margin+padding).
        top = 'margin-top:14px' if first else 'margin-top:14px;padding-top:10px;border-top:2px solid rgba(245,241,247,.18)'
        return (
            f'<div style="{top}">'
            '<div style="display:flex;justify-content:space-between;align-items:center">'
            f'<div class=k style="font-size:33px;line-height:1.15">{SPOT_HE.get(s["name"], s["name"])}</div>'
            f'<span style="font-size:26px;font-weight:700;color:#2D242A;background:{qc};'
            f'padding:4px 18px;border-radius:999px">{qn}</span></div>'
            f'<div style="font-size:48px;font-weight:700;line-height:1.08;margin-top:0">{L(wh(s))} מ׳ · {L(s["wave_period_s"])} שנ׳ · '
            # 27.11 Director: a follower asked what the number next to אופשור means.
            # Every number in the row carries its unit: wind is "14 קמ״ש אופשור".
            f'{L(s["wind_kmh"])} קמ״ש {wk}</div>'
            + ('' if BATHING_WARNING and (BATHING_CLOSED is None or s['name'] in BATHING_CLOSED) else
               f'<div style="font-size:27px;line-height:1.15;margin-top:1px">הכי טוב ב-{L(s["best_window"])}</div>')
            + '</div>')
    warn = (f'<div style="margin-top:16px;padding:18px 24px;border-radius:20px;background:{CORAL};color:#fff;'
            f'font-size:32px;font-weight:800;line-height:1.25">{BATHING_WARNING}</div>' if BATHING_WARNING else '')

    uv_max = max((s.get('uv_max') or 0) for s in spots)
    uv = (f'<div style="margin-top:10px;font-size:25px;color:{SUN}">UV {L(uv_max)}: קרם הגנה ולייקרה</div>'
          if uv_max >= 6 else '')
    html = page(
        f'<div style="position:absolute;inset:0;background:url(data:image/jpeg;base64,{bg}) center/cover;filter:brightness(.3)"></div>'
        '<div style="position:absolute;left:80px;right:80px;top:150px;bottom:110px">'
        f'<div class=k style="font-size:27px">{label(f["date"])}</div>'
        '<div class=h style="font-size:52px;margin-top:3px">הים היום</div>' + warn
        # 07.11 (Director): the subtitle was internal shop talk, not for
        # readers - dropped; also frees space toward the y<=1670 cap below.
        + ''.join(spot_row(s, i == 0) for i, s in enumerate(spots)) + uv +
        '<div style="font-size:27px;font-weight:700;margin-top:16px">תחזית לחוף שלכם ב-SurfTribe</div></div>', 0, 0, h=1920)
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True)
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:  # laptop without playwright: system Chrome headless
        import subprocess
        (out / 'today.html').write_text(html, encoding='utf-8')
        subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--hide-scrollbars',
                        '--window-size=1080,1920', f'--screenshot={out / "today.png"}',
                        f'file://{(out / "today.html").resolve()}'], check=True, capture_output=True)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(out / 'today.png'), '-q:v', '2',
                        str(out / 'today.jpg')], check=True)
        sync_playwright = None
    if sync_playwright:
        with sync_playwright() as p:
            br = p.chromium.launch(); pg = br.new_page(viewport={'width': 1080, 'height': 1920})
            pg.set_content(html); pg.wait_for_timeout(300)
            pg.screenshot(path=str(out / 'today.jpg'), type='jpeg', quality=92); br.close()
    (out / 'today.json').write_text(json.dumps(f, ensure_ascii=False), encoding='utf-8')


def build_week(sunday, outdir, api_file=None):
    """Weekly overview (Sun-Sat): cover, week table, best days, CTA + story."""
    api = json.loads(Path(api_file).read_text(encoding='utf-8')) if api_file else fetch(sunday, 7)
    days = [pick_spot(d) for d in api['forecast'][:7]]
    total = 4
    bg = b64(pick_bg(sunday))
    ranked = sorted([f for f in days if Q.get(qk(f), ('', '', 0))[2] >= 1], key=rank, reverse=True)[:2]
    rng = f'{dt.date.fromisoformat(days[0]["date"]):%d.%m}-{dt.date.fromisoformat(days[-1]["date"]):%d.%m}'
    pages = [page(
        f'<div style="position:absolute;inset:0;background:url(data:image/jpeg;base64,{bg}) center/cover"></div>'
        '<div style="position:absolute;left:0;right:0;top:640px;bottom:0;background:linear-gradient(180deg,rgba(45,36,42,0),#2D242A 55%)"></div>'
        + MARK + '<div style="position:absolute;left:80px;right:80px;bottom:100px">'
        '<div class=h style="font-size:118px">תחזית לשבוע</div>'
        f'<div class=k style="font-size:40px;margin-top:26px">{L(rng)}</div>'
        '<div style="font-size:40px;margin-top:18px">באיזה יום שווה לקום מוקדם</div></div>', 1, total)]
    rows = ''
    for f in days:
        qn, qc, _ = Q.get(qk(f), (qk(f), FOAM, 0))
        wk = WIND.get(f['wind_kind'], (f['wind_kind'], 0))[0]
        rows += ('<div style="display:flex;align-items:center;gap:26px;padding:20px 0;border-top:2px solid rgba(245,241,247,.14)">'
                 f'<div style="width:230px;flex:none"><div class=h style="font-size:46px">{DAYS_HE[dt.date.fromisoformat(f["date"]).weekday()]}</div>'
                 f'<div style="font-size:26px;opacity:.7">{dt.date.fromisoformat(f["date"]):%d.%m}</div></div>'
                 f'<div style="width:170px;flex:none"><span style="font-size:30px;font-weight:700;color:#2D242A;background:{qc};padding:8px 20px;border-radius:999px">{qn}</span></div>'
                 f'<div style="font-size:34px;flex:1">{L(wh(f))} מ׳ · {wk} · {L(f["best_window"])}</div></div>')
    pages.append(page(
        MARK + '<div style="position:absolute;left:80px;right:80px;top:120px">'
        '<div class=k>השבוע בים · חוף המרכז</div><div class=h style="font-size:80px;margin:12px 0 26px">יום אחרי יום</div>'
        f'{rows}<div style="border-top:2px solid rgba(245,241,247,.14)"></div></div>', 2, total))
    if ranked:
        best = ''.join(
            f'<div style="padding:34px 0;border-top:2px solid rgba(245,241,247,.14)"><div class=k>{label(f["date"])}</div>'
            f'<div class=h style="font-size:120px;color:{CYAN};margin:8px 0 10px">{DAYS_HE[dt.date.fromisoformat(f["date"]).weekday()]}</div>'
            f'<div style="font-size:40px">{L(wh(f))} מ׳, פריוד {L(f["wave_period_s"])} שנ׳, {WIND.get(f["wind_kind"], ("", 0))[0]}, הכי טוב ב-{L(f["best_window"])}</div></div>'
            for f in ranked)
    else:
        best = '<div class=h style="font-size:100px;color:#9A8F98;margin-top:30px">שבוע שקט</div><div style="font-size:42px;margin-top:16px">זמן טוב לאימון על הרצפה</div>'
    pages.append(page(
        MARK + '<div style="position:absolute;left:80px;right:80px;top:0;bottom:110px;display:flex;flex-direction:column;justify-content:center">'
        '<div class=k>הבחירה שלנו</div><div class=h style="font-size:84px;margin:12px 0 20px">הימים הכי טובים</div>'
        f'{best}<div style="font-size:28px;margin-top:40px;opacity:.6">לפי ספוט נבחר בחוף המרכז. התחזית משתנה, נעדכן כל בוקר בסטורי</div></div>', 3, total))
    pages.append(page(
        MARK + '<div style="position:absolute;left:80px;right:80px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center">'
        '<div class=h style="font-size:92px">שמרו את השבוע</div>'
        '<div style="font-size:42px;margin-top:30px;line-height:1.3">תחזית לשבוע כל יום ראשון, לסופ״ש כל חמישי, ו״הים היום״ כל בוקר בסטורי</div>'
        '<div style="margin-top:44px"><span style="font-size:32px;font-weight:700;color:#2D242A;background:#00CDFE;padding:16px 28px;border-radius:999px">'
        f'עקבו אחרי {L("@surftribe_il")}</span></div>'
        '<div style="font-size:34px;margin-top:40px;opacity:.85">תחזית לחוף שלכם ולפי הרמה שלכם באפליקציית SurfTribe. הקישור בביו</div></div>', 4, total))
    srows = ''.join(
        f'<div style="display:flex;justify-content:space-between;align-items:center;padding:22px 0;border-top:2px solid rgba(245,241,247,.2)">'
        f'<div class=h style="font-size:58px">{DAYS_HE[dt.date.fromisoformat(f["date"]).weekday()]}</div>'
        f'<div style="font-size:44px;font-weight:700;color:{Q.get(qk(f), ("", FOAM, 0))[1]}">{Q.get(qk(f), (qk(f), "", 0))[0]} · {L(wh(f))} מ׳</div></div>' for f in days)
    story = page(
        f'<div style="position:absolute;inset:0;background:url(data:image/jpeg;base64,{bg}) center/cover;filter:brightness(.3)"></div>'
        '<div style="position:absolute;left:80px;right:80px;top:230px">'
        '<div class=h style="font-size:130px">תחזית לשבוע</div>'
        f'<div class=k style="font-size:44px;margin:16px 0 30px">{L(rng)}</div>{srows}'
        + (f'<div style="font-size:52px;font-weight:700;margin-top:60px;color:{CYAN}">הבחירה שלנו: '
           + ' ו'.join(DAYS_HE[dt.date.fromisoformat(f["date"]).weekday()] for f in sorted(ranked, key=lambda f: f['date'])) + '</div>' if ranked else '')
        + '<div style="font-size:40px;margin-top:24px;opacity:.85">עדכון כל בוקר בסטורי</div></div>', 0, 0, h=1920)
    from playwright.sync_api import sync_playwright
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch()
        for i, html in enumerate(pages, 1):
            pg = br.new_page(viewport={'width': 1080, 'height': 1350}); pg.set_content(html); pg.wait_for_timeout(300)
            pg.screenshot(path=str(out / f'HE_{i}.jpg'), type='jpeg', quality=92); pg.close()
        pg = br.new_page(viewport={'width': 1080, 'height': 1920}); pg.set_content(story); pg.wait_for_timeout(300)
        pg.screenshot(path=str(out / 'story.jpg'), type='jpeg', quality=92); br.close()
    lines = [f'תחזית לשבוע, {rng}. באיזה יום שווה לקום מוקדם?', '']
    for f in days:
        lines.append(f'{label(f["date"])}: {Q.get(qk(f), (qk(f),))[0]}, {wh(f)} מ׳, {WIND.get(f["wind_kind"], ("",))[0]}, הכי טוב ב-{f["best_window"]}.')
    if ranked:
        lines += ['', 'הבחירה שלנו: ' + ' ו'.join(DAYS_HE[dt.date.fromisoformat(f["date"]).weekday()] for f in ranked) + '.']
    lines += ['', 'לפי ספוט נבחר בחוף המרכז. התחזית משתנה, נעדכן כל בוקר בסטורי.', '',
              'שמרו את הפוסט ושלחו לחבר שגולש איתכם.', 'עקבו אחרי @surftribe_il: תחזית לשבוע כל ראשון, לסופ״ש כל חמישי.',
              'תחזית לחוף שלכם, שעה אחרי שעה, ב-SurfTribe. הקישור בביו.', '', 'התמונה נוצרה ב-AI', '',
              '#גלישה #תחזיתגלים #surfisrael #גלישהבישראל #surftribe_il']
    (out / 'caption.txt').write_text('\n'.join(lines), encoding='utf-8')


if __name__ == '__main__':
    if sys.argv[1] == 'week':
        build_week(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
    elif sys.argv[1] == 'today':
        build_today(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
    else:
        build(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    print('ok')
