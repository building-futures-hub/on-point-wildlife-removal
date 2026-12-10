// Cloudflare Worker for onpointwildlife.com.
// - Serves the static site from ./dist (assets binding)
// - POST /api/lead  -> validates and forwards website leads to the CRM webhook
// - 301s old WordPress URLs to their new homes (REDIRECTS, filled in at cutover)
// - Unknown paths fall through to dist/404.html via not_found_handling
//
// Secret (set once, never committed):  npx wrangler secret put LEAD_WEBHOOK_URL

// Old URL -> new URL. Keys are lowercase paths without a trailing slash.
// The full legacy redirect map is the next step before launch.
export const REDIRECTS = {
  '/rat-removal-attic-melbourne-fl': '/rat-removal/',
};

const MAX = { name: 120, phone: 40, type: 60, issue: 80, message: 2000, source_page: 200 };

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const path = url.pathname.replace(/\/+$/, '') || '/';
    if (path === '/api/lead') return handleLead(request, env, url);
    const to = REDIRECTS[path.toLowerCase()];
    if (to) return Response.redirect(new URL(to, url.origin).toString(), 301);
    if (/^\/(wp-admin|wp-content|wp-includes|wp-login\.php|xmlrpc\.php|feed)(\/|$)/i.test(url.pathname)) {
      return Response.redirect(new URL('/', url.origin).toString(), 301);
    }
    const res = await env.ASSETS.fetch(request);
    // Keep the workers.dev preview out of search results; only the real domain should be indexed.
    if (url.hostname.endsWith('.workers.dev')) {
      const out = new Response(res.body, res);
      out.headers.set('X-Robots-Tag', 'noindex, nofollow');
      return out;
    }
    return res;
  },
};

export async function handleLead(request, env, url) {
  if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: { Allow: 'POST, OPTIONS' } });
  if (request.method !== 'POST') return json({ ok: false, error: 'method_not_allowed' }, 405);

  const wantsJson = (request.headers.get('accept') || '').includes('application/json');
  const type = request.headers.get('content-type') || '';
  let data = {};
  try {
    data = type.includes('application/json') ? await request.json() : Object.fromEntries(await request.formData());
  } catch {
    return reply({ ok: false, error: 'bad_request' }, 400, wantsJson, url);
  }
  const clean = k => String(data[k] ?? '').trim().slice(0, MAX[k] || 200);

  // Honeypot: real people never fill this hidden field. Pretend success so bots move on.
  if (String(data.company_website || '').trim()) return reply({ ok: true }, 200, wantsJson, url);

  const name = clean('name');
  let phone = clean('phone').replace(/\D/g, '');
  if (phone.length === 11 && phone.startsWith('1')) phone = phone.slice(1);
  const errors = {};
  if (!name) errors.name = 'required';
  if (phone.length !== 10) errors.phone = 'invalid';
  if (Object.keys(errors).length) return reply({ ok: false, error: 'validation', fields: errors }, 422, wantsJson, url);

  const [first, ...rest] = name.split(/\s+/);
  let sourcePage = clean('source_page') || '/';
  if (!sourcePage.startsWith('/')) sourcePage = '/';
  const payload = {
    first_name: first, last_name: rest.join(' '), name, phone: `+1${phone}`,
    property_type: clean('type'), issue: clean('issue'), message: clean('message'),
    source_page: sourcePage, submitted_at: new Date().toISOString(), site: url.hostname,
  };

  if (!env.LEAD_WEBHOOK_URL) {
    console.error('LEAD_WEBHOOK_URL is not set; lead not forwarded', payload.source_page);
    return reply({ ok: false, error: 'not_configured' }, 503, wantsJson, url);
  }
  try {
    const res = await fetch(env.LEAD_WEBHOOK_URL, {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload),
    });
    if (!res.ok) {
      console.error('Lead webhook returned', res.status);
      return reply({ ok: false, error: 'upstream' }, 502, wantsJson, url);
    }
  } catch (err) {
    console.error('Lead webhook request failed', String(err));
    return reply({ ok: false, error: 'upstream' }, 502, wantsJson, url);
  }
  return reply({ ok: true }, 200, wantsJson, url);
}

function json(body, status) {
  return new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
}

// JS forms get JSON. Plain HTML form posts (no JS) get redirected.
function reply(body, status, wantsJson, url) {
  if (wantsJson) return json(body, status);
  const to = body.ok ? '/thanks/' : '/?form=error';
  return Response.redirect(new URL(to, url.origin).toString(), 303);
}
