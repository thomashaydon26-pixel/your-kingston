"""Collects events from sites that allow it, and joins them to the hand-made list.

  python scripts/update_events.py HAND.json KEPT.json OUT.json

HAND  the list in the repo. Its wording, prices and types are kept, and new dates are added to it.
KEPT  what each site gave last time. If a site is down, or suddenly lists far fewer events, last time's copy is used.
OUT   what the site shows.

Only the name, time, place, a one-line description and a link back are taken. No AI is used on them.
Sites that refuse automated visits, or give no feed, are not read: their events are added by hand. The list is beside SOURCES.
"""
import datetime as D, html, json, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo
TZ = ZoneInfo('America/Toronto'); NOW = D.datetime.now(TZ); TODAY = NOW.date().isoformat(); LAST = (NOW.date() + D.timedelta(days=120)).isoformat()
ADDED = 'https://city-worker.example.workers.dev/events/added.json'
AGENT = 'YourKingston/1.0 (community events list; https://city-domain.example; yourcommunitydashboard@gmail.com)'

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': AGENT}), timeout=40) as r: return r.read(8_000_000).decode('utf-8', 'replace')
def clean(s):
    s = html.unescape(html.unescape(str(s or ''))).replace('\\n', ' ')
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]*>', ' ', s)).strip()
def short(s):
    s = clean(s); m = re.match(r'(.{20,140}?[.!?])(\s|$)', s); return m[1] if m else ''
def when(a, b=None):
    a = D.datetime.fromisoformat(a.replace('Z', '+00:00')).astimezone(TZ); b = b and D.datetime.fromisoformat(b.replace('Z', '+00:00')).astimezone(TZ)
    end = b.strftime('%H:%M') if b and b > a and (b - a) < D.timedelta(hours=16) and b.strftime('%H:%M') != '23:59' else None
    return [a.date().isoformat(), a.strftime('%H:%M'), end]
def ld(page):
    for x in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', page, re.S):
        try: j = json.loads(x)
        except ValueError: continue
        for e in j if isinstance(j, list) else [j]:
            if isinstance(e, dict) and str(e.get('@type', '')).endswith('Event'): yield e

SEEN = {}
OLD = {}                                                        # what each site gave last time, so pages already read are not read again
local = lambda s: D.datetime.fromisoformat(s.replace(' ', 'T')[:19]).replace(tzinfo=TZ).isoformat()
def library():
    """Kingston Frontenac Public Library. Read from the same data address its own calendar page uses. Staff names are not taken."""
    here = r'Central|Calvin Park|Isabel Turner|Rideau Heights|Pittsburgh|Kingston East'      # branches inside the City of Kingston
    q = json.dumps(dict(private=False, date=TODAY, days=60, locations=[], ages=[], types=[]), separators=(',', ':'))
    out = []
    for e in json.loads(get('https://calendar.kfpl.ca/eeventcaldata?event_type=0&req=' + urllib.parse.quote(q))):
        if not re.search(here, e.get('location') or '') or e.get('changed') not in (None, '', '0') or e.get('event_type') not in (None, 'INPERSON'): continue
        if re.search(r'class visit|\bbooked\b|staff only|closed', e.get('title') or '', re.I): continue   # school bookings and closures are not public events
        cost = clean(e.get('registration_cost')); cost = '' if cost in ('0', '0.00') else cost
        out.append(dict(t=clean(e['title']), w=when(local(e['raw_start_time']), local(e['raw_end_time'])), p='Library, ' + clean(e['location']), s='', c='Kingston', u=e.get('url') or 'https://calendar.kfpl.ca/',
                        d=short(e.get('description')), f=not cost, m=f'${float(cost):g}' if re.fullmatch(r'\d+(\.\d+)?', cost) else ''))
    return out
