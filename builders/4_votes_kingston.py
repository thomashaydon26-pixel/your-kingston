"""How council voted. Nothing reaches the site until a person has checked it.

1. python builders/4_votes_kingston.py sheet council-votes-to-check.xlsx      reads the City's voting table and writes a sheet to check
2. A person fills in the "Checked?" column: yes or no. They can also reword the title.
3. python builders/4_votes_kingston.py apply council-votes-to-check.xlsx public/votes.json      publishes only the rows marked yes

Always compare each vote with the minutes. On 26 Dec 2026, 11 of 55 rows in the City's table were wrong or not the real decision,
and 4 split votes were listed as unanimous.
Keep the unchecked sheet out of this repository, because the repository is public. Needs: pip install openpyxl
"""
import collections as C, datetime as D, json, re, sys, urllib.parse, urllib.request
import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
H = 'https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/Council%20Voting%20Records/FeatureServer/0/query?'
FORMER = {'Paterson': 'Bryan Paterson, former mayor', 'Oosterhof': 'Gary Oosterhof', 'Ridge': 'Gregory Ridge'}
COLS = ['Checked? (yes / no)', 'Date', 'Title on the site', 'Result', 'Voted yes', 'Voted no', 'Absent', 'Look closely', 'The City’s exact words']
VOTE = {'yea': 'f', 'yay': 'f', 'nay': 'a', 'absent': 'b'}
last = lambda s: s.split()[-1]
TOPICS = [('Environment', r'bill 140'), ('Heritage', r'heritage|tragically'), ('Taxis & roads', r'taxi|highway 15|roundabout|speed rail|safety zones'), ('Housing & shelter', r'housing|shelter|palmerston|900 division|temperature|consumption|924 sydenham|homeless'),
          ('Land & building', r'zoning|official plan|gore road|brownfield|better homes'), ('Environment', r'tree|woodland|emissions|air conditioner|heat response|bill 140|enbridge'),
          ('Recreation & fees', r'cricket|swimming|non-resident|resident user|stadium|recreation'), ('Water & wastewater', r'wastewater')]
topic = lambda h: next((t for t, p in TOPICS if re.search(p, h, re.I)), 'How the City runs')      # the first that fits. A filter only, so keep the names plain
def pull():
    out = []
    while True:
        q = dict(where='1=1', outFields='*', returnGeometry='false', orderByFields='OBJECTID', resultOffset=len(out), resultRecordCount=2000, f='json')
        d = json.load(urllib.request.urlopen(urllib.request.Request(H + urllib.parse.urlencode(q), headers={'User-Agent': 'YourKingston/1.0 (yourcommunitydashboard@gmail.com)'}), timeout=60))['features']
        out += [x['attributes'] for x in d]
        if len(d) < 1000: return out
def title(s):
    s = re.sub(r'^(Report|New Motions?|Deferred Motion|Miscellaneous Business)\s*(Numb?n?er|Numner)?\s*\d*\s*[:.]?\s*', '', s, flags=re.I)
    s = re.sub(r'^Rece\w+ f(rom|orm) .*?:\s*', '', s); s = re.sub(r'^(Report Number \d+:?\s*)', '', s)
    s = re.sub(r',? as amended.*$', '', s, flags=re.I).replace('Kingstion', 'Kingston').replace('Deisgnation', 'Designation').replace('Roundabaout', 'Roundabout').replace('By-Law', 'By-law')
    return re.sub(r'\s*-\s*Resolution Number.*', '', re.sub(r'\s+', ' ', s)).strip(' -:')
