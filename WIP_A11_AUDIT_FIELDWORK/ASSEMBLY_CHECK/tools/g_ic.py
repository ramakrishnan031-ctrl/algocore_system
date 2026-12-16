"""Check IS-file section 3 (IC rows) against the assembled AUDIT records; list records that state a conflict but have no IC row.
Usage: python3 -I -B g_ic.py
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g_check as G  # noqa: E402

AUDIT = G.F + "/ASSEMBLY/A11_AUDIT_2026-12-16.md"
OUT = G.F + "/ASSEMBLY_CHECK/tools/out"


def record_texts():
    lines = open(AUDIT, encoding="utf-8").read().split("\n")
    recs = json.load(open(OUT + "/records.json", encoding="utf-8"))
    texts = {}
    for part, d in recs.items():
        for kind, lst in d.items():
            if not isinstance(lst, list):
                continue
            for r in lst:
                if not isinstance(r, dict) or "line" not in r:
                    continue
                i = r["line"] - 1
                if lines[i].startswith("#####"):
                    j = i + 1
                    while j < len(lines) and not re.match(r"^#{2,5} ", lines[j]):
                        j += 1
                    t = "\n".join(lines[i:j])
                else:
                    t = lines[i]
                texts.setdefault(r["id"], []).append((part, kind, r.get("first", ""), r["line"], t))
    return texts


def main():
    texts = record_texts()
    isrows, mapping, islines = G.parse_is()
    ic = []
    for n, ln in enumerate(islines):
        m = re.match(r"^\| (IC-\d{3}) \|", ln)
        if m:
            ic.append((n + 1, G.split_md(ln)))
    listed = set()
    for lnum, c in ic:
        icn, rec, res, quote, isn = c[0], c[1], c[2], c[3], c[4]
        rid = rec.split()[0]
        listed.add(rid)
        flags = []
        tl = texts.get(rid)
        if not tl:
            print(icn, "L%d" % lnum, rid, "RECORD NOT FOUND")
            continue
        part, kind, first, rline, t = tl[0]
        if len(tl) > 1:
            flags.append("RECORD_TWICE")
        if first != res:
            flags.append("RESULT %s vs record %s" % (res, first))
        q = quote.replace("\\|", "|")
        if re.sub(r"\s+", " ", q) not in re.sub(r"\s+", " ", t):
            flags.append("QUOTE_NOT_IN_RECORD")
        if not re.match(r"^[A-Z#*(\"`]", q):
            flags.append("QUOTE_STARTS_MIDWORD(%s)" % q[:12])
        nums = re.findall(r"IS-\d{3}", isn)
        cited = set(re.findall(r"IS-\d{3}", t))
        miss = [x for x in nums if x not in cited]
        extra = sorted(cited - set(nums))
        if miss:
            flags.append("IS_NOT_IN_RECORD:" + ",".join(miss))
        if extra:
            flags.append("RECORD_CITES_MORE:%d" % len(extra))
        has = bool(re.search(r"conflict", q, re.I))
        if not has:
            flags.append("QUOTE_HAS_NO_CONFLICT_WORD")
        print(icn, "L%d" % lnum, rid, part, kind, "AUDIT L%d" % rline, "; ".join(flags) or "OK")
    print("--- records whose text contains 'conflict' (any form) and have no IC row:")
    for rid, tl in sorted(texts.items()):
        if rid in listed:
            continue
        for part, kind, first, rline, t in tl:
            for m in re.finditer(r"[^.;]{0,90}conflict[^.;]{0,90}", t, re.I):
                s = m.group(0).replace("\n", " ")
                print("  NOIC", rid, part, first, "AUDIT L%d" % rline, "::", s[:200])
                break


if __name__ == "__main__":
    main()
