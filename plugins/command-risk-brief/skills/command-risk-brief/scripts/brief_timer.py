#!/usr/bin/env python3
"""Estimate spoken length of a brief script.

Counts only spoken words: skips markdown headings, header lines starting with
'|' or '#', bracketed text ([DTG], [stage directions]) and code fences.
Reports minutes at slow/normal/fast pace and, with --minutes, a budget check.

Usage: brief_timer.py FILE [--minutes N] [--wpm 140]
       brief_timer.py FILE --memo [--max-words 450]   (count every word, tables included)
       brief_timer.py -          (read from stdin)
"""
import argparse
import re
import sys


def spoken_words(text: str) -> int:
    out = []
    in_fence = False
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or not s or s.startswith(("#", "|")):
            continue
        s = re.sub(r"\[[^\]]*\]", " ", s)   # drop [placeholders / directions]
        out.append(s)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’%.\-/]*", " ".join(out)))


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", help="script file, or - for stdin")
    p.add_argument("--minutes", type=float, help="time budget to check against")
    p.add_argument("--wpm", type=int, default=140, help="normal pace (default 140)")
    p.add_argument("--memo", action="store_true", help="count all words (memo mode); check against --max-words")
    p.add_argument("--max-words", type=int, default=450, help="memo word cap (default 450)")
    a = p.parse_args()

    try:
        text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    except OSError as e:
        print(f"error: cannot read {a.file}: {e}", file=sys.stderr)
        return 2

    if a.memo:
        n = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’%.\-/]*", re.sub(r"[*_#|`>]", " ", text)))
        print(f"memo words: {n} (cap {a.max_words})")
        if n <= a.max_words:
            print("OK: within cap")
            return 0
        print(f"OVER: {n - a.max_words} words over; shrink Background (keep all four SBAR headings), then perceived-risk detail, then secondary actions")
        return 1
    n = spoken_words(text)
    if n == 0:
        print("error: no spoken words found (is the file empty or all headings?)", file=sys.stderr)
        return 2

    slow, fast = int(a.wpm * 0.93), int(a.wpm * 1.07)
    print(f"spoken words: {n}")
    for label, w in (("slow", slow), ("normal", a.wpm), ("fast", fast)):
        print(f"  {label:6} ({w} wpm): {n / w:.1f} min")

    if a.minutes:
        budget = int(a.minutes * a.wpm)
        if n <= budget:
            print(f"OK: within {a.minutes:g} min budget (~{budget} words at {a.wpm} wpm)")
            return 0
        print(f"OVER: {n - budget} words over the {a.minutes:g} min budget (~{budget}); cut, don't speed up")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
