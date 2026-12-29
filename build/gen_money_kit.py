"""Generate 'The Freelancer Money Kit' - a formula-driven invoicing,
tax-reserve and cash-flow system for independent professionals.

Zero third-party dependencies. Run: python build/gen_money_kit.py
"""

import csv
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from minipdf import MiniPDF, NAVY, GOLD, INK, MUTED, CREAM
from minixlsx import MiniXLSX

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "products", "money-kit")
os.makedirs(OUT, exist_ok=True)

BRAND = "THE FREELANCER MONEY KIT"


def build_master_workbook():
    wb = MiniXLSX()

    # 1. Dashboard
    sh = wb.add("Dashboard", {1: 34, 2: 20, 3: 44}, freeze=False)
    sh.row(1, ["METRIC", "VALUE", "HOW IT IS CALCULATED"], style=2)
    metrics = [
        ("Total Invoiced", "=SUM(Invoices!E2:E200)", "Sum of all invoice amounts"),
        ("Total Collected", "=SUM(Invoices!F2:F200)", "Sum of payments received"),
        ("Outstanding Balance", "=SUM(Invoices!G2:G200)", "Invoiced minus collected"),
        ("Overdue Balance", '=SUMIF(Invoices!I2:I200,"OVERDUE",Invoices!G2:G200)', "Unpaid past due date"),
        ("Total Expenses", "=SUM(Expenses!D2:D200)", "Sum of business expenses"),
        ("Tax Reserve Set Aside", "=Settings!B4*Total_Revenue_Proxy()", "Income x reserve rate (edit Settings!B4)"),
        ("Net Operating Cash", "=B3-B6", "Collected minus expenses"),
        ("Quotes Sent", "=COUNTA(Quotes!A2:A200)", "Number of quotes logged"),
        ("Quote Conversion Rate", '=IF(B9=0,0,COUNTIF(Quotes!H2:H200,"ACCEPTED")/B9)', "Accepted / quotes sent"),
        ("Active Clients", '=COUNTIF(Clients!F2:F200,"ACTIVE")', "Clients with ACTIVE status"),
    ]
    # Replace pseudo formula with a clean cell reference
    metrics[5] = ("Tax Reserve Set Aside", "=B2*Settings!B4", "Total invoiced x reserve rate (Settings!B4)")
    for i, (label, formula, note) in enumerate(metrics, 2):
        sh.set(i, 1, label, 1 if i in (4, 5, 8) else 0)
        sh.set(i, 2, formula, 10 if i in (4, 5, 8) else 3)
        sh.set(i, 3, note, 9)
    sh.set(13, 1, "SETUP: Edit Settings tab first, then log Clients, Quotes, Invoices and Expenses.", 9)
    sh.set(14, 1, "All amounts in your chosen currency (Settings!B2). Blue example rows can be deleted.", 9)

    # 2. Settings
    sh = wb.add("Settings", {1: 34, 2: 22, 3: 56})
    sh.row(1, ["SETTING", "VALUE", "NOTES"], style=2)
    rows = [
        ("Currency", "USD", "USD, EUR, GBP, CAD, AUD - purely a label"),
        ("Default Payment Terms (days)", 14, "Used as a reminder when creating invoices"),
        ("Tax Reserve Rate", 0.30, "30% starting point for US freelancers; check with your accountant"),
        ("Annual Revenue Target", 120000, "Your goal, used for monthly pacing below"),
        ("Monthly Target", "=B5/12", "Annual target divided by 12"),
        ("Default Late Fee Rate / month", 0.015, "Only charge if stated in your contract"),
        ("Business Name", "Your Studio Name", "Appears on invoice and quote templates"),
        ("Your Email", "hello@yourstudio.com", "Appears on invoice and quote templates"),
    ]
    for i, (k, v, note) in enumerate(rows, 2):
        sh.set(i, 1, k, 1)
        sh.set(i, 2, v, 4 if isinstance(v, float) and v < 1 else (7 if isinstance(v, int) else 0))
        sh.set(i, 3, note, 9)

    # 3. Clients
    sh = wb.add("Clients", {1: 16, 2: 26, 3: 24, 4: 16, 5: 14, 6: 14, 7: 16})
    sh.row(1, ["CLIENT ID", "CLIENT / COMPANY", "CONTACT EMAIL", "HOURLY / PROJECT RATE", "TERMS (DAYS)", "STATUS", "SOURCE"], style=2)
    sample_clients = [
        ("C-001", "Northstar Labs (sample)", "ap@northstar.example", 95, 14, "ACTIVE", "Referral"),
        ("C-002", "Harbor Design Co. (sample)", "billing@harbor.example", 120, 30, "ACTIVE", "LinkedIn"),
        ("C-003", "Atlas Publishing (sample)", "finance@atlas.example", 80, 14, "PAUSED", "Cold email"),
    ]
    for i, r in enumerate(sample_clients, 2):
        sh.row(i, r)
        sh.set(i, 4, r[3], 3)
        sh.set(i, 5, r[4], 8)

    # 4. Invoices
    sh = wb.add("Invoices", {1: 14, 2: 26, 3: 14, 4: 14, 5: 16, 6: 16, 7: 16, 8: 14, 9: 14, 10: 16})
    sh.row(1, ["INVOICE #", "CLIENT", "ISSUED", "DUE DATE", "AMOUNT", "RECEIVED", "BALANCE", "DAYS OVERDUE", "STATUS", "NOTES"], style=2)
    sample_inv = [
        ("INV-1001", "Northstar Labs (sample)", "2026-11-02", "2026-11-16", 2850, 2850, "Paid on time"),
        ("INV-1002", "Harbor Design Co. (sample)", "2026-11-20", "2026-12-20", 4200, 1500, "Deposit + milestone"),
        ("INV-1003", "Atlas Publishing (sample)", "2026-10-05", "2026-10-19", 1600, 0, "Sample overdue row"),
    ]
    for i, (num, client, issued, due, amt, rec, note) in enumerate(sample_inv, 2):
        sh.set(i, 1, num)
        sh.set(i, 2, client)
        sh.set(i, 3, issued)
        sh.set(i, 4, due)
        sh.set(i, 5, amt, 3)
        sh.set(i, 6, rec, 3)
        sh.set(i, 7, "=E%d-F%d" % (i, i), 3)
        sh.set(i, 8, '=IF(G%d<=0,0,MAX(0,TODAY()-DATEVALUE(D%d)))' % (i, i), 8)
        sh.set(i, 9, '=IF(G%d<=0,"PAID",IF(H%d>0,"OVERDUE","OPEN"))' % (i, i), 1)
        sh.set(i, 10, note, 9)

    # 5. Quotes
    sh = wb.add("Quotes", {1: 14, 2: 26, 3: 32, 4: 14, 5: 14, 6: 14, 7: 14, 8: 14})
    sh.row(1, ["QUOTE #", "CLIENT", "SCOPE", "SENT", "VALUE", "VALID UNTIL", "FOLLOW-UP DATE", "STATUS"], style=2)
    sample_q = [
        ("Q-201", "Northstar Labs (sample)", "Landing page + design system", "2026-11-01", 3600, "2026-11-15", "2026-11-08", "ACCEPTED"),
        ("Q-202", "Harbor Design Co. (sample)", "Brand refresh phase 1", "2026-12-01", 5800, "2026-12-15", "2026-12-08", "SENT"),
        ("Q-203", "Atlas Publishing (sample)", "Editorial illustration set", "2026-10-10", 1900, "2026-10-24", "2026-10-17", "DECLINED"),
    ]
    for i, r in enumerate(sample_q, 2):
        sh.row(i, r)
        sh.set(i, 5, r[4], 3)

    # 6. Expenses
    sh = wb.add("Expenses", {1: 14, 2: 22, 3: 26, 4: 16, 5: 16, 6: 14, 7: 34})
    sh.row(1, ["DATE", "CATEGORY", "VENDOR", "AMOUNT", "DEDUCTIBLE", "BUSINESS?", "NOTE"], style=2)
    sample_e = [
        ("2026-11-03", "Software", "Figma (sample)", 15, 15, "YES", "Monthly subscription"),
        ("2026-11-12", "Equipment", "Desk lamp (sample)", 120, 120, "YES", "Home office"),
        ("2026-12-01", "Software", "Cloud hosting (sample)", 24, 24, "YES", "Client project hosting"),
    ]
    for i, r in enumerate(sample_e, 2):
        sh.row(i, r)
        sh.set(i, 4, r[3], 3)
        sh.set(i, 5, r[4], 3)

    # 7. Tax Reserve
    sh = wb.add("Tax Reserve", {1: 34, 2: 20, 3: 52})
    sh.row(1, ["RESERVE LINE", "AMOUNT", "EXPLANATION"], style=2)
    sh.set(2, 1, "Income tax reserve", 1)
    sh.set(2, 2, "=Dashboard!B2*Settings!B4", 10)
    sh.set(2, 3, "Based on total invoiced income x your rate in Settings!B4")
    sh.set(3, 1, "Collected cash to cover reserve", 0)
    sh.set(3, 2, "=Dashboard!B3", 3)
    sh.set(3, 3, "Move this amount into a separate savings account on each payment")
    sh.set(4, 1, "Reserve covered by cash?", 0)
    sh.set(4, 2, '=IF(B3>=B2,"YES","SHORT BY " & TEXT(B2-B3,"$#,##0.00"))', 1)
    sh.set(4, 3, "If NO, slow discretionary spending until cash catches up")
    sh.set(6, 1, "RULE: Every time an invoice is paid, immediately transfer reserve_rate x amount.", 9)
    sh.set(7, 1, "This sheet is a planning aid, not tax advice. Confirm your rate with a professional.", 9)

    wb.save(os.path.join(OUT, "01_Master_Dashboard.xlsx"))


