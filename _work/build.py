import math
ROOT='/home/claude/bleubow-site'
PHONE_DISPLAY='408.834.2024'; PHONE_TEL='+14088342024'; EMAIL='hello@bleubow.com'
NAV=[('index.html','Home'),('about.html','About'),('services.html','Services'),('contact.html','Contact')]
def ico(n,cls='ico',size=44): return f'<img class="{cls}" src="assets/img/icon-{n}.svg" alt="" width="{size}" height="{size}">'
def cover(src,label,extra=''): return f'<figure class="photo photo--wide {extra}"><img src="assets/img/photos/{src}" alt="" loading="lazy"><figcaption>Cover photo<br><em>{label}</em></figcaption></figure>'
def photo(src,label,extra=''): return f'<figure class="photo {extra}"><img src="assets/img/photos/{src}" alt="" loading="lazy"><figcaption>Lifestyle photo<br><em>{label}</em></figcaption></figure>'
def cta(text='Schedule Pickup',cls='',href='services.html'):
    c=cls+(' btn--primary' if text=='Schedule Pickup' else '')
    return f'<a class="btn {c}" href="{href}">{text}</a>'
RULE='<div class="rule" aria-hidden="true"><img src="assets/img/icon-bow.svg" alt=""></div>'
SITEMAP=[]
def page(fname,title,desc,body,current=None,extra_head='',extra_foot='',type_='website'):
    nav=''.join(f'<a href="{h}"'+(' aria-current="page"' if h==current else '')+f'>{t}</a>' for h,t in NAV)
    url='https://bleubow.com/'+('' if fname=='index.html' else fname)
    if fname!='404.html': SITEMAP.append(url)
    foot=f'''<footer class="foot">
  <div class="foot-grid">
    <div class="foot-brand">
      <a href="index.html" aria-label="Bleu Bow Laundry Co. home"><img class="brand" src="assets/img/logo.svg" alt="Bleu Bow Laundry Co."></a>
      <p>Proudly serving Verrado &amp; select regions of the West Valley.</p>
      <p><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="https://instagram.com/bleubowlaundryco" rel="noopener">@bleubowlaundryco</a></p>
    </div>
    <div><h2>Explore</h2><ul><li><a href="index.html">Home</a></li><li><a href="about.html">About</a></li><li><a href="services.html">Services</a></li><li><a href="services.html">Schedule Pickup</a></li><li><a href="contact.html">Contact</a></li></ul></div>
    <div><h2>Learn</h2><ul><li><a href="faq.html">FAQ</a></li><li><a href="blog.html">Laundry Journal</a></li></ul></div>
    <div><h2>Legal</h2><ul><li><a href="terms-of-service.html">Terms of Service</a></li><li><a href="terms-of-use.html">Terms of Use</a></li><li><a href="privacy.html">Privacy Policy</a></li><li><a href="disclaimers.html">Disclaimers</a></li></ul></div>
  </div>
  <p class="copy">&copy; 2026 Bleu Bow Laundry Co. &middot; Bleubow.com</p>
</footer>'''
    html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#313988">
<meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="{type_}"><meta property="og:url" content="{url}">
<link rel="icon" href="assets/img/icon-bow.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/css/styles.css">
{extra_head}
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"LaundryOrDryCleaner","name":"Bleu Bow Laundry Co.","url":"https://bleubow.com","telephone":"{PHONE_TEL}","email":"{EMAIL}","areaServed":["Verrado","West Valley, Arizona"]}}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="sheet"><div class="sheet-inner"><div class="wrap">
<header>
  <p class="ad">Proudly serving Verrado &amp; select regions of the West Valley</p>
  <a href="index.html" aria-label="Bleu Bow Laundry Co. home"><img class="brand" src="assets/img/logo.svg" alt="Bleu Bow Laundry Co."></a>
  <nav class="nav" aria-label="Main">{nav}</nav>
</header>
<main id="main">
{body}
</main>
{foot}
</div></div></div>
<script src="assets/js/main.js"></script>
{extra_foot}
</body>
</html>'''
    open(f'{ROOT}/{fname}','w').write(html)

# ---------------- HOME ----------------
home=f'''
<section class="hero">
  <img class="sprig" src="assets/img/sprig-spike.svg" alt="">
  <h1>Laundry, picked up &amp; brought back tied in a blue bow.</h1>
  <p>Emily washes, dries, then folds or hangs your laundry and brings it back within 48 hours. Made for busy people who want their clothes cared for the way they would do it.</p>
  {cta()}
  <p class="note" style="margin-top:12px">Text or call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></p>
