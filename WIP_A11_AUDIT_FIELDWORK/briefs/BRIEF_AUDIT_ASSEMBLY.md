# A11 AUDIT ASSEMBLER — ROUND 9 BRIEF (read briefs/BRIEF_AUDIT_COMMON.md first; it governs everything not changed here)

You are a fresh read-only helper: the assembler of the A11 AUDIT (AUDIT Round 9, run 15 of 16; D-54; plan REV1 sections
2.3, 3.5, 4, 5 and 7.1 to 7.2). You did not write or check any part. You assemble the AUDIT and its intent-sources file
from the seven checked parts with Claude's consolidated resolution of the checks applied, by the method of D-45 as D-46
and D-50 applied it: every record carried with its ID, result, classification and fields; every upheld check correction
applied and marked; nothing dropped, merged or renumbered; counts recomputed by script. You re-audit nothing and decide
nothing for the project. A second helper (Round 10) then checks the assembly item by item, and Claude checks it after.

## 1. Inputs (all read-only; pinned by SHA-256 in your prompt) and what you may not read
- The seven writer's drafts AU<k>/A11_AU<k>_..._AUDIT_DRAFT.md and the seven checks AU<k>_CHECK/A11_AU<k>_AUDIT_CHECK.md
  (sections A to I as BRIEF_AUDIT_CHECK_COMMON section 2 describes them; A.2 and B.2 subsections are addenda).
- inputs/assembly/A11_AUDIT_CONSOLIDATED_RESOLUTION_AU1_TO_AU7_REV1_2026-12-16.txt (the RESOLUTION): Claude's decision on
  every check verdict and proposal, accepted by ChatGPT on 16-Dec-2026 as the basis of this assembly. Sections 2 to 12
  govern what you apply (its section 12 is the list); section 13 gives EXPECTED counts only.
- inputs/assembly/A11_AUDIT_RESOLUTION_ANNEX_A_VERDICT_INDEX_2026-12-15.tsv (ANNEX A): one row per Section A verdict row
  of the seven checks (320 main rows, 6 A.2 addenda) and per proposal (14), with Claude's resolution of each.
- inputs/assembly/A11_AUDIT_COVERAGE_KEYS_2026-12-16.txt (the KEYS): one key per manifest line, sections A to H (694).
- inputs/: the direction, the plan REV1, the manifest REV2 and allocation/AU1_ALLOCATION.txt to AU7_ALLOCATION.txt.
- briefs/: BRIEF_AUDIT_COMMON, BRIEF_AUDIT_CHECK_COMMON and the fourteen part briefs (what each part was told).
- /home/user/algocore_system at 5537631, as BRIEF_AUDIT_COMMON section 1 lists, and as the form precedent the approved
  A10 AUDIT and its intent-sources file (doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_
  PLACEMENT_AND_ENTRY_PROTOCOLS/A10_AUDIT_2026-12-09.md and evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md).
- The legacy clone, read-only and static, only to locate a passage that a correction names; a code fact you think wrong
  is an OPEN POINT (section 9), never a change.
- Never read the START_LOG.md, PROGRESS_LOG.md, WORKING_NOTES.md or tools/ of any part or check folder (writer and
  checker logs are never inputs), and never anything under /mnt/, /home/user/a11_audit_lead, /home/user/a11_lead,
  /home/user/a11_audit_plan, /home/user/a11_fieldwork, /home/user/a11_backup_clone or /root.

## 2. Outputs (write only inside /home/user/a11_audit_fieldwork/ASSEMBLY/)
<date> is the IST date of your first START_LOG line, written YYYY-MM-DD.
1. ASSEMBLY/A11_AUDIT_<date>.md — the AUDIT (section 4 of this brief).
2. ASSEMBLY/evidence/A11_AUDIT_INTENT_SOURCES_<date>.md — the intent-sources file (section 6).
3. ASSEMBLY/ASSEMBLY_OPERATIONS.jsonl — every change made to a draft's text (section 3).
4. ASSEMBLY/ASSEMBLY_LEDGER.tsv — what was done with every ANNEX A row and every RESOLUTION item (section 7).
5. ASSEMBLY/START_LOG.md, ASSEMBLY/PROGRESS_LOG.md and your scripts in ASSEMBLY/tools/.

