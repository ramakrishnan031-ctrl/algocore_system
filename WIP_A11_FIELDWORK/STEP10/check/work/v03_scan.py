#!/usr/bin/env python3
"""V03 helper (check R3): list every number in the record that may be a count (prose lines and table cells), with
its line and context, leaving out line numbers, section numbers, dates, times, IDs, commits and similar tokens.
Raw output: check/raw/V03_scan.txt. Used to build the count list that v03_counts.py verifies.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

SKIP_BEFORE = re.compile(r"(?:\blines?|\bL|\bline|\bsection|\bsections|\bstep|\bsteps|\bDocument|\bDocuments|\bRevision|"
                         r"\bRound|\bRounds|\bpart|\bitem|\bitems|\brow|\brows|\bpoint|\bQ|\bcard|\bcards|\bversion|"
                         r"\bAU|\bP|\bD|\bR|\bS|\bT|\bTG|\bB|\bC|\bN|\bRS|\bIC|\bIS|\bA|\bH|\bE|\bF|\bG)\s*[-]?$")
TOKEN = re.compile(r"(?<![\w.\-/:#])(\d{1,4})(?![\w.\-/:]|\.\d)")


def main():
    R = lib.record_lines()
    out = ["V03 SCAN - candidate counts in the record (prose and table cells); line, number, context"]
    n = 0
    for i, ln in enumerate(R, 1):
        text = ln
        for m in TOKEN.finditer(text):
            before = text[max(0, m.start() - 14):m.start()]
            if SKIP_BEFORE.search(before):
                continue
            ctx = lib.excerpt(text, m.start() - 60, m.end() + 50).replace("\t", " ")
            # dates such as 21-Dec-2026, times 09:11, years
            if re.match(r"\d{1,2}-[A-Z][a-z]{2}-\d{4}", text[m.start():m.start() + 11]):
                continue
            num = int(m.group(1))
            if 1990 <= num <= 2100:
                continue
            n += 1
            out.append("%d\t%s\t%s" % (i, m.group(1), ctx))
    out.append("candidates: %d" % n)
    h = lib.write_raw("V03_scan.txt", out)
    print("V03 scan: %d candidates, SHA-256 %s" % (n, h))


if __name__ == "__main__":
    main()
