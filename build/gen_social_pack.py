"""Generate a 30-post social pack, 14-day schedule and 3 long-form Reddit posts.

All posts are value-first, situation-based and map to one exact product or guide URL.
Run: python build/gen_social_pack.py
"""

import csv
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "marketing", "social")
os.makedirs(OUT, exist_ok=True)

PF = "https://zechen.pocketsflow.com"
GUIDES = "https://eureka97.github.io/digital-product-matrix/guides"
STORE = "https://eureka97.github.io/digital-product-matrix/"

FREE = PF + "/freelance-rate-overdue-quick-kit"
MONEY = PF + "/freelancer-money-kit"
OS = PF + "/freelancer-os-notion-hub"
PROMPTS = PF + "/120-client-situation-ai-prompts"
STUDIO = PF + "/midnight-studio-theme-pack"
TAROT = PF + "/mystic-star-tarot-system"

# (channel, theme, body, link, link_label)
POSTS = [
    ("X", "Pricing", "Most freelancers divide their target salary by 2,080 hours. That number is fiction.\n\n46 billable weeks x 22 hours x 80% utilization = ~810 real hours a year.\n\nDivide by 810, not 2,080. The difference is usually 2.5x.", GUIDES + "/how-to-calculate-freelance-hourly-rate/", "Full 4-line formula"),
    ("Threads", "Pricing", "A client asks for 20% off.\n\nWrong move: discount your rate.\n\nRight move: remove 20% of the scope.\n\nYour floor rate protects every future quote. Scope is the only thing you should flex.", FREE, "Free rate calculator"),
    ("LinkedIn", "Pricing", "Three numbers every independent consultant should know before quoting a fixed-scope project:\n\n1. Floor hourly rate\n2. Honest hour estimate\n3. A 20% contingency\n\nProject floor = 1 x 2 x 3. Everything below that is a subsidy.", MONEY, "Pricing-floor worksheet in the Money Kit"),
    ("X", "Pricing", "Taking a 50% deposit is not 'aggressive'.\n\nIt is the simplest filter for whether a client is serious, and it halves your cash-flow risk on any project over $1,000.", MONEY, "Invoice & quote templates"),
    ("Threads", "Pricing", "If your quote feels too high, check what you are including.\n\nUnlimited revisions? Two extra rounds? Weekend support?\n\nPrice the outcome, cap the hours, and write the boundary into the quote before the client signs.", PROMPTS, "5 prompts for 'too expensive'"),
    ("X", "Invoicing", "Invoice the day you deliver, not at month-end.\n\nThe longer the gap between delivery and invoice, the weaker the memory of the value you created. Speed is a collection strategy.", GUIDES + "/freelance-invoice-template-google-sheets/", "5 Google Sheets formulas"),
    ("LinkedIn", "Invoicing", "A freelance invoice only needs 8 columns to be finance-team friendly: item, qty, rate, line total, invoice #, issue date, due date, status.\n\nBoring invoices get paid. Creative invoices sit in approval queues.", GUIDES + "/freelance-invoice-template-google-sheets/", "Copy-ready template guide"),
    ("X", "Invoicing", "Put the due date in the subject line.\n\n'Invoice #104 - due 12 Dec' gets opened before 'Invoice attached' every single time.", MONEY, "Money Kit"),
    ("Threads", "Invoicing", "Net 14 for existing clients.\nNet 7 or due on receipt for new clients under $1,000.\n\n'Please pay when convenient' is not a payment term. It is an invitation to be last in line.", MONEY, "Terms & invoice playbook"),
    ("X", "Overdue", "Day +1 overdue: 'Just checking this landed safely - can you confirm a payment date?'\n\nNo apology. No explanation. No 'sorry to bother you'. You delivered agreed work on agreed terms.", GUIDES + "/overdue-invoice-email-template/", "Full 4-step ladder"),
    ("Threads", "Overdue", "The fastest way to get an overdue invoice paid is not a better email.\n\nIt is pausing work the moment the invoice passes due.\n\nContinuing to deliver teaches the client that the due date is optional.", FREE, "5 free overdue scripts"),
    ("LinkedIn", "Overdue", "Late fees only work if the rate was agreed in writing BEFORE the invoice became due.\n\nCheck local rules too - many jurisdictions cap or restrict interest.\n\nPut the terms in the quote, repeat them on the invoice, and keep the calculator as a planning aid.", FREE, "Contract-safe late-fee calculator"),
    ("X", "Overdue", "'Their finance team is slow' is fine. Ask for the exact payment date and who to follow up with, then put that date in your calendar.\n\nVague answers get vague follow-ups. Dates get paid.", PROMPTS, "Prompt for payment-date follow-up"),
    ("Threads", "Overdue", "Three rules for chasing money without burning the relationship:\n\n1. Short\n2. Dated\n3. Factual\n\nEvery extra adjective makes it harder for the other side's finance team to act.", GUIDES + "/overdue-invoice-email-template/", "Copy-and-send templates"),
    ("X", "Notion", "Most Notion client dashboards fail because someone built one giant 'Clients' table with 40 columns.\n\nSix small relational databases beat one mega-table every time: Clients, Projects, Quotes, Invoices, Expenses, SOP.", GUIDES + "/notion-client-management-dashboard-template/", "Database architecture guide"),
    ("LinkedIn", "Notion", "The three rollups that make a Notion dashboard worth opening weekly:\n\n- Outstanding balance per client\n- Effective hourly rate per project\n- Total overdue across all invoices\n\nEverything else is decoration.", OS, "6-database Notion hub"),
    ("Threads", "Notion", "20-minute Friday money ritual:\n\n1. Overdue view -> send one escalation\n2. Quote view -> follow up anything >5 days\n3. Project view -> flag the next 14 days\n4. Expenses -> log the week\n\nClose the laptop. Weekend starts.", OS, "12 event-triggered SOPs"),
    ("X", "Notion", "You do not need a paid Notion plan for a client + finance hub. Relations, rollups, formulas and multiple databases all work on Free.", OS, "Works on Notion Free"),
    ("Threads", "Notion", "All data in our Notion hub is plain CSV. Import in 15 minutes, export whenever you want.\n\nNo subscription lock-in, no proprietary export format.", OS, "6 CSV databases included"),
    ("X", "AI Prompts", "'Write a polite email about a late invoice' gives you corporate mush.\n\nSituation-based prompting gives you a 4-line email with a date, terms reference and a clear next step. Context beats adjectives.", PROMPTS, "120 situation-based prompts"),
    ("LinkedIn", "AI Prompts", "We organized 120 prompts by 24 real freelance moments, not by AI tool...\n\n'Client says the budget is frozen'\n'Client adds scope without mentioning price'\n'Invoice 30 days overdue'\n'Quote sits unanswered for a week'\n\nThe right prompt depends on the moment, not the model.", PROMPTS, "Prompt library"),
    ("Threads", "AI Prompts", "Every prompt in the library has a guardrail: no legal or tax claims, no invented facts, no aggressive threats.\n\nUseful output beats confident nonsense.", PROMPTS, "Guarded prompt pack"),
    ("X", "AI Prompts", "Biggest waste in AI prompts: asking for '10 tips'.\n\nAsk for 'the exact 4 sentences to send to a client who asked for a discount without cutting scope' instead. Specificity is the whole product.", PROMPTS, "24 situations x 5 prompts"),
    ("X", "Design / Dev", "Pure black + pure white in a dark theme causes halation: the text appears to glow.\n\nDeep navy #0E1220 with warm off-white #E8E6DF is calmer for 8-hour coding sessions.", GUIDES + "/minimal-dark-vscode-theme-color-palette/", "9-token palette + JSON"),
    ("Threads", "Design / Dev", "A dark theme is not 'dark enough' if comments become invisible on a laptop in daylight.\n\nAim for 4.5:1 contrast on muted text, 3:1 on borders. Legibility beats drama.", STUDIO, "Measured WCAG contrast spec"),
    ("X", "Design / Dev", "48 hand-drawn geometric SVG icons, 1.6px strokes, currentColor, no icon font dependency.\n\nPlus matching VS Code, Windows Terminal, CSS and Obsidian themes. Original palette, commercial license.", STUDIO, "Midnight Studio pack"),
    ("LinkedIn", "Design / Dev", "We measured WCAG 2.1 contrast for all 13 color roles against the #0E1220 canvas before shipping the theme.\n\nAesthetic taste is subjective; contrast ratios are not.", STUDIO, "Color specification PDF"),
    ("Threads", "Tarot", "The Mystic Star Tarot System is now live: 78-card upright & reversed quick reference, 12 spread layouts, a 30-day daily draw journal and 30 AI reading prompts.\n\nBuilt for people who want structure, not vague mysticism.", TAROT, "Explore the system"),
    ("X", "Bundle", "Five structured tools, one free entry point.\n\nStart with the free Rate & Overdue Quick Kit. Upgrade only if the full systems save you more than they cost.\n\nCode LAUNCH20 takes 20% off any paid product.", STORE, "Browse all products"),
    ("Threads", "Bundle", "Everything in the matrix is original, instant-download and comes with a 30-day no-questions-asked refund.\n\nStart free here, then pick the system that matches your actual bottleneck.", FREE, "Free starter kit"),
]


