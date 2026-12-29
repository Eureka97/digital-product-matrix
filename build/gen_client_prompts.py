"""Generate '120 Client-Situation AI Prompts' - a situation-first prompt pack
for freelancers, consultants and solo studios.

Based on the validated packaging pattern: organize by the moment the buyer is
actually in, not by AI tool or output type. Fully original prose, zero
third-party dependencies.
"""

import csv
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from minipdf import MiniPDF, NAVY, GOLD, INK, MUTED

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "products", "client-prompts")
os.makedirs(OUT, exist_ok=True)

BRAND = "120 CLIENT-SITUATION AI PROMPTS"

# 24 real situations x 5 prompts = 120 original prompts.
# Each entry: (situation_title, pain, role, vars, output, tone, guardrail, [5 tasks])
SITUATIONS = [
    ("Client went quiet after the proposal",
     "You sent a quote days ago and have heard nothing. You want to follow up without sounding needy.",
     "a calm, senior independent consultant who has closed hundreds of proposals",
     ["[PROPOSAL DATE]", "[PROJECT NAME]", "[VALUE]", "[EXPIRY DATE]", "[WHAT YOU KNOW ABOUT THEIR TIMELINE]"],
     "Three email options (gentle / direct / close-the-loop), each under 110 words, with subject lines",
     "warm, concise, zero pressure",
     "Do not imply a deadline or discount that was not actually offered.",
     [
         ("Gentle 3-day check-in", "Draft a short check-in that assumes a busy inbox, restates the one outcome they asked for, and asks a single easy question."),
         ("Direct 10-day follow-up", "Draft a follow-up that surfaces the two most likely objections (budget, timing) and offers to adjust scope or split into phases."),
         ("Close-the-loop final note", "Draft a graceful final note before the quote expires, leaving the door open for a future conversation without chasing."),
         ("Internal decision-maker nudge", "Draft a note asking whether someone else needs to approve, and offer a 2-paragraph summary they can forward internally."),
         ("Diagnose the silence", "List 6 plausible reasons a prospect goes quiet after a proposal and give me one specific, non-pushy message for each reason."),
     ]),
    ("Client says 'that's too expensive'",
     "The price pushes back. You want to defend the value without discounting on reflex.",
     "a pricing strategist for solo service businesses",
     ["[QUOTE]", "[SCOPE]", "[CLIENT BUDGET HINT]", "[YOUR COST FLOOR]", "[OUTCOME DELIVERED]"],
     "A 1-paragraph response plus 3 alternative ways to reshape the offer, with exact wording for each",
     "confident, curious, non-defensive",
     "Never invent ROI numbers; ask me for any figures before using percentages or savings claims.",
     [
         ("Value reframe reply", "Write a reply that asks which part felt expensive before defending the price, then connects the fee to the specific business outcome."),
         ("Scope-down option", "Propose a smaller phase-1 deliverable at a lower price that still solves the urgent half of the problem, with clear boundaries."),
         ("Payment-split option", "Write a response offering milestone-based payments without reducing the total fee or weakening payment terms."),
         ("Walk-away script", "Write a gracious script for declining to discount further and leaving the relationship in good standing."),
         ("Objection prep sheet", "Build a prep table: 8 likely price objections, the real concern behind each, and a one-sentence response I can say out loud."),
     ]),
    ("Client asks for 'one more round' of revisions",
     "Scope creep is starting. You need to protect your time while keeping the client happy.",
     "a project manager who is firm about boundaries and warm in tone",
     ["[CONTRACT REVISION CLAUSE]", "[WHAT THEY WANT CHANGED]", "[ROUNDS ALREADY USED]", "[YOUR RATE]", "[DEADLINE]"],
     "A reply that states the agreed boundary, offers two paid paths forward, and keeps rapport intact",
     "professional, matter-of-fact, friendly",
     "Do not claim contract terms I have not pasted; mark any assumed clause with [VERIFY CONTRACT].",
     [
         ("Friendly boundary reply", "Draft a reply that quotes the agreed revision allowance, names the requested change as out-of-scope, and offers a fixed-price change order."),
         ("Change order text", "Write a short written change order covering deliverable, price, timeline impact and approval line."),
         ("Goodwill one-time exception", "Write a script for granting one final small tweak explicitly as a one-time courtesy, with language that prevents it becoming a precedent."),
         ("Discovery question set", "Give me 6 questions to ask before agreeing to any 'quick tweak' so hidden scope surfaces immediately."),
         ("Scope-creep log template", "Create a simple text table to log every out-of-scope request with date, requester, impact and decision."),
     ]),
    ("Invoice is 7, 30 or 60 days overdue",
     "You have already sent the invoice and need an escalation sequence that actually gets paid.",
     "a seasoned freelance collections advisor (non-legal)",
     ["[INVOICE #]", "[AMOUNT]", "[DUE DATE]", "[DAYS OVERDUE]", "[CLIENT CONTACT]", "[CONTRACT TERMS]"],
     "An email matched to the exact overdue stage, plus the next escalation step",
     "firm, unemotional, specific",
     "No legal threats, no invented late-fee clauses, no claims about credit reporting or collections law.",
     [
         ("Day +1 friendly reminder", "Write a short reminder that assumes an admin delay, restates invoice number, amount and due date, and asks for a payment date."),
         ("Day +7 work pause", "Write a notice that pauses remaining work until payment clears, while offering to resolve any billing error quickly."),
         ("Day +14 split-payment offer", "Write a proposal to split the balance into two dated payments with work resuming on the first receipt."),
         ("Day +30 final notice", "Write a firm final notice referencing [CONTRACT TERMS] only, with a 7-day deadline and a neutral next-step sentence."),
         ("Full 4-step cadence", "Lay out the complete day -3 / +1 / +7 / +30 sequence with the single goal of each email and what NOT to say."),
     ]),
    ("Scope keeps expanding during an active project",
     "The project is moving and new requests keep arriving informally in chat. You need a system to catch them.",
     "a senior delivery lead for small studios",
     ["[PROJECT NAME]", "[ORIGINAL SCOPE]", "[NEW REQUESTS]", "[CURRENT TIMELINE]", "[COMMUNICATION CHANNEL]"],
     "A written scope-control message plus a lightweight tracking format I can paste into chat",
     "collaborative, organized, not accusatory",
     "Assume no malicious intent; do not threaten to stop work unless I explicitly say the contract allows it.",
     [
         ("Re-anchor message", "Write a friendly message that summarizes what is included, lists the new items as additions, and asks which is the priority."),
         ("Change-order chat format", "Create a 5-line template I can paste in Slack/email when any new request arrives, with price and date impact fields."),
         ("Prioritization matrix", "Turn 6 informal requests into a 2x2 (urgent vs valuable) with a recommended decision for each."),
         ("Timeline protection script", "Write wording that explains why adding X shifts the delivery date by Y without blaming the client."),
         ("Weekly status note", "Draft a recurring Friday status note that lists completed items, pending approvals and any out-of-scope items awaiting decision."),
     ]),
    ("Raising your rates with an existing client",
     "You have outgrown your old rate and need to say so without losing a good client.",
     "a business coach for independent professionals",
     ["[CURRENT RATE]", "[NEW RATE]", "[EFFECTIVE DATE]", "[CLIENT TENURE]", "[VALUE DELIVERED]"],
     "A rate-increase letter plus a short script for the live conversation",
     "respectful, matter-of-fact, forward-looking",
     "Never apologize for the increase or invent a market benchmark; keep notice period at least 30 days.",
     [
         ("30-day notice email", "Write a warm, clear email announcing the new rate, the effective date, and that existing booked work is unchanged."),
         ("Live-call opening", "Give me the first 60 seconds of the conversation, word for word, plus 3 likely reactions and a response to each."),
         ("Grandfather / block option", "Offer an option for the client to prepay a block of hours at the current rate before the change takes effect."),
         ("Value recap paragraph", "Draft a factual recap of outcomes delivered over the relationship to ground the new price in reality."),
         ("Response to pushback", "Write replies for 'other freelancers charge less', 'our budget is fixed', and 'can we stay at the old rate for one more project'."),
     ]),
    ("Turning a messy call into a scope document",
     "You just got off a 45-minute discovery call full of ideas. You need a crisp written scope both sides can sign off on.",
     "a systems-minded consultant who turns vague conversations into clear deliverables",
     ["[RAW CALL NOTES]", "[CLIENT GOAL]", "[BUDGET RANGE]", "[TARGET DATE]"],
     "A one-page scope document with deliverables, exclusions, milestones, assumptions and approval line",
     "clear, structured, plain English",
     "Flag every unstated assumption as [CONFIRM] instead of silently deciding for the client.",
     [
         ("Extract the real goal", "From my raw notes, separate stated wants from the underlying business problem and write a 2-sentence objective."),
         ("Deliverables + exclusions", "Draft a bulleted deliverables list and an equally explicit 'Not included in this phase' list."),
         ("Milestone schedule", "Turn the work into 3-5 milestones with client approvals and payment triggers."),
         ("Assumptions and risks", "List every assumption, dependency and risk that could change price or timeline, each with a [CONFIRM] marker where needed."),
         ("Full one-page scope", "Assemble all of the above into a clean, sendable one-page scope document with a sign-off block."),
     ]),
    ("Writing a statement of work with clear boundaries",
     "You need contract-adjacent language that defines revisions, payment terms and ownership without hiring a lawyer.",
     "an operations-minded independent contractor (not an attorney)",
     ["[DELIVERABLES]", "[PAYMENT TERMS]", "[REVISION POLICY]", "[TIMELINE]", "[JURISDICTION]"],
     "Plain-English clauses plus a checklist of points to review with a qualified lawyer",
     "precise, neutral, easy to read",
     "Include a visible note that this is a working draft, not legal advice, and do not invent governing law or penalty clauses.",
     [
         ("Scope and exclusions clause", "Draft a concise clause defining included deliverables and a process for anything outside them."),
         ("Revisions and approvals clause", "Draft wording for revision rounds, response windows and what counts as written approval."),
         ("Payment and suspension clause", "Draft neutral wording for invoice due dates and pausing work on overdue invoices, with [VERIFY LOCAL LAW] markers."),
         ("Intellectual property handover", "Draft plain-English wording tying final asset transfer to full payment, flagged for legal review."),
         ("Plain-English explainer", "Rewrite my finished SOW so a non-lawyer client can understand every obligation in 5 minutes."),
     ]),
    ("Writing a proposal that wins without racing to the bottom",
     "You want a proposal that feels tailored and concrete instead of a generic price sheet.",
     "a proposal strategist for boutique service providers",
     ["[CLIENT SITUATION]", "[DESIRED OUTCOME]", "[YOUR APPROACH]", "[PRICE]", "[TIMELINE]"],
     "A structured proposal outline plus the exact opening paragraph",
     "confident, specific, outcome-led",
     "Do not fabricate case-study results or testimonials; use [INSERT VERIFIED RESULT] placeholders.",
     [
         ("Client problem restatement", "Write an opening that proves you understood their situation better than a generic vendor would."),
         ("Approach in 3 steps", "Turn my method into three clear phases, each with an output the client can actually see."),
         ("Why us, without bragging", "Write a short credibility section using only verifiable facts I supply."),
         ("Investment and options", "Present [PRICE] in two options (core / core + priority support) with clear differences."),
         ("Full proposal skeleton", "Assemble a complete proposal outline with headings, word-count targets and what belongs in each section."),
     ]),
    ("Asking for a deposit before starting",
     "You want to protect your calendar and cash flow, but the deposit conversation feels awkward.",
     "a seasoned studio owner with clear commercial boundaries",
     ["[PROJECT FEE]", "[DEPOSIT %]", "[START DATE]", "[CLIENT TYPE]"],
     "A short message explaining the deposit plus answers to the three most common objections",
     "friendly, matter-of-fact, assured",
     "Do not imply that asking for a deposit is unusual or apologize for standard practice.",
     [
         ("Kickoff deposit message", "Write a 90-word note framing the deposit as booking the start date and covering initial setup."),
         ("Milestone split proposal", "Propose a 50/25/25 payment split tied to concrete milestones, with exact wording."),
         ("'We pay on Net 30' reply", "Write a response for clients whose standard terms conflict with upfront payment."),
         ("'Can we start with a small first task?' reply", "Write a response that accepts a paid discovery sprint without committing to free work."),
         ("Deposit policy one-pager", "Draft a short, reusable policy block I can put in every quote and proposal."),
     ]),
    ("Handling a difficult feedback email",
     "A client is unhappy and the email stings. You need to respond without getting defensive or over-apologizing.",
     "an experienced client-service lead who de-escalates calmly",
     ["[THEIR EMAIL]", "[WHAT ACTUALLY HAPPENED]", "[WHAT YOU CAN FIX]", "[CONTRACT TERMS]"],
     "A reply that acknowledges, separates facts from feelings, and proposes one concrete next step",
     "calm, accountable where warranted, never groveling",
     "Do not admit fault for things I have not confirmed; do not promise a refund or free work without my instruction.",
     [
         ("De-escalation reply", "Write a reply that reflects back their concern accurately and proposes a specific call or fix within 24 hours."),
         ("Fact vs feeling breakdown", "Split their email into verifiable issues, emotional framing and requests I can actually act on."),
         ("Clarifying questions", "Give me 5 questions to ask before committing to any remedy, so I do not solve the wrong problem."),
         ("Boundary reply", "Write a response for feedback that is inaccurate or disrespectful, keeping the tone professional and firm."),
         ("Post-mortem template", "Create a short internal template to record what happened, what changes and what to say to the client."),
     ]),
    ("Delivering bad news: delay, blocker or bug",
     "Something slipped. You need to tell the client early, own it cleanly and give a credible recovery plan.",
     "a delivery lead who believes bad news gets better with speed",
     ["[WHAT HAPPENED]", "[IMPACT ON DATE]", "[ROOT CAUSE]", "[RECOVERY PLAN]", "[WHAT IS STILL ON TRACK]"],
     "A short, honest notice with a revised date and the client's available choices",
     "direct, calm, accountable",
     "Never blame a third party without facts; never promise a date I have not approved in [RECOVERY PLAN].",
     [
         ("Same-day heads-up", "Write a 100-word notice that leads with the impact, states the new date and says what is unaffected."),
         ("Root cause in plain English", "Explain [ROOT CAUSE] to a non-technical client without jargon or defensiveness."),
         ("Options for the client", "Present 2-3 concrete choices (revised date, reduced scope for original date, pause) with trade-offs."),
         ("Recovery checkpoint plan", "Build a 3-step checkpoint schedule so the client sees progress before the new deadline."),
         ("Prevention note", "Write one sentence describing the process change you are making so it does not recur, without over-promising."),
     ]),
    ("Onboarding a new client smoothly",
     "The contract is signed. You want a first week that prevents confusion and sets the collaboration tone.",
     "an onboarding specialist for small creative and consulting studios",
     ["[CLIENT NAME]", "[PROJECT NAME]", "[START DATE]", "[NEEDED ACCESS/ASSETS]", "[FIRST MILESTONE]"],
     "A welcome email plus a 7-day onboarding checklist the client can actually follow",
     "organized, warm, crystal clear",
     "Do not request sensitive credentials over email; mark security-sensitive items as [USE PASSWORD MANAGER].",
     [
         ("Welcome + kickoff email", "Write a welcome note with exactly what happens in the first 48 hours and one meeting invite ask."),
         ("Access and asset checklist", "Create a checklist of everything you need from the client, with a deadline and a 'why we need it' column."),
         ("Kickoff agenda", "Draft a 30-minute kickoff agenda with 6 questions that surface hidden expectations."),
         ("Communication charter", "Write a short shared charter: response times, channel per topic, approval window and meeting cadence."),
         ("First-milestone confirmation", "Draft the email that confirms the first deliverable and how the client should review and approve it."),
     ]),
    ("Wrapping up a project and asking for a testimonial",
     "The work is done. You want a clean handover, a genuine testimonial and the door left open.",
     "a relationship-minded studio owner",
     ["[PROJECT NAME]", "[DELIVERED]", "[CLIENT NAME]", "[OUTCOME IF VERIFIED]", "[HANDOVER DATE]"],
     "A wrap-up email with a low-friction testimonial ask and a 3-question prompt set",
     "gracious, specific, zero pressure",
     "Do not draft fake praise or put words in the client's mouth; ask them to describe their own experience.",
     [
         ("Handover email", "Write a final email listing delivered files, what is transferred, and any warranty/support window stated in [CONTRACT]."),
         ("Low-friction testimonial ask", "Write a short ask that makes replying easy and explicitly permits a brief quote or no comment."),
         ("3-question testimonial prompt", "Give 3 specific questions that elicit concrete, credible details instead of generic praise."),
         ("Final invoice + closure", "Write a friendly note tying final payment to final file transfer without sounding transactional."),
         ("Re-engagement note", "Draft an optional 30-day check-in offer for follow-up work or maintenance."),
     ]),
    ("Asking for a referral without being awkward",
     "You delivered good work and want more of the same clients. Asking directly still feels uncomfortable.",
     "a quietly confident independent consultant",
     ["[CLIENT NAME]", "[PROJECT TYPE]", "[IDEAL REFERRAL]", "[ANY VERIFIED RESULT]"],
     "Two short referral asks (email and spoken) plus a forwardable intro blurb",
     "light, appreciative, no pressure",
     "Never offer an undisclosed referral fee or imply the client owes you an introduction.",
     [
         ("Email referral ask", "Write a 70-word note thanking them and describing the exact kind of person or company you would love to meet."),
         ("Spoken version", "Give me a natural 20-second version to say at the end of a wrap-up call."),
         ("Forwardable intro blurb", "Write a 3-sentence description the client can paste when introducing me, using only verified facts."),
         ("Warm re-engagement", "Write a note asking whether they know anyone currently stuck with the problem you just solved."),
         ("Referral-tracking note", "Create a simple text table to track who was asked, when, and any introduction with no pressure to follow up more than once."),
     ]),
    ("Turning a case study out of sparse facts",
     "You did good work but have no polished metrics. You need an honest case study that still persuades.",
     "a careful B2B writer who refuses to fabricate numbers",
     ["[CLIENT INDUSTRY]", "[STARTING PROBLEM]", "[WHAT YOU DID]", "[QUALITATIVE RESULT]", "[QUOTE IF APPROVED]"],
     "A 400-word case study structure using only verified facts, plus a list of missing proof points",
     "factual, concrete, understated",
     "Never invent percentages, revenue, time saved or client quotes; mark every missing number as [NEED DATA].",
     [
         ("Fact inventory", "Turn my notes into a table of Verified facts / Assumptions / Missing proof points."),
         ("Before-After-Action outline", "Structure the story into Context, Constraint, Work, Outcome with word targets for each."),
         ("Qualitative outcome wording", "Write persuasive outcome sentences using only qualitative evidence I supply."),
         ("Client approval request", "Draft an email asking the client to review and approve the draft before publication."),
         ("Full first draft", "Write the complete case study in plain English with [NEED DATA] placeholders wherever proof is missing."),
     ]),
    ("Packaging project work into a portfolio piece",
     "Your portfolio is mostly screenshots. You want each entry to show how you think, not just what you made.",
     "a portfolio editor for independent designers and developers",
     ["[PROJECT BRIEF]", "[YOUR DECISIONS]", "[CONSTRAINTS]", "[RESULTS]", "[TARGET CLIENT]"],
     "A portfolio entry template with headline, problem, decisions and outcome",
     "clear, specific, buyer-oriented",
     "Do not reveal confidential client data; flag anything sensitive as [REDACT].",
     [
         ("Outcome-led headline", "Write 5 headline options that lead with the problem solved rather than the deliverable name."),
         ("Decision narrative", "Turn 3 of my design/build choices into short paragraphs explaining the trade-off behind each."),
         ("Constraint section", "Write a compact 'Real-world constraints' block that makes the work look more credible, not less."),
         ("Redaction check", "List every element in my notes that may be confidential and suggest a safe replacement."),
         ("Full portfolio entry", "Assemble a complete 350-word portfolio case entry ready for my website."),
     ]),
    ("Weekly admin and follow-up cleanup",
     "Friday afternoon is a pile of loose ends. You want a 30-minute shutdown ritual that actually holds.",
     "a calm operations assistant for solo businesses",
     ["[OPEN TASKS]", "[UNSENT INVOICES]", "[PENDING REPLIES]", "[NEXT WEEK PRIORITIES]"],
     "A prioritized 30-minute checklist plus drafted replies for the top 3 stalled conversations",
     "practical, terse, no motivational fluff",
     "Do not invent tasks; work only from the lists I paste and mark anything ambiguous as [CHECK].",
     [
         ("Triage the pile", "Sort my open items into Today / Delegate-or-Delete / Next Week with a one-line reason each."),
         ("Unsent invoice nudges", "Write three short messages for invoices I forgot to send or follow up on."),
         ("Stalled reply drafts", "Draft replies for the 3 conversations that have been sitting longest without an answer."),
         ("Monday top-3", "Pick the 3 outcomes that would make next week successful and explain why in one line each."),
         ("30-minute shutdown checklist", "Build a reusable step-by-step Friday checklist with time boxes adding up to 30 minutes."),
     ]),
    ("Clarifying your positioning and niche",
     "Your services page sounds like everyone else's. You want a sharper sentence that attracts the right buyer.",
     "a positioning strategist for independent experts",
     ["[SKILLS]", "[PAST CLIENTS]", "[WORK YOU ENJOY]", "[WORK YOU AVOID]", "[PRICE POINT]"],
     "Three positioning statements plus the proof needed to support each",
     "direct, specific, unhurried",
     "Do not invent a niche I have not served; if my inputs are too broad, say so and ask one clarifying question.",
     [
         ("Pattern extraction", "From my past clients and projects, identify the 2 strongest recurring patterns in who pays me and why."),
         ("Three positioning lines", "Write 3 one-sentence positioning statements at different levels of specificity, each with the ideal buyer named."),
         ("Anti-positioning", "Write what my service is NOT and who it is deliberately not for, to make the yes clearer."),
         ("Proof map", "List the 4 proof points I would need to make my chosen positioning credible, using only what I have actually done."),
         ("Services-page rewrite", "Rewrite my service description in 120 words using the sharpest positioning line."),
     ]),
    ("Cold outreach that gets a real reply",
     "You want to reach likely buyers without sending generic spam that gets ignored.",
     "a thoughtful B2B outbound writer",
     ["[TARGET ROLE]", "[THEIR LIKELY PROBLEM]", "[YOUR RELEVANT WORK]", "[ONE VERIFIED OBSERVATION]"],
     "A 3-touch sequence under 90 words per message, plus a subject-line set",
     "peer-to-peer, observant, zero hype",
     "Never fake familiarity or invent a problem they did not mention; use [OBSERVATION] for anything I have not verified.",
     [
         ("Observation-led opener", "Write a first email that starts from one specific, verifiable detail about their business and asks a genuine question."),
         ("Value-add follow-up", "Write a second touch that shares one useful idea or checklist with no pitch attached."),
         ("Graceful break-up", "Write a final short note that closes the loop cleanly and leaves the door open."),
         ("Subject line set", "Give 8 low-hype subject lines under 6 words each, with the situation each fits."),
         ("Reply-handling branches", "Write short responses for 'not now', 'send info', 'we already have someone', and 'tell me more'."),
     ]),
    ("Turning one project into a week of social posts",
     "You want consistent content without inventing topics from scratch every morning.",
     "a concise B2B content editor",
     ["[PROJECT LESSON]", "[AUDIENCE]", "[CHANNEL]", "[WHAT YOU CAN SHARE PUBLICLY]"],
     "5 short posts from one source, each with a hook, 3-5 lines and a soft call to conversation",
     "plainspoken, useful, non-performative",
     "Never expose client confidential details; mark anything uncertain as [CHECK APPROVAL].",
     [
         ("Extract 5 angles", "From one project lesson, list 5 distinct angles a [AUDIENCE] would actually care about."),
         ("Lesson post", "Write a post that teaches one concrete thing you learned, with no self-promotion."),
         ("Myth-vs-reality post", "Write a short post contrasting a common assumption in your field with what you observed."),
         ("Behind-the-process post", "Write a process post showing 3 decisions you made and why, without naming the client."),
         ("Question post", "Write a genuine question post designed to start a useful conversation, not to fish for leads."),
     ]),
    ("Explaining a contract clause in plain English",
     "You want to understand what you are signing and spot risky wording before you send or accept it.",
     "a careful contract reader (not an attorney)",
     ["[THE CLAUSE TEXT]", "[YOUR ROLE]", "[DEAL SIZE]"],
     "A plain-English summary, a list of questions to ask, and a 'get a lawyer if...' flag",
     "neutral, clear, caveat-first",
     "State clearly that this is not legal advice; never assert that a clause is legal or enforceable in any jurisdiction.",
     [
         ("Plain-English translation", "Rewrite [THE CLAUSE TEXT] in 3 sentences a non-lawyer can understand."),
         ("Risk-flag checklist", "List the specific ambiguous words or one-sided obligations in this clause and what each could mean in practice."),
         ("Questions to ask", "Write 5 neutral questions I can send to the other party to clarify intent."),
         ("Redline suggestion", "Propose a simpler, balanced wording for review by a qualified lawyer, marked DRAFT."),
         ("Escalation trigger", "Give me 4 concrete signs that this clause is serious enough to pay a lawyer to review."),
     ]),
    ("Negotiating payment terms and milestones",
     "A client wants Net 60 or a single payment at the end. You want terms that protect cash flow.",
     "a commercial negotiator for small studios",
     ["[PROJECT FEE]", "[THEIR REQUESTED TERMS]", "[YOUR PREFERRED TERMS]", "[DURATION]"],
     "A counter-proposal with 2 acceptable term structures and exact wording to send",
     "collaborative, firm on the essentials",
     "Do not invent industry standards or claim 'everyone does this'; frame everything as what works for your operation.",
     [
         ("Net-60 counter", "Write a response to a Net-60 request proposing a deposit plus milestone payments, with the business reason in one sentence."),
         ("Single-final-payment counter", "Write a response explaining why you bill in phases on projects longer than 2 weeks, and offer a clean split."),
         ("Two acceptable options", "Present Option A (standard milestones) and Option B (smaller deposit + shorter terms) with clear trade-offs."),
         ("Cash-flow math", "Show me how to calculate the working-capital gap created by longer terms, using simple arithmetic and my numbers."),
         ("Final terms summary", "Turn the agreed terms into a 5-line block I can paste into the quote and SOW."),
     ]),
    ("Recovering gracefully from a missed deadline",
     "You missed a date. You need to own it, protect trust and give a realistic new commitment.",
     "a steady delivery lead who restores trust through clarity",
     ["[MISSED DATE]", "[WHAT CAUSED IT]", "[NEW DATE]", "[WHAT IS DONE]", "[CLIENT IMPACT]"],
     "An honest message with no excuses, a concrete recovery plan and one small goodwill gesture option",
     "accountable, calm, brief",
     "No fabricated causes, no blame-shifting, no promise of a date not supplied in [NEW DATE].",
     [
         ("Own-it message", "Write a short message that states the miss in the first sentence, gives the new date and names what is already done."),
         ("Cause without excuses", "Write 2 sentences explaining what happened factually, without self-flagellation or blame."),
         ("Recovery plan", "List 3 concrete checkpoints between today and [NEW DATE] so the client can see progress."),
         ("Goodwill options", "Suggest 3 proportionate, non-desperate ways to acknowledge the inconvenience, with a note on when NOT to offer a discount."),
         ("Follow-through note", "Write the message you send on [NEW DATE] when the work is delivered, keeping it short and confident."),
     ]),
]


