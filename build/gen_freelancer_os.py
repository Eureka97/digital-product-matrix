"""Generate 'The Freelancer OS - Notion Client & Finance Hub' ($79).

Zero third-party dependencies. Builds Notion-importable CSV databases,
paste-ready Notion formulas, view blueprints, a 30-day rollout plan and a
multi-page PDF setup/SOP manual.
"""

import csv
import os

from minipdf import MiniPDF, NAVY, GOLD, INK, MUTED

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "products", "freelancer-os")
os.makedirs(OUT, exist_ok=True)


def write_csv(name, headers, rows):
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(headers)
        for r in rows:
            w.writerow(r)
    print("CSV", name, len(rows), "rows")


def write_text(name, content):
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print("TXT", name, len(content), "chars")


def build_csv_databases():
    # 1. Clients
    write_csv(
        "01_Notion_Import_Clients.csv",
        ["Client Name", "Status", "Industry", "Contact Email", "Source",
         "Monthly Retainer (USD)", "Payment Terms", "Health", "Start Date", "Notes"],
        [
            ["Northwind Studio", "Active", "Brand & Design", "hello@northwind.example", "Referral", "2400", "Net 15", "Green", "2026-02-01", "Quarterly brand sprints; decision-maker is Maya."],
            ["Cedar & Co.", "Active", "E-commerce", "ops@cedarco.example", "LinkedIn", "0", "50% deposit / Net 14", "Green", "2026-04-12", "Project-based; prefers Loom updates."],
            ["Harborlight Labs", "Active", "SaaS", "finance@harborlight.example", "Warm intro", "3800", "Net 15", "Yellow", "2026-01-20", "Scope expands often; use written change orders."],
            ["Atelier Sol", "Paused", "Hospitality", "studio@ateliersol.example", "Website", "0", "Net 30", "Yellow", "2026-03-08", "Re-engage in Q1 with a small audit offer."],
            ["Brightpath Education", "Active", "Education", "team@brightpath.example", "Referral", "1500", "Net 10", "Green", "2026-05-01", "Monthly content retainer; autopay on file."],
            ["Kestrel Hardware", "Completed", "Hardware", "procurement@kestrel.example", "Outbound", "0", "Net 30", "Green", "2025-11-03", "Delivered and closed; ask for case study permission."],
            ["Vela Wellness", "Prospect", "Wellness", "founder@velawellness.example", "Newsletter", "0", "TBD", "Green", "2026-12-10", "Discovery call booked; needs a 3-tier quote."],
        ],
    )

    # 2. Projects
    write_csv(
        "02_Notion_Import_Projects.csv",
        ["Project", "Client", "Stage", "Deliverable", "Quote (USD)", "Deposit %",
         "Start Date", "Due Date", "Estimated Hours", "Status", "Notes"],
        [
            ["Q1 Brand Refresh", "Northwind Studio", "Discovery", "Identity system + guidelines", "4800", "50", "2026-12-01", "2027-01-15", "42", "On Track", "Kickoff notes in SOP-04."],
            ["Holiday Storefront", "Cedar & Co.", "Delivery", "Landing page + email set", "3200", "50", "2026-11-10", "2026-12-20", "28", "At Risk", "Awaiting final copy since 12-14."],
            ["Onboarding Rewrite", "Harborlight Labs", "In Review", "12 lifecycle emails", "6500", "40", "2026-10-20", "2026-12-18", "55", "On Track", "Round 2 feedback due Friday."],
            ["Monthly Content Retainer", "Brightpath Education", "Delivery", "8 articles + 4 social packs", "1500", "0", "2026-12-01", "2026-12-31", "22", "On Track", "Recurring; invoice on the 1st."],
            ["Website Audit", "Atelier Sol", "Paused", "40-point UX & SEO audit", "1800", "50", "2026-09-05", "2026-10-01", "16", "Blocked", "Client paused for budget reasons."],
        ],
    )

    # 3. Invoices
    write_csv(
        "03_Notion_Import_Invoices.csv",
        ["Invoice #", "Client", "Project", "Amount (USD)", "Sent Date", "Due Date",
         "Status", "Paid Date", "Deposit or Balance", "Notes"],
        [
            ["INV-2026-041", "Northwind Studio", "Q1 Brand Refresh", "2400", "2026-12-01", "2026-12-16", "Paid", "2026-12-11", "Deposit", ""],
            ["INV-2026-042", "Cedar & Co.", "Holiday Storefront", "1600", "2026-11-10", "2026-11-24", "Paid", "2026-11-18", "Deposit", ""],
            ["INV-2026-043", "Cedar & Co.", "Holiday Storefront", "1600", "2026-12-14", "2026-12-28", "Overdue", "", "Balance", "Day 1 reminder scheduled."],
            ["INV-2026-044", "Harborlight Labs", "Onboarding Rewrite", "2600", "2026-10-20", "2026-11-04", "Paid", "2026-11-02", "Deposit", ""],
            ["INV-2026-045", "Harborlight Labs", "Onboarding Rewrite", "3900", "2026-12-05", "2026-12-20", "Sent", "", "Balance", "Watch scope creep before final."],
            ["INV-2026-046", "Brightpath Education", "Monthly Retainer", "1500", "2026-12-01", "2026-12-11", "Paid", "2026-12-08", "Retainer", "Autopay."],
            ["INV-2026-047", "Atelier Sol", "Website Audit", "900", "2026-09-05", "2026-10-05", "Overdue", "", "Deposit", "Escalation ladder: step 3."],
        ],
    )

    # 4. Expenses
    write_csv(
        "04_Notion_Import_Expenses.csv",
        ["Date", "Vendor", "Category", "Project", "Amount (USD)", "Billable", "Reimbursed", "Note"],
        [
            ["2026-12-02", "Adobe", "Software", "All", "59.99", "No", "No", "Monthly Creative Cloud"],
            ["2026-12-04", "Figma", "Software", "All", "15.00", "No", "No", "Professional plan"],
            ["2026-12-06", "Fontspring", "Assets", "Q1 Brand Refresh", "120.00", "Yes", "Yes", "Commercial font license, pass-through"],
            ["2026-12-11", "Stocksy", "Assets", "Holiday Storefront", "85.00", "Yes", "No", "Add to final invoice"],
            ["2026-12-15", "Notion", "Software", "All", "10.00", "No", "No", "Plus plan"],
            ["2026-12-18", "Loom", "Software", "All", "15.00", "No", "No", "Client updates"],
        ],
    )

    # 5. Weekly review
    write_csv(
        "05_Notion_Import_Weekly_Review.csv",
        ["Week Of", "Revenue Collected (USD)", "Invoiced (USD)", "Overdue (USD)",
         "New Leads", "Invoices Sent", "Hours Worked", "Effective Rate (USD/h)",
         "Top Risk", "Next Week Focus"],
        [
            ["2026-11-30", "2600", "3900", "2500", "2", "2", "31", "83.87", "Atelier Sol overdue 55 days", "Send final notice; finish Onboarding Rewrite"],
            ["2026-12-07", "1500", "1500", "2500", "1", "1", "28", "53.57", "Cedar & Co. balance due 12-28", "Collect deposit; scope-lock Harborlight"],
            ["2026-12-14", "2400", "1600", "2500", "3", "2", "34", "70.59", "Holiday Storefront copy blocker", "Send day-1 reminder; book Vela discovery"],
        ],
    )

    # 6. SOP library
    write_csv(
        "06_Notion_Import_SOP_Library.csv",
        ["SOP ID", "Title", "Trigger", "Owner", "Frequency", "Checklist", "Linked Product"],
        [
            ["SOP-01", "New lead intake", "Inbound enquiry", "You", "Per lead", "Qualify budget -> send 3-tier quote -> book 20-min call", "120 Client-Situation AI Prompts"],
            ["SOP-02", "Quote to signed agreement", "Call completed", "You", "Per deal", "Send quote -> 50% deposit -> written SOW -> kickoff date", "The Freelancer Money Kit"],
            ["SOP-03", "Kickoff & expectations", "Deposit cleared", "You", "Per project", "Send kickoff brief -> shared view -> milestone calendar -> comms cadence", "The Freelancer OS"],
            ["SOP-04", "Change-order handling", "Scope request arrives", "You", "As needed", "Acknowledge -> list impact -> price add-on -> written approval", "120 Client-Situation AI Prompts"],
            ["SOP-05", "Invoice dispatch", "Milestone hit", "You", "Per milestone", "Log in Invoices -> set due date -> send with SOP link -> schedule reminders", "The Freelancer Money Kit"],
            ["SOP-06", "Overdue escalation ladder", "Days 1 / 7 / 14 / 30", "You", "As needed", "Friendly nudge -> firm reminder -> pause notice -> final notice", "The Freelancer Money Kit"],
            ["SOP-07", "Weekly money ritual", "Every Friday 15:00", "You", "Weekly", "Reconcile invoices -> review overdue -> update effective rate -> plan next week", "The Freelancer OS"],
            ["SOP-08", "Monthly tax reserve", "1st of month", "You", "Monthly", "Sum collected -> move reserve % -> export CSV for accountant", "The Freelancer Money Kit"],
            ["SOP-09", "Client health check", "Monthly", "You", "Monthly", "Green/Yellow/Red -> send value recap -> identify upsell or exit", "The Freelancer OS"],
            ["SOP-10", "Delivery & handoff", "Final balance paid", "You", "Per project", "Package files -> 15-min walkthrough Loom -> request testimonial", "The Freelancer OS"],
            ["SOP-11", "Testimonial request", "3 days after handoff", "You", "Per project", "Ask for one specific result quote -> store in SOP library", "120 Client-Situation AI Prompts"],
            ["SOP-12", "Quarterly pricing review", "First week of quarter", "You", "Quarterly", "Compute effective rate -> raise floor if below target -> update quotes", "The Freelancer OS"],
        ],
    )


