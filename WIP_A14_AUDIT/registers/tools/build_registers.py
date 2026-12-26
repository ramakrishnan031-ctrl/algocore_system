"""build_registers.py REGDIR OUTDIR ANSWERS_FILE

Builds the A14 step-8 register change (D-74, M4) from the committed registers in REGDIR (read only) and the A14 AUDIT as committed at
48c7d8ea; writes the two changed registers to OUTDIR:
  - AUDIT_FINDINGS_REGISTER_2026-11-06.md: eighty-ninth version; new A14 section (47 entries, by program)
  - OPEN_ISSUES_REGISTER_2026-11-05.md: ninety-eighth version; new A14 section (A14-01 to A14-04)
Made from A20's script; the answers come from ANSWERS_FILE.
"""
import re
import runpy
import sys
from pathlib import Path
sys.path[:0] = ["/home/user/a14/reg/tools", "/home/user/a14/reg/sheet"]
from a14lib import records, section15, LINES, PRE, SEC  # noqa: E402
import data  # noqa: E402  (the final sheet's groups, questions, readings and conflicts)
from split import split  # noqa: E402
import recs  # noqa: E402  (ChatGPT's 8 recommendations and 2 suggestions, cut out of its review file by program)

REGDIR, OUTDIR = Path(sys.argv[1]), Path(sys.argv[2])
ANS = runpy.run_path(sys.argv[3])
OUTDIR.mkdir(parents=True, exist_ok=True)
AFR_F, OIR_F = "AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md"
DAY, ISO, C8 = ANS["DAY"], ANS["ISO"], "`48c7d8ea`"
FOLDER = "`doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A14_ALERTS_AND_NOTIFICATIONS/`"
R = records()
S15 = section15()
assert list(R) == list(S15) and len(R) == 47
UNK = [i for i in R if S15[i]["result"].startswith("UNKNOWN")]
ISS = [i for i in R if S15[i]["result"].startswith("ISSUE")]
assert UNK == ["DV-10", "WT-14", "OW-10", "JN-10", "TE-10"] and len(ISS) == 42
KDG = [i for i in R if "KNOWN DEFECT (provisional)" in S15[i]["result"]]
assert KDG == ["SV-01", "DV-01", "WT-01", "NC-01"]
GT = {g: t for g, t, _, _ in data.G}
GI = {g: [r[0] for r in rows] for g, _, _, rows in data.G}
GROUP = {i: g for g, v in GI.items() for i in v}
assert sorted(GROUP) == sorted(ISS) and len(GI) == 8 and sum(map(len, GI.values())) == 42
assert set(ANS["TREAT"]) == set(GI) and set(ANS["TREAT"].values()) == {"T1"} and not ANS["EXC"]
KDS = {k[1]: (k[0], f"A14-{n + 2:02d}") for n, k in enumerate(data.KD, 1)}
CON = [i for i in R if i in KDS]
assert CON == ["DV-02", "WT-05"] == [i for i in R if "KNOWN DEFECT contested" in S15[i]["result"]]
QREC = {q: v[0] for q, v in data.Q.items()}
assert QREC == {"Q-01": ["SV-04", "DV-02"], "Q-02": ["OW-01"]}
OID = {q: f"A14-{int(q[2:]):02d}" for q in QREC}
QOF = {r: (q, OID[q]) for q, rs in QREC.items() for r in rs}
CG, CQ = recs.CG, recs.CQ
assert set(CG) == set(GI) and set(CQ) == set(QREC)
A13WHY = ("I prefer to answer the historical questions across A01 to A20 together during Phase 2, when the full system context is available.")
assert A13WHY in (REGDIR / AFR_F).read_text(encoding="utf-8")


def esc(s):
    assert "\n" not in s
    return re.sub(r"(?<!\\)\|", r"\\|", s)


def join_ids(ids):
    return ", ".join(ids[:-1]) + " and " + ids[-1] if len(ids) > 1 else ids[0]


def fld(i, name):
    return R[i]["f"][name][1]