</section>
<section class="section" aria-label="Photos">
  <div class="photo-row">
    {photo('home-2.jpg','Laundry bag on a front porch in Verrado')}
    {photo('home-3.jpg','Emily folding at the table')}
    {photo('home-4.jpg','Hanging shirts, close up on texture')}
  </div>
</section>
{RULE}
<section class="section" id="how">
  <h2>How it works</h2>
  <ol class="steps">
    <li><div><h3>Schedule a pickup</h3><p>Pick a day and tell us how many bags. You see your estimate as you go.</p></div></li>
    <li><div><h3>We pick up</h3><p>Emily collects your laundry from your door in Verrado or the nearby West Valley.</p></div></li>
    <li><div><h3>We wash, dry, fold or hang</h3><p>Cared for the way you would do it yourself.</p></div></li>
    <li><div><h3>Back within 48 hours</h3><p>Delivered to your door, tied in a blue bow.</p></div></li>
  </ol>
  <p style="margin-top:14px"><a href="about.html#process">Read more about our care process</a></p>
</section>
<section class="section" id="pricing">
  <h2>Services &amp; Pricing</h2>
  <div class="grid c3">
    <div class="card">{ico('wash')}<h3>Wash, dry &amp; fold</h3><p><strong>$35</strong> per bag. Two bag minimum.</p></div>
    <div class="card">{ico('iron')}<h3>Ironing</h3><p><strong>$3</strong> per garment.</p></div>
    <div class="card">{ico('truck')}<h3>Pickup &amp; delivery</h3><p><strong>$10</strong>, and free on orders over $100.</p></div>
  </div>
  <p class="btn-row" style="margin-top:20px">{cta('Schedule Pickup')}<a class="btn" href="faq.html">Read the FAQ</a></p>
</section>
{RULE}
<section class="section split" id="about">
  <div>{photo('home-emily.jpg','Portrait of Emily with Bleu','photo--tall')}</div>
  <div>
    <p class="eyebrow">About</p>
    <h2>Meet Emily &amp; Bleu</h2>
    <p>Emily Martinez started Bleu Bow Laundry Co. for busy professionals who need a hand around the house but still want their clothing handled with care. The name comes from her dog, Bleu.</p>
    <p><a class="btn" href="about.html">Our story</a></p>
  </div>
</section>
<section class="section" id="area">
  <h2>Proudly serving Verrado &amp; select regions of the West Valley</h2>
  <p>Not sure if we reach you? Text <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> and we'll tell you. The circle shows 20 miles around Verrado.</p>
  <div class="map"><div id="map" role="region" aria-label="Map of the 20 mile area around Verrado"></div></div>
</section>
<section class="section" style="text-align:center">
  <img class="sprig" src="assets/img/sprig-spike.svg" alt="">
  <h2>Ready for a laundry-free week?</h2>
  {cta()}
</section>
'''
page('index.html','Bleu Bow Laundry Co. | Laundry pickup and delivery in Verrado, AZ','Laundry pickup and delivery in Verrado and select regions of the West Valley. Washed, dried, folded or hung, and back within 48 hours, tied in a blue bow.',home,'index.html',extra_head='<link rel="stylesheet" href="assets/vendor/leaflet.css">',extra_foot='<script src="assets/vendor/leaflet.js"></script>\n<script src="assets/js/map.js"></script>')

# ---------------- ABOUT ----------------
def clock():
    ticks=''
    for i in range(12):
        a=math.radians(i*30); major=i%3==0
        r1=74 if major else 79; r2=86
        ticks+=f'<line x1="{100+r1*math.sin(a):.1f}" y1="{100-r1*math.cos(a):.1f}" x2="{100+r2*math.sin(a):.1f}" y2="{100-r2*math.cos(a):.1f}" stroke="#313988" stroke-width="{4 if major else 2}" stroke-linecap="round"/>'
    return f'''<svg class="clock" viewBox="0 0 200 200" role="img" aria-label="48 hours">
<circle cx="100" cy="100" r="96" fill="#fff" stroke="#313988" stroke-width="5"/>
<circle cx="100" cy="100" r="90" fill="none" stroke="#313988" stroke-width="1.5"/>{ticks}
<text x="100" y="116" font-size="64" font-weight="700">48</text>
<text x="100" y="140" font-size="15" font-weight="700" letter-spacing="4">HOURS</text></svg>'''
about=f'''
<section class="banner">
  {photo('about-banner.jpg','Wide lifestyle banner: Emily with a stack of folded laundry tied in a blue bow')}
  <div class="banner-copy">
    <h1>Laundry with a little extra care</h1>
    {cta()}
  </div>
