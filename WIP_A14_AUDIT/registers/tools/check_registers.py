"""check_registers.py BASE_DIR NEW_DIR ANSWERS_FILE [ISSUE_SHEET_DIR] : independent check of the A14 register change (does not import the builder or the sheet's data file)."""
import re, runpy, sys
from pathlib import Path
B, N, ANS = Path(sys.argv[1]), Path(sys.argv[2]), runpy.run_path(sys.argv[3])
AF, OF, TF = "AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md", "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
AUD = Path("/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A14_ALERTS_AND_NOTIFICATIONS/A14_AUDIT_2026-12-25.md").read_text(encoding="utf-8").split("\n")
P = Path(sys.argv[4] if len(sys.argv) > 4 else "/mnt/project-files/a14/issue_sheet")
rd = lambda p: p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
S1, S2, S3 = (rd(next((P / "final").glob(f"*PART_{n}_*"))) for n in (1, 2, 3))
ANF = rd(next((P / "answers").glob("RAMA_A14_ISSUE_SHEET_ANSWERS*.txt"))); CNF = rd(next((P / "answers").glob("RAMA_A14_READBACK_CONFIRMATION*.txt")))
REV = rd(next((P / "chatgpt").glob("*ISSUE_SHEET_REVIEW_2026-12-25.txt")))
PX = ("SV", "DV", "WT", "OW", "NC", "JN", "TE"); X = r"(?:SV|DV|WT|OW|NC|JN|TE)-\d\d"; STAT = "T1 AGREED — CARRIED FORWARD TO PHASE 2"
ok = bad = 0
def chk(name, cond, info=""):
    global ok, bad
    if cond: ok += 1; print("PASS", name)
    else: bad += 1; print("FAIL", name, info)
ws = lambda s: re.sub(r"\s+", " ", s).strip()
j = lambda x: ", ".join(x[:-1]) + " and " + x[-1] if len(x) > 1 else x[0]
un = lambda s: s.replace("\\|", "|")
# 1 base text untouched
for f, tag in ((AF, "Eighty-ninth"), (OF, "Ninety-eighth")):
    b, n = (B / f).read_text(encoding="utf-8").split("\n"), (N / f).read_text(encoding="utf-8").split("\n")
    d = [k for k in range(len(b) - 1) if b[k] != n[k]]
    chk(f"1 {f}: only the revision-history line changed among the old lines", len(d) == 1 and n[d[0]].startswith(b[d[0]] + f" {tag} version, {ANS['ISO']}: ") and b[-1] == "" and n[len(b) - 1] == "" and n[len(b)].startswith("## A14 — "), d[:5])
    chk(f"1 {f}: ends with one newline, no trailing spaces in the new lines, no tab", n[-1] == "" and n[-2] != "" and not any(l != l.rstrip() or "\t" in l for l in n[len(b):]))
a = (N / AF).read_text(encoding="utf-8"); a = a[a.index("\n## A14 — "):]
o = (N / OF).read_text(encoding="utf-8"); o = o[o.index("\n## A14 — "):]
# 2 rows against the AUDIT
s15 = AUD.index(next(l for l in AUD if l.startswith("## 15. ")))
order = [m[1] for l in AUD[s15:] if (m := re.match(rf"\| ({X}) \|", l))]
heads = {m[1]: (k, m[2]) for k, l in enumerate(AUD) if (m := re.match(rf"##### ({X}) — (.*)$", l))}
rows = [[c.strip() for c in re.split(r"(?<!\\)\|", l)[1:-1]] for l in a.split("\n") if re.match(rf"\| {X} \|", l)]
chk("2 47 rows, 15 cells each, in the AUDIT's order", [r[0] for r in rows] == list(heads) == order and all(len(r) == 15 for r in rows) and len(rows) == 47)
names = ["Intended behaviour and source", "Actual code path", "Actual behaviour and effective value", "Evidence", "Result and classification", "Severity or impact"]
full = 0; e = []; eb = []
for r in rows:
    k0, title = heads[r[0]]
    k1 = next(k for k in range(k0 + 1, len(AUD)) if AUD[k].startswith("#"))
    for c, nm in zip(r[6:12], names):
        m = re.match(r"(.*) \(AUDIT line (\d+)\)$", c)
        if not m: e.append((r[0], nm, "no line")); continue
        ln = int(m[2]); src = AUD[ln - 1]
        if not (k0 < ln - 1 < k1 and src.startswith(f"- **{nm}:** ")): e.append((r[0], nm, "wrong line")); continue
        if un(m[1]) != un(src[len(f"- **{nm}:** "):].strip()): e.append((r[0], nm, "differs"))
        else: full += 1
    for c, nm in ((r[2], "Area and flow"), (r[4], "Issue category")):   # origin (b)
        src = next(l for l in AUD[k0:k1] if l.startswith(f"- **{nm}:** "))[len(f"- **{nm}:** "):].strip()
        if un(c) != un(src): eb.append((r[0], nm, "differs"))
    if not un(title).startswith(un(r[3]) + " ("): eb.append((r[0], "finding"))
    c15 = [un(c.strip()) for c in re.split(r"(?<!\\)\|", next(l for l in AUD[s15:] if l.startswith(f"| {r[0]} | ")))[1:-1]]
    if c15[1] != un(r[1]): eb.append((r[0], "component", r[1]))
    if c15[2] != un(r[3]): eb.append((r[0], "finding, section 15", r[3]))
    h = next(l for l in reversed(AUD[:k0]) if re.match(r"#{2,3} \d", l))
    if r[5] != f"{re.match(r'#+ ([0-9]+(?:[.][0-9]+)?)', h)[1]}, {r[0]}": eb.append((r[0], "AUDIT record", r[5], h[:30]))
