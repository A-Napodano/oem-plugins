#!/usr/bin/env python3
"""Fill the official FEMA HSEEP 2020 Word templates (AAR/IP and EEG) in place.

Why in place: the FEMA templates are Section 508 accessible documents with
section breaks, a landscape Improvement Plan section, and headers/footers that
carry the sponsor and protective marking. Rebuilding them from scratch loses
that. Every placeholder in the templates is a yellow-highlighted run, so this
script fills highlighted "slots" and clears the highlight, leaving the
template's styles untouched.

Usage:
  python3 fema_docx.py aar spec.json out.docx [--template path]
  python3 fema_docx.py eeg spec.json out.docx [--template path]
  python3 fema_docx.py unfilled some.docx      # list placeholders still left
  python3 fema_docx.py placeholders template.docx   # list every placeholder

Spec formats are documented in references/official-templates.md.
Requires: python-docx.
"""
import copy
import json
import re
import sys
from pathlib import Path

import docx
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

HERE = Path(__file__).resolve().parent
OFFICIAL = HERE.parent / "assets" / "fema-official"
DEFAULT_AAR = OFFICIAL / "AAR-IP_HSEEP_Template_2020_508.docx"
DEFAULT_EEG = OFFICIAL / "EEG_Blank_HSEEP_Template_2020_508.docx"
RATINGS = "PSMU"


# ---------------------------------------------------------------- primitives
def _hl(run):
    return run.font.highlight_color is not None


def _clear_mark_highlight(par):
    """Template bullets/numbers inherit a highlight from the paragraph mark."""
    pPr = par._p.find(qn("w:pPr"))
    if pPr is not None:
        rPr = pPr.find(qn("w:rPr"))
        if rPr is not None:
            for h in rPr.findall(qn("w:highlight")):
                rPr.remove(h)


def slots(par):
    """Groups of consecutive highlighted runs in a paragraph (one per placeholder)."""
    out, cur = [], []
    for r in par.runs:
        if _hl(r):
            cur.append(r)
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def slot_text(slot):
    return "".join(r.text for r in slot)


def fill(par, *texts):
    """Fill the paragraph's placeholder slots in order. Text after the final ']'
    of the original placeholder (a trailing comma or period) is kept."""
    _clear_mark_highlight(par)
    ss = slots(par)
    for slot, text in zip(ss, texts):
        if text is None:
            continue
        original = slot_text(slot)
        tail = original[original.rfind("]") + 1:] if "]" in original else ""
        slot[0].text = str(text) + tail
        for r in slot[1:]:
            r.text = ""
        for r in slot:
            r.font.highlight_color = None


def set_par_text(par, text):
    """Replace the whole paragraph text, keeping the first run's formatting."""
    _clear_mark_highlight(par)
    if par.runs:
        par.runs[0].text = str(text)
        for r in par.runs[1:]:
            r.text = ""
        for r in par.runs:
            r.font.highlight_color = None
    else:
        par.add_run(str(text))


def relabel(par, label):
    """Set the plain (unhighlighted) label that precedes the first placeholder."""
    lead = []
    for r in par.runs:
        if _hl(r):
            break
        lead.append(r)
    if lead:
        lead[0].text = label + " "
        for r in lead[1:]:
            r.text = ""


def _unique(seq):
    seen, out = set(), []
    for x in seq:
        if id(x._element) not in seen:
            seen.add(id(x._element))
            out.append(x)
    return out


def _table_pars(table):
    for row in table.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                yield p
            for t in cell.tables:
                yield from _table_pars(t)


def all_pars(doc):
    pars = list(doc.paragraphs)
    for t in doc.tables:
        pars.extend(_table_pars(t))
    for s in doc.sections:
        parts = [s.header, s.footer]
        if doc.settings.odd_and_even_pages_header_footer:
            parts += [s.even_page_header, s.even_page_footer]
        if s.different_first_page_header_footer:
            parts += [s.first_page_header, s.first_page_footer]
        for part in parts:
            pars.extend(part.paragraphs)
            for t in part.tables:
                pars.extend(_table_pars(t))
    return _unique(pars)


