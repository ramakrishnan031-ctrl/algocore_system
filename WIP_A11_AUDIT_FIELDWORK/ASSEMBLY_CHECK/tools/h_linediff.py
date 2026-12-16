"""Print the differing middle part of an AUDIT line (blockquote prefix removed) against a source line.
Usage: python3 -I -B h_linediff.py <AUDIT line> <source path relative to the fieldwork folder> <source line>
"""
import sys

F = "/home/user/a11_audit_fieldwork"
a = open(F + "/ASSEMBLY/A11_AUDIT_2026-12-16.md", encoding="utf-8").read().split("\n")[int(sys.argv[1]) - 1]
if a.startswith("> "):
    a = a[2:]
s = open(F + "/" + sys.argv[2], encoding="utf-8").read().split("\n")[int(sys.argv[3]) - 1]
i = 0
while i < min(len(a), len(s)) and a[i] == s[i]:
    i += 1
j = 0
while j < min(len(a), len(s)) - i and a[-1 - j] == s[-1 - j]:
    j += 1
print("AUDIT : ...%s[%s]%s..." % (a[max(0, i - 30):i], a[i:len(a) - j], a[len(a) - j:len(a) - j + 30]))
print("source: ...%s[%s]%s..." % (s[max(0, i - 30):i], s[i:len(s) - j], s[len(s) - j:len(s) - j + 30]))
