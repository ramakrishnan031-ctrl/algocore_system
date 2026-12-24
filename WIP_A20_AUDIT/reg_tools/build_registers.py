"""build_registers.py REGDIR OUTDIR ANSWERS_FILE

Builds the A20 step-8 register change (D-72, M4) from the committed registers in REGDIR (read only) and the A20 AUDIT as committed at
2a64280b; writes the two changed registers to OUTDIR:
  - AUDIT_FINDINGS_REGISTER_2026-11-06.md: eighty-seventh version; new A20 section (22 entries, by program)
  - OPEN_ISSUES_REGISTER_2026-11-05.md: ninety-sixth version; new A20 section (A20-01 to A20-04)
Made from A17's script; the answers come from ANSWERS_FILE.
"""
import re
import runpy
import sys
from pathlib import Path
sys.path[:0] = ["/home/user/a20/reg/tools", "/home/user/a20/audit/au/sheet"]
from a20lib import records, section13, LINES  # noqa: E402
import data  # noqa: E402  (the final sheet's groups, questions and readings)
from split import split  # noqa: E402
import recs  # noqa: E402  (ChatGPT's 6 recommendations and 3 suggestions, from its review file)

REGDIR, OUTDIR = Path(sys.argv[1]), Path(sys.argv[2])
ANS = runpy.run_path(sys.argv[3])
OUTDIR.mkdir(parents=True, exist_ok=True)
AFR_F, OIR_F = "AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md"
DAY, ISO, C8 = ANS["DAY"], ANS["ISO"], "`2a64280b`"
FOLDER = ("`doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
          "A20_PRE_FLIGHT_ORCHESTRATION_AND_READINESS_CHECKS/`")
EL = " (…)"
R, extra = records()
assert not extra
S11 = section13()
assert list(R) == list(S11) and len(R) == 22
SEC = {"TR": "5.2", "NT": "6.2", "CH": "7.2", "FX": "8.2", "LG": "9.2"}
UNK = [i for i in R if S11[i]["result"].startswith("UNKNOWN")]
ISS = [i for i in R if S11[i]["result"].startswith("ISSUE")]
assert UNK == ["NT-03", "CH-10", "FX-04"] and len(ISS) == 19
GT = {g: t for g, t, _, _ in data.G}
GI = {g: [r[0] for r in rows] for g, _, _, rows in data.G}
GROUP = {i: g for g, v in GI.items() for i in v}
assert sorted(GROUP) == sorted(ISS) and len(GI) == 6
assert set(ANS["TREAT"]) == set(GI) and set(ANS["EXC"]) <= set(ISS)
TREAT = {i: ANS["EXC"].get(i, ANS["TREAT"][GROUP[i]]) for i in ISS}
assert set(TREAT.values()) <= {"T1", "T2"}, "T3 needs an Open Issues Register entry for the group"
WORD = {"T1": "carry forward as a Phase 2 input", "T2": "agreed, not carried forward"}
T1S, T2S = [i for i in ISS if TREAT[i] == "T1"], [i for i in ISS if TREAT[i] == "T2"]
KDS = {k[1]: (k[0], f"A20-{n + 3:02d}") for n, k in enumerate(data.KD, 1)}
assert len(KDS) == 1 and set(KDS) == {i for i in R if "KNOWN DEFECT contested" in S11[i]["result"]}
CON = [i for i in R if i in KDS]                    # the contested records, in the AUDIT's order
QREC = {q: re.findall(r"\b(?:TR|NT|CH|FX|LG)-\d\d\b", v[0]) for q, v in data.Q.items()}
assert QREC == {"Q-01": ["LG-02"], "Q-02": ["NT-01"], "Q-03": ["CH-04"]}
OID = {q: f"A20-{int(q[2:]):02d}" for q in QREC}
QOF = {r: (q, OID[q]) for q, rs in QREC.items() for r in rs}
CG, CQ = recs.CG, recs.CQ
assert set(CG) == set(GI) and set(CQ) == set(QREC)
OPENW = ANS["RAMA_Q"]
A13WHY = ("I prefer to answer the historical questions across A01 to A20 together during Phase 2, when the full system context is available.")
assert A13WHY in (REGDIR / AFR_F).read_text(encoding="utf-8")


def esc(s):
    assert "\n" not in s
    return re.sub(r"(?<!\\)\|", r"\\|", s)


