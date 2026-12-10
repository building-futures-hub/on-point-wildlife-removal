"""Shared structural blocks for On Point service area pages (template v1.2).
Structural blocks repeat; every <<UNIQUE PER CITY>> block comes from the page data."""
import json, html

BASE = "https://onpointwildlife.com"
PHONE = "(321) 622-2225"
TEL = "3216222225"
EMAIL = "info@onpointwildlife.com"
DATE_MODIFIED = "2026-12-10"
VAN = "https://onpointwildlife.com/wp-content/uploads/2024/04/van-outside-the-office-2.jpg"

CSS = r"""
  :root{
    --navy:#1B2A4A; --navy-deep:#13203A; --orange:#E87722; --orange-dark:#C9631A;
    --ink:#2A3346; --muted:#5E6A82; --line:#E4E7EE; --bg:#FFFFFF; --bg-alt:#F5F7FA;
  }
  *{box-sizing:border-box;margin:0;padding:0}
  html{scroll-behavior:smooth}
  @media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
  body{font-family:'Roboto',sans-serif;color:var(--ink);font-size:16px;line-height:1.65;background:var(--bg)}
  img{max-width:100%;height:auto;display:block}
  a{color:var(--orange-dark)}
  a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible,summary:focus-visible{outline:3px solid var(--orange);outline-offset:2px}
  .wrap{max-width:1140px;margin:0 auto;padding:0 20px}
  h1,h2,h3{font-family:'Oswald',sans-serif;color:var(--navy);line-height:1.2}
  h2{font-size:30px;margin-bottom:14px}
  h3{font-size:21px;margin-bottom:10px}
  p{margin-bottom:14px}
  .btn{display:inline-block;background:var(--orange);color:#fff;font-family:'Oswald',sans-serif;font-weight:600;font-size:17px;letter-spacing:.03em;text-transform:uppercase;padding:13px 26px;border-radius:6px;text-decoration:none;border:none;cursor:pointer}
  .btn:hover{background:var(--orange-dark)}
  .btn.ghost{background:transparent;border:2px solid #fff;color:#fff}

  .crumbs{background:var(--navy-deep);font-size:13px;padding:8px 0}
  .crumbs ol{list-style:none;display:flex;flex-wrap:wrap;gap:6px}
  .crumbs li{color:#C9D3E6}
  .crumbs li+li::before{content:"›";margin-right:6px;color:#8C99B3}
  .crumbs a{color:#fff;text-decoration:none}
  .crumbs a:hover{text-decoration:underline}

  .hero{
    position:relative;color:#fff;padding:56px 0 60px;
    background:
      linear-gradient(100deg, rgba(19,32,58,.93) 0%, rgba(27,42,74,.86) 45%, rgba(27,42,74,.62) 100%),
      url('__VAN__') center 35%/cover no-repeat;
  }
  .hero .wrap{display:grid;grid-template-columns:1.15fr .95fr;gap:44px;align-items:start}
  .hero h1{color:#fff;font-size:38px;margin-bottom:6px;text-shadow:0 2px 8px rgba(0,0,0,.35)}
  .hero .sub{color:#F5CFA6;font-family:'Oswald',sans-serif;font-size:19px;font-weight:500;margin-bottom:16px}
  .answer{background:rgba(19,32,58,.55);backdrop-filter:blur(2px);border-left:4px solid var(--orange);border-radius:0 8px 8px 0;padding:16px 18px;margin-bottom:20px;font-size:16.5px;line-height:1.6}
  .answer strong{color:#FFD9B3}
  .hero-ctas{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:22px}
  .hero-contact{font-size:14.5px;color:#D5DDEC;display:grid;gap:5px}
  .hero-contact a{color:#fff;font-weight:700;text-decoration:none}
  .trust{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px;list-style:none}
  .trust li{background:rgba(19,32,58,.6);border:1px solid rgba(255,255,255,.25);border-radius:99px;padding:5px 14px;font-size:12.5px;font-weight:500;letter-spacing:.02em}

  .formcard{background:#fff;border-radius:12px;padding:24px 24px 26px;color:var(--ink);box-shadow:0 14px 34px rgba(0,0,0,.35)}
  .formcard h2{font-size:22px;margin-bottom:4px}
  .formcard .fnote{font-size:13px;color:var(--muted);margin-bottom:14px}
  .formcard label{display:block;font-size:13px;font-weight:700;color:var(--navy);margin:11px 0 4px}
  .formcard label .req{color:var(--orange-dark)}
  .formcard input,.formcard select,.formcard textarea{width:100%;border:1.5px solid #B9C1D0;border-radius:6px;padding:10px 12px;font-size:15px;font-family:'Roboto',sans-serif;background:#fff}
  .frow{display:grid;grid-template-columns:1fr 1fr;gap:0 12px}
  .formcard .btn{width:100%;margin-top:16px}
  .after{font-size:12.5px;color:var(--muted);margin-top:10px;text-align:center}

  section.block{padding:48px 0}
  section.alt{background:var(--bg-alt)}
  .lede{max-width:76ch}

  .split{display:grid;grid-template-columns:1.2fr .8fr;gap:36px;align-items:start}
  .split figure{border-radius:10px;overflow:hidden;box-shadow:0 8px 24px rgba(19,32,58,.12)}
  .split figcaption{font-size:12.5px;color:var(--muted);padding:8px 4px 0}
  .split.nophoto{grid-template-columns:1fr}
  .split.nophoto .lede,.split.nophoto p{max-width:82ch}

  .svcgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
  .svcgrid a{display:block;background:var(--navy);color:#fff;text-decoration:none;text-align:center;font-family:'Oswald',sans-serif;font-size:17px;font-weight:600;padding:24px 14px;border-radius:10px;border-bottom:4px solid var(--orange)}
  .svcgrid a:hover{background:var(--navy-deep)}
  .svcgrid span{display:block;font-family:'Roboto',sans-serif;font-size:12px;font-weight:400;color:#C9D3E6;margin-top:5px}

  .hoods{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
  .hoods li{background:#fff;border:1px solid var(--line);border-left:4px solid var(--orange);border-radius:6px;padding:10px 14px;font-size:14.5px}
  .hoods strong{color:var(--navy);display:block}
  .hoods span{color:var(--muted);font-size:13px}

  .attic{background:#fff;border:1px solid var(--line);border-left:5px solid var(--navy);border-radius:8px;padding:22px 24px}
  .attic h2{font-size:24px}
  .attic p:last-child{margin-bottom:0}

  .steps{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;counter-reset:step}
  .step{background:#fff;border:1px solid var(--line);border-top:4px solid var(--orange);border-radius:10px;padding:20px 18px;text-align:center}
  .step::before{counter-increment:step;content:counter(step);display:inline-flex;width:44px;height:44px;border-radius:50%;background:var(--navy);color:#fff;font-family:'Oswald',sans-serif;font-size:20px;font-weight:700;align-items:center;justify-content:center;margin-bottom:12px}
  .step p{font-size:14.5px;margin:0;color:var(--muted)}
  .step strong{display:block;color:var(--navy);font-family:'Oswald',sans-serif;font-size:16px;margin-bottom:4px}

  .faq details{background:#fff;border:1px solid var(--line);border-radius:8px;margin-bottom:10px;overflow:hidden}
  .faq summary{cursor:pointer;padding:15px 18px;font-family:'Oswald',sans-serif;font-weight:600;font-size:16.5px;color:var(--navy);list-style:none;display:flex;justify-content:space-between;gap:12px}
  .faq summary::-webkit-details-marker{display:none}
  .faq summary::after{content:"+";color:var(--orange);font-size:22px;line-height:1}
  .faq details[open] summary::after{content:"–"}
  .faq .a{padding:0 18px 15px;font-size:15px;color:var(--muted)}

  .cta-final{background:linear-gradient(100deg, rgba(19,32,58,.94), rgba(27,42,74,.88)),url('__VAN__') center 60%/cover no-repeat;color:#fff;text-align:center;padding:56px 20px}
  .cta-final h2{color:#fff;font-size:32px}
  .cta-final p{color:#D5DDEC;max-width:62ch;margin:0 auto 22px}

  .maps2{display:grid;grid-template-columns:1fr 1fr;gap:24px}
  .mapcard{background:#fff;border:1px solid var(--line);border-radius:10px;overflow:hidden;box-shadow:0 4px 16px rgba(19,32,58,.07)}
  .mapcard h3{background:var(--navy);color:#fff;font-size:16px;letter-spacing:.03em;padding:12px 16px;margin:0}
  .mapcard iframe{width:100%;height:300px;border:0;display:block}
  .mapcard .mtxt{padding:14px 16px;font-size:14px;color:var(--muted)}
  .mapcard .mtxt strong{color:var(--navy)}

  .citygrid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
  .citygrid a{display:block;background:#fff;border:1px solid var(--line);border-top:4px solid var(--orange);border-radius:8px;padding:16px 18px;text-decoration:none;color:var(--ink)}
  .citygrid a:hover{border-color:var(--navy)}
  .citygrid strong{display:block;font-family:'Oswald',sans-serif;font-size:18px;color:var(--navy);margin-bottom:4px}
  .citygrid span{font-size:13.5px;color:var(--muted)}
  .group{margin-bottom:30px}
  .group h3{font-size:19px;margin-bottom:6px}
  .group > p{font-size:15px;color:var(--muted);max-width:82ch}

  .countycards{display:grid;grid-template-columns:1fr 1fr;gap:22px}
  .countycard{background:#fff;border:1px solid var(--line);border-top:5px solid var(--orange);border-radius:10px;padding:24px}
  .countycard h3{font-size:24px}
  .countycard .phone{font-family:'Oswald',sans-serif;font-size:19px;margin-bottom:12px}
  .countycard .phone a{text-decoration:none;color:var(--orange-dark)}
  .countycard ul{list-style:none;columns:2;font-size:14.5px;margin-bottom:16px}
  .countycard li{margin-bottom:4px}

  .cluster{border-top:1px solid var(--line);padding:34px 0 44px}
  .cluster h3{font-size:17px;letter-spacing:.03em;margin-bottom:10px}
  .cluster .hublink{font-size:15px}

  @media(max-width:920px){
    .hero .wrap,.split,.maps2,.countycards{grid-template-columns:1fr}
    .steps,.svcgrid,.citygrid{grid-template-columns:1fr 1fr}
    .hoods{grid-template-columns:1fr}
    .hero h1{font-size:30px}
  }
  @media(max-width:560px){.frow{grid-template-columns:1fr}.steps,.svcgrid,.citygrid{grid-template-columns:1fr}.countycard ul{columns:1}}
""".replace("__VAN__", VAN)

