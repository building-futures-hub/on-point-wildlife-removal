import os, html
from tpl import *

OUT = "../.gen"
os.makedirs(OUT, exist_ok=True)
SA = f"{BASE}/service-area/"
BREV = f"{BASE}/service-area/brevard-county/"
IRC = f"{BASE}/service-area/indian-river-county/"
IRC_PHONE, IRC_TEL = "(772) 242-0427", "7722420427"

BAT_FAQ = ("Can bats be removed any time of year?",
           "No. Florida protects bats during maternity season, April 16 through August 14, when flightless pups are in the roost. Exclusion isn't done during that window anywhere in the state. We can inspect and plan during the season, then exclude as soon as it ends.")
PRICING_FAQ = ("How does pricing work?",
               "Every property is different, so we quote after a free onsite inspection rather than over the phone. You receive an exact written price before any work begins. <a href=\"https://onpointwildlife.com/pricing/\">Here's how our pricing works</a>.")
WARRANTY_FAQ = ("Is the work warrantied?",
                "Yes. Our exclusion work carries a one-year warranty, provided in writing. If an animal gets back in through an area we sealed during that year, we come back and fix it.")

# ------------------------------------------------------------------ BREVARD COUNTY HUB
GROUPS = [
    ("The Melbourne Area — Our Home Base",
     "Our office is on Dow Road in Melbourne, and the mainland cities around it are the core of what we do. Housing here runs from established mid-century neighborhoods to brand-new subdivisions, often within a few miles of each other.",
     [("melbourne", "Melbourne", "Our home market — the office is here, at 4250 Dow Road"),
      ("palm-bay", "Palm Bay", "Brevard's largest city, with canal-lined neighborhoods and a wide mix of home ages"),
      ("west-melbourne", "West Melbourne", "The county's fastest-growing city — new construction at the edge of wildlife habitat"),
      ("melbourne-village", "Melbourne Village", "A wooded 1946 homesteading town where the canopy reaches every roof")]),
    ("North Mainland",
     "North of Melbourne along the Indian River, the communities range from newer and older planned developments to established riverfront towns — and the inspection is different in each.",
     [("viera", "Viera", "A newer planned community where construction gaps, not age, let animals in"),
      ("suntree", "Suntree", "An older master-planned golf community with tile roofs under mature oaks"),
      ("port-st-john", "Port St. John", "Established homes between US-1 and I-95, with mature landscaping and parkland"),
      ("rockledge", "Rockledge", "One of the county's older riverfront cities, with established homes and mature trees"),
      ("palm-shores", "Palm Shores", "A small riverfront town on US-1 between Melbourne and Suntree")]),
    ("The Beachside — Barrier Island Towns",
     "Across the Indian River and Banana River, the barrier island towns share salt air that wears down vent screening and flashing over time. Beyond that, each town is its own story.",
     [("cape-canaveral", "Cape Canaveral", "A small, densely built city between Port Canaveral and Cocoa Beach"),
      ("cocoa-beach", "Cocoa Beach", "1960s space-boom housing now sixty years into salt-air exposure"),
      ("satellite-beach", "Satellite Beach", "Closely built one-story homes from the late-1950s aerospace housing rush"),
      ("indian-harbour-beach", "Indian Harbour Beach", "A planned 1950s city built around canals — and the raccoons that travel them"),
      ("indialantic", "Indialantic", "Platted in 1916, with homes from nearly every era of beachside building")]),
    ("Merritt Island — Between the Rivers",
     "Merritt Island sits between the Indian River and the Banana River, cut through by canals and creeks, with citrus history in its backyards.",
     [("merritt-island", "Merritt Island", "Canal and river frontage, plus fruit trees that draw roof rats")]),
    ("Rural South Brevard",
     "South of Palm Bay, the towns chose to stay rural. Wildlife is part of the landscape here; our job is keeping it out of the house.",
     [("grant-valkaria", "Grant-Valkaria", "Brevard's newest town — a riverfront fishing village and inland acreage"),
      ("malabar", "Malabar", "Rural and horse properties beside the Malabar Scrub Sanctuary")]),
]


def city_cards(cards):
    return "\n".join(
        f'        <a href="{BASE}/service-area/{s}/"><strong>Wildlife Removal in {n}</strong><span>{d}</span></a>'
        for s, n, d in cards)