def main():
    # 1. Full 30-post pack
    lines = [
        "# 30 Value-First Social Posts",
        "",
        "Write in your own voice, keep the formatting, and drop the link in the first reply or caption depending on platform norms.",
        "Discount code **LAUNCH20** = 20% off any paid product.",
        "",
    ]
    for i, (channel, theme, body, link, label) in enumerate(POSTS, 1):
        lines += [
            "---",
            "",
            "## Post %02d · %s · %s" % (i, channel, theme),
            "",
            body,
            "",
            "**Link:** [%s](%s)" % (label, link),
            "",
        ]
    with open(os.path.join(OUT, "30_posts.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    # 2. 30-day schedule (one post per day, platform taken from each post itself)
    import datetime

    start = datetime.date(2026, 12, 29)
    slot = {"X": ["09:30", "17:30"], "Threads": ["12:15", "20:00"], "LinkedIn": ["08:45", "10:15"]}
    seen = {"X": 0, "Threads": 0, "LinkedIn": 0}
    schedule_rows = []
    for idx, p in enumerate(POSTS, 1):
        plat = p[0]
        k = seen[plat]
        seen[plat] += 1
        t = slot[plat][k % len(slot[plat])]
        action = "Post value; put link in first reply" if plat == "X" else "Post with link in caption"
        if plat == "LinkedIn":
            action += " + reply to every comment within 2h"
        schedule_rows.append([
            "Day %02d" % idx,
            (start + datetime.timedelta(days=idx - 1)).isoformat(),
            plat, t, "%02d" % idx, p[1], p[3], action,
        ])
    header = ["Day", "Date", "Platform", "Time (UTC+8)", "Post #", "Theme", "Primary Link", "Action"]
    for name, rows in [("30_day_schedule.csv", schedule_rows), ("14_day_schedule.csv", schedule_rows[:14])]:
        with open(os.path.join(OUT, name), "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(header)
            w.writerows(rows)

    # Machine-readable schedule for the daily publishing automation
    import json
    with open(os.path.join(OUT, "schedule.json"), "w", encoding="utf-8") as f:
        json.dump([
            {
                "day": r[0], "date": r[1], "platform": r[2], "time": r[3],
                "postNo": int(r[4]), "theme": r[5], "body": p[2],
                "link": p[3], "linkLabel": p[4], "action": r[7],
            }
            for r, p in zip(schedule_rows, POSTS)
        ], f, ensure_ascii=False, indent=2)

    # 3. Long-form Reddit value posts (no direct product pitch in body)
    reddit = """# 3 Long-Form Reddit Value Posts

**Rules:** Post to r/freelance, r/Entrepreneur or r/Notion with the *value* body only. Do not paste the product link into the main post — wait for someone to ask, then answer honestly and mention the free kit first. Most subreddits remove direct promo.

---

## 1. r/freelance — "I tracked my real billable hours for 3 months and my rate was 2.4x too low"

Title: After 3 years of freelancing I finally tracked my actual billable hours - here is the formula that fixed my pricing

Body:

Most pricing advice divides your target income by 2,080 hours. I did that for three years and wondered why I was always behind.

Last quarter I logged every hour in two buckets: billable and everything else (proposals, invoicing, admin, scope creep, waiting on clients, sick days). The result:

- 46 working weeks
- Average 22 genuinely billable hours per week
- ~80% utilization once I stopped pretending every hour was sellable
- **~810 real billable hours per year, not 2,080**

The formula I now use:

```
annual_costs = target_take_home + business_overhead
gross_needed = annual_costs / (1 - tax_reserve - profit_margin)
real_hours   = weeks * billable_hours_per_week * utilization
floor_rate   = gross_needed / real_hours
```

With $72k take-home, $6k overhead, 25% tax reserve, 15% margin, that comes to $130k / 810 = ~$160/hr as a hard floor. I quote around $200/hr.

Two things that changed alongside the number:
1. I stopped discounting my rate and started cutting scope instead.
2. I require a 40-50% deposit on anything over $1,000.

Curious what other people's real billable-hour count is - is 800-1,000 typical?

*(If comments ask for a calculator: there is a free spreadsheet I made at https://zechen.pocketsflow.com/freelance-rate-overdue-quick-kit - no signup.)*

---

## 2. r/freelance — "The exact 4-step invoice escalation ladder that stopped me from chasing money"

Title: A 4-step overdue invoice ladder that gets you paid without burning client relationships

Body:

I used to either wait too long (and feel awkward) or send one angry email on day 30 (and lose the client). What works is changing the tone on a schedule, not improvising.

- **Day -3:** Short courtesy note with the invoice link. No apology.
- **Day +1 to +7:** "Just checking this landed safely - can you confirm a payment date?"
- **Day +8 to +21:** Restate the agreed terms, attach the invoice, give a 5-business-day deadline.
- **Day +22+:** Final notice, pause work, state the next step factually.

Three rules matter more than the exact words:
1. Invoice on the delivery day, not at month-end.
2. Put the due date in the subject line (`Invoice #104 - due 12 Dec`).
3. Pause work when an invoice passes due. Continuing to deliver teaches the client the due date is optional.

Also: only charge late interest if the rate was agreed in writing *before* the due date, and check your local rules - some places cap it.

Happy to share the 5 scripts I actually send if anyone wants them.

*(Free copy-and-send templates: https://zechen.pocketsflow.com/freelance-rate-overdue-quick-kit)*

---

## 3. r/Notion — "The 6-database client + finance architecture that finally stuck"

Title: Why one giant Clients table never works - the 6-database structure that finally stuck for my solo business

Body:

My first Notion setup was one Clients table with 40 columns. By month two nobody (including me) opened it.

What finally worked was separating ownership across six small relational databases:

1. **Clients** - name, status, source, default terms, effective rate
2. **Projects** - relation to Clients; scope, fee, dates, status
3. **Quotes** - relation to Clients + Projects; amount, sent date, decision
4. **Invoices** - relation to Projects; amount, due date, paid amount, balance, days late
5. **Expenses** - relation to Projects; date, vendor, category, amount
6. **SOP / Tasks** - trigger-based checklists linked to Clients or Invoices

Only three rollups earn their keep:
- Outstanding balance per client
- Effective hourly rate per project
- Total overdue across all invoices

Plus a 20-minute Friday ritual: overdue view, stale quotes view, next-14-days project view, expenses.

Everything works on Notion Free (relations, rollups, formulas). Export is plain CSV so there is no lock-in.

If anyone wants the CSV structure I use, say the word and I will write it up.

*(Full 6-database import pack + SOPs: https://zechen.pocketsflow.com/freelancer-os-notion-hub)*
"""
    with open(os.path.join(OUT, "reddit_value_posts.md"), "w", encoding="utf-8") as f:
        f.write(reddit)

    print("SOCIAL PACK READY:", len(POSTS), "posts + 30-day schedule + 3 Reddit posts")


if __name__ == "__main__":
    main()
