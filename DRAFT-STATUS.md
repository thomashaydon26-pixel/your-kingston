# Your Kingston: draft, not live

This branch is a working draft. Nothing is published from it. The timers are switched off in `workflows-off/`.

## Built for Kingston (26 Dec 2026)

- **My Street.** 45,393 addresses: garbage day with holiday changes, plow goal and last plow seen, next bus, nearest outdoor rink, who to call for power, trees and yard waste, park, planned work and planning files nearby, councillor. Blue or grey week is asked once per device.
- **Which Bin Does It Go In?** 84 items.
- **Buses.** 26 routes, 774 stops, to 2 May 2027. Scheduled times only.
- **Events.** Kingston sources only.
- **Today.** Weather, alerts, school buses, road closures map, news.
- **What's Open Now.** Libraries, pools and gyms, community centres, outdoor rinks. Hours were typed in by hand on 26 Dec 2026 and stop showing after 31 Mar 2027.
- **Community Support.** 33 services in 9 topics. 72 food places and 34 public washrooms on a map.
- **Politics.** Councillors, meetings, budget, planning files. Votes are ready but hidden.
- **Safety.** 7 red light cameras, 67 community safety zones. No crime map.

## Built but off

- **Council votes.** `public/votes.json` is empty. Someone checks each row of the votes sheet, then `python builders/4_votes_kingston.py apply sheet.xlsx public/votes.json`. The unchecked sheet is not in this repo, and must not be.
- **Alerts.** `worker-alerts/` is tested but not deployed. The Get Alerts button stays hidden until `public/config.json` has `push` and `pushKey`.

## Needs a person

- A look at the logo and colours, and at the budget figures.
- The mayor's public contact. The site shows City Hall's number for now.
- Written permission for live bus positions.
- `python scripts/leftovers.py` must print "Nothing left" before going live. What remains is in the scripts, the old worker, the tests and the privacy page text.
- Not tested in Safari or on an iPhone.