chk(f"2 (a) AUDIT text with its line: the 6 cells \"Intended behaviour and its source\" to \"Severity or impact\" of each of the 47 rows are the AUDIT's own words, in full, at the AUDIT line they give: {full} cells", not e and full == 282 and "(…)" not in "".join(c for r in rows for c in r[6:12]), e[:6])
chk("2 (b) from the AUDIT without a line: \"Finding ID\", \"AUDIT record\", \"Component\", \"Finding\", \"Area and flow\" and \"Issue category\" of each row equal the AUDIT's record and its section 15; none gives an AUDIT line", not eb and not any("AUDIT line" in c for r in rows for c in r[:6]), eb[:6])
chk("2 (c) not AUDIT text: \"Raised with Rama\", \"Agreed treatment\" and \"Status\" of each row give no AUDIT line; their content is checked against the issue sheet, Rama's answers and the confirmation in checks 3, 4 and 6", not any("AUDIT line" in c for r in rows for c in r[12:]) and all(ANS["DAY"] in r[12] and "read-back confirmed by Rama on " in r[12] for r in rows))
hd = [c.strip() for c in next(l for l in a.split("\n") if l.startswith("| Finding ID |")).strip("|").split("|")]
hb = next(l for l in a.split("\n") if l.startswith("**How this section is built:**")); pa, pb, pc = (hb[hb.index(x):hb.index(y)] for x, y in (("(a) ", "(b) "), ("(b) From", "(c) Not"), ("(c) Not", "The section is added")))
org = ["a" if all(re.search(r"\(AUDIT line \d+\)$", r[k]) for r in rows) else "b" if k < 6 else "c" for k in range(15)]
chk("2 the section's own description puts each of the 15 columns under the origin that its cells show: 6 (a), 6 (b), 3 (c)", "".join(org) == "b" * 6 + "a" * 6 + "c" * 3 and all((f"\"{h}\"" in {"a": pa, "b": pb, "c": pc}[o1]) and sum(f"\"{h}\"" in p for p in (pa, pb, pc)) == 1 for h, o1 in zip(hd, org)) and "every field cell" not in a and "in full, and each gives its AUDIT line" in pa, list(zip(hd, org)))
# 3 treatments against the sheet and Rama's answers
cov = {m[1]: re.findall(X, m[2]) for m in re.finditer(r"Rama's treatment for (G\d+) .*\n  Covers: ((?:.*\n)+?)(?=\n|-{20}|={20}|END|\Z)", S2 + "\n" + S3)}
chk("3 the sheet's 8 groups hold 42 findings, each once; Rama's file names every group", len(cov) == 8 and sum(map(len, cov.values())) == 42 and len({i for v in cov.values() for i in v}) == 42 and set(ANS["TREAT"]) == set(cov) and "T1 for all eight groups: G1, G2, G3, G4, G5, G6, G7 and G8." in ANF and "No individual finding is to receive a different treatment." in ANF and set(ANS["TREAT"].values()) == {"T1"} and not ANS["EXC"], {g: len(v) for g, v in cov.items()})
grp = {i: g for g, v in cov.items() for i in v}; e = []
for r in rows:
    if r[0] in grp:
        if not r[13].startswith(f"A14 group {grp[r[0]]}, T1: carried forward as a Phase 2 input") or r[14] != STAT or f"group {grp[r[0]]};" not in r[12] or not r[10].startswith("ISSUE"): e.append(r[0])
    elif r[14] != "UNKNOWN / NOT ESTABLISHED (no treatment)" or not r[13].startswith("Not applicable") or not r[10].startswith("UNKNOWN"): e.append(r[0])