def grand():
    out = []
    for a in re.findall(r'<article class="event .*?</article>', get('https://www.kingstongrand.ca/events'), re.S):
        t = re.search(r'<h3>\s*<a href="([^"]+)"[^>]*><span>(.*?)</span>', a, re.S)
        if not t: continue
        place = clean((re.search(r'field--name-field-venue.*?<a [^>]*>(.*?)</a>', a, re.S) or [0, ''])[1])
        for z in re.findall(r'<time datetime="([^"]+)"', a):
            out.append(dict(t=clean(t[2]), w=when(z), p='Kingston Grand Theatre' if 'Grand Theatre' in place or not place else place, s='', c='Kingston', u='https://www.kingstongrand.ca' + t[1], d='', f=False, m=''))
    return out
def arena():
    out = []
    for a in get('https://www.slushpuppieplace.com/events/').split('itemtype="http://schema.org/Event"')[1:]:
        n = re.search(r'<h2 itemprop="name">(.*?)</h2>', a, re.S); z = re.search(r'itemprop="startDate" content="(\d{4}-\d\d-\d\dT\d\d:\d\d)', a); u = re.search(r'href="(https://www\.slushpuppieplace\.com/event/[^"]+)"', a)
        if not (n and z): continue
        t = clean(n[1])                                         # the page labels its times as UTC, but they are local: "18:00+00:00" sits beside "Start: 6:00 PM"
        out.append(dict(t=t, w=when(local(z[1] + ':00')), p='Slush Puppie Place', s='', c='Kingston', u=u[1] if u else 'https://www.slushpuppieplace.com/events/', d='', f=bool(re.search(r'\bfree\b', t, re.I)), m=''))
    return out
def spire():
    out = []
    for e in json.loads(get('https://thespirekingston.org/wp-json/tribe/events/v1/events?per_page=50'))['events']:
        if e.get('all_day'): continue
        cost = clean(e.get('cost'))
        out.append(dict(t=clean(e['title']), w=when(local(e['start_date']), local(e['end_date'])), p='The Spire', s='', c='Kingston', u=e['url'], d=short(e.get('description')), f=cost.lower() == 'free', m=cost if '$' in cost else ''))
    return out
def gaels():
    out = []
    for b in get('https://gogaelsgo.com/calendar.ashx/calendar.ics').replace('\r', '').split('BEGIN:VEVENT')[1:]:
        f = {k.split(';')[0]: v.strip().replace('\\,', ',') for k, _, v in (l.partition(':') for l in b.splitlines())}
        s, where = f.get('SUMMARY', ''), f.get('LOCATION', '')
        if not where.startswith('Kingston, Ont') or ' vs ' not in s or not re.fullmatch(r'\d{8}T\d{6}Z', f.get('DTSTART', '')): continue
        z = lambda x: f'{x[:4]}-{x[4:6]}-{x[6:8]}T{x[9:11]}:{x[11:13]}:00+00:00'
        w = when(z(f['DTSTART']), z(f['DTEND']) if f.get('DTEND') else None)
        if w[1] == '00:00': continue                            # no start time set yet
        s = re.sub(r'^(\[[WLT]\] )?Queens University ', "Queen's Gaels ", s)
        out.append(dict(t=s, w=w, p='Memorial Centre' if 'Memorial Centre' in where else "Queen's University", s='', c='Kingston', u=html.unescape(f.get('URL', '')) or 'https://gogaelsgo.com/calendar', d='', f=False, m=''))
    return out
def tett():
    out = []
    for r in get('https://www.tettcentre.org/events/list-view').split('class="views-row"')[1:]:
        z = re.search(r'class="dates">\w+, (\d\d)/(\d\d)/(\d{4}) - (\d\d:\d\d)(?: - \w+, (\d\d)/(\d\d)/(\d{4}) - (\d\d:\d\d))?', r); t = re.search(r'<h2><a href="([^"]+)"[^>]*>(.*?)</a></h2>', r, re.S)
        if not (z and t): continue
        a = f'{z[3]}-{z[1]}-{z[2]}T{z[4]}:00'; b = f'{z[7]}-{z[5]}-{z[6]}T{z[8]}:00' if z[5] else None
        out.append(dict(t=clean(t[2]), w=when(local(a), b and local(b)), p='Tett Centre', s='', c='Kingston', u='https://www.tettcentre.org' + t[1], d=short((re.search(r'</h2>\s*<p>(.*?)</p>', r, re.S) or [0, ''])[1]), f=False, m=''))
    return out
