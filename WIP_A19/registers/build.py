"""build.py BASEDIR OUTDIR : AFR 93rd, OIR 102nd, TCR 197th version and the commit message (A19, step 8). Plain strings; the sources come from src.py."""
import re, sys, textwrap
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from src import *  # noqa
B, O = Path(sys.argv[1]), Path(sys.argv[2]); O.mkdir(parents=True, exist_ok=True)
AF, OF, TF = "AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md", "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
DAY, ISO, C8 = "28-Dec-2026", "2026-12-28", "`d43b78f2`"
esc = lambda s: re.sub(r"(?<!\\)\|", r"\\|", s)
j = lambda x: ", ".join(x[:-1]) + " and " + x[-1] if len(x) > 1 else x[0]
GROUP = {i: g for g, v in GI.items() for i in v}; assert sorted(GROUP) == sorted(ISS) and len(ISS) == 52
GID = {g: f"A19-0{g[1]}" for g in GI}; LID = {l: f"A19-{9 + int(l[2:]):02d}" for l in LAB}; R1, R2 = "A19-29", "A19-30"
LOF = {v["rec"]: l for l, v in LAB.items()}; ICOF = {v[1]: k for k, v in IC.items()}
assert sorted(LOF) == sorted(i for i in R if "KNOWN DEFECT (provisional)" in R[i]["result"]) and len(LOF) == 19
STAT = "OPEN QUESTION (T3: treatment OPEN)"
W1 = "For all questions: 'OPEN' & For future system: ChatGPT suggestion is accepted (meaning add your suitable suggestion for each questions)"  # Rama's note in the ChatGPT chat, from the screenshot sent on 28-Dec-2026, 15:31 IST
W2 = "Confirmed"                                                                                                                             # Rama's message, 28-Dec-2026, 15:44 IST
W3 = q("Do not carry any group or finding forward as an agreed treatment at this stage.", ANSW)
W5 = q("This is NOT approval of a design, requirement, implementation, treatment or carry-forward decision. The nine group treatments remain T3 / OPEN.", ANSW)
W6 = q("No decision is made now about whether they receive separate Open Issues Register entries.", CORR)
FOLDER = "`doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A19_TESTING_TEST_INFRASTRUCTURE_AND_VALIDATION/`"
SRC = (f"**Source:** `A19_AUDIT_2026-12-28.md` (DRAFT, Revision 1; passed by ChatGPT's review of {DAY}, Document 04, section 4, step 7, and committed at {C8}; not approved by Rama), with its two evidence files, "
       "and the STUDY (`A19_STUDY_2026-12-27.md`, DRAFT; committed at `f472021b`), all in " + FOLDER + ".")
HOW = (f"Rama answered on {DAY} in the ChatGPT chat (\"{W1}\"). ChatGPT wrote the answers into a file, with its suggestions for the new system, and Rama sent that file in the Claude chat the same day. Claude read the answers back; ChatGPT found that the read-back had turned the answer OPEN on R-1 "
       f"into a decision against separate entries, Claude corrected it, and Rama confirmed the corrected read-back the same day (\"{W2}\"). None of these files is kept (D-17).")
# ---------------------------------------------------------------- Audit Findings Register
CELLS = ["Intended behaviour and source", "Actual code path", "Actual behaviour", "Evidence", "Result and classification", "Severity or impact"]
at = lambda a, b: f"(AUDIT line {a})" if a == b else f"(AUDIT lines {a} to {b})"
rows = []
for i, r in R.items():
    f = r["f"]; c = [f"{esc(f[k][2])} {at(*f[k][:2])}" for k in CELLS]
    if i in GROUP:
        g = GROUP[i]; raised = f"{DAY}, A19's combined issue sheet (D-80, M4), group {g}; read-back confirmed by Rama on {DAY}"
        if i in LOF: raised += f"; label {LOF[i]}, answered OPEN: Open Issues Register {LID[LOF[i]]}"
        if i in ICOF: raised += f"; the conflict of the sources {ICOF[i]} was shown with it and is left open"
        treat, st = f"A19 group {g}, T3: treatment OPEN (Open Issues Register {GID[g]})", STAT
        if i in ("XT-05", "XT-17"): treat += "; T3 holds for every lettered part"
    else:
        raised = f"{DAY}, A19's combined issue sheet (D-80, M4), section 5, for information; read-back confirmed by Rama on {DAY}"
        treat, st = "Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED)", "UNKNOWN / NOT ESTABLISHED (no treatment)"
    row = [i, esc(r["comp"]), esc(f["Area and flow"][2]), esc(r["title"]), esc(f["Issue category"][2]), f"{r['sec']}, {i}", *c, raised, treat, st]
    assert len(row) == 15 and all(row); rows.append("| " + " | ".join(row) + " |")
