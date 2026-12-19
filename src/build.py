#!/usr/bin/env python3
"""Builds the static website into ../site from the page files in this folder.

Run:  python3 src/build.py
"""
import html, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import site_config as C
from faqs import FAQS
from pages_procedures import PROCEDURES
from pages_conditions import CONDITIONS
from pages_other import OTHER
from pages_guides import GUIDES
from pages_guides2 import GUIDES2
from pages_guides3 import GUIDES3
from pages_guides4 import GUIDES4
from pages_guides5 import GUIDES5
from pages_guides6 import GUIDES6
from pages_guides7 import GUIDES7
from pages_guides8 import GUIDES8
GUIDES = GUIDES + GUIDES2 + GUIDES3 + GUIDES4 + GUIDES5 + GUIDES6 + GUIDES7 + GUIDES8

OUT = os.path.join(os.path.dirname(HERE), "site")
LASTMOD = "2026-11-09"
HOME_LASTMOD = "2026-11-12"  # Google rating added to the homepage
ALL = PROCEDURES + CONDITIONS + GUIDES + OTHER
BY_SLUG = {p["slug"]: p for p in ALL}

def tel(n):
    d = re.sub(r"\D", "", n)
    return "+44" + d[1:] if d.startswith("0") else d

def guide_price_table():
    rows = "".join(f"<tr><td>{op}</td><td>&pound;{price}</td></tr>" for _, op, price in C.GUIDE_PRICES)
    return (f'<table>\n<thead><tr><th scope="col">Operation</th><th scope="col">All-inclusive guide price</th></tr></thead>\n'
            f"<tbody>{rows}</tbody>\n</table>\n"
            "<p><strong>Please check the current price with Nuffield Health Ipswich before you decide.</strong> "
            f"These guide prices are published by the hospital and were checked on {C.PRICES_CHECKED}, but they can change. "
            "A guide price is an estimate. After your consultation, the hospital gives you a fixed, all-inclusive price, which can differ "
            "from the guide price depending on the implant, medicines and your health. Scans and tests before surgery are charged separately. "
            f'<a href="{C.NUFFIELD_PRICING}">See Nuffield Health Ipswich\'s current prices</a>.</p>')

TOKENS = {
    "NJR": C.NJR, "PHIN": C.PHIN, "DOCTIFY": C.DOCTIFY, "TOPDOCTORS": C.TOPDOCTORS,
    "DOCTIFY_RATING": C.DOCTIFY_RATING, "DOCTIFY_REVIEWS": str(C.DOCTIFY_REVIEWS),
    "TOPDOCTORS_RATING": C.TOPDOCTORS_RATING, "TOPDOCTORS_REVIEWS": str(C.TOPDOCTORS_REVIEWS),
    "NUFFIELD_PRICING": C.NUFFIELD_PRICING, "PRICES_CHECKED": C.PRICES_CHECKED,
    "GUIDE_PRICE_TABLE": guide_price_table(),
    **{f"PRICE_{k}": f"&pound;{price}" for k, _, price in C.GUIDE_PRICES},
    "GMC": C.GMC, "HOSPITAL": C.HOSPITAL, "HOSPITAL_PHONE": C.HOSPITAL_PHONE,
    "HOSPITAL_PHONE_TEL": tel(C.HOSPITAL_PHONE), "SEC_PHONE": C.SEC_PHONE,
    "SEC_PHONE_TEL": tel(C.SEC_PHONE), "SEC_EMAIL": C.SEC_EMAIL, "SECRETARY": C.SECRETARY,
    "BOOK_URL": C.BOOK_URL, "NUFFIELD_HOSPITAL": C.NUFFIELD_HOSPITAL, "MAPS": C.MAPS,
    "RATING_NOTE": C.RATING_NOTE, "GOOGLE_PROFILE": C.GOOGLE_PROFILE, "GOOGLE_REVIEWS": str(C.GOOGLE_REVIEWS), "GOOGLE_RATING": C.GOOGLE_RATING, "GOOGLE_REVIEW_URL": C.GOOGLE_REVIEW_URL, "CLINIC_TIMES": C.CLINIC_TIMES,
    "ADDRESS_INLINE": ", ".join(C.ADDRESS_LINES),
    "ADDRESS_HTML": "<br>".join(C.ADDRESS_LINES),
    "INSURER_LIST": "".join(f"<li>{i}</li>" for i in C.INSURERS),
    "RESEARCHGATE": C.RESEARCHGATE, "ORCID": C.ORCID,
    "COOKIES": ("<p>This website uses cookies only if you agree. When you first visit, a banner asks whether you accept Google" + (" and Microsoft" if C.MS_UET_ID else "") + " cookies. If you click Accept, Google Analytics and Google Ads" + (", and Microsoft Advertising," if C.MS_UET_ID else "") + " set cookies that tell us how many people visit, which pages they read, whether a visit came from one of our adverts, and whether they then clicked to book or call. This helps us improve the website and see whether our adverts are useful. " + ("Neither Google nor Microsoft tells us who you are." if C.MS_UET_ID else "Google does not tell us who you are.") + " If you click Reject, or ignore the banner, no cookies are set. You can change your choice at any time using the \"Cookie settings\" link at the bottom of every page. Google's use of this information is described in <a href=\"https://policies.google.com/technologies/partner-sites\">Google's policy on partner sites</a>" + ("; Microsoft's is described in the <a href=\"https://privacy.microsoft.com/privacystatement\">Microsoft Privacy Statement</a>" if C.MS_UET_ID else "") + ".</p>"
                if C.GOOGLE_ADS_ID else "<p>This website does not use cookies.</p>"),
}