def shorten(t, limit):
    if len(t) <= limit:
        return t
    for seps, floor in [(["; ", ". "], 0.5), ([", "], 0.5), ([" "], 0.0)]:
        ks = set()
        for sep in seps:
            k = t.rfind(sep, 0, limit)
            while k > 0:
                ks.add(k)
                k = t.rfind(sep, 0, k)
        for k in sorted(ks, reverse=True):
            if k < limit * floor:
                break
            head = t[:k].rstrip(" ;,:")
            if head.count("`") % 2 == 0 and head.count("(") == head.count(")") and head.count('"') % 2 == 0:
                return head + EL
    raise ValueError("no cut point: " + t[:80])


def join_ids(ids):
    return ", ".join(ids[:-1]) + " and " + ids[-1] if len(ids) > 1 else ids[0]


def fld(i, name):
    return R[i]["f"][name][1]


CONF = f"read-back confirmed by Rama on {DAY}"
SPLIT = split(ANS)
ICS = data.IC                                        # the five conflicts that stay open without a question (AUDIT, section 12.3)
assert sorted(v[0] for v in ICS.values()) == ["IC-02", "IC-03", "IC-06", "IC-08", "IC-09"]
STAT = "T1 AGREED — CARRIED FORWARD TO PHASE 2"         # as for A17
MEAN = ANS["MEAN"]                                  # Rama's own sentence, read back and confirmed
SHEETWORD = ANS["SHEETWORD"]                        # how ChatGPT passed the sheet, e.g. " without a correction"
# ------------------------------------------------------------------ AFR rows
FULL = {"CH-06", "CH-07"}                             # their "actual behaviour" cell in full: the records that ChatGPT's first review narrowed (R2, R3)
LIMIT = {"Intended behaviour and source": 500, "Actual behaviour and effective value": 500}
rows = []
for i in R:
    f, s = R[i]["f"], S11[i]
    assert R[i]["title"] == s["finding"] + f" ({s['result']})", i
    c = {}
    for k in ["Intended behaviour and source", "Actual code path", "Actual behaviour and effective value", "Evidence",
              "Result and classification", "Severity or impact"]:
        n, x = f[k]
        c[k] = esc(shorten(x, 10 ** 6 if i in FULL and k.startswith("Actual behaviour") else LIMIT.get(k, 10 ** 6))) + f" (AUDIT line {n})"
    if i in GROUP:
        g = GROUP[i]
        raised = f"{DAY}, A20's combined issue sheet (D-72, M4), group {g}; {CONF}"
        if i in QOF:
            raised += f"; question {QOF[i][0]}, answered OPEN: Open Issues Register {QOF[i][1]}"
        if i in KDS:
            raised += f"; contested KNOWN DEFECT reading {KDS[i][0]}, answered OPEN: Open Issues Register {KDS[i][1]}"
        treat = (f"A20 group {g}, T1: carried forward as a Phase 2 input (\"A20 treatment decisions\", above)" if TREAT[i] == "T1" else
                 f"A20 group {g}, T2: agreed, not carried forward (\"A20 treatment decisions\", above)")
        if i in ICS:
            raised += f"; the conflict of the sources {ICS[i][0]} was shown with it, undecided, and Rama was not asked about it"
        assert TREAT[i] == "T1"; status = STAT
    else:
        raised = (f"{DAY}, A20's combined issue sheet (D-72, M4), section 4 of its part 1, for information; no recollection was asked for and none "
                  f"given; {CONF}")
        treat = "Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED)"
        status = "UNKNOWN / NOT ESTABLISHED (no treatment)"
    row = [i, s["comp"].replace("|", "\\|"), esc(f["Area and flow"][1]), esc(s["finding"]), esc(f["Issue category"][1]),
           f"{SEC[i[:2]]}, {i}", c["Intended behaviour and source"], c["Actual code path"],
           c["Actual behaviour and effective value"], c["Evidence"], c["Result and classification"],
           c["Severity or impact"], raised, treat, status]
    assert len(row) == 15 and all(row), i
    rows.append("| " + " | ".join(row) + " |")
nshort = sum(r.count(EL + " (AUDIT line") for r in rows)
npart = {p: (sum(i.startswith(p) for i in ISS), sum(i.startswith(p) for i in UNK)) for p in SEC}
assert npart == {"TR": (3, 0), "NT": (2, 1), "CH": (8, 1), "FX": (2, 1), "LG": (4, 0)}