base = {f: (B / f).read_text(encoding="utf-8").split("\n") for f in (AF, OF, TF)}
H = [l for l in base[AF] if l.startswith("| Finding ID | Component | Area")][-1]; assert H.count("|") == 16
NAMED = [i for i in LOF if LAB[LOF[i]]["part"]]; assert len(NAMED) == 6
KDTXT = "KNOWN DEFECT given: 19, provisional (" + ", ".join(i for i in R if i in LOF) + f"; in {j(sorted(NAMED, key=list(R).index))} for a named part only); contested: none"
A = ["## A19 — Testing, test infrastructure and validation", "",
     SRC + f" \"AUDIT line N\" in a cell is the line of that AUDIT, as committed at {C8}.", "",
     f"**Entries:** 57, proposed: 52 ISSUE items (3 of them minor, 1 latent) and 5 UNKNOWN / NOT ESTABLISHED items ({j(UNK)}), as in the AUDIT's section 16. {KDTXT}. Not entered: the 40 MATCH items, which stay in the AUDIT. For A19 the examined code is the test, tool, scenario or script itself: an entry or a label says that "
     "it does not do or show what it should, not that the trading program is wrong (the AUDIT, section 1.5). The depth of reading is that of D-80 (D2, D3); what was not examined is no finding and no statement that it has no defect.", "",
     "**How this section is built:** as the A15 section, by program. (a) The cells \"Intended behaviour and its source\", \"Code path\", \"Actual behaviour and effective value\", \"Evidence\", \"Classification\" and \"Severity or impact\" are the AUDIT's own words, in full, "
     "each with its AUDIT line or lines; where the AUDIT lists parts below a field (XT-05, XT-17 and XS-07), they follow one another in the cell. (b) \"Finding ID\", \"Component\", \"Area and flow\", \"Finding\", \"Issue category\" and \"AUDIT record\" are taken from the record and from the AUDIT's section 16; \"Component\" is there the "
     "examined unit, and the code path names the files. (c) \"Raised with Rama\", \"Agreed treatment (Phase 2 input), or OPEN\" and \"Status\" are not AUDIT text; they record Rama's confirmed answers. For (a) and (b) the AUDIT governs, its short names (section 1.6) included.", "",
     "### A19 treatment decisions", "",
     f"Issue discussion (Document 04, section 4, step 8; D-80, M4), {DAY}: one combined issue sheet put to Rama the 52 findings in nine groups (G1 to G9), with XT-05 and XT-17 part by part, the 19 provisional KNOWN DEFECT labels (L-1 to L-19), two points about the project's own "
     "records (R-1 and R-2) and, for information, the five UNKNOWN / NOT ESTABLISHED items. ChatGPT had passed the sheet; every answer field was blank. The choices for each group: T1, agree to carry the finding forward as an input for Phase 2 examination and "
     "resolution; T2, agree, but do not carry it forward; T3, leave the treatment OPEN. T3 is not an agreed treatment: it stays OPEN and is kept traceable in the Open Issues Register (Document 05, sections 8, 11.2 and 11.3).", "",
     HOW, "",
     f"So the treatment of all 52 findings is OPEN (T3), with no exception. As the answers say: \"{W3}\" The findings, their results, labels, severity words, owners and evidence stay as the AUDIT records them. "
     f"The 19 labels stay provisional, neither accepted nor rejected, and R-1 and R-2 stay OPEN (Open Issues Register {LID['L-1']} to {R2}). The five UNKNOWN / NOT ESTABLISHED items have no treatment.", ""]
for g, v in GI.items():
    A.append(f"- **Group {g} — {GT[g]} ({len(v)} findings: {', '.join(v)}).** Rama's choice: T3, treatment OPEN (Open Issues Register {GID[g]}).")