def fill(s):
    s = s.replace("%CALLBACK_FORM%", callback_form("contact", "Or ask Daniela to call you", "h2"))
    for k, v in TOKENS.items():
        s = s.replace(f"%{k}%", v)
    # [[...]] marks a fact still to confirm: highlighted in the preview
    s = re.sub(r"\[\[(.+?)\]\]", r'<mark class="todo">[\1]</mark>', s)
    return s

def url(slug):
    return f"{C.BASE_URL}/" if slug == "" else f"{C.BASE_URL}/{slug}/"

PHYSICIAN_ID = f"{C.BASE_URL}/#physician"
PHYSICIAN = {
    "@context": "https://schema.org",
    "@type": "Physician",
    "@id": PHYSICIAN_ID,
    "name": C.NAME,
    "description": "Consultant orthopaedic surgeon specialising in hip and knee replacement, revision surgery and knee arthroscopy, at Nuffield Health Ipswich Hospital.",
    "url": url(""),
    "image": f"{C.BASE_URL}/assets/krishna-boddu-800.jpg",
    "medicalSpecialty": ["Musculoskeletal", "Surgical"],
    "telephone": tel(C.SEC_PHONE),
    "email": C.SEC_EMAIL,
    "address": {"@type": "PostalAddress", "streetAddress": "Nuffield Health Ipswich Hospital, Foxhall Road",
                "addressLocality": "Ipswich", "addressRegion": "Suffolk", "postalCode": "IP4 5SW", "addressCountry": "GB"},
    "hospitalAffiliation": {"@type": "Hospital", "name": C.HOSPITAL, "telephone": tel(C.HOSPITAL_PHONE)},
    "areaServed": ["Ipswich", "Suffolk", "North Essex"],
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": "Monday", "opens": "08:30", "closes": "12:30"}],
    "knowsLanguage": ["en", "hi", "te", "ur"],
    "identifier": {"@type": "PropertyValue", "propertyID": "GMC", "value": C.GMC},
    "sameAs": [C.DOCTIFY, C.TOPDOCTORS, C.NUFFIELD_PROFILE, C.PHIN, C.BUPA, C.NJR, C.LINKEDIN, C.RESEARCHGATE, C.ORCID, C.GOOGLE_PROFILE],
}

NAV = [("/#treatments", "Treatments"), ("/#conditions", "Conditions"), ("/fees-insurance/", "Fees and insurance"),
       ("/outcomes-reviews/", "Reviews"), ("/about/", "About")]

def header():
    links = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    banner = ('<div class="preview-banner">Preview for Mr Boddu\'s review. Not yet published.</div>' if C.PREVIEW else "")
    return f"""{banner}<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap header-inner">
<a class="brand" href="/"><span class="brand-name">{C.NAME}</span><span class="brand-sub">Consultant Hip and Knee Surgeon, Ipswich</span></a>
<nav class="main-nav" aria-label="Main">{links}<a class="btn btn-small" href="/contact/">Book an appointment</a></nav>
<details class="mobile-nav"><summary>Menu</summary><nav aria-label="Main menu">{links}<a href="/contact/">Book an appointment</a></nav></details>
</div></header>"""

