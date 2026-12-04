#!/usr/bin/env python3
"""Build the SGM member guide DOCX used on /sgm-guide.html.

    python3 scripts/build-sgm-guide.py
    cd site && libreoffice --headless --convert-to pdf sgm-guide-15-december-2026.docx

The charts must already exist as site/assets/sgm-monthly-levy.png and
site/assets/sgm-reserve-scenarios.png. Rebuild them from the HTML mockups in
/tmp/opencode/sgm-charts if the figures change.
"""
import pathlib

from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "site" / "assets"
OUT = ROOT / "site" / "sgm-guide-15-december-2026.docx"

NAVY = RGBColor(0x1E, 0x2D, 0x4A)
ORANGE = RGBColor(0xC7, 0x5C, 0x2E)
GREY = RGBColor(0x6F, 0x78, 0x87)
INK = RGBColor(0x27, 0x33, 0x4A)
NAVY_HEX = "1E2D4A"
ORANGE_HEX = "C75C2E"
CREAM_HEX = "F5F0E8"
ALT_HEX = "EDE7DC"
SERIF = "Caladea"
SANS = "Carlito"

PAGE_W = 29.7


# ---------------------------------------------------------------- primitives
def shade(cell, hex_fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    tc_pr.append(shd)


def cell_margins(table, top=70, bottom=70, left=90, right=90):
    tbl_pr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for tag, val in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        el = OxmlElement(f"w:{tag}")
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tbl_pr.append(mar)


def table_borders(table, color="D8D0C4", size=6):
    tbl_pr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), str(size))
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)
        borders.append(el)
    tbl_pr.append(borders)


def no_split(row):
    tr_pr = row._tr.get_or_add_trPr()
    cant = OxmlElement("w:cantSplit")
    tr_pr.append(cant)


def fixed_widths(table, widths_cm):
    tbl = table._tbl
    tbl_pr = tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tbl_pr.append(layout)
    tbl_w = OxmlElement("w:tblW")
    tbl_w.set(qn("w:w"), str(int(sum(widths_cm) / 2.54 * 1440)))
    tbl_w.set(qn("w:type"), "dxa")
    tbl_pr.append(tbl_w)
    grid = tbl.find(qn("w:tblGrid"))
    if grid is not None:
        for gc, w in zip(grid.findall(qn("w:gridCol")), widths_cm):
            gc.set(qn("w:w"), str(int(w / 2.54 * 1440)))
    for row in table.rows:
        for cell, w in zip(row.cells, widths_cm):
            cell.width = Cm(w)


def para_border(paragraph, edge="bottom", color=ORANGE_HEX, size=12, space=6):
    p_pr = paragraph._p.get_or_add_pPr()
    borders = p_pr.find(qn("w:pBdr"))
    if borders is None:
        borders = OxmlElement("w:pBdr")
        p_pr.append(borders)
    el = OxmlElement(f"w:{edge}")
    el.set(qn("w:val"), "single")
    el.set(qn("w:sz"), str(size))
    el.set(qn("w:space"), str(space))
    el.set(qn("w:color"), color)
    borders.append(el)


def para_shading(paragraph, hex_fill):
    p_pr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    p_pr.append(shd)


def field(paragraph, instr):
    run = paragraph.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr_el = OxmlElement("w:instrText")
    instr_el.set(qn("xml:space"), "preserve")
    instr_el.text = instr
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    txt = OxmlElement("w:t")
    txt.text = "1"
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_begin)
    run._r.append(instr_el)
    run._r.append(fld_sep)
    run._r.append(txt)
    run._r.append(fld_end)


def style_run(run, *, font=SANS, size=10.5, bold=False, italic=False, color=INK, caps=False, spacing=None):
    run.font.name = font
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color
    run.font.all_caps = caps
    if spacing is not None:
        r_pr = run._r.get_or_add_rPr()
        sp = OxmlElement("w:spacing")
        sp.set(qn("w:val"), str(spacing))
        r_pr.append(sp)


def body(doc, text="", *, space_after=5, size=10.5, italic=False, color=INK, align=None, space_before=0):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.line_spacing = 1.24
    if align is not None:
        p.alignment = align
    if text:
        style_run(p.add_run(text), size=size, italic=italic, color=color)
    return p


def rich(doc, chunks, *, space_after=5, size=10.5, space_before=0, color=INK):
    """chunks: list of (text, bold) or (text, bold, color)."""
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.line_spacing = 1.24
    for chunk in chunks:
        text, bold = chunk[0], chunk[1]
        col = chunk[2] if len(chunk) > 2 else color
        style_run(p.add_run(text), size=size, bold=bold, color=col)
    return p


