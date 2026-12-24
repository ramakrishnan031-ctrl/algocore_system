"""build_registers.py REGDIR OUTDIR ANSWERS_FILE

Builds the A17 step-8 register change (D-70, M4) from the committed registers in REGDIR (read only) and the A17 AUDIT as
committed at 7b4de24b; writes the two changed registers to OUTDIR:
  - AUDIT_FINDINGS_REGISTER_2026-11-06.md: eighty-fifth version; new A17 section (45 entries, by program)
  - OPEN_ISSUES_REGISTER_2026-11-05.md: ninety-fourth version; new A17 section (A17-01 to A17-10)
Made from A16's script; the answers come from ANSWERS_FILE.
"""
import re
import runpy
import sys
from pathlib import Path
sys.path[:0] = ["/home/user/a17/registers/tools", "/home/user/a17/sheet/tools"]
from a17lib import records, section12, LINES  # noqa: E402
import data  # noqa: E402  (the final sheet's groups, questions and readings)
from split import split  # noqa: E402
import recs  # noqa: E402  (ChatGPT's 11 recommendations and 5 suggestions, from its review file)

REGDIR, OUTDIR = Path(sys.argv[1]), Path(sys.argv[2])
ANS = runpy.run_path(sys.argv[3])
OUTDIR.mkdir(parents=True, exist_ok=True)
AFR_F, OIR_F = "AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md"
DAY, ISO, C8 = ANS["DAY"], ANS["ISO"], "`7b4de24b`"
FOLDER = ("`doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
          "A17_DEPLOYMENT_ENVIRONMENT_SECURITY_CONTROLS_AND_DEPENDENCIES/`")