def isabel():
    """The list page gives the day only, so each show's own page is read once for its time, ten seconds apart as the site asks."""
    known = {o['u']: o for o in OLD.get('isabel', {}).get('e', [])}; out = []; n = 0
    for r in get('https://www.queensu.ca/theisabel/whats-on').split('class="views-row"')[1:]:
        t = re.search(r'<h3 class="field-content"><a href="(/theisabel/whats-on/[^"]+)"[^>]*>(.*?)</a>', r, re.S)
        if not t: continue
        u = 'https://www.queensu.ca' + t[1]
        if any(o['u'] == u for o in out): continue
        if u in known: out.append(known[u]); continue
        if n >= 30: break
        time.sleep(10); n += 1
        for z in re.findall(r'<time datetime="([^"]+)"', get(u))[:6]:
            out.append(dict(t=clean(t[2]), w=when(z), p='Isabel Bader Centre', s='', c='Kingston', u=u, d=short((re.search(r'views-field-body.*?<p>(.*?)</p>', r, re.S) or [0, ''])[1]), f=False, m=''))
    return out
# Not read: the City's events site and the Kingston Frontenacs site answered automated visits with a refusal or a "prove you are human" page.
# Tourism Kingston, Downtown Kingston, the Seniors' Association and Queen's main calendar build their lists in the browser and gave no feed. Their events are added by hand until they share one.
SOURCES = {'library': ('Kingston Frontenac Public Library', library), 'grand': ('Kingston Grand Theatre', grand), 'arena': ('Slush Puppie Place', arena), 'spire': ('The Spire', spire),
           'gaels': ("Queen's Gaels", gaels), 'tett': ('Tett Centre', tett), 'isabel': ('Isabel Bader Centre', isabel)}

PLACES = [('grand', 'grand theatre'), ('spp', 'slush puppie'), ('isabel', 'isabel bader'), ('tett', 'tett centre'), ('spire', r'the spire\b'), ('memc', 'memorial centre'), ('queens', "queen's university"),
          ('lib-central', 'library, central'), ('lib-calvin', 'library, calvin park'), ('lib-turner', 'library, isabel turner'), ('lib-rideau', 'library, rideau heights'), ('lib-pitt', 'library, pittsburgh'), ('lib-east', 'library, kingston east')]
CATS = [('Music & shows', r'tribute|candlelight:'), ('Sports', r'\bvs\.?\b|hockey|basketball|volleyball|curling|\brace\b|wrestling|public skat'), ('Kids & family', r'storytime|babytime|\bkids?\b|\bfamily|toddler|children|youth|\bteens?\b|\bbab(y|ies)\b|stories|lego|princess'), ('Art & film', r'\bfilm|movie|screening|art show|exhibit|gallery'),
        ('Health & outdoors', r'yoga|meditation|mobility|wellness|\bretreat|\bhike|\bwalk\b|fitness|pilates|blood donor'), ('Community & causes', r'fundrais|charity|\bgala\b|town hall|public meeting|volunteer|church|memorial service|remembrance|(food|toy|blood) drive|candlelight service'),
        ('Food & drink', r'\bdinner|supper|brunch|breakfast|\blunch|tasting|fondue|potluck|food (truck|fest)|cook-off'), ('Classes & talks', r'workshop|\bclass|lesson|learn|\btalk\b|lecture|open house|book club|\btour\b|tech help|writing|knit|craft'), ('Seasonal & markets', r'market|festival|christmas|holiday|parade|craft (show|sale)|halloween|easter|santa'),
        ('Music & shows', r'concert|\bband\b|singalong|tribute|\bplay\b|comedy|open mic|poetry|dance|music|live|symphony|choir|opera|theatre|ballet|orchestra|trio|quartet')]
