"""check.py BASEDIR NEWDIR : check of the A15 register change; reads the AUDIT, the sheet and the answers itself and uses no code of the builder."""
import re, sys
from pathlib import Path
B, N = Path(sys.argv[1]), Path(sys.argv[2])
AF, OF, TF = "AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md", "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
rd = lambda p: Path(p).read_text(encoding="utf-8-sig").replace("\r\n", "\n")
AUD = rd(next(Path("/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT").rglob("A15_AUDIT_2026-12-27.md"))); AL = AUD.split("\n")
P = Path("/mnt/project-files/a15/issue_sheet"); S = rd(next((P / "final").glob("*.txt"))); ANS = rd(next((P / "answers").glob("*ALL_OPEN*"))); CON = rd(next((P / "answers").glob("*CONFIRMATION*"))); WRD = rd(next((P / "answers").glob("RAMA_WORDS*")))
ws = lambda s: re.sub(r"\s+", " ", s).strip(); un = lambda s: s.replace("\\|", "|"); cells = lambda l: [c.strip() for c in re.split(r"(?<!\\)\|", l)[1:-1]]
n_ok = n_bad = 0
def chk(t, c, info=""):
    global n_ok, n_bad
    n_ok, n_bad = n_ok + bool(c), n_bad + (not c); print(("PASS " if c else "FAIL ") + t, "" if c else str(info)[:400])
b = {f: rd(B / f).split("\n") for f in (AF, OF, TF)}; n = {f: rd(N / f).split("\n") for f in (AF, OF, TF)}
for f, tag, k in ((AF, "Ninety-first", 4), (OF, "Hundredth", 4)):
    d = [i for i in range(len(b[f]) - 1) if b[f][i] != n[f][i]]
    chk(f"1 {f}: of the old lines only the revision history changed, by an addition at its end; the new section stands at the end", d == [k] and n[f][k].startswith(b[f][k] + f" {tag} version, 2026-12-27: ") and n[f][len(b[f]) - 1] == "" and n[f][len(b[f])] == "## A15 — Reports, logs, monitoring and evidence" and n[f][-1] == "" and n[f][-2] != "", d)
a = "\n".join(n[AF][len(b[AF]):]); o = "\n".join(n[OF][len(b[OF]):])
X = r"[A-Z]{2}-\d\d"
rows = [cells(l) for l in a.split("\n") if re.match(rf"\| {X} \|", l)]
heads = {m[1]: i for i, l in enumerate(AL) if (m := re.match(rf"#### ({X}) — ", l))}
prop = {c[0][4:]: c for l in AL if re.match(rf"\| A15 {X} \|", l) for c in [cells(l)]}
chk("2 42 rows of 15 cells, in the order of the AUDIT's records and of its section 18", [r[0] for r in rows] == list(heads) == list(prop) and len(rows) == 42 and all(len(r) == 15 for r in rows))
e = []; full = 0
nm = ["Intended behaviour and source", "Actual code path", "Actual behaviour", "Evidence", "Result and classification", "Severity or impact"]
for r in rows:
    h = heads[r[0]]; end = next(i for i in range(h + 1, len(AL)) if AL[i].startswith("#"))
    for c, k in zip(r[6:12], nm):
        m = re.match(r"(.*) \(AUDIT line (\d+)\)$", c); ln = int(m[2]) - 1
        if h < ln < end and AL[ln] == f"- **{k}:** " + un(m[1]) or (h < ln < end and un(AL[ln]).rstrip() == f"- **{k}:** " + un(m[1])): full += 1
        else: e.append((r[0], k))
    blk = "\n".join(AL[h:end])
    if f"- **Area and flow:** {un(r[2])}" not in un(blk) or f"- **Issue category:** {un(r[4])}" not in un(blk): e.append((r[0], "b"))
    if un(r[3]) != un(prop[r[0]][2]) or r[1] != prop[r[0]][1] or f"— {un(r[3])} (" not in un(AL[h]): e.append((r[0], "title/component"))
    s = next(re.match(r"### (\d+\.\d+)", l)[1] for l in reversed(AL[:h]) if l.startswith("### "))
    if r[5] != f"{s}, {r[0]}": e.append((r[0], "section"))