## 3. The method for the part sections (mandatory; Claude's return check reproduces it byte for byte)
AUDIT sections 5 to 11 hold parts AU1 to AU7 (section n = k + 4 for part AU<k>). Each is made BY SCRIPT ONLY, never edited
by hand, in four steps:
(A) Operations. Every change to a draft's text is one line of ASSEMBLY_OPERATIONS.jsonl, a JSON object with the keys
    "op_id" (AU<k>-OP-001 ...), "part" (AU<k>), "target" (record ID, slice key or section), "reference" (the check row
    and the RESOLUTION item, for example "AU3 check A, SB-02; RESOLUTION 2.2"), "kind" (CORRECT, ADD, MOVE, POINTER,
    PLAIN or NOTE), "old" and "new". Rules: "old" occurs EXACTLY ONCE in the ORIGINAL pinned draft, inside its sections
    1 to 9; no two operations of a part overlap; one operation per passage (several changes to one passage go into one
    operation; never edit a passage an earlier operation produced); an addition uses a unique anchor as "old" and puts
    the anchor back in "new". Apply them with your own script to the original draft; the script must stop if any "old"
    does not occur exactly once or two spans overlap.
(B) Intent-source mapping: every local ID AU<k>-IS-nnn and AU<k>C-IS-nnn in the text is replaced, by script, by its
    IS number from the mapping table of the intent-sources file (section 6); IDs the RESOLUTION retires (AU1C-IS-010,
    AU2C-IS-011, AU2C-IS-015) are mapped to "retired" and left as written.
(C) Cut and renumber: keep the draft from its "## 1" heading to the line before its "## 10" heading (the title and status
    lines and draft sections 10 to 12 are not carried as text: section 8 says where their content goes). Each heading
    "## k title", "## k. title", "### k.j title" or "#### k.j.l title" gains one "#" and the prefix "n.", so "## 3. ISSUE
    and UNKNOWN records" in part AU3 becomes "### 7.3 ISSUE and UNKNOWN records" and "### 2.1 Points" becomes
    "#### 7.2.1 Points"; a "##" to "####" heading without a number only gains one "#"; "#####" record headings and all
    other lines are unchanged.
(D) Write the part section as "## n. Part AU<k> — <title>", an optional short paragraph of yours, then the product of
    steps A to C exactly, up to the next "## " heading.
Marking (every CORRECT, ADD, MOVE and POINTER operation's "new" carries one): "(corrected at check: <check reference>)"
with the draft wording kept directly after it as "Draft wording: «...»" (inline in a table row or heading); "(added at
check: <reference>)"; "(result changed at check: <reference>; RESOLUTION 2.n)"; "(corrected at resolution: RESOLUTION
<item>)" for a change Claude's resolution makes without a check row (for example 3.3 GT-18 and B-023, 7.1, 7.2). PLAIN
operations replace working references by plain words (D-17; plan 7.7): an absolute machine path, a brief, prompt, log or
working-notes file name ("the part's start log", "the writer's brief"); they change nothing else. NOTE operations add the
markers of section 9.
Results that change (RESOLUTION 2 and 8.6) keep their IDs and move to the place of their new result: an ISSUE or UNKNOWN
record is a "##### <ID> — <subject> (<result note>)" block in n.3; a MATCH record is a row of an n.4 table or, where it
needs its block form (SB-02 and the like), a block in n.4 whose "Result and classification" field begins with MATCH.
FP-36 becomes a block in n.3. The 13 adopted proposals are added in full form under their proposed IDs (RESOLUTION 4),
in n.3 or n.4 by result, as a block headed "##### <ID> — <subject> (<result note>) (added at check: AU<k> check C,
proposed <ID>; RESOLUTION 4)" (the ID without "proposed"; the dash is "—") or as an n.4 row; FP-41 is not a record
(its evidence goes into LC-05; the ID is retired and never reused).
Every block keeps the field "Result and classification:" with the result as its first word (ISSUE, UNKNOWN or MATCH).

