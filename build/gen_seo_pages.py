"""Generate 5 long-tail SEO guide landing pages + index for GitHub Pages.

Each page is genuinely useful (formula / checklist / copyable template), contains
FAQPage + BreadcrumbList JSON-LD, and routes to the matching Pocketsflow product.
Zero third-party dependencies. Run: python build/gen_seo_pages.py
"""

import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
GUIDES = os.path.join(DOCS, "guides")
os.makedirs(GUIDES, exist_ok=True)

BASE_URL = "https://eureka97.github.io/digital-product-matrix"
PF = "https://zechen.pocketsflow.com"

PAGES = [
    {
        "slug": "freelance-invoice-template-google-sheets",
        "title": "Freelance Invoice Template for Google Sheets (Free Formula Setup)",
        "description": "Build a sendable freelance invoice in Google Sheets with automatic subtotal, tax and balance formulas. Plus the 7-tab system when you outgrow one sheet.",
        "keyword": "freelance invoice template google sheets",
        "cta_title": "The Freelancer Money Kit",
        "cta_price": "$39",
        "cta_url": PF + "/freelancer-money-kit",
        "cta_text": "7 linked tabs: invoices, quotes, clients, expenses, tax reserve and a live dashboard.",
        "free_url": PF + "/freelance-rate-overdue-quick-kit",
        "free_text": "Or grab the free Rate & Overdue Quick Kit",
        "body": """
<h2>The 8 columns every freelance invoice needs</h2>
<p>Keep the structure boring. Clients pay invoices they can read in ten seconds. Put these columns in row 1, starting at A1, and freeze the header row.</p>
<div class="code">A: Item / Service &nbsp;|&nbsp; B: Qty &nbsp;|&nbsp; C: Unit Rate &nbsp;|&nbsp; D: Line Total &nbsp;|&nbsp; E: Invoice #<br/>
F: Issue Date &nbsp;|&nbsp; G: Due Date &nbsp;|&nbsp; H: Status</div>
<h2>Copy these formulas into Google Sheets</h2>
<p>Assume your line items sit in rows 2 to 20 and your tax rate lives in cell <strong>K2</strong>.</p>
<div class="code">D2 &nbsp; =B2*C2<br/>
D21 &nbsp; =SUM(D2:D20)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; (Subtotal)<br/>
D22 &nbsp; =D21*$K$2&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; (Tax)<br/>
D23 &nbsp; =D21+D22&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; (Total due)</div>
<p>Add a payment-tracking column next to the invoice table so one sheet doubles as your receivables log:</p>
<div class="code">I2 &nbsp; =IF(J2&gt;0, "PAID", IF(TODAY()&gt;G2, "OVERDUE", "OPEN"))<br/>
J2 &nbsp; = Amount received (blank until paid)<br/>
K2 &nbsp; = 0.00 &nbsp;(replace with your local sales-tax rate, or 0 if not applicable)</div>
<h2>Three settings that actually change payment speed</h2>
<ul>
  <li><strong>Put the due date in the subject line:</strong> "Invoice #104 - due 12 Dec" gets opened before "Invoice attached".</li>
  <li><strong>State terms on both quote and invoice:</strong> Net 14 or Due on receipt, never "please pay soon".</li>
  <li><strong>Number invoices sequentially and never reuse a number.</strong> Clients' finance teams reconcile by invoice ID.</li>
</ul>
<h2>When one sheet stops being enough</h2>
<p>A single invoice tab works until you have more than ~5 active clients. Then you need clients, quotes, expenses, tax reserve and overdue status linked in one place — that is exactly what the Money Kit's 7-tab workbook solves.</p>
""",
        "faq": [
            ("Can I use Google Sheets instead of Excel?", "Yes. The formulas above are standard spreadsheet syntax and work identically in Google Sheets, Excel and LibreOffice. The Money Kit also ships CSV files for direct Google Sheets import."),
            ("Should I charge sales tax on freelance invoices?", "It depends on your jurisdiction and the client's location. The tax cell is a configurable planning field, not tax advice — confirm your obligations with a qualified accountant."),
            ("What payment terms should I use?", "Net 14 is a balanced default for existing clients; Net 7 or due on receipt for new clients and projects under $1,000. Always agree the terms before work starts."),
            ("Can I charge late fees?", "Only if the rate and terms were agreed in writing before the invoice became due, and only within local legal limits. Check the calculator in the free kit for a contract-safe accrual estimate."),
        ],
    },
    {
        "slug": "how-to-calculate-freelance-hourly-rate",
        "title": "How to Calculate Your Freelance Hourly Rate (Floor Rate Formula)",
        "description": "Stop dividing by 2,080 hours. Use the 4-line freelance floor-rate formula with realistic billable hours, tax reserve and profit margin.",
        "keyword": "how to calculate freelance hourly rate",
        "cta_title": "The Freelancer Money Kit",
        "cta_price": "$39",
        "cta_url": PF + "/freelancer-money-kit",
        "cta_text": "Includes a pricing-floor worksheet, tax-reserve planner and 12-chapter operating playbook.",
        "free_url": PF + "/freelance-rate-overdue-quick-kit",
        "free_text": "Use the free interactive rate calculator first",
        "body": """
<h2>Why the common formula is wrong</h2>
<p>Most advice says: annual salary / 2,080 hours. That assumes 40 billable hours every week of the year, zero unpaid admin, zero holidays, zero sick days, zero sales time and zero overhead. In reality a healthy solo business sells roughly <strong>800 to 1,000 billable hours a year</strong>.</p>
<h2>The 4-line floor-rate formula</h2>
<div class="code">1. Annual costs = target take-home + annual business overhead<br/>
2. Gross revenue needed = Annual costs / (1 - tax reserve % - profit margin %)<br/>
3. Real billable hours = billable weeks x billable hours/week x utilization<br/>
4. <strong>Floor hourly rate = Gross revenue needed / Real billable hours</strong></div>
<h2>Worked example</h2>
<p>Target take-home $72,000, overhead $6,000, tax reserve 25%, profit margin 15%, 46 billable weeks x 22 billable hours x 80% utilization.</p>
<div class="code">Annual costs = 72,000 + 6,000 = 78,000<br/>
Gross needed = 78,000 / (1 - 0.25 - 0.15) = 130,000<br/>
Real hours = 46 x 22 x 0.80 = 809.6<br/>
<strong>Floor rate = 130,000 / 809.6 = $160.57 / hour</strong><br/>
Public starting rate (floor x 1.25) = ~$200 / hour</div>
<h2>Turn the hourly rate into project prices</h2>
<ul>
  <li><strong>Day rate:</strong> floor x 8. Do not discount for a "full day" until utilization is already high.</li>
  <li><strong>Project floor:</strong> floor x your honest hour estimate x 1.2 contingency. Never go below it.</li>
  <li><strong>Retainer:</strong> price the outcome and cap the hours; unlimited revisions are the real margin killer.</li>
</ul>
<h2>What to do when a client asks for a discount</h2>
<p>Reduce scope, not rate. A 20% discount with 100% of the deliverables means you just accepted a 20% pay cut for the same hours. Remove two deliverables or shorten the engagement instead — your floor rate stays intact for every future quote.</p>
""",
        "faq": [
            ("How many hours can a freelancer actually bill per week?", "Most solo operators land between 18 and 25 billable hours per week once sales, proposals, invoicing, admin and delivery overhead are counted. Use 22 as a starting point and track your real number for a month."),
            ("Should I include tax in my hourly rate?", "Yes — gross up your target take-home by your estimated tax reserve. The percentage depends on your jurisdiction and entity type; treat it as a planning estimate, not tax advice."),
            ("What is a profit margin for a solo business?", "10-20% of revenue beyond your own salary is a reasonable target. It funds downtime, tools and the next slow quarter."),
            ("How do I raise my rate with an existing client?", "Give 30 days' notice in writing, tie it to a concrete scope or value change, and apply it to new projects or renewals rather than mid-project."),
        ],
    },
    {
        "slug": "overdue-invoice-email-template",
        "title": "Overdue Invoice Email Templates: 4-Step Escalation Ladder",
        "description": "Copy-and-send overdue invoice email templates for day 1, day 7, day 14 and day 22, plus a calm escalation ladder that protects the relationship.",
        "keyword": "overdue invoice email template",
        "cta_title": "120 Client-Situation AI Prompts",
        "cta_price": "$47",
        "cta_text": "24 real freelance situations x 5 guarded prompts, including late payment, scope creep and price pushback.",
        "cta_url": PF + "/120-client-situation-ai-prompts",
        "free_url": PF + "/freelance-rate-overdue-quick-kit",
        "free_text": "Get the 5 free overdue email scripts",
        "body": """
<h2>The escalation ladder</h2>
<p>The tone changes with the number of days late. Staying calm and specific is far more effective than either apologising or threatening on day one.</p>
<ul>
  <li><strong>Day -3:</strong> courtesy note with the invoice link. No apology, no explanation.</li>
  <li><strong>Day +1 to +7:</strong> friendly nudge asking for a payment date.</li>
  <li><strong>Day +8 to +21:</strong> firm reminder citing agreed terms and a 5-business-day deadline.</li>
  <li><strong>Day +22+:</strong> final notice, pause work, state the next step factually.</li>
</ul>
<h2>Copy-and-send: Day +1 friendly nudge</h2>
<div class="code">Subject: Following up on invoice [###]<br/><br/>
Hi [Name],<br/><br/>
Hope the week is going well. Just checking that invoice [###] ([Amount], due [Date]) landed safely and is in your payment queue.<br/><br/>
Could you confirm a payment date so I can keep my cash-flow planning accurate?<br/><br/>
Thanks,<br/>[Your name]</div>
<h2>Copy-and-send: Day +14 firm reminder</h2>
<div class="code">Subject: Action needed: invoice [###] overdue<br/><br/>
Hi [Name],<br/><br/>
Invoice [###] for [Amount] was due on [Date] and is now [N] days overdue. Per our agreed [Net 14] terms, please arrange payment by [Deadline].<br/><br/>
If there is a genuine issue with the invoice, tell me by [Date] and I will resolve it immediately. Otherwise I will assume payment is in progress.<br/><br/>
Payment link: [link]<br/><br/>
Regards,<br/>[Your name]</div>
<h2>Three rules that matter more than wording</h2>
<ul>
  <li><strong>Pause work when an invoice passes due.</strong> Continuing to deliver teaches the client that payment is optional.</li>
  <li><strong>Keep every message dated and factual.</strong> No emotion, no "I understand things are tight".</li>
  <li><strong>Confirm in writing before charging interest.</strong> Late fees must be in the contract or invoice terms agreed in advance, and within local legal limits.</li>
</ul>
""",
        "faq": [
            ("How many reminders before I pause work?", "Two written reminders plus a clear final notice is standard. Pause work the moment an invoice passes its due date if no payment date has been agreed."),
            ("Should I apologise for chasing an invoice?", "No. You delivered agreed work on agreed terms. A brief, factual note protects the relationship far better than an apologetic one."),
            ("Can I charge late payment interest?", "Only when the rate is stated in your contract or invoice terms before the payment becomes due, and only within your jurisdiction's legal limits. This is not legal advice."),
            ("What if the client says their finance team hasn't processed it?", "Ask for the exact payment date and who to follow up with, then put that date in your calendar. If it slips again, escalate one rung."),
        ],
    },
    {
        "slug": "notion-client-management-dashboard-template",
        "title": "Notion Client & Finance Dashboard: Database Architecture Guide",
        "description": "Learn the 6-database Notion architecture that links clients, projects, quotes, invoices and weekly SOPs — plus a ready-to-import template.",
        "keyword": "notion client management dashboard template",
        "cta_title": "The Freelancer OS - Notion Client & Finance Hub",
        "cta_price": "$79",
        "cta_text": "6 import-ready CSV databases, 8 Notion 2.0 formulas, 6 view blueprints, 12 event-triggered SOPs and a 30-day rollout plan.",
        "cta_url": PF + "/freelancer-os-notion-hub",
        "free_url": PF + "/freelance-rate-overdue-quick-kit",
        "free_text": "Start with the free rate & overdue kit",
        "body": """
<h2>Why most Notion client dashboards fail</h2>
<p>People build one giant "Clients" table and try to stuff every project, invoice and note into it. Within a month the table has 40 columns, no view answers a real question, and the system gets abandoned. The fix is <strong>relational databases with one owner per database</strong>.</p>
<h2>The 6-database architecture</h2>
<ul>
  <li><strong>Clients</strong> — one row per client. Owner: name, status, source, default terms, effective hourly rate.</li>
  <li><strong>Projects</strong> — relation to Clients. Owner: scope, fee, start/due date, status.</li>
  <li><strong>Quotes</strong> — relation to Clients and Projects. Owner: amount, sent date, decision, follow-up date.</li>
  <li><strong>Invoices</strong> — relation to Projects. Owner: amount, due date, paid amount, computed balance and days late.</li>
  <li><strong>Expenses</strong> — relation to Projects (optional). Owner: date, vendor, category, amount.</li>
  <li><strong>SOP / Tasks</strong> — trigger-based checklist, linked to Clients or Invoices.</li>
</ul>
<h2>Three rollups that make the dashboard worth opening</h2>
<div class="code">Clients -> Outstanding Balance &nbsp;= SUM(Invoices.Balance where Status != PAID)<br/>
Projects -> Effective Hourly Rate &nbsp;= Fee / Logged Hours<br/>
Dashboard -> Overdue Total &nbsp;= SUM(Invoices.Balance where Days Late &gt; 0)</div>
<h2>The 20-minute Friday ritual</h2>
<ol>
  <li>Overdue view: send one escalation email per overdue invoice.</li>
  <li>Quote view: follow up on every quote older than 5 business days.</li>
  <li>Project view: flag anything due in the next 14 days.</li>
  <li>Expenses view: log the week's costs and reconcile paid invoices.</li>
</ol>
<p>The whole system works on the free Notion plan; relations, rollups and formulas require no paid upgrade.</p>
""",
        "faq": [
            ("Do I need a paid Notion plan for this?", "No. Relations, rollups, formulas and multiple databases are available on Notion Free."),
            ("How long does setup take?", "About 15 minutes to import the six CSV databases and set Date / Number property types, then one hour to enter your real clients."),
            ("Can I use this alongside Excel or Google Sheets?", "Yes. Many people keep invoices in a spreadsheet for printing and use Notion for pipeline, SOPs and weekly review. The Money Kit covers the spreadsheet side."),
            ("What happens to my data if I stop using the template?", "All data is yours as plain CSV — you can export every database at any time."),
        ],
    },
    {
        "slug": "minimal-dark-vscode-theme-color-palette",
        "title": "Minimal Dark VS Code Theme: Build an Original Low-Strain Palette",
        "description": "Design a calm, original dark editor palette with measured WCAG contrast, plus an installable VS Code JSON theme and matching terminal colors.",
        "keyword": "minimal dark vscode theme color palette",
        "cta_title": "Midnight Studio - Developer Theme & Icon Pack",
        "cta_price": "$29",
        "cta_text": "13 measured color tokens, VS Code / Windows Terminal / CSS / Obsidian themes and 48 hand-drawn SVG icons.",
        "cta_url": PF + "/midnight-studio-theme-pack",
        "free_url": None,
        "free_text": None,
        "body": """
<h2>Why most dark themes tire your eyes</h2>
<p>Pure black (#000000) next to pure white (#FFFFFF) creates halation — the bright text appears to glow against the dark field. And neon syntax colors turn code into a Christmas tree. A comfortable dark theme uses a <strong>softened deep-navy canvas</strong>, warm off-white foreground and a small set of desaturated accents.</p>
<h2>A 9-token starting palette</h2>
<div class="code">Canvas &nbsp;&nbsp;&nbsp;&nbsp; #0E1220 &nbsp;&nbsp; (never pure black)<br/>
Surface &nbsp;&nbsp;&nbsp;&nbsp; #161C2E &nbsp;&nbsp; (sidebar, panels)<br/>
Border &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; #2A3350 &nbsp;&nbsp; (quiet separation)<br/>
Text &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; #E8E6DF &nbsp;&nbsp; (warm off-white, ~14:1 on canvas)<br/>
Muted &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; #8C95AD &nbsp;&nbsp; (comments, ~5.4:1)<br/>
Cyan &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; #6FD3E0 &nbsp;&nbsp; (functions, symbols)<br/>
Violet &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; #B39DDB &nbsp;&nbsp; (keywords, types)<br/>
Amber &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; #E5B95C &nbsp;&nbsp; (strings, constants)<br/>
Coral &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; #E88B8B &nbsp;&nbsp; (errors, warnings only)</div>
<h2>Minimal VS Code theme JSON</h2>
<p>Save this as <code>my-theme.json</code>, then in VS Code: Command Palette → <em>Developer: Install Extension from Location…</em> → select the file.</p>
<div class="code">{
  "name": "My Quiet Dark",
  "type": "dark",
  "colors": {
    "editor.background": "#0E1220",
    "editor.foreground": "#E8E6DF",
    "sideBar.background": "#161C2E",
    "editorLineNumber.foreground": "#8C95AD",
    "editorCursor.foreground": "#E5B95C",
    "editor.selectionBackground": "#2A3350"
  },
  "tokenColors": [
    { "scope": ["comment"], "settings": { "foreground": "#8C95AD", "fontStyle": "italic" } },
    { "scope": ["string"], "settings": { "foreground": "#E5B95C" } },
    { "scope": ["keyword", "storage"], "settings": { "foreground": "#B39DDB" } },
    { "scope": ["entity.name.function"], "settings": { "foreground": "#6FD3E0" } }
  ]
}</div>
<h2>Check contrast before you ship</h2>
<p>Aim for at least <strong>4.5:1</strong> for body text and <strong>3:1</strong> for UI borders and large tokens. Comment text is the usual failure point: it looks "subtle" on a bright monitor and becomes unreadable on a laptop in daylight. Keep muted accents above 4.5:1 on the canvas.</p>
""",
        "faq": [
            ("Is a dark theme actually better for long coding sessions?", "It reduces glare in low light, but legibility depends more on contrast balance than on darkness. Avoid pure black and pure white, and keep surrounding room lighting moderate."),
            ("How do I install a local VS Code color theme?", "Save a .json file with name, type and colors/tokenColors, then run 'Developer: Install Extension from Location…' from the Command Palette and pick that file."),
            ("Can I match my terminal to the editor?", "Yes — reuse the same 9 tokens as the ANSI foreground, background and accent colors in Windows Terminal, iTerm2 or your terminal's color scheme."),
            ("Are the colors in this guide licensed?", "Yes, use this starter palette freely in personal and client projects. The Midnight Studio pack is a fuller, measured 13-token system with matching icons."),
        ],
    },
]

