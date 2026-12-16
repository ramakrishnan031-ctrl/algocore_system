"""AUDIT section 14: (1) severity words per part from each block's "Severity or impact" field (draft wording and markers
removed; negated uses not counted), against the lists of 14.2; (2) KNOWN DEFECT wording of each block's result field,
listed by class for reading; (3) the 14.3 outcome kinds under the rule 14.3 states, with the entries that the kind
"cited only (D-49, D-52 D1)" catches, for reading.
Usage: python3 -I -B h_sec14.py
"""
import collections
import json
import re

F = "/home/user/a11_audit_fieldwork"
A = open(F + "/ASSEMBLY/A11_AUDIT_2026-12-16.md", encoding="utf-8").read().split("\n")
R = json.load(open(F + "/ASSEMBLY_CHECK/tools/out/records.json", encoding="utf-8"))
NEG = [r"not minor", r"\"minor\" not used", r"not latent", r"no severity word", r"\"minor\" withdrawn", r"minor\" is not",
       r"not \"minor\"", r"not \"latent\"", r"\"latent\" withdrawn", r"never \"minor\"", r"no \"minor\"", r"no \"latent\""]


def clean(t):
    t = re.sub(r"Draft wording: «.*?»", " ", t, flags=re.S)
    t = re.sub(r"\((?:corrected|added|result changed) at (?:check|resolution):[^()]*(?:\([^()]*\)[^()]*)*\)", " ", t)
    return t


def field(block, name):
    m = re.search(r"^- \**%s[^:\n]*:?\**:?(.*?)(?=^- \**[A-Z][^\n]{0,40}?:|\Z)" % re.escape(name), block, re.S | re.M)
    return m.group(1) if m else ""


def blocks():
    out = []
    for part, d in R.items():
        for kind in ("blocks3", "blocks4"):
            for r in d[kind]:
                i = r["line"] - 1
                j = i + 1
                while j < len(A) and not A[j].startswith("#####") and not re.match(r"^#{2,4} ", A[j]):
                    j += 1
                out.append((part, r["id"], "\n".join(A[i:j])))
    return out


def sev_words(t):
    t = re.sub(r"\s+", " ", clean(t))
    t = re.sub(r"no latent word|\"minor\" not given|\"minor\" not used|minor\" not given", " ", t, flags=re.I)
    for n in NEG:
        t = re.sub(n, " ", t, flags=re.I)
    return ("latent" in t.lower()), bool(re.search(r"\bminor\b", t, re.I))


def main():
    bl = blocks()
    lat = collections.defaultdict(list)
    mnr = collections.defaultdict(list)
    for part, rid, b in bl:
        s = field(b, "Severity or impact")
        la, mi = sev_words(s)
        if la:
            lat[part].append(rid)
        if mi:
            mnr[part].append(rid)
    # the AUDIT's 14.2 lists
    s = next(i for i, l in enumerate(A) if l.startswith("### 14.2 "))
    for l in A[s:s + 20]:
        m = re.match(r"^\| (AU[1-7]) \|", l)
        if not m:
            continue
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        part = m.group(1)
        al = set(re.findall(r"[A-Z]{2}-\d\d", c[6]))
        am = set(re.findall(r"[A-Z]{2}-\d\d", c[7]))
        print("%s latent: AUDIT %d, own %d; only AUDIT %s; only own %s" % (part, len(al), len(lat[part]), sorted(al - set(lat[part])), sorted(set(lat[part]) - al)))
        print("%s minor : AUDIT %d, own %d; only AUDIT %s; only own %s" % (part, len(am), len(mnr[part]), sorted(am - set(mnr[part])), sorted(set(mnr[part]) - am)))
    # KNOWN DEFECT wording per block (result field), cleaned
    cls = collections.defaultdict(lambda: collections.Counter())
    detail = collections.defaultdict(list)
    for part, rid, b in bl:
        t = re.sub(r"\s+", " ", clean(field(b, "Result and classification")))
        tl = t.lower()
        if "known defect" not in tl and "condition" not in tl and "(a)" not in tl:
            k = "no KNOWN DEFECT words"
        elif re.search(r"known defect:? contested|known defect \(provisional\)? ?contested|contested[;,]? none given|known defect[^.;]{0,15}contested", t, re.I):
            k = "contested"
        elif re.search(r"not considered|\(a\) fails? \(no mechanism|\(a\) fails for want", t, re.I):
            k = "not considered"
        elif re.search(r"not given|considered", t, re.I):
            k = "considered, not given"
        else:
            k = "other"
        cls[part][k] += 1
        detail[(part, k)].append(rid)
    for part in sorted(cls):
        print(part, dict(cls[part]))
        for k in ("contested", "other", "no KNOWN DEFECT words"):
            if detail[(part, k)]:
                print("   ", k, ":", ", ".join(detail[(part, k)]))
    # 14.3 kinds
    KINDS = ["disposition in AU", "cited only", "not applicable", "reference only", "stays as recorded", "allocation note",
             "OPEN FOR RAMA", "CORRECTED", "EXTENDED", "NARROWED", "CONFIRMED", "ointer", "read in full", "answered",
             "UNKNOWN", "ISSUE", "MATCH"]
    s22 = next(i for i, l in enumerate(A) if l.startswith("### 2.2 "))
    s210 = next(i for i, l in enumerate(A) if l.startswith("### 2.10 "))
    cnt = collections.defaultdict(collections.Counter)
    for i in range(s22, s210):
        l = A[i]
        if not l.startswith("| ") or l.startswith("|---") or l.startswith("| Key"):
            continue
        c = l.split(" | ")
        key = c[0][2:]
        if not re.match(r"^[A-H]-", key) and not key.startswith("FH-"):
            continue
        sec = "F" if key.startswith("FH-") else key[0]
        for seg in c[3].split(" ;; "):
            k = next((w for w in KINDS if w in seg), "other")
            cnt[sec][k] += 1
            if k == "cited only" and "D-49" not in seg and not re.search(r"FH-3[678]\b|cited only \(D", seg):
                print("CITED-ONLY KIND, no D-49 or FH-36/37/38 in the entry: %s L%d: %s" % (key, i + 1, seg[:230]))
    for sec in sorted(cnt):
        print(sec, dict(cnt[sec]))


if __name__ == "__main__":
    main()
