"""Minimal, zero-dependency PDF writer (PDF 1.4, standard Type1 fonts).

Supports multi-page documents, vector lines/rectangles, wrapped text,
headings, tables, and consistent celestial styling. No third-party packages.
"""

import zlib

PAGE_W, PAGE_H = 595.28, 841.89  # A4 in points

NAVY = (0.071, 0.106, 0.227)
NAVY_SOFT = (0.110, 0.157, 0.302)
GOLD = (0.788, 0.635, 0.153)
GOLD_PALE = (0.955, 0.918, 0.820)
CREAM = (0.984, 0.973, 0.945)
INK = (0.137, 0.169, 0.271)
MUTED = (0.400, 0.435, 0.510)
WHITE = (1.0, 1.0, 1.0)
BORDER = (0.855, 0.827, 0.746)

FONTS = {"regular": "F1", "bold": "F2", "serif": "F3", "italic": "F4"}


def _esc(s):
    s = str(s)
    # Normalize common non-ASCII punctuation to safe WinAnsi equivalents
    repl = {
        "·": "-", "—": "-", "–": "-", "’": "'", "‘": "'",
        "“": '"', "”": '"', "→": "->", "✦": "*", "★": "*",
        "☽": "C", "☉": "S", "🜂": "Fire", "🜄": "Water",
        "🜁": "Air", "🜃": "Earth", "•": "-", "…": "...",
    }
    for k, v in repl.items():
        s = s.replace(k, v)
    out = []
    for ch in s:
        o = ord(ch)
        if 32 <= o <= 126:
            out.append(ch)
        elif ch in "\n\r\t":
            out.append(" ")
        elif o < 256:
            out.append(ch)
        else:
            out.append("?")
    s = "".join(out)
    return s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def _rgb(c):
    return "%.3f %.3f %.3f" % c


def _width(text, size, bold=False):
    # Conservative average advance width for Helvetica-family fonts
    factor = 0.54 if bold else 0.50
    return len(text) * size * factor


