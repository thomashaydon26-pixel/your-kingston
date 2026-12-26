"""Turns the layers from 1_pull_kingston.py into the site's address, nearby and map files.
Usage: python 2_build_kingston.py folder timetable-folder public-folder        (needs: pip install shapely)

addr.json: each entry in c is [garbage day 0=Monday to 4=Friday or -1, yard zone 1-5 = A-E or 0, district 1-12,
  plow class 1=A main, 2=B collector and bus, 3=R local, 0=not listed, tax area 0=Central 1=West 2=East or -1, electricity 1=Utilities Kingston 0=another company, recycling day, 1 if City cart, neighbourhood position in h]
Blue and grey boxes go out on alternating weeks. Which week is NOT in any City layer: two Friday homes in the same
Waste_Collection_Area polygon (1444 Adams Ave, 1093 Katharine Cres) are on opposite weeks. So the site asks the visitor once instead.
"""
import collections as C, csv, datetime as D, json, math, re, sys
from pathlib import Path
from shapely.geometry import shape
from shapely.ops import transform, unary_union
from shapely.strtree import STRtree
S, G, O = map(Path, sys.argv[1:4]); L = lambda n: json.load(open(S / (n + '.json')))
K = math.cos(math.radians(44.25)); m = lambda g: transform(lambda x, y, z=None: ((x + 76.5) * 111320 * K, (y - 44.25) * 110574), g)
pr = lambda f: f['properties']; geo = lambda f: shape(f['geometry'])
def nm(s):
    s = re.sub(r'\s+', ' ', s.strip()).title().replace("'S ", "'s ")
    s = re.sub(r"\b(\d+)(St|Nd|Rd|Th)\b", lambda x: x[1] + x[2].lower(), s)
    return re.sub(r'\bMc([a-z])', lambda x: 'Mc' + x[1].upper(), s)
nice = {pr(f)['STREET_CP']: re.sub(r'\s+', ' ', pr(f)['STREET_BELL_LOWER']).strip() for f in L('plow') if pr(f)['STREET_CP'] and pr(f)['STREET_BELL_LOWER']}
bad = [(k, v) for k, v in nice.items() if v.upper() != k]; print('street names that differ in the City layer, so not used:', len(bad), bad[:5])
name = lambda s: nice[s] if s in nice and nice[s].upper() == s and nice[s] != s else nm(s)
DAY = {d: i for i, d in enumerate(('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'))}
DIST = {n: i + 1 for i, n in enumerate(('Countryside', 'Loyalist-Cataraqui', 'Collins-Bayridge', 'Lakeside', 'Portsmouth', 'Trillium', 'Kingscourt-Rideau', 'Meadowbrook-Strathcona', 'Williamsville', 'Sydenham', 'King’s Town', 'Pittsburgh'))}
yard = [(m(geo(f)), 'ABCDE'.index(pr(f)['SERVICE_AREA_NAME']) + 1) for f in L('yard')]
season = json.load(open(Path(__file__).parent / 'kingston_season.json'))
area = [(m(geo(f)), {'Kingston Central': 0, 'Kingston West': 1, 'Kingston East': 2}[pr(f)['ALIAS']]) for f in L('former')]
sfron = unary_union([m(geo(f)) for f in L('wastearea') if f['geometry'] and pr(f)['SERVICE_AREA_NAME'] == 'ThSF'])   # South Frontenac collects recycling here
elec = unary_union([m(geo(f).buffer(0)) for f in L('util') if 'Electric' in pr(f)['Service_Type']])
road = [(m(geo(f)), pr(f)) for f in L('plow') if f['geometry']]; RT = STRtree([g for g, _ in road])
def inside(P, p, tol):
    for g, v in P:
        if g.contains(p): return v
    g, v = min(P, key=lambda q: q[0].distance(p)); return v if g.distance(p) < tol else None