def fill_marker(doc, marker, value):
    """Fill every slot (body, tables, headers, footers) whose text starts with marker."""
    n = 0
    for p in all_pars(doc):
        for slot in slots(p):
            if slot_text(slot).strip().startswith(marker):
                fill_slot(slot, value)
                n += 1
    return n


def fill_slot(slot, text):
    original = slot_text(slot)
    tail = original[original.rfind("]") + 1:] if "]" in original else ""
    slot[0].text = str(text) + tail
    for r in slot[1:]:
        r.text = ""
    for r in slot:
        r.font.highlight_color = None


def clone_par_after(par, n=1):
    """Insert n copies of a paragraph after it; return the list of new Paragraphs."""
    out, anchor = [], par._p
    for _ in range(n):
        new = copy.deepcopy(par._p)
        anchor.addnext(new)
        anchor = new
        out.append(Paragraph(new, par._parent))
    return out


def resize_rows(table, template_idx, count, first_data_idx=None):
    """Make the table hold exactly `count` data rows cloned from template_idx.
    Returns the list of data rows."""
    first = first_data_idx if first_data_idx is not None else template_idx
    tr_template = copy.deepcopy(table.rows[template_idx]._tr)
    for row in list(table.rows)[first:]:
        table._tbl.remove(row._tr)
    for _ in range(count):
        table._tbl.append(copy.deepcopy(tr_template))
    return list(table.rows)[first:]


def set_cell_lines(cell, lines):
    """Write several lines into a cell, cloning its first paragraph per line."""
    lines = [lines] if isinstance(lines, str) else list(lines)
    first = cell.paragraphs[0]
    extra = clone_par_after(first, len(lines) - 1) if len(lines) > 1 else []
    for p, line in zip([first] + extra, lines):
        if slots(p):
            fill(p, line)
        else:
            set_par_text(p, line)


def set_cell(cell, text):
    p = cell.paragraphs[0]
    if p.runs:
        set_par_text(p, text)
    else:
        p.add_run(str(text))


def unfilled(doc):
    """Placeholders still present: highlighted runs and bracketed text."""
    found = []
    for p in all_pars(doc):
        for slot in slots(p):
            if slot_text(slot).strip():
                found.append(slot_text(slot))
        if not slots(p) and re.search(r"\[[^\]]*[\]}]", p.text):
            found.append(p.text.strip())
    return found


