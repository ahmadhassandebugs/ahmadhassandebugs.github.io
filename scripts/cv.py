"""Render the CV from _data/cv.json for both the /cv/ webpage and print PDF."""
from pathlib import Path
import html
import json

ROOT = Path(__file__).resolve().parents[1]
SITE_URL = "https://ahmadhassandebugs.github.io"
DEFAULT_CV_PATH = ROOT / "_data" / "cv.json"


def load_cv(path=DEFAULT_CV_PATH):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def esc(value):
    return html.escape(str(value), quote=True)


def abs_url(url):
    if url.startswith("/"):
        return SITE_URL + url
    return url


def fmt_authors(authors):
    return esc(authors).replace("Ahmad Hassan", "<strong>Ahmad Hassan</strong>")


def _render_pub_links(pub, resolve_abs=False):
    fmt = abs_url if resolve_abs else (lambda u: u)
    pairs = []
    if pub.get("pdf"):
        pairs.append(("PDF", fmt(pub["pdf"])))
    if pub.get("doi"):
        pairs.append(("DOI", pub["doi"]))
    if pub.get("project"):
        pairs.append(("Project", fmt(pub["project"])))
    return pairs


def render_cv_web(data):
    b = data["basics"]
    contact_links = [
        f'<a href="mailto:{esc(b["email"])}">{esc(b["email"])}</a>'
    ] + [
        f'<a href="{esc(link["url"])}">{esc(link["label"])} ↗</a>'
        for link in b["links"]
    ]

    experience_html = []
    for item in data["experience"]:
        bullets = "".join(f"<li>{esc(x)}</li>" for x in item["bullets"])
        experience_html.append(
            f'<div class="cv-entry">'
            f'<div class="cv-entry-head">'
            f'<h3>{esc(item["role"])} <span class="cv-org">· {esc(item["organization"])}</span></h3>'
            f'<span class="cv-dates">{esc(item["dates"])}</span>'
            f'</div>'
            f'<ul class="cv-bullets">{bullets}</ul>'
            f'</div>'
        )
    earlier_items = " · ".join(
        f'<strong>{esc(e["role"])}</strong>, {esc(e["organization"])} ({esc(e["dates"])})'
        for e in data.get("earlier_experience", [])
    )
    earlier_html = (
        f'<p class="cv-earlier"><span>Earlier roles:</span> {earlier_items}</p>'
        if earlier_items
        else ""
    )

    skills_html = "".join(
        f'<div class="cv-skill-row">'
        f'<dt>{esc(s["group"])}</dt>'
        f'<dd>{esc(s["items"])}</dd>'
        f'</div>'
        for s in data["skills"]
    )

    edu_html = []
    for edu in data["education"]:
        detail_parts = []
        if edu.get("gpa"):
            detail_parts.append(esc(edu["gpa"]))
        if edu.get("detail"):
            detail_html = esc(edu["detail"])
            if edu.get("thesis_url"):
                detail_html += (
                    f' — <a href="{esc(edu["thesis_url"])}">Thesis PDF ↗</a>'
                )
            detail_parts.append(detail_html)
        meta_line = (
            f'<p class="cv-edu-meta">{" · ".join(detail_parts)}</p>'
            if detail_parts
            else ""
        )
        edu_html.append(
            f'<div class="cv-entry">'
            f'<div class="cv-entry-head">'
            f'<h3>{esc(edu["degree"])} <span class="cv-org">· {esc(edu["institution"])}</span></h3>'
            f'<span class="cv-dates">{esc(edu["dates"])}</span>'
            f'</div>'
            f'{meta_line}'
            f'</div>'
        )

    awards_html = "".join(
        f'<li><span class="cv-year">{esc(a["year"])}</span>'
        f'<span>{esc(a["title"])}</span></li>'
        for a in data["awards"]
    )

    pubs_html = []
    for pub in data["publications"]:
        award_html = (
            f' <span class="cv-award">{esc(pub["award"])}</span>'
            if pub.get("award")
            else ""
        )
        links = _render_pub_links(pub, resolve_abs=False)
        links_html = (
            '<div class="cv-links">'
            + "".join(f'<a href="{esc(u)}">{esc(lbl)} ↗</a>' for lbl, u in links)
            + "</div>"
            if links
            else ""
        )
        pubs_html.append(
            f'<li>'
            f'<span class="cv-year">{esc(pub["year"])}</span>'
            f'<div class="cv-pub-body">'
            f'<p class="cv-pub-title">{esc(pub["title"])}</p>'
            f'<p class="cv-pub-authors">{fmt_authors(pub["authors"])}</p>'
            f'<p class="cv-pub-venue">{esc(pub["venue"])}{award_html}</p>'
            f'{links_html}'
            f'</div>'
            f'</li>'
        )

    patents_html = "".join(
        f'<li><span class="cv-year">{esc(p["year"])}</span>'
        f'<span><strong>{esc(p["title"])}</strong>'
        + (f' <span class="cv-muted">— {esc(p["note"])}</span>' if p.get("note") else "")
        + "</span></li>"
        for p in data["patents"]
    )

    service_html = "".join(
        f'<div class="cv-skill-row">'
        f'<dt>{esc(s["role"])}</dt>'
        f'<dd>{esc(s["venues"])}</dd>'
        f'</div>'
        for s in data["service"]
    )

    return f'''<article class="cv-page">
  <div class="cv-head">
    <p class="eyebrow">Curriculum Vitae</p>
    <h1>{esc(b["name"])}<span>.</span></h1>
    <p class="cv-headline">{esc(b["headline"])}</p>
    <div class="cv-actions">
      <a class="cv-btn" href="/assets/pdf/ahmad_hassan_cv.pdf">Download PDF ↗</a>
      <div class="cv-contact">{" · ".join(contact_links)}</div>
    </div>
  </div>

  <section class="cv-section">
    <h2>What I Bring</h2>
    <p class="cv-summary">{esc(b["summary"])}</p>
  </section>

  <section class="cv-section">
    <h2>Experience</h2>
    {"".join(experience_html)}
    {earlier_html}
  </section>

  <section class="cv-section">
    <h2>Core Strengths &amp; Technical Skills</h2>
    <dl class="cv-skills">{skills_html}</dl>
  </section>

  <section class="cv-section">
    <h2>Education</h2>
    {"".join(edu_html)}
  </section>

  <section class="cv-section">
    <h2>Honors &amp; Awards</h2>
    <ul class="cv-list">{awards_html}</ul>
  </section>

  <section class="cv-section" id="publications">
    <h2>Peer-Reviewed Publications</h2>
    <ul class="cv-list cv-pubs">{"".join(pubs_html)}</ul>
  </section>

  <section class="cv-section">
    <h2>Patents</h2>
    <ul class="cv-list">{patents_html}</ul>
  </section>

  <section class="cv-section">
    <h2>Academic Service</h2>
    <dl class="cv-skills">{service_html}</dl>
  </section>
</article>'''