## 4. The AUDIT (headings exactly as below; A10's AUDIT is the form precedent)
Header lines: title "# A11 — AUDIT: Position management, protection and trade exits"; Status (WORKING DRAFT: assembled in
AUDIT Round 9 by a read-only helper; not yet checked (Round 10); Claude's independent check not yet made; not
committed; not approved); Date (<date>); Purpose and scope; Source (baselines 970aabf and 5537631, read-only, the four
D-07 exclusions); Related documents.
- ## 1. Purpose, scope, exclusions and boundaries; baseline; method; results and the KNOWN DEFECT rule; record fields and
  IDs (1.1 purpose; 1.2 scope; 1.3 exclusions and boundaries; 1.4 baseline; 1.5 method, the assembly included, stated as
  this brief's section 3 does; 1.6 results, labels and the KNOWN DEFECT rule with the A09 readings (RESOLUTION 0.5, 8.3);
  1.7 record fields, IDs and conventions (short names; the markers); 1.8 points for ChatGPT's review (RESOLUTION Q3 and
  Q5 items: LC-25 flagged; GT-51's INTERPRETATION; GT-18 contested); 1.9 runtime evidence limit; 1.10 security;
  1.11 fieldwork process deviations: Rounds 1 to 8, as RESOLUTION section 11 states them with its preventive control;
  then the subheading "Round 9 preparation (Claude, before the assembler run)" with exactly these two entries, in this
  wording (they are facts given to you here; you add nothing to them and do not look for them elsewhere):
  "C-8, about 09:15 IST 16-Dec-2026: Claude ran an empty `python3 -` (python from standard input). It waited for input
  and was stopped by its task id before any code ran; the rest of that command did not run. It is the same slip as
  C-1, C-4, C-6 and C-7, so the written control (a) to (c) of RESOLUTION section 11 did not prevent it."
  "C-9, about 09:05 to 09:15 IST 16-Dec-2026: four of Claude's commands wrote a Python script by here-document and ran
  it with `python3 -I -B <file>.py` in the same command; three of those scripts were placed under /tmp, not in a tools/
  folder. This breaches control (b) of RESOLUTION section 11 and, for the three, control (a)."
  and then the line "Round 9 assembler run and Round 10: to be completed by Claude").
- ## 2. Audit coverage matrix (2.1 by part; 2.2 the 197 points; 2.3 the 18 UNKNOWN items and the part-level H34 lists;
  2.4 the 169 inherited items; 2.5 the 29 Open Issues Register entries (25 "stays as recorded", 4 "reference only");
  2.6 the 140 functions; 2.7 the 38 FH rows with their branches; 2.8 the STUDY areas and flows; 2.9 section 19 lines;
  2.10 the eight focused questions). Row form in 2.2 to 2.9: the FIRST cell of each row is exactly one key of the KEYS
  file (A-001, B-001, C-01, D-U-01, E-001, FH-01, G-01, H-1 ...), every key in exactly one row, no other cell empty; the
  other cells give the disposition and the record ID(s) or outcome as the checked parts state them (with the check's
  correction), for example "pointer to LC-05", "not applicable: <evidence>", "reference only", "cited only (D-49, D-52
  D1): <citing record>", "allocation note", "OPEN FOR RAMA, preserved".
- ## 3. Intended-behaviour sources and conflicts (summary; counts; the family coverage; pointer to the evidence file).
- ## 4. Inherited items and the register entries (4.1 the 169 items, A11's side, by part, original topic, ID, owner,
  classification, status and treatment quoted unchanged; 4.2 the Open Issues Register entries; 4.3 what stays as recorded).
