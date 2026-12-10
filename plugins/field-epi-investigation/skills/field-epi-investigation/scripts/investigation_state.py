#!/usr/bin/env python3
"""
investigation_state.py - keep an outbreak investigation's state in one small JSON file (standard library only).

An investigation runs for days across sessions. This file records where it stands so work can be resumed
without re-deriving it: step progress, the case definition in use (and when it changed), counts, hypotheses,
decisions with reasons, files produced, reports made, and open items.

PRIVACY: store aggregate facts and IDs only. Never put names, addresses, phone numbers, dates of birth or
other identifiers in this file. The script refuses text that looks like an email, phone number or SSN, but
it cannot catch everything: the person using it is responsible. Keep the file with the investigation records.

Commands (run from the skill folder; --state FILE defaults to investigation_state.json in the current folder; --date YYYY-MM-DD records an entry under that date instead of today, for drills or back-filling):
  init        --name "Gastroenteritis, Unit A" --setting military|civilian|both [--disease KEY_OR_TEXT] [--jurisdiction TEXT]
  show        Print the resume summary (current step, case definition, counts, open items, last decisions)
  step        --n 1..10 --status not_started|in_progress|done|skipped [--note TEXT]
  casedef     --text TEXT --source "references/case-definitions/measles.md" [--why TEXT]   (keeps a history)
  counts      --confirmed N --probable N --suspect N [--source TEXT] [--as-of YYYY-MM-DD]
  hypothesis  --text TEXT [--status open|supported|refuted] [--evidence TEXT] [--id N]
  decision    --text TEXT --why TEXT [--step N]
  todo        --text TEXT [--step N]        |   done  --id N
  file        --path PATH --purpose TEXT
  report      --to TEXT --how TEXT [--when YYYY-MM-DD] [--ref TEXT]    (who was notified, by what route)
  set         --key setting|disease|jurisdiction|lead|status|bluf|next_update --value TEXT
  export      --format html|md --out FILE [--audience leadership|collaborators] [--curve curve.svg] [--report-date YYYY-MM-DD]
              A formatted status report built from this file: bottom line, step progress, case definition,
              counts, hypotheses, decisions, reports made, open items (leadership: the short version).
              HTML is one self-contained file (opens in any browser; print it to PDF); md is for pasting.

Example:
  python3 scripts/investigation_state.py init --name "Measles, Clinic B" --setting civilian --disease measles
  python3 scripts/investigation_state.py step --n 3 --status in_progress --note "baseline pulled from NNDSS"
  python3 scripts/investigation_state.py show
  python3 scripts/investigation_state.py set --key bluf --value "Cases are above baseline; control measures in place; no spread beyond Unit A so far"
  python3 scripts/investigation_state.py export --format html --out status.html --audience leadership --curve curve.svg
"""
import argparse
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path

STEP_NAMES = ["Prepare for field work", "Confirm the diagnosis", "Determine the existence of an outbreak", "Identify and count cases",
              "Tabulate time, place, person", "Consider control measures now", "Develop and test hypotheses",
              "Plan systematic studies", "Implement and evaluate control", "Communicate findings"]
