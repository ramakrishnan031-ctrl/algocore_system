STATUS: DONE (16-Dec-2026 19:36 IST)

Method. ASSEMBLY/START_LOG.md (520 lines) and ASSEMBLY/PROGRESS_LOG.md (87 lines) read in full for the provenance of the run only (BRIEF_AUDIT_ASSEMBLY_CHECK section 1), and by this checker's tools/j_gaps.py (backup lines, gaps, steps without their own backup, any line naming a git grep, an exclusion, D-07 or the legacy clone). Progress-log lines are cited "PL Ln", start-log lines "SL Ln". The stale intent-sources hash in the progress log (12:54 line) is N-4 and not a finding. Verdict per item: CONFIRMED, or the AC number.

J.1 Save times and gaps.

| item | verdict | note |
|---|---|---|
| Backups logged | CONFIRMED | 32 "SAVED AND VERIFIED" lines (PL L2 10:22 to PL L87 12:54) and 2 FAIL lines (PL L20 11:03, PL L54 12:07), each FAIL followed by a SAVED rerun in the same minute (PL L21, PL L55). |
| Gaps between saved backups | CONFIRMED | Largest 13 minutes (PL L68 12:29 to PL L77 12:42); then 10 minutes (PL L21 11:03 to PL L25 11:13); every other gap 2 to 8 minutes; no gap over 15 minutes, so no gap deviation under BRIEF_AUDIT_ASSEMBLY section 11. |
| Backup after each part section, each other AUDIT section, the intent-sources file and the ledger | CORRECTED (AC-032) | Sections 5, 7, 8, 9, 10, 11, the intent-sources file, sections 2 and 4, 12, 13 and 15, header and 1, 15 and 16 each have a backup named for them (PL L11, L27, L30, L39, L43, L55, L57, L64, L66, L68, L81, L84). Without a backup of their own: part AU7 rebuilt with AU7-OP-083 (PL L69, 12:29), section 3 (PL L70, 12:30), the ledger (PL L72, 12:34), sections 2 and 4 rebuilt (PL L74, 12:36), section 14 (PL L75, 12:38) and sections 13 and 15 regenerated at 12:38 (logged only inside PL L76): all first backed up by the stop backup of 12:42 (PL L77); PL L76 records that a 12:38 backup "is reported in my reconstructed context but no result line for it is in this log, so it is not counted as saved". Part AU2's section (PL L18, 11:00) was backed up at 11:03 by the backup named "assembler AU3 spec in progress" after a FAIL (PL L20-L21). The backup of about 11:05 (ccc76939...) has no result line; it is named only in the 11:08 compaction line (PL L23: "SAVED line not logged separately"; "whether the 11:05 backup holds them is not verified"). No 15.4 row records these. |

J.2 The six compaction stops and resumes.

| # | compaction (PL) | last saved point as logged | stop backup | resume (PL) and its backup | start-log block (60 pins, checks (i) to (v)) | verdict |
|---|---|---|---|---|---|---|
| 1 | 10:45 (L12) | section 5 (AU1) done, AU1-OP-081, backup cddd9873 at 10:42 | none logged | 10:49 (L13); L14 e912e59a | SL L66-L130, 10:49: 60 MATCH, 5 MATCH | CONFIRMED (stop backup: AC-018) |
| 2 | 11:08 (L23) | section 6 (AU2) done and AU3 spec in progress; last backup ccc76939 at 11:05 (no result line) | none logged | 11:13 (L24); L25 4fa8aaf0 | SL L131-L195, 11:12: 60, 5 MATCH | CONFIRMED (stop backup: AC-018; 11:05 line: AC-032) |
| 3 | 11:29 (L31) | section 8 (AU4) done, AU4-OP-056, backup 8f2d8b3e at 11:26 | none logged | 11:34 (L32); L33 a6b8ad73 | SL L196-L260, 11:33 and 11:34: 60, 5 MATCH | CONFIRMED (stop backup: AC-018) |
| 4 | 11:51 (L45) | section 10 (AU6) done, AU6-OP-047, backup 53ed0a16 at 11:49 | L46 11:52, 28c43eb3 | 11:56 (L47); L48 5f6ae87b | SL L261-L325, 11:55: 60, 5 MATCH | CONFIRMED |
| 5 | 12:14 (L59) | section 11 (AU7) done and the intent-sources file, backup 13535ce8 at 12:10 | L60 12:14, 46b95046 | 12:18 (L61); L62 205b525f | SL L326-L390, 12:18: 60, 5 MATCH | CONFIRMED |
| 6 | 12:41 (L76) | section 14 inserted at 12:38; last logged backup eb9c0eda at 12:29 | L77 12:42, 370ffeb0 | 12:46 (L78); L79 20c39095 | SL L391-L455, 12:46: 60, 5 MATCH | CONFIRMED (unsaved steps: AC-032) |

