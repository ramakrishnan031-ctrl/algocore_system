"""check_registers.py BASE_DIR NEW_DIR KE14 : independent check of the A13 register change (does not import the builder)."""
import re, sys
from pathlib import Path
B, N, KE14 = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
AF, OF, TF = "AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md", "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
AUD = Path("/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A13_KILL_SWITCH_CIRCUIT_BREAKERS_FAILURE_AND_RECOVERY/A13_AUDIT_2026-12-22.md").read_text(encoding="utf-8").split("\n")
P = Path("/mnt/project-files/a13/issue_sheet")
rd = lambda p: p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
SHEET = rd(P / "final/A13_COMBINED_ISSUE_SHEET_FOR_RAMA_FINAL_2026-12-23.txt")
REV = rd(P / "chatgpt/CHATGPT_A13_COMBINED_ISSUE_SHEET_REVIEW_2026-12-23.txt")
ANS = rd(P / "answers/A13_REPLY_TO_CLAUDE_RAMA_ANSWERS_2026-12-23.txt")
ok = bad = 0
def chk(name, cond, info=""):
    global ok, bad
    if cond: ok += 1; print("PASS", name)
    else: bad += 1; print("FAIL", name, info)
ws = lambda s: re.sub(r"\s+", " ", s).strip()
j = lambda x: ", ".join(x[:-1]) + " and " + x[-1] if len(x) > 1 else x[0]
# 1 base text untouched
for f, tag in ((AF, "Eighty-first"), (OF, "Ninetieth")):
    b, n = (B / f).read_text(encoding="utf-8").split("\n"), (N / f).read_text(encoding="utf-8").split("\n")
    d = [k for k in range(len(b) - 1) if b[k] != n[k]]
    chk(f"1 {f}: only the revision-history line changed among the old lines", len(d) == 1 and n[d[0]].startswith(b[d[0]] + f" {tag} version, 2026-12-23: ") and b[-1] == "" and n[len(b) - 1] == "" and n[len(b)].startswith("## A13 — "), d[:5])
    chk(f"1 {f}: ends with one newline, no trailing spaces in the new lines, no tab", n[-1] == "" and n[-2] != "" and not any(l != l.rstrip() or "\t" in l for l in n[len(b):]))
a = (N / AF).read_text(encoding="utf-8"); a = a[a.index("\n## A13 — "):]
o = (N / OF).read_text(encoding="utf-8"); o = o[o.index("\n## A13 — "):]
# 2 rows against the AUDIT
heads = {m[1]: (k, m[2]) for k, l in enumerate(AUD) if (m := re.match(r"##### ((?:KE|BK|RV)-\d\d) — (.*)$", l))}
rows = [[c.strip() for c in re.split(r"(?<!\\)\|", l)[1:-1]] for l in a.split("\n") if re.match(r"\| (KE|BK|RV)-\d\d \|", l)]
chk("2 51 rows, 15 cells each, in the AUDIT's order", [r[0] for r in rows] == list(heads) and all(len(r) == 15 for r in rows) and len(rows) == 51)
names = ["Intended behaviour and source", "Actual code path", "Actual behaviour and effective value", "Evidence", "Result and classification", "Severity or impact"]
full = short = 0; e = []
s11 = AUD.index(next(l for l in AUD if l.startswith("## 11. ")))
for r in rows:
    k0, title = heads[r[0]]
    k1 = next(k for k in range(k0 + 1, len(AUD)) if AUD[k].startswith("#"))
    for c, nm in zip(r[6:12], names):
        m = re.match(r"(.*) \(AUDIT line (\d+)\)$", c)
        if not m: e.append((r[0], nm, "no line")); continue
        ln = int(m[2]); src = AUD[ln - 1]
        if not (k0 < ln - 1 < k1 and src.startswith(f"- **{nm}:** ")): e.append((r[0], nm, "wrong line")); continue
        src = src[len(f"- **{nm}:** "):].strip().replace("\\|", "|"); t = m[1].replace("\\|", "|")
        if t.endswith(" (…)"):
            short += 1
            if not src.startswith(t[:-4].rstrip()) or nm not in (names[0], names[2]): e.append((r[0], nm, "not an opening"))
        else:
            full += 1
            if t != src: e.append((r[0], nm, "differs"))
    for c, nm in ((r[2], "Area and flow"), (r[4], "Issue category")):
        src = next(l for l in AUD[k0:k1] if l.startswith(f"- **{nm}:** "))[len(f"- **{nm}:** "):].strip()
        if c.replace("\\|", "|") != src.replace("\\|", "|"): e.append((r[0], nm, "differs"))
    if not title.replace("\\|", "|").startswith(r[3].replace("\\|", "|") + " ("): e.append((r[0], "finding"))
    t11 = next(l for l in AUD[s11:] if l.startswith(f"| {r[0]} | "))
    if [c.strip() for c in re.split(r"(?<!\\)\|", t11)[1:-1]][1] != r[1]: e.append((r[0], "component", r[1]))