CONF = f"read-back confirmed by Rama on {DAY}"
SPLIT = split(ANS)
ICS = {i: [c for c, _ in v] for i, v in data.IC.items()}      # the eleven conflicts that stay open without a question (AUDIT, section 14.3)
ICL = sorted(c for v in ICS.values() for c in v)
assert ICL == ["IC-01", "IC-02", "IC-05", "IC-07", "IC-08", "IC-10", "IC-12", "IC-13", "IC-17", "IC-18", "IC-19"]
STAT = "T1 AGREED — CARRIED FORWARD TO PHASE 2"               # as for A17 and A20
MEAN, SHEETWORD, HOWANS = ANS["MEAN"], ANS["SHEETWORD"], ANS["HOW"]
# ------------------------------------------------------------------ AFR rows
AUDCELLS = ["Intended behaviour and source", "Actual code path", "Actual behaviour and effective value", "Evidence", "Result and classification", "Severity or impact"]
rows = []
for i in R:
    f, s = R[i]["f"], S15[i]
    assert R[i]["title"] == s["finding"] + f" ({s['result']})", i
    c = [esc(f[k][1]) + f" (AUDIT line {f[k][0]})" for k in AUDCELLS]          # every cell in full
    if i in GROUP:
        g = GROUP[i]
        raised = f"{DAY}, A14's combined issue sheet (D-74, M4), group {g}; {CONF}"
        if i in QOF:
            raised += f"; question {QOF[i][0]}, answered OPEN: Open Issues Register {QOF[i][1]}"
        if i in KDS:
            raised += f"; contested KNOWN DEFECT reading {KDS[i][0]}, answered OPEN: Open Issues Register {KDS[i][1]}"
        if i in ICS:
            raised += (f"; the {'conflict' if len(ICS[i]) == 1 else 'conflicts'} of the sources {join_ids(ICS[i])} "
                       f"{'was' if len(ICS[i]) == 1 else 'were'} shown with it, left open and undecided; how {'it is' if len(ICS[i]) == 1 else 'they are'} kept in the registers is Rama's to decide (R-1, OPEN)")
        treat = f"A14 group {g}, T1: carried forward as a Phase 2 input (\"A14 treatment decisions\", above)"
        status = STAT
    else:
        raised = (f"{DAY}, A14's combined issue sheet (D-74, M4), section 4 of its part 1, for information; no recollection was asked for and none "
                  f"given; {CONF}")
        treat = "Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED)"
        status = "UNKNOWN / NOT ESTABLISHED (no treatment)"
    row = [i, esc(s["comp"]), esc(f["Area and flow"][1]), esc(s["finding"]), esc(f["Issue category"][1]), f"{SEC[i[:2]]}, {i}", *c, raised, treat, status]
    assert len(row) == 15 and all(row), i
    rows.append("| " + " | ".join(row) + " |")
npart = {p: (sum(i.startswith(p) for i in ISS), sum(i.startswith(p) for i in UNK)) for p in SEC}
assert npart == {"SV": (4, 0), "DV": (8, 1), "WT": (10, 1), "OW": (4, 1), "NC": (4, 0), "JN": (6, 1), "TE": (6, 1)}

# ------------------------------------------------------------------ AFR section
SRC = (f"**Source:** `A14_AUDIT_2026-12-25.md` (DRAFT; passed by ChatGPT's step-7 review of 25-Dec-2026, Document 04, section 4, "
       f"step 7, and committed at {C8}; not approved by Rama), with its evidence file "
       "`evidence/A14_AUDIT_INTENT_SOURCES_2026-12-25.md`, and the STUDY (`A14_STUDY_2026-12-24.md`, DRAFT; committed at "
       f"`8c7fcaa0`), all in {FOLDER}.")
