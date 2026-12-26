"""Builds public/help.json, the Community Support list. Every line was read on the service's own page or the City's list on the date in CHECKED.
Usage: python builders/help_kingston.py public/help.json"""
import json, sys
CHECKED = '2026-12-26'; C = 'https://www.cityofkingston.ca/'; LIST = ['City list, October 2026', C + 'media/hova3hab/housing-rackcard-shelters.pdf']
FOOD = ['City food supports', C + 'community-supports/community-supports-and-well-being/food-supports/']
def s(n, d, f, call=(), web=(), start=0):
    r = dict(n=n, d=d, f=f, call=[[('Call ' + p.split(',')[0]) if l is None else l, p.replace('-', '')] for l, p in call], web=[list(w) for w in web])
    if start: r['start'] = start
    return r
c = lambda p, l=None: (l, p)
T = [
 dict(id='doctor', i='doc', t='I need a doctor', h='Finding a Doctor', s=[
  s('Health811', 'Talk to a nurse about what is wrong and where to go.', ['Open 24 hours', 'Free'], [c('811')], [['Chat online', 'https://health811.ontario.ca/']], 1),
  s('Health Care Connect', 'Get on the list for a family doctor or nurse practitioner. Have your health card ready.', ['By phone, 24 hours', 'Free'], [c('811')], [['Register online', 'https://www.ontario.ca/page/find-family-doctor-or-nurse-practitioner']]),
  s('Urgent Care Centre, Hotel Dieu', 'For problems that can’t wait but are not life-threatening.', ['Every day from 8 am. Closing time changes, so call first', '166 Brock St'], [c('613-546-1240')], [['Community guide, July 2026', 'https://kchc.ca/wp-content/uploads/2026/07/KCHC-Resource-Guide-Where-Can-I-Go-for-Support-FINAL.pdf']]),
  s('Children’s Outpatient Clinic', 'Urgent care for children and teenagers.', ['Mon to Fri, 9 am – 4 pm', '166 Brock St, Hotel Dieu'], [c('613-544-3400')], [['Community guide, July 2026', 'https://kchc.ca/wp-content/uploads/2026/07/KCHC-Resource-Guide-Where-Can-I-Go-for-Support-FINAL.pdf']]),
  s('Street Health Centre', 'Health care and substance use programs for people who are homeless.', ['Mon to Fri, 9 am – 4 pm. Closed noon – 1 pm', 'Sat and Sun, 9 am – noon', '115 Barrack St'], [c('613-549-1440')], [LIST])]),
 dict(id='food', i='food', t='I need food', h='Food and Meals', map='food', s=[
  s('Partners in Mission Food Bank', 'Free groceries that you choose. Call to book. You do not need a referral.', ['Mon to Fri, 8:30 am – noon and 1 – 4:30 pm', '4 Harvey St'], [c('613-544-4100')], [['Website', 'https://www.kingstonfoodbank.ca/']], 'For groceries'),
  s('Martha’s Table', 'Hot meals.', ['Mon to Fri, 9 – 11 am, noon – 2 pm, 3 – 5 pm', 'Takeout, noon – 2 pm', '629 Princess St'], [c('613-546-0320')], [LIST], 'For a meal today')]),
 dict(id='wash', i='wash', t='I need a washroom', h='Public Washrooms', map='wash', s=[]),
 dict(id='money', i='money', t='I need help with money', h='Money and Bills', s=[
  s('Ontario Works and social services', 'Help with basic costs if you have little or no income.', ['362 Montreal St'], [c('613-546-2695')], [['How to apply', 'https://www.cityofkingston.ca/community-supports/ontario-works-financial-assistance/']], 1),
  s('Homelessness Prevention Fund', 'Grants to help you keep your home, for rent or utility bills you can’t pay. If you get OW or ODSP, call your worker instead.', ['Through the Salvation Army', 'Mon to Fri, 9 am – 4 pm', '342 Patrick St'], [c('613-548-4411')], [['Who can apply', C + 'community-supports/housing-and-homelessness/homelessness-prevention-fund/']]),
  s('Home Base Housing', 'Help to stay in your home or find a new one.', [], [c('613-542-6672')], [LIST]),
  s('Kingston Community Legal Clinic', 'Free legal help for people with low incomes, such as eviction and benefits.', ['Mon to Thu, 8:30 am – 4:30 pm', 'Fri, 1 – 4:30 pm', '345 Bagot St'], [c('613-541-0777')], [['Legal Aid Ontario page', 'https://www.legalaid.on.ca/legal-clinics/kingston-community-legal-clinic']])]),
 dict(id='stay', i='bed', t='I need a place to stay', h='A Place to Stay', s=[
  s('In From the Cold', 'Shelter for adults. Pets are welcome.', ['Open 24 hours', '540 Montreal St'], [c('613-542-6672,2', 'Call 613-542-6672, ext. 2')], [LIST], 1),
  s('Kingston Youth Shelter', 'For ages 16 to 24.', ['Open 24 hours', '365 Nelson St'], [c('613-549-4236')], [LIST]),
  s('Lily’s Place', 'For families with children.', ['Open 24 hours', '333 Kingscourt Ave'], [c('613-542-6672,3', 'Call 613-542-6672, ext. 3')], [LIST]),
  s('Doors of Compassion', 'Shelter for adults. Pets are welcome.', ['Open 24 hours', '928 Sydenham Rd'], [c('613-483-6771')], [LIST]),
  s('Dawn House', 'Shelter for women.', [], [c('613-766-6222')], [LIST]),
  s('HART Connect', 'A place to rest overnight, for adults, couples and pets. Support during the day.', ['Overnight, 6:30 pm – 8:30 am', 'Daytime, 8:30 am – 6:30 pm', '661 Montreal St'], [c('613-329-6417')], [LIST]),
  s('Street outreach', 'If you are outside, or worried about someone who is.', ['Mon to Fri, 8:30 am – 10 pm', 'Sat and Sun, 8:30 am – 6 pm'], [c('613-542-6672,130', 'Call 613-542-6672, ext. 130')], [LIST])]),
 dict(id='talk', i='talk', t='I need someone to talk to', h='Someone to Talk To', s=[
  s('24-Hour Crisis Line', 'Addiction and Mental Health Services. For any crisis, yours or someone else’s.', ['Open 24 hours', 'Free'], [c('613-544-4229')], [['Website', 'https://amhs-kfla.ca/']], 1),
  s('TALK Distress Line', 'Volunteers who listen. You don’t have to give your name.', ['Every night, 6 pm – 2 am'], [c('613-544-1771')], [['Website', 'https://www.telephoneaidlinekingston.com/']]),
  s('Walk-in crisis support', 'Talk to someone in person. You do not need to book.', ['Mon to Fri, 8:30 am – 3:30 pm', '552 Princess St'], [c('613-544-4229')], [['Hospital guide', 'https://kingstonhsc.ca/report/right-place-right-care']]),
  s('Kids Help Phone', 'For anyone young. Call, or text CONNECT to 686868.', ['Open 24 hours', 'Free'], [c('1-800-668-6868')], [['Website', 'https://kidshelpphone.ca/']])]),
 dict(id='safe', i='safe', t='I don’t feel safe at home', h='Safety at Home', s=[
  s('Kingston Interval House', 'Shelter and support for women, children and youth leaving abuse. You can also text 343-309-5999.', ['Open 24 hours', 'Free'], [c('613-546-1777')], [['Website', 'https://www.kingstonintervalhouse.com/']], 1),
  s('Sexual Assault Centre Kingston', 'For anyone, about something recent or long ago.', ['Phone line open 24 hours', 'Free'], [c('1-877-544-6424')], [['Website', 'https://www.sackingston.com/crisis-support']]),
  s('Assaulted Women’s Helpline', 'Talk to a counsellor anywhere in Ontario.', ['Open 24 hours', 'Free'], [c('1-866-863-0511')], [['Website', 'https://www.awhl.org/']])]),
 dict(id='street', i='cone', t='Something is broken on my street', h='Street and City Problems', s=[
  s('City of Kingston', 'Potholes, streetlights, garbage, noise and by-law complaints.', [], [c('613-546-0000')], [['Contact form', C + 'council-and-city-administration/contact-us/']], 1),
  s('Utilities Kingston emergency line', 'No power, a gas smell or a water main break. If you smell gas, leave first, then call.', ['Open 24 hours'], [c('613-546-1181')], [['See outages', 'https://utilitieskingston.com/outages']]),
  s('Hydro One', 'No power in most of the west, east and rural north.', ['Open 24 hours'], [c('1-800-434-1235')], [['See outages', 'https://www.hydroone.com/outages']]),
  s('Found a needle?', 'Don’t touch it. Public Health will tell you what to do.', [], [c('613-548-5860')], [['City list of who to call', C + 'media/s41nqzbm/housing-rackcard-whotocall.pdf']])]),
 dict(id='family', i='fam', t='Help for a parent or child', h='Seniors and Children', s=[
  s('EarlyON centres', 'Free play and learning for children up to age 6 and their families.', ['Free'], [c('613-542-2949')], [['Places and calendars', C + 'community-supports/childcare-and-early-year-services/earlyon-centres/']]),
  s('Help paying for child care', 'For families who work or study. The amount depends on your income.', [], [c('613-546-2695,4825', 'Call 613-546-2695, ext. 4825')], [['How it works', C + 'community-supports/childcare-and-early-year-services/subsidized-childcare/']]),
  s('Seniors Association Kingston Region', 'Activities, meals and help for older adults.', ['Mon to Fri, 8:30 am – 4:30 pm', '56 Francis St'], [c('613-548-7810')], [['Website', 'https://www.seniorskingston.ca/']]),
  s('Maltby Centre', 'Mental health and autism services for children and youth.', [], [c('613-546-8535')], [['Website', 'https://maltbycentre.ca/']])])]
json.dump(dict(checked=CHECKED, t=T), open(sys.argv[1], 'w'), ensure_ascii=False, separators=(',', ':')); print(sum(len(t['s']) for t in T), 'services')
