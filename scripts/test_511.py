"""One-time check: does 511 Ontario list road events inside the City of Kingston, and on which roads?

Prints counts and road names only. The key is read from the environment and is never printed.
"""
import collections, json, os, sys, time, urllib.error, urllib.request
KEY = os.environ.get('ON511_KEY', '').strip()
if not KEY: sys.exit('No ON511_KEY secret found.')
AGENT = 'YourKingston/0.1 (community site test; yourcommunitydashboard@gmail.com)'
BOX = (44.15, 44.42, -76.75, -76.25)                            # south, north, west, east: roughly the City of Kingston
def get(name):
    try:
        with urllib.request.urlopen(urllib.request.Request(f'https://511on.ca/api/v2/get/{name}?format=json&key={KEY}', headers={'User-Agent': AGENT}), timeout=60) as r:
            return json.loads(r.read().decode('utf-8', 'replace'))
    except urllib.error.HTTPError as x: print(f'{name}: the service answered {x.code}'); return None
    except Exception as x: print(f'{name}: failed ({type(x).__name__})'); return None   # the error text is not printed, as it could hold the address with the key
def num(v):
    try: return float(v)
    except (TypeError, ValueError): return None
for i, name in enumerate(('event', 'constructionprojects', 'alerts')):
    if i: time.sleep(8)                                         # the service allows 10 calls a minute
    d = get(name)
    if d is None: continue
    if not isinstance(d, list): print(f'{name}: unexpected answer of type {type(d).__name__}'); continue
    print(f'\n== {name}: {len(d)} in Ontario')
    if d: print('fields:', ', '.join(sorted(d[0].keys())))
    here = [e for e in d if (y := num(e.get('Latitude'))) and (x := num(e.get('Longitude'))) and BOX[0] <= y <= BOX[1] and BOX[2] <= x <= BOX[3]]
    print(f'inside Kingston: {len(here)}')
    for k in ('Organization', 'EventType', 'RoadwayName'):
        c = collections.Counter(str(e.get(k)) for e in here)
        if c: print(f'  by {k}:', '; '.join(f'{a} ({n})' for a, n in c.most_common(25)))
    for e in here[:8]: print('  -', str(e.get('RoadwayName')), '|', str(e.get('EventType')), '|', str(e.get('Description'))[:140].replace('\n', ' '))
