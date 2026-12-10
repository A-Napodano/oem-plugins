#!/usr/bin/env python3
"""Build an AR 25-50 format memorandum (.docx) from a memo JSON file.

The memo is written into a Word template that carries the Army memo style set
(Arial, 1-inch margins, the ArmyMemo_25-50 multilevel list, first-page letterhead
header, continuation-page header, centered page number). The default template is
assets/AR25-50-memo-template.dotx; pass --template to use another one (for
example a unit's own template). A different template must keep the same
structure as the default (office-symbol/date table, MEMORANDUM FOR and SUBJECT
lines, "Memo Body Style" numbered paragraphs, signature block, letterhead in the
first-page header).

Usage:
  build_memo.py memo.json out.docx [--template T.dotx] [--max-words 450]
  build_memo.py --example      # print an example memo.json

Needs lxml (installed with python-pptx or python-docx).

Not done by this script: handling or classification markings (apply them in
Word per local policy) and a visual check (open the file in Word before use).
Document properties of the template (author names, titles) and the sensitivity
label metadata are removed from the output.
"""
import argparse
import copy
import datetime
import json
import os
import re
import sys
import zipfile

try:
    from lxml import etree
except ImportError:
    sys.exit("error: lxml not installed (pip install lxml, or install python-pptx / python-docx)")

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
XML = "http://www.w3.org/XML/1998/namespace"
NS = {"w": W}
DOCX_CT = "application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"
DOTX_CT = "application/vnd.openxmlformats-officedocument.wordprocessingml.template.main+xml"
HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_TEMPLATE = os.path.join(HERE, "..", "assets", "AR25-50-memo-template.dotx")


def q(tag):
    return f"{{{W}}}{tag}"


EXAMPLE = {
    "office_symbol": "[OFFICE SYMBOL]",
    "date": "",  # blank = today, formatted "9 December 2026"
    "letterhead": ["DEPARTMENT OF THE ARMY", "[UNIT / COMMAND]", "[HEADQUARTERS]",
                   "[STREET ADDRESS]", "[CITY, STATE ZIP]"],
    "memo_for": "[Commander, Unit]",
    "subject": "Possible Cold Chain Failure, Vaccine Shipment: Decision Needed",
    "paragraphs": [
        {"lead": "Situation.",
         "text": "BLUF: As of [DTG], the vaccine shipment due before deployment may have been compromised in transit; doses affected are not yet known. I recommend quarantine, a manufacturer ruling, and a replacement order. I request approval of these actions by [time]."},
        {"lead": "Background.",
         "text": "Vaccines lose potency outside their storage range and the loss cannot be seen. Only logger data and the manufacturer's ruling settle usability. Shipment: [vaccine, doses, lots, carrier]."},
        {"lead": "Assessment.", "sub": [
            {"lead": "Mission.", "text": "Not yet assessable (probability and severity unknown). Confidence: low. Perceived risk: [level, who]."},
            {"lead": "Force readiness.", "text": "Not yet assessable (doses lost against personnel needing them unknown). Confidence: low. Perceived risk: [level, who]."},
            {"lead": "Unknown variables.", "text": "Each moves a rating:", "sub": [
                {"text": "Doses affected and excursion data; moves both ratings; carrier and logger, by [time]."},
                {"text": "Manufacturer ruling on usability; moves both ratings; manufacturer, by [time]."}]}]},
        {"lead": "Recommendation.", "sub": [
            {"text": "Quarantine the shipment and do not issue it. [Medical logistics, now]"},
            {"text": "Obtain logger data and a manufacturer ruling. [Surgeon, by DTG]"}]},
        {"lead": "Items to verify.", "text": "Dose count, logger data, manufacturer ruling, storage range."},
        {"lead": "POC.", "text": "The point of contact for this memorandum is [RANK Last, First] at [phone or email]."},
    ],
    "enclosures": [],
    "signature": {"name": "FIRST MI LAST", "rank_branch": "RANK, BRANCH", "position": "Position"},
}


