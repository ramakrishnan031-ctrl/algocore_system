"""AUDIT 12.2 and 12.3: (1) each quoted "Depends on" cell against the record's own field in the assembled AUDIT;
(2) the IDs of each draft's section 10 against the table "Record IDs named in the draft's section 10".
Usage: python3 -I -B h_sec12b.py
"""
import json
import re

F = "/home/user/a11_audit_fieldwork"
A = open(F + "/ASSEMBLY/A11_AUDIT_2026-12-16.md", encoding="utf-8").read().split("\n")
R = json.load(open(F + "/ASSEMBLY_CHECK/tools/out/records.json", encoding="utf-8"))
DRAFTS = {
    "AU1": "AU1/A11_AU1_FIRST_PROTECTION_AUDIT_DRAFT.md",
    "AU2": "AU2/A11_AU2_PROTECTION_FAILURE_RETRIES_EMERGENCY_EXIT_AUDIT_DRAFT.md",
    "AU3": "AU3/A11_AU3_SMART_TARGET_BREAKEVEN_SL_BREACH_AUDIT_DRAFT.md",
    "AU4": "AU4/A11_AU4_STRUCTURE_EXITS_EXIT_FILLS_POSITION_CLOSE_AUDIT_DRAFT.md",
    "AU5": "AU5/A11_AU5_CNC_GTT_PROTECTION_AUDIT_DRAFT.md",
    "AU6": "AU6/A11_AU6_SLIPPAGE_AND_SHADOW_RECORDS_AUDIT_DRAFT.md",
    "AU7": "AU7/A11_AU7_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_AUDIT_DRAFT.md",
}
RID = r"\b(?:FP|RQ|SB|XF|GT|SH|LC)-\d\d\b"


def split_md(l):
    out, cur, i, tick = [], "", 0, False
    s = l.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    while i < len(s):
        ch = s[i]
        if ch == "\\" and i + 1 < len(s) and s[i + 1] == "|":
            cur += "\\|"
            i += 2
            continue
        if ch == "`":
            tick = not tick
        if ch == "|" and not tick:
            out.append(cur.strip())
            cur = ""
        else:
            cur += ch
        i += 1
    out.append(cur.strip())
    return out


def record_line(rid):
    for part, d in R.items():
        for kind, lst in d.items():
            if isinstance(lst, list):
                for r in lst:
                    if isinstance(r, dict) and r.get("id") == rid and "line" in r:
                        return r["line"] - 1
    return None


def field(rid):
    i = record_line(rid)
    if i is None:
        return None, None
    if A[i].startswith("#####"):
        j = i + 1
        while j < len(A) and not re.match(r"^#{2,5} ", A[j]):
            j += 1
        for k in range(i, j):
            m = re.match(r"^- \**Depends on:?\**:? ?(.*)$", A[k])
            if m:
                txt = m.group(1).strip()
                q = k + 1
                while q < j and A[q].strip() and not A[q].startswith("- ") and not A[q].startswith("#"):
                    txt += " " + A[q].strip()
                    q += 1
                return txt, k + 1
        return "", None
    return A[i], i + 1


def main():
    s2 = next(i for i, l in enumerate(A) if l.startswith("### 12.2 "))
    s4 = next(i for i, l in enumerate(A) if l.startswith("### 12.4 "))
    bad = 0
    n = 0
    for i in range(s2, s4):
        l = A[i]
        if not l.startswith("| ") or l.startswith("|---") or l.startswith("| Record") or l.startswith("| Item") or l.startswith("| Part"):
            continue
        c = split_md(l)
        if not re.match(RID + "$", c[0]):
            continue
        rid, quote = c[0], c[-1]
        f, ln = field(rid)
        n += 1
        if f is None:
            print("NO RECORD", rid)
            bad += 1
            continue
        if A[record_line(rid)].startswith("#####"):
            ok = (quote == f) or (quote.rstrip(".") == f.rstrip(".")) or f.startswith(quote.rstrip(".") + " (corrected at") \
                or f.startswith(quote + " (corrected at")
        else:
            ok = quote.replace("\\|", "/") in f.replace("\\|", "/")
        if not ok:
            bad += 1
            print("DIFF %s AUDIT L%d cell: %r\n      record L%s field: %r" % (rid, i + 1, quote[:300], ln, (f or "")[:300]))
    print("cells tested:", n, "differing:", bad)
    # drafts' section 10
    t0 = next(i for i in range(s2, s4) if A[i].startswith("| Part | Record IDs named in the draft's section 10"))
    for i in range(t0 + 2, s4):
        if not A[i].startswith("| AU"):
            break
        c = split_md(A[i])
        part = c[0]
        t = open(F + "/" + DRAFTS[part], encoding="utf-8").read().split("\n")
        a = next(k for k, l in enumerate(t) if re.match(r"^## 10\b", l))
        b = next(k for k in range(a + 1, len(t)) if re.match(r"^## 11\b", t[k]))
        ids = []
        for x in re.findall(RID, "\n".join(t[a:b])):
            if x not in ids:
                ids.append(x)
        listed = re.findall(RID, c[1])
        print(part, "draft section 10 L%d-L%d IDs:" % (a + 1, b), ",".join(ids) or "none", "| equal to the table's list:", ids == listed, "| same set:", set(ids) == set(listed))


if __name__ == "__main__":
    main()
