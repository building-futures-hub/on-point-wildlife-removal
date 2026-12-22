"""Builds the company pages: /about/, /contact/, /pricing/ and the attic
guide at /attic-animal-removal/. Same format as the other builders.

Sources: Jerry's own About and Pricing pages on the WordPress site (Dec 2026),
the Client Brand Profile, and the settled rules in docs/BUILD_NOTES.md.
Rules: no prices, no insurance claim, no trapping language, no DIY
instruction, no response-time claims, warranty one year, bats April 16 -
August 14. The email address appears on /contact/ only."""
import os
from tpl import *

OUT = "../.gen"
os.makedirs(OUT, exist_ok=True)

IRC_PHONE, IRC_TEL = "(772) 242-0427", "7722420427"
FORM = ["Single-family home", "Condo or townhome", "Rental property", "Commercial"]
COUNTIES = [
    {"@type": "AdministrativeArea", "name": "Brevard County, Florida",
     "sameAs": "https://en.wikipedia.org/wiki/Brevard_County,_Florida"},
    {"@type": "AdministrativeArea", "name": "Indian River County, Florida",
     "sameAs": "https://en.wikipedia.org/wiki/Indian_River_County,_Florida"},
]
HOURS = "Office M–Th 8am–4pm · Fri 8am–3pm · 24/7 emergency service"
OFFICE_Q = "On+Point+Wildlife+Removal%2C+4250+Dow+Rd+Melbourne+FL+32934"

BAT_FAQ = ("Can bats be removed any time of year?",
           "No. Florida protects bats during maternity season, April 16 through August 14, when flightless pups are in the roost. Exclusion isn't done during that window. We can inspect and plan during the season, then exclude as soon as it ends.")
WARRANTY_FAQ = ("Is the work warrantied?",
                "Yes. Our exclusion work carries a one-year warranty, provided in writing. If an animal gets back in through an area we sealed during that year, we come back and fix it.")


def schema_for(url, title, items, faqs, page_type="WebPage"):
    wp = webpage_node(url, title)
    wp["@type"] = page_type
    biz = dict(BUSINESS_NODE_BASE)
    biz["areaServed"] = COUNTIES
    graph = [wp, breadcrumb_node(url, items), biz]
    if faqs:
        graph.append(faq_node(url, faqs))
    return {"@context": "https://schema.org", "@graph": graph}


def sections(rows):
    out = []
    for i, (h2, ps) in enumerate(rows):
        alt = " alt" if i % 2 else ""
        body = "\n".join((f'      <p class="lede">{p}</p>' if j == 0 else f'      <p>{p}</p>')
                         for j, p in enumerate(ps))
        out.append(f'''
<section class="block{alt}">
  <div class="wrap split nophoto">
    <div>
      <h2>{h2}</h2>
{body}
    </div>
  </div>
</section>
''')
    return "".join(out)


# "What we handle / what we don't" (Dec 2026). The don't-handle list is from Jerry's
# WordPress pricing page minus iguanas; Jerry to confirm before launch (BUILD_NOTES).
HANDLE_YES = [("Raccoons", "/raccoon-removal/"), ("Squirrels", "/squirrel-removal/"),
              ("Rats and mice in homes and buildings", "/rat-removal/"), ("Bats", "/bat-removal/"),
              ("Attic restoration", "/attic-restoration/"), ("Exclusion and prevention", "/attic-wildlife-removal/")]
HANDLE_NO = ["Snakes", "Birds", "Skunks", "Alligators", "Black bears", "General pest control"]


def handle_section(alt=True):
    yes = "\n".join(f'        <li><a href="{u}">{t}</a></li>' for t, u in HANDLE_YES)
    no = "\n".join(f"        <li>{t}</li>" for t in HANDLE_NO)
    cls = " alt" if alt else ""
    return f'''
<section class="block{cls}" id="what-we-handle">
  <div class="wrap">
    <h2>What We Handle, and What We Don't</h2>
    <div class="handle">
      <div class="handle-card yes">
        <h3>We Handle</h3>
        <ul>
{yes}
        </ul>
      </div>
      <div class="handle-card no">
        <h3>We Don't Handle</h3>
        <ul>
{no}
        </ul>
      </div>
    </div>
    <p class="handle-note">Not sure what you have? Call <a href="tel:{TEL}">{PHONE}</a> and we'll help point you in the right direction.</p>
  </div>
</section>
'''