def bullet(doc, chunks, *, size=10.5, indent=0.55):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.left_indent = Cm(indent)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.25
    if isinstance(chunks, str):
        chunks = [(chunks, False)]
    for chunk in chunks:
        text, bold = chunk[0], chunk[1]
        col = chunk[2] if len(chunk) > 2 else INK
        style_run(p.add_run(text), size=size, bold=bold, color=col)
    return p


def h1(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    style_run(p.add_run(text), font=SERIF, size=16.5, bold=True, color=NAVY)
    para_border(p, "bottom", ORANGE_HEX, 8, 4)
    return p


def h2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    style_run(p.add_run(text), font=SANS, size=11, bold=True, color=ORANGE)
    return p


def caption(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(12)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    style_run(p.add_run(text), size=8.5, italic=True, color=GREY)
    return p


def chart(doc, path, width_cm, alt_text, cap):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.keep_with_next = True
    run = p.add_run()
    run.add_picture(str(path), width=Cm(width_cm))
    doc_pr = run._r.xpath(".//wp:docPr")[0]
    doc_pr.set("descr", alt_text)
    caption(doc, cap)


def data_table(doc, headers, rows, widths_cm, *, font=7.5, header_font=None, first_col_bold=True, alt=True):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    table.style = "Table Grid"
    table_borders(table)
    cell_margins(table)

    hdr = table.rows[0]
    no_split(hdr)
    for i, text in enumerate(headers):
        cell = hdr.cells[i]
        cell.width = Cm(widths_cm[i])
        shade(cell, NAVY_HEX)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.line_spacing = 1.08
        style_run(p.add_run(text), size=header_font or font, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))

    for r_idx, row in enumerate(rows):
        cells = table.add_row()
        no_split(cells)
        for i, text in enumerate(row):
            cell = cells.cells[i]
            cell.width = Cm(widths_cm[i])
            if alt and r_idx % 2 == 1:
                shade(cell, CREAM_HEX)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.line_spacing = 1.12
            style_run(
                p.add_run(text),
                size=font,
                bold=(first_col_bold and i == 0),
                color=NAVY if i == 0 else INK,
            )
    fixed_widths(table, widths_cm)
    return table


def callout(doc, title, chunks, fill=CREAM_HEX, bar=ORANGE_HEX):
    table = doc.add_table(rows=1, cols=1)
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_borders(table, "E2D9CB", 4)
    cell_margins(table, 130, 130, 170, 170)
    no_split(table.rows[0])
    fixed_widths(table, [16.6])
    cell = table.rows[0].cells[0]
    shade(cell, fill)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    style_run(p.add_run(title), size=9, bold=True, color=RGBColor(0xC7, 0x5C, 0x2E), caps=True, spacing=20)
    p2 = cell.add_paragraph()
    p2.paragraph_format.space_after = Pt(0)
    p2.paragraph_format.line_spacing = 1.25
    if isinstance(chunks, str):
        chunks = [(chunks, False)]
    para = p2
    for chunk in chunks:
        text, bold = chunk[0], chunk[1]
        col = chunk[2] if len(chunk) > 2 else INK
        if text.startswith("\n"):
            para = cell.add_paragraph()
            para.paragraph_format.space_before = Pt(6)
            para.paragraph_format.space_after = Pt(0)
            para.paragraph_format.line_spacing = 1.25
            text = text.lstrip("\n")
        style_run(para.add_run(text), size=9.5, bold=bold, color=col)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)


# ---------------------------------------------------------------- document
doc = Document()

styles = doc.styles
normal = styles["Normal"]
normal.font.name = SANS
normal.font.size = Pt(10.5)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), SANS)
normal.paragraph_format.space_after = Pt(6)

sec = doc.sections[0]
sec.page_width = Cm(21.0)
sec.page_height = Cm(29.7)
sec.left_margin = Cm(2.2)
sec.right_margin = Cm(2.2)
sec.top_margin = Cm(2.0)
sec.bottom_margin = Cm(2.0)

# footer
footer_p = sec.footer.paragraphs[0]
footer_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
style_run(footer_p.add_run("Soralia Village SGM · 15 December 2026 · page "), size=8, color=GREY)
field(footer_p, " PAGE ")
style_run(footer_p.add_run(" of "), size=8, color=GREY)
field(footer_p, " NUMPAGES ")

# ---- cover
p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(46)
p.paragraph_format.space_after = Pt(10)
style_run(p.add_run("SORALIA VILLAGE COMMUNITY ACTION"), size=8.5, bold=True, color=ORANGE, spacing=60)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(0)
p.paragraph_format.line_spacing = 1.0
style_run(p.add_run("Special General Meeting"), font=SERIF, size=19, color=GREY)