FORMULAS = r"""# 8 Paste-Ready Notion Formulas

Every formula below is written in **Notion formula syntax 2.0**. Create the property
of type `Formula`, paste the text, and press Enter. Where a property name appears
in quotes, either rename your CSV column to match or swap the name inside the formula.

---

## F-01 | Days Overdue (Number)
Property type: Formula -> Number
Purpose: shows how many days an unpaid invoice is past due; 0 when not overdue.

```
if(
  prop("Status") == "Paid" or empty(prop("Due Date")),
  0,
  if(
    dateBetween(today(), prop("Due Date"), "days") > 0,
    dateBetween(today(), prop("Due Date"), "days"),
    0
  )
)
```

---

## F-02 | Invoice Health (Select-like text)
Property type: Formula -> Text
Purpose: color-coded status you can filter on in a Board view.

```
if(prop("Status") == "Paid", "Paid",
if(prop("Status") == "Overdue", "Overdue",
if(dateBetween(prop("Due Date"), today(), "days") <= 3, "Due Soon", "Open")))
```

---

## F-03 | Effective Hourly Rate (Number, USD/h)
Property type: Formula -> Number
Purpose: tells you what a project actually paid per hour, after estimated hours.

```
if(
  prop("Estimated Hours") > 0 and prop("Quote (USD)") > 0,
  round(prop("Quote (USD)") / prop("Estimated Hours") * 100) / 100,
  0
)
```

---

## F-04 | Deposit Due (Number, USD)
Property type: Formula -> Number
Purpose: exact amount to ask for at signature.

```
round(prop("Quote (USD)") * prop("Deposit %") / 100 * 100) / 100
```

---

## F-05 | Project Margin Proxy (Number, USD)
Property type: Formula -> Number
Purpose: quote minus estimated direct cost (add a `Direct Cost (USD)` number property).

```
prop("Quote (USD)") - prop("Direct Cost (USD)")
```

---

## F-06 | Client Health Rollup (Text)
Property type: Formula on the Clients database (roll up "Status" from Invoices first
as `Invoice Statuses`).
Purpose: surfaces clients who quietly become a collections risk.

```
if(contains(prop("Invoice Statuses"), "Overdue"), "RED - Invoice Overdue",
if(prop("Monthly Retainer (USD)") > 0, "GREEN - Retainer", "YELLOW - Project Only"))
```

---

## F-07 | Weekly Cash Collected (Number, USD)
Property type: Formula -> Number on the Weekly Review database,
summing a rolled-up `Paid Amount` from Invoices filtered to Paid Date in that week.
Simpler standalone version when you track `Revenue Collected (USD)` directly:

```
if(prop("Revenue Collected (USD)") >= prop("Target Revenue (USD)"), "On Target", "Below Target")
```

---

## F-08 | Effective Rate vs Floor (Text)
Property type: Formula -> Text on Projects.
Add a `Rate Floor (USD/h)` number property first (recommended: 75-100 for solo consultants).

```
if(prop("Effective Rate (USD/h)") >= prop("Rate Floor (USD/h)"),
  "Above Floor",
  "Below Floor - Reprice")
```

---

## Debugging checklist
- Formula returns `Cannot find property` -> check exact spelling and capitalization.
- `dateBetween` argument order is (later_date, earlier_date, unit).
- Property names with spaces must be wrapped in double quotes.
- Notion requires the property name on the right of `prop("...")` to exist in that database.
"""

