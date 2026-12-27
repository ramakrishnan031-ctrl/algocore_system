"""build.py BASEDIR OUTDIR : AFR 91st, OIR 100th, TCR 190th version and the commit message (A15, step 8). Plain strings; the sources come from src.py."""
import re, sys, textwrap
from pathlib import Path
sys.path.insert(0, "/home/user/a15/regpkg/tools")
from src import *  # noqa
B, O = Path(sys.argv[1]), Path(sys.argv[2]); O.mkdir(parents=True, exist_ok=True)
AF, OF, TF = "AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md", "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
DAY, ISO, C8 = "27-Dec-2026", "2026-12-27", "`54021b64`"
esc = lambda s: re.sub(r"(?<!\\)\|", r"\\|", s)
j = lambda x: ", ".join(x[:-1]) + " and " + x[-1] if len(x) > 1 else x[0]
GROUP = {i: g for g, v in GI.items() for i in v}; assert sorted(GROUP) == sorted(ISS) and len(ISS) == 35
GID = {g: f"A15-0{g[1]}" for g in GI}; LID = {l: f"A15-{7 + int(l[2]):02d}" for l in LAB}; KID, RID = "A15-12", "A15-13"
LOF = {v["rec"]: l for l, v in LAB.items()}; ICOF = {v[1]: k for k, v in IC.items()}
assert LOF == {"MD-01": "L-1", "XR-01": "L-2", "SM-01": "L-3", "TW-01": "L-4"}
STAT = "OPEN QUESTION (T3: treatment OPEN, to be decided in Phase 2)"
W1 = q('I prefer to answer all questions in phase-2 only, So now mark all questions as "OPEN"', WORDS)
W2 = q("YES, ALL CORRECT.", CONF)
W3 = q("T3 is intentional. Do not change the group treatment to T1. The findings must remain visible as OPEN entries, and their treatment is to be decided in Phase 2. Acceptance of ChatGPT's recommendations as Phase 2 consideration inputs does not mean that the underlying findings have already been agreed as carried-forward inputs.", CONF)
W4 = q("OPEN answers do not erase, close or downgrade findings.", ANSW)
W5 = q("The recommendations are not approved V2 requirements, design decisions or permission to begin design or development in Phase 1.", ANSW)
W6 = q("No decision is made now about separate register entries.", CONF)
FOLDER = "`doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A15_REPORTS_LOGS_MONITORING_AND_EVIDENCE/`"
SRC = (f"**Source:** `A15_AUDIT_2026-12-27.md` (DRAFT, Revision 4; passed by ChatGPT's reviews of {DAY}, Document 04, section 4, step 7, and committed at `02b0d615`, with its correction at {C8}; "
       "not approved by Rama), with its two evidence files, and the STUDY (`A15_STUDY_2026-12-27.md`, DRAFT; committed at `17654586`), all in " + FOLDER + ".")
HOW = (f"Rama answered on {DAY} in the ChatGPT chat (\"{W1}\"). ChatGPT wrote the answers into a file, with its recommendations for the new system, and Rama sent that file in the Claude chat the same day. Claude read "
       f"the answers back once and pointed out that T3 differs from A14's answer, T1; Rama confirmed the read-back the same day by sending ChatGPT's confirmation file (\"{W2}\"), which says: \"{W3}\" None of these files is kept (D-17).")
# ---------------------------------------------------------------- Audit Findings Register
CELLS = ["Intended behaviour and source", "Actual code path", "Actual behaviour", "Evidence", "Result and classification", "Severity or impact"]
rows = []
for i, r in R.items():
    f = r["f"]; c = [esc(f[k][1]) + f" (AUDIT line {f[k][0]})" for k in CELLS]
    if i in GROUP:
        g = GROUP[i]; raised = f"{DAY}, A15's combined issue sheet (D-76, M4), group {g}; read-back confirmed by Rama on {DAY}"
        if i in LOF: raised += f"; label {LOF[i]}, answered OPEN: Open Issues Register {LID[LOF[i]]}"
        if i == "TW-04": raised += f"; contested KNOWN DEFECT reading KD-1, answered OPEN: Open Issues Register {KID}"
        if i in ICOF: raised += f"; the conflict of the sources {ICOF[i]} was shown with it and is left open"
        treat, st = f"A15 group {g}, T3: treatment OPEN (Open Issues Register {GID[g]})", STAT
    else:
        raised = f"{DAY}, A15's combined issue sheet (D-76, M4), section 6, for information; read-back confirmed by Rama on {DAY}"
        treat, st = "Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED)", "UNKNOWN / NOT ESTABLISHED (no treatment)"
    row = [i, esc(r["comp"]), esc(f["Area and flow"][1]), esc(r["title"]), esc(f["Issue category"][1]), f"{r['sec']}, {i}", *c, raised, treat, st]
    assert len(row) == 15 and all(row); rows.append("| " + " | ".join(row) + " |")