NEW = ('Food & drink', 'Health & outdoors', 'Community & causes')
HOME = dict(grand='Music & shows', isabel='Music & shows', spire='Music & shows', spp='Music & shows', tett='Art & film', memc='Sports', queens='Sports', **{k: 'Classes & talks' for k, _ in PLACES if k.startswith('lib-')})
STOP = set('a an the at in on of and with for by to play show night presents live new'.split())
words = lambda t: {w for w in re.sub(r"[^a-z0-9 ]", ' ', t.lower().replace('’', '').replace("'", '')).split() if w not in STOP}
def alike(a, b):
    a, b = words(a), words(b); n = len(a & b); return a == b and bool(a) or min(len(a), len(b)) >= 2 and n / min(len(a), len(b)) >= .75
mins = lambda h: int(h[:2]) * 60 + int(h[3:5])

def spot(o, V, addr):
    """The venue's id. A new place is added, and put on the map only if its street address is a real one here."""
    for k, r in PLACES:
        if k in V and re.search(r, o['p'], re.I): return k
    name = re.split(r' [–-] \d', o['p'])[0].strip() or 'Place to be confirmed'; k = 'x-' + re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')[:40]
    if k not in V:
        m = re.match(r'(\d+)\s+(.+?)(?:,|#|$)', o['s']); at = addr(m[1], m[2]) if m else None
        V[k] = [name, o['s'].split(',')[0], o['c'] or 'Kingston', *(at or (None, None))]
    return k
def finder():
    A = json.loads((Path(__file__).resolve().parent.parent / 'public' / 'addr.json').read_text())['a']; ab = dict(street='st', avenue='ave', road='rd', drive='dr', east='e', west='w', north='n', south='s', boulevard='blvd', court='ct')
    k = lambda s: ' '.join(ab.get(w, w) for w in re.sub(r'[.,]', '', s.lower()).split()); S = {k(n): v for n, v in A.items()}
    def f(n, st):
        a = S.get(k(st)); c = y = x = 0
        for i in range(0, len(a or []), 4):
            c += a[i]; y += a[i + 1]; x += a[i + 2]
            if c == int(n): return y / 1e5, x / 1e5
    return f

def join(hand, got):
    V, E = hand['venues'], hand['events']; addr = finder(); log = []
    for sid, (name, _) in SOURCES.items():
        for o in got.get(sid, {}).get('e', []):
            if not (TODAY <= o['w'][0] <= LAST) or not (4 < len(o['t']) < 110): continue
            k = spot(o, V, addr); same = [e for e in E if e['v'] == k]
            hit = next((e for e in same if any(w[0] == o['w'][0] and abs(mins(w[1]) - mins(o['w'][1])) <= 15 for w in e['when']) and (not k.startswith('lib-') or alike(e['t'], o['t']))), None)
            if hit: continue                                    # already listed at that place and time
            t = re.sub(r'\s+at (the )?' + re.escape(re.sub(r'^the ', '', V[k][0], flags=re.I)) + '$', '', o['t'], flags=re.I).strip(' -–')
            e = next((e for e in same if alike(e['t'], t)), None)
            if e: e['when'].append(o['w']); continue
            if len(t) > 60 and ': ' in t: t = t.split(': ')[0]
            stage = k in ('grand', 'isabel')                  # at a theatre it is a show, unless it is a film or for children
            cat = next((c for c, r in CATS if re.search(r, t, re.I) and not (stage and c in ('Classes & talks', 'Seasonal & markets', 'Kids & family', *NEW) and not re.search(r'\bkids?\b|children|storytime', t, re.I))), HOME.get(k, 'Other'))
            i = sid + '-' + re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')[:60]; ids = {e['id'] for e in E}
            while i in ids: i += '-2'
            E.append(dict(id=i, t=t, v=k, cat=cat, cost='Free' if o['f'] else o['m'], free=o['f'], d=o['d'], when=[o['w']], inn='in' if V[k][3] and not k.startswith('x-') else None, fam=1 if cat == 'Kids & family' else 0, dated=0, note='', url=i, src=name, also=[], link=o['u'])); log.append(t)
    # events residents added through the site, after they were approved. Their organizer and any public contact come along.
    kinds = {c for c, _ in CATS} | {'Clubs & social', 'Other'}
    for r in got.get('resident', {}).get('e', []):
        k = spot(dict(p=r['place'], s=r['addr'], c=r['town']), V, addr); w = [x for x in r['when'] if TODAY <= x[0] <= LAST]
        if not w or any(e['v'] == k and alike(e['t'], r['t']) and any(a[0] == b[0] and a[1] == b[1] for a in e['when'] for b in w) for e in E): continue
        cat = r['cat'] if r['cat'] in kinds else 'Other'
        E.append(dict(id=r['id'], t=r['t'], v=k, cat=cat, cost=r['cost'], free=r['cost'].strip().lower() == 'free', d=r['d'], when=w, inn=None, fam=1 if cat == 'Kids & family' else 0, dated=0, note='', url=r['id'], src='A resident', also=[], link=r.get('link') or '', by=r['org'], pc=r.get('pc') or {})); log.append(r['t'])
    y = (NOW.date() - D.timedelta(days=1)).isoformat(); out = []
    for e in E:
        e['when'] = sorted((w for w in e['when'] if w[0] >= y), key=lambda w: (w[0], w[1]))
        if e['when']: out.append(e)
    used = {e['v'] for e in out}; return dict(updated=TODAY, venues={k: v for k, v in V.items() if k in used}, events=out), log