</section>

<section class="section" id="process">
  <h2>Our care process</h2>
  <ol class="steps">
    <li><div><h3>Pickup</h3><p>Your laundry goes in a Bleu Bow bag and we collect it from your door.</p></div></li>
    <li><div><h3>Wash</h3><p>Emily washes each bag, cared for the way you would do it yourself.</p></div></li>
    <li><div><h3>Dry</h3><p>Dried with the same attention.</p></div></li>
    <li><div><h3>Fold or hang</h3><p>Folded or hung, your choice, on the order form. Hung items come back on your own hangers.</p></div></li>
    <li><div><h3>Delivered, tied in a bow</h3><p>Back at your door, finished with a blue bow.</p></div></li>
  </ol>
  <div class="photo-row" style="margin-top:18px">
    {photo('about-3.jpg','Laundry bag with drawstring')}
    {photo('about-4.jpg','Folded stack, ribbon bow')}
    {photo('about-5.jpg','Shirts on hangers, delivered')}
  </div>
</section>
{RULE}
<section class="section split">
  {photo('about-bleu.jpg','Bleu, the namesake, with a blue bow','photo--tall')}
  <div>
    <h2>Our backstory</h2>
    <p>Emily Martinez had her business plan figured out, and a name to match. Bleu Bow Laundry Co. is named after her dog, Bleu.</p>
    <p>She picks up laundry from households in Verrado and the nearby West Valley. Her clients are busy professionals who need help around the house but also want to know their clothing is cared for as they would care for it.</p>
    <p>The blue bow became the signature. Every order comes back tied in one, so you know the moment it lands on your doorstep that someone took care of it.</p>
    <p><a class="btn" href="services.html">See our services</a></p>
  </div>
</section>
{RULE}
<section class="section" id="turnaround">
  <div class="split">
    <div>{clock()}</div>
    <p class="big-line">Your laundry is back within 48 hours of pickup.</p>
  </div>
</section>
'''
page('about.html','About | Bleu Bow Laundry Co.','The story behind Bleu Bow Laundry Co., our care process, and our 48-hour delivery turnaround in Verrado, AZ.',about,'about.html')

TAGSVG='''<svg class="tag-shape" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="M9 0H91L100 8V100H0V8Z" fill="#fff" stroke="#313988" stroke-width="2.5" vector-effect="non-scaling-stroke" stroke-linejoin="round"/></svg>'''
STRING='''<svg class="tag-string" viewBox="0 0 70 56" aria-hidden="true"><path d="M35 52C6 42 12 3 35 3s29 39 0 49" fill="none" stroke="#313988" stroke-width="2" stroke-linecap="round"/></svg>'''

# ---------------- SERVICES (also the Schedule Pickup form) ----------------
def svc(icon,inner): return f'<div class="svc">{ico(icon,"",40)}<div class="svc-body">{inner}</div></div>'
services=f'''
<section class="hero">
  <h1>Clear pricing. Every time.</h1>
  <p>Your estimate updates as you fill this out. After you submit, we email your receipt and a payment link.</p>
