"""Minimal, zero-dependency XLSX writer with formulas, styles and multiple sheets.

Produces valid OOXML (SpreadsheetML 2007) readable by Excel, Google Sheets,
LibreOffice and Numbers. Calculation is forced on load so formulas evaluate.
"""

import zipfile
from xml.sax.saxutils import escape

NUM_FMT = {
    "currency": '"$"#,##0.00;[Red]("-$"#,##0.00)',
    "percent": "0.0%",
    "number": "#,##0.00",
    "date": "yyyy-mm-dd",
    "int": "#,##0",
}


def col_letter(n):
    s = ""
    while n > 0:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


class Sheet:
    def __init__(self, name, widths=None, freeze=True):
        self.name = name[:31]
        self.cells = {}
        self.widths = widths or {}
        self.freeze = freeze

    def set(self, row, col, value, style=None):
        """row/col are 1-based. value may be str, int, float or '=formula'."""
        self.cells[(row, col)] = (value, style or 0)

    def row(self, r, values, start_col=1, style=None):
        for i, v in enumerate(values):
            if v is not None:
                self.set(r, start_col + i, v, style)

    def to_xml(self):
        out = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>']
        out.append('<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">')
        if self.freeze:
            out.append('<sheetViews><sheetView workbookViewId="0">'
                       '<pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/>'
                       '</sheetView></sheetViews>')
        out.append('<sheetFormatPr defaultRowHeight="18"/>')
        if self.widths:
            out.append("<cols>")
            for c, w in sorted(self.widths.items()):
                out.append('<col min="%d" max="%d" width="%.1f" customWidth="1"/>' % (c, c, w))
            out.append("</cols>")
        out.append("<sheetData>")
        rows = {}
        for (r, c), (v, s) in self.cells.items():
            rows.setdefault(r, []).append((c, v, s))
        for r in sorted(rows):
            out.append('<row r="%d">' % r)
            for c, v, s in sorted(rows[r]):
                ref = "%s%d" % (col_letter(c), r)
                st = ' s="%d"' % s if s else ""
                if isinstance(v, str) and v.startswith("="):
                    out.append('<c r="%s"%s><f>%s</f></c>' % (ref, st, escape(v[1:])))
                elif isinstance(v, (int, float)) and not isinstance(v, bool):
                    out.append('<c r="%s"%s><v>%s</v></c>' % (ref, st, v))
                else:
                    out.append('<c r="%s"%s t="inlineStr"><is><t xml:space="preserve">%s</t></is></c>'
                               % (ref, st, escape(str(v))))
            out.append("</row>")
        out.append("</sheetData></worksheet>")
        return "".join(out)


