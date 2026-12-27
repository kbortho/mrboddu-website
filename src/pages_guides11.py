# Patient guides, eleventh batch (drafted 27 December 2026): ideas from national competitor sites,
# chosen by Mr Boddu on 27 Dec. Items in double square brackets are for Mr Boddu to confirm and must be
# unmarked before publishing.

from pages_procedures import NICE_157, NICE_226, WILSON, RACER_KNEE, NJR_REPORTS
from pages_guides2 import NHS_SCIATICA
from pages_guides6 import LEAP
from pages_guides8 import ESCAPE
from pages_guides10 import KISE_16, NHS_KNEE_PAIN, NHS_HIP_PAIN
from pages_guides import KORFITSEN
from pages_guides8 import NJR_SURGEON

REVIEWED12 = ("27 December 2026", "2026-12-27")

CROSSLEY_16 = '<a href="https://doi.org/10.1136/bjsports-2016-096268">Crossley KM, van Middelkoop M, Callaghan MJ et al. 2016 Patellofemoral pain consensus statement from the 4th International Patellofemoral Pain Research Retreat, Manchester. Part 2: recommended physical interventions (exercise, taping, bracing, foot orthoses and combined interventions). Br J Sports Med 2016;50:844&ndash;52.</a>'
BASS_STENOSIS = '<a href="https://www.spinesurgeons.ac.uk/Spinal-Stenosis">British Association of Spine Surgeons: Spinal stenosis.</a>'
NICE_197 = '<a href="https://www.nice.org.uk/guidance/ng197">NICE guideline NG197: Shared decision making (2021).</a>'
PHIN_SITE = '<a href="https://www.phin.org.uk/">Private Healthcare Information Network (PHIN): consultant and hospital information.</a>'

URGENT_HIP = """<div class="callout warn"><p><strong>Get urgent medical advice</strong> if hip pain comes with a fever or feeling very unwell, follows a fall and you cannot put weight on the leg, or comes with new numbness around your bottom or problems passing urine. In an emergency, call 999.</p></div>"""
URGENT_KNEE = """<div class="callout warn"><p><strong>Get urgent medical advice</strong> if your knee is hot, red and swollen with a fever, you cannot put any weight on it after an injury, or your calf is swollen and painful. In an emergency, call 999.</p></div>"""

