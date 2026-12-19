"""Service-area map (inline SVG) and linked town lists for the /service-area/ hub.
Positions come from each town's latitude/longitude on a simple flat projection, so the map is to scale."""
import math

W, H = 440, 800
LAT_TOP, LAT_BOT, LON_L = 28.66, 27.50, -81.00
KY = H / (LAT_TOP - LAT_BOT)
KX = KY * math.cos(math.radians(28.1))


def xy(lat, lon):
    return round((lon - LON_L) * KX, 1), round((LAT_TOP - lat) * KY, 1)


# (name, slug or None if the page isn't built yet, lat, lon, label side, label dy)
TOWNS = [
    ("Port St. John", "port-st-john", 28.477, -80.788, "l", 0),
    ("Cape Canaveral", "cape-canaveral", 28.392, -80.604, "r", -4),
    ("Merritt Island", "merritt-island", 28.359, -80.690, "l", -6),
    ("Cocoa Beach", None, 28.320, -80.609, "r", 4),
    ("Rockledge", None, 28.317, -80.725, "l", 6),
    ("Viera", None, 28.245, -80.730, "l", 0),
    ("Suntree", "suntree", 28.212, -80.672, "l", 4),
    ("Palm Shores", "palm-shores", 28.190, -80.658, "l", 14),
    ("Satellite Beach", "satellite-beach", 28.176, -80.590, "r", -4),
    ("Indian Harbour Beach", "indian-harbour-beach", 28.149, -80.588, "r", 6),
    ("Melbourne Village", "melbourne-village", 28.086, -80.667, "l", -8),
    ("West Melbourne", "west-melbourne", 28.068, -80.655, "l", 6),
    ("Melbourne", None, 28.084, -80.612, "r", -10),
    ("Indialantic", "indialantic", 28.089, -80.566, "r", 10),
    ("Palm Bay", None, 28.010, -80.640, "l", 6),
    ("Malabar", "malabar", 28.003, -80.566, "r", 8),
    ("Grant-Valkaria", "grant-valkaria", 27.935, -80.555, "r", 4),
    ("Sebastian", None, 27.816, -80.471, "r", 4),
    ("Fellsmere", None, 27.768, -80.602, "l", 4),
    ("Vero Beach", None, 27.638, -80.397, "r", 4),
]
OFFICE = (28.128, -80.700)

# Atlantic shoreline (barrier island, ocean side) and the mainland shore of the Indian River Lagoon, north to south.
OCEAN = [(28.66, -80.62), (28.56, -80.57), (28.46, -80.53), (28.41, -80.585), (28.32, -80.603), (28.17, -80.586),
         (28.09, -80.560), (28.00, -80.535), (27.86, -80.447), (27.74, -80.385), (27.64, -80.355), (27.50, -80.305)]
RIVER = [(28.66, -80.84), (28.48, -80.775), (28.36, -80.728), (28.25, -80.675), (28.14, -80.632), (28.08, -80.600),
         (27.95, -80.540), (27.82, -80.462), (27.64, -80.380), (27.50, -80.330)]
COUNTY_LINE = 27.86


def _path(pts):
    return " ".join(("M" if i == 0 else "L") + "%s %s" % xy(*p) for i, p in enumerate(pts))


