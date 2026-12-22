"""check_registers.py BASE_DIR NEW_DIR: independent check of the A12 register change (does not import the builder)."""
import re, sys
from pathlib import Path
B, N = Path(sys.argv[1]), Path(sys.argv[2])
AF, OF = "AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md"
T = Path("/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A12_END_OF_DAY_SQUARE_OFF_CLOSURE_AND_RECONCILIATION")
AUD = (T / "A12_AUDIT_2026-12-21.md").read_text(encoding="utf-8").split("\n")
SHEET = Path("/mnt/project-files/a12/issue_sheet/final_rev1/A12_COMBINED_ISSUE_SHEET_FOR_RAMA_REV1_2026-12-22.txt").read_text(encoding="utf-8")
REV = Path("/mnt/project-files/a12/issue_sheet/chatgpt/CHATGPT_A12_COMBINED_ISSUE_SHEET_REVIEW_2026-12-22.txt").read_text(encoding="utf-8")
RB = Path("/mnt/project-files/a12/issue_sheet/readback/A12_READBACK_OF_ANSWERS_FOR_RAMA_2026-12-22.txt").read_text(encoding="utf-8")
ok = bad = 0
def chk(name, cond, info=""):
    global ok, bad
    if cond: ok += 1; print("PASS", name)
    else: bad += 1; print("FAIL", name, info)
ws = lambda s: re.sub(r"\s+", " ", s).strip()
# 1 base text untouched
for f, tag in ((AF, "Seventy-ninth"), (OF, "Eighty-eighth")):
    b, n = (B / f).read_text(encoding="utf-8").split("\n"), (N / f).read_text(encoding="utf-8").split("\n")
    d = [k for k in range(len(b) - 1) if b[k] != n[k]]
    chk(f"1 {f}: only the revision-history line changed among the old lines", len(d) == 1 and n[d[0]].startswith(b[d[0]] + f" {tag} version, 2026-12-22: ") and b[-1] == "" and n[len(b) - 1] == "" and n[len(b)].startswith("## A12 — "), d[:5])
    chk(f"1 {f}: ends with one newline, no trailing spaces in the new lines, no tab", n[-1] == "" and n[-2] != "" and not any(l != l.rstrip() or "\t" in l for l in n[len(b):]))
a = (N / AF).read_text(encoding="utf-8"); a = a[a.index("\n## A12 — "):]
o = (N / OF).read_text(encoding="utf-8"); o = o[o.index("\n## A12 — "):]
# 2 rows against the AUDIT
heads = {m[1]: (k, m[2]) for k, l in enumerate(AUD) if (m := re.match(r"##### ([A-Z]{2}-\d\d) — (.*)$", l))}
rows = [[c.strip() for c in re.split(r"(?<!\\)\|", l)[1:-1]] for l in a.split("\n") if re.match(r"\| (AM|EQ|AR|EJ)-\d\d \|", l)]
chk("2 97 rows, 15 cells each, in the AUDIT's order", [r[0] for r in rows] == list(heads) and all(len(r) == 15 for r in rows) and len(rows) == 97)
names = ["Intended behaviour and source", "Actual code path", "Actual behaviour and effective value", "Evidence", "Result and classification", "Severity or impact"]
full = short = 0; e = []
for r in rows:
    k0, title = heads[r[0]]
    k1 = next(k for k in range(k0 + 1, len(AUD)) if AUD[k].startswith("#"))
    for c, nm in zip(r[6:12], names):
        m = re.match(r"(.*) \(AUDIT line (\d+)\)$", c)
        if not m: e.append((r[0], nm, "no line")); continue
        ln = int(m[2]); src = AUD[ln - 1]
        if not (k0 < ln - 1 < k1 and src.startswith(f"- **{nm}:** ")): e.append((r[0], nm, "wrong line")); continue
        src = src[len(f"- **{nm}:** "):].strip(); t = m[1].replace("\\|", "|") if "\\|" not in src else m[1]
        if t.endswith(" (…)"):
            short += 1
            if not src.startswith(t[:-4].rstrip()) or nm not in (names[0], names[2]): e.append((r[0], nm, "not an opening"))
        else:
            full += 1
            if t != src: e.append((r[0], nm, "differs"))
    for c, nm in ((r[2], "Area and flow"), (r[4], "Issue category")):
        src = next(l for l in AUD[k0:k1] if l.startswith(f"- **{nm}:** "))[len(f"- **{nm}:** "):].strip()
        if c.replace("\\|", "|") != src.replace("\\|", "|"): e.append((r[0], nm, "differs"))
    if not title.startswith(r[3].replace("\\|", "|") + " ("): e.append((r[0], "finding"))
    s12 = next(l for l in AUD if l.startswith(f"| {r[0]} | `") or l.startswith(f"| {r[0]} | the six"))
    if s12.split(" | ")[1].strip() != r[1]: e.append((r[0], "component", r[1]))