def render_cv_print_html(data):
    b = data["basics"]
    right_links = [
        f'<a href="mailto:{esc(b["email"])}">{esc(b["email"])}</a>',
        f'<a href="{esc(b["website"])}">{esc(b["website_label"])}</a>',
        " · ".join(
            f'<a href="{esc(link["url"])}">{esc(link["label"])}</a>'
            for link in b["links"]
        ),
    ]

    experience_html = []
    for item in data["experience"]:
        bullets = "".join(f"<li>{esc(x)}</li>" for x in item["bullets"])
        experience_html.append(
            f'<div class="entry">'
            f'<div class="entry-head">'
            f'<span class="entry-title">{esc(item["role"])} <span class="org">· {esc(item["organization"])}</span></span>'
            f'<span class="dates">{esc(item["dates"])}</span>'
            f'</div>'
            f'<ul class="bullets">{bullets}</ul>'
            f'</div>'
        )
    earlier_items = " · ".join(
        f'<strong>{esc(e["role"])}</strong>, {esc(e["organization"])} ({esc(e["dates"])})'
        for e in data.get("earlier_experience", [])
    )
    earlier_html = (
        f'<p class="earlier"><span>Earlier roles:</span> {earlier_items}</p>'
        if earlier_items
        else ""
    )

    skills_html = "".join(
        f'<div class="kv-row">'
        f'<div class="kv-key">{esc(s["group"])}</div>'
        f'<div class="kv-val">{esc(s["items"])}</div>'
        f'</div>'
        for s in data["skills"]
    )

    edu_html = []
    for edu in data["education"]:
        detail_parts = []
        if edu.get("gpa"):
            detail_parts.append(esc(edu["gpa"]))
        if edu.get("detail"):
            detail_text = esc(edu["detail"])
            if edu.get("thesis_url"):
                detail_text += (
                    f' (<a href="{esc(abs_url(edu["thesis_url"]))}">PDF</a>)'
                )
            detail_parts.append(detail_text)
        edu_sub = (
            f'<div class="edu-sub">{" · ".join(detail_parts)}</div>'
            if detail_parts
            else ""
        )
        edu_html.append(
            f'<div class="entry edu-entry">'
            f'<div class="entry-head">'
            f'<span class="entry-title">{esc(edu["degree"])} <span class="org">· {esc(edu["institution"])}</span></span>'
            f'<span class="dates">{esc(edu["dates"])}</span>'
            f'</div>'
            f'{edu_sub}'
            f'</div>'
        )

    awards_html = "".join(
        f'<div class="yr-row">'
        f'<span class="yr">{esc(a["year"])}</span>'
        f'<span class="yr-body">{esc(a["title"])}</span>'
        f'</div>'
        for a in data["awards"]
    )

    pubs_html = []
    for pub in data["publications"]:
        title_url = pub.get("doi") or (abs_url(pub["pdf"]) if pub.get("pdf") else "")
        title_html = (
            f'<a class="pub-link" href="{esc(title_url)}">{esc(pub["title"])}</a>'
            if title_url
            else esc(pub["title"])
        )
        award_html = (
            f' · <span class="award">{esc(pub["award"])}</span>'
            if pub.get("award")
            else ""
        )
        extra_links = _render_pub_links(pub, resolve_abs=True)
        links_html = (
            ' <span class="pub-links">'
            + " · ".join(
                f'<a href="{esc(u)}">{esc(lbl)}</a>' for lbl, u in extra_links
            )
            + "</span>"
            if extra_links
            else ""
        )
        pubs_html.append(
            f'<div class="yr-row pub-row">'
            f'<span class="yr">{esc(pub["year"])}</span>'
            f'<div class="yr-body">'
            f'<div class="pub-line">{fmt_authors(pub["authors"])}. <span class="pub-title">{title_html}</span>. '
            f'<span class="venue">{esc(pub["venue"])}</span>{award_html}.{links_html}</div>'
            f'</div>'
            f'</div>'
        )

    patents_html = "".join(
        f'<div class="yr-row">'
        f'<span class="yr">{esc(p["year"])}</span>'
        f'<span class="yr-body"><strong>{esc(p["title"])}</strong>'
        + (f' <span class="muted">— {esc(p["note"])}</span>' if p.get("note") else "")
        + "</span></div>"
        for p in data["patents"]
    )

    service_html = "".join(
        f'<div class="kv-row">'
        f'<div class="kv-key">{esc(s["role"])}</div>'
        f'<div class="kv-val">{esc(s["venues"])}</div>'
        f'</div>'
        for s in data["service"]
    )

    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{esc(b["name"])} — Curriculum Vitae</title>