# ---------------------------------------------------------------------- AAR
def build_aar(template, spec, out):
    d = docx.Document(template)
    body = d.element.body
    els = list(body)
    P = lambda i: Paragraph(els[i], d._body)

    # Cover
    fill(P(0), spec["exercise_name"])
    fill(P(2), spec["date"])

    # Exercise Overview table
    ov = spec["overview"]
    t0 = d.tables[0]
    cell = lambda r: t0.rows[r].cells[1]
    fill(cell(0).paragraphs[0], spec["exercise_name"])
    fill(cell(1).paragraphs[0], ov["dates"])
    fill(cell(2).paragraphs[0], *ov["scope"])  # type, duration, location, parameters
    for r, key in ((3, "focus_areas"), (4, "capabilities"), (5, "objectives"),
                   (6, "threat_hazard"), (7, "scenario"), (8, "sponsor"),
                   (9, "participants"), (10, "poc")):
        set_cell_lines(cell(r), ov[key])

    # Table 1: objective x capability x rating
    pairs = [(o["name"], c["name"], c["rating"]) for o in spec["objectives"]
             for c in o["capabilities"]]
    rows = resize_rows(d.tables[1], 1, len(pairs))
    for row, (obj, cap, rating) in zip(rows, pairs):
        fill(row.cells[0].paragraphs[0], obj)
        fill(row.cells[1].paragraphs[0], cap)
        rating = rating.upper()
        assert rating in RATINGS, f"rating must be one of {list(RATINGS)}"
        c = row.cells[2 + RATINGS.index(rating)]
        set_cell(c, rating)
        c.paragraphs[0].alignment = 1

    # Objective / capability sections (body elements 19..45; 45 holds a section break)
    first_idx, last_idx = 19, 45
    sect = els[last_idx].find(qn("w:pPr")).find(qn("w:sectPr"))
    sect = copy.deepcopy(sect)
    obj_head, obj_intro = els[19], els[20]
    cap_head, str_head, str_intro, str_item = els[21], els[22], els[23], els[24]
    afi_head, afi_intro = els[27], els[28]
    afi_stmt, afi_ref, afi_ana = els[29], els[30], els[31]
    tpl = {k: copy.deepcopy(v) for k, v in dict(
        obj_head=obj_head, obj_intro=obj_intro, cap_head=cap_head, str_head=str_head,
        str_intro=str_intro, str_item=str_item, afi_head=afi_head, afi_intro=afi_intro,
        afi_stmt=afi_stmt, afi_ref=afi_ref, afi_ana=afi_ana).items()}
    anchor = els[first_idx - 1]
    for el in els[first_idx:last_idx + 1]:
        body.remove(el)

    def add(key, fn=None):
        nonlocal anchor
        el = copy.deepcopy(tpl[key])
        anchor.addnext(el)
        anchor = el
        par = Paragraph(el, d._body)
        if fn:
            fn(par)
        return par

    for o in spec["objectives"]:
        add("obj_head", lambda p: fill(p, o["name"]))
        add("obj_intro")
        for c in o["capabilities"]:
            add("cap_head", lambda p: fill(p, c["name"]))
            add("str_head")
            strengths = c.get("strengths", [])
            if strengths:
                add("str_intro", lambda p: fill(p, c.get("level", "full")))
                for i, s in enumerate(strengths, 1):
                    def f(p, i=i, s=s):
                        relabel(p, f"Strength {i}:")
                        fill(p, s)
                    add("str_item", f)
            else:
                add("str_intro", lambda p: set_par_text(
                    p, "No strengths were recorded for this capability."))
            add("afi_head")
            afis = c.get("areas_for_improvement", [])
            if afis:
                add("afi_intro")
                for i, a in enumerate(afis, 1):
                    def f1(p, i=i, a=a):
                        relabel(p, f"Area for Improvement {i}:")
                        fill(p, a["statement"])
                    add("afi_stmt", f1)
                    add("afi_ref", lambda p, a=a: fill(p, a.get("reference", "Not applicable")))
                    add("afi_ana", lambda p, a=a: fill(p, a["analysis"]))
            else:
                add("afi_intro", lambda p: set_par_text(
                    p, "No areas for improvement were identified for this capability."))
    # restore the section break that followed the objectives
    brk = d.element.makeelement(qn("w:p"), {})
    pPr = brk.makeelement(qn("w:pPr"), {})
    pPr.append(sect)
    brk.append(pPr)
    anchor.addnext(brk)

    # Improvement Plan (landscape section)
    ip = spec["improvement_plan"]
    t2 = d.tables[2]
    rows = resize_rows(t2, 1, max(len(ip), 1))
    for row, item in zip(rows, ip):
        c = row.cells
        set_par_text(c[0].paragraphs[0], item["capability"])
        set_par_text(c[1].paragraphs[0], item["issue"])
        set_par_text(c[2].paragraphs[0], item["action"])
        for idx, key in ((3, "element"), (4, "org"), (5, "poc"), (6, "start"), (7, "end")):
            set_cell(c[idx], item.get(key, ""))
    ip_par = [p for p in d.paragraphs if p.text.startswith("This IP")][0]
    fill(ip_par, spec["ip_org"], spec["exercise_name"], spec["exercise_date"])

    # Appendix B: participants
    t3 = d.tables[3]
    head_tpl = copy.deepcopy(t3.rows[1]._tr)
    item_tpl = copy.deepcopy(t3.rows[2]._tr)
    for row in list(t3.rows)[1:]:
        t3._tbl.remove(row._tr)
    for group, members in spec.get("participants", {}).items():
        for tpl_tr, text in [(head_tpl, group)] + [(item_tpl, m) for m in members]:
            tr = copy.deepcopy(tpl_tr)
            t3._tbl.append(tr)
            p = t3.rows[-1].cells[0].paragraphs[0]
            set_par_text(p, text)

    # Headers / footers / markings
    fill_marker(d, "[Sponsor Organization]", spec["sponsor"])
    if spec.get("marking"):
        fill_marker(d, "[PROTECTIVE MARKING", spec["marking"])
    d.save(out)
    return unfilled(docx.Document(out))


