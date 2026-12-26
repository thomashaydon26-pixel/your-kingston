"""Builds public/places.json: washrooms, food places, red light cameras and community safety zones, from the City's public map layers.
Usage: python builders/3_places_kingston.py public        (reads addr.json there to place corrected addresses)

food:  [lat, lon, name, address, kind, website, when]   kinds: meal, grocery, market, store, garden
wash:  [lat, lon, name, address, 1 = inside a public building / 0 = in a park, 2 = other, note]
cams:  [lat, lon, street, crossing]      zones: [school, [line, line...]] with lat, lon x 100,000
Fixes below were checked by hand on the date shown. The City's food map still has some old addresses.
"""
import collections as C, json, re, sys, urllib.parse, urllib.request
from pathlib import Path
O = Path(sys.argv[1]); H = 'https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/'
def L(p):
    u = H + p + '/query?' + urllib.parse.urlencode(dict(where='1=1', outFields='*', outSR=4326, f='geojson'))
    d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'YourKingston/1.0 (community site; yourcommunitydashboard@gmail.com)'}), timeout=60))
    return [f for f in d['features'] if f['geometry']]
A = json.load(open(O / 'addr.json'))['a']; low = {k.lower(): k for k in A}
def at(n, s):
    r = A[low[s.lower()]]; a = y = x = 0
    for i in range(0, len(r), 4):
        a += r[i]; y += r[i + 1]; x += r[i + 2]
        if a == n: return [y, x]
    raise KeyError((n, s))
P = lambda f: [round(f['geometry']['coordinates'][1] * 1e5), round(f['geometry']['coordinates'][0] * 1e5)]
T = lambda s: re.sub(r"\s+", ' ', (s or '').strip())

KIND = [('meal', r'Meal Provider'), ('grocery', r'Food\s+Programs'), ('market', r'Pop-Ups|Farmers Market|Farm Stand'), ('store', r'Low-cost Grocery'), ('garden', r'Garden|Orchard|Food Forest')]
SKIP = r'Food Sharing Project|Food for You|Heart to Home|VON Kingston|Wolfe Island|Amherstview'      # for schools, classes and delivery services, or outside the city
# checked 26 Dec 2026 against the City's Food Supports page, the shelter and drop-in list (Oct 2026) or the group's own site
FIX = {'KCHC - Good Food Box Kingston': (None, None, 'Low cost. Order ahead at 613-542-2949.'), 'KCHC - Seniors Food Box': (None, None, 'For seniors. Call 613-542-2949.'),
       'Salvation Army Community Choice Pantry': (None, None, 'Call 613-548-4411 first.'), 'The Salvation Army Patrick St': (None, None, 'Call 613-548-4411 first.'), 'Bread for Life Club at Salvation Army': (None, None, 'January to November. Call 613-541-3947.'),
       'St. Lawrence College Student Association - Food Pantry': (None, None, 'For St. Lawrence College students.'), "Chalmers United Church": (None, None, 'Call 613-546-9305 first.'),
       'Partners In Mission Food Bank': ('4 Harvey St', (4, 'Harvey St'), 'Monday to Friday, 8:30 am to noon and 1 to 4:30 pm. Call 613-544-4100 to book.'),
       'St. Vincent de Paul Society': ('595 Bagot St', (595, 'Bagot St'), 'Monday to Friday, 9 am to 1 pm.'),
       "Martha's Table": (None, None, 'Monday to Friday, 9 to 11 am, noon to 2 pm and 3 to 5 pm. Takeout noon to 2 pm.'),
       'Lunch by George': ('Wellington St near Johnson St', None, 'Monday to Friday. Breakfast 9 to 10:30 am, lunch noon to 1 pm.'),
       "St Paul's Anglican Church - Queen's Good Times Diner": (None, None, 'Sunday, 5:30 to 6 pm, at Chalmers United Church.'),
       'Rideau Heights Community Centre': (None, None, 'Wednesday, 2 to 5 pm.'), 'YMCA Wright Crescent': (None, None, 'Friday, 9:30 am to 12:30 pm.'), 'Artillery Park Aquatic Centre': (None, None, 'Saturday, 11:30 am to 2:30 pm.')}
food = []; used = set(); left = C.Counter()
for f in L('Community_Food_Resources/FeatureServer/0'):
    a = f['properties']; n = T(a['USER_Community_Food_Resource_Na']); t = a['USER_Type']; k = next((k for k, r in KIND if re.search(r, t)), None)
    p = P(f)
    if not k or re.search(SKIP, n) or not (4419500 < p[0] < 4452000 and -7690000 < p[1] < -7620000) or T(a['USER_Region']) not in ('Kingston', 'Glenburnie', 'Battersea'): left[t] += 1; continue
    pop = 'Pop Up' in n or 'pop Up' in n; m = re.sub(r'.*Stand - ', '', n) if pop else n; ad, q, w = FIX.get(m, (None, None, '')); used |= {m} & set(FIX)
    if q: p = at(*q)
    u = T(a['USER_More_information']); u = u if re.match(r'https?://', u) else 'https://' + u
    if k == 'garden' and T(a['USER_Affordability']).lower() == 'cost': continue
    food.append(p + [('Fresh Food Market, ' + re.sub(r'BGC Southeast', 'BGC South East', m)) if pop else re.sub('Center', 'Centre', m).replace(' (Community Pantry Pilot)', ' community pantry').replace('KCHC - ', '').replace('Queens University/Mackintosh Corry Hall', 'Queen’s University, Mackintosh-Corry Hall'), ad or re.sub(r'\.$', '', T(a['USER_Address'])).replace('Maccauley', 'MacCauley').replace('Cresent', 'Cres').replace('Crescent', 'Cres'), k, u, w or {'market': 'Days vary. Check before you go.' if pop else 'Seasonal. Check before you go.', 'store': '', 'garden': ''}.get(k, 'Check hours before you go.')])