base = {f: (B / f).read_text(encoding="utf-8").split("\n") for f in (AF, OF, TF)}
H = next(l for l in base[AF] if l.startswith("| Finding ID | Component | Area")); assert H.count("|") == 16
KDTXT = "KNOWN DEFECT given: 4, provisional (MD-01 for the memory value only, XR-01, SM-01 and TW-01); contested: 1, none given (TW-04)"
A = ["## A15 — Reports, logs, monitoring and evidence", "",
     SRC + f" \"AUDIT line N\" in a cell is the line of that AUDIT, as committed at {C8}.", "",
     f"**Entries:** 42, proposed: 35 ISSUE items and 7 UNKNOWN / NOT ESTABLISHED items ({j(UNK)}), as in the AUDIT's section 18. {KDTXT}. Not entered: the 69 MATCH items, which stay in the AUDIT. The AUDIT's scope is that of D-77: 26 files "
     "in full and two in part; the other 202 files are set aside and not examined, which is no finding and no statement that they have no defect.", "",
     "**How this section is built:** as the A14 section, by program. (a) The cells \"Intended behaviour and its source\", \"Code path\", \"Actual behaviour and effective value\", \"Evidence\", \"Classification\" and \"Severity or impact\" are the AUDIT's own words, in full, "
     "each with its AUDIT line. (b) \"Finding ID\", \"Component\", \"Area and flow\", \"Finding\", \"Issue category\" and \"AUDIT record\" are taken from the record and from the AUDIT's section 18; \"Component\" is there the examined unit, and the code path names the files. "
     "(c) \"Raised with Rama\", \"Agreed treatment (Phase 2 input), or OPEN\" and \"Status\" are not AUDIT text; they record Rama's confirmed answers. For (a) and (b) the AUDIT governs, its short names (section 1.6) included.", "",
     "### A15 treatment decisions", "",
     f"Issue discussion (Document 04, section 4, step 8; D-76, M4), {DAY}: one combined issue sheet put to Rama the 35 findings in seven groups (G1 to G7), the four provisional KNOWN DEFECT labels (L-1 to L-4), the contested reading (KD-1), one point about the project's own "
     "records (R-1) and, for information, the seven UNKNOWN / NOT ESTABLISHED items. ChatGPT had passed the sheet in its second review; every answer field was blank. The choices for each group: T1, agree to carry the finding forward as an input for Phase 2 examination and "
     "resolution; T2, agree, but do not carry it forward; T3, leave the treatment OPEN. T3 is not an agreed treatment: it stays OPEN and is kept traceable in the Open Issues Register (Document 05, sections 8, 11.2 and 11.3).", "",
     HOW, "",
     f"So the treatment of all 35 findings is OPEN (T3), with no exception. None is agreed, and none is recorded as agreed to be carried forward. The findings, their results, labels, severity words, owners and evidence stay as the AUDIT records them; as the answers say, \"{W4}\" "
     f"The four labels stay provisional, neither reading of TW-04 is chosen, and R-1 stays OPEN (Open Issues Register {LID['L-1']} to {RID}). The seven UNKNOWN / NOT ESTABLISHED items have no treatment.", ""]
for g, v in GI.items():
    A.append(f"- **Group {g} — {GT[g]} ({len(v)} findings: {', '.join(v)}).** Rama's choice: T3, treatment OPEN (Open Issues Register {GID[g]}).")
