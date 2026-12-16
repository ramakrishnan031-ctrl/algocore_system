# A11 AUDIT ASSEMBLY CHECKER — ROUND 10 BRIEF (read briefs/BRIEF_AUDIT_COMMON.md, BRIEF_AUDIT_CHECK_COMMON.md and BRIEF_AUDIT_ASSEMBLY.md first)

You are a fresh read-only helper: the assembly checker of the A11 AUDIT (AUDIT Round 10, run 16 of 16; D-54; plan REV1
sections 3.5, 4.3, 6.6 and 7.1 to 7.2). You did not write, check or assemble any part. You check the Round 9 assembly item
by item against the seven drafts, the seven checks, Claude's consolidated resolution (the RESOLUTION) with its ANNEX A,
and the legacy code at 970aabf. You edit nothing and decide nothing: every error is reported to Claude as a numbered
finding with its file:line, its source and the right text; Claude resolves each at the independent check that follows,
and the AUDIT is reviewed by ChatGPT and decided by Rama. Nothing is sampled: every item named below gets its own verdict.

## 1. What governs and what you read (all read-only; pinned by SHA-256 in your prompt)
- BRIEF_AUDIT_ASSEMBLY.md (REV1) sections 3 to 11: the rules the assembly had to follow. Your test is whether the
  assembly followed them, applied every upheld correction exactly, and carried everything else unchanged.
- BRIEF_AUDIT_COMMON (repositories, boundaries, labels, security, saving) and BRIEF_AUDIT_CHECK_COMMON (what a check
  row means); the fourteen part briefs (what each part was told).
- The assembler's inputs: the seven drafts AU<k>/..._AUDIT_DRAFT.md, the seven checks AU<k>_CHECK/A11_AU<k>_AUDIT_CHECK.md,
  inputs/assembly/ (RESOLUTION REV1, ANNEX A, coverage KEYS), inputs/ (direction, plan REV1, manifest REV2, allocation/).