</section>
<div class="schedule-layout">
<form id="intake" class="form" novalidate>
  <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
  <input type="hidden" id="frequency" name="frequency" value="once">

  <fieldset>
    <legend>1. Services</legend>
    {svc('wash','<div class="svc-head"><strong>Wash, dry &amp; fold</strong><span class="svc-price">$35 / bag</span></div><p class="hint">Two bag minimum. Each bag should be a 13-gallon bag.</p><div class="stepper" role="group" aria-label="Number of bags"><button type="button" data-step="bags" data-dir="-1" aria-label="Fewer bags">&minus;</button><output id="bags-out" aria-live="polite">2</output><button type="button" data-step="bags" data-dir="1" aria-label="More bags">+</button></div>')}
    {svc('hanger','<div class="svc-head"><label for="finish"><strong>Folded or hung?</strong></label><span class="svc-price">Included</span></div><select id="finish" name="finish"><option value="fold">Folded</option><option value="hang">Hung</option><option value="both">A mix of both</option></select><div class="notice" id="hanger-note" hidden>Please provide your own hangers. Include them with your bags and your hung items will come back on them.</div><div id="hang-notes-wrap" hidden><label for="hangNotes"><strong>Which items need to be hung?</strong></label><textarea id="hangNotes" name="hangNotes" placeholder="Example: work shirts, two dresses, the navy blazer"></textarea></div>')}
    {svc('iron','<div class="svc-head"><strong>Ironing</strong><span class="svc-price">$3 / garment</span></div><p class="hint">Button-ups, dress pieces and more.</p><div class="stepper" role="group" aria-label="Garments to iron"><button type="button" data-step="iron" data-dir="-1" aria-label="Fewer garments to iron">&minus;</button><output id="iron-out" aria-live="polite">0</output><button type="button" data-step="iron" data-dir="1" aria-label="More garments to iron">+</button></div><div id="iron-notes-wrap" hidden><label for="ironNotes"><strong>Which items need to be ironed?</strong></label><textarea id="ironNotes" name="ironNotes" placeholder="Example: five button-ups, two pairs of slacks"></textarea></div>')}
    {svc('truck','<div class="svc-head"><strong>Pickup &amp; delivery</strong><span class="svc-price" id="deliv-price">$10</span></div><p class="hint">Free on orders over $100.</p><div class="deliv-ask" id="deliv-ask" hidden><p id="deliv-ask-text"></p><button type="button" class="btn btn--sm" id="deliv-add">Add another bag</button></div>')}
    {svc('calendar','<div class="svc-head"><strong>Repeat pickups</strong><span class="svc-price">Optional</span></div><p class="hint">Weekly, every other week or monthly. Repeat pickups are charged automatically.</p><div class="pills" id="repeat-row-controls"><select id="repeat-choice-1" aria-label="Repeat schedule"><option value="weekly">Weekly</option><option value="biweekly">Every other week</option><option value="monthly">Monthly</option></select><button type="button" class="btn btn--sm" id="repeat-add-1">Add to bag</button></div><p class="repeat-status" id="repeat-row-status" hidden></p>')}
    <div class="field" style="margin-top:6px">
      <label for="notes">Notes for Emily <span class="hint">(optional)</span></label>
      <textarea id="notes" name="notes" placeholder="Stains, delicates, scent sensitivities, gate codes"></textarea>
    </div>
  </fieldset>

  <div id="upsells" aria-live="polite" class="grid"></div>

  <fieldset>
    <legend>2. About you</legend>
    <div class="field"><label for="name">Full name</label><input id="name" name="name" type="text" autocomplete="name" data-req></div>
    <div class="two">
      <div class="field"><label for="phone">Mobile phone</label><input id="phone" name="phone" type="tel" autocomplete="tel" data-req></div>
      <div class="field"><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" data-req></div>
    </div>
  </fieldset>

  <fieldset>
    <legend>3. Pickup</legend>
    <div class="two">
      <div class="field"><label for="pickupDate">Pickup date</label><input id="pickupDate" name="pickupDate" type="date" data-req></div>
      <div class="field"><label for="window">Time window</label>
        <select id="window" name="window"><option>Morning</option><option>Midday</option><option>Afternoon</option><option>Evening</option></select></div>
    </div>
    <div class="field"><label for="street">Street address</label><input id="street" name="street" type="text" autocomplete="street-address" data-req></div>
    <div class="two">
      <div class="field"><label for="city">City</label><input id="city" name="city" type="text" autocomplete="address-level2" value="Buckeye" data-req></div>
      <div class="field"><label for="zip">ZIP</label><input id="zip" name="zip" type="text" inputmode="numeric" autocomplete="postal-code" data-req></div>
    </div>
    <p class="note">We'll text to confirm your window. Proudly serving Verrado and select regions of the West Valley. Not sure about your area? <a href="contact.html#area">Check the map</a>.</p>
  </fieldset>

  <div class="upsell" id="repeat-card">
    {ico('calendar','',36)}
    <div class="ubody">
      <p><b>Make it a repeat pickup?</b> Laundry piles up every week. Pick a schedule and we'll hold your day. This is the same option as in Services above. Repeat pickups are charged automatically.</p>
      <div class="pills">
        <select id="repeat-choice" aria-label="Repeat schedule"><option value="weekly">Weekly</option><option value="biweekly">Every other week</option><option value="monthly">Monthly</option></select>
        <button type="button" class="btn" id="repeat-add">Add to bag</button>
      </div>
    </div>
  </div>
  <div class="notice" id="repeat-note" hidden>
    <label class="choice" style="border:0;padding:0"><input type="checkbox" id="autopay" name="autopay"><span>I understand repeat pickups are charged to me automatically each time. I can text or call to change or stop them.</span></label>
  </div>

  <div class="sticky-total">
    <button id="submit" class="btn btn--primary btn--block" type="submit">Schedule Pickup &middot; <span id="total-btn">$80</span></button>
  </div>
  <div id="status" class="status" role="status" hidden></div>
  <p class="note">You will get an email receipt with a secure payment link right after you submit. Nothing is charged on this page. By scheduling you agree to our <a href="terms-of-service.html">Terms of Service</a>.</p>