A += ["", f"ChatGPT's suggestions for the new system are kept apart from this section, with the entries {GID['G1']} to {GID['G9']} of the Open Issues Register. Rama accepts them as suggestions for Phase 2 consideration only; they change no answer above.", "",
      "### A19 findings", "", H, "|" + "---|" * 15] + rows + ["", "### A19 counts", "", "| Result | Entries |", "|---|---|",
      f"| ISSUE | 52 (treatment OPEN, T3: 52, groups G1 to G9; {KDTXT}; labels OPEN) |", "| UNKNOWN / NOT ESTABLISHED | 5 |", "| **Entries** | **57** |"]
REV = "for ChatGPT's review of its exact diff and Rama's separate approval of its commit"
HA = (f" Ninety-third version, {ISO}: the A19 section added with 57 entries, at A19's issue discussion (Document 04, section 4, step 8; D-80, M4): the 52 ISSUE findings and the 5 UNKNOWN / NOT ESTABLISHED items of the A19 AUDIT (DRAFT, as committed at {C8}); Rama's answers of "
      f"{DAY}, read back and confirmed: T3 for all nine groups, so the treatment of all 52 findings stays OPEN (Open Issues Register {GID['G1']} to {GID['G9']}); the 19 provisional KNOWN DEFECT labels left OPEN; {REV}; "
      "no result, label, severity word or count of the AUDIT changed, and no entry of an earlier topic changed.")
# ---------------------------------------------------------------- Open Issues Register
RAISED = f"{DAY}, on A19's combined issue sheet, after ChatGPT had passed it; no answer was preselected. Rama's answer: {{a}}. Read-back confirmed by Rama the same day (\"Discussion\", above)."
NEXT = "None in Phase 1. It is carried into the RECONCILED TOPIC RECORD (step 10) as unresolved (Document 05, sections 8, 11.2 and 11.3); it changes only by Rama's later decision, recorded in the Decision Register (D-13)."
REC1 = "ChatGPT's suggestion for the new system, word for word; accepted by Rama as a suggestion for Phase 2 consideration only, NOT APPROVED as a requirement or design; it answers nothing above: \"{r}\""
REC2 = "ChatGPT's process suggestion, word for word; it is no answer of Rama: \"{r}\""
KEEP = "No result, classification, label, severity word, owner or count of the AUDIT changes"
ENT = []
def entry(oid, head, ids, short, question, evidence, impact, answer, status, res):
    ENT.append((oid, ids, short, [f"### {oid} — {head}", "", "| Field | Entry |", "|---|---|"] + [f"| {k} | {esc(v)} |" for k, v in (("Issue ID", oid), ("Topic", "A19"), ("Question or discrepancy", question),
        ("Evidence", evidence), ("Impact", impact), ("Owner", "Rama decides; Claude records. Topic: A19."), ("Raised with Rama", RAISED.format(a=answer)), ("Next action", NEXT), ("Status", status), ("Resolution", res))] + [""]))
for g, v in GI.items():
    ev = f"AUDIT records, as committed at {C8}: " + "; ".join(f"{i} (section {R[i]['sec']}; {R[i]['result']}): {R[i]['title']}" for i in v) + "."
    for i in v:
        if i in ICOF: ev += f" The sources differ on {i} ({ICOF[i]}, the AUDIT, section 15.3): {IC[ICOF[i]][0]}; no side is chosen."
    im = f"{KEEP} on any treatment; it applies to the ISSUE findings only. The findings stay visible as OPEN, and what they touch in other topics stays with those topics."
    x = [f"{i} ({LID[LOF[i]]})" for i in v if i in LOF]
    if x: im += f" Separate questions, also OPEN: the label{'s' if len(x) > 1 else ''} of {j(x)}."
    entry(GID[g], f"Group {g}: the treatment of \"{GT[g].replace(chr(34), chr(39))}\" ({', '.join(v)})", f"group {g}: {', '.join(v)}", STAT,
          f"Treatment question (group {g}): what treatment do the findings {j(v)} receive? T1, agree to carry them forward as an input for Phase 2 examination and resolution; T2, agree, but do not carry them forward; T3, leave the treatment OPEN."
          + (" XT-05 could be treated part by part (A to H and the switch `--quick`)." if "XT-05" in v else "") + (" XT-17 could be treated part by part (a to h)." if "XT-17" in v else ""),
          ev, im, f"T3 for group {g}, with no exception", f"Treatment: OPEN QUESTION (Rama chose T3 on {DAY}). Not a V2 design decision.",
          f"(1) The findings stay as the AUDIT records them. (2) Rama's treatment: T3, OPEN; not an agreed treatment and no agreement to carry the findings forward. (3) {REC1.format(r=REC[g])}")