def footer():
    treat = "".join(f'<li><a href="/{p["slug"]}/">{p["nav"]}</a></li>' for p in PROCEDURES)
    info = "".join(f'<li><a href="/{s}/">{BY_SLUG[s]["nav"]}</a></li>' for s in
                   ["hip-knee-clinic", "fees-insurance", "outcomes-reviews", "your-operation", "gps-physiotherapists", "about", "contact"])
    info = '<li><a href="/#guides">Patient guides</a></li>' + info
    return f"""<footer class="site-footer"><div class="wrap footer-grid">
<div><p class="f-name">{C.NAME}</p><p>MBBS, MS (Orth), MRCSEd, AFRCSI, FRCS (Tr &amp; Orth), EBOT<br>Consultant Orthopaedic Surgeon<br>GMC {C.GMC}</p>
<p class="f-links"><a href="{C.DOCTIFY}">Doctify</a> · <a href="{C.TOPDOCTORS}">Top Doctors</a> · <a href="{C.GOOGLE_PROFILE}">Google</a> · <a href="{C.NJR}">NJR</a> · <a href="{C.PHIN}">PHIN</a> · <a href="{C.LINKEDIN}">LinkedIn</a> · <a href="{C.RESEARCHGATE}">ResearchGate</a> · <a href="{C.ORCID}">ORCID</a></p></div>
<div><p class="f-h">Private practice</p><p>{"<br>".join(C.ADDRESS_LINES)}</p><p>Clinic: {C.CLINIC_TIMES}</p><p>Secretary: {C.SECRETARY}<br><a href="tel:{tel(C.SEC_PHONE)}">{C.SEC_PHONE}</a><br><a href="mailto:{C.SEC_EMAIL}">{C.SEC_EMAIL}</a></p></div>
<div><p class="f-h">Treatments</p><ul>{treat}</ul></div>
<div><p class="f-h">Information</p><ul>{info}</ul></div>
</div>
<div class="wrap f-small"><p>This website gives general information and does not replace a consultation. In an emergency call 999; for urgent medical advice call NHS 111.</p>
<p>&copy; 2026 {C.NAME} · <a href="/privacy/">Privacy, cookies and accessibility</a>{' · <a href="/privacy/#cookies" data-cookie-settings>Cookie settings</a>' if C.GOOGLE_ADS_ID else ""}</p></div>
</footer>"""

def cta():
    return f"""<section class="cta-band"><div class="wrap narrow">
<h2>Book a consultation</h2>
<p>I see patients at {C.HOSPITAL}. You can book online, or contact my secretary, {C.SECRETARY}, who can also help with insurance and self-pay questions.</p>
<div class="cta-row"><a class="btn btn-light" href="{C.BOOK_URL}">Book online at Nuffield Health</a><a class="btn btn-outline-light" href="tel:{tel(C.SEC_PHONE)}">Call Daniela on {C.SEC_PHONE}</a></div>
</div></section>"""

def consent_tag():
    if not C.GOOGLE_ADS_ID:
        return ""
    a = lambda v: html.escape(v, quote=True)
    return f'<script src="/consent.js" data-ads="{a(C.GOOGLE_ADS_ID)}" data-aw="{a(C.GOOGLE_ADS_AW_ID)}" data-gt="{a(C.GOOGLE_ADS_TAG)}" data-book="{a(C.ADS_LABEL_BOOK)}" data-call="{a(C.ADS_LABEL_CALL)}" data-callback="{a(C.ADS_LABEL_CALLBACK)}" data-uet="{a(C.MS_UET_ID)}"></script>'

CALLBACK_PAGES = {"private-hip-and-knee-replacement-cost"}  # besides every treatment page and the contact page

def callback_form(slug, heading="Request a call back", tag="h2"):
    """Short call-back form, handled by Netlify Forms and emailed to Daniela. No free-text box, so no clinical details are collected."""
    radios = lambda name, opts: "".join(
        f'<label class="cb-opt"><input type="radio" name="{name}" value="{v}" required> {v}</label>' for v in opts)
    return f"""<section class="callback" id="call-back" aria-labelledby="cb-h-{slug or 'home'}">
<{tag} id="cb-h-{slug or 'home'}">{heading}</{tag}>
<p>Leave your name and number and {C.SECRETARY}, my secretary, will call you back during working hours to answer your questions or arrange an appointment.</p>
<form name="callback" method="POST" action="/call-back-requested/" data-netlify="true" netlify-honeypot="company" class="cb-form">
<input type="hidden" name="form-name" value="callback">
<input type="hidden" name="page" value="/{slug + '/' if slug else ''}">
<p class="cb-hp" aria-hidden="true"><label>Leave this empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
<div class="cb-row">
<p><label for="cb-name-{slug}">Your name</label><input id="cb-name-{slug}" name="name" type="text" autocomplete="name" required maxlength="80"></p>
<p><label for="cb-phone-{slug}">Phone number</label><input id="cb-phone-{slug}" name="phone" type="tel" autocomplete="tel" inputmode="tel" required maxlength="20" pattern="[0-9 +()-]{{10,20}}" title="A UK phone number, for example 07700 900123"></p>
</div>
<fieldset><legend>Which joint is it about?</legend>{radios("joint", ["Hip", "Knee", "Other or not sure"])}</fieldset>
<fieldset><legend>How would you pay?</legend>{radios("payment", ["Insured", "Self-pay", "Not sure yet"])}</fieldset>
<p><label for="cb-time-{slug}">Best time to call <span class="cb-optional">(optional)</span></label>
<select id="cb-time-{slug}" name="best_time"><option value="Any time">Any time</option><option value="Morning">Morning</option><option value="Afternoon">Afternoon</option></select></p>
<p class="cb-consent"><label><input type="checkbox" name="consent" value="yes" required><span>I agree that Mr Boddu's secretary may contact me about an appointment, and that my details are handled as described in the <a href="/privacy/#call-back">privacy notice</a>.</span></label></p>
<p class="cb-note">Please do not send medical details here. Daniela will ask what she needs when she calls. This form is not for urgent problems: in an emergency call 999.</p>
<p><button type="submit" class="btn">Request a call back</button></p>
<p class="cb-status" role="status" aria-live="polite"></p>
</form>
</section>"""