chk("3 group, treatment and status of all 47 rows match the sheet's groups and Rama's answers: T1 42, UNKNOWN 5", not e and (sum(", T1:" in r[13] for r in rows), sum(r[14].startswith("UNKNOWN") for r in rows), len(rows)) == (42, 5, 47), e)
split = "T1 for all 8 groups (42 findings)"
# 4 questions, readings and conflicts
qr = {m[1]: re.findall(X, m[2]) for m in re.finditer(r"(?m)^(Q-0\d)   Record: (.*?)   Group", S1)}
q = {i: (k, f"A14-{int(k[2:]):02d}") for k, v in qr.items() for i in v}
kd = {m[2]: (m[1], f"A14-{int(m[1][3:]) + 2:02d}") for m in re.finditer(rf"(?m)^\s+(KD-\d+)\s+({X}) \(G\d+\):", S1)}
aq = {m[1]: re.findall(X, m[2]) for l in AUD if (m := re.match(r"- \*\*(Q-0\d) \((.*?)\)\.\*\*", l))}
ak = {m[2]: m[1] for l in AUD if (m := re.match(rf"- \*\*(KD-\d) \(({X})\)\.\*\*", l))}
chk("4 the sheet's questions and readings and their records are the AUDIT's (sections 14.1 and 14.2)", aq == qr == {"Q-01": ["SV-04", "DV-02"], "Q-02": ["OW-01"]} and ak == {i: v[0] for i, v in kd.items()} == {"DV-02": "KD-1", "WT-05": "KD-2"}, (aq, qr, ak, kd))
e = []
for r in rows:
    w = r[12]; exp = {x[r[0]][1] for x in (q, kd) if r[0] in x}
    if set(re.findall(r"\bA14-\d\d\b", w)) != exp: e.append((r[0], w))
    if r[0] in q and f"question {q[r[0]][0]}" not in w: e.append(r[0])
    if r[0] in kd and f"reading {kd[r[0]][0]}," not in w: e.append(r[0])
    if ("KNOWN DEFECT contested" in r[10]) != (r[0] in kd): e.append((r[0], "contested"))