def build_invoice_template():
    wb = MiniXLSX()
    sh = wb.add("Invoice", {
        1: 20, 2: 36, 3: 14, 4: 14, 5: 18, 6: 12, 7: 12, 8: 16,
    }, freeze=False)
    sh.set(1, 1, "INVOICE", 1)
    sh.set(2, 1, "From:", 1)
    sh.set(2, 2, "=Settings!B7")
    sh.set(2, 6, "Invoice #:", 1)
    sh.set(2, 7, "INV-0000")
    sh.set(3, 1, "Email:", 1)
    sh.set(3, 2, "=Settings!B8")
    sh.set(3, 6, "Issue date:", 1)
    sh.set(3, 7, "2026-12-29")
    sh.set(4, 1, "Bill to:", 1)
    sh.set(4, 2, "Client / Company Name")
    sh.set(4, 6, "Due date:", 1)
    sh.set(4, 7, "2027-01-12")
    sh.set(6, 1, "DESCRIPTION", 2)
    sh.set(6, 2, "DETAILS", 2)
    sh.set(6, 6, "QTY / HRS", 2)
    sh.set(6, 7, "RATE", 2)
    sh.set(6, 8, "AMOUNT", 8)
    for r in range(7, 17):
        sh.set(r, 6, None if r > 9 else (1 if r == 7 else 0), 5)
        sh.set(r, 7, None if r > 9 else (150 if r == 7 else 0), 3)
        sh.set(r, 8, "=IF(OR(F%d=\"\",G%d=\"\"),0,F%d*G%d)" % (r, r, r, r), 3)
    sh.set(18, 7, "Subtotal", 1)
    sh.set(18, 8, "=SUM(H7:H16)", 3)
    sh.set(19, 7, "Tax / VAT rate", 0)
    sh.set(19, 8, 0, 4)
    sh.set(20, 7, "Tax amount", 0)
    sh.set(20, 8, "=H18*H19", 3)
    sh.set(21, 7, "TOTAL DUE", 1)
    sh.set(21, 8, "=H18+H20", 10)
    sh.set(23, 1, "Payment instructions: bank transfer / card link / PayPal - fill in before sending.", 9)
    sh.set(24, 1, "Late fee and collection terms must be agreed in your contract before invoicing.", 9)
    st = wb.add("Settings", {1: 24, 2: 32})
    st.set(1, 1, "YOUR BUSINESS DETAILS", 2)
    st.set(2, 1, "Business Name", 1)
    st.set(2, 2, "Your Studio Name")
    st.set(3, 1, "Your Email", 1)
    st.set(3, 2, "hello@yourstudio.com")
    wb.save(os.path.join(OUT, "02_Invoice_Template.xlsx"))


