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
# 8 no unexpanded template text; the Entries line's IDs and counts recomputed from the rows (after ChatGPT's NOT PASS of 22-Dec-2026)
TF = "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
tb, tn = (B / TF).read_text(encoding="utf-8").split("\n"), (N / TF).read_text(encoding="utf-8").split("\n")
td = [k for k in range(min(len(tb), len(tn))) if tb[k] != tn[k]]
def added(x, y):  # the new words of a changed line, without its unchanged beginning and end
    i = 0
    while i < min(len(x), len(y)) and x[i] == y[i]: i += 1
    j = 0
    while j < min(len(x), len(y)) - i and x[-1 - j] == y[-1 - j]: j += 1
    return y[i:len(y) - j]
hist = {f: added((B / f).read_text(encoding="utf-8").split("\n")[4], (N / f).read_text(encoding="utf-8").split("\n")[4]) for f in (AF, OF, TF)}
audit_text = "\n".join(AUD).replace("\\|", "|")
prose = {"AFR text": re.sub(r"(?m)^\| (AM|EQ|AR|EJ)-\d\d \|.*$", "", a), "AFR own cells": "\n".join(" | ".join([r[1]] + r[12:]) for r in rows), "OIR": o,
         "TCR": "\n".join(added(tb[k], tn[k]) for k in td), **{f"history {f[:5]}": h for f, h in hist.items()}}
TPL = re.compile(r"[{}]|join_ids|\bfor \w+ in (?:[A-Z]{1,4}\b|\()|\blambda\b|\bKDS\b|\bNone\b(?! (?:in the discussion|yet))|\\n|%s|\]\)|\(\[|\bf\"")
e = [(k, m[0], v[max(0, m.start() - 40):m.end() + 40]) for k, v in prose.items() for m in TPL.finditer(v)]
chk(f"8 no brace, code word or unexpanded expression in the new text ({sum(map(len, prose.values()))} characters outside the quoted AUDIT cells)", not e, e[:5])
e = [(r[0], x) for r in rows for c in (r[2], r[4], *r[6:12]) for x in re.findall(r"[^\s]*[{}][^\s]*", c) if x.replace("\\|", "|") not in audit_text]
chk("8 every brace in a quoted cell is the AUDIT's own", not e, e[:5])
j = lambda x: ", ".join(x[:-1]) + " and " + x[-1]
con = [r[0] for r in rows if "KNOWN DEFECT contested" in r[10]]
unk = [r[0] for r in rows if r[10].startswith("UNKNOWN")]
giv = ["AM-02", "AM-06", "EQ-13", "EQ-21"]
cnt = lambda ids: j([str(sum(i.startswith(p) for i in ids)) for p in ("AM", "EQ", "AR", "EJ")])
isu = [r[0] for r in rows if r[10].startswith("ISSUE")]
en = next(l for l in a.split("\n") if l.startswith("**Entries:**"))
chk("8 the Entries line prints the nine contested IDs in the AUDIT's order: " + j(con), len(con) == 9 and f"contested readings: 9 ({j(con)}), none given" in en)
chk("8 the Entries line prints the four given labels, the five UNKNOWN items and the counts by part", f"KNOWN DEFECT given: 4 ({j(giv)})" in en and f"items ({j(unk)})" in en and f"ISSUE {cnt(isu)}; UNKNOWN / NOT ESTABLISHED {cnt(unk)})" in en, en[:400])
chk("8 the counts line prints the same nine IDs", f"9 contested readings, none given, OPEN: {j(con)};" in a)
# 9 Topic Completion Register
s0 = next(k for k, l in enumerate(tb) if l.startswith("## A12 ")); s1 = next(k for k in range(s0 + 1, len(tb)) if tb[k].startswith("## "))
lab = lambda l: l.split(" | ")[0].strip("| ")
chk("9 TCR: the same number of lines; only the revision-history line and five A12 fields changed", len(tb) == len(tn) and td[0] == 4 and all(s0 < k < s1 for k in td[1:]) and [lab(tb[k]) for k in td[1:]] == ["Status", "STUDY", "AUDIT", "Issues raised with Rama", "Open issues"] and all(lab(tb[k]) == lab(tn[k]) for k in td[1:]), td)
A12 = {lab(l): l for l in tn[s0:s1] if l.startswith("| ")}
chk("9 TCR: the revision history only extended, 152nd version", tn[4].startswith(tb[4] + " Hundred-and-fifty-second version, 2026-12-22: ") and tn[4].endswith("No other entry or topic changed."))
chk("9 TCR: A12 IN PROGRESS, M5 not started; record, approval and closure rows as before", A12["Status"].startswith("| Status | IN PROGRESS, since 2026-12-21") and "M5 (D-61; steps 9 to 13), not started" in A12["Status"] and A12["RECONCILED TOPIC RECORD"] == "| RECONCILED TOPIC RECORD | Not started (step 10). |" and A12["Closure date"] == "| Closure date | Not closed. |" and "None yet" in A12["Approval"])
stale = ["is next", "None yet for A12", "not asked yet", "has been raised with Rama", "| None yet. |"]
chk("9 TCR: no stale sentence left in the A12 entry", not any(x in l for x in stale for k, l in A12.items()), [x for x in stale for l in A12.values() if x in l])
ir, oi = A12["Issues raised with Rama"], A12["Open issues"]
kdo = sorted(kd, key=lambda i: kd[i][1])
chk("9 TCR: IDs and counts equal the two registers", all(x in ir for x in (f"5 findings: {j(cov['TG14'])}", "TG1 to TG13 (87 findings)", "92 entries AGREED", f"({j(giv)}), which stay provisional", f"({j(unk)}) stay unchanged, with no treatment", "A12-01 to A12-05", "A12-06 to A12-14", "A12-15", "A11-03")) and f"of {j(kdo)}, answered OPEN" in oi and sum(r[14] == "AGREED" for r in rows) == 92, (j(cov["TG14"]), j(kdo)))
chk("9 TCR: the lists of earlier topics' open issues unchanged", oi.endswith(tb[td[5]].split("None yet for A12. ")[1]))
chk("9 TCR: no pronoun, path or link in the new words", not re.search(r"\b(he|him|his|she|her|He|His)\b|claude\.ai|/home/|/mnt/|@[a-z]+\.", prose["TCR"]))
print(f"{ok} PASS, {bad} FAIL")