H = next(l for l in (REGDIR / AFR_F).read_text(encoding="utf-8").split("\n") if l.startswith("| Finding ID | Component | Area"))
assert H.count("|") == 16
ICNAMED = "; ".join(f"{join_ids(v)} with {i}" for i, v in ICS.items())
A = ["## A14 — Alerts and notifications", "",
     SRC + f" \"AUDIT line N\" in a cell is the line of that AUDIT, as committed at {C8}.", "",
     f"**Entries:** 47, proposed: 42 ISSUE-category items and 5 UNKNOWN / NOT ESTABLISHED items ({join_ids(UNK)}), as classified in the "
     f"AUDIT, sections {', '.join(SEC.values())} and 15 (parts {join_ids(list(SEC))}: ISSUE "
     + join_ids([str(npart[p][0]) for p in SEC]) + "; UNKNOWN / NOT ESTABLISHED " + join_ids([str(npart[p][1]) for p in SEC])
     + f"); KNOWN DEFECT given: 4 ({join_ids(KDG)}), provisional, as the AUDIT records them; contested readings: 2 ({join_ids(CON)}), none given, each kept OPEN by Rama (Open Issues "
     "Register A14-03 and A14-04). Where an A14 record stands beside an earlier topic's item (the AUDIT, sections 4 and 13), it is "
     "entered as an A14 entry, and the earlier item's classification, status and treatment stay its own topic's, unchanged. Not "
     "entered: the 50 MATCH items and the observations without a result (the AUDIT, sections 8.1, 9.1, 10.1 and 11.4), which stay in the AUDIT.", "",
     "**How this section is built:** as the A20 section, by program. The cells of the table have three origins. "
     "(a) AUDIT text with its AUDIT line: the cells \"Intended behaviour and its source\", \"Code path\", \"Actual behaviour and effective value\", "
     "\"Evidence\", \"Classification\" and \"Severity or impact\" reproduce the AUDIT's own words from the record's block, in full, and each gives its AUDIT line. "
     "The classification gives the record's result and labels. "
     "(b) From the AUDIT, without a line number: \"Finding ID\" and \"AUDIT record\" name the record and its section; \"Component\" and \"Finding\" are those of the AUDIT's "
     "section 15, the register proposal that ChatGPT's step-7 review accepted (the finding is the record's title without its result); \"Area and flow\" and \"Issue "
     "category\" are the record's own fields, in full, the latter with the categories it examined. In (a) and (b) a vertical bar in the AUDIT's text is escaped with a "
     "backslash. "
     "(c) Not AUDIT text: \"Raised with Rama\", \"Agreed treatment (Phase 2 input), or OPEN\" and \"Status\" record the issue discussion and Rama's confirmed decisions, in "
     "Claude's words, from the combined issue sheet, Rama's answers and the confirmed read-back; they give no AUDIT line. For the five UNKNOWN / NOT ESTABLISHED items the Status cell "
     "repeats the AUDIT's result and adds that there is no treatment. "
     f"The section is added at A14's issue discussion (Rama's answers of {DAY}, on one combined issue sheet; D-74, M4), for ChatGPT's review. For the cells of (a) and (b) the "
     "AUDIT record governs, its short names (section 1.7) included.", "",
     "### A14 treatment decisions", "",
     "Treatment options, as for A17 and A20: T1, agree to carry the finding forward as a Phase 2 input for "
     "examination and resolution; this is agreement to the treatment only and does not finally accept the underlying finding or its interpretation; T2, agree with the "
     "finding but do not carry it forward; T3, leave the treatment OPEN. T1 records an input to the Phase 2 proposal only (Document 04, "
     "section 5.5): it is not a V2 design decision, it changes no legacy finding, and no legacy behaviour becomes a new-system "
     "requirement automatically. T3 is not an agreed treatment: the treatment stays OPEN and is kept traceable in the Open Issues "
     "Register (Document 05, sections 8, 11.2 and 11.3). A treatment applies only to a record's ISSUE component or components: it "
     "changes no MATCH or UNKNOWN component, no result, classification, severity word, latent label or count, no KNOWN DEFECT "
     "disposition, and no earlier topic's record.", "",
     f"A14's issue discussion (Document 04, section 4, step 8; D-74, M4), {DAY}: Claude put the AUDIT's 42 ISSUE findings to Rama on one "
     "combined issue sheet (in three parts, given in one go), after ChatGPT had passed it" + SHEETWORD + ": one entry per finding, in 8 "
     "treatment groups (G1 to G8), with the AUDIT's two questions (section 14.1), its two contested KNOWN DEFECT readings (section 14.2), its five "
     "UNKNOWN / NOT ESTABLISHED items and two points about the project's own records (R-1 and R-2, below). The sheet named the four records with a provisional KNOWN DEFECT label and said that there was nothing to answer on "
     "them. It gave Claude's and ChatGPT's recommendations for each group separately, each for the new system only, and ChatGPT's advice on R-1 and R-2; it "
     "made none on the historical questions or the contested readings, preselected no answer and left every answer field blank. " + HOWANS
     + f" So {SPLIT}; none is T2 or T3 and none is split out from its group; the T1 treatment of all 42 is AGREED. Rama's answer, read back and confirmed, says what this means: \"" + MEAN
     + "\" So the status of these rows reads \"" + STAT + "\": the label AGREED (Document 05, section 3), for the treatment only; the AUDIT's results, classifications, labels, owners and evidence are unchanged, and so are the "
     "status words of earlier topics' rows. The two questions and the two contested readings stay OPEN (Open Issues Register A14-01 to A14-04), and "
     "no choice, wish or legacy intent of Rama's is inferred from them; Rama's preference on such questions is also recorded with A13's answers (this register, A13 "
     "section): \"" + A13WHY + "\" The five UNKNOWN / NOT ESTABLISHED items receive no treatment; they keep their status and stay on record in this register for Phase 2, with the open entries. With each group ChatGPT's recommendation is quoted below"
     " as the group's Phase 2 consideration, carried forward, not approved: Rama accepts it as an input to Phase 2; it is not a requirement, a design decision "
     "or an approval for V2; it establishes no legacy intent, gives or changes no KNOWN DEFECT and answers no question. Claude's recommendations stood on the sheet only.", "",
     f"R-1, OPEN. Eleven conflicts of the sources stay open without a question of their own (the AUDIT, section 14.3): {ICNAMED}. The sheet showed each under its finding with the words \"Left open\" and asked how the "
     "registers are to keep them. ChatGPT had advised no separate Open Issues Register entries, as for A20 (D-73). Rama answered OPEN: \"" + ANS["RAMA_R1"] + "\" and \"" + ANS["RAMA_R1B"] + "\" So this version makes no entry for them in the "
     "Open Issues Register and rules none out; they are named here and in the rows of their findings, with their source references in the AUDIT's evidence file, and no side is chosen in any of them. R-1 is to be put to Rama again before A14's topic package is "
     "approved.", "",
     "R-2, OPEN. A06's records say that the program sends a warning about signals that are too old, at most one in 60 seconds (A06 AUDIT, PQ-03; A06 RECONCILED TOPIC RECORD, section 4.4); NC-01 shows that at the "
     "baseline this warning cannot be sent (the AUDIT, section 14.4). ChatGPT had advised a short note in A06's record, as a separate reviewed change. Rama answered OPEN: \"" + ANS["RAMA_R2"] + "\" Neither text of A06 is changed; the "
     "discrepancy stands here and is kept in A14's RECONCILED TOPIC RECORD.", "",
     "One precision to WT-01 came from ChatGPT's step-7 review of the AUDIT and stood on the sheet: the finding holds when the closing command of the mail session, which still runs after the error, completes; when that command ends in an error of "
     "its own, the case counts as a mail error (WT-04). It changes no result, and the AUDIT's text, which the row gives, is unchanged; the precision is carried into the RECONCILED TOPIC RECORD.", "",
     "What stays with other topics: what the switch does to the notifier's own critical alerts is A03 E-01 (beside SV-04), and place 7 of the 22 places of OW-01 is A10 AS-08; neither is counted again here. Two of the 23 calls of NC-02 stand in earlier records as well "
     "(A11 XF-10 and A01 C37). Each of these four keeps its result, owner and treatment. The events, their meaning and the decisions behind them stay with the topics that produce them (the AUDIT, section 13). Whether an alert was sent, delivered or received stays "
     f"UNKNOWN / NOT ESTABLISHED ({join_ids(UNK)}); acceptance by a provider is not receipt by a person. The 15 entries of earlier topics whose Owner field names A14 (the AUDIT, section 4.3) were not asked again, stay unchanged and are not reopened.", ""]