for l, d in LAB.items():
    i = d["rec"]; f = R[i]["f"]; part = f" ({d['part']})" if d["part"] else ""
    entry(LID[l], f"{l}: the provisional KNOWN DEFECT label of {i}{part}", f"label {l}: {i}{part}", f"OPEN QUESTION (Rama answered OPEN, {DAY}; the label stays provisional)",
          f"Is the KNOWN DEFECT label that the AUDIT gives {i} provisionally{part} accepted (final), rejected (removed) or left OPEN (it stays provisional)? The rule is the A01 AUDIT's, section 1.6 (the A19 AUDIT, section 1.5). As the sheet gave it: {d['text']}",
          f"AUDIT record {i} (section {R[i]['sec']}; group {d['g']}), as committed at {C8}. Result and classification as recorded: \"{f['Result and classification'][2]}\" As the sheet gave the two sides: for the label: {d['pro']} Against it: {d['con']}",
          f"The answer decides the label only: {i} stays an ISSUE in any case, and its treatment is a separate question ({GID[d['g']]}, OPEN). {KEEP} by the answer OPEN.",
          f"OPEN for {l}", f"Label: OPEN QUESTION (Rama answered OPEN on {DAY}; KNOWN DEFECT (provisional), as the AUDIT records it, neither accepted nor rejected). Not a V2 design decision.",
          "(1) The record stays as in the AUDIT. (2) Rama's answer: OPEN; no legacy intent is inferred.")
entry(R1, "R-1: whether the six conflicts of the sources get entries of their own", f"point R-1: {j(list(IC))}", f"OPEN QUESTION (Rama answered OPEN, {DAY}; no decision on separate entries)",
      "In six places the sources of the old system contradict each other, and the AUDIT takes no side (section 15.3): " + "; ".join(f"{k} at {v[1]}" for k, v in IC.items()) + ". Do these conflicts get entries of their own in this register? The choices: no entries of their own; one entry for each; OPEN. "
      "A question about the project's own records. Rama's decisions for A14 and A20 (no separate entries) were for those topics only, and the same question of A15 is OPEN (A15-13).",
      f"The AUDIT, as committed at {C8}, section 15.3, with the source rows in its intent-sources file. The two sides of each conflict stand in the entry of its finding's group: " + "; ".join(f"{k} in {GID[GROUP[v[1]]]}" for k, v in IC.items()) + ".",
      "None on a finding, a treatment or a label. All six conflicts stay visible under their findings, and none is treated as resolved. This entry records the question only; it is no entry for a conflict and rules none out.",
      f"OPEN for R-1 (\"{W6}\")", f"OPEN QUESTION (Rama answered OPEN on {DAY}). Not a V2 design decision.",
      f"(1) No conflict is decided, and nothing is decided on separate entries. (2) Rama's answer: OPEN. (3) {REC2.format(r=REC['R-1'])}")
s155 = next(l for l in LINES if l.startswith("In `test_instrument_cache.py` one test (L360-383)"))
entry(R2, "R-2: whether the reason to read one test of a file that was only to be listed was enough", "point R-2: the reading of `test_instrument_cache.py`", f"OPEN QUESTION (Rama answered OPEN, {DAY}; it stays marked OPEN FOR RAMA)",
      "By D-80 (D2) a unit test that was not selected is listed only, and is read only for a documented contradiction, a critical path or a material risk. Was the reason for reading one test of `test_instrument_cache.py` enough? The choices: enough; not enough (the RECONCILED TOPIC RECORD then names the reading as a departure from D-80); OPEN. A question about the project's own work.",
      f"The AUDIT, as committed at {C8}, section 15.5: \"{s155}\"",
      "None on a finding, a count or a label. The limits of D-80 on reading unselected tests stay in force; the one reading is no permission for more.",
      "OPEN for R-2", f"OPEN QUESTION (Rama answered OPEN on {DAY}; OPEN FOR RAMA). Not a V2 design decision.",
      f"(1) Nothing is decided on the reason. (2) Rama's answer: OPEN. (3) {REC2.format(r=REC['R-2'])}")
