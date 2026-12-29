"""Package every product folder into a deliverable ZIP and write publish/products.json."""

import json
import os
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "publish", "dist")
ASSETS = os.path.join(ROOT, "assets")
os.makedirs(DIST, exist_ok=True)

PRODUCTS = [
    {
        "key": "free-quick-kit",
        "name": "The Freelance Rate & Overdue Invoice Quick Kit",
        "price": 0,
        "compareAtPrice": 0,
        "slug": "freelance-rate-overdue-quick-kit",
        "subtitle": "Free 10-Minute Rate Calculator, 4-Step Overdue Ladder & 5 Copy-and-Send Email Scripts",
        "cover": "free-quick-kit-cover.png",
        "gallery": ["money-kit-preview.png", "free-quick-kit-cover.png"],
        "discountCode": None,
        "descriptionHtml": """<p><strong>Free. No email capture, no sign-up, no catch.</strong> Set a rate you can actually live on and get late invoices paid without awkward guesswork. Built for freelancers, consultants and solo studios.</p>
<h3>What is inside the ZIP</h3>
<ul>
  <li><strong>01_Rate_and_Overdue_Calculator.xlsx</strong> - 3 tabs with 13 live formulas: sustainable hourly floor, day/project minimums and contract-safe late-fee accrual.</li>
  <li><strong>02_Quick_Log_Google_Sheets.csv</strong> - import-ready payment tracker for Google Sheets.</li>
  <li><strong>03_Quick_Cheat_Sheet.pdf</strong> - 4-line floor-rate formula, the 4-step overdue ladder and 6 invoice rules that get you paid faster.</li>
  <li><strong>04_Overdue_Email_Scripts.md</strong> - 5 ready-to-send messages from courtesy reminder to final notice.</li>
  <li><strong>05_UPGRADE_PATH.md</strong> - where to go next if you want the full operating system (code LAUNCH20 = 20% off).</li>
  <li><strong>00_START_HERE.md + LICENSE.txt</strong> - 10-minute setup and free sharing license.</li>
</ul>
<h3>Why this is free</h3>
<p>It is the entry point of a structured toolkit for independent professionals. Use it, share it, and upgrade only if the full systems save you more than they cost.</p>
<p><em>Planning aid only - not legal, tax or financial advice.</em></p>""",
    },
    {
        "key": "money-kit",
        "name": "The Freelancer Money Kit",
        "price": 39,
        "compareAtPrice": 59,
        "slug": "freelancer-money-kit",
        "subtitle": "Formula-Driven Invoicing, Quote, Tax-Reserve & Cash Flow System for Excel and Google Sheets",
        "cover": "money-kit-cover.png",
        "gallery": ["money-kit-preview.png", "money-kit-cover.png"],
        "discountCode": "LAUNCH20",
        "descriptionHtml": """<p><strong>For freelancers, consultants and solo studios who are tired of guessing whether they can pay themselves this month.</strong> One download gives you a 7-tab formula-driven money dashboard, printable invoice and quote templates, a tax-reserve calculator, a 12-chapter operating playbook and 12 ready-to-send client email scripts.</p>
<h3>What you get the second you pay</h3>
<ul>
  <li><strong>01_Master_Dashboard.xlsx</strong> - 7 linked tabs (Dashboard, Settings, Clients, Quotes, Invoices, Expenses, Tax Reserve) with 23 live formulas: outstanding, overdue, days late, quote conversion and net operating cash.</li>
  <li><strong>02_Invoice_Template.xlsx</strong> - clean, sendable invoice with automatic subtotal, tax and total.</li>
  <li><strong>03_Quote_Template.xlsx</strong> - project quote with 50% deposit and balance formulas.</li>
  <li><strong>04_Google_Sheets_Import_*.csv</strong> - clean CSV headers for 5-minute Google Sheets setup.</li>
  <li><strong>05_Money_Playbook.pdf</strong> - pricing floor formula, invoice terms, 4-step overdue escalation ladder, tax-reserve discipline and weekly money ritual.</li>
  <li><strong>06_Client_Email_Scripts.md</strong> - 12 copy-and-send scripts from quote follow-up to final notice.</li>
  <li><strong>00_START_HERE.md + LICENSE.txt</strong> - fast setup and clear commercial usage terms.</li>
</ul>
<h3>Why this kit is different</h3>
<ul>
  <li><strong>Built around real situations</strong> - the overdue ladder and email scripts match the exact day a payment slips.</li>
  <li><strong>Real formulas, not static tables</strong> - enter an invoice once and the dashboard recalculates automatically.</li>
  <li><strong>Works in Excel, Google Sheets and LibreOffice</strong> - no add-ins, no subscriptions, no macros.</li>
  <li><strong>Use for your own clients</strong> - personal and client-work usage included (resale of the template itself is not).</li>
</ul>
<h3>Format &amp; refund</h3>
<p>Instant ZIP download. 30-day no-questions-asked refund - contact us before opening a dispute so we can make it right.</p>
<h3>FAQ</h3>
<p><strong>Do I need accounting software?</strong> No. This is a lightweight operating layer; export your ledger for your accountant any time.<br/>
<strong>Does it calculate my taxes?</strong> It reserves a configurable percentage of income as a planning aid, not tax advice. Set your rate with a qualified accountant.<br/>
<strong>Is it Google Sheets ready?</strong> Yes - upload the XLSX files or start from the included CSVs.</p>""",
    },
    {
        "key": "midnight-studio",
        "name": "Midnight Studio - Developer Theme & Icon Pack",
        "price": 29,
        "compareAtPrice": 49,
        "slug": "midnight-studio-theme-pack",
        "subtitle": "Original Dark Color System, VS Code / Terminal / Obsidian Themes & 48 Hand-Drawn SVG Icons",
        "cover": "midnight-studio-cover.png",
        "gallery": ["midnight-studio-preview.png", "midnight-studio-cover.png"],
        "discountCode": "LAUNCH20",
        "descriptionHtml": """<p><strong>For developers and makers who want a calm, cohesive dark workspace without installing someone else's signature color scheme.</strong> One download gives you an original 13-token palette with measured WCAG contrast ratios, four ready-to-install theme targets and 48 hand-authored geometric SVG icons.</p>
<h3>What you get the second you pay</h3>
<ul>
  <li><strong>themes/midnight-studio-vscode.json</strong> - complete VS Code workbench palette plus 16 syntax token rules, installable as a local extension in 60 seconds.</li>
  <li><strong>themes/midnight-studio-windows-terminal.json</strong> - 16-color ANSI scheme ready to paste into Windows Terminal settings.json.</li>
  <li><strong>themes/midnight-studio.css</strong> - CSS custom properties, component classes and syntax token styles for any web project.</li>
  <li><strong>themes/midnight-studio-obsidian.css</strong> - Obsidian dark-mode CSS snippet.</li>
  <li><strong>icons/ (48 SVG files + icon-sheet.html)</strong> - 24x24 geometric line icons with 1.6px strokes and currentColor; open the HTML sheet to preview all of them at once.</li>
  <li><strong>01_Color_Specification.pdf</strong> - every HEX value, role, measured contrast ratio on the primary canvas and install steps.</li>
  <li><strong>00_START_HERE.md + LICENSE.txt</strong> - clear setup and commercial usage license.</li>
</ul>
<h3>Design details</h3>
<ul>
  <li><strong>Original palette</strong> - deep indigo canvas with softened cyan, violet, amber, mint and coral accents; no neon eye-strain.</li>
  <li><strong>Measured legibility</strong> - WCAG 2.1 contrast ratios documented for all 13 roles against the #0E1220 canvas.</li>
  <li><strong>Zero third-party assets</strong> - every color value and SVG path is hand-authored for this pack; no icon fonts or borrowed themes.</li>
  <li><strong>Commercial license included</strong> - use in unlimited personal and client projects without attribution.</li>
</ul>
<h3>Format &amp; refund</h3>
<p>Instant ZIP download. 30-day no-questions-asked refund - contact us before opening a dispute so we can make it right.</p>
<h3>FAQ</h3>
<p><strong>Does it work on macOS / Linux?</strong> Yes for VS Code, web CSS and the SVG icons; the Windows Terminal scheme is Windows-specific.<br/>
<strong>Are the icons pure SVG?</strong> Yes - scale cleanly, inherit currentColor when inlined, no font dependency.<br/>
<strong>Can I use this in client work?</strong> Yes, commercial use in client websites and apps is included; reselling the asset pack itself is not.</p>""",
    },
    {
        "key": "client-prompts",
        "name": "120 Client-Situation AI Prompts",
        "price": 47,
        "compareAtPrice": 79,
        "slug": "120-client-situation-ai-prompts",
        "subtitle": "24 Real Freelance Situations x 5 Guarded Prompts - Sorted by the Moment You Are In, Not by AI Tool",
        "cover": "client-prompts-cover.png",
        "gallery": ["client-prompts-preview.png", "client-prompts-cover.png"],
        "discountCode": "LAUNCH20",
        "descriptionHtml": """<p><strong>For freelancers, consultants and solo studios who already have ChatGPT or Claude open and still don't know what to type when a client goes quiet, an invoice is 30 days late, or someone asks for 'one more quick change'.</strong> This is a situation-first prompt library: 24 real client moments, 5 carefully structured prompts for each, 120 in total.</p>
<h3>What you get the second you pay</h3>
<ul>
  <li><strong>03_120_Prompts_Handbook.pdf</strong> - 40-page printable / tablet-friendly handbook with a full situation index and all 120 copy-ready prompts.</li>
  <li><strong>01_120_Prompts_Full.md</strong> - plain-text version for fast copy-paste in any editor.</li>
  <li><strong>02_Notion_Prompt_Library.csv</strong> - one row per prompt with ID, situation, use-when, status and notes; imports straight into Notion or Airtable.</li>
  <li><strong>04_Quick_Index.txt</strong> - one-screen lookup from situation to prompt ID range.</li>
  <li><strong>00_START_HERE.md + LICENSE.txt</strong> - 2-minute start and commercial usage terms.</li>
</ul>
<h3>Why situation-first beats another generic prompt dump</h3>
<ul>
  <li><strong>Organized the way you actually work</strong> - 'Invoice is 7, 30 or 60 days overdue', 'Client says too expensive', 'Scope keeps expanding' - not 'Email / Writing / Analysis'.</li>
  <li><strong>Every prompt carries its own context variables, output format, tone and guardrails</strong> against invented numbers, fake testimonials and legal or tax claims.</li>
  <li><strong>Priced by the problem</strong> - recovering one late invoice or saving one awkward rate conversation pays for the pack many times over.</li>
  <li><strong>Tool-agnostic</strong> - works with ChatGPT, Claude, Gemini or any capable assistant; no paid plugin required.</li>
</ul>
<h3>Format &amp; refund</h3>
<p>Instant ZIP download. 30-day no-questions-asked refund - contact us before opening a dispute so we can make it right.</p>
<h3>FAQ</h3>
<p><strong>Are these legal or tax templates?</strong> No. Prompts include explicit guardrails and are writing aids, not professional advice.<br/>
<strong>Can I use the outputs for client work?</strong> Yes, commercial use is licensed; review every output before sending.<br/>
<strong>Will these work in Claude / Gemini?</strong> Yes - prompts are plain structured text with no tool-specific syntax.</p>""",
    },
    {
        "key": "freelancer-os",
        "name": "The Freelancer OS - Notion Client & Finance Hub",
        "price": 79,
        "compareAtPrice": 129,
        "slug": "freelancer-os-notion-hub",
        "subtitle": "6 Import-Ready Notion Databases, 8 Paste-Ready Formulas, 6 Views & 12 Operating SOPs for Solo Studios",
        "cover": "freelancer-os-cover.png",
        "gallery": ["freelancer-os-preview.png", "freelancer-os-cover.png"],
        "discountCode": "LAUNCH20",
        "descriptionHtml": """<p><strong>For freelancers and solo studios who have outgrown a spreadsheet but do not want to pay $20/month for project software.</strong> This is a complete Notion operating system for clients, projects, invoices, expenses and weekly reviews - with real sample data, working formulas and the SOPs that turn it into a habit.</p>
<h3>What you get the second you pay</h3>
<ul>
  <li><strong>6 CSV databases ready for Notion import</strong> - Clients, Projects, Invoices, Expenses, Weekly Review and SOP Library, pre-filled with 40 realistic sample rows so you can verify formulas before replacing them.</li>
  <li><strong>07_Notion_Formulas.md</strong> - 8 paste-ready Notion 2.0 formulas: Days Overdue, Invoice Health, Effective Hourly Rate, Deposit Due, Margin Proxy, Client Health Rollup, Weekly Target and Rate Floor Check.</li>
  <li><strong>08_Views_Blueprint.md</strong> - exact filters, sorts and groupings for 6 views (Active Roster, Delivery Board, Deadline Radar, Collections Queue, Cash Received, Trend), plus the 3 Relations and 1 Rollup that turn flat tables into a connected system.</li>
  <li><strong>09_Setup_and_SOP_Manual.pdf</strong> - 6-page setup manual: 15-minute import, wiring guide, formula reference, the 20-minute Friday money ritual, 4-step overdue escalation ladder, pricing floor and troubleshooting.</li>
  <li><strong>10_30_Day_Implementation_Plan.md</strong> - day-by-day rollout from import to quarter-end pricing review.</li>
  <li><strong>00_START_HERE.md + LICENSE.txt</strong> - 3-minute setup and clear commercial usage terms.</li>
</ul>
<h3>Why this is worth $79</h3>
<ul>
  <li><strong>Structured decisions, not blank databases</strong> - every view answers one question you actually ask each week; every SOP has a trigger and a checklist.</li>
  <li><strong>Money visibility built in</strong> - know your effective hourly rate and your overdue balance before you take the next client.</li>
  <li><strong>No subscription, no lock-in</strong> - works on the free Notion plan; all data is yours as plain CSV.</li>
  <li><strong>Proven architecture</strong> - 4 core linked databases, 2 supporting databases, 12 event-triggered procedures.</li>
</ul>
<h3>Pairs with the rest of the matrix</h3>
<p>Use <strong>The Freelancer Money Kit</strong> ($39) when you need printable invoices and Excel/Google Sheets formulas, and <strong>120 Client-Situation AI Prompts</strong> ($47) for exact wording when an invoice is overdue or a client pushes back on scope.</p>
<h3>Format &amp; refund</h3>
<p>Instant ZIP download. 30-day no-questions-asked refund - contact us before opening a dispute so we can make it right.</p>
<h3>FAQ</h3>
<p><strong>Do I need a paid Notion plan?</strong> No. Relations, rollups, formulas and six databases work on Free.<br/>
<strong>Will CSV import preserve my columns?</strong> Yes - keep the CSV headers unchanged and set Date / Number property types after import; the manual walks through it.<br/>
<strong>Is this legal or tax advice?</strong> No. It is an operating framework and planning aid; verify obligations with qualified professionals.</p>""",
    },
]