NUM = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 11: "eleven"}
EL = " (…)"
R, extra = records()
assert not extra
S11 = section12()
assert list(R) == list(S11) and len(R) == 45
SEC = {"UN": "5.2", "DH": "6.2", "SE": "7.2", "DD": "8.2"}
UNK = [i for i in R if S11[i]["result"].startswith("UNKNOWN")]
ISS = [i for i in R if S11[i]["result"].startswith("ISSUE")]
assert UNK == ["UN-10", "DH-12", "SE-13", "DD-10"] and len(ISS) == 41
GT = {g: t for g, t, _, _ in data.G}
GI = {g: [r[0] for r in rows] for g, _, _, rows in data.G}
GROUP = {i: g for g, v in GI.items() for i in v}
assert sorted(GROUP) == sorted(ISS) and len(GI) == 11
assert set(ANS["TREAT"]) == set(GI) and set(ANS["EXC"]) <= set(ISS)
TREAT = {i: ANS["EXC"].get(i, ANS["TREAT"][GROUP[i]]) for i in ISS}
assert set(TREAT.values()) <= {"T1", "T2"}, "T3 needs an Open Issues Register entry for the group"
WORD = {"T1": "carry forward as a Phase 2 input", "T2": "agreed, not carried forward"}
T1S, T2S = [i for i in ISS if TREAT[i] == "T1"], [i for i in ISS if TREAT[i] == "T2"]
KDS = {k[1]: (k[0], f"A17-{n + 5:02d}") for n, k in enumerate(data.KD, 1)}
assert len(KDS) == 5 and set(KDS) == {i for i in R if "KNOWN DEFECT contested" in S11[i]["result"]}
CON = [i for i in R if i in KDS]                    # the contested records, in the AUDIT's order
QREC = {q: re.findall(r"\b(?:UN|DH|SE|DD)-\d\d\b", v[0]) for q, v in data.Q.items()}
assert QREC == {"Q-01": ["UN-07"], "Q-02": ["DH-01", "DH-02"], "Q-03": ["UN-04", "DH-08"], "Q-04": ["DD-01"], "Q-05": ["DD-05"]}
OID = {q: f"A17-{int(q[2:]):02d}" for q in QREC}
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
STAT = "T1 AGREED — CARRIED FORWARD TO PHASE 2"         # ChatGPT, REQUIRED-01 on the read-back
MEAN = "All 41 findings have the T1 treatment AGREED: they are carried forward as Phase 2 inputs for examination and resolution. This does not mean that the underlying findings, interpretations or proposed future-system treatments are finally accepted or approved."
SHEETWORD = ANS["SHEETWORD"]                        # how ChatGPT passed the sheet, e.g. " without a correction"
# ------------------------------------------------------------------ AFR rows
FULL = {"DH-01", "DH-05", "SE-06"}                    # their "actual behaviour" cell in full: the title is shorter than the text (ChatGPT, R1 to R3)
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
        raised = f"{DAY}, A17's combined issue sheet (D-70, M4), group {g}; {CONF}"
        if i in QOF:
            raised += f"; question {QOF[i][0]}, answered OPEN: Open Issues Register {QOF[i][1]}"
        if i in KDS:
            raised += f"; contested KNOWN DEFECT reading {KDS[i][0]}, answered OPEN: Open Issues Register {KDS[i][1]}"
        treat = (f"A17 group {g}, T1: carried forward as a Phase 2 input (\"A17 treatment decisions\", above)" if TREAT[i] == "T1" else
                 f"A17 group {g}, T2: agreed, not carried forward (\"A17 treatment decisions\", above)")
        if i == "UN-06":
            treat += "; the removal of the logs stays counted in A03 E-05, whose result, owner and treatment are unchanged"
        assert TREAT[i] == "T1"; status = STAT
    else:
        raised = (f"{DAY}, A17's combined issue sheet (D-70, M4), section 4 of its part 1, for information; no recollection was asked for and none "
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
assert npart == {"UN": (8, 1), "DH": (11, 1), "SE": (13, 1), "DD": (9, 1)}

# ------------------------------------------------------------------ AFR section
SRC = (f"**Source:** `A17_AUDIT_2026-12-24.md` (DRAFT; passed by ChatGPT's step-7 review of 24-Dec-2026, Document 04, section 4, "
       f"step 7, and committed at {C8}; not approved by Rama), with its evidence file "
       "`evidence/A17_AUDIT_INTENT_SOURCES_2026-12-24.md`, and the STUDY (`A17_STUDY_2026-12-23.md`, DRAFT; committed at "
       f"`6984ced2`), all in {FOLDER}.")
H = next(l for l in (REGDIR / AFR_F).read_text(encoding="utf-8").split("\n") if l.startswith("| Finding ID | Component | Area"))
assert H.count("|") == 16
HOWANS = ANS["HOW"]
A = ["## A17 — Deployment, environment, security controls and dependencies", "",
     SRC + f" \"AUDIT line N\" in a cell is the line of that AUDIT, as committed at {C8}.", "",
     f"**Entries:** 45, proposed: 41 ISSUE-category items and 4 UNKNOWN / NOT ESTABLISHED items ({join_ids(UNK)}), as classified in the "
     "AUDIT, sections 5.2, 6.2, 7.2, 8.2 and 12 (parts UN, DH, SE and DD: ISSUE "
     + join_ids([str(npart[p][0]) for p in SEC]) + "; UNKNOWN / NOT ESTABLISHED " + join_ids([str(npart[p][1]) for p in SEC])
     + f"); KNOWN DEFECT given: none; contested readings: 5 ({join_ids(CON)}), none given, each kept OPEN by Rama (Open Issues "
     "Register A17-06 to A17-10). Where an A17 record is A17's side of an earlier topic's item (the AUDIT, sections 4 and 11.3), it is "
     "entered as an A17 entry, and the earlier item's classification, status and treatment stay its own topic's, unchanged. Not "
     "entered: the 31 MATCH items, which stay in the AUDIT.", "",
     "**How this section is built:** as the A16 section, by program from the AUDIT's record blocks and its section 12, the register "
     "proposal that ChatGPT's step-7 review accepted: the component is the one section 12 names; the finding is the record's title "
     "without its result, as section 12 gives it; the issue category is the record's own (its \"Issue category\" field, with the "
     "categories it examined); every field cell gives the AUDIT's own words, with its AUDIT line, in full, except that the "
     "intended-behaviour and the actual-behaviour cells give the opening of a long field, shortened at a clause boundary where marked "
     "\"(…)\"; for DH-01, DH-05 and SE-06, whose titles are shorter than their text, the actual-behaviour cell is given in full; a vertical bar in the AUDIT's text is escaped with a backslash; the classification gives the record's result and labels. "
     f"It is added at A17's issue discussion (Rama's answers of {DAY}, on one combined issue sheet; D-70, M4), for ChatGPT's review. The "
     "AUDIT record governs, its short names (section 1.7) included.", "",
     "### A17 treatment decisions", "",
     "Treatment options, as for A09 to A13 and A16, but with A17's own wording of T1: T1, agree to carry the finding forward as a Phase 2 input for "
     "examination and resolution; this is agreement to the treatment only and does not finally accept the underlying finding or its interpretation; T2, agree with the "
     "finding but do not carry it forward; T3, leave the treatment OPEN. T1 records an input to the Phase 2 proposal only (Document 04, "
     "section 5.5): it is not a V2 design decision, it changes no legacy finding, and no legacy behaviour becomes a new-system "
     "requirement automatically. For A17 the agreement in T1 is to this treatment only; the read-back that Rama confirmed says so (its words are quoted below). T3 is not an agreed treatment: the treatment stays OPEN and is kept traceable in the Open Issues "
     "Register (Document 05, sections 8, 11.2 and 11.3). A treatment applies only to a record's ISSUE component or components: it "
     "changes no MATCH or UNKNOWN component, no result, classification, severity word, latent label or count, no KNOWN DEFECT "
     "disposition, and no earlier topic's record.", "",
     f"A17's issue discussion (Document 04, section 4, step 8; D-70, M4), {DAY}: Claude put the AUDIT's 41 ISSUE findings to Rama on one "
     "combined issue sheet (in three parts, given in one go), after ChatGPT had passed it" + SHEETWORD + ": one line per finding, in 11 "
     "treatment groups (G1 to G11), with the AUDIT's five questions (section 11.1), its five contested KNOWN DEFECT readings (section 11.2) and its four "
     "UNKNOWN / NOT ESTABLISHED items. The sheet gave Claude's and ChatGPT's recommendations for each group separately, each for the new system only, "
     "made none on the historical questions or the contested readings, preselected no answer and left every answer field blank. " + HOWANS
     + f" So {SPLIT}"
     + ("; none is T2 or T3 and none is split out from its group" if not T2S else ("; none is T3" if T1S else "; none is T1 or T3"))
     + "; the T1 treatment of all 41 is AGREED. The read-back that Rama confirmed says what this means: \"" + MEAN + "\" So the status of these rows reads \"" + STAT + "\": the label AGREED (Document 05, section 3), for the treatment only; the AUDIT's results, classifications, owners and evidence are unchanged, and so are the status words of earlier topics' rows. The five questions and the five contested readings stay OPEN (Open Issues Register A17-01 to A17-10), and "
     "no choice, wish or legacy intent of Rama's is inferred from them; Rama's preference on such questions is recorded with A13's answers (this register, A13 "
     "section): \"" + A13WHY + "\" The four UNKNOWN / NOT ESTABLISHED items receive no treatment; they keep their status and stay on record in this register for Phase 2, with the open entries. With each group ChatGPT's recommendation is quoted below"
     + (" as the group's Phase 2 consideration, carried forward, not approved: Rama accepts it as an input to Phase 2; it is not a requirement, a design decision "
        "or an approval for V2; it establishes no legacy intent, gives or changes no KNOWN DEFECT and answers no question." if T1S else ".")
     + " Claude's recommendations are recorded only as shown.", "",
     "What stays with other topics: the removal of the logs is counted in A03 E-05, which keeps its result, owner and treatment; UN-06 adds the time, the third "
     "pattern and the reading in the tool's source. DH-01 speaks of the market-hours guard only; A16 SD-07 and its contested reading (A16-06, OPEN) stay as they are. "
     "UN-09 names two comments that A04 TT-19 and A01 C4 count, and counts neither again. The database and its refusal of an older version stay with A03, the messages with A14, "
     "the evening check, the control tower, the dashboard and the page `/health` with A15, the network path with A06 and the settings files with A02. What was installed or "
     f"in force on the machine stays UNKNOWN / NOT ESTABLISHED ({join_ids(UNK)}). Earlier topics' entries that a finding touches are those that the AUDIT's section 11.3 "
     "names; they were not asked again, stay unchanged and are not reopened.", ""]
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
A += ["", "### A17 findings", "", H, "|" + "---|" * 15] + rows
A += ["", "### A17 counts", "", "| Result | Entries |", "|---|---|",
      f"| ISSUE | 41 (KNOWN DEFECT: none given; 5 contested readings, none given, OPEN: {join_ids(CON)}; T1 treatment AGREED, carried forward to Phase 2: "
      + ("; ".join(x for x in [f"{len(T1S)}" + (" (groups G1 to G11)" if not T2S else "") if T1S else "",
                               f"T2 for {len(T2S)} ({join_ids(T2S)})" if T2S else ""] if x)) + ") |",
      "| UNKNOWN / NOT ESTABLISHED | 4 |", "| **Entries** | **45** |"]

L = (REGDIR / AFR_F).read_text(encoding="utf-8").split("\n")
assert L[-1] == "" and L[-2] == "| **Entries** | **54** |"
k = next(n for n, l in enumerate(L) if l.startswith("**Revision history:**"))
assert "Eighty-fourth version" in L[k] and "Eighty-fifth version" not in L[k]
L[k] += (f" Eighty-fifth version, {ISO}: the A17 section added with 45 entries, at A17's issue discussion (Document 04, section 4, step 8; "
         f"D-70, M4): the 41 ISSUE findings and the 4 UNKNOWN / NOT ESTABLISHED items of the A17 AUDIT (DRAFT, committed at {C8}), "
         f"by program from its record blocks; the 41 findings raised with Rama on {DAY} on one combined issue sheet, in 11 treatment groups: "
         f"{SPLIT}, so the 41 entries have the status \"{STAT}\", which agrees the treatment only and finally accepts or approves no finding, interpretation or proposed future-system treatment; the AUDIT's five questions and five contested KNOWN DEFECT readings answered OPEN (Open Issues "
         "Register A17-01 to A17-10); the 4 UNKNOWN / NOT ESTABLISHED items with no treatment, kept on record for Phase 2; ChatGPT's recommendation for each group quoted"
         + (", carried forward, not approved" if T1S else "") + "; after the read-back Rama confirmed; recorded under \"A17 treatment decisions\"; for "
         "ChatGPT's review of its exact diff and Rama's separate approval of its commit; no result, classification, severity word, latent "
         "label, KNOWN DEFECT disposition or count of the AUDIT changed; no entry of A01 to A13 or A16 changed.")
(OUTDIR / AFR_F).write_text("\n".join(L[:-1] + [""] + A) + "\n", encoding="utf-8")

# ------------------------------------------------------------------ OIR section
AUD = "\n".join(LINES)
QTXT = {}
for q in QREC:
    m = re.search(r"(?m)^- \*\*" + q + r" \((.*?)\)\.\*\* (.*?) Answers: (.*?)\.$", AUD)
    QTXT[q] = (m[1], m[2], m[3])
QH = {"Q-01": "whether a monitor outside the machine was meant to be part of the old system",
      "Q-02": "whether a program was meant to enforce the rule against a push while the market is open, and which closed time was the rule",
      "Q-03": "whether the security watcher and the ban setting were meant to be put on a machine by a script or a written list of steps",
      "Q-04": "whether a push was meant to bring the packages up to date in the last months, or a person by hand",
      "Q-05": "which text was meant to be followed for a deploy in the last months"}


def result_of(i):
    return f"{i} (section {SEC[i[:2]]}): \"{S11[i]['result']}\""


def treat_of(ids):
    gs = {}
    for i in ids:
        gs.setdefault((GROUP[i], TREAT[i]), []).append(i)
    return "; ".join(f"{join_ids(v)}: {t} treatment AGREED, carried forward to Phase 2 (group {g})" for (g, t), v in gs.items())


SHEET = f"Claude's combined issue sheet (final, in three parts), after ChatGPT's review of it (passed{SHEETWORD}; its recommendation for each group and its suggestion for each question added)"
ANSW = (f" Rama's answer: OPEN, {ANS['QWHERE']} (\"{OPENW}\"). Claude's "
        f"read-back was confirmed by Rama in the Claude chat on {DAY} (\"{ANS['CONFIRM']}\"); none of these files kept, D-17.")
NEXT = ("None in the discussion; {what} is carried into the RECONCILED TOPIC RECORD (step 10; D-70, M5) as unresolved (Document 05, sections 8, "
        "11.2 and 11.3) and into Phase 2{ph2}; any effect of a "
        "later answer on a record is settled after ChatGPT's review; it changes only by Rama's later decision, recorded in the Decision "
        "Register (D-13).")
PREF = ", where Rama prefers to answer the historical questions of all topics together (Audit Findings Register, A13 section)"
E, T = [], []


def entry(oid, head, fields, short, raised, status):
    T.append(f"| {oid} | {short} | {raised} | {status} |")
    E.extend([f"### {oid} — {head}", "", "| Field | Entry |", "|---|---|", f"| Issue ID | {oid} |", "| Topic | A17 |"])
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
        "Question or discrepancy": f"The AUDIT's question {q} (section 11.1; its wording unchanged): \"{text}\" The choices on Claude's issue sheet: "
                                   f"{answers}. A question about what was meant in the old system; not V2 design.",
        "Evidence": f"The A17 AUDIT, as committed at {C8}; results as recorded: {'; '.join(result_of(i) for i in ids)}. "
                    + f"What the old system did, as Claude's issue sheet gave it: {old}"
                    + (f" The sources on it: {join_ids(ics)} (the AUDIT's evidence file, its conflicts between sources); none is chosen." if ics else ""),
        "Impact": "No result, classification, severity word, latent label, owner, status or MATCH / ISSUE / UNKNOWN / NOT ESTABLISHED count changes "
                  "on the answer, and no legacy intent or choice for the new system is inferred. "
                  + f"The treatment of the records is decided separately: {tr} (Audit Findings Register, A17 section). "
                  + f"Rama's answer is a statement of Rama's, not evidence of what ran (Document 06, section "
                  f"4.2). Record IDs covered by this answer: {join_ids(ids)}.",
        "Owner": "Rama answers; Claude records. Topic: A17.",
        "Raised with Rama": f"{DAY}, on {SHEET}; the sheet gave the AUDIT's question unchanged, with the records it covers and the choices, made no "
                            "recommendation on the answer, preselected none and left the answer field blank." + ANSW,
        "Next action": NEXT.format(what="the OPEN question", ph2=PREF),
        "Status": f"OPEN QUESTION, OPEN FOR RAMA (Rama answered OPEN, {DAY}). " + f"{tr}. " + "Not a V2 design decision.",
        "Resolution": f"(1) FACT / HISTORICAL as in Evidence and the AUDIT records, unchanged. (2) Rama's answer: OPEN; no choice, wish or legacy "
                      f"intent is inferred. (3) Treatment: {tr}. Phase 2 consideration for this question (ChatGPT's suggestion in its review of Claude's issue "
                      "sheet, 24-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; it is no answer to the question about the old system and no design "
                      f"decision): \"{CQ[q]}\"",
    }, f"AUDIT question {q} (section 11.1); records: {', '.join(ids)}", f"{DAY}, A17's combined issue sheet; read-back confirmed",
        f"OPEN QUESTION, OPEN FOR RAMA (Rama answered OPEN, {DAY}); treatment: "
        + "; ".join(f"{i} {TREAT[i]}" for i in ids) + ", agreed (Audit Findings Register)")