for g in GI:
    ids = GI[g]
    b = f"- **Group {g} — {GT[g]} ({len(ids)} findings: {', '.join(ids)}).** Rama's choice: T1, carry forward as a Phase 2 input."
    qs = [q for q in QREC if any(i in ids for i in QREC[q])]
    b += (" Question: " + "; ".join(f"{q} ({join_ids(QREC[q])}), answered OPEN (Open Issues Register {OID[q]})" for q in qs) + "." if qs else " Question: none.")
    ks = [i for i in ids if i in KDS]
    if ks:
        assert len(ks) == 1
        b += f" Contested KNOWN DEFECT reading: {KDS[ks[0]][0]} ({ks[0]}; {KDS[ks[0]][1]}), answered OPEN."
    b += (" Phase 2 consideration (ChatGPT's recommendation for the group on Claude's issue sheet, from ChatGPT's review of "
          f"25-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision): \"{CG[g]}\"")
    A.append(b)
A += ["", "### A14 findings", "", H, "|" + "---|" * 15] + rows
A += ["", "### A14 counts", "", "| Result | Entries |", "|---|---|",
      f"| ISSUE | 42 (KNOWN DEFECT: 4 given, provisional: {join_ids(KDG)}; 2 contested readings, none given, OPEN: {join_ids(CON)}; T1 treatment AGREED, carried forward to Phase 2: 42 (groups G1 to G8)) |",
      "| UNKNOWN / NOT ESTABLISHED | 5 |", "| **Entries** | **47** |"]

