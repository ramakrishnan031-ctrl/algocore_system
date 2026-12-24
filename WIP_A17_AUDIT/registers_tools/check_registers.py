"""check_registers.py BASE_DIR NEW_DIR ANSWERS_FILE : independent check of the A17 register change (does not import the builder)."""
import re, runpy, sys
from pathlib import Path
B, N, ANS = Path(sys.argv[1]), Path(sys.argv[2]), runpy.run_path(sys.argv[3])
AF, OF, TF = "AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md", "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
AUD = Path("/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A17_DEPLOYMENT_ENVIRONMENT_SECURITY_CONTROLS_AND_DEPENDENCIES/A17_AUDIT_2026-12-24.md").read_text(encoding="utf-8").split("\n")
P = Path(sys.argv[4] if len(sys.argv) > 4 else "/mnt/project-files/a17/issue_sheet")
rd = lambda p: p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
S1, S2, S3 = (rd(next((P / "final").glob(f"*PART_{n}_*"))) for n in (1, 2, 3))
RB = next((P / "readback").glob("*REV1*.txt"))
REV = rd(next((P / "chatgpt").glob("*COMBINED_ISSUE_SHEET_REVIEW_2026-12-24.txt")))
X = r"(?:UN|DH|SE|DD)-\d\d"; STAT = "T1 AGREED — CARRIED FORWARD TO PHASE 2"
ok = bad = 0
def chk(name, cond, info=""):
    global ok, bad
    if cond: ok += 1; print("PASS", name)
    else: bad += 1; print("FAIL", name, info)
ws = lambda s: re.sub(r"\s+", " ", s).strip()
j = lambda x: ", ".join(x[:-1]) + " and " + x[-1] if len(x) > 1 else x[0]
un = lambda s: s.replace("\\|", "|")
# 1 base text untouched
for f, tag in ((AF, "Eighty-fifth"), (OF, "Ninety-fourth")):
    b, n = (B / f).read_text(encoding="utf-8").split("\n"), (N / f).read_text(encoding="utf-8").split("\n")
    d = [k for k in range(len(b) - 1) if b[k] != n[k]]
    chk(f"1 {f}: only the revision-history line changed among the old lines", len(d) == 1 and n[d[0]].startswith(b[d[0]] + f" {tag} version, {ANS['ISO']}: ") and b[-1] == "" and n[len(b) - 1] == "" and n[len(b)].startswith("## A17 — "), d[:5])
    chk(f"1 {f}: ends with one newline, no trailing spaces in the new lines, no tab", n[-1] == "" and n[-2] != "" and not any(l != l.rstrip() or "\t" in l for l in n[len(b):]))
a = (N / AF).read_text(encoding="utf-8"); a = a[a.index("\n## A17 — "):]
o = (N / OF).read_text(encoding="utf-8"); o = o[o.index("\n## A17 — "):]
# 2 rows against the AUDIT
s11 = AUD.index(next(l for l in AUD if l.startswith("## 12. ")))
order11 = [m[1] for l in AUD[s11:] if (m := re.match(rf"\| ({X}) \|", l))]
heads = {m[1]: (k, m[2]) for k, l in enumerate(AUD) if (m := re.match(rf"##### ({X}) — (.*)$", l)) and m[1] in order11}
rows = [[c.strip() for c in re.split(r"(?<!\\)\|", l)[1:-1]] for l in a.split("\n") if re.match(rf"\| {X} \|", l)]
chk("2 45 rows, 15 cells each, in the AUDIT's order", [r[0] for r in rows] == list(heads) == order11 and all(len(r) == 15 for r in rows) and len(rows) == 45)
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
        src = un(src[len(f"- **{nm}:** "):].strip()); t = un(m[1])
        if t.endswith(" (…)"):
            short += 1
            if not src.startswith(t[:-4].rstrip()) or nm not in (names[0], names[2]): e.append((r[0], nm, "not an opening"))
        else:
            full += 1
            if t != src: e.append((r[0], nm, "differs"))
    for c, nm in ((r[2], "Area and flow"), (r[4], "Issue category")):
        src = next(l for l in AUD[k0:k1] if l.startswith(f"- **{nm}:** "))[len(f"- **{nm}:** "):].strip()
        if un(c) != un(src): e.append((r[0], nm, "differs"))
    if not un(title).startswith(un(r[3]) + " ("): e.append((r[0], "finding"))
    t11 = next(l for l in AUD[s11:] if l.startswith(f"| {r[0]} | "))
    if un([c.strip() for c in re.split(r"(?<!\\)\|", t11)[1:-1]][1]) != un(r[1]): e.append((r[0], "component", r[1]))
