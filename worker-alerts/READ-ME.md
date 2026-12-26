# Alerts

Sends three kinds of notification: garbage night, overnight street parking bans, and planned water shut-offs. It is built and tested, but **not switched on**.

## To switch it on, after the site is live

1. Make a free Cloudflare account.
2. In this folder, run `node make-keys.mjs` on your own computer.
3. Put the public key in `wrangler.toml` and `public/config.json`. Put the site's address in `SITE`.
4. Run `npx wrangler deploy`, then `npx wrangler secret put VAPID_PRIVATE` and paste the private key.
5. Add `"push": "https://your-kingston-alerts.<name>.workers.dev"` to `public/config.json`. The Get Alerts button then appears.
6. Turn on the timer that makes `public/alerts.json`.

## What it keeps

The push address a browser makes, the alerts picked, garbage day, box week and neighbourhood. Never an address, name, email or phone number.

## Limits

- On an iPhone, people must add the site to their Home Screen first. That is Apple's rule.
- The parking ban is read from the sentence at the top of the City's winter parking page. If the City words it in a new way, no alert goes out, and the log says so.
- Water shut-offs only cover what Utilities Kingston puts on its public map. Emergencies may not be there.
