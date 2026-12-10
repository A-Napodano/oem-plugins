#!/usr/bin/env python3
"""Build a one-slide SBAR command brief (.pptx) from a core JSON file.

Usage:
  build_slide.py core.json out.pptx [--matrix matrix.json] [--strict]
                 [--template T.pptx|T.potx] [--layout NAME] [--margins L,T,R,B]
                 [--palette primary=HEX,tint=HEX,grey=HEX,ink=HEX] [--no-template]
  build_slide.py --print-matrix [--matrix matrix.json]
  build_slide.py --example            # print an example core.json

Risk ratings are DERIVED from likelihood x severity using the matrix below, so
the slide cannot disagree with the matrix. A unit's own matrix can replace the
default with --matrix (same shape as DEFAULT_MATRIX).

Templates: unless --no-template is given, the slide is built on a PowerPoint
template, so a unit's master (logo, banner, background, theme fonts and colors)
carries through. Default template: assets/slide-template.pptx (replace that file
with your organization's template to make it the default). Use --layout to pick
a layout by name (default: a layout named "Blank", else the one with the fewest
placeholders), and --margins L,T,R,B (inches) to keep the slide's content clear of
a logo or banner on the master. The slide is drawn inside the template's slide
size and margins, so 4:3 templates work. Colors come from the template theme
(dk2 = primary, lt2 = tint, dk1 = text) unless --palette overrides them;
rating colors (Low/Medium/High/Extremely High) never change. Existing sample
slides in the template are removed. Check the result in PowerPoint.

Needs python-pptx (pip install python-pptx). If it cannot be installed, build
the deck with another pptx tool from the same core.json and say so.
"""
import argparse
import io
import json
import math
import os
import re
import sys
import zipfile

# ---- Risk matrix (single source of truth) ---------------------------------
# Matrix from the DD 2977 deliberate risk assessment worksheet, copied from a
# screenshot the user supplied. Check it against the current form before relying
# on it; override with --matrix. Rating names follow the form's legend:
# EH = Extremely High, H = High, M = Medium, L = Low.
DEFAULT_MATRIX = {
    "severity": ["Catastrophic", "Critical", "Moderate", "Negligible"],
    "likelihood": ["Frequent", "Likely", "Occasional", "Seldom", "Unlikely"],
    # rows follow "likelihood" order, columns follow "severity" order
    "ratings": [
        ["Extremely High", "Extremely High", "High", "Medium"],
        ["Extremely High", "High", "Medium", "Low"],
        ["High", "High", "Medium", "Low"],
        ["High", "Medium", "Low", "Low"],
        ["Medium", "Low", "Low", "Low"],
    ],
}
NOT_ASSESSABLE = "Not yet assessable"
RANK = {"Low": 0, "Medium": 1, "High": 2, "Extremely High": 3}
COLORS = {  # fill, text
    "Low": ("2E7D32", "FFFFFF"),
    "Medium": ("F9A825", "000000"),
    "High": ("E65100", "FFFFFF"),
    "Extremely High": ("B71C1C", "FFFFFF"),
    NOT_ASSESSABLE: ("757575", "FFFFFF"),
}
NAVY, TINT, INK, GREY = "1F2A44", "E8EDF5", "1A1A1A", "5A6270"
DESIGN_W, DESIGN_H = 13.333, 7.5  # coordinates below are drawn on this canvas, then scaled
DEFAULT_TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "slide-template.pptx")
# Protection-condition scales. HPCON levels match the descriptor table the user supplied;
# FPCON levels are general knowledge (verify against the unit's antiterrorism guidance).
PC_LEVELS = {
    "HPCON": ["0", "Alpha", "Bravo", "Charlie", "Delta"],
    "FPCON": ["Normal", "Alpha", "Bravo", "Charlie", "Delta"],
}