p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(0)
p.paragraph_format.line_spacing = 1.02
style_run(p.add_run("15 December 2026"), font=SERIF, size=40, bold=True, color=NAVY)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(10)
p.paragraph_format.space_after = Pt(4)
p.paragraph_format.line_spacing = 1.12
style_run(p.add_run("Water metering options and the Special Levy:"), font=SERIF, size=17, italic=True, color=NAVY)
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(6)
p.paragraph_format.line_spacing = 1.12
style_run(p.add_run("a member’s guide to Item 9.2"), font=SERIF, size=17, italic=True, color=NAVY)

rule = doc.add_paragraph()
rule.paragraph_format.space_before = Pt(6)
rule.paragraph_format.space_after = Pt(14)
para_border(rule, "bottom", ORANGE_HEX, 18, 1)

body(
    doc,
    "Three Special Levy schedules are tabled for decision. This guide sets out what each one costs, "
    "how the vendors differ, what the numbers do to the estate’s finances, and how the vote is taken.",
    size=11,
    color=NAVY,
    space_after=16,
)

meeting = [
    ("Meeting", "Special General Meeting of the Soralia Village Home Owners Association"),
    ("Date and time", "Tuesday 15 December 2026 at 17:00"),
    ("Venue", "Soralia Village Home Owners Association"),
    ("Quorum", "18 registered members, present in person or by proxy"),
    ("If no quorum", "Adjourned to Tuesday 22 December 2026 at 17:00, same venue, without further notice"),
    ("Notice", "Notice dated 1 December 2026"),
    ("Special Business", "Item 9.1 water-meter proposals (presented by Gary Robson); Item 9.2 approval of a "
                         "water meter proposal and related Special Levy"),
]
t = doc.add_table(rows=0, cols=2)
t.autofit = False
t.alignment = WD_TABLE_ALIGNMENT.LEFT
table_borders(t, "E2D9CB", 4)
cell_margins(t, 90, 90, 120, 120)
for label, value in meeting:
    row = t.add_row()
    no_split(row)
    c0, c1 = row.cells
    c0.width = Cm(3.9)
    c1.width = Cm(12.7)
    shade(c0, CREAM_HEX)
    p0 = c0.paragraphs[0]
    p0.paragraph_format.space_after = Pt(0)
    style_run(p0.add_run(label), size=8.5, bold=True, color=NAVY, caps=True, spacing=10)
    p1 = c1.paragraphs[0]
    p1.paragraph_format.space_after = Pt(0)
    p1.paragraph_format.line_spacing = 1.2
    style_run(p1.add_run(value), size=9, color=INK)
fixed_widths(t, [3.9, 12.7])

body(doc, "", space_after=10)
callout(
    doc,
    "Our recommendation",
    [
        ("Our current system uses City bulk water supply and manual sub-metering. The three schedules on the "
         "agenda are digital sub-metering options; an alternative sub-metering vendor proposal and a bulk-water "
         "proposal are in the information pack but not on the agenda. With no time left and no answers to our "
         "questions before the meeting, we recommend that Item 9.2 be changed: mandate the new committee to "
         "conduct due diligence on both water sub-metering and bulk supply, and to report back within three "
         "months. Dividing or deferring the item are alternatives if the meeting will not change it.", False),
    ],
)
body(
    doc,
    "Prepared by Soralia Village Community Action from the SGM notice of 1 December 2026, the vendor "
    "proposals in the meeting pack, and the association’s audited financial statements. It is a guide for "
    "members, not legal advice, and it does not tell you how to vote.",
    size=8.5,
    italic=True,
    color=GREY,
    space_after=0,
)

doc.add_page_break()

# ---- 1. context
h1(doc, "1. Why the meeting is being asked to decide")
body(
    doc,
    "Soralia Village buys water and sewerage from the City of Cape Town in bulk and recovers the cost through "
    "levies. Because households are not sub-metered on a prepaid or direct-recovery basis, the estate carries "
    "two problems at once.",
)
rich(doc, [("Cross-subsidisation and arrears. ", True), (
    "Prompt-paying members subsidise non-paying owners and unallocated system losses, which the guide’s "
    "modelling puts at roughly 55% of billed water consumption.", False)])
rich(doc, [("By-law compliance. ", True), (
    "The City’s water by-law requires multi-unit developments to keep individual consumption metering and "
    "records for each unit.", False)])
body(
    doc,
    "Municipal utility charges are the largest single block in the estate’s operating budget: R2.22 million "
    "projected for 2026, of which R1.155 million is water and R924,336 is domestic effluent. That is why the "
    "choice of metering model matters beyond the monthly levy: it decides who carries the loss, and whether "
    "the estate can recover water costs at all.",
)
body(
    doc,
    "Sub-metering makes each household pay for what it uses, removes the cross-subsidy, reduces the estate’s "
    "exposure to municipal cut-off, and surfaces leaks quickly. A bulk-supply alternative, by contrast, attacks "
    "the underlying cost per kilolitre. The options before the meeting are not all the same kind of thing.",
)