PII = [(re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"), "an email address"), (re.compile(r"\b\d{3}[-.\s]?\d{2}[-.\s]?\d{4}\b"), "an SSN-like number"),
       (re.compile(r"(?<!\d)(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]\d{3}[-.\s]\d{4}(?!\d)"), "a phone number")]


def die(m):
    sys.exit(f"ERROR: {m}")


def clean(text):
    for rx, what in PII:
        if rx.search(text or ""):
            die(f"that text looks like it contains {what}. This file must hold no identifiers; rephrase using IDs or aggregates")
    return (text or "").strip()


def load(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except OSError:
        die(f"no state file at {path}. Run init first, or pass --state")
    except ValueError:
        die(f"{path} is not valid JSON; restore it from a copy")


def save(path, d):
    d["updated"] = datetime.now().isoformat(timespec="seconds")
    tmp = Path(path).with_suffix(".tmp")
    tmp.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf-8")
    tmp.replace(path)


def nid(items):
    return max([i["id"] for i in items] + [0]) + 1


def show(d):
    print(f"\nINVESTIGATION: {d['name']}   (status: {d.get('status', 'open')}, updated {d['updated'][:16]})")
    print(f"  Setting: {d['setting']}   Disease: {d.get('disease') or 'not set'}   Jurisdiction: {d.get('jurisdiction') or 'not set'}   Lead: {d.get('lead') or 'not set'}")
    print("\n  Steps:")
    for s in d["steps"]:
        mark = {"done": "x", "in_progress": ">", "skipped": "-", "not_started": " "}[s["status"]]
        note = f"  ({s['note']})" if s.get("note") else ""
        print(f"   [{mark}] {s['n']:>2}. {STEP_NAMES[s['n'] - 1]}{note}")
    cd = d.get("case_definition")
    print("\n  Case definition in use:", f"{cd['text']}  [source: {cd['source']}; set {cd['set_on']}; {len(d.get('case_definition_history', []))} earlier version(s)]" if cd else "not set (Step 4)")
    c = d.get("counts")
    if c:
        print(f"  Counts (as of {c['as_of']}): confirmed {c['confirmed']}, probable {c['probable']}, suspect {c['suspect']}; total {c['confirmed'] + c['probable'] + c['suspect']}  [{c.get('source') or 'source not given'}]")
    hyp = d.get("hypotheses", [])
    if hyp:
        print("\n  Hypotheses:")
        for h in hyp:
            print(f"   #{h['id']} [{h['status']}] {h['text']}" + (f"  evidence: {h['evidence']}" if h.get("evidence") else ""))
    opens = [t for t in d.get("todo", []) if not t["done"]]
    print(f"\n  Open items ({len(opens)}):")
    for t in opens:
        print(f"   #{t['id']}" + (f" (step {t['step']})" if t.get("step") else "") + f" {t['text']}")
    if d.get("decisions"):
        print("\n  Latest decisions:")
        for x in d["decisions"][-5:]:
            print(f"   {x['date']}: {x['text']}  because {x['why']}")
    if d.get("reports"):
        print("\n  Reports made:")
        for r in d["reports"]:
            print(f"   {r['when']}: {r['to']} via {r['how']}" + (f" ({r['ref']})" if r.get("ref") else ""))
    if d.get("files"):
        print("\n  Files:")
        for f in d["files"]:
            print(f"   {f['path']}: {f['purpose']}")
    print()


REPORT_DATE = [None]


def rdate():
    return REPORT_DATE[0] or date.today().isoformat()


def sections(d, audience):
    """Return the report as a list of (heading, kind, payload). kind: text | table | list | svg."""
    lead = audience == "leadership"
    cd = d.get("case_definition")
    c = d.get("counts")
    cur = next((s for s in d["steps"] if s["status"] == "in_progress"), None)
    done = sum(1 for s in d["steps"] if s["status"] in ("done", "skipped"))
    out = []
    out.append(("Bottom line", "text", d.get("bluf") or "Not yet written. (Set it with: set --key bluf --value \"...\")"))
    status = [["Investigation", d["name"]], ["Status", d.get("status", "open")], ["Setting", d["setting"]], ["Disease or syndrome", d.get("disease") or "not set"],
              ["Jurisdiction", d.get("jurisdiction") or "not set"], ["Lead", d.get("lead") or "not set"],
              ["Progress", f"{done} of 10 steps closed" + (f"; now on step {cur['n']}, {STEP_NAMES[cur['n'] - 1]}" if cur else "")],
              ["Report date", rdate()], ["State file last saved", d["updated"][:16].replace("T", " ")]]
    if d.get("next_update"):
        status.append(["Next update", d["next_update"]])
    out.append(("Status", "table", status))
    if c:
        out.append(("Case counts", "table", [["Confirmed", c["confirmed"]], ["Probable", c["probable"]], ["Suspect", c["suspect"]],
                                             ["Total", c["confirmed"] + c["probable"] + c["suspect"]], ["As of", c["as_of"]], ["Source", c.get("source") or "not given"]]))
    else:
        out.append(("Case counts", "text", "No counts recorded yet."))
    out.append(("Case definition", "text", (cd["text"] + f"  (source: {cd['source']}; set {cd['set_on']}"
                + (f"; {len(d.get('case_definition_history', []))} earlier version(s)" if d.get("case_definition_history") else "") + ")") if cd else "Not yet set."))
    if d.get("_svg"):
        out.append(("Epidemic curve", "svg", d["_svg"]))
    opens = [t for t in d.get("todo", []) if not t["done"]]
    out.append(("Open items and decisions needed" if lead else "Open items", "list",
                [(f"(step {t['step']}) " if t.get("step") else "") + t["text"] for t in opens] or ["None recorded."]))
    if d.get("reports"):
        out.append(("Notifications made", "table", [["When", "To", "How", "Reference"]] + [[r["when"], r["to"], r["how"], r.get("ref") or ""] for r in d["reports"]]))
    if lead:
        out.append(("Key decisions (latest)", "list", [f"{x['date']}: {x['text']}. Reason: {x['why']}" for x in d["decisions"][-3:]] or ["None recorded."]))
    else:
        out.append(("Steps", "table", [["#", "Step", "Status", "Note"]] + [[s["n"], STEP_NAMES[s["n"] - 1], s["status"].replace("_", " "), s.get("note") or ""] for s in d["steps"]]))
        out.append(("Hypotheses", "table", [["#", "Hypothesis", "Status", "Evidence"]] + [[h["id"], h["text"], h["status"], h.get("evidence") or ""] for h in d.get("hypotheses", [])]
                    if d.get("hypotheses") else "None recorded."))
        out.append(("Decisions and reasons", "table", [["Date", "Decision", "Reason"]] + [[x["date"], x["text"], x["why"]] for x in d["decisions"]] if d["decisions"] else "None recorded."))
        if d.get("case_definition_history"):
            out.append(("Case definition history", "table", [["Replaced on", "Earlier definition", "Source"]] + [[h.get("replaced_on", ""), h["text"], h["source"]] for h in d["case_definition_history"]]))
        if d.get("files"):
            out.append(("Files", "table", [["Path", "Purpose"]] + [[f["path"], f["purpose"]] for f in d["files"]]))
    return out


FOOT = ("Prepared from the investigation state file on {today}. Aggregate information only; no patient identifiers are included. "
        "This is a working status report, not an official outbreak report; figures are as recorded on the date shown and may change.")


def render_md(d, audience):
    d = dict(d)
    L = [f"# Investigation status: {d['name']}", f"*{audience.capitalize()} version, {rdate()}*", ""]
    for h, kind, p in sections(d, audience):
        L += [f"## {h}", ""]
        if kind == "text" or isinstance(p, str):
            L += [p, ""]
        elif kind == "list":
            L += [f"- {x}" for x in p] + [""]
        elif kind == "table":
            if isinstance(p[0], list) and h in ("Notifications made", "Steps", "Hypotheses", "Decisions and reasons", "Case definition history", "Files"):
                L += ["| " + " | ".join(str(x) for x in p[0]) + " |", "|" + "---|" * len(p[0])] + ["| " + " | ".join(str(x).replace("|", "/") for x in r) + " |" for r in p[1:]] + [""]
            else:
                L += ["| | |", "|---|---|"] + [f"| {a} | {str(b).replace('|', '/')} |" for a, b in p] + [""]
        elif kind == "svg":
            L += ["(Epidemic curve: see the HTML version or the separate SVG file.)", ""]
    L += ["---", FOOT.format(today=rdate())]
    return "\n".join(L) + "\n"


def render_html(d, audience, svg):
    from html import escape as e
    d = dict(d)
    if svg:
        d["_svg"] = svg
    css = ("body{font-family:Helvetica,Arial,sans-serif;max-width:900px;margin:32px auto;padding:0 20px;color:#1a1a1a;line-height:1.45}"
           "h1{font-size:24px;margin-bottom:2px}h2{font-size:16px;border-bottom:2px solid #1f4e79;color:#1f4e79;padding-bottom:3px;margin-top:26px}"
           ".sub{color:#555;margin-top:0}table{border-collapse:collapse;width:100%;font-size:14px}th,td{border:1px solid #ccc;padding:5px 8px;text-align:left;vertical-align:top}"
           "th{background:#eef3f8}.bluf{background:#eef3f8;border-left:5px solid #1f4e79;padding:10px 14px;font-size:16px}"
           ".foot{color:#666;font-size:12px;margin-top:30px;border-top:1px solid #ccc;padding-top:8px}svg{max-width:100%;height:auto}"
           "@media print{body{margin:0;max-width:none}h2{break-after:avoid}table,svg{break-inside:avoid}}")
    H = [f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>Investigation status: {e(d['name'])}</title><style>{css}</style></head><body>",
         f"<h1>Investigation status: {e(d['name'])}</h1><p class='sub'>{e(audience.capitalize())} version &middot; {rdate()}</p>"]
    for h, kind, p in sections(d, audience):
        H.append(f"<h2>{e(h)}</h2>")
        if h == "Bottom line":
            H.append(f"<div class='bluf'>{e(p)}</div>")
        elif kind == "svg":
            H.append(p)  # the user's own SVG file, embedded as is
        elif kind == "text" or isinstance(p, str):
            H.append(f"<p>{e(p)}</p>")
        elif kind == "list":
            H.append("<ul>" + "".join(f"<li>{e(x)}</li>" for x in p) + "</ul>")
        elif kind == "table":
            if h in ("Notifications made", "Steps", "Hypotheses", "Decisions and reasons", "Case definition history", "Files"):
                H.append("<table><tr>" + "".join(f"<th>{e(str(x))}</th>" for x in p[0]) + "</tr>" + "".join("<tr>" + "".join(f"<td>{e(str(x))}</td>" for x in r) + "</tr>" for r in p[1:]) + "</table>")
            else:
                H.append("<table>" + "".join(f"<tr><th style='width:30%'>{e(str(a))}</th><td>{e(str(b))}</td></tr>" for a, b in p) + "</table>")
        elif kind == "svg":
            H.append(p)  # the user's own SVG file, embedded as is
    H.append(f"<p class='foot'>{e(FOOT.format(today=rdate()))}</p></body></html>")
    return "".join(H)


def main():
    p = argparse.ArgumentParser(description="Investigation state file", epilog=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["init", "show", "step", "casedef", "counts", "hypothesis", "decision", "todo", "done", "file", "report", "set", "export"])
    p.add_argument("--state", default="investigation_state.json")
    p.add_argument("--date", help="date to record for this entry instead of today (YYYY-MM-DD); use it for drills or to back-fill an entry")
    for k in ("name", "setting", "disease", "jurisdiction", "text", "why", "source", "evidence", "note", "path", "purpose", "to", "how", "ref", "key", "value", "when", "as-of", "status"):
        p.add_argument(f"--{k}")
    p.add_argument("--format", choices=["html", "md"], default="html")
    p.add_argument("--audience", choices=["leadership", "collaborators"], default="collaborators")
    p.add_argument("--curve", help="export: an SVG epidemic curve to embed (from epi_analysis.py --svg)")
    p.add_argument("--out")
    p.add_argument("--report-date", help="export: date to print on the report (YYYY-MM-DD), e.g. the date of a drill or the day the status applies to; default is today")
    for k in ("n", "id", "step", "confirmed", "probable", "suspect"):
        p.add_argument(f"--{k}", type=int)
    a = p.parse_args()
    if a.date:
        try:
            datetime.strptime(a.date, "%Y-%m-%d")
        except ValueError:
            die("--date must be YYYY-MM-DD")
    today = a.date or date.today().isoformat()
    if a.command == "init":
        if Path(a.state).exists():
            die(f"{a.state} already exists; not overwriting. Use another --state path or delete it deliberately")
        if not a.name or a.setting not in ("military", "civilian", "both"):
            die("init needs --name and --setting military|civilian|both")
        d = {"name": clean(a.name), "setting": a.setting, "disease": clean(a.disease or ""), "jurisdiction": clean(a.jurisdiction or ""),
             "created": today, "status": "open", "steps": [{"n": i, "status": "not_started", "note": ""} for i in range(1, 11)],
             "hypotheses": [], "decisions": [], "todo": [], "files": [], "reports": [], "case_definition_history": []}
        save(a.state, d)
        print(f"Created {a.state}. Reminder: no names, addresses, phone numbers or other identifiers in this file.")
        return
    d = load(a.state)
    if a.command == "show":
        show(d)
        return
    if a.command == "step":
        if not a.n or not 1 <= a.n <= 10 or a.status not in ("not_started", "in_progress", "done", "skipped"):
            die("step needs --n 1..10 and --status not_started|in_progress|done|skipped")
        s = d["steps"][a.n - 1]
        s["status"] = a.status
        if a.note is not None:
            s["note"] = clean(a.note)
    elif a.command == "casedef":
        if not a.text or not a.source:
            die("casedef needs --text and --source (the file or document the definition comes from)")
        if d.get("case_definition"):
            old = dict(d["case_definition"])
            old["replaced_on"] = today
            d["case_definition_history"].append(old)
        d["case_definition"] = {"text": clean(a.text), "source": clean(a.source), "set_on": today, "why": clean(a.why or "")}
    elif a.command == "counts":
        if None in (a.confirmed, a.probable, a.suspect):
            die("counts needs --confirmed, --probable and --suspect (use 0 where none)")
        d["counts"] = {"confirmed": a.confirmed, "probable": a.probable, "suspect": a.suspect, "source": clean(a.source or ""), "as_of": getattr(a, "as_of") or today}
    elif a.command == "hypothesis":
        if a.id:
            h = next((x for x in d["hypotheses"] if x["id"] == a.id), None)
            if not h:
                die(f"no hypothesis #{a.id}")
            if a.status:
                h["status"] = a.status
            if a.evidence:
                h["evidence"] = clean(a.evidence)
        else:
            if not a.text:
                die("hypothesis needs --text (or --id to update one)")
            d["hypotheses"].append({"id": nid(d["hypotheses"]), "text": clean(a.text), "status": a.status or "open", "evidence": clean(a.evidence or "")})
    elif a.command == "decision":
        if not a.text or not a.why:
            die("decision needs --text and --why (the reason is the point: it is what a later reader needs)")
        d["decisions"].append({"date": today, "text": clean(a.text), "why": clean(a.why), "step": a.step})
    elif a.command == "todo":
        if not a.text:
            die("todo needs --text")
        d["todo"].append({"id": nid(d["todo"]), "text": clean(a.text), "step": a.step, "done": False})
    elif a.command == "done":
        t = next((x for x in d["todo"] if x["id"] == a.id), None)
        if not t:
            die(f"no open item #{a.id}")
        t["done"] = True
    elif a.command == "file":
        if not a.path or not a.purpose:
            die("file needs --path and --purpose")
        d["files"].append({"path": clean(a.path), "purpose": clean(a.purpose)})
    elif a.command == "report":
        if not a.to or not a.how:
            die("report needs --to (an organization or role, not a person's name) and --how")
        d["reports"].append({"when": a.when or today, "to": clean(a.to), "how": clean(a.how), "ref": clean(a.ref or "")})
    elif a.command == "export":
        if not a.out:
            die("export needs --out FILE")
        svg = ""
        if a.curve:
            try:
                svg = Path(a.curve).read_text(encoding="utf-8")
            except OSError as e:
                die(f"cannot read {a.curve}: {e}")
            if "<svg" not in svg:
                die(f"{a.curve} does not look like an SVG file")
        if a.report_date:
            try:
                datetime.strptime(a.report_date, "%Y-%m-%d")
            except ValueError:
                die("--report-date must be YYYY-MM-DD")
            REPORT_DATE[0] = a.report_date
        text = render_md(d, a.audience) if a.format == "md" else render_html(d, a.audience, svg)
        Path(a.out).write_text(text, encoding="utf-8")
        print(f"Wrote {a.out} ({a.audience} version). Read it before sharing: it contains only what was put in the state file, and the bottom line is only as current as the last update.")
        return
    elif a.command == "set":
        if a.key not in ("setting", "disease", "jurisdiction", "lead", "status", "bluf", "next_update") or a.value is None:
            die("set needs --key setting|disease|jurisdiction|lead|status|bluf|next_update and --value")
        if a.key == "setting" and a.value not in ("military", "civilian", "both"):
            die("setting must be military, civilian or both")
        d[a.key] = clean(a.value)
    save(a.state, d)
    print(f"Saved {a.state}.")


if __name__ == "__main__":
    main()