A += ["", f"ChatGPT's recommendations for the new system are kept apart from this section, with the entries {GID['G1']} to {RID} of the Open Issues Register. Rama accepts them as inputs for Phase 2 consideration only; they change no answer above.", "",
      "### A15 findings", "", H, "|" + "---|" * 15] + rows + ["", "### A15 counts", "", "| Result | Entries |", "|---|---|",
      f"| ISSUE | 35 (treatment OPEN, T3: 35, groups G1 to G7; {KDTXT}; labels and reading OPEN) |", "| UNKNOWN / NOT ESTABLISHED | 7 |", "| **Entries** | **42** |"]
REV = "for ChatGPT's review of its exact diff and Rama's separate approval of its commit"
HA = (f" Ninety-first version, {ISO}: the A15 section added with 42 entries, at A15's issue discussion (Document 04, section 4, step 8; D-76, M4): the 35 ISSUE findings and the 7 UNKNOWN / NOT ESTABLISHED items of the A15 AUDIT (DRAFT, as committed at {C8}); Rama's answers of "
      f"{DAY}, read back and confirmed: T3 for all seven groups, so the treatment of all 35 findings stays OPEN (Open Issues Register {GID['G1']} to {GID['G7']}); the four provisional KNOWN DEFECT labels and the contested reading of TW-04 left OPEN; {REV}; "
      "no result, label, severity word or count of the AUDIT changed, and no entry of an earlier topic changed.")
# ---------------------------------------------------------------- Open Issues Register
RAISED = f"{DAY}, on A15's combined issue sheet, after ChatGPT's second review had passed it; no answer was preselected. Rama's answer: {{a}}. Read-back confirmed by Rama the same day (\"{W2}\"; \"Discussion\", above)."
NEXT = "None before Phase 2, in which Rama prefers to decide it. It is carried into the RECONCILED TOPIC RECORD (step 10) as unresolved (Document 05, sections 8, 11.2 and 11.3); it changes only by Rama's later decision, recorded in the Decision Register (D-13)."
REC1 = "ChatGPT's recommendation for the new system, word for word; accepted by Rama as an input for Phase 2 consideration only, NOT APPROVED as a requirement or design; it answers nothing above: \"{r}\""
KEEP = "No result, classification, label, severity word, owner or count of the AUDIT changes"
ENT = []
def entry(oid, head, ids, short, question, evidence, impact, answer, status, res):
    ENT.append((oid, ids, short, [f"### {oid} — {head}", "", "| Field | Entry |", "|---|---|"] + [f"| {k} | {esc(v)} |" for k, v in (("Issue ID", oid), ("Topic", "A15"), ("Question or discrepancy", question),
        ("Evidence", evidence), ("Impact", impact), ("Owner", "Rama decides; Claude records. Topic: A15."), ("Raised with Rama", RAISED.format(a=answer)), ("Next action", NEXT), ("Status", status), ("Resolution", res))] + [""]))
for g, v in GI.items():
    ev = f"AUDIT records, as committed at {C8}: " + "; ".join(f"{i} (section {R[i]['sec']}; {R[i]['result']}): {R[i]['title']}" for i in v) + "."
    for i in v:
        if i in ICOF: ev += f" The sources differ on {i} ({ICOF[i]}, the AUDIT, section 17.3): {IC[ICOF[i]][0]}; no side is chosen."
    im = f"{KEEP} on any treatment; it applies to the ISSUE findings only. The findings stay visible as OPEN."
    x = [f"the label of {i} ({LID[LOF[i]]})" for i in v if i in LOF] + ([f"the reading of TW-04 ({KID})"] if "TW-04" in v else [])
    if x: im += f" Separate questions, also OPEN: {j(x)}."
    if "SM-02" in v: im += " The question of the caps for delivery trades (A09-Q-07) stays open under A09 and is not decided here."
    entry(GID[g], f"Group {g}: the treatment of \"{GT[g].replace(chr(34), chr(39))}\" ({', '.join(v)})", f"group {g}: {', '.join(v)}", STAT,
          f"Treatment question (group {g}): what treatment do the findings {j(v)} receive? T1, agree to carry them forward as an input for Phase 2 examination and resolution; T2, agree, but do not carry them forward; T3, leave the treatment OPEN.",
          ev, im, f"T3 for group {g}, with no exception", f"Treatment: OPEN QUESTION (Rama chose T3 on {DAY}; to be decided in Phase 2). Not a V2 design decision.",
          f"(1) The findings stay as the AUDIT records them. (2) Rama's treatment: T3, OPEN; not an agreed treatment and no agreement to carry the findings forward. (3) {REC1.format(r=REC[g])}")