# ---------------------------------------------------------------------- EEG
def build_eeg(template, spec, out):
    d = docx.Document(template)
    pars = d.paragraphs
    fill(pars[1], spec["exercise_name"])
    fill(pars[2], spec["exercise_date"])
    fill(pars[3], spec["organization"])
    fill(pars[4], spec["venue"])

    t0, t1 = d.tables[0], d.tables[1]
    set_cell(t0.rows[0].cells[0], spec["focus_area"])
    fill(t0.rows[1].cells[0].paragraphs[0], spec["objective"])
    cp = t0.rows[2].cells[0].paragraphs[0]
    new_run = copy.deepcopy(cp.runs[0]._r)  # same font as the "Capability:" label
    for t in new_run.findall(qn("w:t")):
        new_run.remove(t)
    cp._p.append(new_run)
    run = cp.runs[-1]
    run.text = spec["capability"]
    run.bold = False

    targets = spec["targets"]
    # rows 3.. of table 0 hold the targets; clone row 3 as the template
    rows = resize_rows(t0, 3, len(targets))
    for n, (row, tg) in enumerate(zip(rows, targets), 1):
        cell = row.cells[0]
        ps = cell.paragraphs
        relabel(ps[0], f"Organizational Capability Target {n}:")
        fill(ps[0], tg["target"])
        task_ps = ps[1:5]
        extra = len(tg["tasks"]) - len(task_ps)
        if extra > 0:
            clone_par_after(task_ps[-1], extra)
        elif extra < 0:
            for p in task_ps[len(tg["tasks"]):]:
                p._p.getparent().remove(p._p)
        ps = cell.paragraphs
        for p, task in zip(ps[1:1 + len(tg["tasks"])], tg["tasks"]):
            fill(p, task)
        fill(ps[-1], tg.get("sources", "Not specified"))

    # rating chart (table 1): header + one row per target
    rows = resize_rows(t1, 1, len(targets))
    for row, tg in zip(rows, targets):
        c = row.cells
        fill(c[0].paragraphs[0], tg["target"])
        set_cell_lines(c[1], tg["tasks"])
        fill(c[2].paragraphs[0], tg.get("notes", ""))
        r = tg["rating"].upper()
        assert r in RATINGS, f"rating must be one of {list(RATINGS)}"
        fill(c[3].paragraphs[0], r)

    fr = spec["final_rating"].upper()
    assert fr in RATINGS
    final = [p for p in d.paragraphs if p.text.startswith("Final Capability Rating")][0]
    fill(final, fr)

    ev = spec.get("evaluator", {})
    t2 = d.tables[2]
    for row, key in zip(t2.rows[1:4], ("name", "email", "phone")):
        fill(row.cells[0].paragraphs[0], ev.get(key, ""))

    fill_marker(d, "[Capability]", spec["capability"])
    fill_marker(d, "[Exercise Name]", spec["exercise_name"])
    fill_marker(d, "[Sponsor Organization]", spec["sponsor"])
    fill_marker(d, "[Blank]", spec.get("eeg_id", "01"))
    if spec.get("marking"):
        fill_marker(d, "[PROTECTIVE MARKING", spec["marking"])
    d.save(out)
    return unfilled(docx.Document(out))


# ----------------------------------------------------------------------- CLI
def main(argv):
    if len(argv) < 3 or argv[1] not in ("aar", "eeg", "unfilled", "placeholders"):
        print(__doc__)
        return 2
    cmd = argv[1]
    if cmd in ("unfilled", "placeholders"):
        for text in unfilled(docx.Document(argv[2])):
            print(repr(text))
        return 0
    tpl = None
    if "--template" in argv:
        tpl = argv[argv.index("--template") + 1]
    spec = json.load(open(argv[2]))
    out = argv[3]
    if cmd == "aar":
        left = build_aar(tpl or DEFAULT_AAR, spec, out)
    else:
        left = build_eeg(tpl or DEFAULT_EEG, spec, out)
    print(f"wrote {out}")
    if left:
        print("Placeholders still unfilled:")
        for t in left:
            print("  -", t)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
