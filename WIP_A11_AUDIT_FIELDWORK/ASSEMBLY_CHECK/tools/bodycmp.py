"""Compare each '## Section X' body of the check file with this checker's body file tools/body/<X>.md (as setsec.py
would write it), so that a save by save.sh changes nothing already saved. Reads only this checker's own files.
Usage: python3 -I -B bodycmp.py
"""
import os

C = "/home/user/a11_audit_fieldwork/ASSEMBLY_CHECK"
lines = open(C + "/A11_AUDIT_ASSEMBLY_CHECK.md", encoding="utf-8").read().split("\n")


def section(letter):
    s = next(i for i, l in enumerate(lines) if l.startswith("## Section %s " % letter))
    e = next((j for j in range(s + 1, len(lines)) if lines[j].startswith("## Section ")), len(lines))
    return "\n".join(lines[s + 1:e]).strip("\n")


for x in "ABCDEFGHIJKL":
    p = C + "/tools/body/%s.md" % x
    if not os.path.exists(p):
        print(x, "no body file;", "section lines", section(x).count("\n") + 1)
        continue
    b = open(p, encoding="utf-8").read().strip("\n")
    print(x, "EQUAL" if b == section(x) else "DIFFERENT (section %d chars, body %d chars)" % (len(section(x)), len(b)))