class MiniPDF:
    def __init__(self, title="Mystic Star Tarot System", margin=46):
        self.title = title
        self.margin = margin
        self.pages = []
        self.ops = []
        self.y = 0
        self._new_page()

    def _new_page(self, color=CREAM):
        if self.ops:
            self.pages.append("\n".join(self.ops))
        self.ops = []
        self.ops.append("q %s rg 0 0 %.2f %.2f re f Q" % (_rgb(color), PAGE_W, PAGE_H))
        self.y = PAGE_H - self.margin

    def _emit(self, s):
        self.ops.append(s)

    def rect(self, x, y, w, h, fill=None, stroke=None, lw=0.7):
        parts = ["q"]
        if fill:
            parts.append("%s rg" % _rgb(fill))
        if stroke:
            parts.append("%s RG %.2f w" % (_rgb(stroke), lw))
        parts.append("%.2f %.2f %.2f %.2f re %s Q" % (
            x, y, w, h, "f" if fill and not stroke else ("B" if fill and stroke else "S")))
        self._emit(" ".join(parts))

    def line(self, x1, y1, x2, y2, color=GOLD, lw=0.8):
        self._emit("q %s RG %.2f w %.2f %.2f m %.2f %.2f l S Q" % (
            _rgb(color), lw, x1, y1, x2, y2))

    def text(self, x, y, s, size=10, font="regular", color=INK, align="left"):
        s = _esc(s)
        if align == "center":
            x -= _width(s, size, font == "bold") / 2
        elif align == "right":
            x -= _width(s, size, font == "bold")
        self._emit("q BT /%s %.2f Tf %s rg 1 0 0 1 %.2f %.2f Tm (%s) Tj ET Q" % (
            FONTS[font], size, _rgb(color), x, y, s))

    def wrap(self, s, max_width, size=10, font="regular"):
        words = str(s).replace("\n", " \n ").split(" ")
        lines, cur = [], ""
        for w in words:
            if w == "\n":
                lines.append(cur)
                cur = ""
                continue
            trial = (cur + " " + w).strip()
            if cur and _width(trial, size, font == "bold") > max_width:
                lines.append(cur)
                cur = w
            else:
                cur = trial
        if cur:
            lines.append(cur)
        return lines

    def paragraph(self, s, size=10, leading=14, font="regular", color=INK,
                  indent=0, max_width=None, gap=6):
        avail = max_width if max_width else PAGE_W - 2 * self.margin - indent
        for line in self.wrap(s, avail, size, font):
            self.ensure(leading + 4)
            self.text(self.margin + indent, self.y - size, line, size, font, color)
            self.y -= leading
        self.y -= gap
        return self

    def ensure(self, needed):
        if self.y - needed < self.margin + 24:
            self._new_page()

    def space(self, n=10):
        self.y -= n
        return self

    def heading(self, s, size=16, color=NAVY, top=8, bottom=8):
        self.ensure(size + top + bottom + 18)
        self.y -= top
        self.text(self.margin, self.y - size, s, size, "bold", color)
        self.y -= size + 4
        self.line(self.margin, self.y, PAGE_W - self.margin, self.y, GOLD, 1.0)
        self.y -= bottom
        return self

    def subheading(self, s, size=11.5, color=GOLD, top=6, bottom=4):
        self.ensure(size + top + bottom + 12)
        self.y -= top
        self.text(self.margin, self.y - size, s, size, "bold", color)
        self.y -= size + bottom
        return self

    def bullet(self, s, size=9.5, color=INK, marker="- "):
        avail = PAGE_W - 2 * self.margin - 16
        lines = self.wrap(s, avail, size)
        for i, line in enumerate(lines):
            self.ensure(14)
            self.text(self.margin + 6, self.y - size, marker if i == 0 else "  ",
                      size, "bold", GOLD)
            self.text(self.margin + 18, self.y - size, line, size, "regular", color)
            self.y -= 13
        return self

    def header_footer(self, kicker="DIGITAL PRODUCT", footer="Personal Edition"):
        for idx, ops in enumerate(self.pages):
            header = []
            header.append("q %s rg 0 %.2f %.2f 26 re f Q" % (
                _rgb(NAVY), PAGE_H - 26, PAGE_W))
            # header text appended as content stream prefix
            h = "q BT /F2 7.5 Tf %s rg 1 0 0 1 %.2f %.2f Tm (%s) Tj ET Q" % (
                _rgb(GOLD_PALE), self.margin, PAGE_H - 16.5, _esc(kicker))
            f = "q %s RG 0.5 w %.2f 30 m %.2f 30 l S Q" % (
                _rgb(BORDER), self.margin, PAGE_W - self.margin)
            ft = "q BT /F1 7.5 Tf %s rg 1 0 0 1 %.2f 18 Tm (%s) Tj ET Q" % (
                _rgb(MUTED), self.margin,
                _esc(footer))
            pg = "q BT /F1 7.5 Tf %s rg 1 0 0 1 %.2f 18 Tm (%s) Tj ET Q" % (
                _rgb(MUTED), PAGE_W - self.margin - 18, _esc("%02d" % (idx + 1)))
            self.pages[idx] = "\n".join([header[0], h, ops, f, ft, pg])

    def save(self, path, kicker=None, footer=None):
        if self.ops:
            self.pages.append("\n".join(self.ops))
            self.ops = []
        self.header_footer(kicker or self.title.upper(), footer or self.title)
        objs = []
        # 1 catalog, 2 pages, 3-6 fonts, then pairs of (page, content)
        n_pages = len(self.pages)
        kids = " ".join(" %d 0 R" % (7 + i * 2) for i in range(n_pages))
        objs.append("<< /Type /Catalog /Pages 2 0 R >>")
        objs.append("<< /Type /Pages /Count %d /Kids [%s] >>" % (n_pages, kids))
        objs.append("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
        objs.append("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>")
        objs.append("<< /Type /Font /Subtype /Type1 /BaseFont /Times-Roman /Encoding /WinAnsiEncoding >>")
        objs.append("<< /Type /Font /Subtype /Type1 /BaseFont /Times-Italic /Encoding /WinAnsiEncoding >>")
        for content in self.pages:
            raw = content.encode("latin-1", "replace")
            comp = zlib.compress(raw)
            objs.append("<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %.2f %.2f] "
                        "/Resources << /Font << /F1 3 0 R /F2 4 0 R /F3 5 0 R /F4 6 0 R >> >> "
                        "/Contents %d 0 R >>" % (PAGE_W, PAGE_H, 2 + len(objs)))
            objs.append("<< /Length %d /Filter /FlateDecode >>\nstream\n" % len(comp))
            # store stream separately below
            objs[-1] = (objs[-1], comp)

        out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
        offsets = [0]
        for i, obj in enumerate(objs, 1):
            offsets.append(len(out))
            out.extend(("%d 0 obj\n" % i).encode())
            if isinstance(obj, tuple):
                out.extend(obj[0].encode("latin-1"))
                out.extend(obj[1])
                out.extend(b"\nendstream\nendobj\n")
            else:
                out.extend(obj.encode("latin-1"))
                out.extend(b"\nendobj\n")
        xref = len(out)
        out.extend(("xref\n0 %d\n" % (len(objs) + 1)).encode())
        out.extend(b"0000000000 65535 f \n")
        for off in offsets[1:]:
            out.extend(("%010d 00000 n \n" % off).encode())
        out.extend(("trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (
            len(objs) + 1, xref)).encode())
        with open(path, "wb") as f:
            f.write(out)
