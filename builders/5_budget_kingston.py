"""Where each $100 of City taxes goes. Writes public/budget.json.

python builders/5_budget_kingston.py public/budget.json [budget.txt]
Every number is the "2026 Proposed" net figure (paid from property tax, after fees and grants) in the City's 2026 budget book:
https://www.cityofkingston.ca/media/o0pauvqb/finance_budgets_proposed-2026-operating-and-capital-budgets.pdf
With budget.txt (pdftotext -layout budget.pdf budget.txt) it also checks that each number is really in the book.
The budget was deemed adopted on 21 January 2026. Council made two changes on 20 January: no cost-of-living raise for council
(no amount in the minutes), and $100,000 for arts grants from a reserve, which does not use property tax.
"""
import json, sys
TOTAL = 323_644_406      # total tax requirement
PW = 'Public Works, split by its own program table'
G = [
 ('Police and fire', 'shield', 'People who come when you call for help.', [('Kingston Police', 61_973_441), ('Fire and rescue', 32_913_606)], ''),
 ('Building and repairs', 'plan', 'Money set aside each year to fix and replace roads, bridges, buildings, buses and equipment, and to pay back loans.', [('Fund for big projects and repairs', 60_798_420)], 'The City adds 1% to property taxes each year for this fund.'),
 ('Roads and transit', 'road', 'Getting around the city in every season.', [('City buses', 19_599_365), ('Plowing, salting and winter work', 9_187_770), ('Road, bridge and sidewalk upkeep', 7_342_091 + 77_389 + 922_320 + 88_951), ('Kingston Access Bus', 4_580_882), ('Streetlights and traffic lights', 1_380_733 + 689_284), ('Public works staff and office', 1_075_008), ('School crossing guards', 800_990), ('Transportation office', 591_155), ('Engineering', 634_246), ('Red light cameras', -189_612)], 'Red light cameras bring in more than they cost, so they lower this total a little. Parking pays for itself.'),
 ('Parks, recreation and culture', 'tree', 'Places to play, swim, skate, read and see a show.', [('Library', 9_531_609), ('Parks and green space', 5_836_133 + 2_218_293), ('Recreation, pools, arenas and community centres', 9_012_239), ('Arts, events and the Grand Theatre', 3_186_506), ('Museums and heritage', 2_325_764), ('Sports fields', 1_328_538)], 'This is what is left after fees such as ice rentals and swimming lessons.'),
 ('Housing and social services', 'people', 'Help with housing, income, child care and long-term care.', [('Housing and shelters', 19_793_271), ('Rideaucrest long-term care home', 6_775_424), ('Social services and child care', 5_039_641), ('Community programs', 1_141_155)], 'The provincial and federal governments also pay for these. Only the City’s share is here.'),
 ('City hall', 'hall', 'The people and systems that keep the City running.', [('Computers and technology', 5_469_738), ('City buildings', 4_496_318), ('Human resources', 4_096_281), ('Tax relief, write-offs and brownfield help', TOTAL - 174_091_924 - 85_381_001 - 60_798_420 - 100_000), ('Communications and customer service', 3_116_467), ('Senior managers', 2_517_194), ('Finance', 2_187_549), ('City Clerk and elections', 2_185_025), ('Legal and insurance', 1_862_539), ('Mayor and council', 1_622_960), ('Strategy and partnerships', 802_967), ('Vehicle and asset planning', 215_170)], 'Council later cancelled its own cost-of-living raise for 2026. The City did not publish the amount, so “Mayor and council” is slightly high.'),
 ('Garbage', 'bin', '', [('Garbage, green bin, yard waste and hazardous waste', 8_936_143)], ''),
 ('Planning and business', 'plan', '', [('Conservation authority, for rivers and flood control', 2_106_605), ('Tourism', 1_675_000), ('Economic development', 1_654_717), ('By-law enforcement and licensing', 1_396_763), ('Planning', 1_385_761), ('Real estate, old landfills and environment', 882_990), ('Climate work', 836_297), ('Airport', 1_114_471 - 802_967)], ''),
 ('Health', 'heart', '', [('Public health unit', 3_858_746), ('Health care projects', 100_000)], '')]
s = sum(v for g in G for _, v in g[3]); assert abs(s - TOTAL) <= 5, (s, TOTAL, s - TOTAL)      # the City's own tables differ by a dollar or so from rounding
if len(sys.argv) > 2:
    import re; T = open(sys.argv[2]).read(); src = open(__file__).read().split('\nG = [', 1)[1].split('\n# Compare with', 1)[0]
    N = {n.replace('_', ',') for n in re.findall(r'\d+(?:_\d{3})+', src)}; miss = [n for n in N if n not in T]; assert not miss, miss; print(len(N), 'numbers found in the budget book')