chk("2 the \"actual behaviour\" cells of DH-01, DH-05 and SE-06 are given in full", all(" (…) (AUDIT line" not in r[8] for r in rows if r[0] in ("DH-01", "DH-05", "SE-06")))
chk(f"2 every field cell is the AUDIT's own words at its AUDIT line ({full} in full, {short} openings)", not e, e[:6])
# 3 treatments against the sheet and Rama's answers
cov = {m[1]: re.findall(X, m[2]) for m in re.finditer(r"Rama's treatment for (G\d+) .*\n  Covers: ((?:.*\n)+?)(?=\n|-{20}|={20}|\Z)", S2 + "\n" + S3)}
chk("3 the sheet's 11 groups hold 41 findings, each once; the answers name every group", len(cov) == 11 and sum(map(len, cov.values())) == 41 and len({i for v in cov.values() for i in v}) == 41 and set(ANS["TREAT"]) == set(cov), {g: len(v) for g, v in cov.items()})
grp = {i: g for g, v in cov.items() for i in v}; e = []
want_t = {i: ANS["EXC"].get(i, ANS["TREAT"][grp[i]]) for i in grp}
for r in rows:
    if r[0] in grp:
        w = f"A17 group {grp[r[0]]}, {want_t[r[0]]}: " + {"T1": "carried forward as a Phase 2 input", "T2": "agreed, not carried forward"}[want_t[r[0]]]
        if not r[13].startswith(w) or r[14] != STAT or f"group {grp[r[0]]};" not in r[12] or not r[10].startswith("ISSUE"): e.append(r[0])
        if ("A03 E-05" in r[13]) != (r[0] == "UN-06"): e.append((r[0], "E-05"))
    elif r[14] != "UNKNOWN / NOT ESTABLISHED (no treatment)" or not r[13].startswith("Not applicable") or not r[10].startswith("UNKNOWN"): e.append(r[0])
chk("3 group, treatment and status of all 45 rows match the sheet's groups and Rama's answers", not e, e)
n1, n2 = (sum(v == t for v in want_t.values()) for t in ("T1", "T2"))
chk(f"3 T1 {n1}, T2 {n2}, UNKNOWN 4", (sum(", T1:" in r[13] for r in rows), sum(", T2:" in r[13] for r in rows), sum(r[14].startswith("UNKNOWN") for r in rows)) == (n1, n2, 4) and n1 + n2 == 41)
split = ("T1 for all 11 groups (41 findings)" if n2 == 0 else "T2 for all 11 groups (41 findings)" if n1 == 0 else f"T1 for {n1} findings and T2 for {n2} (")
# 4 questions and readings
qr = {m[1]: m[2].split(", ") for m in re.finditer(r"(?m)^(Q-0\d)   Records: (.*?)   Group", S1)}
q = {i: (k, f"A17-{int(k[2:]):02d}") for k, v in qr.items() for i in v}
kd = {m[2]: (m[1], f"A17-{int(m[1][3:]) + 5:02d}") for m in re.finditer(rf"(?m)^\s+(KD-\d+)\s+({X}) \(G\d+\):", S1)}
e = []
for r in rows:
    w = r[12]; exp = {x[r[0]][1] for x in (q, kd) if r[0] in x}
    if set(re.findall(r"\bA17-\d\d\b", w)) != exp: e.append((r[0], w))
    if r[0] in q and f"question {q[r[0]][0]}" not in w: e.append(r[0])
    if r[0] in kd and f"reading {kd[r[0]][0]}," not in w: e.append(r[0])
    if ("KNOWN DEFECT contested" in r[10]) != (r[0] in kd): e.append((r[0], "contested"))
