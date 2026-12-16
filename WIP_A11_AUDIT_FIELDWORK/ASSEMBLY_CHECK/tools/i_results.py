"""Section I: each record's result in its pinned draft (blocks of draft sections 3 and 4 by the first word of their
"Result and classification" field; rows of draft section 4 tables = MATCH) against its result in the assembled AUDIT
(tools/out/records.json from count_records.py). Prints every record whose result or presence differs.
Usage: python3 -I -B i_results.py
"""
import re, json

W = "/home/user/a11_audit_fieldwork/"
DRAFTS = {1: "AU1/A11_AU1_FIRST_PROTECTION_AUDIT_DRAFT.md",
          2: "AU2/A11_AU2_PROTECTION_FAILURE_RETRIES_EMERGENCY_EXIT_AUDIT_DRAFT.md",
          3: "AU3/A11_AU3_SMART_TARGET_BREAKEVEN_SL_BREACH_AUDIT_DRAFT.md",
          4: "AU4/A11_AU4_STRUCTURE_EXITS_EXIT_FILLS_POSITION_CLOSE_AUDIT_DRAFT.md",
          5: "AU5/A11_AU5_CNC_GTT_PROTECTION_AUDIT_DRAFT.md",
          6: "AU6/A11_AU6_SLIPPAGE_AND_SHADOW_RECORDS_AUDIT_DRAFT.md",
          7: "AU7/A11_AU7_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_AUDIT_DRAFT.md"}
PFX = {1: "FP", 2: "RQ", 3: "SB", 4: "XF", 5: "GT", 6: "SH", 7: "LC"}


def first_word(blk):
    rm = re.search(r"Result and classification:?\**:?\s*(.*)", blk)
    if not rm:
        return None
    w = re.sub(r"^[\s*:_«\"(]+", "", rm.group(1))
    return w.split()[0].strip(".,;:()*") if w.split() else None


def draft_results(k):
    lines = open(W + DRAFTS[k], encoding="utf-8").read().split("\n")
    p = PFX[k]
    out = {}
    sec = None
    i = 0
    while i < len(lines):
        l = lines[i]
        m = re.match(r"^## (\d+)\b", l)
        if m:
            sec = int(m.group(1))
        if sec in (3, 4):
            mb = re.match(r"^##### (%s-\d\d) — " % p, l)
            if mb:
                j = i + 1
                while j < len(lines) and not lines[j].startswith("#####") and not re.match(r"^#{2,4} ", lines[j]):
                    j += 1
                fw = first_word("\n".join(lines[i:j]))
                out[mb.group(1)] = ("block%d" % sec, fw if sec == 3 else "MATCH(block4:%s)" % fw)
                i = j
                continue
            if sec == 4:
                mr = re.match(r"^\| (%s-\d\d)\b[^|]*\|" % p, l)
                if mr and mr.group(1) not in out:
                    out[mr.group(1)] = ("row4", "MATCH")
        i += 1
    return out


def main():
    rec = json.load(open(W + "ASSEMBLY_CHECK/tools/out/records.json", encoding="utf-8"))
    total = 0
    for k in range(1, 8):
        d = draft_results(k)
        a = {}
        for b in rec["AU%d" % k]["blocks3"]:
            a[b["id"]] = ("block3", b["first"])
        for b in rec["AU%d" % k]["blocks4"]:
            a[b["id"]] = ("block4", "MATCH(block4:%s)" % b["first"])
        for r in rec["AU%d" % k]["rows4"]:
            a.setdefault(r["id"], ("row4", "MATCH"))
        norm = lambda v: "MATCH" if v.startswith("MATCH") else v
        diffs = []
        for rid in sorted(set(d) | set(a)):
            dv = d.get(rid)
            av = a.get(rid)
            if dv is None:
                diffs.append("%s: not in draft; AUDIT %s %s" % (rid, av[0], av[1]))
            elif av is None:
                diffs.append("%s: in draft (%s %s); not in AUDIT" % (rid, dv[0], dv[1]))
            elif norm(dv[1]) != norm(av[1]):
                diffs.append("%s: draft %s %s -> AUDIT %s %s" % (rid, dv[0], dv[1], av[0], av[1]))
        total += len(diffs)
        print("AU%d: draft records %d; AUDIT records %d; differences %d" % (k, len(d), len(a), len(diffs)))
        for x in diffs:
            print("   " + x)
    print("total differences", total)


if __name__ == "__main__":
    main()