<style>
  @page {{
    size: letter;
    margin: 0.48in 0.54in;
  }}
  :root {{
    --ink: #1a2421;
    --muted: #555f5b;
    --accent: #1d6558;
    --line: #d6dbd7;
  }}
  * {{
    box-sizing: border-box;
  }}
  html, body {{
    margin: 0;
    padding: 0;
    background: #ffffff;
    color: var(--ink);
    font-family: "Liberation Sans", system-ui, -apple-system, "Segoe UI", Arial, sans-serif;
    font-size: 9.1pt;
    line-height: 1.42;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}
  a {{
    color: var(--accent);
    text-decoration: none;
  }}
  .doc-header {{
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    gap: 20pt;
    padding-bottom: 10pt;
    margin-bottom: 13pt;
    border-bottom: 1.25pt solid var(--ink);
  }}
  .doc-header h1 {{
    margin: 0 0 3pt 0;
    font-family: "Bitstream Charter", Georgia, "Liberation Serif", serif;
    font-weight: 700;
    font-size: 25pt;
    line-height: 1.05;
    letter-spacing: -0.4pt;
    color: var(--ink);
  }}
  .headline {{
    margin: 0;
    font-size: 9.2pt;
    color: var(--muted);
  }}
  .contact {{
    text-align: right;
    font-size: 8.3pt;
    line-height: 1.48;
    white-space: nowrap;
    color: var(--muted);
  }}
  .contact div {{
    margin: 0;
  }}
  section {{
    margin-bottom: 13.5pt;
  }}
  section:last-child {{
    margin-bottom: 0;
  }}
  .keep-together {{
    break-inside: avoid;
    page-break-inside: avoid;
  }}
  h2 {{
    margin: 0 0 6pt 0;
    padding-bottom: 2.5pt;
    border-bottom: 0.75pt solid var(--line);
    font-family: "Liberation Sans", system-ui, -apple-system, "Segoe UI", Arial, sans-serif;
    font-size: 7.7pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1.15pt;
    color: var(--accent);
    break-after: avoid;
    page-break-after: avoid;
  }}
  .summary {{
    margin: 0;
    font-size: 8.95pt;
    line-height: 1.46;
    color: var(--ink);
  }}
  .entry {{
    margin-bottom: 9pt;
    break-inside: avoid;
    page-break-inside: avoid;
  }}
  .entry:last-of-type {{
    margin-bottom: 0;
  }}
  .entry-head {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    gap: 12pt;
    margin-bottom: 2pt;
  }}
  .entry-title {{
    font-size: 9.2pt;
    font-weight: 700;
    color: var(--ink);
  }}
  .org {{
    font-weight: 400;
    color: var(--muted);
  }}
  .dates {{
    font-size: 8.2pt;
    color: var(--muted);
    font-variant-numeric: tabular-nums;
    white-space: nowrap;
  }}
  .bullets {{
    margin: 0;
    padding-left: 13pt;
  }}
  .bullets li {{
    margin-bottom: 2pt;
    font-size: 8.75pt;
    line-height: 1.4;
  }}
  .earlier {{
    margin: 6pt 0 0 0;
    padding-top: 4.5pt;
    border-top: 0.5pt dashed var(--line);
    font-size: 8.25pt;
    color: var(--muted);
    break-inside: avoid;
  }}
  .earlier span {{
    color: var(--accent);
    font-weight: 700;
    margin-right: 3pt;
  }}
  .earlier strong {{
    color: var(--ink);
    font-weight: 600;
  }}
  .kv-row {{
    display: grid;
    grid-template-columns: 152pt 1fr;
    gap: 10pt;
    margin-bottom: 4.2pt;
    font-size: 8.7pt;
    line-height: 1.38;
    break-inside: avoid;
  }}
  .kv-row:last-child {{
    margin-bottom: 0;
  }}
  .kv-key {{
    font-weight: 700;
    color: var(--ink);
  }}
  .kv-val {{
    color: var(--ink);
  }}
  .edu-entry {{
    margin-bottom: 5.5pt;
  }}
  .edu-sub {{
    font-size: 8.4pt;
    color: var(--muted);
    line-height: 1.36;
  }}
  .yr-row {{
    display: grid;
    grid-template-columns: 32pt 1fr;
    gap: 8pt;
    margin-bottom: 3.3pt;
    font-size: 8.7pt;
    line-height: 1.36;
    break-inside: avoid;
    page-break-inside: avoid;
  }}
  .yr-row:last-child {{
    margin-bottom: 0;
  }}
  .yr {{
    font-size: 8.1pt;
    color: var(--muted);
    font-variant-numeric: tabular-nums;
  }}
  .pub-row {{
    margin-bottom: 5.2pt;
    font-size: 8.25pt;
    line-height: 1.36;
  }}
  .pub-title {{
    font-weight: 600;
    color: var(--ink);
  }}
  .pub-link {{
    color: var(--ink);
  }}
  .venue {{
    font-style: italic;
    color: var(--muted);
  }}
  .award {{
    font-weight: 700;
    color: var(--accent);
  }}
  .pub-links {{
    font-size: 7.7pt;
    color: var(--muted);
    white-space: nowrap;
  }}
  .muted {{
    color: var(--muted);
  }}
</style>
</head>
<body>
  <header class="doc-header">
    <div>
      <h1>{esc(b["name"])}</h1>
      <p class="headline">{esc(b["headline"])}</p>
    </div>
    <div class="contact">
      <div>{right_links[0]}</div>
      <div>{right_links[1]}</div>
      <div>{right_links[2]}</div>
    </div>
  </header>

  <section>
    <h2>What I Bring</h2>
    <p class="summary">{esc(b["summary"])}</p>
  </section>

  <section>
    <h2>Experience</h2>
    {"".join(experience_html)}
    {earlier_html}
  </section>

  <section>
    <h2>Core Strengths &amp; Technical Skills</h2>
    {skills_html}
  </section>

  <section class="keep-together">
    <h2>Education</h2>
    {"".join(edu_html)}
  </section>

  <section class="keep-together">
    <h2>Honors &amp; Awards</h2>
    {awards_html}
  </section>

  <section>
    <h2>Peer-Reviewed Publications</h2>
    {"".join(pubs_html)}
  </section>

  <section class="keep-together">
    <h2>Patents</h2>
    {patents_html}
  </section>

  <section class="keep-together">
    <h2>Academic Service</h2>
    {service_html}
  </section>
</body>
</html>
'''