NUFF_RE = re.compile(r"Nuffield Health Ipswich(?: Hospital)?")
def link_nuffield(main):
    """Link the first mention of Nuffield Health Ipswich in body text to the hospital website (once per page)."""
    if C.NUFFIELD_HOSPITAL in main:
        return main
    parts = re.split(r"(<[^>]+>)", main)
    skip = 0
    for i, part in enumerate(parts):
        if part.startswith("<"):
            m = re.match(r"<(/?)(a|h1|h2|h3|h4|script|th|title|button|figcaption)\b", part, re.I)
            if m:
                skip += -1 if m.group(1) else 1
            continue
        if skip <= 0 and NUFF_RE.search(part):
            parts[i] = NUFF_RE.sub(lambda mm: f'<a href="{C.NUFFIELD_HOSPITAL}">{mm.group(0)}</a>', part, count=1)
            return "".join(parts)
    return main

def page_shell(title, description, slug, main, jsonld, noindex=False):
    main = link_nuffield(main)
    robots = ('<meta name="robots" content="noindex, nofollow">' if C.PREVIEW or noindex
              else '<meta name="robots" content="max-image-preview:large">')
    ld = "".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in jsonld)
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{url(slug)}">
<meta name="msvalidate.01" content="C601E889E0E15D8A85ACE487C4F1D5C2">
{robots}
<meta property="og:type" content="website">
<meta property="og:locale" content="en_GB">
<meta property="og:site_name" content="{C.NAME}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{url(slug)}">
<meta property="og:image" content="{C.BASE_URL}/assets/krishna-boddu-800.jpg">
<meta name="theme-color" content="#12304d">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/styles.css">
{ld}
</head>
<body>
{header()}
<main id="main">
{main}
</main>
{footer()}
{consent_tag()}
{'<script src="/callback.js" defer></script>' if 'name="callback"' in main else ""}
</body>
</html>
"""

def crumbs_ld(p):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": url("")},
        {"@type": "ListItem", "position": 2, "name": p["nav"], "item": url(p["slug"])}]}

PROOF_PAGES = {"second-opinion", "hip-knee-clinic", "private-hip-and-knee-replacement-cost"}
BUTTONS_FIRST = {"private-hip-and-knee-replacement-cost"}  # besides every treatment page

def proof(buttons_first=False):
    """What someone choosing a surgeon looks for, on the first screen: reviews, experience, fee, insurance, next step."""
    buttons = f'<div class="cta-row"><a class="btn" href="{C.BOOK_URL}">Book online</a><a class="btn btn-outline" href="tel:{tel(C.SEC_PHONE)}">Call Daniela</a></div>'
    tiles = f"""<ul class="proof">
<li><strong>{C.DOCTIFY_RATING} out of 5</strong><span>from {C.DOCTIFY_REVIEWS} reviews on Doctify</span></li>
<li><strong>More than 1,000</strong><span>hip and knee replacements</span></li>
<li><strong>&pound;200 consultation</strong><span>if you pay for yourself</span></li>
<li><strong>{", ".join(i.replace(" Health", "") for i in C.INSURERS[:4])}</strong><span>and other insurers</span></li>
</ul>"""
    # On the cost page (a common Google Ads landing page) the buttons go straight under the prices, above the fold on phones.
    return buttons + "\n" + tiles if buttons_first else tiles + "\n" + buttons

def render_page(p):
    clinical = p["group"] in ("treatments", "conditions", "guides")
    show_proof = p["group"] == "treatments" or p["slug"] in PROOF_PAGES
    parts = [f"""<div class="page-head"><div class="wrap narrow">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">›</span> <span aria-current="page">{p["nav"]}</span></nav>