EXAMPLE = {
    "title": "Marburg (Ethiopia): exercise risk brief",
    "dtg": "[DTG]",
    "marking": "[handling marking per local policy]",
    "bluf": "Mission risk is low and force readiness risk is medium, both with low confidence. "
            "Recommend preparing to proceed with enhanced force health protection; "
            "go/no-go once the unknowns are confirmed.",
    "situation": ["13 confirmed cases, 8 deaths [source, date]",
                  "Location and trend not yet known"],
    "background": ["Filovirus; spreads by direct contact with body fluids of the sick or dead",
                   "Exercise: [location], [dates], [N] personnel"],
    "risks": [
        {"name": "Mission", "likelihood": "Seldom", "severity": "Moderate",
         "perceived": {"level": "Medium", "basis": "command and host-nation concern"},
         "mitigation": "Entry-screening plan; contingency dates", "residual": "Low"},
        {"name": "Force readiness", "likelihood": "Occasional", "severity": "Moderate",
         "perceived": {"level": "High", "basis": "troops and families"},
         "mitigation": "No travel to affected country; fever plan", "residual": "Low"},
    ],
    "recommendations": ["No travel to affected country", "Pre-departure medical brief",
                        "Enforce malaria prevention", "Fever reporting + isolation plan"],
    "protection_condition": {
        "system": "HPCON", "current": "[unknown]", "recommended": "Alpha",
        "rationale": "Known regional hazard; limited exposure at site.",
    },
    "decision": "Approve HPCON Alpha and continued planning; go/no-go when unknowns confirmed.",
    "unknowns": ["Outbreak location", "Trend", "Health worker cases"],
    "anticipated": ["Likely: more cases; limited spread", "Worst plausible: spread to a major city"],
    "triggers": ["Raise to Bravo: sustained transmission in exercise area",
                 "Raise to Charlie: widespread transmission", "Lower: outbreak declared over"],
    "footer": "Cleared by: [ ]   Verify: counts, location, current command guidance",
    "notes": "[optional spoken script goes here]",
}


def load_matrix(path):
    if not path:
        return DEFAULT_MATRIX
    with open(path, encoding="utf-8") as f:
        m = json.load(f)
    for k in ("severity", "likelihood", "ratings"):
        if k not in m:
            raise SystemExit(f"error: matrix file missing '{k}'")
    if len(m["ratings"]) != len(m["likelihood"]) or any(
            len(r) != len(m["severity"]) for r in m["ratings"]):
        raise SystemExit("error: matrix 'ratings' must be likelihood rows x severity columns")
    return m


def print_matrix(m):
    w = max(len(c) for row in m["ratings"] for c in row + m["severity"]) + 2
    print(" " * 12 + "".join(s.ljust(w) for s in m["severity"]))
    for lk, row in zip(m["likelihood"], m["ratings"]):
        print(lk.ljust(12) + "".join(c.ljust(w) for c in row))


def derive(matrix, likelihood, severity, where):
    """Return rating from likelihood x severity; Not-assessable if either is unknown."""
    norm = lambda s: str(s).strip().lower()
    if norm(likelihood) in ("", "unknown", "not assessable", "n/a") or \
       norm(severity) in ("", "unknown", "not assessable", "n/a"):
        return NOT_ASSESSABLE
    li = [norm(x) for x in matrix["likelihood"]]
    si = [norm(x) for x in matrix["severity"]]
    if norm(likelihood) not in li:
        raise SystemExit(f"error: {where}: likelihood '{likelihood}' not in {matrix['likelihood']}")
    if norm(severity) not in si:
        raise SystemExit(f"error: {where}: severity '{severity}' not in {matrix['severity']}")
    return matrix["ratings"][li.index(norm(likelihood))][si.index(norm(severity))]