KH = {"UN-06": "the log rotation file that would remove each log after a day or two",
      "DH-05": "the scanner before a commit, and a file that is renamed and changed in one commit",
      "SE-01": "the security watcher's unit, and the checks that ask through `sudo`",
      "SE-03": "the approval of a log-in key that also accepts every other waiting change",
      "SE-12": "the cut name of a condition, and a second foreign key"}
A102 = {k: re.search(r"(?m)^- \*\*" + k + r" \([A-Z]{2}-\d\d\)\.\*\* (.*)$", AUD)[1] for k, *_ in data.KD}
OWN = {"UN-06": " The removal of the logs is counted in A03 E-05, which keeps its result, owner and treatment; the answer concerns A17's record only."}
TURN = {"UN-06", "SE-01", "SE-03"}                  # the AUDIT's record numbers its two readings the other way round
for kd, i, line, r1, r2 in data.KD:
    oid, g = KDS[i][1], GROUP[i]
    t1 = treat_of([i]).split(": ")[1]
    entry(oid, f"{kd}: the contested KNOWN DEFECT reading of record {i} ({KH[i]})", {
        "Question or discrepancy": f"The contested KNOWN DEFECT reading {kd} of record {i}, as the AUDIT states it (section 11.2): \"{A102[kd]}\" The rule is "
                                   f"the A01 AUDIT's, section 1.6, applied by the A17 AUDIT, section 1.6; the AUDIT takes no side. As Claude's issue sheet gave "
                                   f"it: {line} Reading 1 (no label): {r1} Reading 2 (label): {r2} " + ("(The AUDIT's record, quoted below, numbers the two readings the other way round.) " if i in TURN else "") + "Which reading holds for the record; a question about the "
                                   "legacy system's record, not V2 design.",
        "Evidence": f"AUDIT record {i} (section {SEC[i[:2]]}; group {g}), as committed at {C8}: \"{S11[i]['finding']}\" Result and classification as "
                    f"recorded: \"{fld(i, 'Result and classification')}\" Severity as recorded: \"{fld(i, 'Severity or impact')}\"",
        "Impact": "No result, classification, severity word, latent label, owner, status or MATCH / ISSUE / UNKNOWN / NOT ESTABLISHED count changes on "
                  f"the answer. {i} is a finding on either reading; its KNOWN DEFECT position stays as the AUDIT records it (contested, none given), and "
                  f"its treatment is decided separately: {t1} (Audit Findings Register, A17 section).{OWN.get(i, '')} Rama's answer is a "
                  f"statement of Rama's, not evidence of what ran (Document 06, section 4.2). Record IDs covered by this answer: {i}.",
        "Owner": "Rama answers; Claude records. Topic: A17.",
        "Raised with Rama": f"{DAY}, on {SHEET}; the sheet gave both readings, made no recommendation between them, preselected none and left the answer "
                            "field blank." + ANSW,
        "Next action": NEXT.format(what="the OPEN reading", ph2=""),
        "Status": f"Reading: OPEN QUESTION (Rama answered OPEN, {DAY}; neither reading chosen; KNOWN DEFECT contested, none given, as the AUDIT "
                  f"records). Treatment of {i}: {t1}. Not a V2 design decision.",
        "Resolution": "(1) FACT / HISTORICAL / INTERPRETATION as in Evidence and the AUDIT record, unchanged. (2) Rama's answer on the reading: OPEN; no "
                      f"reading, intent or historical event is inferred. (3) Treatment: {g}, {TREAT[i]}, "
                      + ("a Phase 2 input, recorded with ChatGPT's recommendation for the group, carried forward, not approved" if TREAT[i] == "T1" else "agreed, not carried forward")
                      + " (Audit Findings Register, \"A17 treatment decisions\"); it answers no reading.",
    }, f"AUDIT contested KNOWN DEFECT reading {kd} (section 11.2); records: {i}", f"{DAY}, A17's combined issue sheet; read-back confirmed",
        f"Reading: OPEN QUESTION (Rama answered OPEN, {DAY}); treatment of {i}: {TREAT[i]}, agreed (Audit Findings Register)")

