import os
from tpl import *
from cities import CITIES

OUT = "../.gen"
os.makedirs(OUT, exist_ok=True)

HUB = f"{BASE}/service-area/brevard-county/"

SPECIES = [
    ("rat-removal", "Rat Removal", "Roof rats in attics — removal, exclusion, cleanup"),
    ("raccoon-removal", "Raccoon Removal", "Humane removal &amp; entry repair"),
    ("squirrel-removal", "Squirrel Removal", "Attic exclusion &amp; prevention"),
    ("bat-removal", "Bat Removal", "FWC-compliant exclusion &amp; guano cleanup"),
]


def build(c):
    url = f"{BASE}/service-area/{c['slug']}/"
    name = c["name"]
    items = [("Home", f"{BASE}/"), ("Service Area", f"{BASE}/service-area/"),
             ("Brevard County", HUB), (name, None)]
    biz = dict(BUSINESS_NODE_BASE)
    biz["areaServed"] = {
        "@type": "City", "name": name,
        "containedInPlace": {"@type": "AdministrativeArea", "name": "Brevard County, Florida"},
        "sameAs": c["wiki"],
    }
    schema = {"@context": "https://schema.org", "@graph": [
        webpage_node(url, c["title"]), breadcrumb_node(url, items), biz, faq_node(url, c["faqs"])]}

    comment = f"""  ON POINT WILDLIFE — SERVICE AREA PAGE (city) v1.2
  CONTENT-ONLY · Elementor Full Width · Column Gap → No Gap
  BUILD: {name}  ·  Canonical: /service-area/{c['slug']}/

  LINK MODEL (v1.2): NO city-to-city sibling links. Page links UP to
  the Brevard County hub. {name} is a smaller town, so it gets NO
  service-in-city child pages: the services grid points at the species
  hubs, and attic coverage lives in the attic section on this page,
  linking up to the attic hub. Confirm the four species-hub slugs
  match the rebuilt site before publishing.

  IMAGE RULE: real job photos only, never AI-generated or stock.
  Hero background = the real On Point van photo (site-wide decision)."""

    hoods = "\n".join(
        f'      <li><strong>{h}</strong><span>{d}</span></li>' for h, d in c["hoods"])
    local = "\n".join(
        (f'      <p class="lede">{p}</p>' if i == 0 else f'      <p>{p}</p>')
        for i, p in enumerate(c["local"]))
    attic_h, attic_ps = c["attic"]
    attic = "\n".join(f"      <p>{p}</p>" for p in attic_ps)
    svc = "\n".join(
        f'      <a href="{BASE}/{s}/">{t}<span>{d}</span></a>' for s, t, d in SPECIES)

    body = head(c["title"], c["meta"], url, comment, schema)
    body += crumbs(items)
    body += hero(f"Wildlife Removal in {name}, FL",
                 "Rats · Raccoons · Squirrels · Bats — Humane Removal &amp; Full Exclusion",
                 c["answer"], c["form"])
    body += f'''
<!-- <<UNIQUE PER CITY>> local story.
     PHOTO: add a <figure> and drop "nophoto" when a real {name} job photo exists. -->
<section class="block" id="local">
  <div class="wrap split nophoto">
    <div>
      <h2>{c["local_h2"]}</h2>
{local}
    </div>
  </div>
</section>

<!-- <<UNIQUE PER CITY>> areas served — confirm against real job history before publish -->
<section class="block alt" id="neighborhoods">
  <div class="wrap">
    <h2>{name} Areas We Serve</h2>
    <ul class="hoods">
{hoods}
    </ul>
  </div>
</section>

<section class="block" id="services">
  <div class="wrap">
    <h2>Wildlife Removal Services in {name}</h2>
    <div class="svcgrid">
{svc}
    </div>
  </div>
</section>

<!-- <<UNIQUE PER CITY>> attic section — links up to the attic hub -->
<section class="block alt" id="attic">
  <div class="wrap">
    <div class="attic">
      <h2>{attic_h}</h2>
{attic}
    </div>
  </div>
</section>
'''
    body += PROCESS
    body += faq_section(f"{name} Wildlife Removal FAQs", c["faqs"])
    body += cta("Hearing Something in the Attic?", c["cta"])
    body += maps(f"In and Around {name}, Florida",
                 f"{name}, FL — Our Service Area", c["map1_q"], c["map1_txt"],
                 c["map2_title"], c["map2_q"], c["map2_txt"])
    body += f'''
<section class="cluster">
  <div class="wrap">
    <h3>Our Service Area</h3>
    <p class="hublink">{name} is part of our <a href="{HUB}">Brevard County service area</a>.</p>
  </div>
</section>
'''
    body += FOOT
    fn = f"{OUT}/onpoint-service-area-{c['slug']}.html"
    open(fn, "w").write(body)
    return fn


if __name__ == "__main__":
    for c in CITIES:
        print(build(c))
