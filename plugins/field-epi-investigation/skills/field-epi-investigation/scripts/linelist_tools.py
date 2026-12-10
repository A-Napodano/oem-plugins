#!/usr/bin/env python3
"""
linelist_tools.py - line-list data-quality checks and case classification (standard library only).

Modes:
  import    Read a line list as people actually keep it (Excel-exported CSV with semicolons or tabs, odd text
            encodings, mixed date formats, Y/N/yes/no, free-text classifications), print a profile of every
            column, and write a clean standard CSV the other scripts can use. Nothing is guessed silently:
            ambiguous dates, unmapped values and identifier-like columns are reported.
  check     Data-quality checks on a line list: duplicate IDs, unreadable or impossible dates, onset before
            exposure, onset after the report date, onset in the future, implausible ages, inconsistent
            spellings of the same value, values outside an allowed list, and how complete each column is.
  classify  Apply a case-definition rule file to every row and label each suspect, probable, confirmed or
            not a case. Rows that are one missing answer away from a higher category are listed with the
            columns to ask about.

Rule file (CSV, lines starting with # are comments): columns  status,group,column,op,value
  Rows with the same status and group must ALL be true (AND). Different groups for a status are alternatives (OR).
  status  : confirmed, probable or suspect (checked in that order; the highest one met wins)
  op      : yes  no  eq  ne  in (values separated by |)  ge  le  blank  notblank
  A blank answer never satisfies yes/no/eq/in/ge/le, so unknowns are not silently counted.
  See assets/case-rules-template.csv and assets/case-rules-measles-example.csv.
  A rule file is a SIMPLIFIED encoding of the written case definition. Build it from the definition file in
  references/case-definitions/, have a person check it against the full text (footnotes and exclusions
  especially), and keep it with the investigation.

Examples (run from the skill folder):
  python3 scripts/linelist_tools.py --mode import --input theirs.csv --out clean.csv \
      --map "Patient ID=Case_ID" "Date of onset=Onset_Date" --date-cols Onset_Date --yesno-cols "Ate salad" \
      --class-col Status [--dayfirst] [--drop-cols Name Phone]
  python3 scripts/linelist_tools.py --mode check --input linelist.csv --id-col Case_ID --onset-col Onset_Date \\
      --exposure-col Exposure_Date --report-col Report_Date --age-col Age --class-col Classification \\
      --allowed Classification=confirmed,probable,suspect,not a case
  python3 scripts/linelist_tools.py --mode classify --input linelist.csv --rules assets/case-rules-measles-example.csv \\
      --id-col Case_ID --out classified.csv [--existing-col Classification]
"""
import argparse
import csv
import sys
from collections import Counter, defaultdict
from datetime import date, datetime

YES = {"1", "yes", "y", "true", "t"}
NO = {"0", "no", "n", "false", "f"}
FORMATS = ("%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y", "%d-%b-%Y", "%d-%b-%y", "%Y/%m/%d", "%Y-%m-%d %H:%M", "%m/%d/%Y %H:%M")


def die(m):
    sys.exit(f"ERROR: {m}")


def read_text(path):
    try:
        raw = open(path, "rb").read()
    except OSError as e:
        die(f"cannot read {path}: {e}")
    if raw[:4] == b"PK\x03\x04":
        die(f"{path} looks like an Excel (.xlsx) file, not a CSV. In Excel use File > Save As > CSV, then run this again")
    try:
        return raw.decode("utf-8-sig"), "utf-8"
    except UnicodeDecodeError:
        return raw.decode("cp1252"), "Windows-1252"


def read_rows(path, info=None):
    text, enc = read_text(path)
    head = text.splitlines()[0] if text.strip() else ""
    delim = max(",;\t|", key=head.count) if head else ","
    rows = [{(k or "").strip(): (v or "") for k, v in r.items() if k is not None} for r in csv.DictReader(text.splitlines(), delimiter=delim)]
    rows = [r for r in rows if any(v.strip() for v in r.values())]
    if not rows:
        die(f"{path} has no data rows")
    if info is not None:
        info.update(delimiter={",": "comma", ";": "semicolon", "\t": "tab", "|": "pipe"}[delim], encoding=enc)
    return rows


def pdate(s):
    s = (s or "").strip()
    if not s:
        return None
    for f in FORMATS:
        try:
            return datetime.strptime(s, f).date()
        except ValueError:
            pass
    raise ValueError(s)


