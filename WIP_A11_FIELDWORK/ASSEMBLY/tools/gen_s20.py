#!/usr/bin/env python3
"""Write tools/blocks/study_s20.md: the evidence index (the nine evidence files: content, statement ranges and counts
by script, line counts and SHA-256 at assembly). Usage: python3 -I -B gen_s20.py"""
import hashlib
import re

A = "/home/user/a11_fieldwork/ASSEMBLY"
EV = A + "/evidence/"
FILES = [
    ("P1", "A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md",
     "P1: handoff receipt and first protection (STUDY section 3)"),
    ("P2", "A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md",
     "P2: protection failure, the TGT and exit retries, the emergency exit (section 4)"),
    ("P3", "A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md",
     "P3: smart target, breakeven and SL breach; BC-01 at P3-S033 (section 5)"),
    ("P4", "A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md",
     "P4: structure exits, exit-leg events, exit fills and the close; BC-02 at P4-S145 (section 6)"),
    ("P5", "A11_CNC_GTT_PROTECTION_2026-12-12.md", "P5: CNC GTT protection (section 7)"),
    ("P6", "A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md", "P6: slippage and shadow records (section 8)"),
    ("P7", "A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md",
     "P7: the cross-part synthesis, configuration, threads, restart, errors, boundary map, inherited items (P7 side), "
     "UNKNOWNs, AUDIT points and scope questions (sections 9 to 14, 17 to 19)"),
    ("INV", "A11_SOURCE_FILE_INVENTORY_2026-12-12.md",
     "the 107 legacy files cited (9 A11 paths, 98 others), the FH rows, coverage matrices A (140 functions) and B "
     "(38 FH rows)"),
    ("HO", "A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md",
     "the ledger's 100 L1 items, 9 L2 items, 54 M1 records, 6 M2 pointers and 25 L4 entries, with the A11-side "
     "dispositions (section 15)"),
]


def rng(ids, pfx):
    nums = sorted(int(x[len(pfx):]) for x in ids if x.startswith(pfx))
    if not nums:
        return None, 0
    w = 3 if pfx.endswith("S") else 2
    return "%s%0*d to %s%0*d" % (pfx, w, nums[0], pfx, w, nums[-1]), len(nums)


rows = []
tot_s = tot_m = 0
for code, name, content in FILES:
    raw = open(EV + name, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    text = raw.decode("utf-8")
    nl = text.count("\n")
    if code.startswith("P"):
        ids = set(re.findall(r"^- (%s-[SM]\d{2,3})\b" % code, text, re.M))
        rs, ns = rng(ids, code + "-S")
        rm, nm = rng(ids, code + "-M")
        ms = sorted(x for x in ids if x.startswith(code + "-M"))
        tot_s += ns
        tot_m += nm
        st = "%s (%d) + %s (%d) = %d" % (rs, ns, ", ".join(ms), nm, ns + nm)
        if code == "P3":
            st += "; AUDIT points P3-AP01 to P3-AP29 (section 11.2)"
    elif code == "INV":
        ids = sorted(set(re.findall(r"^- \*\*(INV-S\d\d)\*\*", text, re.M)))
        st = "%s to %s (%d)" % (ids[0], ids[-1], len(ids))
    else:
        st = "no statements of its own; 194 entries (100 + 9 + 54 + 6 + 25) and the 4 L4 (b) entries"
    rows.append("| `%s` | %s | %s | %d | %s |" % (name, content, st, nl, sha))

out = ["## 20. Evidence index", "",
       "The nine evidence files, in `evidence/` beside this STUDY. Statement ranges and counts by script (each ID "
       "counted once at its statement line); lines and SHA-256 as assembled at Round 9.", "",
       "| File | Content | Statements | Lines | SHA-256 |", "|---|---|---|---|---|"] + rows + [
       "",
       "Statement totals: %d draft statements carried (P1 164, P2 210, P3 118, P4 193, P5 123, P6 143, P7 133) and %d "
       "items added at check and adopted at E4 (P1 4, P2 4, P3 5, P4 3, P5 5, P6 3, P7 2): %d. Of the draft "
       "statements, 156 are carried in corrected form (P1 31, P2 17, P3 12, P4 12, P5 20, P6 13, P7 51); P2-M03 "
       "(paper mode) was not adopted (Round 2 record) and is not carried as a statement. Inventory: INV-S01 to "
       "INV-S10." % (tot_s, tot_m, tot_s + tot_m), ""]
open(A + "/tools/blocks/study_s20.md", "w", encoding="utf-8").write("\n".join(out))
print("S", tot_s, "M", tot_m, "TOTAL", tot_s + tot_m)
for r in rows:
    print(r[:160])