L = (REGDIR / AFR_F).read_text(encoding="utf-8").split("\n")
assert L[-1] == "" and L[-2] == "| **Entries** | **22** |"
k = next(n for n, l in enumerate(L) if l.startswith("**Revision history:**"))
assert "Eighty-eighth version" in L[k] and "Eighty-ninth version" not in L[k]
L[k] += (f" Eighty-ninth version, {ISO}: the A14 section added with 47 entries, at A14's issue discussion (Document 04, section 4, step 8; "
         f"D-74, M4): the 42 ISSUE findings and the 5 UNKNOWN / NOT ESTABLISHED items of the A14 AUDIT (DRAFT, committed at {C8}), "
         f"with the cells of AUDIT text taken by program from its record blocks and its section 15; the 42 findings raised with Rama on {DAY} on one combined issue sheet, in 8 treatment groups: "
         f"{SPLIT}, so the 42 entries have the status \"{STAT}\", which agrees the treatment only and finally accepts or approves no finding, interpretation or proposed future-system treatment; the AUDIT's two questions and its two contested KNOWN DEFECT readings answered OPEN (Open Issues "
         "Register A14-01 to A14-04); the 5 UNKNOWN / NOT ESTABLISHED items with no treatment, kept on record for Phase 2; ChatGPT's recommendation for each group quoted"
         ", carried forward, not approved; the points R-1 (how the eleven conflicts of the sources without a question are kept) and R-2 (a note in A06's record) left OPEN by Rama; after the read-back Rama confirmed; recorded under \"A14 treatment decisions\"; for "
         "ChatGPT's review of its exact diff and Rama's separate approval of its commit; no result, classification, severity word, latent "
         "label, KNOWN DEFECT disposition or count of the AUDIT changed; no entry of A01 to A13, A16, A17 or A20 changed.")
(OUTDIR / AFR_F).write_text("\n".join(L[:-1] + [""] + A) + "\n", encoding="utf-8")

# ------------------------------------------------------------------ OIR section
AUD = "\n".join(LINES)
QTXT = {}
for q in QREC:
    m = re.search(r"(?m)^- \*\*" + q + r" \((.*?)\)\.\*\* (.*)$", AUD)
    QTXT[q] = (m[1], m[2])
QH = {"Q-01": "whether the switch `alerts.telegram.enabled` was meant to stop every kind of alert, or the messages to Telegram only",
      "Q-02": "whether a message was meant to go out before a further step of trading, also when that step then waits for it"}
QIC = {"Q-01": "IC-03", "Q-02": "IC-14"}
assert all(QIC[q] in QTXT[q][0] for q in QREC)


def result_of(i):
    return f"{i} (section {SEC[i[:2]]}): \"{S15[i]['result']}\""


def treat_of(ids):
    gs = {}
    for i in ids:
        gs.setdefault(GROUP[i], []).append(i)
    return "; ".join(f"{join_ids(v)}: T1 treatment AGREED, carried forward to Phase 2 (group {g})" for g, v in gs.items())


