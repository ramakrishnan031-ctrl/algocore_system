"""check.py BASEDIR NEWDIR : check of the A19 register change; reads the AUDIT, the sheet and the answers itself and uses no code of the builder."""
import re, sys
from pathlib import Path
B, N = Path(sys.argv[1]), Path(sys.argv[2])
AF, OF, TF = "AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md", "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
rd = lambda p: Path(p).read_text(encoding="utf-8-sig").replace("\r\n", "\n")
AUD = rd(next(Path("/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT").rglob("A19_AUDIT_2026-12-28.md"))); AL = AUD.split("\n")
P = Path("/mnt/project-files/a19/issue_sheet"); S = rd(next((P / "final").glob("*.txt"))); ANS = rd(next((P / "answers").glob("A19_RAMA_ANSWERS*"))); CON = rd(next((P / "answers").glob("*CORRECTION*"))); WRD = rd(next((P / "answers").glob("RAMA_WORDS*")))
ws = lambda s: re.sub(r"\s+", " ", s).strip(); un = lambda s: s.replace("\\|", "|"); cells = lambda l: [c.strip() for c in re.split(r"(?<!\\)\|", l)[1:-1]]
n_ok = n_bad = 0
def chk(t, c, info=""):
    global n_ok, n_bad
    n_ok, n_bad = n_ok + bool(c), n_bad + (not c); print(("PASS " if c else "FAIL ") + t, "" if c else str(info)[:400])
b = {f: rd(B / f).split("\n") for f in (AF, OF, TF)}; n = {f: rd(N / f).split("\n") for f in (AF, OF, TF)}
for f, tag, k in ((AF, "Ninety-third", 4), (OF, "Hundred-and-second", 4)):
    d = [i for i in range(len(b[f]) - 1) if b[f][i] != n[f][i]]
    chk(f"1 {f}: of the old lines only the revision history changed, by an addition at its end; the new section stands at the end", d == [k] and n[f][k].startswith(b[f][k] + f" {tag} version, 2026-12-28: ") and n[f][len(b[f]) - 1] == "" and n[f][len(b[f])] == "## A19 — Testing, test infrastructure and validation" and n[f][-1] == "" and n[f][-2] != "", d)
a = "\n".join(n[AF][len(b[AF]):]); o = "\n".join(n[OF][len(b[OF]):])
X = r"[A-Z]{2}-\d\d"
rows = [cells(l) for l in a.split("\n") if re.match(rf"\| {X} \|", l)]
heads = {m[1]: i for i, l in enumerate(AL) if (m := re.match(rf"#### ({X}) — ", l))}
prop = {c[0][4:]: c for l in AL if re.match(rf"\| A19 {X} \|", l) for c in [cells(l)]}
chk("2 57 rows of 15 cells, in the order of the AUDIT's records and of its section 16", [r[0] for r in rows] == list(heads) == list(prop) and len(rows) == 57 and all(len(r) == 15 for r in rows))
e = []; full = 0
nm = ["Intended behaviour and source", "Actual code path", "Actual behaviour", "Evidence", "Result and classification", "Severity or impact"]
for r in rows:
    h = heads[r[0]]; end = next(i for i in range(h + 1, len(AL)) if AL[i].startswith("#"))
    for c, k in zip(r[6:12], nm):
        m = re.match(r"(.*) \(AUDIT lines? (\d+)(?: to (\d+))?\)$", c); ln = int(m[2]) - 1; le = int(m[3] or m[2])
        src = " ".join([AL[ln].rstrip()] + [z.strip()[2:] for z in AL[ln + 1:le]])          # the parts below a field, one after the other
        if h < ln < end and le <= end and not AL[le].startswith("  - ") and all(z.startswith("  - ") for z in AL[ln + 1:le]) and un(src) == f"- **{k}:** " + un(m[1]): full += 1
        else: e.append((r[0], k))
    blk = "\n".join(AL[h:end])
    if f"- **Area and flow:** {un(r[2])}" not in un(blk) or f"- **Issue category:** {un(r[4])}" not in un(blk): e.append((r[0], "b"))
    if un(r[3]) != un(prop[r[0]][2]) or r[1] != prop[r[0]][1] or f"— {un(r[3])} (" not in un(AL[h]): e.append((r[0], "title/component"))
    s = next(re.match(r"### (\d+\.\d+)", l)[1] for l in reversed(AL[:h]) if l.startswith("### "))
    if r[5] != f"{s}, {r[0]}": e.append((r[0], "section"))