# ---- 2. options
h1(doc, "2. The three Special Levy schedules, and the two vendor alternatives")
body(
    doc,
    "Item 9.2 lists three schedules for approval. The meeting pack also contains two vendor proposals that "
    "are alternatives rather than tabled schedules: RDT Plumbing & Drainage and Decentral Energy. They are "
    "described here so members can see the whole field, but only the three schedules under Item 9.2 are "
    "before the meeting for approval.",
)
rich(doc, [("What a “schedule” is. ", True), (
    "Each of the three is what the notice calls a Special Levy Schedule: a named vendor, its hardware, and the "
    "monthly Special Levy and contract term that go with it. Approving one is not a vote on sub-metering in "
    "principle. It does three things at once — it selects that vendor and that equipment, it fixes the levy "
    "and the term, and it gives the committee the mandate to place the order and impose the levy. The agenda "
    "offers no separate vote on the principle, and no option under which the vendor or the price stays open.",
    False)])
rich(doc, [("The current system, and what the pack does not put to a vote. ", True), (
    "Our current system uses City bulk water supply and manual sub-metering. The three schedules on the "
    "agenda are digital sub-metering options. An alternative sub-metering vendor proposal and a bulk-water "
    "proposal are in the information pack, but neither is on the agenda. Given the lack of time and the fact "
    "that our questions have not been answered before the meeting, we recommend that the item be changed: "
    "mandate the new committee to conduct due diligence on both water sub-metering and bulk supply, and to "
    "report back within three months.", False)])

h2(doc, "Option 1 — WaterWatch keypad / CIU purchase")
rich(doc, [("Cost. ", True), (
    "R345.00 per unit per month, plus a 3% managing agent administration fee of R10.35, giving ", False),
    ("R355.35 per household per month", True), (" — about R64,673.70 a month across the estate.", False)])
rich(doc, [("Scope. ", True), (
    "Hexing customer interface units and wireless keypads at a 50% bulk discount (R345.00 excluding VAT "
    "against a R690.00 standard price), activation at R30.00, and bulk transport at R400.00 per unit.", False)])
rich(doc, [("How it works. ", True), (
    "SigFox wireless transmission for remote daily reading and web-portal tracking. The estate buys and "
    "activates the keypads up front; standard Hexing meters track consumption for prepaid vending.", False)])

h2(doc, "Option 2 — WaterWatch full hardware rental and maintenance")
rich(doc, [("Cost. ", True), (
    "R891.25 per unit per month, plus a 3% administration fee of R26.74, giving ", False),
    ("R917.99 per household per month", True), (" — about R167,073.73 a month across the estate.", False)])
rich(doc, [("Scope. ", True), (
    "A zero-capex rental model covering 182 Hexing ultrasonic prepaid meters, Smartwater transmitter modules, "
    "transport, activation and ongoing portal management.", False)])
rich(doc, [("How it works. ", True), (
    "Ultrasonic metering avoids “air measuring” when supply is restored after a municipal cut-off or water "
    "shedding. Maintenance, replacement and technical risk sit with WaterWatch for the contract term, at the "
    "highest recurring levy of the three schedules.", False)])

h2(doc, "Option 3 — Power Measurement & Distribution (PMD)")
body(doc, "PMD tables two tracks under one schedule:", space_after=3)
rich(doc, [("Track A, rent-to-own. ", True), (
    "R69.00 per meter per month including VAT, over a five-year contract, with no upfront capital cost.", False)])
rich(doc, [("Track B, outright purchase. ", True), (
    "R2,047.00 per meter including VAT for the Hexing Z-Link prepaid meter and keypad, plus R2,587.50 "
    "installation, giving ", False), ("R4,634.50 per unit up front", True), (".", False)])
rich(doc, [("Vending. ", True), (
    "No fixed monthly administration or software fee to the HOA. PMD deducts a 10% service fee including VAT "
    "from prepaid water token sales at the point of sale, and remits the net within the first seven working "
    "days of the following month.", False)])
rich(doc, [("Installation. ", True), (
    "Wall-mounted meter after the main stop valve.", False)])

h2(doc, "Vendor alternative — RDT Plumbing & Drainage")
rich(doc, [("What it is. ", True), (
    "An in-line smart water meter with an integrated automatic cut-off valve, installed near the corner or "
    "side gate of each property, in line with the municipal pavement meter, which is left untouched.", False)])
rich(doc, [("Programmable limits. ", True), (
    "The HOA can set a monthly free allocation, for example 5,000 litres (5 kl) per house. When the "
    "allocation is used, the valve restricts supply until credit is bought.", False)])