chk(f"2 every field cell is the AUDIT's own words at its AUDIT line ({full} in full, {short} openings)", not e, e[:6])
# 3 treatments against the sheet and Rama's answers
cov = {m[1]: re.findall(r"[A-Z]{2}-\d\d", m[2]) for m in re.finditer(r"Rama's treatment for (G\d+) .*\n  Covers: ((?:.*\n)+?)(?=\n|-{20}|={20})", SHEET)}
ansT = dict(re.findall(r"(?m)^(G\d+): (T\d)$", ANS))
chk("3 the sheet's 11 groups hold 48 findings; the answer file gives T1 for each", len(cov) == 11 and sum(map(len, cov.values())) == 48 and ansT == {g: "T1" for g in cov}, ansT)
grp = {i: g for g, v in cov.items() for i in v}; e = []
want_t = {i: ("T2" if i == "KE-14" and KE14 == "T2" else "T1") for i in grp}
for r in rows:
    if r[0] in grp:
        w = f"A13 group {grp[r[0]]}, {want_t[r[0]]}: " + ("carried forward as a Phase 2 input" if want_t[r[0]] == "T1" else "agreed, not carried forward")
        if not r[13].startswith(w) or r[14] != "AGREED" or f"group {grp[r[0]]};" not in r[12] or not r[10].startswith("ISSUE"): e.append(r[0])
    elif r[14] != "UNKNOWN / NOT ESTABLISHED (no treatment)" or not r[13].startswith("Not applicable") or not r[10].startswith("UNKNOWN"): e.append(r[0])
chk("3 group, treatment and status of all 51 rows match the sheet's groups and Rama's answers", not e, e)
n2 = int(KE14 == "T2")
chk(f"3 T1 {48 - n2}, T2 {n2}, UNKNOWN 3", (sum(", T1:" in r[13] for r in rows), sum(", T2:" in r[13] for r in rows), sum(r[14].startswith("UNKNOWN") for r in rows)) == (48 - n2, n2, 3))
# 4 questions and readings
qr = {m[1]: m[2].split(", ") for m in re.finditer(r"(?m)^(Q-0\d)   Records: (.*?)   Group", SHEET)}
q = {i: (k, f"A13-{int(k[2:]):02d}") for k, v in qr.items() for i in v}
kd = {m[2]: (m[1], f"A13-{int(m[1][3:]) + 3:02d}") for m in re.finditer(r"(?m)^  (KD-\d)  ([A-Z]{2}-\d\d) \(G\d+\):", SHEET)}
e = []
for r in rows:
    w = r[12]; exp = {x[r[0]][1] for x in (q, kd) if r[0] in x}
    if set(re.findall(r"\bA13-\d\d\b", w)) != exp: e.append((r[0], w))
    if r[0] in q and f"question {q[r[0]][0]}," not in w: e.append(r[0])
    if r[0] in kd and f"reading {kd[r[0]][0]}," not in w: e.append(r[0])
    if ("KNOWN DEFECT contested" in r[10]) != (r[0] in kd): e.append((r[0], "contested"))