chk("4 questions and contested readings named in exactly the right rows", len(kd) == 2 and len(q) == 3 and not e, e)
s143 = "\n".join(AUD); s143 = s143[s143.index("### 14.3 "):s143.index("### 14.4 ")]; L11 = next(l for l in s143.split("\n") if l.startswith("- The other eleven"))
ic = {}
for m in re.finditer(rf"((?:IC-\d\d(?: and )?)+) \(({X})\)", L11): ic.setdefault(m[2], []).extend(re.findall(r"IC-\d\d", m[1]))
allic = sorted(c for v in ic.values() for c in v)
got = {r[0]: re.findall(r"IC-\d\d", r[12]) for r in rows if re.search(r"IC-\d\d", r[12])}
named = {m[2]: re.findall(r"IC-\d\d", m[1]) for m in re.finditer(rf"((?:IC-\d\d(?: and )?)+) with ({X})", next(l for l in a.split("\n") if l.startswith("R-1, OPEN.")))}
chk("4 the eleven conflicts without a question stand in exactly the rows and in the R-1 paragraph as in the AUDIT's section 14.3, each once", len(allic) == len(set(allic)) == 11 and got == ic == named, (ic, got, named))
s_ic = {m[2]: re.findall(r"IC-\d\d", m[1]) for m in re.finditer(rf"(?m)^      (IC-\d\d) \(({X})\):", S1)}
chk("4 the same eleven are the sheet's (section 6) and stand there as \"Left open\"", sorted(m[1] for m in re.finditer(rf"(?m)^      (IC-\d\d) \(({X})\):", S1)) == allic == sorted(re.findall(r"Left open \((IC-\d\d)\)", S2 + S3)))
# 5 recommendations
rec = {m[1]: (re.findall(X, m[2]), ws(m[3])) for m in re.finditer(r"(?ms)^(G\d+) - IDs: ([^\n]+)\n\n(.*?)\n\n", REV + "\n\n")}
bl = {m[1]: m[0] for m in re.finditer(r"(?m)^- \*\*Group (G\d+) — .*$", a)}
chk("5 8 group lines; each ends with ChatGPT's recommendation word for word", len(rec) == len(bl) == 8 and all(bl[g].endswith(f"\"{rec[g][1]}\"") for g in rec), [g for g in rec if not bl.get(g, "").endswith(f"\"{rec[g][1]}\"")])
chk("5 each marked CARRIED FORWARD - NOT APPROVED, with Rama's choice T1", all("CARRIED FORWARD - NOT APPROVED" in v and "Rama's choice: T1, carry forward as a Phase 2 input." in v for v in bl.values()))
chk("5 group lines list the sheet's and ChatGPT's IDs in the same order, with the right count", all((m := re.search(r"\((\d+) findings: ([^)]*)\)", bl[g])) and m[2].split(", ") == cov[g] == rec[g][0] and int(m[1]) == len(cov[g]) for g in cov))
tit = dict(re.findall(r"(?m)^(G\d+) - (.*)$", S2 + "\n" + S3))
chk("5 group titles are the sheet's", all(f"**Group {g} — {tit[g]} (" in bl[g] for g in bl))
e = [g for g in bl if set(re.findall(r"\bKD-\d+\b", bl[g].split("Phase 2 consideration")[0])) != {kd[i][0] for i in cov[g] if i in kd} or set(re.findall(r"\bQ-0\d\b", bl[g].split("Phase 2 consideration")[0])) != {q[i][0] for i in cov[g] if i in q} or set(re.findall(r"\bA14-\d\d\b", bl[g])) != {x[i][1] for x in (q, kd) for i in cov[g] if i in x}]
chk("5 group lines name exactly their questions and contested readings, with the register IDs", not e, e)
# 6 OIR
ent = re.split(r"(?m)^### (?=A14-\d\d — )", o)[1:]; IDS = [f"A14-{n:02d}" for n in range(1, 5)]
F = ["Issue ID", "Topic", "Question or discrepancy", "Evidence", "Impact", "Owner", "Raised with Rama", "Next action", "Status", "Resolution"]
chk("6 4 entries A14-01 to A14-04 with the ten fields in order", [x[:6] for x in ent] == IDS and all(re.findall(r"(?m)^\| ([^|]+?) \| ", x)[1:] == F for x in ent))
sr = [l for l in o.split("\n") if re.match(r"\| A14-\d\d \|", l)]
chk("6 4 summary rows, 4 cells each", [l[2:8] for l in sr] == IDS and all(len(re.split(r"(?<!\\)\|", l)) == 6 for l in sr))
chk("6 every entry line is a two-cell row", all(len(re.split(r"(?<!\\)\|", l)) == 4 for x in ent for l in x.split("\n") if l.startswith("| ")))
sug = {m[1]: ws(m[2]) for m in re.finditer(r"(?ms)^(Q-0\d) \([^\n]+\n\nRama's answer: OPEN\.\n\nChatGPT's suggestion for the new system:\n(.*?)\n\n", REV)}
e = []; cell = lambda x, k: next(l for l in x.split("\n") if l.startswith(f"| {k} | "))
for n in (1, 2):
    k = f"Q-0{n}"; l = next(l for l in AUD if l.startswith(f"- **{k} ")); txt = l.split(".** ", 1)[1]; x = ent[n - 1]
    ch = ws(re.search(rf"(?s){k}   Record.*?own words\):\n(.*?)\n  Answer:", S1)[1]); did = ws(re.search(rf"(?s){k}   Record.*?What the old system did: (.*?)\n  Your choice", S1)[1])
    if f"\"{txt}\"" not in x or f"issue sheet: {ch}." not in ws(x): e.append((k, "question or choices", ch))
    if did not in ws(cell(x, "Evidence")): e.append((k, "what the old system did", did))
    if not x.rstrip().split("\n")[-1].endswith(f"\"{sug[k]}\" |") or "NOT APPROVED" not in x: e.append((k, "suggestion"))
    for i in qr[k]:
        t = un(AUD[heads[i][0]]); res = next(c for c in [re.split(r"(?<!\\)\|", z)[4].strip() for z in AUD[s15:] if z.startswith(f"| {i} |")])
        if f"{i} (section " not in x or f"\"{res}\"" not in x or not re.search(rf"{i}\b[^|]*?: T1 treatment AGREED, carried forward to Phase 2 \(group {grp[i]}\)", x): e.append((k, i))