rich(doc, [("Cost. ", True), (
    "Not yet priced. RDT requires a formal site survey of each unit to confirm plumbing before quoting capital "
    "and installation. A 12-month plumbing and installation warranty applies alongside the manufacturer’s "
    "meter warranty.", False)])

h2(doc, "Vendor alternative — Decentral Energy Water Services")
rich(doc, [("What it is. ", True), (
    "An infrastructure-level bulk supply: on-site boreholes, 60,000 litres of storage and a treatment and "
    "filtration plant supplying non-municipal water to homes.", False)])
rich(doc, [("Terms. ", True), (
    "Zero upfront capital under a 10-year water-as-a-service agreement. Decentral designs, builds, owns, "
    "operates, insures and maintains the facility.", False)])
rich(doc, [("Tariff. ", True), (
    "A guaranteed 15% discount to the prevailing City of Cape Town water tariff, cutting the HOA’s bulk "
    "utility bill. It does not by itself fix household-level recovery, which is why it can be paired with "
    "sub-metering.", False)])

chart(
    doc,
    ASSETS / "sgm-monthly-levy.png",
    16.2,
    "Bar chart of the monthly special levy per household for each option: WaterWatch Option 2 R917.99, "
    "WaterWatch Option 1 R355.35, PMD rent-to-own R69.00, PMD outright purchase R0, Decentral Energy R0 "
    "special levy, and RDT Plumbing to be confirmed after a site survey.",
    "Figure 1 — Recurring monthly charge per household, as tabled. Upfront costs and vending fees are separate; "
    "a low monthly levy can still carry a high upfront cost or a long contract.",
)

h2(doc, "The same figures over a year")
body(
    doc,
    "A monthly figure hides the size of the commitment. This is what each schedule costs one household if the "
    "levy runs for a full year, before vending fees, water consumption and any escalation.",
    size=9.5,
    space_after=6,
)
data_table(
    doc,
    ["Option", "Monthly per household", "Over 12 months", "What else it carries"],
    [
        ["WaterWatch Option 1", "R355.35", "R4,264.20", "Keypad purchase and fees up front; prepaid water bought separately"],
        ["WaterWatch Option 2", "R917.99", "R11,015.88", "Highest levy, but maintenance and replacement included"],
        ["PMD rent-to-own", "R69.00", "R828.00", "Five-year term, about R4,140 in total; 10% vending fee on tokens"],
        ["PMD outright purchase", "R0.00", "R0.00", "R4,634.50 per unit up front, then 10% vending fee on tokens"],
        ["RDT Plumbing", "TBD", "TBD", "Site survey first; programmable free allocation available"],
        ["Decentral Energy", "R0.00 Special Levy", "R0.00", "Bulk supply at a 15% discount to the City tariff; not an Item 9.2 schedule"],
    ],
    [3.9, 3.2, 2.6, 6.9],
    font=8.0,
    header_font=7.8,
)
body(
    doc,
    "Arithmetic on the tabled figures; no escalation, consumption or vending cost is included.",
    size=8,
    italic=True,
    color=GREY,
    space_before=4,
)

# ---- 3. matrix (landscape)
land = doc.add_section(WD_SECTION.NEW_PAGE)
land.orientation = WD_ORIENT.LANDSCAPE
land.page_width = Cm(PAGE_W)
land.page_height = Cm(21.0)
land.left_margin = Cm(2.0)
land.right_margin = Cm(2.0)
land.top_margin = Cm(1.8)
land.bottom_margin = Cm(1.8)

h1(doc, "3. Side-by-side comparison matrix")
body(
    doc,
    "Read across a row to compare the same feature. The matrix reproduces the figures in the meeting pack. "
    "“TBD” means the vendor has not quoted without a site survey.",
    size=9.5,
    space_after=8,
)