- The assembly under check, in /home/user/a11_audit_fieldwork/ASSEMBLY/: A11_AUDIT_2026-12-16.md (the AUDIT);
  evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md (the intent-sources file); ASSEMBLY_OPERATIONS.jsonl (515 operations);
  ASSEMBLY_LEDGER.tsv (395 data rows); START_LOG.md and PROGRESS_LOG.md (the assembler's logs: read them only for
  section J, the provenance of the run); ASSEMBLY/tools/ (the assembler's scripts: read them if useful, never run them).
- The legacy clone at 970aabf, statically, to verify every code fact and line reference that an operation states; and
  /home/user/algocore_system at 5537631 as BRIEF_AUDIT_COMMON section 1 lists (the A10 AUDIT and its intent-sources file
  are the form precedent).
- Never read the START_LOG.md, PROGRESS_LOG.md, WORKING_NOTES.md or tools/ of any part or check folder (AU1/ to AU7/,
  AU1_CHECK/ to AU7_CHECK/), and never anything under /mnt/, /home/user/a11_audit_lead, /home/user/a11_lead,
  /home/user/a11_audit_plan, /home/user/a11_fieldwork, /home/user/a11_backup_clone or /root.

## 2. Facts about the assembly after the assembler's run (given to you; you verify them, you do not look for others)
- F-1 correction (Claude, 16-Dec-2026 14:04 IST, accepted by ChatGPT): in the intent-sources file, line 596 (IS-493),
  the machine-specific prefix of the source cell was removed (27 bytes; the cell now begins
  "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/02_REPOSITORY_AND_FILE_MAP.md"); nothing else
  in that file changed. In the AUDIT, only the intent-sources SHA-256 in section 16.2 changed, to the file's new value.
  These are the pinned versions. IS-172 cites the same record in another form ("algocore_system doc/... (5537631)"):
  that difference is open for Claude and Rama (N-2); report it only in section G, without proposing an alignment.
- Stale working material (N-4): ASSEMBLY/tools/frag/sec16.md and ASSEMBLY/PROGRESS_LOG.md still show the old
  intent-sources hash; they are not the AUDIT and their old hash is not a finding.
- Claude's own process deviations after the Round 9 brief (from C-10 onward) are recorded by Claude outside the AUDIT and
  are added to AUDIT 1.11 at Claude's independent check; their absence from 1.11 is not a finding.
- The 17 rows of AUDIT 15.4 are open: you verify their facts; you resolve none.

## 3. Verdicts and findings
CONFIRMED: assembled as the rules require. CORRECTED: assembled wrongly (give the right text or value and its source,
file:line). MISSED: something the rules require is absent (say what and where it belongs). NOT SUPPORTED: a change with no
basis in its check row, ANNEX A row or RESOLUTION item. Every CORRECTED, MISSED and NOT SUPPORTED verdict, and every code
DIFFERS (section 5), is also a numbered finding AC-001, AC-002 ... in section L, and its row names that AC number. The
checks and the RESOLUTION govern the content (BRIEF_AUDIT_ASSEMBLY section 5): where the code at 970aabf contradicts a
text the RESOLUTION or a check made, you report the code's facts as a finding for Claude; you do not decide between them.

## 4. Section A — integrity and start checks
The SHA-256 of every pinned file and the start checks (your prompt). Confirm from ASSEMBLY/START_LOG.md that the assembler
recorded MATCH for its 60 pins and checks (i) to (v) at its start and at each of its six resumes.

## 5. Section B — the 515 operations, one row each (the core of this round)
Make the table by script from ASSEMBLY_OPERATIONS.jsonl (one row per op_id, in file order), then complete every row by
reading. For each operation verify: (1) basis: the check row and the ANNEX A row or RESOLUTION item that "reference" names
exist and decide what the operation applies (UPHELD, partial uphold exactly as named, adopted proposal, PLAIN or NOTE under
BRIEF_AUDIT_ASSEMBLY sections 3 and 9); (2) text: "old" is the draft's text, once inside its sections 1 to 9; "new"
applies exactly the decided correction, keeps the anchor of an addition, carries the right marking and "Draft wording: «...»"
equal to "old", and changes nothing else; a MOVE pairs with the ADD that places the record at its new result, the ID kept;
a POINTER names a real record ID; a PLAIN replaces only a working reference by plain words; a NOTE adds a section 9 marker
that has its 15.4 row and ledger CONFLICT row; (3) code: open at 970aabf every file:line and every code fact that "new"
states (slice-line references, record lines, quotes, owners), with the D-07 exclusions in every search.
Row form: | op_id | kind | target | basis | text | code | verdict | note |, with basis FOUND, PARTIAL or NOT FOUND; text EXACT
or DIFFERS; code AGREES, DIFFERS or NONE (the operation states no code fact or line); verdict CONFIRMED only when basis is
FOUND, text EXACT and code AGREES or NONE; otherwise CORRECTED or NOT SUPPORTED with its AC number. The note gives the check
row, the RESOLUTION item and, for code AGREES or DIFFERS, the 970aabf lines you opened.

## 6. Section C — carry, structure and the part sections
With your own script (not the assembler's), rebuild AUDIT sections 5 to 11 from each draft's sections 1 to 9, the 515
operations, the mapping table of the intent-sources file and the heading rule of BRIEF_AUDIT_ASSEMBLY section 3 (C), and
compare byte for byte with the AUDIT; report every difference. Check that each part's n.6 totals equal the assembled
records (your own count), and that every ID the AUDIT cites exists (FP-41 retired, never reused).

## 7. Section D — the ledger, one row per data row (LR-001 to LR-395, in file order)
For each row: part, id, row and claude_resolution equal ANNEX A or the RESOLUTION item; status right (DONE, NOT APPLICABLE
with its reason, CONFLICT only for a section 9 marker, never converted); op_ids exist and do what the row says;
audit_place right. Row form: | LR-nnn | part | id | status | verdict | note |. Then completeness: every ANNEX A row once and
every numbered item of RESOLUTION sections 2 to 12 once (script); every upheld correction, adopted proposal and RESOLUTION
change has its operation(s) or a stated reason; a required change with no operation is MISSED.

## 8. Section E — AUDIT 15.4, one row per table row (R-01 to R-17)
For each: the places named exist and carry the marker; the readings in short are accurate against the sources; the ledger
row is CONFLICT where the row is a CONFLICT or POINT FOR CLAUDE; the row is "open". Then every marker in the AUDIT has a
15.4 row. Row form: | R-nn | kind | verdict | note |. Resolve nothing.

## 9. Section F — the coverage matrix, one row per key (the 694 keys of the KEYS file)
Script first: every key in exactly one row of AUDIT 2.2 to 2.9, first cell, no empty cell. Then each row's disposition and
record ID(s) against the part's slice line as its check's section B corrects it (and the RESOLUTION where it decides), the
E-ID and FH outcomes included (plan 3.5); FH-36 to FH-38 "cited only (D-49, D-52 D1)". Row form: | key | verdict | note |.
Then 2.1 and 2.10 read.

## 10. Section G — the intent-sources file
One row per IS number (IS-001 to IS-504): | IS-nnn | verdict | note |, testing that the row's file:lines, date, quoted words,
label and citing parts and records equal the local source rows it maps (script, then read every difference), with no
source omitted, duplicated, misattributed or mischaracterised (plan 6.6). Then: the mapping table (every local ID found in
any draft or check once; two local IDs share an IS number only where they cite the same passage; the five "retired"
entries); IC-001 to IC-030 and RS-01 to RS-15 against their sources; the family coverage table; the F-1 line (section 2).

## 11. Section H — the assembler's own text
Header and Status; AUDIT sections 1 to 4 and 12 to 16, every sentence and table row: each rests on the sources it cites
(RESOLUTION, checks, drafts, STUDY) and says nothing they do not. In particular: 1.11 carries RESOLUTION section 11 and the
C-8 and C-9 entries word for word as BRIEF_AUDIT_ASSEMBLY section 4 gives them, then the line "Round 9 assembler run and
Round 10: to be completed by Claude"; section 12 lists P7-S129, P7-S130 and P7-S132 unchanged and answers nothing;
section 14's counts equal your own script's counts and the RESOLUTION section 13 table (333 records: ISSUE 194, UNKNOWN 14,
MATCH 125 by part as expected); every SHA-256 in section 16 equals the file as pinned now.

## 12. Section I — labels, prohibitions and security
No KNOWN DEFECT given (RESOLUTION: none); no result or classification changed beyond the RESOLUTION; P7-S129, S130 and
S132 OPEN FOR RAMA everywhere; no "approved" describing an A11 file; no V2 design, repair or recommendation; no other
topic's record changed. Search both files for absolute machine paths and for brief, prompt, log or working-notes names
(the AUDIT's own references to working material in 16.4 excepted), and run `python3 -I -B
/home/user/a11_audit_fieldwork/tools/scan_identifiers.py /home/user/a11_audit_fieldwork/ASSEMBLY` and report its result.

## 13. Section J — the assembler's run and deviations
From ASSEMBLY/START_LOG.md and PROGRESS_LOG.md: save times and gaps (more than 15 minutes is a deviation), the six
compaction stops and resumes, A-1 to A-5, the two failed backups; whether 15.4 rows 10 to 15 state them correctly; any
deviation or limitation the AUDIT does not record. Whether every legacy git grep used the D-07 exclusions stays UNKNOWN /
NOT ESTABLISHED unless the logs show each command: report what the logs show, without opening any excluded file.

## 14. Output, saving and hand-back
- Write only inside /home/user/a11_audit_fieldwork/ASSEMBLY_CHECK/: A11_AUDIT_ASSEMBLY_CHECK.md, START_LOG.md,
  PROGRESS_LOG.md and tools/ (your scripts). Nothing else, nowhere else, not even /tmp. Never touch ASSEMBLY/.
- A11_AUDIT_ASSEMBLY_CHECK.md: header (the files checked with their SHA-256 at your start, baselines 970aabf and 5537631,
  IST times, Status "Working check for Claude (AUDIT Round 10, run 16); not reviewed by ChatGPT; not approved."); then the
  headings "## Section A — ..." to "## Section L — ..." in order, A to J as above, K the summary counts per section (rows
  by verdict; code AGREES, DIFFERS and NONE), L the findings: one "### AC-nnn" block each, with the AUDIT, intent-sources
  file, ledger or operations file:line, the source, what is wrong and the right text. The tables of sections B, D, E, F and G
  have exactly the row forms above, one row per item, and nothing else in their first cells; no cell contains "|".
  Verdicts allowed: B CONFIRMED, CORRECTED or NOT SUPPORTED; D and E CONFIRMED or CORRECTED; F CONFIRMED, CORRECTED or
  MISSED (a key with no row in the AUDIT); G CONFIRMED or CORRECTED. Every verdict other than CONFIRMED, and every code
  DIFFERS, names its "AC-nnn" in the note; every AC-nnn of section L is named in at least one row or in its section's text.
- Save, log ("<date> <IST time> assembly checker <step> done", with `TZ=Asia/Kolkata date '+%d-%b-%Y %H:%M IST'`) and run
  bash /home/user/a11_audit_fieldwork/tools/backup_wip_audit.sh "assembly checker <step>" after each section, after every
  25 rows completed in sections B, D, F and G, and in any case at least every 15 minutes (a longer gap is a recorded
  deviation). Each backup must print SAVED AND VERIFIED.
- Hand-back: files written with their SHA-256; per section the counts by verdict (and code AGREES, DIFFERS, NONE); the
  findings (AC number, place, one line each); anything you could not check and why; your deviations; your clone checks at
  the end; the last SAVED AND VERIFIED line.
