"""Builds city.json: when each road was last plowed, which outdoor rinks are open, and planned water shut-offs.

All three come from the City of Kingston's public map server, once per run. The page works out what is near an address on the visitor's own device, so no address is ever sent.
Each part is separate: if one fails it is left out and the page says to check the City.
Usage: python update_city.py out.json
"""
import datetime as D, json, sys, urllib.parse, urllib.request
UA = {'User-Agent': 'YourKingston/1.0 (community site; yourcommunitydashboard@gmail.com)'}; NOW = D.datetime.now(D.timezone.utc)
B = 'https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/'; Z = lambda t: t.astimezone(D.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def rows(layer, fields, where='1=1', geo=True):
    out = []
    while True:
        q = dict(where=where, outFields=fields, returnGeometry=str(geo).lower(), outSR=4326, geometryPrecision=5, orderByFields='OBJECTID', resultOffset=len(out), resultRecordCount=2000, f='json')
        d = json.load(urllib.request.urlopen(urllib.request.Request(B + layer + '/query?' + urllib.parse.urlencode(q), headers=UA), timeout=60))
        if 'error' in d: raise RuntimeError(d['error'].get('message'))
        out += d['features']
        if not d.get('exceededTransferLimit') or not d['features']: return out
def plow():
    """s: street name in capitals > a flat list of latitude, longitude (x 100,000) and day number since 1970, one set per piece of road.
    The City's time stamps read about five hours ahead of the layer's own edit time, so only the day is used, never the hour."""
    S = {}; new = 0; cut = int((NOW - D.timedelta(days=60)).timestamp() * 1000)
    for f in rows('Plow_Tracking/FeatureServer/0', 'STREET_NAM,Time_Stamp'):
        a, p = f['attributes'], [q for l in (f.get('geometry') or {}).get('paths', []) for q in l]
        if not a['Time_Stamp'] or a['Time_Stamp'] < cut or not p or not a['STREET_NAM']: continue
        day = (D.datetime.fromtimestamp(a['Time_Stamp'] / 1000, D.timezone.utc) - D.timedelta(hours=7)).date()
        if day > NOW.date(): continue
        x, y = p[len(p) // 2]; n = (day - D.date(1970, 1, 1)).days; new = max(new, n); S.setdefault(a['STREET_NAM'].strip(), []).extend([round(y * 1e5), round(x * 1e5), n])
    return dict(new=new, s=S)
def rinks():
    r = {f['attributes']['Name'].strip(): [f['attributes']['Status'], f['attributes']['HoursofOperation']] for f in rows('Outdoor_Rinks_Public/FeatureServer/0', 'OBJECTID,Name,Status,HoursofOperation', geo=False)}
    assert len(r) >= 8 and all(v[0] for v in r.values()); return r
def water():
    out = []
    for f in rows('UK_Water_Outage_Areas_Public_VIEW/FeatureServer/7', 'OUTSTART,OUTFINISH'):
        a, b = f['attributes']['OUTSTART'], f['attributes']['OUTFINISH']
        if a and b and b > a and b > NOW.timestamp() * 1000: out.append(dict(a=Z(D.datetime.fromtimestamp(a / 1000, D.timezone.utc)), b=Z(D.datetime.fromtimestamp(b / 1000, D.timezone.utc)), g=[[round(v * 1e5) for x, y in ring for v in (y, x)] for ring in f['geometry']['rings']]))
    return out
R = dict(at=Z(NOW))
for k, f in (('plow', plow), ('rinks', rinks), ('water', water)):
    try: R[k] = f()
    except Exception as e: print(k, 'left out:', type(e).__name__, str(e)[:120])
if len(R) == 1: sys.exit('nothing could be read')
json.dump(R, open(sys.argv[1], 'w'), separators=(',', ':'))
print('streets plowed in 60 days:', len(R.get('plow', {}).get('s', {})), 'newest', D.date(1970, 1, 1) + D.timedelta(days=R['plow']['new']) if R.get('plow') else '-', '| rinks', R.get('rinks') and sum(v[0] != 'Closed' for v in R['rinks'].values()), 'open of', len(R.get('rinks', {})), '| water', len(R.get('water', [])))
