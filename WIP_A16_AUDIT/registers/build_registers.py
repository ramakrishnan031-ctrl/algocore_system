"""build_registers.py REGDIR OUTDIR ANSWERS_FILE

Builds the A16 step-8 register change (D-67, M4) from the committed registers in REGDIR (read only) and the A16 AUDIT as
committed at 4e488a30; writes the two changed registers to OUTDIR:
  - AUDIT_FINDINGS_REGISTER_2026-11-06.md: eighty-third version; new A16 section (54 entries, by program)
  - OPEN_ISSUES_REGISTER_2026-11-05.md: ninety-second version; new A16 section (A16-01 to A16-16)
Made from A13's script; the answers come from ANSWERS_FILE.
"""
import re
import runpy
import sys
from pathlib import Path
sys.path[:0] = ["/home/user/a16_work/registers/tools", "/home/user/a16_work/sheet"]
from a16lib import records, section11, LINES  # noqa: E402
import data  # noqa: E402  (the final sheet's groups, questions and readings)
from split import split  # noqa: E402
import recs  # noqa: E402  (ChatGPT's 10 recommendations and 5 suggestions, from its review file)

REGDIR, OUTDIR = Path(sys.argv[1]), Path(sys.argv[2])
ANS = runpy.run_path(sys.argv[3])
OUTDIR.mkdir(parents=True, exist_ok=True)
AFR_F, OIR_F = "AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md"
DAY, ISO, C8 = ANS["DAY"], ANS["ISO"], "`4e488a30`"
FOLDER = ("`doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
          "A16_SCHEDULER_CRON_REGISTRY_AND_SCHEDULED_JOB_CONTROL/`")
NUM = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 10: "ten", 11: "eleven"}
EL = " (…)"
R, extra = records()
assert not extra
S11 = section11()
assert list(R) == list(S11) and len(R) == 54
SEC = {"SD": "5.2", "JR": "6.2", "CW": "7.2"}
UNK = [i for i in R if S11[i]["result"].startswith("UNKNOWN")]
ISS = [i for i in R if S11[i]["result"].startswith("ISSUE")]
assert UNK == ["SD-15", "JR-17"] and len(ISS) == 52
GT = {g: t for g, t, _, _ in data.G}
GI = {g: [r[0] for r in rows] for g, _, _, rows in data.G}
GROUP = {i: g for g, v in GI.items() for i in v}
assert sorted(GROUP) == sorted(ISS) and len(GI) == 10
assert set(ANS["TREAT"]) == set(GI) and set(ANS["EXC"]) <= set(ISS)
TREAT = {i: ANS["EXC"].get(i, ANS["TREAT"][GROUP[i]]) for i in ISS}
assert set(TREAT.values()) <= {"T1", "T2"}, "T3 needs an Open Issues Register entry for the group"
WORD = {"T1": "carry forward as a Phase 2 input", "T2": "agreed, not carried forward"}
T1S, T2S = [i for i in ISS if TREAT[i] == "T1"], [i for i in ISS if TREAT[i] == "T2"]
KDS = {k[1]: (k[0], f"A16-{n + 5:02d}") for n, k in enumerate(data.KD, 1)}
assert len(KDS) == 11 and set(KDS) == {i for i in R if "KNOWN DEFECT contested" in S11[i]["result"]}
CON = [i for i in R if i in KDS]                    # the contested records, in the AUDIT's order
QREC = {q: re.findall(r"\b(?:SD|JR|CW)-\d\d\b", v[0] if q != "Q-05" else "JR-17") for q, v in data.Q.items()}
assert QREC == {"Q-01": ["SD-09", "CW-02"], "Q-02": ["JR-01"], "Q-03": ["JR-05"], "Q-04": ["CW-03"], "Q-05": ["JR-17"]}
OID = {q: f"A16-{int(q[2:]):02d}" for q in QREC}
QOF = {r: (q, OID[q]) for q, rs in QREC.items() for r in rs}
CG, CQ = recs.CG, recs.CQ
assert set(CG) == set(GI) and set(CQ) == set(QREC)
OPENW = "Yes, For all questions mark as 'OPEN', But for future system you should add your recommendation for each such questions"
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
        raised = f"{DAY}, A16's combined issue sheet (D-67, M4), group {g}; {CONF}"
        if i in QOF:
            raised += f"; question {QOF[i][0]}, answered OPEN: Open Issues Register {QOF[i][1]}"
        if i in KDS:
            raised += f"; contested KNOWN DEFECT reading {KDS[i][0]}, answered OPEN: Open Issues Register {KDS[i][1]}"
        treat = (f"A16 group {g}, T1: carried forward as a Phase 2 input (\"A16 treatment decisions\", above)" if TREAT[i] == "T1" else
                 f"A16 group {g}, T2: agreed, not carried forward (\"A16 treatment decisions\", above)")
        if i == "CW-20":
            treat += "; for A16's officer side only: A07 IC-009 and A07's results keep their status"
        status = "AGREED"
    else:
        raised = (f"{DAY}, A16's combined issue sheet (D-67, M4), section 5, for information; no recollection was asked for and none "
                  f"given; {CONF}")
        if i in QOF:
            raised += f"; question {QOF[i][0]} on it, answered OPEN: Open Issues Register {QOF[i][1]}"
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
assert npart == {"SD": (14, 1), "JR": (17, 1), "CW": (21, 0)}