</form>

<aside id="side" aria-label="Your estimate">
  <div class="tag-wrap">
    {STRING}
    <div class="tag">
      {TAGSVG}<span class="hole"></span>
      <div class="tag-head"><strong>Estimate</strong><span>No. pending</span></div>
      <div class="tag-details" id="tag-details" hidden></div>
      <dl id="receipt-lines"></dl>
      <div id="tag-notes"></div>
      <div class="barcode" aria-hidden="true"></div>
      <p class="note" style="margin:10px 0 0">This is an estimate. Your receipt and payment link arrive by email after you submit.</p>
    </div>
  </div>
</aside>
</div>

<section id="done" class="section" hidden style="text-align:center">
  {ico('check',size=64)}
  <h2>You're on the schedule.</h2>
  <p>Your service number is <strong id="done-num"></strong>. Your total is <strong id="done-total"></strong>.</p>
  <p>We sent a receipt and payment link to <strong id="done-email"></strong>. Check your spam folder if you don't see it.</p>
  <p class="note">Questions? Text or call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
</section>
'''
page('services.html','Services & Pricing | Bleu Bow Laundry Co.','Schedule laundry pickup in Verrado, AZ. Wash, dry and fold $35 per bag, ironing $3 per garment, pickup and delivery $10 (free over $100). See your estimate as you go.',services,'services.html',extra_foot='<script src="assets/js/pricing.js"></script>\n<script src="assets/js/schedule.js"></script>')

# ---------------- SCHEDULE (redirect to Services) ----------------
open(f'{ROOT}/schedule.html','w').write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Schedule Pickup | Bleu Bow Laundry Co.</title><meta http-equiv="refresh" content="0; url=services.html"><link rel="canonical" href="https://bleubow.com/services.html"><meta name="robots" content="noindex"></head><body><p><a href="services.html">Schedule Pickup</a></p></body></html>')

# ---------------- FAQ ----------------
faqs=[
('How does pickup work?','Schedule a pickup on the website or text or call 408.834.2024. Emily collects your laundry from your door, and brings it back within 48 hours, tied in a blue bow.'),
('What does it cost?','Wash, dry and fold is $35 per bag with a two bag minimum. Ironing is $3 per garment. Pickup and delivery is $10, and free on orders over $100.'),
('Is there a minimum order?','Yes. The minimum is two bags per pickup.'),
('What size bag should I use?','Each bag should be a 13-gallon bag.'),
('How fast will I get my laundry back?','Within 48 hours of pickup.'),
('Where do you serve?','We are proudly serving Verrado and select regions of the West Valley. If you are not sure about your neighborhood, text or call and ask.'),
('Can I have my clothes hung instead of folded?','Yes. Choose Hung, or a mix of both, on the order form. Please provide your own hangers and include them with your bags.'),
('How do I pay?','After you schedule, we email you a receipt with a payment link.'),
('Can I set up repeat pickups?','Yes. Choose weekly, every other week, or monthly on the order form. Repeat pickups are charged automatically each time. Text or call to change or stop them.'),
('Is the price on the form final?','The form shows an estimate. Your emailed receipt has the amount to pay.'),
('How do I reach Emily?','Text or call 408.834.2024, or email hello@bleubow.com.'),
]
fq=''.join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q,a in faqs)
faqhtml=f'''<section class="hero"><p class="eyebrow">FAQ</p><h1>Questions, answered.</h1></section>
<section class="section prose">{fq}<p style="margin-top:24px">{cta()}</p></section>'''
import json
ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]})
page('faq.html','FAQ | Bleu Bow Laundry Co.','Answers about laundry pickup, pricing, turnaround, hangers and repeat pickups with Bleu Bow Laundry Co. in Verrado, AZ.',faqhtml,extra_head=f'<script type="application/ld+json">{ld}</script>')

# ---------------- BLOG ----------------
COVERS={'blog-laundry-care-symbols':('journal-care-symbols.jpg','Care symbol tags on a folded shirt'),'blog-prep-laundry-for-pickup':('journal-prep-pickup.jpg','A laundry bag by the door, ready for pickup'),'blog-laundry-pickup-verrado':('journal-verrado-pickup.jpg','Folded laundry delivered in Verrado')}
POSTS=[
('blog-laundry-care-symbols','How to read laundry care symbols','A quick guide to the tub, triangle, square, iron and circle symbols on your clothing tags.',
'''<p>The little symbols on a clothing tag are a short set of instructions from the people who made the garment. Once you know the five main shapes, you can read almost any tag.</p>
<h2>The tub: washing</h2>
<p>A tub of water means washing. A number inside is the highest water temperature in degrees Celsius. Dots can stand in for the number, and more dots mean hotter water. A hand in the tub means hand wash only. An X through the tub means do not wash.</p>
<h2>The triangle: bleach</h2>
<p>An empty triangle means any bleach is fine. A triangle with diagonal lines means non-chlorine bleach only. A crossed-out triangle means no bleach.</p>
<h2>The square: drying</h2>
<p>A square with a circle inside means tumble dry. Dots inside the circle show the heat level, with one dot for low and two for medium. A square with a line across the top means line dry or hang dry. A crossed-out square means do not tumble dry.</p>
<h2>The iron: pressing</h2>
<p>Dots on the iron show the heat. One dot is low, two is medium, three is high. A crossed-out iron means do not iron.</p>
<h2>The circle: professional cleaning</h2>
<p>A plain circle means the garment can be professionally dry cleaned. A crossed-out circle means it cannot.</p>
<h2>When in doubt</h2>
<p>Follow the tag, and tell whoever is doing your laundry about anything delicate. If you are scheduling a pickup, use the notes box on the order form to flag items that need extra care.</p>'''),
('blog-prep-laundry-for-pickup','How to get your laundry ready for pickup','Five small steps that make laundry pickup go smoothly.',
'''<p>Laundry pickup is meant to save you time. A few minutes of prep makes it go even smoother.</p>
<h2>1. Check the pockets</h2>
<p>Tissues, pens and lip balm are the usual culprits. Empty every pocket before items go in the bag.</p>
<h2>2. Put everything in the bag</h2>
<p>Pricing is per bag, and each bag should be a 13-gallon bag. Fill the bags you are sending and tie them closed.</p>
<h2>3. Flag the special items</h2>
<p>Stains, delicate fabrics and anything with a care tag you are unsure about should go in the notes box on the order form.</p>
<h2>4. Decide on folded or hung</h2>
<p>You can choose folded, hung or a mix of both. If you choose hung, include your own hangers with the bags so your items come back on them.</p>
<h2>5. Choose your ironing</h2>
<p>Ironing is $3 per garment. Button-ups and dress pieces are the most common picks.</p>
<h2>Then leave it at the door</h2>
<p>Once your pickup is scheduled, leave the bag where you agreed to. Your laundry comes back within 48 hours.</p>'''),
('blog-laundry-pickup-verrado','Laundry pickup in Verrado: what to expect','How laundry pickup and delivery works for Verrado and the nearby West Valley.',
'''<p>Bleu Bow Laundry Co. picks up laundry from households in Verrado and select regions of the West Valley. Here is how it works from start to finish.</p>
<h2>Schedule</h2>
<p>Use the Schedule Pickup form to choose a day, how many bags, and whether you want items folded or hung. The form shows an estimate as you go. You can also text or call 408.834.2024.</p>
<h2>Pickup</h2>
<p>Emily collects your bags from your door. After you submit the form, you get an email with a receipt and a payment link.</p>
<h2>Wash, dry, fold or hang</h2>
<p>Your laundry is washed and dried, then folded or hung the way you picked.</p>
<h2>Delivery</h2>
<p>Everything comes back within 48 hours of pickup, tied in a blue bow.</p>
<h2>What it costs</h2>
<p>Wash, dry and fold is $35 per bag with a two bag minimum. Pickup and delivery is $10, and free on orders over $100. Ironing is $3 per garment. See the <a href="services.html">services page</a> for the full list.</p>
<h2>Repeat pickups</h2>
<p>If laundry is a weekly chore, you can set up weekly, every other week, or monthly pickups on the form.</p>'''),
]
cards=''.join(f'<a class="card" href="{s}.html">{cover(*COVERS[s])}<p class="meta">December 8, 2026</p><h2>{t}</h2><p>{d}</p></a>' for s,t,d,_ in POSTS)
page('blog.html','Laundry Journal | Bleu Bow Laundry Co.','Laundry tips and guides from Bleu Bow Laundry Co. in Verrado, AZ.',f'<section class="hero"><p class="eyebrow">Laundry Journal</p><h1>Tips for a lighter laundry day.</h1></section><section class="section prose post-list">{cards}</section>')
for s,t,d,b in POSTS:
    ld=json.dumps({"@context":"https://schema.org","@type":"BlogPosting","headline":t,"description":d,"datePublished":"2026-12-08","author":{"@type":"Organization","name":"Bleu Bow Laundry Co."},"mainEntityOfPage":f"https://bleubow.com/{s}.html"})
    page(s+'.html',t+' | Bleu Bow Laundry Co.',d,f'<article class="section prose">{cover(*COVERS[s],"cover")}<p class="meta"><a href="blog.html">Laundry Journal</a> &middot; December 8, 2026</p><h1>{t}</h1>{b}<p style="margin-top:28px">{cta()}</p></article>',extra_head=f'<script type="application/ld+json">{ld}</script>',type_='article')

# ---------------- LEGAL (drafts: attorney review) ----------------
def legal(fname,title,desc,body):
    page(fname,title+' | Bleu Bow Laundry Co.',desc,f'<!-- DRAFT: have an attorney review before launch. -->\n<article class="section prose"><p class="meta">Effective December 8, 2026</p><h1>{title}</h1>{body}<p>Questions? Text or call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></article>')
legal('privacy.html','Privacy Policy','How Bleu Bow Laundry Co. collects, uses and protects your information.','''
<p>This policy explains what we collect when you use Bleubow.com or schedule a pickup, and what we do with it.</p>
<h2>What we collect</h2>
<ul><li>Your name, phone number, email address and pickup address.</li><li>Your order details, such as number of bags, folded or hung, ironing, pickup date, repeat schedule and notes.</li><li>Messages you send us by text, call or email.</li></ul>
<h2>How we use it</h2>
<ul><li>To schedule and complete your pickup and delivery.</li><li>To email your receipt and payment link.</li><li>To text or call you about your order.</li></ul>
<h2>Who handles it</h2>
<p>Orders are stored in a Google Sheet and receipts are sent through Google. Payments are processed by Square. We do not see or store your card number. The website is hosted on GitHub Pages. The map on the contact page loads map tiles from OpenStreetMap, which means their servers can see your IP address when the map loads.</p>
<h2>What we do not do</h2>
<p>We do not sell your information.</p>
<h2>Your choices</h2>
<p>You can ask us to correct or delete your information at any time by contacting us.</p>
<h2>Children</h2>
<p>This site is not directed to children.</p>
<h2>Changes</h2>
<p>We may update this policy. The effective date above shows the latest version.</p>''')
legal('terms-of-use.html','Terms of Use','Terms for using the Bleubow.com website.','''
<p>By using Bleubow.com you agree to these terms.</p>
<h2>Using the site</h2>
<p>You may use this site to learn about our services and to schedule a pickup. Please do not misuse the site, attempt to break it, or submit false information.</p>
<h2>Our content</h2>
<p>The Bleu Bow Laundry Co. name, logo, lavender illustration, text and photos belong to Bleu Bow Laundry Co. Please do not copy or reuse them without permission.</p>
<h2>No warranty</h2>
<p>We work to keep the site accurate and available, but we provide it as is. Prices and details can change, and the form shows an estimate.</p>
<h2>Links</h2>
<p>We may link to other sites. We are not responsible for their content.</p>
<h2>Changes</h2>
<p>We may update these terms. Continued use of the site means you accept the updated terms.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of the State of Arizona.</p>''')
legal('terms-of-service.html','Terms of Service','Terms for Bleu Bow Laundry Co. laundry pickup and delivery service.','''
<p>These terms apply when you schedule a pickup with Bleu Bow Laundry Co.</p>
<h2>Scheduling</h2>
<p>You schedule a pickup through the website or by text or call. We confirm your pickup window by text.</p>
<h2>Pricing</h2>
<ul><li>Wash, dry and fold is $35 per bag, with a two bag minimum.</li><li>Ironing is $3 per garment.</li><li>Pickup and delivery is $10, and free on orders over $100.</li></ul>
<p>The order form shows an estimate. Your emailed receipt shows the amount to pay.</p>
<h2>Payment</h2>
<p>After you schedule, we email a receipt with a payment link.</p>
<h2>Repeat pickups</h2>
<p>You can choose weekly, every other week, or monthly pickups. By choosing a repeat schedule you authorize us to charge you automatically for each pickup. Text or call us to change or stop repeat pickups.</p>
<h2>Turnaround</h2>
<p>We return your laundry within 48 hours of pickup.</p>
<h2>Hangers</h2>
<p>If you choose hung or a mix of both, please provide your own hangers and include them with your bags.</p>
<h2>Your items</h2>
<p>Please empty pockets and tell us about stains, delicates or special care in the notes box. We follow garment care tags where we can.</p>
<h2>Problems with an order</h2>
<p>If something is wrong with your order, contact us right away and we will work with you to make it right.</p>
<h2>Service area</h2>
<p>We are proudly serving Verrado and select regions of the West Valley. We may decline pickups outside our service area.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of the State of Arizona.</p>''')
legal('disclaimers.html','Disclaimers','Disclaimers for Bleubow.com and Bleu Bow Laundry Co.','''
<h2>Estimates</h2>
<p>The order form shows an estimate based on the prices we list. Your emailed receipt shows the amount to pay.</p>
<h2>Results</h2>
<p>We take care with every order. Results can vary by fabric, age of a garment and the type of stain, so we cannot guarantee that every stain will come out.</p>
<h2>Photos &amp; illustrations</h2>
<p>Photos on this site are for illustration. Your order may look different.</p>
<h2>Third-party services</h2>
<p>We use third-party services for maps, payments and email. Their terms and policies apply to their services.</p>
<h2>Service area</h2>
<p>The map on the contact page shows an approximate 20 mile area around Verrado. We serve select regions of the West Valley and confirm each address before pickup.</p>''')

# ---------------- CONTACT ----------------
jcards=''.join(f'<a class="card" href="{sl}.html">{cover(*COVERS[sl])}<p class="meta">December 8, 2026</p><h3>{t}</h3><p>{d}</p></a>' for sl,t,d,_ in POSTS)
qa=''.join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q,a in [f for f in faqs if f[0] in ('How does pickup work?','What does it cost?','How fast will I get my laundry back?','Can I have my clothes hung instead of folded?')])
contact=f'''
<section class="hero">
  <h1>Text or call for pickup.</h1>
  <p>Or book online and see your price right away.</p>
