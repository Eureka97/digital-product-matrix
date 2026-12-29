"""Generate 10 Pinterest Pin HTML templates (1000x1500) + publish manifest.

Run: python build/gen_pins.py, then screenshot each marketing/pins/html/pin-XX.html
at 1000x1500 into marketing/pins/pin-XX.png.
Zero third-party dependencies.
"""

import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "marketing", "pins")
HTML_DIR = os.path.join(OUT, "html")
os.makedirs(HTML_DIR, exist_ok=True)

SITE = "eureka97.github.io/digital-product-matrix"
PF = "https://zechen.pocketsflow.com"

PINS = [
    ("Set your freelance floor rate in 4 lines", "Most freelancers divide by 2,080 hours. Real billable hours are closer to 800.", "freelance hourly rate, pricing formula, freelance rates", PF + "/freelance-rate-overdue-quick-kit", "FREE KIT", "Step 1 / 4", "formula"),
    ("The 4-step overdue invoice ladder", "Day -3, Day +1, Day +14, Day +22. Exact words for every step.", "overdue invoice email, freelance invoice, getting paid", PF + "/freelance-rate-overdue-quick-kit", "FREE SCRIPTS", "Step 2 / 4", "ladder"),
    ("Freelance invoice template for Google Sheets", "Copy 5 formulas and get a sendable invoice with automatic tax and balance.", "invoice template google sheets, freelance invoice", PF + "/freelancer-money-kit", "$39", "Money Kit", "sheet"),
    ("7 tabs. One calm money dashboard.", "Invoices, quotes, clients, expenses, tax reserve and overdue status - linked.", "freelance dashboard, money spreadsheet, tax reserve", PF + "/freelancer-money-kit", "$39", "Money Kit", "grid"),
    ("Your Notion client hub, wired in 15 minutes", "6 import-ready databases, 8 formulas and 12 event-triggered SOPs.", "notion client dashboard, notion freelance template", PF + "/freelancer-os-notion-hub", "$79", "Freelancer OS", "nodes"),
    ("The 20-minute Friday money ritual", "Overdue, quotes, upcoming work, expenses. Four views, every Friday.", "freelance admin, notion workflow, weekly review", PF + "/freelancer-os-notion-hub", "$79", "Freelancer OS", "ritual"),
    ("24 client situations. 120 guarded prompts.", "Sorted by the moment you are in - not by AI tool.", "ai prompts freelance, client communication, chatgpt prompts", PF + "/120-client-situation-ai-prompts", "$47", "Prompt Library", "cards"),
    ("When a client says 'your quote is too expensive'", "Reduce scope, never your floor rate. 5 guarded prompts for this exact moment.", "pricing pushback, client objection, freelance quote", PF + "/120-client-situation-ai-prompts", "$47", "Prompt Library", "quote"),
    ("A quiet dark palette for long coding sessions", "9 measured tokens. No pure black, no neon eye-strain, WCAG-checked.", "vscode dark theme, minimal color palette, developer aesthetic", PF + "/midnight-studio-theme-pack", "$29", "Midnight Studio", "palette"),
    ("48 hand-drawn SVG icons + 4 installable themes", "VS Code, Windows Terminal, CSS and Obsidian. Original, commercial license.", "svg icon pack, vscode theme, developer icons", PF + "/midnight-studio-theme-pack", "$29", "Midnight Studio", "icons"),
]


