"""Site-wide CSS for the shared header, footer and form behavior.
Page-section CSS lives in tpl.py (CSS). make_pages.py writes both to src/assets/site.css."""

EXTRA_CSS = r"""
/* ---------- skip link ---------- */
.skip{position:absolute;left:-9999px;top:0;background:var(--orange);color:#fff;padding:10px 16px;z-index:100;font-weight:700}
.skip:focus{left:10px;top:10px}

/* ---------- header ---------- */
.site-header{background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:50}
.site-header .bar{display:flex;align-items:center;justify-content:space-between;gap:18px;min-height:72px}
.logo{display:flex;align-items:center;text-decoration:none;color:var(--navy);font-family:'Oswald',sans-serif;font-weight:700;font-size:20px;letter-spacing:.02em}
.logo img{height:58px;width:auto}
@media (max-width:760px){.logo img{height:48px}}
.nav{display:flex;align-items:center;gap:22px}
.nav > ul{list-style:none;display:flex;gap:20px;align-items:center}
.nav a{color:var(--navy);text-decoration:none;font-family:'Oswald',sans-serif;font-weight:500;font-size:16px;letter-spacing:.02em}
.nav a:hover,.nav a[aria-current="page"]{color:var(--orange-dark)}
.has-sub{position:relative}
.has-sub > button{background:none;border:0;cursor:pointer;color:var(--navy);font-family:'Oswald',sans-serif;font-weight:500;font-size:16px;letter-spacing:.02em;padding:0}
.has-sub > button::after{content:" ▾";font-size:12px}
.subnav{list-style:none;position:absolute;top:calc(100% + 12px);left:-16px;background:#fff;border:1px solid var(--line);border-radius:8px;box-shadow:0 12px 28px rgba(19,32,58,.15);padding:8px 0;min-width:230px;display:none}
.subnav a{display:block;padding:8px 18px;font-family:'Roboto',sans-serif;font-size:15px}
.has-sub.open .subnav,.has-sub:focus-within .subnav{display:block}
@media(hover:hover){.has-sub:hover .subnav{display:block}}
.header-call{white-space:nowrap;padding:10px 18px;font-size:16px}
.nav a.btn{color:#fff}
.menu-toggle{display:none;background:none;border:2px solid var(--navy);border-radius:6px;padding:7px 12px;font-family:'Oswald',sans-serif;font-size:15px;color:var(--navy);cursor:pointer}
@media(max-width:900px){
  .menu-toggle{display:block}
  .nav{display:none;position:absolute;top:100%;left:0;right:0;background:#fff;border-bottom:1px solid var(--line);flex-direction:column;align-items:stretch;padding:12px 20px 20px;gap:12px}
  .nav.open{display:flex}
  .nav > ul{flex-direction:column;align-items:stretch;gap:0}
  .nav > ul > li{border-bottom:1px solid var(--line);padding:10px 0}
  .subnav{position:static;display:block;box-shadow:none;border:0;padding:4px 0 0 12px;min-width:0}
  .has-sub > button::after{content:""}
  .header-call{text-align:center}
}

/* ---------- footer ---------- */
.site-footer{background:var(--navy-deep);color:#C9D3E6;padding:44px 0 24px;font-size:15px}
.site-footer .cols{display:grid;grid-template-columns:1.3fr 1fr 1fr 1fr;gap:28px}
.site-footer h2{color:#fff;font-size:18px;margin-bottom:10px}
.site-footer a{color:#fff;text-decoration:none}
.site-footer a:hover{text-decoration:underline}
.site-footer ul{list-style:none}
.site-footer li{margin-bottom:6px}
.site-footer .hours strong{color:#fff}
.site-footer .emergency{color:#FFD9B3;font-weight:700}
.site-footer .legal{border-top:1px solid rgba(255,255,255,.15);margin-top:30px;padding-top:16px;font-size:13px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px}
@media(max-width:900px){.site-footer .cols{grid-template-columns:1fr 1fr}}
@media(max-width:560px){.site-footer .cols{grid-template-columns:1fr}}

/* ---------- forms ---------- */
.hp{position:absolute!important;left:-9999px!important;width:1px;height:1px;overflow:hidden}
.form-status{font-size:14px;font-weight:700;color:var(--navy);margin-top:10px;text-align:center}
.form-status.err{color:#A3260F}

/* ---------- related links ---------- */
.related{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:14px}
.related a{display:inline-block;background:#fff;border:1px solid var(--line);border-left:4px solid var(--orange);border-radius:6px;padding:8px 14px;text-decoration:none;color:var(--navy);font-weight:500}
.related a:hover{border-color:var(--navy)}

/* ---------- simple pages (404, thanks, staging home) ---------- */
.simple{padding:64px 0 72px}
.simple h1{font-size:36px;margin-bottom:12px}
.simple ul{margin:0 0 18px 20px}
.simple li{margin-bottom:6px}
@media (max-width:760px){
  .hero{background:linear-gradient(100deg, rgba(19,32,58,.93) 0%, rgba(27,42,74,.86) 60%, rgba(27,42,74,.75) 100%),url('/images/team-fleet-960.jpg') center 35%/cover no-repeat}
}
.owner-grid{display:grid;grid-template-columns:340px 1fr;gap:48px;align-items:end}
.owner{padding-bottom:0}
.owner-grid img{width:100%;height:auto;display:block}
.owner-grid > div{padding-bottom:56px}
.owner .eyebrow{color:#E87722;font-weight:700;text-transform:uppercase;letter-spacing:.06em;font-size:13px;margin:0 0 6px}
.owner h2{margin-top:0}
.owner ul{margin:0 0 0 20px}
.owner li{margin-bottom:6px}
@media (max-width:760px){.owner-grid{grid-template-columns:1fr;gap:22px}.owner-grid img{max-width:260px;margin:0 auto}.owner-grid > div{padding-bottom:4px}.owner-grid img{order:2}}

/* ---------- home page ---------- */
.eyebrow{color:#E87722;font-weight:700;text-transform:uppercase;letter-spacing:.06em;font-size:13px;margin:0 0 6px}
.home-hero h1{font-size:46px;margin-bottom:4px}
.home-hero .tagline{font-family:'Oswald',sans-serif;font-size:24px;color:#FFD9B3;letter-spacing:.02em;margin:0 0 14px}
.svc-quick{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 6px;list-style:none}
.svc-quick a{display:inline-block;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.35);color:#fff;text-decoration:none;border-radius:6px;padding:8px 14px;font-family:'Oswald',sans-serif;font-size:15px;letter-spacing:.03em}
.svc-quick a:hover{background:var(--orange);border-color:var(--orange)}
.svcgrid.six{grid-template-columns:repeat(3,1fr)}
.video-split{display:grid;grid-template-columns:1fr 1.15fr;gap:40px;align-items:center}
.video-frame{position:relative;aspect-ratio:16/9;border-radius:10px;overflow:hidden;box-shadow:0 12px 28px rgba(19,32,58,.18);background:var(--navy)}
.video-frame iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.note-box{background:#fff;border:1px solid var(--line);border-left:4px solid var(--navy);border-radius:6px;padding:12px 16px;font-size:14.5px;margin-top:16px}
.creds{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;text-align:center}
.creds div{background:#fff;border:1px solid var(--line);border-radius:10px;padding:22px 16px}
.creds strong{display:block;font-family:'Oswald',sans-serif;font-size:20px;color:var(--navy);margin-bottom:4px}
.creds span{font-size:14.5px;color:var(--muted)}
.motto{margin:18px 0;padding:16px 20px;border-left:4px solid var(--orange);background:var(--bg-alt,#F4F6FA);border-radius:0 8px 8px 0;font-style:italic}
.motto footer{font-style:normal;font-weight:700;color:var(--navy);margin-top:8px;font-size:14.5px}
.reviews{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.review{background:#fff;border:1px solid var(--line);border-radius:10px;padding:20px;margin:0;display:flex;flex-direction:column}
.review .stars{color:var(--orange);letter-spacing:2px;font-size:17px;margin-bottom:8px}
.review p{font-size:15px;margin:0 0 12px;flex:1}
.review footer{font-weight:700;color:var(--navy);font-size:14.5px}
.review footer span{font-weight:400;color:var(--muted)}
.team{display:grid;grid-template-columns:repeat(5,1fr);gap:18px;list-style:none}
.team li{background:#fff;border:1px solid var(--line);border-radius:10px;overflow:hidden;text-align:center}
.team img{display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;background:#E8EDF5}
.team strong{display:block;font-family:'Oswald',sans-serif;font-size:18px;color:var(--navy);padding:10px 8px 0}
.team span{display:block;font-size:12.5px;letter-spacing:.05em;text-transform:uppercase;color:var(--muted);padding:2px 8px 12px}
@media(max-width:900px){.svcgrid.six,.reviews,.creds{grid-template-columns:1fr 1fr}.team{grid-template-columns:repeat(3,1fr)}.video-split{grid-template-columns:1fr}}
@media(max-width:560px){.home-hero h1{font-size:34px}.svcgrid.six,.reviews,.creds{grid-template-columns:1fr}.team{grid-template-columns:1fr 1fr}}
"""
