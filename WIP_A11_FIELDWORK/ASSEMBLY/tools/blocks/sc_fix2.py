EDITS = [
('''print("\\n".join(res))''',
'''# 9. every statement ID the STUDY cites exists in the evidence files
allids = set()
for p, (ev, _, _, _) in PARTS.items():
    allids |= set(re.findall(r"^- (%s-(?:S\\d{3}|M\\d\\d|AP\\d\\d))\\b" % p, read(EV + ev), re.M))
allids |= set(re.findall(r"^- \\*\\*(INV-S\\d\\d)\\*\\*", INV, re.M))
cited = set(re.findall(r"\\b(P[1-7]-(?:S\\d{3}|M\\d\\d|AP\\d\\d)|INV-S\\d\\d)\\b", STUDY))
missing = sorted(cited - allids)
ok("every statement ID cited in the STUDY exists", not missing, "%d IDs cited; missing: %s" % (len(cited), missing))
print("\\n".join(res))'''),
]
