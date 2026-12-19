# Site-wide settings. Change these in one place.
PREVIEW = False  # True adds noindex and a preview banner (for drafts only)
BASE_URL = "https://www.mrboddu.co.uk"
NAME = "Mr Krishna Boddu"
POSTNOMINALS = "MBBS, MS (Orth), MRCSEd, AFRCSI, FRCS (Tr & Orth), EBOT"
GMC = "5206961"
HOSPITAL = "Nuffield Health Ipswich Hospital"
ADDRESS_LINES = ["Nuffield Health Ipswich Hospital", "Foxhall Road", "Ipswich", "IP4 5SW"]
HOSPITAL_PHONE = "01473 279100"
SECRETARY = "Daniela Capaldo"
SEC_PHONE = "01473 279148"
SEC_EMAIL = "daniela.capaldo@nuffieldhealth.com"
BOOK_URL = "https://www.nuffieldhealth.com/consultants/mr-krishna-boddu#book"
NUFFIELD_PROFILE = "https://www.nuffieldhealth.com/consultants/mr-krishna-boddu"
NUFFIELD_HOSPITAL = "https://www.nuffieldhealth.com/hospitals/ipswich"
DOCTIFY = "https://www.doctify.com/uk/specialist/krishna-boddu"
TOPDOCTORS = "https://www.topdoctors.co.uk/doctor/krishna-boddu/"
PHIN = "https://phin.org.uk/profiles/consultants/mr-krishna-boddu--185866"
BUPA = "https://www.finder.bupa.co.uk/Consultant/view/299151/mr_krishna_boddu"
NJR = "https://surgeonprofile.njrcentre.org.uk/SurgeonProfile?gmccode=5206961"
MAPS = "https://www.google.com/maps/search/?api=1&query=Nuffield+Health+Ipswich+Hospital+Foxhall+Road+IP4+5SW"
INSURERS = ["Bupa", "AXA Health", "Aviva", "Vitality", "WPA", "Allianz", "Healix"]
RATING_NOTE = "as of December 2026"
# Review scores shown on the site: refresh monthly with the Google count below
DOCTIFY_RATING = "4.96"
DOCTIFY_REVIEWS = 126
TOPDOCTORS_RATING = "5.0"
TOPDOCTORS_REVIEWS = 36
# Nuffield Health Ipswich self-pay guide prices (from NUFFIELD_PRICING). Recheck monthly.
NUFFIELD_PRICING = "https://www.nuffieldhealth.com/hospitals/ipswich/pricing"
GUIDE_PRICES = [  # (token suffix, operation, price in pounds)
    ("HIP", "Hip replacement", "18,503"),
    ("KNEE", "Knee replacement", "19,266"),
    ("PKR", "Partial (unicompartmental) knee replacement", "17,882"),
    ("SCOPE", "Knee arthroscopy (keyhole surgery)", "5,125"),
]
PRICES_CHECKED = "1 December 2026"
LINKEDIN = "https://www.linkedin.com/in/bodduk"
ORCID = "https://orcid.org/0000-0003-2553-8301"
RESEARCHGATE = "https://www.researchgate.net/profile/Krishna-Boddu"
GOOGLE_PROFILE = "https://maps.google.com/?cid=11382432351318201432"
GOOGLE_REVIEWS = 27
GOOGLE_RATING = "5.0"
GOOGLE_REVIEW_URL = "https://g.page/r/CVhUPLTqhfadEAI/review"
CLINIC_TIMES = "Monday, 8.30am to 12.30pm, and some Friday mornings"
REVIEWED = "1 November 2026"  # date Mr Boddu approved the clinical pages
REVIEWED_ISO = "2026-11-01"
# Google tag ID (Google Analytics "G-..." or Ads "AW-..."). Empty = no tag, no banner, cookie-free site.
GOOGLE_ADS_ID = "G-3SSR5WV2NC"
# Google Ads tag ID ("AW-..."), loaded on every page alongside GA4 after cookie Accept. Empty = GA4 only.
GOOGLE_ADS_AW_ID = "AW-18464347735"
# The Google tag Google Ads created for that conversion ("GTM-..."), loaded on every page after cookie Accept. Empty = off.
GOOGLE_ADS_TAG = ""  # was GTM-TJV8BBTX; not needed, the AW- config above loads the same Google Ads tag
# Google Ads conversion labels (need an AW- ID above; the part after the "/" in send_to). GA4 events are still sent as well.
ADS_LABEL_BOOK = "2mB8CPC_ts8dENesvuRE"   # click on "Book online"
ADS_LABEL_CALL = ""   # click on a phone number
ADS_LABEL_CALLBACK = ""   # call-back form sent (empty = GA4 event callback_request only, which can be imported into Google Ads)
# Microsoft Advertising UET tag ID. Loads only after cookie Accept, like the Google tag. Empty = off.
MS_UET_ID = "97293943"