def build_quote_template():
    wb = MiniXLSX()
    sh = wb.add("Quote", {1: 20, 2: 36, 3: 14, 4: 14, 5: 18, 6: 16}, freeze=False)
    sh.set(1, 1, "PROJECT QUOTE", 1)
    sh.set(2, 1, "Prepared for:", 1)
    sh.set(2, 2, "Client / Company Name")
    sh.set(3, 1, "Scope summary:", 1)
    sh.set(3, 2, "Deliverables, timeline and assumptions")
    sh.set(5, 1, "DELIVERABLE", 2)
    sh.set(5, 2, "WHAT IS INCLUDED", 2)
    sh.set(5, 5, "PRICE", 8)
    for r in range(6, 15):
        sh.set(r, 5, 0 if r <= 8 else None, 3)
    sh.set(16, 4, "Total", 1)
    sh.set(16, 5, "=SUM(E6:E14)", 10)
    sh.set(17, 4, "Deposit (50%)", 0)
    sh.set(17, 5, "=E16*0.5", 3)
    sh.set(18, 4, "Balance on delivery", 0)
    sh.set(18, 5, "=E16-E17", 3)
    sh.set(20, 1, "Valid for 14 days. Changes to scope require a written change order.", 9)
    wb.save(os.path.join(OUT, "03_Quote_Template.xlsx"))