chk(f"2 every field cell is the AUDIT's own words at its AUDIT line ({full} in full, {short} openings)", not e, e[:6])
# 3 treatments against the sheet and the read-back
cov = {}
for m in re.finditer(r"Rama's treatment for (TG\d+) .*\n  Covers: ((?:.*\n)+?)(?=\n|-{20}|={20})", SHEET):
    cov[m[1]] = re.findall(r"[A-Z]{2}-\d\d", m[2])
chk("3 the sheet's 14 groups hold 92 findings", len(cov) == 14 and sum(map(len, cov.values())) == 92, {k: len(v) for k, v in cov.items()})
grp = {i: g for g, v in cov.items() for i in v}
e = []
for r in rows:
    if r[0] in grp:
        g = grp[r[0]]; t = "T2" if g == "TG14" else "T1"
        want = f"A12 group {g}, {t}: " + ("carried forward as a Phase 2 input" if t == "T1" else "agreed, not carried forward")
        if not r[13].startswith(want) or r[14] != "AGREED" or f"group {g};" not in r[12] or not r[10].startswith("ISSUE"): e.append(r[0])
    elif r[14] != "UNKNOWN / NOT ESTABLISHED (no treatment)" or not r[13].startswith("Not applicable") or not r[10].startswith("UNKNOWN"): e.append(r[0])
chk("3 group, treatment and status of all 97 rows match the sheet's groups and Rama's answers", not e, e)
chk("3 T1 87, T2 5, UNKNOWN 5", (sum(", T1:" in r[13] for r in rows), sum(", T2:" in r[13] for r in rows), sum(r[14].startswith("UNKNOWN") for r in rows)) == (87, 5, 5))
# 4 questions and readings
q = {"AM-03": "Q-01 A12-01", "AR-10": "Q-01 A12-01", "EQ-18": "Q-01 A12-01", "AM-10": "Q-02 A12-02", "EQ-08": "Q-03 A12-03", "AR-16": "Q-03 A12-03", "AR-17": "Q-04 A12-04", "AR-13": "Q-05 A12-05", "AR-42": "Q-05 A12-05"}
kd = {m[2]: (m[1], m[3]) for m in re.finditer(r"(KD-\d) ([A-Z]{2}-\d\d) \((A12-\d\d)\)", RB)}
e = []
for r in rows:
    w = r[12]; ids = set(re.findall(r"\bA12-\d\d\b", w)); exp = set()
    if r[0] in q:
        x, y = q[r[0]].split(); exp.add(y)
        if x not in w: e.append(r[0])
    if r[0] in kd:
        exp.add(kd[r[0]][1])
        if f"reading {kd[r[0]][0]}," not in w: e.append(r[0])
        if "contested" not in r[10]: e.append((r[0], "result"))
    elif "KNOWN DEFECT contested" in r[10]: e.append((r[0], "contested missing"))
    if r[0] == "EJ-07": exp.add("A12-15")
    if ids != exp: e.append((r[0], ids, exp))
    if ("KD-0" in w) != (r[0] in ("AM-02", "AM-06", "EQ-13", "EQ-21")): e.append((r[0], "KD-0"))
    if ("A11-03" in w) != (r[0] in ("AM-05", "EQ-17", "EJ-11")): e.append((r[0], "A11-03"))