BLUEPRINTS = r"""# 6 Database Views Blueprint

Build these six views across your four core databases. Each view answers one
question; if a view does not answer a question you ask at least weekly, delete it.

---

## 1. Clients -> "Active Roster" (Table)
- Filter: `Status` is `Active`
- Sort: `Monthly Retainer (USD)` descending, then `Client Name` ascending
- Visible properties: Client Name, Status, Monthly Retainer, Payment Terms, Health, Notes
- Use: every Monday, scan for Yellow/Red accounts before doing new sales work.

## 2. Projects -> "Delivery Board" (Board)
- Group by: `Stage` (Discovery -> Proposal -> Delivery -> In Review -> Done)
- Filter: `Status` is not `Blocked`
- Sort: `Due Date` ascending
- Card properties: Client, Due Date, Quote, Status
- Use: daily 5-minute check of what actually moves this week.

## 3. Projects -> "Deadline Radar" (Calendar)
- Calendar by: `Due Date`
- Filter: `Stage` is `Delivery` or `In Review`
- Use: spot weeks where two deliverables collide; renegotiate before slipping.

## 4. Invoices -> "Collections Queue" (Board)
- Group by: `Invoice Health` (F-02)
- Filter: `Status` is not `Paid`
- Sort: `Days Overdue` (F-01) descending
- Use: Friday money ritual. Work top-to-bottom; never work from email inbox order.

## 5. Invoices -> "Cash Received" (Timeline / Table)
- Filter: `Status` is `Paid`
- Sort: `Paid Date` descending
- Rollup: sum of `Amount (USD)` by month
- Use: verify tax reserve and answer "how much did I actually collect?" in 10 seconds.

## 6. Weekly Review -> "Trend" (Table + Chart)
- Sort: `Week Of` descending
- Visible: Week Of, Revenue Collected, Invoiced, Overdue, Effective Rate, Top Risk
- Use: quarterly pricing review. If effective rate is below your floor for 3 consecutive weeks, raise prices or cut low-margin work.

---

## Relations to wire once after CSV import
Notion CSV import creates flat tables. Add these three Relation properties manually
(2 minutes each) to turn a spreadsheet into a real operating system:

| From | Relation property | To | Why |
| --- | --- | --- | --- |
| Projects | Client | Clients | One client, many projects; roll up retainer & health |
| Invoices | Client + Project | Clients / Projects | Trace every dollar to the work that earned it |
| Expenses | Project | Projects | Capture pass-through costs before final invoice |

Then add one **Rollup** on Clients: `Total Invoiced` = sum of `Amount (USD)` from
the Invoices relation. That single rollup makes F-06 possible.
"""