def callband(h2, text):
    # The closing call band without the "Meet Jerry" block (used where Jerry is already on the page).
    return f'''
<section class="cta-final">
  <h2>{h2}</h2>
  <p>{text}</p>
  <a class="btn" href="tel:{TEL}">Call {PHONE}</a>
</section>
'''


def related(links):
    a = "\n".join(f'      <a href="{BASE}/{s}/">{t}</a>' for s, t in links)
    return f'''
<section class="cluster">
  <div class="wrap">
    <h3>Related Pages</h3>
    <div class="related">
{a}
    </div>
    <p class="hublink">We serve homes across <a href="{BASE}/service-area/brevard-county/">Brevard County</a> and <a href="{BASE}/service-area/indian-river-county/">Indian River County</a>.</p>
  </div>
</section>
'''


def write(name, html_text):
    fn = f"{OUT}/onpoint-page-{name}.html"
    open(fn, "w").write(html_text)
    return fn


# ------------------------------------------------------------------ ABOUT
def about():
    url = f"{BASE}/about/"
    title = "About On Point Wildlife Removal | Melbourne, FL Since 2015"
    meta = "Locally owned wildlife removal in Melbourne, FL since 2015. Owner Jerry Fine, FWC-licensed (LW262514), NWCOA member, BBB A+. Call (321) 622-2225."
    items = [("Home", f"{BASE}/"), ("About", None)]
    faqs = [
        ("Who owns On Point Wildlife Removal?",
         "Jerry Fine. He started the company in Melbourne in 2015 and still owns and runs it. The legal business name is Fine Management Group Inc."),
        ("Are your technicians licensed?",
         "The company is a Florida Fish and Wildlife Conservation Commission (FWC) licensed wildlife operator, license LW262514. Our technicians pass the state exams, hold Florida wildlife licenses, and take the required continuing education classes during the year."),
        ("Who will come to my house?",
         "One of our own technicians, not a subcontractor. Before anyone is hired we run a background check and check driving records, and we drug test throughout employment. You can meet the team on our <a href=\"/#team\">home page</a>."),
        ("What areas do you serve?",
         "Brevard County and Indian River County, Florida, from our office at 4250 Dow Road in Melbourne. See the full list on our <a href=\"/service-area/\">service area page</a>."),
        WARRANTY_FAQ,
    ]
    answer = ("On Point Wildlife Removal is a <strong>locally owned wildlife removal company in Melbourne, Florida</strong>, started by Jerry Fine in 2015. "
              "We remove rats, raccoons, squirrels, and bats from homes and buildings across Brevard and Indian River County, seal every entry point, restore damaged attics with our own crew, and put a <strong>one-year exclusion warranty</strong> in writing.")
    rows = [
        ("Doing Business, Right", [
            "There's a saying around our office: <strong>\"Doing business, right.\"</strong> Jerry learned it from his father, and it means doing an honest, quality job, doing it right, and charging a fair price for it. That's how we try to treat every customer, every time.",
            "Wildlife work is hot, hard, and sometimes dirty. We take care not to track it into your home, and we keep our trucks and our crew looking professional, because you should feel comfortable when we pull into your driveway.",
            "A typical job isn't a single visit. Between the inspection, the removal, the sealing, and the follow-up checks, we're often at a property several times over a couple of weeks, so we get to know the people we work for. A lot of them become friends.",
        ]),
        ("Who Comes to Your Home", [
            "Everyone who works for On Point is our own employee. Before anyone is hired, we run a background check and check driving records, and we drug test throughout employment.",
            "Our technicians pass the Florida state exams, hold Florida wildlife licenses, and take the required continuing education classes each year. The company holds FWC wildlife operator license <strong>LW262514</strong>, is a member of the National Wildlife Control Operators Association (NWCOA), and is <strong>BBB A+ accredited</strong>.",
            "You can see the faces of the people who'll be at your house on our <a href=\"/#team\">home page</a>.",
        ]),
        ("What We Do", [
            "We specialize in animals that get into homes and buildings: <a href=\"/rat-removal/\">roof rats</a>, <a href=\"/raccoon-removal/\">raccoons</a>, <a href=\"/squirrel-removal/\">squirrels</a>, and <a href=\"/bat-removal/\">bats</a>.",
            "Every job starts with a free inspection of the whole structure. We remove the animals humanely, seal every entry point with chew-proof material, and, when an animal has damaged or contaminated the attic, handle the <a href=\"/attic-restoration/\">cleanup and restoration</a> ourselves. The exclusion work carries a one-year warranty in writing.",
            "We are not the cheapest company in town, and we don't try to be. Our technicians are paid fairly, our materials are built to last, and the price you're quoted after the inspection is in writing before any work starts. <a href=\"/pricing/\">Here's how our pricing works</a>.",
        ]),
    ]
    b = head(title, meta, url, "  ON POINT WILDLIFE: ABOUT PAGE", schema_for(url, title, items, faqs, "AboutPage"))
    b += crumbs(items)
    b += hero("About On Point Wildlife Removal",
              "Locally Owned in Melbourne, Florida Since 2015", answer, FORM)
    b += OWNER
    b += sections(rows)
    b += handle_section()
    b += faq_section("About Us: Common Questions", faqs)
    b += callband("Call for a Free Inspection",
                  "Free, no-obligation inspection anywhere in Brevard or Indian River County. We'll identify the animal, show you the entry points, and put the plan and the warranty in writing.")
    b += related([("service-area", "Service Area"), ("pricing", "How Pricing Works"), ("contact", "Contact Us")])
    b += FOOT
    return write("about", b)