chk("4 questions and contested readings named in exactly the right rows", len(kd) == 5 and len(q) == 7 and not e, e)
# 5 recommendations
rec = {m[1]: (re.findall(X, m[2]), ws(m[3])) for m in re.finditer(r"(?ms)^(G\d+) - IDs: ([^\n]+)\n(.*?)\n\n", REV)}
bl = {m[1]: m[0] for m in re.finditer(r"(?m)^- \*\*Group (G\d+) — .*$", a)}
chk("5 11 group lines; each ends with ChatGPT's recommendation word for word", len(rec) == len(bl) == 11 and all(bl[g].endswith(f"\"{rec[g][1]}\"") for g in rec), [g for g in rec if not bl.get(g, "").endswith(f"\"{rec[g][1]}\"")])
hasT1 = {g for g in cov if any(want_t[i] == "T1" for i in cov[g])}
chk("5 marked NOT APPROVED in every group with a T1 finding, not carried forward in the others", {g for g, v in bl.items() if "CARRIED FORWARD - NOT APPROVED" in v} == hasT1 and all("not carried forward: \"" in bl[g] for g in bl if g not in hasT1))
chk("5 group lines list the sheet's and ChatGPT's IDs in the same order", all(re.search(r"findings: ([^)]*)\)", bl[g])[1].split(", ") == cov[g] == rec[g][0] for g in cov), [(g, cov[g], rec.get(g)) for g in cov if g not in rec or cov[g] != rec[g][0]][:2])
tit = dict(re.findall(r"(?m)^(G\d+) - (.*)$", S2 + "\n" + S3))
chk("5 group titles are the sheet's", all(f"**Group {g} — {tit[g]} (" in bl[g] for g in bl))
e = [g for g in bl if set(re.findall(r"\bKD-\d+\b", bl[g])) != {kd[i][0] for i in cov[g] if i in kd} or set(re.findall(r"\bQ-0\d\b", bl[g])) != {q[i][0] for i in cov[g] if i in q} or set(re.findall(r"\bA17-\d\d\b", bl[g])) != {x[i][1] for x in (q, kd) for i in cov[g] if i in x}]
chk("5 group lines name exactly their questions and contested readings, with the register IDs", not e, e)
# 6 OIR
ent = re.split(r"(?m)^### (?=A17-\d\d — )", o)[1:]; IDS = [f"A17-{n:02d}" for n in range(1, 11)]
F = ["Issue ID", "Topic", "Question or discrepancy", "Evidence", "Impact", "Owner", "Raised with Rama", "Next action", "Status", "Resolution"]
chk("6 10 entries A17-01 to A17-10 with the ten fields in order", [x[:6] for x in ent] == IDS and all(re.findall(r"(?m)^\| ([^|]+?) \| ", x)[1:] == F for x in ent))
sr = [l for l in o.split("\n") if re.match(r"\| A17-\d\d \|", l)]
chk("6 10 summary rows, 4 cells each", [l[2:8] for l in sr] == IDS and all(len(re.split(r"(?<!\\)\|", l)) == 6 for l in sr))
chk("6 every entry line is a two-cell row", all(len(re.split(r"(?<!\\)\|", l)) == 4 for x in ent for l in x.split("\n") if l.startswith("| ")))
sug = {m[1]: ws(m[2]) for m in re.finditer(r"(?ms)^(Q-0\d) — [^\n]+\n(.*?)(?:\n\n|\n=)", REV)}
e = []
for n in range(1, 6):
    l = next(l for l in AUD if l.startswith(f"- **Q-0{n} ")); m = re.match(r"- \*\*Q-0\d \((.*?)\)\.\*\* (.*) Answers: (.*)\.$", l)
    x = ent[n - 1]
    if f"\"{m[2]}\"" not in x or f"issue sheet: {m[3]}." not in x: e.append((n, "question"))
    if not x.rstrip().endswith(f"\"{sug[f'Q-0{n}']}\" |"): e.append((n, "suggestion"))
    if "NOT APPROVED" not in x: e.append((n, "mark"))
    if any(i not in x for i in qr[f"Q-0{n}"]): e.append((n, "records"))
    for i in qr[f"Q-0{n}"]:
        if i in want_t and not re.search(rf"{i}\b[^|]*?: {want_t[i]} treatment AGREED, carried forward to Phase 2", x): e.append((n, i, "treatment"))
chk("6 the five questions are the AUDIT's words with its choices; ChatGPT's five suggestions word for word, NOT APPROVED", not e, e)
e = []; S = ws(S1)
for i, (k, x) in kd.items():
    t = un(ent[int(x[4:]) - 1]); k0 = heads[i][0]
    res = un(next(l for l in AUD[k0:] if l.startswith("- **Result and classification:** "))[33:].strip())
    a102 = next(l for l in AUD if l.startswith(f"- **{k} ({i})."))
    m = re.search(rf"{k} {i} \((G\d+)\): (.*?) Reading 1 \(no label\): (.*?) Reading 2 \(label\): (.*?) Your answer", S)
    for want in (f"{k}: the contested", f"record {i} ", f"\"{res}\"", f"\"{a102.split('.** ', 1)[1]}\"", f"gave it: {m[2]} Reading 1 (no label): {m[3]} Reading 2 (label): {m[4]} ", f"group {grp[i]}", f"{grp[i]}, {want_t[i]}, "):
        if want not in t: e.append((i, want[:80]))