chk("6 the two questions: the AUDIT's words, the sheet's choices and description, the records with result and treatment, ChatGPT's two suggestions word for word, NOT APPROVED", not e, e)
e = []; S = ws(S1)
for i, (k, x) in kd.items():
    t = un(ent[int(x[4:]) - 1]); k0 = heads[i][0]
    res = un(next(l for l in AUD[k0:] if l.startswith("- **Result and classification:** "))[33:].strip()); sev = un(next(l for l in AUD[k0:] if l.startswith("- **Severity or impact:** "))[26:].strip())
    a142 = next(l for l in AUD if l.startswith(f"- **{k} ({i})."))
    m = re.search(rf"{k} {i} \((G\d+)\): (.*?) Reading 1 \(no label\): (.*?) Reading 2 \(label\): (.*?) Your answer", S)
    for want in (f"{k}: the contested", f"record {i} ", f"\"{res}\"", f"\"{sev}\"", f"\"{a142.split('.** ', 1)[1]}\"", f"gave it: {m[2]} Reading 1 (no label): {m[3]} Reading 2 (label): {m[4]} ", f"group {grp[i]}", f"{grp[i]}, T1, "):
        if want not in t: e.append((i, want[:80]))
    if not re.search(r"If .*: KNOWN DEFECT \(provisional\)\. If\b.*: no label\.", a142): e.append((i, "order of the AUDIT's readings"))
chk("6 the two contested readings: record, result, severity, the AUDIT's 14.2 text and the sheet's two readings word for word", not e, e)
chk("6 all four OPEN by Rama's answer", all("Rama answered OPEN" in x and "ANSWERED BY RAMA" not in x for x in ent) and all(re.search(rf"{k}[^\n]*: OPEN\.", ANF) for k in ("Q-01", "Q-02", "KD-1", "KD-2", "R-1", "R-2")))
RW = ("RAMA_T", "RAMA_X", "RAMA_Q", "RAMA_K", "RAMA_R1", "RAMA_R1B", "RAMA_R2", "RAMA_S", "RAMA_S1", "RAMA_S2", "MEAN")
chk("6 every quotation of Rama's in the new text is word for word in Rama's file or confirmation, and stands where it belongs", all(ANS[k] in ws(ANF) and ANS[k] in a for k in RW) and ANS["CONFIRM"] in CNF and ANS["CONFIRM"] in a and all(ANS["RAMA_Q"] in x and ANS["CONFIRM"] in x for x in ent[:2]) and all(ANS["RAMA_K"] in x and ANS["RAMA_Q"] not in x and ANS["CONFIRM"] in x for x in ent[2:]) and ANS["RAMA_R1"] in o)
A13W = "I prefer to answer the historical questions across A01 to A20 together during Phase 2, when the full system context is available."
chk("6 Rama's preference quoted as the A13 section holds it", A13W in (B / AF).read_text(encoding="utf-8") and A13W in a)
chk("6 R-1 and R-2: recorded as OPEN in the three registers, no conflict entry made or ruled out, no A06 text changed", all("R-1" in x and "R-2" in x for x in (a, o)) and "makes no entry for them in the Open Issues Register and rules none out" in a and "have no entry in this version, and none is ruled out" in o and "Neither text of A06 is changed" in a and "no text of A06 is changed" in o and not any(c in x for c in allic for x in ent))
chk("6 the two conflicts with a question stand in their entries: IC-03 (A14-01 and A14-03) and IC-14 (A14-02); A14-04 names none", [sorted(set(re.findall(r"IC-\d\d", x))) for x in ent] == [["IC-03"], ["IC-14"], ["IC-03"], []] and "Two carry a question: IC-03 (Q-01, and KD-1 beside it) and IC-14 (Q-02)." in s143)
base_a, base_o = (B / AF).read_text(encoding="utf-8"), (B / OF).read_text(encoding="utf-8")
chk("6 the four earlier findings named beside A14's have their rows in the register, unchanged: A03 E-01, A10 AS-08, A11 XF-10 and A01 C37", all(re.search(rf"(?m)^\| {i} \|", base_a) for i in ("E-01", "AS-08", "XF-10", "C37")) and "Each of these four keeps its result, owner and treatment." in a)
s43 = "\n".join(AUD); s43 = s43[s43.index("### 4.3 "):s43.index("### 4.4 ")]; inh = re.findall(r"(?m)^\| (A\d\d-\d\d) \|", s43)
chk("6 the 15 inherited entries exist in the Open Issues Register and are named with their number only", len(inh) == 15 and all(f"### {i} — " in base_o for i in inh) and "The 15 entries of earlier topics whose Owner field names A14" in a and "The 15 entries of earlier topics whose Owner field names A14" in o)
# 7, 8 general
tb, tn = (B / TF).read_text(encoding="utf-8").split("\n"), (N / TF).read_text(encoding="utf-8").split("\n")
td = [k for k in range(min(len(tb), len(tn))) if tb[k] != tn[k]]
def added(x, y):
    i = 0
    while i < min(len(x), len(y)) and x[i] == y[i]: i += 1
    while i and x[i - 1] != " ": i -= 1                          # whole words only
    k = 0
    while k < min(len(x), len(y)) - i and x[-1 - k] == y[-1 - k]: k += 1
    while k and x[len(x) - k] != " ": k -= 1
    return y[i:len(y) - k]
