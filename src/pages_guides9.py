# Patient guides, ninth batch (drafted 19 December 2026): knee implant materials.
# Items in double square brackets are for Mr Boddu to confirm and must be unmarked before publishing.

from pages_procedures import NICE_157, NJR_REPORTS, CHRASTEK_BODDU23, GILL_ZUK
from pages_guides7 import NJR_23

REVIEWED10 = ("19 December 2026", "2026-12-19")

DESTEIGER_15 = '<a href="https://doi.org/10.3109/17453674.2015.1065046">de Steiger RN, Muratoglu O, Lorimer M, Cuthbert AR, Graves SE. Lower prosthesis-specific 10-year revision rate with crosslinked than with non-crosslinked polyethylene in primary total knee arthroplasty. Acta Orthop 2015;86:721&ndash;7.</a>'
DEGRAE_25 = '<a href="https://doi.org/10.1007/s11845-025-03888-6">Ni Mhiochain de Grae M, Nasehi A, Dalury DF, Masri BA, Sheridan GA. Improved performance of cementless total knee arthroplasty (TKA) across international registries: a comparative review. Ir J Med Sci 2025;194:675&ndash;81.</a>'
MATAR_21 = '<a href="https://doi.org/10.1302/2633-1462.210.BJO-2021-0098.R1">Matar HE, Porter PJ, Porter ML. Metal allergy in primary and revision total knee arthroplasty: a scoping review and evidence-based practical approach. Bone Jt Open 2021;2:785&ndash;95.</a>'
PART_24 = '<a href="https://doi.org/10.1302/2633-1462.56.BJO-2023-0154">Boon A, Barnett E, Culliford L et al. The clinical and cost-effectiveness of elective primary total knee replacement with PAtellar Resurfacing compared to selective patellar resurfacing (PART): protocol for a pragmatic multicentre randomized controlled trial. Bone Jt Open 2024;5:464&ndash;78.</a>'
LUYCKX_24 = '<a href="https://doi.org/10.1002/jeo2.70053">Luyckx T et al. Effect of design and surgical parameters variations in mobile-bearing versus fixed-bearing unicompartmental knee arthroplasty: a finite element analysis. J Exp Orthop 2024 (models based on the ZUK fixed-bearing and Oxford mobile-bearing designs).</a>'
ZUK_TECH = '<a href="https://online.flippingbook.com/view/235896427">LimaCorporate (now Enovis). Physica ZUK surgical technique: component materials (cobalt-chrome-molybdenum femoral component, Ti6Al4V titanium-alloy tibial tray, UHMWPE insert; cemented use only).</a>'

