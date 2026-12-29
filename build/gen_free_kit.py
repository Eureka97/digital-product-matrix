"""Generate the free lead-magnet kit: 'The Freelance Rate & Overdue Invoice Quick Kit'.

Zero third-party dependencies. Built on build/minipdf.py + build/minixlsx.py.
Run: python build/gen_free_kit.py
"""

import csv
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from minipdf import MiniPDF, NAVY, GOLD, INK, MUTED, CREAM
from minixlsx import MiniXLSX

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "products", "free-quick-kit")
os.makedirs(OUT, exist_ok=True)

BRAND = "THE FREELANCE RATE & OVERDUE INVOICE QUICK KIT"


def write_text(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print("TXT", name)


def build_calculator():
    wb = MiniXLSX()

    s = wb.add("Rate Calculator", {1: 40, 2: 20, 3: 58}, freeze=False)
    s.row(1, ["INPUT - edit the blue cells", "VALUE", "HOW TO THINK ABOUT IT"], style=2)
    rows = [
        ("Target annual take-home (USD)", 72000, 3, "What you want to keep after tax and business costs."),
        ("Billable weeks per year", 46, 7, "52 minus holidays, sick days and slow weeks. Be honest."),
        ("Billable hours per week", 22, 7, "Sales, admin and delivery overhead are NOT billable."),
        ("Tax reserve (% of revenue)", 0.25, 4, "Planning aid only - confirm your real rate with an accountant."),
        ("Annual business overhead (USD)", 6000, 3, "Software, insurance, hardware, subcontractors."),
        ("Target profit margin (% of revenue)", 0.15, 4, "Profit beyond your own salary; 10-20% is a healthy start."),
        ("Desired utilization (% of capacity)", 0.80, 4, "Leave room for unbilled work; 100% burns you out."),
    ]
    for i, (k, v, st, note) in enumerate(rows, 2):
        s.set(i, 1, k, 1)
        s.set(i, 2, v, st)
        s.set(i, 3, note, 9)
    s.row(10, ["RESULT", "VALUE", "WHAT IT MEANS"], style=2)
    results = [
        ("Required annual revenue", "=(B2+B6)/(1-B5-B7)", "Take-home + overhead, grossed up for tax and profit."),
        ("Billable hours per year", "=B3*B4*B8", "Realistic hours you can actually sell."),
        ("Minimum sustainable hourly rate", "=B11/B12", "Below this you are subsidizing your own business."),
        ("Comfortable hourly rate (+25% buffer)", "=B13*1.25", "Use this as your public starting rate."),
        ("Minimum day rate (8h)", "=B13*8", "For day-rate or retainer conversations."),
        ("Minimum project floor (20h)", "=B13*20", "Never take a fixed-scope project below this."),
    ]
    for i, (k, f, note) in enumerate(results, 11):
        s.set(i, 1, k, 1)
        s.set(i, 2, f, 3 if i <= 12 else 10)
        s.set(i, 3, note, 9)
    s.set(18, 1, "RULE OF THUMB: If a client asks for a discount, reduce scope - never your floor rate.", 9)
    s.set(19, 1, "Planning aid only, not tax, legal or financial advice.", 9)

    s2 = wb.add("Overdue Interest", {1: 34, 2: 20, 3: 22, 4: 48}, freeze=False)
    s2.row(1, ["INPUT", "VALUE", "UNIT", "NOTE"], style=2)
    for i, r in enumerate([
        ("Invoice amount", 3500, "USD", "The unpaid balance"),
        ("Days overdue", 21, "days", "Count from the due date, not the issue date"),
        ("Monthly late fee rate", 0.015, "% / month", "ONLY if written in your contract or invoice terms"),
    ], 2):
        s2.row(i, list(r))
    s2.set(2, 2, 3500, 3)
    s2.set(3, 2, 21, 7)
    s2.set(4, 2, 0.015, 4)
    s2.row(6, ["RESULT", "VALUE", "", "HOW IT IS CALCULATED"], style=2)
    s2.set(7, 1, "Daily late fee", 1)
    s2.set(7, 2, "=B2*B4/30", 3)
    s2.set(7, 4, "Amount x monthly rate / 30", 9)
    s2.set(8, 1, "Accrued late fee", 1)
    s2.set(8, 2, "=B7*B3", 10)
    s2.set(8, 4, "Daily fee x days overdue", 9)
    s2.set(9, 1, "Total owed", 1)
    s2.set(9, 2, "=B2+B8", 10)
    s2.set(9, 4, "Original balance + accrued fee", 9)
    s2.set(11, 1, "Check local law before charging interest; many jurisdictions cap the rate.", 9)

    s3 = wb.add("Quick Log", {1: 16, 2: 28, 3: 16, 4: 14, 5: 14, 6: 14, 7: 16})
    s3.row(1, ["CLIENT", "INVOICE #", "AMOUNT", "DUE DATE", "PAID?", "DAYS LATE", "NEXT ACTION"], style=2)
    samples = [
        ("Northstar Labs (sample)", "INV-2026-014", 3500, "2026-11-20", "NO", "=IF(E2=\"YES\",0,MAX(0,DATEDIF(D2,TODAY(),\"d\")))", "Friendly nudge"),
        ("Harbor Design (sample)", "INV-2026-015", 1800, "2026-12-05", "NO", "=IF(E3=\"YES\",0,MAX(0,DATEDIF(D3,TODAY(),\"d\")))", "Firm reminder"),
        ("Atlas Publishing (sample)", "INV-2026-016", 4200, "2026-12-22", "YES", "=IF(E4=\"YES\",0,MAX(0,DATEDIF(D4,TODAY(),\"d\")))", "Thank-you note"),
    ]
    for i, row in enumerate(samples, 2):
        s3.set(i, 1, row[0])
        s3.set(i, 2, row[1])
        s3.set(i, 3, row[2], 3)
        s3.set(i, 4, row[3], 6)
        s3.set(i, 5, row[4])
        s3.set(i, 6, row[5], 8)
        s3.set(i, 7, row[6])
    s3.set(7, 1, "Outstanding total", 1)
    s3.set(7, 3, '=SUMIF(E2:E200,"NO",C2:C200)', 10)
    s3.set(8, 1, "Delete the sample rows and use your own invoices.", 9)

    p = os.path.join(OUT, "01_Rate_and_Overdue_Calculator.xlsx")
    wb.save(p)
    print("XLSX", os.path.basename(p))

    # CSV version for Google Sheets users
    with open(os.path.join(OUT, "02_Quick_Log_Google_Sheets.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["CLIENT", "INVOICE #", "AMOUNT", "DUE DATE", "PAID?", "DAYS LATE", "NEXT ACTION"])
        for r in samples:
            w.writerow(list(r[:5]) + [""] + [r[6]])


def build_cheat_sheet():
    pdf = MiniPDF(title=BRAND)
    pdf.header_footer_kicker = BRAND
    pdf.heading("THE FREELANCE RATE & OVERDUE INVOICE QUICK KIT", 18, NAVY, 2, 4)
    pdf.paragraph("A free 10-minute tool for independent professionals. Set a floor rate, then get paid on time.", 9.5, color=MUTED)
    pdf.line(46, pdf.y, 549, pdf.y, GOLD, 1.2)
    pdf.space(8)

    pdf.heading("1. SET YOUR FLOOR RATE IN 4 LINES", 13, NAVY, 4, 6)
    pdf.bullet("Annual costs = target take-home + annual business overhead.")
    pdf.bullet("Gross-up = annual costs / (1 - tax reserve % - profit margin %).")
    pdf.bullet("Real billable hours = billable weeks x billable hours/week x utilization.")
    pdf.bullet("Floor hourly rate = gross-up / real billable hours. Quote at floor x 1.25.")
    pdf.paragraph("Most freelancers undercharge because they divide by 2,080 hours instead of ~800 real billable hours. The spreadsheet does the math for you.", 9, color=MUTED)
    pdf.space(6)

    pdf.heading("2. THE 4-STEP OVERDUE LADDER", 13, NAVY, 4, 6)
    ladder = [
        ("3 days before due", "Short courtesy note with the invoice link. No apology, no explanation."),
        ("1-7 days late", "Friendly nudge: 'Just checking this landed safely - can you confirm a payment date?'"),
        ("8-21 days late", "Firm reminder: restate the agreed terms, attach invoice, set a 5-business-day deadline."),
        ("22+ days late", "Final notice: pause work, state next step (collection or formal notice), keep it factual."),
    ]
    for day, action in ladder:
        pdf.subheading(day, 10.5, GOLD, 4, 1)
        pdf.paragraph(action, 9.2, leading=12.5)
    pdf.space(6)

    pdf.heading("3. SIX INVOICE RULES THAT GET YOU PAID FASTER", 13, NAVY, 4, 6)
    pdf.bullet("Invoice the same day you deliver, not at month-end.")
    pdf.bullet("Put the due date in the subject line: 'Invoice #104 - due 12 Dec'.")
    pdf.bullet("State terms on the quote AND the invoice: 'Net 14' or 'Due on receipt'.")
    pdf.bullet("Include one payment link, not five options.")
    pdf.bullet("Require a 40-50% deposit on any project over $1,000.")
    pdf.bullet("Pause work the moment an invoice passes due. Silence is consent to be late.")
    pdf.space(6)

    pdf.heading("4. BEFORE YOU CHARGE LATE FEES", 12.5, NAVY, 4, 4)
    pdf.paragraph("Late interest only applies if the rate was agreed in writing before the invoice became due. Check local rules - some jurisdictions cap or restrict it. The calculator is a planning aid, not legal or tax advice.", 9.2, color=MUTED)
    pdf.space(10)

    pdf.rect(46, pdf.y - 62, 503, 62, fill=NAVY)
    pdf.text(60, pdf.y - 14, "READY FOR THE FULL SYSTEM?", 11, "bold", GOLD)
    pdf.text(60, pdf.y - 32, "The Freelancer Money Kit ($39) - 7-tab dashboard, invoice & quote", 9.2, "regular", CREAM)
    pdf.text(60, pdf.y - 47, "templates, tax-reserve planner, 12-chapter playbook, 12 email scripts.", 9.2, "regular", CREAM)
    pdf.text(60, pdf.y - 58, "Use code LAUNCH20 for 20% off any product in the matrix.", 8.5, "italic", GOLD)
    pdf.save(os.path.join(OUT, "03_Quick_Cheat_Sheet.pdf"),
             kicker=BRAND, footer="Free Edition - share this kit, do not resell")


def build_scripts():
    write_text("04_Overdue_Email_Scripts.md", """# 5 Overdue Invoice Scripts (Copy, Edit, Send)

Replace the brackets. Keep every message short, factual and dated. Never apologise for asking for money you already earned.

---

## Day -3: Courtesy reminder (before due)

**Subject:** Invoice [###] due [Date]

Hi [Name],

Quick note that invoice [###] for [Amount] is due on [Date]. Here is the link again in case it got buried: [link].

If anything needs updating on your side, let me know today and I'll fix it right away.

Thanks,
[Your name]

---

## Day +1 to +7: Friendly nudge

**Subject:** Following up on invoice [###]

Hi [Name],

Hope the week is going well. Just checking that invoice [###] ([Amount], due [Date]) landed safely and is in your payment queue.

Could you confirm a payment date so I can keep my cash-flow planning accurate?

Thanks,
[Your name]

---

## Day +8 to +21: Firm reminder

**Subject:** Action needed: invoice [###] overdue

Hi [Name],

Invoice [###] for [Amount] was due on [Date] and is now [N] days overdue. Per our agreed [Net 14] terms, please arrange payment by [Date + 5 business days].

If there is a genuine issue with the invoice, tell me by [date] and I will resolve it immediately. Otherwise I will assume payment is in progress.

Payment link: [link]

Regards,
[Your name]

---

## Day +22+: Final notice (pause work)

**Subject:** Final notice - invoice [###]

Hi [Name],

Invoice [###] for [Amount] is now [N] days past due despite two reminders. I have paused [project / further work] effective today until the balance is settled.

Please pay by [Date + 5 business days] via [link]. If I do not hear from you by then, I will [engage a collection service / take formal action / refer to my accountant] as set out in our agreement.

I would much rather close this cleanly. Reply today if we can arrange a concrete payment plan.

[Your name]

---

## After payment: keep the relationship warm

**Subject:** Payment received - thank you

Hi [Name],

Confirmed: payment for invoice [###] has arrived. Thank you - it's appreciated.

I've marked the project complete and [resumed work / will be in touch about the next milestone].

Best,
[Your name]

---

*Planning aid only, not legal advice. Check contract terms and local rules before charging interest or initiating collection.*""")

    write_text("05_UPGRADE_PATH.md", """# Where to go next

This kit is free. Keep it, share it with another freelancer, and use the calculator whenever you set a new rate.

When you need the full operating system, the matrix has four paid upgrades. Code **LAUNCH20** takes 20% off any of them.

| Your situation | Product | Price | Link |
| --- | --- | --- | --- |
| Invoices, quotes, tax reserve, expenses, cash flow in one spreadsheet | The Freelancer Money Kit | $39 | https://zechen.pocketsflow.com/freelancer-money-kit |
| Your whole client + finance life in linked Notion databases with SOPs | The Freelancer OS - Notion Client & Finance Hub | $79 | https://zechen.pocketsflow.com/freelancer-os-notion-hub |
| Exact words for 24 awkward client moments (pricing pushback, scope creep, late payment) | 120 Client-Situation AI Prompts | $47 | https://zechen.pocketsflow.com/120-client-situation-ai-prompts |
| A calmer dark workspace: original color system + installable themes + 48 SVG icons | Midnight Studio - Developer Theme & Icon Pack | $29 | https://zechen.pocketsflow.com/midnight-studio-theme-pack |

Browse all products: https://eureka97.github.io/digital-product-matrix/

**License:** Free for personal and client-work use. You may share this ZIP unchanged. You may not resell it or repackage it as your own product.
""")

    write_text("00_START_HERE.md", """# Start here - 10 minutes to a better rate

1. Open `01_Rate_and_Overdue_Calculator.xlsx` and edit only the BLUE cells on **Rate Calculator**.
   Your minimum sustainable hourly rate appears in B13. Never quote below it.
2. Google Sheets user? Import `02_Quick_Log_Google_Sheets.csv` and copy the formulas from the XLSX tabs.
3. Read `03_Quick_Cheat_Sheet.pdf` for the 4-step overdue ladder and 6 invoice rules.
4. Keep `04_Overdue_Email_Scripts.md` open next time an invoice slips.
5. `05_UPGRADE_PATH.md` lists the full paid systems (code LAUNCH20 = 20% off).

No sign-up, no tracking, no subscription. Planning aid only, not legal or tax advice.
""")

    write_text("LICENSE.txt", """FREE KIT LICENSE

You may use, copy and share this kit unchanged with other freelancers.
You may use it in your own business and client work.
You may NOT sell it, repackage it, or claim authorship of the files.

Provided as-is, as a planning aid. No legal, tax or financial advice is given.
""")


if __name__ == "__main__":
    build_calculator()
    build_cheat_sheet()
    build_scripts()
    print("FREE KIT READY:", OUT)