def brevard():
    url = BREV
    title = "Wildlife Removal in Brevard County, FL | On Point Wildlife"
    meta = "Rat, raccoon, squirrel and bat removal across Brevard County, FL — 17 communities, Port St. John to Malabar. FWC-licensed. Call (321) 622-2225."
    items = [("Home", f"{BASE}/"), ("Service Area", SA), ("Brevard County", None)]
    faqs = [
        ("Which parts of Brevard County do you serve?",
         "We have dedicated pages for seventeen Brevard communities: Melbourne, Palm Bay, West Melbourne, Melbourne Village, Viera, Suntree, Port St. John, Rockledge, Palm Shores, Merritt Island, Cape Canaveral, Cocoa Beach, Satellite Beach, Indian Harbour Beach, Indialantic, Grant-Valkaria, and Malabar. If you're not sure whether we cover your address, call and ask."),
        ("What phone number should I call in Brevard County?",
         f"Call {PHONE} anywhere in Brevard County. Our office is at 4250 Dow Road, Suite #308, in Melbourne."),
        ("What animals do you handle?",
         "We specialize in animals that get into homes and other buildings: roof rats, raccoons, squirrels, and bats, along with the attic cleanup and restoration that often follows. We handle the removal, seal the entry points, and restore the attic with our own crew."),
        ("Do beachside homes need different work than mainland homes?",
         "Often, yes. On the barrier island, salt air wears down vent screening, soffit fasteners, and flashing faster than it does inland, so homes that were sealed years ago can open up again. Each of our beachside town pages explains what that looks like for the housing in that town."),
        BAT_FAQ,
        WARRANTY_FAQ,
        PRICING_FAQ,
    ]
    biz = dict(BUSINESS_NODE_BASE)
    biz["areaServed"] = {"@type": "AdministrativeArea", "name": "Brevard County, Florida",
                         "sameAs": "https://en.wikipedia.org/wiki/Brevard_County,_Florida"}
    schema = {"@context": "https://schema.org", "@graph": [
        webpage_node(url, title), breadcrumb_node(url, items), biz, faq_node(url, faqs)]}
    comment = """  ON POINT WILDLIFE — REGIONAL / COUNTY HUB v1.2
  CONTENT-ONLY · Elementor Full Width · Column Gap → No Gap
  BUILD: Brevard County hub  ·  Canonical: /service-area/brevard-county/
  Mirror of the Indian River County hub. Links UP to /service-area/ and
  DOWN to all 17 Brevard city pages. Every Brevard city page links up here.
  IMAGE RULE: real job photos only, never AI-generated or stock."""

    answer = ("On Point Wildlife Removal serves <strong>Brevard County from our office in Melbourne</strong>, with dedicated pages for seventeen communities from Port St. John and Cape Canaveral south to Grant-Valkaria and Malabar, and from the mainland across to the barrier island. "
              "We remove <strong>rats, raccoons, squirrels, and bats</strong> from homes and buildings, seal every entry point, restore damaged attics with our own crew, and put a <strong>one-year exclusion warranty</strong> in writing.")

    groups_html = "\n".join(f'''      <div class="group">
        <h3>{g}</h3>
        <p>{d}</p>
        <div class="citygrid">
{city_cards(c)}
        </div>
      </div>''' for g, d, c in GROUPS)

    b = head(title, meta, url, comment, schema)
    b += crumbs(items)
    b += hero("Wildlife Removal in Brevard County, FL",
              "Rats · Raccoons · Squirrels · Bats — Humane Removal &amp; Full Exclusion",
              answer, ["Single-family home", "Condo or townhome", "Rental property", "Commercial"])
    b += f'''
<section class="block" id="county">
  <div class="wrap split nophoto">
    <div>
      <h2>One County, Four Very Different Kinds of Wildlife Problem</h2>
      <p class="lede">Brevard County runs more than seventy miles along the Atlantic coast, and the same animal can be a completely different problem depending on where the house sits. A roof rat in a sixty-year-old Cocoa Beach cottage, a squirrel in a brand-new West Melbourne subdivision, and a raccoon on a Malabar horse property each get in a different way — so the inspection has to start from the house and the place, not a checklist.</p>
      <p><strong>The mainland around Melbourne</strong> mixes established mid-century neighborhoods with fast-growing new communities. In older homes we find aging vents and soffits; in newer ones we find construction gaps at roof returns and around penetrations, plus wildlife displaced by land clearing next door.</p>
      <p><strong>The barrier island</strong> adds salt air. Vent screening, fasteners, and flashing corrode faster on the beachside than inland, so a home sealed years ago can open up on its own. Much of the island's housing also went up quickly during the space program's growth in the late 1950s and 1960s, and those components are now more than half a century old.</p>
      <p><strong>Riverfront and canal homes</strong> — along the Indian River, the Banana River, and the canals that cut through Merritt Island, Indian Harbour Beach, Cocoa Beach, and Palm Bay — sit on routes raccoons use to travel the water's edge.</p>
      <p><strong>Rural south Brevard</strong> is wildlife country by choice. In Grant-Valkaria and Malabar, the goal isn't to clear animals from the land; it's to keep them out of the house.</p>
    </div>
  </div>
</section>

<section class="block alt" id="cities">
  <div class="wrap">
    <h2>Brevard County Cities We Serve</h2>
{groups_html}
      <p style="font-size:15px;color:var(--muted)">Further south, we cover Vero Beach, Sebastian, and Fellsmere through our <a href="{IRC}">Indian River County service area</a>.</p>
  </div>
</section>

<section class="block" id="attic">
  <div class="wrap">
    <div class="attic">
      <h2>Animals in the Attic, Anywhere in Brevard</h2>
      <p>Most of our calls start with a sound overhead — scratching at dusk, running at night, something heavier moving after dark. Whatever city you're in, our <a href="{BASE}/attic-animal-removal/">guide to animals in the attic</a> explains what those sounds usually mean and what happens next. When an animal has damaged or contaminated the attic, we remove the insulation, sanitize the space, and restore it ourselves rather than handing it off to a subcontractor.</p>
    </div>
  </div>
</section>
'''
    b += PROCESS
    b += faq_section("Brevard County Wildlife Removal FAQs", faqs)
    b += cta("Hearing Something in the Attic?",
             "Free, no-obligation inspection anywhere in Brevard County. We'll identify the animal, show you the entry point, and put the recommended exclusion work and warranty in writing.")
    b += maps("Brevard County, Florida",
              "Brevard County — Our Service Area", "Brevard+County%2C+FL",
              "<strong>We serve Brevard County</strong> from Port St. John and Cape Canaveral south to Grant-Valkaria and Malabar, mainland and beachside. Our office is at 4250 Dow Road, Suite #308, Melbourne, FL 32934.",
              "Our Office in Melbourne", "On+Point+Wildlife+Removal%2C+4250+Dow+Rd+Melbourne+FL+32934",
              "<strong>On Point Wildlife Removal</strong><br>4250 Dow Road, Suite #308<br>Melbourne, FL 32934<br>" + f'<a href="tel:{TEL}">{PHONE}</a> · Office M–Th 8am–4pm · Fri 8am–3pm · 24/7 emergency service',
              z1=9, z2=15)
    b += f'''
<section class="cluster">
  <div class="wrap">
    <h3>Our Service Area</h3>
    <p class="hublink">Brevard County is one of the two counties in our <a href="{SA}">Brevard and Indian River County service area</a>.</p>
  </div>
</section>
'''
    b += FOOT
    fn = f"{OUT}/onpoint-service-area-brevard-county.html"
    open(fn, "w").write(b)
    return fn