def build_playbook():
    pdf = MiniPDF(title=BRAND)
    pdf.text(pdf.margin, pdf.y - 36, "THE FREELANCER MONEY KIT", 24, "bold", NAVY)
    pdf.text(pdf.margin, pdf.y - 58, "A practical operating system for quotes, invoices,", 12, "regular", MUTED)
    pdf.text(pdf.margin, pdf.y - 74, "tax reserves and cash flow - built for solo professionals.", 12, "regular", MUTED)
    pdf.line(pdf.margin, pdf.y - 88, 595.28 - pdf.margin, pdf.y - 88, GOLD, 1.2)
    pdf.y -= 116

    pdf.heading("01  The five-minute weekly money ritual")
    for b in [
        "Monday: open 01_Master_Dashboard.xlsx and check Outstanding Balance and Overdue Balance.",
        "Send every invoice due within 7 days a short confirmation email (see 06_Client_Email_Scripts.md).",
        "Log new quotes and expenses the same day you send or pay them - never from memory on Friday.",
        "Whenever an invoice is paid, transfer tax_reserve_rate x amount to a separate savings account immediately.",
        "Friday: compare Collected vs Total Expenses. If net operating cash is negative, pause discretionary spend.",
    ]:
        pdf.bullet(b)
    pdf.space(6)

    pdf.heading("02  Pricing that survives a slow month")
    pdf.paragraph(
        "Do not price by the hour alone. Price the outcome, then check the number against your cost floor. "
        "Your minimum viable day rate = (monthly personal costs + tax reserve + desired profit) / billable days. "
        "If that number makes you uncomfortable, the fix is positioning and scope - not working longer hours.")
    pdf.subheading("A simple floor formula")
    pdf.paragraph("Minimum project fee = (Hours x Target hourly rate) + (Direct costs x 1.15) + 15% risk buffer.", 10.5, 15)
    pdf.bullet("Always request a 40-50% deposit for projects over $1,500.")
    pdf.bullet("Write the exact deliverables and two revision rounds into the quote; everything else is a change order.")
    pdf.bullet("Quote validity of 14 days creates a natural reason to follow up without sounding desperate.")
    pdf.space(6)

    pdf.heading("03  Invoice terms that get paid on time")
    pdf.paragraph(
        "Payment terms are a negotiation variable, not a formality. Net 14 is the sweet spot for solo work; "
        "Net 30 is acceptable only for established companies with an accounts-payable department.")
    pdf.bullet("Invoice the same day you hit a milestone - delayed invoicing is the #1 cause of late payment.")
    pdf.bullet("Put the invoice number, due date and payment link in the subject line.")
    pdf.bullet("State late-fee terms in the contract first; never add a surprise fee to an overdue invoice.")
    pdf.bullet("For new clients, ask for a deposit before work begins. A client who refuses a deposit is a risk.")
    pdf.space(6)

    pdf.heading("04  The escalation ladder for overdue invoices")
    pdf.subheading("Day -3  |  Friendly heads-up")
    pdf.paragraph("Short note: 'Just checking this reached the right person - due on [date].' Resolves most admin delays.", 10, 14)
    pdf.subheading("Day +1  |  Formal reminder")
    pdf.paragraph("Attach the invoice again, state the exact amount and due date, ask for a payment date.", 10, 14)
    pdf.subheading("Day +7  |  Pause and propose")
    pdf.paragraph("Pause active work politely. Offer a two-payment plan only if you have a written commitment.", 10, 14)
    pdf.subheading("Day +30  |  Final notice")
    pdf.paragraph("Reference the contract's late-fee/termination clause, set a 7-day deadline, then consider collections.", 10, 14)
    pdf.space(6)

    pdf.heading("05  Tax reserve without the panic")
    pdf.paragraph(
        "Tax money is not yours. Starting at 25-30% of gross income is a conservative working reserve for many "
        "US freelancers, but rates vary hugely by country, entity and deductions. Confirm your exact rate with a "
        "qualified accountant and update Settings!B4 to match. The system does the arithmetic; you make the policy.")
    pdf.bullet("Open a second savings account named 'Tax Reserve' and automate the transfer on every payment.")
    pdf.bullet("Reconcile the Tax Reserve tab against your actual account balance at the end of each quarter.")
    pdf.bullet("Keep invoices, expense receipts and bank statements for the period required in your jurisdiction.")
    pdf.space(6)

    pdf.heading("06  Reading the Dashboard")
    pdf.paragraph("Every number on Dashboard is a live formula. Do not overwrite formula cells.", 10, 14)
    pdf.bullet("Outstanding Balance = money earned but not yet in your bank account.")
    pdf.bullet("Overdue Balance = the only number that requires action today.")
    pdf.bullet("Net Operating Cash = Collected minus Expenses, before tax reserve transfer.")
    pdf.bullet("Quote Conversion Rate = Accepted / Sent; below 25% means your discovery call or scope needs work.")
    pdf.space(6)

    pdf.heading("07  Google Sheets setup (5 minutes)")
    for b in [
        "Upload 01_Master_Dashboard.xlsx and 02_Invoice_Template.xlsx to Google Drive.",
        "Open each with Google Sheets -> File -> Save as Google Sheets (formulas convert automatically).",
        "NOTE: Excel-style DATEVALUE in the Days Overdue column works in Sheets; if your locale differs, replace with DATEVALUE(D2) or enter due dates as real dates.",
        "Alternatively use 04_Google_Sheets_Import.csv files to create a fresh sheet with clean headers.",
        "Protect formula cells via Data -> Protected sheets and ranges so you never overwrite them.",
    ]:
        pdf.bullet(b)

    pdf.save(os.path.join(OUT, "05_Money_Playbook.pdf"),
             kicker=BRAND, footer="The Freelancer Money Kit  |  Personal Edition")


