// What to send, to whom and when. No web or Cloudflare parts here, so tests/alerts_test.mjs can run it with a pretend clock.
const TF = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Toronto', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' });
export const local = ms => { const p = Object.fromEntries(TF.formatToParts(ms).map(x => [x.type, x.value])); return [`${p.year}-${p.month}-${p.day}`, `${p.hour}:${p.minute}`]; };
const D = s => new Date(s + 'T12:00:00Z'), iso = d => d.toISOString().slice(0, 10), add = (s, n) => { const d = D(s); d.setUTCDate(d.getUTCDate() + n); return iso(d); }, dow = s => (D(s).getUTCDay() + 6) % 7;   // 0 = Monday
const HOST = /^(fcm\.googleapis\.com|updates\.push\.services\.mozilla\.com|([a-z0-9-]+\.)*push\.apple\.com|([a-z0-9-]+\.)*notify\.windows\.com)$/;   // only the real push services
const TOPIC = ['garbage', 'parking', 'water'], BOX0 = '2026-11-30';
export const when = (a, b) => { const o = { timeZone: 'America/Toronto', weekday: 'short', month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit' }, f = z => new Date(z).toLocaleString('en-CA', o).replace(/\./g, ''), h = z => new Date(z).toLocaleString('en-CA', { timeZone: o.timeZone, hour: 'numeric', minute: '2-digit' }).replace(/\./g, ''); return local(Date.parse(a))[0] === local(Date.parse(b))[0] ? `${f(a)} to ${h(b)}` : `${f(a)} to ${f(b)}`; };

export class Core {
  constructor(sql) {
    this.sql = sql;
    sql.exec('CREATE TABLE IF NOT EXISTS sub(e TEXT PRIMARY KEY,k TEXT,a TEXT,t TEXT,day INTEGER,box INTEGER,hood INTEGER,at INTEGER)');
    sql.exec('CREATE TABLE IF NOT EXISTS q(id INTEGER PRIMARY KEY AUTOINCREMENT,e TEXT,m TEXT,ttl INTEGER,till INTEGER,n INTEGER DEFAULT 0)');
    sql.exec('CREATE TABLE IF NOT EXISTS sent(k TEXT PRIMARY KEY,at INTEGER)');
  }
  rows(q, ...a) { return [...this.sql.exec(q, ...a)]; }
  // returns an error in words, or nothing if it was saved
  subscribe(b, now) {
    let u; try { u = new URL(b.sub.endpoint); } catch { return 'No push address'; }
    const k = b.sub.keys?.p256dh, a = b.sub.keys?.auth, t = [...new Set(b.topics)].filter(x => TOPIC.includes(x)), n = (v, lo, hi) => Number.isInteger(v) && v >= lo && v <= hi;
    if (u.protocol !== 'https:' || !HOST.test(u.hostname) || b.sub.endpoint.length > 900) return 'Not a push service we know';
    if (!/^[\w-]{86,88}$/.test(k || '') || !/^[\w-]{21,24}$/.test(a || '')) return 'Bad keys';
    if (!t.length) return 'Choose at least one alert';
    if (!n(b.day, -1, 4) || !n(b.box, 0, 2) || !n(b.hood, -1, 99)) return 'Bad choices';
    if (this.rows('SELECT COUNT(*) AS c FROM sub')[0].c >= 40000) return 'Full';
    this.sql.exec('INSERT OR REPLACE INTO sub VALUES(?,?,?,?,?,?,?,?)', b.sub.endpoint, k, a, t.join(','), b.day, b.box, b.hood, now);
  }
  drop(e) { this.sql.exec('DELETE FROM sub WHERE e=?', e); this.sql.exec('DELETE FROM q WHERE e=?', e); }
  once(k, now) { if (this.rows('SELECT k FROM sent WHERE k=?', k).length) return false; this.sql.exec('INSERT INTO sent VALUES(?,?)', k, now); return true; }
  queue(subs, msg, hours, now) { for (const s of subs) { const m = typeof msg === 'function' ? msg(s) : msg; this.sql.exec('INSERT INTO q(e,m,ttl,till) VALUES(?,?,?,?)', s.e, JSON.stringify(m), hours * 3600, now + hours * 36e5); } return subs.length; }
  who(topic, more = '', ...a) { return this.rows(`SELECT * FROM sub WHERE (','||t||',') LIKE ? ${more}`, `%,${topic},%`, ...a); }
  // which regular days (0 = Monday) are picked up on date d, allowing for holidays. Returns [day, the regular date]
  static pickups(d, season) { const o = []; for (let i = 0; i <= 4; i++) { const r = add(d, -i), w = dow(r); if (w > 4) continue; const s = (season.shift || []).find(x => x[0] === r); if (add(r, s ? s[1] : 0) === d) o.push([w, r]); } return o; }
  // feed is public/alerts.json: { at, season, parking: {on, text, id} or null, water: [{id, a, b, hoods}], names }
  tick(feed, now) {
    const [t, c] = local(now), fresh = now - Date.parse(feed.at) < 3 * 36e5, mm = t.slice(5, 7); let n = 0;
    this.sql.exec('DELETE FROM sent WHERE at<?', now - 400 * 864e5); this.sql.exec('DELETE FROM q WHERE till<?', now);
    if (c < '07:00' || c >= '22:00') return 0;                                                       // never at night
    // garbage: 7 pm the evening before. If the holiday list has run out, say nothing instead of guessing
    if (c >= '19:00' && add(t, 1) <= feed.season.until) for (const [w, r] of Core.pickups(add(t, 1), feed.season)) if (this.once(`g${w}-${r}`, now)) {
      const wk = Math.round((D(add(r, -dow(r))) - D(BOX0)) / 6048e5) % 2 === 0, moved = r !== add(t, 1);
      n += this.queue(this.who('garbage', 'AND day=?', w), s => ({ tag: 'garbage', t: 'Garbage pickup is tomorrow', b: `${s.box ? `${(s.box === 1) === wk ? 'Blue' : 'Grey'} box, green` : 'Green'} bin and garbage out by 6 am.${moved ? ' The day changed for the holiday.' : ''}`, u: '/' }), 11, now);
    }
    // parking: every night in January and February, and only when the City calls a ban in December and March
    if (t.endsWith('-12-31') && c >= '17:00' && this.once('pk-start-' + t, now)) n += this.queue(this.who('parking'), { tag: 'parking', t: 'Overnight street parking ban starts tonight', b: 'No parking on City streets from 1 to 7 am, every night until the end of February.', u: '/' }, 8, now);
    if ((mm === '12' || mm === '03') && !t.endsWith('-12-31') && fresh && feed.parking?.on && this.once('pk-' + feed.parking.id, now)) n += this.queue(this.who('parking'), { tag: 'parking', t: 'Street parking ban tonight', b: 'The City has called a ban. No parking on City streets from 1 to 7 am. Near the hospital it starts at midnight.', u: 'https://www.cityofkingston.ca/roads-parking-and-transportation/parking/winter-parking/' }, 8, now);
    // water: a planned shut-off touches your neighbourhood. The page itself checks whether it is your address
    if (fresh) for (const w of feed.water || []) if (w.hoods.length && Date.parse(w.b) > now && this.once('w' + w.id, now)) n += this.queue(this.who('water', `AND hood IN (${w.hoods.map(() => '?').join(',')})`, ...w.hoods), s => ({ tag: 'water', t: 'Water shut-off planned in your area', b: `${feed.names[s.hood]}: ${when(w.a, w.b)}. Tap to see if it is your street.`, u: '/' }), 24, now);
    return n;
  }
  next(n = 40) { return this.rows('SELECT q.id,q.m,q.ttl,q.n,sub.e,sub.k,sub.a FROM q JOIN sub ON sub.e=q.e ORDER BY q.id LIMIT ?', n); }
  // status is what the push service answered. Gone means the person turned alerts off or removed the browser
  done(row, status) { if (status === 404 || status === 410) return this.drop(row.e); if ((status === 429 || status >= 500 || !status) && row.n < 4) this.sql.exec('UPDATE q SET n=n+1 WHERE id=?', row.id); else this.sql.exec('DELETE FROM q WHERE id=?', row.id); }
}