# ------------------------------------------------------------------ AFR section
SRC = (f"**Source:** `A20_AUDIT_2026-12-24.md` (DRAFT, Revision 1; passed by ChatGPT's step-7 review of 24-Dec-2026, Document 04, section 4, "
       f"step 7, and committed at {C8}; not approved by Rama), with its evidence file "
       "`evidence/A20_AUDIT_INTENT_SOURCES_2026-12-24.md`, and the STUDY (`A20_STUDY_2026-12-24.md`, DRAFT; committed at "
       f"`10ee3054`), all in {FOLDER}.")
H = next(l for l in (REGDIR / AFR_F).read_text(encoding="utf-8").split("\n") if l.startswith("| Finding ID | Component | Area"))
assert H.count("|") == 16
HOWANS = ANS["HOW"]
A = ["## A20 — Pre-flight orchestration and readiness checks", "",
     SRC + f" \"AUDIT line N\" in a cell is the line of that AUDIT, as committed at {C8}.", "",
     f"**Entries:** 22, proposed: 19 ISSUE-category items and 3 UNKNOWN / NOT ESTABLISHED items ({join_ids(UNK)}), as classified in the "
     "AUDIT, sections 5.2, 6.2, 7.2, 8.2, 9.2 and 13 (parts TR, NT, CH, FX and LG: ISSUE "
     + join_ids([str(npart[p][0]) for p in SEC]) + "; UNKNOWN / NOT ESTABLISHED " + join_ids([str(npart[p][1]) for p in SEC])
     + f"); KNOWN DEFECT given: none; contested readings: 1 ({join_ids(CON)}), not given, kept OPEN by Rama (Open Issues "
     "Register A20-04). Where an A20 record stands beside an earlier topic's item (the AUDIT, sections 4 and 11), it is "
     "entered as an A20 entry, and the earlier item's classification, status and treatment stay its own topic's, unchanged. Not "
     "entered: the 42 MATCH items and the ten coverage observations without a result (the AUDIT, section 7.6), which stay in the AUDIT.", "",
     "**How this section is built:** as the A17 section, by program. The cells of the table have three origins. "
     "(a) AUDIT text with its AUDIT line: the cells \"Intended behaviour and its source\", \"Code path\", \"Actual behaviour and effective value\", "
     "\"Evidence\", \"Classification\" and \"Severity or impact\" reproduce the AUDIT's own words from the record's block, and each gives its AUDIT line. "
     "They are given in full, except that the intended-behaviour and the actual-behaviour cells give the opening of a long field, shortened at a clause boundary where "
     "marked \"(…)\"; for CH-06 and CH-07, which ChatGPT's first review of the AUDIT narrowed, the actual-behaviour cell is given in full. The classification gives the "
     "record's result and labels. "
     "(b) From the AUDIT, without a line number: \"Finding ID\" and \"AUDIT record\" name the record and its section; \"Component\" and \"Finding\" are those of the AUDIT's "
     "section 13, the register proposal that ChatGPT's step-7 review accepted (the finding is the record's title without its result); \"Area and flow\" and \"Issue "
     "category\" are the record's own fields, in full, the latter with the categories it examined. In (a) and (b) a vertical bar in the AUDIT's text is escaped with a "
     "backslash. "
     "(c) Not AUDIT text: \"Raised with Rama\", \"Agreed treatment (Phase 2 input), or OPEN\" and \"Status\" record the issue discussion and Rama's confirmed decisions, in "
     "Claude's words, from the combined issue sheet, Rama's answers and the confirmed read-back; they give no AUDIT line. For the three UNKNOWN / NOT ESTABLISHED items the Status cell "
     "repeats the AUDIT's result and adds that there is no treatment. "
     f"The section is added at A20's issue discussion (Rama's answers of {DAY}, on one combined issue sheet; D-72, M4), for ChatGPT's review. For the cells of (a) and (b) the "
     "AUDIT record governs, its short names (section 1.7) included.", "",
     "### A20 treatment decisions", "",
     "Treatment options, as for A17: T1, agree to carry the finding forward as a Phase 2 input for "
     "examination and resolution; this is agreement to the treatment only and does not finally accept the underlying finding or its interpretation; T2, agree with the "
     "finding but do not carry it forward; T3, leave the treatment OPEN. T1 records an input to the Phase 2 proposal only (Document 04, "
     "section 5.5): it is not a V2 design decision, it changes no legacy finding, and no legacy behaviour becomes a new-system "
     "requirement automatically. T3 is not an agreed treatment: the treatment stays OPEN and is kept traceable in the Open Issues "
     "Register (Document 05, sections 8, 11.2 and 11.3). A treatment applies only to a record's ISSUE component or components: it "
     "changes no MATCH or UNKNOWN component, no result, classification, severity word, latent label or count, no KNOWN DEFECT "
     "disposition, and no earlier topic's record.", "",
     f"A20's issue discussion (Document 04, section 4, step 8; D-72, M4), {DAY}: Claude put the AUDIT's 19 ISSUE findings to Rama on one "
     "combined issue sheet (in two parts, given in one go), after ChatGPT had passed it" + SHEETWORD + ": one line per finding, in 6 "
     "treatment groups (G1 to G6), with the AUDIT's three questions (section 12.1), its contested KNOWN DEFECT reading (section 12.2) and its three "
     "UNKNOWN / NOT ESTABLISHED items. The sheet gave Claude's and ChatGPT's recommendations for each group separately, each for the new system only, "
     "made none on the historical questions or the contested reading, preselected no answer and left every answer field blank. " + HOWANS
     + f" So {SPLIT}"
     + ("; none is T2 or T3 and none is split out from its group" if not T2S else ("; none is T3" if T1S else "; none is T1 or T3"))
     + "; the T1 treatment of all 19 is AGREED. Rama's answer, read back and confirmed, says what this means: \"" + MEAN + "\" So the status of these rows reads \"" + STAT + "\": the label AGREED (Document 05, section 3), for the treatment only; the AUDIT's results, classifications, owners and evidence are unchanged, and so are the status words of earlier topics' rows. The three questions and the contested reading stay OPEN (Open Issues Register A20-01 to A20-04), and "
     "no choice, wish or legacy intent of Rama's is inferred from them; Rama's preference on such questions is recorded with A13's answers (this register, A13 "
     "section): \"" + A13WHY + "\" The three UNKNOWN / NOT ESTABLISHED items receive no treatment; they keep their status and stay on record in this register for Phase 2, with the open entries. With each group ChatGPT's recommendation is quoted below"
     + (" as the group's Phase 2 consideration, carried forward, not approved: Rama accepts it as an input to Phase 2; it is not a requirement, a design decision "
        "or an approval for V2; it establishes no legacy intent, gives or changes no KNOWN DEFECT and answers no question." if T1S else ".")
     + " Claude's recommendations are recorded only as shown.", "",
     "Five conflicts of the sources stay open without a question of their own (the AUDIT, section 12.3): "
     + "; ".join(f"{c} with {i}" for i, (c, _) in ICS.items()) + ". The sheet showed each under its finding, asked nothing on them and left Rama free to say something on any of them; "
     + ANS["ICWORD"] + " As ChatGPT's review of the sheet agreed, they have no entry in the Open Issues Register; they are carried into the RECONCILED TOPIC RECORD as they stand.", "",
     "What stays with other topics: what the briefing does with the result file is A16 CW-05; two phases that write at the same time are A03 G-06, the records that are dropped from the log A03 G-25 "
     "and the tables that the dashboard reads and nobody writes A03 H-15; row 64, on the receiver's queue, is A06 WD-13. Each keeps its result, owner and treatment. What the checks look at stays with its "
     "own topic: the settings with A02, the database with A03, the token and the broker with A04, the instrument list and the calendar with A05, the receiver with A06, the kill switch with A13, the sending "
     "of the e-mail with A14, the dashboard and the watchman with A15, the declared times and the briefing with A16, the services and packages with A17. Whether, when and with what result a phase ran stays "
     f"UNKNOWN / NOT ESTABLISHED ({join_ids(UNK)}). The ten entries of earlier topics whose Owner field names A20 (the AUDIT, section 4.3) and A03-04 to A03-06 were not asked again, stay unchanged and are not reopened.", ""]