# ------------------------------------------------------------------ AFR section
SRC = (f"**Source:** `A16_AUDIT_2026-12-23.md` (DRAFT; passed by ChatGPT's step-7 review of 23-Dec-2026, Document 04, section 4, "
       f"step 7, and committed at {C8}; not approved by Rama), with its evidence file "
       "`evidence/A16_AUDIT_INTENT_SOURCES_2026-12-23.md`, and the STUDY (`A16_STUDY_2026-12-23.md`, DRAFT; committed at "
       f"`7696aa92`), all in {FOLDER}.")
H = next(l for l in (REGDIR / AFR_F).read_text(encoding="utf-8").split("\n") if l.startswith("| Finding ID | Component | Area"))
assert H.count("|") == 16
HOWANS = (f"Rama answered in two steps, both on {DAY}. On the questions: Rama's words to ChatGPT, shown in the Claude chat with ChatGPT's review of the "
          f"sheet, \"{OPENW}\"; ChatGPT's review records from them that the five questions and the eleven contested readings are all OPEN, and it left the "
          f"treatments to Rama. On the treatments: Rama's words in the Claude chat, \"{ANS['RAMA_T']}\". Claude read all the answers back once, and Rama "
          f"confirmed them (\"{ANS['CONFIRM']}\"); none of these files kept, D-17.")