chk(f"2 AUDIT text word for word at the AUDIT line given ({full} of 342 cells); titles, units, categories and sections as in the AUDIT", not e and full == 342, e[:6])
isu = [i for i in prop if prop[i][3].startswith("ISSUE")]; unk = [i for i in prop if prop[i][3].startswith("UNKNOWN")]
grp = {g: re.findall(rf"(?m)^  ({X})  ", S[S.index(f"\n{g} - "):S.index(f"Your treatment for {g} ")]) for g in [f"G{k}" for k in range(1, 10)]}
gof = {i: g for g, v in grp.items() for i in v}
chk("3 the sheet's nine groups hold the 52 findings, each once", sorted(gof) == sorted(isu) and sum(map(len, grp.values())) == 52)
e = [r[0] for r in rows if r[0] in gof and not (r[14] == "OPEN QUESTION (T3: treatment OPEN)" and r[13] == f"A19 group {gof[r[0]]}, T3: treatment OPEN (Open Issues Register A19-0{gof[r[0]][1]})" + ("; T3 holds for every lettered part" if r[0] in ("XT-05", "XT-17") else "") and f"group {gof[r[0]]};" in r[12])]
e += [r[0] for r in rows if r[0] in unk and not (r[14] == "UNKNOWN / NOT ESTABLISHED (no treatment)" and r[13].startswith("Not applicable"))]
chk("3 all 52 findings OPEN (T3) with their group and register entry; the 5 UNKNOWN items without treatment", not e, e)
chk("3 the answers: T3 for all nine groups, none different, all 19 labels, R-1 and R-2 OPEN; confirmed", "T3 for all nine groups (G1 to G9)." in ANS and re.search(r"Different treatment by finding:\nNONE\.", ANS) and "OPEN for all 19 labels (L-1 to L-19)." in ANS and len(re.findall(r"(?m)^R-\d \([^\n]*\):\nOPEN\.$", ANS)) == 2 and WRD.rstrip().endswith("\nConfirmed"))
lab = {m[1]: m[2] for m in re.finditer(rf"(?m)^(L-\d+) +({X}) \(G", S)}; ic = {}
for l in AL:
    if m := re.match(rf"\| (IC-\d\d) \| .* \| ({X})", l): ic[m[2]] = m[1]
e = []
for r in rows:
    w = r[12]; want = {f"label {k}, answered OPEN: Open Issues Register A19-{9 + int(k[2:]):02d}" for k, v in lab.items() if v == r[0]} | ({f"{ic[r[0]]} was shown with it and is left open"} if r[0] in ic else set())
    if any(x not in w for x in want) or w.count(";") != 1 + len(want): e.append((r[0], w)) if r[0] in gof else (e.append((r[0], w)) if want else None)