def build_email_scripts():
    scripts = """# 12 Client Email Scripts for Freelancers

Every script below is written to be copied, edited in square brackets, and sent.
Tone: calm, specific, professional. No guilt, no vague apologizing.

---

## 1. Quote follow-up (3 days after sending)
Subject: Quick follow-up: [Project Name] quote [Q-###]

Hi [Name],

I sent over the quote for [Project Name] on [Date]. Wanted to check whether the scope or timing raised any questions on your side. Happy to adjust the deliverables or split it into phases if that makes approval easier.

I'll keep the quoted rate until [Valid Until].

Best,
[Your Name]

---

## 2. Quote follow-up (final, day 12)
Subject: Closing the quote for [Project Name] tomorrow

Hi [Name],

Just a note that quote [Q-###] expires tomorrow. If now isn't the right time, no problem at all - just reply "later" and I'll close it out and check back in [month].

Best,
[Your Name]

---

## 3. Deposit request before kickoff
Subject: Deposit invoice for [Project Name] - ready to start

Hi [Name],

Great to be working together. Attached is the 50% deposit invoice ([INV-###], [$Amount]). Once that clears, I'll book [start date] and send the kickoff questionnaire.

Let me know if your accounts team needs anything else on the invoice.

Best,
[Your Name]

---

## 4. Invoice delivery + what happens next
Subject: Invoice [INV-###] - [$Amount] due [Due Date]

Hi [Name],

Attached is invoice [INV-###] for [Milestone / Deliverable], [$Amount], due [Due Date].

Payment options: [link / bank details]. If your processor needs a remittance copy or PO number, reply and I'll add it.

Thanks,
[Your Name]

---

## 5. Friendly pre-due check (3 days before)
Subject: Heads-up: invoice [INV-###] due [Due Date]

Hi [Name],

Quick check that invoice [INV-###] reached the right person. It's due [Due Date], [$Amount]. Let me know if anything is blocking payment on your side.

Best,
[Your Name]

---

## 6. Gentle overdue reminder (day +1)
Subject: Payment reminder: invoice [INV-###]

Hi [Name],

Invoice [INV-###] for [$Amount] was due on [Due Date] and still shows as unpaid on my end. Could you confirm whether it's in the payment queue, and share the expected payment date?

I've attached a copy for convenience.

Best,
[Your Name]

---

## 7. Overdue + pause work (day +7)
Subject: Invoice [INV-###] - pausing work until payment clears

Hi [Name],

I haven't received payment for invoice [INV-###] ([$Amount], due [Due Date]). I'm pausing [remaining work / next milestone] until it clears so we both stay clear on scope and billing.

If there's an internal hold or a billing error, tell me what you need and I'll help resolve it quickly. Otherwise, please confirm a payment date by [date + 3 days].

Best,
[Your Name]

---

## 8. Payment plan proposal (day +14)
Subject: Simple option for invoice [INV-###]

Hi [Name],

Understanding that budgets can tighten. If paying [$Amount] at once isn't possible this month, I'm willing to split it into two payments: [$Half] by [Date 1] and [$Half] by [Date 2], with work resuming on receipt of the first.

Reply to confirm and I'll send updated invoices.

Best,
[Your Name]

---

## 9. Final notice (day +30)
Subject: Final notice: invoice [INV-###] overdue 30 days

Hi [Name],

Invoice [INV-###] for [$Amount] is now 30 days past due. Per our agreement dated [Contract Date], [late fee / suspension of work / termination] applies after [notice period].

Please arrange payment by [Date + 7 days] or let me know in writing why that isn't possible. If I don't hear back, I'll pass the file to [collections / legal] as the next step.

Regards,
[Your Name]

---

## 10. Rate increase notice (existing clients)
Subject: Updated rates from [Date]

Hi [Name],

I've loved working on [work type]. Starting [Date + 30 days], my rate for new projects will move from [$Old] to [$New]. Any project already quoted or booked at the current rate stays unchanged.

If you'd like to lock in a block of hours at today's rate before then, just say the word.

Best,
[Your Name]

---

## 11. Scope change / change order
Subject: Change order for [Project Name]

Hi [Name],

Happy to add [new item]. It sits outside the original scope of [Q-###], so here's the change order: [+$Amount] and [+X days] to the timeline. Everything else stays as agreed.

Reply "approved" and I'll get started on it.

Best,
[Your Name]

---

## 12. Thank-you + referral ask (on final payment)
Subject: Thank you - [Project Name] is wrapped

Hi [Name],

Thanks for the final payment - [Project Name] is officially complete. It was a pleasure working with you.

If you know anyone who needs [service], I'd appreciate an introduction. And if you're up for a two-line note about working together, that helps more than you'd think.

All the best,
[Your Name]

---

# Setting your own follow-up cadence

| Trigger | Script | Goal |
| --- | --- | --- |
| Quote +3 days | #1 | Remove friction |
| Quote +12 days | #2 | Close or archive |
| Deposit | #3 | Protect your calendar |
| Invoice sent | #4 | Make paying easy |
| Due -3 days | #5 | Prevent overdue |
| Due +1 day | #6 | Get a payment date |
| Due +7 days | #7 | Create consequence |
| Due +14 days | #8 | Recover cash |
| Due +30 days | #9 | Final boundary |
"""
    with open(os.path.join(OUT, "06_Client_Email_Scripts.md"), "w", encoding="utf-8") as f:
        f.write(scripts)