def need(rows, col, what):
    if col and col not in rows[0]:
        die(f"{what} column '{col}' not found. Columns: {', '.join(rows[0].keys())}")



# ---------------------------------------------------------------- import
CLASS_MAP = {"confirmed": "confirmed", "conf": "confirmed", "c": "confirmed", "probable": "probable", "prob": "probable", "p": "probable",
             "suspect": "suspect", "suspected": "suspect", "susp": "suspect", "s": "suspect", "possible": "suspect",
             "not a case": "not a case", "non-case": "not a case", "noncase": "not a case", "ruled out": "not a case", "negative": "not a case"}
YES_SET = {"y", "yes", "true", "t", "1", "x"}
NO_SET = {"n", "no", "false", "f", "0"}
UNK_SET = {"unknown", "unk", "u", "9", "?", "na", "n/a", "unsure", "dk", "don't know", "refused"}
ID_HINTS = ("name", "address", "street", "phone", "tel", "email", "ssn", "dob", "birth", "edipi", "dodid", "dod id", "mrn", "social")
DMY = ("%d/%m/%Y", "%d/%m/%y", "%d-%m-%Y", "%d.%m.%Y", "%d-%b-%Y", "%d-%b-%y", "%Y-%m-%d", "%Y/%m/%d", "%d/%m/%Y %H:%M")
MDY = ("%m/%d/%Y", "%m/%d/%y", "%m-%d-%Y", "%d-%b-%Y", "%d-%b-%y", "%Y-%m-%d", "%Y/%m/%d", "%m/%d/%Y %H:%M")