SHEET = f"Claude's combined issue sheet (final, in three parts), after ChatGPT's review of it (passed{SHEETWORD}; its recommendation for each group and its suggestion for each question added)"
ANSWQ, ANSWK = (f" Rama's answer: OPEN, {ANS['QWHERE']} (\"{wo}\"). Claude's "
        f"read-back was confirmed by Rama in the Claude chat on {DAY} (\"{ANS['CONFIRM']}\"); the file is not kept (D-17)." for wo in (ANS["RAMA_Q"], ANS["RAMA_K"]))
CGPT = ("(ChatGPT's review of the sheet had written OPEN for it; the sheet did not repeat this, because the answer is Rama's, and Claude's message with the sheet named OPEN as ChatGPT's recommendation.)")
CGPTK = ("(ChatGPT's review of the sheet had recommended OPEN; the sheet did not repeat it, and Claude's message with the sheet named it as ChatGPT's recommendation.)")
NEXT = ("None in the discussion; {what} is carried into the RECONCILED TOPIC RECORD (step 10; D-74, M5) as unresolved (Document 05, sections 8, "
        "11.2 and 11.3) and into Phase 2{ph2}; any effect of a "
        "later answer on a record is settled after ChatGPT's review; it changes only by Rama's later decision, recorded in the Decision "
        "Register (D-13).")
PREF = ", where Rama prefers to answer the historical questions of all topics together"
E, T = [], []


def entry(oid, head, fields, short, raised, status):
    T.append(f"| {oid} | {short} | {raised} | {status} |")
    E.extend([f"### {oid} — {head}", "", "| Field | Entry |", "|---|---|", f"| Issue ID | {oid} |", "| Topic | A14 |"])
    for k_ in ["Question or discrepancy", "Evidence", "Impact", "Owner", "Raised with Rama", "Next action", "Status", "Resolution"]:
        E.append(f"| {k_} | {esc(fields[k_])} |")
    E.append("")


for q, ids in QREC.items():
    oid = OID[q]
    text = QTXT[q][1]
    old, answers = data.Q[q][2], data.Q[q][3]
    key = "What the old system did: "
    assert old.startswith(key)
    old = old[len(key):]
    tr = treat_of(ids)
    beside = " The contested KNOWN DEFECT reading of DV-02 stands beside it (A14-03); neither answers the other." if q == "Q-01" else ""
    entry(oid, f"{q}: {QH[q]}", {
        "Question or discrepancy": f"The AUDIT's question {q} (section 14.1; its wording unchanged): \"{text}\" The choices on Claude's issue sheet: "
                                   f"{answers}. A question about what was meant in the old system; not V2 design.",
        "Evidence": f"The A14 AUDIT, as committed at {C8}; results as recorded: {'; '.join(result_of(i) for i in ids)}. "
                    + f"What the old system did, as Claude's issue sheet gave it: {old} The sources on it: {QIC[q]} (the AUDIT's evidence file, its conflicts between sources); none is chosen."
                    + (" The 22 places: the AUDIT, section 8.1." if q == "Q-02" else ""),
        "Impact": "No result, classification, severity word, latent label, owner, status or MATCH / ISSUE / UNKNOWN / NOT ESTABLISHED count changes "
                  "on the answer, and no legacy intent or choice for the new system is inferred. "
                  + f"The treatment of the records is decided separately: {tr} (Audit Findings Register, A14 section).{beside} "
                  + f"Rama's answer is a statement of Rama's, not evidence of what ran (Document 06, section "
                  f"4.2). Record IDs covered by this answer: {join_ids(ids)}.",
        "Owner": "Rama answers; Claude records. Topic: A14.",
        "Raised with Rama": f"{DAY}, on {SHEET}; the sheet gave the AUDIT's question unchanged, with the records it covers and the choices, made no "
                            f"recommendation on the answer, preselected none and left the answer field blank. {CGPT}" + ANSWQ,
        "Next action": NEXT.format(what="the OPEN question", ph2=PREF),
        "Status": f"OPEN QUESTION, OPEN FOR RAMA (Rama answered OPEN, {DAY}). " + f"{tr}. " + "Not a V2 design decision.",
        "Resolution": f"(1) FACT / HISTORICAL as in Evidence and the AUDIT records, unchanged. (2) Rama's answer: OPEN; no choice, wish or legacy "
                      f"intent is inferred. (3) Treatment: {tr}. Phase 2 consideration for this question (ChatGPT's suggestion in its review of Claude's issue "
                      "sheet, 25-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Rama accepts it as an input for consideration in Phase 2 only; it is no answer to the question about the old system and no design "
                      f"decision): \"{CQ[q]}\"",
    }, f"AUDIT question {q} (section 14.1); records: {', '.join(ids)}", f"{DAY}, A14's combined issue sheet; read-back confirmed",
        f"OPEN QUESTION, OPEN FOR RAMA (Rama answered OPEN, {DAY}); treatment: "
        + "; ".join(f"{i} T1" for i in ids) + ", agreed (Audit Findings Register)")