chk("4 questions and contested readings named in exactly the right rows", len(kd) == 3 and len(q) == 5 and not e, e)
chk("4 the answer file says OPEN for the six", all(f"\n{x}: OPEN\n" in ANS for x in ("Q-01", "Q-02", "Q-03", "KD-1", "KD-2", "KD-3")))
# 5 recommendations
rec = {m[1]: (m[2].strip().split(", "), ws(m[3])) for m in re.finditer(r"(?ms)^(G\d+) - IDs: ([^\n]*)\n\n(.*?)\n\n", REV)}
bl = {m[1]: m[0] for m in re.finditer(r"(?m)^- \*\*Group (G\d+) — .*$", a)}
chk("5 11 group lines; each ends with ChatGPT's recommendation word for word", len(rec) == len(bl) == 11 and all(bl[g].endswith(f"\"{rec[g][1]}\"") for g in rec), [g for g in rec if not bl.get(g, "").endswith(f"\"{rec[g][1]}\"")])
chk("5 all 11 marked NOT APPROVED", sum("CARRIED FORWARD - NOT APPROVED" in v for v in bl.values()) == 11)
chk("5 group lines list the sheet's and ChatGPT's IDs in the same order", all(re.search(r"findings: ([^)]*)\)", bl[g])[1].split(", ") == cov[g] == rec[g][0] for g in cov))
tit = dict(re.findall(r"(?m)^(G\d+) - (.*)$", SHEET))
chk("5 group titles are the sheet's", all(f"**Group {g} — {tit[g]} (" in bl[g] for g in bl))
# 6 OIR
ent = re.split(r"(?m)^### (?=A13-\d\d — )", o)[1:]; IDS = [f"A13-{n:02d}" for n in range(1, 7)]
F = ["Issue ID", "Topic", "Question or discrepancy", "Evidence", "Impact", "Owner", "Raised with Rama", "Next action", "Status", "Resolution"]
chk("6 6 entries A13-01 to A13-06 with the ten fields in order", [x[:6] for x in ent] == IDS and all(re.findall(r"(?m)^\| ([^|]+?) \| ", x)[1:] == F for x in ent))
sr = [l for l in o.split("\n") if re.match(r"\| A13-\d\d \|", l)]
chk("6 6 summary rows, 4 cells each", [l[2:8] for l in sr] == IDS and all(len(re.split(r"(?<!\\)\|", l)) == 6 for l in sr))
chk("6 every entry line is a two-cell row", all(len(re.split(r"(?<!\\)\|", l)) == 4 for x in ent for l in x.split("\n") if l.startswith("| ")))
sug = {m[1]: ws(m[2]) for m in re.finditer(r"(?ms)^(Q-0\d) - [^\n]*\n(.*?)\n\n", ANS[ANS.index("\n4. FUTURE"):])}
e = []
for n in (1, 2, 3):
    l = next(l for l in AUD if l.startswith(f"- **Q-0{n} ")); m = re.match(r"- \*\*Q-0\d \((.*?)\)\.\*\* (.*) Answers: (.*)\.$", l)
    x = ent[n - 1]
    if f"\"{m[2]}\"" not in x or f"issue sheet: {m[3]}." not in x: e.append((n, "question"))
    if not x.rstrip().endswith(f"\"{sug[f'Q-0{n}']}\" |"): e.append((n, "suggestion"))
    if "NOT APPROVED" not in x: e.append((n, "mark"))
    if any(i not in x for i in qr[f"Q-0{n}"]): e.append((n, "records"))