# ---------------------------------------------------------------- helpers
def sanitize_package(files):
    """Drop author names, titles, and sensitivity-label metadata from the package."""
    if "docProps/core.xml" in files:
        s = files["docProps/core.xml"].decode("utf8")
        for tag in ("dc:title", "dc:creator", "cp:lastModifiedBy"):
            s = re.sub(rf"<{tag}>.*?</{tag}>", f"<{tag}></{tag}>", s, flags=re.S)
        files["docProps/core.xml"] = s.encode("utf8")
    if "docProps/app.xml" in files:
        s = files["docProps/app.xml"].decode("utf8")
        s = re.sub(r"<Manager>.*?</Manager>", "<Manager></Manager>", s, flags=re.S)
        s = re.sub(r"(<TitlesOfParts>.*?<vt:lpstr>).*?(</vt:lpstr>)", r"\1\2", s, flags=re.S)
        files["docProps/app.xml"] = s.encode("utf8")
    if "docMetadata/LabelInfo.xml" in files:
        del files["docMetadata/LabelInfo.xml"]
        r = files["_rels/.rels"].decode("utf8")
        r = re.sub(r"<Relationship [^>]*LabelInfo\.xml[^>]*/>", "", r)
        files["_rels/.rels"] = r.encode("utf8")
        c = files["[Content_Types].xml"].decode("utf8")
        c = re.sub(r"<Override [^>]*LabelInfo\.xml[^>]*/>", "", c)
        files["[Content_Types].xml"] = c.encode("utf8")


def unwrap_sdt(root):
    """Replace content controls with their contents (their data bindings would
    overwrite our text from the template's own document properties)."""
    for sdt in list(root.iter(q("sdt"))):
        content = sdt.find(q("sdtContent"))
        parent = sdt.getparent()
        idx = parent.index(sdt)
        for i, ch in enumerate(list(content) if content is not None else []):
            parent.insert(idx + i, ch)
        parent.remove(sdt)


def para_text(p):
    return "".join(t.text or "" for t in p.iter(q("t")))


def make_run(text, bold=False, caps_off=False, base_rpr=None):
    r = etree.Element(q("r"))
    rpr = etree.SubElement(r, q("rPr")) if (bold or caps_off or base_rpr is not None) else None
    if base_rpr is not None:
        for ch in base_rpr:
            if ch.tag == q("vertAlign"):
                continue
            rpr.append(copy.deepcopy(ch))
    if caps_off:
        c = etree.SubElement(rpr, q("caps"))
        c.set(q("val"), "0")
    if bold:
        etree.SubElement(rpr, q("b"))
    t = etree.SubElement(r, q("t"))
    t.text = text
    t.set(f"{{{XML}}}space", "preserve")
    return r


def set_para_runs(p, runs):
    for ch in list(p):
        if ch.tag != q("pPr"):
            p.remove(ch)
    for r in runs:
        p.append(r)


def set_tab_row(p, left, right, left_caps_off=True):
    """Paragraph with left text, a tab, and right text (signature block rows)."""
    runs = [make_run(left, caps_off=left_caps_off)]
    tab = etree.Element(q("r"))
    etree.SubElement(tab, q("tab"))
    runs.append(tab)
    if right:
        runs.append(make_run(right))
    set_para_runs(p, runs)


def count_words(items, extra=()):
    words = 0

    def walk(lst):
        nonlocal words
        for it in lst:
            words += len(re.findall(r"\S+", (it.get("lead", "") + " " + it.get("text", ""))))
            walk(it.get("sub", []))

    walk(items)
    for e in extra:
        words += len(re.findall(r"\S+", e))
    return words


def validate(memo):
    for k in ("subject", "memo_for", "paragraphs"):
        if not memo.get(k):
            raise SystemExit(f"error: memo.json missing '{k}'")

    def check(lst, depth, path):
        for i, it in enumerate(lst, 1):
            if not isinstance(it, dict):
                raise SystemExit(f"error: paragraph {path}{i} must be an object with 'text' and/or 'sub'")
            if not (it.get("text") or it.get("sub")):
                raise SystemExit(f"error: paragraph {path}{i} has neither 'text' nor 'sub'")
            subs = it.get("sub", [])
            if subs:
                if depth >= 3:
                    raise SystemExit(f"error: paragraph {path}{i}: do not subdivide beyond the third subdivision (AR 25-50)")
                if len(subs) < 2:
                    raise SystemExit(f"error: paragraph {path}{i}: a subdivided paragraph needs at least two subparagraphs (AR 25-50)")
                check(subs, depth + 1, f"{path}{i}.")

    check(memo["paragraphs"], 0, "")
    if any(re.search(r"^\s*\|", it.get("text", "")) for it in memo["paragraphs"]):
        raise SystemExit("error: tables do not belong in the memo body; use subparagraphs")


