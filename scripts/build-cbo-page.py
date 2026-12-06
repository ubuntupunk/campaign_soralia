#!/usr/bin/env python3
"""Generate /cbo-constitution.html from site/cbo-constitution.docx.

    python3 scripts/build-cbo-constitution.py
    cd site && libreoffice --headless --convert-to pdf cbo-constitution.docx
    python3 scripts/build-cbo-page.py
    scripts/update-nav.py

The DOCX is the source of truth. This script walks the document in order,
skips the cover page, and maps headings, numbered clauses, bullets and
callouts onto the site's guide-page styles.
"""
import html
import pathlib
import re

from docx import Document
from docx.oxml.ns import qn
from docx.table import Table
from docx.text.paragraph import Paragraph

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
DOCX = SITE / "cbo-constitution.docx"
OUT = SITE / "cbo-constitution.html"

ORANGE = "C75C2E"
NAVY = "1E2D4A"


def run_size(paragraph):
    for run in paragraph.runs:
        if run.text.strip() and run.font.size is not None:
            return run.font.size.pt
    return None


def run_color(paragraph):
    for run in paragraph.runs:
        if run.text.strip() and run.font.color and run.font.color.rgb is not None:
            return str(run.font.color.rgb)
    return None


def has_page_break(paragraph):
    for br in paragraph._p.iter(qn("w:br")):
        if br.get(qn("w:type")) == "page":
            return True
    return False


def render_paragraph(p):
    text = p.text.strip()
    if not text:
        return ""

    size = run_size(p)
    color = run_color(p)

    if size == 15.5:
        return f"          <h2>{html.escape(text)}</h2>"
    if size == 11 and color == ORANGE:
        return f"          <h3>{html.escape(text)}</h3>"

    if p.style is not None and p.style.name == "List Bullet":
        return f"          <li>{html.escape(text)}</li>"

    m = re.match(r"^(\d+\.\d+(?:\.\d+)?)\t(.*)$", text, re.S)
    if m:
        num, rest = m.groups()
        return (
            f'          <p class="constitution-clause"><strong>{num}</strong>'
            f"{html.escape(rest)}</p>"
        )

    m = re.match(r"^\(([a-z])\)\t(.*)$", text, re.S)
    if m:
        letter, rest = m.groups()
        return (
            f'          <p class="constitution-subclause"><strong>({letter})</strong>'
            f"{html.escape(rest)}</p>"
        )

    return f"          <p>{html.escape(text).replace(chr(10), '<br />')}</p>"


def render_table(table):
    if len(table.rows) != 1 or len(table.columns) != 1:
        return ""
    cell = table.rows[0].cells[0]
    paragraphs = [p for p in cell.paragraphs if p.text.strip()]
    if not paragraphs:
        return ""
    title = html.escape(paragraphs[0].text.strip())
    body = " ".join(html.escape(p.text.strip()) for p in paragraphs[1:])
    return (
        '          <aside class="guide-callout">\n'
        f"            <h3>{title}</h3>\n"
        f"            <p>{body}</p>\n"
        "          </aside>"
    )


