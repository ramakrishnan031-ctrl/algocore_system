"""Compare AUDIT 12.1 and 12.4 quotations with STUDY section 19 (19.1, 19.2, 19.3).
Usage: python3 -I -B h_sec12.py
"""
import re

A = open("/home/user/a11_audit_fieldwork/ASSEMBLY/A11_AUDIT_2026-12-16.md", encoding="utf-8").read().split("\n")
S = open("/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
         "A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/A11_STUDY_2026-12-12.md", encoding="utf-8").read().split("\n")


def span(lines, start, stop):
    s = next(i for i, l in enumerate(lines) if l.startswith(start))
    e = next(i for i in range(s + 1, len(lines)) if re.match(stop, lines[i]))
    return s, e


def quoted(a0, a1):
    return [l[2:] if l.startswith("> ") else ("" if l.strip() == ">" else None) for l in A[a0:a1] if l.startswith(">")]


def main():
    s0, s1 = span(S, "### 19.1 ", r"^### 19\.2 ")
    a0, a1 = span(A, "### 12.1 ", r"^### 12\.2 ")
    st = [l for l in S[s0 + 1:s1]]
    q = quoted(a0, a1)
    print("STUDY 19.1 L%d-L%d (%d lines); AUDIT 12.1 quoted lines %d" % (s0 + 2, s1, len(st), len(q)))
    stj = "\n".join(st).strip("\n")
    qj = "\n".join(q).strip("\n")
    print("12.1 quote equals STUDY 19.1 body exactly:", stj == qj)
    if stj != qj:
        k = 0
        while k < min(len(stj), len(qj)) and stj[k] == qj[k]:
            k += 1
        print("  first difference at", k, "STUDY:", repr(stj[k - 40:k + 60]), "AUDIT:", repr(qj[k - 40:k + 60]))
    # 12.4
    b0, b1 = span(A, "### 12.4 ", r"^## 13\. ")
    q4 = "\n".join(x for x in quoted(b0, b1) if x is not None)
    for h, nxt in (("### 19.2 ", r"^### 19\.3 "), ("### 19.3 ", r"^(## |### 19\.4 )")):
        t0, t1 = span(S, h, nxt)
        body = [l for l in S[t0 + 1:t1] if l.strip()]
        miss = [l for l in body if l.strip() not in q4]
        print("STUDY %s: %d non-empty lines; not found verbatim in 12.4's quotes: %d" % (h.strip("# "), len(body), len(miss)))
        for l in miss[:5]:
            print("   MISSING:", l[:160])


if __name__ == "__main__":
    main()
