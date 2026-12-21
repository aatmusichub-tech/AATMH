"""Builds the All About The Music Hub static site into ../site from one template."""
import math, pathlib, html

OUT = pathlib.Path(__file__).resolve().parent.parent / 'site'
SITE = 'https://www.allaboutthemusichub.org'
EMAIL, PHONE, PHONE_T = 'hello@allaboutthemusichub.org', '+44 7476 402805', '+447476402805'
DONATE = 'https://pay.sumup.com/b2c/QVKYC2MQ'
APPEAL = 'https://pay.sumup.com/b2c/QOPTLHET'
SOCIAL = [('Instagram', 'https://www.instagram.com/all.about.themusic/'),
          ('Facebook', 'https://www.facebook.com/share/14E6sHYgK5q/'),
          ('WhatsApp channel', 'https://whatsapp.com/channel/0029VbAQcsL5K3zdomLcnS1w'),
          ('TikTok', 'https://www.tiktok.com/@allaboutthemusichub')]
NAV = [('index.html', 'Home'), ('whats-on.html', "What's on"), ('sound-exchange.html', 'Sound Exchange'), ('melody-and-mindfulness.html', 'Melody & Mindfulness'), ('concerts.html', 'Concerts'),
       ('services.html', 'Services'), ('community.html', 'Community'), ('about.html', 'About'), ('contact.html', 'Contact')]
ROLES = ['Student / learner', 'Parent or carer', 'Music tutor / teacher', 'Music practitioner',
         'School or organisation', 'Community group', 'Supporter / volunteer', 'Other']

HOT = """<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>"""


def strings_svg(w=560, h=460, n=9, cls=''):
    """The logo's motif: a fan of sweeping strings with red dots where they start."""
    paths, dots = [], []
    for i in range(n):
        x0 = 120 + i * 30
        y0 = 40 + i * 6
        c1 = (x0 + 140, y0 + 60 + i * 8)
        c2 = (x0 - 220, h - 160 + i * 6)
        x1, y1 = 40 + i * 52, h - 10
        op = 0.55 + 0.45 * (i / (n - 1))
        paths.append(f'<path d="M{x0} {y0} C{c1[0]} {c1[1]} {c2[0]} {c2[1]} {x1} {y1}" stroke="#c9c3c3" stroke-opacity="{op:.2f}" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
        dots.append(f'<circle cx="{x0}" cy="{y0}" r="7" fill="#ff5757"/>')
    note = ('<g fill="#ff5757"><ellipse cx="468" cy="96" rx="20" ry="14" transform="rotate(-20 468 96)"/>'
            '<rect x="484" y="20" width="5" height="76" rx="2"/></g>'
            '<g fill="#f4f0f0" opacity=".85"><ellipse cx="60" cy="330" rx="15" ry="11" transform="rotate(-20 60 330)"/>'
            '<rect x="72" y="270" width="4" height="60" rx="2"/><path d="M76 270 q26 10 22 36 q-6 -18 -22 -20z"/></g>')
    return (f'<svg class="{cls}" viewBox="0 0 {w} {h}" aria-hidden="true" preserveAspectRatio="xMidYMid meet">'
            + ''.join(paths) + ''.join(dots) + note + '</svg>')


def signup(title='Join the Music Hub mailing list',
           text='Be first to hear about concerts, workshops and community projects. No spam, unsubscribe any time.',
           pid='s'):
    opts = ''.join(f'<option>{r}</option>' for r in ROLES)
    return f'''<section class="deep" id="signup"><style>
.su{{display:grid;gap:36px;grid-template-columns:repeat(auto-fit,minmax(min(100%,380px),1fr));align-items:center}}
.su .fields{{grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr))}}
.su .msg{{background:#3a3535;color:#fff}}</style>
<div class="wrap su"><div><h2>{title}</h2><p>{text}</p></div>
<form class="signup" novalidate><div class="fields">
<div><label for="{pid}-name">First name</label><input id="{pid}-name" name="fields[name]" autocomplete="given-name"></div>
<div><label for="{pid}-email">Email</label><input id="{pid}-email" name="fields[email]" type="email" autocomplete="email" required></div>
<div class="full"><label for="{pid}-type">I am a…</label><select id="{pid}-type" name="fields[type]">{opts}</select></div>
<input type="hidden" name="ml-submit" value="1"><input type="hidden" name="anticsrf" value="true">
<div class="full"><button class="btn" type="submit">Subscribe</button></div></div>
<p class="msg" role="status"></p></form></div></section>'''


def page(fname, title, desc, body, hero=None):
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if h == fname else ""}>{t}</a>' for h, t in NAV)
    soc = ''.join(f'<li><a href="{u}">{t}</a></li>' for t, u in SOCIAL)
    links = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV[1:])
    hero_html = ''
    if hero:
        hero_html = f'''<section class="phero">{strings_svg()}<div class="wrap"><h1>{hero[0]}</h1><p>{hero[1]}</p></div></section>'''
    full_title = 'All About The Music Hub' if fname == 'index.html' else f'{title} | All About The Music Hub'
    return f'''<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{full_title}</title>
<meta name="claude:search" content="{html.escape(desc)}">
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800&family=Nunito+Sans:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
</head><body>
<header class="top"><div class="wrap">
<a href="index.html" aria-label="All About The Music Hub, home"><img src="logo.png" alt="All About The Music Hub: Learn. Play. Perform." width="124" height="62"></a>
<button id="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="main" id="nav" aria-label="Main">{nav}<a class="donate" href="{DONATE}">Donate</a></nav>
</div></header>
<main>{hero_html}{body}</main>
<footer><div class="wrap"><div class="cols">
<div><h3>All About The Music Hub</h3><p>A non-profit community music initiative in Birmingham. Learn. Play. Perform.</p><a class="btn" href="{DONATE}">Donate</a></div>
<div><h3>Explore</h3><ul>{links}</ul></div>
<div><h3>Contact</h3><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="tel:{PHONE_T}">{PHONE}</a></li></ul></div>
<div><h3>Follow us</h3><ul>{soc}</ul></div>
</div><p class="legal">All About The Music Hub CIC · Company no. 16560445 · <a href="privacy.html">Privacy policy</a> · <a href="legal-notice.html">Legal notice</a></p></div></footer>
<script src="site.js"></script>{HOT}
</body></html>'''


def write(fname, *a, **k):
    (OUT / fname).write_text(page(fname, *a, **k), encoding='utf-8')


# ---------------- Home ----------------
pillars = [
    ('Learn', 'One-to-one and group lessons, inclusive workshops and mentoring for all ages and abilities.'),
    ('Play', 'Music clubs, ensembles, jam sessions and family-friendly music-making where everyone can explore sound.'),
    ('Perform', 'Concerts, showcases and community events that build real stage confidence.'),
]
diff = ['Accessible music education for all ages', 'Community-led and collaborative',
        'Real performance opportunities', 'Diverse, inclusive and welcoming to all skill levels']
home = f'''<section class="deep hero"><style>
.hero{{padding:0;overflow:hidden}}.hero .wrap{{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:24px;align-items:center;min-height:540px}}
.hero h1{{color:#fff}}.hero .lead{{color:#ddd6d6}}.hero .cta{{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}}
.hero svg{{width:100%;height:auto;max-height:520px}}.tag{{display:flex;gap:18px;font:800 20px Montserrat,sans-serif;color:#ff8a8a;margin-bottom:18px}}
@media(max-width:820px){{.hero .wrap{{grid-template-columns:1fr;padding-top:48px}}.hero svg{{max-height:300px}}}}</style>
<div class="wrap"><div><div class="tag"><span>Learn.</span><span>Play.</span><span>Perform.</span></div>
<h1>Music for everyone in our community</h1>
<p class="lead">All About The Music Hub is a non-profit community music initiative in Birmingham, built to connect, inspire and empower through music.</p>
<div class="cta"><a class="btn" href="whats-on.html">See what's on</a><a class="btn ghost" href="contact.html">Get in touch</a></div></div>
{strings_svg()}</div></section>

<section><style>.pil .card h3{{color:var(--redk);font-size:28px}}.pil .card{{border-top:6px solid var(--red)}}</style>
<div class="wrap"><h2>Three ways to be part of it</h2><p class="lead">We believe everyone should have the chance to experience music, whether that's learning an instrument, performing or joining a musical community.</p>
<div class="grid pil">{''.join(f'<div class="card"><h3>{t}</h3><p>{d}</p><a href="services.html#{t.lower()}">More about {t.lower()}ing</a></div>' for t, d in pillars)}</div></div></section>

<section class="band"><style>.acts{{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr))}}.acts a{{display:block;text-decoration:none;color:inherit;background:var(--bg);border-radius:18px;padding:26px;border:1px solid var(--line)}}.acts a:hover{{border-color:var(--red)}}.acts .k{{color:var(--redk);font:800 14px Montserrat,sans-serif;margin-bottom:6px}}.acts h3{{margin-bottom:8px}}.acts p{{margin:0;color:var(--soft)}}</style>
<div class="wrap"><h2>Our activities</h2><p class="lead">From live podcasts to wellbeing sessions and heritage concerts, here's what we do.</p>
<div class="acts" style="margin-top:24px">
<a href="sound-exchange.html"><div class="k">Live podcast</div><h3>The Sound Exchange</h3><p>Conversations with artists about the stories behind their sound, recorded live.</p></a>
<a href="melody-and-mindfulness.html"><div class="k">Music and wellbeing</div><h3>Melody &amp; Mindfulness</h3><p>Live music, yoga, breathing and mindfulness in one relaxed session.</p></a>
<a href="concerts.html#tributes"><div class="k">Concerts</div><h3>Tribute concerts</h3><p>Our Lata Mangeshkar series and our collaboration with the CBSO Community Board.</p></a>
<a href="concerts.html#genres"><div class="k">Concerts</div><h3>Different genres</h3><p>Qawwali with the Warsi Brothers and an evening of Hindustani classical music.</p></a>
</div></div></section>

<section><style>.ap{{display:grid;gap:36px;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));align-items:center}}
.nums{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}}.nums div{{background:var(--bg);border-radius:16px;padding:20px 14px;text-align:center}}
.nums b{{display:block;font:800 clamp(28px,4vw,40px) Montserrat,sans-serif;color:var(--redk)}}.nums span{{font-size:14px;color:var(--soft)}}</style>
<div class="wrap ap"><div><h2>Thank you! 63 Christmas baskets delivered</h2>
<p>Together we filled 63 Christmas baskets for children at local nurseries, and this year we reached nurseries in Sandwell for the first time. Thank you to our artists, sponsors, hosts, nurseries, the Sangat, our volunteers and everyone who gave.</p>
<div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="community.html#baskets-video">Watch the video</a><a class="btn ghost" href="community.html#baskets">See the appeal</a></div></div>
<div class="nums"><div><b>63</b><span>baskets delivered</span></div><div><b>£1,200</b><span>target reached</span></div><div><b>2011</b><span>running since</span></div></div></div></section>

<section><style>.why{{display:grid;gap:36px;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr))}}
.why ul{{list-style:none;padding:0;margin:0;display:grid;gap:12px}}.why li{{display:flex;gap:14px;align-items:center;font-weight:700;font-size:18px;padding:16px 18px;border-radius:14px;background:var(--band)}}
.why li::before{{content:"";flex:none;width:14px;height:14px;border-radius:50%;background:var(--red)}}</style>
<div class="wrap why"><div><h2>Music should be joyful and inclusive</h2><p class="lead">Our team brings experience, passion and a shared commitment to making music accessible, engaging and inspiring.</p>
<p>We also work with schools, workplaces and community spaces, planning music events, running creative workshops and providing tutors, facilitators and performers.</p>
<a class="btn" href="services.html#organisations">Work with us</a></div>
<ul>{''.join(f'<li>{d}</li>' for d in diff)}</ul></div></section>
{signup()}'''
write('index.html', 'Home',
      'Home page of a community music hub website with a dark hero of sweeping strings and red dots, three cards for learning, playing and performing, a Christmas appeal panel and a mailing list signup. Similar to a charity or music school homepage.',
      home)

