"""Assemble A11_STUDY_2026-12-12.md from tools/blocks/study_*.md in order (head, s01 ... s20),
replacing @@BC-01@@ and @@BC-02@@ with the binding record's applied text as a block quote (line breaks kept)."""
import os, re
B = "/home/user/a11_fieldwork/ASSEMBLY/tools/blocks/"
R = open("/home/user/a11_fieldwork/inputs/assembly/A11_ASSEMBLY_BINDING_CORRECTIONS_RECORD_REV1.md", encoding="utf-8").read().split("\n")
def bc(key):
    i = [k for k, l in enumerate(R) if l.startswith(key)][0] + 1
    lines = []
    while R[i].startswith("  "):
        lines.append(R[i][2:]); i += 1
    t = "\n".join(lines)
    assert t.startswith('"') and t.endswith('"')
    t = t[1:-1].replace("[[", "").replace("]]", "")
    return "\n".join("> " + x for x in t.split("\n"))
BC = {"@@BC-01@@": bc("P3-S033 as it must read after the change"), "@@BC-02@@": bc("P4-S145 as it must read after the change")}
parts = ["study_head.md"] + ["study_s%02d.md" % n for n in range(1, 21)]
out = []
for p in parts:
    if os.path.exists(B + p):
        t = open(B + p, encoding="utf-8").read()
        for k, v in BC.items():
            t = t.replace(k, v)
        out.append(t.rstrip("\n") + "\n")
doc = "\n".join(out)
open("/home/user/a11_fieldwork/ASSEMBLY/A11_STUDY_2026-12-12.md", "w", encoding="utf-8").write(doc)
print("STUDY lines", doc.count("\n"), "sections", len(re.findall(r"^## \d+\.", doc, re.M)), "placeholders left", doc.count("@@"))
