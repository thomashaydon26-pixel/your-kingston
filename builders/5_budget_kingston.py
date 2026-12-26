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
    import re; T = open(sys.argv[2]).read(); src = open(__file__).read().split('\nG = [', 1)[1].split('\ns = sum', 1)[0]
    N = {n.replace('_', ',') for n in re.findall(r'\d+(?:_\d{3})+', src)}; miss = [n for n in N if n not in T]; assert not miss, miss; print(len(N), 'numbers found in the budget book')
json.dump(dict(year=2026, total=round(TOTAL / 1000), link='https://www.cityofkingston.ca/council-and-city-administration/budgets-and-finances/', spend=[[n, i, a, [[k, round(v / 1000, 1)] for k, v in sorted(P, key=lambda x: -x[1])], z] for n, i, a, P, z in G]), open(sys.argv[1], 'w'), ensure_ascii=False, separators=(',', ':'))
for n, _, _, P, _ in G: v = sum(x[1] for x in P); print(f'{n:32}{v:>14,}  ${v / TOTAL * 100:.2f}')
