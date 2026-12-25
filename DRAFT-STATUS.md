# Your Kingston: draft, not live

This branch is a working draft. Nothing is published from it. The timers are switched off in `workflows-off/`.

It began as a copy of the Your Belleville starter. **Most of the page still shows Belleville content.** Do not put it online until `python scripts/leftovers.py` prints "Nothing left".

Converted for Kingston so far (25 Dec 2026):

- **Events.** `scripts/update_events.py` reads seven Kingston sources. `public/events.json` holds the first run. The hand list is `data/events_hand.json`.
- **Roads.** The Roads tile opens the City's Municipal511 map in a pop-up. Their full page is shown, as their terms ask. No address is sent to it.
- **Facts.** `CITY-FACTS.md` lists every source, what was checked, and what still needs a yes from its owner.

Still to do: look and logo, My Street data, Politics, Community Support, Safety, Buses, tests.