# ---------------------------------------------------------------- build
def build(memo, template, out, max_words):
    validate(memo)
    with zipfile.ZipFile(template) as z:
        names = [i.filename for i in z.infolist()]
        files = {n: z.read(n) for n in names}
    sanitize_package(files)
    ct = files["[Content_Types].xml"].decode("utf8").replace(DOTX_CT, DOCX_CT)
    files["[Content_Types].xml"] = ct.encode("utf8")

    # ---- document.xml
    doc = etree.fromstring(files["word/document.xml"])
    unwrap_sdt(doc)
    body = doc.find(q("body"))
    kids = list(body)
    sect = kids[-1]
    assert sect.tag == q("sectPr"), "template body must end with sectPr"
    tbl = next(k for k in kids if k.tag == q("tbl"))

    def pstyle(p):
        e = p.find("w:pPr/w:pStyle", NS)
        return e.get(q("val")) if e is not None else None

    body_idx = [i for i, k in enumerate(kids) if k.tag == q("p") and pstyle(k) == "MemoBodyStyle"]
    first_body = kids[body_idx[0]]
    last_body = kids[body_idx[-1]]
    head = kids[: body_idx[0]]
    tail_blank = kids[body_idx[-1] : body_idx[-1] + 4]  # numId-0 spacer + 3 blank lines (5 single spaces)
    sig_protos = [k for k in kids[body_idx[-1] + 4 :] if k.tag == q("p") and para_text(k).strip()]
    if len(sig_protos) < 3:
        raise SystemExit("error: template signature block not recognized (expected 3 signature rows)")

    # office symbol and date (first table row)
    cells = tbl.findall(".//w:tc", NS)
    sym_p = cells[0].find(q("p"))
    set_para_runs(sym_p, [make_run(memo.get("office_symbol") or "[OFFICE SYMBOL]")])
    date = memo.get("date") or (lambda d: f"{d.day} {d.strftime('%B %Y')}")(datetime.date.today())
    date_p = cells[1].find(q("p"))
    set_para_runs(date_p, [make_run(date)])
    for r in date_p.iter(q("r")):
        pass

    for p in head:
        if p.tag != q("p"):
            continue
        txt = para_text(p).strip()
        if txt.startswith("MEMORANDUM FOR"):
            set_para_runs(p, [make_run("MEMORANDUM FOR " + memo["memo_for"])])
        elif txt.startswith("SUBJECT"):
            set_para_runs(p, [make_run("SUBJECT: " + memo["subject"])])

    # body paragraphs
    top = memo["paragraphs"]
    numbered = len(top) > 1

    def add(items, depth, out_list):
        for it in items:
            p = copy.deepcopy(first_body)
            for ch in list(p):
                if ch.tag != q("pPr"):
                    p.remove(ch)
            num = p.find("w:pPr/w:numPr", NS)
            if num is None:
                num = etree.SubElement(p.find(q("pPr")), q("numPr"))
                etree.SubElement(num, q("ilvl"))
                etree.SubElement(num, q("numId"))
            num.find(q("ilvl")).set(q("val"), str(depth))
            num.find(q("numId")).set(q("val"), "33" if (numbered or depth > 0) else "0")
            runs = []
            if it.get("lead"):
                runs.append(make_run(it["lead"] + " ", bold=True))
            if it.get("text"):
                runs.append(make_run(it["text"]))
            for r in runs:
                p.append(r)
            out_list.append(p)
            if it.get("sub"):
                add(it["sub"], depth + 1, out_list)

    paras = []
    add(top, 0, paras)
    if not numbered and len(paras) == 1:
        pass  # single unnumbered paragraph

    # signature block rows
    sig = memo.get("signature", {})
    encl = memo.get("enclosures", [])
    left = []
    if encl:
        left.append("Encl" if len(encl) == 1 else f"{len(encl)} Encls")
        left += [e if len(encl) == 1 else f"{i}. {e}" for i, e in enumerate(encl, 1)]
    right = [sig.get("name", "FIRST MI LAST"), sig.get("rank_branch", "RANK, BRANCH"),
             sig.get("position", "Position")]
    rows = []
    for i in range(max(len(left), len(right))):
        proto = sig_protos[min(i, 1)] if i < 2 else (sig_protos[2] if i == 2 else sig_protos[1])
        p = copy.deepcopy(proto)
        set_tab_row(p, left[i] if i < len(left) else "", right[i] if i < len(right) else "")
        rows.append(p)

    # rebuild body
    for k in kids:
        body.remove(k)
    for k in head:
        body.append(k)
    for p in paras:
        body.append(p)
    for k in tail_blank:
        body.append(k)
    for p in rows:
        body.append(p)
    body.append(sect)
    files["word/document.xml"] = etree.tostring(doc, xml_declaration=True, encoding="UTF-8", standalone=True)

    # ---- headers: letterhead (first page) and continuation page
    for name in [n for n in files if re.match(r"word/header\d+\.xml$", n)]:
        h = etree.fromstring(files[name])
        unwrap_sdt(h)
        txt = "".join(t.text or "" for t in h.iter(q("t")))
        if "Department of the Army" in txt or "DEPARTMENT OF THE ARMY" in txt.upper():
            lh = memo.get("letterhead") or EXAMPLE["letterhead"]
            ps = [p for p in h.findall(q("p")) if para_text(p).strip()]
            # first paragraph keeps the seal image; its text run is the first line
            first = ps[0]
            for t in first.iter(q("t")):
                t.text = lh[0]
                break
            lines = lh[1:]
            proto = ps[1]
            for p in ps[1:]:
                h.remove(p)
            anchor = first
            for line in lines:
                np_ = copy.deepcopy(proto)
                base = np_.find(".//w:r/w:rPr", NS)
                set_para_runs(np_, [make_run(line, base_rpr=base)])
                anchor.addnext(np_)
                anchor = np_
        elif "SUBJECT" in txt.upper() or "Office Symbol" in txt:
            for p in h.findall(q("p")):
                t = para_text(p)
                if "Office Symbol" in t:
                    set_para_runs(p, [make_run(memo.get("office_symbol") or "[OFFICE SYMBOL]")])
                elif "SUBJECT" in t.upper():
                    set_para_runs(p, [make_run("SUBJECT: " + memo["subject"])])
        files[name] = etree.tostring(h, xml_declaration=True, encoding="UTF-8", standalone=True)

    # ---- properties: title = subject, dates now
    core = files["docProps/core.xml"].decode("utf8")
    core = core.replace("<dc:title></dc:title>", f"<dc:title>{re.sub(r'[<>&]', '', memo['subject'])}</dc:title>", 1)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    core = re.sub(r"(<dcterms:created[^>]*>).*?(</dcterms:created>)", rf"\g<1>{now}\2", core)
    core = re.sub(r"(<dcterms:modified[^>]*>).*?(</dcterms:modified>)", rf"\g<1>{now}\2", core)
    files["docProps/core.xml"] = core.encode("utf8")

    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zo:
        for n in names:
            if n in files:
                zo.writestr(n, files[n])

    words = count_words(top, extra=[memo["subject"]])
    print(f"wrote {out}")
    print(f"memo body words: {words} (cap {max_words})")
    if words > max_words:
        print("OVER: shrink Background to one or two sentences (keep all SBAR paragraphs), then perceived-risk detail, then secondary actions", file=sys.stderr)
        return 1
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("memo", nargs="?")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--template", default=DEFAULT_TEMPLATE)
    ap.add_argument("--max-words", type=int, default=450)
    ap.add_argument("--example", action="store_true")
    a = ap.parse_args()
    if a.example:
        print(json.dumps(EXAMPLE, indent=2))
        return 0
    if not (a.memo and a.out):
        ap.error("need memo.json and out.docx")
    try:
        memo = json.load(open(a.memo, encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        raise SystemExit(f"error: cannot read {a.memo}: {e}")
    if not os.path.exists(a.template):
        raise SystemExit(f"error: template not found: {a.template}")
    return build(memo, a.template, a.out, a.max_words)


if __name__ == "__main__":
    sys.exit(main())