BUSINESS_NODE_BASE = {
    "@type": "LocalBusiness",
    "@id": f"{BASE}/#business",
    "name": "On Point Wildlife Removal",
    "telephone": PHONE,
    "url": f"{BASE}/",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "4250 Dow Road, Suite #308",
        "addressLocality": "Melbourne",
        "addressRegion": "FL",
        "postalCode": "32934",
        "addressCountry": "US",
    },
    "foundingDate": "2015",
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"], "opens": "08:00", "closes": "16:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "08:00", "closes": "15:00"},
    ],
    # GBP and BBB profile URLs still to add (see README, open items).
    "sameAs": [
        "https://www.facebook.com/onpointwildlife",
        "https://www.instagram.com/onpointwildliferemoval/",
        "https://www.linkedin.com/company/on-point-wildlife/",
    ],
}


def strip_tags(s):
    import re
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def head(title, meta, canonical, header_comment, schema):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- ============================================================
{header_comment}
  ============================================================ -->
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(meta)}">
<link rel="canonical" href="{canonical}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&amp;family=Oswald:wght@500;600;700&amp;display=swap" rel="stylesheet">
<style>{CSS}</style>

<script type="application/ld+json">
{json.dumps(schema, indent=2, ensure_ascii=False)}
</script>
</head>
<body>
<!-- ====== PAGE CONTENT STARTS ====== -->
"""


def crumbs(items):
    lis = []
    for name, url in items:
        if url:
            lis.append(f'<li><a href="{url}">{html.escape(name)}</a></li>')
        else:
            lis.append(f'<li aria-current="page">{html.escape(name)}</li>')
    return f'''<nav class="crumbs" aria-label="Breadcrumb"><div class="wrap"><ol>{"".join(lis)}</ol></div></nav>
'''


def breadcrumb_node(page_url, items):
    out = []
    for i, (name, url) in enumerate(items, 1):
        n = {"@type": "ListItem", "position": i, "name": name}
        if url:
            n["item"] = url
        out.append(n)
    return {"@type": "BreadcrumbList", "@id": f"{page_url}#breadcrumb", "itemListElement": out}


def webpage_node(page_url, title):
    return {
        "@type": "WebPage",
        "@id": f"{page_url}#webpage",
        "url": page_url,
        "name": title,
        "isPartOf": {"@id": f"{BASE}/#website"},
        "about": {"@id": f"{BASE}/#business"},
        "dateModified": DATE_MODIFIED,
        "breadcrumb": {"@id": f"{page_url}#breadcrumb"},
    }


def faq_node(page_url, faqs):
    return {
        "@type": "FAQPage",
        "@id": f"{page_url}#faq",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
            for q, a in faqs
        ],
    }


def hero(h1, sub, answer_html, form_options, trust_extra=None):
    trust = [
        "FWC-Licensed Wildlife Operator — LW262514",
        "NWCOA Member",
        "BBB A+ Accredited",
        "1-Year Exclusion Warranty",
    ] + (trust_extra or [])
    trust_li = "\n        ".join(f"<li>{t}</li>" for t in trust)
    opts = "".join(f"<option>{o}</option>" for o in form_options)
    return f'''
<section class="hero">
  <div class="wrap">
    <div>
      <h1>{h1}</h1>
      <p class="sub">{sub}</p>

      <!-- <<UNIQUE PER CITY>> definitive local answer -->
      <div class="answer">
        <p style="margin:0">{answer_html}</p>
      </div>

      <div class="hero-ctas">
        <a class="btn" href="tel:{TEL}">Call {PHONE}</a>
        <a class="btn ghost" href="#lead-form">Request Free Inspection</a>
      </div>

      <div class="hero-contact">
        <span><a href="tel:{TEL}">{PHONE}</a> · Office M–Th 8am–4pm · Fri 8am–3pm · 24/7 emergency service</span>
      </div>

      <ul class="trust">
        {trust_li}
      </ul>
    </div>

    <div class="formcard" id="lead-form">
      <h2>Get Your Free Inspection</h2>
      <p class="fnote">Tell us what you're hearing — we'll tell you what it is.</p>
      <form action="/api/lead" method="post" data-lead-form>
        <input type="hidden" name="source_page" value="">
        <div class="hp" aria-hidden="true"><label for="f-company">Leave this field empty</label><input id="f-company" name="company_website" type="text" tabindex="-1" autocomplete="off"></div>
        <div class="frow">
          <div><label for="f-name">Name <span class="req" aria-hidden="true">*</span></label>
          <input id="f-name" name="name" type="text" autocomplete="name" required aria-required="true"></div>
          <div><label for="f-phone">Phone <span class="req" aria-hidden="true">*</span></label>
          <input id="f-phone" name="phone" type="tel" autocomplete="tel" required aria-required="true"></div>
        </div>
        <label for="f-type">Property type</label>
        <select id="f-type" name="type">{opts}</select>
        <label for="f-issue">What's going on?</label>
        <select id="f-issue" name="issue">
          <option>Noises in the attic or walls</option><option>Rats</option><option>Raccoons</option>
          <option>Squirrels</option><option>Bats</option><option>Animal in the attic — not sure what</option>
          <option>Dead animal</option><option>Prevention / sealing</option>
        </select>
        <button class="btn" type="submit">Send — Get My Free Inspection</button>
        <p class="form-status" role="status" aria-live="polite"></p>
        <p class="after">What happens next: we call you back, ask a few questions, and schedule your no-obligation inspection.</p>
      </form>
    </div>
  </div>
</section>
'''


PROCESS = '''
<section class="block alt" id="process">
  <div class="wrap">
    <h2>How It Works</h2>
    <div class="steps">
      <div class="step"><strong>Free Inspection</strong><p>Roof to foundation. We find every entry point and show you photos.</p></div>
      <div class="step"><strong>Humane Removal</strong><p>Trapping and removal — no poison, nothing left in your walls.</p></div>
      <div class="step"><strong>Full Exclusion</strong><p>Every gap sealed with chew-proof material.</p></div>
      <div class="step"><strong>Cleanup &amp; Warranty</strong><p>Attic sanitized and restored. Warranty in writing.</p></div>
    </div>
  </div>
</section>
'''


def faq_section(h2, faqs):
    items = []
    for i, (q, a) in enumerate(faqs):
        op = " open" if i == 0 else ""
        items.append(f'''    <details{op}>
      <summary>{html.escape(q)}</summary>
      <div class="a"><p>{a}</p></div>
    </details>''')
    return f'''
<section class="block faq" id="faq">
  <div class="wrap" style="max-width:840px">
    <h2>{h2}</h2>
{chr(10).join(items)}
  </div>
</section>
'''


OWNER = '''
<section class="block owner" id="owner">
  <div class="wrap owner-grid">
    <img src="/images/jerry-fine-raccoon-kits.webp" srcset="/images/jerry-fine-raccoon-kits-360.webp 360w, /images/jerry-fine-raccoon-kits.webp 560w" sizes="(max-width:760px) 70vw, 340px" width="560" height="803" loading="lazy" alt="Jerry Fine, owner of On Point Wildlife Removal, holding three baby raccoons in work gloves">
    <div>
      <p class="eyebrow">Locally owned since 2015</p>
      <h2>Meet Jerry Fine, Owner</h2>
      <p>Jerry Fine started On Point Wildlife Removal in Melbourne in 2015, and he still owns and runs it today. When you call, you're dealing with a local, owner-operated company, not a national franchise call center.</p>
      <ul>
        <li>FWC-licensed wildlife operator (LW262514)</li>
        <li>NWCOA member and BBB A+ accredited</li>
        <li>Every exclusion backed by a one-year written warranty</li>
      </ul>
    </div>
  </div>
</section>
'''


def cta(h2, text):
    return OWNER + f'''
<section class="cta-final">
  <h2>{h2}</h2>
  <p>{text}</p>
  <a class="btn" href="tel:{TEL}">Call {PHONE}</a>
</section>
'''


def maps(h2, map1_title, map1_q, map1_txt, map2_title, map2_q, map2_txt, z1=13, z2=13):
    return f'''
<section class="block alt" id="area-maps">
  <div class="wrap">
    <h2>{h2}</h2>
    <div class="maps2">
      <div class="mapcard">
        <h3>{map1_title}</h3>
        <iframe title="Map of {strip_tags(map1_title)}" loading="lazy"
          src="https://maps.google.com/maps?q={map1_q}&amp;z={z1}&amp;output=embed"></iframe>
        <div class="mtxt"><p style="margin:0">{map1_txt}</p></div>
      </div>
      <div class="mapcard">
        <h3>{map2_title}</h3>
        <iframe title="Map of {strip_tags(map2_title)}" loading="lazy"
          src="https://maps.google.com/maps?q={map2_q}&amp;z={z2}&amp;output=embed"></iframe>
        <div class="mtxt"><p style="margin:0">{map2_txt}</p></div>
      </div>
    </div>
  </div>
</section>
'''


FOOT = '''
<!-- ====== PAGE CONTENT ENDS ====== -->
</body>
</html>
'''
