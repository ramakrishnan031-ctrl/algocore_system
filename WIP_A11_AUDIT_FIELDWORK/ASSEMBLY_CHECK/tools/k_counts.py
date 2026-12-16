"""Section K: summary counts over this checker's own check file. For each section A to J: table rows by verdict; for
B also basis, text and code columns; form checks for B, D, E, F, G (exact cell count, first-cell pattern, allowed
verdicts, AC named where the verdict is not CONFIRMED or code DIFFERS); every AC-nnn of section L named somewhere in
sections A to K. Reads only ASSEMBLY_CHECK/A11_AUDIT_ASSEMBLY_CHECK.md.
Usage: python3 -I -B k_counts.py
"""
import re, collections

C = "/home/user/a11_audit_fieldwork/ASSEMBLY_CHECK/A11_AUDIT_ASSEMBLY_CHECK.md"
lines = open(C, encoding="utf-8").read().split("\n")
VERD = ("CONFIRMED", "CORRECTED", "MISSED", "NOT SUPPORTED")


def section(letter):
    s = next(i for i, l in enumerate(lines) if l.startswith("## Section %s " % letter))
    e = next((j for j in range(s + 1, len(lines)) if lines[j].startswith("## Section ")), len(lines))
    return s, e


def cells(l):
    return [c.strip() for c in l.strip()[1:-1].split("|")]


FORMS = {"B": (8, r"^AU[1-7]-OP-\d{3}$", ("CONFIRMED", "CORRECTED", "NOT SUPPORTED"), 6),
         "D": (6, r"^LR-\d{3}$", ("CONFIRMED", "CORRECTED"), 4),
         "E": (4, r"^R-\d\d$", ("CONFIRMED", "CORRECTED"), 2),
         "F": (3, r"^(?:[A-H]|FH)-", ("CONFIRMED", "CORRECTED", "MISSED"), 1),
         "G": (3, r"^IS-\d{3}$", ("CONFIRMED", "CORRECTED"), 1)}
s_l, e_l = section("L")
acs = sorted(set(re.findall(r"^### (AC-\d{3})", "\n".join(lines[s_l:e_l]), re.M)))
named = collections.Counter()
for letter in "ABCDEFGHIJK":
    s, e = section(letter)
    body = lines[s + 1:e]
    for a in re.findall(r"AC-\d{3}", "\n".join(body)):
        named[a] += 1
    if letter in FORMS:
        n, pat, allowed, vi = FORMS[letter]
        rows = [l for l in body if l.startswith("| ") and re.match(pat, cells(l)[0]) and not set(cells(l)[0]) <= set("-")]
        bad_n = [cells(l)[0] for l in rows if len(cells(l)) != n]
        v = collections.Counter(cells(l)[vi] if len(cells(l)) == n else "?" for l in rows)
        bad_v = [cells(l)[0] for l in rows if len(cells(l)) == n and cells(l)[vi] not in allowed]
        no_ac = [cells(l)[0] for l in rows if len(cells(l)) == n and cells(l)[vi] != "CONFIRMED" and not re.search(r"AC-\d{3}", l)]
        out = "%s: rows %d; verdicts %s; rows with a cell count other than %d: %s; verdicts not allowed: %s; non-CONFIRMED rows without AC: %s" % (
            letter, len(rows), dict(v), n, bad_n or "none", bad_v or "none", no_ac or "none")
        if letter == "B":
            for k, name in ((3, "basis"), (4, "text"), (5, "code")):
                out += "; %s %s" % (name, dict(collections.Counter(cells(l)[k] for l in rows if len(cells(l)) == n)))
            dif = [cells(l)[0] for l in rows if len(cells(l)) == n and cells(l)[5] == "DIFFERS" and not re.search(r"AC-\d{3}", l)]
            out += "; code DIFFERS without AC: %s" % (dif or "none")
            seen = [cells(l)[0] for l in rows]
            out += "; duplicate op_ids: %s" % ([x for x, c in collections.Counter(seen).items() if c > 1] or "none")
        if letter in ("D", "F", "G"):
            seen = [cells(l)[0] for l in rows]
            out += "; duplicate first cells: %s" % ([x for x, c in collections.Counter(seen).items() if c > 1] or "none")
        print(out)
    else:
        # other sections: count, per table row, the first cell that is a verdict word (or begins with one)
        v = collections.Counter()
        for l in body:
            if l.startswith("| ") and not re.match(r"^\|[-| ]+\|$", l):
                for c in cells(l):
                    w = next((x for x in VERD if c.startswith(x)), None)
                    if w:
                        v[w] += 1
                        break
        print("%s: verdict cells in table rows %s" % (letter, dict(v)))
print("section L findings:", len(acs), acs[0] if acs else "", "to", acs[-1] if acs else "")
print("AC numbers of section L not named in sections A to K:", [a for a in acs if named[a] == 0] or "none")
print("AC numbers named in A to K but not in L:", sorted(set(named) - set(acs)) or "none")