SUB = {"L-1": "the memory value only", "L-2": "a trade held over three or more trading days", "L-3": "a position held overnight", "L-4": "a failed check of the stages that is shown as OK"}
for l, d in LAB.items():
    i = d["rec"]; f = R[i]["f"]
    entry(LID[l], f"{l}: the provisional KNOWN DEFECT label of {i} ({SUB[l]})", f"label {l}: {i}", f"OPEN QUESTION (Rama answered OPEN, {DAY}; the label stays provisional)",
          f"Is the KNOWN DEFECT label that the AUDIT gives {i} provisionally{' for the memory value' if l == 'L-1' else ''} accepted (final), rejected (removed) or left OPEN (it stays provisional)? The rule is the A01 AUDIT's, section 1.6 (the A15 AUDIT, section 1.5). As the sheet gave it: {d['text']}",
          f"AUDIT record {i} (section {R[i]['sec']}; group {d['g']}), as committed at {C8}. Result and classification as recorded: \"{f['Result and classification'][1]}\" As the sheet gave the two sides: for the label: {d['pro']} Against it: {d['con']}",
          f"The answer decides the label only: {i} stays an ISSUE in any case, and its treatment is a separate question ({GID[d['g']]}, OPEN). {KEEP} by the answer OPEN.",
          f"OPEN for {l}", f"Label: OPEN QUESTION (Rama answered OPEN on {DAY}; KNOWN DEFECT (provisional), as the AUDIT records it, neither accepted nor rejected). Not a V2 design decision.",
          f"(1) The record stays as in the AUDIT. (2) Rama's answer: OPEN; no legacy intent is inferred. (3) {REC1.format(r=REC[l])}")
k1 = next(l for l in LINES if l.startswith("- **KD-1 (TW-04).** ")).split(".** ", 1)[1]
f = R["TW-04"]["f"]
entry(KID, "KD-1: the contested KNOWN DEFECT reading of TW-04 (a finding whose text holds a changing figure)", "contested reading KD-1: TW-04", f"OPEN QUESTION (Rama answered OPEN, {DAY}; neither reading chosen)",
      f"Which reading holds for TW-04? The AUDIT, section 17.2: \"{k1}\" As the sheet gave the two: Reading 1 (no label): {KD['r1']} Reading 2 (label): {KD['r2']}",
      f"AUDIT record TW-04 (section {R['TW-04']['sec']}; group G4), as committed at {C8}. Result and classification as recorded: \"{f['Result and classification'][1]}\" The sources that differ: IC-02 (the AUDIT, section 17.3): {IC['IC-02'][0]}; no side is chosen.",
      f"TW-04 is a finding on either reading, and its treatment is a separate question ({GID['G4']}, OPEN). {KEEP} by the answer OPEN.",
      "OPEN for KD-1", f"Reading: OPEN QUESTION (Rama answered OPEN on {DAY}; neither reading chosen; KNOWN DEFECT contested, none given, as the AUDIT records). Not a V2 design decision.",
      f"(1) The record stays as in the AUDIT. (2) Rama's answer: OPEN; no reading or legacy intent is inferred. (3) {REC1.format(r=REC['KD-1'])}")
entry(RID, "R-1: whether the six conflicts of the sources get entries of their own", f"point R-1: {j(list(IC))}", f"OPEN QUESTION (Rama answered OPEN, {DAY}; no decision on separate entries)",
      "In six places the sources of the old system contradict each other, and the AUDIT takes no side (section 17.3): " + "; ".join(f"{k} at {v[1]}" for k, v in IC.items()) + ". Do these conflicts get entries of their own in this register? The choices: no entries of their own; one entry for each; OPEN. "
      "A question about the project's own records. Rama's decisions for A14 and A20 (no separate entries) were for those topics only.",
      f"The AUDIT, as committed at {C8}, section 17.3, with the source rows in its intent-sources file. The two sides of each conflict stand in the entry of its finding's group: " + "; ".join(f"{k} in {GID[GROUP[v[1]]]}" for k, v in IC.items()) + f". IC-02 also stands in {KID}.",
      "None on a finding, a treatment or a label. All six conflicts stay visible under their findings, and none is treated as resolved. This entry records the question only; it is no entry for a conflict and rules none out.",
      f"OPEN for R-1 (\"{W6}\")", f"OPEN QUESTION (Rama answered OPEN on {DAY}). Not a V2 design decision.",
      f"(1) No conflict is decided. (2) Rama's answer: OPEN. (3) {REC1.format(r=REC['R-1'])}")