def validate(core, matrix):
    need = ["title", "dtg", "bluf", "situation", "background", "risks",
            "recommendations", "decision", "unknowns", "anticipated", "triggers"]
    missing = [k for k in need if not core.get(k)]
    if missing:
        raise SystemExit(f"error: core.json missing: {', '.join(missing)}")
    names = [r.get("name", "").strip().lower() for r in core["risks"]]
    for must in ("mission", "force readiness"):
        if must not in names:
            raise SystemExit(f"error: risks must include a '{must.title()}' row "
                             "(every brief rates both mission and force readiness)")
    pc = core.get("protection_condition")
    if pc:
        sysname = str(pc.get("system", "")).upper()
        if sysname not in PC_LEVELS:
            raise SystemExit(f"error: protection_condition.system must be one of {list(PC_LEVELS)}")
        levels = {l.lower(): l for l in PC_LEVELS[sysname]}
        rec = str(pc.get("recommended", "")).strip().lower()
        if rec not in levels:
            raise SystemExit(f"error: protection_condition.recommended must be one of {PC_LEVELS[sysname]}")
        if not pc.get("rationale"):
            raise SystemExit("error: protection_condition needs a one-line rationale")
        pc["system"], pc["recommended"] = sysname, levels[rec]
        pc.setdefault("current", "[unknown]")
    if len(core["risks"]) > 4:
        raise SystemExit("error: at most 4 risk rows fit on one slide; move extras to the memo/script")
    for r in core["risks"]:
        w = f"risk '{r.get('name', '?')}'"
        for k in ("likelihood", "severity", "perceived", "mitigation"):
            if k not in r:
                raise SystemExit(f"error: {w} missing '{k}'")
        r["_actual"] = derive(matrix, r["likelihood"], r["severity"], w)
        p = r["perceived"]
        if p.get("level") not in list(RANK) + [NOT_ASSESSABLE]:
            raise SystemExit(f"error: {w} perceived.level must be one of {list(RANK)} or '{NOT_ASSESSABLE}'")
        a, pl = r["_actual"], p["level"]
        if a in RANK and pl in RANK:
            r["_gap"] = ("above actual" if RANK[pl] > RANK[a]
                         else "below actual" if RANK[pl] < RANK[a] else "")
        else:
            r["_gap"] = ""


def open_template(Presentation, path):
    """Open .pptx or .potx (python-pptx rejects the .potx content type, so rewrite it in memory)."""
    if path.lower().endswith((".potx", ".potm")):
        buf = io.BytesIO()
        with zipfile.ZipFile(path) as zi, zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zo:
            for it in zi.infolist():
                d = zi.read(it.filename)
                if it.filename == "[Content_Types].xml":
                    d = (d.decode("utf8")
                         .replace("presentationml.template.main+xml", "presentationml.presentation.main+xml")
                         .replace("presentationml.template", "presentationml.presentation")).encode("utf8")
                zo.writestr(it, d)
        buf.seek(0)
        return Presentation(buf)
    return Presentation(path)


def theme_palette(prs):
    """Primary (dk2), tint (lt2), ink (dk1) from the template theme when they are plain RGB values."""
    from pptx.opc.constants import RELATIONSHIP_TYPE as RT
    out = {}
    try:
        blob = prs.slide_master.part.part_related_by(RT.THEME).blob.decode("utf8")
    except Exception:
        return out
    for key, tag in (("primary", "dk2"), ("tint", "lt2"), ("ink", "dk1")):
        m = re.search(r"<a:%s>\s*<a:srgbClr val=\"([0-9A-Fa-f]{6})\"" % tag, blob)
        if m:
            out[key] = m.group(1).upper()
    return out


def parse_palette(text):
    out = {}
    for part in (text or "").split(","):
        if not part.strip():
            continue
        k, _, v = part.partition("=")
        k, v = k.strip().lower(), v.strip().lstrip("#").upper()
        if k not in ("primary", "tint", "grey", "ink") or not re.fullmatch(r"[0-9A-F]{6}", v):
            raise SystemExit(f"error: bad --palette item '{part}' (use primary|tint|grey|ink=RRGGBB)")
        out[k] = v
    return out


def pick_layout(prs, name):
    layouts = list(prs.slide_layouts)
    if name:
        for l in layouts:
            if l.name.lower() == name.lower():
                return l
        for l in layouts:
            if name.lower() in l.name.lower():
                return l
        raise SystemExit("error: layout '%s' not found; layouts: %s" % (name, ", ".join(l.name for l in layouts)))
    for l in layouts:
        if l.name.lower() == "blank":
            return l
    return min(layouts, key=lambda l: len(l.placeholders))