# ------------------------------------------------------------------ CONTACT
def contact():
    url = f"{BASE}/contact/"
    title = "Contact On Point Wildlife Removal | (321) 622-2225"
    meta = "Call (321) 622-2225 in Brevard or (772) 242-0427 in Indian River County. Office at 4250 Dow Road, Melbourne, FL. 24/7 emergency service."
    items = [("Home", f"{BASE}/"), ("Contact", None)]
    faqs = [
        ("Which number should I call?",
         f"In Brevard County, call <a href=\"tel:{TEL}\">{PHONE}</a>. In Indian River County, call <a href=\"tel:{IRC_TEL}\">{IRC_PHONE}</a>. Both reach On Point Wildlife Removal."),
        ("What are your hours?",
         "The office is open Monday through Thursday 8am to 4pm and Friday 8am to 3pm. Outside those hours, emergency service is available 24/7."),
        ("Can I come to the office?",
         "Our office is at 4250 Dow Road, Suite #308, Melbourne, FL 32934. The work itself happens at your property, so the fastest way to get started is to call or send the form."),
        ("Is the inspection really free?",
         "Yes. We inspect the property, identify the animal, find the entry points, and give you a written plan and price. There's no obligation to go ahead."),
    ]
    answer = (f"Call <strong>{PHONE}</strong> in Brevard County or <strong>{IRC_PHONE}</strong> in Indian River County, or send the form and we'll call you back. "
              "Our office is at <strong>4250 Dow Road, Suite #308, Melbourne, FL 32934</strong>, open Monday through Thursday 8am to 4pm and Friday 8am to 3pm, with emergency service 24/7 outside those hours.")
    b = head(title, meta, url, "  ON POINT WILDLIFE: CONTACT PAGE (the only page that shows the email address)",
             schema_for(url, title, items, faqs, "ContactPage"))
    b += crumbs(items)
    b += hero("Contact On Point Wildlife Removal", "Call, Send the Form, or Stop By the Office", answer, FORM)
    b += f'''
<section class="block" id="contact-details">
  <div class="wrap">
    <h2>How to Reach Us</h2>
    <div class="countycards three">
      <div class="countycard">
        <h3>Brevard County</h3>
        <p class="phone"><a href="tel:{TEL}">{PHONE}</a></p>
        <p>Melbourne, Palm Bay, Viera, the beachside, and the rest of Brevard.</p>
      </div>
      <div class="countycard">
        <h3>Indian River County</h3>
        <p class="phone"><a href="tel:{IRC_TEL}">{IRC_PHONE}</a></p>
        <p>Vero Beach, Sebastian, Fellsmere, and the rest of Indian River County.</p>
      </div>
      <div class="countycard">
        <h3>Office</h3>
        <p>4250 Dow Road, Suite #308<br>Melbourne, FL 32934</p>
        <p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <p>Office M–Th 8am–4pm · Fri 8am–3pm<br>Emergency service 24/7 outside office hours</p>
        <p>FWC license LW262514</p>
      </div>
    </div>
  </div>
</section>
'''
    b += handle_section()
    b += faq_section("Contact FAQs", faqs)
    b += maps("Find Us",
              "Our Office in Melbourne", OFFICE_Q,
              "<strong>On Point Wildlife Removal</strong><br>4250 Dow Road, Suite #308<br>Melbourne, FL 32934",
              "Where We Work", "Brevard+County+and+Indian+River+County%2C+FL",
              "We serve <a href=\"/service-area/brevard-county/\">Brevard County</a> and <a href=\"/service-area/indian-river-county/\">Indian River County</a>, mainland and beachside.",
              z1=15, z2=8)
    b += FOOT
    return write("contact", b)