O = ["## A17 — Deployment, environment, security controls and dependencies", "",
     SRC + " Section and record references below without a file name are to that AUDIT. 10 entries: A17-01 to A17-05 (the AUDIT's five questions, Q-01 "
           f"to Q-05) and A17-06 to A17-10 (its five contested KNOWN DEFECT readings, KD-1 to KD-5), raised with Rama on {DAY} on one combined issue "
           "sheet.", "",
     f"**Discussion:** in one round (D-70, M4), {DAY}: Claude's combined issue sheet put to Rama the AUDIT's 41 ISSUE findings in 11 treatment groups, its "
     "five questions, its five contested KNOWN DEFECT readings and its four UNKNOWN / NOT ESTABLISHED items; ChatGPT reviewed it before Rama got "
     "it, and no answer was preselected. Rama left the five questions and the five readings OPEN, so each has one entry here. "
     f"The treatments: {SPLIT}, so no group is T3 and none has an entry here (Audit Findings Register, \"A17 treatment decisions\"). The answers "
     "were read back to Rama, and confirmed before they were recorded. The four UNKNOWN / NOT ESTABLISHED items stay as the AUDIT records "
     "them. The entries of earlier topics that touch A17's subject (the AUDIT, section 11.3, names 20 of them, most with the A17 record beside it) were not "
     "asked again and keep their IDs, owners and statuses.", "",
     "| Issue ID | AUDIT IDs | Raised with Rama | Status |", "|---|---|---|---|"] + T + [""] + E