def main(hand, kept, out, how=''):
    kept = Path(kept); old = json.loads(kept.read_text()) if kept.exists() else {}; bad = []
    old = {k: v for k, v in old.items() if k in SOURCES or k == 'resident'}; OLD.update(old)
    for sid, (name, f) in SOURCES.items() if how != '--join' else ():   # --join: use what was kept, visit no sites
        was = [o for o in old.get(sid, {}).get('e', []) if o['w'][0] >= TODAY]
        try:
            e = [o for o in f() if o['w'][0] >= TODAY]
            if len(was) >= 6 and len(e) < len(was) * .4: raise ValueError(f'only {len(e)} events, down from {len(was)}')
            if not e: raise ValueError('no events found' + SEEN.pop(sid, ''))   # an empty answer is never trusted
            old[sid] = dict(at=NOW.isoformat(timespec='minutes'), e=e); print(f'{name}: {len(e)} dates')
        except Exception as x:
            old[sid] = dict(at=old.get(sid, {}).get('at', ''), e=was); bad.append(f'{name} ({str(x)[:90]})'); print(f'KEPT LAST COPY of {name}: {x}')
    if how != '--join':                                         # an empty list is a fine answer here: it means no resident events
        try:
            e = json.loads(get(ADDED)); assert isinstance(e, list) and all(isinstance(x.get('when'), list) and x.get('t') for x in e)
            old['resident'] = dict(at=NOW.isoformat(timespec='minutes'), e=e); print(f'Residents: {len(e)} events')
        except Exception as x: bad.append(f'Residents’ events ({str(x)[:90]})'); print('KEPT LAST COPY of residents’ events:', x)
    D_, new = join(json.loads(Path(hand).read_text()), old); n = sum(len(e['when']) for e in D_['events'])
    if len(D_['events']) < 5: sys.exit(f'STOPPED: only {len(D_["events"])} events')
    kept.write_text(json.dumps(old, ensure_ascii=False, separators=(',', ':'))); Path(out).write_text(json.dumps(D_, ensure_ascii=False, separators=(',', ':')))
    print(len(D_['events']), 'events,', n, 'dates, last', max(w[0] for e in D_['events'] for w in e['when']), '| added:', '; '.join(new))
    if bad: print('NOTE: ' + '; '.join(bad)); sys.exit(4 if len(bad) > len(SOURCES) else 3)
if __name__ == '__main__': main(*sys.argv[1:5])