Each compaction line names the last saved point, the checks repeated since (none; at 12:41 the backup tool pin only) and the work after the last save, as the prompt's rule asks; each resume line repeats them and every resume ran its own backup. The end block SL L456-L520 (12:54) has 60 and 5 MATCH (section A.2).

J.3 A-1 to A-5 and the two failed backups.

| item | log | 15.4 row | verdict | note |
|---|---|---|---|---|
| A-1 | PL L8, 10:38 | 10 | CONFIRMED | Empty `python3 -` at the head of a command; refused before it ran; "Same slip as C-1, C-4, C-6 to C-8". |
| A-2 | PL L9, 10:42 | 11 | CONFIRMED | sed piped to rev hung; stopped by its task id; nothing written. |
| A-3 | PL L28, 11:21 | 11 | CONFIRMED | Again piped through rev, hung, stopped; the harness kept its output in its own task folder under /tmp, not written by the command. |
| A-4 | PL L58, logged 12:14 ("after the 12:10 IST backup") | 12 | CONFIRMED | Empty `python3 -` placeholder refused; nothing ran; the command's file writes did not happen; "about 12:12 IST" lies between 12:10 and 12:14. |
| A-5 | PL L73, 12:35 | 15 | CONFIRMED | Stray `python3 -I -B -c` with no code; whole command refused. |
| Failed backup 1 | PL L20-L21, 11:03 | 14 | CONFIRMED | Identifier scan on the JSON escape before the baseline commit id in AU3-OP-016 (the assembler's own files); fixed in its tools/opsbuild.py; rerun SAVED AND VERIFIED (602e1152). |
| Failed backup 2 | PL L54-L55, 12:07 | 14 | CONFIRMED | Identifier scan on AU7's renumbered four-part heading numbers; five NOTE operations (row 4); rerun SAVED AND VERIFIED (33675e2c). |
| Six compactions | PL L12 to L79 | 13 | CORRECTED (AC-018) | Times, resumes and repeated checks right; "each followed by a stop, a backup" does not hold for the first three (no stop backup logged). |

J.4 Whether 15.4 rows 10 to 15 state them correctly: rows 10, 11, 12, 14 and 15 CONFIRMED; row 13 CORRECTED (AC-018); section E rows R-10 to R-15 give the same verdicts.

J.5 Deviations or limitations the AUDIT does not record.

| item | verdict | note |
|---|---|---|
| Backups not run or not logged after each step (J.1 third row) | CORRECTED (AC-032) | Not in 15.4 or elsewhere in the AUDIT; for Claude's completion of 1.11 ("Round 9 assembler run and Round 10: to be completed by Claude") or a 15.4 row. |
| The D-07 exclusions in the assembler's legacy searches | CONFIRMED as UNKNOWN / NOT ESTABLISHED | Neither log shows a command on the legacy clone: no "git grep", no exclusion, no legacy path or commit in either log (tools/j_gaps.py: 0 lines; the two "grep" mentions, PL L8 and L73, are greps of the assembler's own tools, which did not run). Whether the assembler searched the legacy clone at all, and whether each search carried the four exclusions, is UNKNOWN / NOT ESTABLISHED; the AUDIT states the four exclusions as its method (L6, 1.10). No excluded file was opened by this checker to test it. |
| Writes outside ASSEMBLY/ | CONFIRMED | The logs record none by the assembler; A-3's harness copy under /tmp is recorded in row 11. |
| The final log line | CONFIRMED | PL L87 says it is "the only text written after that backup"; it does not bear on the AUDIT. |
| Changes after the run | CONFIRMED | The F-1 correction (Claude, 16-Dec-2026 14:04 IST) is outside the assembler's logs; its result is checked in sections G and H.10 (the pinned files are the corrected versions). Claude's own deviations from C-10 onward are not in 1.11 by design (BRIEF_AUDIT_ASSEMBLY_CHECK section 2), not a finding. |

J.6 Summary. 22 rows: CONFIRMED 19 (one as UNKNOWN / NOT ESTABLISHED), CORRECTED 3 (AC-018 once, AC-032 twice); new finding AC-032.
