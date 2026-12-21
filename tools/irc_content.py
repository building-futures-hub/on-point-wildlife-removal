"""Indian River County hub copy. Facts trace to SOURCES; FLAGS lists what Jerry should confirm."""
TITLE = "Wildlife Removal in Indian River County, FL | On Point"

META = "Rat, raccoon, squirrel and bat removal in Indian River County, FL — Vero Beach, Sebastian, Fellsmere. FWC-licensed. Call (772) 242-0427."

ANSWER = ("On Point Wildlife Removal serves <strong>Indian River County from our office in Melbourne</strong>, covering Vero Beach, Sebastian, and Fellsmere, from the barrier island across the Indian River Lagoon to the groves and farmland west of I-95. "
          "We remove <strong>rats, raccoons, squirrels, and bats</strong> from homes and buildings, seal every entry point, restore damaged attics with our own crew, and put a <strong>one-year exclusion warranty</strong> in writing.")

COUNTY_H2 = "Barrier Island, Lagoon, and Groves: Three Settings in One County"

COUNTY_PARAS = [
    # lede
    "Indian River County was created on May 30, 1925, from the northern part of St. Lucie County, and it takes its name from the Indian River Lagoon that runs through its eastern side. It's the northern end of the Treasure Coast — a name that comes from the Spanish fleet lost in a 1715 hurricane near Sebastian Inlet — and about 160,000 people live here today. The same animal can be a very different problem on the island, along the lagoon, or out by the groves, so the inspection starts from the house and where it sits.",
    # barrier island
    "<strong>The barrier island</strong>, which the county calls Orchid Island, runs from Sebastian Inlet south to the St. Lucie County line, with about 22 miles of beach. Part of Vero Beach sits on it, along with the towns of Indian River Shores and Orchid and the unincorporated beach communities between them. As on any oceanfront, salt air wears down vent screening, fasteners, and flashing faster than it does inland, so a home sealed years ago can open up again on its own.",
    # lagoon / mainland
    "<strong>The mainland along the lagoon</strong> holds most of the county's homes, from Vero Beach's older neighborhoods to Sebastian, where the St. Sebastian River meets the Indian River near Pelican Island National Wildlife Refuge. Homes that back onto the river, canals, or preserve land sit on routes raccoons use to travel the water's edge, and we look closely at the side of the house that faces the water.",
    # groves / west county
    "<strong>Citrus country</strong> still shapes the county west of the lagoon. Indian River grapefruit and oranges made the area's name, and groves and other farmland surround Fellsmere and the unincorporated communities like Gifford and Vero Lake Estates. Fruit is a food source for roof rats, and a fruit tree or grove edge close to the house gives them both a meal and a way to the roof. We point those out during the inspection and focus on sealing the house so animals that live outside stay outside.",
]

GROUPS = [
    ("Vero Beach — The County Seat",
     "Vero Beach is the county seat and spans both sides of the Indian River, so its homes range from established mainland neighborhoods to houses a block from the ocean. We also cover the island towns of Indian River Shores and Orchid and the unincorporated communities around Vero.",
     [("vero-beach", "Vero Beach", "Mainland neighborhoods and barrier island homes on both sides of the Indian River Lagoon")]),
    ("North County — Sebastian and Fellsmere",
     "The north end of the county runs from the lagoon shoreline at Sebastian inland to Fellsmere. Housing and wildlife pressure change a lot over those few miles.",
     [("sebastian", "Sebastian", "The county's largest city, where the St. Sebastian River meets the Indian River"),
      ("fellsmere", "Fellsmere", "A small inland city incorporated in 1911, surrounded by citrus groves and farmland")]),
]

ATTIC_P = ("Most of our calls start with a sound overhead — scratching at dusk, running at night, something heavier moving after dark. Whether you're on the island, in Sebastian, or out past the groves, our <a href=\"https://onpointwildlife.com/attic-animal-removal/\">guide to animals in the attic</a> explains what those sounds usually mean and what happens next. "
           "When an animal has damaged or contaminated the attic, we remove the insulation, sanitize the space, and restore it ourselves rather than handing it off to a subcontractor.")

FAQS = [
    ("Which parts of Indian River County do you serve?",
     "We serve Vero Beach, Sebastian, Fellsmere, Indian River Shores, Orchid, and the unincorporated communities across the county, on the barrier island and the mainland. If you're not sure whether we cover your address, call and ask."),
    ("What phone number should I call in Indian River County?",
     "Call (772) 242-0427 anywhere in Indian River County. Our office is at 4250 Dow Road, Suite #308, in Melbourne, and we come to your property for the inspection and the work."),
    ("What animals do you handle?",
     "We specialize in animals that get into homes and other buildings: roof rats, raccoons, squirrels, and bats, along with the attic cleanup and restoration that often follows. We handle the removal, seal the entry points, and restore the attic with our own crew."),
    ("Do island homes need different work than mainland homes?",
     "Often, yes. On the barrier island, salt air wears down vent screening, soffit fasteners, and flashing faster than it does inland, so homes sealed years ago can open up again. On the mainland, we pay more attention to fruit trees, grove edges, and water-facing sides of the house. The free inspection is where we sort out which applies to your home."),
]

CTA = "Free, no-obligation inspection anywhere in Indian River County. Call (772) 242-0427. We'll identify the animal, show you the entry point, and put the recommended exclusion work and warranty in writing."

MAP1_TXT = "<strong>We serve Indian River County</strong> from Sebastian and Fellsmere south through Vero Beach to the St. Lucie County line, barrier island and mainland. Our office is at 4250 Dow Road, Suite #308, Melbourne, FL 32934."

SOURCES = [
    "https://en.wikipedia.org/wiki/Indian_River_County,_Florida",
    "https://myfloridahistory.org/node/2471",
    "https://floridadep.gov/rcp/coastal-access-guide/content/indian-river-county",
    "https://en.wikipedia.org/wiki/Treasure_Coast",
    "https://en.wikipedia.org/wiki/North_Hutchinson_Island",
    "https://www.townoforchid.com/community",
    "https://blogs.ifas.ufl.edu/irrec/2019/10/02/new-grapefruit-rootstock-scion-experiment-rises-from-uf-experimental-grove",
    "https://en.wikipedia.org/wiki/Vero_Beach,_Florida",
    "https://en.wikipedia.org/wiki/Sebastian,_Florida",
    "https://en.wikipedia.org/wiki/Fellsmere,_Florida",
]

FLAGS = [
    "Population 'about 160,000' rounds the 2020 Census figure of 159,788 (Wikipedia).",
    "'About 22 miles of beach' is from the Florida DEP coastal access guide (22.4 miles).",
    "Orchid Island extent (Sebastian Inlet to St. Lucie line) is from the Wikipedia North Hutchinson Island article; DEP/other official confirmation not opened.",
    "Gifford and Vero Lake Estates are named only as unincorporated communities (Wikipedia list); the statement that groves/farmland surround them is general — confirm or drop the names.",
    "Confirm the business actually serves Indian River Shores, Orchid, and unincorporated IRC (FAQ and group text say so).",
    "Confirm the county-hub card slugs: vero-beach, sebastian, fellsmere.",
    "Fellsmere incorporation year 1911 is from the Wikipedia infobox only.",
    "Brevard hub mirrors WARRANTY_FAQ/BAT_FAQ/PRICING_FAQ after the four own FAQs; append those in the build as Brevard does.",
]