def build_csv_and_docs():
    # Google Sheets friendly CSVs
    with open(os.path.join(OUT, "04_Google_Sheets_Import_Invoices.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Invoice #", "Client", "Issued", "Due Date", "Amount", "Received", "Balance", "Days Overdue", "Status", "Notes"])
        w.writerow(["INV-1001", "Example Client", "2026-11-02", "2026-11-16", "2850", "2850", "=E2-F2", '=IF(G2<=0,0,MAX(0,TODAY()-DATEVALUE(D2)))', '=IF(G2<=0,"PAID",IF(H2>0,"OVERDUE","OPEN"))', "Replace with your own rows"])
    with open(os.path.join(OUT, "04_Google_Sheets_Import_Expenses.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Date", "Category", "Vendor", "Amount", "Deductible", "Business?", "Note"])
        w.writerow(["2026-11-03", "Software", "Example Tool", "15", "15", "YES", "Replace with your own rows"])

    start_here = """# START HERE - The Freelancer Money Kit

A complete money operating system for freelancers, consultants and solo studios.
Works in Microsoft Excel, Google Sheets and LibreOffice Calc.

## 5-minute setup

1. Open `01_Master_Dashboard.xlsx` -> **Settings** tab.
   Set your currency, payment terms, tax reserve rate, annual revenue target, business name and email.
2. Replace or delete the clearly marked `(sample)` rows in Clients, Quotes, Invoices and Expenses.
3. Open `02_Invoice_Template.xlsx` and `03_Quote_Template.xlsx`.
   Both pull your business name/email from their own Settings tab - fill that in once.
4. Read `05_Money_Playbook.pdf` (chapters 1-3 are the weekly operating loop).
5. Save `06_Client_Email_Scripts.md` in your notes app so the right follow-up is one search away.

## Files included

| File | What it does |
| --- | --- |
| 01_Master_Dashboard.xlsx | 7 linked tabs: Dashboard, Settings, Clients, Quotes, Invoices, Expenses, Tax Reserve |
| 02_Invoice_Template.xlsx | Printable / sendable invoice with automatic subtotal, tax and total |
| 03_Quote_Template.xlsx | Quote with deposit (50%) and balance formulas |
| 04_Google_Sheets_Import_*.csv | Clean CSV headers for fast Google Sheets setup |
| 05_Money_Playbook.pdf | Pricing, invoicing, overdue escalation, tax reserve and Google Sheets setup |
| 06_Client_Email_Scripts.md | 12 ready-to-send scripts from quote follow-up to final notice |
| LICENSE.txt | Personal and client-work usage terms |

## Important

- All cells are live formulas. Do not overwrite grey/blue calculated cells.
- Tax reserve rate is a planning default, not tax advice. Confirm your rate with a qualified accountant.
- Late fees and collection terms must be written into your client contract before you apply them.
"""
    with open(os.path.join(OUT, "00_START_HERE.md"), "w", encoding="utf-8") as f:
        f.write(start_here)

    lic = """LICENSE - The Freelancer Money Kit

Copyright (c) 2026 Moonlit Reflection. All rights reserved.

GRANTED: You may use, copy, edit and adapt these templates and documents for
your own business, including for work delivered to your own clients, without
limit on the number of invoices or projects.

NOT GRANTED: Reselling, redistributing, sublicensing, bundling into another
template/product for sale, or publishing these files publicly (including in
free resource libraries) without written permission from the copyright holder.

No warranty is provided. Tax, accounting and legal rules vary by jurisdiction;
this kit is an organizational tool and is not professional tax or legal advice.
"""
    with open(os.path.join(OUT, "LICENSE.txt"), "w", encoding="utf-8") as f:
        f.write(lic)


if __name__ == "__main__":
    build_master_workbook()
    build_invoice_template()
    build_quote_template()
    build_playbook()
    build_email_scripts()
    build_csv_and_docs()
    print("MONEY KIT OK:", sorted(os.listdir(OUT)))