assert [e[0] for e in ENT] == [f"A15-{n:02d}" for n in range(1, 14)]
OS = ["## A15 — Reports, logs, monitoring and evidence", "",
      SRC + " Records and sections below without a file name are of that AUDIT.", "",
      f"**Discussion:** in one round (D-76, M4), {DAY}, on one combined issue sheet, with the choices as in the Audit Findings Register (\"A15 treatment decisions\"). {HOW} So everything asked is OPEN, and each has one entry here: {GID['G1']} to {GID['G7']} for the treatment of the seven "
      f"groups (35 findings, T3), {LID['L-1']} to {LID['L-4']} for the four provisional KNOWN DEFECT labels, {KID} for the contested reading and {RID} for the point R-1.", "",
      f"ChatGPT's recommendations for the new system stand at the end of each entry's Resolution, in the wording of its file with the answers. Rama accepts them as inputs for Phase 2 consideration; as that file says, \"{W5}\"", "",
      f"The seven UNKNOWN / NOT ESTABLISHED items ({j(UNK)}) stay as the AUDIT records them. The 31 entries of earlier topics whose Owner field names A15, and A09-Q-07, were not asked again and keep their IDs, owners and statuses.", "",
      "| Issue ID | Subject | Raised with Rama | Status |", "|---|---|---|---|"] + [f"| {o} | {s} | {DAY}, A15's combined issue sheet; read-back confirmed | {t} |" for o, s, t, _ in ENT] + [""] + [x for e in ENT for x in e[3]]
while OS[-1] == "": OS.pop()
HO = (f" Hundredth version, {ISO}: the A15 section added with 13 entries, at A15's issue discussion (Document 04, section 4, step 8; D-76, M4), on Rama's answers of {DAY}, read back and confirmed: {GID['G1']} to {GID['G7']}, the treatments of the seven groups (35 findings), left OPEN (T3); "
      f"{LID['L-1']} to {LID['L-4']}, the four provisional KNOWN DEFECT labels, left OPEN; {KID}, the contested reading of TW-04, left OPEN; {RID}, whether the six conflicts of the sources get entries of their own (R-1), left OPEN; {REV}; every other entry unchanged.")
for F_, tag, h, s in ((AF, "Ninetieth version", HA, A), (OF, "Ninety-ninth version", HO, OS)):
    L = list(base[F_]); k = next(n for n, l in enumerate(L) if l.startswith("**Revision history:**"))
    assert tag in L[k] and L[-1] == "" and L[-2].startswith("| "); L[k] += h
    (O / F_).write_text("\n".join(L[:-1] + [""] + s) + "\n", encoding="utf-8")
