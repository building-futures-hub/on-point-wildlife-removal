"""Content for the six service pages (species hubs + attic pillars 2 and 3).
Rules (Client Brand Profile v1.1): no pricing, no DIY instruction, no outdoor
trapping, no poison, no response-time claims, no unconfirmed services, warranty
stated as one year, bat dates April 16 - August 14 (FWC). Facts about animals
are general and stated as what we inspect for, not as local statistics."""

BAT_DATES = "April 16 through August 14"

PRICING_FAQ = ("How much does it cost?",
               "We don't quote over the phone, because the price depends on how many entry points your home has, how big the roofline is, and how much cleanup the attic needs. "
               "After a free inspection you get an exact written price before any work starts. <a href=\"/pricing/\">Here's how our pricing works</a>.")

WARRANTY_FAQ = ("Is the work guaranteed?",
                "Yes. The exclusion work we do, sealing the entry points, comes with a one-year warranty in writing.")

EMERGENCY_FAQ = ("What if I have a problem after hours?",
                 "Our office is open Monday through Thursday 8am to 4pm and Friday 8am to 3pm. Outside those hours, emergency service is available 24/7. "
                 "Call (321) 622-2225, or (772) 242-0427 in Indian River County.")

SERVICES = [
# ------------------------------------------------------------------ RATS
dict(
  slug="rat-removal", name="Rat Removal", kind="species",
  thing="Roof rat", wiki="https://en.wikipedia.org/wiki/Black_rat",
  title="Rat Removal in Brevard & Indian River County, FL | On Point",
  meta="Roof rats in the attic? On Point removes them, seals every entry point, and cleans up. FWC-licensed, 1-year exclusion warranty. Call (321) 622-2225.",
  h1="Rat Removal on the Space Coast",
  sub="Roof Rats · Mice · Attic Cleanup · Every Entry Point Sealed",
  answer=("Rats in a Space Coast attic are almost always <strong>roof rats</strong>: climbers that come in high, through gaps at the roofline, not up from the ground. "
          "On Point Wildlife Removal finds every place they're getting in, <strong>removes the rats inside the house</strong>, seals each entry point, and cleans up the attic. "
          "No poison is left in your walls, and the exclusion work carries a <strong>one-year warranty in writing</strong>."),
  sections=[
    ("Why Florida Rats End Up in the Attic", [
      "The roof rat is an agile climber. It travels along fences, power lines, palm fronds, and tree limbs, and it nests high. In a warm climate with fruit trees, palms, and bird feeders in so many backyards, it has food all year and no winter to slow it down. That's why rat calls on the Space Coast don't really have an off-season.",
      "A rat doesn't need much of a gap. The openings we look hardest at are where two rooflines meet (the roof return), around gable and soffit vents, where the AC line and plumbing go through the wall, and along fascia that has pulled away from the roof deck. One house can have several of these at once, which is why sealing one hole rarely solves the problem.",
    ]),
    ("Signs You Have Rats, Not Something Else", [
      "<strong>Timing:</strong> rats are most active at night. Scratching and quick, light running overhead after dark, often going quiet near dawn, points to rats rather than squirrels.",
      "<strong>Droppings:</strong> small, dark, and scattered along the paths they travel, often in the attic, the garage, or under the kitchen sink.",
      "<strong>Rub marks:</strong> dark, greasy smudges where rats repeatedly brush against wood or block at an entry point.",
      "<strong>Chewing:</strong> gnawed wiring, AC duct wrap, stored boxes, or fruit hollowed out on the tree.",
      "Customers often call them mice. Whatever you call them, the fix is the same: find how they get in and close it.",
    ]),
    ("How We Get Rid of Rats for Good", [
      "Removing rats without sealing the house only makes room for the next ones. Our process starts with a full inspection, roof to foundation, so we know every entry point before we start. We remove the rats that are already inside the structure and seal the openings with chew-proof material so new ones can't follow.",
      "We don't use poison. A poisoned rat can die inside a wall or under the insulation, and then you have an odor problem on top of a rat problem.",
      "Once the rats are out, we look at what they've left behind. Droppings, urine, and nesting material collect in attic insulation. If the contamination is significant, we remove and replace the insulation and sanitize the space ourselves. That work is covered on our <a href=\"/attic-restoration/\">attic restoration page</a>.",
    ]),
  ],
  compare=dict(
    h2="Roof Rat or Woodrat? How to Tell Them Apart",
    intro="Most rats in Space Coast attics are roof rats. Homes near woods and palmetto scrub can also get Florida's native eastern woodrat, sometimes called a packrat. At a glance they look alike, but a few details give them away.",
    cards=[
      ("/images/rats/roof-rat.webp", 600, 577, "Illustration of a roof rat showing its pointed snout, large ears, slender body and long scaly tail",
       "<strong>Roof rat.</strong> Slender and dark, with a pointed snout, large ears, and a long, scaly tail that's longer than its head and body. This is the rat we usually find in attics."),
      ("/images/rats/eastern-woodrat.webp", 600, 585, "Illustration of an eastern woodrat showing its blunt snout, white belly and feet, and furry tail",
       "<strong>Eastern woodrat.</strong> A rounder face with a blunt snout, a white belly and white feet, and a furry tail instead of a scaly one. Woodrats build large stick nests and collect shiny objects, and they're more often found in sheds and outbuildings near woods."),
    ],
    outro="Either way, the fix is the same: find where they're getting in, get them out, and seal it.",
  ),
  faqs=[
    ("Are roof rats and Norway rats the same thing?",
     "No. Both live in Florida, but roof rats are the climbers and the ones usually found in attics. Norway rats are heavier and tend to burrow at ground level. The inspection tells us which one you have and where it's getting in."),
    ("Will sealing the entry points trap rats inside?",
     "Not the way we do it. We remove the rats that are inside the house as part of the job, and the sealing work is planned so animals aren't closed in."),
    ("Do you use poison or bait stations?",
     "No. Poison can leave a dead rat in a wall or under the insulation. We remove the rats and seal the house instead."),
    PRICING_FAQ, WARRANTY_FAQ, EMERGENCY_FAQ,
  ],
  cta="Hearing scratching at night? A free inspection tells you exactly where the rats are getting in and what it takes to close it.",
),
# ------------------------------------------------------------------ RACCOONS
dict(
  slug="raccoon-removal", name="Raccoon Removal", kind="species",
  thing="Raccoon", wiki="https://en.wikipedia.org/wiki/Raccoon",
  title="Raccoon Removal in Brevard & Indian River County | On Point",
  meta="Raccoon in the attic? We remove it humanely, repair the entry, and clean up what it left. FWC-licensed wildlife operator. Call (321) 622-2225.",
  h1="Raccoon Removal from Attics and Roofs",
  sub="Humane Removal · Entry Repair · Attic Cleanup",
  answer=("A raccoon in the attic is usually easy to identify: the sounds are <strong>heavy, slow, and thumping</strong>, not light and quick, and there's often visible damage outside where it forced its way in. "
          "On Point Wildlife Removal <strong>removes the raccoon from the structure humanely</strong>, repairs and seals the entry, and cleans up the attic, including the latrine areas raccoons leave behind."),
  sections=[
    ("How Raccoons Get Into a House", [
      "Raccoons are strong, and they use their hands. Instead of squeezing through a small gap, they make a bigger one: pulling back a loose soffit panel, tearing a roof vent, or ripping open a weak spot where the roofline steps down. Damage you can see from the yard, like a sagging soffit or a bent vent cover, is often the first clue.",
      "They climb well, too. A tree limb over the roof, a downspout, a fence near a low roofline, or a screen enclosure frame can be the route up. During the inspection we trace the route as well as the hole, because the route tells us what else needs to be protected.",
    ]),
    ("Why an Attic Raccoon Is Often a Mother", [
      "Many raccoons found in attics are females looking for a protected place to raise a litter. That changes how the job has to be done. Removing the adult and sealing the house without finding the young would leave them inside, and that creates a worse problem for everyone.",
      "We inspect for young before any sealing starts and plan the removal so the whole family is out of the structure before the entry is closed.",
    ]),
    ("What Raccoons Leave Behind", [
      "Raccoons are heavy, so they flatten insulation into trails and tear ductwork wrap as they move. They also use one spot as a latrine, and those areas need careful removal and sanitizing.",
      "After the raccoons are out and the house is sealed, we remove contaminated insulation, sanitize the attic, and restore it in-house. See our <a href=\"/attic-restoration/\">attic restoration page</a> for how that works.",
    ]),
  ],
  faqs=[
    ("How can I tell a raccoon from a rat or squirrel?",
     "Weight is the giveaway. Raccoons sound heavy, like someone walking or dragging something, and they're usually active at night. Rats sound light and fast at night. Squirrels are active during the day."),
    ("Do you trap raccoons in the yard?",
     "No. We don't do outdoor trapping. Our work is getting raccoons out of the house and keeping them out by repairing and sealing the entry."),
    ("Can you repair the hole the raccoon made?",
     "Yes. Sealing the entry point is part of the job, and the exclusion work comes with a one-year warranty in writing."),
    PRICING_FAQ, EMERGENCY_FAQ,
  ],
  cta="Something heavy moving overhead at night? Call for a free inspection and we'll find where it's getting in.",
),
# ------------------------------------------------------------------ SQUIRRELS
dict(
  slug="squirrel-removal", name="Squirrel Removal", kind="species",
  thing="Eastern gray squirrel", wiki="https://en.wikipedia.org/wiki/Eastern_gray_squirrel",
  title="Squirrel Removal in Brevard & Indian River County | On Point",
  meta="Squirrels in the attic or soffits? On Point removes them, seals the chewed entry points, and cleans up. FWC-licensed. Call (321) 622-2225.",
  h1="Squirrel Removal and Attic Exclusion",
  sub="Daytime Attic Noise · Chewed Soffits · Full Exclusion",
  answer=("If the noise in your attic starts <strong>in the morning and again late in the afternoon</strong>, you most likely have squirrels. "
          "They chew their way in through soffits, fascia, and roof vents, so the job is more than removal. "
          "On Point Wildlife Removal gets the squirrels out of the house, <strong>repairs and seals the chewed openings</strong>, and backs the exclusion work with a one-year warranty in writing."),
  sections=[
    ("Why Squirrels Choose Your Attic", [
      "Gray squirrels nest in trees, but an attic gives them something better: a dry, protected space close to the oaks and palms they feed in. Any roofline with a limb touching or hanging over it is within easy reach.",
      "Squirrels have teeth that never stop growing, and they chew to keep them in check. A small gap at the edge of a soffit or a soft spot in old fascia is all they need to start. In a few days, that becomes an opening big enough to come and go.",
    ]),
    ("Signs of Squirrels in the Attic", [
      "<strong>Daytime activity:</strong> running, scampering, and rolling sounds (often acorns or nuts) in the morning and late afternoon, with quiet nights.",
      "<strong>Chew marks outside:</strong> rounded, gnawed edges on soffit panels, fascia boards, or plastic and screened vents.",
      "<strong>Traffic:</strong> squirrels seen repeatedly on the same part of the roof, or going in and out at one corner.",
      "Florida also has flying squirrels, which are active at night and can be mistaken for rats. The inspection settles it.",
    ]),
    ("How We Remove Squirrels and Keep Them Out", [
      "We inspect the whole roofline first, because squirrels rarely rely on a single opening once they're established. The squirrels are removed from the structure, the chewed areas are repaired, and every entry point is sealed with material they can't chew back through.",
      "Before anything is sealed, we check for young, so no animals are closed inside the house.",
      "Squirrels can tear up insulation and chew wiring. If the attic needs it, we handle the cleanup and <a href=\"/attic-restoration/\">attic restoration</a> ourselves.",
    ]),
  ],
  faqs=[
    ("Why do I only hear them during the day?",
     "Gray squirrels are active in daylight, especially in the morning and late afternoon. Noise mainly at night usually points to rats, flying squirrels, or raccoons instead."),
    ("Will trimming my trees solve it?",
     "Cutting limbs back from the roof helps, but it won't stop squirrels that are already inside or close openings they've already chewed. Those have to be found and sealed."),
    ("Do you trap squirrels in the yard?",
     "No. We don't do outdoor trapping. Our work is on the house: getting squirrels out of the structure and sealing it so they can't get back in."),
    PRICING_FAQ, WARRANTY_FAQ, EMERGENCY_FAQ,
  ],
  cta="Hearing running and rolling overhead in the morning? A free inspection shows exactly where the squirrels are getting in.",
),
# ------------------------------------------------------------------ BATS
dict(
  slug="bat-removal", name="Bat Removal", kind="species",
  thing="Bat", wiki="https://en.wikipedia.org/wiki/Bat",
  title="Bat Removal & Exclusion in Brevard & Indian River | On Point",
  meta="Bats in the attic or roof tiles? On Point excludes them the legal way, outside FWC maternity season, then seals and cleans up. Call (321) 622-2225.",
  h1="Bat Removal and Exclusion, Done Legally",
  sub="FWC-Compliant Exclusion · Entry Sealing · Guano Cleanup",
  answer=("Bats are protected in Florida. They can't be killed, trapped, relocated, or poisoned, and they <strong>can't be excluded during maternity season, " + BAT_DATES + "</strong>, when flightless pups are in the roost. "
          "On Point Wildlife Removal removes bats the legal way: one-way exclusion that lets them leave but not return, <strong>done between August 15 and April 15</strong>. Then we seal the building and clean up the guano."),
  sections=[
    ("Florida's Bat Rules, in Plain Language", [
      "Florida law makes it illegal to kill or harm bats at any time of year, and the state's nuisance wildlife rules bar poisons and other toxic substances used against them. Capturing and relocating bats is not allowed either.",
      "The legal method is exclusion. One-way devices are installed at the openings the bats are using, so they can fly out at night but can't get back in. Exclusion is allowed from August 15 through April 15. During maternity season, " + BAT_DATES + ", most of Florida's bats are giving birth and raising young that can't fly yet. Excluding the adults then would trap the pups inside, so it's illegal without a permit.",
      "That makes timing the most important part of a bat job. If you notice bats in spring, call before April 15. If you find them in summer, we can still inspect, confirm they're bats, and plan the work, then exclude as soon as the season opens.",
    ]),
    ("Where Bats Roost and How You Notice Them", [
      "Bats need only a narrow gap. In Space Coast homes they turn up behind fascia boards, under barrel roof tiles, inside soffits and gable vents, in attics, and in the gap behind shutters and trim.",
      "The usual signs are bats leaving at dusk from the same spot on the house, droppings (guano) piled below an opening or on a windowsill, and dark staining around the gap they use. You might hear faint scratching or squeaking in the wall around dusk.",
    ]),
    ("How We Handle a Bat Job", [
      "<strong>Inspection:</strong> we confirm it's bats, find every opening they're using, and find the ones they could use next.",
      "<strong>Exclusion, in season:</strong> between August 15 and April 15, we install one-way exclusion devices on the active openings and seal the others.",
      "<strong>Sealing:</strong> once the bats are out, the exclusion devices come off and those openings are sealed for good.",
      "<strong>Cleanup:</strong> guano builds up over time. We remove it and handle any <a href=\"/attic-restoration/\">attic restoration</a> the roost has made necessary.",
    ]),
  ],
  faqs=[
    ("Can you remove bats right now?",
     "It depends on the date. Exclusion is legal from August 15 through April 15. During maternity season, " + BAT_DATES + ", it isn't done because flightless pups are in the roost. We can still inspect and plan the work during that time."),
    ("Can't you just catch the bats and move them?",
     "No. Florida doesn't allow capturing and relocating bats, and it doesn't work anyway, because bats return to their roost. Exclusion is the legal method."),
    ("Is it legal to use poison or repellents on bats?",
     "No. Florida's rules prohibit using poisons or other toxic substances against bats."),
    ("Do I need to do anything before maternity season?",
     "If you know bats are using your house, schedule the exclusion before April 15. After that date, the work has to wait until August 15."),
    PRICING_FAQ, WARRANTY_FAQ,
  ],
  cta="Seeing bats leave your roof at dusk? Call for a free inspection, and we'll tell you exactly when the exclusion can be done.",
),
# ------------------------------------------------------------------ ATTIC WILDLIFE REMOVAL (Pillar 2)
dict(
  slug="attic-wildlife-removal", name="Attic Wildlife Removal", kind="attic",
  thing="Attic", wiki="https://en.wikipedia.org/wiki/Attic",
  title="Attic Wildlife Removal in Brevard & Indian River | On Point",
  meta="Animals in the attic? On Point identifies what it is, removes it from the house, seals every entry, and restores the attic in-house. Call (321) 622-2225.",
  h1="Attic Wildlife Removal",
  sub="Rats · Raccoons · Squirrels · Bats: Out, Sealed, and Cleaned Up",
  answer=("Most wildlife calls on the Space Coast start with a sound in the attic. "
          "On Point Wildlife Removal handles the whole job: we <strong>identify the animal</strong>, <strong>remove it from the house</strong>, <strong>seal every way in</strong>, and <strong>restore the attic</strong> in-house when it's been damaged or contaminated. "
          "The exclusion work carries a one-year warranty in writing."),
  sections=[
    ("What's Making the Noise?", [
      "The time of day and the kind of sound narrow it down quickly:",
      "<strong>Light, fast running at night</strong> usually means <a href=\"/rat-removal/\">rats</a>.",
      "<strong>Running and rolling in the morning and late afternoon</strong> usually means <a href=\"/squirrel-removal/\">squirrels</a>.",
      "<strong>Heavy thumping or dragging at night</strong> usually means a <a href=\"/raccoon-removal/\">raccoon</a>.",
      "<strong>Scratching or squeaking around dusk, with droppings below an opening</strong> may mean <a href=\"/bat-removal/\">bats</a>.",
      "Sounds only get you so far. The inspection confirms what's there, how many, and how they're getting in.",
    ]),
    ("Why Attic Problems Come Back", [
      "Removing an animal is the easy part. If the opening it used is still there, and the other gaps along the roofline are still there, the next animal moves in, often within weeks. That's why our work centers on exclusion: finding and sealing every entry point on the house, not just the one that's obvious.",
      "We seal with chew-proof material and stand behind it with a one-year exclusion warranty in writing.",
    ]),
    ("The Full Attic Process", [
      "<strong>Inspection:</strong> roof to foundation, with photos of every entry point we find.",
      "<strong>Removal:</strong> the animals are removed from the structure. We check for young before anything is sealed, and bats are handled only by legal exclusion outside maternity season.",
      "<strong>Exclusion:</strong> every entry point is sealed.",
      "<strong>Restoration:</strong> if the attic has been contaminated or damaged, we remove the soiled insulation, sanitize, and restore it ourselves. See <a href=\"/attic-restoration/\">attic restoration</a>.",
    ]),
  ],
  faqs=[
    ("What animals do you remove from attics?",
     "Rats, raccoons, squirrels, and bats. Those are the animals we specialize in removing from homes and keeping out."),
    ("Do you handle the cleanup too, or refer it out?",
     "We do it ourselves. Removing contaminated insulation, sanitizing, and restoring the attic is part of our service, not handed to a subcontractor."),
    ("Is there emergency service?",
     "Yes. Our office is open Monday through Thursday 8am to 4pm and Friday 8am to 3pm, and emergency service is available 24/7 outside those hours."),
    PRICING_FAQ, WARRANTY_FAQ,
  ],
  cta="Not sure what's up there? Call for a free inspection. We'll tell you what it is, how it's getting in, and what it takes to fix it.",
),
# ------------------------------------------------------------------ ATTIC RESTORATION (Pillar 3)
dict(
  slug="attic-restoration", name="Attic Restoration", kind="attic",
  thing="Building insulation", wiki="https://en.wikipedia.org/wiki/Building_insulation",
  title="Attic Restoration & Insulation Replacement | On Point Wildlife",
  meta="After rats, raccoons, squirrels or bats, On Point removes contaminated insulation, sanitizes, and restores your attic in-house. Call (321) 622-2225.",
  h1="Attic Restoration After Wildlife",
  sub="Contaminated Insulation Removed · Attic Sanitized · Insulation Replaced",
  answer=("When animals have lived in an attic, they leave droppings, urine, and nesting material behind, mostly in the insulation. "
          "On Point Wildlife Removal <strong>removes the contaminated insulation, sanitizes the attic, and installs new insulation</strong>, all with our own crew. "
          "We restore the attic after the animals are out and the house is sealed, so the new insulation stays clean."),
  sections=[
    ("Why Removal Alone Isn't the End of the Job", [
      "Getting the animals out and sealing the house stops the problem from growing. It doesn't undo what's already there. Months of droppings and urine soak into insulation, nesting material piles up, and trails get packed down where animals travelled. Insulation in that condition holds odor and doesn't insulate the way it should.",
      "Restoration is the step that returns the attic to the condition it was in before the animals arrived.",
    ]),
    ("What Attic Restoration Includes", [
      "<strong>Assessment:</strong> during the inspection we look at how much of the attic is affected, so the written quote covers the actual scope.",
      "<strong>Removal:</strong> contaminated insulation, droppings, and nesting material are removed from the attic.",
      "<strong>Sanitizing:</strong> the attic is sanitized once the debris is out.",
      "<strong>Replacement:</strong> new insulation is installed.",
      "Not every job needs a full restoration. Sometimes the affected area is small. The inspection tells us which it is, and the quote says so.",
    ]),
    ("Why We Do It In-House", [
      "Many wildlife companies remove the animal and hand the cleanup to someone else. We do the restoration with our own crew, so the same company that sealed the house is responsible for the attic too. There's one inspection, one quote, and one team.",
      "The order matters, too. We restore only after the house is sealed, because new insulation in an attic that animals can still reach just starts the cycle again.",
    ]),
  ],
  faqs=[
    ("Do I need new insulation after an animal problem?",
     "Not always. It depends on how long the animals were there and how much of the attic they used. The inspection shows the extent, and we'll tell you if a partial cleanup is enough."),
    ("Can you restore the attic before the animals are gone?",
     "We don't. Restoration comes after removal and sealing, so the new insulation isn't contaminated again."),
    ("Which animals do you clean up after?",
     "Rats, raccoons, squirrels, and bats. See <a href=\"/attic-wildlife-removal/\">attic wildlife removal</a> for how we handle each one."),
    PRICING_FAQ,
  ],
  cta="Animals gone but the attic still smells? Call for a free inspection and a written quote for the cleanup.",
),
]
