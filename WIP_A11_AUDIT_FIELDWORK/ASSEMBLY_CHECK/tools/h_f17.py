"""AUDIT 12.4: the F-17 allocation notes P4-S191, P4-S193 and P5-S121 against the STUDY evidence files at the line named.
Usage: python3 -I -B h_f17.py
"""
import re

A = open("/home/user/a11_audit_fieldwork/ASSEMBLY/A11_AUDIT_2026-12-16.md", encoding="utf-8").read().split("\n")
D = ("/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
     "A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/")


def main():
    s = next(i for i, l in enumerate(A) if l.startswith("### 12.4 "))
    e = next(i for i in range(s, len(A)) if A[i].startswith("## 13. "))
    for i in range(s, e):
        m = re.match(r"^(P\d-S\d{3}) \((evidence/[\w.\-]+\.md), line (\d+)\):$", A[i])
        if not m:
            continue
        sid, f, ln = m.group(1), m.group(2), int(m.group(3))
        q = []
        j = i + 1
        while j < e and not A[j].startswith(">"):
            j += 1
        while j < e and A[j].startswith(">"):
            q.append(A[j][2:] if A[j].startswith("> ") else "")
            j += 1
        src = open(D + f, encoding="utf-8").read().split("\n")
        block = src[ln - 1:ln - 1 + len(q)]
        print(sid, f, "line", ln, "quoted lines", len(q), "equal to the file's lines:", block == q,
              "| file line starts with the ID:", src[ln - 1].lstrip("- ").startswith(sid),
              "| next file line:", repr(src[ln - 1 + len(q)][:40]) if ln - 1 + len(q) < len(src) else "EOF")


if __name__ == "__main__":
    main()
