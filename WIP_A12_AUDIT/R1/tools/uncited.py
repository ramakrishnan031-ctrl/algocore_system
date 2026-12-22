"""Records (blocks and MATCH rows) not named in any disposition table of sections 4 to 8 (n.2 tables and section 4)."""
import re, os, sys
D = sys.argv[1]
defined = []; cited = set()
for f in ["part_AM.md", "part_EQ.md", "part_AR.md", "part_EJ.md", "part_S4.md"]:
    sec = None
    for line in open(os.path.join(D, f), encoding="utf-8"):
        m = re.match(r"^##### ([A-Z]{2}-\d\d) — ", line)
        if m: defined.append(m.group(1))
        if line.startswith("### ") or line.startswith("## "): sec = line.split()[1]
        if sec and sec.endswith(".4") and re.match(r"^\| [A-Z]{2}-\d\d \|", line):
            defined.append(line.split("|")[1].strip())
        # disposition tables: n.2 sections and every table of section 4
        if line.startswith("| ") and sec and (sec.split(".")[1:2] == ["2"] or sec.startswith("4")):
            for rid in re.findall(r"\b((?:AM|EQ|AR|EJ)-\d\d)\b", line):
                cited.add(rid)
un = [d for d in defined if d not in cited]
print("defined", len(defined), "cited in disposition tables", len([d for d in defined if d in cited]))
print("not named in a disposition table:", " ".join(un))