matrix_headers = [
    "Metric",
    "Option 1\nWaterWatch\n(CIU purchase)",
    "Option 2\nWaterWatch\n(rental levy)",
    "Option 3\nPMD\n(rent-to-own)",
    "Option 3\nPMD\n(outright buy)",
    "RDT Plumbing\n& Drainage",
    "Decentral Energy\n(bulk supply)",
]
matrix_rows = [
    ["Upfront capex per unit", "R345.00 keypad fee plus fees", "R0 (included in rental)", "R0", "R4,634.50 (meter and installation)", "TBD after site survey", "R0 (zero capex)"],
    ["Monthly Special Levy per unit", "R355.35 per month", "R917.99 per month", "R69.00 per month (5-year term)", "R0 per month", "TBD after site survey", "R0 (no Special Levy)"],
    ["Transaction / service fee", "Flat monthly invoice to the HOA", "Included in rental", "10% at point of sale", "10% at point of sale", "Prepaid top-up platform", "15% discount to City tariff"],
    ["Hardware technology", "Hexing prepaid and wireless keypad", "Hexing ultrasonic and SigFox Smartwater module", "Hexing Z-Link prepaid and keypad", "Hexing Z-Link prepaid and keypad", "In-line smart meter with auto shut-off valve", "Borehole, treatment and 60,000 L tanks"],
    ["Maintenance and warranty", "12-month hardware warranty", "Full ongoing maintenance and replacement", "5-year contract warranty", "3-year manufacturer warranty", "12-month plumbing warranty", "100% owner operated and insured (10 years)"],
    ["Key advantage", "Lower levy than the full rental option", "Zero maintenance liability for the HOA", "Lowest monthly cash outlay (R69)", "No monthly Special Levy", "Pre-set free limit (e.g. 5 kl) before top-up", "Cuts bulk water bills by 15% with zero capex"],
]
data_table(
    doc,
    matrix_headers,
    matrix_rows,
    [4.0, 3.6, 3.8, 3.7, 3.7, 3.6, 3.9],
    font=7.6,
    header_font=7.6,
)
body(
    doc,
    "Sources: WaterWatch Special Levy Schedules Options 1 and 2, Power Measurement Special Levy Schedule "
    "Option 3, and the RDT and Decentral Energy proposals in the meeting pack. Monthly levies are per "
    "household. Where the source states VAT-inclusive, the figure is as stated.",
    size=8,
    italic=True,
    color=GREY,
    space_before=6,
)

# ---- 4. financial modelling
port = doc.add_section(WD_SECTION.NEW_PAGE)
port.orientation = WD_ORIENT.PORTRAIT
port.page_width = Cm(21.0)
port.page_height = Cm(29.7)
port.left_margin = Cm(2.2)
port.right_margin = Cm(2.2)
port.top_margin = Cm(2.0)
port.bottom_margin = Cm(2.0)

h1(doc, "4. What each course of action does to the estate’s finances")
body(
    doc,
    "The levy decision cannot be read on its own. It lands on an estate that has been running down reserves.",
)
rich(doc, [("2024. ", True), (
    "A net operating surplus of R263,077 and accumulated reserves of R541,591.", False)])
rich(doc, [("2025. ", True), (
    "Utility charges reached R1.999 million and produced a net deficit of R285,636 — a 52.7% erosion of "
    "reserves, down to R255,955.", False)])
rich(doc, [("2026 Option A ", True), (
    "— the AGM-approved R150 a month levy increase. Expenses of R4.071 million still exceed revenue, "
    "producing a further R341,276 operating deficit. That exhausts the reserves and leaves the HOA at "
    "negative R85,326 by the end of 2026.", False)])
rich(doc, [("2026 Option B ", True), (
    "— breakeven. Requires an 18.2% administration levy increase to cover expenses while holding reserves "
    "at R255,951.", False)])

h2(doc, "Decentral Energy’s 15% bulk discount on its own")
body(
    doc,
    "Water and effluent are R1.87 million, or 93.5%, of utility expenditure. A 15% bulk tariff reduction saves "
    "about R280,688 a year and cuts the projected 2026 deficit by roughly 82%, from negative R341,276 to "
    "negative R60,588. Reserves end 2026 at about R195,267, with no 18.2% levy increase.",
)
h2(doc, "Decentral plus 100% sub-meter recovery")
body(
    doc,
    "Adding individual sub-metering to the bulk discount removes the unallocated losses, because water costs "
    "pass directly to household tokens. On the guide’s modelling this turns the deficit into an operating "
    "surplus of about R439,000 and restores reserves to about R694,955 by the end of 2026.",
)

chart(
    doc,
    ASSETS / "sgm-reserve-scenarios.png",
    16.2,
    "Bar chart of end-2026 accumulated funds: 2024 actual R541,591; 2025 actual R255,955; 2026 Option A "
    "minus R85,326; 2026 Option B R255,951; Decentral only R195,267; Decentral plus sub-metering R694,955.",
    "Figure 2 — End-2026 accumulated funds under each scenario. Illustrative, not an audited forecast.",
)

