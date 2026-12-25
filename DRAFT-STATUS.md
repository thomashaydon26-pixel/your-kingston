# Your Kingston: draft, not live

This branch is a working draft. Nothing is published from it. The timers are switched off in `workflows-off/`.

## Built for Kingston (25 Dec 2026)

- **My Street.** 45,393 addresses: garbage day with holiday changes, plow goal and last plow seen, next bus, nearest outdoor rink and its status, who to call for power, Christmas tree and yard waste, park, planned work and planning files nearby, councillor.
- **Blue or grey box.** They alternate by week. No City layer says which, so the site asks once and remembers on that device.
- **Which Bin Does It Go In?** 84 items, from the City's own waste pages.
- **Buses.** 26 routes and 774 stops from the public timetable, to 2 May 2027. Scheduled times only.
- **Events.** 176 events, Kingston sources only.
- **Today.** Weather, alerts, school buses, road closures map, news.

## Hidden until rebuilt

Politics, Safety and Community Support. Their Belleville text is still in `public/index.html` but cannot be opened. The Belleville data files were removed. Do not go live until `python scripts/leftovers.py` prints "Nothing left".

## Needs a person

- A look at the logo and colours.
- The mayor's public contact. The site shows City Hall's number for now.
- Written permission for live bus positions.
- 3,188 addresses have no plow class in the City layer, probably private roads.
- The bus and address builders are run by hand.