for g in GI:
    ids = GI[g]
    tg = ANS["TREAT"][g]
    exc = [i for i in ids if TREAT[i] != tg]
    b = f"- **Group {g} — {GT[g]} ({len(ids)} findings: {', '.join(ids)}).** Rama's choice: {tg}, {WORD[tg]}"
    b += f", except {join_ids(exc)}: {TREAT[exc[0]]}, {WORD[TREAT[exc[0]]]}." if exc else "."
    qs = [q for q in QREC if any(i in ids for i in QREC[q])]
    if qs:
        b += (" Question: " if len(qs) == 1 else " Questions: ") + "; ".join(
            f"{q} ({join_ids(QREC[q])}), answered OPEN (Open Issues Register {OID[q]})" for q in qs) + "."
    else:
        b += " Question: none."
    ks = [i for i in ids if i in KDS]
    if ks:
        b += (" Contested KNOWN DEFECT reading: " if len(ks) == 1 else " Contested KNOWN DEFECT readings: ") + "; ".join(
            f"{KDS[i][0]} ({i}; {KDS[i][1]})" for i in ks) + (", answered OPEN." if len(ks) == 1 else "; all answered OPEN.")
    if any(TREAT[i] == "T1" for i in ids):
        only = [i for i in ids if TREAT[i] == "T1"]
        lim = f" for {join_ids(only)} only" if len(only) < len(ids) else ""
        b += (f" Phase 2 consideration{lim} (ChatGPT's recommendation for the group on Claude's issue sheet, from ChatGPT's review of "
              f"24-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision): "
              f"\"{CG[g]}\"")
    else:
        b += (" ChatGPT's recommendation for the group on Claude's issue sheet, from ChatGPT's review of 24-Dec-2026, word for word, recorded as given and "
              f"not carried forward: \"{CG[g]}\"")
    A.append(b)
