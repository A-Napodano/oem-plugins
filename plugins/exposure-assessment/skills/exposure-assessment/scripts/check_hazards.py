#!/usr/bin/env python3
"""Audit the hazard reference files. Standard library only.

Checks that every file parses, has the audit fields, cites only sources it
defines and agrees with index.json, then reports entries due for recheck.
Exit codes: 0 clean, 1 structural errors, 2 stale entries only.
"""
import argparse
import datetime
import json
import sys
from pathlib import Path

DEFAULT_DIR = Path(__file__).resolve().parent.parent / "references" / "hazards"
REQUIRED = ("id", "name", "last_updated", "review_status", "cas", "sources", "gaps", "change_log")


def cited(node):
    """Yield every source key cited anywhere under node."""
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "source":
                yield from value if isinstance(value, list) else [value]
            elif key != "sources":
                yield from cited(value)
    elif isinstance(node, list):
        for item in node:
            yield from cited(item)


def cas_ok(number):
    """Validate the CAS check digit."""
    digits = number.replace("-", "")
    if not digits.isdigit() or len(digits) < 5:
        return False
    total = sum(i * int(d) for i, d in enumerate(reversed(digits[:-1]), 1))
    return total % 10 == int(digits[-1])


def check(folder, today, max_age):
    errors, stale = [], []
    index = {h["id"]: h for h in json.loads((folder / "index.json").read_text())["hazards"]}
    seen = set()
    for path in sorted(folder.glob("*.json")):
        if path.name == "index.json" or path.name.endswith(".local.json"):
            continue
        try:
            data = json.loads(path.read_text())
        except ValueError as exc:
            errors.append(f"{path.name}: not valid JSON ({exc})")
            continue
        missing = [f for f in REQUIRED if f not in data]
        if missing:
            errors.append(f"{path.name}: missing {', '.join(missing)}")
            continue
        seen.add(data["id"])
        listed = index.get(data["id"])
        if not listed or listed["file"] != path.name:
            errors.append(f"{path.name}: not listed correctly in index.json")
        elif listed["last_updated"] != data["last_updated"]:
            errors.append(f"{path.name}: last_updated differs from index.json")
        for key in sorted(set(cited(data)) - set(data["sources"])):
            errors.append(f"{path.name}: undefined source '{key}'")
        for item in data["cas"]:
            if not cas_ok(item["number"]):
                errors.append(f"{path.name}: bad CAS number {item['number']}")
        dates = [("entry", data["last_updated"])]
        dates += [(f"source '{k}'", s["checked"]) for k, s in data["sources"].items()]
        for label, text in dates:
            age = (today - datetime.date.fromisoformat(text)).days
            if age > max_age:
                stale.append(f"{path.name}: {label} last checked {text} ({age} days ago)")
    errors += [f"index.json: no file for '{i}'" for i in sorted(set(index) - seen)]
    return errors, stale


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("folder", nargs="?", type=Path, default=DEFAULT_DIR)
    parser.add_argument("--max-age-days", type=int, default=365)
    parser.add_argument("--today", type=datetime.date.fromisoformat, default=datetime.date.today())
    args = parser.parse_args()
    errors, stale = check(args.folder, args.today, args.max_age_days)
    for line in errors:
        print("ERROR", line)
    for line in stale:
        print("STALE", line)
    print(f"{len(errors)} errors, {len(stale)} stale")
    return 1 if errors else 2 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