def visual(kind):
    if kind == "formula":
        return """<div class="panel mono">Annual costs = take-home + overhead<br><br>
Gross needed = costs / (1 - tax - profit)<br><br>
Real hours = weeks x hrs/wk x util.<br><br>
<span class="hl">Floor rate = Gross / Real hours</span></div>"""
    if kind == "ladder":
        return """<div class="ladder">
<div><span>DAY -3</span> Courtesy note · invoice link</div>
<div><span>DAY +1</span> Friendly nudge · ask for a date</div>
<div><span>DAY +14</span> Firm reminder · 5-day deadline</div>
<div><span>DAY +22</span> Final notice · pause work</div>
</div>"""
    if kind == "sheet":
        return """<div class="panel mono">D2 &nbsp; =B2*C2<br>
D21 &nbsp; =SUM(D2:D20)<br>
D22 &nbsp; =D21*$K$2<br>
<span class="hl">D23 &nbsp; =D21+D22</span><br><br>
I2 &nbsp; =IF(J2&gt;0,"PAID",IF(TODAY()&gt;G2,"OVERDUE","OPEN"))</div>"""
    if kind == "grid":
        cells = ["DASHBOARD", "SETTINGS", "CLIENTS", "QUOTES", "INVOICES", "EXPENSES", "TAX RESERVE", "OVERDUE"]
        return '<div class="grid">' + "".join('<div class="cell">%s</div>' % c for c in cells) + "</div>"
    if kind == "nodes":
        return """<div class="nodes"><div>CLIENTS</div><div>PROJECTS</div><div>QUOTES</div>
<div class="hl">INVOICES</div><div>EXPENSES</div><div>SOP / TASKS</div></div>"""
    if kind == "ritual":
        return """<div class="ladder">
<div><span>01</span> Overdue view · send one escalation</div>
<div><span>02</span> Quote view · follow up &gt;5 days</div>
<div><span>03</span> Project view · flag next 14 days</div>
<div><span>04</span> Expenses · log &amp; reconcile</div>
</div>"""
    if kind == "cards":
        return """<div class="grid4">
<div>24</div><div>REAL</div><div>CLIENT</div><div>SITUATIONS</div>
<div class="hl">120</div><div>GUARDED</div><div>PROMPTS</div><div>5 PER CASE</div>
</div>"""
    if kind == "quote":
        return """<div class="quote">"Your quote is higher than we expected."<br><br>
<span class="hl">Reduce scope. Never your floor rate.</span></div>"""
    if kind == "palette":
        cols = ["#0E1220", "#161C2E", "#E8E6DF", "#6FD3E0", "#B39DDB", "#E5B95C", "#E88B8B", "#8C95AD", "#2A3350"]
        return '<div class="swatches">' + "".join('<div class="sw" style="background:%s"><span>%s</span></div>' % (c, c) for c in cols) + "</div>"
    return """<div class="grid4"><div>48</div><div>SVG</div><div class="hl">4</div><div>THEMES</div>
<div>VS CODE</div><div>TERMINAL</div><div>CSS</div><div>OBSIDIAN</div></div>"""


