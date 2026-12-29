"""Generate 'Midnight Studio - Developer Theme & Icon Pack'.

Original dark color system, installable VS Code / Windows Terminal / Obsidian /
CSS themes, 48 hand-authored geometric SVG icons and an HTML icon sheet.
Zero third-party assets, zero dependencies.
"""

import html
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from minipdf import MiniPDF, NAVY, GOLD, INK, MUTED, CREAM

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "products", "midnight-studio")
os.makedirs(os.path.join(OUT, "themes"), exist_ok=True)
os.makedirs(os.path.join(OUT, "icons"), exist_ok=True)

BRAND = "MIDNIGHT STUDIO THEME & ICON PACK"

PALETTE = {
    "bg": "#0E1220",
    "surface": "#161C2E",
    "elevated": "#1E2640",
    "border": "#2E3854",
    "text": "#E8ECF7",
    "muted": "#93A0BE",
    "subtle": "#68779A",
    "cyan": "#5BE3D6",
    "violet": "#A78BFA",
    "amber": "#F4B860",
    "coral": "#F28482",
    "mint": "#7BD88F",
    "blue": "#6FA8FF",
}

ROLES = [
    ("bg", "Editor / app canvas", "Primary dark background"),
    ("surface", "Sidebar, panels", "One step above canvas"),
    ("elevated", "Cards, popovers", "Active surfaces"),
    ("border", "Dividers, outlines", "Low-contrast hairlines"),
    ("text", "Primary foreground", "Body and headings"),
    ("muted", "Secondary text", "Comments, timestamps"),
    ("subtle", "Disabled text", "Placeholders, hints"),
    ("cyan", "Strings, success", "Links and accents"),
    ("violet", "Keywords, types", "Focus rings"),
    ("amber", "Functions, warnings", "Numbers and constants"),
    ("coral", "Errors, deletions", "Diff removals"),
    ("mint", "Added lines", "Diff insertions"),
    ("blue", "Identifiers, info", "Variables and tags"),
]


def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