- ## 5. to ## 11. Parts AU1 to AU7 (section 3 of this brief).
- ## 12. The three items OPEN FOR RAMA and the audit work that depends on them (12.1 P7-S129, P7-S130, P7-S132 as STUDY
  19.1 states them, unchanged; 12.2 records whose result turns on one, by clause; 12.3 records that audit facts the item
  names, the result not turning on it (RESOLUTION 8.1, 9.1); 12.4 P7-S131 answered and the allocation notes P7-S119 to
  P7-S128, P4-S191, P4-S193 and P5-S121, carried unchanged). Nothing is answered, relabelled or narrowed.
- ## 13. Cross-topic handoffs and records observations (13.1 handoffs by owner topic, from each part's n.5; 13.2 records
  observations, not counted: each part's draft section 11 with its check's corrections and section I, and RESOLUTION
  section 10).
- ## 14. Counts (by your script from the assembled sections; section 10 of this brief).
- ## 15. Coverage gaps, the independent check and points (15.1 coverage gaps, and every scope note of the drafts' section
  12 with its outcome (check section H, RESOLUTION item) or "open"; 15.2 "Claude's independent check: not yet made (after
  Round 10)"; 15.3 points for ChatGPT's review; 15.4 the assembler's list of conflicts and open points, one table row
  each: # | kind | subject | places | the readings in short | "open").
- ## 16. Evidence index (the STUDY and its nine evidence files; the intent-sources file; the baselines).
Draft questions for Rama stay in each part's n.8 (with RESOLUTION 9.2's additions: SB-46's confirmation question); none
is asked. AU7's draft section 1.1 chronology is corrected as RESOLUTION 12 item 6 states (a CORRECT operation).

## 5. What you apply, and in what order of authority
1. The RESOLUTION (sections 2 to 12) and ANNEX A govern: "UPHELD as the check states it" and "ACCEPTED (CONFIRMED)" mean
   the check's verdict row (and its A.2/B.2 addendum, which supersedes the earlier row) is applied as written; "NOT
   UPHELD" means the writer's text stays for that point; a partial uphold applies exactly the part the RESOLUTION names.
2. The check's own text gives the content of a correction (the corrected fact, line, quote, label or field). Where the
   check, the RESOLUTION and the draft cannot be reconciled without a judgement, do not choose: carry the writer's text
   for that point, add the CONFLICT marker (section 9) and a 15.4 row, and mark the ledger row CONFLICT.
3. Slice-line corrections (check section B) are applied to the part's n.2 rows; E-ID and FH outcomes as the check
   corrects them; the parts' sections 5 to 9 as the check's section F corrects them; sources the checks add (section D)
   enter the intent-sources file and, where a record cites them, the record's text. Each part's n.6 totals are brought
   to the assembled records by CORRECT operations marked "(corrected at resolution: RESOLUTION 13; recomputed at
   assembly)", the writer's figures kept as draft wording.
4. Pointers: GT-22 to LC-25, FP-16 to LC-05, GT-48's pointer line, AU7 to XF-60 (RESOLUTION 12 item 2); a pointer names
   the real record ID.
5. One finding, one count; no merging of records; no renumbering; no new record other than the 13 adopted proposals.

## 6. The intent-sources file (A10's file is the form precedent)
Sections: 1 scope and method; 2 sources by part (2.1 cited by two or more parts; 2.2 to 2.8 AU1 to AU7; 2.9 sources
first found at the checks), one row per source: IS-nnn | kind | file:lines, key, record or decision | date | what it
states (quoted) | label | parts and records citing it; 3 conflicts between sources (IC-nnn), none chosen; 4 Rama's
recorded intent (RS-nn); 5 coverage of the Document 04 section 5.1 families across the seven parts; 6 "Local
intent-source IDs and IS numbers": one table row per local ID found in any draft or check, "| <local ID> | <IS-nnn or
retired> |", every local ID once; two local IDs share an IS number only where they cite the same passage. IS numbers
run from IS-001 without gaps.