def build(core, matrix, out, strict, template=None, layout=None, margins=(0, 0, 0, 0), palette=None):
    try:
        from pptx import Presentation
        from pptx.dml.color import RGBColor
        from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
        from pptx.util import Inches, Pt
    except ImportError:
        raise SystemExit("error: python-pptx not installed (pip install python-pptx), "
                         "or build the deck with another pptx tool from the same core.json")

    rgb = lambda h: RGBColor.from_string(h)
    warnings = []

    # ---- template, palette, scaling
    if template:
        prs = open_template(Presentation, template)
        lst = prs.slides._sldIdLst
        for sid in list(lst):
            prs.part.drop_rel(sid.rId)
            lst.remove(sid)
        lay = pick_layout(prs, layout)
        s = prs.slides.add_slide(lay)
        for ph in list(s.placeholders):
            ph._element.getparent().remove(ph._element)
    else:
        prs = Presentation()
        prs.slide_width, prs.slide_height = Inches(DESIGN_W), Inches(DESIGN_H)
        lay = prs.slide_layouts[6]
        s = prs.slides.add_slide(lay)
    NAVY, TINT, INK, GREY = globals()["NAVY"], globals()["TINT"], globals()["INK"], globals()["GREY"]
    pal = dict(theme_palette(prs)) if template else {}
    pal.update(palette or {})
    NAVY, TINT = pal.get("primary", NAVY), pal.get("tint", TINT)
    INK, GREY = pal.get("ink", INK), pal.get("grey", GREY)
    ml, mt, mr, mb = margins
    sw, sh_ = prs.slide_width / 914400, prs.slide_height / 914400
    sx, sy = (sw - ml - mr) / DESIGN_W, (sh_ - mt - mb) / DESIGN_H
    fs = min(sx, sy)
    FONT = None if template else "Calibri"
    if template:
        print(f"template: {os.path.basename(template)}; layout: {lay.name}; size {sw:.2f}x{sh_:.2f} in; "
              f"primary {NAVY}, tint {TINT}, text {INK}")
    X = lambda v: Inches(ml + v * sx)
    Y = lambda v: Inches(mt + v * sy)
    Wd = lambda v: Inches(v * sx)
    Ht = lambda v: Inches(v * sy)
    PT = lambda v: Pt(round(v * fs * 2) / 2)

    def est_overflow(label, paras, w_in, h_in):
        """paras = [(text, pt)]; crude fit estimate (Calibri ~0.5 em/char)."""
        need = 0.0
        for text, pt in paras:
            cpl = max(1, int((w_in - 0.2) / (0.5 * pt / 72)))
            need += max(1, math.ceil(len(text) / cpl)) * 1.2 * pt / 72
        if need > h_in - 0.1:
            warnings.append(f"possible text overflow in '{label}' "
                            f"(needs ~{need:.2f} in, has {h_in - 0.1:.2f} in): shorten it")

    def box(x, y, w, h, fill=None, line=None):
        sh = s.shapes.add_shape(1, X(x), Y(y), Wd(w), Ht(h))
        if fill:
            sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
        else:
            sh.fill.background()
        if line:
            sh.line.color.rgb = rgb(line); sh.line.width = Pt(0.75)
        else:
            sh.line.fill.background()
        sh.shadow.inherit = False
        return sh

    def write(sh, paras, anchor=MSO_ANCHOR.TOP, color=INK, align=None):
        tf = sh.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = anchor
        tf.margin_left = tf.margin_right = Inches(0.08 * fs)
        tf.margin_top = tf.margin_bottom = Inches(0.04 * fs)
        for i, (text, pt, bold) in enumerate(paras):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            if align:
                p.alignment = align
            r = p.add_run(); r.text = text
            r.font.size = PT(pt); r.font.bold = bold
            if FONT:
                r.font.name = FONT
            r.font.color.rgb = rgb(color)

    def panel(label, x, y, w, h, items, pt=11, numbered=False, head_fill=NAVY):
        hdr = box(x, y, w, 0.28, fill=head_fill)
        write(hdr, [(label, 11, True)], anchor=MSO_ANCHOR.MIDDLE, color="FFFFFF")
        body = box(x, y + 0.28, w, h - 0.28, fill="FFFFFF", line="B8C0CC")
        lines = [((f"{i + 1}. " if numbered else "• ") + t, pt, False) for i, t in enumerate(items)]
        write(body, lines)
        est_overflow(label, [(t, p) for t, p, _ in lines], w, h - 0.28)

    # Header
    h = box(0.3, 0.2, 12.73, 0.55, fill=NAVY)
    write(h, [(core["title"], 20, True)], anchor=MSO_ANCHOR.MIDDLE, color="FFFFFF")
    tag = box(8.3, 0.2, 4.73, 0.55)
    write(tag, [(f'{core["dtg"]}   |   {core.get("marking", "[handling marking]")}', 10, False)],
          anchor=MSO_ANCHOR.MIDDLE, color="FFFFFF", align=PP_ALIGN.RIGHT)
    est_overflow("title", [(core["title"], 20)], 8.0, 0.55)

    # BLUF
    b = box(0.3, 0.85, 12.73, 0.8, fill=TINT, line=NAVY)
    write(b, [("BLUF  " + core["bluf"], 14, True)], anchor=MSO_ANCHOR.MIDDLE, color=NAVY)
    est_overflow("BLUF", [("BLUF  " + core["bluf"], 14)], 12.73, 0.8)

    # S and B (left), A (center), R (right)
    panel("S  SITUATION", 0.3, 1.8, 3.5, 1.95, core["situation"])
    panel("B  BACKGROUND", 0.3, 3.85, 3.5, 1.75, core["background"])
    pc = core.get("protection_condition")
    if pc:
        panel("R  RECOMMENDATION", 10.3, 1.8, 2.73, 2.2, core["recommendations"], pt=10, numbered=True)
        pcb = box(10.3, 4.08, 2.73, 0.72, fill="FFFFFF", line=NAVY)
        head = f'RECOMMEND {pc["system"]}: {pc["recommended"].upper()}'
        sub = f'Now: {pc["current"]}. {pc["rationale"]}'
        write(pcb, [(head, 11, True), (sub, 9, False)], anchor=MSO_ANCHOR.MIDDLE, color=NAVY)
        est_overflow("protection condition", [(head, 11), (sub, 9)], 2.73, 0.72)
        dec_y, dec_h = 4.88, 0.72
    else:
        panel("R  RECOMMENDATION", 10.3, 1.8, 2.73, 2.95, core["recommendations"], numbered=True)
        dec_y, dec_h = 4.85, 0.75
    dec = box(10.3, dec_y, 2.73, dec_h, fill=TINT, line=NAVY)
    write(dec, [("DECISION: " + core["decision"], 11, True)], anchor=MSO_ANCHOR.MIDDLE, color=NAVY)
    est_overflow("decision", [("DECISION: " + core["decision"], 11)], 2.73, dec_h)

    # Assessment table
    ah = box(3.95, 1.8, 6.2, 0.28, fill=NAVY)
    write(ah, [("A  ASSESSMENT   (likelihood x severity; actual vs perceived)", 11, True)],
          anchor=MSO_ANCHOR.MIDDLE, color="FFFFFF")
    risks = core["risks"]
    rows = len(risks) + 1
    tbl_h = 3.52
    gt = s.shapes.add_table(rows, 4, X(3.95), Y(2.08), Wd(6.2), Ht(tbl_h))
    t = gt.table
    for i, wd in enumerate([1.15, 1.75, 1.3, 2.0]):
        t.columns[i].width = Wd(wd)
    t.rows[0].height = Ht(0.3)
    for i in range(1, rows):
        t.rows[i].height = Ht((tbl_h - 0.3) / (rows - 1))

    def cell(r, c, paras, fill, color):
        ce = t.cell(r, c)
        ce.fill.solid(); ce.fill.fore_color.rgb = rgb(fill)
        ce.vertical_anchor = MSO_ANCHOR.MIDDLE
        ce.margin_left = ce.margin_right = Inches(0.06 * fs)
        tf = ce.text_frame; tf.word_wrap = True
        for i, (text, pt, bold) in enumerate(paras):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            rr = p.add_run(); rr.text = text
            rr.font.size = PT(pt); rr.font.bold = bold
            if FONT:
                rr.font.name = FONT
            rr.font.color.rgb = rgb(color)

    for c, head in enumerate(["Risk", "Actual", "Perceived", "Mitigation > residual"]):
        cell(0, c, [(head, 10, True)], TINT, NAVY)
    row_h = (tbl_h - 0.3) / (rows - 1)
    for i, r in enumerate(risks, start=1):
        a = r["_actual"]
        fill, txt = COLORS[a]
        cell(i, 0, [(r["name"], 11, True)], "FFFFFF", INK)
        lk = f'{r["likelihood"]} x {r["severity"]}' if a != NOT_ASSESSABLE else "likelihood or severity unknown"
        cell(i, 1, [(a.upper(), 12, True), (lk, 9, False)], fill, txt)
        p = r["perceived"]
        pf, pt_ = COLORS[p["level"]]
        gap = f' ({r["_gap"]})' if r["_gap"] else ""
        cell(i, 2, [(p["level"].upper() + gap, 10, True), (p.get("basis", ""), 9, False)], pf, pt_)
        res = f' > {r["residual"]}' if r.get("residual") else ""
        cell(i, 3, [(r["mitigation"] + res, 10, False)], "FFFFFF", INK)
        for col, (txt_, pt) in enumerate([(r["name"], 11), (lk, 9), (p.get("basis", ""), 9),
                                          (r["mitigation"] + res, 10)]):
            est_overflow(f'risk row {i} col {col}', [(txt_, pt)], [1.15, 1.75, 1.3, 2.0][col], row_h)

    # Bottom strip
    bw = (12.73 - 0.2) / 3
    panel("UNKNOWN VARIABLES", 0.3, 5.7, bw, 1.4, core["unknowns"], pt=10, head_fill=GREY)
    panel("ANTICIPATED DEVELOPMENTS", 0.3 + bw + 0.1, 5.7, bw, 1.4, core["anticipated"], pt=10, head_fill=GREY)
    panel("TRIGGERS TO RE-BRIEF", 0.3 + 2 * (bw + 0.1), 5.7, bw, 1.4, core["triggers"], pt=10, head_fill=GREY)

    foot = box(0.3, 7.15, 12.73, 0.28)
    write(foot, [(core.get("footer", "Cleared by: [ ]   Verify: [ ]"), 9, False)],
          anchor=MSO_ANCHOR.MIDDLE, color=GREY)

    if core.get("notes"):
        s.notes_slide.notes_text_frame.text = core["notes"]

    prs.save(out)
    for w in warnings:
        print("warning:", w, file=sys.stderr)
    print(f"wrote {out} ({len(warnings)} fit warning(s))")
    return 1 if (strict and warnings) else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("core", nargs="?")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--matrix")
    ap.add_argument("--strict", action="store_true", help="exit 1 on fit warnings")
    ap.add_argument("--template", help="PowerPoint template (.pptx or .potx); default assets/slide-template.pptx")
    ap.add_argument("--no-template", action="store_true", help="ignore templates; use the built-in plain slide")
    ap.add_argument("--layout", help="layout name in the template (default: Blank)")
    ap.add_argument("--margins", help="L,T,R,B inches kept free of content, e.g. 0.2,0.9,0.2,0.4 to clear a master banner")
    ap.add_argument("--palette", help="override colors: primary=HEX,tint=HEX,grey=HEX,ink=HEX")
    ap.add_argument("--print-matrix", action="store_true")
    ap.add_argument("--example", action="store_true")
    a = ap.parse_args()
    if a.example:
        print(json.dumps(EXAMPLE, indent=2)); return 0
    matrix = load_matrix(a.matrix)
    if a.print_matrix:
        print_matrix(matrix); return 0
    if not (a.core and a.out):
        ap.error("need core.json and out.pptx")
    try:
        with open(a.core, encoding="utf-8") as f:
            core = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        raise SystemExit(f"error: cannot read {a.core}: {e}")
    validate(core, matrix)
    template = None
    if not a.no_template:
        template = a.template or (DEFAULT_TEMPLATE if os.path.exists(DEFAULT_TEMPLATE) else None)
        if template and not os.path.exists(template):
            raise SystemExit(f"error: template not found: {template}")
    try:
        margins = tuple(float(v) for v in a.margins.split(",")) if a.margins else (0, 0, 0, 0)
        if len(margins) != 4:
            raise ValueError
    except ValueError:
        raise SystemExit("error: --margins needs four numbers: L,T,R,B (inches)")
    return build(core, matrix, a.out, a.strict, template, a.layout, margins, parse_palette(a.palette))


if __name__ == "__main__":
    sys.exit(main())