A = ["## A16 — Scheduler, cron registry and scheduled-job control", "",
     SRC + f" \"AUDIT line N\" in a cell is the line of that AUDIT, as committed at {C8}.", "",
     f"**Entries:** 54, proposed: 52 ISSUE-category items and 2 UNKNOWN / NOT ESTABLISHED items ({join_ids(UNK)}), as classified in the "
     "AUDIT, sections 5.2, 6.2, 7.2 and 11 (parts SD, JR and CW: ISSUE "
     + join_ids([str(npart[p][0]) for p in SEC]) + "; UNKNOWN / NOT ESTABLISHED " + join_ids([str(npart[p][1]) for p in SEC])
     + f"); KNOWN DEFECT given: none; contested readings: 11 ({join_ids(CON)}), none given, each kept OPEN by Rama (Open Issues "
     "Register A16-06 to A16-16). Where an A16 record is A16's side of an earlier topic's item (the AUDIT, sections 4 and 10.3), it is "
     "entered as an A16 entry, and the earlier item's classification, status and treatment stay its own topic's, unchanged. Not "
     "entered: the 46 MATCH items, which stay in the AUDIT.", "",
     "**How this section is built:** as the A13 section, by program from the AUDIT's record blocks and its section 11, the register "
     "proposal that ChatGPT's step-7 review accepted: the component is the one section 11 names; the finding is the record's title "
     "without its result, as section 11 gives it; the issue category is the record's own (its \"Issue category\" field, with the "
     "categories it examined); every field cell gives the AUDIT's own words, with its AUDIT line, in full, except that the "
     "intended-behaviour and the actual-behaviour cells give the opening of a long field, shortened at a clause boundary where marked "
     "\"(…)\"; a vertical bar in the AUDIT's text is escaped with a backslash; the classification gives the record's result and labels. "
     f"It is added at A16's issue discussion (Rama's answers of {DAY}, on one combined issue sheet; D-67, M4), for ChatGPT's review. The "
     "AUDIT record governs, its short names (section 1.7) included.", "",
     "### A16 treatment decisions", "",
     "Treatment options, as for A09 to A13: T1, agree with the finding and carry it forward as a Phase 2 input; T2, agree with the "
     "finding but do not carry it forward; T3, leave the treatment OPEN. T1 records an input to the Phase 2 proposal only (Document 04, "
     "section 5.5): it is not a V2 design decision, it changes no legacy finding, and no legacy behaviour becomes a new-system "
     "requirement automatically. T3 is not an agreed treatment: the treatment stays OPEN and is kept traceable in the Open Issues "
     "Register (Document 05, sections 8, 11.2 and 11.3). A treatment applies only to a record's ISSUE component or components: it "
     "changes no MATCH or UNKNOWN component, no result, classification, severity word, latent label or count, no KNOWN DEFECT "
     "disposition, and no earlier topic's record.", "",
     f"A16's issue discussion (Document 04, section 4, step 8; D-67, M4), {DAY}: Claude put the AUDIT's 52 ISSUE findings to Rama on one "
     "combined issue sheet (in three parts, given in one go), after ChatGPT's review of it had passed it without a correction: one line per finding, in 10 "
     "treatment groups (G1 to G10), with the AUDIT's five questions (section 10.1), its eleven contested KNOWN DEFECT readings (section 10.2) and its two "
     "UNKNOWN / NOT ESTABLISHED items. The sheet gave Claude's and ChatGPT's recommendations for each group separately, each for the new system only, "
     "made none on the historical questions or the contested readings, preselected no answer and left every answer field blank. " + HOWANS
     + f" So {SPLIT}"
     + ("; none is T2 or T3 and none is split out from its group" if not T2S else ("; none is T3" if T1S else "; none is T1 or T3"))
     + "; all 52 are AGREED. The five questions and the eleven contested readings stay OPEN (Open Issues Register A16-01 to A16-16), and "
     "no choice, wish or legacy intent of Rama's is inferred from them; Rama's preference on such questions is recorded with A13's answers (this register, A13 "
     "section): \"" + A13WHY + "\" The two UNKNOWN / NOT ESTABLISHED items receive no treatment. With each group ChatGPT's recommendation is quoted below"
     + (" as the group's Phase 2 consideration, carried forward, not approved: Rama accepts it as an input to Phase 2; it is not a requirement, a design decision "
        "or an approval for V2; it establishes no legacy intent, gives or changes no KNOWN DEFECT and answers no question." if T1S else ".")
     + " Claude's recommendations are recorded only as shown.", "",
     "What stays with other topics: the treatment of CW-20 closes A16's examination of the officer's side only; A07's open question IC-009, A07's results and "
     "the dashboard's side (A15) stay as they are. JR-04 holds only A16's side of a fault that A03 counts (A03 Q-20, kept); JR-05, JR-14 and CW-16 "
     "name the earlier findings that they rest on and count none of them again; JR-18 is A16's side of the canary, whose own audit belongs to A15; the hooks and "
     "the systemd units stay with A17. Earlier topics' entries that a finding touches are those that the AUDIT's section 10.3 "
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
              f"23-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision): "
              f"\"{CG[g]}\"")
    else:
        b += (" ChatGPT's recommendation for the group on Claude's issue sheet, from ChatGPT's review of 23-Dec-2026, word for word, recorded as given and "
              f"not carried forward: \"{CG[g]}\"")
    A.append(b)