# ---------------- What's on ----------------
past = [
    ('10 Dec 2026', 'Bollywood Classics', 'OMNOM, Birmingham', 'Songs of Lata Ji and Asha Ji, raising money for our Christmas Baskets Appeal. <a href="concerts.html#lata">More about the Lata series</a>'),
    ('24 Oct 2026', 'An Evening of Indian Classical Music', 'OMNOM, Birmingham', 'A Hindustani vocal recital by Adrija Basu and Alick Sengupta with Harsh Tamhankar on tabla. <a href="concerts.html#classical">More</a>'),
    ('29 May 2026', 'Tribute concert: Lata Mangeshkar', 'Palmer Tomkinson Centre, Leicester', 'Our Lata Mangeshkar tribute travelled to Leicester: front zones sold out, with a surprise appearance from Shin of DCS. <a href="concerts.html#lata">More</a>'),
    ('30 Apr 2026', 'Melody & Mindfulness pilot', 'OMNOM, Birmingham', 'Bhajans and guided meditation with Pawanjit Kaur Ubhi, Jasjit Singh and Dr Monaa Khurana. <a href="melody-and-mindfulness.html#pilot">More</a>'),
    ('17 Apr 2026', 'An Evening of Qawwali with the Warsi Brothers', 'Town Hall, West Bromwich', 'Traditional qawwali from one of its most revered families. <a href="concerts.html#qawwali">More</a>'),
    ('13 Feb 2026', 'The Soul of Music: Rhythm and Beat', 'CBSO Centre, Birmingham', 'Indian classical masters on one stage, in collaboration with the CBSO Community Board. <a href="concerts.html#cbso">More</a>'),
    ('6 Dec 2025', 'Tribute concert: Lata Mangeshkar', 'Hexagon Theatre, Midlands Arts Centre, Birmingham', 'The first concert in our Lata Mangeshkar series. <a href="concerts.html#lata">More</a>'),
    ('8 Nov 2025', 'The Sound Exchange, episode 1', 'Sangat TV Studio, Birmingham', 'Live podcast recording with Ustad Sukhvinder Singh Pinky. <a href="sound-exchange.html">More</a>'),
]
whats = f'''<section><style>.ev{{display:grid;gap:0}}.ev article{{display:grid;grid-template-columns:150px minmax(0,1fr);gap:24px;padding:26px 0;border-bottom:1px solid var(--line)}}
.ev time{{font:800 20px Montserrat,sans-serif;color:var(--redk)}}.ev h3{{margin-bottom:4px}}.ev .where{{color:var(--soft);font-weight:700;margin-bottom:8px}}
@media(max-width:600px){{.ev article{{grid-template-columns:1fr;gap:6px}}}}
.feat{{display:grid;grid-template-columns:200px minmax(0,1fr);background:var(--deep);color:#f4f0f0;border-radius:24px;overflow:hidden}}
.feat .date{{background:#c8282e;color:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:28px;text-align:center;font-family:Montserrat,sans-serif}}
.feat .date b{{font-size:64px;line-height:1}}.feat .date span{{font-weight:800;font-size:20px}}
.feat .body{{padding:36px}}.feat h2{{color:#fff}}.feat p{{color:#ddd6d6}}.feat .kicker{{color:#ff8a8a;font-weight:800;font-family:Montserrat,sans-serif;margin-bottom:8px}}
.feat dl{{display:grid;grid-template-columns:auto minmax(0,1fr);gap:6px 18px;margin:20px 0}}.feat dt{{font-weight:700;color:#fff}}.feat dd{{margin:0;color:#ddd6d6}}
.tix{{display:flex;gap:10px;flex-wrap:wrap}}.tix span{{background:#3a3535;border-radius:12px;padding:10px 14px}}.tix b{{color:#fff}}
.feat .btn{{color:#fff}}
@media(max-width:700px){{.feat{{grid-template-columns:1fr}}.feat .date{{flex-direction:row;gap:14px;padding:18px}}.feat .date b{{font-size:44px}}.feat .body{{padding:24px}}}}
.next{{display:grid;gap:24px;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));align-items:center;background:var(--band);border-radius:22px;padding:36px;margin-top:40px}}</style>
<div class="wrap"><h2>Coming up</h2>
<article class="feat"><div class="date"><b>27</b><span>March 2027</span></div><div class="body">
<div class="kicker">Concert · OMNOM Birmingham</div><h2>Symphony of Colours</h2>
<p>Two concerts, one night: an evening of Hindustani classical music celebrating Holi, the festival of colours. For the first time, three musicians from the great Benaras tradition share a stage. Jason Kalidas plays a bansuri (bamboo flute) recital, then Silpi Paul gives a vocal recital, with Rajvir Singh Bhachu on tabla throughout.</p>
<dl><dt>When</dt><dd>Saturday 27 March 2027, 7.30 to 9.30pm (doors 7pm, 20-minute interval)</dd>
<dt>Where</dt><dd>OMNOM Birmingham, 2 Fleet St, Birmingham B3 1JH</dd>
<dt>Artists</dt><dd>Silpi Paul (vocal), Jason Kalidas (bansuri), Rajvir Singh Bhachu (tabla)</dd></dl>
<div class="tix"><span><b>Zone A, VIP</b> £22.50 · priority entry and reserved front-row seating</span><span><b>Zone B, general admission</b> £13.50 · full programme</span></div>
<p style="margin-top:18px">Book securely online through Zeffy: 100% of your ticket goes to All About The Music Hub. Seats are limited, so book early.</p>
<a class="btn" href="#book-tickets">Book tickets</a></div></article>
<div id="book-tickets" class="zf"><style>.zf{{margin-top:28px;scroll-margin-top:100px;background:var(--band);border-radius:22px;padding:28px}}.zf h3{{margin-bottom:14px}}</style>
<h3>Book tickets for Symphony of Colours</h3>
<div data-zeffy-embed data-form-url="/embed/ticketing/annual-gala-10195"></div>
<div data-zeffy-embed-fallback style="display:none;"><div style="position:relative;overflow:hidden;height:450px;width:100%;padding-top:450px;"><iframe title="Ticket form powered by Zeffy" style="position:absolute;border:0;top:0;left:0;bottom:0;right:0;width:100%;height:100%" data-zeffy-embed-src="https://www.zeffy.com/embed/ticketing/annual-gala-10195" allowpaymentrequest allowtransparency="true"></iframe></div></div>
<script src="https://www.zeffy.com/embed/v2/zeffy-embed.js" onerror="document.querySelectorAll('[data-zeffy-embed-fallback]').forEach(function(el){{el.style.display='block';el.querySelectorAll('iframe[data-zeffy-embed-src]').forEach(function(f){{f.src=f.getAttribute('data-zeffy-embed-src');}});}});"></script>
<p class="note" style="margin-top:12px">Form not loading? <a href="https://www.zeffy.com/embed/ticketing/annual-gala-10195">Open the booking page</a>.</p></div>
<article class="card" style="margin-top:28px;display:grid;gap:8px 24px;grid-template-columns:150px minmax(0,1fr);align-items:start"><time style="font:800 20px Montserrat,sans-serif;color:var(--redk)">Sun 25 Apr 2027</time>
<div><h3 style="margin-bottom:4px">Melody &amp; Mindfulness: bansuri and mindfulness with Jason Kalidas</h3><p style="color:var(--soft);font-weight:700;margin-bottom:8px">Wellbeing space, OMNOM Birmingham · time and low-cost tickets to be confirmed</p>
<p>Live flute music followed by a guided mindfulness session. Join in, or simply come to listen.</p><a href="melody-and-mindfulness.html">About Melody &amp; Mindfulness</a></div></article>
<div class="next"><div><h3>More dates for 2027 on the way</h3><p>Mailing list subscribers and our WhatsApp channel hear about concerts first.</p></div>
<div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="#signup">Get event news</a><a class="btn ghost" href="{SOCIAL[2][1]}">WhatsApp channel</a></div></div>
<h2 style="margin-top:64px">Recent events</h2><div class="ev">{''.join(f'<article><time>{d}</time><div><h3>{t}</h3><div class="where">{w}</div><p>{x}</p></div></article>' for d, t, w, x in past)}</div>
<p style="margin-top:32px">Would you like us to perform at your event or run a music session for your group? <a href="contact.html">Get in touch</a>.</p></div></section>
{signup('Hear about the next concert first')}'''
write('whats-on.html', "What's on", "Events page for a community music hub listing upcoming concert news and recent events in Birmingham and Leicester as a dated list, with a mailing list signup. Similar to a venue's what's on or events listing.",
      whats, hero=("What's on", 'Concerts, showcases and community music nights across Birmingham and beyond.'))