assert used == set(FIX), set(FIX) - used
food.append(at(260, 'Brock St') + ["St. Mary's Drop-In Centre", '260 Brock St', 'meal', 'https://www.cityofkingston.ca/community-supports/community-supports-and-well-being/food-supports/', 'Adults. Monday to Friday, 1 to 4 pm.'])

IN = r'RIDEAU HEIGHTS|MEMORIAL CENTRE|SLUSH PUPPIE|CENTRE 70|INVISTA CENTRE|CATARAQUI COMMUNITY|East Community|CITY HALL|LIBRARY|VISITOR INFO'
NAME = {'CITY HALL (MARKET WING WASHROOMS)': 'City Hall, Market Wing', 'FRONTENAC COUNY COURT HOUSE': 'Frontenac County Court House', 'CITY PARK - RECREATION FIELD HOUSE': 'City Park field house', 'LA SALLE PARK': 'LaSalle Park', 'KINGSTON FRONTENAC LIBRARY - CENTRAL BRANCH': 'Central Library', 'KINGSTON FRONTENAC LIBRARY - CALVIN PARK BRANCH': 'Calvin Park Library', 'KINGSTON FRONTENAC LIBRARY - PITTSBURGH BRANCH': 'Pittsburgh Library', 'RICHARDSON BEACH BATH HOUSE': 'Richardson Beach', 'MCBURNEY PARK': 'McBurney Park', 'INVISTA CENTRE': 'INVISTA Centre', 'INVISTA SPORTS FIELD HOUSE': 'INVISTA sports fields', 'J. MACHEN SPORTS FIELDS': 'J. Machen sports fields', 'LAKE ONTARIO PARK PAVILLION': 'Lake Ontario Park'}
wash = {}
for f in L('Public_Washrooms1/FeatureServer/1'):
    a = f['properties']; r = re.sub(r'\s*WASHROOM$', '', T(a['POI_NAME']), flags=re.I); n = NAME.get(r) or re.sub(r"\bJohn Brewer\b", 'John Brewer', r.title()); ad = T(a['ADDRESS']).title().replace("'S", "'s").replace('Maccauley', 'MacCauley').replace('Mcewen', 'McEwen')
    p = P(f); ins = int(bool(re.search(IN, r, re.I)) and 'FIELD HOUSE' not in r); note = ''
    ad = {'2991 2 Hwy': '2991 Hwy 2', '2993 2 Hwy': '2991 Hwy 2', '1 King St': '1 King St W', '920 King St': '920 King St W', '914 Hwy 15': '80 Gore Rd'}.get(ad, ad)
    if n == 'Pittsburgh Library': p = at(80, 'Gore Rd')
    if n == 'City Hall, Market Wing': note = 'Every day, 8 am to 10 pm.'
    if n == 'Visitor Information Centre': continue          # the City Hall Market Wing entry has known hours and is beside it
    if not ins and not re.search(r'Park|Beach|fields', n): ins = 2          # not clearly in a park or in a public building
    wash.setdefault(n, p + [n, ad, ins, note])
cams = [P(f) + [T(f['properties']['ROADWAY']).rstrip('.').title(), T(f['properties']['INTERSECTION'])] for f in L('Red_Light_Camera_(Hosted)/FeatureServer/0')]
CAM = {'Concession Street / Stephen Street': 'Division St at Concession St', 'Barrie Street / Johnson Street': 'Johnson St at Barrie St', 'Bayridge Drive / Princess Street': 'Princess St at Bayridge Dr', 'Unity Road / Perth Road': 'Perth Rd at Unity Rd', 'Princess Mary Avenue / Craftsman Boulevard': 'County Rd 2 at Princess Mary Ave', 'John Counter Blvd / Sir John A. MacDonald Blvd': 'Sir John A. Macdonald Blvd at John Counter Blvd', 'Centennial Drive / Princess Street': 'Princess St at Centennial Dr'}
cams = sorted([c[:2] + [CAM[c[3]]] for c in cams], key=lambda c: c[2])
Z = C.defaultdict(list)
for f in L('Community_Safety_Zones_view2/FeatureServer/1'):
    g = f['geometry']; n = re.sub(r'\bPS\b', 'Public School', T(f['properties']['Name'])); n = re.sub(r'\bCES\b|\bCS\b', 'Catholic School', n); n = re.sub(r'\bSS\b|\bHS\b', 'Secondary School', n); n = {'Ridea St': 'Rideau St', 'Sydenham Road': 'Sydenham Rd', 'St Francis of Assissi': 'St Francis of Assisi', 'John Graves Simcoe + St Francis of Assissi': 'John Graves Simcoe and St Francis of Assisi', 'Kingston East + St Martha': 'Kingston East and St Martha', 'Johnson Street (Roden Street to Hargreaves Way)': 'Johnson St'}.get(n, n)
    for q in ([g['coordinates']] if g['type'] == 'LineString' else g['coordinates']):
        o = []
        for x, y in q:
            v = [round(y * 1e5), round(x * 1e5)]
            if o[-2:] != v: o += v
        if len(o) > 2: Z[n].append(o)
D = dict(checked='2026-12-26', food=sorted(food, key=lambda x: x[2]), wash=sorted(wash.values(), key=lambda x: x[2]), cams=cams, zones=[[n, v] for n, v in sorted(Z.items())])
(O / 'places.json').write_text(json.dumps(D, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print({k: len(v) for k, v in D.items() if k != 'checked'}, C.Counter(x[4] for x in food), 'left out', dict(left)); print('zones:', [z[0] for z in D['zones']])
for w in D['wash']: print(w[2:], end=' ')