# What the building and repairs fund and other money paid for in 2026: the capital budget, all sources, by department.
CAP_T = 135_810_768
CAP = [('Roads, bridges, traffic and transit', 41_634_813 + 9_866_426 + 2_975_000 + 1_145_000), ('Vehicles and equipment', 15_216_672), ('City buildings', 13_810_000), ('Technology', 11_048_528), ('Housing', 10_255_257), ('Land, business and environment', 8_070_000), ('Recreation, arts and museums', 7_622_349 + 195_000 + 110_000), ('Fire and police', 7_002_482 + 2_300_000), ('Parking', 3_029_596)]
CAP.append(('Everything else', CAP_T - sum(v for _, v in CAP))); assert 0 < CAP[-1][1] < 3_000_000
# Compare with other cities. Same year, same groups, dollars paid from property tax. Keep the notes: they say why two numbers differ.
V = {g[0]: sum(v for _, v in g[3]) for g in G}; CRCA = 2_106_605
K_REP = 'Kingston’s fund for big repairs is counted here, and it covers buildings and vehicles too. That makes Kingston’s number look bigger.'
N_BEL = ['Both include the river and flood control agency.', K_REP, 'Both include the library.', 'Kingston runs these itself. Belleville pays Hastings County to run them.', 'Kingston’s includes tax relief and write-offs.', '', 'Belleville’s includes storm drains. Kingston counts those with roads.', 'Belleville pays for paramedics here. Kingston homes pay for them through a separate County of Frontenac charge on the tax bill.']
N_PEC = ['The County pays the OPP for policing. Kingston has its own police.', K_REP, 'Both include the library.', 'Both include a long-term care home. The County’s includes loan payments for its new one.', 'The County counts insurance, property assessment and savings for buildings here.', 'The County’s includes community programs and communications.', '', 'The County pays for paramedics here. Kingston homes pay for them through a separate County of Frontenac charge on the tax bill.']
ROW = ['Police, fire and flood control', 'Roads, transit and repairs', 'Parks, recreation and culture', 'Housing and social services', 'City or County hall', 'Planning and business', 'Garbage and environment', 'Health']
KIN = [V['Police and fire'] + CRCA, V['Roads and transit'] + V['Building and repairs'], V['Parks, recreation and culture'], V['Housing and social services'], V['City hall'], V['Planning and business'] - CRCA, V['Garbage'], V['Health']]; assert abs(sum(KIN) - TOTAL) <= 5
# Belleville, thousands of dollars: the 2026 column in its 2027 working draft budget, 15 December 2026. Engineering is with roads.
BEL = [52_788, 32_602 + 505, 24_646, 14_822, 9_369, 4_836, 2_658, 7_093]; assert sum(BEL) == 149_319
# Prince Edward County, thousands of dollars: the 2026 budget on yourpec.ca (public/politics.json in the your-county project). By-law enforcement, 599, moved from police to planning to match.
PEC = [11_215 - 599, 18_956, 8_508, 6_606, 11_674, 3_130 + 599, 1_665, 4_571]; assert sum(PEC) == 66_325
sh = lambda L: [round(v / sum(L) * 100, 2) for v in L]
COMPARE = dict(rows=ROW, me=sh(KIN), cities=[dict(name='Belleville', site='https://yourbelleville.ca/politics/', v=sh(BEL), n=N_BEL),
    dict(name='Prince Edward County', site='https://yourpec.ca/politics/', v=sh(PEC), n=N_PEC, x='Grants and other income pay about $14 of the County’s $100. Property tax pays the rest.')])      # add the next city here
json.dump(dict(compare=COMPARE, cap=[[n, round(v / 1e6, 1)] for n, v in sorted(CAP, key=lambda x: -x[1])], year=2026, total=round(TOTAL / 1000), link='https://www.cityofkingston.ca/council-and-city-administration/budgets-and-finances/', spend=[[n, i, a, [[k, round(v / 1000, 1)] for k, v in sorted(P, key=lambda x: -x[1])], z] for n, i, a, P, z in G]), open(sys.argv[1], 'w'), ensure_ascii=False, separators=(',', ':'))
for n, _, _, P, _ in G: v = sum(x[1] for x in P); print(f'{n:32}{v:>14,}  ${v / TOTAL * 100:.2f}')