# ---------------------------------------------------------------- Topic Completion Register
SUBM = "submitted for ChatGPT's review of its exact diff and for Rama's approval of its commit."
ED = [
 ("Revision 4 of the AUDIT makes it; it is committed only after ChatGPT's review of its exact diff and Rama's approval. The one combined issue sheet (step 8) is next. This version of the entry was submitted, with that correction, for ChatGPT's review of its exact diff and for Rama's approval of its commit. |",
  f"Revision 4 of the AUDIT makes it; it was committed on {DAY} ({C8}), after ChatGPT's review of its exact diff had passed it and Rama had approved the commit, and ChatGPT verified that commit (PUSH VERIFIED, {DAY}). The issue discussion (step 8) took place on {DAY}, in one round, on one combined "
  f"issue sheet that ChatGPT had passed; Rama's answers were read back and confirmed, and are recorded in the fields \"Issues raised with Rama\" and \"Open issues\" below, in the Audit Findings Register (A15 section) and in the Open Issues Register ({GID['G1']} to {RID}). M5 (steps 9 to 13) is next, not started. This version of the entry was " + SUBM + " |"),
 ("No point has been raised with Rama, and the STUDY adds no new question about a finding.", "The STUDY adds no new question about a finding; its points are disposed of in the AUDIT."),
 ("No issue has been raised with Rama yet. |", f"Its 35 ISSUE findings, four provisional labels, contested reading and seven UNKNOWN / NOT ESTABLISHED items were put to Rama in step 8 on {DAY}; the AUDIT is unchanged. |"),
 ("| Issues raised with Rama | None yet. |\n| Open issues | No new A15 issue has been raised yet. The 31 entries",
  f"| Issues raised with Rama | Step 8 (D-76, M4), {DAY}, in one round: the AUDIT's 35 ISSUE findings in seven groups (G1 to G7), the four provisional KNOWN DEFECT labels (L-1 to L-4: MD-01 for the memory value, XR-01, SM-01 and TW-01), the contested reading of TW-04 (KD-1) and the point R-1 (whether the six conflicts of the "
  f"sources, IC-01 to IC-06, get entries of their own); for information, the seven UNKNOWN / NOT ESTABLISHED items ({j(UNK)}), which stay unchanged, with no treatment. Rama left everything OPEN, to be decided in Phase 2: T3 for all seven groups, with no exception, so no treatment is agreed; the four labels stay "
  "provisional; neither reading of TW-04 is chosen; no decision on separate entries. ChatGPT's recommendations for the new system are accepted as inputs for Phase 2 consideration only, not approved. Read-back confirmed by Rama. Not asked again: the 31 entries that the field below names, and A09-Q-07. |\n"
  f"| Open issues | {GID['G1']} to {RID} (Open Issues Register): {GID['G1']} to {GID['G7']}, the treatments of the groups G1 to G7 (35 findings, T3); {LID['L-1']} to {LID['L-4']}, the labels L-1 to L-4; {KID}, the reading KD-1; {RID}, the point R-1. The 31 entries"),
]
t = "\n".join(base[TF])
for a, b in ED: assert t.count(a) == 1, (t.count(a), a[:70]); t = t.replace(a, b)
L = t.split("\n"); k = next(n for n, l in enumerate(L) if l.startswith("**Revision history:**")); assert L[k].endswith("No other entry or topic changed.") and "Hundred-and-eighty-ninth version" in L[k]
L[k] += (f" Hundred-and-ninetieth version, {ISO}: A15's issue discussion (step 8; D-76, M4) recorded, after Rama confirmed the read-back of the answers: the treatments of the seven groups (35 findings, T3), the four provisional labels, the contested reading KD-1 and the point R-1 all left OPEN (Open Issues Register "
         f"{GID['G1']} to {RID}); the A15 Status, STUDY, AUDIT, Issues raised with Rama and Open issues fields brought up to date, the Status field also for ChatGPT's verification of {C8}; A15 stays IN PROGRESS, M5 next. This version was " + SUBM + " No other entry or topic changed.")
(O / TF).write_text("\n".join(L), encoding="utf-8")
b = (f"Audit Findings Register, ninety-first version: new A15 section with the 35 ISSUE findings and the 7 UNKNOWN / NOT ESTABLISHED items of the A15 AUDIT (54021b64). Rama's answers of {DAY}: T3 for all seven groups, so the treatment of all 35 findings stays OPEN, to be decided in Phase 2. "
     f"Open Issues Register, hundredth version: A15-01 to A15-13, the seven group treatments, the four provisional KNOWN DEFECT labels, the contested reading of TW-04 and the point R-1, all left OPEN by Rama. ChatGPT's recommendations are recorded as inputs for Phase 2 consideration only, not approved. "
     "Topic Completion Register, hundred-and-ninetieth version: the A15 entry brought up to date for step 8; A15 stays IN PROGRESS. No AUDIT result, label or count and no earlier topic's entry changed.")
m = "A15: issue discussion (step 8) recorded, all OPEN; A15-01 to A15-13\n\n" + textwrap.fill(b, 78, break_long_words=False, break_on_hyphens=False) + "\n\nCo-Authored-By: Claude Opus 5.6 <noreply" "@anthropic.com>\n"
assert len(m.split("\n")[0]) <= 72; (O.parent / "MESSAGE.txt").write_text(m, encoding="utf-8")
print("AFR rows", len(rows), "OIR entries", len(ENT), "sizes", sum(map(len, A)), sum(map(len, OS)))