A += ["", "### A20 findings", "", H, "|" + "---|" * 15] + rows
A += ["", "### A20 counts", "", "| Result | Entries |", "|---|---|",
      f"| ISSUE | 19 (KNOWN DEFECT: none given; 1 contested reading, none given, OPEN: {join_ids(CON)}; T1 treatment AGREED, carried forward to Phase 2: "
      + ("; ".join(x for x in [f"{len(T1S)}" + (" (groups G1 to G6)" if not T2S else "") if T1S else "",
                               f"T2 for {len(T2S)} ({join_ids(T2S)})" if T2S else ""] if x)) + ") |",
      "| UNKNOWN / NOT ESTABLISHED | 3 |", "| **Entries** | **22** |"]

L = (REGDIR / AFR_F).read_text(encoding="utf-8").split("\n")
assert L[-1] == "" and L[-2] == "| **Entries** | **45** |"
k = next(n for n, l in enumerate(L) if l.startswith("**Revision history:**"))
assert "Eighty-sixth version" in L[k] and "Eighty-seventh version" not in L[k]
L[k] += (f" Eighty-seventh version, {ISO}: the A20 section added with 22 entries, at A20's issue discussion (Document 04, section 4, step 8; "
         f"D-72, M4): the 19 ISSUE findings and the 3 UNKNOWN / NOT ESTABLISHED items of the A20 AUDIT (DRAFT, committed at {C8}), "
         f"with the cells of AUDIT text taken by program from its record blocks and its section 13; the 19 findings raised with Rama on {DAY} on one combined issue sheet, in 6 treatment groups: "
         f"{SPLIT}, so the 19 entries have the status \"{STAT}\", which agrees the treatment only and finally accepts or approves no finding, interpretation or proposed future-system treatment; the AUDIT's three questions and its contested KNOWN DEFECT reading answered OPEN (Open Issues "
         "Register A20-01 to A20-04); the 3 UNKNOWN / NOT ESTABLISHED items with no treatment, kept on record for Phase 2; ChatGPT's recommendation for each group quoted"
         + (", carried forward, not approved" if T1S else "") + "; after the read-back Rama confirmed; recorded under \"A20 treatment decisions\"; for "
         "ChatGPT's review of its exact diff and Rama's separate approval of its commit; no result, classification, severity word, latent "
         "label, KNOWN DEFECT disposition or count of the AUDIT changed; no entry of A01 to A13, A16 or A17 changed.")
(OUTDIR / AFR_F).write_text("\n".join(L[:-1] + [""] + A) + "\n", encoding="utf-8")