A = {}; miss = C.Counter(); mixed = 0
for f in sorted(L('addr'), key=lambda f: pr(f)['UNIT_TYPE'] != 'BASE'):     # the building first, then its units
    a = pr(f); s, n = (a['STREET'] or '').strip(), a['ADDRESS_NUMBER']
    if not s or not n or not f['geometry']: miss['no street, number or point'] += 1; continue
    k = (s, n)
    if k in A:
        if a['GARBAGE_DAY'] != A[k][0]['GARBAGE_DAY']: mixed += 1
        continue
    A[k] = (a, geo(f))
hoods = sorted({a['NEIGHBOURHOOD'] for a, _ in A.values() if a['NEIGHBOURHOOD']}); hi = {h: i for i, h in enumerate(hoods)}
out = C.defaultdict(dict)
for (s, n), (a, p0) in A.items():
    p = m(p0); near = [(road[i][0].distance(p), road[i][1]) for i in RT.query(p.buffer(400))]
    own = [x for x in near if x[1]['STREET_CP'] == s]; b = min(own, key=lambda x: x[0])[1] if own else None
    d = DAY.get(a['GARBAGE_DAY'], -1); r = DAY.get(a['RECYCLING_DAY'], -1); q = DIST.get(a['ELECTORAL_DISTRICT_NAME'], 0)
    if sfron.contains(p): r = -1
    pc = {'A': 1, 'B': 2, 'R': 3}.get(b and b['PLOW_PRIORITY'], 0); t = inside(area, p, 60); z = inside(yard, p, 0) or 0
    for lab, v in (('garbage day', d < 0), ('district', not q), ('plow class', not pc), ('tax area', t is None), ('yard zone', not z)): miss[lab] += v
    out[name(s)][n] = (round(p0.y * 1e5), round(p0.x * 1e5), (d, z, q, pc, -1 if t is None else t, int(elec.contains(p)), r, int(a['COLLECTION_TYPE'] == 'Cart Collection'), hi.get(a['NEIGHBOURHOOD'], -1)))
ix, pack = {}, {}
for s in sorted(out):
    r = []; pn = la = lo = 0
    for n in sorted(out[s]):
        y, x, c = out[s][n]; r += [n - pn, y - la, x - lo, ix.setdefault(c, len(ix))]; pn, la, lo = n, y, x
    pack[s] = r
W = lambda n, d: (O / n).write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
W('addr.json', dict(c=[list(c) for c in ix], h=hoods, a=pack))
print(len(pack), 'streets', sum(map(len, out.values())), 'addresses', len(ix), 'kinds. Not known:', dict(miss), 'units on another day:', mixed)

# near.json: stops, parks, rinks, bag tag shops, planned work
R = lambda n: list(csv.DictReader(open(G / (n + '.txt'), encoding='utf-8-sig')))
trip = {t['trip_id']: t['route_id'] for t in R('trips') if t['trip_headsign'] != 'Not In Service'}; at = C.defaultdict(set)
for s in R('stop_times'):
    if s['trip_id'] in trip: at[s['stop_id']].add(trip[s['trip_id']])
key = lambda z: (len(re.sub(r'\D', '', z)) or 9, z); stops = []
for s in R('stops'):
    if at[s['stop_id']]:
        a, _, b = s['stop_name'].partition(' / '); stops.append([round(float(s['stop_lat']) * 1e5), round(float(s['stop_lon']) * 1e5), a.strip(), b.strip(), sorted(at[s['stop_id']], key=key)])