chk("4 questions, contested readings, KD-0, A11-03 and A12-15 named in exactly the right rows", len(kd) == 9 and not e, e)
# 5 recommendations
rec = {m[1]: ws(m[2]) for m in re.finditer(r"(?ms)^(TG\d+) — [^\n]*\nRecommendation:\n(.*?)(?=^TG\d+ — |^TREATMENT GUIDANCE)", REV)}
bl = {m[1]: m[0] for m in re.finditer(r"(?m)^- \*\*Group (TG\d+) — .*$", a)}
chk("5 14 group lines; each quotes ChatGPT's recommendation word for word", len(rec) == len(bl) == 14 and all(bl[g].endswith(f"\"{rec[g]}\"") for g in rec), [g for g in rec if not bl[g].endswith(f"\"{rec[g]}\"")])
chk("5 13 marked NOT APPROVED, TG14 with no Phase 2 consideration", sum("CARRIED FORWARD - NOT APPROVED" in v for v in bl.values()) == 13 and "No Phase 2 consideration is recorded" in bl["TG14"])
chk("5 group lines list the sheet's IDs in its order", all(re.search(r"findings: ([^)]*)\)", bl[g])[1].split(", ") == cov[g] for g in cov))
# 6 OIR
ent = re.split(r"(?m)^### (?=A12-\d\d — )", o)[1:]
F = ["Issue ID", "Topic", "Question or discrepancy", "Evidence", "Impact", "Owner", "Raised with Rama", "Next action", "Status", "Resolution"]
chk("6 15 entries A12-01 to A12-15 with the ten fields in order", [x[:6] for x in ent] == [f"A12-{n:02d}" for n in range(1, 16)] and all(re.findall(r"(?m)^\| ([^|]+?) \| ", x)[1:] == F for x in ent))
chk("6 15 summary rows, 4 cells each", [l[2:8] for l in o.split("\n") if re.match(r"\| A12-\d\d \|", l)] == [f"A12-{n:02d}" for n in range(1, 16)] and all(len(re.split(r"(?<!\\)\|", l)) == 6 for l in o.split("\n") if re.match(r"\| A12-\d\d \|", l)))
chk("6 every entry line is a two-cell row", all(len(re.split(r"(?<!\\)\|", l)) == 4 for x in ent for l in x.split("\n") if l.startswith("| ")))
e = []
for n in range(1, 6):
    qt = next(l for l in AUD if l.startswith(f"- **Q-0{n}** ")).split("OPEN FOR RAMA): ", 1)[1]
    if f"\"{qt}\"" not in ent[n - 1]: e.append(n)
chk("6 the five questions are the AUDIT's words", not e, e)
e = []
for i, (k, x) in kd.items():
    t = ent[int(x[4:]) - 1]; k0 = heads[i][0]
    res = next(l for l in AUD[k0:] if l.startswith("- **Result and classification:** "))[33:].strip()
    if f"{k}: the contested" not in t or f"record {i} " not in t or f"\"{res}\"" not in t.replace("\\|", "|"): e.append(i)
    s = ws(SHEET); one = ws(re.search(rf"{k} {i} \(TG\d+\): (.*?)(?:Your answer|Reading 1)", s)[1])
    if one not in t: e.append((i, "sheet line", one))
    if f"group {grp[i]}" not in t: e.append((i, "group"))
chk("6 the nine readings name their record, its result word for word, the sheet's line and the group", not e, e)
s = ws(SHEET[SHEET.index("Nine more are contested"):SHEET.index("5. THE FIVE ITEMS THAT CANNOT")])
rd = [x.strip() for x in re.findall(r"Reading [12](?: \(as the AUDIT applies it\))?: (.*?)\.(?= Reading 2| KD-\d | Your answer)", s)]
use = {1: "A", 2: "A", 3: "A", 4: "B", 5: "B", 6: "B", 7: "B", 8: "C", 9: "D"}
pair = {p: rd[2 * n:2 * n + 2] for n, p in enumerate("ABCD")}
chk("6 each reading entry quotes both of the sheet's readings for its point", len(rd) == 8 and all(f"Reading 1, which the AUDIT applies: {pair[use[n]][0]}. Reading 2: {pair[use[n]][1]}." in ent[n + 4] for n in use), (len(rd), rd))
chk("6 all entries but A12-15 OPEN by Rama's answer; A12-15 not asked", all("Rama answered OPEN" in x for x in ent[:14]) and "Rama answered" not in ent[14] and "Not asked" in ent[14])
# 7 general
new = a + o + "".join((N / f).read_text(encoding="utf-8").split("\n")[k][-2600:] for f, k in ((AF, 4), (OF, 4)))
own = re.sub(r"(?m)^\| (AM|EQ|AR|EJ)-\d\d \|.*$", "", new)
chk("7 no gendered pronoun in the new text of Claude's", not re.search(r"\b(he|him|his|she|her|He|His)\b", own), re.findall(r".{30}\b(?:he|him|his|she|her|He|His)\b.{20}", own)[:5])
chk("7 counts line", "| ISSUE | 92 (KNOWN DEFECT: 4 given, provisional" in a and "| UNKNOWN / NOT ESTABLISHED | 5 |" in a and a.rstrip().endswith("| **Entries** | **97** |"))
chk("7 no session link, no home path, no e-mail", not re.search(r"claude\.ai|/home/|/mnt/|session_|@[a-z]+\.", new))
print(f"{ok} PASS, {bad} FAIL")