while O[-1] == "":
    O.pop()
s103 = AUD[AUD.index("### 11.3 "):AUD.index("\n## 12. ")]
assert len(set(re.findall(r"\bA\d\d-\d\d\b", s103))) == 20, len(set(re.findall(r"\bA\d\d-\d\d\b", s103)))
L = (REGDIR / OIR_F).read_text(encoding="utf-8").split("\n")
assert L[-1] == "" and L[-2].startswith("| Resolution | ")
k = next(n for n, l in enumerate(L) if l.startswith("**Revision history:**"))
assert "Ninety-third version" in L[k] and "Ninety-fourth version" not in L[k]
L[k] += (f" Ninety-fourth version, {ISO}: the A17 section added with 10 entries at A17's issue discussion (Document 04, section 4, step 8; D-70, M4), put to Rama "
         f"on one combined issue sheet on {DAY}: A17-01 to A17-05, one for each of the AUDIT's five questions (section 11.1), and A17-06 to A17-10, one for "
         "each of its five contested KNOWN DEFECT readings (section 11.2), each answered OPEN by Rama; the 41 findings have the T1 treatment agreed (Audit "
         "Findings Register, A17 section), so no entry for a treatment group; after the read-back Rama confirmed; for ChatGPT's review of its "
         "exact diff and Rama's separate approval of its commit; every other entry unchanged.")
(OUTDIR / OIR_F).write_text("\n".join(L[:-1] + [""] + O) + "\n", encoding="utf-8")
print("AFR rows", len(rows), "shortened cells", nshort, "of", 6 * len(rows), "| OIR entries", len(T), "| T1", len(T1S), "T2", len(T2S), "| section sizes", sum(map(len, A)), sum(map(len, O)))