# ---------------- Services ----------------
svc = [
    ('learn', 'Learn', ['One-to-one and group music lessons', 'Inclusive workshops for all levels', 'Introductory sessions for schools and community groups', 'Pathways into creative careers through mentoring and guidance']),
    ('play', 'Play', ['Music clubs, ensembles and jam sessions', 'Family-friendly creative music-making', 'Inclusive spaces to explore sound and collaborate', 'Peer-to-peer music learning and sharing']),
    ('perform', 'Perform', ['Live concerts and showcases', 'Performances in community spaces and at public events', 'Building stage confidence and experience', 'Sharing music with audiences']),
    ('organisations', 'For organisations', ['Planning and delivering music-based events', 'Coordinating performances or showcases', 'Creative workshops for audiences or staff', 'Providing tutors, facilitators and performers']),
]
services = f'''<section><style>.sv{{display:grid;gap:24px;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))}}
.sv .card{{scroll-margin-top:100px}}.sv h2{{font-size:30px;color:var(--redk)}}.sv .who{{font-weight:700;color:var(--soft)}}</style>
<div class="wrap"><div class="sv">{''.join(f'<div class="card" id="{i}"><h2>{t}</h2>' + ('<p class="who">For schools, workplaces and community spaces</p>' if i == 'organisations' else '<p class="who">For all ages and abilities</p>') + '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></div>' for i, t, items in svc)}</div>
<div class="card" style="margin-top:40px;display:flex;flex-wrap:wrap;gap:20px;align-items:center;justify-content:space-between;background:var(--band);border:0">
<div><h2 style="margin:0">Ask us about lessons, sessions or bookings</h2><p style="margin:.4em 0 0">Tell us what you're looking for and we'll get back to you.</p></div><a class="btn" href="contact.html">Make an enquiry</a></div></div></section>'''
write('services.html', 'Services', 'Services page for a community music hub with four cards: learn, play, perform and services for organisations, each a short list, plus an enquiry button. Similar to a music school or arts charity services page.',
      services, hero=('Learn. Play. Perform.', 'Lessons, groups and performance opportunities for all ages and abilities, plus music for schools and organisations.'))

# ---------------- Community ----------------
community = f'''<section id="baskets"><style>.cm{{display:grid;gap:36px;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr))}}
.steps{{display:grid;gap:10px;margin:18px 0 24px}}.steps div{{display:grid;grid-template-columns:120px minmax(0,1fr);gap:14px;padding:14px 16px;background:var(--band);border-radius:12px}}
.steps b{{color:var(--redk)}}.thanks{{list-style:none;padding:0;margin:0 0 1em;display:grid;gap:10px}}.thanks li{{position:relative;padding:12px 14px 12px 36px;background:var(--band);border-radius:12px}}.thanks li::before{{content:"";position:absolute;left:14px;top:20px;width:10px;height:10px;border-radius:50%;background:var(--red)}}
.bar{{height:14px;border-radius:99px;background:var(--band);overflow:hidden;margin:6px 0 4px}}.bar i{{display:block;height:100%;width:100%;background:var(--red)}}</style>
<div class="wrap cm"><div><h2>Christmas Baskets Appeal 2026</h2>
<p>Every year since 2011 we've filled Christmas food baskets for children at local nurseries whose families are having a hard time. The nurseries decide who receives them, and we deliver them free of charge.</p>
<h3 style="font-size:26px;margin-top:1em">Thank you!</h3>
<p><b>Together we filled 63 Christmas baskets</b> for children at local nurseries, and this year we reached nurseries in Sandwell for the first time. This would not have been possible without so many generous people:</p>
<ul class="thanks">
<li><b>Our wonderful artists,</b> who performed at our Bollywood Classics concert celebrating the legendary sisters Lata Ji and Asha Ji</li>
<li><b>Smethwick Asian Funerals,</b> who raised funds at their annual remembrance event for families who have lost loved ones</li>
<li><b>Friends of Hamstead Pavilion,</b> for hosting our packing day</li>
<li><b>The nurseries and their staff,</b> for welcoming us and working with us to reach the children</li>
<li><b>The Sangat and our whole community,</b> for every donation, big or small</li>
<li><b>Our volunteers,</b> who packed, drove, delivered and shared the appeal</li></ul>
<p>Christmas Baskets has been running since 2011, and this year we were proud to support and continue this sewa with All About The Music Hub.</p>
<p><b>From all of us, thank you and Merry Christmas!</b></p></div>
<div><h3>How this year's appeal ran</h3><div class="steps">
<div><b>4 Dec</b><span>Deadline for nurseries to tell us about children in need</span></div>
<div><b>10 Dec</b><span>Bollywood Classics fundraising night at OMNOM, Birmingham</span></div>
<div><b>Packing day</b><span>Baskets packed at Hamstead Pavilion, hosted by Friends of Hamstead Pavilion</span></div>
<div><b>w/c 14 Dec</b><span>All 63 baskets delivered to nurseries in Birmingham and, for the first time, Sandwell</span></div></div>
<p>Know a nursery that could use support next year? Ask them to <a href="contact.html">get in touch</a>.</p></div></div>
<div class="wrap" id="baskets-video" style="margin-top:48px;scroll-margin-top:100px"><style>.vid{{display:grid;gap:32px;grid-template-columns:minmax(0,1fr) minmax(0,340px);align-items:center}}
.vid blockquote{{margin:0 auto!important;max-width:340px!important;min-width:280px!important}}@media(max-width:760px){{.vid{{grid-template-columns:1fr}}}}</style>
<div class="vid"><div><h2>Watch: the baskets on their way</h2>
<p>See this year's appeal come together, from packing to delivery. Thank you to everyone who made it happen.</p>
<a class="btn ghost" href="https://www.tiktok.com/@allaboutthemusichub/video/7719843943189400854">Watch on TikTok</a></div>
<blockquote class="tiktok-embed" cite="https://www.tiktok.com/@allaboutthemusichub/video/7719843943189400854" data-video-id="7719843943189400854"><section><a href="https://www.tiktok.com/@allaboutthemusichub/video/7719843943189400854">Christmas Baskets Appeal 2026 on TikTok</a></section></blockquote></div></div>
<script async src="https://www.tiktok.com/embed.js"></script></section>

<section class="band"><div class="wrap grid">
<div class="card"><h3>Melody &amp; Mindfulness</h3><p>Live music, yoga, breathing and mindfulness in one relaxed session, now running regularly in Birmingham and expanding into Sandwell.</p><a href="melody-and-mindfulness.html">Find out more</a></div>
<div class="card"><h3>Volunteer with us</h3><p>Help at concerts, workshops and community projects like the Christmas Baskets Appeal.</p><a href="#volunteer">Sign up to volunteer</a></div>
<div class="card"><h3>Support the Hub</h3><p>We're a community interest company. Donations help us keep music accessible to everyone.</p><a href="{DONATE}">Make a donation</a></div>
</div></section>

<section id="volunteer"><style>.vo{{display:grid;gap:36px;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr));align-items:start}}#volunteer{{scroll-margin-top:90px}}</style>
<div class="wrap vo"><div><h2>Volunteer for community projects</h2>
<p class="lead">From setting up concerts to packing Christmas baskets, volunteers make our projects happen.</p>
<p>Tell us how you'd like to help and when you're free. We'll email you to confirm, then get in touch when something comes up that suits you.</p></div>
<form class="signup card" data-ml="206421332659799438" data-done="Thank you for offering to help! Please click the link in the email we've just sent to confirm, and we'll be in touch." novalidate><div class="fields">
<div><label for="v-name">First name</label><input id="v-name" name="fields[name]" autocomplete="given-name" required></div>
<div><label for="v-last">Last name</label><input id="v-last" name="fields[last_name]" autocomplete="family-name"></div>
<div><label for="v-email">Email</label><input id="v-email" name="fields[email]" type="email" autocomplete="email" required></div>
<div><label for="v-phone">Phone (optional)</label><input id="v-phone" name="fields[phone]" type="tel" autocomplete="tel"></div>
<div class="full"><label for="v-help">How I can help</label><textarea id="v-help" name="fields[how_i_can_help]" placeholder="For example: events, setting up, social media, driving, fundraising"></textarea></div>
<div class="full"><label for="v-avail">Availability</label><input id="v-avail" name="fields[availability]" placeholder="For example: weekday evenings, Saturdays"></div>
<input type="hidden" name="ml-submit" value="1"><input type="hidden" name="anticsrf" value="true">
<div class="full"><button class="btn" type="submit">Sign up to volunteer</button></div></div>
<p class="msg" role="status"></p></form></div></section>
{signup('Stay connected', 'Get news about community projects and events.')}'''
write('community.html', 'Community', "Community page for a music hub covering a Christmas food basket appeal with key dates, a mindfulness music series, volunteering and donations, plus a signup. Similar to a charity's community projects page.",
      community, hero=('Music that gives back', 'Community projects, fundraising and ways to get involved.'))