def sheet(path, since='2025-01-01'):
    G = C.defaultdict(list)
    for r in pull():
        if r['Vote_Date'] and r['Council_Member'] and r['Agenda_Description']: G[(D.datetime.fromtimestamp(r['Vote_Date'] / 1000, D.UTC).date().isoformat(), re.sub(r'\s+', ' ', r['Agenda_Description']).strip())].append(r)
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'Votes to check'; ws.append(COLS); n = skip = 0
    for (d, t), R in sorted(G.items(), reverse=True):
        v = {'f': [], 'a': [], 'b': []}; odd = []
        for r in R:
            k = VOTE.get((r['Vote'] or '').strip().lower())
            if k: v[k].append(last(r['Council_Member']))
            else: odd.append('a vote is blank')
        if d < since or not v['f'] or not v['a']: continue
        names = [x for k in v.values() for x in k]; h = title(t); dec = {(r['Decision'] or '').strip() for r in R}; passed = any('Carried' in x for x in dec)
        if re.match(r'(Clauses?\b|Committee$|Received|$)', h) or len(h) < 9: skip += 1; continue        # the City's words do not say what the vote was about
        if len(set(names)) != 13 or len(names) != 13: odd.append(f'{len(names)} names listed, there should be 13')
        if len(dec) > 1: odd.append('two different results listed')
        if (len(v['f']) > len(v['a'])) != passed: odd.append('the result does not match the count')
        ws.append(['', d, h, ('Passed' if passed else 'Failed') + f" {len(v['f'])} to {len(v['a'])}", *(', '.join(sorted(v[k])) for k in 'fab'), '; '.join(dict.fromkeys(odd)), t]); n += 1
    for c, w in zip('ABCDEFGHI', (12, 12, 48, 15, 40, 30, 20, 26, 70)): ws.column_dimensions[c].width = w
    for c in ws[1]: c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='1D4E7A')
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(wrap_text=True, vertical='top')
        row[0].fill = PatternFill('solid', fgColor='FFF6DC')
        if row[7].value: row[7].fill = PatternFill('solid', fgColor='F2BDA9')
    dv = DataValidation(type='list', formula1='"yes,no"', allow_blank=True); ws.add_data_validation(dv); dv.add(f'A2:A{ws.max_row}'); ws.freeze_panes = 'D2'; ws.auto_filter.ref = ws.dimensions
    h = wb.create_sheet('How to check')
    for x in ('1. Open the meeting at https://www.cityofkingston.ca/Council-Meetings and find the item.', '2. Compare the names and the count with the minutes.', '3. Is the title fair and plain? Change it in the sheet if not. Keep it neutral.', '4. Put yes in the first column if it is all correct. Put no, or leave it blank, if it is not.', 'Rows in red under “Look closely” have a problem in the City’s own table. Do not say yes until the minutes settle it.', 'Only rows marked yes go on the site.'): h.append([x])
    h.column_dimensions['A'].width = 110; wb.save(path); print(n, 'votes to check,', skip, 'left out because the City’s words do not say what they were about')
def apply(src, out):
    ws = openpyxl.load_workbook(src)['Votes to check']; V = []
    for r in ws.iter_rows(min_row=2, values_only=True):
        if str(r[0] or '').strip().lower() != 'yes': continue
        f, a, b = ([x.strip() for x in (r[i] or '').split(',') if x.strip()] for i in (4, 5, 6)); assert len(set(f + a + b)) == 13, ('13 names are needed', r[1], r[2])
        p = str(r[3]).startswith('Passed'); assert (len(f) > len(a)) == p, ('the result does not match the count', r[1], r[2])
        V.append(dict(d=str(r[1])[:10], h=r[2].strip(), t=topic(r[2]), p=int(p), f=f, a=a, b=b, c=r[8]))
    V.sort(key=lambda v: v['d'], reverse=True)
    used = {x for v in V for k in 'fab' for x in v[k]}
    json.dump(dict(votes=V, former=[[k, n] for k, n in FORMER.items() if k in used]), open(out, 'w'), ensure_ascii=False, separators=(',', ':')); print(len(V), 'checked votes published')
if __name__ == '__main__': sheet(sys.argv[2]) if sys.argv[1] == 'sheet' else apply(sys.argv[2], sys.argv[3])