# ------------------------------------------------------------------ PRICING
def pricing():
    url = f"{BASE}/pricing/"
    title = "How Our Wildlife Removal Pricing Works | On Point Wildlife"
    meta = "Why we quote after a free inspection instead of over the phone, and what goes into the price. Written price before any work. Call (321) 622-2225."
    items = [("Home", f"{BASE}/"), ("How Pricing Works", None)]
    faqs = [
        ("Can you give me a price over the phone?",
         "No, and we'd be careful of anyone who does. Without seeing the house, a phone quote is either padded to cover the unknowns or too low to do the whole job. We quote after a free inspection, in writing, before any work starts."),
        ("Is the inspection free?",
         "Yes. The inspection is free and there's no obligation to go ahead."),
        ("Will the price change after I agree to it?",
         "The written price covers the work described in it. If we find something during the job that wasn't visible at the inspection, we explain it and give you a price for it before doing anything extra."),
        ("Is attic cleanup included in the removal price?",
         "Cleanup and restoration are quoted as their own line items, so you can see exactly what each part costs and decide what to do first."),
        ("Do you offer financing?",
         "Yes. We offer 0% financing for up to 24 months; terms and restrictions apply. Ask about it when we give you your written price."),
        WARRANTY_FAQ,
    ]
    answer = ("We don't quote over the phone. Every house and every animal problem is different, so we price the job after a <strong>free on-site inspection</strong>, and you get an <strong>exact written price before any work begins</strong>. "
              "The price depends on four things: <strong>which animal it is, how hard the house is to work on, how many ways in there are, and how much damage there is to repair</strong>.")
    rows = [
        ("Why We Don't Give Flat Rates Over the Phone", [
            "If you're hearing something in the attic, your first question is probably how much it's going to cost. It's a fair question, and we'd rather answer it accurately than quickly.",
            "Wildlife removal is closer to a small construction and sanitation project than a service call. No two houses are built the same, and no two animal problems are the same. A flat rate quoted over the phone usually means one of two things: the price is padded to cover what the company can't see, or it's too low to do the whole job and corners get cut. Either way, you can end up with animals still in the walls.",
            "So we look first. After the inspection you get a written, line-by-line plan and price, with no hidden fees, and you only pay for what your house actually needs.",
        ]),
        ("The Four Things That Set the Price", [
            "<strong>1. The animal.</strong> Different animals take different work. Bats are protected in Florida: they can only be excluded outside maternity season, April 16 through August 14, using one-way devices that let them leave but not come back. Raccoons and squirrels may have young in the attic, and we check for them before anything is sealed.",
            "<strong>2. The house and how we reach it.</strong> A single-story house with an easy roof is quicker and safer to work on than a two-story house with a steep tile roof. A walkable attic is different from a low, tight one or an enclosed chase.",
            "<strong>3. How many ways in there are.</strong> If you can see one hole, there are often others you can't. Animals that have been around for a while use several entry points along roof returns, vents, and soffits, and every one of them has to be sealed or the next animal moves right in.",
            "<strong>4. What's been left behind.</strong> Removing the animal is the first step. Droppings, urine-soaked insulation, chewed wiring, and torn ductwork are what affect your home after they're gone, and that's what decides how much cleanup and restoration the attic needs.",
        ]),
        ("How Different Animals Affect the Work", [
            "<strong>Raccoons</strong> are big and strong. They tend to tear their way in, flatten insulation, tear open ductwork, and use one part of the attic as a latrine, which usually means removing and replacing insulation in that area.",
            "<strong>Squirrels</strong> chew constantly, including electrical wiring and plastic pipe. A squirrel job includes checking wiring for damage, and sealing every small gap along the roofline so new squirrels don't follow the scent of the old ones back in.",
            "<strong>Bats</strong> are protected, so the work follows the season. The price depends mostly on how much roofline needs one-way devices and sealing, and how high the ladder work is. Large colonies can leave a lot of guano that needs cleanup.",
            "<strong>Roof rats</strong> leave droppings and urine along every path they travel, so contamination is often spread through the whole attic rather than in one spot. The work focuses on sealing the many small gaps rats use, at roof returns, vents, and where lines enter the house.",
        ]),
        ("What the Free Inspection Covers", [
            "Think of the inspection as a check-up for the house. We identify which animal it is, find the hole you've seen and the ones you haven't, check the attic's wiring, ductwork, and insulation, and photograph what we find.",
            "Then you get a written plan with a line-by-line price for removal, sealing, and any cleanup. Cleanup and restoration are listed separately, so you can see what each part costs and decide what to do first. The sealing work carries a one-year warranty in writing.",
        ]),
    ]
    b = head(title, meta, url, "  ON POINT WILDLIFE: PRICING PAGE (no prices on this page: Jerry's rule)",
             schema_for(url, title, items, faqs))
    b += crumbs(items)
    b += hero("How Our Pricing Works", "A Free Inspection, Then an Exact Written Price", answer, FORM)
    b += sections(rows)
    b += faq_section("Pricing FAQs", faqs)
    b += cta("Get Your Exact Price", "Free, no-obligation inspection anywhere in Brevard or Indian River County. You'll have a written price before any work starts.")
    b += related([("attic-wildlife-removal", "Attic Wildlife Removal"), ("attic-restoration", "Attic Restoration"), ("contact", "Contact Us")])
    b += FOOT
    return write("pricing", b)


