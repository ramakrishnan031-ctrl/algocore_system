#!/usr/bin/env python3
"""A11 step 10, drafting helper, l19: the evidence index (record section 25).
Run: python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l19_evidence.py
Inputs: inputs/COMMITTED_PINS.tsv and inputs/PROVENANCE_PINS.tsv (as written); the drafting helper's own scripts in
draft/work/ and raw files in draft/raw/ (SHA-256 computed here).
Method:
- Committed files: every row of COMMITTED_PINS.tsv (path, SHA-256 of "git show 10a51ac:path", last commit), shown
  with the file name, the SHA-256's first 8 characters and the last commit as the pins file writes it.
- Scripts: every draft/work/*.py except this one, in name order: its SHA-256; the exact command; the input commit; its
  inputs: the lib keys it reads (lines_of / sha_of / P[...]), with each key's pinned SHA-256 (first 8), the helper
  modules it imports (their keys counted), and fixed names it opens (the pins files, the step-10 notes, the record,
  the raw files); its raw output file (write_raw), with that file's SHA-256, its line count and its table blocks with
  their data rows. Two outputs are not hashed here: L95_insert.txt (it changes when this index is inserted) and this
  script's own L19_evidence.txt; both are hashed in the hand-back.
- Working material: every row of PROVENANCE_PINS.tsv (file name, SHA-256 first 8).
Units: committed files; scripts; working-material files.
Output: raw/L19_evidence.txt with tables L19_FILES, L19_SCRIPTS and L19_WORKING.
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402

WORK = os.path.join(lib.F, "draft", "work")
SELF = "l19_evidence.py"
NOT_HASHED = {"L95_insert.txt", "L19_evidence.txt", "L99_selfcheck.txt"}


def sha_file(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def keys_of(src):
    ks = set(re.findall(r"lib\.(?:lines_of|sha_of)\(\"([A-Z]+)\"\)", src))
    ks |= set(re.findall(r"lib\.P\[\"([A-Z]+)\"\]", src))
    return ks


def main():
    pins = []
    with open(os.path.join(lib.F, "inputs", "COMMITTED_PINS.tsv"), encoding="utf-8") as f:
        for line in f:
            if line.strip() and not line.startswith("#"):
                pins.append(line.rstrip("\n").split("\t"))
    pin_of = {p[0]: p[1] for p in pins}
    out = ["L19 evidence index (inputs pinned at %s)" % lib.COMMIT, ""]
    out.append("BEGIN TABLE L19_FILES")
    out.append("| Committed file (path under the repository) | SHA-256, first 8 | Last commit (as pinned) |")
    out.append("|---|---|---|")
    for p in pins:
        out.append("| %s | %s | %s |" % (p[0], p[1][:8], p[3] if len(p) > 3 else "-"))
    out.append("END TABLE L19_FILES")
    out.append("committed files pinned: %d" % len(pins))
    out.append("")
    srcs = {}
    for n in sorted(os.listdir(WORK)):
        if n.endswith(".py"):
            with open(os.path.join(WORK, n), encoding="utf-8") as f:
                srcs[n] = f.read()
    out.append("BEGIN TABLE L19_SCRIPTS")
    out.append("| Script | SHA-256 | Exact command | Input commit | Inputs (pinned SHA-256, first 8) | Raw output file "
               "(SHA-256) | Output count |")
    out.append("|---|---|---|---|---|---|---|")
    nsc = 0
    for n, src in srcs.items():
        if n == SELF:
            continue
        nsc += 1
        ks = keys_of(src)
        mods = sorted(set(re.findall(r"^import (l\d\d_[a-z0-9_]+)", src, re.M)))
        ins =["%s (%s)" % (k, pin_of.get(lib.P[k], "?")[:8]) for k in sorted(ks) if k in lib.P]
        if "COMMITTED_PINS" in src:
            ins.append("inputs/COMMITTED_PINS.tsv")
        if "PROVENANCE_PINS" in src:
            ins.append("inputs/PROVENANCE_PINS.tsv")
        if "A11_STEP10_NOTES_AUDIT_CORRECTION_CANDIDATES" in src:
            ins.append("Claude's step-10 notes (working material, b3740945)")
        if "35a0516" in src:
            ins.append("the AUDIT at 35a0516 (compared)")
        if "A11_RECONCILED_TOPIC_RECORD" in src:
            ins.append("the record (draft)")
        if n == "l95_insert.py":
            ins.append("draft/raw/*.txt")
        if n == "l01_cache.py":
            ins.append("all %d pinned files" % len(pins))
        if mods:
            ins.append("imports " + ", ".join(m + ".py" for m in mods) + " (functions only; the files are read here)")
        m = re.search(r"write_raw\(\"([A-Za-z0-9_]+\.txt)\"", src)
        raw = m.group(1) if m else None
        if raw is None:
            m2 = re.search(r"\"(L\d\d_[A-Za-z0-9_]+\.txt)\"", src)
            raw = m2.group(1) if m2 else None
        if raw and raw not in NOT_HASHED and os.path.exists(os.path.join(lib.RAW, raw)):
            rp = os.path.join(lib.RAW, raw)
            with open(rp, encoding="utf-8") as f:
                content = f.read()
            rl = content.split("\n")
            blocks = []
            cur = None
            cnt = 0
            for l in rl:
                if l.startswith("BEGIN TABLE "):
                    cur = l[12:].strip()
                    cnt = 0
                elif l.startswith("END TABLE ") and cur:
                    blocks.append("%s %d" % (cur, max(cnt - 2, 0)))
                    cur = None
                elif cur and l.startswith("|"):
                    cnt += 1
            rawcell = "raw/%s (%s)" % (raw, sha_file(rp))
            outc = "lines %d; tables %d%s" % (content.count("\n"), len(blocks),
                                              (" (data rows: " + "; ".join(blocks) + ")") if blocks else "")
        elif raw in NOT_HASHED:
            rawcell = "raw/%s (hashed in the hand-back)" % raw
            outc = "see the hand-back"
        else:
            rawcell = "none (a module)"
            outc = "-"
        out.append("| %s | %s | python3 -I -B %s | %s | %s | %s | %s |" % (
            n, sha_file(os.path.join(WORK, n)), os.path.join(WORK, n) if n != "lib.py" else "(imported, not run)",
            lib.COMMIT[:7], "; ".join(ins) or "-", rawcell, outc))
    out.append("END TABLE L19_SCRIPTS")
    out.append("scripts listed: %d (this script, l19_evidence.py, not listed: its own output holds this table)" % nsc)
    out.append("")
    out.append("BEGIN TABLE L19_WORKING")
    out.append("| Working material (not committed; D-17) | SHA-256, first 8 |")
    out.append("|---|---|")
    with open(os.path.join(lib.F, "inputs", "PROVENANCE_PINS.tsv"), encoding="utf-8") as f:
        for line in f:
            if line.strip() and not line.startswith("#"):
                c = line.rstrip("\n").split("\t")
                out.append("| %s | %s |" % (os.path.basename(c[0]), c[1][:8]))
    out.append("END TABLE L19_WORKING")
    lib.write_raw("L19_evidence.txt", out)


if __name__ == "__main__":
    main()
