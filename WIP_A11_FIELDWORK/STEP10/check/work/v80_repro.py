#!/usr/bin/env python3
"""V80 (part B, check R10): copies of the drafting helper's scripts, changed only in the path constants that make a
script write under draft/.

Own code. Reads draft/work/*.py (not work/cache/) and the record. Writes:
- check/repro/work/<name>.py for every file of draft/work/: a copy with only the changes listed below;
- check/repro/A11_RECONCILED_TOPIC_RECORD_2026-12-20.md: a copy of the record, because l95_insert.py can change the
  record in place (it replaces "{{TABLE:<NAME>}}" lines); its copy works on this copy;
- check/raw/V80_repro_changes.txt: the exact changes (file, line, before, after); then every line of the copies that
  runs a process, opens a file for writing, makes a folder or names draft/, so that each write can be seen to stay
  under check/repro/ and each remaining draft/ path to be a read.
The changes: (1) in every script that imports lib, the folder put first on sys.path (the copies must import the
copies, not draft/work/lib.py, whose RAW is draft/raw); (2) lib.py's RAW (write_raw's folder); (3) l00_pins.py's OUT;
(4) l01_cache.py's CACHE and OUT; (5) l95_insert.py's D (its RAW and REC follow from it); (6) l99_selfcheck.py's WORK
(the folder whose scripts it runs again, each writing its raw file; CACHE follows from it). Nothing else changes.
Stops, writing no copy, if a change does not apply exactly once, on a whole line, where it is expected.
The copies are run by hand, one after the other, in the drafting helper's order; work/v80_compare.py compares.
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

SRC = os.path.join(lib.DRAFT, "work")
REPRO = os.path.join(lib.CHECK, "repro")
DST = os.path.join(REPRO, "work")
REC_NAME = os.path.basename(lib.RECORD)
FW = "/home/user/a11_step10_fieldwork"
PATH_OLD = 'sys.path.insert(0, "%s/draft/work")' % FW
PATH_NEW = 'sys.path.insert(0, "%s/check/repro/work")' % FW
SPECIAL = {
    "lib.py": [('RAW = os.path.join(F, "draft", "raw")',
                'RAW = os.path.join(F, "check", "repro", "raw")')],
    "l00_pins.py": [('OUT = os.path.join(F, "draft", "raw", "L00_pins.txt")',
                     'OUT = os.path.join(F, "check", "repro", "raw", "L00_pins.txt")')],
    "l01_cache.py": [('CACHE = os.path.join(F, "draft", "work", "cache")',
                      'CACHE = os.path.join(F, "check", "repro", "work", "cache")'),
                     ('OUT = os.path.join(F, "draft", "raw", "L01_cache.txt")',
                      'OUT = os.path.join(F, "check", "repro", "raw", "L01_cache.txt")')],
    "l95_insert.py": [('D = "%s/draft"' % FW,
                       'D = "%s/check/repro"' % FW)],
    "l99_selfcheck.py": [('WORK = os.path.join(DRAFT, "work")',
                          'WORK = os.path.join(lib.F, "check", "repro", "work")')],
}
SIDE = re.compile(r"subprocess\.run\(|os\.system|os\.remove|os\.unlink|os\.rename|shutil|rmtree|os\.makedirs|"
                  r"open\(.*[\"'](?:w|wb|a|ab|x|r\+|w\+)[\"']|\"draft\"|/draft\b|socket|urllib|http|\bgit\(\"")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    out = ["V80 COPIES OF THE DRAFTING HELPER'S SCRIPTS - part B (step10-checker, own script)",
           "source: draft/work/ (not work/cache/); copies: check/repro/work/; record copy: check/repro/%s" % REC_NAME,
           ""]
    names = sorted(f for f in os.listdir(SRC) if os.path.isfile(os.path.join(SRC, f)))
    others = sorted(f for f in os.listdir(SRC) if not os.path.isfile(os.path.join(SRC, f)))
    out.append("files in draft/work/: %d (%s); folders not copied: %s" % (len(names), ", ".join(names), others))
    copies, changes, problems = {}, [], []
    for n in names:
        with open(os.path.join(SRC, n), "rb") as f:
            b = f.read()
        text = b.decode("utf-8")
        L = text.split("\n")
        wanted = list(SPECIAL.get(n, []))
        if PATH_OLD in text:
            wanted.append((PATH_OLD, PATH_NEW))
        for old, new in wanted:
            hits = [i for i, x in enumerate(L) if x == old]
            if len(hits) != 1:
                problems.append("%s: %r found on %d whole lines" % (n, old, len(hits)))
                continue
            L[hits[0]] = new
            changes.append((n, hits[0] + 1, old, new))
        for i, x in enumerate(L):
            if x.strip() == PATH_OLD or (x.strip().startswith("sys.path.insert") and "draft" in x):
                problems.append("%s line %d: a draft/ import path is left" % (n, i + 1))
        nb = "\n".join(L).encode("utf-8")
        copies[n] = (b, nb)
    if problems:
        out.append("STOP: %s" % problems)
        h = lib.write_raw("V80_repro_changes.txt", out)
        print("V80: STOPPED, no copy written; %s" % problems)
        print("V80: written; SHA-256 %s" % h)
        return 1
    os.makedirs(DST, exist_ok=True)
    for n, (b, nb) in copies.items():
        with open(os.path.join(DST, n), "wb") as f:
            f.write(nb)
    with open(lib.RECORD, "rb") as f:
        rb = f.read()
    if sha(rb) != lib.RECORD_SHA:
        raise SystemExit("record SHA-256 differs from the one checked at the start")
    with open(os.path.join(REPRO, REC_NAME), "wb") as f:
        f.write(rb)
    out.append("record copied: %s (%d bytes, SHA-256 %s)" % (REC_NAME, len(rb), sha(rb)))
    out.append("")
    out.append("CHANGES (file | line | before | after): %d" % len(changes))
    for n, ln, old, new in changes:
        out.append("%s | %d | %s | %s" % (n, ln, old, new))
    out.append("")
    out.append("COPIES (file | SHA-256 of the original | SHA-256 of the copy | lines changed)")
    for n in names:
        b, nb = copies[n]
        out.append("%s | %s | %s | %d" % (n, sha(b), sha(nb), len([c for c in changes if c[0] == n])))
    out.append("")
    out.append("LINES OF THE COPIES THAT RUN A PROCESS, WRITE, MAKE A FOLDER OR NAME draft/ (file | line | text)")
    for n in names:
        L = copies[n][1].decode("utf-8").split("\n")
        in_doc = False
        for i, x in enumerate(L, 1):
            q = x.count('"""')
            starts_doc = in_doc or (q >= 1 and x.strip().startswith('"""'))
            if SIDE.search(x) and not starts_doc and not x.strip().startswith("#"):
                out.append("%s | %d | %s" % (n, i, lib.safe(x.strip())[:150]))
            if q % 2 == 1:
                in_doc = not in_doc
    h = lib.write_raw("V80_repro_changes.txt", out)
    print("V80: %d copies and the record copy written; %d changes; SHA-256 of V80_repro_changes.txt %s" % (
        len(copies), len(changes), h))
    return 0


if __name__ == "__main__":
    sys.exit(main())