## 7. The ledger (ASSEMBLY_LEDGER.tsv; tab-separated; first line exactly the header)
part	id	row	claude_resolution	status	op_ids	audit_place	note
One row for every ANNEX A row, in ANNEX A order, with part, id and row as ANNEX A gives them and claude_resolution
copied; then one row per numbered item of RESOLUTION sections 2 to 12 with part "RES" and id the item number (for
example "3.3", "7.1", "8.6", "11"). status: DONE (applied; or nothing to apply, such as CONFIRMED or NOT UPHELD), NOT
APPLICABLE (with the reason in note) or CONFLICT (section 9). op_ids lists the operations (or "-"); audit_place names the
AUDIT section(s).

## 8. Where the drafts' sections 10 to 12 and other material go
Draft section 10 (records depending on P7-S129, S130, S132) feeds AUDIT section 12 with the RESOLUTION 9.1 list and rule
8.1; draft section 11 feeds 13.2; draft section 12 (scope notes for Claude) feeds 15.1 with each note's outcome. The
"Depends on" field of each record is corrected by operation where the RESOLUTION says so (rule 8.1 wording).

## 9. Conflicts, open points and stop conditions
- Markers in the text: "(CONFLICT, to be resolved at Claude's independent check, section 15.2)" where two parts or a part
  and the RESOLUTION count or state one finding differently; "(POINT FOR CLAUDE, to be resolved at Claude's independent
  check, section 15.2)" where applying a correction needs a judgement. Each has a 15.4 row and a CONFLICT ledger row.
  None is resolved by you; a material deviation from this brief's method is also an OPEN POINT in 15.4.
- STOP (log it, back up once unless a tool pin differs, hand back): a pinned file or a start check differs; an input is
  missing or unreadable; a backup still fails after BRIEF_AUDIT_COMMON section 8's steps; your context was compacted
  (your prompt's rule); a step would need you to write outside ASSEMBLY/, edit any input, answer an OPEN FOR RAMA item,
  change a result or classification the RESOLUTION does not change, or contact anything outside the two repositories.
- NOT a stop: an operation's "old" not found exactly once (find the exact passage or record a CONFLICT); a count that
  differs from RESOLUTION section 13 (report it, never adjust a record to fit).

## 10. Counts (AUDIT section 14; by your own script over the assembled AUDIT; never copied from the RESOLUTION)
Records by result per part and overall (blocks in n.3 and n.4 by their result field; rows of n.4 tables); IDs not counted
(FP-41 retired); KNOWN DEFECT given, contested (with IDs) and considered, not given, per part; severity words ("latent",
"minor") per part; coverage-matrix keys per manifest section with their outcome kinds; E-IDs and FH rows/branches with an
outcome; IS, IC and RS numbers; operations per part and kind; ledger statuses. Then a table "recomputed against the
RESOLUTION's expected counts (section 13)", every difference explained or listed in 15.4. Expected totals are not proof.

## 11. Saving, logs and hand-back
As BRIEF_AUDIT_COMMON section 8, in ASSEMBLY/: save, log and back up after each part section, each other AUDIT section,
the intent-sources file and the ledger, and at least every 15 minutes (more than 15 minutes between saves is a recorded
deviation); a part section is saved only once its operations, mapping and script output are saved. Write your scripts in
ASSEMBLY/tools/ and run them only as `python3 -I -B /home/user/a11_audit_fieldwork/ASSEMBLY/tools/<script>.py <args>`.
Hand-back: files written with their SHA-256; operations per part and kind; ledger statuses; records by result per part
(your script); coverage keys with a row; IS numbers; CONFLICT and OPEN POINT rows; deviations; your clone checks at the
end; the last "SAVED AND VERIFIED" line.
