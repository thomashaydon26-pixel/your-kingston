// Your Kingston alerts: garbage night, street parking bans and planned water shut-offs, sent as phone or browser notifications.
// It stores the push address your browser makes, which alerts you picked, your garbage day, your box week and your neighbourhood. Never an address, name, email or phone number.
import { Core } from './core.js';
import { encrypt, vapid } from './push.js';
const J = (o, s, site) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json', 'access-control-allow-origin': site, vary: 'origin' } });
export default {
  async fetch(req, env) {
    const p = new URL(req.url).pathname;
    if (req.method === 'OPTIONS') return new Response(null, { headers: { 'access-control-allow-origin': env.SITE, 'access-control-allow-headers': 'content-type', 'access-control-allow-methods': 'POST' } });
    if (req.method !== 'POST' || (p !== '/on' && p !== '/off')) return new Response('Your Kingston alerts', { status: 404 });
    if (req.headers.get('origin') !== env.SITE) return J({ error: 'Only the site can do this' }, 403, env.SITE);
    const raw = await req.text(); if (raw.length > 3000) return J({ error: 'Too long' }, 413, env.SITE);
    let b; try { b = JSON.parse(raw); } catch { return J({ error: 'Not readable' }, 400, env.SITE); }
    const e = await env.ALERTS.get(env.ALERTS.idFromName('one'))[p === '/on' ? 'on' : 'off'](b); return e ? J({ error: e }, 400, env.SITE) : J({ ok: true }, 200, env.SITE);
  },
  async scheduled(ev, env) { await env.ALERTS.get(env.ALERTS.idFromName('one')).check(); },
};
import { DurableObject } from 'cloudflare:workers';
export class Alerts extends DurableObject {
  constructor(ctx, env) { super(ctx, env); this.core = new Core(ctx.storage.sql); }
  on(b) { try { return this.core.subscribe(b, Date.now()); } catch { return 'Bad request'; } }
  off(b) { if (typeof b?.endpoint === 'string') this.core.drop(b.endpoint); }
  async check() {
    const r = await fetch(this.env.SITE + '/alerts.json?t=' + Math.floor(Date.now() / 6e4), { signal: AbortSignal.timeout(15000) }); if (!r.ok) throw Error('alerts.json said ' + r.status);
    this.core.tick(await r.json(), Date.now()); if (this.core.next(1).length) await this.ctx.storage.setAlarm(Date.now() + 100);
  }
  // 40 at a time, which stays inside the free plan's limit for one run
  async alarm() {
    const R = this.core.next();
    await Promise.all(R.map(async x => {
      let s = 0; try {
        const res = await fetch(x.e, { method: 'POST', headers: { authorization: await vapid(x.e, this.env.VAPID_PRIVATE, this.env.VAPID_PUBLIC, this.env.MAIL), 'content-encoding': 'aes128gcm', 'content-type': 'application/octet-stream', ttl: String(x.ttl), urgency: 'normal' }, body: await encrypt(x.m, x.k, x.a), signal: AbortSignal.timeout(10000) }); s = res.status;
      } catch { } this.core.done(x, s);
    }));
    if (this.core.next(1).length) await this.ctx.storage.setAlarm(Date.now() + (R.some(x => x.n) ? 60e3 : 1500));
  }
}