PLAN = r"""# 30-Day Implementation Plan

Goal: a working client + finance hub by Day 7, and a clean weekly habit by Day 30.
Do not customize the template before you have used it once unchanged.

---

## Week 1 - Import and wire (90 minutes total)

**Day 1 (20 min):** Duplicate the workspace. Import all 6 CSV files into Notion as
databases. Set `Date` and `USD` properties to the correct types (Date / Number).

**Day 2 (15 min):** Add the three Relation properties from `08_Views_Blueprint.md`
and the one `Total Invoiced` rollup on Clients.

**Day 3 (15 min):** Paste formulas F-01, F-02, F-03, F-04 into Invoices and Projects.
Check the sample rows: INV-2026-043 should show `Days Overdue` > 0.

**Day 4 (20 min):** Build the six views. Pin Collections Queue and Delivery Board
to your sidebar favorites.

**Day 5-7 (20 min):** Replace sample rows with your real active clients, open
projects, and unpaid invoices. Leave completed history out for now.

## Week 2 - Run the first loop

**Day 8:** Send every invoice that is due this week from the Collections Queue view.
**Day 9:** Write SOP-03 and SOP-05 in your own words inside the SOP database.
**Day 10:** Run the first Friday money ritual (SOP-07) using the checklist in the manual.
**Day 11-14:** Move all active client conversations into the Client Health field.

## Week 3 - Close the money leaks

**Day 15:** Compute effective hourly rate (F-03) for every active project.
**Day 16:** Mark every project below your rate floor (F-08) and write one repricing note.
**Day 17:** Run SOP-06 (overdue ladder) on anything in RED.
**Day 18-21:** Add your real pass-through expenses to Expenses and link each to a project.

## Week 4 - Make it automatic

**Day 22:** Create a Notion template button for "New Client" and "New Invoice".
**Day 23:** Set a recurring Friday 15:00 calendar block for the money ritual.
**Day 24:** Set a recurring 1st-of-month block for tax reserve (SOP-08).
**Day 25-28:** Export your first month of Invoices CSV and reconcile against your bank.
**Day 29-30:** Run SOP-12 (quarterly pricing review) on the numbers you collected.

---

## Success criteria (Day 30)
- [ ] Every unpaid invoice has a status, due date and next action.
- [ ] You know your effective hourly rate on every active project.
- [ ] You have not missed a Friday money ritual.
- [ ] Your tax reserve matches a configurable percentage of collected revenue.
- [ ] You spent less than 10 minutes per week maintaining the system.
"""