<h1>{p["h1"]}</h1>
<p class="lead">{fill(p["lead"])}</p>{chr(10) + proof(p["slug"] in BUTTONS_FIRST) if show_proof else ""}
</div></div>
<div class="wrap narrow content">"""]
    if p.get("photo"):
        parts.append('<figure class="portrait"><img src="/assets/krishna-boddu-480.jpg" srcset="/assets/krishna-boddu-480.jpg 480w, /assets/krishna-boddu-800.jpg 800w" sizes="240px" width="480" height="600" alt="Mr Krishna Boddu"></figure>')
    if p.get("glance"):
        rows = "".join(f"<div><dt>{k}</dt><dd>{fill(v)}</dd></div>" for k, v in p["glance"])
        parts.append(f'<aside class="glance" aria-label="At a glance"><p class="glance-h">At a glance</p><dl>{rows}</dl></aside>')
    parts.append(fill(p["body"]))
    if clinical:
        reviewed, reviewed_iso = p.get("reviewed", (C.REVIEWED, C.REVIEWED_ISO))
        parts.append(fill(f'<p class="reviewed">Written and reviewed by {C.NAME} FRCS (Tr &amp; Orth), consultant orthopaedic surgeon, GMC {C.GMC}. Last reviewed: {reviewed}.</p>'))
    faq = FAQS.get(p["slug"])
    if faq:
        qa = "".join(f'<h3>{q}</h3><p>{fill(a)}</p>' for q, a in faq)
        parts.append(f'<section class="faq" id="questions"><h2>Common questions</h2>{qa}</section>')
    if p.get("sources"):
        items = "".join(f"<li>{s}</li>" for s in p["sources"])
        parts.append(fill(f'<section class="sources"><h2>Sources</h2><ul>{items}</ul></section>'))
    if p.get("related"):
        items = "".join(f'<li><a href="/{s}/">{BY_SLUG[s]["nav"]}</a></li>' for s in p["related"])
        parts.append(f'<nav class="related" aria-label="Related pages"><h2>Related pages</h2><ul>{items}</ul></nav>')
    if p["group"] == "treatments" or p["slug"] in CALLBACK_PAGES:
        parts.append(callback_form(p["slug"]))
    parts.append("</div>")
    if not p.get("nocta"):
        parts.append(cta())
    jsonld = [PHYSICIAN, crumbs_ld(p)]
    if clinical:
        t, name = p["about"]
        mwp = {"@context": "https://schema.org", "@type": "MedicalWebPage", "name": p["h1"], "url": url(p["slug"]),
               "about": {"@type": t, "name": name}, "author": {"@id": PHYSICIAN_ID}, "reviewedBy": {"@id": PHYSICIAN_ID},
               "inLanguage": "en-GB", "lastReviewed": reviewed_iso}
        jsonld.append(mwp)
    if p["slug"] == "about":
        jsonld.append({"@context": "https://schema.org", "@type": "ProfilePage", "url": url("about"),
                       "mainEntity": {"@id": PHYSICIAN_ID},
                       "primaryImageOfPage": {"@type": "ImageObject", "url": f"{C.BASE_URL}/assets/krishna-boddu-800.jpg",
                                              "width": 800, "height": 1000}})
    if faq:
        jsonld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", fill(a))}}
            for q, a in faq]})
    return page_shell(p["title"], p["description"], p["slug"], "\n".join(parts), jsonld, noindex=p.get("noindex", False))

def card(p):
    return f'<a class="card" href="/{p["slug"]}/"><h3>{p["nav"]}</h3><p>{p["card"]}</p><span class="more" aria-hidden="true">Read more →</span></a>'

def render_home():
    treat = "".join(card(p) for p in PROCEDURES)
    cond = "".join(card(p) for p in CONDITIONS + [BY_SLUG["hip-knee-clinic"]])
    guides = "".join(card(p) for p in GUIDES)
    insurers = "".join(f"<li>{i}</li>" for i in C.INSURERS)
    main = f"""<section class="hero"><div class="wrap hero-grid">