A += ["", "### A16 findings", "", H, "|" + "---|" * 15] + rows
A += ["", "### A16 counts", "", "| Result | Entries |", "|---|---|",
      f"| ISSUE | 52 (KNOWN DEFECT: none given; 11 contested readings, none given, OPEN: {join_ids(CON)}; treatment AGREED for 52: "
      + ("; ".join(x for x in [f"T1 for {len(T1S)}" + (" (groups G1 to G10)" if not T2S else "") if T1S else "",
                               f"T2 for {len(T2S)} ({join_ids(T2S)})" if T2S else ""] if x)) + ") |",
      "| UNKNOWN / NOT ESTABLISHED | 2 |", "| **Entries** | **54** |"]

L = (REGDIR / AFR_F).read_text(encoding="utf-8").split("\n")
assert L[-1] == "" and L[-2] == "| **Entries** | **51** |"
k = next(n for n, l in enumerate(L) if l.startswith("**Revision history:**"))
assert "Eighty-second version" in L[k] and "Eighty-third version" not in L[k]
L[k] += (f" Eighty-third version, {ISO}: the A16 section added with 54 entries, at A16's issue discussion (Document 04, section 4, step 8; "
         f"D-67, M4): the 52 ISSUE findings and the 2 UNKNOWN / NOT ESTABLISHED items of the A16 AUDIT (DRAFT, committed at {C8}), "
         f"by program from its record blocks; the 52 findings raised with Rama on {DAY} on one combined issue sheet, in 10 treatment groups: "
         f"{SPLIT}, so the 52 entries are AGREED; the AUDIT's five questions and eleven contested KNOWN DEFECT readings answered OPEN (Open Issues "
         "Register A16-01 to A16-16); the 2 UNKNOWN / NOT ESTABLISHED items with no treatment; ChatGPT's recommendation for each group quoted"
         + (", carried forward, not approved" if T1S else "") + "; after the read-back Rama confirmed; recorded under \"A16 treatment decisions\"; for "
         "ChatGPT's review of its exact diff and Rama's separate approval of its commit; no result, classification, severity word, latent "
         "label, KNOWN DEFECT disposition or count of the AUDIT changed; no entry of A01 to A13 changed.")
(OUTDIR / AFR_F).write_text("\n".join(L[:-1] + [""] + A) + "\n", encoding="utf-8")

# ------------------------------------------------------------------ OIR section
AUD = "\n".join(LINES)
QTXT = {}
for q in QREC:
    m = re.search(r"(?m)^- \*\*" + q + r" \((.*?)\)\.\*\* (.*?) Answers: (.*?)\.$", AUD)
    QTXT[q] = (m[1], m[2], m[3])
QH = {"Q-01": "what the mark `critical: true` of a job was meant to do",
      "Q-02": "whether two evening jobs were meant to run on a weekday that is a market holiday",
      "Q-03": "whether the design entry of 06-Aug-2026 on exit codes was meant as the rule for all scheduled jobs",
      "Q-04": "whether the weekend runs were meant to raise an alarm when they fail or do not run",
      "Q-05": "whether the officer's evening report of 01-Oct-2026 may be used as evidence of what ran on that day"}


def result_of(i):
    return f"{i} (section {SEC[i[:2]]}): \"{S11[i]['result']}\""


def treat_of(ids):
    if ids == ["JR-17"]:
        return "JR-17: none (UNKNOWN / NOT ESTABLISHED)"
    gs = {}
    for i in ids:
        gs.setdefault((GROUP[i], TREAT[i]), []).append(i)
    return "; ".join(f"{join_ids(v)}: {t}, AGREED (group {g})" for (g, t), v in gs.items())


SHEET = "Claude's combined issue sheet (final, in three parts), after ChatGPT's review of it (passed without a correction; its recommendation for each group and its suggestion for each question added)"
ANSW = (f" Rama's answer: OPEN, by Rama's words to ChatGPT of the same day, shown in the Claude chat with ChatGPT's review of the sheet (\"{OPENW}\"). Claude's "
        f"read-back was confirmed by Rama in the Claude chat on {DAY} (\"{ANS['CONFIRM']}\"); none of these files kept, D-17.")