START_HERE = r"""# START HERE - The Freelancer OS

Welcome. This is a **Notion workspace blueprint**, not a SaaS subscription.
You get import-ready CSV databases, paste-ready formulas, view blueprints,
12 operating SOPs and a 30-day rollout plan.

## 3-minute setup
1. Open Notion -> New page -> title it "Freelancer OS".
2. For each file `01` through `06`, use **Import -> CSV** to create a database.
3. Fix property types: Date columns -> Date; USD columns -> Number; Deposit % -> Number.
4. Open `08_Views_Blueprint.md` and wire the 3 Relations + 1 Rollup.
5. Open `09_Setup_and_SOP_Manual.pdf` for the full walkthrough.

## What to read first
- `09_Setup_and_SOP_Manual.pdf` - chapters 1-3 cover setup and the weekly ritual.
- `07_Notion_Formulas.md` - paste-ready formulas (F-01 to F-08).
- `10_30_Day_Implementation_Plan.md` - day-by-day rollout.
- `06_Notion_Import_SOP_Library.csv` - 12 repeatable operating procedures.

## Pairs well with
- **The Freelancer Money Kit** ($39) - Excel/Google Sheets invoicing and tax reserve
  if you prefer spreadsheets or need printable invoices and quotes.
- **120 Client-Situation AI Prompts** ($47) - wording for the exact moments the
  SOPs trigger (overdue invoice, scope creep, rate objection).

## License
Personal and client-work use included. You may adapt the files freely for your own
business or a client's business. Reselling, redistributing or repackaging the
template itself is not permitted. No legal or tax advice is provided; reserve
rates are planning aids only - confirm with a qualified accountant.

Questions: reply to your Pocketsflow receipt email.
"""