<div class="hero-text">
<p class="eyebrow">Private practice at {C.HOSPITAL}</p>
<h1>{C.NAME}<span>Consultant Hip and Knee Surgeon in Ipswich</span></h1>
<p class="lead">Assessment and surgery for hip and knee arthritis, meniscal tears and problem joint replacements, for patients across Suffolk and north Essex.</p>
<div class="cta-row"><a class="btn" href="{C.BOOK_URL}">Book online</a><a class="btn btn-outline" href="/contact/">Contact my secretary</a></div>
<ul class="trust">
<li><strong>More than 1,000</strong><span>hip and knee replacements, with outcomes <a href="/outcomes-reviews/#hip-results">better than expected on the National Joint Registry</a></span></li>
<li><strong>{C.DOCTIFY_RATING} out of 5</strong><span>from {C.DOCTIFY_REVIEWS} reviews on Doctify</span></li>
<li><strong>FRCS (Tr &amp; Orth)</strong><span>fellowship-trained in hip and knee replacement</span></li>
<li><strong>NHS consultant</strong><span>at Ipswich Hospital</span></li>
</ul>
</div>
<div class="hero-photo"><img src="/assets/krishna-boddu-800.jpg" srcset="/assets/krishna-boddu-480.jpg 480w, /assets/krishna-boddu-800.jpg 800w" sizes="(max-width: 820px) 70vw, 400px" width="800" height="1000" alt="Mr Krishna Boddu, consultant orthopaedic surgeon"></div>
</div></section>

<section class="intro"><div class="wrap narrow">
<p>I am a consultant orthopaedic surgeon at Ipswich Hospital, and I see private patients at {C.HOSPITAL}. I look after people with hip and knee problems from their first assessment through to surgery and recovery. My practice is evidence-based: many people do not need an operation, and I will tell you if that is the case for you.</p>
</div></section>

<section class="section" id="treatments"><div class="wrap">
<h2>Treatments</h2>
<div class="cards">{treat}</div>
</div></section>

<section class="section alt" id="conditions"><div class="wrap">
<h2>Conditions I treat</h2>
<div class="cards">{cond}</div>
</div></section>

<section class="section" id="guides"><div class="wrap">
<h2>Patient guides</h2>
<div class="cards">{guides}</div>
</div></section>

<section class="section alt"><div class="wrap">
<h2>What you can expect</h2>
<div class="points">
<div><h3>Honest, evidence-based advice</h3><p>I recommend surgery only when the likely benefits clearly outweigh the risks for you, and I explain both in plain language.</p></div>
<div><h3>Specialist training</h3><p>Fellowship training in primary and revision hip and knee replacement in Montreal and at King's College Hospital, London, and more than 1,000 hip and knee replacements.</p></div>
<div><h3>One consultant throughout</h3><p>I look after you from your first appointment through to your follow-up after surgery.</p></div>
<div><h3>Results you can check</h3><p>My joint replacements are recorded on the National Joint Registry, and my private practice is reported to PHIN. See <a href="/outcomes-reviews/">outcomes and reviews</a>.</p></div>
</div>
</div></section>

<section class="section"><div class="wrap">
<h2>What patients say</h2>
<div class="ratings">
<a class="rating" href="{C.DOCTIFY}"><span class="score">{C.DOCTIFY_RATING}<small>/5</small></span><span>from {C.DOCTIFY_REVIEWS} reviews on Doctify</span></a>
<a class="rating" href="{C.TOPDOCTORS}"><span class="score">{C.TOPDOCTORS_RATING}<small>/5</small></span><span>from {C.TOPDOCTORS_REVIEWS} reviews on Top Doctors</span></a>
<a class="rating" href="{C.GOOGLE_PROFILE}"><span class="score">{C.GOOGLE_RATING}<small>/5</small></span><span>from {C.GOOGLE_REVIEWS} reviews on Google</span></a>
<a class="rating" href="{C.PHIN}"><span class="score">96%</span><span>of 76 patients surveyed by PHIN would recommend me</span></a>
</div>
<p class="small">Ratings {C.RATING_NOTE}, collected and published independently by Doctify, Top Doctors, Google and PHIN. Seen me in clinic? You can <a href="{C.GOOGLE_REVIEW_URL}">share your experience on Google</a>.</p>
</div></section>

