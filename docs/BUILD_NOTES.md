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

1. Home page: built to mirror the live WordPress home page (header and footer excepted; those get their own redesign). Images are in src/images/home/ and src/images/team/.
   - Jerry confirmed (Dec 2026): keep the 0% financing banner and the Angie's List 2019 badge.
   - Still open: a current crew photo for the top section (it uses the crop of Jerry and the van), and where "Know More" and "Get in touch" should point once /about/ and /contact/ exist.
2. Images: logo, van photo, favicon into src/images.
3. Legacy redirect map in worker/index.js (REDIRECTS).
4. LEAD_WEBHOOK_URL secret.
5. GBP and BBB URLs into tools/tpl.py sameAs.
6. /contact/ page (the only place the email address may appear) and /pricing/.

# Ten new pages (Dec 21, 2026)

Built: /about/, /contact/, /pricing/ and /attic-animal-removal/ (tools/build_pages.py); /service-area/indian-river-county/ (tools/build_irc.py, copy in tools/irc_content.py); Melbourne, Palm Bay, Viera, Rockledge and Cocoa Beach (tools/cities_extra.py). The build reports no links to missing pages.

**Deploy change:** the Cloudflare build command is now `python3 tools/make_pages.py && node build.mjs`, so pages are regenerated from tools/ on every deploy. Edit tools/, not src/pages (src/pages in the repo can lag behind until someone runs make_pages.py locally).

- /attic-animal-removal/ is a diagnostic guide (what the sounds and signs mean). /attic-wildlife-removal/ stays the service page, so the two don't compete.
- About and Pricing copy is adapted from Jerry's WordPress About and Pricing pages. Left out on purpose: the insurance claim (unconfirmed in the brand profile), "cutting edge technology nobody else uses", trapping language, and the WordPress bat dates (April 15 to Aug 15; FWC says April 16 to August 14).
- Removed "licensing and insurance documentation" from the Indian Harbour Beach and Cape Canaveral copy (insurance unconfirmed).
- Indian River County city cards are plain text until Vero Beach, Sebastian and Fellsmere pages exist.

## For Jerry to confirm

- **Inspection fee:** the WordPress pricing page mentions an inspection fee credited toward the work. The new site says the inspection is free (Brian, Dec 2026). One of the two has to change.
- **Hiring standards (About):** background, driving-record and drug checks, and every technician holds a Florida wildlife license. From the WordPress About page; confirm still current.
- **Financing (Pricing FAQ):** 0% for up to 24 months, terms apply, from the home page banner.
- **Melbourne:** 2020 population and "merger doubled the city" are from Wikipedia only; the coconut-palm northern-limit claim is from Wikipedia only; Wickham Park is a county park.
- **Palm Bay:** quadrant descriptions for Southeast and Northwest are general; Turkey Creek Sanctuary and Fred Poppe Regional Park details are from Wikipedia only.
- **Viera:** neighborhood names (Auburn Lakes, Bayhill, Grand Isle, Adelaide, Sonoma, Summer Lakes, Solerno) are from Wikipedia; confirm none are inside Suntree. Early-1940s ranch purchase is from viera.com only.
- **Rockledge:** incorporation date conflicts between sources (August 6 or 7, 1887; the page uses August 7). The historic-home FAQ says we match materials and work around original details; confirm that's how Jerry handles them.
- **Cocoa Beach:** "much of the city was built in the 1960s" is inferred from census growth; the 37 canals / about nine miles figure is from Wikipedia only; neighborhood labels are descriptive, not official names.
- **Indian River County:** confirm service in Indian River Shores, Orchid and unincorporated areas; Gifford and Vero Lake Estates are named as unincorporated communities near groves (general statement); Fellsmere's 1911 incorporation is from Wikipedia only.

## Rat page graphics and "What we handle" (Dec 21, 2026)

- Rat page: new "Roof Rat or Woodrat?" section with two illustrations (`src/images/rats/`), cropped from Brian's Gemini graphics. They're labeled as illustrations, not job photos.
- About and Contact pages: "What We Handle, and What We Don't" section, built as text (`handle_section()` in `tools/build_pages.py`).
- Images can now be moved without manual uploads: upload to Drive, share by link, fetch `lh3.googleusercontent.com/d/<id>=d` from a workers.dev tab, and postMessage it to the GitHub upload tab. GitHub's CSP blocks fetching Drive directly. Trash the Drive copies afterwards.

For Jerry to confirm:
- The "don't handle" list: snakes, birds, skunks, alligators, black bears, general pest control (from his WordPress pricing page, minus iguanas).
- The woodrat wording: native eastern woodrat near woods and palmetto scrub, mostly in sheds and outbuildings. Is this something he sees on the Space Coast?