def main():
    doc = Document(DOCX)
    blocks = []
    started = False
    in_list = False

    for item in doc.iter_inner_content():
        if isinstance(item, Paragraph):
            if not started:
                if has_page_break(item):
                    started = True
                continue
            if has_page_break(item):
                continue
            if item.style is not None and item.style.name == "List Bullet":
                if not in_list:
                    blocks.append("          <ul>")
                    in_list = True
                blocks.append(render_paragraph(item))
                continue
            if in_list:
                blocks.append("          </ul>")
                in_list = False
            rendered = render_paragraph(item)
            if rendered:
                blocks.append(rendered)
        elif isinstance(item, Table):
            if not started:
                continue
            if in_list:
                blocks.append("          </ul>")
                in_list = False
            rendered = render_table(item)
            if rendered:
                blocks.append(rendered)

    if in_list:
        blocks.append("          </ul>")

    body = "\n".join(blocks)

    page = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <style>html {{ background: #f5f0e8; }}</style>
    <title>Draft constitution for Soralia Village Community Action - Soralia Village Campaign</title>
    <meta
      name="description"
      content="Draft 1 of a constitution for Soralia Village Community Action as a community-based organisation: constitutional governance and the Community Charter, action against unlawful debt collection, and the greening and public art work of the Capricorn Greening & Public Art Forum."
    />
    <meta property="og:title" content="Draft constitution for Soralia Village Community Action" />
    <meta
      property="og:description"
      content="A community-based organisation for constitutional governance, fair debt practice and a greener precinct. Draft for discussion and legal review."
    />
    <meta property="og:type" content="article" />
    <meta property="og:url" content="https://soraliavillagecampaign.org.za/cbo-constitution.html" />
    <meta property="og:image" content="https://soraliavillagecampaign.org.za/assets/svca-logo2-header.png" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;900&family=Newsreader:wght@400;600&display=swap"
      rel="stylesheet"
    />
    <link rel="stylesheet" href="styles.css" />
  </head>
  <body>
    <header class="site-header">
        <div class="header-container">
            <a href="/" class="logo"><img src="/assets/svca-logo2-header.png" width="240" height="212" alt="Soralia Village Community Action"></a>
            <button class="burger" aria-label="Toggle menu" aria-expanded="false" aria-controls="site-nav">
                <span></span>
                <span></span>
                <span></span>
            </button>
            <nav class="nav-links" id="site-nav">
                <div class="nav-group">
                    <button class="nav-trigger" type="button" aria-expanded="false" aria-controls="nav-cases">Cases <span class="nav-chevron" aria-hidden="true"></span></button>
                    <div class="nav-panel" id="nav-cases">
                        <div class="nav-panel-inner">
                            <a href="/csos-order-518005.html">CSOS 518005</a>
                            <a href="/csos-order-518015.html">CSOS 518015</a>
                            <a href="/csos-statement-518015.html">Statement on 518015</a>
                        </div>
                    </div>
                </div>
                <div class="nav-group">
                    <button class="nav-trigger" type="button" aria-expanded="false" aria-controls="nav-documents">Documents <span class="nav-chevron" aria-hidden="true"></span></button>
                    <div class="nav-panel" id="nav-documents">
                        <div class="nav-panel-inner">
                            <a href="/sgm-guide.html">SGM Guide</a>
                            <a href="/green-forum.html">Green Forum</a>
                            <a href="/charter.html">Charter</a>
                            <a href="/cbo-constitution.html" aria-current="page">CBO Constitution</a>
                            <a href="/article.html">Article</a>
                            <a href="/communities-not-debts.html">Communities, Not Debts</a>
                            <a href="/governance-article.html">Governance</a>
                            <a href="/draft-resolution-clause-5-5.docx" download>Draft motion</a>
                        </div>
                    </div>
                </div>
                <div class="nav-group">
                    <button class="nav-trigger nav-trigger-burger" type="button" aria-label="Campaign menu" aria-expanded="false" aria-controls="nav-campaign"><span class="nav-trigger-label">Campaign</span><span class="nav-burger-icon" aria-hidden="true"><span></span><span></span><span></span></span><span class="nav-chevron" aria-hidden="true"></span></button>
                    <div class="nav-panel" id="nav-campaign">
                        <div class="nav-panel-inner">
                            <a href="/#about">About</a>
                            <a href="/#position">Position</a>
                            <a href="/why.html">Why</a>
                            <a href="/#rights">Rights</a>
                            <a href="/#contact">Contact</a>
                            <a href="https://backabuddy.co.za/campaign/stop-soralia-village-automatic-handovers" target="_blank" rel="noopener noreferrer">Support via BackaBuddy</a>
                        </div>
                    </div>
                </div>
            </nav>
        </div>
    </header>

    <main class="guide-page">
      <article class="guide-content">
        <p class="guide-kicker">Draft &middot; for discussion and legal review &middot; not yet adopted</p>
        <h1>Constitution of Soralia Village Community Action</h1>
        <p class="guide-standfirst">
          A community-based organisation for constitutional governance, fair
          debt practice and a greener precinct &mdash; bringing the proposed
          Community Charter, action against unlawful debt collection, and the
          Capricorn Greening &amp; Public Art Forum into one body.
        </p>

        <div class="document-card">
          <p class="document-label">Draft 1 for discussion</p>
          <h2>Constitution of Soralia Village Community Action</h2>
          <p>
            This constitution has not been adopted. It is published so that
            members, residents and a legal practitioner can review it before a
            founding meeting decides on it. It does not replace the Soralia
            Village Home Owners&rsquo; Association or its Constitution, and it
            does not bind the association or its managing agent.
          </p>
          <div class="document-actions">
            <a class="document-button" href="#full-text">Read the full draft</a>
            <a class="document-button document-button-secondary" href="/cbo-constitution.pdf" download>Download the PDF (11 pages)</a>
            <a class="document-button document-button-secondary" href="/cbo-constitution.docx" download>Download the DOCX</a>
          </div>
        </div>

        <div class="guide-body" id="full-text">
{body}
        </div>
      </article>
    </main>

    <footer>
      <p>Soralia Village Community Action</p>
      <p class="footer-position">
        Our position: automatic handovers are ultra vires clauses 7.6.8 and 8.6
        of our Constitution.
      </p>
      <p>
        <a href="mailto:info@soraliavillagecampaign.org.za">info@soraliavillagecampaign.org.za</a>
      </p>
      <p><a href="https://buymeacoffee.com/ubuntupunk" target="_blank" rel="noopener noreferrer">Buy David a coffee</a></p>
    </footer>

    <script src="script.js"></script>
  </body>
</html>
"""
    OUT.write_text(page, encoding="utf-8")
    print("wrote", OUT, OUT.stat().st_size, "bytes,", len(blocks), "blocks")
    # report leftover tab characters, a sign a clause was not matched
    leftovers = [b for b in blocks if "\t" in b]
    if leftovers:
        print("warning: unmatched tabs:", leftovers[:3])


if __name__ == "__main__":
    main()