NEXT = ("None in the discussion; {what} is carried into the RECONCILED TOPIC RECORD (step 10; D-67, M5) as unresolved (Document 05, sections 8, "
        "11.2 and 11.3) and into Phase 2{ph2}; any effect of a "
        "later answer on a record is settled after ChatGPT's review; it changes only by Rama's later decision, recorded in the Decision "
        "Register (D-13).")
PREF = ", where Rama prefers to answer the historical questions of all topics together (Audit Findings Register, A13 section)"
E, T = [], []


def entry(oid, head, fields, short, raised, status):
    T.append(f"| {oid} | {short} | {raised} | {status} |")
    E.extend([f"### {oid} — {head}", "", "| Field | Entry |", "|---|---|", f"| Issue ID | {oid} |", "| Topic | A16 |"])
    for k_ in ["Question or discrepancy", "Evidence", "Impact", "Owner", "Raised with Rama", "Next action", "Status", "Resolution"]:
        E.append(f"| {k_} | {esc(fields[k_])} |")
    E.append("")


for q, ids in QREC.items():
    oid = OID[q]
    ref, text, answers = QTXT[q]
    ics = re.findall(r"IC-\d\d", ref)
    old = data.Q[q][2]
    key = "What the old system did: " if q != "Q-05" else "What the project holds: "
    assert old.startswith(key)
    old = old[len(key):]
    tr = treat_of(ids)
    entry(oid, f"{q}: {QH[q]}", {
        "Question or discrepancy": f"The AUDIT's question {q} (section 10.1; its wording unchanged): \"{text}\" The choices on Claude's issue sheet: "
                                   f"{answers}. " + ("A question about what was meant in the old system; not V2 design." if q != "Q-05" else
                                                     "A question about the use of one saved report as evidence (the STUDY's point HT-S032); not V2 design."),
        "Evidence": f"The A16 AUDIT, as committed at {C8}; results as recorded: {'; '.join(result_of(i) for i in ids)}. "
                    + ("What the old system did" if q != "Q-05" else "What the project holds") + f", as Claude's issue sheet gave it: {old}"
                    + (f" The sources on it: {join_ids(ics)} (the AUDIT's evidence file, its conflicts between sources); none is chosen." if ics else ""),
        "Impact": "No result, classification, severity word, latent label, owner, status or MATCH / ISSUE / UNKNOWN / NOT ESTABLISHED count changes "
                  "on the answer, and no legacy intent or choice for the new system is inferred. "
                  + (f"The treatment of the records is decided separately: {tr} (Audit Findings Register, A16 section). " if q != "Q-05" else
                     "The report is not used as evidence in A16, and JR-17 stays UNKNOWN / NOT ESTABLISHED, without a treatment (Audit Findings Register, A16 section). ")
                  + f"Rama's answer is a statement of Rama's, not evidence of what ran (Document 06, section "
                  f"4.2). Record IDs covered by this answer: {join_ids(ids)}.",
        "Owner": "Rama answers; Claude records. Topic: A16.",
        "Raised with Rama": f"{DAY}, on {SHEET}; the sheet gave the AUDIT's question unchanged, with the records it covers and the choices, made no "
                            "recommendation on the answer, preselected none and left the answer field blank." + ANSW,
        "Next action": NEXT.format(what="the OPEN question", ph2=PREF),
        "Status": f"OPEN QUESTION, OPEN FOR RAMA (Rama answered OPEN, {DAY}). " + (f"Treatment of {tr}. " if q == "Q-05" else f"{tr}. ") + "Not a V2 design decision.",
        "Resolution": f"(1) FACT / HISTORICAL as in Evidence and the AUDIT records, unchanged. (2) Rama's answer: OPEN; no choice, wish or legacy "
                      f"intent is inferred. (3) Treatment: {tr}. Phase 2 consideration for this question (ChatGPT's suggestion in its review of Claude's issue "
                      "sheet, 23-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; it is no answer to the question about the old system and no design "
                      f"decision): \"{CQ[q]}\"",
    }, f"AUDIT question {q} (section 10.1); records: {', '.join(ids)}", f"{DAY}, A16's combined issue sheet; read-back confirmed",
        f"OPEN QUESTION, OPEN FOR RAMA (Rama answered OPEN, {DAY}); treatment: "
        + ("none (UNKNOWN / NOT ESTABLISHED)" if q == "Q-05" else "; ".join(f"{i} {TREAT[i]}" for i in ids) + ", agreed (Audit Findings Register)"))