chk("4 the 19 labels and the six conflicts stand in exactly their rows", not e and len(lab) == 19 and len(ic) == 6, e[:3])
ent = re.split(r"(?m)^### (?=A19-\d\d — )", o)[1:]; IDS = [f"A19-{k:02d}" for k in range(1, 31)]
F = ["Issue ID", "Topic", "Question or discrepancy", "Evidence", "Impact", "Owner", "Raised with Rama", "Next action", "Status", "Resolution"]
get = lambda x, k: next(cells(l)[1] for l in x.split("\n") if l.startswith(f"| {k} | "))
chk("5 30 entries A19-01 to A19-30 with the ten fields in order, every line of two cells; 30 lines in the list above them", [x[:6] for x in ent] == IDS and all([cells(l)[0] for l in x.split("\n") if l.startswith("| ")][1:] == F and all(len(cells(l)) == 2 for l in x.split("\n") if l.startswith("| ")) for x in ent) and [cells(l)[0] for l in o.split("\n") if re.match(r"\| A19-\d\d \|", l)] == IDS)
rec = {m[1]: ws(m[2]) for m in re.finditer(r"(?ms)^(G\d) — [^\n]+\n(.+?)(?=\n\n)", ANS)} | {m[1]: ws(m[2]) for m in re.finditer(r"(?ms)^(R-\d):\n(.+?)(?=\n\n)", ANS)}
key = [f"G{k}" for k in range(1, 10)] + [f"L-{k}" for k in range(1, 20)] + ["R-1", "R-2"]; byk = dict(zip(key, ent))
chk("5 each group entry ends with ChatGPT's suggestion for it, word for word, marked NOT APPROVED and for consideration only", all(un(get(byk[k], "Resolution")).endswith(f"it answers nothing above: \"{rec[k]}\"") and "for Phase 2 consideration only, NOT APPROVED" in byk[k] for k in key[:9]))
chk("5 R-1 and R-2 end with ChatGPT's process suggestion, word for word, marked as no answer of Rama; the label entries hold no suggestion", len(rec) == 11 and all(un(get(byk[k], "Resolution")).endswith(f"it is no answer of Rama: \"{rec[k]}\"") for k in ("R-1", "R-2")) and not any("uggestion" in get(byk[k], "Resolution") for k in key[9:28]))
chk("5 no recommendation stands in the Audit Findings Register section", not any(v[:60] in a for v in rec.values()))
e = []
for x, g in zip(ent, key[:9]):
    ev = un(get(x, "Evidence"))
    for i in grp[g]:
        if f"{i} (section " not in ev or un(prop[i][2]) not in ev: e.append(i)
        if not re.search(rf"{i} \(section [\d.]+; {re.escape(prop[i][3])}\)", ev): e.append((i, "result"))
        if i in ic and ic[i] not in ev: e.append((i, ic[i]))
    if set(re.findall(r"IC-\d\d", ev)) != {ic[i] for i in grp[g] if i in ic}: e.append((g, "conflicts"))
    if not get(x, "Status").startswith("Treatment: OPEN QUESTION (Rama chose T3 on 28-Dec-2026"): e.append((g, "status"))
chk("5 the nine group entries: every finding with its title and result, the conflicts of the group, status OPEN (T3)", not e, e)
e = []
for x, k in zip(ent[9:28], key[9:28]):
    i = lab[k]; rl = next(l for l in AL[heads[i]:] if l.startswith("- **Result and classification:** "))[33:].strip(); assert AL[heads[i]].startswith(f"#### {i} ")
    s = ws(S[re.search(rf"(?m)^{k} +{i} \(G", S).start():]); pro, con = re.search(r"For the label: (.*?) Against it: (.*?) Your answer", s).groups()
    if any(t not in un(x) for t in (f"\"{un(rl)}\"", pro, con)) or "neither accepted nor rejected" not in get(x, "Status"): e.append(k)