# ------------------------------------------------------------------ OIR section
AUD = "\n".join(LINES)
QTXT = {}
for q in QREC:
    m = re.search(r"(?m)^- \*\*" + q + r" \((.*?)\)\.\*\* (.*)$", AUD)
    QTXT[q] = (m[1], m[2], data.Q[q][3])
QH = {"Q-01": "whether Phase A at 08:30 was meant as the look before the trading program starts, or as a look at a machine on which it already runs",
      "Q-02": "whether the message of 09:20 was meant to hold the results of all three phases, or those of Phase C only",
      "Q-03": "whether a delivery position carried overnight was meant to make the morning check critical"}


def result_of(i):
    return f"{i} (section {SEC[i[:2]]}): \"{S11[i]['result']}\""


def treat_of(ids):
    gs = {}
    for i in ids:
        gs.setdefault((GROUP[i], TREAT[i]), []).append(i)
    return "; ".join(f"{join_ids(v)}: {t} treatment AGREED, carried forward to Phase 2 (group {g})" for (g, t), v in gs.items())


SHEET = f"Claude's combined issue sheet (final, in two parts), after ChatGPT's review of it (passed{SHEETWORD}; its recommendation for each group and its suggestion for each question added)"
ANSWQ, ANSWK = (f" Rama's answer: OPEN, {ANS['QWHERE']} (\"{wo}\"). Claude's "
        f"read-back was confirmed by Rama in the Claude chat on {DAY} (\"{ANS['CONFIRM']}\"); none of these files kept, D-17." for wo in (OPENW, ANS["RAMA_K"]))
NEXT = ("None in the discussion; {what} is carried into the RECONCILED TOPIC RECORD (step 10; D-72, M5) as unresolved (Document 05, sections 8, "
        "11.2 and 11.3) and into Phase 2{ph2}; any effect of a "
        "later answer on a record is settled after ChatGPT's review; it changes only by Rama's later decision, recorded in the Decision "
        "Register (D-13).")
PREF = ", where Rama prefers to answer the historical questions of all topics together (Audit Findings Register, A13 section)"
E, T = [], []


def entry(oid, head, fields, short, raised, status):
    T.append(f"| {oid} | {short} | {raised} | {status} |")
    E.extend([f"### {oid} — {head}", "", "| Field | Entry |", "|---|---|", f"| Issue ID | {oid} |", "| Topic | A20 |"])
    for k_ in ["Question or discrepancy", "Evidence", "Impact", "Owner", "Raised with Rama", "Next action", "Status", "Resolution"]:
        E.append(f"| {k_} | {esc(fields[k_])} |")
    E.append("")


for q, ids in QREC.items():
    oid = OID[q]
    ref, text, answers = QTXT[q]
    ics = re.findall(r"IC-\d\d", ref)
    old = data.Q[q][2]
    key = "What the old system did: "
    assert old.startswith(key)
    old = old[len(key):]
    tr = treat_of(ids)
    entry(oid, f"{q}: {QH[q]}", {
        "Question or discrepancy": f"The AUDIT's question {q} (section 12.1; its wording unchanged): \"{text}\" The choices on Claude's issue sheet: "
                                   f"{answers}. A question about what was meant in the old system; not V2 design.",
        "Evidence": f"The A20 AUDIT, as committed at {C8}; results as recorded: {'; '.join(result_of(i) for i in ids)}. "
                    + f"What the old system did, as Claude's issue sheet gave it: {old}"
                    + (f" The sources on it: {join_ids(ics)} (the AUDIT's evidence file, its conflicts between sources); none is chosen." if ics else ""),
        "Impact": "No result, classification, severity word, latent label, owner, status or MATCH / ISSUE / UNKNOWN / NOT ESTABLISHED count changes "
                  "on the answer, and no legacy intent or choice for the new system is inferred. "
                  + f"The treatment of the records is decided separately: {tr} (Audit Findings Register, A20 section). "
                  + f"Rama's answer is a statement of Rama's, not evidence of what ran (Document 06, section "
                  f"4.2). Record IDs covered by this answer: {join_ids(ids)}.",
        "Owner": "Rama answers; Claude records. Topic: A20.",
        "Raised with Rama": f"{DAY}, on {SHEET}; the sheet gave the AUDIT's question unchanged, with the records it covers and the choices, made no "
                            "recommendation on the answer, preselected none and left the answer field blank." + ANSWQ,
        "Next action": NEXT.format(what="the OPEN question", ph2=PREF),
        "Status": f"OPEN QUESTION, OPEN FOR RAMA (Rama answered OPEN, {DAY}). " + f"{tr}. " + "Not a V2 design decision.",
        "Resolution": f"(1) FACT / HISTORICAL as in Evidence and the AUDIT records, unchanged. (2) Rama's answer: OPEN; no choice, wish or legacy "
                      f"intent is inferred. (3) Treatment: {tr}. Phase 2 consideration for this question (ChatGPT's suggestion in its review of Claude's issue "
                      "sheet, 24-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Rama accepts it as an input for consideration in Phase 2 only; it is no answer to the question about the old system and no design "
                      f"decision): \"{CQ[q]}\"",
    }, f"AUDIT question {q} (section 12.1); records: {', '.join(ids)}", f"{DAY}, A20's combined issue sheet; read-back confirmed",
        f"OPEN QUESTION, OPEN FOR RAMA (Rama answered OPEN, {DAY}); treatment: "
        + "; ".join(f"{i} {TREAT[i]}" for i in ids) + ", agreed (Audit Findings Register)")