TPL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__ | Zhiqiu Digital Matrix</title>
<meta name="description" content="__DESCRIPTION__">
<link rel="canonical" href="__CANONICAL__">
<meta property="og:title" content="__TITLE__">
<meta property="og:description" content="__DESCRIPTION__">
<meta property="og:type" content="article">
<style>
:root{--bg:#0B0F1C;--card:#131A2C;--ink:#EDEAE2;--muted:#9BA4BA;--gold:#D9B45A;--line:#27314B;--soft:#1B243A}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.7 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
.wrap{max-width:820px;margin:0 auto;padding:32px 22px 80px}a{color:var(--gold);text-decoration:none}a:hover{text-decoration:underline}
nav{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--line);padding-bottom:16px;margin-bottom:34px;font-size:14px}
nav .brand{font-weight:700;letter-spacing:.06em;color:var(--ink)}.crumb{color:var(--muted);font-size:13px;margin-bottom:14px}
h1{font-size:clamp(28px,5vw,40px);line-height:1.22;letter-spacing:-.02em;margin:0 0 14px}
h2{font-size:22px;margin:34px 0 10px;color:#fff;letter-spacing:-.01em}h3{font-size:17px;margin:22px 0 8px}
p,li{color:#D2D6E2}li{margin:6px 0}.lead{color:var(--muted);font-size:17px}
.code{background:var(--card);border:1px solid var(--line);border-left:3px solid var(--gold);border-radius:8px;padding:14px 16px;overflow-x:auto;font:13.5px/1.75 ui-monospace,SFMono-Regular,Consolas,monospace;color:#E8E1CE;white-space:pre-wrap;word-break:break-word}
.cta{background:linear-gradient(135deg,#18223A,#101728);border:1px solid var(--line);border-radius:14px;padding:24px;margin:34px 0}
.cta .tag{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--gold);font-weight:700}
.cta h3{font-size:20px;margin:8px 0 6px}.cta p{color:var(--muted);font-size:14px;margin:0 0 16px}
.btn{display:inline-block;background:var(--gold);color:#101422;font-weight:700;padding:11px 22px;border-radius:8px;font-size:14px}
.btn:hover{text-decoration:none;filter:brightness(1.08)}.free{display:inline-block;margin-left:14px;font-size:13px;color:var(--muted)}
.faq{margin-top:34px}.faq details{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:12px 16px;margin:8px 0}
.faq summary{cursor:pointer;font-weight:600;color:var(--ink)}.faq p{margin:10px 0 2px;font-size:14.5px;color:var(--muted)}
footer{border-top:1px solid var(--line);margin-top:56px;padding-top:22px;color:var(--muted);font-size:13px}
.index{margin:6px 0;padding:14px 16px;background:var(--card);border:1px solid var(--line);border-radius:10px;display:block}
.index strong{display:block;color:var(--ink);font-size:16px}.index span{color:var(--muted);font-size:13.5px}
@media(max-width:600px){.free{display:block;margin:10px 0 0}}
</style>
<script type="application/ld+json">__JSONLD__</script>
</head>
<body><div class="wrap">
<nav><a class="brand" href="__HOME__">ZHIQIU DIGITAL MATRIX</a><a href="__INDEX__">All guides &rarr;</a></nav>
__CONTENT__
</div></body></html>
"""


def render_page(p):
    url = BASE_URL + "/guides/" + p["slug"] + "/"
    cta_free = ('<a class="free" href="%s">%s &rarr;</a>' % (p["free_url"], p["free_text"])) if p.get("free_url") else ""
    content = """
<div class="crumb"><a href="__HOME__">Storefront</a> / <a href="__INDEX__">Guides</a> / __KEYWORD__</div>
<h1>__TITLE__</h1>
<p class="lead">__DESCRIPTION__</p>
__BODY__
<div class="cta">
  <div class="tag">Complete system &middot; __PRICE__</div>
  <h3>__CTA_TITLE__</h3>
  <p>__CTA_TEXT__</p>
  <a class="btn" href="__CTA_URL__">View product &rarr;</a>__CTA_FREE__
</div>
<div class="faq"><h2>Frequently asked questions</h2>__FAQ_HTML__</div>
<footer>Original guide by Zhiqiu Digital Matrix. Planning information only - not legal, tax or financial advice.<br/>
<a href="__HOME__">Browse all digital products &rarr;</a></footer>
"""
    faq_html = "".join(
        "<details><summary>%s</summary><p>%s</p></details>" % (q, a) for q, a in p["faq"]
    )
    content = (content.replace("__HOME__", BASE_URL + "/")
                      .replace("__INDEX__", BASE_URL + "/guides/")
                      .replace("__KEYWORD__", p["keyword"].title())
                      .replace("__TITLE__", p["title"])
                      .replace("__DESCRIPTION__", p["description"])
                      .replace("__BODY__", p["body"].strip())
                      .replace("__PRICE__", p["cta_price"])
                      .replace("__CTA_TITLE__", p["cta_title"])
                      .replace("__CTA_TEXT__", p["cta_text"])
                      .replace("__CTA_URL__", p["cta_url"])
                      .replace("__CTA_FREE__", cta_free)
                      .replace("__FAQ_HTML__", faq_html))
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Storefront", "item": BASE_URL + "/"},
                {"@type": "ListItem", "position": 2, "name": "Guides", "item": BASE_URL + "/guides/"},
                {"@type": "ListItem", "position": 3, "name": p["title"], "item": url},
            ]},
            {"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in p["faq"]
            ]},
            {"@type": "Article", "headline": p["title"], "description": p["description"],
             "author": {"@type": "Organization", "name": "Zhiqiu Digital Matrix"},
             "mainEntityOfPage": url, "inLanguage": "en"},
        ],
    }
    return (TPL.replace("__TITLE__", p["title"])
               .replace("__DESCRIPTION__", p["description"])
               .replace("__CANONICAL__", url)
               .replace("__HOME__", BASE_URL + "/")
               .replace("__INDEX__", BASE_URL + "/guides/")
               .replace("__JSONLD__", json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"))
               .replace("__CONTENT__", content))


def render_index():
    items = "".join(
        '<a class="index" href="__URL__"><strong>__T__</strong><span>__D__</span></a>'
        .replace("__URL__", BASE_URL + "/guides/" + p["slug"] + "/")
        .replace("__T__", p["title"])
        .replace("__D__", p["description"]) for p in PAGES
    )
    content = """
<div class="crumb"><a href="__HOME__">Storefront</a> / Guides</div>
<h1>Practical guides for independent professionals</h1>
<p class="lead">Real formulas, copy-and-send scripts and database blueprints. Each guide links to the tool that saves you the setup time.</p>
__ITEMS__
<footer>Original content by Zhiqiu Digital Matrix. <a href="__HOME__">Browse all products &rarr;</a></footer>
""".replace("__HOME__", BASE_URL + "/").replace("__ITEMS__", items)
    return (TPL.replace("__TITLE__", "Guides")
               .replace("__DESCRIPTION__", "Free practical guides on freelance pricing, invoicing, overdue emails, Notion dashboards and dark editor themes.")
               .replace("__CANONICAL__", BASE_URL + "/guides/")
               .replace("__HOME__", BASE_URL + "/")
               .replace("__INDEX__", BASE_URL + "/guides/")
               .replace("__JSONLD__", "{}")
               .replace("__CONTENT__", content))


def main():
    for p in PAGES:
        d = os.path.join(GUIDES, p["slug"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(render_page(p))
        print("PAGE", p["slug"])
    with open(os.path.join(GUIDES, "index.html"), "w", encoding="utf-8") as f:
        f.write(render_index())
    print("PAGE guides/index.html")


if __name__ == "__main__":
    main()
