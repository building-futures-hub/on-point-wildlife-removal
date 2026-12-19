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

/* ---------- home page (mirrors the WordPress home page layout) ---------- */
.hm{font-family:'Poppins',sans-serif;color:#334155}
.hm h1,.hm h2,.hm h3{font-family:'Poppins',sans-serif;color:#04529D;font-weight:600;line-height:1.2}
.hm-wrap{max-width:1140px;margin:0 auto;padding:0 20px}
.hm-pill{display:inline-flex;align-items:center;gap:8px;background:#F37024;color:#fff;font-family:'Poppins',sans-serif;font-weight:600;font-size:20px;border-radius:50px;padding:9px 24px;text-decoration:none;box-shadow:0 3px 8px rgba(0,0,0,.25);border:2px solid #fff}
.hm-pill:hover{background:#D95F17}
.hm-pill::after,.hm-hero-btns a::after{content:"";width:18px;height:18px;flex:none;border:2px solid currentColor;border-radius:50%;background:no-repeat center/10px url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 10 10'%3E%3Cpath d='M1 5h7M5.5 2l3 3-3 3' fill='none' stroke='white' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E")}
.hm-hero{position:relative;color:#fff;padding:120px 0 64px;border-bottom:10px solid #F37024;background:linear-gradient(rgba(10,20,40,.45),rgba(10,20,40,.45)),url('/images/team-fleet.jpg') center 35%/cover no-repeat}
.hm-hero-in{max-width:1000px;margin:0 auto;padding:0 20px}
.hm-hero h1{color:#fff;font-size:65px;font-weight:700;margin:0 0 10px;text-shadow:0 2px 10px rgba(0,0,0,.45)}
.hm-hero .tag{font-size:28px;font-weight:600;margin:0 0 22px;text-shadow:0 2px 8px rgba(0,0,0,.5)}
.hm-hero-btns{display:grid;grid-template-columns:repeat(2,minmax(0,300px));gap:16px 24px;list-style:none;margin:0;padding:0}
.hm-hero-btns a{display:flex;align-items:center;justify-content:center;gap:8px;background:#fff;color:#04529D;font-weight:500;font-size:20px;border-radius:50px;padding:11px 20px;text-decoration:none;box-shadow:0 3px 8px rgba(0,0,0,.3)}
.hm-hero-btns a::after{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 10 10'%3E%3Cpath d='M1 5h7M5.5 2l3 3-3 3' fill='none' stroke='%2304529D' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E")}
.hm-hero-btns a:hover{background:#EAF2FB}
.hm-fin{background:#044E96 repeating-linear-gradient(135deg,rgba(255,255,255,.035) 0 2px,transparent 2px 10px);color:#fff;text-align:center;padding:34px 20px 26px;border-bottom:3px solid #033A70;font-family:'Oswald',sans-serif}
.hm-fin .new{display:inline-block;background:#F37024;border-radius:50px;font-size:12px;font-weight:700;letter-spacing:2.5px;padding:3px 16px;margin-bottom:12px}
.hm-fin p{margin:0}
.hm-fin .big{font-size:44px;font-weight:700;line-height:1.15}
.hm-fin .big span{color:#F37024}
.hm-fin .upto{font-size:24px;font-weight:500;letter-spacing:1px;color:rgba(255,255,255,.75);margin-top:6px}
.hm-fin .terms{font-family:'Roboto',sans-serif;font-size:12px;color:rgba(255,255,255,.5);margin-top:18px}
.hm-sec{padding:56px 0}
.hm-tint{background:#F0F5FA}
.hm-center{text-align:center}
.hm-kicker{color:#F37024;font-size:30px;font-weight:600;margin:0}
.hm-h2xl{font-size:55px;margin:0 0 36px}
.hm-h2{font-size:49px;margin:0 0 30px}
.hm-steps{display:grid;grid-template-columns:repeat(4,1fr);gap:28px;max-width:1000px;margin:0 auto;list-style:none;padding:0}
.hm-steps img{width:130px;height:130px;margin:0 auto;display:block}
.hm-steps li::before{content:none}
.hm-steps span{display:block;color:#04529D;font-size:22px;font-weight:600;line-height:1.35;padding-top:20px;margin-top:10px;position:relative}
.hm-steps span::before{content:"";position:absolute;top:0;left:50%;transform:translateX(-50%);width:100px;height:4px;background:#F37024}
.hm-video{display:grid;grid-template-columns:1.25fr 1fr;gap:40px;align-items:center;max-width:1040px;margin:0 auto}
.hm-video img{width:190px;height:auto;margin-bottom:8px}
.hm-video h2{font-size:40px;margin:0}
.hm-frame{position:relative;aspect-ratio:16/9;background:#04529D;overflow:hidden}
.hm-frame iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.hm-note{color:#04529D;font-size:30px;font-weight:600;line-height:1.35;max-width:980px;margin:0 auto 22px}
.hm-nwcoa{color:#04529D;font-size:28px;font-weight:600;margin:28px 0 14px}
.hm-nwcoa+img{width:125px;height:125px;margin:0 auto}
.hm-about{display:grid;grid-template-columns:1fr 1.25fr;gap:48px;align-items:center}
.hm-about>img{width:100%;height:auto}
.hm-about .bat{width:120px;height:auto;margin-bottom:10px}
.hm-about h2{font-size:40px;margin:0 0 16px}
.hm-about p{color:#000;font-size:16px;line-height:1.7;margin:0 0 20px}
.hm-rev{background:#F37024;padding:44px 0 0;margin-bottom:150px}
.hm-rev-in{display:grid;grid-template-columns:330px 1fr;gap:28px;align-items:start;max-width:1400px;margin:0 auto;padding:0 20px 0 40px}
.hm-rev h2{color:#fff;font-size:40px;margin:0 0 18px}
.hm-rev-in>div>p{color:#fff;font-size:20px;font-weight:600;line-height:1.4;margin:0 0 44px}
.hm-cards{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding:26px 4px 16px;margin-bottom:-150px;list-style:none}
.hm-cards li{flex:0 0 250px;scroll-snap-align:start;background:#fff;border-radius:6px;box-shadow:0 3px 12px rgba(0,0,0,.18);padding:34px 16px 16px;text-align:center;position:relative;font-size:13.5px;line-height:1.5;color:#334155}
.hm-cards .av{position:absolute;top:-24px;left:50%;transform:translateX(-50%);width:48px;height:48px;border-radius:50%;background:#04529D;color:#fff;font-size:22px;font-weight:600;display:flex;align-items:center;justify-content:center;border:3px solid #fff}
.hm-cards strong{display:block;color:#111;font-size:14px}
.hm-cards .src{display:block;color:#8A94A6;font-size:12px}
.hm-cards .st{display:block;color:#FBBC04;font-size:18px;letter-spacing:2px;margin:4px 0 6px}
.hm-cards p{margin:0;max-height:9em;overflow-y:auto}
.hm-team{display:grid;grid-template-columns:repeat(3,1fr);gap:28px 22px;max-width:760px;margin:0 auto;list-style:none;padding:0}
.hm-team li{background:#fff;border:1px solid #D9DEE6;box-shadow:0 2px 8px rgba(0,0,0,.18);padding:4px 4px 12px;text-align:center}
.hm-team li:last-child:nth-child(3n+1){grid-column:2}
.hm-team img{display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;background:#E8EDF5}
.hm-team strong{display:block;color:#04529D;font-size:28px;font-weight:600;line-height:1.2;padding-top:10px}
.hm-team span{display:block;color:#F37024;font-size:15px;font-weight:500;text-transform:uppercase;padding-top:4px}
.hm-hope{background:#04529D;text-align:center;padding:36px 20px 30px}
.hm-hope h2{color:#fff;font-size:49px;margin:0 0 18px}
.hm-seen-row{display:flex;align-items:center;justify-content:center;gap:24px;flex-wrap:wrap}
.hm-seen-row img{height:150px;width:auto;max-width:100%}
.hm-form{max-width:560px;margin:0 auto}
.hm-form .formcard{box-shadow:0 6px 22px rgba(4,82,157,.16);border:1px solid #D9DEE6}
@media(max-width:900px){
  .hm-hero{padding:70px 0 44px}.hm-hero h1{font-size:40px}.hm-hero .tag{font-size:21px}
  .hm-h2xl,.hm-h2,.hm-hope h2{font-size:32px}.hm-kicker,.hm-note{font-size:22px}
  .hm-steps{grid-template-columns:1fr 1fr}.hm-video,.hm-about,.hm-rev-in{grid-template-columns:1fr}
  .hm-video h2,.hm-about h2,.hm-rev h2{font-size:30px}.hm-rev-in{padding:0 20px}.hm-rev-in>div>p{margin-bottom:10px}
  .hm-team{grid-template-columns:1fr 1fr}.hm-team li:last-child:nth-child(3n+1){grid-column:auto}
  .hm-fin .big{font-size:32px}
}
@media(max-width:560px){.hm-hero-btns{grid-template-columns:1fr}.hm-hero-btns a,.hm-pill{font-size:17px}.hm-team strong{font-size:22px}.hm-team span{font-size:12px}}
"""