KH = {"TR-01": "the overall status in the result file, which each phase replaces with its own"}
A102 = {k: re.search(r"(?m)^- \*\*" + k + r" \([A-Z]{2}-\d\d\)\.\*\* (.*)$", AUD)[1] for k, *_ in data.KD}
OWN = {"TR-01": " What the briefing does with the file is A16 CW-05, which keeps its result, owner and treatment; the answer concerns A20's record only."}
KIC = {"TR-01": "IC-01"}                              # the conflict of the sources behind the contested reading (AUDIT, section 12.3)
TURN = {"TR-01"}                                    # the AUDIT's section 12.2 names the reading with the label first
for kd, i, line, r1, r2 in data.KD:
    oid, g = KDS[i][1], GROUP[i]
    t1 = treat_of([i]).split(": ")[1]
    entry(oid, f"{kd}: the contested KNOWN DEFECT reading of record {i} ({KH[i]})", {
        "Question or discrepancy": f"The contested KNOWN DEFECT reading {kd} of record {i}, as the AUDIT states it (section 12.2): \"{A102[kd]}\" The rule is "
                                   f"the A01 AUDIT's, section 1.6, applied by the A20 AUDIT, section 1.6; the AUDIT takes no side. As Claude's issue sheet gave "
                                   f"it: {line} Reading 1 (no label): {r1} Reading 2 (label): {r2} " + ("(The AUDIT names the reading with the label first.) " if i in TURN else "") + "Which reading holds for the record; a question about the "
                                   "legacy system's record, not V2 design.",
        "Evidence": f"AUDIT record {i} (section {SEC[i[:2]]}; group {g}), as committed at {C8}: \"{S11[i]['finding']}\" Result and classification as "
                    f"recorded: \"{fld(i, 'Result and classification')}\" Severity as recorded: \"{fld(i, 'Severity or impact')}\" The sources on it: {KIC[i]} (the AUDIT, section 12.3, and its evidence file, its conflicts between sources); none is chosen.",
        "Impact": "No result, classification, severity word, latent label, owner, status or MATCH / ISSUE / UNKNOWN / NOT ESTABLISHED count changes on "
                  f"the answer. {i} is a finding on either reading; its KNOWN DEFECT position stays as the AUDIT records it (contested, none given), and "
                  f"its treatment is decided separately: {t1} (Audit Findings Register, A20 section).{OWN.get(i, '')} Rama's answer is a "
                  f"statement of Rama's, not evidence of what ran (Document 06, section 4.2). Record IDs covered by this answer: {i}.",
        "Owner": "Rama answers; Claude records. Topic: A20.",
        "Raised with Rama": f"{DAY}, on {SHEET}; the sheet gave both readings, made no recommendation between them, preselected none and left the answer "
                            "field blank. (ChatGPT's review of the sheet had advised to leave the reading OPEN for Rama; the sheet did not repeat it.)" + ANSWK,
        "Next action": NEXT.format(what="the OPEN reading", ph2=""),
        "Status": f"Reading: OPEN QUESTION (Rama answered OPEN, {DAY}; neither reading chosen; KNOWN DEFECT contested, none given, as the AUDIT "
                  f"records). Treatment of {i}: {t1}. Not a V2 design decision.",
        "Resolution": "(1) FACT / HISTORICAL / INTERPRETATION as in Evidence and the AUDIT record, unchanged. (2) Rama's answer on the reading: OPEN; no "
                      f"reading, intent or historical event is inferred. (3) Treatment: {g}, {TREAT[i]}, "
                      + ("a Phase 2 input, recorded with ChatGPT's recommendation for the group, carried forward, not approved" if TREAT[i] == "T1" else "agreed, not carried forward")
                      + " (Audit Findings Register, \"A20 treatment decisions\"); it answers no reading.",
    }, f"AUDIT contested KNOWN DEFECT reading {kd} (section 12.2); records: {i}", f"{DAY}, A20's combined issue sheet; read-back confirmed",
        f"Reading: OPEN QUESTION (Rama answered OPEN, {DAY}); treatment of {i}: {TREAT[i]}, agreed (Audit Findings Register)")