KH = {"DV-02": "with the switch off, a waiting alert that nobody sent is marked as delivered", "WT-05": "the limit of 30 seconds does not end the pass while an e-mail is still being sent"}
A142 = {k: re.search(r"(?m)^- \*\*" + k + r" \([A-Z]{2}-\d\d\)\.\*\* (.*)$", AUD)[1] for k, *_ in data.KD}
OWN = {"DV-02": " The question about the switch (Q-01, A14-01) stands beside it; neither answers the other.", "WT-05": ""}
KSRC = {"DV-02": "IC-03 (the AUDIT, section 14.3, and its evidence file, its conflicts between sources); none is chosen.",
        "WT-05": "the AUDIT records no conflict between sources for this record; the two readings differ on condition (c) of the rule."}
for kd, i, line, r1, r2 in data.KD:
    oid, g = KDS[i][1], GROUP[i]
    t1 = treat_of([i]).split(": ")[1]
    entry(oid, f"{kd}: the contested KNOWN DEFECT reading of record {i} ({KH[i]})", {
        "Question or discrepancy": f"The contested KNOWN DEFECT reading {kd} of record {i}, as the AUDIT states it (section 14.2): \"{A142[kd]}\" The rule is "
                                   f"the A01 AUDIT's, section 1.6, applied by the A14 AUDIT, section 1.6; the AUDIT takes no side. As Claude's issue sheet gave "
                                   f"it: {line} Reading 1 (no label): {r1} Reading 2 (label): {r2} (The AUDIT names the reading with the label first.) Which reading holds for the record; a question about the "
                                   "legacy system's record, not V2 design.",
        "Evidence": f"AUDIT record {i} (section {SEC[i[:2]]}; group {g}), as committed at {C8}: \"{S15[i]['finding']}\" Result and classification as "
                    f"recorded: \"{fld(i, 'Result and classification')}\" Severity as recorded: \"{fld(i, 'Severity or impact')}\" The sources on it: {KSRC[i]}",
        "Impact": "No result, classification, severity word, latent label, owner, status or MATCH / ISSUE / UNKNOWN / NOT ESTABLISHED count changes on "
                  f"the answer. {i} is a finding on either reading; its KNOWN DEFECT position stays as the AUDIT records it (contested, none given), and "
                  f"its treatment is decided separately: {t1} (Audit Findings Register, A14 section).{OWN[i]} Rama's answer is a "
                  f"statement of Rama's, not evidence of what ran (Document 06, section 4.2). Record IDs covered by this answer: {i}.",
        "Owner": "Rama answers; Claude records. Topic: A14.",
        "Raised with Rama": f"{DAY}, on {SHEET}; the sheet gave both readings, made no recommendation between them, preselected none and left the answer "
                            f"field blank. {CGPTK}" + ANSWK,
        "Next action": NEXT.format(what="the OPEN reading", ph2=""),
        "Status": f"Reading: OPEN QUESTION (Rama answered OPEN, {DAY}; neither reading chosen; KNOWN DEFECT contested, none given, as the AUDIT "
                  f"records). Treatment of {i}: {t1}. Not a V2 design decision.",
        "Resolution": "(1) FACT / HISTORICAL / INTERPRETATION as in Evidence and the AUDIT record, unchanged. (2) Rama's answer on the reading: OPEN; no "
                      f"reading, intent or historical event is inferred. (3) Treatment: {g}, T1, "
                      "a Phase 2 input, recorded with ChatGPT's recommendation for the group, carried forward, not approved"
                      " (Audit Findings Register, \"A14 treatment decisions\"); it answers no reading.",
    }, f"AUDIT contested KNOWN DEFECT reading {kd} (section 14.2); records: {i}", f"{DAY}, A14's combined issue sheet; read-back confirmed",
        f"Reading: OPEN QUESTION (Rama answered OPEN, {DAY}); treatment of {i}: T1, agreed (Audit Findings Register)")