def luminance(h):
    def ch(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = [ch(x) for x in hex_to_rgb(h)]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    l1, l2 = sorted([luminance(a), luminance(b)], reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def build_vscode():
    p = PALETTE
    theme = {
        "name": "Midnight Studio",
        "type": "dark",
        "colors": {
            "editor.background": p["bg"],
            "editor.foreground": p["text"],
            "editorLineNumber.foreground": p["subtle"],
            "editorLineNumber.activeForeground": p["muted"],
            "editorCursor.foreground": p["cyan"],
            "editor.selectionBackground": "#2A3A5C",
            "editor.lineHighlightBackground": "#141A2B",
            "editorIndentGuide.background1": p["border"],
            "editorWhitespace.foreground": p["border"],
            "editorGutter.background": p["bg"],
            "sideBar.background": p["surface"],
            "sideBar.foreground": p["muted"],
            "sideBar.border": p["border"],
            "sideBarTitle.foreground": p["text"],
            "activityBar.background": "#101524",
            "activityBar.foreground": p["cyan"],
            "activityBar.inactiveForeground": p["subtle"],
            "activityBar.border": p["border"],
            "tab.activeBackground": p["bg"],
            "tab.inactiveBackground": p["surface"],
            "tab.activeForeground": p["text"],
            "tab.inactiveForeground": p["subtle"],
            "tab.border": p["border"],
            "tab.activeBorderTop": p["violet"],
            "panel.background": p["surface"],
            "panel.border": p["border"],
            "terminal.background": p["bg"],
            "terminal.foreground": p["text"],
            "terminal.ansiBlack": p["border"],
            "terminal.ansiRed": p["coral"],
            "terminal.ansiGreen": p["mint"],
            "terminal.ansiYellow": p["amber"],
            "terminal.ansiBlue": p["blue"],
            "terminal.ansiMagenta": p["violet"],
            "terminal.ansiCyan": p["cyan"],
            "terminal.ansiWhite": p["text"],
            "statusBar.background": "#101524",
            "statusBar.foreground": p["muted"],
            "statusBar.border": p["border"],
            "titleBar.activeBackground": "#101524",
            "titleBar.activeForeground": p["text"],
            "titleBar.border": p["border"],
            "widget.shadow": "#05070D",
            "scrollbarSlider.background": "#2E385480",
            "scrollbarSlider.hoverBackground": "#3A476A",
            "minimap.background": p["bg"],
            "input.background": p["elevated"],
            "input.border": p["border"],
            "input.foreground": p["text"],
            "focusBorder": p["violet"],
            "list.activeSelectionBackground": "#263252",
            "list.activeSelectionForeground": p["text"],
            "list.hoverBackground": "#1D253C",
            "dropdown.background": p["elevated"],
            "notification.background": p["elevated"],
            "editorBracketMatch.border": p["violet"],
            "editorBracketMatch.background": "#A78BFA22",
            "diffEditor.insertedTextBackground": "#7BD88F22",
            "diffEditor.removedTextBackground": "#F2848222",
        },
        "tokenColors": [
            {"scope": ["comment", "punctuation.definition.comment"], "settings": {"foreground": p["subtle"], "fontStyle": "italic"}},
            {"scope": ["keyword", "storage", "storage.type", "keyword.control"], "settings": {"foreground": p["violet"]}},
            {"scope": ["keyword.operator", "punctuation"], "settings": {"foreground": p["muted"]}},
            {"scope": ["string", "string.quoted", "constant.character.escape"], "settings": {"foreground": p["cyan"]}},
            {"scope": ["constant.numeric", "constant.language", "constant.other"], "settings": {"foreground": p["amber"]}},
            {"scope": ["entity.name.function", "support.function", "meta.function-call"], "settings": {"foreground": p["amber"]}},
            {"scope": ["entity.name.type", "entity.name.class", "support.type", "support.class"], "settings": {"foreground": p["violet"], "fontStyle": "bold"}},
            {"scope": ["variable", "variable.other", "meta.definition.variable"], "settings": {"foreground": p["text"]}},
            {"scope": ["variable.parameter", "variable.other.readwrite"], "settings": {"foreground": p["blue"]}},
            {"scope": ["entity.name.tag", "support.type.property-name"], "settings": {"foreground": p["blue"]}},
            {"scope": ["entity.other.attribute-name"], "settings": {"foreground": p["mint"]}},
            {"scope": ["invalid", "invalid.illegal"], "settings": {"foreground": p["coral"]}},
            {"scope": ["markup.bold"], "settings": {"foreground": p["text"], "fontStyle": "bold"}},
            {"scope": ["markup.italic"], "settings": {"foreground": p["muted"], "fontStyle": "italic"}},
            {"scope": ["markup.heading"], "settings": {"foreground": p["violet"], "fontStyle": "bold"}},
            {"scope": ["markup.link", "markup.underline.link"], "settings": {"foreground": p["cyan"]}},
        ],
    }
    with open(os.path.join(OUT, "themes", "midnight-studio-vscode.json"), "w", encoding="utf-8") as f:
        json.dump(theme, f, indent=2)


def build_terminal():
    p = PALETTE
    scheme = {
        "name": "Midnight Studio",
        "background": p["bg"],
        "foreground": p["text"],
        "cursorColor": p["cyan"],
        "cursorTextColor": p["bg"],
        "selectionBackground": "#2A3A5C",
        "black": p["border"],
        "red": p["coral"],
        "green": p["mint"],
        "yellow": p["amber"],
        "blue": p["blue"],
        "purple": p["violet"],
        "cyan": p["cyan"],
        "white": p["text"],
        "brightBlack": p["subtle"],
        "brightRed": "#FF9E9C",
        "brightGreen": "#A3EBB2",
        "brightYellow": "#FFD28A",
        "brightBlue": "#96C2FF",
        "brightPurple": "#C9B6FF",
        "brightCyan": "#8FF2E8",
        "brightWhite": "#FFFFFF",
    }
    with open(os.path.join(OUT, "themes", "midnight-studio-windows-terminal.json"), "w", encoding="utf-8") as f:
        json.dump(scheme, f, indent=2)


def build_css():
    p = PALETTE
    css = """:root {
  /* Midnight Studio - original dark color system */
  --ms-bg: %s;
  --ms-surface: %s;
  --ms-elevated: %s;
  --ms-border: %s;
  --ms-text: %s;
  --ms-muted: %s;
  --ms-subtle: %s;
  --ms-cyan: %s;
  --ms-violet: %s;
  --ms-amber: %s;
  --ms-coral: %s;
  --ms-mint: %s;
  --ms-blue: %s;
  --ms-radius: 10px;
  --ms-font-mono: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, Consolas, monospace;
}

body { background: var(--ms-bg); color: var(--ms-text); }
a { color: var(--ms-cyan); }
code, pre { background: var(--ms-surface); border: 1px solid var(--ms-border); border-radius: var(--ms-radius); font-family: var(--ms-font-mono); }
.ms-card { background: var(--ms-surface); border: 1px solid var(--ms-border); border-radius: var(--ms-radius); padding: 16px; }
.ms-badge { display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 12px; background: var(--ms-elevated); color: var(--ms-violet); }
.ms-input { background: var(--ms-elevated); color: var(--ms-text); border: 1px solid var(--ms-border); border-radius: 8px; padding: 8px 12px; }
.ms-input:focus { outline: 2px solid var(--ms-violet); outline-offset: 1px; }

/* Syntax tokens for Prism / highlight.js style markup */
.tok-comment { color: var(--ms-subtle); font-style: italic; }
.tok-keyword { color: var(--ms-violet); }
.tok-string  { color: var(--ms-cyan); }
.tok-number  { color: var(--ms-amber); }
.tok-function{ color: var(--ms-amber); }
.tok-type    { color: var(--ms-violet); font-weight: 600; }
.tok-variable{ color: var(--ms-blue); }
.tok-attr    { color: var(--ms-mint); }
.tok-error   { color: var(--ms-coral); }
""" % tuple(p[k] for k in ["bg", "surface", "elevated", "border", "text", "muted", "subtle", "cyan", "violet", "amber", "coral", "mint", "blue"])
    with open(os.path.join(OUT, "themes", "midnight-studio.css"), "w", encoding="utf-8") as f:
        f.write(css)

    obsidian = """/* Midnight Studio snippet for Obsidian (Appearance -> CSS snippets) */
.theme-dark {
  --background-primary: %s;
  --background-primary-alt: %s;
  --background-secondary: %s;
  --background-modifier-border: %s;
  --text-normal: %s;
  --text-muted: %s;
  --text-faint: %s;
  --text-accent: %s;
  --text-accent-hover: %s;
  --interactive-accent: %s;
  --interactive-accent-hover: %s;
  --text-on-accent: %s;
  --background-modifier-error: %s;
  --text-error: %s;
}
""" % (p["bg"], p["surface"], p["surface"], p["border"], p["text"], p["muted"], p["subtle"],
       p["cyan"], p["mint"], p["violet"], p["blue"], p["bg"], p["coral"], p["coral"])
    with open(os.path.join(OUT, "themes", "midnight-studio-obsidian.css"), "w", encoding="utf-8") as f:
        f.write(obsidian)


# 48 hand-authored geometric icons: 24x24, stroke=currentColor, 1.6px, round caps
ICONS = {
    "moon": '<path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5Z"/>',
    "star": '<path d="m12 3 2.6 5.4 5.9.8-4.3 4.1 1 5.9L12 16.4 6.8 19.2l1-5.9L3.5 9.2l5.9-.8L12 3Z"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    "cloud": '<path d="M7 18h10a4 4 0 0 0 .4-8 6 6 0 0 0-11.6 1.8A3.1 3.1 0 0 0 7 18Z"/>',
    "compass": '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5 5-2Z"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M8 3v4M16 3v4M3 10h18"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    "folder": '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7Z"/>',
    "file": '<path d="M6 3h8l4 4v14H6V3Z"/><path d="M14 3v4h4"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m16 16 5 5"/>',
    "bell": '<path d="M18 9a6 6 0 0 0-12 0c0 5-2 6-2 6h16s-2-1-2-6Z"/><path d="M10 19a2 2 0 0 0 4 0"/>',
    "bookmark": '<path d="M6 3h12v18l-6-4-6 4V3Z"/>',
    "heart": '<path d="M12 20s-8-4.9-8-10.4A4.6 4.6 0 0 1 12 6.2a4.6 4.6 0 0 1 8 3.4C20 15.1 12 20 12 20Z"/>',
    "spark": '<path d="M12 2v6M12 16v6M2 12h6M16 12h6M5 5l4 4M15 15l4 4M19 5l-4 4M9 15l-4 4"/>',
    "code": '<path d="m8 8-4 4 4 4M16 8l4 4-4 4M14 4l-4 16"/>',
    "terminal": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="m7 9 3 3-3 3M13 15h4"/>',
    "branch": '<circle cx="7" cy="6" r="2"/><circle cx="7" cy="18" r="2"/><circle cx="17" cy="8" r="2"/><path d="M7 8v8M17 10a5 5 0 0 1-5 5H7"/>',
    "commit": '<circle cx="12" cy="12" r="3"/><path d="M3 12h6M15 12h6"/>',
    "bug": '<rect x="8" y="8" width="8" height="10" rx="4"/><path d="M9 8V6a3 3 0 0 1 6 0v2M4 11h4M16 11h4M4 16h4M16 16h4M12 18v3"/>',
    "shield": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6l-8-3Z"/><path d="m9 12 2 2 4-4"/>',
    "key": '<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l2 2M14 9l2 2"/>',
    "lock": '<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
    "link": '<path d="M10 13a5 5 0 0 0 7 .5l2-2a5 5 0 0 0-7-7l-1.2 1.2"/><path d="M14 11a5 5 0 0 0-7-.5l-2 2a5 5 0 0 0 7 7l1.2-1.2"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "send": '<path d="M21 3 3 10l7 3 3 7 8-17Z"/><path d="M10 13 21 3"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-7 8-7s8 3 8 7"/>',
    "users": '<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 5a3 3 0 0 1 0 6M17 14c2.3.6 4 2.6 4 5"/>',
    "chart": '<path d="M4 20V4M4 20h16"/><path d="M8 16v-5M12 16V8M16 16v-8M20 16v-3"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5 9-5ZM3 13l9 5 9-5M3 17l9 5 9-5"/>',
    "grid": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
    "sliders": '<path d="M4 7h16M4 17h16"/><circle cx="9" cy="7" r="2"/><circle cx="16" cy="17" r="2"/>',
    "play": '<path d="M8 5v14l11-7-11-7Z"/>',
    "pause": '<rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/>',
    "settings": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M2 12h3M19 12h3M4.9 19.1 7 17M17 7l2.1-2.1"/>',
    "power": '<path d="M12 3v9"/><path d="M6.5 6.5a8 8 0 1 0 11 0"/>',
    "download": '<path d="M12 3v12M7 11l5 5 5-5M4 20h16"/>',
    "upload": '<path d="M12 16V4M7 9l5-5 5 5M4 20h16"/>',
    "check": '<path d="m4 12 5 5L20 6"/>',
    "close": '<path d="M5 5l14 14M19 5 5 19"/>',
    "plus": '<path d="M12 4v16M4 12h16"/>',
    "minus": '<path d="M4 12h16"/>',
    "arrow-right": '<path d="M4 12h16M14 6l6 6-6 6"/>',
    "arrow-up-right": '<path d="M7 17 17 7M8 7h9v9"/>',
    "chevron": '<path d="m9 6 6 6-6 6"/>',
    "refresh": '<path d="M20 11a8 8 0 1 0-2 6"/><path d="M20 4v7h-7"/>',
    "trash": '<path d="M4 7h16M9 7V4h6v3M6 7l1 14h10l1-14M10 11v6M14 11v6"/>',
    "palette": '<path d="M12 3a9 9 0 1 0 0 18h1.5a2 2 0 0 0 1.4-3.4 2 2 0 0 1 1.4-3.4H19a2 2 0 0 0 2-2A9 9 0 0 0 12 3Z"/><circle cx="8" cy="10" r="1"/><circle cx="12" cy="7" r="1"/><circle cx="16" cy="10" r="1"/>',
}


def svg(name, body, size=24):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 24 24" '
            'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" '
            'stroke-linejoin="round" aria-label="%s">%s</svg>' % (size, size, name, body))


def build_icons():
    for name, body in ICONS.items():
        with open(os.path.join(OUT, "icons", "%s.svg" % name), "w", encoding="utf-8") as f:
            f.write(svg(name, body) + "\n")
    p = PALETTE
    cards = "\n".join(
        '<div class="card"><div class="ico">%s</div><div class="name">%s.svg</div></div>'
        % (svg(name, body, 28), html.escape(name)) for name, body in ICONS.items()
    )
    sheet = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Midnight Studio - 48 Icons</title>
<style>
body{margin:0;padding:40px;background:%s;color:%s;font:14px system-ui,sans-serif}
h1{font-size:24px;font-weight:600;margin:0 0 6px}
p{color:%s;margin:0 0 28px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(132px,1fr));gap:12px}
.card{background:%s;border:1px solid %s;border-radius:10px;padding:18px 10px;text-align:center}
.ico{height:36px;display:flex;align-items:center;justify-content:center;color:%s;margin-bottom:10px}
.name{font:11px ui-monospace,monospace;color:%s}
</style></head><body>
<h1>Midnight Studio Icon Set</h1>
<p>48 original geometric line icons - 24x24 viewBox, currentColor, MIT-style usage license included.</p>
<div class="grid">%s</div></body></html>
""" % (p["bg"], p["text"], p["muted"], p["surface"], p["border"], p["cyan"], p["muted"], cards)
    with open(os.path.join(OUT, "icons", "icon-sheet.html"), "w", encoding="utf-8") as f:
        f.write(sheet)


def build_spec_pdf():
    pdf = MiniPDF(title=BRAND)
    pdf.text(pdf.margin, pdf.y - 36, "MIDNIGHT STUDIO", 24, "bold", NAVY)
    pdf.text(pdf.margin, pdf.y - 58, "Original dark color system, editor themes & 48 geometric icons", 11.5, "regular", MUTED)
    pdf.line(pdf.margin, pdf.y - 74, 595.28 - pdf.margin, pdf.y - 74, GOLD, 1.2)
    pdf.y -= 100

    pdf.heading("01  Color tokens and measured contrast")
    pdf.paragraph(
        "Every accent below was chosen for legibility on the #0E1220 canvas. Contrast ratios are WCAG 2.1 "
        "relative-luminance calculations against the primary background (AA text = 4.5:1, AA large = 3:1).")
    pdf.subheading("Swatch  |  HEX  |  Contrast on bg  |  Role")
    for key, role, note in ROLES:
        h = PALETTE[key]
        ratio = contrast(h, PALETTE["bg"])
        pdf.bullet("%-10s %s   ratio %.2f:1   %s - %s" % (key, h, ratio, role, note), 9.0)
    pdf.space(8)

    pdf.heading("02  What is inside")
    for b in [
        "themes/midnight-studio-vscode.json - full VS Code workbench + 16 syntax token rules.",
        "themes/midnight-studio-windows-terminal.json - 16-color ANSI scheme for Windows Terminal.",
        "themes/midnight-studio.css - CSS custom properties, component classes and syntax tokens.",
        "themes/midnight-studio-obsidian.css - Obsidian dark-mode CSS snippet.",
        "icons/ - 48 original 24x24 SVG line icons + icon-sheet.html visual index.",
        "00_START_HERE.md - step-by-step installation for each target app.",
    ]:
        pdf.bullet(b)
    pdf.space(8)

    pdf.heading("03  Install in 60 seconds")
    pdf.subheading("VS Code")
    pdf.paragraph("Extensions -> search 'Midnight Studio' is NOT required: copy themes/midnight-studio-vscode.json into "
                  "%USERPROFILE%\\.vscode\\extensions\\midnight-studio-1.0.0\\themes\\, add a package.json with "
                  "contributes.themes pointing to that file, then reload and select Midnight Studio in File > Preferences > Theme > Color Theme.", 10, 14)
    pdf.subheading("Windows Terminal")
    pdf.paragraph("Open Settings > JSON, paste the contents of midnight-studio-windows-terminal.json inside the "
                  "'schemes' array, then set colorScheme to \"Midnight Studio\" in your profile.", 10, 14)
    pdf.subheading("Obsidian")
    pdf.paragraph("Copy midnight-studio-obsidian.css into .obsidian/snippets/ in your vault, then enable it under "
                  "Settings > Appearance > CSS snippets.", 10, 14)
    pdf.space(8)

    pdf.heading("04  Design rules used")
    pdf.bullet("Canvas stays quiet (#0E1220); surfaces step up in luminance by one small increment each.")
    pdf.bullet("Syntax colors encode meaning consistently: violet = structure, cyan = strings/links, amber = values/functions, coral = errors.")
    pdf.bullet("No neon pure RGB accents - every accent is softened to reduce eye strain over long sessions.")
    pdf.bullet("All 48 icons share a 24x24 grid, 1.6px stroke and round caps/joins; they inherit currentColor.")
    pdf.bullet("100% original palette and hand-authored SVG paths; no third-party themes or icon fonts bundled.")

    pdf.save(os.path.join(OUT, "01_Color_Specification.pdf"),
             kicker=BRAND, footer="Midnight Studio  |  Personal Edition")


def build_docs():
    start = """# START HERE - Midnight Studio Theme & Icon Pack

