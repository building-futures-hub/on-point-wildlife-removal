# Build notes: site structure + six service pages (Dec 10, 2026)

## What's in this repo

- Shared site shell: header (Services and Service Area menus, Pricing, call button), footer (NAP, both phone numbers, FWC license, office hours, **24/7 emergency service outside office hours**, Building Futures LLC credit). Email is deliberately not in the footer.
- 14 Brevard pages migrated from the Elementor build: 12 city pages, the Brevard County hub, the /service-area/ hub. Internal links are now root-relative; schema stays absolute.
- 6 new service pages: /rat-removal/, /raccoon-removal/, /squirrel-removal/, /bat-removal/, /attic-wildlife-removal/ (Pillar 2), /attic-restoration/ (Pillar 3). About 800–1,060 visible words each, with Service + FAQPage + BreadcrumbList schema.
- Lead form wired to /api/lead (Worker), honeypot spam trap, JS and no-JS paths.

## Changes made to the migrated pages

- Trust pill "Licensed & Insured" → "1-Year Exclusion Warranty", and "licensed and insured" removed from the /service-area/ FAQ. Insurance is unconfirmed in the brand profile.
- `[FORM-ENDPOINT]` and `[YYYY-MM-DD]` placeholders resolved (form posts to /api/lead; schema uses dateModified only).
- sameAs now lists Facebook, Instagram and LinkedIn (from the 2023 business info and the May 2026 citation audit). GBP and BBB URLs still to add.
- LocalBusiness schema gains foundingDate 2015 and office opening hours.

## Bat facts used (FWC)

Maternity season April 16–August 14; exclusion allowed August 15–April 15; killing or harming bats is illegal; poisons and toxic substances prohibited; capture and relocation prohibited. Sources: myfwc.com bats-in-buildings page and FWC bat maternity news releases.

## Statements to confirm with Jerry (service pages)

- "We check for young before anything is sealed" (raccoon, squirrel, attic pages). Standard practice, but it describes his process.
- "Photos of every entry point" (attic page). The approved template already says "show you photos."
- No poison: inherited from the approved process strip.

## Missing pages the built pages already link to (build lists these)

| Link | Pages linking | Status |
|---|---|---|
| /service-area/indian-river-county/ | all | built in the first batch; import |
| /attic-animal-removal/ | 14 | first-batch attic SEO hub; import. **Decide how it relates to /attic-wildlife-removal/** so the two don't compete |
| /service-area/melbourne/, /palm-bay/, /viera/, /rockledge/, /cocoa-beach/ | Brevard hub | first batch; import |
| /pricing/ | all | exists on WordPress; needs a new-site version |

The first-batch pages (Melbourne, Palm Bay, Viera, Rockledge, Cocoa Beach, Vero Beach, Sebastian, Fellsmere, Indian River County hub, attic animal removal hub) aren't in this workspace yet. They need the same fixes when imported (insured pill, placeholders, absolute links).

## Before launch

1. Home page: drafted (modeled on the live WordPress home page). Still needed:
   - Team photos in src/images/team/: mariena.jpg, mike.jpg, john.jpg, sean.jpg, cristian.jpg, roel.jpg, zach.jpg, chase.jpg, chris.jpg (from the WP media library; Jerry uses jerry-fine-headshot.jpg).
   - Confirm with Jerry: the 0% financing offer (left off until confirmed) and the "As Seen On" outlets (left off until identified).
2. Images: logo, van photo, favicon into src/images.
3. Legacy redirect map in worker/index.js (REDIRECTS).
4. LEAD_WEBHOOK_URL secret.
5. GBP and BBB URLs into tools/tpl.py sameAs.
6. /contact/ page (the only place the email address may appear) and /pricing/.