chk("6 the five readings: record, result, the AUDIT's 11.2 text and the sheet's two readings word for word", not e, e)
chk("6 all ten OPEN by Rama's answer", all("Rama answered OPEN" in x and "ANSWERED BY RAMA" not in x for x in ent))
OPENW = ANS["RAMA_Q"]
chk("6 Rama's words on the questions, on the treatments and on the read-back quoted", all(OPENW in x and ANS["CONFIRM"] in x for x in ent) and all(x in a for x in (OPENW, ANS["RAMA_T"], ANS["CONFIRM"])))
A13W = "I prefer to answer the historical questions across A01 to A20 together during Phase 2, when the full system context is available."
chk("6 Rama's preference quoted as the A13 section holds it", A13W in (B / AF).read_text(encoding="utf-8") and A13W in a)
chk("6 A03 E-05 and A16 SD-07 keep their status: A17-06, the group text say so; the reversed numbering is named where it applies", "counted in A03 E-05, which keeps its result, owner and treatment" in ent[5] and "counted in A03 E-05, which keeps its result, owner and treatment" in a and "(A16-06, OPEN) stay as they are" in a and [("the other way round" in x) for x in ent[5:]] == [True, False, True, True, False])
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
prose = {"AFR text": re.sub(rf"(?m)^\| {X} \|.*$", "", a), "AFR own cells": "\n".join(" | ".join([r[1]] + r[12:]) for r in rows), "OIR": o,
         "TCR": "\n".join(added(tb[k], tn[k]) for k in td), **{f"history {f[:5]}": h for f, h in hist.items()}}