# ------------------------------------------------------------------ ATTIC GUIDE
def attic_guide():
    url = f"{BASE}/attic-animal-removal/"
    title = "What's in My Attic? Sounds and Signs | On Point Wildlife"
    meta = "Scratching, running, or thumping overhead? How to tell rats, squirrels, raccoons, and bats apart by sound and sign, and what happens next. (321) 622-2225."
    items = [("Home", f"{BASE}/"), ("What's in My Attic?", None)]
    faqs = [
        ("What's the most common animal in a Florida attic?",
         "On the Space Coast it's usually roof rats, because they climb and come in high. Squirrels, raccoons, and bats are the other animals we find in attics most often. The inspection tells you for sure."),
        ("Is it dangerous to have animals in the attic?",
         "It can be. Droppings and urine contaminate insulation, rodents and squirrels chew wiring, and raccoons tear ductwork. The longer animals stay, the more cleanup the attic needs."),
        ("Should I seal the hole myself?",
         "Not while animals may still be inside. Sealing an entry point with animals in the attic shuts them inside the house, where they'll chew a new way out or die in the walls. We confirm the attic is clear before anything is closed up."),
        ("Will the noise stop on its own?",
         "Rarely. Animals that find a dry, safe attic tend to stay, and the scent they leave draws others to the same opening."),
        BAT_FAQ,
        WARRANTY_FAQ,
    ]
    answer = ("Most attic noises come from one of four animals. <strong>Light, fast running at night</strong> usually means <a href=\"/rat-removal/\">roof rats</a>. "
              "<strong>Scampering and chewing in the morning and late afternoon</strong> points to <a href=\"/squirrel-removal/\">squirrels</a>. "
              "<strong>Heavy thumping and walking at night</strong> is often a <a href=\"/raccoon-removal/\">raccoon</a>. "
              "<strong>Squeaking or rustling around dusk</strong>, with droppings below a gap, can mean <a href=\"/bat-removal/\">bats</a>. "
              "A free inspection confirms which one it is and where it's getting in.")
    rows = [
        ("What You're Hearing, and When", [
            "The time of day is the best first clue, because each animal keeps its own schedule.",
            "<strong>After dark, light and fast:</strong> roof rats. They come out at night and run along the edges of the attic and inside walls. The sound is quick and light, and it often goes quiet toward dawn.",
            "<strong>Early morning and late afternoon:</strong> squirrels. They're active in daylight, leaving in the morning and coming back before dark. You may hear scampering, rolling, or chewing.",
            "<strong>Night, and heavy:</strong> raccoons. A raccoon sounds like someone walking in the attic. You may hear thumping, dragging, or, in spring, the chatter of young.",
            "<strong>Around dusk, scratching or squeaking:</strong> bats. They leave the roost at dusk to feed, often from the same gap every night, and come back before dawn.",
        ]),
        ("Other Signs to Look For", [
            "<strong>Droppings</strong> in the attic, the garage, or below a gap on the outside of the house. Size and shape help tell the animals apart, and we'll identify them during the inspection.",
            "<strong>Stains and rub marks</strong>: dark, greasy smudges where rats brush against wood or block, or brown staining below a gap where bats come and go.",
            "<strong>Damage outside</strong>: a torn soffit, a pushed-in vent, a chewed fascia board, or a gap at a roof return.",
            "<strong>Odor</strong>: a strong ammonia smell, or a sudden bad smell that can mean an animal has died in the attic or wall.",
        ]),
        ("What Happens Next", [
            "Call for a free inspection. We check the house roof to foundation, identify the animal, find every entry point, and look at what the animal has done to the attic.",
            "Then we remove the animals humanely and confirm the attic is clear before anything is sealed. Every entry point gets closed with chew-proof material, and that exclusion work carries a one-year warranty in writing. Our <a href=\"/attic-wildlife-removal/\">attic wildlife removal</a> page walks through that work in more detail.",
            "If the insulation is contaminated or the attic is damaged, our own crew removes the soiled material, sanitizes, and restores it. See <a href=\"/attic-restoration/\">attic restoration</a>.",
        ]),
    ]
    b = head(title, meta, url, "  ON POINT WILDLIFE: ATTIC GUIDE (diagnostic). The service page is /attic-wildlife-removal/; keep this one about telling animals apart so the two don't compete.",
             schema_for(url, title, items, faqs))
    b += crumbs(items)
    b += hero("What's in My Attic?", "Scratching, Running, Thumping: What the Sounds Usually Mean", answer, FORM)
    b += sections(rows)
    b += PROCESS
    b += faq_section("Animals in the Attic: FAQs", faqs)
    b += cta("Hearing Something in the Attic?", "Free, no-obligation inspection anywhere in Brevard or Indian River County. We'll tell you what it is, show you how it's getting in, and put the plan in writing.")
    b += related([("rat-removal", "Rat Removal"), ("squirrel-removal", "Squirrel Removal"), ("raccoon-removal", "Raccoon Removal"),
                  ("bat-removal", "Bat Removal"), ("attic-wildlife-removal", "Attic Wildlife Removal"), ("attic-restoration", "Attic Restoration")])
    b += FOOT
    return write("attic-animal-removal", b)


if __name__ == "__main__":
    for f in (about, contact, pricing, attic_guide):
        print(f())