KH = {"SD-07": "the guard before a push that would reject every push",
      "JR-07": "`evidence_backup`, watched for a sign that it never gives",
      "CW-01": "the checks for a bad result and a dead e-mail path that the live report does not make",
      "CW-14": "the watchdog run that is made up on a later day and judges that day",
      "CW-17": "the comparison by hand that reports the disabled job as missing",
      "CW-20": "the claims that the strategy table and the entry gate cannot differ, for the officer's side",
      "JR-02": "the promise that a run by hand works on any day",
      "JR-08": "the log review on a clean day, reported as missed",
      "JR-15": "the lock of the excursions job, which trusts a process number",
      "JR-18": "the canary that stores only its second look",
      "CW-21": "the report for a past day, which takes the newest sign since that day"}
A102 = {k: re.search(r"(?m)^- \*\*" + k + r" \([A-Z]{2}-\d\d\)\.\*\* (.*)$", AUD)[1] for k, *_ in data.KD}
OWN = {"CW-20": " The answer concerns A16's officer side only: A07's open question IC-009, A07's results and the dashboard's side (A15) keep their status.",
       "JR-02": " The Open Issues Register entry A08-02, which holds the same question for A08's record, was not asked again and stays as it is.",
       "SD-07": " The hook's file belongs to A17; A16 holds the header of the crontab and what the comparison compares.",
       "JR-18": " The canary's own audit belongs to A15."}
for kd, i, line, r1, r2 in data.KD:
    oid, g = KDS[i][1], GROUP[i]
    t1 = treat_of([i]).split(": ")[1]
    entry(oid, f"{kd}: the contested KNOWN DEFECT reading of record {i} ({KH[i]})", {
        "Question or discrepancy": f"The contested KNOWN DEFECT reading {kd} of record {i}, as the AUDIT states it (section 10.2): \"{A102[kd]}\" The rule is "
                                   f"the A01 AUDIT's, section 1.6, applied by the A16 AUDIT, section 1.6; the AUDIT takes no side. As Claude's issue sheet gave "
                                   f"it: {line} Reading 1 (no label): {r1} Reading 2 (label): {r2} Which reading holds for the record; a question about the "
                                   "legacy system's record, not V2 design.",
        "Evidence": f"AUDIT record {i} (section {SEC[i[:2]]}; group {g}), as committed at {C8}: \"{S11[i]['finding']}\" Result and classification as "
                    f"recorded: \"{fld(i, 'Result and classification')}\" Severity as recorded: \"{fld(i, 'Severity or impact')}\"",
        "Impact": "No result, classification, severity word, latent label, owner, status or MATCH / ISSUE / UNKNOWN / NOT ESTABLISHED count changes on "
                  f"the answer. {i} is a finding on either reading; its KNOWN DEFECT position stays as the AUDIT records it (contested, none given), and "
                  f"its treatment is decided separately: {t1} (Audit Findings Register, A16 section).{OWN.get(i, '')} Rama's answer is a "
                  f"statement of Rama's, not evidence of what ran (Document 06, section 4.2). Record IDs covered by this answer: {i}.",
        "Owner": "Rama answers; Claude records. Topic: A16.",
        "Raised with Rama": f"{DAY}, on {SHEET}; the sheet gave both readings, made no recommendation between them, preselected none and left the answer "
                            "field blank." + ANSW,
        "Next action": NEXT.format(what="the OPEN reading", ph2=""),
        "Status": f"Reading: OPEN QUESTION (Rama answered OPEN, {DAY}; neither reading chosen; KNOWN DEFECT contested, none given, as the AUDIT "
                  f"records). Treatment of {i}: {t1}. Not a V2 design decision.",
        "Resolution": "(1) FACT / HISTORICAL / INTERPRETATION as in Evidence and the AUDIT record, unchanged. (2) Rama's answer on the reading: OPEN; no "
                      f"reading, intent or historical event is inferred. (3) Treatment: {g}, {TREAT[i]}, "
                      + ("a Phase 2 input, recorded with ChatGPT's recommendation for the group, carried forward, not approved" if TREAT[i] == "T1" else "agreed, not carried forward")
                      + " (Audit Findings Register, \"A16 treatment decisions\"); it answers no reading.",
    }, f"AUDIT contested KNOWN DEFECT reading {kd} (section 10.2); records: {i}", f"{DAY}, A16's combined issue sheet; read-back confirmed",
        f"Reading: OPEN QUESTION (Rama answered OPEN, {DAY}); treatment of {i}: {TREAT[i]}, agreed (Audit Findings Register)")