pt = lambda f: (lambda p: [round(p.y * 1e5), round(p.x * 1e5)])(geo(f).representative_point())
parks = [pt(f) + [re.sub(r"'S\b", "'s", pr(f)['MAP_LABEL'] or nm(pr(f)['PARK_NAME']))] for f in L('parks') if f['geometry'] and pr(f)['STATUS'] == 'ACTIVE' and pr(f)['OWNERSHIP'] == 'MUNICIPAL' and re.search(r'PARK|PARKETTE|COMMON|SQUARE', pr(f)['PARK_NAME'] or '')]
rinks = [pt(f) + [re.sub(r' Outdoor Rink$| Rink$', '', pr(f)['Name'].strip()), pr(f)['Description'] or ''] for f in L('rinks')]
tags = [pt(f) + [(pr(f)['NOTES'] or '').strip(), f"{pr(f)['STREET_NUM'] or ''} {pr(f)['STREET_NAME'] or ''}".strip()] for f in L('tags') if f['geometry'] and pr(f)['NOTES']]
yr = lambda v: v and D.datetime.fromtimestamp(v / 1000, D.UTC).year; work = C.defaultdict(list); now = D.date.today().year + (D.date.today().month == 12)
KIND = [('sewer', r'sewer|storm|drain'), ('water', r'watermain|water |cathodic'), ('path', r'path|trail|sidewalk|mup\b'), ('calm', r'calming|pxo|crossing'), ('road', r'.')]
for f in L('work'):       # staff names, emails and phone numbers are in this layer and are never copied
    a = pr(f); t = (a['PROJECT_TITLE'] or '').strip(); e = yr(a['PLANNED_CONSTRUCTION_TO'])
    if not t or not e or e < now or not f['geometry']: continue
    t = re.sub(r'^ES-\d{4}-\d+\s*', '', t); t = re.sub(r'^Phase \w+ - (Portsmouth) PS Flow Direction & Front Road (Trunk )?Watermain Interconnection.*', 'King Street West and Front Road sewer and water work', t)
    t = {'Micro surfacing Various Roads': 'Road resurfacing', 'Microsurfacing': 'Road resurfacing', 'Sunnyside Rd': 'Sunnyside Road work', 'Montreal/John Counter - Phase 2': 'Montreal Street and John Counter Boulevard, phase 2', 'Portsmouth Bath to Baiden': 'Portsmouth Avenue, Bath Road to Baiden Street', 'Gore Rd ROW Improvements': 'Gore Road sidewalks and bike lanes', 'Forcemain reconstruction - Hillview Rd.': 'Hillview Road sewer main', 'Sydenham Road Microsufacing and Shoulder Paving': 'Sydenham Road resurfacing', 'Traffic Calming and PXOs on Cataraqui Woods Drive and Birchwood Drive': 'Slower streets on Cataraqui Woods and Birchwood drives'}.get(t, t)
    k = next(k for k, r in KIND if re.search(r, t + ' ' + (a['PROJECT_DESCRIPTION'] or ''), re.I)); g = geo(f)
    for q in ([g] if g.geom_type == 'LineString' else list(g.geoms)): work[(k, max(now, yr(a['PLANNED_CONSTRUCTION_FROM']) or now), e, t)].append([z for x, y in q.simplify(4e-5).coords for z in (round(y * 1e5), round(x * 1e5))])
yz = {'ABCDE'.index(pr(f)['SERVICE_AREA_NAME']) + 1: [pr(f)['Brush_Dates'], pr(f)['Leaves_Dates']] for f in L('yard')}
W('near.json', dict(season=season, yard=yz, stops=stops, parks=parks, rinks=rinks, tags=tags, work=[[*k, v] for k, v in work.items()]))
print(len(stops), 'stops', len(parks), 'parks', len(rinks), 'rinks', len(tags), 'tag shops', len(work), 'projects:', [k[1:] for k in work])

# base map
def enc(c): 
    r = []; px = py = 0
    for x, y in c:
        a, b = round(x * 1e5), round(y * 1e5); r += [a - px, b - py] if r else [a, b]; px, py = a, b
    return r
def poly(gs, tol, small):
    o = []
    for g in gs:
        for q in ([g] if g.geom_type == 'Polygon' else getattr(g, 'geoms', [])):
            if q.geom_type != 'Polygon' or q.area < small: continue
            q = q.simplify(tol)
            if not q.is_empty: o.append([enc(q.exterior.coords)] + [enc(i.coords) for i in q.interiors if len(i.coords) > 6])
    return o