def svg(base):
    ocean = _path(OCEAN) + f" L{W} {H} L{W} 0 Z"
    ox, oy = xy(*OFFICE)
    lx, ly = xy(COUNTY_LINE, LON_L)
    rx, _ = xy(COUNTY_LINE, -80.447)
    out = [f'<svg class="areamap" viewBox="0 0 {W} {H}" role="img" aria-labelledby="areamap-t areamap-d" xmlns="http://www.w3.org/2000/svg">',
           '<title id="areamap-t">Map of On Point Wildlife Removal\'s service area</title>',
           '<desc id="areamap-d">Twenty communities in Brevard and Indian River counties on Florida\'s east coast, from Port St. John in the north to Vero Beach in the south, with the office in Melbourne.</desc>',
           f'<rect width="{W}" height="{H}" fill="#F7F8FA"/>',
           f'<path d="{ocean}" fill="#E3ECF6"/>',
           f'<path d="{_path(RIVER)}" fill="none" stroke="#C5D6EA" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
           f'<path d="M{lx} {ly} L{rx} {ly}" stroke="#9AA6BA" stroke-width="1.2" stroke-dasharray="5 5"/>',
           f'<text class="m-county" x="16" y="{ly - 12}">BREVARD COUNTY</text>',
           f'<text class="m-county" x="16" y="{ly + 22}">INDIAN RIVER COUNTY</text>',
           f'<text class="m-water" x="{W - 14}" y="330" text-anchor="end">ATLANTIC</text>',
           f'<text class="m-water" x="{W - 14}" y="346" text-anchor="end">OCEAN</text>',
           f'<circle cx="{ox}" cy="{oy}" r="62" fill="rgba(232,119,34,.10)" stroke="rgba(232,119,34,.45)" stroke-width="1"/>']
    for name, slug, lat, lon, side, dy in TOWNS:
        x, y = xy(lat, lon)
        tx = x + 8 if side == "r" else x - 8
        anchor = "start" if side == "r" else "end"
        label = f'<text class="m-town" x="{tx}" y="{y + 4 + dy}" text-anchor="{anchor}">{name}</text>'
        dot = f'<circle cx="{x}" cy="{y}" r="4" fill="#E87722" stroke="#fff" stroke-width="1.5"/>'
        out.append(f'<a href="{base}{slug}/">{dot}{label}</a>' if slug else dot + label)
    out += [f'<circle cx="{ox}" cy="{oy}" r="7" fill="#1B2A4A" stroke="#fff" stroke-width="2"/>',
            f'<circle cx="{ox}" cy="{oy}" r="12" fill="none" stroke="#1B2A4A" stroke-width="1.5"/>',
            f'<text class="m-office" x="{ox - 18}" y="{oy + 4}" text-anchor="end">Our office</text>',
            '</svg>']
    return "\n".join(out)


REGIONS = [
    ("Brevard mainland", "brevard",
     "Our home base. The office is in Melbourne, and the mainland runs from Port St. John south through the rural towns of Malabar and Grant-Valkaria.",
     ["Melbourne", "Palm Bay", "West Melbourne", "Melbourne Village", "Viera", "Suntree", "Rockledge", "Port St. John", "Palm Shores", "Malabar", "Grant-Valkaria"]),
    ("Brevard beachside &amp; islands", "brevard",
     "Across the Indian River Lagoon: Merritt Island and the barrier island from Cape Canaveral south to Indialantic.",
     ["Merritt Island", "Cape Canaveral", "Cocoa Beach", "Satellite Beach", "Indian Harbour Beach", "Indialantic"]),
    ("Indian River County", "irc",
     "South of the county line, on the Treasure Coast: the riverfront city of Sebastian, Vero Beach, and the agricultural town of Fellsmere.",
     ["Sebastian", "Vero Beach", "Fellsmere"]),
]


def section(base, brev, irc, phone, tel, irc_phone, irc_tel):
    slugs = {t[0]: t[1] for t in TOWNS}
    groups = []
    for h, county, intro, names in REGIONS:
        chips = "".join(
            f'<li><a href="{base}{slugs[n]}/">{n}</a></li>' if slugs[n] else f'<li><span>{n}</span></li>' for n in names)
        num = (f'<a href="tel:{tel}">{phone}</a>' if county == "brevard" else f'<a href="tel:{irc_tel}">{irc_phone}</a>')
        hub = (f'<a href="{brev}">Brevard County service area →</a>' if county == "brevard"
               else f'<a href="{irc}">Indian River County service area →</a>')
        groups.append(f'''      <div class="areagroup">
        <h3>{h}</h3>
        <p>{intro}</p>
        <ul class="townchips">{chips}</ul>
        <p class="areagroup-foot">Call {num} · {hub}</p>
      </div>''')
    return f'''
<section class="block" id="counties">
  <div class="wrap">
    <h2>Find Your Town</h2>
    <p class="lede">Twenty communities across two counties on Florida's east coast. Find your town on the map or in the lists, then call the number for your county.</p>
    <div class="areagrid">
      <figure class="areamap-fig">
{svg(base)}
        <figcaption><span class="k-office"></span>Our office in Melbourne <span class="k-town"></span>Communities we serve</figcaption>
      </figure>
      <div>
{chr(10).join(groups)}
      </div>
    </div>
  </div>
</section>
'''
