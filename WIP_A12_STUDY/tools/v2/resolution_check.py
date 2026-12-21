"""Read-only: for each checker finding, compare v1 and v2 text of the statements and STUDY sections it names.
Usage: python3 -I -B resolution_check.py <v1 folder> <v2 folder> <findings A> <findings B> <out.tsv>"""
import sys, re, os, glob
v1, v2, fa, fb, out = sys.argv[1:6]
ID = r"(?:EM|RC|SN|INV|HO)-[SUP]\d{2,3}"
def load(folder):
    st, secs = {}, {}
    for f in glob.glob(os.path.join(folder, "evidence", "*.md")):
        for line in open(f, encoding="utf-8"):
            m = re.match(r"^- (" + ID + r")[ :]", line)
            if m: st[m.group(1)] = line.strip()
    text = open(os.path.join(folder, "A12_STUDY_2026-12-21.md"), encoding="utf-8").read()
    for m in re.finditer(r"(?m)^#{2,3} (\d+(?:\.\d+)?)\.? [^\n]*\n(.*?)(?=^#{2,3} \d|\Z)", text, re.S):
        secs[m.group(1)] = m.group(2)
    secs["header"] = text.split("## 1.")[0]
    return st, secs
s1, c1 = load(v1); s2, c2 = load(v2)
rows = []
for f in (fa, fb):
    for line in open(f, encoding="utf-8"):
        m = re.match(r"^([AB]-\d{3}) \| (REQUIRED|MINOR) \| ([^|]*)\|", line)
        if not m: continue
        fid, sev, where = m.group(1), m.group(2), m.group(3)
        ids = sorted(set(re.findall(ID, where)))
        secs = re.findall(r"STUDY (\d+(?:\.\d+)?)", where)
        if re.search(r"STUDY header", where): secs.append("header")
        changed, unchanged = [], []
        for i in ids:
            (changed if s1.get(i) != s2.get(i) else unchanged).append(i)
        for s in secs:
            (changed if c1.get(s) != c2.get(s) else unchanged).append("STUDY " + s)
        other = "" if ids or secs else "file-level or table location (checked by hand)"
        rows.append((fid, sev, where.strip(), " ".join(changed), " ".join(unchanged), other))
with open(out, "w", encoding="utf-8") as o:
    o.write("finding\tseverity\twhere\tchanged_in_v2\tunchanged_in_v2\tnote\n")
    for r in rows: o.write("\t".join(r) + "\n")
n = len(rows); nu = sum(1 for r in rows if r[4]); nh = sum(1 for r in rows if r[5])
print(f"FINDINGS {n}; WITH AN UNCHANGED NAMED LOCATION {nu}; NO STATEMENT OR SECTION NAMED {nh}")
for r in rows:
    if r[4]: print("UNCHANGED:", r[0], "|", r[4], "| changed:", r[3])