def package_all():
    out = []
    for p in PRODUCTS:
        src = os.path.join(ROOT, "products", p["key"])
        bundle = os.path.join(DIST, p["key"] + ".zip")
        with zipfile.ZipFile(bundle, "w", zipfile.ZIP_DEFLATED) as z:
            for dp, dns, fns in os.walk(src):
                dns.sort()
                for fn in sorted(fns):
                    full = os.path.join(dp, fn)
                    z.write(full, os.path.relpath(full, src).replace("\\", "/"))
        cover = os.path.join(ASSETS, p["cover"])
        gallery = [os.path.join(ASSETS, g) for g in p["gallery"]]
        for f in [cover] + gallery:
            assert os.path.exists(f), f
        cfg = {
            "key": p["key"],
            "name": p["name"],
            "price": p["price"],
            "compareAtPrice": p["compareAtPrice"],
            "slug": p["slug"],
            "subtitle": p["subtitle"],
            "descriptionHtml": p["descriptionHtml"],
            "bundle": bundle,
            "cover": cover,
            "gallery": gallery,
            "discountCode": p["discountCode"],
        }
        out.append(cfg)
        print("PACKAGED:", p["key"], "%.1f KB" % (os.path.getsize(bundle) / 1024))
    with open(os.path.join(ROOT, "publish", "products.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print("WROTE publish/products.json")


if __name__ == "__main__":
    package_all()