data_table(
    doc,
    [
        "Financial scenario",
        "Budgeted 2026 levy income",
        "Annual utility cost impact",
        "Net operating result",
        "End-2026 reserves",
        "Financial health",
    ],
    [
        ["2024 actual (baseline)", "R2,763,400", "R1,325,169", "+R263,077", "R541,591", "Solvent, healthy reserves"],
        ["2025 actual (crisis year)", "R2,761,319", "R1,999,688", "−R285,636", "R255,955", "Reserves down 52.7%"],
        ["2026 Option A (+R150 levy)", "R2,761,319", "R2,159,000", "−R341,276", "−R85,326", "Insolvent reserve deficit"],
        ["2026 Option B (breakeven, +18.2%)", "R3,102,595", "R2,159,000", "R0", "R255,951", "Stabilised by high levies"],
        ["2026 Decentral (15% discount)", "R2,761,319", "R1,878,312 (saves R280.7k)", "−R60,588", "R195,267", "Deficit cut by 82%"],
        ["2026 Decentral + sub-metering", "R2,761,319", "Direct recovery plus discount", "+R439,000", "R694,955", "Solvency restored"],
    ],
    [3.4, 2.7, 3.2, 2.3, 2.3, 2.7],
    font=7.6,
    header_font=7.4,
)
body(
    doc,
    "The modelling is illustrative. It assumes the 2026 budget figures, a 15% bulk tariff reduction, and 100% "
    "recovery of water through sub-metering. Actual outcomes depend on consumption, tariffs, collection rates "
    "and contract terms. The 2025 figures are from the audited financial statements for the year ended "
    "31 December 2025.",
    size=8,
    italic=True,
    color=GREY,
    space_before=6,
)

# ---- 5. indigent support
h1(doc, "5. Indigent support and low-income households")
body(
    doc,
    "The City bills the estate through a single bulk meter. Municipal indigent relief and low-income water "
    "rebates are therefore not automatically applied to individual sub-meters. If the estate wants relief "
    "for qualifying households, the scheme has to carry it, and the vendor’s software has to process it.",
)
rich(doc, [("RDT Plumbing. ", True), (
    "The integrated cut-off valve takes programmable base limits, so the HOA can grant a free monthly "
    "allowance — for example 6 kl to 10 kl — at the meter before prepaid tokens are needed.", False)])
rich(doc, [("WaterWatch. ", True), (
    "The WaterSmart STS portal lets administrators issue monthly free basic water token codes, or credit "
    "qualifying accounts, on the first of each month.", False)])
rich(doc, [("PMD. ", True), (
    "The board can instruct PMD to load a monthly free credit allocation onto specific meter serial numbers, "
    "so qualifying units receive it before buying tokens.", False)])

h2(doc, "Questions to put to the vendors and the managing agent at the meeting")
bullet(doc, [("City bulk rebate pass-through. ", True), (
    "When a qualifying household registers for indigent water relief with the City, does the City credit the "
    "HOA’s bulk account, and how will the managing agent pass that credit to the owner’s sub-meter account?", False)])
bullet(doc, [("Free basic token fee exemption. ", True), (
    "Will the software issue monthly free basic water allocations to qualifying units without charging "
    "transaction or vending fees on that free water?", False)])
bullet(doc, [("Arrears protection. ", True), (
    "Will the system protect municipal water relief allocations for low-income households from being "
    "automatically intercepted by debt-recovery deductions?", False)])

# ---- 6. decision framework
h1(doc, "6. A framework for deciding")
body(doc, "Three trade-offs carry most of the decision.", space_after=4)
rich(doc, [("Upfront cash against a recurring levy. ", True), (
    "Option 2 carries the heaviest ongoing burden at R917.99 per household per month. Option 3 rent-to-own "
    "carries the lightest at R69.00, which matters for households under financial pressure. Option 3 outright "
    "purchase moves the cost to the front: R4,634.50 per unit, then no monthly Special Levy.", False)])
rich(doc, [("How the vendor is paid. ", True), (
    "WaterWatch bills the HOA a flat monthly fee, so the estate keeps 100% of water sales revenue. PMD takes "
    "10% of prepaid token sales instead, and sends no fixed administrative invoice. The two models put the "
    "risk in different places, and the cheaper headline levy is not always the cheaper system.", False)])
rich(doc, [("What the option actually fixes. ", True), (
    "Sub-metering — PMD, WaterWatch or RDT — fixes household billing and arrears. Bulk alternative supply "
    "from Decentral lowers the cost per kilolitre across the estate. They are complementary: the strongest "
    "financial case in this guide combines the two, and the meeting should be clear whether it is approving "
    "one priced option — one vendor, one levy, one term — or that option plus a mandate to pursue bulk "
    "supply.", False)])