chk("6 the three questions are the AUDIT's words with its choices; ChatGPT's three suggestions word for word, NOT APPROVED", not e, e)
e = []; S = ws(SHEET[SHEET.index("4. THE LABEL"):SHEET.index("5. THE THREE ITEMS")])
for i, (k, x) in kd.items():
    t = ent[int(x[4:]) - 1].replace("\\|", "|"); k0 = heads[i][0]
    res = next(l for l in AUD[k0:] if l.startswith("- **Result and classification:** "))[33:].strip().replace("\\|", "|")
    a102 = next(l for l in AUD if l.startswith(f"- **{k} ({i})."))
    m = re.search(rf"{k} {i} \((G\d+)\): (.*?) Reading 1 \(no label\): (.*?) Reading 2 \(label\): (.*?) Your answer", S)
    for want in (f"{k}: the contested", f"record {i} ", f"\"{res}\"", f"\"{a102.split('.** ', 1)[1]}\"", f"gave it: {m[2]} Reading 1 (no label): {m[3]} Reading 2 (label): {m[4]} ", f"group {grp[i]}"):
        if want not in t: e.append((i, want[:80]))
chk("6 the three readings: record, result, the AUDIT's 10.2 text and the sheet's two readings word for word", not e, e)
chk("6 all six OPEN by Rama's answer", all("Rama answered OPEN" in x and "ANSWERED BY RAMA" not in x for x in ent))
quo = "I am leaving every historical question and every contested KNOWN DEFECT reading OPEN deliberately. I prefer to answer the historical questions across A01 to A20 together during Phase 2, when the full system context is available."
chk("6 Rama's reason quoted from the answer file", quo in ANS and all(quo in x for x in ent) and quo in a)
# 7, 8 general
tb, tn = (B / TF).read_text(encoding="utf-8").split("\n"), (N / TF).read_text(encoding="utf-8").split("\n")
td = [k for k in range(min(len(tb), len(tn))) if tb[k] != tn[k]]
def added(x, y):
    i = 0
    while i < min(len(x), len(y)) and x[i] == y[i]: i += 1
    k = 0
    while k < min(len(x), len(y)) - i and x[-1 - k] == y[-1 - k]: k += 1
    return y[i:len(y) - k]
hist = {f: added((B / f).read_text(encoding="utf-8").split("\n")[4], (N / f).read_text(encoding="utf-8").split("\n")[4]) for f in (AF, OF, TF)}
prose = {"AFR text": re.sub(r"(?m)^\| (KE|BK|RV)-\d\d \|.*$", "", a), "AFR own cells": "\n".join(" | ".join([r[1]] + r[12:]) for r in rows), "OIR": o,
         "TCR": "\n".join(added(tb[k], tn[k]) for k in td), **{f"history {f[:5]}": h for f, h in hist.items()}}
