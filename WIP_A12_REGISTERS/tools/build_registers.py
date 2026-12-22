"""build_registers.py REGDIR OUTDIR CONFIRM_WORDS CONFIRM_TIME

Builds the A12 step-8 register change (D-61, M4) from the committed registers in REGDIR (read only) and the A12 AUDIT
as committed at b5fb9a17; writes the two changed registers to OUTDIR:
  - AUDIT_FINDINGS_REGISTER_2026-11-06.md: seventy-ninth version; new A12 section (97 entries, by program)
  - OPEN_ISSUES_REGISTER_2026-11-05.md: eighty-eighth version; new A12 section (A12-01 to A12-15)
Nothing else is changed. CONFIRM_WORDS / CONFIRM_TIME: Rama's confirmation of the read-back.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, "/home/user/a12_work/registers/tools")
sys.path.insert(0, "/home/user/a12_work/issue_sheet")
from a12lib import records, section12, LINES  # noqa: E402
import data  # noqa: E402  (the sheet's groups, questions and readings)
import recs  # noqa: E402  (ChatGPT's 14 recommendations, from its review file)

REGDIR, OUTDIR, WORDS, TIME = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4]
OUTDIR.mkdir(parents=True, exist_ok=True)
AFR_F, OIR_F = "AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md"
DAY, ISO = "22-Dec-2026", "2026-12-22"
FOLDER = ("`doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
          "A12_END_OF_DAY_SQUARE_OFF_CLOSURE_AND_RECONCILIATION/`")
EL = " (…)"
R, extra = records()
assert not extra
S12 = section12()
assert list(R) == list(S12) and len(R) == 97
SEC = {"AM": "5.3", "EQ": "6.3", "AR": "7.3", "EJ": "8.3"}
UNK = [i for i in R if R[i]["f"]["Result and classification"][1].startswith("UNKNOWN")]
ISS = [i for i in R if i not in UNK]
assert UNK == ["AM-10", "AM-12", "EQ-22", "AR-24", "EJ-13"] and len(ISS) == 92
GROUP = {r[0]: g for g, _, _, rows in data.G for r in rows}
GT = {g: t for g, t, _, _ in data.G}
GI = {g: [r[0] for r in rows] for g, _, _, rows in data.G}
assert sorted(GROUP) == sorted(ISS) and sum(map(len, GI.values())) == 92
TREAT = {g: ("T2" if g == "TG14" else "T1") for g in GI}
KDS = {k[1]: (k[0], f"A12-{n + 5:02d}") for n, k in enumerate(data.KD, 1)}
assert list(KDS) == ["AM-08", "EQ-02", "EQ-19", "EQ-09", "AR-28", "AR-29", "AR-44", "EQ-28", "AR-46"]
KD0 = ["AM-02", "AM-06", "EQ-13", "EQ-21"]
QREC = {"Q-01": ["AM-03", "AR-10", "EQ-18"], "Q-02": ["AM-10"], "Q-03": ["EQ-08", "AR-16"], "Q-04": ["AR-17"],
        "Q-05": ["AR-13", "AR-42"]}
QOF = {r: (q, f"A12-{int(q[2:]):02d}") for q, rs in QREC.items() for r in rs}
QG = {"TG1": "Q-01", "TG6": "Q-04", "TG7": "Q-03", "TG9": "Q-02", "TG10": "Q-05"}
CG = recs.CG
assert len(CG) == 14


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
# ------------------------------------------------------------------ AFR rows
LIMIT = {"Intended behaviour and source": 500, "Actual behaviour and effective value": 500}
rows = []
for i in R:
    f = R[i]["f"]
    t = R[i]["title"]
    s = S12[i]
    assert t.startswith(s["finding"]) and t[len(s["finding"]):] == f" ({s['result']})", (i, t[-80:], s["result"])
    c = {}
    for k in ["Intended behaviour and source", "Actual code path", "Actual behaviour and effective value", "Evidence",
              "Result and classification", "Severity or impact"]:
        n, x = f[k]
        c[k] = esc(shorten(x, LIMIT.get(k, 10 ** 6))) + f" (AUDIT line {n})"
    if i in GROUP:
        g = GROUP[i]
        raised = f"{DAY}, A12's combined issue sheet (D-61, M4), group {g}; {CONF}"
        if i in QOF:
            q, o = QOF[i]
            side = " (the sweep's side)" if i == "EQ-18" else ""
            raised += f"; question {q}{side}, answered OPEN: Open Issues Register {o}"
        if i in KDS:
            raised += (f"; contested KNOWN DEFECT reading {KDS[i][0]}, answered OPEN: Open Issues Register {KDS[i][1]}")
        if i in KD0:
            raised += "; the KNOWN DEFECT label that the AUDIT gives (provisional): Rama agreed (KD-0), the AUDIT's classification unchanged"
        if i in ("AM-05", "EQ-17", "EJ-11"):
            raised += "; Open Issues Register A11-03 bears on it: not asked again, stays OPEN FOR RAMA"
        if i == "EJ-07":
            raised += "; its OPEN QUESTION on the basis, not a question for Rama: Open Issues Register A12-15"
        if TREAT[g] == "T1":
            treat = f"A12 group {g}, T1: carried forward as a Phase 2 input (\"A12 treatment decisions\", above)"
        else:
            treat = f"A12 group {g}, T2: agreed, not carried forward (\"A12 treatment decisions\", above)"
        status = "AGREED"
    else:
        if i == "AM-10":
            raised = (f"{DAY}, A12's combined issue sheet (D-61, M4): question Q-02, on the schedule Rama intends, answered "
                      f"OPEN (Open Issues Register A12-02); {CONF}")
        else:
            raised = (f"{DAY}, A12's combined issue sheet (D-61, M4), section 5, for any recollection of Rama's; none "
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

# ------------------------------------------------------------------ AFR section
SRC = ("**Source:** `A12_AUDIT_2026-12-21.md` (DRAFT, Revision 2; passed by ChatGPT's step-7 review of 22-Dec-2026, "
       "Document 04, section 4, step 7, and committed at `b5fb9a17`; not approved by Rama), with its evidence file "
       "`evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md`, and the STUDY (`A12_STUDY_2026-12-21.md`, DRAFT; committed at "
       f"`b3bea6fd`), all in {FOLDER}.")
H = next(l for l in (REGDIR / AFR_F).read_text(encoding="utf-8").split("\n") if l.startswith("| Finding ID | Component | Area"))
assert H.count("|") == 16
A = ["## A12 — End-of-day, square-off, closure and reconciliation", "",
     SRC + " \"AUDIT line N\" in a cell is the line of that AUDIT, as committed at `b5fb9a17`.", "",
     f"**Entries:** 97, proposed: 92 ISSUE-category items and 5 UNKNOWN / NOT ESTABLISHED items ({join_ids(UNK)}), as "
     "classified in the AUDIT, sections 5.3, 6.3, 7.3, 8.3 and 14 (parts AM, EQ, AR and EJ: ISSUE "
     + join_ids([str(sum(1 for i in ISS if i.startswith(p))) for p in SEC]) + "; UNKNOWN / NOT ESTABLISHED "
     + join_ids([str(sum(1 for i in UNK if i.startswith(p))) for p in SEC]) + f"); KNOWN DEFECT given: 4 ({join_ids(KD0)}), "
     "provisional, as the AUDIT records them; Rama agreed with the four labels on "
     f"{DAY}, which changes no classification: what the agreement settles, the word \"provisional\" included, is for the RECONCILED "
     f"TOPIC RECORD; contested readings: 9 ({join_ids([i for i in R if i in KDS])}), none given, each kept OPEN by Rama (Open Issues "
     "Register A12-06 to A12-14). Where an A12 record is A12's side of an earlier topic's item (the AUDIT, section 4), it is "
     "entered as an A12 entry, and the earlier item's classification, status and treatment stay its own topic's, unchanged. "
     "Not entered: the 54 MATCH items, which stay in the AUDIT.", "",
     "**How this section is built:** as the A11 section, by program from the AUDIT's record blocks and its section 12, the "
     "register proposal that ChatGPT's step-7 review accepted: the component is the one section 12 names; the finding is the "
     "record's title without its result, as section 12 gives it; the issue category is the record's own (its \"Issue "
     "category\" field, with the categories it examined); every field cell gives the AUDIT's own words, with its AUDIT line, in "
     "full, except that the intended-behaviour and the actual-behaviour cells give the opening of a long field, shortened at a "
     "clause boundary where marked \"(…)\"; a vertical bar in the AUDIT's text is escaped with a backslash; the "
     f"classification gives the record's result and labels. It is added at A12's issue discussion (Rama's answers of {DAY}, on "
     "one combined issue sheet; D-61, M4), for ChatGPT's review. The AUDIT record governs.", "",
     "### A12 treatment decisions", "",
     "Treatment options, as for A09 to A11: T1, agree with the finding and carry it forward as a Phase 2 input; T2, agree with "
     "the finding but do not carry it forward; T3, leave the treatment OPEN. T1 records an input to the Phase 2 proposal only "
     "(Document 04, section 5.5): it is not a V2 design decision, it changes no legacy finding, and no legacy behaviour becomes "
     "a new-system requirement automatically. T3 is not an agreed treatment: the treatment stays OPEN and is kept traceable in "
     "the Open Issues Register (Document 05, sections 8, 11.2 and 11.3). A treatment applies only to a record's ISSUE component "
     "or components: it changes no MATCH or UNKNOWN component, no result, classification, severity word, latent label or count, "
     "no KNOWN DEFECT disposition, and no earlier topic's record.", "",
     f"A12's issue discussion (Document 04, section 4, step 8; D-61, M4), {DAY}: Claude put the AUDIT's 92 ISSUE findings to "
     "Rama on one combined issue sheet (Revision 1; ChatGPT's review of the first version, the same day, passed it with no "
     "correction and gave its recommendation for each group, added word for word in Revision 1), one line per finding, in 14 "
     "treatment groups, with the AUDIT's five questions (section 11.1), the KNOWN DEFECT labels given (KD-0) and contested "
     "(KD-1 to KD-9; section 1.6), and the five UNKNOWN / NOT ESTABLISHED items. The sheet gave Claude's and ChatGPT's "
     "recommendations for each group separately, each for the new system only, made none on the questions or the contested "
     "readings, preselected no answer and left every answer field blank. Rama answered in the Claude chat the same day: on the "
     "treatments, \"Option A\", the first option of Claude's card and ChatGPT's advice: T1 for TG1 to TG13 and T2 for "
     "TG14; on the questions and the labels, \"Agreed\", sent with ChatGPT's advice to choose the first option of both of "
     "Claude's cards: \"Leave all five OPEN\" and \"Agree with the four; nine OPEN\". The record was read back to Rama and "
     f"confirmed by Rama the same day (\"{WORDS}\"); none of these files kept, D-17. So 87 findings are T1 and 5 are T2, none is "
     "T3 and none is split out from its group; all 92 are AGREED. The five questions, every part, and the nine contested "
     "readings stay OPEN (Open Issues Register A12-01 to A12-14), and no choice, wish or legacy intent of Rama's is inferred "
     "from them. Rama agreed that AM-02, AM-06, EQ-13 and EQ-21 keep the KNOWN DEFECT label that the AUDIT gives, provisional as it records them, and gave no "
     "recollection for the five UNKNOWN / NOT ESTABLISHED items, which receive no treatment. With each T1 group ChatGPT's "
     "recommendation is quoted below, its line breaks joined into running text, as the group's Phase 2 consideration, carried "
     "forward, not approved: it is not a requirement, a design decision or an approval for V2; it establishes no legacy intent, "
     "gives or changes no KNOWN DEFECT and answers no question; where it refers to an answer of Rama's, that answer is OPEN. "
     "Claude's recommendations are recorded only as shown. Earlier topics' items that a finding touches are those its "
     "AUDIT record and the AUDIT's section 4 name; they stay unchanged and are not reopened.", ""]
for g, title, _, _ in data.G:
    ids = GI[g]
    b = f"- **Group {g} — {title} ({len(ids)} findings: {', '.join(ids)}).** Rama's choice: "
    b += "T1, carry forward as a Phase 2 input." if TREAT[g] == "T1" else "T2, agreed, not carried forward."
    if g in QG:
        q = QG[g]
        b += f" Question: {q} ("
        b += {"Q-01": "AM-03, AR-10 and the sweep's side in EQ-18", "Q-02": "AM-10, UNKNOWN / NOT ESTABLISHED, not a finding of this group",
              "Q-03": "EQ-08 and AR-16", "Q-04": "AR-17", "Q-05": "AR-13 and AR-42"}[q]
        b += f"), answered OPEN{'' if q == 'Q-02' else ', every part'} (Open Issues Register A12-{int(q[2:]):02d})."
    else:
        b += " Question: none."
    kd = [i for i in ids if i in KDS]
    if kd:
        b += (" Contested KNOWN DEFECT reading" + ("s" if len(kd) > 1 else "") + ": "
              + join_ids([f"{KDS[i][0]} ({i}; {KDS[i][1]})" for i in kd]) + ", answered OPEN.")
    k0 = [i for i in ids if i in KD0]
    if k0:
        b += f" KNOWN DEFECT given (provisional, as the AUDIT records it): {join_ids(k0)}; Rama agreed with the label."
    if g in ("TG9", "TG11"):
        b += (f" Open Issues Register A11-03 (who follows the exits that A12 places) bears on "
              f"{'EJ-11' if g == 'TG9' else 'EQ-17, and on AM-05 for the MIS exits (the AUDIT, section 11.2),'}"
              " and stays OPEN FOR RAMA, not asked again.")
    if g == "TG13":
        b += " EJ-07's OPEN QUESTION on the basis of the broker's figure: Open Issues Register A12-15."
    ct, ctext = CG[g]
    assert title.replace(":", ",").split(",")[0] == ct.replace(":", ",").split(",")[0], (g, title, ct)
    ctext = re.sub(r"\s+", " ", ctext)
    if TREAT[g] == "T1":
        b += (" Phase 2 consideration (ChatGPT's recommendation for the group on Claude's issue sheet, Revision 1, from ChatGPT's "
              f"review of {DAY}, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a "
              f"design decision): \"{ctext}\"")
    else:
        b += (" No Phase 2 consideration is recorded. ChatGPT's recommendation for the group, which Rama's choice follows, word for "
              f"word: \"{ctext}\"")
    A.append(b)
A += ["", "### A12 findings", "", H, "|" + "---|" * 15] + rows
A += ["", "### A12 counts", "", "| Result | Entries |", "|---|---|",
      f"| ISSUE | 92 (KNOWN DEFECT: 4 given, provisional, Rama agreeing with the labels: {join_ids(KD0)}; 9 contested readings, none given, OPEN: "
      f"{join_ids([i for i in R if i in KDS])}; treatment AGREED for 92: T1 for 87 (groups TG1 to TG13) and T2 for 5 (group TG14)) |",
      "| UNKNOWN / NOT ESTABLISHED | 5 |", "| **Entries** | **97** |"]

afr = (REGDIR / AFR_F).read_text(encoding="utf-8")
L = afr.split("\n")
assert L[-1] == "" and L[-2].startswith("| **Entries** | **208** |")
k = next(n for n, l in enumerate(L) if l.startswith("**Revision history:**"))
assert "Seventy-eighth version" in L[k] and "Seventy-ninth version" not in L[k]
L[k] += (f" Seventy-ninth version, {ISO}: the A12 section added with 97 entries, at A12's issue discussion (Document 04, "
         "section 4, step 8; D-61, M4): the 92 ISSUE findings and the 5 UNKNOWN / NOT ESTABLISHED items of the A12 AUDIT (DRAFT, "
         f"Revision 2, committed at `b5fb9a17`), by program from its record blocks; the 92 findings raised with Rama on {DAY} on "
         "one combined issue sheet, in 14 treatment groups: T1 (a Phase 2 input) for the 87 findings of TG1 to TG13 and T2 "
         "(agreed, not carried forward) for the 5 of TG14, no finding split out, so the 92 entries are AGREED; the AUDIT's five "
         "questions and nine contested KNOWN DEFECT readings answered OPEN (Open Issues Register A12-01 to A12-14); Rama agreed "
         "with the four KNOWN DEFECT labels given, which stay provisional as the AUDIT records them; the 5 UNKNOWN / NOT ESTABLISHED items with no treatment; ChatGPT's "
         "recommendation for each T1 group quoted, carried forward, not approved; after the read-back Rama confirmed the same "
         "day; recorded under \"A12 treatment decisions\"; for ChatGPT's review of its exact diff and Rama's separate approval of "
         "its commit; no result, classification, severity word, latent label, KNOWN DEFECT disposition or count of the AUDIT "
         "changed; no entry of A01 to A11 changed.")
(OUTDIR / AFR_F).write_text("\n".join(L[:-1] + [""] + A) + "\n", encoding="utf-8")

# ------------------------------------------------------------------ OIR section
AUD = "\n".join(LINES)
QTXT = dict(re.findall(r"(?m)^- \*\*(Q-0\d)\*\* \([^\n]*?OPEN FOR RAMA\): (.*)$", AUD))
assert len(QTXT) == 5
OLD = {
    "Q-01": "the MIS square-off closed such positions; the reconciler left them alone, and so did the 15:17 square-off unless the "
            "system had traded the same symbol that day. Two legacy notes, both attributed to Rama (HISTORICAL legacy texts, not "
            "project decisions), point in opposite directions: \"the system manages only system trades\", and \"any position in "
            "the Zerodha book the system did not open is an anomaly, not a manual trade\"",
    "Q-02": "passes at 15:03 and 15:06, cutoff 15:09, and the 15:17 run as a backstop. The broker's page, as read on "
            "21-Dec-2026, gives 3:25 PM",
    "Q-03": "the 15:17 square-off sent a market order without a protection band in both cases. The reconciler sent such market "
            "orders directly in its emergency exits, except under a hard kill when it had a price (then a limit order). The "
            "broker's published rule from 1-Apr-2026 says that market orders without a protection band are rejected",
    "Q-04": "for a trade with no working stop it put a new stop at the first level, or exited with a market order if the price had "
            "already passed that level. For a trade whose stop had disappeared from the broker's list, another check, which runs "
            "first, exited at once with a market order",
    "Q-05": "more shares than recorded gave an event and a log row, no alert; a capital difference gave an alert, no kill",
}
CHO = {
    "Q-01": "(a) whether the account also holds Rama's own positions: yes, no or OPEN; (b) at the close, a position the system did "
            "not open: square it off, leave it alone or OPEN; (c) during the day, such a position: only note it, alert Rama, stop "
            "new trades and alert Rama, or OPEN",
    "Q-02": "keep 15:03 / 15:06 / 15:09, place the passes relative to the broker's time, or OPEN",
    "Q-03": "(i) no usable price: a market order with a protection band, stop and alert Rama, or OPEN; (ii) a limit order not filled "
            "in time: the same three choices",
    "Q-04": "(a) the level of the new stop: the first level, the latest (trailed) level or OPEN; (b) the order of the steps: the "
            "stop first and an exit only if that fails, an exit at once, or OPEN",
    "Q-05": "(a) more shares than recorded: stop new trades and alert Rama, only alert Rama, or OPEN; (b) a capital difference above "
            "the allowed amount: the same three choices",
}
ICS = {"Q-01": "IC-02 and IC-07", "Q-02": "IC-03", "Q-03": "IC-16", "Q-04": "IC-08 and IC-22", "Q-05": "IC-11 and IC-21"}
QH = {"Q-01": "what the system should do with a position it did not open, at the close and during the day",
      "Q-02": "whether the 15:03 / 15:06 / 15:09 MIS schedule is still intended",
      "Q-03": "what should happen when an exit is left without a working limit order",
      "Q-04": "at which level, and in which order, the system should put back a missing stop-loss",
      "Q-05": "whether a quantity or capital difference should stop new trades or only alert"}
QGRP = {v: k for k, v in QG.items()}


def result_of(i):
    return f"{i} (section {SEC[i[:2]]}): \"{S12[i]['result']}\""


def treat_of(ids):
    if ids == ["AM-10"]:
        return "AM-10: UNKNOWN / NOT ESTABLISHED, no treatment"
    gs = {GROUP[i] for i in ids}
    assert len(gs) == 1, ids
    g_ = gs.pop()
    return f"{join_ids(ids)}: {TREAT[g_]}, AGREED (group {g_})"


SHEET = ("Claude's combined issue sheet (Revision 1), after ChatGPT's review of the first version (PASS, no correction; its "
         "recommendation for each group added)")
NEXT = ("None in the discussion; {what} is carried into the RECONCILED TOPIC RECORD (step 10; D-61, M5) as unresolved (Document 05, "
        "sections 8, 11.2 and 11.3), where any effect of a later answer on a record is settled after ChatGPT's review; it changes "
        "only by Rama's later decision, recorded in the Decision Register (D-13).")
CONFQ = f"Claude's read-back was confirmed by Rama in the Claude chat on {DAY} (\"{WORDS}\"); none of these files kept, D-17."
E = []       # entries
T = []       # summary rows


def entry(oid, head, fields, short, raised, status):
    T.append(f"| {oid} | {short} | {raised} | {status} |")
    E.append(f"### {oid} — {head}")
    E.append("")
    E.append("| Field | Entry |")
    E.append("|---|---|")
    E.append(f"| Issue ID | {oid} |")
    E.append("| Topic | A12 |")
    for k_ in ["Question or discrepancy", "Evidence", "Impact", "Owner", "Raised with Rama", "Next action", "Status", "Resolution"]:
        E.append(f"| {k_} | {esc(fields[k_])} |")
    E.append("")


for q, ids in QREC.items():
    oid = f"A12-{int(q[2:]):02d}"
    main = [i for i in ids if i != "EQ-18"]
    recs_ = join_ids(ids[:-1] + ["the sweep's side of EQ-18"]) if q == "Q-01" else join_ids(ids)
    tr = treat_of(ids)
    parts = "" if q == "Q-02" else ", every part"
    entry(oid, f"{q}: {QH[q]}", {
        "Question or discrepancy": f"The AUDIT's question {q} (section 11.1, OPEN FOR RAMA; its wording unchanged): \"{QTXT[q]}\" The choices on "
                                   f"Claude's issue sheet: {CHO[q]}. A question about what Rama wants or meant; not V2 design.",
        "Evidence": f"The A12 AUDIT, as committed at `b5fb9a17`; results as recorded: {'; '.join(result_of(i) for i in ids)}. What the old "
                    f"system did, as Claude's issue sheet gave it: {OLD[q]}. The sources disagree: {ICS[q]} (the AUDIT, section 11.1, and its "
                    "evidence file, section 3); none is chosen.",
        "Impact": "No result, classification, severity word, latent label, owner, status or MATCH / ISSUE / UNKNOWN / NOT ESTABLISHED count "
                  "changes on the answer, and no legacy intent or choice for the new system is inferred. The treatment of the records is decided "
                  f"separately: {tr} (Audit Findings Register, A12 section). Rama's answer is a statement of Rama's, not evidence of what ran (Document "
                  f"06, section 4.2). Record IDs covered by this answer: {recs_}.",
        "Owner": "Rama answers; Claude records. Topic: A12.",
        "Raised with Rama": f"{DAY}, on {SHEET}; the sheet gave the AUDIT's question unchanged, with the records it covers and the choices, made no "
                            "recommendation on the answer, preselected none and left the answer field blank. Rama answered in the Claude chat the "
                            "same day, \"Agreed\", sent with ChatGPT's advice to choose the first option of Claude's card, \"Leave all five OPEN\". "
                            + CONFQ,
        "Next action": NEXT.format(what="the OPEN question"),
        "Status": f"OPEN QUESTION, OPEN FOR RAMA (Rama answered OPEN{parts}, {DAY}). {tr[0].upper() + tr[1:]}. Not a V2 design decision.",
        "Resolution": f"(1) FACT / HISTORICAL{' / UNKNOWN' if q == 'Q-02' else ''} as in Evidence and the AUDIT records, unchanged. (2) Rama's answer: "
                      f"OPEN{parts}; no choice, wish or legacy intent is inferred. (3) Treatment: "
                      + ("none for AM-10, which is UNKNOWN / NOT ESTABLISHED; the schedule's findings are in group TG9 (T1). " if q == "Q-02" else f"{tr}. ")
                      + f"ChatGPT's recommendation for group {QGRP[q]}, carried forward, not approved (Audit Findings Register, \"A12 treatment "
                        "decisions\"), leaves this choice to Rama and answers nothing here.",
    }, f"AUDIT question {q} (section 11.1); records: {', '.join(main)}" + ("; the sweep's side of EQ-18" if q == "Q-01" else ""),
        f"{DAY}, A12's combined issue sheet; read-back confirmed",
        f"OPEN QUESTION, OPEN FOR RAMA (Rama answered OPEN{parts}, {DAY}); " + (tr if q == "Q-02" else f"treatment of {join_ids(ids)}: T1, agreed (Audit "
                                                                             "Findings Register)"))

POINT = {
    "A": ("condition (b), the outcome certain whenever the case occurs", ", because the fault shows only when a second event falls into a short time window",
          "a fault that needs such a coincidence does not happen every time, so it is not a known defect",
          "once the event has fallen into that window the code fails every time, so it is a known defect"),
    "B": ("condition (c), the case is one the code or a source names and it can arise", ", because the code or its sources name the case, but that it really "
          "arises is known only from old legacy notes, or no occurrence is on record",
          "that is not enough to say that the case arises, so it is not a known defect",
          "it is enough that the code or its sources name the case, so it is a known defect"),
    "C": ("condition (b), which turns on what the old texts mean by the case", "",
          "the legacy record that defines the case speaks only of failures that were counted; for those the code works as described, so it is not a "
          "known defect", "the code's own description promises a second run whenever positions or cancels were left undone, and an uncounted failure "
          "breaks that promise, so it is a known defect"),
    "D": ("condition (c), which turns on what the old texts mean by the case", "",
          "\"its own protection\" means a regular stop order only, which is all the code's description names, so the GTT case is outside it and it is "
          "not a known defect", "\"its own protection\" means any protection, the GTT included, so it is a known defect"),
}
KH = {"AM-08": "a protective order that fills during its cancel is counted as cancelled",
      "EQ-02": "the square-off clears a kill that another part raised while it was running",
      "EQ-19": "a limit order that fills just before its cancel is followed by a market order for the full size",
      "EQ-09": "the replacement market order reads positions without asking for the product",
      "AR-28": "under a hard kill, a force-cancelled entry that had filled is filed as an operator order",
      "AR-29": "a delivery sale through the GTT is taken for an oversell and bought back",
      "AR-44": "the start-up check cannot see a carried holding, so its warning is missing",
      "EQ-28": "a failed read is not counted as a failure of the square-off",
      "AR-46": "a delivery position protected by a GTT is reported as having no stop"}
for kd, i, line, pt, _ in data.KD:
    oid = KDS[i][1]
    cond, why, r1, r2 = POINT[pt]
    g = GROUP[i]
    entry(oid, f"{kd}: the contested KNOWN DEFECT reading of record {i} ({KH[i]})", {
        "Question or discrepancy": f"The contested KNOWN DEFECT reading {kd} of record {i}, as Claude's issue sheet gave it: {line} The rule is the A01 "
                                   f"AUDIT's, section 1.6, applied by the A12 AUDIT, section 1.6; what is contested is {cond}{why}. Reading 1, "
                                   f"which the AUDIT applies: {r1}. Reading 2: {r2}. Which reading holds for the record; a question about the "
                                   "legacy system's record, not V2 design.",
        "Evidence": f"AUDIT record {i} (section {SEC[i[:2]]}; group {g}), as committed at `b5fb9a17`: \"{S12[i]['finding']}\" Result and classification as "
                    f"recorded: \"{fld(i, 'Result and classification')}\" Severity as recorded: \"{fld(i, 'Severity or impact')}\"",
        "Impact": "No result, classification, severity word, latent label, owner, status or MATCH / ISSUE / UNKNOWN / NOT ESTABLISHED count changes on "
                  f"the answer. {i} is a finding on either reading; its KNOWN DEFECT position stays as the AUDIT records it (contested, none given), and "
                  f"its treatment is decided separately: {treat_of([i]).split(': ')[1]} (Audit Findings Register, A12 section). Rama's answer is a "
                  f"statement of Rama's, not evidence of what ran (Document 06, section 4.2). Record IDs covered by this answer: {i}.",
        "Owner": "Rama answers; Claude records. Topic: A12.",
        "Raised with Rama": f"{DAY}, on {SHEET}; the sheet gave both readings, made no recommendation between them, preselected none and left the answer "
                            "field blank. Rama answered in the Claude chat the same day, \"Agreed\", sent with ChatGPT's advice to choose the first option "
                            "of Claude's card, \"Agree with the four; nine OPEN\". " + CONFQ,
        "Next action": NEXT.format(what="the OPEN reading"),
        "Status": f"Reading: OPEN QUESTION (Rama answered OPEN, {DAY}; neither reading chosen; KNOWN DEFECT contested, none given, as the AUDIT "
                  f"records). Treatment of {i}: {treat_of([i]).split(': ')[1]}. Not a V2 design decision.",
        "Resolution": "(1) FACT / HISTORICAL / INTERPRETATION as in Evidence and the AUDIT record, unchanged. (2) Rama's answer on the reading: OPEN; no "
                      f"reading, intent or historical event is inferred. (3) Treatment: {g}, {TREAT[g]}, a Phase 2 input, recorded with ChatGPT's "
                      "recommendation for the group, carried forward, not approved (Audit Findings Register, \"A12 treatment decisions\"); it answers no "
                      "reading.",
    }, f"AUDIT contested KNOWN DEFECT reading {kd} (section 1.6); records: {i}", f"{DAY}, A12's combined issue sheet; read-back confirmed",
        f"Reading: OPEN QUESTION (Rama answered OPEN, {DAY}); treatment of {i}: T1, agreed (Audit Findings Register)")

BASIS = "whether the broker's `realised` figure is before or after charges, which decides whether the local net P&L and the broker figure are comparable at all"
assert BASIS in AUD
entry("A12-15", "EJ-07: whether the broker's \"realised\" figure is before or after charges (for the broker's documentation, not a question for Rama)", {
    "Question or discrepancy": f"The AUDIT's OPEN QUESTION in record EJ-07 (section 11.2): {BASIS}. An AUDIT-derived question, carried into this register "
                               "so that it stays visible (Document 05, section 11.3); it is for the broker's documentation and is not a question, an answer or a "
                               "decision of Rama's.",
    "Evidence": f"AUDIT record EJ-07 (section 8.3; group TG13), as committed at `b5fb9a17`: \"{S12['EJ-07']['finding']}\" Result as recorded: \"{S12['EJ-07']['result']}\". "
                "The broker pages read for the STUDY do not say which it is (SN-S096, named in the record's actual-behaviour field).",
    "Impact": "Until it is settled, a difference between the broker's figure and the local net P&L cannot be read as an error of either. No result, "
              "classification, severity word, owner, status or count of the AUDIT changes. Record IDs covered: EJ-07.",
    "Owner": "Claude, for the broker's documentation, if the new system compares the two figures (Phase 2); Rama decides any treatment. Topic: A12.",
    "Raised with Rama": f"Not asked, and not answered or decided by Rama. {DAY}: Claude's combined issue sheet (section 6) named the question as one not asked, and the "
                        "read-back told Rama that it is carried into this register.",
    "Next action": "Carried into the RECONCILED TOPIC RECORD (step 10; D-61, M5) as unresolved (Document 05, sections 8, 11.2 and 11.3), and into Phase 2 with "
                   "EJ-07 (group TG13, T1); to be settled only from the broker's documentation or the broker's own answer; no basis is inferred.",
    "Status": f"OPEN QUESTION (for the broker's documentation; not a question for Rama). Treatment of EJ-07: T1, AGREED (group TG13). Not a V2 design decision.",
    "Resolution": "(1) FACT / OPEN QUESTION as in Evidence and the AUDIT record, unchanged. (2) Not asked: no answer or decision of Rama's, and none is inferred. (3) Treatment: TG13, T1, a Phase 2 "
                  "input (Audit Findings Register, \"A12 treatment decisions\"); it does not settle the question.",
}, "AUDIT OPEN QUESTION (section 11.2); records: EJ-07", f"Not asked (AUDIT-derived; named to Rama as such, {DAY})",
    "OPEN QUESTION (for the broker's documentation); treatment of EJ-07: T1, agreed (Audit Findings Register)")

O = ["## A12 — End-of-day, square-off, closure and reconciliation", "",
     SRC + f" Section and record references below without a file name are to that AUDIT. 15 entries: A12-01 to A12-05 (the AUDIT's five questions, Q-01 to Q-05) and "
           f"A12-06 to A12-14 (its nine contested KNOWN DEFECT readings, KD-1 to KD-9), raised with Rama on {DAY} on one combined issue sheet; A12-15, an "
           "AUDIT-derived OPEN QUESTION (record EJ-07) for the broker's documentation, not asked.", "",
     f"**Discussion:** in one round (D-61, M4), {DAY}: Claude's combined issue sheet put to Rama the AUDIT's 92 ISSUE findings in 14 treatment groups, its five "
     "questions, its KNOWN DEFECT labels, given and contested, and its five UNKNOWN / NOT ESTABLISHED items; ChatGPT reviewed it before Rama saw it, and no "
     "answer was preselected. Rama left all five questions, every part, and the nine contested readings OPEN, so each has one entry here; Rama agreed with the four "
     "KNOWN DEFECT labels given (AM-02, AM-06, EQ-13 and EQ-21; provisional, as the AUDIT records them), and chose T1 for groups TG1 to TG13 and T2 for TG14, so no group is T3 and none has an entry "
     "here (Audit Findings Register, \"A12 treatment decisions\"). The answers were read back to Rama and confirmed the same day before they were recorded. The "
     "five UNKNOWN / NOT ESTABLISHED items stay as the AUDIT records them; Rama gave no recollection. A11-03 (who follows the exits that A12 places; the A12 side "
     "is EQ-17 and EJ-11, and AM-05 for the MIS exits) was not asked again and stays OPEN FOR RAMA under its own entry, unchanged; the earlier topics' entries whose Owner field names A12 "
     "keep their IDs and statuses, and the AUDIT's section 4 records A12's side of them.", "",
     "| Issue ID | AUDIT IDs | Raised with Rama | Status |", "|---|---|---|---|"] + [esc_ for esc_ in T] + [""] + E
while O[-1] == "":
    O.pop()
oir = (REGDIR / OIR_F).read_text(encoding="utf-8")
L = oir.split("\n")
assert L[-1] == "" and L[-2].startswith("| Resolution | ")
k = next(n for n, l in enumerate(L) if l.startswith("**Revision history:**"))
assert "Eighty-seventh version" in L[k] and "Eighty-eighth version" not in L[k]
L[k] += (f" Eighty-eighth version, {ISO}: the A12 section added with 15 entries at A12's issue discussion (Document 04, section 4, step 8; D-61, M4), put to Rama "
         f"on one combined issue sheet on {DAY}: A12-01 to A12-05, one for each of the AUDIT's five questions (section 11.1), and A12-06 to A12-14, one for each "
         "of its nine contested KNOWN DEFECT readings, each answered OPEN by Rama; A12-15, the AUDIT's OPEN QUESTION in record EJ-07, for the broker's documentation, not "
         "asked; the 92 findings given T1 or T2 (agreed; Audit Findings Register, A12 section), so no entry for a treatment group; after the read-back Rama "
         "confirmed the same day; for ChatGPT's review of its exact diff and Rama's separate approval of its commit; every other entry unchanged.")
(OUTDIR / OIR_F).write_text("\n".join(L[:-1] + [""] + O) + "\n", encoding="utf-8")
print("AFR rows", len(rows), "with a shortened cell", nshort, "| OIR entries", len(T), "| section sizes", sum(map(len, A)), sum(map(len, O)))