# ---------------- About ----------------
team = [('pawanjit-k-ubhi.jpg', 'Mrs Pawanjit K Ubhi'), ('harvi-malhi.jpg', 'Mr Harvi Malhi'), ('santha-s-ubhi.jpg', 'Mr Santha S Ubhi')]
about = f'''<section><style>.ab{{display:grid;gap:40px;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr))}}
.team{{display:grid;gap:24px;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr))}}
.team figure{{margin:0;border-radius:18px;overflow:hidden;background:var(--band)}}.team img{{width:100%;aspect-ratio:1;object-fit:cover;display:block}}
.team figcaption{{padding:18px 20px;font:700 19px Montserrat,sans-serif}}
.quote{{margin:64px 0 0;padding:40px;border-radius:22px;background:var(--deep);color:#fff;font:700 clamp(22px,3vw,30px)/1.3 Montserrat,sans-serif}}.quote::before{{content:"“";display:block;color:var(--red);font-size:64px;line-height:.6;margin-bottom:12px}}</style>
<div class="wrap ab"><div><h2>Who we are</h2>
<p class="lead">All About The Music Hub CIC is a non-profit community music initiative based in Birmingham.</p>
<p>We believe every person should have the chance to experience music, whether by learning an instrument, performing or joining a musical community. The Hub brings together music opportunities, support networks and a creative space for growth.</p>
</div>
<div><h2>What makes us different</h2><ul class="card" style="padding-left:2em">{''.join(f'<li>{d}</li>' for d in diff)}</ul></div></div>
<div class="wrap"><blockquote class="quote">We believe music should be a joyful, inclusive experience for everyone: not just a privilege, but a shared right.</blockquote></div>
<div class="wrap" style="margin-top:56px"><h2>Meet the team</h2><p class="lead">Our team brings together experience, passion and a shared commitment to making music accessible, engaging and inspiring for all.</p>
<div class="team" style="margin-top:24px">{''.join(f'<figure><img src="img/team/{img}" alt="{n}" width="420" height="420" loading="lazy"><figcaption>{n}</figcaption></figure>' for img, n in team)}</div></div></section>
{signup()}'''
write('about.html', 'About', "About page for a community music hub with its story and values, what makes it different a quote, and team member photos, plus a signup. Similar to a charity or community interest company about page.",
      about, hero=('About the Hub', 'Built to connect, inspire and empower through music.'))

# ---------------- Concerts ----------------
lata = [
    ('6 Dec 2025', 'Tribute concert: Lata Mangeshkar', 'Hexagon Theatre, Midlands Arts Centre (MAC), Birmingham', 'Our first tribute to the Nightingale of India: her best-loved songs, from golden-era classics to romantic ballads, performed live with film visuals.', 'Priti Kaur (vocals), Sachine Sidhu (keyboards), Juggy Rehil (percussion), Pal Phull (guitar), hosted by Jagruti Duggal'),
    ('29 May 2026', 'Tribute concert: Lata Mangeshkar (Leicester)', 'Palmer Tomkinson Centre, Cedars Academy, Leicester', 'The tribute travelled to Leicester, where the front two seating zones sold out, and world-famous bhangra artist Shin of DCS joined the band on stage as a surprise guest.', 'Priti Kaur (vocals), Sagar Jilka (keyboards), Juggy Rehil (percussion), Pal Phull (guitar), with special guest Shin (DCS), hosted by director Santha S Ubhi'),
    ('10 Dec 2026', 'Bollywood Classics', 'OMNOM, Birmingham', 'Back in Birmingham, celebrating the legendary sisters Lata Mangeshkar and Asha Bhosle, and raising money for our Christmas Baskets Appeal.', 'Priti Kaur (vocals), Juggy Rehil (percussion)'),
]
cbso_artists = [('Ustad Sukhvinder Singh Pinky', 'Tabla'), ('Jasdeep Singh Degun', 'Sitar'), ('Kaviraj Singh', 'Santoor'), ('Rekesh Chauhan BEM', 'Piano'),
                ('Maiher Singh Virk', 'Tabla'), ('Pawanjit Kaur Ubhi', 'Vocals'), ('Satwinder Pal Singh', 'Sarangi'), ('Ravi Serah', 'Host')]