</section>
<section class="section split">
  <ul class="contact-list">
    <li><a href="tel:{PHONE_TEL}">{ico('phone','',36)}<span><strong>Call {PHONE_DISPLAY}</strong>Tap to call</span></a></li>
    <li><a href="sms:{PHONE_TEL}">{ico('text','',36)}<span><strong>Text {PHONE_DISPLAY}</strong>Tap to text</span></a></li>
    <li><a href="mailto:{EMAIL}">{ico('mail','',36)}<span><strong>{EMAIL}</strong>Email</span></a></li>
    <li><a href="https://instagram.com/bleubowlaundryco" rel="noopener">{ico('insta','',36)}<span><strong>@bleubowlaundryco</strong>Instagram</span></a></li>
  </ul>
  <div>
    <p class="eyebrow">Ready now?</p>
    <h2>Book online.</h2>
    <p>Pick your day, see your estimate, and get a receipt with a payment link by email.</p>
    {cta('Schedule Pickup')}
  </div>
</section>
{RULE}
<section class="section" id="area">
  <h2>Service area</h2>
  <p>Proudly serving Verrado and select regions of the West Valley. The circle shows 20 miles around Verrado.</p>
  <div class="map"><div id="map" role="region" aria-label="Map of the 20 mile area around Verrado"></div></div>
  <noscript><p class="note">The interactive map needs JavaScript. We serve Verrado and select regions of the West Valley.</p></noscript>
  <p class="note" style="margin-top:10px">Don't see your neighborhood? Text <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> and ask.</p>