M = dict(water=poly([geo(f).buffer(0) for f in L('water') if f['geometry']], 6e-5, 2e-6), waterd=[], parks=poly([geo(f).buffer(0) for f in L('parks') if f['geometry']], 3e-5, 3e-7), hw=[], rural=[], streets=[], major=[]); lab = C.defaultdict(list)
for f in L('plow'):
    if not f['geometry']: continue
    a = pr(f); k = 'hw' if a['ORN_CLASS'] == 'FREEWAY' else 'major' if a['ORN_CLASS'] in ('ARTERIAL', 'COLLECTOR') else None if re.search('LANE|RAMP', a['ORN_CLASS'] or '') else 'streets'
    g = geo(f)
    for q in ([g] if g.geom_type == 'LineString' else list(g.geoms)):
        if k: M[k].append(enc(q.simplify(2.5e-5).coords))
        if k and a['STREET_CP'] and m(q).length > 90: lab[name(a['STREET_CP'])].append(q)
W('map.json', M); LB = []
for n, gs in lab.items():
    used = []
    for q in sorted(gs, key=lambda q: -q.length):
        p, a, b = q.interpolate(.5, True), q.interpolate(.45, True), q.interpolate(.55, True)
        if any(math.hypot((p.x - u.x) * 79850, (p.y - u.y) * 110574) < 900 for u in used): continue
        used.append(p); r = math.degrees(math.atan2(-(b.y - a.y), (b.x - a.x) * K)); r = (r + 90) % 180 - 90; LB.append([n, round(p.y, 5), round(p.x, 5), round(r)])
W('labels.json', LB); print('map', {k: len(v) for k, v in M.items()}, 'labels', len(LB))

# politics.json: the council, and larger planning files still under review. Applicants and staff are never copied.
dev = []; TYPE = {'Site Plan Control': 'New building or site change', 'Zoning ByLaw Amendment (ZBA)': 'Zoning change', 'Official Plan Amendment (OPA)': 'Change to the City’s plan', 'OPA, ZBA, DPC, DPS': 'Zoning change', 'Final Plan of Subdivision': 'New subdivision', 'Final Plan of Condo': 'New condo plan'}
OPEN = {'In Technical Review': 'Staff are reviewing it', 'Revisions Required': 'Waiting for changes', 'Application Accepted': 'Just accepted', 'In Review': 'Staff are reviewing it', 'Recommendation to Director': 'Near a decision', 'Recommendation to Committee': 'Near a decision', 'Recommendation to Council': 'Near a decision', 'Technical Review Complete': 'Staff review is done'}
if (S / 'dev.json').exists():
    for f in json.load(open(S / 'dev.json')):
        a, g = f['attributes'], f.get('geometry'); y = re.search(r'-(20\d\d)$', a['RECORD_ID'] or '')
        if g and y and int(y[1]) >= D.date.today().year - 1 and a['RECORD_TYPE'] in TYPE and a['RECORD_STATUS'] in OPEN and (a['DASH_URL'] or '').startswith('https://aca-prodca.accela.com/KINGSTON/'):
            if a['ADDR_FULL'].startswith('216 ONTARIO ST'): continue          # city-wide changes are filed at City Hall's address
            dev.append(dict(l=re.sub(r'^(\d+) W (King St W)$|\b(\d+) Hwy$', lambda k: f'{k[1]} {k[2]}' if k[1] else 'Hwy ' + k[3], name(re.sub(r',.*', '', a['ADDR_FULL']).strip())), k=TYPE[a['RECORD_TYPE']], r=OPEN[a['RECORD_STATUS']], s=0, c=[round(g['y'], 5), round(g['x'], 5)], u=a['DASH_URL'], id=a['RECORD_ID']))
W('politics.json', dict(checked=D.date.today().isoformat(), **json.load(open(Path(__file__).parent / 'kingston_council.json')), dev=dev)); print(len(dev), 'planning files')