Original dark color system for developers and makers. Includes 4 theme targets,
a measured color specification and 48 hand-authored SVG icons.

## Install

### VS Code (local extension, no marketplace needed)
1. Create `%USERPROFILE%\\.vscode\\extensions\\midnight-studio-1.0.0\\themes\\`.
2. Copy `themes/midnight-studio-vscode.json` into that `themes` folder.
3. Create `package.json` beside `themes` with:
   `{"name":"midnight-studio","displayName":"Midnight Studio","version":"1.0.0","engines":{"vscode":"^1.70.0"},"contributes":{"themes":[{"label":"Midnight Studio","uiTheme":"vs-dark","path":"./themes/midnight-studio-vscode.json"}]}}`
4. Reload VS Code, then Ctrl+K Ctrl+T -> Midnight Studio.

### Windows Terminal
Open Settings -> JSON. Paste `themes/midnight-studio-windows-terminal.json` as an
entry inside `"schemes": [ ... ]`, then set `"colorScheme": "Midnight Studio"`.

### Any website / web app
Copy `themes/midnight-studio.css` into your project and use the `--ms-*` variables.

### Obsidian
Copy `themes/midnight-studio-obsidian.css` into `<vault>/.obsidian/snippets/` and enable it.

### Icons
Open `icons/icon-sheet.html` in a browser to preview all 48 icons. Use any
`icons/*.svg` inline or as an image. They inherit `currentColor` when inlined.