O = ["## A16 — Scheduler, cron registry and scheduled-job control", "",
     SRC + " Section and record references below without a file name are to that AUDIT. 16 entries: A16-01 to A16-05 (the AUDIT's five questions, Q-01 "
           f"to Q-05) and A16-06 to A16-16 (its eleven contested KNOWN DEFECT readings, KD-1 to KD-11), raised with Rama on {DAY} on one combined issue "
           "sheet.", "",
     f"**Discussion:** in one round (D-67, M4), {DAY}: Claude's combined issue sheet put to Rama the AUDIT's 52 ISSUE findings in 10 treatment groups, its "
     "five questions, its eleven contested KNOWN DEFECT readings and its two UNKNOWN / NOT ESTABLISHED items; ChatGPT reviewed it before Rama got "
     "it, and no answer was preselected. Rama left the five questions and the eleven readings OPEN, so each has one entry here. "
     f"The treatments: {SPLIT}, so no group is T3 and none has an entry here (Audit Findings Register, \"A16 treatment decisions\"). The answers "
     "were read back to Rama once and confirmed before they were recorded. The two UNKNOWN / NOT ESTABLISHED items stay as the AUDIT records "
     "them. The entries of earlier topics that touch A16's subject (the AUDIT, section 10.3, names 27 of them, most with the A16 record beside it) were not "
     "asked again and keep their IDs, owners and statuses; so does A07's open question IC-009.", "",
     "| Issue ID | AUDIT IDs | Raised with Rama | Status |", "|---|---|---|---|"] + T + [""] + E
while O[-1] == "":
    O.pop()
s103 = AUD[AUD.index("### 10.3 "):AUD.index("\n## 11. ")]
assert len(set(re.findall(r"\bA\d\d-\d\d\b", s103))) == 27, len(set(re.findall(r"\bA\d\d-\d\d\b", s103)))
L = (REGDIR / OIR_F).read_text(encoding="utf-8").split("\n")
assert L[-1] == "" and L[-2].startswith("| Resolution | ")
k = next(n for n, l in enumerate(L) if l.startswith("**Revision history:**"))
assert "Ninety-first version" in L[k] and "Ninety-second version" not in L[k]
L[k] += (f" Ninety-second version, {ISO}: the A16 section added with 16 entries at A16's issue discussion (Document 04, section 4, step 8; D-67, M4), put to Rama "
         f"on one combined issue sheet on {DAY}: A16-01 to A16-05, one for each of the AUDIT's five questions (section 10.1), and A16-06 to A16-16, one for "
         "each of its eleven contested KNOWN DEFECT readings (section 10.2), each answered OPEN by Rama; the 52 findings have an agreed treatment (Audit "
         "Findings Register, A16 section), so no entry for a treatment group; after the read-back Rama confirmed; for ChatGPT's review of its "
         "exact diff and Rama's separate approval of its commit; every other entry unchanged.")
(OUTDIR / OIR_F).write_text("\n".join(L[:-1] + [""] + O) + "\n", encoding="utf-8")
print("AFR rows", len(rows), "shortened cells", nshort, "of", 6 * len(rows), "| OIR entries", len(T), "| T1", len(T1S), "T2", len(T2S), "| section sizes", sum(map(len, A)), sum(map(len, O)))