def to_iso(v, dayfirst):
    """Return (iso string or None, ambiguous?)."""
    v = v.strip()
    if not v:
        return "", False
    fmts = DMY if dayfirst else MDY
    other = MDY if dayfirst else DMY
    for f in fmts:
        try:
            d = datetime.strptime(v, f).date()
        except ValueError:
            continue
        amb = False
        if "/" in f or f.count("-") == 2 and f.startswith("%m") or f.startswith("%d-%m"):
            for g in other:
                try:
                    if datetime.strptime(v, g).date() != d:
                        amb = True
                except ValueError:
                    pass
        return d.isoformat(), amb
    for f in ("%Y-%m-%d %H:%M", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(v, f).date().isoformat(), False
        except ValueError:
            pass
    return None, False


def run_import(a):
    info = {}
    rows = read_rows(a.input, info)
    cols = list(rows[0].keys())
    print(f"\nIMPORT: {a.input}\n  Read {len(rows)} data rows, {len(cols)} columns (delimiter: {info['delimiter']}; text encoding: {info['encoding']}); blank rows were skipped.")
    ren = {}
    for m in a.map or []:
        old, _, new = m.partition("=")
        if old not in cols or not new:
            die(f"--map '{m}': column '{old}' not found (or no new name). Columns: {', '.join(cols)}")
        ren[old] = new.strip()
    for r in rows:
        for k in list(r.keys()):
            r[k] = r[k].strip()
    out_cols = [ren.get(c, c) for c in cols]
    rows = [{ren.get(k, k): v for k, v in r.items()} for r in rows]
    for c in a.drop_cols or []:
        if c not in out_cols:
            die(f"--drop-cols '{c}' not found. Columns: {', '.join(out_cols)}")
        out_cols.remove(c)
        for r in rows:
            r.pop(c, None)
    ident = [c for c in out_cols if any(h in c.lower() for h in ID_HINTS)]
    if ident:
        print(f"  PRIVACY: these columns look like direct identifiers: {', '.join(ident)}. Analysis does not need them; consider --drop-cols before sharing or saving the clean file.")
    changes = []
    for dc in a.date_cols or []:
        if dc not in out_cols:
            die(f"--date-cols '{dc}' not found (use the name after --map). Columns: {', '.join(out_cols)}")
        bad, amb = [], 0
        for i, r in enumerate(rows, 2):
            iso, ab = to_iso(r[dc], a.dayfirst)
            if iso is None:
                alt, _ = to_iso(r[dc], not a.dayfirst)
                bad.append(f"row {i} ('{r[dc]}'" + (f", reads fine {'month' if a.dayfirst else 'day'}-first: the file may mix orders or be {'month' if a.dayfirst else 'day'}-first" if alt else "") + ")")
            else:
                amb += ab
                r[dc] = iso
        changes.append(f"{dc}: dates standardised to YYYY-MM-DD ({'day-first' if a.dayfirst else 'month-first'} reading)")
        if amb:
            print(f"  WARNING {dc}: {amb} date(s) could be read either way (e.g. 03/05/26 is 5 March or 3 May). Read as {'day-first' if a.dayfirst else 'month-first'}; "
                  f"if that is wrong, rerun with{'out' if a.dayfirst else ''} --dayfirst. Check against a date you know.")
        if bad:
            print(f"  WARNING {dc}: {len(bad)} unreadable date(s) left as typed: {', '.join(bad[:10])}")
    for yc in a.yesno_cols or []:
        if yc not in out_cols:
            die(f"--yesno-cols '{yc}' not found. Columns: {', '.join(out_cols)}")
        odd = Counter()
        for r in rows:
            v = r[yc].lower()
            if v in YES_SET:
                r[yc] = "yes"
            elif v in NO_SET:
                r[yc] = "no"
            elif v == "" or v in UNK_SET:
                r[yc] = ""
            else:
                odd[r[yc]] += 1
        changes.append(f"{yc}: yes/no standardised; unknown/blank left empty")
        if odd:
            print(f"  WARNING {yc}: values not recognised as yes/no, left as typed: {dict(odd)}")
    if a.class_col:
        if a.class_col not in out_cols:
            die(f"--class-col '{a.class_col}' not found. Columns: {', '.join(out_cols)}")
        odd = Counter()
        for r in rows:
            v = " ".join(r[a.class_col].lower().split())
            if v in CLASS_MAP:
                r[a.class_col] = CLASS_MAP[v]
            elif v:
                odd[r[a.class_col]] += 1
        changes.append(f"{a.class_col}: mapped to confirmed / probable / suspect / not a case")
        if odd:
            print(f"  WARNING {a.class_col}: values not mapped, left as typed (decide what each means): {dict(odd)}")
    print("\n  Changes made:")
    print("    " + ("\n    ".join(changes + [f"renamed: {', '.join(f'{k} -> {v}' for k, v in ren.items())}" if ren else "no columns renamed"])))
    print("\n  Column profile (after cleaning):")
    for c in out_cols:
        vals = [r[c] for r in rows if r[c]]
        distinct = Counter(vals)
        kind = "date" if vals and all(len(v) == 10 and v[4] == "-" and v[7] == "-" for v in vals) else \
               "yes/no" if vals and set(distinct) <= {"yes", "no"} else \
               "number" if vals and all(v.replace(".", "", 1).replace("-", "", 1).isdigit() for v in vals) else \
               "ID-like" if vals and len(distinct) == len(rows) and len(rows) > 1 and "id" in c.lower() else "category/text"
        ex = ", ".join(f"{k} ({n})" if kind in ("yes/no", "category/text") and len(distinct) <= 8 else k for k, n in list(distinct.items())[:5])
        print(f"    {c:<26}{kind:<14}{100 * len(vals) / len(rows):4.0f}% filled   {len(distinct):>3} distinct   {ex[:70]}")
    if a.out:
        with open(a.out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=out_cols)
            w.writeheader()
            w.writerows(rows)
        print(f"\n  Wrote {a.out}. Next: --mode check on it, then --mode classify, then the analysis scripts.")
    print("  The original file was not changed. Keep it unchanged and record what was done to make the clean copy.\n")

# ---------------------------------------------------------------- check
def run_check(a):
    rows = read_rows(a.input)
    for c, w in ((a.id_col, "ID"), (a.onset_col, "onset"), (a.exposure_col, "exposure"), (a.report_col, "report"),
                 (a.age_col, "age"), (a.class_col, "classification")):
        need(rows, c, w)
    today = date.today()
    issues = defaultdict(list)  # message -> list of row labels
    def label(i, r):
        return (r.get(a.id_col) or f"row {i}") if a.id_col else f"row {i}"
    ids = Counter((r.get(a.id_col) or "").strip() for r in rows) if a.id_col else {}
    for i, r in enumerate(rows, 2):
        lab = label(i, r)
        if a.id_col:
            v = (r.get(a.id_col) or "").strip()
            if not v:
                issues["blank ID"].append(f"row {i}")
            elif ids[v] > 1:
                issues["duplicate ID"].append(lab)
        dates = {}
        for col, name in ((a.onset_col, "onset"), (a.exposure_col, "exposure"), (a.report_col, "report")):
            if not col:
                continue
            try:
                dates[name] = pdate(r.get(col))
            except ValueError as e:
                issues[f"unreadable {name} date"].append(f"{lab} ('{e.args[0]}')")
                dates[name] = None
            if dates.get(name) and dates[name] > today:
                issues[f"{name} date is in the future"].append(lab)
        o, e, rp = dates.get("onset"), dates.get("exposure"), dates.get("report")
        if o and e and o < e:
            issues["onset before exposure"].append(lab)
        if o and rp and rp < o:
            issues["report date before onset"].append(lab)
        if a.age_col:
            v = (r.get(a.age_col) or "").strip()
            if v:
                try:
                    age = float(v)
                    if age < 0 or age > a.max_age:
                        issues[f"age outside 0-{a.max_age:g}"].append(f"{lab} ({v})")
                except ValueError:
                    issues["age is not a number"].append(f"{lab} ('{v}')")
    # inconsistent spellings within categorical columns
    for col in [c for c in (a.class_col,) + tuple(a.category_cols or []) if c]:
        need(rows, col, "category")
        groups = defaultdict(Counter)
        for r in rows:
            v = (r.get(col) or "").strip()
            if v:
                groups[" ".join(v.lower().split())][v] += 1
        for k, variants in groups.items():
            if len(variants) > 1:
                issues[f"inconsistent spellings in {col}"].append(" / ".join(f"'{v}' x{n}" for v, n in variants.items()))
    for spec in a.allowed or []:
        col, _, vals = spec.partition("=")
        need(rows, col, "allowed-values")
        ok = {v.strip().lower() for v in vals.split(",")}
        for i, r in enumerate(rows, 2):
            v = (r.get(col) or "").strip()
            if v and v.lower() not in ok:
                issues[f"{col} value not in the allowed list"].append(f"{label(i, r)} ('{v}')")
    print(f"\nDATA-QUALITY CHECK: {a.input}  ({len(rows)} rows, {len(rows[0])} columns)\n")
    if not issues:
        print("No problems found by these checks. (They do not prove the data are right; they catch common errors.)\n")
    for msg, items in sorted(issues.items(), key=lambda kv: -len(kv[1])):
        shown = ", ".join(items[:12]) + (f", ... (+{len(items) - 12} more)" if len(items) > 12 else "")
        print(f"- {msg}: {len(items)}  [{shown}]")
    print("\nCompleteness (share of rows with a value):")
    for c in rows[0].keys():
        n = sum(1 for r in rows if (r.get(c) or "").strip())
        flag = "   <-- under 80% filled" if n / len(rows) < 0.8 else ""
        print(f"  {c:<28}{100 * n / len(rows):5.0f}%{flag}")
    print("\nRow IDs are shown, never names. Fix problems in the source records, not only in this file, and record what changed.\n")


# ---------------------------------------------------------------- classify
RANK = {"confirmed": 3, "probable": 2, "suspect": 1}


def load_rules(path):
    rules = defaultdict(lambda: defaultdict(list))
    try:
        lines = [l for l in open(path, encoding="utf-8-sig") if l.strip() and not l.lstrip().startswith("#")]
    except OSError as e:
        die(f"cannot read rules {path}: {e}")
    for r in csv.DictReader(lines):
        st = (r.get("status") or "").strip().lower()
        if st not in RANK:
            die(f"rules file: status '{st}' must be confirmed, probable or suspect")
        op = (r.get("op") or "").strip().lower()
        if op not in {"yes", "no", "eq", "ne", "in", "ge", "le", "blank", "notblank"}:
            die(f"rules file: unknown op '{op}'")
        rules[st][(r.get("group") or "1").strip()].append((r["column"].strip(), op, (r.get("value") or "").strip()))
    if not rules:
        die("the rules file has no rules")
    return rules


def cond(r, col, op, val):
    """Return True, False, or None when the answer is blank (unknown)."""
    v = (r.get(col) or "").strip()
    if op == "blank":
        return v == ""
    if op == "notblank":
        return v != ""
    if v == "":
        return None
    lv = v.lower()
    if op == "yes":
        return lv in YES
    if op == "no":
        return lv in NO
    if op == "eq":
        return lv == val.lower()
    if op == "ne":
        return lv != val.lower()
    if op == "in":
        return lv in {x.strip().lower() for x in val.split("|")}
    try:
        return float(v) >= float(val) if op == "ge" else float(v) <= float(val)
    except ValueError:
        return False


def group_state(r, conds):
    unknown, false_ = [], False
    for col, op, val in conds:
        c = cond(r, col, op, val)
        if c is None:
            unknown.append(col)
        elif not c:
            false_ = True
    return ("no" if false_ else ("unknown" if unknown else "yes")), unknown


def run_classify(a):
    rows = read_rows(a.input)
    rules = load_rules(a.rules)
    for st in rules.values():
        for conds in st.values():
            for col, _, _ in conds:
                need(rows, col, "rule")
    need(rows, a.id_col, "ID")
    out, counts, ask, mism = [], Counter(), [], []
    for i, r in enumerate(rows, 2):
        got, needs = "not a case", set()
        for st in ("confirmed", "probable", "suspect"):
            if st not in rules:
                continue
            states = [group_state(r, c) for c in rules[st].values()]
            if any(s == "yes" for s, _ in states):
                got = st
                break
            for s, unk in states:
                if s == "unknown":
                    needs.update(unk)
        # needs only matters for rows that did not reach the highest category
        if got == "confirmed":
            needs = set()
        rid = (r.get(a.id_col) or f"row {i}") if a.id_col else f"row {i}"
        counts[got] += 1
        if needs:
            ask.append((rid, got, sorted(needs)))
        if a.existing_col and (r.get(a.existing_col) or "").strip().lower() not in ("", got):
            mism.append((rid, r.get(a.existing_col).strip(), got))
        rr = dict(r)
        rr["Computed_Classification"] = got
        rr["Needs_Info"] = "; ".join(sorted(needs))
        out.append(rr)
    print(f"\nCLASSIFICATION by {a.rules}  ({len(rows)} rows)\n")
    for k in ("confirmed", "probable", "suspect", "not a case"):
        print(f"  {k:<12}{counts.get(k, 0)}")
    if ask:
        print(f"\n{len(ask)} row(s) could move to a higher category if a blank answer is filled in:")
        for rid, got, cols in ask[:25]:
            print(f"  {rid}: now '{got}'; ask about {', '.join(cols)}")
        if len(ask) > 25:
            print(f"  ... (+{len(ask) - 25} more; see the Needs_Info column in the output file)")
    if mism:
        print(f"\n{len(mism)} row(s) where the existing {a.existing_col} differs from the computed one (review, do not overwrite blindly):")
        for rid, old, new in mism[:25]:
            print(f"  {rid}: recorded '{old}', rules give '{new}'")
    if a.out:
        with open(a.out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
            w.writeheader()
            w.writerows(out)
        print(f"\nWrote {a.out}.")
    print("\nThe rules are a simplified encoding of the written definition; the written definition and a person's judgment decide. Blank answers are never counted as met.\n")


def main():
    p = argparse.ArgumentParser(description="Line-list checks and classification", epilog=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--mode", required=True, choices=["import", "check", "classify"])
    p.add_argument("--input", required=True)
    p.add_argument("--id-col")
    p.add_argument("--onset-col")
    p.add_argument("--exposure-col")
    p.add_argument("--report-col")
    p.add_argument("--age-col")
    p.add_argument("--max-age", type=float, default=110)
    p.add_argument("--class-col")
    p.add_argument("--category-cols", nargs="*", help="other columns to check for inconsistent spellings (sex, unit, ...)")
    p.add_argument("--allowed", nargs="*", help="COLUMN=a,b,c lists of allowed values")
    p.add_argument("--rules")
    p.add_argument("--existing-col", help="classify: compare with an existing classification column")
    p.add_argument("--out")
    p.add_argument("--map", nargs="*", help='import: rename columns, "Their Name=Standard_Name"')
    p.add_argument("--date-cols", nargs="*")
    p.add_argument("--yesno-cols", nargs="*")
    p.add_argument("--drop-cols", nargs="*")
    p.add_argument("--dayfirst", action="store_true", help="import: read 03/05/26 as 3 May (default is month first)")
    a = p.parse_args()
    if a.mode == "classify" and not a.rules:
        die("--rules is required for classify")
    {"import": run_import, "check": run_check, "classify": run_classify}[a.mode](a)


if __name__ == "__main__":
    main()
