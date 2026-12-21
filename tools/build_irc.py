"""Indian River County hub. Mirrors the Brevard County hub in build_hubs.py.
Copy lives in irc_content.py (with its sources and items for Jerry to confirm)."""
import os
from tpl import *
from build_hubs import SA, BREV, IRC, IRC_PHONE, IRC_TEL, BAT_FAQ, WARRANTY_FAQ, PRICING_FAQ
import irc_content as K

OUT = "../.gen"
os.makedirs(OUT, exist_ok=True)


def city_cards(cards):
    # Plain cards until the Vero Beach, Sebastian and Fellsmere pages exist; then make them links.
    return "\n".join(
        f'          <div class="citycard"><strong>Wildlife Removal in {n}</strong><span>{d}</span></div>'
        for s, n, d in cards)


def irc():
    url = IRC
    items = [("Home", f"{BASE}/"), ("Service Area", SA), ("Indian River County", None)]
    faqs = list(K.FAQS) + [BAT_FAQ, WARRANTY_FAQ, PRICING_FAQ]
    biz = dict(BUSINESS_NODE_BASE)
    biz["areaServed"] = {"@type": "AdministrativeArea", "name": "Indian River County, Florida",
                         "sameAs": "https://en.wikipedia.org/wiki/Indian_River_County,_Florida"}
    schema = {"@context": "https://schema.org", "@graph": [
        webpage_node(url, K.TITLE), breadcrumb_node(url, items), biz, faq_node(url, faqs)]}
    comment = """  ON POINT WILDLIFE — REGIONAL / COUNTY HUB v1.2
  BUILD: Indian River County hub  ·  Canonical: /service-area/indian-river-county/
  Mirror of the Brevard County hub. City cards are plain text until the
  Vero Beach, Sebastian and Fellsmere pages are built.
  IMAGE RULE: real job photos only, never AI-generated or stock."""

    paras = "\n".join((f'      <p class="lede">{p}</p>' if i == 0 else f'      <p>{p}</p>')
                      for i, p in enumerate(K.COUNTY_PARAS))
    groups = []
    for g, d, cards in K.GROUPS:
        groups.append(f'''      <div class="group">
        <h3>{g}</h3>
        <p>{d}</p>
        <div class="citygrid">
{city_cards(cards)}
        </div>
      </div>''')
    groups_html = "\n".join(groups)

    b = head(K.TITLE, K.META, url, comment, schema)
    b += crumbs(items)
    b += hero("Wildlife Removal in Indian River County, FL",
              "Rats · Raccoons · Squirrels · Bats — Humane Removal &amp; Full Exclusion",
              K.ANSWER, ["Single-family home", "Condo or townhome", "Rental property", "Commercial"])
    b += f'''
<section class="block" id="county">
  <div class="wrap split nophoto">
    <div>
      <h2>{K.COUNTY_H2}</h2>
{paras}
    </div>
  </div>
</section>

<section class="block alt" id="cities">
  <div class="wrap">
    <h2>Indian River County Communities We Serve</h2>
{groups_html}
      <p style="font-size:15px;color:var(--muted)">Further north, we cover seventeen communities through our <a href="{BREV}">Brevard County service area</a>.</p>
  </div>
</section>

<section class="block" id="attic">
  <div class="wrap">
    <div class="attic">
      <h2>Animals in the Attic, Anywhere in Indian River County</h2>
      <p>{K.ATTIC_P}</p>
    </div>
  </div>
</section>
'''
    b += PROCESS
    b += faq_section("Indian River County Wildlife Removal FAQs", faqs)
    b += cta("Hearing Something in the Attic?", K.CTA).replace(
        f'<a class="btn" href="tel:{TEL}">Call {PHONE}</a>',
        f'<a class="btn" href="tel:{IRC_TEL}">Call {IRC_PHONE}</a>')
    b += maps("Indian River County, Florida",
              "Indian River County — Our Service Area", "Indian+River+County%2C+FL", K.MAP1_TXT,
              "Our Office in Melbourne", "On+Point+Wildlife+Removal%2C+4250+Dow+Rd+Melbourne+FL+32934",
              "<strong>On Point Wildlife Removal</strong><br>4250 Dow Road, Suite #308<br>Melbourne, FL 32934<br>"
              + f'Indian River County: <a href="tel:{IRC_TEL}">{IRC_PHONE}</a> · Office M–Th 8am–4pm · Fri 8am–3pm · 24/7 emergency service',
              z1=10, z2=15)
    b += f'''
<section class="cluster">
  <div class="wrap">
    <h3>Our Service Area</h3>
    <p class="hublink">Indian River County is one of the two counties in our <a href="{SA}">Brevard and Indian River County service area</a>.</p>
  </div>
</section>
'''
    b += FOOT
    fn = f"{OUT}/onpoint-service-area-indian-river-county.html"
    open(fn, "w").write(b)
    return fn


if __name__ == "__main__":
    print(irc())