def build_manual_pdf():
    pdf = MiniPDF(title="THE FREELANCER OS", margin=46)

    # Cover
    pdf.space(120)
    pdf.rect(pdf.margin, pdf.y - 210, 595.28 - 2 * pdf.margin, 210, fill=NAVY)
    pdf.text(595.28 / 2, pdf.y - 55, "THE FREELANCER OS", 24, "bold", (0.955, 0.918, 0.820), "center")
    pdf.text(595.28 / 2, pdf.y - 85, "Notion Client & Finance Hub", 13, "serif", GOLD, "center")
    pdf.line(pdf.margin + 60, pdf.y - 108, 595.28 - pdf.margin - 60, pdf.y - 108, GOLD, 1.0)
    pdf.text(595.28 / 2, pdf.y - 138, "Setup Manual & Operating SOPs", 11, "regular", (0.955, 0.918, 0.820), "center")
    pdf.text(595.28 / 2, pdf.y - 168, "Version 1.0  |  Personal & Client-Work License", 8.5, "italic", (0.80, 0.78, 0.72), "center")
    pdf.y -= 240
    pdf.paragraph("A single operating system for solo studios: know who you are serving, what you owe them, what you are owed, and what your time is actually worth. Built to run in Notion with zero subscriptions beyond the free plan.", 10.5, 16)
    pdf.space(14)
    pdf.heading("What is inside", 14)
    for b in [
        "6 CSV databases, pre-filled with realistic sample data (Clients, Projects, Invoices, Expenses, Weekly Review, SOP Library)",
        "8 paste-ready Notion formulas (Days Overdue, Invoice Health, Effective Rate, Deposit Due, Client Health and more)",
        "6 database views with exact filters, sorts and groupings",
        "12 operating SOPs triggered by real events, not by calendar guesswork",
        "A 30-day implementation plan and a weekly money ritual",
    ]:
        pdf.bullet(b)
    pdf._new_page()

    # Chapter 1
    pdf.heading("01 | Architecture: four databases, one truth", 15)
    pdf.paragraph("Most freelancers run their business in five places: an email inbox, a spreadsheet, a notes app, a calendar and a head full of half-remembered promises. The Freelancer OS collapses that into four linked databases.")
    for title, body in [
        ("Clients", "Identity, payment terms, retainer, health status. The parent record. Every dollar and every deliverable traces back here."),
        ("Projects", "Scope, quote, deposit, start and due dates, estimated hours. The work you promised."),
        ("Invoices", "Amount, sent and due dates, status, paid date, deposit-or-balance flag. The money you earned."),
        ("Expenses", "Direct costs, pass-through flag, project link. The money you spent to deliver."),
    ]:
        pdf.subheading(title, 11.5)
        pdf.paragraph(body, 9.5, 13.5)
    pdf.subheading("The two supporting databases", 11.5)
    pdf.paragraph("Weekly Review captures the numbers once a week so trends are visible without digging. SOP Library holds the 12 repeatable procedures that turn the data into action.", 9.5, 13.5)
    pdf.space(8)
    pdf.heading("02 | 15-minute CSV import", 15)
    pdf.paragraph("Do not build databases from scratch. Import the provided CSVs so the property names match every formula in this pack.")
    steps = [
        "In Notion, create a page named 'Freelancer OS'.",
        "Type /import or use the top-right menu -> Import -> CSV. Select 01_Notion_Import_Clients.csv.",
        "Repeat for files 02 through 06. You will get 6 inline databases.",
        "Open each database and fix property types: every * Date column -> Date; every (USD) column -> Number; Deposit % -> Number; Estimated Hours -> Number.",
        "Delete the sample rows only after you have entered your own real active clients and unpaid invoices. Keep 2 sample rows until formulas are verified.",
    ]
    for i, s in enumerate(steps, 1):
        pdf.bullet("%d. %s" % (i, s))
    pdf.space(6)
    pdf.paragraph("Tip: Notion may name the first column 'Name'. That is expected - all formulas reference properties by their exact CSV headers, so keep the headers unchanged during import.", 9, 13, "italic", MUTED)

    # Chapter 3
    pdf.heading("03 | Relations and rollups (turn tables into a system)", 15)
    pdf.paragraph("Flat tables are just spreadsheets. Three Relation properties and one Rollup are what make Notion calculate across your business.")
    pdf.bullet("Projects -> Client (Relation to Clients)")
    pdf.bullet("Invoices -> Client and Invoices -> Project (two Relations)")
    pdf.bullet("Expenses -> Project (Relation to Projects)")
    pdf.bullet("Clients -> Total Invoiced (Rollup: sum of Amount (USD) through the Invoices relation)")
    pdf.paragraph("Once wired, formula F-06 can flag any client with an overdue invoice automatically. Full column-by-column instructions are in 08_Views_Blueprint.md.", 9.5, 13.5)

    pdf.heading("04 | Formula quick reference", 15)
    pdf.paragraph("Paste these into Formula properties. Full syntax with line breaks is in 07_Notion_Formulas.md.")
    for fid, desc in [
        ("F-01 Days Overdue", "0 when paid or not yet due; days past due otherwise."),
        ("F-02 Invoice Health", "Paid / Overdue / Due Soon / Open - drives the Collections Board."),
        ("F-03 Effective Rate", "Quote divided by estimated hours, rounded to cents."),
        ("F-04 Deposit Due", "Quote x Deposit % - the exact number to request at signature."),
        ("F-05 Margin Proxy", "Quote minus direct cost."),
        ("F-06 Client Health", "RED if any invoice overdue; GREEN for retainer; YELLOW otherwise."),
        ("F-07 Weekly Target", "On Target / Below Target against a weekly revenue goal."),
        ("F-08 Rate Floor Check", "Above Floor / Below Floor - Reprice."),
    ]:
        pdf.bullet("%s - %s" % (fid, desc))

    # Chapter 5
    pdf.heading("05 | The Friday money ritual (20 minutes)", 15)
    pdf.paragraph("This is the highest-leverage habit in the entire system. Run it every Friday at the same time, ideally before the weekend, never during a client call.")
    ritual = [
        ("Minute 0-5", "Open Invoices -> Collections Queue view. Work top-to-bottom by Days Overdue. Send the appropriate reminder from SOP-06 for every RED row."),
        ("Minute 5-10", "Open Projects -> Delivery Board. Move anything blocked, and confirm this week's due dates with clients before they slip."),
        ("Minute 10-15", "Log money actually collected in the Weekly Review database, plus hours worked and new leads."),
        ("Minute 15-20", "Compute effective hourly rate for the week. Write one sentence in 'Next Week Focus'. Close the tab."),
    ]
    for t, b in ritual:
        pdf.subheading(t, 10.5)
        pdf.paragraph(b, 9.5, 13.5)
    pdf.space(6)
    pdf.paragraph("Rule: if a task is not on the board, it does not exist. If an invoice is not in the Invoices database, you will not remember to send it.", 9.5, 13.5, "bold", NAVY)

    # Chapter 6
    pdf.heading("06 | Overdue escalation ladder (SOP-06)", 15)
    pdf.paragraph("Collections get awkward when you improvise. Pick the step by the day count and move on with your day.")
    ladder = [
        ("Day 1", "Friendly nudge. 'Just checking this landed safely - here is the link again.'"),
        ("Day 7", "Firm reminder. Restate due date, ask for a specific payment date."),
        ("Day 14", "Pause notice. State clearly that active work pauses until the balance clears."),
        ("Day 30", "Final notice. Formal summary of outstanding invoices and next steps; consider a collection partner or small-claims route if required."),
    ]
    for d, b in ladder:
        pdf.subheading(d, 10.5)
        pdf.paragraph(b, 9.5, 13.5)
    pdf.paragraph("Keep a professional, factual tone. The 120 Client-Situation AI Prompts pack includes copy-ready wording for each of these four steps, with guardrails against legal or tax claims.", 9, 13, "italic", MUTED)

    # Chapter 7
    pdf.heading("07 | Tax reserve and pricing floor", 15)
    pdf.paragraph("Two numbers protect a solo business: the percentage you set aside, and the hourly floor below which you stop accepting work.")
    pdf.subheading("Tax reserve discipline", 11)
    pdf.paragraph("On the 1st of each month, sum collected revenue from the Invoices database and move your chosen reserve percentage into a separate account. This is a planning aid, not tax advice - confirm your rate with a qualified accountant. The companion Freelancer Money Kit automates this calculation in Excel or Google Sheets.", 9.5, 13.5)
    pdf.subheading("Pricing floor", 11)
    pdf.paragraph("Set a Rate Floor (USD/h) in your country and currency. In Projects, formula F-08 flags any project below it. Review quarterly (SOP-12): three consecutive weeks below floor means reprice or stop taking that category of work. A full pricing floor formula is in the Money Kit playbook.", 9.5, 13.5)

    # Chapter 8
    pdf.heading("08 | Troubleshooting and FAQ", 15)
    faq = [
        ("Formula says 'Cannot find property'", "Exact header names matter, including capitalization and spaces. Compare against the CSV header directly."),
        ("dateBetween returns a negative number", "Argument order is (later date, earlier date, unit). For overdue days use dateBetween(today(), prop(\"Due Date\"), \"days\")."),
        ("CSV import put all numbers in one column", "Choose the comma delimiter during import, then set each column's property type manually."),
        ("Do I need Notion Plus?", "No. Six databases, relations, rollups and formulas all work on the free plan."),
        ("Can I use this for a client?", "Yes. Commercial and client-work use is included; reselling the template itself is not."),
        ("Is this legal or tax advice?", "No. It is an operating framework and planning aid. Verify obligations with qualified professionals."),
    ]
    for q, a in faq:
        pdf.subheading(q, 10.5)
        pdf.paragraph(a, 9.5, 13.5)
    pdf.space(10)
    pdf.heading("09 | The complete file list", 14)
    for fn, desc in [
        ("00_START_HERE.md", "3-minute setup and license"),
        ("01_Notion_Import_Clients.csv", "7 sample clients with status, retainer, health"),
        ("02_Notion_Import_Projects.csv", "5 sample projects with quote, deposit, hours"),
        ("03_Notion_Import_Invoices.csv", "7 sample invoices across Paid / Sent / Overdue"),
        ("04_Notion_Import_Expenses.csv", "6 sample expenses with billable flags"),
        ("05_Notion_Import_Weekly_Review.csv", "3 weeks of sample review metrics"),
        ("06_Notion_Import_SOP_Library.csv", "12 event-triggered operating procedures"),
        ("07_Notion_Formulas.md", "8 paste-ready Notion formulas + debugging"),
        ("08_Views_Blueprint.md", "6 views, Relations and Rollup wiring"),
        ("09_Setup_and_SOP_Manual.pdf", "This manual"),
        ("10_30_Day_Implementation_Plan.md", "Day-by-day rollout"),
        ("LICENSE.txt", "Usage terms"),
    ]:
        pdf.bullet("%s - %s" % (fn, desc))

    path = os.path.join(OUT, "09_Setup_and_SOP_Manual.pdf")
    pdf.save(path, kicker="THE FREELANCER OS", footer="The Freelancer OS | Notion Client & Finance Hub")
    print("PDF", os.path.basename(path), "pages=", len(pdf.pages))


if __name__ == "__main__":
    build_csv_databases()
    write_text("07_Notion_Formulas.md", FORMULAS)
    write_text("08_Views_Blueprint.md", BLUEPRINTS)
    write_text("10_30_Day_Implementation_Plan.md", PLAN)
    write_text("00_START_HERE.md", START_HERE)
    write_text("LICENSE.txt", """THE FREELANCER OS - LICENSE

Copyright (c) 2026 Moonlit Reflection. All rights reserved.

GRANTED: You may download, copy, modify and use these templates, CSV databases,
formulas, SOPs and documents for your own business and for client businesses you
are engaged to serve, in unlimited projects, without attribution.

NOT GRANTED: You may not resell, redistribute, sublicense, publish as a competing
template/product, or include these files in a bundle offered for sale.

DISCLAIMER: This is an organizational framework and planning aid. It is not legal,
accounting or tax advice. Verify all obligations with qualified professionals.

Refund policy: 30-day no-questions-asked refund via your Pocketsflow receipt.
""")
    build_manual_pdf()
