#!/usr/bin/env python3
"""Build the draft CBO constitution DOCX used on /cbo-constitution.html.

    python3 scripts/build-cbo-constitution.py
    cd site && libreoffice --headless --convert-to pdf cbo-constitution.docx

The text is the source of truth for the published page as well: keep the two
in step when the draft changes.
"""
import pathlib

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site" / "cbo-constitution.docx"

NAVY = RGBColor(0x1E, 0x2D, 0x4A)
ORANGE = RGBColor(0xC7, 0x5C, 0x2E)
GREY = RGBColor(0x6F, 0x78, 0x87)
INK = RGBColor(0x27, 0x33, 0x4A)
NAVY_HEX = "1E2D4A"
ORANGE_HEX = "C75C2E"
CREAM_HEX = "F5F0E8"
SERIF = "Caladea"
SANS = "Carlito"


# ---------------------------------------------------------------- primitives
def shade(cell, hex_fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    tc_pr.append(shd)


def cell_margins(table, top=130, bottom=130, left=170, right=170):
    tbl_pr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for tag, val in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        el = OxmlElement(f"w:{tag}")
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tbl_pr.append(mar)


def table_borders(table, color="E2D9CB", size=4):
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
    tr_pr.append(OxmlElement("w:cantSplit"))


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


def h1(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    style_run(p.add_run(text), font=SERIF, size=15.5, bold=True, color=NAVY)
    para_border(p, "bottom", ORANGE_HEX, 8, 4)
    return p


def h2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    style_run(p.add_run(text), size=11, bold=True, color=ORANGE)
    return p


def clause(doc, number, text):
    """A numbered clause with a hanging indent."""
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1.15)
    p.paragraph_format.first_line_indent = Cm(-1.15)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.line_spacing = 1.24
    style_run(p.add_run(f"{number}\t"), size=10, bold=True, color=NAVY)
    style_run(p.add_run(text), size=10.5, color=INK)
    tab_stops = p.paragraph_format.tab_stops
    tab_stops.add_tab_stop(Cm(1.15))
    return p


def clause_list(doc, number, lead, items):
    """A clause followed by lettered sub-items."""
    clause(doc, number, lead)
    letters = "abcdefghijklmnopqrstuvwxyz"
    for i, item in enumerate(items):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(2.0)
        p.paragraph_format.first_line_indent = Cm(-0.85)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.24
        style_run(p.add_run(f"({letters[i]})\t"), size=10, bold=True, color=NAVY)
        style_run(p.add_run(item), size=10.5, color=INK)
        p.paragraph_format.tab_stops.add_tab_stop(Cm(2.0))


def bullet(doc, text, *, size=10.5):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.left_indent = Cm(0.9)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.24
    style_run(p.add_run(text), size=size, color=INK)
    return p


def callout(doc, title, text, fill=CREAM_HEX):
    table = doc.add_table(rows=1, cols=1)
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_borders(table)
    cell_margins(table)
    no_split(table.rows[0])
    fixed_widths(table, [16.6])
    cell = table.rows[0].cells[0]
    shade(cell, fill)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    style_run(p.add_run(title), size=9, bold=True, color=ORANGE, caps=True, spacing=20)
    p2 = cell.add_paragraph()
    p2.paragraph_format.space_after = Pt(0)
    p2.paragraph_format.line_spacing = 1.25
    style_run(p2.add_run(text), size=9.5, color=INK)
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

footer_p = sec.footer.paragraphs[0]
footer_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
style_run(footer_p.add_run("Soralia Village Community Action · draft constitution · page "), size=8, color=GREY)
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
style_run(p.add_run("Constitution"), font=SERIF, size=40, bold=True, color=NAVY)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(10)
p.paragraph_format.space_after = Pt(4)
p.paragraph_format.line_spacing = 1.12
style_run(
    p.add_run("A community-based organisation for constitutional governance,\nfair debt practice and a greener precinct"),
    font=SERIF,
    size=15,
    italic=True,
    color=NAVY,
)

rule = doc.add_paragraph()
rule.paragraph_format.space_before = Pt(6)
rule.paragraph_format.space_after = Pt(14)
para_border(rule, "bottom", ORANGE_HEX, 18, 1)

body(
    doc,
    "Draft 1 for discussion and legal review. This constitution has not been adopted. It is published so "
    "that members, residents and a legal practitioner can review it before a founding meeting decides on it.",
    size=11,
    color=NAVY,
    space_after=16,
)

callout(
    doc,
    "What this document is",
    "A constitution for a community-based organisation (CBO) that brings together the three strands of the "
    "campaign: the proposed Community Charter and constitutional governance, action against unlawful debt "
    "collection and exploitation, and the greening and public art work of the Capricorn Greening & Public Art "
    "Forum. It does not replace the Soralia Village Home Owners' Association or its Constitution, and it does "
    "not bind the association or its managing agent.",
)

body(
    doc,
    "It is a draft, not legal advice. An attorney experienced in non-profit organisations, community schemes "
    "and the Nonprofit Organisations Act 71 of 1997 should review it before adoption.",
    size=8.5,
    italic=True,
    color=GREY,
    space_after=0,
)

doc.add_page_break()

# ---- preamble
h1(doc, "Preamble")
body(
    doc,
    "We, residents of Soralia Village and supporters in the Capricorn precinct, believe that a community "
    "scheme is a community before it is a balance sheet; that dignity, equality, openness and the rule of law "
    "apply to the everyday administration of our village; that no household should be pushed out of its home "
    "by a process the Constitution does not authorise; and that a safe, green and well-kept precinct is part "
    "of the common good we hold in trust for those who come after us.",
)
body(
    doc,
    "We therefore adopt this constitution for Soralia Village Community Action.",
)

# ---- 1
h1(doc, "1. Name, legal status and seat")
clause(doc, "1.1", "The name of the organisation is Soralia Village Community Action (the Organisation).")
clause(
    doc,
    "1.2",
    "The Organisation is a community-based organisation and a voluntary association of its members. Its "
    "members intend it to be a universitas with legal personality. The committee must take the steps needed to "
    "confirm and protect that status, including registration as a non-profit organisation under the Nonprofit "
    "Organisations Act 71 of 1997 and registration with the South African Revenue Service where the "
    "Organisation qualifies.",
)
clause(
    doc,
    "1.3",
    "The Organisation is independent. It is not a committee, agent or department of the Soralia Village Home "
    "Owners' Association, of any managing agent, developer, retailer, funder or political party. No person may "
    "speak or act for the Organisation unless the committee has authorised them to do so.",
)
clause(
    doc,
    "1.4",
    "Its seat is in Cape Town. It operates in Soralia Village and the Capricorn precinct, across Wards 45, 64 "
    "and 67, and may act elsewhere with the approval of the committee where the aims below require it.",
)
clause(
    doc,
    "1.5",
    "The Organisation is not for profit. Its income and property may be used only for its aims. No member may "
    "receive any part of its income or property, except reasonable reimbursement of expenses properly "
    "incurred for the Organisation.",
)

# ---- 2
h1(doc, "2. Aims and objectives")
body(
    doc,
    "The Organisation's ambit is three connected pillars. Each may be pursued on its own, but they are "
    "deliberately held together: a community that is well governed, financially fair and physically safe and "
    "green is harder to exploit.",
)
h2(doc, "2.1 Pillar one: constitutional governance and the Community Charter")
clause_list(
    doc,
    "2.1.1",
    "The Organisation promotes lawful, democratic, transparent and accountable administration in community "
    "schemes, and in Soralia Village in particular. It does so by:",
    [
        "advocating the principles of the proposed Community Charter for Home Owners' Associations as its "
        "statement of the rights and duties of members, residents, trustees and managing agents;",
        "campaigning for the Charter to be adopted through the procedures that actually bind the association, "
        "and for its principles to be reflected in the association's rules and the managing agent's mandate;",
        "supporting members who ask for information, reasons, minutes, records or a fair hearing, and helping "
        "them to use the Community Schemes Ombud Service, the Information Regulator, the Debt Collectors "
        "Council, the Property Practitioners Regulatory Authority and the courts;",
        "monitoring decisions, meetings, elections and financial reports, and publishing accurate, fair and "
        "de-identified accounts of what it finds;",
        "providing civic education on the Constitution of the Republic, the Community Schemes Ombud Service Act "
        "9 of 2011, the Sectional Titles Schemes Management Act 8 of 2011 and the association's own constitution.",
    ],
)
h2(doc, "2.2 Pillar two: fair debt and financial practice")
clause_list(
    doc,
    "2.2.1",
    "The Organisation acts against the unlawful exploitation of members and residents in debt. In particular "
    "it opposes:",
    [
        "automatic or blanket handovers of accounts to attorneys or debt collectors, which it holds to be ultra "
        "vires clauses 7.6.8 and 8.6 of the Soralia Village Constitution, because those clauses require "
        "committee decisions on individual accounts and on routine recovery action;",
        "collection charges, receipting fees and other opportunistic add-ons that are not authorised by the "
        "Constitution, the rules or the Debt Collectors Act 114 of 1998;",
        "enforcement against a household before its account has been properly assessed, its dispute answered in "
        "writing, and its circumstances considered;",
        "the suspension of a member's vote or membership on the strength of a disputed balance, contrary to the "
        "approach the CSOS adopted in Case 518015.",
    ],
)
clause(
    doc,
    "2.2.2",
    "The Organisation also works positively. It encourages members to pay levies lawfully due and on time; "
    "supports fair payment arrangements and a proper social assessment before any collection step; helps "
    "vulnerable households, pensioners, disabled persons and military veterans to find advice; and supports "
    "lawful, courteous debt collection aimed at restoring the village's finances. It does not oppose debt "
    "collection as such.",
)
clause(
    doc,
    "2.2.3",
    "The Organisation may research and publish on scheme finances, arrears, municipal charges and collection "
    "practices, and may make representations to the association, the managing agent, the City of Cape Town, "
    "the CSOS and other regulators.",
)
h2(doc, "2.3 Pillar three: greening, ecology and public art")
clause_list(
    doc,
    "2.3.1",
    "The Organisation supports and helps to convene the Capricorn Greening & Public Art Forum proposed in "
    "the open letter of October 2026, and works for:",
    [
        "the rehabilitation and maintenance of the three connected sites: Site A on Capricorn Boulevard North, "
        "Site B between iThemba Primary School and Drury Road, and Site C, wetland JES1692 between Drury Road "
        "and the M5;",
        "tree planting, shade, indigenous vegetation and the rehabilitation of the wetland corridor, including "
        "its flood buffering and biodiversity, in cooperation with the City's Biodiversity team at Zandvlei and "
        "the Muizenberg East Conservation Cluster;",
        "public art, including a community design competition and murals by local artists on the Capricorn "
        "Square walls facing Capricorn Boulevard;",
        "partnerships with the Park Island City Improvement District, Capricorn Square Centre and its tenants, "
        "Capricorn Business Park, iThemba Primary School, Living Hope, Bay City Church, the Drury Road traders "
        "and the residents of the surrounding streets;",
        "the safety of the corridor, including the safety of the people who work in it, without treating "
        "enforcement alone as a substitute for greening, care and community ownership.",
    ],
)
h2(doc, "2.4 Information, research and advocacy")
clause(
    doc,
    "2.4.1",
    "The Organisation may gather information, conduct research, publish articles, guides, letters and "
    "submissions, make requests under the Promotion of Access to Information Act 2 of 2000, and take part in "
    "public consultations.",
)
h2(doc, "2.5 Community solidarity")
clause(
    doc,
    "2.5.1",
    "Within its resources, the Organisation may offer practical solidarity to residents: referrals to advice "
    "offices and attorneys, help with documents and correspondence, and community events that build the "
    "relationships on which everything else depends.",
)
h2(doc, "2.6 No party politics")
clause(
    doc,
    "2.6.1",
    "The Organisation is not affiliated to any political party and may not endorse a candidate or a party. It "
    "may engage any party, ward councillor or public office on the issues within its aims, and must do so "
    "without aligning itself to a campaign.",
)

# ---- 3
h1(doc, "3. Powers")
clause(
    doc,
    "3.1",
    "To carry out its aims, the Organisation may do all lawful things necessary, including raising and "
    "accepting funds and donations, opening and operating bank accounts, entering into contracts, acquiring, "
    "holding, leasing or disposing of property, employing staff, appointing volunteers and professionals, "
    "publishing material, holding intellectual property, insuring its activities, affiliating with bodies with "
    "similar aims, and instituting or defending legal proceedings.",
)
clause(
    doc,
    "3.2",
    "The Organisation may not bind the Soralia Village Home Owners' Association, any other scheme, or any "
    "member's account. It may not act as an attorney or as a debt collector for reward.",
)
clause(
    doc,
    "3.3",
    "It may not borrow money or create security over its assets above R25 000, or 10% of its annual income, "
    "whichever is greater, without a special resolution of a general meeting.",
)
clause(
    doc,
    "3.4",
    "It may not incur a liability that it cannot reasonably expect to meet from its own funds.",
)

# ---- 4
h1(doc, "4. Membership")
clause(
    doc,
    "4.1",
    "Membership is open to any natural person of 18 years or older who accepts the aims of the Organisation "
    "and agrees to this constitution. A member need not own property in Soralia Village; residents, tenants, "
    "owners and active supporters in the Capricorn precinct may join.",
)
clause(
    doc,
    "4.2",
    "An application is made in writing to the committee. The committee must decide within 30 days and must "
    "give written reasons if it refuses. An applicant may appeal a refusal to the next general meeting, whose "
    "decision is final.",
)
clause(
    doc,
    "4.3",
    "The Organisation may not discriminate on the grounds listed in section 9 of the Constitution of the "
    "Republic. Membership may not be refused, suspended or withdrawn because a person's account is in arrears, "
    "because a person is in dispute with the association or a managing agent, or because a person has "
    "approached the CSOS or a court.",
)
clause(
    doc,
    "4.4",
    "A general meeting may set a subscription. The committee may waive it for a member who cannot afford it, "
    "and no one may be excluded from membership for inability to pay.",
)
clause(
    doc,
    "4.5",
    "Membership ends on written resignation, on death, or when a member is removed under clause 4.6. A member "
    "whose subscription is 12 months in arrears after two written reminders may be removed by the committee, "
    "subject to appeal to the next general meeting.",
)
clause(
    doc,
    "4.6",
    "A member may be removed for a material breach of this constitution or for conduct that seriously harms "
    "the Organisation, but only after written notice of the complaint, a reasonable opportunity to answer it, "
    "and a decision of the committee or of a general meeting. The member may appeal to the next general "
    "meeting.",
)
clause(
    doc,
    "4.7",
    "The secretary keeps a register of members, which is confidential and is processed in terms of clause 9.",
)

# ---- 5
h1(doc, "5. Rights and duties of members")
clause_list(
    doc,
    "5.1",
    "Every member has the right to:",
    [
        "receive at least 14 days' written notice of a general meeting, with the agenda and any documents "
        "needed to decide the business;",
        "attend, speak and vote at general meetings, and to stand for election to the committee;",
        "receive the annual report, the annual financial statements and the minutes of general meetings;",
        "inspect the Organisation's records, subject to the protection of personal information and legal "
        "privilege, on reasonable notice;",
        "request a special general meeting under clause 6.3;",
        "be treated fairly, and to use the dispute procedure in clause 11 without retaliation.",
    ],
)
clause_list(
    doc,
    "5.2",
    "Every member must:",
    [
        "uphold this constitution and the Organisation's lawful decisions;",
        "pay any subscription set by a general meeting, if able to do so;",
        "declare any conflict of interest under clause 10;",
        "respect the confidentiality of other members' personal information;",
        "not use the Organisation's name, accounts or publications for private advantage.",
    ],
)
clause(
    doc,
    "5.3",
    "Membership does not give a member any right to the Organisation's property or assets.",
)

# ---- 6
h1(doc, "6. The general meeting")
clause(
    doc,
    "6.1",
    "The general meeting of members is the highest decision-making body of the Organisation.",
)
clause(
    doc,
    "6.2",
    "An annual general meeting must be held within six months of the end of the financial year. It receives "
    "the annual report and financial statements, elects the committee, appoints an independent reviewer where "
    "required, and decides any subscription.",
)
clause(
    doc,
    "6.3",
    "A special general meeting may be called by the committee at any time, and must be called within 21 days "
    "of a written request by at least 10 members or one fifth of the members entitled to vote, whichever is "
    "greater. The request must state the business to be discussed. If the committee fails to call the meeting, "
    "the requisitioners may call it themselves on the same notice.",
)
clause(
    doc,
    "6.4",
    "At least 14 days' written notice of a general meeting must be given to every member at the last address "
    "recorded for them, with the agenda and the text of any proposed amendment or special resolution. A member "
    "may add an item to the agenda by written notice at least 7 days before the meeting. The secretary must "
    "keep proof that notice was sent. If notice was sent to the last recorded address, a meeting is not "
    "invalid only because a member did not receive it.",
)
clause(
    doc,
    "6.5",
    "A quorum is 25% of the members entitled to vote or 10 members, whichever is fewer. If there is no quorum "
    "30 minutes after the advertised time, the meeting stands adjourned to a date between 7 and 14 days later "
    "at the same time and place, with notice to members. Those present at the adjourned meeting form a quorum.",
)
clause(
    doc,
    "6.6",
    "Decisions are taken by show of hands unless the meeting resolves to use a secret ballot. An ordinary "
    "resolution needs a majority of the members present and voting. A special resolution needs 75% of the "
    "members present and voting, and is required for an amendment of this constitution, the dissolution of the "
    "Organisation, the disposal of all or substantially all of its assets, affiliation to another body, and "
    "borrowing above the threshold in clause 3.3.",
)
clause(
    doc,
    "6.7",
    "A member may take part and vote by electronic means only if the committee has adopted written procedures "
    "for it and the manner is recorded. Any electronic vote must produce a verifiable record of who voted and "
    "the count. Where this constitution or the law requires a particular manner of voting, that manner must be "
    "followed.",
)
clause(
    doc,
    "6.8",
    "The secretary keeps minutes of every general meeting, including the decisions, the mover and seconder of "
    "each motion and, where a vote was taken, the count. Draft minutes must be given to members within 14 days "
    "and approved at the next meeting.",
)
clause(
    doc,
    "6.9",
    "A written resolution signed by all members entitled to vote has the same effect as a resolution passed at "
    "a general meeting.",
)

# ---- 7
h1(doc, "7. The committee")
clause(
    doc,
    "7.1",
    "The committee consists of between five and nine members elected at the annual general meeting. If the "
    "election is contested, it is by secret ballot. A committee member serves until the next annual general "
    "meeting and may be re-elected.",
)
clause(
    doc,
    "7.2",
    "At its first meeting after the annual general meeting the committee elects a chairperson, a deputy "
    "chairperson, a secretary and a treasurer from among its members.",
)
clause(
    doc,
    "7.3",
    "The committee allocates portfolios among its members, including constitutional and legal affairs; debt "
    "and finance; greening, ecology and public art; communications and research; and membership and community.",
)
clause(
    doc,
    "7.4",
    "The committee manages the day-to-day affairs of the Organisation, carries out the decisions of general "
    "meetings, prepares the budget and financial statements, keeps the records, speaks for the Organisation "
    "through its designated spokespersons, and reports to members.",
)
clause(
    doc,
    "7.5",
    "The committee meets at least every two months. A majority of its members forms a quorum, and decisions "
    "are taken by a majority of those present and voting. The chairperson has a casting vote only if the "
    "constitution of the meeting so provides. A written resolution signed by all committee members has the "
    "same effect as a decision at a meeting.",
)
clause(
    doc,
    "7.6",
    "The committee may fill a casual vacancy by co-opting a member, who serves until the next annual general "
    "meeting and does not vote at committee meetings unless the committee resolves otherwise.",
)
clause(
    doc,
    "7.7",
    "A committee member may be removed by a special resolution of a general meeting, after written notice of "
    "the proposed removal and an opportunity to be heard. A committee member also ceases to hold office on "
    "resignation, on becoming insolvent, on conviction of an offence involving dishonesty, or after three "
    "consecutive absences from committee meetings without an apology accepted by the committee.",
)
clause(
    doc,
    "7.8",
    "Committee members must act in good faith, in the best interests of the Organisation, with the care, skill "
    "and diligence that may reasonably be expected of them. They may not make a secret profit from the "
    "Organisation and may not be paid for their service, but may be reimbursed for reasonable expenses "
    "approved in advance.",
)
clause(
    doc,
    "7.9",
    "The committee may appoint subcommittees, advisers and volunteers, and may delegate work to them, but "
    "remains responsible for the decisions it delegates.",
)
clause(
    doc,
    "7.10",
    "The committee must keep a register of its decisions and make it available to members on request.",
)

# ---- 8
h1(doc, "8. Finance and property")
clause(
    doc,
    "8.1",
    "The financial year runs from 1 March to the end of February.",
)
clause(
    doc,
    "8.2",
    "The Organisation must keep a bank account in its own name. Payments above R5 000 require two "
    "signatories. The treasurer keeps proper books of account and reports to the committee at least every two "
    "months.",
)
clause(
    doc,
    "8.3",
    "The committee prepares annual financial statements within three months of the end of the financial year. "
    "If the Organisation's annual income exceeds R100 000, or if the law requires it, the statements must be "
    "reviewed by an independent person who is not a committee member. The statements are presented at the "
    "annual general meeting.",
)
clause(
    doc,
    "8.4",
    "The annual general meeting approves a budget. Expenditure outside the budget above R10 000 requires a "
    "committee resolution and must be reported to the next general meeting.",
)
clause(
    doc,
    "8.5",
    "The Organisation may not distribute any surplus or asset to a member. Any surplus is reinvested in its "
    "aims.",
)
clause(
    doc,
    "8.6",
    "Donations and grants must be recorded and disclosed in the annual financial statements. No donor may "
    "direct the Organisation's positions or publications, and the committee may refuse a donation that is "
    "inconsistent with its aims or independence.",
)
clause(
    doc,
    "8.7",
    "The Organisation keeps a register of its assets. Assets are held in its name and may be disposed of only "
    "by the committee, subject to clause 6.6 where the disposal is of all or substantially all of them.",
)

# ---- 9
h1(doc, "9. Information, privacy and public statements")
clause(
    doc,
    "9.1",
    "The Organisation processes personal information in accordance with the Protection of Personal Information "
    "Act 4 of 2013. It collects only what it needs, keeps it secure, and does not publish a member's name, "
    "address, unit number, account details or health information without that member's consent.",
)
clause(
    doc,
    "9.2",
    "Public statements must be accurate and fair. They must distinguish between verified fact, allegation and "
    "opinion, and must be corrected promptly if they are wrong. Only the committee's designated spokespersons "
    "may speak for the Organisation.",
)
clause(
    doc,
    "9.3",
    "The Organisation does not give legal advice. It may explain documents and procedures, refer members to "
    "attorneys, advice offices and the CSOS, and publish general information with a clear note that it is not "
    "legal advice.",
)
clause(
    doc,
    "9.4",
    "Financial records are kept for at least seven years. Minutes and the register of members are kept "
    "permanently, subject to the protection of personal information.",
)

# ---- 10
h1(doc, "10. Conflicts of interest and ethics")
clause(
    doc,
    "10.1",
    "A member or committee member who has a financial or personal interest in a matter before the Organisation "
    "must declare it, may not vote on it, and must withdraw from the discussion unless the meeting agrees "
    "otherwise. The declaration and the withdrawal must be recorded in the minutes.",
)
clause(
    doc,
    "10.2",
    "No member may use the Organisation, its name or its funds to pursue a private dispute or a commercial "
    "interest without disclosing it and obtaining the committee's approval.",
)
clause(
    doc,
    "10.3",
    "No committee member may accept a gift, hospitality or benefit that could influence a decision.",
)
clause(
    doc,
    "10.4",
    "A person who reports a genuine concern about the Organisation's conduct in good faith must not be "
    "penalised for doing so.",
)

# ---- 11
h1(doc, "11. Dispute resolution")
clause(
    doc,
    "11.1",
    "A dispute between members, or between a member and the committee, must first be raised in writing with "
    "the committee. The committee must respond in writing within 21 days.",
)
clause(
    doc,
    "11.2",
    "If the dispute is not resolved, the parties must try mediation with an independent mediator agreed "
    "between them, with the cost shared as agreed.",
)
clause(
    doc,
    "11.3",
    "If mediation fails, the dispute may be referred to arbitration or to a court. Nothing in this clause "
    "prevents a member from approaching the CSOS, a regulator or a court, and no member may be penalised for "
    "doing so.",
)
clause(
    doc,
    "11.4",
    "The Organisation must not retaliate against a member for raising a dispute, requesting records, or "
    "approaching an external body.",
)

# ---- 12
h1(doc, "12. Amendments")
clause(
    doc,
    "12.1",
    "This constitution may be amended only by a special resolution of a general meeting, passed by 75% of the "
    "members present and voting.",
)
clause(
    doc,
    "12.2",
    "The text of any proposed amendment must be sent to members with the notice of the meeting, at least 14 "
    "days before it is considered.",
)
clause(
    doc,
    "12.3",
    "An amendment may not authorise unlawful conduct, the distribution of the Organisation's assets to its "
    "members, or anything inconsistent with its non-profit character. If the Organisation is registered under "
    "the Nonprofit Organisations Act, amendments must be lodged as that Act requires.",
)

# ---- 13
h1(doc, "13. Dissolution")
clause(
    doc,
    "13.1",
    "The Organisation may be dissolved only by a special resolution of a general meeting, passed by 75% of the "
    "members present and voting, at a meeting for which at least 21 days' written notice stating the proposed "
    "dissolution has been given.",
)
clause(
    doc,
    "13.2",
    "On dissolution the committee must pay the Organisation's debts and liabilities from its assets. Any "
    "remaining assets must be transferred to another non-profit organisation with similar aims, chosen by the "
    "meeting. If no such organisation can be found, the assets must be transferred to a charitable organisation "
    "chosen by the meeting. No asset may be distributed to a member.",
)
clause(
    doc,
    "13.3",
    "The records of the Organisation must be given to the successor organisation or, if there is none, dealt "
    "with as the law requires.",
)

# ---- 14
h1(doc, "14. Indemnity and liability")
clause(
    doc,
    "14.1",
    "A member is not personally liable for the debts of the Organisation merely because of membership, except "
    "as the law provides.",
)
clause(
    doc,
    "14.2",
    "Committee members, office-bearers and volunteers are indemnified against liability for acts done in good "
    "faith in the course of their duties, except for fraud, dishonesty, wilful misconduct or gross negligence.",
)
clause(
    doc,
    "14.3",
    "The Organisation may take out insurance to cover its activities, its officers and its volunteers.",
)

# ---- 15
h1(doc, "15. Adoption and review")
clause(
    doc,
    "15.1",
    "This constitution is adopted at the inaugural meeting of the founding members, and is signed by the "
    "chairperson and the secretary of that meeting.",
)
clause(
    doc,
    "15.2",
    "It must be reviewed at least every three years, and before any material amendment, with the benefit of "
    "legal advice.",
)
clause(
    doc,
    "15.3",
    "If any clause is found to be invalid or unenforceable, the remaining clauses continue in force.",
)

# ---- annexures
doc.add_page_break()
h1(doc, "Annexure A. The Community Charter")
body(
    doc,
    "The proposed Community Charter for Home Owners' Associations is the Organisation's statement of the "
    "rights and duties of members, residents, trustees and managing agents. It covers the right to be heard, "
    "to assemble, to information, to fair finances and lawful debt collection, and to due process, together "
    "with the duties that go with them.",
)
body(
    doc,
    "The Charter is a draft for discussion. Adoption by resolution alone does not bind a managing agent or "
    "override a scheme's constitution. The Organisation therefore campaigns for the Charter's principles to be "
    "incorporated into the association's rules and constitution through the procedures that apply, and for "
    "them to be written into the managing agent's mandate. The Charter is published at "
    "https://soraliavillagecampaign.org.za/charter.html.",
)

h1(doc, "Annexure B. The Capricorn Greening & Public Art Challenge")
body(
    doc,
    "The open letter of October 2026 proposes a Capricorn Greening & Public Art Forum: an informal, resident- "
    "and business-led working group to rehabilitate three connected sites and bring public art to Capricorn "
    "Square. The sites are Site A on Capricorn Boulevard North, Site B between iThemba Primary School and Drury "
    "Road, and Site C, wetland JES1692 between Drury Road and the M5. The proposal is published at "
    "https://soraliavillagecampaign.org.za/green-forum.html.",
)
body(
    doc,
    "The Organisation supports the forum without claiming to control it. The forum is a collaboration of "
    "residents, traders, schools, churches, businesses and public institutions, and its work belongs to all of "
    "them.",
)

# ---- drafting notes
doc.add_page_break()
h1(doc, "Drafting notes (not part of the constitution)")
bullet(
    doc,
    "Legal form. This draft assumes an unincorporated voluntary association that registers as a non-profit "
    "organisation under the Nonprofit Organisations Act 71 of 1997. Other forms are possible, including a "
    "non-profit company under the Companies Act 71 of 2008. An attorney should confirm which form suits the "
    "Organisation, and should check that the constitution contains everything the chosen form requires.",
)
bullet(
    doc,
    "“Community-based organisation” is a description, not a separate legal status. The legal personality of "
    "the Organisation depends on the form adopted and on the common-law requirements for a universitas.",
)
bullet(
    doc,
    "The financial thresholds in clauses 3.3, 7.8, 8.2, 8.3 and 8.4 are suggestions for the founding members "
    "to settle. They should be realistic for the Organisation's size.",
)
bullet(
    doc,
    "This constitution does not bind the Soralia Village Home Owners' Association, its trustees, its managing "
    "agent or any third party. It governs the Organisation's own members and affairs.",
)
bullet(
    doc,
    "Clause 6.7 is deliberate. The CSOS found in Case 518015 that electronic voting at the 13 July 2026 AGM "
    "was not authorised by the association's constitution. The Organisation's own rules should never leave "
    "the manner of voting to implication.",
)
bullet(
    doc,
    "The reference to the Charter in Annexure A is a statement of the Organisation's aims. It does not make "
    "the Charter an adopted rule of any scheme.",
)
bullet(
    doc,
    "The draft should be reviewed by an attorney experienced in non-profit organisations, community schemes "
    "and the Nonprofit Organisations Act before it is adopted.",
)
callout(
    doc,
    "Not legal advice",
    "This draft is published by Soralia Village Community Action for discussion. It is not legal advice, and "
    "it has not been adopted. An attorney should review the final text before adoption. If there is any "
    "conflict, the law prevails.",
)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(10)
p.paragraph_format.space_after = Pt(0)
p.paragraph_format.line_spacing = 1.25
style_run(p.add_run("Soralia Village Community Action\n"), size=9.5, bold=True, color=NAVY)
style_run(p.add_run("info@soraliavillagecampaign.org.za\n"), size=9, color=INK)
style_run(p.add_run("https://soraliavillagecampaign.org.za/"), size=9, color=INK)

doc.save(OUT)
print("wrote", OUT, OUT.stat().st_size)