## Files
| Path | Description |
| --- | --- |
| themes/midnight-studio-vscode.json | VS Code workbench + syntax theme |
| themes/midnight-studio-windows-terminal.json | Windows Terminal ANSI scheme |
| themes/midnight-studio.css | Web CSS variables & syntax classes |
| themes/midnight-studio-obsidian.css | Obsidian CSS snippet |
| icons/*.svg | 48 original geometric line icons |
| icons/icon-sheet.html | Visual index of all icons |
| 01_Color_Specification.pdf | Palette, WCAG contrast ratios & install guide |
| LICENSE.txt | Usage license |
"""
    with open(os.path.join(OUT, "00_START_HERE.md"), "w", encoding="utf-8") as f:
        f.write(start)

    lic = """LICENSE - Midnight Studio Theme & Icon Pack

Copyright (c) 2026 Moonlit Reflection. All rights reserved.

GRANTED: Use these themes, color tokens and SVG icons in unlimited personal
and commercial projects, including client websites, applications, slides and
documentation, without attribution.

NOT GRANTED: Reselling, redistributing or bundling the theme files or icon
SVGs as a competing asset pack, icon font, or template product, in whole or
in substantial part, without written permission.

All palette values and SVG paths are original works created for this pack.
"""
    with open(os.path.join(OUT, "LICENSE.txt"), "w", encoding="utf-8") as f:
        f.write(lic)


if __name__ == "__main__":
    build_vscode()
    build_terminal()
    build_css()
    build_icons()
    build_spec_pdf()
    build_docs()
    print("MIDNIGHT STUDIO OK:", len(ICONS), "icons;", sorted(os.listdir(OUT)))