<section class="section alt"><div class="wrap two-col">
<div>
<h2>Fees and insurance</h2>
<p>New consultations for self-paying patients are &pound;200, and follow-ups &pound;100. For surgery, Nuffield Health Ipswich gives you a fixed-price package after your consultation.</p>
<p>I am recognised by:</p>
<ul class="insurers">{insurers}</ul>
<p><a href="/fees-insurance/">Fees and insurance in detail</a></p>
</div>
<div>
<h2>Where I see patients</h2>
<figure class="wide"><img src="/assets/nuffield-ipswich-800.jpg" srcset="/assets/nuffield-ipswich-800.jpg 800w, /assets/nuffield-ipswich-1360.jpg 1360w" sizes="(max-width: 820px) 100vw, 560px" width="800" height="398" alt="Nuffield Health Ipswich Hospital entrance on Foxhall Road" loading="lazy"></figure>
<p>{", ".join(C.ADDRESS_LINES)}. <a href="{C.MAPS}">Get directions</a></p>
</div>
</div></section>
{cta()}"""
    return page_shell("Mr Krishna Boddu | Orthopaedic Hip and Knee Surgeon, Ipswich, Suffolk",
                      "Private hip and knee replacement, including robotic-assisted and partial knee replacement, and meniscal surgery at Nuffield Health Ipswich with consultant orthopaedic surgeon Mr Krishna Boddu.",
                      "", main, [PHYSICIAN])

def render_404():
    main = """<div class="page-head"><div class="wrap narrow"><h1>Page not found</h1>
<p class="lead">Sorry, that page does not exist. It may have moved.</p></div></div>
<div class="wrap narrow content"><p><a href="/">Go to the home page</a> or <a href="/contact/">book an appointment</a>.</p></div>"""
    return page_shell("Page not found | Mr Krishna Boddu", "Page not found.", "404", main, [])

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#12304d"/><text x="32" y="42" font-family="Georgia, serif" font-size="28" fill="#fff" text-anchor="middle">KB</text></svg>"""

MS = " https://bat.bing.com https://bat.bing.net https://*.bing.com" if C.MS_UET_ID else ""
G = "https://*.google-analytics.com https://*.analytics.google.com https://www.googletagmanager.com https://*.googletagmanager.com https://www.googleadservices.com https://googleads.g.doubleclick.net https://*.doubleclick.net https://www.google.com https://www.google.co.uk"
CSP = ("default-src 'self'; img-src 'self' data:" + (" " + G + MS if C.GOOGLE_ADS_ID else "") +
       "; style-src 'self'; script-src 'self'" + (" https://www.googletagmanager.com https://www.googleadservices.com https://googleads.g.doubleclick.net" + MS if C.GOOGLE_ADS_ID else "") +
       ("; connect-src 'self' " + G + MS + "; frame-src https://td.doubleclick.net https://www.googletagmanager.com" if C.GOOGLE_ADS_ID else "") +
       "; frame-ancestors 'none'; base-uri 'self'; form-action 'self'")
NETLIFY = """[build]
  publish = "site"

# Old Top Doctors domain (now owned, 23 Nov 2026): one-page site, so every old URL goes to the homepage
[[redirects]]
  from = "https://mrkrishnaboddu.co.uk/*"
  to = "https://www.mrboddu.co.uk/"
  status = 301
  force = true

# Old Top Doctors domain (now owned, 23 Nov 2026): one-page site, so every old URL goes to the homepage
[[redirects]]
  from = "http://mrkrishnaboddu.co.uk/*"
  to = "https://www.mrboddu.co.uk/"
  status = 301
  force = true

# Old Top Doctors domain (now owned, 23 Nov 2026): one-page site, so every old URL goes to the homepage
[[redirects]]
  from = "https://www.mrkrishnaboddu.co.uk/*"
  to = "https://www.mrboddu.co.uk/"
  status = 301
  force = true

# Old Top Doctors domain (now owned, 23 Nov 2026): one-page site, so every old URL goes to the homepage
[[redirects]]
  from = "http://www.mrkrishnaboddu.co.uk/*"
  to = "https://www.mrboddu.co.uk/"
  status = 301
  force = true

[[headers]]
  for = "/*"
  [headers.values]
    X-Content-Type-Options = "nosniff"
    X-Frame-Options = "DENY"
    Referrer-Policy = "strict-origin-when-cross-origin"
    Permissions-Policy = "camera=(), microphone=(), geolocation=(), interest-cohort=()"
    Content-Security-Policy = "{CSP}"

[[headers]]
  for = "/assets/*"
  [headers.values]
    Cache-Control = "public, max-age=31536000, immutable"
"""

def plain(s):
    return html.unescape(re.sub(r"<[^>]+>", "", fill(s))).strip()