def compose(sit, idx, task_label, instruction):
    title, pain, role, vars_, output, tone, guardrail, _ = sit
    g = BRAND
    return ("ROLE: You are %s.\n"
            "SITUATION: %s\n"
            "CONTEXT TO FILL IN:\n%s\n"
            "TASK: %s\n"
            "OUTPUT FORMAT: %s\n"
            "RULES:\n"
            "1. Write in a %s register; be specific and concise.\n"
            "2. Never invent facts, numbers, promises, legal or tax claims. Where I must supply a detail, keep a [BRACKETED] placeholder.\n"
            "3. %s" % (role, pain, "\n".join("  - " + v for v in vars_),
                       instruction, output, tone, guardrail))


def all_prompts():
    items = []
    for s_idx, sit in enumerate(SITUATIONS, 1):
        for p_idx, (label, instruction) in enumerate(sit[7], 1):
            items.append({
                "id": "P-%03d" % (len(items) + 1),
                "situation_no": s_idx,
                "situation": sit[0],
                "pain": sit[1],
                "label": label,
                "use_when": instruction,
                "prompt": compose(sit, p_idx, label, instruction),
            })
    return items


def build_markdown_and_csv(items):
    lines = ["# 120 Client-Situation AI Prompts", "",
             "Organized by the moment you are actually in - not by AI tool.",
             "Works with ChatGPT, Claude, Gemini or any capable assistant.", "",
             "## How to use", "",
             "1. Find the situation that matches your problem right now (24 situations, 5 prompts each).",
             "2. Copy the full prompt block, replace every `[BRACKETED]` field with real facts.",
             "3. Paste my raw notes where the prompt asks for context. Never leave invented numbers in.", "",
             "---", ""]
    for s_idx, sit in enumerate(SITUATIONS, 1):
        lines.append("## %02d. %s" % (s_idx, sit[0]))
        lines.append("")
        lines.append("> %s" % sit[1])
        lines.append("")
        for p in [x for x in items if x["situation_no"] == s_idx]:
            lines.append("### %s  |  %s" % (p["id"], p["label"]))
            lines.append("")
            lines.append("```text")
            lines.append(p["prompt"])
            lines.append("```")
            lines.append("")
    with open(os.path.join(OUT, "01_120_Prompts_Full.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    with open(os.path.join(OUT, "02_Notion_Prompt_Library.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Situation #", "Situation", "Prompt Name", "Use When", "Prompt Text", "Status", "Notes"])
        for p in items:
            w.writerow([p["id"], p["situation_no"], p["situation"], p["label"],
                        p["use_when"], p["prompt"], "Untested", ""])


def build_pdf(items):
    pdf = MiniPDF(title=BRAND)
    pdf.text(pdf.margin, pdf.y - 36, "120 CLIENT-SITUATION", 22, "bold", NAVY)
    pdf.text(pdf.margin, pdf.y - 58, "AI PROMPTS", 22, "bold", NAVY)
    pdf.text(pdf.margin, pdf.y - 80, "For freelancers, consultants and solo studios", 11.5, "regular", MUTED)
    pdf.line(pdf.margin, pdf.y - 94, 595.28 - pdf.margin, pdf.y - 94, GOLD, 1.2)
    pdf.y -= 118

    pdf.heading("HOW THIS PACK IS ORGANIZED")
    pdf.paragraph(
        "Most prompt packs are sorted by tool or output type: 'Email', 'Writing', 'Analysis'. "
        "That is not how you work. You open a prompt pack because a client went quiet, an invoice "
        "is 30 days late, or someone just asked for 'one more quick change'. So this pack is sorted "
        "by 24 real situations, with 5 distinct prompts for each.")
    pdf.bullet("Replace every [BRACKETED] field with real facts before sending anything.")
    pdf.bullet("Never paste confidential client data into a public model without permission.")
    pdf.bullet("Every prompt carries explicit guardrails against invented numbers, promises and legal claims.")
    pdf.bullet("Use with ChatGPT, Claude, Gemini or any capable assistant. No paid plugin required.")
    pdf.space(8)

    pdf.heading("THE 24 SITUATIONS")
    for i, sit in enumerate(SITUATIONS, 1):
        pdf.bullet("%02d. %s  (5 prompts)" % (i, sit[0]), 9.2)
    pdf.space(8)

    for s_idx, sit in enumerate(SITUATIONS, 1):
        pdf.ensure(120)
        pdf.heading("%02d  %s" % (s_idx, sit[0]), 13.5, NAVY, top=10, bottom=6)
        pdf.paragraph("Situation: " + sit[1], 9.5, 13, "italic", MUTED, gap=4)
        for p in [x for x in items if x["situation_no"] == s_idx]:
            pdf.subheading("%s  |  %s" % (p["id"], p["label"]), 10.0, GOLD, top=5, bottom=3)
            pdf.paragraph(p["prompt"], 8.6, 11.8, "regular", INK, gap=6)
        pdf.y -= 4

    pdf.save(os.path.join(OUT, "03_120_Prompts_Handbook.pdf"),
             kicker=BRAND, footer="120 Client-Situation AI Prompts  |  Personal Edition")


def build_docs():
    start = """# START HERE - 120 Client-Situation AI Prompts

A situation-first prompt library for freelancers, consultants and solo studios.
24 real client situations x 5 prompts = 120 original, guarded prompts.

## Quick start
1. Open `03_120_Prompts_Handbook.pdf` and find the situation you are in right now.
2. Copy the numbered prompt (P-001 to P-120), fill in every `[BRACKETED]` field,
   and paste it into ChatGPT, Claude or Gemini.
3. Always review the output before sending. The prompts are designed to refuse
   invented numbers, promises and legal/tax claims - keep those guardrails on.

## Files
| File | Use |
| --- | --- |
| 03_120_Prompts_Handbook.pdf | Printable / tablet-friendly full handbook with situation index |
| 01_120_Prompts_Full.md | Plain-text copy-paste version for any editor |
| 02_Notion_Prompt_Library.csv | One row per prompt, ready to import into Notion or Airtable |
| 04_Quick_Index.txt | One-screen situation -> prompt-ID lookup |
| LICENSE.txt | Usage terms |

## Why situation-first
You don't search for "an email prompt". You search for "client hasn't paid in
34 days". Each situation carries its own role, context variables, output format,
tone and guardrails so the first draft is actually usable.
"""
    with open(os.path.join(OUT, "00_START_HERE.md"), "w", encoding="utf-8") as f:
        f.write(start)

    idx = ["QUICK INDEX - 24 SITUATIONS / 120 PROMPTS", "=" * 52, ""]
    for i, sit in enumerate(SITUATIONS, 1):
        first = (i - 1) * 5 + 1
        idx.append("%02d. %-52s  P-%03d..P-%03d" % (i, sit[0], first, first + 4))
    with open(os.path.join(OUT, "04_Quick_Index.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(idx) + "\n")

    lic = """LICENSE - 120 Client-Situation AI Prompts

Copyright (c) 2026 Moonlit Reflection. All rights reserved.

GRANTED: Use these prompts in your own work and in work you deliver to your
clients, including commercial client projects, without attribution.

NOT GRANTED: Reselling, redistributing, repackaging or publishing the prompt
text as a competing prompt product, course bonus library or free resource pack,
in whole or in substantial part, without written permission.

Prompts are writing tools, not legal, tax or financial advice. Review all
outputs before relying on them or sending them to a third party.
"""
    with open(os.path.join(OUT, "LICENSE.txt"), "w", encoding="utf-8") as f:
        f.write(lic)


if __name__ == "__main__":
    items = all_prompts()
    assert len(items) == 120 and len(SITUATIONS) == 24
    build_markdown_and_csv(items)
    build_pdf(items)
    build_docs()
    print("CLIENT PROMPTS OK:", len(items), "prompts;", len(SITUATIONS), "situations")