GUIDES9 = [
{
"slug": "what-are-knee-replacements-made-of",
"nav": "What are knee replacements made of?",
"group": "guides",
"card": "Metal, plastic and bone cement: the parts of a total and partial knee replacement, and metal allergy.",
"title": "What Are Knee Replacements Made Of? Metal, Plastic and Cement",
"description": "What a knee replacement is made of: cobalt-chrome metal, cross-linked plastic and bone cement. A knee surgeon explains the implants he uses, the kneecap and metal allergy.",
"h1": "What are knee replacements made of?",
"lead": "A knee replacement is made of metal parts that cover the worn ends of the bones, with a smooth plastic insert between them. There are many brands, but the materials are similar. Here I explain what the implants I use are made of, how they are fixed to the bone, and what happens if you have a metal allergy.",
"about": ("MedicalProcedure", "Total knee replacement implant materials"),
"reviewed": REVIEWED10,
"body": """
<h2>The short answer</h2>
<ul>
<li>For a <strong>total knee replacement</strong>, I use the Triathlon knee (Stryker). The parts fixed to the bones are made of <strong>cobalt-chrome</strong> metal, with an insert made of <strong>cross-linked polyethylene</strong>, a toughened plastic.</li>
<li>For most <strong>partial knee replacements</strong>, I use the Physica ZUK knee (Enovis). It replaces only the worn side of the knee, with a <strong>cobalt-chrome</strong> part, a <strong>titanium-alloy</strong> tray and a <strong>polyethylene</strong> insert.</li>
<li>Both are fixed to the bone with <strong>bone cement</strong>, and both have a long, proven track record in the UK National Joint Registry.</li>
<li>The back of the kneecap is <strong>rarely resurfaced</strong>.</li>
</ul>

<h2>The parts of a total knee replacement</h2>
<ul>
<li><strong>The thigh-bone part (femoral component):</strong> a curved metal part that covers the end of the thigh bone.</li>
<li><strong>The shin-bone tray (tibial component):</strong> a flat metal plate with a short stem, fixed to the top of the shin bone.</li>
<li><strong>The insert:</strong> a plastic spacer that clips into the tray. The thigh-bone part rolls and glides on it as you bend and straighten your knee.</li>
<li><strong>The kneecap button (patellar component):</strong> a plastic button that can be fixed to the back of the kneecap. I rarely need to use one.</li>
</ul>
<figure class="diagram"><img src="/assets/knee-replacement-labelled.svg" width="560" height="500" alt="Labelled side view of a total knee replacement. A curved cobalt-chrome part covers the end of the thigh bone. A metal tray with a short stem is fixed to the top of the shin bone, with a cross-linked polyethylene insert on it. The kneecap at the front is the patient's own." loading="lazy"><figcaption>How the parts fit together in a total knee replacement (side view).</figcaption></figure>
<figure class="diagram photo"><img src="/assets/knee-replacement-implant.jpg" width="420" height="420" alt="A total knee replacement implant: a curved metal part for the thigh bone, a plastic insert and a metal tray with a short stem for the shin bone." loading="lazy"><figcaption>An example of a total knee replacement: metal parts for the thigh bone and shin bone, with a plastic insert between them.</figcaption></figure>

<h2>Knee implant materials compared</h2>
<div class="table-scroll"><table>
<thead><tr><th scope="col">Material</th><th scope="col">Where it is used</th><th scope="col">Strengths</th><th scope="col">Things to know</th></tr></thead>
<tbody>
<tr><th scope="row">Cobalt-chrome (a metal alloy)</th><td>The thigh-bone part and the shin-bone tray</td><td>Very strong and hard, and can be polished very smooth, so it wears the plastic insert very little.</td><td>Contains small amounts of nickel. Reactions to it in a knee replacement are rare (see metal allergy, below).</td></tr>
<tr><th scope="row">Titanium alloy</th><td>The shin-bone tray of the partial knee I use, and parts designed to be fixed without cement</td><td>Strong and light. Bone grows well onto its rough, porous surface.</td><td>Not used for the curved surface that moves, because it would wear.</td></tr>
<tr><th scope="row">Cross-linked polyethylene (a toughened plastic)</th><td>The insert of the total knee I use, and the kneecap button if one is used</td><td>Smooth and hard-wearing. It wears more slowly than older types of polyethylene.</td><td>The insert is the part most likely to wear over many years.</td></tr>
<tr><th scope="row">Bone cement (acrylic)</th><td>Fixing the metal parts to the bone</td><td>Sets hard within minutes, so the knee is firmly fixed from the day of surgery.</td><td>Most knee replacements in the UK are cemented, with an excellent long-term record.</td></tr>
</tbody>
</table></div>

<h2>The plastic insert</h2>
<p>The insert is the bearing surface of a knee replacement, so how well it resists wear matters over the long term. Modern inserts are made of <strong>cross-linked polyethylene</strong>, a polyethylene that has been treated to toughen it. A study from the Australian national joint registry found that, after 10 years, about 3.5 in 100 knee replacements with cross-linked inserts had needed a revision (repeat operation), compared with about 5.8 in 100 with older, non-cross-linked inserts. The difference was mainly in revisions for loosening, and it varied between implant designs.</p>
<p>The Triathlon knee uses Stryker&rsquo;s X3 insert, a cross-linked polyethylene. There are different shapes of insert. I mostly use the cruciate-retaining (CR) version, which keeps the ligament at the back of the knee. When the ligaments need more support, I use an insert with more built-in stability (a more &ldquo;constrained&rdquo; insert).</p>

<h2>Cemented or uncemented?</h2>
<p>Knee replacement parts are fixed to the bone in one of two ways:</p>
<ul>
<li><strong>Cemented:</strong> the parts are fixed with bone cement, a type of acrylic that sets hard within minutes.</li>
<li><strong>Uncemented:</strong> the parts have a rough, porous metal surface, and are pressed firmly into the bone. Over the following weeks, the bone grows onto the surface and holds them in place.</li>
</ul>
<p>Most knee replacements in the UK are cemented. In the UK National Joint Registry, cemented knees have had a slightly lower revision rate at 10 years than uncemented knees, although newer uncemented designs are improving. I use cemented fixation for both my total and partial knee replacements.</p>

<h2>The partial knee replacement</h2>
<p>A <a href="/partial-knee-replacement/">partial knee replacement</a> replaces only the worn side of the knee, most often the inner (medial) side, and keeps the rest of the knee and its ligaments. For most partial knee replacements, I use the Physica ZUK knee. It has three parts:</p>
<ul>
<li>a curved <strong>cobalt-chrome</strong> part for the end of the thigh bone,</li>
<li>a <strong>titanium-alloy tray</strong> for the top of the shin bone, and</li>
<li>an <strong>ultra-high-molecular-weight polyethylene insert</strong> that clips into the tray and does not move within it (a &ldquo;fixed-bearing&rdquo; design).</li>
</ul>
<p>Both metal parts are fixed with bone cement. When I perform a partial knee replacement with <a href="/robotic-hip-and-knee-replacement/">Mako robotic assistance</a>, I use the implant designed for the robot, which is made of similar materials.</p>
<figure class="diagram photo"><img src="/assets/partial-knee-implant.jpg" width="720" height="720" alt="A partial knee replacement implant: a small curved metal part, a plastic insert and a metal tray that replace one side of the knee only." loading="lazy"><figcaption>An example of a partial knee replacement, which resurfaces only the worn side of the knee.</figcaption></figure>
<p>See <a href="/partial-vs-total-knee-replacement/">partial or total knee replacement?</a></p>

<h2>Is the kneecap replaced?</h2>
<p>In a total knee replacement, the back of the kneecap can be resurfaced with a plastic button, or left as it is. The back of the kneecap is rarely resurfaced in my practice. My own research, using National Joint Registry data, found that at 15 years knee replacements did equally well with or without resurfacing of the kneecap, although this can depend on the implant design.</p>
<p>For the knee I use, the National Joint Registry has followed more than 120,000 cemented Triathlon CR knee replacements done without resurfacing of the kneecap. At 20 years, about 4 in 100 had needed a revision, so about 96 in 100 were still working. For this reason, I do not resurface the kneecap routinely.</p>
<p>[[National guidance (NICE) recommends offering kneecap resurfacing. NICE found no clinical evidence that resurfacing, not resurfacing or resurfacing only when needed gives better results, but judged routine resurfacing to be cost-effective. A large UK trial (PART) is now comparing routine and selective resurfacing. I will discuss this with you and resurface the kneecap if it is right for your knee. Please confirm you are happy to include this paragraph.]]</p>

<h2>What if I have a metal allergy?</h2>
<p>Allergy to nickel, for example a skin rash from jewellery or watch straps, is common. Cobalt-chrome contains small amounts of nickel, as well as cobalt and chromium, so this is an understandable worry. However:</p>
<ul>
<li>True allergic reactions to a knee replacement are rare, and a skin allergy does not mean that you will react to an implant.</li>
<li>There is no reliable test that predicts who will have a problem, so routine allergy testing before surgery is not recommended.</li>
<li>When a knee replacement is painful, other causes, such as infection, loosening or stiffness, are much more common than allergy, and are always checked first.</li>
</ul>
<p>For these reasons, I use my standard, well-proven implants for people with a metal allergy too. Implants with a special coating on the metal surface (sometimes called &ldquo;hypoallergenic&rdquo; implants) are available, but there is little good evidence that they give better results in people with a metal allergy, and some have a shorter track record. Please tell me about any allergies at your consultation, so that we can talk this through.</p>

<h2>How long do they last?</h2>
<p>A new implant design can look good in its first few years and still perform less well later, so I use implants with a long, proven record in the National Joint Registry. Registry figures show that, for the implants I use, 96 in 100 total knee replacements last more than 20 years, and 91 in 100 partial knee replacements last more than 15 years. However, individual factors, such as your age and activity level, can affect this significantly. See <a href="/how-long-do-hip-and-knee-replacements-last/">how long hip and knee replacements last</a>.</p>

<h2>Talking it through</h2>
<p>At your consultation, I will look at your X-rays and explain which implant I recommend for you, and why. You are always welcome to ask about the implants and their track record. For hips, see <a href="/which-hip-replacement-implant/">which hip replacement implant is best?</a></p>
""",
"sources": [NJR_23, NJR_REPORTS, NICE_157, DESTEIGER_15, DEGRAE_25, CHRASTEK_BODDU23, PART_24, MATAR_21, GILL_ZUK, ZUK_TECH, LUYCKX_24],
"related": ["knee-replacement", "partial-knee-replacement", "partial-vs-total-knee-replacement", "how-long-do-hip-and-knee-replacements-last"],
},
]