</section>

<section class="section">
  <h2>From the Laundry Journal</h2>
  <div class="grid c3 post-list">{jcards}</div>
  <p class="btn-row" style="margin-top:18px"><a class="btn" href="blog.html">Read the journal</a></p>
</section>
<section class="section">
  <h2>Quick answers</h2>
  <div class="prose">{qa}</div>
  <p class="btn-row" style="margin-top:18px"><a class="btn" href="faq.html">See all FAQs</a></p>
</section>
'''
page('contact.html','Contact | Bleu Bow Laundry Co.','Text or call 408.834.2024 for laundry pickup in Verrado and select regions of the West Valley, AZ.',contact,'contact.html',
  extra_head='<link rel="stylesheet" href="assets/vendor/leaflet.css">',extra_foot='<script src="assets/vendor/leaflet.js"></script>\n<script src="assets/js/map.js"></script>')


# ---------------- 404 ----------------
page('404.html','Page not found | Bleu Bow Laundry Co.','Page not found.',f'''<section class="hero"><img class="sprig" src="assets/img/sprig-spike.svg" alt=""><h1>That page got lost in the wash.</h1><p>Let's get you back.</p>{cta('Go home',href='index.html')} {cta('Schedule Pickup')}</section>''')

open(f'{ROOT}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc></url>\n' for u in SITEMAP)+'</urlset>\n')
print('built',len(SITEMAP))