new = "\n".join(prose.values()) + a
chk("7 no gendered pronoun in the new text of Claude's", not re.search(r"\b(he|him|his|she|her|He|His)\b", "\n".join(prose.values())), re.findall(r".{30}\b(?:he|him|his|she|her|He|His)\b.{20}", "\n".join(prose.values()))[:5])
chk("7 no session link, no home path, no e-mail", not re.search(r"claude\.ai|/home/|/mnt/|session_|@[a-z]+\.", new))
TPL = re.compile(r"[{}]|join_ids|\bfor \w+ in (?:[A-Z]{1,4}\b|\()|\blambda\b|\bKDS\b|\bNone\b(?! (?:in the discussion|yet))|\\n|%s|\]\)|\(\[|\bf\"|TEST WORDS")
e = [(k, m[0], v[max(0, m.start() - 40):m.end() + 40]) for k, v in prose.items() for m in TPL.finditer(v)]
chk(f"8 no brace, code word, test word or unexpanded expression in the new text ({sum(map(len, prose.values()))} characters outside the quoted AUDIT cells)", not e, e[:5])
at = un("\n".join(AUD))
e = [(r[0], x) for r in rows for c in (r[2], r[4], *r[6:12]) for x in re.findall(r"[^\s]*[{}][^\s]*", c) if un(x) not in at]
chk("8 every brace in a quoted cell is the AUDIT's own", not e, e[:5])
con = [r[0] for r in rows if "KNOWN DEFECT contested" in r[10]]; unk = [r[0] for r in rows if r[10].startswith("UNKNOWN")]; isu = [r[0] for r in rows if r[10].startswith("ISSUE")]
cnt = lambda ids: j([str(sum(i.startswith(p) for i in ids)) for p in ("UN", "DH", "SE", "DD")])
en = next(l for l in a.split("\n") if l.startswith("**Entries:**"))
chk("8 Entries line: IDs and counts recomputed from the rows", f"contested readings: 5 ({j(con)}), none given" in en and f"items ({j(unk)})" in en and f"ISSUE {cnt(isu)}; UNKNOWN / NOT ESTABLISHED {cnt(unk)})" in en and "KNOWN DEFECT given: none" in en, en[:400])
chk("8 counts table", f"5 contested readings, none given, OPEN: {j(con)};" in a and "| ISSUE | 41 (" in a and "| UNKNOWN / NOT ESTABLISHED | 4 |" in a and a.rstrip().endswith("| **Entries** | **45** |") and (("T2" in a[a.index("### A17 counts"):]) == (n2 > 0)))
chk("8 the treatments in words are the same in all three registers", all(split in x for x in (a, hist[AF], o, prose["TCR"], hist[TF])) and split.split(" (")[0] in o)
M = "All 41 findings have the T1 treatment AGREED: they are carried forward as Phase 2 inputs for examination and resolution. This does not mean that the underlying findings, interpretations or proposed future-system treatments are finally accepted or approved."
chk("8 what T1 AGREED means: the read-back's sentence word for word, and the limit named in all three registers' new text on the status", M in a and M in ws(rd(RB)) and "agrees the treatment only and finally accepts or approves no finding" in hist[AF] and "finally accepts or approves no underlying finding" in prose["TCR"])
T1D = "T1, agree to carry the finding forward as a Phase 2 input for examination and resolution; this is agreement to the treatment only and does not finally accept the underlying finding or its interpretation"
chk("8 the T1 definition in ChatGPT's words of 24-Dec-2026, once; 'agree with the finding' stands only in T2's definition", a.count(T1D) == 1 and T1D in ws(rd(next((P.parent / "registers" / "chatgpt").glob("*EXACT_DIFF_REVIEW_NOT_PASS*")))) and a.count("agree with the finding") == 1 and "; T2, agree with the finding but do not carry it forward; T3, leave the treatment OPEN." in a and "agree with the finding" not in o + prose["TCR"] and T1D in a.split("### A17 treatment decisions")[1].split("\n\n")[1])
chk("8 no unqualified AGREED in the new text", not re.search(r"(?<!T1 )(?<!T1 treatment )(?<!treatment of all 41 is )(?<!the label )(?<!treatment )AGREED", re.sub(re.escape(M), "", a[:a.index("### A17 findings")] + o + prose["TCR"] + "".join(hist.values()))), [m.group() for m in re.finditer(r".{40}(?<!T1 )(?<!treatment of all 41 is )(?<!the label )(?<!treatment )AGREED.{20}", a + o + prose["TCR"])][:4])
# 9 Topic Completion Register
s0 = next(k for k, l in enumerate(tb) if l.startswith("## A17 ")); s1 = next(k for k in range(s0 + 1, len(tb)) if tb[k].startswith("## "))
lab = lambda l: l.split(" | ")[0].strip("| ")
chk("9 TCR: the same number of lines; only the revision-history line and five A17 fields changed", len(tb) == len(tn) and td[0] == 4 and all(s0 < k < s1 for k in td[1:]) and [lab(tb[k]) for k in td[1:]] == ["Status", "STUDY", "AUDIT", "Issues raised with Rama", "Open issues"] and all(lab(tb[k]) == lab(tn[k]) for k in td[1:]), td)
T = {lab(l): l for l in tn[s0:s1] if l.startswith("| ")}
chk("9 TCR: the revision history only extended, 170th version", tn[4].startswith(tb[4] + f" Hundred-and-seventieth version, {ANS['ISO']}: ") and tn[4].endswith("No other entry or topic changed."))
chk("9 TCR: A17 IN PROGRESS, M5 not started; record, approval and closure rows as before", T["Status"].startswith("| Status | IN PROGRESS, opened by D-70") and "M5 (D-70; steps 9 to 13), not started" in T["Status"] and T["RECONCILED TOPIC RECORD"] == "| RECONCILED TOPIC RECORD | Not started (step 10). |" and T["Closure date"] == "| Closure date | Not closed. |" and "None yet" in T["Approval"])
stale = ["is next", "not asked yet", "has been raised with Rama", "has been raised yet", "has been created yet", "only after that review", "OPEN FOR RAMA at this stage"]
chk("9 TCR: no stale sentence left in the A17 entry", not any(x in l for x in stale for l in T.values()), [x for x in stale for l in T.values() if x in l])
ir, oi = T["Issues raised with Rama"], T["Open issues"]
chk("9 TCR: IDs and counts equal the two registers", all(x in ir for x in ("41 entries \"" + STAT + "\"", f"({j(unk)}) stay unchanged, with no treatment", "A17-01 to A17-05", "A17-06 to A17-10", "the 20 entries")) and f"of {j(list(kd))}, in this order, answered OPEN" in oi and f"bear on {j(sum((qr[k] for k in sorted(qr)), []))})" in oi and sum(r[14] == STAT for r in rows) == 41, (ir[:200], oi[:300]))
chk("9 TCR: the list of earlier topics' open issues unchanged", oi.endswith(tb[td[5]].split("No new A17 issue has been raised yet. ")[1]))
print(f"{ok} PASS, {bad} FAIL")