concerts = f'''<section><style>.stats{{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));margin-top:28px}}.stats div{{background:var(--band);border-radius:16px;padding:22px}}
.stats b{{display:block;font:800 clamp(30px,4vw,44px) Montserrat,sans-serif;color:var(--redk);line-height:1.1}}.stats span{{color:var(--soft);font-weight:700}}
.cx{{display:grid;gap:40px;grid-template-columns:minmax(0,340px) minmax(0,1fr);align-items:start}}.cx img{{width:100%;height:auto;border-radius:16px;display:block}}
.cx .kicker{{color:var(--redk);font:800 16px Montserrat,sans-serif;margin-bottom:6px}}.who{{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 0;padding:0;list-style:none}}.who li{{background:var(--band);border-radius:999px;padding:8px 14px;font-size:15px}}.who b{{font-weight:700}}
.band .who li{{background:var(--bg)}}section[id]{{scroll-margin-top:80px}}
.cgal{{display:grid;gap:14px;margin-top:14px}}.cgal figure{{margin:0}}.cgal img{{width:100%;height:100%;object-fit:cover;border-radius:14px;display:block}}.cgal.wide{{grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr))}}.cgal.wide img{{aspect-ratio:4/3}}.cgal.three{{grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr))}}.cgal.three img{{aspect-ratio:3/2}}.cgal.mas{{display:block;columns:3 260px;column-gap:14px}}.cgal.mas figure{{break-inside:avoid;margin:0 0 14px}}.cgal.mas img{{height:auto}}.cgal.nat{{align-items:start}}.cgal.nat img{{aspect-ratio:auto;height:auto}}.cgal.tall{{grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr))}}.cgal.tall img{{aspect-ratio:3/4}}
.tl{{display:grid;gap:0;margin-top:8px}}.tl article{{display:grid;grid-template-columns:130px minmax(0,1fr);gap:20px;padding:20px 0;border-bottom:1px solid var(--line)}}.tl time{{font:800 18px Montserrat,sans-serif;color:var(--redk)}}.tl h3{{margin-bottom:2px}}.tl .where{{color:var(--soft);font-weight:700;margin-bottom:6px}}.tl .cast{{font-size:15px;color:var(--soft);margin:6px 0 0}}
@media(max-width:760px){{.cx{{grid-template-columns:1fr}}.cx img{{max-width:340px}}.tl article{{grid-template-columns:1fr;gap:4px}}}}</style>
<div class="wrap"><h2>Keeping our musical heritage alive</h2>
<p class="lead">Our concerts recognise and preserve the music that shaped generations: film songs, Hindustani classical, qawwali and devotional traditions, performed live by established masters and rising artists.</p>
<p>Every concert is a chance for audiences to hear these traditions up close, for musicians to share what their teachers passed to them, and for our community to come together.</p>
<div class="stats"><div><b>6</b><span>concerts since December 2025</span></div><div><b>3</b><span>towns and cities: Birmingham, Leicester and West Bromwich</span></div><div><b>20+</b><span>artists on our stages</span></div><div><b>1</b><span>live podcast series launched</span></div></div></div></section>

<section class="deep grouphead" id="tributes"><div class="wrap"><div style="color:#ff8a8a;font:800 16px Montserrat,sans-serif;margin-bottom:6px">Concerts</div><h2 style="color:#fff">Tribute concerts</h2><p style="color:#ddd6d6;max-width:68ch">Honouring the voices and masters who shaped Indian music, from our Lata Mangeshkar series to a collaboration with the CBSO Community Board.</p></div></section>
<section class="band" id="lata"><div class="wrap cx"><img src="img/concerts/bollywood-classics-2026.jpg" alt="Poster for Bollywood Classics, 10 December 2026 at OMNOM Birmingham" width="560" height="560" loading="lazy">
<div><div class="kicker">Concert series</div><h2>Remembering Lata Mangeshkar</h2>
<p>Lata Mangeshkar, the Nightingale of India, recorded thousands of songs across more than seven decades and gave voice to generations of Indian cinema. Our tribute series celebrates her songs, and those of her sister Asha Bhosle, with live musicians, film visuals and a lot of nostalgia.</p>
<div class="tl">{''.join(f'<article><time>{d}</time><div><h3>{t}</h3><div class="where">{w}</div><p style="margin:0">{x}</p><p class="cast">{c}</p></div></article>' for d, t, w, x, c in lata)}</div></div></div>
<div class="wrap"><h3 style="margin-top:48px">Leicester, 29 May 2026, in pictures</h3><p style="color:var(--soft);margin:4px 0 0">A full house, a surprise appearance from Shin of DCS, and an audience on its feet.</p>
<div class="cgal three"><figure><img src="img/concerts/leicester-2026/stage-wide.jpg" alt="The band and singer on stage in front of a full hall, with film visuals on the screen" width="1400" height="933" loading="lazy"></figure><figure><img src="img/concerts/leicester-2026/shin-duet-1.jpg" alt="Surprise guest Shin of DCS singing a duet on stage" width="1400" height="933" loading="lazy"></figure><figure><img src="img/concerts/leicester-2026/shin-duet-2.jpg" alt="Shin of DCS and the lead vocalist performing together, with guitar and keyboards behind" width="1400" height="933" loading="lazy"></figure><figure><img src="img/concerts/leicester-2026/stage.jpg" alt="Live band with tabla, percussion, guitar and keyboards accompanying the singer" width="1400" height="933" loading="lazy"></figure><figure><img src="img/concerts/leicester-2026/dancing.jpg" alt="Audience members dancing in front of the stage" width="1400" height="933" loading="lazy"></figure><figure><img src="img/concerts/leicester-2026/standing-ovation.jpg" alt="Audience members on their feet, clapping along" width="1400" height="933" loading="lazy"></figure><figure><img src="img/concerts/leicester-2026/audience-smiles.jpg" alt="Smiling faces in the audience" width="1400" height="933" loading="lazy"></figure><figure><img src="img/concerts/leicester-2026/audience-front.jpg" alt="Guests in the front rows enjoying the music" width="1400" height="933" loading="lazy"></figure><figure><img src="img/concerts/leicester-2026/audience-rows.jpg" alt="A packed, attentive audience" width="1400" height="933" loading="lazy"></figure><figure><img src="img/concerts/leicester-2026/audience-listening.jpg" alt="Audience members listening closely" width="1400" height="933" loading="lazy"></figure><figure><img src="img/concerts/leicester-2026/stage-2.jpg" alt="The full band performing under the stage lights" width="1400" height="933" loading="lazy"></figure><figure><img src="img/concerts/leicester-2026/guests.jpg" alt="The Mayor of Leicester with performers, guests and the Music Hub team after the concert" width="1400" height="887" loading="lazy"></figure><figure><img src="img/concerts/leicester-2026/mayor-speech.jpg" alt="The Mayor of Leicester addressing the audience" width="1400" height="878" loading="lazy"></figure><figure><img src="img/concerts/leicester-2026/mayor-welcome.jpg" alt="The Mayor of Leicester greeting guests, including Miss Coventry" width="1400" height="933" loading="lazy"></figure><figure><img src="img/concerts/leicester-2026/compere.jpg" alt="Director Santha S Ubhi hosting the evening" width="1400" height="933" loading="lazy"></figure><figure><img src="img/concerts/leicester-2026/guitar.jpg" alt="Pal Phull on acoustic guitar" width="1400" height="933" loading="lazy"></figure><figure><img src="img/concerts/leicester-2026/full-house.jpg" alt="A full house in the raked seating" width="1400" height="933" loading="lazy"></figure><figure><img src="img/concerts/leicester-2026/group-mayor.jpg" alt="The Mayor of Leicester and Miss Coventry with performers, guests and the Music Hub team" width="1400" height="933" loading="lazy"></figure></div></div></section>

<section id="cbso"><div class="wrap cx"><img src="img/concerts/soul-of-music-2026.jpg" alt="Poster for The Soul of Music: Rhythm and Beat, Friday 13 February 2026" width="560" height="779" loading="lazy">
<div><div class="kicker">In collaboration with the CBSO Community Board</div><h2>The Soul of Music: Rhythm and Beat</h2>
<p class="where" style="color:var(--soft);font-weight:700">Friday 13 February 2026 · CBSO Centre, Berkley Street, Birmingham</p>
<p>A tribute to the legends of Indian classical music, bringing a star ensemble of master musicians together on one stage for the first time. The evening moved from meditative alap to electrifying rhythm, through a sitar and santoor duet, vocals, a jori solo and a tabla solo, ending in a final tihai.</p>
<p>It was built around the guru–shishya parampara, the bond between teacher and student that carries this music from one generation to the next. Presented with the CBSO Community Board, it brought a rare cultural experience to the wider community.</p>
<ul class="who">{''.join(f'<li><b>{n}</b> · {r}</li>' for n, r in cbso_artists)}</ul></div></div>
<div class="wrap"><h3 style="margin-top:48px">CBSO Centre, 13 February 2026, in pictures</h3><p style="color:var(--soft);margin:4px 0 0">Master musicians on stage, and a community coming together afterwards.</p>
<div class="cgal mas"><figure><img src="img/concerts/cbso-2026/stage-trio.jpg" alt="Music Hub director Pawanjit Kaur Ubhi on vocals, with Satwinder Pal Singh on sarangi and Ustad Sukhvinder Singh Pinky on tabla" width="884" height="1100" loading="lazy"></figure><figure><img src="img/concerts/cbso-2026/ensemble.jpg" alt="The ensemble on stage" width="733" height="1100" loading="lazy"></figure><figure><img src="img/concerts/cbso-2026/tabla.jpg" alt="Maiher Singh Virk on tabla" width="689" height="1100" loading="lazy"></figure><figure><img src="img/concerts/cbso-2026/santoor.jpg" alt="Kaviraj Singh on santoor, with tabla in the foreground" width="811" height="1100" loading="lazy"></figure><figure><img src="img/concerts/cbso-2026/strings.jpg" alt="Jasdeep Singh Degun on sitar" width="733" height="1100" loading="lazy"></figure><figure><img src="img/concerts/cbso-2026/strings-close.jpg" alt="Jasdeep Singh Degun at the sitar, in close-up" width="1100" height="620" loading="lazy"></figure><figure><img src="img/concerts/cbso-2026/welcome-address.jpg" alt="Host Ravi Serah welcoming the audience from the podium" width="1100" height="622" loading="lazy"></figure><figure><img src="img/concerts/cbso-2026/award.jpg" alt="Tom Spurgin, former Creative Director – Learning &amp; Engagement at the CBSO, receiving a Building Bridges Kindness Award from Rajesh Mehta" width="1100" height="622" loading="lazy"></figure><figure><img src="img/concerts/cbso-2026/artists-group.jpg" alt="Artists and guests after the concert" width="1100" height="760" loading="lazy"></figure><figure><img src="img/concerts/cbso-2026/moving-moment.jpg" alt="Ustad Sukhvinder Singh Pinky after the performance" width="1100" height="621" loading="lazy"></figure><figure><img src="img/concerts/cbso-2026/laughter.jpg" alt="Laughter and greetings after the concert" width="1100" height="620" loading="lazy"></figure><figure><img src="img/concerts/cbso-2026/conversation-1.jpg" alt="CBSO Chief Executive Emma Stenning in conversation with West Midlands Police and Crime Commissioner Simon Foster" width="724" height="1100" loading="lazy"></figure><figure><img src="img/concerts/cbso-2026/conversation-2.jpg" alt="Ian Ward, former Leader of Birmingham City Council, at the reception" width="733" height="1100" loading="lazy"></figure><figure><img src="img/concerts/cbso-2026/conversation-3.jpg" alt="Councillor Tirath Singh in conversation with Tom Spurgin of the CBSO" width="701" height="1100" loading="lazy"></figure><figure><img src="img/concerts/cbso-2026/conversation-4.jpg" alt="Guests talking over drinks after the concert" width="1100" height="615" loading="lazy"></figure><figure><img src="img/concerts/cbso-2026/guest.jpg" alt="Pianist Rekesh Chauhan BEM at the CBSO Centre" width="738" height="1100" loading="lazy"></figure></div></div></section>

<section class="deep grouphead" id="genres"><div class="wrap"><div style="color:#ff8a8a;font:800 16px Montserrat,sans-serif;margin-bottom:6px">Concerts</div><h2 style="color:#fff">Different genres</h2><p style="color:#ddd6d6;max-width:68ch">Bringing traditions from across South Asia to local stages, from Sufi qawwali to Hindustani classical.</p></div></section>
<section class="band" id="qawwali"><div class="wrap cx"><img src="img/concerts/qawwali-2026.jpg" alt="Poster for An Evening of Qawwali with the Warsi Brothers, Friday 17 April 2026" width="400" height="560" loading="lazy">
<div><div class="kicker">Sufi devotional music</div><h2>An Evening of Qawwali with the Warsi Brothers</h2>
<p class="where" style="color:var(--soft);font-weight:700">Friday 17 April 2026 · Town Hall, West Bromwich</p>
<p>The Warsi Brothers, Nazeer Ahmed Khan Warsi and Naseer Ahmed Khan Warsi of Hyderabad, carry a qawwali lineage of more than seven centuries that traces back to the poet-saint Hazrat Amir Khusrau. Trained by their grandfather, Padma Shri Aziz Ahmed Khan Warsi, they were honoured at the Aga Khan Music Awards in 2025.</p>
<p>Their concert presented qawwali in its classical form, with soaring vocals, harmonium, tabla, dholak and chorus, as a seated listening evening open to everyone, whatever their faith or familiarity with the music.</p></div></div>
<div class="wrap"><h3 style="margin-top:48px">West Bromwich, 17 April 2026, in pictures</h3><p style="color:var(--soft);margin:4px 0 0">The Warsi Brothers and their ensemble with guests, community leaders and the Music Hub team at West Bromwich Town Hall.</p>
<div class="cgal wide nat"><figure><img src="img/concerts/qawwali-2026/warsi-ensemble.jpg" alt="The Warsi Brothers and their ensemble with guests and the Music Hub team" width="1100" height="778" loading="lazy"></figure><figure><img src="img/concerts/qawwali-2026/reception-group.jpg" alt="Guests and community leaders gathered at the reception" width="1100" height="690" loading="lazy"></figure></div>
<div class="cgal tall nat"><figure><img src="img/concerts/qawwali-2026/conversation.jpg" alt="Guests in conversation at the reception before the concert" width="725" height="1100" loading="lazy"></figure><figure><img src="img/concerts/qawwali-2026/guests.jpg" alt="Guests and supporters at the pre-concert reception" width="698" height="1100" loading="lazy"></figure><figure><img src="img/concerts/qawwali-2026/welcome.jpg" alt="Guests sharing a conversation at the reception" width="762" height="1100" loading="lazy"></figure><figure><img src="img/concerts/qawwali-2026/dignitaries.jpg" alt="Community leaders and guests at West Bromwich Town Hall" width="919" height="1100" loading="lazy"></figure></div></div></section>

<section id="classical"><div class="wrap cx"><img src="img/concerts/indian-classical-2026.jpg" alt="Poster for An Evening of Indian Classical Music, Saturday 24 October 2026 at OMNOM Birmingham" width="400" height="560" loading="lazy">
<div><div class="kicker">Hindustani classical</div><h2>An Evening of Indian Classical Music</h2>
<p class="where" style="color:var(--soft);font-weight:700">Saturday 24 October 2026 · OMNOM Birmingham</p>
<p>We welcomed three acclaimed artists from India, presented by Yogams on their autumn 2026 tour, for an intimate evening of the Jaipur-Gwalior vocal tradition in duet and solo, with tabla.</p>
<ul class="who"><li><b>Adrija Basu</b> · Vocals</li><li><b>Alick Sengupta</b> · Vocals</li><li><b>Harsh Tamhankar</b> · Tabla</li></ul>
<p style="margin-top:16px">Adrija trained first with her grandfather, Sangeet Acharya Ramkrishna Basu of the Indore gharana, and has won awards including the Yuva Ratna Puraskar. Alick studied under Padmashri Pandit Ulhas Kashalkar at ITC Sangeet Research Academy and tours Europe every year. Harsh, from Pune, trained under Taalyogi Pt. Suresh Talwalkar.</p></div></div>
<div class="wrap"><h3 style="margin-top:48px">The evening in pictures</h3>
<div class="cgal wide"><figure><img src="img/concerts/classical-2026/performance.jpg" alt="Vocalists, tabla and harmonium performing on stage at OMNOM Birmingham, candles along the front" width="1100" height="825" loading="lazy"></figure><figure><img src="img/concerts/classical-2026/group.jpg" alt="Artists, audience members and guests together after the concert" width="1100" height="825" loading="lazy"></figure></div>
<div class="cgal tall"><figure><img src="img/concerts/classical-2026/thanks-1.jpg" alt="An artist being thanked with a gift after the concert" width="825" height="1100" loading="lazy"></figure><figure><img src="img/concerts/classical-2026/thanks-2.jpg" alt="The tabla player receiving a thank-you gift" width="825" height="1100" loading="lazy"></figure><figure><img src="img/concerts/classical-2026/thanks-3.jpg" alt="A vocalist receiving a thank-you gift on stage" width="825" height="1100" loading="lazy"></figure><figure><img src="img/concerts/classical-2026/thanks-4.jpg" alt="A vocalist receiving a thank-you gift in front of the stage" width="825" height="1100" loading="lazy"></figure></div></div></section>

<section><div class="wrap"><div class="card" style="display:flex;flex-wrap:wrap;gap:20px;align-items:center;justify-content:space-between;background:var(--band);border:0"><div><h2 style="margin:0">The Sound Exchange</h2><p style="margin:.4em 0 0">Our live podcast series, celebrating artists and the stories behind their sound.</p></div><a class="btn" href="sound-exchange.html">Visit The Sound Exchange</a></div></div></section>
{signup('Hear about our next concert', 'Be first to know about new concerts, podcast recordings and tickets.')}'''
write('concerts.html', 'Concerts', 'Concerts page for a community music hub celebrating musical heritage: a Lata Mangeshkar tribute series, a collaboration with the CBSO Community Board, Indian classical and qawwali concerts, and a live podcast series, with posters, dates, venues and artists. Similar to an arts organisation past events page.',
      concerts, hero=('Concerts', 'Celebrating and preserving our musical heritage, live on stage.'))