chk(f"2 AUDIT text word for word at the AUDIT line given ({full} of 252 cells); titles, units, categories and sections as in the AUDIT", not e and full == 252, e[:6])
isu = [i for i in prop if prop[i][3].startswith("ISSUE")]; unk = [i for i in prop if prop[i][3].startswith("UNKNOWN")]
grp = {g: re.findall(rf"(?m)^\s+(?:- )?({X})\b", S[S.index(f"\n{g} - "):S.index(f"Your treatment for {g} ")]) for g in [f"G{k}" for k in range(1, 8)]}
gof = {i: g for g, v in grp.items() for i in v}
chk("3 the sheet's seven groups hold the 35 findings, each once", sorted(gof) == sorted(isu) and sum(map(len, grp.values())) == 35)
e = [r[0] for r in rows if r[0] in gof and not (r[14] == "OPEN QUESTION (T3: treatment OPEN, to be decided in Phase 2)" and r[13] == f"A15 group {gof[r[0]]}, T3: treatment OPEN (Open Issues Register A15-0{gof[r[0]][1]})" and f"group {gof[r[0]]};" in r[12])]
e += [r[0] for r in rows if r[0] in unk and not (r[14] == "UNKNOWN / NOT ESTABLISHED (no treatment)" and r[13].startswith("Not applicable"))]
chk("3 all 35 findings OPEN (T3) with their group and register entry; the 7 UNKNOWN items without treatment", not e, e)
chk("3 the answers: T3 for all seven groups, none different, the six others OPEN; confirmed", "T3 for all seven groups." in ANS and re.search(r"Different treatment:\nNone\.", ANS) and len(re.findall(r"(?m)^(?:L-\d|KD-1|R-1) \([^\n]*:\nOPEN\.$", ANS)) == 6 and "YES, ALL CORRECT." in CON and "T3 is intentional" in CON)
lab = {m[1]: m[2] for m in re.finditer(rf"(?m)^(L-\d)   ({X}) ", S)}; ic = {}
for l in AL:
    if m := re.match(rf"\| (IC-\d\d) \| .* \| ({X})", l): ic[m[2]] = m[1]
e = []
for r in rows:
    w = r[12]; want = {f"label {k}, answered OPEN: Open Issues Register A15-{7 + int(k[2]):02d}" for k, v in lab.items() if v == r[0]} | ({"reading KD-1, answered OPEN: Open Issues Register A15-12"} if r[0] == "TW-04" else set()) | ({f"{ic[r[0]]} was shown with it and is left open"} if r[0] in ic else set())
    if any(x not in w for x in want) or w.count(";") != 1 + len(want): e.append((r[0], w)) if r[0] in gof else (e.append((r[0], w)) if want else None)
chk("4 labels, the contested reading and the six conflicts stand in exactly their rows", not e and len(lab) == 4 and len(ic) == 6, e[:3])
ent = re.split(r"(?m)^### (?=A15-\d\d — )", o)[1:]; IDS = [f"A15-{k:02d}" for k in range(1, 14)]
F = ["Issue ID", "Topic", "Question or discrepancy", "Evidence", "Impact", "Owner", "Raised with Rama", "Next action", "Status", "Resolution"]
get = lambda x, k: next(cells(l)[1] for l in x.split("\n") if l.startswith(f"| {k} | "))
chk("5 13 entries A15-01 to A15-13 with the ten fields in order, every line of two cells; 13 lines in the list above them", [x[:6] for x in ent] == IDS and all([cells(l)[0] for l in x.split("\n") if l.startswith("| ")][1:] == F and all(len(cells(l)) == 2 for l in x.split("\n") if l.startswith("| ")) for x in ent) and [cells(l)[0] for l in o.split("\n") if re.match(r"\| A15-\d\d \|", l)] == IDS)
rec = {m[1]: ws(m[2]) for m in re.finditer(r"(?ms)^(G\d) — [^\n]+\n(.+?)(?=\n\n)", ANS)} | {m[1]: ws(m[2]) for m in re.finditer(r"(?ms)^(L-\d|KD-1|R-1) \([^\n]+\):\n(For the new.+?)(?=\n\n)", ANS)}
key = [f"G{k}" for k in range(1, 8)] + ["L-1", "L-2", "L-3", "L-4", "KD-1", "R-1"]
chk("5 each entry ends with ChatGPT's recommendation for it, word for word, marked NOT APPROVED and as an input for consideration only", len(rec) == 13 and all(un(get(x, "Resolution")).endswith(f"it answers nothing above: \"{rec[k]}\"") and "for Phase 2 consideration only, NOT APPROVED" in x for x, k in zip(ent, key)), [k for x, k in zip(ent, key) if not un(get(x, "Resolution")).endswith(f"\"{rec.get(k)}\"")])
chk("5 no recommendation stands in the Audit Findings Register section", not any(v[:60] in a for v in rec.values()))
e = []
for x, g in zip(ent, key[:7]):
    ev = un(get(x, "Evidence"))
    for i in grp[g]:
        if f"{i} (section " not in ev or un(prop[i][2]) not in ev: e.append(i)
        if not re.search(rf"{i} \(section [\d.]+; {re.escape(prop[i][3].split(',')[0].split(';')[0])}", ev): e.append((i, "result"))
        if i in ic and ic[i] not in ev: e.append((i, ic[i]))
    if set(re.findall(r"IC-\d\d", ev)) != {ic[i] for i in grp[g] if i in ic}: e.append((g, "conflicts"))
    if not get(x, "Status").startswith("Treatment: OPEN QUESTION (Rama chose T3 on 27-Dec-2026"): e.append((g, "status"))
chk("5 the seven group entries: every finding with its title and result, the conflicts of the group, status OPEN (T3)", not e, e)
e = []
for x, k in zip(ent[7:11], key[7:11]):
    i = lab[k]; rl = next(l for l in AL[heads[i]:] if l.startswith("- **Result and classification:** "))[33:].strip()
    s = ws(S[S.index(f"\n{k}   {i}"):]); pro, con = re.search(r"For the label: (.*?) Against it: (.*?) Your answer", s).groups()
    if any(t not in un(x) for t in (f"\"{un(rl)}\"", pro, con)) or "neither accepted nor rejected" not in get(x, "Status"): e.append(k)
