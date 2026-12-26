// Makes the pair of keys that prove alerts come from this site. Run it on your own computer: node make-keys.mjs
// The private key goes to Cloudflare only. Never put it in a file here, in chat or in an email.
const k = await crypto.subtle.generateKey({ name: 'ECDSA', namedCurve: 'P-256' }, true, ['sign', 'verify']), pub = Buffer.from(await crypto.subtle.exportKey('raw', k.publicKey)).toString('base64url');
const { kty, crv, x, y, d } = await crypto.subtle.exportKey('jwk', k.privateKey);
console.log('PUBLIC (safe to share). Put it in wrangler.toml as VAPID_PUBLIC and in public/config.json as pushKey:\n' + pub);
console.log('\nPRIVATE (secret). Paste it when "npx wrangler secret put VAPID_PRIVATE" asks:\n' + JSON.stringify({ kty, crv, x, y, d }));