# ---------------- The Sound Exchange ----------------
sxp = f'''<section id="episodes"><style>.sx{{display:grid;gap:36px;grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:center}}.sx .ep{{background:var(--deep);color:#f4f0f0;border-radius:20px;padding:28px}}.sx .ep b{{color:#ff8a8a;font-family:Montserrat,sans-serif}}.sx .ep h3{{color:#fff}}.sx .ep p{{color:#ddd6d6}}
@media(max-width:760px){{.sx{{grid-template-columns:1fr}}}}</style>
<div class="wrap sx"><div><div style="color:var(--redk);font:800 16px Montserrat,sans-serif;margin-bottom:6px">Live podcast series</div><h2>Music, rhythm and the artists who shape our sound</h2>
<p>A live podcast series celebrating music artists and the stories behind their sound. Each episode is recorded in front of an audience, with conversation, live demonstrations, and time afterwards for refreshments and networking.</p>
<p>More episodes are on the way. Sign up below to hear about the next recording.</p></div>
<div class="ep"><b>Episode 1 · Saturday 8 November 2025</b><h3 style="margin-top:8px">In conversation with Ustad Sukhvinder Singh Pinky</h3>
<p>Our first live recording, at Sangat TV Studio in Birmingham, featured the world-renowned tabla virtuoso, with live tabla demonstrations. Hosted by Pawanjit Ubhi.</p></div></div></section>
<section class="band"><div class="wrap"><h2>Get involved</h2><div class="grid">
<div class="card"><h3>Join the audience</h3><p>Each episode is recorded live, with limited seats in the studio. Sign up to hear about the next recording first.</p><a href="#signup">Get updates</a></div>
<div class="card"><h3>Suggest a guest</h3><p>Know an artist whose story should be heard? Tell us who you'd like to see in conversation.</p><a href="contact.html?topic=Something%20else">Suggest an artist</a></div>
<div class="card"><h3>Partner with us</h3><p>Studios, venues and organisations who'd like to host or support an episode, we'd love to hear from you.</p><a href="contact.html">Get in touch</a></div></div></div></section>
{signup('Hear about the next episode', 'Be first to know about new recordings, guests and tickets.')}'''
write('sound-exchange.html', 'The Sound Exchange', 'Page for a live music podcast series run by a community music hub, describing the series, its first episode with a tabla virtuoso, and ways to join the audience, suggest a guest or partner, with an email signup.',
      sxp, hero=('The Sound Exchange', 'A live podcast series celebrating music artists and the stories behind their sound.'))