kd = next(l for l in AL if l.startswith("- **KD-1 (TW-04).** "))[20:].strip(); s = ws(S)
chk("5 the four labels: the AUDIT's classification and both sides of the sheet word for word, status OPEN", not e, e)
chk("5 the contested reading: the AUDIT's text and both readings of the sheet word for word, none chosen", kd in un(ent[11]) and all(re.search(p, s)[1] in un(ent[11]) for p in (r"Reading 1 \(no label\): (.*?) Reading 2", r"Reading 2 \(label\): (.*?) OPEN means")) and "neither reading chosen" in get(ent[11], "Status"))
chk("5 R-1: the six conflicts with their findings, no decision, no entry for a conflict", all(f"{c} at {i}" in ent[12] for i, c in ic.items()) and "is no entry for a conflict and rules none out" in ent[12])
bad = [m[0] for m in re.finditer(r".{30}\bAGREED\b.{20}|.{30}T1 treatment.{20}|.{20}CARRIED FORWARD.{20}", a.split("### A15 findings")[0] + o)]
chk("6 no treatment is called AGREED or CARRIED FORWARD in the new text", not bad, bad)
ti = b[TF]; tn = n[TF]; td = [k for k in range(len(ti)) if ti[k] != tn[k]]; lb = lambda l: l.split(" | ")[0].strip("| ")
s0 = ti.index(next(l for l in ti if l.startswith("## A15 ")))
chk("7 Topic Completion Register: only the revision history and five fields of A15 changed", len(ti) == len(tn) and td[0] == 4 and [lb(ti[k]) for k in td[1:]] == ["Status", "STUDY", "AUDIT", "Issues raised with Rama", "Open issues"] and min(td[1:]) > s0 and tn[4].startswith(ti[4] + " Hundred-and-ninetieth version, 2026-12-27: "), td)
T = {lb(l): l for l in tn[s0:] if l.startswith("| ")}
inh = re.findall(r"A\d\d-\d\d", S[S.index("not asked again: "):S.index("A09-Q-07 (the caps")])
chk("7 A15 stays IN PROGRESS; the 31 inherited entries stand unchanged; no stale sentence", T["Status"].startswith("| Status | IN PROGRESS") and "Not started" in T["RECONCILED TOPIC RECORD"] and T["Open issues"].endswith(ti[td[5]].split("raised yet. ")[1]) and len(inh) == 31 and all(i in T["Open issues"] for i in inh) and not any(z in "".join(T.values()) for z in ("No issue has been raised", "No point has been raised", "None yet. |\n", "(step 8) is next", "is committed only after")))
chk("7 the 31 entries, and the entry of A09-Q-07, exist in the Open Issues Register and are unchanged", all(any(l.startswith(f"### {i} — ") for l in b[OF]) for i in inh) and any("A09-Q-07" in l for l in b[OF]))
hist = "".join(n[f][4][len(b[f][4]):] for f in b); tx = "".join(tn[k] for k in td[1:]); new = a.split("### A15 findings")[0] + o + hist
for w in re.findall(r"\"([^\"]*(?:\"OPEN\")?[^\"]*)\"", ""): pass
Q = ['I prefer to answer all questions in phase-2 only, So now mark all questions as "OPEN"', "YES, ALL CORRECT.", "No decision is made now about separate register entries.", "OPEN answers do not erase, close or downgrade findings.", "The recommendations are not approved V2 requirements, design decisions or permission to begin design or development in Phase 1."]
m = re.search(r"which says: \"(T3 is intentional.*?)\" None of these files", o)[1]
chk("8 the quotations of the answers are word for word in Rama's message, the answers file or the confirmation", all(z in ws(ANS + CON + WRD) and z in new for z in Q) and m in ws(CON) and a.count(m) == 1)
chk("8 no gendered pronoun, link, path, address or unexpanded code in the new text", not re.search(r"\b(he|him|his|she|her|He|His)\b|claude\.ai|/home/|/mnt/|session_|@[a-z]+\.|[{}]|\bNone\b(?! (?:is agreed|of these|before|on a))", new + tx.replace("None yet", "")), [z[0] for z in re.finditer(r".{20}(?:\b(?:he|him|his|she|her|He|His)\b|[{}]|\bNone\b(?! (?:is agreed|of these|before|on a))).{20}", new + tx)][:5])
chk("8 counts: 35 + 7 = 42 in the entries line, the table and the three histories", "| ISSUE | 35 (" in a and "| UNKNOWN / NOT ESTABLISHED | 7 |" in a and a.rstrip().endswith("| **Entries** | **42** |") and "42 entries" in n[AF][4] and "13 entries" in n[OF][4] and "the 69 MATCH items" in a and "MATCH 69" in ti[td[3]])
print(f"{n_ok} PASS, {n_bad} FAIL")