assert [e[0] for e in ENT] == [f"A19-{n:02d}" for n in range(1, 31)]
OS = ["## A19 — Testing, test infrastructure and validation", "",
      SRC + " Records and sections below without a file name are of that AUDIT.", "",
      f"**Discussion:** in one round (D-80, M4), {DAY}, on one combined issue sheet, with the choices as in the Audit Findings Register (\"A19 treatment decisions\"). {HOW} So everything asked is OPEN, and each has one entry here: {GID['G1']} to {GID['G9']} for the treatment of the nine "
      f"groups (52 findings, T3), {LID['L-1']} to {LID['L-19']} for the 19 provisional KNOWN DEFECT labels, {R1} for the point R-1 and {R2} for the point R-2.", "",
      f"ChatGPT's suggestions for the new system stand at the end of the Resolution of {GID['G1']} to {GID['G9']}, in the wording of its file with the answers. Rama accepts them as suggestions to be kept for Phase 2 consideration; as that file says, \"{W5}\"", "",
      f"The five UNKNOWN / NOT ESTABLISHED items ({j(UNK)}) stay as the AUDIT records them. The four entries of earlier topics whose Owner field names A19 ({j(INH)}) were not asked again and keep their IDs, owners and statuses.", "",
      "| Issue ID | Subject | Raised with Rama | Status |", "|---|---|---|---|"] + [f"| {o} | {s} | {DAY}, A19's combined issue sheet; read-back confirmed | {t} |" for o, s, t, _ in ENT] + [""] + [x for e in ENT for x in e[3]]
while OS[-1] == "": OS.pop()
HO = (f" Hundred-and-second version, {ISO}: the A19 section added with 30 entries, at A19's issue discussion (Document 04, section 4, step 8; D-80, M4), on Rama's answers of {DAY}, read back and confirmed: {GID['G1']} to {GID['G9']}, the treatments of the nine groups (52 findings), left OPEN (T3); "
      f"{LID['L-1']} to {LID['L-19']}, the 19 provisional KNOWN DEFECT labels, left OPEN; {R1}, whether the six conflicts of the sources get entries of their own (R-1), left OPEN; {R2}, whether the reason for one reading was enough (R-2), left OPEN; {REV}; every other entry unchanged.")
for F_, tag, h, s in ((AF, "Ninety-second version", HA, A), (OF, "Hundred-and-first version", HO, OS)):
    L = list(base[F_]); k = next(n for n, l in enumerate(L) if l.startswith("**Revision history:**"))
    assert tag in L[k] and L[-1] == "" and L[-2].startswith("| "); L[k] += h
    (O / F_).write_text("\n".join(L[:-1] + [""] + s) + "\n", encoding="utf-8")