# ---------------- Melody & Mindfulness ----------------
MM_FORM = '207194700914886140'
mm_who = [
    ('Come along', 'Relax, wind down and enjoy live music. Join in the yoga, breathing and mindfulness, or simply sit back and listen. Stay for a cup of tea and a chat afterwards.'),
    ('Artists', 'Perform to a warm, attentive audience, promote your music and services, and build connections with other artists and the community.'),
    ('Wellbeing practitioners', 'Yoga instructors, breathwork and mindfulness practitioners: lead a session, share your practice and reach new people.'),
    ('Volunteers', 'Help us welcome people, set up and run sessions, and organise group activities, the same community spirit behind our Christmas Baskets Appeal.'),
]
mm_aims = [
    ('Reduce isolation', 'Regular, friendly sessions where people can meet, make new friends and feel part of something.'),
    ('Support wellbeing', 'Music, gentle movement, breathing and mindfulness that help people relax, unwind and look after their mental health.'),
    ('Build community cohesion', 'Bringing together people of different backgrounds, ages and neighbourhoods across Birmingham and Sandwell.'),
    ('Champion new talent', 'A platform for emerging artists and wellbeing practitioners to perform, promote their work and grow.'),
    ('Collaborate locally', 'Working with venues, practitioners, community groups and volunteers to create something none of us could do alone.'),
    ('Give back together', 'Growing a group that goes on to walks, outings and charity events, helping others through music and wellness.'),
]
mm_team = [
    ('pawanjit-kaur-ubhi.jpg', 'Pawanjit Kaur Ubhi', 'Vocalist', 'Trained in North Indian classical music under Ustad Harbhajan Singh, Pawanjit specialises in Gurbani Kirtan in traditional ragas. She has performed alongside maestros including Ustad Amjad Ali Khan and Pandit Rajan and Sajan Mishra, and teaches classical Gurbani Kirtan to students of all ages.'),
    ('monaa-khurana.jpg', 'Dr Monaa Khurana', 'Meditation instructor', 'A naturopath, mindful meditation teacher and life transformation coach, Dr Monaa leads the award-winning Purple Mind Community Service, which offers accessible mental and emotional support. Her work has been recognised at the House of Commons and by the Consulate General of India, earning the Excellence Award in Mental Health and Best Social Enterprise 2025.'),
    ('jasjit-singh.jpg', 'Jasjit Singh', 'Tabla', 'A British-born, classically trained tabla player from Birmingham, Jasjit studied under Shri Dalbir Singh Rattan and Ustad Sukhvinder Singh "Pinky". He has accompanied world-class musicians, recently performed for the Commonwealth Symphony, and teaches across the West Midlands with StringBeats.'),
]
mm_photos = [
    ('bhajans-1', 'Vocalist on harmonium with tabla accompaniment on stage'),
    ('room', 'The wellbeing space at OMNOM during the meditation, with guests resting on mats in candlelight'),
    ('singing-bowl', 'The meditation leader with a singing bowl, guests resting in the foreground'),
    ('collage', 'Tabla, vocals and meditation: three moments from the evening'),
    ('meditation', 'The meditation leader guiding the group on stage, surrounded by candles'),
    ('group', 'Performers, guests and partners together after the session'),
]
mm_interests = ['Coming to sessions', 'Performing as an artist', 'Leading yoga, breathwork or mindfulness', 'Volunteering', 'Partnering with us or hosting a session']
mm = f'''<section class="deep mmhero"><style>.mmhero{{padding:56px 0}}.mmhero .wrap{{display:grid;gap:36px;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);align-items:center}}
.mmhero h1{{color:#fff}}.mmhero .lead{{color:#ddd6d6}}.mmhero img{{width:100%;height:auto;border-radius:20px;display:block}}.mmhero .cta{{display:flex;gap:12px;flex-wrap:wrap;margin-top:24px}}.mmhero .btn.ghost{{color:#fff}}
@media(max-width:820px){{.mmhero .wrap{{grid-template-columns:1fr}}}}</style>
<div class="wrap"><div><h1>Melody &amp; Mindfulness</h1><p class="lead">Live music, yoga, breathing and mindfulness in one relaxed session. Come to join in, or simply come to listen.</p>
<div class="cta"><a class="btn" href="#mm-signup">Get session updates</a><a class="btn ghost" href="#pilot">See our pilot</a></div></div>
<img src="img/mm/pilot/relaxation.jpg" alt="Guests lying on mats and cushions, relaxing during a Melody and Mindfulness session" width="810" height="450"></div></section>

<section><style>.mmnext{{display:grid;grid-template-columns:200px minmax(0,1fr);background:var(--deep);color:#f4f0f0;border-radius:24px;overflow:hidden}}
.mmnext .date{{background:#c8282e;color:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:28px;text-align:center;font-family:Montserrat,sans-serif}}
.mmnext .date b{{font-size:64px;line-height:1}}.mmnext .date span{{font-weight:800;font-size:20px}}.mmnext .body{{padding:36px}}.mmnext h2{{color:#fff}}.mmnext p{{color:#ddd6d6}}
.mmnext .kicker{{color:#ff8a8a;font-weight:800;font-family:Montserrat,sans-serif;margin-bottom:8px}}.mmnext dl{{display:grid;grid-template-columns:auto minmax(0,1fr);gap:6px 18px;margin:20px 0}}
.mmnext dt{{font-weight:700;color:#fff}}.mmnext dd{{margin:0;color:#ddd6d6}}.mmnext .btn{{color:#fff}}
@media(max-width:700px){{.mmnext{{grid-template-columns:1fr}}.mmnext .date{{flex-direction:row;gap:14px;padding:18px}}.mmnext .date b{{font-size:44px}}.mmnext .body{{padding:24px}}}}
.intro{{display:grid;gap:40px;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr));margin-top:64px;align-items:start}}</style>
<div class="wrap"><h2>Next session</h2>
<article class="mmnext"><div class="date"><b>25</b><span>April 2027</span></div><div class="body">
<div class="kicker">Sunday · OMNOM Birmingham wellbeing space</div><h2>Bansuri and mindfulness with Jason Kalidas</h2>
<p>Jason Kalidas, the bansuri (bamboo flute) player from our Symphony of Colours concert, leads this session. He opens with live flute music, then closes with a guided mindfulness session. Jason is an experienced musician and mindfulness practitioner who has worked on projects with organisations such as Darbar.</p>
<dl><dt>When</dt><dd>Sunday 25 April 2027, time to be confirmed</dd><dt>Where</dt><dd>The wellbeing space at OMNOM Birmingham, 2 Fleet St, Birmingham B3 1JH</dd><dt>Tickets</dt><dd>Low-cost tickets, price to be confirmed</dd></dl>
<a class="btn" href="#mm-signup">Get session updates</a></div></article>

<div class="intro"><div><h2>Music and mindfulness, together</h2>
<p class="lead">Melody &amp; Mindfulness brings live music, yoga, breathing techniques and mindfulness together in one relaxed, welcoming session.</p>
<p>Our <a href="#pilot">pilot session</a> at OMNOM Birmingham in April 2026 was really well received, so we're making it a regular part of community life. We're planning sessions at least twice a month in Birmingham, and expanding into Sandwell, with dates and venues to be confirmed.</p>
<p>Tickets are kept low-cost so that everyone can take part.</p></div>
<div><h3>How a session works</h3><div class="steps">
<div><b>Part 1</b><span><strong>Music.</strong> A live performance from local and emerging artists.</span></div>
<div><b>Part 2</b><span><strong>Mindfulness.</strong> Yoga, breathing techniques and guided mindfulness led by experienced practitioners. Join in, or simply sit back and listen.</span></div>
<div><b>After</b><span><strong>Tea and a chat.</strong> Time to meet people, make new friends and connect.</span></div></div></div></div></div></section>

<section class="band" id="pilot"><style>.pilot{{display:grid;gap:40px;grid-template-columns:minmax(0,300px) minmax(0,1fr);align-items:start}}.pilot img.poster{{width:100%;height:auto;border-radius:16px;display:block}}
.gal{{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));margin-top:16px}}.gal figure{{margin:0}}.gal img{{width:100%;height:auto;border-radius:14px;display:block}}
.team{{display:grid;gap:24px;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));margin-top:48px}}.team .card{{padding:0;overflow:hidden}}.team img{{width:100%;aspect-ratio:1;object-fit:cover;display:block}}.team .card div{{padding:22px}}.team .role{{color:var(--redk);font-weight:700;margin:-4px 0 10px}}.team p{{font-size:16px}}
@media(max-width:760px){{.pilot{{grid-template-columns:1fr}}.pilot img.poster{{max-width:300px}}}}</style>
<div class="wrap"><div class="pilot"><img class="poster" src="img/mm/pilot-poster.jpg" alt="Poster for Melody and Mindfulness: Bhajans and Guided Meditation, Thursday 30 April 2026 at OMNOM Birmingham" width="400" height="560" loading="lazy">
<div><h2>Where it started: our pilot session</h2>
<p class="lead">On Thursday 30 April 2026 we held our first Melody &amp; Mindfulness evening at OMNOM Birmingham: an hour of bhajans followed by guided meditation.</p>
<p>The evening opened with devotional singing and communal chanting, then moved through a few moments of quiet reflection into a guided meditation focused on breath and mindfulness. It was open to everyone, whatever their experience or background, with yoga mats welcome and chairs for anyone who preferred them. Tickets were £10.</p>
<p>It was the first step in our commitment to building music into a dedicated health and wellbeing programme, and the response was so positive that we're now making it a regular series, bringing in more artists, yoga and breathwork practitioners as it grows.</p></div></div>
<h3 style="margin-top:48px">The pilot team</h3>
<div class="team" style="margin-top:16px">{''.join(f'<div class="card"><img src="img/mm/{img}" alt="{n}" width="420" height="420" loading="lazy"><div><h3>{n}</h3><p class="role">{r}</p><p>{b}</p></div></div>' for img, n, r, b in mm_team)}</div>
<h3 style="margin-top:56px">The evening in pictures</h3>
<div class="gal">{''.join(f'<figure><img src="img/mm/pilot/{f}.jpg" alt="{a}" width="810" height="450" loading="lazy"></figure>' for f, a in mm_photos)}</div></div></section>

<section><div class="wrap"><h2>Who it's for</h2><p class="lead">Everyone is welcome, whether you want to unwind, perform, share your practice or help out.</p>
<div class="grid">{''.join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in mm_who)}</div></div></section>

<section class="band"><style>.aims{{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))}}.aims div{{border-left:5px solid var(--red);padding:6px 0 6px 18px}}.aims h3{{margin-bottom:6px}}.aims p{{margin:0;color:var(--soft)}}</style>
<div class="wrap"><h2>More than a session</h2>
<p class="lead">We want Melody &amp; Mindfulness to grow into a community. Regulars will be able to join outings, walks, group activities and charity events, and volunteers can help shape what happens next.</p>
<div class="aims" style="margin-top:32px">{''.join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t, d in mm_aims)}</div></div></section>

<section class="deep" id="mm-signup"><style>.su{{display:grid;gap:36px;grid-template-columns:repeat(auto-fit,minmax(min(100%,380px),1fr));align-items:start}}#mm-signup{{scroll-margin-top:80px}}
.su .msg{{background:#3a3535;color:#fff}}.ints{{display:grid;gap:8px}}.ints label{{display:flex;gap:12px;align-items:center;font-weight:400;margin:0;min-height:36px}}.ints input{{width:22px;min-height:22px;height:22px;flex:none;accent-color:#c8282e}}
fieldset{{border:0;padding:0;margin:0}}legend{{font-weight:700;font-size:15px;margin-bottom:8px}}</style>
<div class="wrap su"><div><h2>Stay in touch</h2><p>Get Melody &amp; Mindfulness session dates, venues and ticket news by email. Tell us how you'd like to be involved, whether that's coming along, performing, leading a session or volunteering.</p>
<p class="note" style="color:#bdb6b6">We'll send you an email to confirm. You can unsubscribe at any time. See our <a href="privacy.html">privacy policy</a>.</p></div>
<form class="signup" data-ml="{MM_FORM}" data-combine="fields[mm_interest]" data-done="Thank you! Please click the link in the email we've just sent to confirm, and we'll keep you posted about Melody &amp; Mindfulness." novalidate><div class="fields">
<div><label for="m-name">First name</label><input id="m-name" name="fields[name]" autocomplete="given-name" required></div>
<div><label for="m-email">Email</label><input id="m-email" name="fields[email]" type="email" autocomplete="email" required></div>
<div class="full"><label for="m-area">Where are you based?</label><select id="m-area" name="fields[city]"><option>Birmingham</option><option>Sandwell</option><option>Elsewhere in the West Midlands</option><option>Somewhere else</option></select></div>
<fieldset class="full"><legend>I'm interested in (tick any)</legend><div class="ints">{''.join(f'<label><input type="checkbox" id="m-i{i}" value="{x}">{x}</label>' for i, x in enumerate(mm_interests))}</div></fieldset>
<input type="hidden" name="fields[mm_interest]"><input type="hidden" name="ml-submit" value="1"><input type="hidden" name="anticsrf" value="true">
<div class="full"><button class="btn" type="submit">Keep me updated</button></div></div>
<p class="msg" role="status"></p></form></div></section>'''
write('melody-and-mindfulness.html', 'Melody & Mindfulness', 'Project page for a community music and wellbeing series that pairs live music with yoga, breathing and mindfulness, with the next session, how sessions work, who they are for, the project aims and an email signup with interest tick boxes. Similar to a community wellbeing programme page.',
      mm)