callout(
    doc,
    "Before you vote",
    [
        ("Our recommendation. ", True),
        ("Because the current system is City bulk water supply and manual sub-metering, and the agenda puts "
         "only digital sub-metering to a vote, we recommend that the item be changed: mandate the new committee "
         "to conduct due diligence on both water sub-metering and bulk supply, and report back within three "
         "months. The questions and motions below are the alternatives if the meeting will not change the "
         "item.", False),
        ("\nAsk what the total cost is over the contract term, not just this month. Option 3 rent-to-own is "
         "R69.00 a month for five years — about R4,140 per meter — against R4,634.50 up front. ", False),
        ("Ask who owns the hardware at the end, who maintains it, and what happens if the vendor stops "
         "trading. ", False),
        ("Ask whether the schedule on the table is the whole decision, or whether a separate resolution is "
         "needed to pursue bulk supply.", False),
        ("\nAsk why the vendor alternatives are not part of the vote. ", True),
        ("Two proposals in the meeting pack — RDT Plumbing and Drainage, and Decentral Energy — appear only "
         "as attachments. Item 9.2 puts three sub-metering schedules to a vote and no bulk-supply option at "
         "all, even though bulk supply is the one thing that changes the estate’s cost per kilolitre. Ask "
         "whether Item 9.1 is discussion only, with no resolution and no vote. Ask for the date each proposal "
         "was received and the date the pack was issued. If the alternatives will not be put to a vote, ask "
         "that they at least be recorded in the minutes as tabled.", False),
        ("\nAsk whether the decision should be split — and remember that it can always be moved. ", True),
        ("A member may move to divide Item 9.2: decide which of the three tabled options, if any, is approved "
         "on 15 December, and send bulk supply to a special general meeting on at least fourteen days’ written "
         "notice, once the terms have been answered in writing and independently reviewed. If the meeting will "
         "not divide the item, a member may move to defer Item 9.2 as a whole to a date certain. Moving the "
         "point is not refusing the water fix. A grant of rights over the common property for ten years needs "
         "a 75% special resolution and the City’s written consent in any event, and that cannot be done "
         "properly in one evening from a one-page summary. Proxies stay valid for an adjournment under "
         "clause 14.3.", False),
        ("\nIf neither will be moved. ", True),
        ("A member who wants sub-metering but is not persuaded by any of the three prices has nothing on this "
         "ballot to vote for except against. The constructive fallback is a motion approving sub-metering in "
         "principle, and directing the committee to bring back a compliant comparison — including the "
         "bulk-supply option — to a meeting properly noticed for it.", False),
    ],
)

# ---- 7. voting
h1(doc, "7. How the vote is taken, and who may vote")
body(
    doc,
    "The meeting is the fresh general meeting ordered by the CSOS in Case 518015. The order requires it to be "
    "conducted by show of hands under clause 5.6. The points below are the ones most likely to be raised on "
    "the night.",
)
rich(doc, [("Resolutions are decided by show of hands. ", True), (
    "Clause 5.6: votes on any matter are by show of hands of those present, and the majority in favour is "
    "binding. Electronic voting is not authorised unless the Constitution has been amended under clause 12 "
    "and the amendment approved by the City under clause 16.3.", False)])
rich(doc, [("Who chairs. ", True), (
    "Clause 5.5: the meeting is chaired by the elected trustee chairperson, or by a registered homeowner "
    "elected by the members present. A managing agent’s representative does not chair.", False)])
rich(doc, [("Quorum and proxies. ", True), (
    "Eighteen registered members form a quorum, present in person or by proxy. A proxy need not be a member. "
    "Proxy forms should reach the managing agent before the meeting. If there is no quorum the meeting "
    "adjourns to 22 December 2026 at 17:00 without further notice.", False)])
rich(doc, [("Who may vote — clause 5.9, as the CSOS has now construed it. ", True), (
    "Clause 5.9 provides that a member may not vote if their levies are in arrears for 30 days or more. In "
    "Case 518015 the CSOS held that this restriction is measured against levies in arrears, not the whole "
    "account balance, and that it cannot be founded on charges under dispute before the CSOS. Non-levy "
    "charges in dispute are excluded from the calculation. If your account carries a disputed charge, ask for "
    "the levy-only position to be stated before your vote is refused.", False)])
rich(doc, [("Eligibility to stand. ", True), (
    "Clauses 6.1 and 6.2 contain the sole criteria for committee membership: registered ownership of a "
    "residential erf, or being the spouse of such an owner. Levy arrears are not a disqualification from "
    "election under those clauses.", False)])

body(doc, "", space_after=6)
callout(
    doc,
    "Not legal advice",
    [
        ("This guide is campaign material prepared to help members follow the meeting. It summarises vendor "
         "proposals and financial statements supplied by the HOA and its managing agent, and it is not "
         "independent verification of those figures. On the voting points it relies on the Constitution and "
         "the CSOS adjudication order in Case 518015. If you are unsure how the rules apply to your own "
         "account, ask the managing agent in writing, or take your own advice.", False),
    ],
    fill="F7F4EE",
)

doc.save(OUT)
print("wrote", OUT, OUT.stat().st_size)
