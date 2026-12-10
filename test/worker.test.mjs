// Minimal Worker tests: node test/worker.test.mjs
import assert from 'node:assert/strict';
import worker, { REDIRECTS } from '../worker/index.js';

const assets = { fetch: async () => new Response('asset', { status: 200 }) };
const call = (path, init = {}, env = {}) => worker.fetch(new Request(`https://example.com${path}`, init), { ASSETS: assets, ...env });
const form = fields => { const f = new FormData(); for (const [k, v] of Object.entries(fields)) f.append(k, v); return f; };
const J = { Accept: 'application/json' };

let r = await call('/rat-removal-attic-melbourne-fl/');
assert.equal(r.status, 301); assert.ok(r.headers.get('location').endsWith(REDIRECTS['/rat-removal-attic-melbourne-fl']));

r = await call('/wp-login.php'); assert.equal(r.status, 301);
r = await call('/rat-removal/'); assert.equal(r.status, 200); assert.equal(r.headers.get('x-robots-tag'), null);
r = await worker.fetch(new Request('https://x.example.workers.dev/rat-removal/'), { ASSETS: assets }); assert.equal(r.headers.get('x-robots-tag'), 'noindex, nofollow');

r = await call('/api/lead', { method: 'GET' }); assert.equal(r.status, 405);
r = await call('/api/lead', { method: 'POST', headers: J, body: form({ name: '', phone: '12' }) });
assert.equal(r.status, 422);
r = await call('/api/lead', { method: 'POST', headers: J, body: form({ name: 'Bot', phone: '3215551234', company_website: 'x' }) });
assert.equal(r.status, 200);
r = await call('/api/lead', { method: 'POST', headers: J, body: form({ name: 'Pat Lee', phone: '321-555-1234' }) });
assert.equal(r.status, 503, 'not configured without the webhook secret');

let sent;
globalThis.fetch = async (u, init) => { sent = JSON.parse(init.body); return new Response('ok'); };
r = await call('/api/lead', { method: 'POST', headers: J, body: form({ name: 'Pat Lee', phone: '(321) 555-1234', issue: 'Rats', source_page: '/rat-removal/' }) }, { LEAD_WEBHOOK_URL: 'https://hook.example' });
assert.equal(r.status, 200);
assert.equal(sent.first_name, 'Pat'); assert.equal(sent.phone, '+13215551234'); assert.equal(sent.issue, 'Rats');

r = await call('/api/lead', { method: 'POST', body: form({ name: 'Pat Lee', phone: '3215551234' }) }, { LEAD_WEBHOOK_URL: 'https://hook.example' });
assert.equal(r.status, 303); assert.ok(r.headers.get('location').endsWith('/thanks/'));
console.log('worker tests passed');
