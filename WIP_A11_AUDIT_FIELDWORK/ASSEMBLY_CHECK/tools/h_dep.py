"""Records whose "Depends on" names P7-S129, P7-S130 or P7-S132 against the IDs listed in AUDIT 12.2 and 12.3.
Usage: python3 -I -B h_dep.py
"""
import json
import re

F = "/home/user/a11_audit_fieldwork"
A = open(F + "/ASSEMBLY/A11_AUDIT_2026-12-16.md", encoding="utf-8").read().split("\n")
R = json.load(open(F + "/ASSEMBLY_CHECK/tools/out/records.json", encoding="utf-8"))
RID = r"\b(?:FP|RQ|SB|XF|GT|SH|LC)-\d\d\b"


def main():
    dep = {}
    for part, d in R.items():
        for kind, lst in d.items():
            if not isinstance(lst, list):
                continue
            for r in lst:
                if not isinstance(r, dict) or "line" not in r:
                    continue
                i = r["line"] - 1
                if A[i].startswith("#####"):
                    j = i + 1
                    while j < len(A) and not re.match(r"^#{2,5} ", A[j]):
                        j += 1
                    t = "\n".join(A[i:j])
                    m = re.search(r"Depends on:?\**:?(.*?)(?:\n- \*{0,2}Rama|\Z)", t, re.S)
                    field = m.group(1) if m else ""
                else:
                    t = A[i]
                    field = t if re.search(r"Depends on", t) else ""
                f2 = re.sub(r"Draft wording: «.*?»", "", field, flags=re.S)
                items = sorted(set(re.findall(r"P7-S1(?:29|30|32)", f2)))
                if items:
                    dep[r["id"]] = (items, r["line"])
    s2 = next(i for i, l in enumerate(A) if l.startswith("### 12.2 "))
    s3 = next(i for i, l in enumerate(A) if l.startswith("### 12.3 "))
    s4 = next(i for i, l in enumerate(A) if l.startswith("### 12.4 "))
    in2 = set(re.findall(RID, "\n".join(A[s2:s3])))
    in3 = set(re.findall(RID, "\n".join(A[s3:s4])))
    print("records with a Depends-on naming the three:", len(dep))
    print("listed in 12.2:", len(in2), "in 12.3:", len(in3), "in both:", sorted(in2 & in3))
    print("dependent records in neither 12.2 nor 12.3:", sorted(k for k in dep if k not in in2 | in3))
    print("IDs in 12.2/12.3 without such a Depends-on:", sorted(x for x in (in2 | in3) if x not in dep))


if __name__ == "__main__":
    main()