GUIDES11 = [
{
"slug": "hip-pain-when-walking",
"nav": "Hip pain when walking",
"group": "guides",
"card": "The common causes of hip pain when you walk, how to tell them apart, and when to see a specialist.",
"title": "Hip Pain When Walking: Causes and When to See a Specialist | Mr Krishna Boddu",
"description": "Why does my hip hurt when I walk? The common causes (hip arthritis, outer hip tendon pain, back problems), how to tell them apart, what helps, and when to see a hip specialist. Mr Krishna Boddu, Ipswich, Suffolk.",
"h1": "Hip pain when walking: causes and when to see a specialist",
"lead": "Pain in the hip when you walk is not something you just have to accept. It usually has one of a few causes, and where you feel the pain is the best clue to which one it is.",
"about": ("MedicalCondition", "Hip pain"),
"reviewed": REVIEWED12,
"body": """
<h2>The short answer</h2>
<ul>
<li><strong>Pain in the groin</strong>, with stiffness and a limp, that gets worse the further you walk, is typical of <strong>hip arthritis</strong>.</li>
<li><strong>Pain on the outside of the hip</strong>, tender to press, is usually <strong>irritated tendons</strong> over the bony point of the hip. It often settles with exercise.</li>
<li><strong>Pain in the buttock or down the leg</strong> that eases when you sit or lean forward often comes from the <strong>lower back</strong>.</li>
<li>If walking is getting shorter, the pain wakes you at night, or simple measures have not helped after 6 to 8 weeks, it is worth having your hip checked.</li>
</ul>

<h2>Common causes</h2>
<div class="table-scroll"><table>
<thead><tr><th scope="col">Cause</th><th scope="col">Where it hurts</th><th scope="col">Typical features</th></tr></thead>
<tbody>
<tr><th scope="row">Hip arthritis</th><td>The groin, sometimes the front of the thigh or the knee</td><td>Pain and stiffness that build up as you walk. A limp. Stiff after sitting. Difficulty with socks and shoes. Most common over 50.</td></tr>
<tr><th scope="row">Outer hip tendon pain (greater trochanteric pain syndrome)</th><td>The outside of the hip</td><td>Tender to press on the bony point of the hip. Worse on stairs, slopes and lying on that side. Most common in women over 40.</td></tr>
<tr><th scope="row">Narrowing in the lower back (spinal stenosis)</th><td>The buttock, the back of the thigh, sometimes both legs</td><td>Heavy, aching or tingling legs after walking a certain distance, which ease when you sit down or lean forward, for example on a shopping trolley.</td></tr>
<tr><th scope="row">Hip impingement or a labral tear</th><td>The groin</td><td>Usually in younger, active adults. A sharp or catching pain with twisting, deep bending or long sitting.</td></tr>
<tr><th scope="row">Poor circulation to the leg</th><td>Usually the calf, sometimes the buttock</td><td>A cramping pain after a set distance that eases within a few minutes of standing still. More likely in smokers and people with diabetes. Your GP can check this.</td></tr>
</tbody>
</table></div>
<p>It is common to have more than one cause, for example hip arthritis and a back problem together. See <a href="/hip-pain-or-back-pain/">is it hip pain or back pain?</a></p>

<h2>What helps</h2>
<ul>
<li><strong>Keep walking, but pace it.</strong> Shorter, more frequent walks are usually easier than one long one.</li>
<li><strong>Use a walking stick in the opposite hand</strong> to the painful hip. This takes some of the load off the joint.</li>
<li><strong>Exercise.</strong> Strengthening the muscles around the hip helps both arthritis and outer hip tendon pain. A physiotherapist can tailor a programme for you.</li>
<li><strong>Lose weight</strong> if you are overweight. National guidance (NICE) recommends exercise and weight loss as first treatments for arthritis.</li>
<li><strong>Painkillers</strong>, such as paracetamol or an anti-inflammatory if it is safe for you, can help you stay active. Ask your GP or pharmacist.</li>
</ul>

<h2>When to see a hip specialist</h2>
<ul>
<li>The distance you can walk is getting shorter.</li>
<li>You are limping, or the pain wakes you at night.</li>
<li>Exercise and painkillers have not helped after 6 to 8 weeks.</li>
<li>You are not sure whether the pain is coming from the hip or the back.</li>
</ul>
<p>An examination and an X-ray usually show the cause. At my clinic at Nuffield Health Ipswich, an X-ray can usually be arranged at the same visit. If it is arthritis and it is limiting your life despite other treatments, we can talk about whether a <a href="/hip-replacement/">hip replacement</a> is right for you. See <a href="/signs-you-need-a-hip-replacement/">signs you may need a hip replacement</a>.</p>
""" + URGENT_HIP,
"sources": [NICE_226, LEAP, BASS_STENOSIS, NHS_HIP_PAIN],
"related": ["hip-pain-at-night", "pain-on-the-outside-of-the-hip", "hip-pain-or-back-pain", "hip-arthritis", "signs-you-need-a-hip-replacement"],
},
{
"slug": "knee-pain-when-bending-or-on-stairs",
"nav": "Knee pain when bending or on stairs",
"group": "guides",
"card": "Why your knee hurts when you bend it, squat or use the stairs, the common causes and what helps.",
"title": "Knee Pain When Bending or Going Up and Down Stairs: Causes and What Helps | Mr Krishna Boddu",
"description": "Why does my knee hurt when I bend it or go up and down stairs? The common causes (kneecap pain, knee arthritis, meniscal tear), how to tell them apart, what helps, and when to see a knee specialist. Mr Krishna Boddu, Ipswich, Suffolk.",
"h1": "Knee pain when bending or on stairs",
"lead": "Bending the knee, squatting and using stairs put the most load through the knee, so they are often the first things to hurt. Where the pain is, and your age, usually point to the cause.",
"about": ("MedicalCondition", "Knee pain"),
"reviewed": REVIEWED12,
"body": """
<h2>The short answer</h2>
<ul>
<li><strong>Pain at the front of the knee</strong>, around or behind the kneecap, that is worse going down stairs, squatting or after sitting for a long time, usually comes from the <strong>kneecap joint</strong>. In younger people this is often patellofemoral pain; in older people it may be arthritis behind the kneecap.</li>
<li><strong>Pain on the inside or outside of the knee</strong> on deep bending or twisting, sometimes with catching, can be a <strong>meniscal (cartilage) tear</strong>.</li>
<li><strong>Pain with stiffness and swelling</strong>, worse after rest and on stairs, is typical of <strong>knee arthritis</strong>.</li>
<li>Most of these improve with the right exercises. A knee that locks and will not straighten should be checked promptly.</li>
</ul>

<h2>Common causes</h2>
<div class="table-scroll"><table>
<thead><tr><th scope="col">Cause</th><th scope="col">Where it hurts</th><th scope="col">Typical features</th></tr></thead>
<tbody>
<tr><th scope="row">Patellofemoral (kneecap) pain</th><td>Around or behind the kneecap</td><td>Worse going down stairs, squatting, kneeling, running and after sitting for a long time. Most common in teenagers and adults under 40. The X-ray is usually normal.</td></tr>
<tr><th scope="row">Arthritis behind the kneecap or in the whole knee</th><td>The front, inside or whole knee</td><td>Stiffness after rest, swelling, grinding, pain on stairs and getting out of a chair. Most common over 50.</td></tr>
<tr><th scope="row">Meniscal (cartilage) tear</th><td>The inner or outer side of the knee</td><td>Pain on deep bending, squatting or twisting. Sometimes catching, swelling or locking. Can follow a twist, or come on gradually with age.</td></tr>
<tr><th scope="row">Patellar tendon pain</th><td>Just below the kneecap</td><td>Worse with jumping, running and stairs. More common in active people.</td></tr>
</tbody>
</table></div>
<p>See also <a href="/pain-on-the-inside-of-the-knee/">pain on the inside of the knee</a> and <a href="/knee-arthritis-or-meniscal-tear/">is it arthritis or a meniscal tear?</a></p>

<h2>What helps</h2>
<ul>
<li><strong>Exercise is the main treatment.</strong> For kneecap pain, an expert consensus recommends exercises that strengthen both the hip and the knee muscles. For arthritis, national guidance (NICE) recommends exercise as a first treatment. A physiotherapist can tailor a programme for you.</li>
<li><strong>Adjust, rather than stop, activity.</strong> Reduce deep squats, kneeling and long runs for a while. Take stairs one step at a time if you need to: lead up with the good leg, and down with the painful one.</li>
<li><strong>Lose weight</strong> if you are overweight. Every step on the stairs puts several times your body weight through the knee.</li>
<li><strong>Painkillers</strong>, such as an anti-inflammatory gel if it is safe for you, can help you keep exercising.</li>
</ul>

<h2>When to see a knee specialist</h2>
<ul>
<li>Your knee locks, gives way or will not straighten fully.</li>
<li>It swells after activity.</li>
<li>The pain has not improved after 6 to 8 weeks of exercises.</li>
<li>Pain on stairs or getting out of a chair is limiting your daily life.</li>
</ul>
<p>An examination and an X-ray usually show the cause. At my clinic at Nuffield Health Ipswich, an X-ray can usually be arranged at the same visit. Most people do not need surgery. If arthritis is limiting your life despite other treatments, we can talk about whether a <a href="/partial-knee-replacement/">partial</a> or <a href="/knee-replacement/">total knee replacement</a> is right for you.</p>
""" + URGENT_KNEE,
"sources": [CROSSLEY_16, NICE_226, KISE_16, NHS_KNEE_PAIN],
"related": ["pain-on-the-inside-of-the-knee", "knee-arthritis-or-meniscal-tear", "knee-arthritis-treatment-without-surgery", "can-a-torn-meniscus-heal-without-surgery", "knee-arthritis"],
},
{
"slug": "questions-to-ask-before-a-hip-replacement",
"nav": "10 questions to ask before a hip replacement",
"group": "guides",
"card": "Ten questions worth asking your surgeon before a hip replacement, with my answers.",
"title": "10 Questions to Ask Your Surgeon Before a Hip Replacement | Mr Krishna Boddu",
"description": "The ten most useful questions to ask your surgeon before a hip replacement, about timing, experience, the approach, the implant, risks, recovery and cost, with Mr Krishna Boddu's answers. Hip surgeon, Ipswich, Suffolk.",
"h1": "10 questions to ask your surgeon before a hip replacement",
"lead": "A hip replacement is a big decision, and a good surgeon will welcome your questions. These are the ten I think are most worth asking, with how I answer them for my own patients.",
"about": ("MedicalProcedure", "Hip replacement"),
"reviewed": REVIEWED12,
"body": """
<p>You may want to print this page or write down your own questions before your appointment. Bringing someone with you also helps. National guidance (NICE) says decisions about surgery should be shared between you and your surgeon, based on what matters most to you.</p>

<h2>1. Is a hip replacement right for me now, and what happens if I wait?</h2>
<p>The right time is when arthritis is having a real effect on your life and other treatments are no longer enough. For most people, waiting does not make the operation less successful, so you can decide when you feel ready. See <a href="/signs-you-need-a-hip-replacement/">signs you may need a hip replacement</a>.</p>

<h2>2. What else could I try first?</h2>
<p>Exercise, weight loss if needed, and painkillers help many people. A steroid injection can give short-term relief. If surgery is not the right step yet, I will tell you. See <a href="/can-i-avoid-a-hip-or-knee-replacement/">can I avoid a joint replacement?</a></p>

<h2>3. How many hip replacements do you do, and where can I see your results?</h2>
<p>I have done more than 1,000 hip and knee replacements. Every joint replacement in the UK is recorded on the National Joint Registry, and you can look up any surgeon's results on its public surgeon profile. My private practice is also reported to PHIN. See <a href="/outcomes-reviews/">outcomes and reviews</a>.</p>

<h2>4. Which approach will you use, and why?</h2>
<p>I use a small-incision anterolateral approach. Research shows no approach gives a better result beyond about 3 months, so the most important thing is that the surgeon uses an approach they do routinely. See <a href="/anterior-or-posterior-approach-hip-replacement/">which approach for a hip replacement?</a></p>

<h2>5. Which implant will I have, and how long will it last?</h2>
<p>I usually use an uncemented cup with a ceramic head on a highly cross-linked plastic liner. The stem is uncemented if the bone is good, or cemented if not. National Joint Registry data for the implants I use show that about 96 in 100 last more than 15 to 20 years. See <a href="/which-hip-replacement-implant/">which hip replacement implant is best?</a></p>

<h2>6. What are the main risks for someone like me?</h2>
<p>The general risks include infection (about 1 in 100), blood clots, a difference in leg length, dislocation and a fracture around the implant. Your own risks depend on your health, and I will go through them with you. See <a href="/risks-of-hip-and-knee-replacement/">risks of hip and knee replacement</a>.</p>

<h2>7. What anaesthetic will I have?</h2>
<p>Most people have a spinal anaesthetic, sometimes with sedation, which helps early recovery. The anaesthetist will discuss the options with you. See <a href="/anaesthetic-and-day-of-hip-or-knee-replacement/">the anaesthetic and the day of surgery</a>.</p>

<h2>8. How long will I be in hospital, and what will recovery be like?</h2>
<p>Most people stay 1 to 2 nights and walk with help on the day of surgery. Expect to use a walking aid for about 4 to 8 weeks. Most of my patients do not need strict hip precautions. Most people can drive again after about 6 weeks. See <a href="/hip-replacement-recovery/">hip replacement recovery</a>.</p>

<h2>9. What follow-up will I have, and who do I call if I am worried?</h2>
<p>At about 2 weeks, a nurse at the hospital checks your wound. I see you again at about 6 weeks to check your progress. If you are worried at any time, call my secretary, %SECRETARY%, on <a href="tel:%SEC_PHONE_TEL%">%SEC_PHONE%</a>, or the hospital ward out of hours.</p>

<h2>10. What will it cost, and what is included?</h2>
<p>If you are insured, check with your insurer that they will cover the operation. If you are paying for yourself, Nuffield Health Ipswich gives you a fixed, all-inclusive price before you decide. See <a href="/private-hip-and-knee-replacement-cost/">how much does a private hip replacement cost?</a></p>

<h2>Questions to ask yourself</h2>
<ul>
<li>What do I most want to get back to doing?</li>
<li>Is there help at home for the first couple of weeks? See <a href="/help-at-home-after-hip-or-knee-replacement/">help at home after a joint replacement</a>.</li>
<li>Am I ready to do the exercises that make the operation a success?</li>
</ul>
<p>There is no pressure to decide at your first appointment. Many people go away and think about it.</p>
""",
"sources": [NICE_197, NICE_157, NJR_SURGEON, PHIN_SITE, NJR_REPORTS, KORFITSEN],
"related": ["hip-replacement", "questions-to-ask-before-a-knee-replacement", "preparing-for-hip-or-knee-replacement", "risks-of-hip-and-knee-replacement", "which-hip-replacement-implant"],
},
{
"slug": "questions-to-ask-before-a-knee-replacement",
"nav": "10 questions to ask before a knee replacement",
"group": "guides",
"card": "Ten questions worth asking your surgeon before a knee replacement, with my answers.",
"title": "10 Questions to Ask Your Surgeon Before a Knee Replacement | Mr Krishna Boddu",
"description": "The ten most useful questions to ask your surgeon before a knee replacement, about partial or total, the implant, robotic surgery, risks, pain, recovery and cost, with Mr Krishna Boddu's answers. Knee surgeon, Ipswich, Suffolk.",
"h1": "10 questions to ask your surgeon before a knee replacement",
"lead": "A knee replacement is a big decision, and a good surgeon will welcome your questions. These are the ten I think are most worth asking, with how I answer them for my own patients.",
"about": ("MedicalProcedure", "Knee replacement"),
"reviewed": REVIEWED12,
"body": """
<p>You may want to print this page or write down your own questions before your appointment. Bringing someone with you also helps. National guidance (NICE) says decisions about surgery should be shared between you and your surgeon, based on what matters most to you.</p>

<h2>1. Is a knee replacement right for me now, and what happens if I wait?</h2>
<p>The right time is when arthritis is having a real effect on your life and other treatments are no longer enough. For most people, waiting does not make the operation less successful, so you can decide when you feel ready. See <a href="/when-to-have-a-hip-or-knee-replacement/">when is the right time for a knee or hip replacement?</a></p>

<h2>2. What else could I try first?</h2>
<p>Exercise, weight loss if needed, and painkillers help many people, and a steroid injection can give short-term relief. If surgery is not the right step yet, I will tell you. See <a href="/knee-arthritis-treatment-without-surgery/">knee arthritis treatment without surgery</a>.</p>

<h2>3. Could I have a partial knee replacement instead?</h2>
<p>If arthritis is in only one part of the knee and the ligaments are healthy, a partial knee replacement may be possible. A review of studies found that partial knees have fewer complications and a quicker recovery than total knees, but a higher chance of needing further surgery later. Most people go home the same day or the next. See <a href="/partial-vs-total-knee-replacement/">partial or total knee replacement?</a></p>

<h2>4. How many knee replacements do you do, and where can I see your results?</h2>
<p>I have done more than 1,000 hip and knee replacements. Every joint replacement in the UK is recorded on the National Joint Registry, and you can look up any surgeon's results on its public surgeon profile. My private practice is also reported to PHIN. See <a href="/outcomes-reviews/">outcomes and reviews</a>.</p>

<h2>5. Which implant will I have, and how long will it last?</h2>
<p>For a total knee, I usually use a cemented Triathlon knee. National Joint Registry data for it show that about 96 in 100 last more than 20 years. For a partial knee, about 91 in 100 last more than 15 years. See <a href="/what-are-knee-replacements-made-of/">what are knee replacements made of?</a></p>

<h2>6. Do I need robotic surgery?</h2>
<p>Large recent studies, including a UK trial, found no clear difference in results at one year between robotic and conventional knee replacement for routine cases. I am trained in Mako robotic surgery and use it only where it is appropriate. See <a href="/robotic-hip-and-knee-replacement/">robotic hip and knee replacement</a>.</p>

<h2>7. What are the main risks, and will my knee still hurt?</h2>
<p>The general risks include infection (about 1 in 100), blood clots and stiffness. Most people have much less pain after a knee replacement, but around 1 in 5 still have some pain or are not fully satisfied. I will help you weigh this up. See <a href="/risks-of-hip-and-knee-replacement/">risks of hip and knee replacement</a>.</p>

<h2>8. How will my pain be controlled?</h2>
<p>Most people have a spinal anaesthetic. During the operation I usually inject local anaesthetic around the knee, which helps for the first day. After that, you take regular painkillers, cutting down over the following weeks. See <a href="/pain-after-knee-replacement/">pain after a knee replacement</a>.</p>

<h2>9. How long will I be in hospital, and what will recovery be like?</h2>
<p>Most people stay 1 to 2 nights after a total knee replacement and walk with help on the day of surgery. Expect to use a walking aid for about 4 to 8 weeks, and we aim for the knee to bend to at least 90 degrees by about 6 weeks. Most people can drive again after about 6 weeks. At about 2 weeks, a nurse at the hospital checks your wound and removes the clips. I see you again at about 6 weeks. See <a href="/knee-replacement-recovery/">knee replacement recovery</a>.</p>

<h2>10. What will it cost, and what is included?</h2>
<p>If you are insured, check with your insurer that they will cover the operation. If you are paying for yourself, Nuffield Health Ipswich gives you a fixed, all-inclusive price before you decide. See <a href="/private-hip-and-knee-replacement-cost/">how much does a private knee replacement cost?</a></p>

<h2>Questions to ask yourself</h2>
<ul>
<li>What do I most want to get back to doing?</li>
<li>Is there help at home for the first couple of weeks? See <a href="/help-at-home-after-hip-or-knee-replacement/">help at home after a joint replacement</a>.</li>
<li>Am I ready to do the exercises? With a knee replacement, the exercises in the first 6 weeks make a big difference to the result.</li>
</ul>
<p>There is no pressure to decide at your first appointment. Many people go away and think about it.</p>
""",
"sources": [NICE_197, NICE_157, WILSON, RACER_KNEE, NJR_SURGEON, PHIN_SITE, NJR_REPORTS],
"related": ["knee-replacement", "questions-to-ask-before-a-hip-replacement", "partial-vs-total-knee-replacement", "preparing-for-hip-or-knee-replacement", "risks-of-hip-and-knee-replacement"],
},
]