TPL = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>
*{box-sizing:border-box;margin:0;padding:0}body{width:1000px;height:1500px;overflow:hidden;background:#0B0F1C;color:#F1EBDD;font:600 20px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
.wrap{width:1000px;height:1500px;padding:72px 76px;display:flex;flex-direction:column;position:relative}
.bg{position:absolute;inset:0;background:radial-gradient(circle at 82% 14%,rgba(212,174,86,.14),transparent 42%),radial-gradient(circle at 12% 88%,rgba(111,227,224,.08),transparent 40%)}
.top{display:flex;justify-content:space-between;align-items:center;color:#D4AE56;font-size:19px;letter-spacing:.16em;text-transform:uppercase;position:relative}
.mark{width:46px;height:46px;border:1.5px solid #D4AE56;border-radius:50%;display:grid;place-items:center;font-size:24px}
.kicker{margin-top:82px;color:#6FE3E0;font-size:20px;letter-spacing:.18em;text-transform:uppercase;position:relative}
h1{font-size:76px;line-height:1.08;letter-spacing:-.025em;margin:26px 0 24px;position:relative;font-weight:750}
.sub{font-size:28px;line-height:1.45;color:#A8B2C9;font-weight:400;max-width:790px;position:relative}
.art{margin-top:56px;flex:1;display:flex;align-items:center;position:relative}
.panel{width:100%;background:#141B2E;border:1px solid #2A334E;border-left:5px solid #D4AE56;border-radius:16px;padding:42px;font-size:25px;line-height:1.95;color:#E8E1CE}
.mono{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:23px}
.hl{color:#D4AE56;font-weight:700}
.ladder{width:100%;display:flex;flex-direction:column;gap:18px}
.ladder div{background:#141B2E;border:1px solid #2A334E;border-radius:12px;padding:26px 30px;font-size:25px;color:#E8E1CE}
.ladder span{display:inline-block;min-width:138px;color:#D4AE56;font-weight:800;letter-spacing:.04em}
.grid{width:100%;display:grid;grid-template-columns:1fr 1fr;gap:16px}
.cell{background:#141B2E;border:1px solid #2A334E;border-radius:12px;padding:34px;text-align:center;font-size:24px;letter-spacing:.1em;color:#C9D2E6}
.grid4{width:100%;display:grid;grid-template-columns:1fr 1fr;gap:16px}
.grid4 div{background:#141B2E;border:1px solid #2A334E;border-radius:12px;padding:30px;text-align:center;font-size:34px;letter-spacing:.08em}
.nodes{width:100%;display:grid;grid-template-columns:1fr 1fr;gap:16px}
.nodes div{background:#141B2E;border:1px solid #2A334E;border-radius:12px;padding:32px;text-align:center;font-size:24px;letter-spacing:.08em}
.nodes .hl{border-color:#D4AE56}
.quote{width:100%;background:#141B2E;border:1px solid #2A334E;border-radius:16px;padding:50px;font-size:36px;line-height:1.45}
.swatches{width:100%;display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.sw{height:150px;border-radius:12px;border:1px solid #2A334E;display:flex;align-items:flex-end;padding:14px}
.sw span{font-size:18px;font-family:ui-monospace,monospace;background:rgba(11,15,28,.72);padding:4px 10px;border-radius:6px;color:#F1EBDD}
.foot{border-top:1px solid #2A334E;padding-top:28px;margin-top:14px;display:flex;justify-content:space-between;align-items:flex-end;position:relative}
.foot .url{font-size:22px;color:#F1EBDD;letter-spacing:.02em}
.foot .hint{font-size:17px;color:#A8B2C9;margin-top:8px;font-weight:400}
.price{background:#D4AE56;color:#0B0F1C;padding:14px 28px;border-radius:10px;font-size:24px;letter-spacing:.08em}
</style></head><body><div class="wrap"><div class="bg"></div>
<div class="top"><span>Moonlit Reflection · Digital Tools</span><span class="mark">✦</span></div>
<div class="kicker">__KICKER__</div>
<h1>__TITLE__</h1>
<div class="sub">__SUB__</div>
<div class="art">__VISUAL__</div>
<div class="foot"><div><div class="url">__URL__</div><div class="hint">Instant download · Save for later</div></div><div class="price">__PRICE__</div></div>
</div></body></html>"""


def main():
    manifest = []
    for i, (title, sub, kw, url, price, kicker, kind) in enumerate(PINS, 1):
        html = (TPL.replace("__TITLE__", title).replace("__SUB__", sub)
                   .replace("__KICKER__", kicker).replace("__VISUAL__", visual(kind))
                   .replace("__URL__", SITE).replace("__PRICE__", price))
        name = "pin-%02d" % i
        with open(os.path.join(HTML_DIR, name + ".html"), "w", encoding="utf-8") as f:
            f.write(html)
        manifest.append({
            "file": name + ".png", "title": title, "description": sub,
            "keywords": kw, "link": url, "board": kicker,
            "alt_text": title + " - " + sub,
        })
    with open(os.path.join(OUT, "pin-manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    write_csv(manifest)
    print("PIN TEMPLATES:", len(manifest))


def write_csv(manifest):
    import csv
    with open(os.path.join(OUT, "pinterest-bulk-upload.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["image_path", "title", "description", "link", "alt_text", "keywords"])
        for m in manifest:
            w.writerow([m["file"], m["title"], m["description"], m["link"], m["alt_text"], m["keywords"]])


if __name__ == "__main__":
    main()
