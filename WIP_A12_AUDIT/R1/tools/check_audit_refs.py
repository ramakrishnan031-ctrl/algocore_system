"""AUDIT cross-reference check: every AM/EQ/AR/EJ record ID cited is defined once (a '##### ID — ' heading or a
MATCH row '| ID |' in a section n.4); every IS-nnn and IC-nn cited is a row of the intent-sources file.
Usage: python3 -I -B check_audit_refs.py <AUDIT.md> <INTENT_SOURCES.md>"""
import re, sys
audit, isf = sys.argv[1], sys.argv[2]
defs = {}; sec = None
A = open(audit, encoding="utf-8").read().splitlines()
for n, line in enumerate(A, 1):
    if line.startswith("### "): sec = line.split()[1]
    m = re.match(r"^##### ((?:AM|EQ|AR|EJ)-\d\d) — ", line)
    if m: defs.setdefault(m.group(1), []).append(n)
    if sec and re.match(r"^[5-8]\.4$", sec):
        m = re.match(r"^\| ((?:AM|EQ|AR|EJ)-\d\d) \|", line)
        if m: defs.setdefault(m.group(1), []).append(n)
cites = {}
for n, line in enumerate(A, 1):
    for c in re.findall(r"(?<![A-Za-z0-9])((?:AM|EQ|AR|EJ)-\d\d)(?![0-9])", line):
        cites.setdefault(c, []).append(n)
I = open(isf, encoding="utf-8").read()
isdefs = set(re.findall(r"^\| (IS-\d{3}) \|", I, re.M)); icdefs = set(re.findall(r"^\| (IC-\d\d) \|", I, re.M))
iscites = set(re.findall(r"\bIS-\d{3}\b", "\n".join(A))) | set(re.findall(r"\bIS-\d{3}\b", I))
iccites = set(re.findall(r"\bIC-\d\d\b", "\n".join(A))) | set(re.findall(r"\bIC-\d\d\b", I))
# IS-nnn cited by the intent-sources file's cited-by column must also exist as AUDIT records
rc = set(re.findall(r"\b(?:AM|EQ|AR|EJ)-\d\d\b", I))
dups = {k: v for k, v in defs.items() if len(v) > 1}
print(f"RECORDS DEFINED {len(defs)}; DUPLICATE {len(dups)}; CITED DISTINCT {len(cites)}; UNDEFINED {len([c for c in cites if c not in defs])}")
for k, v in dups.items(): print("DUP", k, v)
for c in sorted(cites):
    if c not in defs: print("UNDEF", c, cites[c][:5])
print(f"IS ROWS {len(isdefs)}; IS CITED {len(iscites)}; IS UNDEFINED {sorted(iscites - isdefs)}")
print(f"IC ROWS {len(icdefs)}; IC CITED {len(iccites)}; IC UNDEFINED {sorted(iccites - icdefs)}")
print(f"RECORDS NAMED IN THE INTENT-SOURCES FILE {len(rc)}; NOT DEFINED IN THE AUDIT {sorted(rc - set(defs))}")
