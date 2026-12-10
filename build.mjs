#!/usr/bin/env node
// On Point Wildlife Removal static site generator.
// src/pages (front matter + body) + src/partials -> dist/. No dependencies.
// Run: node build.mjs     (Cloudflare Workers Builds runs this before every deploy)
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

const ROOT = path.dirname(fileURLToPath(import.meta.url));
const SRC = path.join(ROOT, 'src');
const DIST = path.join(ROOT, 'dist');
const cfg = JSON.parse(fs.readFileSync(path.join(ROOT, 'site.config.json'), 'utf8'));
const read = p => fs.readFileSync(p, 'utf8');
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const unesc = s => String(s).replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const buildId = crypto.createHash('sha1').update(String(Date.now())).digest('hex').slice(0, 8);

const partials = {};
for (const f of fs.readdirSync(path.join(SRC, 'partials'))) {
  if (f.endsWith('.html')) partials[f.replace(/\.html$/, '')] = read(path.join(SRC, 'partials', f)).replace(/\n$/, '');
}

// Logo: use the real file if it has been added, otherwise the business name as text.
const logoFile = ['on-point-logo.png', 'on-point-logo.webp', 'on-point-logo.svg'].find(f => fs.existsSync(path.join(SRC, 'images', f)));
const logoHtml = logoFile ? `<img src="/images/${logoFile}" alt="${esc(cfg.name)}" width="206" height="96">` : esc(cfg.name);

function render(str, ctx, depth = 0) {
  if (depth > 10) throw new Error('Partial recursion too deep');
  str = str.replace(/\{\{>\s*([\w-]+)\s*\}\}/g, (_, name) => {
    if (!(name in partials)) throw new Error(`Unknown partial: ${name}`);
    return render(partials[name], ctx, depth + 1);
  });
  return str.replace(/\{\{\s*([\w.]+)\s*\}\}/g, (_, key) => {
    if (!(key in ctx)) throw new Error(`Unknown template value: {{${key}}}`);
    return ctx[key];
  });
}

fs.rmSync(DIST, { recursive: true, force: true });
fs.mkdirSync(path.join(DIST, 'assets'), { recursive: true });
fs.cpSync(path.join(SRC, 'images'), path.join(DIST, 'images'), { recursive: true });
fs.rmSync(path.join(DIST, 'images', 'README.md'), { force: true });
for (const f of fs.readdirSync(path.join(SRC, 'assets'))) fs.copyFileSync(path.join(SRC, 'assets', f), path.join(DIST, 'assets', f));

const built = [];
const problems = [];
for (const f of fs.readdirSync(path.join(SRC, 'pages')).filter(f => f.endsWith('.html')).sort()) {
  const raw = read(path.join(SRC, 'pages', f));
  const m = raw.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  if (!m) throw new Error(`${f}: missing front matter`);
  const page = JSON.parse(m[1]);
  // Titles in front matter may already contain entities from the generator; normalise before escaping.
  const title = esc(unesc(page.title));
  const description = esc(unesc(page.description));
  const ctx = {
    ...Object.fromEntries(Object.entries(cfg).filter(([, v]) => typeof v === 'string')),
    title, description, buildId, logoHtml,
    canonical: `${cfg.siteUrl}${page.path}`,
    robots: page.noindex ? 'noindex, follow' : 'index, follow, max-image-preview:large',
    schema: page.schema ? JSON.stringify(page.schema).replace(/</g, '\\u003c') : '{}',
  };
  let html = render(`{{> head}}\n{{> header}}\n${m[2]}\n{{> footer}}\n`, ctx);
  html = html.replace(/<a href="([^"]+)">/g, (tag, href) => (href === page.path ? `<a href="${href}" aria-current="page">` : tag));
  if (/\{\{|\}\}/.test(html.replace(/<script type="application\/ld\+json">[\s\S]*?<\/script>/, ''))) throw new Error(`${f}: unrendered template tag`);
  if (/\[(FORM-ENDPOINT|YYYY-MM-DD|GBP URL|Facebook Page URL|BBB profile URL)\]/.test(html)) throw new Error(`${f}: placeholder left in page`);
  if (/info@onpointwildlife\.com/.test(html) && page.path !== '/contact/') problems.push(`${f}: email shown outside the contact page`);
  if (/449-3414|4493414/.test(html)) problems.push(`${f}: CallRail tracking number in page`);
  const out = page.output || (page.path === '/' ? 'index.html' : path.join(page.path.replace(/^\/|\/$/g, ''), 'index.html'));
  fs.mkdirSync(path.dirname(path.join(DIST, out)), { recursive: true });
  fs.writeFileSync(path.join(DIST, out), html);
  built.push({ ...page, out, html });
}

// Internal link check: report links to pages that don't exist yet (not a build failure).
const have = new Set(built.map(p => p.path));
const missing = new Map();
for (const p of built) {
  for (const [, href] of p.html.matchAll(/href="(\/[^"#?]*)/g)) {
    if (href.startsWith('/assets/') || href.startsWith('/images/')) continue;
    const norm = href.endsWith('/') ? href : `${href}/`;
    if (!have.has(norm)) missing.set(norm, (missing.get(norm) || new Set()).add(p.path));
  }
}

const urls = built.filter(p => !p.noindex).map(p => `  <url><loc>${cfg.siteUrl}${p.path}</loc></url>`);
fs.writeFileSync(path.join(DIST, 'sitemap.xml'), `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.join('\n')}\n</urlset>\n`);
fs.writeFileSync(path.join(DIST, 'robots.txt'), `User-agent: *\nAllow: /\nDisallow: /api/\nDisallow: /thanks/\n\nSitemap: ${cfg.siteUrl}/sitemap.xml\n`);

console.log(`Built ${built.length} pages into dist/ (build ${buildId}).`);
if (!logoFile) console.log('Note: no logo in src/images yet; the header shows the business name as text.');
if (!fs.existsSync(path.join(SRC, 'images', 'van-outside-office.jpg'))) console.log('Note: src/images/van-outside-office.jpg is missing; hero backgrounds fall back to navy.');
if (missing.size) {
  console.log(`Links to pages not built yet (${missing.size}):`);
  for (const [href, from] of [...missing].sort()) console.log(`  ${href}  <- ${from.size} page(s)`);
}
if (problems.length) {
  console.error('Content problems:\n  ' + problems.join('\n  '));
  process.exit(1);
}
