"""Site-wide CSS for the shared header, footer and form behavior.
Page-section CSS lives in tpl.py (CSS). make_pages.py writes both to src/assets/site.css."""

EXTRA_CSS = r"""
/* ---------- skip link ---------- */
.skip{position:absolute;left:-9999px;top:0;background:var(--orange);color:#fff;padding:10px 16px;z-index:100;font-weight:700}
.skip:focus{left:10px;top:10px}

/* ---------- top bar ---------- */
.topbar{background:#033A70;color:#DCE8F5;font-family:'Poppins',sans-serif;font-size:13px}
.topbar .wrap{display:flex;justify-content:space-between;align-items:center;gap:16px;min-height:36px}
.topbar-facts{list-style:none;display:flex;gap:0 14px;white-space:nowrap}
.topbar-facts li+li::before{content:"·";margin-right:14px;color:#7FA6D0}
.topbar-facts li:first-child{color:#FFC89C;font-weight:600}
.topbar-contact{margin:0;display:flex;gap:16px;white-space:nowrap}
.topbar-contact a{color:#fff;font-weight:600;text-decoration:none}
@media(max-width:1500px){.topbar-contact span{display:none}}
@media(max-width:900px){.topbar-facts li:nth-child(n+3){display:none}}
@media(max-width:560px){.topbar-facts li:nth-child(n+2){display:none}}

/* ---------- header ---------- */
.site-header{background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:50;font-family:'Poppins',sans-serif;box-shadow:0 2px 10px rgba(3,58,112,.06)}
.site-header .bar{display:flex;align-items:center;justify-content:space-between;gap:18px;min-height:78px}
.logo{display:flex;align-items:center;text-decoration:none;color:#04529D;font-weight:700;font-size:20px}
.logo img{height:62px;width:auto}
@media (max-width:760px){.logo img{height:48px}}
.nav{display:flex;align-items:center;gap:26px}
.nav > ul{list-style:none;display:flex;gap:26px;align-items:center}
.nav a,.has-sub > button{color:#04529D;text-decoration:none;font-family:'Poppins',sans-serif;font-weight:500;font-size:16px}
.nav > ul > li > a,.has-sub > button{padding:8px 0;border-bottom:3px solid transparent}
.nav > ul > li > a:hover,.nav > ul > li > a[aria-current="page"],.has-sub:hover > button,.has-sub.open > button{border-bottom-color:#F37024}
.has-sub{position:relative}
.has-sub > button{background:none;border-width:0 0 3px;border-style:solid;border-color:transparent;cursor:pointer}
.has-sub > button::after{content:" ▾";font-size:12px}
.subnav{position:absolute;top:100%;left:-20px;background:#fff;border:1px solid var(--line);border-top:3px solid #F37024;border-radius:0 0 10px 10px;box-shadow:0 14px 30px rgba(3,58,112,.16);display:none}
.mega{padding:20px 24px;grid-template-columns:repeat(2,max-content);gap:8px 40px}
.mega-wide{grid-template-columns:repeat(3,max-content);left:-220px}
.mega ul{list-style:none}
.mega-h{font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#F37024;margin:0 0 8px}
.mega a{display:block;padding:5px 0;font-size:15px;font-weight:400;color:#1F2A3D;white-space:nowrap}
.mega a:hover,.mega a[aria-current="page"]{color:#04529D;text-decoration:underline}
.mega-foot{grid-column:1/-1;border-top:1px solid var(--line);margin:8px 0 0;padding-top:12px;display:flex;justify-content:space-between;gap:20px;align-items:baseline;font-size:13px;color:var(--muted)}
.mega-foot a{font-weight:600;color:#04529D;font-size:15px}
.has-sub.open .subnav,.has-sub:focus-within .subnav{display:grid}
@media(hover:hover){.has-sub:hover .subnav{display:grid}}
.header-call{white-space:nowrap;padding:11px 22px;font-size:16px;font-family:'Poppins',sans-serif;font-weight:600;text-transform:none;letter-spacing:0;background:#F37024;border-radius:50px}
.header-call:hover{background:#D95F17}
.nav a.btn{color:#fff}
.menu-toggle{display:none;background:none;border:2px solid #04529D;border-radius:6px;padding:7px 14px;font-family:'Poppins',sans-serif;font-weight:500;font-size:15px;color:#04529D;cursor:pointer}
@media(max-width:1000px){
  .menu-toggle{display:block}
  .nav{display:none;position:absolute;top:100%;left:0;right:0;background:#fff;border-bottom:1px solid var(--line);flex-direction:column;align-items:stretch;padding:8px 20px 20px;gap:12px;max-height:calc(100vh - 80px);overflow-y:auto}
  .nav.open{display:flex}
  .nav > ul{flex-direction:column;align-items:stretch;gap:0}
  .nav > ul > li{border-bottom:1px solid var(--line);padding:6px 0}
  .nav > ul > li > a,.has-sub > button{display:block;width:100%;text-align:left;padding:8px 0;border-bottom:0}
  .subnav,.mega-wide{position:static;display:none;box-shadow:none;border:0;padding:4px 0 8px 12px;grid-template-columns:1fr;gap:10px}
  .has-sub.open .subnav{display:grid}
  .mega-foot{flex-direction:column;gap:4px}
  .header-call{text-align:center}
}

/* ---------- footer ---------- */
.site-footer{background:#033A70;color:#C9DAEE;padding:48px 0 24px;font-family:'Poppins',sans-serif;font-size:14.5px;line-height:1.7}
.site-footer a{color:#fff;text-decoration:none}
.site-footer a:hover{text-decoration:underline}
.foot-top{display:grid;grid-template-columns:1.4fr 1fr;gap:40px;padding-bottom:30px;margin-bottom:30px;border-bottom:1px solid rgba(255,255,255,.16)}
.foot-logo{display:inline-block;background:#fff;border-radius:10px;padding:8px 14px;margin-bottom:14px}
.foot-logo img{height:64px;width:auto}
.foot-brand p{max-width:52ch;margin:0}
.foot-contact p{margin:0 0 10px}
.foot-contact a{font-weight:600;font-size:16px}
.site-footer .emergency{color:#FFC89C;font-weight:600}
.site-footer .cols{display:grid;grid-template-columns:1fr 1fr 1fr 1.4fr;gap:30px}
.site-footer h2{color:#fff;font-family:'Poppins',sans-serif;font-size:16px;font-weight:600;margin-bottom:12px;padding-bottom:8px;border-bottom:2px solid #F37024;display:inline-block}
.site-footer ul{list-style:none}
.site-footer li{margin-bottom:6px}
.foot-lic{font-size:13px;margin-top:14px;color:#A9C0DC}
.foot-map{width:100%;height:170px;border:0;border-radius:8px;display:block;margin-bottom:8px}
.site-footer .legal{border-top:1px solid rgba(255,255,255,.16);margin-top:32px;padding-top:16px;font-size:13px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px}
.callbar{display:none}
@media(max-width:900px){.site-footer .cols{grid-template-columns:1fr 1fr}.foot-top{grid-template-columns:1fr;gap:20px}}
@media(max-width:760px){
  .callbar{display:block;position:fixed;left:0;right:0;bottom:0;z-index:60;background:#F37024;color:#fff;text-align:center;font-family:'Poppins',sans-serif;font-weight:600;font-size:17px;padding:13px 10px;text-decoration:none;box-shadow:0 -3px 12px rgba(0,0,0,.25)}
  body{padding-bottom:52px}
}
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
  .hero{background:linear-gradient(100deg, rgba(3,58,112,.93) 0%, rgba(4,82,157,.86) 60%, rgba(4,82,157,.75) 100%),url('/images/home/Gemini_Generated_Image_46cf3fd0b97ee097.jpeg') center 60%/cover no-repeat}
}
.owner-grid{display:grid;grid-template-columns:340px 1fr;gap:48px;align-items:end}
section.block.owner{padding-bottom:0}
.owner-grid img{width:100%;height:auto;display:block}
.owner-grid > div{padding-bottom:56px}
.owner .eyebrow{color:#F37024;font-weight:700;text-transform:uppercase;letter-spacing:.06em;font-size:13px;margin:0 0 6px}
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
.hm-hero{position:relative;color:#fff;padding:120px 0 64px;border-bottom:10px solid #F37024;background:linear-gradient(rgba(10,20,40,.45),rgba(10,20,40,.45)),url('/images/home/Gemini_Generated_Image_46cf3fd0b97ee097.jpeg') center 60%/cover no-repeat}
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

.citygrid .citycard{display:block;background:#fff;border:1px solid var(--line);border-top:4px solid var(--orange);border-radius:8px;padding:16px 18px;color:var(--ink)}
.countycards.three{grid-template-columns:repeat(3,minmax(0,1fr))}
@media(max-width:900px){.countycards.three{grid-template-columns:1fr}}
.handle{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin:20px 0 16px}
.handle-card{background:#fff;border:1px solid var(--line);border-radius:10px;padding:22px 26px}
.handle-card.yes{border-top:5px solid #04529D}
.handle-card.no{border-top:5px solid var(--orange)}
.handle-card h3{font-size:22px;margin-bottom:10px}
.handle-card ul{list-style:none;margin:0;padding:0}
.handle-card li{padding:9px 0 9px 32px;border-bottom:1px solid var(--line);position:relative;font-size:17px}
.handle-card li:last-child{border-bottom:0}
.handle-card.yes li:before{content:"\2713";position:absolute;left:4px;color:#04529D;font-weight:700}
.handle-card.no li:before{content:"\2715";position:absolute;left:4px;color:var(--orange);font-weight:700}
.handle-note{font-size:17px}
.ratcompare{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin:20px 0}
.ratcard{margin:0;background:#fff;border:1px solid var(--line);border-radius:10px;overflow:hidden}
.ratcard img{display:block;width:100%;height:auto}
.ratcard figcaption{padding:16px 20px;font-size:16px;line-height:1.55}
@media(max-width:800px){.handle,.ratcompare{grid-template-columns:1fr}}
/* ---------- service area map and town lists ---------- */
.areagrid{display:grid;grid-template-columns:minmax(0,440px) 1fr;gap:44px;align-items:start;margin-top:22px}
.areamap-fig{position:sticky;top:100px;border:1px solid var(--line);border-radius:10px;overflow:hidden;background:#F7F8FA;box-shadow:0 4px 16px rgba(3,58,112,.07)}
.areamap{display:block;width:100%;height:auto}
.areamap text{font-family:'Roboto',sans-serif}
.areamap .m-town{font-size:12.5px;font-weight:500;fill:#2A3346}
.areamap a .m-town{fill:#04529D;font-weight:700}
.areamap a:hover .m-town,.areamap a:focus .m-town{fill:#C2500B;text-decoration:underline}
.areamap .m-county{font-size:11px;font-weight:700;letter-spacing:.14em;fill:#7C879B}
.areamap .m-water{font-size:11px;letter-spacing:.2em;fill:#8FA8C6}
.areamap .m-office{font-size:12.5px;font-weight:700;fill:#04529D}
.areamap-fig figcaption{display:flex;flex-wrap:wrap;align-items:center;gap:6px 8px;padding:10px 14px;font-size:13px;color:var(--muted);background:#fff;border-top:1px solid var(--line)}
.k-office,.k-town{display:inline-block;border-radius:50%}
.k-office{width:12px;height:12px;background:#04529D;box-shadow:0 0 0 2px #fff,0 0 0 3.5px #04529D;margin:0 4px 0 3px}
.k-town{width:10px;height:10px;background:#F37024;margin-left:12px}
.areagroup{padding:0 0 22px;margin-bottom:22px;border-bottom:1px solid var(--line)}
.areagroup:last-child{border-bottom:0;margin-bottom:0}
.areagroup h3{font-size:24px;margin-bottom:6px}
.areagroup > p{color:var(--muted);font-size:15px;margin-bottom:12px;max-width:62ch}
.townchips{list-style:none;display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px}
.townchips a,.townchips span{display:inline-block;border:1px solid var(--line);border-radius:6px;padding:6px 12px;font-size:14.5px;background:#fff;color:var(--ink);text-decoration:none}
.townchips a{border-left:4px solid var(--orange);color:var(--navy);font-weight:700}
.townchips a:hover{border-color:var(--navy);background:#F5F7FA}
.areagroup .areagroup-foot{font-size:14.5px;color:var(--ink);margin:0}
.areagroup-foot a{font-weight:700}
@media(max-width:920px){.areagrid{grid-template-columns:1fr;gap:24px}.areamap-fig{position:static;max-width:440px;margin:0 auto}}
"""