O = ["## A20 — Pre-flight orchestration and readiness checks", "",
     SRC + " Section and record references below without a file name are to that AUDIT. 4 entries: A20-01 to A20-03 (the AUDIT's three questions, Q-01 "
           f"to Q-03) and A20-04 (its contested KNOWN DEFECT reading, KD-1), raised with Rama on {DAY} on one combined issue "
           "sheet.", "",
     f"**Discussion:** in one round (D-72, M4), {DAY}: Claude's combined issue sheet put to Rama the AUDIT's 19 ISSUE findings in 6 treatment groups, its "
     "three questions, its contested KNOWN DEFECT reading and its three UNKNOWN / NOT ESTABLISHED items; ChatGPT reviewed it before Rama got "
     "it, and no answer was preselected. Rama left the three questions and the reading OPEN, so each has one entry here. "
     f"The treatments: {SPLIT}, so no group is T3 and none has an entry here (Audit Findings Register, \"A20 treatment decisions\"). The answers "
     "were read back to Rama, and confirmed before they were recorded. The three UNKNOWN / NOT ESTABLISHED items stay as the AUDIT records "
     "them. The five conflicts of the sources without a question ("
     + join_ids(sorted(v[0] for v in ICS.values())) + "; the AUDIT, section 12.3) have no entry here: they stand with their records and are carried into the RECONCILED TOPIC RECORD, as Rama's answers ask and ChatGPT's "
     "review of the sheet agreed. The ten entries of earlier topics whose Owner field names A20 (the AUDIT, section 4.3, with the A20 record beside each) were not "
     "asked again and keep their IDs, owners and statuses.", "",
     "| Issue ID | AUDIT IDs | Raised with Rama | Status |", "|---|---|---|---|"] + T + [""] + E
while O[-1] == "":
    O.pop()
s43 = AUD[AUD.index("### 4.3 "):AUD.index("### 4.4 ")]
assert len(re.findall(r"(?m)^\| A\d\d-\d\d \|", s43)) == 10
L = (REGDIR / OIR_F).read_text(encoding="utf-8").split("\n")
assert L[-1] == "" and L[-2].startswith("| Resolution | ")
k = next(n for n, l in enumerate(L) if l.startswith("**Revision history:**"))
assert "Ninety-fifth version" in L[k] and "Ninety-sixth version" not in L[k]
L[k] += (f" Ninety-sixth version, {ISO}: the A20 section added with 4 entries at A20's issue discussion (Document 04, section 4, step 8; D-72, M4), put to Rama "
         f"on one combined issue sheet on {DAY}: A20-01 to A20-03, one for each of the AUDIT's three questions (section 12.1), and A20-04 for "
         "its contested KNOWN DEFECT reading (section 12.2), each answered OPEN by Rama; the 19 findings have the T1 treatment agreed (Audit "
         "Findings Register, A20 section), so no entry for a treatment group; after the read-back Rama confirmed; for ChatGPT's review of its "
         "exact diff and Rama's separate approval of its commit; every other entry unchanged.")
(OUTDIR / OIR_F).write_text("\n".join(L[:-1] + [""] + O) + "\n", encoding="utf-8")
print("AFR rows", len(rows), "shortened cells", nshort, "of", 6 * len(rows), "| OIR entries", len(T), "| T1", len(T1S), "T2", len(T2S), "| section sizes", sum(map(len, A)), sum(map(len, O)))
