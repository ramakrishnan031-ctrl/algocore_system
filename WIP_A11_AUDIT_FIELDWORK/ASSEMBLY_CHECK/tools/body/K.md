STATUS: DONE (16-Dec-2026 19:39 IST)

K.1 Rows by verdict, per section (tools/k_counts.py over this file; sections H to J as their own summaries state them).

| section | items | CONFIRMED | CORRECTED | MISSED | NOT SUPPORTED | findings named |
|---|---|---|---|---|---|---|
| A | A.1 to A.4 (start checks; the assembler's 8 log blocks) | all | 0 | 0 | 0 | none |
| B | 515 operations | 498 | 17 | - | 0 | AC-001 to AC-012 |
| C | C.1 (7 parts, byte-equal), C.2, C.3 (8 rows), C.4 | all rows; C.4 with one exception | - | - | - | AC-001, AC-013 (the limit of C.1's equality for ranges: AC-026) |
| D | 395 ledger rows | 386 | 9 | - | - | AC-014, AC-015, AC-016 |
| E | 17 rows of 15.4 | 15 | 2 | - | - | AC-017, AC-018 |
| F | 694 keys | 687 | 7 | 0 | - | AC-013, AC-019 |
| G | 504 IS rows (and the mapping, IC, RS, families, F-1) | 375 | 129 | - | - | AC-020 to AC-026 |
| H | 97 rows | 90 | 7 | - | - | AC-016, AC-027 to AC-031 |
| I | 12 rows | 12 | 0 | - | - | AC-031 (named) |
| J | 22 rows | 19 (one as UNKNOWN / NOT ESTABLISHED) | 3 | - | - | AC-018, AC-032 |

Section B columns: basis FOUND 515, PARTIAL 0, NOT FOUND 0; text EXACT 503, DIFFERS 12; code AGREES 290, DIFFERS 5 (AU1-OP-049 AC-005, AU2-OP-041 AC-006, AU3-OP-021 AC-008, AU3-OP-034 AC-009, AU5-OP-038 AC-011: each a code fact the check wrote and the assembly applied as written), NONE 220; kinds ADD 182, CORRECT 255, MOVE 4, NOTE 6, PLAIN 62, POINTER 6.

K.2 Form of the tables (tools/k_counts.py): in sections B, D, E, F and G every row has exactly the cells of its row form (8, 6, 4, 3, 3), its first cell is the item (AU<k>-OP-nnn, LR-nnn, R-nn, the key, IS-nnn) with no other first cell and no duplicate, its verdict is one the brief allows, and every verdict other than CONFIRMED and every code DIFFERS names its AC number; the row counts are 515, 395, 17, 694 and 504. Every finding AC-001 to AC-032 is named in at least one row or section text, and no AC number is named that section L lacks. One form correction to this checker's own saved row E R-07 (a quoted pipe character written as words, 16-Dec-2026 19:38 IST; nothing else changed).

K.3 The findings (32; section L), in short.

| AC | kind | where | in short |
|---|---|---|---|
| AC-001 | method | operations (B, C) | six "old" strings unique only within draft sections 1 to 9; product unaffected |
| AC-002 | marking | 5.3 FP-19 | ADD carries a lead-in, not "(added at check: ...)" |
| AC-003 | content | 5.3 FP-36 | Cross-reference adds FP-21 and FP-22 without basis |
| AC-004 | marking | four MOVE operations | empty "new"; no mark at the old place |
| AC-005 | code DIFFERS | 5.5 row AU2 | the TGT retry calls `is_active()` (default "entry"), not `is_active("exit")` |
| AC-006 | code DIFFERS | 6.3 RQ-21; IS row of AU2C-IS-007 | system_audit quote at L112-114, not L111-113 |
| AC-007 | marking | three CORRECT operations | no "Draft wording"; one marked "added" twice |
| AC-008 | code DIFFERS | 7.3 SB-12 | the CRITICAL words at STM L879, not L878 |
| AC-009 | code DIFFERS | 7.3 SB-33 | legacy line references miss the quoted words |
| AC-010 | wording | AU4-OP-007, AU5-OP-008 | corrected words depart from the check's |
| AC-011 | code DIFFERS | 9.4 GT-48 pointer | `return 3` at main.py L3465, outside L3458-3464 |
| AC-012 | content | 10.4 SH-28 | the check's middle clause on A03 Q-22 not carried |
| AC-013 | coverage cell | 2.2 A-034 | names the retired FP-41 as a record |
| AC-014 | ledger | LR-351 | op_ids list RESOLUTION 6 (AU4) operations and miss five LC-25 operations |
| AC-015 | ledger | LR-381 | audit_place omits section 8.2 |
| AC-016 | MISSED | 13.2; LR-380 to LR-387 | RESOLUTION section 10 items 1 to 8 not quoted |
| AC-017 | marker | 12.2 (b); 15.4 row 3 | POINT FOR CLAUDE without the section 9 marker form |
| AC-018 | 15.4 text | row 13 | no stop backup for the first three compactions |
| AC-019 | coverage cells | FH-01, FH-36, G-01, G-08, G-22, H-1 | retired or excluded IDs named as records |
| AC-020 | IS file | 17 rows | quote cells cut at an escaped pipe |
| AC-021 | IS file | IS-325 to IS-370 | AU6 sources without their citing records |
| AC-022 | IS file | 42 rows | kind and label mischaracterised |
| AC-023 | IS file | 27 rows | dates wrong or missing |
| AC-024 | IS file | 9 rows; 1.4 | uncorrected source rows |
| AC-025 | IS file | section 3 | IC excerpts cut mid-word; SB-18 and SH-59 without IC rows |
| AC-026 | mapping | 1.3 rows, 6.9, 8.9, 9.9, 11.6, 11.9, 15.1 | local-ID ranges mapped into wrong IS ranges |
| AC-027 | counts | section 3 family table | "Added at the checks" column miscounted |
| AC-028 | MISSED | 13.2 and 15.1, AU4 | the AU4 check's F rows on draft sections 11 and 12 not quoted |
| AC-029 | counts | 14.3; 4.3 | outcome kinds misread (C 24 for 25); no 25 / 4 comparison |
| AC-030 | 15.1 | status lines | RESOLUTION item lists wrong; no note given its outcome |
| AC-031 | plain words | 15.1 L12782, L12945 | "briefs/the common brief"; "folder folder" |
| AC-032 | MISSED | 15.4; 1.11 | unlogged and missing per-step backups of the assembler's run not recorded |

No finding changes a result or classification of the AUDIT; no KNOWN DEFECT is given; P7-S129, P7-S130 and P7-S132 stay OPEN FOR RAMA; the 17 rows of 15.4 stay open (section E).

K.4 What could not be checked, and why. (1) Whether the assembler's legacy searches, if any, carried the four D-07 exclusions: its logs show no legacy command, so UNKNOWN / NOT ESTABLISHED (J.5). (2) The assembler's scripts (ASSEMBLY/tools/) were read, never run, by rule; where a finding names a script's behaviour (AC-020, AC-022, AC-023, AC-027, AC-030) it rests on the script's text and on its output in the AUDIT or the intent-sources file. (3) The three launch tools named in the prompt were not opened, hashed, run or logged, by rule. (4) Runtime facts: static reading only at 970aabf; nothing was run. N-2 (IS-172 against IS-493) is reported in section G only, as the brief directs.

K.5 This checker's run. Start 16-Dec-2026 16:53 IST (start log) and 16:54 IST (progress log). Seven context-compaction stops (17:12, 17:30, 17:48, 18:06, 18:32, 18:59, 19:22 IST) and seven resumes (17:16, 17:33, 17:51/17:52, 18:10, 18:37, 19:03/19:04, 19:27 IST), each resume with all 67 pins and checks (i) to (vi) MATCH (start log); a stop backup is logged for five stops, none for 17:48 and 18:59 IST (noted at the resume lines). No checked row was written from a reconstructed context: rows written to working files but not saved before a compaction (AU2-OP-001 to AU2-OP-020; AU4-OP-001 to AU4-OP-012) were checked again after the resume. Backups: two FAIL (17:03 IST, a legacy code excerpt in this checker's own working file; 18:14 IST, a four-part number in this checker's own row AU7-OP-068), each fixed in this checker's own file and rerun SAVED AND VERIFIED; the largest gap between saved backups is 10 minutes (18:37 to 18:47 IST); none over 15. Deviations (progress log): D-1 (17:18 IST, an empty `python3 -` at the head of a command; standard input empty; nothing ran); D-2 (18:22 IST), D-3 (18:44 IST) and D-6 (19:10 IST), commands carrying forbidden python invocations from standard input, refused before anything ran; D-4 (sections D, F and G were each produced by one script run and saved in one save, not after every 25 rows); D-5 (19:06 IST, a command that would have written under /dev/shm, refused before it ran); D-7 (about 19:30 IST, `ls -la` on a copy of one long command output that the harness had kept in its own folder under /root; the content was not read). The harness kept such copies of two long outputs of this checker's commands (about 19:30 and 19:38 IST); neither was written by a command of this checker, and the second was not listed or opened.

K.6 End checks (this folder's start log, 16-Dec-2026 19:37 IST, "assembly checker end" lines): all 67 pinned files MATCH their prompt values; (i) algocore_system HEAD 5537631d1fcfc732617cc02c9da02064518fbf51 MATCH; (ii) algocore_system `git --no-optional-locks status --short` empty MATCH; (iii) legacy clone HEAD 970aabf3c78d777d9d34549e021f7c8e756c7bdb MATCH; (iv) legacy clone status empty MATCH; (v) no file or folder of the legacy clone carries a write bit MATCH; (vi) no file of ASSEMBLY/ carries a write bit MATCH.
