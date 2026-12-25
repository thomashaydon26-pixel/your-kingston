"""Turns Kingston Transit's public timetable (GTFS) into one small file for the site.
If anything looks wrong it stops, and the site keeps the last good file.
Usage: update_bus.py timetable-folder days.json out.json"""
import csv, json, re, sys, collections as C
G, days, out = sys.argv[1:4]
R = lambda n: list(csv.DictReader(open(f'{G}/{n}.txt', encoding='utf-8-sig')))
sec = lambda x: sum(int(a) * b for a, b in zip(x.split(':'), (3600, 60, 1)))
T = {t['trip_id']: t for t in R('trips') if t['trip_headsign'] != 'Not In Service'}; by = C.defaultdict(list); H = C.defaultdict(list); on = C.defaultdict(set)
# one trip_id can be listed under several service days, so days are kept per trip, not per row
svc_of = C.defaultdict(set)
for t in R('trips'):
    if t['trip_id'] in T: svc_of[t['trip_id']].add(t['service_id'])
for s in R('stop_times'):
    if s['trip_id'] in T: by[s['trip_id']].append(s)
for h in R('shapes'): H[h['shape_id']].append((int(h['shape_pt_sequence']), float(h['shape_pt_lat']), float(h['shape_pt_lon']), float(h['shape_dist_traveled'])))
for c in R('calendar_dates'):
    assert c['exception_type'] == '1'; on[c['date']].add(c['service_id'])
def thin(P, e=5):            # drop points that sit within 5 m of a straight line
    if len(P) < 3: return P
    a, b = P[0], P[-1]; X = lambda p: ((p[1] - a[1]) * 110574, (p[2] - a[2]) * 79730); bx, by_ = X(b); n = (bx * bx + by_ * by_) or 1; m, k = 0, 0
    for i, p in enumerate(P[1:-1], 1):
        x, y = X(p); t = max(0, min(1, (x * bx + y * by_) / n)); d = ((x - t * bx) ** 2 + (y - t * by_) ** 2) ** .5
        if d > m: m, k = d, i
    return [a, b] if m < e else thin(P[:k + 1], e)[:-1] + thin(P[k:], e)
P = R('stops'); used = {s['stop_id'] for L in by.values() for s in L}; P = [p for p in P if p['stop_id'] in used]
SI = {p['stop_id']: i for i, p in enumerate(P)}; stops = [[round(float(p['stop_lat']) * 1e5), round(float(p['stop_lon']) * 1e5), p['stop_name'].replace(' / ', ' at ')] for p in P]
num = lambda r: (r['route_short_name'][0] == 'N', int(re.sub(r'\D', '', r['route_short_name'])), r['route_short_name'])
RT = [[r['route_short_name'], '#' + r['route_color'], r['route_long_name']] for r in sorted(R('routes'), key=num)]; ri = {r[0]: i for i, r in enumerate(RT)}; rid = {r['route_id']: r['route_short_name'] for r in R('routes')}
sid, shapes, pid, pats, trips = {}, [], {}, [], C.defaultdict(set); svc = C.defaultdict(set)
for d in on:
    for s in on[d]: svc[s].add(d)
to_ = lambda h: re.sub(r'^([AB] - )?(Express - )?', '', h).replace('Saint Lawrence', 'St. Lawrence').strip()
for t, L in by.items():
    x = T[t]; L.sort(key=lambda s: int(s['stop_sequence'])); h = x['shape_id']
    if len(L) < 2: continue
    if h not in sid: sid[h] = len(shapes); shapes.append([[round(a * 1e5), round(b * 1e5), round(c)] for _, a, b, c in thin(sorted(H[h]))])
    t0 = sec(L[0]['departure_time']); r = rid[x['route_id']]
    k = (ri[r], r, to_(x['trip_headsign']), sid[h], tuple((SI[s['stop_id']], (sec(s['arrival_time'] or s['departure_time']) - t0) // 60, round(float(s['shape_dist_traveled'] or 0))) for s in L))
    if k not in pid: pid[k] = len(pats); pats.append([k[0], k[1], k[2], k[3], [v for s in k[4] for v in s]])
    for q in svc_of[t]: trips[(pid[k], t0 // 60)] |= svc[q]
D = C.defaultdict(list)      # the same sets of trips repeat, so keep each kind of day once
for k, v in trips.items():
    for d in v: D[d].append(k)
kinds, day = {}, {}; iso = lambda x: f'{x[:4]}-{x[4:6]}-{x[6:8]}'
for d in sorted(on):
    if D[d]: day[iso(d)] = kinds.setdefault(tuple(sorted(D[d])), len(kinds))
K = [[v for t in k for v in t] for k in kinds]; fi = R('feed_info')[0]; made = iso(re.search(r'20\d{6}', fi['feed_version'])[0])
off = [d for d, v in json.load(open(days))['svc'].items() if any('No city buses' in x for x in v)]
assert len(RT) >= 20 and len(pats) >= 50 and 500 < len(stops) < 1500 and len(day) >= 14 and all(len(k) >= 400 for k in K), 'the timetable looks incomplete'
assert not [d for d in off if d in day], 'the timetable lists buses on a day the City says has none'
json.dump(dict(made=made, end=max(day), routes=RT, stops=stops, shapes=shapes, pats=pats, ids=SI, kinds=K, day=day, cut={}, off=off), open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
print('routes', len(RT), 'stops', len(stops), 'patterns', len(pats), 'kinds of day', len(K), [len(k) // 2 for k in K], 'off', off, 'made', made, 'to', max(day))