class MiniXLSX:
    def __init__(self):
        self.sheets = []

    def add(self, name, widths=None, freeze=True):
        sh = Sheet(name, widths, freeze)
        self.sheets.append(sh)
        return sh

    def _styles(self):
        # fonts: 0 default, 1 bold, 2 bold white, 3 italic muted
        fonts = (
            '<fonts count="4">'
            '<font><sz val="10"/><name val="Calibri"/></font>'
            '<font><b/><sz val="10"/><name val="Calibri"/></font>'
            '<font><b/><sz val="10"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font>'
            '<font><i/><sz val="9"/><color rgb="FF64748B"/><name val="Calibri"/></font>'
            '</fonts>'
        )
        # fills: 0 none, 1 gray125, 2 header dark green, 3 light cream, 4 soft gold
        fills = (
            '<fills count="5">'
            '<fill><patternFill patternType="none"/></fill>'
            '<fill><patternFill patternType="gray125"/></fill>'
            '<fill><patternFill patternType="solid"><fgColor rgb="FF12362B"/><bgColor indexed="64"/></patternFill></fill>'
            '<fill><patternFill patternType="solid"><fgColor rgb="FFF6F3EA"/><bgColor indexed="64"/></patternFill></fill>'
            '<fill><patternFill patternType="solid"><fgColor rgb="FFE8E0C8"/><bgColor indexed="64"/></patternFill></fill>'
            '</fills>'
        )
        borders = ('<borders count="2"><border><left/><right/><top/><bottom/><diagonal/></border>'
                   '<border><left style="thin"><color rgb="FFD6CEBB"/></left>'
                   '<right style="thin"><color rgb="FFD6CEBB"/></right>'
                   '<top style="thin"><color rgb="FFD6CEBB"/></top>'
                   '<bottom style="thin"><color rgb="FFD6CEBB"/></bottom><diagonal/></border></borders>')
        # cellXfs:
        # 0 normal, 1 bold, 2 header, 3 currency, 4 percent, 5 number, 6 date, 7 int,
        # 8 header+currency? (right aligned header), 9 italic note, 10 currency bold,
        # 11 shaded row, 12 shaded currency, 13 int bold
        ids = {k: 160 + i for i, k in enumerate(NUM_FMT)}
        xf = (
            '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
            '<cellXfs count="14">'
            '<xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>'
            '<xf numFmtId="0" fontId="1" fillId="0" borderId="0" xfId="0" applyFont="1"/>'
            '<xf numFmtId="0" fontId="2" fillId="2" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="left" vertical="center"/></xf>'
            '<xf numFmtId="%d" fontId="0" fillId="0" borderId="1" xfId="0" applyNumberFormat="1" applyBorder="1"/>' % ids["currency"]
            + '<xf numFmtId="%d" fontId="0" fillId="0" borderId="1" xfId="0" applyNumberFormat="1" applyBorder="1"/>' % ids["percent"]
            + '<xf numFmtId="%d" fontId="0" fillId="0" borderId="1" xfId="0" applyNumberFormat="1" applyBorder="1"/>' % ids["number"]
            + '<xf numFmtId="%d" fontId="0" fillId="0" borderId="1" xfId="0" applyNumberFormat="1" applyBorder="1"/>' % ids["date"]
            + '<xf numFmtId="%d" fontId="0" fillId="0" borderId="1" xfId="0" applyNumberFormat="1" applyBorder="1"/>' % ids["int"]
            + '<xf numFmtId="0" fontId="2" fillId="2" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="right"/></xf>'
            '<xf numFmtId="0" fontId="3" fillId="0" borderId="0" xfId="0" applyFont="1"/>'
            + '<xf numFmtId="%d" fontId="1" fillId="4" borderId="1" xfId="0" applyNumberFormat="1" applyFont="1" applyFill="1" applyBorder="1"/>' % ids["currency"]
            + '<xf numFmtId="0" fontId="0" fillId="3" borderId="1" xfId="0" applyFill="1" applyBorder="1"/>'
            + '<xf numFmtId="%d" fontId="0" fillId="3" borderId="1" xfId="0" applyNumberFormat="1" applyFill="1" applyBorder="1"/>' % ids["currency"]
            + '<xf numFmtId="%d" fontId="1" fillId="0" borderId="1" xfId="0" applyNumberFormat="1" applyFont="1" applyBorder="1"/>' % ids["int"]
            + '</cellXfs>'
        )
        numfmts = ''.join('<numFmt numFmtId="%d" formatCode="%s"/>' % (160 + i, fmt.replace('"', '&quot;'))
                          for i, fmt in enumerate(NUM_FMT.values()))
        return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
                '<numFmts count="%d">%s</numFmts>%s%s%s%s</styleSheet>'
                % (len(NUM_FMT), numfmts, fonts, fills, borders, xf))

    def save(self, path):
        ns = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
        rel = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("[Content_Types].xml",
                       '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                       '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                       '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                       '<Default Extension="xml" ContentType="application/xml"/>'
                       '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
                       '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
                       + ''.join('<Override PartName="/xl/worksheets/sheet%d.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
                                 % (i + 1) for i in range(len(self.sheets)))
                       + '</Types>')
            z.writestr("_rels/.rels",
                       '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                       '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                       '<Relationship Id="rId1" Type="%s/officeDocument" Target="xl/workbook.xml"/>'
                       '</Relationships>' % rel)
            z.writestr("xl/workbook.xml",
                       '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                       '<workbook xmlns="%s" xmlns:r="%s"><sheets>'
                       % (ns, rel)
                       + ''.join('<sheet name="%s" sheetId="%d" r:id="rId%d"/>'
                                 % (escape(sh.name), i + 1, i + 1)
                                 for i, sh in enumerate(self.sheets))
                       + '</sheets><calcPr calcId="191029" fullCalcOnLoad="1"/></workbook>')
            z.writestr("xl/_rels/workbook.xml.rels",
                       '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                       '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                       + ''.join('<Relationship Id="rId%d" Type="%s/worksheet" Target="worksheets/sheet%d.xml"/>'
                                 % (i + 1, rel, i + 1) for i in range(len(self.sheets)))
                       + '<Relationship Id="rId%d" Type="%s/styles" Target="styles.xml"/>'
                       % (len(self.sheets) + 1, rel)
                       + '</Relationships>')
            z.writestr("xl/styles.xml", self._styles())
            for i, sh in enumerate(self.sheets):
                z.writestr("xl/worksheets/sheet%d.xml" % (i + 1), sh.to_xml())
