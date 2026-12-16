"""List, per part, the records of the assembled AUDIT (blocks of n.3/n.4) whose heading or 'Severity or impact' field
uses 'latent' or 'minor', and the KNOWN DEFECT words of the 'Result and classification' field.
Usage: python3 -I -B sev.py <part 1-7> [kd]"""
import re, sys
AUDIT = "/home/user/a11_audit_fieldwork/ASSEMBLY/A11_AUDIT_2026-12-16.md"
PFX = {1: "FP", 2: "RQ", 3: "SB", 4: "XF", 5: "GT", 6: "SH", 7: "LC"}
k = int(sys.argv[1])
mode = sys.argv[2] if len(sys.argv) > 2 else "sev"
n = k + 4
t = open(AUDIT, encoding="utf-8").read()
a = t.index("\n## %d. Part AU%d" % (n, k))
b = t.index("\n## ", a + 10)
seg = t[a:b]
blocks = re.split(r"(?m)^(?=##### )", seg)
lat, mino, notmin = [], [], []
for blk in blocks:
    m = re.match(r"##### (%s-\d\d) — (.*)" % PFX[k], blk)
    if not m:
        continue
    rid = m.group(1)
    sv = re.search(r"(?m)^- \**Severity or impact:?\**:?(.*(?:\n(?!- \**[A-Z][a-z]).*)*)", blk)
    s = sv.group(1) if sv else ""
    head = m.group(2)
    if mode == "kd":
        rc = re.search(r"(?m)^- \**Result and classification:?\**:?(.*(?:\n(?!- \**[A-Z][a-z]).*)*)", blk)
        r = rc.group(1) if rc else ""
        kd = re.findall(r"KNOWN DEFECT[^.;]{0,160}", r)
        print(rid, "|", head[-60:], "|", " // ".join(x.strip() for x in kd)[:400])
        continue
    if re.search(r"\blatent\b", s, re.I) or "latent" in head:
        lat.append(rid)
    if re.search(r"(?<!not )\bminor\b", s) or re.search(r"(?<!not )minor", head):
        mino.append(rid)
    if re.search(r"not minor", s, re.I):
        notmin.append(rid)
    if "-v" in sys.argv:
        print(rid, "|", head[-50:], "|", re.sub(r"\s+", " ", s)[:220])
print("latent (%d):" % len(lat), ", ".join(lat))
print("minor (not 'not minor') (%d):" % len(mino), ", ".join(mino))
print("not minor (%d):" % len(notmin), ", ".join(notmin))
