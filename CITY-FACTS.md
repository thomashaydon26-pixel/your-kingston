# City facts worksheet: Kingston, Ontario

Everything here was checked on **25 Dec 2026** unless a row says otherwise. Nothing is online. No repository, domain or account has been made.

"Opened" means I read the live data itself. "Read" means I read the page. "Not checked" means it still needs a look before it is used.

## The basics

| Fact | Answer | Link | Checked |
| --- | --- | --- | --- |
| City, province or state, country | Kingston, Ontario, Canada | | 25 Dec 2026 |
| Population | 132,485 (2021 Census, city only) | [City census layer](https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/2021CensusPopulationDwelling/FeatureServer) (opened, summed) | 25 Dec 2026 |
| Time zone | America/Toronto, same as Belleville. No code change | [Kingston Transit timetable file](https://api.cityofkingston.ca/gtfs/gtfs.zip) (opened) | 25 Dec 2026 |
| Nearby towns to include | None. City of Kingston only (owner's choice). Two edges to remember: Kingston Transit also runs to Amherstview, and the rural north has recycling collected by South Frontenac | [Waste Collection Area](https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/Waste_Collection_Area/FeatureServer) (opened) | 25 Dec 2026 |
| Site name and domain | Your Kingston, yourkingston.ca (owner's choice). **Whether the domain is free was not checked** | | |
| Public contact email | yourcommunitydashboard@gmail.com (owner's choice, shared with Belleville) | | |
| City Hall phone, and after-hours phone | 613-546-0000. After-hours City line: none found. Utilities Kingston 24-hour line: 613-546-1181 | [City council page](https://www.cityofkingston.ca/city-hall/mayor-and-council/district4), [Utilities Kingston](https://utilitieskingston.com/News/Article/Nov-2-update-on-power-restoration) | 25 Dec 2026 |
| Colours and logo idea | Same layout as Belleville. My suggestion, not yet agreed: limestone grey with lake blue, and a "K" where Belleville has its "B". New artwork, nothing reused | | |

## Data sources

Can use: **yes**, **ask first**, or **no** (blocked or not allowed).

The City's [Open Data Licence](https://cityofkingston.ca/media/wtpgpkb0/gis_license_opendata.pdf) allows any use, including changing and publishing, with the line "Contains information licensed under the Open Data Licence – City of Kingston." It does not cover personal information or the City's logos, and the site must not look official or endorsed.

I matched 300 of the 305 entries in the [Open Data Kingston](https://opendatakingston.cityofkingston.ca/) catalogue. Rows marked **ask first (not seen in catalogue)** are public on the City's map server and power the City's own public apps, but I did not see them listed as open data. One short email to the City settles all of them at once.

| Source | Address | Format | Updates how often | Can use | Notes |
| --- | --- | --- | --- | --- | --- |
| Address points | [Civic Address Points](https://utility.arcgis.com/usrsvcs/servers/d76e1fe447e84cb1983c76e1cb9dadb4/rest/services/Planning/Civic_Address_Point_Public/FeatureServer) | ArcGIS, 78,141 points | Ongoing | **yes** | Each address already carries its garbage day, recycling day, district, neighbourhood, postal code and collection type. Belleville needed four layers joined to get this. Includes units, so apartments need care |
| Ward boundaries | [Electoral District Boundary](https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/Electoral_District_Boundary/FeatureServer) | ArcGIS, 12 districts | Edited 16 Nov 2026 | **yes** | Kingston says "district", not "ward". Layer already names the 2026 councillors |
| Garbage and recycling days | Address points above, plus [Waste Collection Area](https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/Waste_Collection_Area/FeatureServer) | ArcGIS | Area layer last edited 2022 | **yes** | **Monday to Friday**, so the starter's Tuesday-to-Friday code must change |
| Yard waste zones and dates | [Yard Waste Collection Areas](https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/Yard_Waste_Collection_Areas/FeatureServer) | ArcGIS, 5 zones A to E | Edited 9 Jun 2026 | **ask first** (not seen in catalogue) | Holds each zone's brush week and leaf week as text, for example "Oct 19-23, 2026". 2027 dates not posted yet |
| Snow plow routes | [Road Snow Plow Routes](https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/Road_Snow_Plow_Routes/FeatureServer) | ArcGIS, 4,275 road pieces | Last edited Feb 2024 | **ask first** (not seen in catalogue) | Priority A (arterial), B (collector and bus), R (residential), 0. Three classes, where the starter has two |
| Live plow progress (new) | [Plow Tracking](https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/Plow_Tracking/FeatureServer), behind the City's [Snowplow Tracker](https://experience.arcgis.com/experience/ac33a4d395364743ba779d8e9ce228a2) | ArcGIS, 3,190 road pieces with a time stamp | Newest stamp 23 Dec 2026 | **ask first** (not seen in catalogue) | When each road was last plowed, from the trucks themselves. Belleville's "plowed yet?" was dropped because it relied on residents. Sidewalk plow layer also exists |
| Road closures | [Municipal511.ca](https://www.cityofkingston.ca/news/posts/new-road-map-information-system-to-improve-local-travel-with-dynamic-traffic-disruption-updates/), used by the City since 9 Feb 2026 | Map on another company's site | Live | **ask first** | No public feed found. Link to it until Municipal 511 or the City says a feed may be used. The old weekly Traffic Report has ended |
| Planned road work | [Capital Planning & Project lines](https://utility.arcgis.com/usrsvcs/servers/3669e66d5a194216b7134009e6d99515/rest/services/CapitalProjects/CapitalProjects_v2/FeatureServer/1) and [points](https://utility.arcgis.com/usrsvcs/servers/4adefbc798da4cfda1ea7b9c44998039/rest/services/CapitalProjects/CapitalProjects_v2/FeatureServer/0) | ArcGIS, 873 lines and 300 points | Not checked | **yes** (in catalogue) | Has planned dates, status and district. Many old projects, so filter by date. Staff names and phones are in it: leave those out |
| Parks | [Parks](https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/Parks/FeatureServer), 242 parks | ArcGIS | Edited 11 Sep 2026 | **yes** | Also in catalogue: playgrounds, splash pads, outdoor rinks with status, trails, skate parks, public washrooms |
| Property tax areas and rates | [Tax Levy Bylaw 2026](https://www.cityofkingston.ca/bylaws-and-animal-services/commonly-requested-bylaws/bylaw-library/tax-levy-bylaw-2026/); areas likely match [Former Municipal Boundaries](https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/FormerMunicipalBoundaries/FeatureServer) | Bylaw page, ArcGIS | Yearly | **yes** for rates, **ask first** for the map | Three areas: Central, West, East. Only the fire rate differs. That the map layer's "Kingston Central / West / East" is the tax map is **my inference, not confirmed**. Final 2026 rates to be copied from Schedule 2 at build time |
| Development applications | [Active Planning Applications](https://api.cityofkingston.ca/gis_unfed/rest/services/Planning/PlanningApplications_FGDB/MapServer/0), 441 files, each linking to DASH | ArcGIS | Not checked | **yes** (in catalogue) | Has type, status, address, description, meeting date. **Applicant names are in it and must be left out** |
| Bus timetable (GTFS) | https://api.cityofkingston.ca/gtfs/gtfs.zip, also in the [Mobility Database](https://mobilitydatabase.org/feeds/gtfs/mdb-733) | GTFS, 26 routes, 793 stops | File dated 17 Dec 2026, runs to 17 Dec 2027 | **ask first** | The City's [transit page](https://www.cityofkingston.ca/transit/schedules-and-maps) says to read and agree to a Data Licensing Agreement first. The owner does that step |
| Live buses (GTFS-realtime) | `api.cityofkingston.ca/gtfs-realtime/` with `vehicleupdates.pb`, `tripupdates.pb`, `alerts.pb` | GTFS-realtime | Live. All three answered, no key | **ask first** | Owner has a **verbal** yes only. The guide needs it in writing before live buses go on. Timetable first |
| School bus notices | Tri-Board Student Transportation, [described by Limestone board](https://www.limestone.on.ca/news/inclement-weather-protocol-update-1720467518314) | Website, email, app | Mornings | **ask first** | Feed not checked. Link until checked |
| School calendar | Limestone and Algonquin & Lakeshore Catholic boards | Web pages | Yearly | Not checked | By hand, as in Belleville |
| Council agendas and minutes | [Council Meetings](https://www.cityofkingston.ca/Council-Meetings); meeting pages at events.cityofkingston.ca | Web pages | 1st and 3rd Tuesday | **link only for now** | events.cityofkingston.ca refused my automated request. I did not work around it |
| Council votes (new) | [Council Voting Records](https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/Council%20Voting%20Records/FeatureServer) | ArcGIS table, 11,363 rows | Edited 24 Dec 2026. Votes from 6 Dec 2022 to 1 Dec 2026 | **ask first** (not seen in catalogue) | Every member's vote on every item, with the result. Needs cleaning ("Yea", "Yay", "Nay " all appear). A person still checks before votes go public |
| Mayor's decisions, conflicts, expenses (new) | [Mayoral Decision Registry](https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/Mayoral%20Decision%20Registry/FeatureServer) (87), [Pecuniary Interest Registry](https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/Pecuniary%20Interest%20Registry/FeatureServer) (518), Compensation and Expenses Paid to Council | ArcGIS tables | Dec 2026 | **ask first** (not seen in catalogue) | Facts only, no scoring |
| Budget documents | [Budgets and Finances](https://www.cityofkingston.ca/council-and-city-administration/budgets-and-finances), [2026 proposed budget](https://www.cityofkingston.ca/media/o0pauvqb/finance_budgets_proposed-2026-operating-and-capital-budgets.pdf), [2026 tax bill guide](https://www.cityofkingston.ca/media/dthdjxw5/finance-guide-finalpropertytaxbill2026.pdf), [capital budget table](https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/City_of_Kingston_Capital_Budget/FeatureServer) | PDF, ArcGIS | Yearly | **yes** | 2026: 3.75% increase. **No 2027 budget dates found.** New council took office in November 2026 |
| Police news feed | https://www.kingstonpolice.ca/news/rss/ | RSS, 382 items since July 2024 | A few a week | **yes** | robots.txt allows it. Feed has title, date, link and one line, no categories. Site also has Missing Persons and Wanted Persons pages |
| Crime statistics | [Statistics Canada 2025 release](https://www150.statcan.gc.ca/n1/daily-quotidien/260722/dq260722a-eng.htm) (22 Jul 2026); [Kingston Police board reports](https://www.kingstonpolice.ca/media/0u2bvuje/report-26-58-semi-annual-statistical-report-jan-jun.pdf) | Tables, PDF | Yearly, and quarterly | **yes**, by hand | Kingston's index value not copied yet. Police also run a [crime map of calls](https://kingstonpolice-002-ca.govstack.com/crime-prevention-and-safety/crime-map) and warn against using it to compare areas. Our rules say no crime map, so we do not use it |
| City emergency alerts | Kingston Police use [Alertable](https://www.kingstonpolice.ca/alertable). City sends [email notices](https://www.cityofkingston.ca/news-and-notices/news-subscriptions/) | App, email, text | As needed | **ask first** | No City emergency email like Belleville Alerts was found. The mailbox method would need a proven sender first. Environment Canada warnings cover weather |
| Weather and warnings | Environment Canada, Kingston | Feed | Hourly | **yes** | The address I guessed returned "not found". Find the right station at build time |
| Local news feeds | [City news](https://www.cityofkingston.ca/news/rss/) (opened, 271 items), YGK News feed (opened) | RSS | Daily | **yes**, headline and link only | Kingstonist refused my automated request, so link only unless they agree. Whig-Standard: no feed found |
| Power outage map | [Utilities Kingston outages](https://utilitieskingston.com/Outages/Water/Week); City [water outage areas](https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/UK_Water_Outage_Areas_Public_VIEW/FeatureServer) (17 areas) | Map, ArcGIS | Live in office hours | **ask first** | Link to the electricity map. Hydro One serves parts of the city too: not checked |

**Leave alone.** The same server shows layers named for service requests, a homelessness list, a social housing registry and staff surveys. They are not for us. I did not open them.

## City rules

| Question | Answer | Link |
| --- | --- | --- |
| Which days is garbage collected? Weekly or every two weeks? | Weekly, Monday to Friday, at the curb by 6 a.m. Green bin weekly too | [Garbage](https://www.cityofkingston.ca/garbage-and-recycling/household-waste-collection/garbage/), [Green bin](https://www.cityofkingston.ca/garbage-and-recycling/household-waste-collection/green-bin-waste/) |
| What happens in a holiday week? | **It changes by holiday.** Easter 2026: Friday moved to Saturday, Monday to Tuesday, and the rest of that week moved one day. May long weekend: one day later. One past Christmas notice (no collection 25 and 26 Dec): two days later. Enter each holiday from the City's notice and test that week | [Easter notice](https://www.cityofkingston.ca/news/posts/easter-holiday-to-affect-city-transit-and-utilities-kingston-schedules), [Christmas notice](https://cityofkingston.ca/news/posts/holidays-to-affect-city-and-utilities-kingston-services) |
| Bag limits or tags? | One free bag or container a week, up to 135 L and 20 kg. Each extra needs a $4 tag. Some areas now use City carts (rollout began 1 July 2025) | [Garbage](https://www.cityofkingston.ca/garbage-and-recycling/household-waste-collection/garbage/), [Bag tags](https://cityofkingston.ca/garbage-and-recycling/garbage-bag-tags/) |
| What goes in each bin? Who runs recycling? | Blue and grey boxes are run by Circular Materials and collected by Emterra since 1 July 2025. More items accepted from 1 Jan 2026. Soft plastics: bagged together, in the **grey** box. Green bin: food, soiled paper, a little yard waste with food visible on top. No pet waste | [Recycling](https://www.cityofkingston.ca/garbage-and-recycling/household-waste-collection/recyclable-waste/), [New manager](https://www.cityofkingston.ca/news/posts/kingston-s-recycling-bins-are-getting-a-new-manager/) |
| Where does hazardous waste go? Hours by season? | 196 Lappan's Lane, normally April to November, Thursday 8 to 5 and Saturday 8 to 4. **The City's page says the depot is temporarily closed, with drop-off events instead.** Check again before building | [Kingston Disposal Site](https://www.cityofkingston.ca/garbage-and-recycling/kingston-area-recycling-centre/) |
| What gets plowed first? How long does it take? | After snow stops: main roads within 4 hours, collector roads and bus routes within 6, local streets within 16. Sidewalks: busy ones within 24 hours, residential within 48 | [Winter Maintenance](https://www.cityofkingston.ca/residents/roads-and-traffic/snow-removal) |
| Winter parking rules and dates | January and February: no street parking 1 a.m. to 7 a.m., every night. December and March: only when a ban is called, announced by about 4 p.m. Three streets by Kingston General Hospital: from midnight | [Winter Parking](https://cityofkingston.ca/WinterParking) |
| How do councillors represent people: by ward, or everyone? | A mayor for the whole city and 12 councillors, one per district | [City Council](https://www.cityofkingston.ca/city-hall/mayor-and-council/district4) |
| When are votes recorded by name? | The City's voting table lists each member on each item since December 2022. Whether every vote is in it was not confirmed | [Council Voting Records](https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/Council%20Voting%20Records/FeatureServer) |
| How can a resident speak at council? | As a delegation: up to 5 minutes, on an item on that meeting's agenda. Council meets the 1st and 3rd Tuesday at 7 p.m. An older City page gives noon on meeting day as the deadline: confirm on the current page | [Speaking to Council](https://www.cityofkingston.ca/council-and-city-administration/council/speaking-to-council/) |

## Council

Elected 26 October 2026. Read from the City's council page on 25 Dec 2026. The district layer agrees on all 12 names. **Do not use the City's "Council Contact List" table: it still lists the previous council.**

| Name | Role | Ward | Email | Phone | Term started |
| --- | --- | --- | --- | --- | --- |
| Conny Glenn | Mayor | Whole city | Not on page | Not on page | Nov 2026 |
| Vic Sahai | Councillor | 1 Countryside | vsahai@cityofkingston.ca | 613-539-8707 | Nov 2026 |
| Paul Chaves | Councillor | 2 Loyalist-Cataraqui | pchaves@cityofkingston.ca | 613-331-6995 | Nov 2026 |
| Lisa Osanic | Councillor | 3 Collins-Bayridge | losanic@cityofkingston.ca | 613-389-7336 | Nov 2026 |
| Wendy Stephen | Councillor | 4 Lakeside | wstephen@cityofkingston.ca | 613-217-2250 | Nov 2026 |
| Don Amos | Councillor | 5 Portsmouth | damos@cityofkingston.ca | 613-217-2153 | Nov 2026 |
| Jimmy Hassan | Councillor | 6 Trillium | jhassan@cityofkingston.ca | 613-217-2324 | Nov 2026 |
| Brandon Tozzo | Councillor | 7 Kingscourt-Rideau | btozzo@cityofkingston.ca | 613-217-2529 | Nov 2026 |
| Jeff McLaren | Councillor | 8 Meadowbrook-Strathcona | jmclaren@cityofkingston.ca | 613-888-4327 | Nov 2026 |
| Vincent Cinanni | Councillor | 9 Williamsville | vcinanni@cityofkingston.ca | 613-217-3593 | Nov 2026 |
| Annie Palone | Councillor | 10 Sydenham | apalone@cityofkingston.ca | 613-539-7605 | Nov 2026 |
| Aba Mortley | Councillor | 11 King's Town | amortley@cityofkingston.ca | 613-539-7031 | Nov 2026 |
| Ryan Boehme | Councillor | 12 Pittsburgh | rnboehme@cityofkingston.ca | 613-888-3924 | Nov 2026 |

"Term started" is this term. Several served before. First meeting with votes on record for this council: 1 Dec 2026.

## Events

Checked 25 Dec 2026. "Reads by itself" means the draft updater (`scripts/update_events.py` in the Kingston draft) collected real events from it today. Each site's robots.txt was read first and its pause between visits is kept. First run: **176 events, 309 dates**, to 24 Apr 2027.

| Venue or group | Calendar address | Feed? | Can use |
| --- | --- | --- | --- |
| Kingston Frontenac Public Library (6 city branches) | calendar.kfpl.ca | Yes, the data address its own calendar uses. 51 events | **Reads by itself.** Staff names and school bookings are left out. County branches are left out |
| Kingston Grand Theatre | kingstongrand.ca/events | Dates are in the page. 51 events | **Reads by itself.** A City-run site |
| Slush Puppie Place (includes Frontenacs home games) | slushpuppieplace.com/events | Dates are in the page. 21 events | **Reads by itself.** Its times are labelled UTC but are local: handled, and worth a spot check |
| The Spire | thespirekingston.org/events | Yes, an events feed. 21 events | **Reads by itself** |
| Queen's Gaels home games | gogaelsgo.com calendar file | Yes, a calendar file. 13 events | **Reads by itself.** Gym not named in the feed, so most show as "Queen's University" |
| Isabel Bader Centre | queensu.ca/theisabel/whats-on | Day on the list, time on each show's page. 12 events | **Reads by itself**, ten seconds apart as Queen's asks, and each show's page only once |
| Tett Centre | tettcentre.org/events/list-view | Dates are in the page. 7 events | **Reads by itself** |
| City of Kingston events | events.cityofkingston.ca | Refused my automated request, robots.txt included | **Not read.** Ask the City for a calendar export, or to allow the site's address |
| Kingston Frontenacs | kingstonfrontenacs.com | "Prove you are human" page | **Not read, and not needed.** Home games come from the arena |
| Tourism Kingston | visitkingston.ca/events | List is built in the browser. No feed found | **Ask first.** Biggest gap. They take submitted events, so they may share a feed |
| Downtown Kingston | downtownkingston.ca/events | List is built in the browser. No feed found | **Ask first** |
| Kingston Arts Council | artskingston.ca/events/feed | A feed, but the event date is only in the text | By hand for now |
| Seniors' Association, Queen's main calendar | | Built in the browser | By hand for now |
| St. Lawrence College, Memorial Centre Farmers' Market, museums | | No event list found | By hand |

Venue street addresses came from my own knowledge and matched a point in the City's address file, except Queen's and the Kingston East Community Centre, which have none yet. **Check each against the venue's own site.**

## Community support

A starting list only. Step 6 checks every number, hour and cost on each service's own site before anything is shown.

| Need | Service | Phone | Hours | Cost | Link | Checked |
| --- | --- | --- | --- | --- | --- | --- |
| Emergency and crisis lines | Addiction and Mental Health Services KFL&A crisis line | 613-544-4229 or 1-866-616-6005 | 24 hours | Free | [City page](https://cityofkingston.ca/resident/homelessness-services) | Seen on a City page, not on the service's own site |
| Emergency and crisis lines | 988 Suicide Crisis Helpline | 988, call or text | 24 hours | Free | [City card](https://www.cityofkingston.ca/media/hova3hab/housing-rackcard-shelters.pdf) | Same |
| A doctor | Hôtel Dieu Urgent Care Centre, 166 Brock St | 613-546-1240 | Not checked | | [KCHC guide](https://kchc.ca/wp-content/uploads/2026/07/KCHC-Resource-Guide-Where-Can-I-Go-for-Support-FINAL.pdf) | Seen in a partner guide only |
| Food | Partners in Mission Food Bank; Martha's Table; City map of 109 food resources | Not checked | Not checked | | [Community Food Resources](https://services1.arcgis.com/5GRYvurYYUwAecLQ/ArcGIS/rest/services/Community_Food_Resources/FeatureServer) (opened, in catalogue) | Layer opened. Services not checked |
| A place to stay | Kingston Interval House (women and children) | 613-546-1777 | 24 hours | | [City card](https://www.cityofkingston.ca/media/hova3hab/housing-rackcard-shelters.pdf) | Seen on a City page only |
| A place to stay | City shelter and warming centre lists | | Seasonal | | [Homelessness services](https://cityofkingston.ca/community-supports/housing-and-homelessness/homelessness-services) | Not checked |
| Someone to talk to | AMHS-KFLA walk-in, 552 Princess St | 613-544-1356 | Weekdays, hours differ between sources | Free | [Kingston Health Sciences Centre](https://www.kingstonhsc.ca/node/1837) | Sources disagree on closing time. Check |
| Help with bills | None found yet | | | | | |
| Seniors | Seniors' Association Kingston Region | | | | City events list above | Not checked |
| Kids and families | City layers for EarlyON and child care exist | | | | | Not checked |
| Getting around | Kingston Transit; Kingston Access Services | 613-546-0000 | | | Timetable file | Not checked |
| Any need | 211 Ontario | 211 | | Free | [KHSC](https://kingstonhsc.ca/node/4371) | Seen on a hospital page only |

## What we can build

| Page | Yes, partly or no | Why |
| --- | --- | --- |
| My Street | **Yes, and more than Belleville** | One City file gives every address its garbage day, recycling day, district and neighbourhood. Add yard waste weeks, plow priority, councillor, parks, planned work and nearby planning files. Road closures: link only for now. Tax area by address: needs the map confirmed |
| Buses | **Partly now, yes later** | Timetable is ready once the owner accepts the City's data agreement. Live buses answer today but wait for a written yes |
| Events | **Partly** | Plenty of venues. No feed checked yet, and the City's own events site refused automated requests. Hand list first, as in Belleville |
| Politics | **Yes, and more than Belleville** | City publishes every member's vote, the mayor's decisions, declared conflicts and expenses as tables. Budget: 2026 figures only until the new council sets 2027 |
| Safety | **Partly** | Police feed works and requests for help can be shown. Kingston Police post a few releases a week, not daily incident lists, so "recent reports by type" will be thin. Crime trend and "who to call" are fine. No crime map |
| Community Support | **Yes, by hand** | Services exist for every need but one. City food map is a head start. Every entry still needs a hand check |

### Possible extras, because Kingston publishes more

- **"Was My Street Plowed?"** from the City's own truck tracking. Ask first.
- **Full voting record** for each councillor, updated from the City's table. Ask first.
- **Mayor's Decisions and Declared Conflicts**, as plain lists.
- **What's Planned Near Me**: construction projects and planning files by district.
- **Parks Near Me**: rinks and whether they are open, splash pads, washrooms, playgrounds.
- **Water Shut-Offs** on your street.
- **Past Election Results**.

### What I could not do, or got wrong on the way

- I matched 300 of 305 catalogue entries, not all of them.
- Two sites refused automated requests (the City's events site and Kingstonist). That may be my connection, not their rule. Either way I stopped.
- My first guess at the weather feed address was wrong.
- No event feed, school bus feed, Hydro One map or domain check was done.
- Phone numbers in Community Support come from City and hospital pages, not from each service.

## Corrections and additions, 25 Dec 2026

- Blue and grey boxes alternate weekly. Emterra collects them (1-888-597-1541), not the City. The City's Waste_Collection_Area layer does NOT show which week: two Friday homes in the same area were on opposite weeks in the City's calendar.
- Two free garbage bags for the pickup in the week of 4 January 2027, seen in the City's calendar.
- The yard waste site is at 189-199 Lappan's Lane. The recycling depot at 196 is permanently closed. The hazardous waste depot is closed for construction.
- The City does not pick up large items.
- 2026 holidays: Friday homes move to Sunday 27 December, then Saturday 2 January. Christmas trees are not picked up at the curb.
- Outdoor rink status: https://www.cityofkingston.ca/activities-and-recreation/facilities/arenas-and-rinks/outdoor-rinks-map-and-status/
- Community alerts: Kingston Police use Alertable, https://www.kingstonpolice.ca/alertable
- Plow record times run about 5 hours ahead, so the site shows the day only.

## Corrections and additions, 26 Dec 2026

- Food resources, washrooms, red light cameras and safety zones come from the City's public map layers. See `builders/3_places_kingston.py`.
- The City's food map lists an old address for the food bank. It is now at 4 Harvey St.
- Speed cameras ended across Ontario on 14 Nov 2025. Red light cameras remain.
- Divided council votes come from the City's voting table. Two of its rows look wrong: 2 Dec 2025, Queen Mary Road, has 14 names for a council of 13, and 18 Feb 2025, Cricket Field Option 4, says Carried at 4 to 9.
- City holiday hours for pools, gyms and community centres on 1 Jan were not published, so the site says to call first.
- The 55 split votes in the City's table were compared with the council minutes. 44 match, 8 were corrected, 3 were left out. Five were added from the minutes, four of which the table lists as unanimous. Votes the table lists as unanimous were not all checked.
- Budget: the 2026 budget was deemed adopted on 21 January 2026. $323,644,406 comes from property tax and payments in lieu. On 20 January council cancelled its own cost-of-living raise (no amount given) and added $100,000 for arts grants from a reserve. No 2027 budget book was found on the City's pages on 26 December 2026.
