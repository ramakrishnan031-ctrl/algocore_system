"""Replace the body of one '## Section X' of the check file with the content of a body file.
Usage: python3 -I -B setsec.py <letter> <bodyfile>
Only writes /home/user/a11_audit_fieldwork/ASSEMBLY_CHECK/A11_AUDIT_ASSEMBLY_CHECK.md."""
import sys, re
CHK = "/home/user/a11_audit_fieldwork/ASSEMBLY_CHECK/A11_AUDIT_ASSEMBLY_CHECK.md"
letter, bodyfile = sys.argv[1], sys.argv[2]
if not bodyfile.startswith("/home/user/a11_audit_fieldwork/ASSEMBLY_CHECK/"):
    sys.exit("body file must be inside ASSEMBLY_CHECK/")
text = open(CHK, encoding="utf-8").read()
body = open(bodyfile, encoding="utf-8").read().rstrip("\n") + "\n\n"
lines = text.split("\n")
start = None
for i, l in enumerate(lines):
    if l.startswith("## Section %s " % letter) or l.startswith("## Section %s " % letter):
        start = i
        break
if start is None:
    sys.exit("section not found")
end = len(lines)
for j in range(start + 1, len(lines)):
    if lines[j].startswith("## Section "):
        end = j
        break
new = "\n".join(lines[: start + 1]) + "\n\n" + body + ("\n".join(lines[end:]) if end < len(lines) else "")
open(CHK, "w", encoding="utf-8").write(new)
print("section", letter, "replaced: lines", start + 1, "to", end, "; body lines", body.count("\n"))