O = ["## A14 — Alerts and notifications", "",
     SRC + " Section and record references below without a file name are to that AUDIT. 4 entries: A14-01 and A14-02 (the AUDIT's two questions, Q-01 "
           f"and Q-02) and A14-03 and A14-04 (its two contested KNOWN DEFECT readings, KD-1 and KD-2), raised with Rama on {DAY} on one combined issue "
           "sheet.", "",
     f"**Discussion:** in one round (D-74, M4), {DAY}: Claude's combined issue sheet put to Rama the AUDIT's 42 ISSUE findings in 8 treatment groups, its "
     "two questions, its two contested KNOWN DEFECT readings, its five UNKNOWN / NOT ESTABLISHED items and two points about the project's own records (R-1 and R-2); ChatGPT reviewed it before Rama got "
     "it, and no answer was preselected. Rama left the two questions and the two readings OPEN, so each has one entry here. "
     f"The treatments: {SPLIT}, so no group is T3 and none has an entry here (Audit Findings Register, \"A14 treatment decisions\"). The answers "
     "were read back to Rama, and confirmed before they were recorded. The five UNKNOWN / NOT ESTABLISHED items stay as the AUDIT records "
     f"them. The eleven conflicts of the sources without a question ({join_ids(ICL)}; the AUDIT, section 14.3) have no entry in this version, and none is ruled out: whether they get entries of their own is point R-1, which Rama left OPEN (\""
     + ANS["RAMA_R1"] + "\"). They stand with their findings in the Audit Findings Register. Point R-2, a note in A06's approved record on what NC-01 shows, is OPEN too, and no text of A06 is changed. The 15 entries of earlier topics whose Owner field names A14 (the AUDIT, section 4.3, with "
     "the A14 record beside each) were not asked again and keep their IDs, owners and statuses.", "",
     "| Issue ID | AUDIT IDs | Raised with Rama | Status |", "|---|---|---|---|"] + T + [""] + E
while O[-1] == "":
    O.pop()
s43 = AUD[AUD.index("### 4.3 "):AUD.index("### 4.4 ")]
assert len(re.findall(r"(?m)^\| A\d\d-\d\d \|", s43)) == 15
L = (REGDIR / OIR_F).read_text(encoding="utf-8").split("\n")
assert L[-1] == "" and L[-2].startswith("| Resolution | ")
k = next(n for n, l in enumerate(L) if l.startswith("**Revision history:**"))
assert "Ninety-seventh version" in L[k] and "Ninety-eighth version" not in L[k]
L[k] += (f" Ninety-eighth version, {ISO}: the A14 section added with 4 entries at A14's issue discussion (Document 04, section 4, step 8; D-74, M4), put to Rama "
         f"on one combined issue sheet on {DAY}: A14-01 and A14-02, one for each of the AUDIT's two questions (section 14.1), and A14-03 and A14-04 for "
         f"its two contested KNOWN DEFECT readings (section 14.2), each answered OPEN by Rama; {SPLIT}, the treatment only (Audit "
         "Findings Register, A14 section), so no entry for a treatment group; no entry is made or ruled out for the eleven conflicts of the sources without a question, a point that Rama left OPEN (R-1); after the read-back Rama confirmed; for ChatGPT's review of its "
         "exact diff and Rama's separate approval of its commit; every other entry unchanged.")
(OUTDIR / OIR_F).write_text("\n".join(L[:-1] + [""] + O) + "\n", encoding="utf-8")
print("AFR rows", len(rows), "| AUDIT cells", 6 * len(rows), "in full | OIR entries", len(T), "| T1", len(ISS), "| section sizes", sum(map(len, A)), sum(map(len, O)))