hist = {f: added((B / f).read_text(encoding="utf-8").split("\n")[4], (N / f).read_text(encoding="utf-8").split("\n")[4]) for f in (AF, OF, TF)}
prose = {"AFR text": re.sub(rf"(?m)^\| {X} \|.*$", "", a), "AFR own cells": "\n".join(" | ".join([r[1]] + r[12:]) for r in rows), "OIR": o,
         "TCR": "\n".join(added(tb[k], tn[k]) for k in td), **{f"history {f[:5]}": h for f, h in hist.items()}}
new = "\n".join(prose.values()) + a
chk("7 no gendered pronoun in the new text of Claude's", not re.search(r"\b(he|him|his|she|her|He|His)\b", "\n".join(prose.values())), re.findall(r".{30}\b(?:he|him|his|she|her|He|His)\b.{20}", "\n".join(prose.values()))[:5])
chk("7 no session link, no home path, no e-mail address", not re.search(r"claude\.ai|/home/|/mnt/|session_|@[a-z]+\.", new))
TPL = re.compile(r"[{}]|join_ids|\bfor \w+ in (?:[A-Z]{1,4}\b|\()|\blambda\b|\bKDS\b|\bNone\b(?! (?:in the discussion|yet))|\\n|%s|\]\)|\(\[|\bf\"|TEST WORDS|a20|A20-0")
e = [(k, m[0], v[max(0, m.start() - 40):m.end() + 40]) for k, v in prose.items() for m in TPL.finditer(v)]
chk(f"8 no brace, code word, test word or unexpanded expression in the new text ({sum(map(len, prose.values()))} characters outside the quoted AUDIT cells)", not e, e[:5])
con = [r[0] for r in rows if "KNOWN DEFECT contested" in r[10]]; giv = [r[0] for r in rows if r[10].startswith("ISSUE; KNOWN DEFECT (provisional)")]; unk = [r[0] for r in rows if r[10].startswith("UNKNOWN")]; isu = [r[0] for r in rows if r[10].startswith("ISSUE")]
cnt = lambda ids: j([str(sum(i.startswith(p) for i in ids)) for p in PX])
en = next(l for l in a.split("\n") if l.startswith("**Entries:**"))
chk("8 Entries line: IDs and counts recomputed from the rows and equal to the AUDIT's section 16.1", f"contested readings: 2 ({j(con)}), none given" in en and f"items ({j(unk)})" in en and f"ISSUE {cnt(isu)}; UNKNOWN / NOT ESTABLISHED {cnt(unk)})" in en and f"KNOWN DEFECT given: 4 ({j(giv)}), provisional" in en and "| **Total** | 42 | 5 | 50 | 97 | 4 | 2 |" in "\n".join(AUD) and "the 50 MATCH items" in en, en[:500])
chk("8 counts table", f"4 given, provisional: {j(giv)}; 2 contested readings, none given, OPEN: {j(con)};" in a and "| ISSUE | 42 (" in a and "| UNKNOWN / NOT ESTABLISHED | 5 |" in a and a.rstrip().endswith("| **Entries** | **47** |"))
chk("8 the treatments in words are the same in all three registers", all(split in x for x in (a, hist[AF], hist[OF], o, prose["TCR"], hist[TF])))
chk("8 what the agreement to T1 means: Rama's own sentences word for word, and the limit named in the new text on the status", ANS["MEAN"] in a and "agrees the treatment only and finally accepts or approves no finding" in hist[AF] and "finally accepts or approves no underlying finding" in prose["TCR"])
T1D = "T1, agree to carry the finding forward as a Phase 2 input for examination and resolution; this is agreement to the treatment only and does not finally accept the underlying finding or its interpretation"
chk("8 the T1 definition as ChatGPT gave it for A17, once; 'agree with the finding' stands only in T2's definition", a.count(T1D) == 1 and base_a.count(T1D) == 2 and a.count("agree with the finding") == 1 and "; T2, agree with the finding but do not carry it forward; T3, leave the treatment OPEN." in a and "agree with the finding" not in o + prose["TCR"], base_a.count(T1D))
un_ag = [m.group() for m in re.finditer(r".{40}(?<!T1 )(?<!T1 treatment )(?<!treatment of all 42 is )(?<!the label )(?<!treatment )AGREED.{20}", a[:a.index("### A14 findings")] + o + prose["TCR"] + "".join(hist.values()))]
chk("8 no unqualified AGREED in the new text", not un_ag, un_ag[:4])
chk("8 the precision to WT-01 as ChatGPT gave it: its text says that the AUDIT is unchanged", "the finding holds when the closing command of the mail session" in a and "It changes no result, and the AUDIT's text, which the row gives, is unchanged" in a)
# 9 Topic Completion Register
s0 = next(k for k, l in enumerate(tb) if l.startswith("## A14 ")); s1 = next(k for k in range(s0 + 1, len(tb)) if tb[k].startswith("## "))
lab = lambda l: l.split(" | ")[0].strip("| ")
chk("9 TCR: the same number of lines; only the revision-history line and five A14 fields changed", len(tb) == len(tn) and td[0] == 4 and all(s0 < k < s1 for k in td[1:]) and [lab(tb[k]) for k in td[1:]] == ["Status", "STUDY", "AUDIT", "Issues raised with Rama", "Open issues"] and all(lab(tb[k]) == lab(tn[k]) for k in td[1:]), td)
T = {lab(l): l for l in tn[s0:s1] if l.startswith("| ")}
chk("9 TCR: the revision history only extended, 182nd version", tn[4].startswith(tb[4] + f" Hundred-and-eighty-second version, {ANS['ISO']}: ") and tn[4].endswith("No other entry or topic changed."))
chk("9 TCR: A14 IN PROGRESS, M5 not started; record, approval and closure rows as before", T["Status"].startswith("| Status | IN PROGRESS, opened by Rama's decision D-74") and "M5 (steps 9 to 13), not started" in T["Status"] and T["RECONCILED TOPIC RECORD"] == "| RECONCILED TOPIC RECORD | Not started (step 10). |" and T["Closure date"] == "| Closure date | Not closed. |" and "None yet" in T["Approval"])
stale = ["is next", "not asked yet", "has been raised with Rama", "has been raised yet", "has been created yet", "only after that review", "OPEN FOR RAMA at this stage", "no new question for Rama"]
chk("9 TCR: no stale sentence left in the A14 entry", not any(x in l for x in stale for l in T.values()), [x for x in stale for l in T.values() if x in l])
ir, oi = T["Issues raised with Rama"], T["Open issues"]
chk("9 TCR: IDs and counts equal the two registers", all(x in ir for x in ("42 entries \"" + STAT + "\"", f"({j(unk)}) stay unchanged, with no treatment", f"({j(giv)}) are unchanged", "A14-01 and A14-02", "A14-03 and A14-04", "the 15 entries")) and "KD-1 of DV-02 and KD-2 of WT-05, answered OPEN" in oi and f"bear on {j(sum((qr[k] for k in sorted(qr)), []))})" in oi and f"({j(allic)}, each with its finding" in oi and sum(r[14] == STAT for r in rows) == 42, (ir[:200], oi[:300]))
chk("9 TCR: the list of earlier topics' open issues unchanged and equal to the AUDIT's 15", oi.endswith(tb[td[5]].split("No new A14 issue has been raised yet. ")[1]) and f"({j(inh)})" in oi)
print(f"{ok} PASS, {bad} FAIL")