REFERRAL_PAGES = [
{
"slug": "hip-and-knee-referral-guide",
"nav": "Hip and knee referral guide",
"group": "practice",
"title": "Hip and Knee Referral Guide for GPs and Physiotherapists | Mr Krishna Boddu, Ipswich",
"description": "A short guide for GPs and physiotherapists: when to refer hip and knee problems, what imaging helps, red flags, and how to refer privately to Mr Krishna Boddu at Nuffield Health Ipswich.",
"h1": "Hip and knee referral guide",
"lead": "A short guide for GPs and physiotherapists in Suffolk on when to refer adults with hip and knee problems, what imaging helps, and how to refer to me privately. You can print it or save it as a PDF.",
"nocta": True,
"body": """
<p class="print-hide"><a class="btn btn-outline" href="/assets/hip-and-knee-referral-guide.pdf">Download the printable PDF</a></p>

<h2>When to refer</h2>
<h3>Hip or knee osteoarthritis</h3>
<ul>
<li>Refer for a joint replacement assessment when symptoms have a substantial effect on quality of life and non-surgical treatment (exercise, weight loss, analgesia) has not helped enough, or is clearly not going to.</li>
<li>Following NICE guidance, please do not hold back a referral because of age, sex, smoking, weight or other conditions, or wait for a scoring tool. These affect the balance of benefits and risks, which I discuss with the patient. A BMI under 35 is generally desirable before surgery, and patients who would like help with weight loss can start before they are seen.</li>
<li>Arthritis in one compartment of the knee (often medial) may be suitable for a partial knee replacement.</li>
</ul>
<h3>Meniscal tears</h3>
<ul>
<li>A truly locked knee (cannot fully straighten) after a twisting injury: please refer promptly.</li>
<li>Degenerative tears in middle-aged and older adults without locking: a 12-week exercise programme first. Trials show results similar to surgery.</li>
<li>Younger patients with a traumatic tear: referral for assessment of repair.</li>
</ul>
<h3>Painful, stiff or unstable joint replacements</h3>
<ul>
<li>Wherever the original surgery was done. Please include the operation date and hospital if known.</li>
<li><strong>Suspected infection</strong> (new pain, wound problems, fever): please avoid starting antibiotics before discussion, if it is safe to wait, as they can hide the diagnosis. This does not apply to a clearly superficial wound infection. Refer urgently. <strong>If the patient is unwell</strong> (for example fever, rigors or signs of sepsis), please send them to the emergency department.</li>
</ul>

<h2>Imaging that helps</h2>
<ul>
<li>NICE advises that osteoarthritis can be diagnosed clinically, without imaging, in people aged 45 or over with typical activity-related joint pain and no morning stiffness or stiffness lasting under 30 minutes.</li>
<li>If you are requesting X-rays, these help most: <strong>hip:</strong> AP pelvis and a lateral of the affected hip; <strong>knee:</strong> standing (weight-bearing) AP and lateral, with a skyline view of the kneecap.</li>
<li>An MRI is not usually needed for suspected osteoarthritis. An X-ray can usually be done at the same visit at Nuffield Health Ipswich.</li>
</ul>

<h2>Red flags: use the usual urgent routes</h2>
<ul>
<li>Hot, swollen joint with fever (septic arthritis), or a suspected infected joint replacement in a patient who is unwell: send to the emergency department</li>
<li>Suspected fracture, or sudden inability to weight bear</li>
<li>Saddle numbness, bladder or bowel changes with back or leg pain (cauda equina)</li>
<li>Calf swelling or pain suggesting deep vein thrombosis</li>
<li>Night pain with weight loss or a history of cancer</li>
</ul>

<h2>How to refer to me privately</h2>
<ul>
<li><strong>Email or post</strong> a referral letter to my secretary, %SECRETARY%: <a href="mailto:%SEC_EMAIL%">%SEC_EMAIL%</a>, %ADDRESS_INLINE%.</li>
<li><strong>Phone</strong> Daniela on <a href="tel:%SEC_PHONE_TEL%">%SEC_PHONE%</a>, or Nuffield Health Ipswich on <a href="tel:%HOSPITAL_PHONE_TEL%">%HOSPITAL_PHONE%</a>.</li>
<li>Please include a short history, current medicines, relevant conditions, any imaging reports and the patient's insurer if they have one.</li>
<li>Insured and self-pay patients are welcome. I write back after every consultation.</li>
</ul>
<p class="small">Mr Krishna Boddu FRCS (Tr &amp; Orth), consultant orthopaedic surgeon, hip and knee. GMC %GMC%. Clinic: %CLINIC_TIMES%, Nuffield Health Ipswich. www.mrboddu.co.uk</p>
""",
"sources": [NICE_226, NICE_157, KISE_16, ESCAPE],
"related": ["gps-physiotherapists", "hip-knee-clinic", "problem-joint-replacement", "contact"],
},
]
