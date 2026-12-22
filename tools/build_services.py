"""Builds the six service pages (four species hubs + attic pillars 2 and 3)
into ../.gen, in the same format as the city and hub builders."""
import os
from tpl import *
from services import SERVICES

OUT = "../.gen"
os.makedirs(OUT, exist_ok=True)

COUNTIES = [
    {"@type": "AdministrativeArea", "name": "Brevard County, Florida",
     "sameAs": "https://en.wikipedia.org/wiki/Brevard_County,_Florida"},
    {"@type": "AdministrativeArea", "name": "Indian River County, Florida",
     "sameAs": "https://en.wikipedia.org/wiki/Indian_River_County,_Florida"},
]
FORM = ["Single-family home", "Condo / townhome", "Mobile / manufactured home", "Other"]

RELATED = {
    "species": [("attic-wildlife-removal", "Attic Wildlife Removal"), ("attic-restoration", "Attic Restoration")],
    "attic": [("rat-removal", "Rat Removal"), ("raccoon-removal", "Raccoon Removal"),
              ("squirrel-removal", "Squirrel Removal"), ("bat-removal", "Bat Removal")],
}


def build(s):
    url = f"{BASE}/{s['slug']}/"
    items = [("Home", f"{BASE}/"), (s["name"], None)]
    biz = dict(BUSINESS_NODE_BASE)
    biz["areaServed"] = COUNTIES
    service = {
        "@type": "Service", "@id": f"{url}#service", "name": s["name"],
        "serviceType": s["name"], "provider": {"@id": f"{BASE}/#business"},
        "areaServed": COUNTIES, "description": s["meta"],
    }
    wp = webpage_node(url, s["title"])
    wp["about"] = {"@id": f"{url}#service"}
    wp["mentions"] = {"@type": "Thing", "name": s["thing"], "sameAs": s["wiki"]}
    schema = {"@context": "https://schema.org", "@graph": [
        wp, breadcrumb_node(url, items), biz, service, faq_node(url, s["faqs"])]}

    sections = []
    for i, (h2, ps) in enumerate(s["sections"]):
        alt = " alt" if i % 2 else ""
        body = "\n".join(
            (f'      <p class="lede">{p}</p>' if j == 0 else f'      <p>{p}</p>') for j, p in enumerate(ps))
        sections.append(f'''
<section class="block{alt}">
  <div class="wrap split nophoto">
    <div>
      <h2>{h2}</h2>
{body}
    </div>
  </div>
</section>
''')
    if s.get("compare"):
        c = s["compare"]
        alt = " alt" if len(s["sections"]) % 2 else ""
        cards = "\n".join(
            f'''      <figure class="ratcard">
        <img src="{src}" width="{w}" height="{h}" alt="{a}" loading="lazy">
        <figcaption>{cap}</figcaption>
      </figure>''' for src, w, h, a, cap in c["cards"])
        sections.append(f'''
<section class="block{alt}" id="rat-or-woodrat">
  <div class="wrap">
    <h2>{c["h2"]}</h2>
    <p class="lede">{c["intro"]}</p>
    <div class="ratcompare">
{cards}
    </div>
    <p>{c["outro"]}</p>
  </div>
</section>
''')
    related = "\n".join(f'      <a href="{BASE}/{sl}/">{t}</a>' for sl, t in RELATED[s["kind"]])

    page = head(s["title"], s["meta"], url, f"  ON POINT WILDLIFE: SERVICE PAGE {s['slug']}", schema)
    page += crumbs(items)
    page += hero(s["h1"], s["sub"], s["answer"], FORM)
    page += "".join(sections)
    page += PROCESS
    page += faq_section(f"{s['name']} FAQs", s["faqs"])
    page += cta("Call for a Free Inspection", s["cta"])
    page += f'''
<section class="cluster">
  <div class="wrap">
    <h3>Related Services</h3>
    <div class="related">
{related}
    </div>
    <p class="hublink">We serve homes across <a href="{BASE}/service-area/brevard-county/">Brevard County</a> and <a href="{BASE}/service-area/indian-river-county/">Indian River County</a>.</p>
  </div>
</section>
'''
    page += FOOT
    fn = f"{OUT}/onpoint-service-{s['slug']}.html"
    open(fn, "w").write(page)
    return fn


if __name__ == "__main__":
    for s in SERVICES:
        print(build(s))