# ------------------------------------------------------------------ /service-area/ HUB
def service_area():
    url = SA
    title = "Service Area: Brevard & Indian River County | On Point Wildlife"
    meta = "On Point Wildlife Removal serves Brevard and Indian River County, FL — rats, raccoons, squirrels, bats. Find your city and call for a free inspection."
    items = [("Home", f"{BASE}/"), ("Service Area", None)]
    faqs = [
        ("What area do you serve?",
         "Brevard County and Indian River County, Florida. In Brevard we serve seventeen communities from Port St. John and Cape Canaveral south to Grant-Valkaria and Malabar. In Indian River County we serve Vero Beach, Sebastian, and Fellsmere."),
        ("Which number should I call?",
         f"In Brevard County, call {PHONE}. In Indian River County, call {IRC_PHONE}. Both reach On Point Wildlife Removal."),
        ("Where is your office?",
         "4250 Dow Road, Suite #308, Melbourne, FL 32934. We come to you — inspections and work happen at your property."),
        ("What credentials do you hold?",
         "On Point Wildlife Removal is a Florida Fish and Wildlife Conservation Commission (FWC) licensed wildlife operator, license LW262514. We're members of the National Wildlife Control Operators Association (NWCOA), and BBB A+ accredited."),
        WARRANTY_FAQ,
        PRICING_FAQ,
    ]
    biz = dict(BUSINESS_NODE_BASE)
    biz["areaServed"] = [
        {"@type": "AdministrativeArea", "name": "Brevard County, Florida",
         "sameAs": "https://en.wikipedia.org/wiki/Brevard_County,_Florida"},
        {"@type": "AdministrativeArea", "name": "Indian River County, Florida",
         "sameAs": "https://en.wikipedia.org/wiki/Indian_River_County,_Florida"},
    ]
    schema = {"@context": "https://schema.org", "@graph": [
        webpage_node(url, title), breadcrumb_node(url, items), biz, faq_node(url, faqs)]}
    comment = """  ON POINT WILDLIFE — SERVICE AREA ROOT HUB (rewrite) v1.2
  CONTENT-ONLY · Elementor Full Width · Column Gap → No Gap
  BUILD: /service-area/  ·  Replaces the current service area page.
  Routes DOWN to the two county hubs only; county hubs route to cities.
  City names here are plain text on purpose (silo: root → county → city).
  IMAGE RULE: real job photos only, never AI-generated or stock."""
    answer = ("On Point Wildlife Removal serves <strong>Brevard County and Indian River County, Florida</strong>, from our office in Melbourne. "
              "In Brevard, call <strong>(321) 622-2225</strong>; in Indian River County, call <strong>(772) 242-0427</strong>. "
              "We remove rats, raccoons, squirrels, and bats from homes and buildings, seal every entry point, restore damaged attics with our own crew, and warranty the exclusion work in writing for one year.")

    b = head(title, meta, url, comment, schema)
    b += crumbs(items)
    b += hero("Our Service Area: Brevard &amp; Indian River County, FL",
              "Find your city — then call the number for your county",
              answer, ["Single-family home", "Condo or townhome", "Rental property", "Commercial"])
    b += f'''
<section class="block" id="counties">
  <div class="wrap">
    <h2>Choose Your County</h2>
    <div class="countycards">
      <div class="countycard">
        <h3>Brevard County</h3>
        <p class="phone"><a href="tel:{TEL}">{PHONE}</a></p>
        <p>Our home county. The office is in Melbourne, and we work from Port St. John and Cape Canaveral south through the rural towns of Grant-Valkaria and Malabar, on the mainland and across the barrier island.</p>
        <ul>
          <li>Melbourne</li><li>Palm Bay</li><li>West Melbourne</li><li>Melbourne Village</li>
          <li>Viera</li><li>Suntree</li><li>Port St. John</li><li>Rockledge</li><li>Palm Shores</li>
          <li>Merritt Island</li><li>Cape Canaveral</li><li>Cocoa Beach</li>
          <li>Satellite Beach</li><li>Indian Harbour Beach</li><li>Indialantic</li>
          <li>Grant-Valkaria</li><li>Malabar</li>
        </ul>
        <a class="btn" href="{BREV}">Brevard County Service Area</a>
      </div>
      <div class="countycard">
        <h3>Indian River County</h3>
        <p class="phone"><a href="tel:{IRC_TEL}">{IRC_PHONE}</a></p>
        <p>South of the county line, we serve the Treasure Coast communities of Indian River County, from the riverfront city of Sebastian to Vero Beach and the agricultural town of Fellsmere.</p>
        <ul>
          <li>Vero Beach</li><li>Sebastian</li><li>Fellsmere</li>
        </ul>
        <a class="btn" href="{IRC}">Indian River County Service Area</a>
      </div>
    </div>
  </div>
</section>

<section class="block alt" id="what-we-do">
  <div class="wrap split nophoto">
    <div>
      <h2>What We Do Across Both Counties</h2>
      <p class="lede">We specialize in wildlife that gets into homes and buildings on Florida's Space Coast and Treasure Coast: <strong>roof rats, raccoons, squirrels, and bats</strong>, and the attic damage they leave behind.</p>
      <p>Every job starts with a free inspection of the whole structure, roof to foundation, so we find every entry point rather than just the one you noticed. We remove the animal humanely, seal the house with chew-proof material, and, if the attic has been contaminated or damaged, remove the insulation, sanitize, and restore it with our own crew.</p>
      <p>Bat work follows Florida's maternity season rules: from April 16 through August 14, flightless pups are in the roost and exclusion isn't done. We'll still inspect and plan during that window.</p>
      <p>If you're hearing something and aren't sure what it is, our <a href="{BASE}/attic-animal-removal/">guide to animals in the attic</a> is a good place to start.</p>
    </div>
  </div>
</section>
'''
    b += PROCESS
    b += faq_section("Service Area FAQs", faqs)
    b += cta("Not Sure Which Page Is Yours?",
             f"Call and tell us your address. In Brevard County: {PHONE}. In Indian River County: {IRC_PHONE}. Free, no-obligation inspection either way.")
    b += maps("Where We Work",
              "Brevard &amp; Indian River County", "Brevard+County+and+Indian+River+County%2C+FL",
              "<strong>We serve Brevard County and Indian River County</strong>, from Port St. John and the Brevard beachside south through Vero Beach and Fellsmere.",
              "Our Office in Melbourne", "On+Point+Wildlife+Removal%2C+4250+Dow+Rd+Melbourne+FL+32934",
              "<strong>On Point Wildlife Removal</strong><br>4250 Dow Road, Suite #308<br>Melbourne, FL 32934<br>" + f'<a href="tel:{TEL}">{PHONE}</a> · Office M–Th 8am–4pm · Fri 8am–3pm · 24/7 emergency service',
              z1=8, z2=15)
    b += FOOT
    fn = f"{OUT}/onpoint-service-area-hub.html"
    open(fn, "w").write(b)
    return fn


if __name__ == "__main__":
    print(brevard()); print(service_area())