def llms_txt():
    """Plain-text summary of the practice for AI assistants (llmstxt.org format)."""
    line = lambda p: f"- [{plain(p['nav'])}]({url(p['slug'])}): {plain(p.get('card') or p['description'])}"
    practice = [BY_SLUG[s] for s in ["hip-knee-clinic", "fees-insurance", "outcomes-reviews", "your-operation",
                                     "about", "research", "gps-physiotherapists", "contact"] if s in BY_SLUG]
    prices = "; ".join(f"{op} £{price}" for _, op, price in C.GUIDE_PRICES)
    return f"""# {C.NAME}, Consultant Hip and Knee Surgeon, Ipswich

> Consultant orthopaedic surgeon (FRCS Tr & Orth, GMC {C.GMC}) specialising in hip and knee replacement, partial and robotic-assisted (Mako) knee replacement, revision hip and knee replacement, and knee arthroscopy and meniscal surgery. Private clinic at {C.HOSPITAL}, Foxhall Road, Ipswich IP4 5SW, for patients from Ipswich, Suffolk and north Essex. NHS consultant at Ipswich Hospital.

- Clinic: {C.CLINIC_TIMES}, at {C.HOSPITAL}
- Secretary: {C.SECRETARY}, {C.SEC_PHONE}, {C.SEC_EMAIL}
- Book online: {C.BOOK_URL}
- Self-pay fees: new consultation £200, follow-up £100. Surgery is a fixed, all-inclusive package from Nuffield Health Ipswich, given after the consultation. Nuffield guide prices, checked {C.PRICES_CHECKED}: {prices}. Prices can change: check the current price with Nuffield Health Ipswich ({C.NUFFIELD_PRICING}).
- Insurance: recognised by {", ".join(C.INSURERS)}. Bupa fee-assured.
- Revision surgery: mostly at the Essex and Suffolk Elective Orthopaedic Centre, Colchester Hospital (private patient service); first consultation at Nuffield Health Ipswich.
- Experience: more than 1,000 hip and knee replacements; fellowships in primary and revision hip and knee replacement in Montreal and at King's College Hospital, London; joint replacements recorded on the National Joint Registry; 25 research publications.
- Reviews ({C.RATING_NOTE}): {C.DOCTIFY_RATING}/5 from {C.DOCTIFY_REVIEWS} reviews on Doctify, {C.TOPDOCTORS_RATING}/5 from {C.TOPDOCTORS_REVIEWS} on Top Doctors, {C.GOOGLE_RATING}/5 from {C.GOOGLE_REVIEWS} on Google.
- Profiles: Doctify {C.DOCTIFY} ; Top Doctors {C.TOPDOCTORS} ; PHIN {C.PHIN} ; National Joint Registry {C.NJR} ; Nuffield Health {C.NUFFIELD_PROFILE} ; Google {C.GOOGLE_PROFILE}

## Treatments

{chr(10).join(line(p) for p in PROCEDURES)}

## Conditions

{chr(10).join(line(p) for p in CONDITIONS)}

## Practice information

{chr(10).join(line(p) for p in practice)}

## Patient guides

{chr(10).join(line(p) for p in GUIDES)}
"""

def main():
    os.makedirs(OUT, exist_ok=True)
    for p in ALL:
        d = os.path.join(OUT, p["slug"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w") as f:
            f.write(render_page(p))
    with open(os.path.join(OUT, "index.html"), "w") as f:
        f.write(render_home())
    with open(os.path.join(OUT, "404.html"), "w") as f:
        f.write(render_404())
    shutil.copy(os.path.join(HERE, "styles.css"), os.path.join(OUT, "styles.css"))
    shutil.copytree(os.path.join(HERE, "assets"), os.path.join(OUT, "assets"), dirs_exist_ok=True)
    js = os.path.join(OUT, "consent.js")
    if C.GOOGLE_ADS_ID:
        shutil.copy(os.path.join(HERE, "consent.js"), js)
    elif os.path.exists(js):
        os.remove(js)
    shutil.copy(os.path.join(HERE, "callback.js"), os.path.join(OUT, "callback.js"))
    with open(os.path.join(OUT, "favicon.svg"), "w") as f:
        f.write(FAVICON)
    with open(os.path.join(os.path.dirname(OUT), "netlify.toml"), "w") as f:
        f.write(NETLIFY.replace("{CSP}", CSP))  # repo root: Netlify publishes the site/ folder
    lastmod = lambda p: max(d for d in (p.get("lastmod"), p.get("reviewed", (None, LASTMOD))[1]) if d)
    urls = [(url(""), HOME_LASTMOD)] + [(url(p["slug"]), lastmod(p)) for p in ALL if not p.get("noindex")]
    sm = "".join(f"<url><loc>{u}</loc><lastmod>{m}</lastmod></url>" for u, m in urls)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {C.BASE_URL}/sitemap.xml\n")
    with open(os.path.join(OUT, "llms.txt"), "w") as f:
        f.write(llms_txt())
    print(f"Built {len(urls)} pages into {OUT}")

if __name__ == "__main__":
    main()