new = "\n".join(prose.values()) + a
chk("7 no gendered pronoun in the new text of Claude's", not re.search(r"\b(he|him|his|she|her|He|His)\b", "\n".join(prose.values())), re.findall(r".{30}\b(?:he|him|his|she|her|He|His)\b.{20}", "\n".join(prose.values()))[:5])
chk("7 no session link, no home path, no e-mail", not re.search(r"claude\.ai|/home/|/mnt/|session_|@[a-z]+\.", new))
TPL = re.compile(r"[{}]|join_ids|\bfor \w+ in (?:[A-Z]{1,4}\b|\()|\blambda\b|\bKDS\b|\bNone\b(?! (?:in the discussion|yet))|\\n|%s|\]\)|\(\[|\bf\"")
e = [(k, m[0], v[max(0, m.start() - 40):m.end() + 40]) for k, v in prose.items() for m in TPL.finditer(v)]
chk(f"8 no brace, code word or unexpanded expression in the new text ({sum(map(len, prose.values()))} characters outside the quoted AUDIT cells)", not e, e[:5])
at = "\n".join(AUD).replace("\\|", "|")
e = [(r[0], x) for r in rows for c in (r[2], r[4], *r[6:12]) for x in re.findall(r"[^\s]*[{}][^\s]*", c) if x.replace("\\|", "|") not in at]
chk("8 every brace in a quoted cell is the AUDIT's own", not e, e[:5])
con = [r[0] for r in rows if "KNOWN DEFECT contested" in r[10]]; unk = [r[0] for r in rows if r[10].startswith("UNKNOWN")]; isu = [r[0] for r in rows if r[10].startswith("ISSUE")]
cnt = lambda ids: j([str(sum(i.startswith(p) for i in ids)) for p in ("KE", "BK", "RV")])
en = next(l for l in a.split("\n") if l.startswith("**Entries:**"))
chk("8 Entries line: IDs and counts recomputed from the rows", f"contested readings: 3 ({j(con)}), none given" in en and f"items ({j(unk)})" in en and f"ISSUE {cnt(isu)}; UNKNOWN / NOT ESTABLISHED {cnt(unk)})" in en and "KNOWN DEFECT given: none" in en, en[:400])
chk("8 counts table", f"3 contested readings, none given, OPEN: {j(con)};" in a and "| ISSUE | 48 (" in a and "| UNKNOWN / NOT ESTABLISHED | 3 |" in a and a.rstrip().endswith("| **Entries** | **51** |") and (("T2" in a[a.index("### A13 counts"):]) == (KE14 == "T2")))
# 9 Topic Completion Register
s0 = next(k for k, l in enumerate(tb) if l.startswith("## A13 ")); s1 = next(k for k in range(s0 + 1, len(tb)) if tb[k].startswith("## "))
lab = lambda l: l.split(" | ")[0].strip("| ")
chk("9 TCR: the same number of lines; only the revision-history line and five A13 fields changed", len(tb) == len(tn) and td[0] == 4 and all(s0 < k < s1 for k in td[1:]) and [lab(tb[k]) for k in td[1:]] == ["Status", "STUDY", "AUDIT", "Issues raised with Rama", "Open issues"] and all(lab(tb[k]) == lab(tn[k]) for k in td[1:]), td)
A13 = {lab(l): l for l in tn[s0:s1] if l.startswith("| ")}
chk("9 TCR: the revision history only extended, 158th version", tn[4].startswith(tb[4] + " Hundred-and-fifty-eighth version, 2026-12-23: ") and tn[4].endswith("No other entry or topic changed."))
chk("9 TCR: A13 IN PROGRESS, M5 not started; record, approval and closure rows as before", A13["Status"].startswith("| Status | IN PROGRESS, since 2026-12-22") and "M5 (D-65; steps 9 to 13), not started" in A13["Status"] and A13["RECONCILED TOPIC RECORD"] == "| RECONCILED TOPIC RECORD | Not started (step 10). |" and A13["Closure date"] == "| Closure date | Not closed. |" and "None yet" in A13["Approval"])
stale = ["is next", "not asked yet", "has been raised with Rama", "has been raised yet", "has been created yet", "only after that review"]
chk("9 TCR: no stale sentence left in the A13 entry", not any(x in l for x in stale for l in A13.values()), [x for x in stale for l in A13.values() if x in l])
ir, oi = A13["Issues raised with Rama"], A13["Open issues"]
chk("9 TCR: IDs and counts equal the two registers", all(x in ir for x in (f"({48 - n2} findings)", "48 entries AGREED", f"({j(unk)}) stay unchanged, with no treatment", "A13-01 to A13-03", "A13-04 to A13-06", "41 entries")) and f"of {j(list(kd))}, answered OPEN" in oi and f"bear on, {j(sum((qr[k] for k in sorted(qr)), []))}, are" in oi and sum(r[14] == "AGREED" for r in rows) == 48, (ir[:200], oi[:300]))
chk("9 TCR: the lists of earlier topics' open issues unchanged", oi.endswith(tb[td[5]].split("No new A13 issue has been created yet. ")[1]))
print(f"{ok} PASS, {bad} FAIL")