chk("5 the 19 labels: the AUDIT's classification and both sides of the sheet word for word, status OPEN", not e, e)
chk("5 R-1: the six conflicts with their findings, no decision either way, no entry for a conflict", all(f"{c} at {i}" in byk["R-1"] for i, c in ic.items()) and "is no entry for a conflict and rules none out" in byk["R-1"] and "nothing is decided on separate entries" in byk["R-1"] and "no entries of their own" in get(byk["R-1"], "Question or discrepancy") and "no entries of their own" not in get(byk["R-1"], "Resolution") + get(byk["R-1"], "Status"))
z = next(l for l in AL if l.startswith("In `test_instrument_cache.py` one test")); chk("5 R-2: the AUDIT's section 15.5 word for word, OPEN FOR RAMA", z in un(byk["R-2"]) and "OPEN FOR RAMA" in get(byk["R-2"], "Status"))
chk("5 all 30 entries: Status OPEN QUESTION, answered on 28-Dec-2026, not a design decision", all("OPEN QUESTION (Rama " in get(x, "Status") and "28-Dec-2026" in get(x, "Status") and get(x, "Status").endswith("Not a V2 design decision.") for x in ent))
lst = {cells(l)[0]: cells(l)[1] for l in o.split("\n") if re.match(r"\| A19-\d\d \|", l)}; hd = {x[:6]: x.split("\n")[0] for x in ent}
chk("5 the list and the headings name the right group, label and record in all 30 lines", all((lst[i] == f"group {k}: {', '.join(grp[k])}" and f"Group {k}: " in hd[i] and hd[i].endswith(f"({', '.join(grp[k])})")) if k in grp else ((re.match(rf"label {k}: {lab[k]}( \(|$)", lst[i]) and re.search(rf" — {k}: the provisional KNOWN DEFECT label of {lab[k]}( \(|$)", hd[i])) if k in lab else (lst[i].startswith(f"point {k}: ") and f" — {k}: " in hd[i])) for i, k in zip(IDS, key)))
bad = [m[0] for m in re.finditer(r".{30}\bAGREED\b.{20}|.{30}T1 treatment.{20}|.{20}CARRIED FORWARD.{20}", a.split("### A19 findings")[0] + o)]
chk("6 no treatment is called AGREED or CARRIED FORWARD in the new text", not bad, bad)
ti = b[TF]; tn = n[TF]; td = [k for k in range(len(ti)) if ti[k] != tn[k]]; lb = lambda l: l.split(" | ")[0].strip("| ")
s0 = ti.index(next(l for l in ti if l.startswith("## A19 ")))
chk("7 Topic Completion Register: only the revision history and four fields of A19 changed", len(ti) == len(tn) and td[0] == 4 and [lb(ti[k]) for k in td[1:]] == ["Status", "AUDIT", "Issues raised with Rama", "Open issues"] and min(td[1:]) > s0 and tn[4].startswith(ti[4] + " Hundred-and-ninety-seventh version, 2026-12-28: "), td)
T = {lb(l): l for l in tn[s0:] if l.startswith("| ")}
inh = ["A03-11", "A03-46", "A04-06", "A04-28"]
chk("7 A19 stays IN PROGRESS; the 4 inherited entries stand unchanged; no stale sentence", T["Status"].startswith("| Status | IN PROGRESS") and "Not started" in T["RECONCILED TOPIC RECORD"] and T["Open issues"].endswith(ti[td[4]].split("raised yet. ")[1]) and len(inh) == 4 and all(i in T["Open issues"] for i in inh) and not any(z in "".join(T.values()) for z in ("No issue has been raised", "No point has been raised", "| Issues raised with Rama | None yet", "(step 8) is next", "as DRAFT only after")))
chk("7 the four entries exist in the Open Issues Register and are unchanged", all(any(l.startswith(f"### {i} — ") for l in b[OF]) for i in inh) and all(any(re.match(rf"### {i} ", l) for l in n[OF]) for i in inh))
hist = "".join(n[f][4][len(b[f][4]):] for f in b); tx = "".join(tn[k] for k in td[1:]); new = a.split("### A19 findings")[0] + o + hist
Q = [ws(re.search(r"Note: (For all questions.*)", WRD)[1])] + re.findall(r"\(\"(No decision is made now[^\"]*)\"\)", o) + re.findall(r"As the answers say: \"([^\"]*)\"", a) + re.findall(r"as that file says, \"([^\"]*)\"", o)
chk("8 the quotations of the answers are word for word in Rama's note, the answers file or the correction", len(Q) == 4 and all(z in ws(ANS + CON + WRD) and z in new for z in Q))
chk("8 no gendered pronoun, link, path, address or unexpanded code in the new text", not re.search(r"\b(he|him|his|she|her|He|His)\b|claude\.ai|/home/|/mnt/|session_|@[a-z]+\.|[{}]|\bNone\b(?! (?:is agreed|of the|in Phase|on a|runs a))", new + tx.replace("None yet", "").replace("None in Phase 1", "")), [z[0] for z in re.finditer(r".{20}(?:\b(?:he|him|his|she|her|He|His)\b|[{}]|\bNone\b(?! (?:is agreed|of the|in Phase|on a|runs a))).{20}", new + tx)][:5])
chk("8 counts: 52 + 5 = 57 in the entries line, the table and the three histories", "| ISSUE | 52 (" in a and "| UNKNOWN / NOT ESTABLISHED | 5 |" in a and a.rstrip().endswith("| **Entries** | **57** |") and "57 entries" in n[AF][4] and "30 entries" in n[OF][4] and "the 40 MATCH items" in a and "MATCH 40" in ti[td[2]])
print(f"{n_ok} PASS, {n_bad} FAIL")
