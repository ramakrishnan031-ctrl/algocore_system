#!/usr/bin/env python3
"""A11 step 10, drafting helper, l95: puts each script-made table into the record unchanged, and verifies them.
A line of the record that is exactly "{{TABLE:<NAME>}}" is replaced by the lines between "BEGIN TABLE <NAME>" and
"END TABLE <NAME>" of the one raw file in draft/raw/ that holds that block (the block's lines unchanged).
Then, for every table block of every raw file, it reports whether the block stands in the record verbatim and
contiguous, with its row count and SHA-256. Reads draft/raw/*.txt and the record; writes the record (only when a
placeholder was replaced) and raw/L95_insert.txt. Stops, writing nothing, if a placeholder names no block or a
block name is held by two raw files.
"""
import hashlib
import os
import re
import sys

D = "/home/user/a11_step10_fieldwork/check/repro"
RAW = os.path.join(D, "raw")
REC = os.path.join(D, "A11_RECONCILED_TOPIC_RECORD_2026-12-20.md")
PH = re.compile(r"^\{\{TABLE:([A-Z0-9_]+)\}\}$")


def blocks():
    found = {}
    for name in sorted(os.listdir(RAW)):
        if not name.endswith(".txt") or name == "L95_insert.txt":
            continue
        with open(os.path.join(RAW, name), encoding="utf-8") as fh:
            lines = fh.read().split("\n")
        cur, buf = None, []
        for ln in lines:
            m = re.match(r"^BEGIN TABLE ([A-Z0-9_]+)$", ln)
            if m:
                cur, buf = m.group(1), []
                continue
            if cur and ln == "END TABLE %s" % cur:
                if cur in found:
                    raise SystemExit("STOP: block %s in two raw files (%s, %s)" % (cur, found[cur][0], name))
                found[cur] = (name, buf)
                cur = None
                continue
            if cur:
                buf.append(ln)
    return found


def main():
    bl = blocks()
    with open(REC, encoding="utf-8") as fh:
        rec = fh.read().split("\n")
    out_rec, replaced = [], []
    for ln in rec:
        m = PH.match(ln)
        if m:
            nm = m.group(1)
            if nm not in bl:
                raise SystemExit("STOP: placeholder names no block: %s" % nm)
            out_rec.extend(bl[nm][1])
            replaced.append(nm)
        else:
            out_rec.append(ln)
    if replaced:
        with open(REC, "w", encoding="utf-8") as fh:
            fh.write("\n".join(out_rec))
    text = "\n".join(out_rec)
    rep = ["L95 insert: script-made tables in the record (verbatim and contiguous)",
           "record: draft/A11_RECONCILED_TOPIC_RECORD_2026-12-20.md", ""]
    present = 0
    for nm in sorted(bl):
        src, body = bl[nm]
        blk = "\n".join(body)
        sha = hashlib.sha256(blk.encode("utf-8")).hexdigest()
        rows = sum(1 for x in body if x.startswith("|") and not re.match(r"^\|[-| ]+\|$", x)) - 1
        ok = ("\n" + blk + "\n") in ("\n" + text + "\n")
        present += 1 if ok else 0
        rep.append("%s | %s | data rows %d | SHA-256 %s | in record: %s" % (nm, src, rows, sha, "YES" if ok else
                                                                              "NO"))
    left = [ln for ln in out_rec if PH.match(ln)]
    rep.append("")
    rep.append("blocks in raw files: %d; in the record verbatim: %d; placeholders left: %d" % (len(bl), present,
                                                                                             len(left)))
    with open(os.path.join(RAW, "L95_insert.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(rep) + "\n")
    print("replaced this run: %s" % (", ".join(replaced) if replaced else "none"))
    print(rep[-1])


if __name__ == "__main__":
    sys.exit(main())
