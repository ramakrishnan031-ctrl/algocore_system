"""build_registers.py REGDIR OUTDIR KE14 CONFIRM_WORDS CONFIRM_TIME

Builds the A13 step-8 register change (D-65, M4) from the committed registers in REGDIR (read only) and the A13 AUDIT as
committed at 8ff645b0; writes the two changed registers to OUTDIR:
  - AUDIT_FINDINGS_REGISTER_2026-11-06.md: eighty-first version; new A13 section (51 entries, by program)
  - OPEN_ISSUES_REGISTER_2026-11-05.md: ninetieth version; new A13 section (A13-01 to A13-06)
KE14: T1 or T2, Rama's treatment of KE-14. CONFIRM_WORDS / CONFIRM_TIME: Rama's confirmation of the read-back.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, "/home/user/a13_work/registers/tools")
sys.path.insert(0, "/home/user/a13_work/sheet")
from a13lib import records, section11, LINES  # noqa: E402
import data  # noqa: E402  (the final sheet's groups, questions and readings)
import recs  # noqa: E402  (ChatGPT's 11 recommendations, from its review file)

REGDIR, OUTDIR, KE14, WORDS, TIME = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
assert KE14 in ("T1", "T2")
OUTDIR.mkdir(parents=True, exist_ok=True)
AFR_F, OIR_F = "AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md"
DAY, ISO, C8 = "23-Dec-2026", "2026-12-23", "`8ff645b0`"
FOLDER = ("`doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
          "A13_KILL_SWITCH_CIRCUIT_BREAKERS_FAILURE_AND_RECOVERY/`")
EL = " (…)"
R, extra = records()
assert not extra
S11 = section11()
assert list(R) == list(S11) and len(R) == 51
SEC = {"KE": "5.2", "BK": "6.2", "RV": "7.2"}
UNK = [i for i in R if S11[i]["result"].startswith("UNKNOWN")]
ISS = [i for i in R if S11[i]["result"].startswith("ISSUE")]
assert UNK == ["KE-19", "BK-10", "RV-16"] and len(ISS) == 48
GT = {g: t for g, t, _, _ in data.G}
GI = {g: [r[0] for r in rows] for g, _, _, rows in data.G}
GROUP = {i: g for g, v in GI.items() for i in v}
assert sorted(GROUP) == sorted(ISS) and len(GI) == 11
TREAT = {i: ("T2" if i == "KE-14" and KE14 == "T2" else "T1") for i in ISS}
N1, N2 = sum(t == "T1" for t in TREAT.values()), sum(t == "T2" for t in TREAT.values())
KDS = {k[1]: (k[0], f"A13-{n + 3:02d}") for n, k in enumerate(data.KD, 1)}
assert list(KDS) == ["KE-04", "KE-09", "RV-10"]
QREC = {"Q-01": ["RV-07"], "Q-02": ["RV-01", "RV-15"], "Q-03": ["BK-04", "RV-14"]}
QOF = {r: (q, f"A13-{int(q[2:]):02d}") for q, rs in QREC.items() for r in rs}
CG = recs.CG
assert len(CG) == 11
ANS = Path("/mnt/project-files/a13/issue_sheet/answers/A13_REPLY_TO_CLAUDE_RAMA_ANSWERS_2026-12-23.txt").read_text(encoding="utf-8-sig").replace("\r\n", "\n")
SUG = {q: re.sub(r"\s+", " ", t).strip() for q, t in re.findall(r"(?ms)^(Q-0\d) - [^\n]+\n(.+?)(?=\n\n|\n*\Z)", ANS[ANS.index("\n4. FUTURE-SYSTEM"):ANS.index("\n5. IMPORTANT SCOPE")])}
assert list(SUG) == ["Q-01", "Q-02", "Q-03"]
WHY = ("I am leaving every historical question and every contested KNOWN DEFECT reading OPEN deliberately. I prefer to answer the historical questions across A01 to A20 together during Phase 2, when the full system context is available.")
assert WHY in ANS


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
SPLIT = (f"T1 for all 11 groups ({N1} findings)" if N2 == 0 else
         f"T1 for all 11 groups except the finding KE-14 of G11 ({N1} findings), and T2 for KE-14")
# ------------------------------------------------------------------ AFR rows
LIMIT = {"Intended behaviour and source": 500, "Actual behaviour and effective value": 500}
rows = []
for i in R:
    f, s = R[i]["f"], S11[i]
    assert R[i]["title"] == s["finding"] + f" ({s['result']})", i
    c = {}
    for k in ["Intended behaviour and source", "Actual code path", "Actual behaviour and effective value", "Evidence",
              "Result and classification", "Severity or impact"]:
        n, x = f[k]
        c[k] = esc(shorten(x, LIMIT.get(k, 10 ** 6))) + f" (AUDIT line {n})"
    if i in GROUP:
        g = GROUP[i]
        raised = f"{DAY}, A13's combined issue sheet (D-65, M4), group {g}; {CONF}"
        if i in QOF:
            raised += f"; question {QOF[i][0]}, answered OPEN: Open Issues Register {QOF[i][1]}"
        if i in KDS:
            raised += f"; contested KNOWN DEFECT reading {KDS[i][0]}, answered OPEN: Open Issues Register {KDS[i][1]}"
        treat = (f"A13 group {g}, T1: carried forward as a Phase 2 input (\"A13 treatment decisions\", above)" if TREAT[i] == "T1" else
                 f"A13 group {g}, T2: agreed, not carried forward (\"A13 treatment decisions\", above)")
        status = "AGREED"
    else:
        raised = (f"{DAY}, A13's combined issue sheet (D-65, M4), section 5, for information; no recollection was asked for and none "
                  f"given; {CONF}")
        treat = "Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED)"
        status = "UNKNOWN / NOT ESTABLISHED (no treatment)"
    row = [i, s["comp"], esc(f["Area and flow"][1]), esc(s["finding"]), esc(f["Issue category"][1]),
           f"{SEC[i[:2]]}, {i}", c["Intended behaviour and source"], c["Actual code path"],
           c["Actual behaviour and effective value"], c["Evidence"], c["Result and classification"],
           c["Severity or impact"], raised, treat, status]
    assert len(row) == 15 and all(row), i
    rows.append("| " + " | ".join(row) + " |")
nshort = sum(1 for r in rows if EL in r)
npart = {p: (sum(i.startswith(p) for i in ISS), sum(i.startswith(p) for i in UNK)) for p in SEC}
assert npart == {"KE": (22, 1), "BK": (11, 1), "RV": (15, 1)}

# ------------------------------------------------------------------ AFR section
SRC = (f"**Source:** `A13_AUDIT_2026-12-22.md` (DRAFT, Revision 1; passed by ChatGPT's step-7 review of {DAY}, Document 04, section 4, "
       f"step 7, and committed at {C8}; not approved by Rama), with its evidence file "
       "`evidence/A13_AUDIT_INTENT_SOURCES_2026-12-22.md`, and the STUDY (`A13_STUDY_2026-12-22.md`, DRAFT; committed at "
       f"`42ea5a15`), all in {FOLDER}.")
H = next(l for l in (REGDIR / AFR_F).read_text(encoding="utf-8").split("\n") if l.startswith("| Finding ID | Component | Area"))
assert H.count("|") == 16
A = ["## A13 — Kill switch, circuit breakers, failure and recovery", "",
     SRC + f" \"AUDIT line N\" in a cell is the line of that AUDIT, as committed at {C8}.", "",
     f"**Entries:** 51, proposed: 48 ISSUE-category items and 3 UNKNOWN / NOT ESTABLISHED items ({join_ids(UNK)}), as classified in the "
     "AUDIT, sections 5.2, 6.2, 7.2 and 11 (parts KE, BK and RV: ISSUE "
     + join_ids([str(npart[p][0]) for p in SEC]) + "; UNKNOWN / NOT ESTABLISHED " + join_ids([str(npart[p][1]) for p in SEC])
     + f"); KNOWN DEFECT given: none; contested readings: 3 ({join_ids(list(KDS))}), none given, each kept OPEN by Rama (Open Issues "
     "Register A13-04 to A13-06). Where an A13 record is A13's side of an earlier topic's item (the AUDIT, sections 4 and 10.3), it is "
     "entered as an A13 entry, and the earlier item's classification, status and treatment stay its own topic's, unchanged. Not "
     "entered: the 52 MATCH items, which stay in the AUDIT.", "",
     "**How this section is built:** as the A12 section, by program from the AUDIT's record blocks and its section 11, the register "
     "proposal that ChatGPT's step-7 review accepted: the component is the one section 11 names; the finding is the record's title "
     "without its result, as section 11 gives it; the issue category is the record's own (its \"Issue category\" field, with the "
     "categories it examined); every field cell gives the AUDIT's own words, with its AUDIT line, in full, except that the "
     "intended-behaviour and the actual-behaviour cells give the opening of a long field, shortened at a clause boundary where marked "
     "\"(…)\"; a vertical bar in the AUDIT's text is escaped with a backslash; the classification gives the record's result and labels. "
     f"It is added at A13's issue discussion (Rama's answers of {DAY}, on one combined issue sheet; D-65, M4), for ChatGPT's review. The "
     "AUDIT record governs.", "",
     "### A13 treatment decisions", "",
     "Treatment options, as for A09 to A12: T1, agree with the finding and carry it forward as a Phase 2 input; T2, agree with the "
     "finding but do not carry it forward; T3, leave the treatment OPEN. T1 records an input to the Phase 2 proposal only (Document 04, "
     "section 5.5): it is not a V2 design decision, it changes no legacy finding, and no legacy behaviour becomes a new-system "
     "requirement automatically. T3 is not an agreed treatment: the treatment stays OPEN and is kept traceable in the Open Issues "
     "Register (Document 05, sections 8, 11.2 and 11.3). A treatment applies only to a record's ISSUE component or components: it "
     "changes no MATCH or UNKNOWN component, no result, classification, severity word, latent label or count, no KNOWN DEFECT "
     "disposition, and no earlier topic's record.", "",
     f"A13's issue discussion (Document 04, section 4, step 8; D-65, M4), {DAY}: Claude put the AUDIT's 48 ISSUE findings to Rama on one "
     "combined issue sheet (Revision 2, final; ChatGPT had reviewed it and passed it after a correction of the wording of BK-06's line, "
     "and gave its recommendation for each group, added word for word), one line per finding, in 11 treatment groups (G1 to G11), with "
     "the AUDIT's three questions (section 10.1), its three contested KNOWN DEFECT readings (section 10.2) and its three UNKNOWN / NOT "
     "ESTABLISHED items. The sheet gave Claude's and ChatGPT's recommendations for each group separately, each for the new system only, "
     "made none on the questions or the contested readings, preselected no answer and left every answer field blank. Rama answered in "
     "the Claude chat the same day with an answer file that ChatGPT had prepared on Rama's instruction (\"For all questions: Open & For "
     "future system: ChatGPT suggestion is accepted\"): T1 for each of G1 to G11, and OPEN for the three questions and the three "
     "readings. Claude's read-back named one difference: the file gives T1 for the whole of G11, while ChatGPT's suggestion in the same "
     "chat had been T2 for KE-14 alone; ChatGPT's review found the read-back correct otherwise and left this choice to Rama; "
     + ("Rama confirmed the read-back as written, with KE-14 as T1" if KE14 == "T1" else "Rama confirmed the read-back with KE-14 as T2")
     + f" (\"{WORDS}\"); none of these files kept, D-17. So {SPLIT}"
     + ("; none is T2 or T3 and none is split out from its group" if N2 == 0 else " (agreed, not carried forward); none is T3")
     + "; all 48 are AGREED. The three questions and the three contested readings stay OPEN (Open Issues Register A13-01 to A13-06), and "
     "no choice, wish or legacy intent of Rama's is inferred from them. Rama gave the reason in the answer file: \"" + WHY + "\" The three "
     "UNKNOWN / NOT ESTABLISHED items receive no treatment. With each group ChatGPT's recommendation is quoted below as the group's Phase 2 "
     "consideration, carried forward, not approved: Rama accepts it as an input to Phase 2; it is not a requirement, a design decision "
     "or an approval for V2; it establishes no legacy intent, gives or changes no KNOWN DEFECT and answers no question. Claude's "
     "recommendations are recorded only as shown. Earlier topics' entries that a finding touches are those that the AUDIT's section 10.3 "
     "names; they were not asked again, stay unchanged and are not reopened.", ""]
QTX = {"Q-01": "RV-07", "Q-02": {"G1": "RV-01; its other record, RV-15, is in G9", "G9": "RV-15; its other record, RV-01, is in G1"}, "Q-03": "BK-04 and RV-14"}
QG = {"G1": "Q-02", "G9": "Q-02", "G7": "Q-03", "G8": "Q-01"}
for g in GI:
    ids = GI[g]
    b = f"- **Group {g} — {GT[g]} ({len(ids)} findings: {', '.join(ids)}).** Rama's choice: T1, carry forward as a Phase 2 input"
    b += "." if not (g == "G11" and N2) else ", except KE-14: T2, agreed, not carried forward; the Phase 2 consideration below is carried forward for BK-05 and KE-23 only, and KE-14 has none."
    if g in QG:
        q = QG[g]
        t = QTX[q] if isinstance(QTX[q], str) else QTX[q][g]
        b += f" Question: {q} ({t}), answered OPEN (Open Issues Register A13-{int(q[2:]):02d})."
    else:
        b += " Question: none."
    for i in [i for i in ids if i in KDS]:
        b += f" Contested KNOWN DEFECT reading: {KDS[i][0]} ({i}; {KDS[i][1]}), answered OPEN."
    b += (" Phase 2 consideration (ChatGPT's recommendation for the group on Claude's issue sheet, from ChatGPT's review of "
          f"{DAY}, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision): "
          f"\"{CG[g]}\"")
    A.append(b)
A += ["", "### A13 findings", "", H, "|" + "---|" * 15] + rows
A += ["", "### A13 counts", "", "| Result | Entries |", "|---|---|",
      f"| ISSUE | 48 (KNOWN DEFECT: none given; 3 contested readings, none given, OPEN: {join_ids(list(KDS))}; treatment AGREED for 48: "
      + ("T1 for 48 (groups G1 to G11)" if N2 == 0 else "T1 for 47 (groups G1 to G11 without KE-14) and T2 for 1 (KE-14)") + ") |",
      "| UNKNOWN / NOT ESTABLISHED | 3 |", "| **Entries** | **51** |"]

L = (REGDIR / AFR_F).read_text(encoding="utf-8").split("\n")
assert L[-1] == "" and L[-2] == "| **Entries** | **97** |"
k = next(n for n, l in enumerate(L) if l.startswith("**Revision history:**"))
assert "Eightieth version" in L[k] and "Eighty-first version" not in L[k]
L[k] += (f" Eighty-first version, {ISO}: the A13 section added with 51 entries, at A13's issue discussion (Document 04, section 4, step 8; "
         f"D-65, M4): the 48 ISSUE findings and the 3 UNKNOWN / NOT ESTABLISHED items of the A13 AUDIT (DRAFT, Revision 1, committed at {C8}), "
         f"by program from its record blocks; the 48 findings raised with Rama on {DAY} on one combined issue sheet, in 11 treatment groups: "
         + ("T1 (a Phase 2 input) for all 48, no finding split out" if N2 == 0 else "T1 (a Phase 2 input) for 47 and T2 (agreed, not carried forward) for KE-14")
         + ", so the 48 entries are AGREED; the AUDIT's three questions and three contested KNOWN DEFECT readings answered OPEN (Open Issues "
         "Register A13-01 to A13-06); the 3 UNKNOWN / NOT ESTABLISHED items with no treatment; ChatGPT's recommendation for each group quoted, "
         "carried forward, not approved; after the read-back Rama confirmed the same day; recorded under \"A13 treatment decisions\"; for "
         "ChatGPT's review of its exact diff and Rama's separate approval of its commit; no result, classification, severity word, latent "
         "label, KNOWN DEFECT disposition or count of the AUDIT changed; no entry of A01 to A12 changed.")
(OUTDIR / AFR_F).write_text("\n".join(L[:-1] + [""] + A) + "\n", encoding="utf-8")

# ------------------------------------------------------------------ OIR section
AUD = "\n".join(LINES)
QTXT = {}
for q in QREC:
    m = re.search(r"(?m)^- \*\*" + q + r" \((.*?)\)\.\*\* (.*?) Answers: (.*?)\.$", AUD)
    QTXT[q] = (m[1], m[2], m[3])
QH = {"Q-01": "whether the system was meant to stay stopped, or to come up for the open positions, after an emergency kill",
      "Q-02": "whether the report on cleared kills was a condition of the decision of 20-Jun-2026",
      "Q-03": "whether an operator's kill inside the running system was still wanted at the end"}


def result_of(i):
    return f"{i} (section {SEC[i[:2]]}): \"{S11[i]['result']}\""


def treat_of(ids):
    gs = {}
    for i in ids:
        gs.setdefault((GROUP[i], TREAT[i]), []).append(i)
    return "; ".join(f"{join_ids(v)}: {t}, AGREED (group {g})" for (g, t), v in gs.items())


SHEET = ("Claude's combined issue sheet (Revision 2, final), after ChatGPT's review of it (passed after a correction of the wording of BK-06's "
         "line; its recommendation for each group added)")
ANSW = (" Rama answered in the Claude chat the same day with an answer file that ChatGPT had prepared on Rama's instruction (\"For all questions: "
        "Open & For future system: ChatGPT suggestion is accepted\"): \"{x}: OPEN\", with the reason \"" + WHY + "\" Claude's read-back was confirmed by "
        f"Rama in the Claude chat on {DAY} (\"{WORDS}\"); none of these files kept, D-17.")
NEXT = ("None in the discussion; {what} is carried into the RECONCILED TOPIC RECORD (step 10; D-65, M5) as unresolved (Document 05, sections 8, "
        "11.2 and 11.3) and into Phase 2{ph2}; any effect of a "
        "later answer on a record is settled after ChatGPT's review; it changes only by Rama's later decision, recorded in the Decision "
        "Register (D-13).")
E, T = [], []


def entry(oid, head, fields, short, raised, status):
    T.append(f"| {oid} | {short} | {raised} | {status} |")
    E.extend([f"### {oid} — {head}", "", "| Field | Entry |", "|---|---|", f"| Issue ID | {oid} |", "| Topic | A13 |"])
    for k_ in ["Question or discrepancy", "Evidence", "Impact", "Owner", "Raised with Rama", "Next action", "Status", "Resolution"]:
        E.append(f"| {k_} | {esc(fields[k_])} |")
    E.append("")


for q, ids in QREC.items():
    oid = f"A13-{int(q[2:]):02d}"
    ref, text, answers = QTXT[q]
    ics = re.findall(r"IC-\d\d", ref)
    old = data.Q[q][2]
    assert old.startswith("What the old system did: ")
    old = old[len("What the old system did: "):]
    tr = treat_of(ids)
    entry(oid, f"{q}: {QH[q]}", {
        "Question or discrepancy": f"The AUDIT's question {q} (section 10.1; its wording unchanged): \"{text}\" The choices on Claude's issue sheet: "
                                   f"{answers}. A question about what was meant in the old system; not V2 design.",
        "Evidence": f"The A13 AUDIT, as committed at {C8}; results as recorded: {'; '.join(result_of(i) for i in ids)}. What the old system did, as "
                    f"Claude's issue sheet gave it: {old}"
                    + (f" The sources on it: {join_ids(ics)} (the AUDIT's evidence file, its conflicts between sources); none is chosen." if ics else ""),
        "Impact": "No result, classification, severity word, latent label, owner, status or MATCH / ISSUE / UNKNOWN / NOT ESTABLISHED count changes "
                  "on the answer, and no legacy intent or choice for the new system is inferred. The treatment of the records is decided separately: "
                  f"{tr} (Audit Findings Register, A13 section). Rama's answer is a statement of Rama's, not evidence of what ran (Document 06, section "
                  f"4.2). Record IDs covered by this answer: {join_ids(ids)}.",
        "Owner": "Rama answers; Claude records. Topic: A13.",
        "Raised with Rama": f"{DAY}, on {SHEET}; the sheet gave the AUDIT's question unchanged, with the records it covers and the choices, made no "
                            "recommendation on the answer, preselected none and left the answer field blank." + ANSW.replace("{x}", q),
        "Next action": NEXT.format(what="the OPEN question", ph2=", where Rama prefers to answer it together with the historical questions of the other topics"),
        "Status": f"OPEN QUESTION, OPEN FOR RAMA (Rama answered OPEN, {DAY}). {tr}. Not a V2 design decision.",
        "Resolution": f"(1) FACT / HISTORICAL as in Evidence and the AUDIT records, unchanged. (2) Rama's answer: OPEN; no choice, wish or legacy "
                      f"intent is inferred. (3) Treatment: {tr}. Phase 2 consideration for this question (ChatGPT's suggestion in the answer file that "
                      "Rama sent, word for word; CARRIED FORWARD - NOT APPROVED; it is no answer to the question about the old system and no design "
                      f"decision): \"{SUG[q]}\"",
    }, f"AUDIT question {q} (section 10.1); records: {', '.join(ids)}", f"{DAY}, A13's combined issue sheet; read-back confirmed",
        f"OPEN QUESTION, OPEN FOR RAMA (Rama answered OPEN, {DAY}); treatment of {join_ids(ids)}: T1, agreed (Audit Findings Register)")

KH = {"KE-04": "the counter of \"consecutive\" API failures that no success sets back",
      "KE-09": "a flatten that does not see a position that appears while it works",
      "RV-10": "the liveness check that stays silent under any stored kill"}
A102 = {k: re.search(r"(?m)^- \*\*" + k + r" \([A-Z]{2}-\d\d\)\.\*\* (.*)$", AUD)[1] for k, _, _, _, _ in data.KD}
for kd, i, line, r1, r2 in data.KD:
    oid, g = KDS[i][1], GROUP[i]
    entry(oid, f"{kd}: the contested KNOWN DEFECT reading of record {i} ({KH[i]})", {
        "Question or discrepancy": f"The contested KNOWN DEFECT reading {kd} of record {i}, as the AUDIT states it (section 10.2): \"{A102[kd]}\" The rule is "
                                   f"the A01 AUDIT's, section 1.6, applied by the A13 AUDIT, section 1.6; the AUDIT takes no side. As Claude's issue sheet gave "
                                   f"it: {line} Reading 1 (no label): {r1} Reading 2 (label): {r2} Which reading holds for the record; a question about the "
                                   "legacy system's record, not V2 design.",
        "Evidence": f"AUDIT record {i} (section {SEC[i[:2]]}; group {g}), as committed at {C8}: \"{S11[i]['finding']}\" Result and classification as "
                    f"recorded: \"{fld(i, 'Result and classification')}\" Severity as recorded: \"{fld(i, 'Severity or impact')}\"",
        "Impact": "No result, classification, severity word, latent label, owner, status or MATCH / ISSUE / UNKNOWN / NOT ESTABLISHED count changes on "
                  f"the answer. {i} is a finding on either reading; its KNOWN DEFECT position stays as the AUDIT records it (contested, none given), and "
                  f"its treatment is decided separately: {treat_of([i]).split(': ')[1]} (Audit Findings Register, A13 section). Rama's answer is a "
                  f"statement of Rama's, not evidence of what ran (Document 06, section 4.2). Record IDs covered by this answer: {i}.",
        "Owner": "Rama answers; Claude records. Topic: A13.",
        "Raised with Rama": f"{DAY}, on {SHEET}; the sheet gave both readings, made no recommendation between them, preselected none and left the answer "
                            "field blank." + ANSW.replace("{x}", kd),
        "Next action": NEXT.format(what="the OPEN reading", ph2=""),
        "Status": f"Reading: OPEN QUESTION (Rama answered OPEN, {DAY}; neither reading chosen; KNOWN DEFECT contested, none given, as the AUDIT "
                  f"records). Treatment of {i}: {treat_of([i]).split(': ')[1]}. Not a V2 design decision.",
        "Resolution": "(1) FACT / HISTORICAL / INTERPRETATION as in Evidence and the AUDIT record, unchanged. (2) Rama's answer on the reading: OPEN; no "
                      f"reading, intent or historical event is inferred. (3) Treatment: {g}, {TREAT[i]}, a Phase 2 input, recorded with ChatGPT's "
                      "recommendation for the group, carried forward, not approved (Audit Findings Register, \"A13 treatment decisions\"); it answers no "
                      "reading.",
    }, f"AUDIT contested KNOWN DEFECT reading {kd} (section 10.2); records: {i}", f"{DAY}, A13's combined issue sheet; read-back confirmed",
        f"Reading: OPEN QUESTION (Rama answered OPEN, {DAY}); treatment of {i}: T1, agreed (Audit Findings Register)")

O = ["## A13 — Kill switch, circuit breakers, failure and recovery", "",
     SRC + " Section and record references below without a file name are to that AUDIT. 6 entries: A13-01 to A13-03 (the AUDIT's three questions, Q-01 "
           f"to Q-03) and A13-04 to A13-06 (its three contested KNOWN DEFECT readings, KD-1 to KD-3), raised with Rama on {DAY} on one combined issue "
           "sheet.", "",
     f"**Discussion:** in one round (D-65, M4), {DAY}: Claude's combined issue sheet put to Rama the AUDIT's 48 ISSUE findings in 11 treatment groups, its "
     "three questions, its three contested KNOWN DEFECT readings and its three UNKNOWN / NOT ESTABLISHED items; ChatGPT reviewed it before Rama answered "
     "it, and no answer was preselected. Rama left the three questions and the three readings OPEN, so each has one entry here, and gave the reason: \""
     + WHY + f"\" The treatments: {SPLIT}, so no group is T3 and none has an entry here (Audit Findings Register, \"A13 treatment decisions\"). The answers "
     "were read back to Rama and confirmed the same day before they were recorded. The three UNKNOWN / NOT ESTABLISHED items stay as the AUDIT records "
     "them. The entries of earlier topics that touch A13's subject (the AUDIT, section 10.3, names 41 of them with the A13 record beside each; A11-04, "
     "A12-05 and A12-07 among them) were not asked again and keep their IDs, owners and statuses.", "",
     "| Issue ID | AUDIT IDs | Raised with Rama | Status |", "|---|---|---|---|"] + T + [""] + E
while O[-1] == "":
    O.pop()
s103 = AUD[AUD.index("### 10.3 "):AUD.index("\n## 11. ")]
assert len(set(re.findall(r"\bA\d\d-\d\d\b", s103))) == 41
L = (REGDIR / OIR_F).read_text(encoding="utf-8").split("\n")
assert L[-1] == "" and L[-2].startswith("| Resolution | ")
k = next(n for n, l in enumerate(L) if l.startswith("**Revision history:**"))
assert "Eighty-ninth version" in L[k] and "Ninetieth version" not in L[k]
L[k] += (f" Ninetieth version, {ISO}: the A13 section added with 6 entries at A13's issue discussion (Document 04, section 4, step 8; D-65, M4), put to Rama "
         f"on one combined issue sheet on {DAY}: A13-01 to A13-03, one for each of the AUDIT's three questions (section 10.1), and A13-04 to A13-06, one for "
         "each of its three contested KNOWN DEFECT readings (section 10.2), each answered OPEN by Rama; the 48 findings have an agreed treatment (Audit "
         "Findings Register, A13 section), so no entry for a treatment group; after the read-back Rama confirmed the same day; for ChatGPT's review of its "
         "exact diff and Rama's separate approval of its commit; every other entry unchanged.")
(OUTDIR / OIR_F).write_text("\n".join(L[:-1] + [""] + O) + "\n", encoding="utf-8")
print("AFR rows", len(rows), "with a shortened cell", nshort, "| OIR entries", len(T), "| T1", N1, "T2", N2, "| section sizes", sum(map(len, A)), sum(map(len, O)))