# ---------------------------------------------------------------- Topic Completion Register
SUBM = "submitted for ChatGPT's review of its exact diff and for Rama's approval of its commit."
ED = [
 ("It is committed as DRAFT only after that review has passed it and Rama has approved the commit; the one combined issue sheet (step 8) is next. This version of the entry was submitted, with the AUDIT, for ChatGPT's review of its exact diff and for Rama's approval of its commit. |",
  f"It was committed as DRAFT on {ISO} ({C8}), after that review had passed it and Rama had approved the commit, and ChatGPT verified it (PUSH VERIFIED, {DAY}). The issue discussion (step 8) took place on {DAY}, in one round, on one combined issue sheet that ChatGPT had passed; Rama's answers were read back and "
  f"confirmed, and are recorded in the fields \"Issues raised with Rama\" and \"Open issues\" below, in the Audit Findings Register (A19 section) and in the Open Issues Register ({GID['G1']} to {R2}). M5 (steps 9 to 13) is next, not started. This version of the entry was " + SUBM + " |"),
 ("One question on the depth of reading is OPEN FOR RAMA (the AUDIT, section 15.5). No earlier record, status or answer is changed. No issue has been raised with Rama yet. |",
  f"One question on the depth of reading is OPEN FOR RAMA (the AUDIT, section 15.5; {R2}). No earlier record, status or answer is changed. Its 52 ISSUE findings, 19 provisional labels, six conflicts of the sources, the question of section 15.5 and the five UNKNOWN / NOT ESTABLISHED items were put to Rama in step 8 on {DAY}; the AUDIT is unchanged. |"),
 ("| Issues raised with Rama | None yet. |\n| Open issues | No new A19 issue has been raised yet. The four entries",
  f"| Issues raised with Rama | Step 8 (D-80, M4), {DAY}, in one round: the AUDIT's 52 ISSUE findings in nine groups (G1 to G9), the 19 provisional KNOWN DEFECT labels (L-1 to L-19), the point R-1 (whether the six conflicts of the "
  f"sources, IC-01 to IC-06, get entries of their own) and the point R-2 (whether the reason to read one test of `test_instrument_cache.py` was enough); for information, the five UNKNOWN / NOT ESTABLISHED items ({j(UNK)}), which stay unchanged, with no treatment. Rama left everything OPEN: T3 for all nine groups, with no exception, so no treatment is agreed; the 19 labels stay "
  f"provisional; no decision on separate entries; no decision on the reason. ChatGPT's suggestions for the new system are accepted for Phase 2 consideration only, not approved. Read-back confirmed by Rama. Not asked again: the four entries that the field below names. |\n"
  f"| Open issues | {GID['G1']} to {R2} (Open Issues Register): {GID['G1']} to {GID['G9']}, the treatments of the groups G1 to G9 (52 findings, T3); {LID['L-1']} to {LID['L-19']}, the labels L-1 to L-19; {R1}, the point R-1; {R2}, the point R-2. The four entries"),
]
t = "\n".join(base[TF])
for a, b in ED: assert t.count(a) == 1, (t.count(a), a[:70]); t = t.replace(a, b)
L = t.split("\n"); k = next(n for n, l in enumerate(L) if l.startswith("**Revision history:**")); assert L[k].endswith("No other entry or topic changed.") and "Hundred-and-ninety-sixth version" in L[k]
L[k] += (f" Hundred-and-ninety-seventh version, {ISO}: A19's issue discussion (step 8; D-80, M4) recorded, after Rama confirmed the read-back of the answers: the treatments of the nine groups (52 findings, T3), the 19 provisional labels and the points R-1 and R-2 all left OPEN (Open Issues Register "
         f"{GID['G1']} to {R2}); the A19 Status, AUDIT, Issues raised with Rama and Open issues fields brought up to date, the Status field also for ChatGPT's verification of {C8}; A19 stays IN PROGRESS, M5 next. This version was " + SUBM + " No other entry or topic changed.")
(O / TF).write_text("\n".join(L), encoding="utf-8")
b = (f"Audit Findings Register, ninety-third version: new A19 section with the 52 ISSUE findings and the 5 UNKNOWN / NOT ESTABLISHED items of the A19 AUDIT (d43b78f2). Rama's answers of {DAY}: T3 for all nine groups, so the treatment of all 52 findings stays OPEN. "
     f"Open Issues Register, hundred-and-second version: A19-01 to A19-30, the nine group treatments, the 19 provisional KNOWN DEFECT labels and the points R-1 and R-2, all left OPEN by Rama. ChatGPT's suggestions are recorded for Phase 2 consideration only, not approved. "
     "Topic Completion Register, hundred-and-ninety-seventh version: the A19 entry brought up to date for step 8; A19 stays IN PROGRESS. No AUDIT result, label or count and no earlier topic's entry changed.")
m = "A19: issue discussion (step 8) recorded, all OPEN; A19-01 to A19-30\n\n" + textwrap.fill(b, 78, break_long_words=False, break_on_hyphens=False) + "\n\nCo-Authored-By: Claude Opus 5.6 <noreply" "@anthropic.com>\n"
assert len(m.split("\n")[0]) <= 72; (O.parent / "MESSAGE.txt").write_text(m, encoding="utf-8")
print("AFR rows", len(rows), "OIR entries", len(ENT), "sizes", sum(map(len, A)), sum(map(len, OS)))