# ---------------- Contact ----------------
topics = ['Tickets', 'Lessons', 'Workshops or groups', 'Booking a performance', 'Schools and organisations', 'Volunteering', 'Christmas Baskets Appeal', 'Something else']
ropts = ''.join(f'<option>{r}</option>' for r in ROLES)
topts = ''.join(f'<option>{t}</option>' for t in topics)
contact = f'''<section><style>.ct{{display:grid;gap:40px;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr)}}@media(max-width:860px){{.ct{{grid-template-columns:1fr}}}}
.optin{{display:flex;gap:12px;align-items:flex-start}}.optin input{{width:22px;min-height:22px;height:22px;flex:none;margin-top:2px;accent-color:#c8282e}}.optin label{{font-weight:400;margin:0}}
.direct a{{font-weight:700}}.direct li{{margin:8px 0}}</style>
<div class="wrap ct"><form id="enquiry" class="card" novalidate><h2>Send us an enquiry</h2>
<div class="fields">
<div><label for="q-name">Your name</label><input id="q-name" required autocomplete="name"></div>
<div><label for="q-email">Email</label><input id="q-email" type="email" required autocomplete="email"></div>
<div><label for="q-phone">Phone (optional)</label><input id="q-phone" type="tel" autocomplete="tel"></div>
<div><label for="q-role">I am a…</label><select id="q-role">{ropts}</select></div>
<div class="full"><label for="q-topic">What's it about?</label><select id="q-topic">{topts}</select></div>
<div class="full"><label for="q-message">Message</label><textarea id="q-message" required></textarea></div>
<div class="full optin"><input id="q-optin" type="checkbox"><label for="q-optin">Keep me updated about lessons, events and news by email (we'll send a link to confirm)</label></div>
<div class="full"><button class="btn" type="submit">Send enquiry</button></div></div>
<p class="msg" role="status"></p></form>
<div class="direct"><h2>Contact us directly</h2><ul style="list-style:none;padding:0">
<li>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Phone: <a href="tel:{PHONE_T}">{PHONE}</a></li></ul>
<h3 style="margin-top:28px">Follow us</h3><ul style="list-style:none;padding:0">{''.join(f'<li><a href="{u}">{t}</a></li>' for t, u in SOCIAL)}</ul>
<h3 style="margin-top:28px">Support us</h3><p>Help keep community music accessible.</p><a class="btn" href="{DONATE}">Donate</a></div></div></section>
<script>{{const t=new URLSearchParams(location.search).get('topic'),s=document.getElementById('q-topic');if(t&&s)[...s.options].forEach(o=>{{if(o.text===t)s.value=t}})}}</script>
{signup()}'''
write('contact.html', 'Contact', 'Contact page for a community music hub with an enquiry form (name, email, phone, role, topic, message), direct email and phone, social links and a donate button. Similar to a charity contact page.',
      contact, hero=('Get in touch', "Questions about lessons, events, bookings or volunteering? We'd love to hear from you."))

# ---------------- Privacy and legal ----------------
legal_css = '<style>.legal-doc{max-width:760px}.legal-doc h2{font-size:26px;margin-top:1.6em}.legal-doc ul{padding-left:1.2em}.legal-doc li{margin:.3em 0}</style>'
privacy = f'''<section>{legal_css}<div class="wrap legal-doc">
<p class="lead">This notice explains what personal information All About The Music Hub CIC collects through this website, why, and what your rights are. Last updated 18 December 2026.</p>
<h2>Who we are</h2>
<p>All About The Music Hub CIC (company no. 16560445) is responsible for your information. Contact us at <a href="mailto:{EMAIL}">{EMAIL}</a> or {PHONE}.</p>
<h2>What we collect and why</h2>
<ul>
<li><b>Mailing list.</b> If you sign up, we collect your name, email address and how you describe yourself (for example, parent or teacher), so we can send you news about events, lessons and projects. We only add you once you confirm by email, and we rely on your consent. You can unsubscribe at any time using the link in every email.</li>
<li><b>Volunteer sign-ups.</b> If you offer to volunteer, we collect your name, email, phone number (optional), how you would like to help and your availability, so we can contact you about volunteering. We rely on your consent.</li>
<li><b>Enquiries.</b> The enquiry form opens your own email program, so we receive only what you choose to send us. We use it to reply to you. If you tick the box to keep updated, your name, email, phone and role are also added to our mailing list as above.</li>
<li><b>Donations and tickets.</b> Donations are handled by SumUp, and tickets by Zeffy. They process your payment details under their own privacy policies. We receive only what we need to record your donation or booking.</li>
</ul>
<h2>Who we share it with</h2>
<p>We never sell your information. Our mailing list and volunteer forms are run by MailerLite, which stores the data on our behalf. Our website host keeps standard server logs (such as IP address, browser type and time of visit) for security. Our pages load fonts from Google Fonts, which means your browser connects to Google. We only share information otherwise where the law requires it.</p>
<h2>Cookies</h2>
<p>This website does not use analytics or advertising cookies. Some pages show videos from TikTok, which loads them from its own servers and may set its own cookies under its privacy policy. Links to Instagram, Facebook, WhatsApp and TikTok take you to those services, whose own policies then apply.</p>
<h2>How long we keep it</h2>
<p>We keep mailing list and volunteer details until you unsubscribe or ask us to delete them. We keep enquiry emails for as long as we need them to deal with your enquiry, and donation records as long as the law requires.</p>
<h2>Your rights</h2>
<p>You can ask to see, correct or delete the information we hold about you, object to how we use it, or withdraw your consent at any time. Email <a href="mailto:{EMAIL}">{EMAIL}</a>. If you are unhappy with how we have handled your information, you can complain to the Information Commissioner's Office at <a href="https://ico.org.uk">ico.org.uk</a>.</p>
</div></section>'''
write('privacy.html', 'Privacy policy', 'Privacy policy page for a community music hub website, explaining what personal information is collected through its forms, why, who it is shared with and the visitor\'s rights.',
      privacy, hero=('Privacy policy', 'How we look after your information.'))
legal = f'''<section>{legal_css}<div class="wrap legal-doc">
<h2>Website owner</h2>
<p>All About The Music Hub CIC<br>A community interest company registered in the UK, company no. 16560445<br>Birmingham</p>
<p>Responsible for content: Sat Ubhi</p>
<h2>Contact</h2>
<p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a><br>Phone: {PHONE}</p>
<h2>Content and links</h2>
<p>We take care to keep the information on this website accurate and up to date, but event details can change. Please check with us before travelling. We are not responsible for the content of external websites we link to.</p>
<p>Text, images and logos on this website belong to All About The Music Hub CIC or the artists and photographers credited, and may not be reused without permission.</p>
</div></section>'''
write('legal-notice.html', 'Legal notice', 'Legal notice page for a community music hub website with company details, contact information and a note on content and external links.',
      legal, hero=('Legal notice', 'All About The Music Hub CIC'))

print('built', sorted(p.name for p in OUT.glob('*.html')))

# ---------------- Old SiteHub addresses -> new pages (GitHub Pages has no server redirects) ----------------
OLD = {'what-s-on': 'whats-on.html', 'services': 'services.html', 'about': 'about.html',
       'christmas-baskets': 'community.html', 'privacy': 'privacy.html', 'legal-notice': 'legal-notice.html',
       'events-item': 'whats-on.html', 'contact': 'contact.html',
       'celebrating-sikh-music-2025': 'whats-on.html', 'tribute-nightingale-of-india': 'concerts.html#lata'}
for slug in ['an-evening-of-indian-classical-music', 'an-evening-of-qawwali-with-the-warsi-brothers', 'bollywood-classics-concert',
             'golden-moments-english-culture-event', 'golden-moments-indian-culture-event', 'melody-and-mindfulness',
             'podcast-ustad-sukhvinder-singh-pinky', 'symphony-of-colours', 'the-soul-of-music-rhythm-and-beat',
             'tribute-concert-lata-mangeshkar-leicester', 'tribute-concert-lata-mangeshkar']:
    OLD['events-item/' + slug] = {'melody-and-mindfulness': 'melody-and-mindfulness.html', 'bollywood-classics-concert': 'concerts.html#lata',
        'tribute-concert-lata-mangeshkar': 'concerts.html#lata', 'tribute-concert-lata-mangeshkar-leicester': 'concerts.html#lata',
        'the-soul-of-music-rhythm-and-beat': 'concerts.html#cbso', 'an-evening-of-indian-classical-music': 'concerts.html#classical',
        'an-evening-of-qawwali-with-the-warsi-brothers': 'concerts.html#qawwali', 'podcast-ustad-sukhvinder-singh-pinky': 'sound-exchange.html'}.get(slug, 'whats-on.html')
for old, new in OLD.items():
    d = OUT / old
    d.mkdir(parents=True, exist_ok=True)
    up = '../' * (old.count('/') + 1)
    (d / 'index.html').write_text(
        f'<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><title>Moved</title>'
        f'<link rel="canonical" href="{up}{new}"><meta http-equiv="refresh" content="0; url={up}{new}"></head>'
        f'<body><p>This page has moved: <a href="{up}{new}">continue</a>.</p></body></html>', encoding='utf-8')
print('redirects', sorted(OLD))
