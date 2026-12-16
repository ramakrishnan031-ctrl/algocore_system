STATUS: IN PROGRESS (findings are added as the sections are checked)

### AC-001
- Place: ASSEMBLY_OPERATIONS.jsonl, operations AU1-OP-021, AU1-OP-072, AU1-OP-081, AU2-OP-090, AU3-OP-087, AU6-OP-040 (method; section C).
- Source: BRIEF_AUDIT_ASSEMBLY section 3 (A): ""old" occurs EXACTLY ONCE in the ORIGINAL pinned draft, inside its sections 1 to 9".
- What is wrong: for these six operations "old" occurs once inside sections 1 to 9 but also elsewhere in the draft (the title and status lines before "## 1" or sections 10 to 12): counts in the whole draft 2, 2, 3, 2, 2, 2. The assembler's uniqueness test was evidently made within sections 1 to 9 only. The rebuild (section C) shows that every one of the six was applied at its occurrence inside sections 1 to 9, so the product is unaffected.
- Right text: none needed for the AUDIT; for the method record, these six "old" strings are unique only within sections 1 to 9 (the operations could have been given a longer, draft-unique "old").

### AC-002
- Place: AUDIT section 5.3, record FP-19, field "Intended behaviour and source" (operation AU1-OP-020, ASSEMBLY_OPERATIONS.jsonl line 20).
- Source: BRIEF_AUDIT_ASSEMBLY section 3, Marking: every ADD operation's "new" carries "(added at check: <reference>)".
- What is wrong: the added text opens with "Added at check (AU1 check A, FP-19 (1) to (4); RESOLUTION 6 (AU1)):" and has no "(added at check: ...)" marker; the content itself is as the AU1 check states it.
- Right text: the same addition carrying "(added at check: AU1 check A, FP-19 (1) to (4); RESOLUTION 6 (AU1))".

### AC-003
- Place: AUDIT section 5.3, block FP-36, field "Cross-reference" (operation AU1-OP-021): "B-097 (L1-097, A10 AL-15; A10 AUDIT L1824, L1843); FP-12 (the record-failure consequence for the retry flag); FP-21; FP-22."
- Source: AU1 check, Section A row FP-36 (AU1_CHECK file L55); the writer's MATCH row FP-36 (AU1 draft L1003); RESOLUTION 2.1. None names FP-21 or FP-22 as a cross-reference of FP-36.
- What is wrong: "FP-21; FP-22" are the assembler's own addition, with no basis in the check row, the draft row or the RESOLUTION (BRIEF_AUDIT_ASSEMBLY section 5: the check's text gives the content).
- Right text: "B-097 (L1-097, A10 AL-15; A10 AUDIT L1824, L1843); FP-12 (the record-failure consequence for the retry flag)." (or a basis for the two IDs stated by Claude).

### AC-004
- Place: operations AU1-OP-023 (FP-36), AU3-OP-001 (SB-02), AU4-OP-001 (XF-20), AU6-OP-016 (SH-28) (kind MOVE); AUDIT sections 5.4, 7.3, 8.3 and 10.3 (the places the records left).
- Source: BRIEF_AUDIT_ASSEMBLY section 3, Marking: "every CORRECT, ADD, MOVE and POINTER operation's "new" carries one".
- What is wrong: each MOVE's "new" is empty, so the record's old place carries no marking; the paired ADD at the new place carries "(result changed at check: ...)", so the trace exists only at the new place.
- Right text: at each old place a marked line, for example "FP-36: moved to section 5.3 (result changed at check: AU1 check A, FP-36; RESOLUTION 2.1)"; or Claude records this method deviation at the independent check.

### AC-005
- Place: AUDIT section 5.5 (Handoffs), row AU2 (P2), item (2) (operation AU1-OP-049): "FP-36: the TGT retry checks `is_active("exit")` (orders/tgt_retry_manager.py L272-276); first protection does not".
- Source: AU1 check, F.5 row "AU2 (P2)" (AU1_CHECK file L373), which the operation copies; code at 970aabf: orders/tgt_retry_manager.py L272-276 (`if self._kill_switch.is_active():` at L275, no argument) and capital/kill_switch.py L510 (`def is_active(self, intent: str = "entry") -> bool:`), L512-516 (intent "entry" is True for SOFT_KILL or HARD_KILL).
- What is wrong (code fact; the assembly applied the check as written): the TGT retry calls `is_active()` with the default intent "entry", so it stops on a soft or a hard kill; it does not call `is_active("exit")`. The FP-36 block itself says only that the TGT retry "consults the kill", which is right.
- Right text (for Claude to decide): "FP-36: the TGT retry consults the kill (`is_active()`, default intent "entry", orders/tgt_retry_manager.py L272-276; capital/kill_switch.py L510); first protection does not".

### AC-006
- Place: AUDIT section 6.3, record RQ-21, field "Intended behaviour and source" (operation AU2-OP-041); the same citation in the intent-sources row that maps AU2C-IS-007.
- Source: AU2 check, Section A row RQ-21 and Section D row AU2C-IS-007 ("docs/audit/system_audit_14jun2026.md L36, L111-113"), which the operation copies; code at 970aabf: docs/audit/system_audit_14jun2026.md L111 is blank, L112 "### F09 — FIX-165h: Emergency exit wrong leg label *(P1 BUG — FIXED)*", L113 the "File:" line, L114 "- Used `_LEG_SL` in fill_map but `"EOD"` in DB/monitor → exit_reason would be `SL_HIT` instead of `EOD_SQUAREOFF`."
- What is wrong (code fact; the assembly applied the check as written): the quoted passage is at L112-114, not L111-113; the second quoted sentence (L114) lies outside the cited range.
- Right text (for Claude to decide): "docs/audit/system_audit_14jun2026.md L36 (...) and L112-114 (...)".

### AC-007
- Place: ASSEMBLY_OPERATIONS.jsonl, operations AU2-OP-069 (AUDIT section 6.5, row A13), AU2-OP-085 (AUDIT section 6.9, row AU2-IS-068) and AU5-OP-052 (AUDIT section 9.6, KNOWN DEFECT contested) (kind CORRECT).
- Source: BRIEF_AUDIT_ASSEMBLY section 3, Marking: a CORRECT operation's "new" carries "(corrected at check: <check reference>)" (or "(corrected at resolution: ...)") with the draft wording kept directly after it as "Draft wording: «...»".
- What is wrong: these three operations are of kind CORRECT but their "new" carries no "Draft wording: «...»"; AU2-OP-069 is marked "(added at check: ...)" twice. In each case "old" survives whole inside "new" (the change is an insertion), so the product carries every draft word and the content is as the check states it; the defect is the kind and marking, not the text.
- Right text: either kind ADD with "(added at check: <reference>)" (the anchor kept), or kind CORRECT with "(corrected at check: <reference>) Draft wording: «<old>»".

### AC-008
- Place: AUDIT section 7.3, record SB-12, field "Intended behaviour and source" (operation AU3-OP-021): "the CRITICAL text "flagging for reconciler review" (L878)".
- Source: AU3 check, Section A row SB-12 (AU3_CHECK file L31), which the operation copies; the writer's draft (AU3 draft L707: "CRITICAL text L877-L879"); code at 970aabf: orders/smart_tgt_manager.py L876-880 (the `self._log.critical(` call), L878 "past current_sl=... on wrong side; ", L879 "flagging for reconciler review -- NOT modifying CO".
- What is wrong (code fact; the assembly applied the check as written): the quoted words are at STM L879, not L878.
- Right text (for Claude to decide): "(L879)" or "(L877-L879)".

### AC-009
- Place: AUDIT section 7.3, record SB-33, field "Actual behaviour and effective value" (operation AU3-OP-034): "The legacy records' "smart_tgt_state = 0 rows" (AU3C-IS-006 L11; integrity_audit L1268) are HISTORICAL accounts only."
- Source: AU3 check, Section A row SB-33 (AU3_CHECK file L52), which the operation copies; code at 970aabf: docs/audit/trailing_stop_never_fired_2026-07-24.md L13 ("... → `smart_tgt_state` = 0 rows → nothing to trail."; L11 is the explanation-2 line); docs/audit/integrity_audit_2026.md L1262-1263 ("`smart_tgt_state` 0 rows ever"; L1268 is the CO_PLUS_TGT gate line).
- What is wrong (code fact; the assembly applied the check as written): both line references miss the quoted words.
- Right text (for Claude to decide): "(AU3C-IS-006 L13; integrity_audit L1262-L1263)".

### AC-010
- Place: ASSEMBLY_OPERATIONS.jsonl, operations listed below (AUDIT text produced by each).
- Source: BRIEF_AUDIT_ASSEMBLY section 3 (A) and section 5 item 2 (the check's own text gives the content of a correction); BRIEF_AUDIT_ASSEMBLY_CHECK section 5 ("new" applies exactly the decided correction and changes nothing else).
- What is wrong: the operation's corrected text departs in wording from the replacement text the check row gives, without a change of meaning (words of the draft kept inside the check's text, or the check's words re-ordered). The content is as the check states it.
- Operations: AU4-OP-007 (XF-26: check AU4_CHECK L47 "(the intended double-close guard, MATCH part)"; operation "(the skip is the intended double-close guard, MATCH part)"); AU5-OP-008 (GT-09: check AU5_CHECK L32 "book a P&L, release capital and mark the row CLEANED"; operation "release the reservation", which is closer to the source, CGM L373 "releases the delivery reservation": either text for Claude).
- Right text: the check's replacement words as written (listed per operation above).

### AC-011
- Place: AUDIT section 9.4, MATCH row GT-48, the pointer line (AUDIT L9244; operation AU5-OP-038): "`delivery_enabled` at main.py ... L3458-3464 (the config auditor's A5 BLOCK, exit 3; ...)".
- Source: AU5 check C.2 item C-M1 (AU5_CHECK L285-295), which the operation copies; RESOLUTION 6 (AU5) and 12 item 2; code at 970aabf: main.py L3458-3464 hold the `delivery_enabled` test, the A5 audit call and the CRITICAL log line with `store.close()`; the `return 3` is at main.py L3465.
- What is wrong (code fact; the assembly applied the check as written): the cited range ends one line before the "exit 3" it names.
- Right text (for Claude to decide): "L3458-3465 (the config auditor's A5 BLOCK, exit 3 at L3465; ...)".

### AC-012
- Place: AUDIT section 10.4, block SH-28, the paragraph "Added at check: ..." (operation AU6-OP-022).
- Source: AU6 check, Section A row SH-28 (AU6_CHECK L54), point (2): "The approved A03 AUDIT Q-22 (A03_AUDIT_2026-11-10.md L2183-2196) treats L2912-2913 as a deferral source; it counts as "docstrings that describe a wiring that does not exist" only the `daily_symbol_stats` pair, and records the uncalled innings readers as unused code under A03's own ISSUE, which stays A03's." The A03 AUDIT (5537631) Q-22 bears the clause out (its "Actual behaviour" and "Result" bullets: the ISSUE is the `daily_symbol_stats` docstrings).
- What is wrong: the operation carries the check's sentence without its middle clause ("it counts as ... only the `daily_symbol_stats` pair"), and renders "(same; missed by the record's search list)" as "(the same)". The result (MATCH, A11 side) is unaffected; part of the check's reasoning for it is not carried (BRIEF_AUDIT_ASSEMBLY section 5 item 2: the check's own text gives the content of a correction).
- Right text: "The approved A03 AUDIT Q-22 (A03_AUDIT_2026-11-10.md L2183-2196) treats L2912-2913 as a deferral source; it counts as "docstrings that describe a wiring that does not exist" only the `daily_symbol_stats` pair, and records the uncalled innings readers as unused code under A03's own ISSUE, which stays A03's, as does Open Issues Register A03-37".

### AC-013
- Place: AUDIT section 2.2, row A-034 (AUDIT L190), last cell: "LC-05, FP-41, FP-16".
- Source: RESOLUTION 4 and 12 item 2 (FP-41 is not a record; its evidence goes into LC-05; the ID is retired); BRIEF_AUDIT_ASSEMBLY section 3 ("FP-41 is not a record ... the ID is retired and never reused") and section 4 (the cells give "the record ID(s) or outcome as the checked parts state them"); the part's own row (AUDIT section 5.2.1, P1-S159 (p)) names "LC-05 (FP-41's finding, counted once there ...)".
- What is wrong: the record-ID cell names the retired ID FP-41 as a record of A-034 (taken by script from the words "FP-41's finding" in the part's row).
- Right text: "LC-05 (FP-41's finding, counted once there), FP-16" or "LC-05, FP-16".

### AC-014
- Place: ASSEMBLY_LEDGER.tsv data row 351 (LR-351: part RES, id 4), column op_ids.
- Source: BRIEF_AUDIT_ASSEMBLY section 7 ("op_ids lists the operations"); BRIEF_AUDIT_ASSEMBLY_CHECK section 7 ("op_ids exist and do what the row says"); the operations' own references (ASSEMBLY_OPERATIONS.jsonl).
- What is wrong: (1) the row lists 20 AU4 operations whose references do not name RESOLUTION 4 and which apply RESOLUTION 6 (AU4) field corrections (they are listed again, rightly, in LR-364, RES 6 (AU4)): AU4-OP-003, AU4-OP-007 to AU4-OP-011, AU4-OP-015, AU4-OP-017, AU4-OP-018, AU4-OP-022 to AU4-OP-025, AU4-OP-030, AU4-OP-032, AU4-OP-041, AU4-OP-043 to AU4-OP-046; (2) it omits operations whose references name "RESOLUTION 4 (LC-25)" (LC-25's adoption in AU7's sections 5, 6 and 7): AU7-OP-051, AU7-OP-052, AU7-OP-053, AU7-OP-058, AU7-OP-061; of these AU7-OP-051, AU7-OP-053, AU7-OP-058 and AU7-OP-061 are listed in no ledger row at all (LR-340, LC-25 proposed, lists AU7-OP-030 only). The operations themselves are right (section B).
- Right text: the AU4 part of the op_ids reduced to the operations that name RESOLUTION 4 (AU4-OP-013, AU4-OP-014, AU4-OP-019 to AU4-OP-021, AU4-OP-026, AU4-OP-028, AU4-OP-029, AU4-OP-031, AU4-OP-033 to AU4-OP-035, AU4-OP-037 to AU4-OP-040, AU4-OP-042), and AU7-OP-051 to AU7-OP-053, AU7-OP-058 and AU7-OP-061 added (in LR-351 or LR-340).

### AC-015
- Place: ASSEMBLY_LEDGER.tsv data row 381 (LR-381: RES 10.2), column audit_place ("section 13.2").
- Source: BRIEF_AUDIT_ASSEMBLY section 7 ("audit_place names the AUDIT section(s)"); the row's own operation AU4-OP-022 (target "G statements line", reference "AU4 check B, G statements line; RESOLUTION 6 (AU4), 10 item 2"), which writes the observation into the AU4 statements line of section 8.2.
- What is wrong: the place of the row's only operation (section 8) is not named.
- Right text: "section 8.2; 13.2".

### AC-016
- Place: AUDIT section 13.2, subsection "RESOLUTION section 10 (records observations for the AUDIT commit), quoted unchanged" (AUDIT L12645-12648); ASSEMBLY_LEDGER.tsv data rows 380 to 387 (LR-380 to LR-387: RES 10.1 to 10.8, status DONE, note "carried as an observation (RESOLUTION section 10 quoted in 13.2)").
- Source: BRIEF_AUDIT_ASSEMBLY section 4 (13.2: "... and RESOLUTION section 10"); RESOLUTION section 10 items 1 to 8 (RESOLUTION L319-L333).
- What is wrong (MISSED): the subsection quotes only the heading line "10. RECORDS OBSERVATIONS FOR THE AUDIT COMMIT (no project record changed during fieldwork; Rama decides each)"; items 1 to 8 (STUDY L448's file name; P4-S077 and AP-44; P7-S132 SQ1 before a restart; EV-P7 P7-S117's H34 list; the A02 AUDIT L2309 cell; OIR A03-37's Evidence sentence; the legacy texts' stale cross-references; the manifest provenance for the commit's register entry) are not carried, although the eight ledger rows say they are. Some of the same matters appear in the checks' section I rows quoted above it, but not RESOLUTION section 10's own items.
- Right text: RESOLUTION L317-L333 quoted unchanged under the subsection heading (items 1 to 8), and the ledger notes left as they are once that is done.

### AC-017
- Place: AUDIT 12.2 (b), lead-in (L11786) and the nine "Depends on" fields of FP-02 (5.3), RQ-27 and RQ-29 (6.3), XF-18, XF-32 and XF-48 (8.3), LC-03, LC-07 and LC-11 (11.3); AUDIT 15.4 row 3.
- Source: BRIEF_AUDIT_ASSEMBLY section 9 (markers in the text: "(POINT FOR CLAUDE, to be resolved at Claude's independent check, section 15.2)" where applying a correction needs a judgement; each has a 15.4 row and a CONFLICT ledger row); BRIEF_AUDIT_ASSEMBLY_CHECK section 8 ("the places named exist and carry the marker").
- What is wrong: 15.4 row 3 is a POINT FOR CLAUDE, but its place carries only the words "POINT FOR CLAUDE, section 15.4" in the 12.2 (b) lead-in, not the marker, and none of the nine fields carries it (the like case GT-03 carries the full marker in its field and in its 12.2 row).
- Right text: the marker "(POINT FOR CLAUDE, to be resolved at Claude's independent check, section 15.2)" in the 12.2 (b) lead-in (and, as for GT-03, after each of the nine fields), or Claude records the form at the independent check.

### AC-018
- Place: AUDIT 15.4 row 13 (L13217), "The readings in short".
- Source: the assembler's progress log (ASSEMBLY/PROGRESS_LOG.md L12-L13, L23-L24, L31-L32, L45-L47, L59-L61, L76-L78).
- What is wrong: the row says each of the six compactions was "followed by a stop, a backup and a controlled resume". For the compactions of 10:45, 11:08 and 11:29 IST the log records no stop backup: the compaction line is followed directly by the resume line (each resume has its own backup). Stop backups are logged for the 11:51, 12:14 and 12:41 IST compactions only (L46, L60, L77).
- Right text: "Six context compactions, each followed by a stop and a controlled resume with every pin and check (i) to (v) repeated; a stop backup is logged for the last three (11:52, 12:14, 12:42 IST), none for the first three (10:45, 11:08, 11:29 IST), whose resumes each ran a backup".

### AC-019
- Place: AUDIT section 2, record-ID cells (last cell) of rows FH-01 (2.7), FH-36 (2.7), G-01 (2.8), G-08 (2.8), G-22 (2.8) and H-1 (2.9); A-034 is AC-013.
- Source: BRIEF_AUDIT_ASSEMBLY section 4 (cells give "the record ID(s) or outcome as the checked parts state them (with the check's correction)"); RESOLUTION 4 (FP-41 retired); the corrected part rows: AU2 check B FH-36 and STUDY 4.10 (RESOLUTION 6 (AU2)), AU2 check B H line (RESOLUTION 9.1), AU4 check B H P7 line (RESOLUTION 6 (AU4), 9.1).
- What is wrong: the cells were filled by script with every ID in the part rows, so they name IDs that the rows mention only as retired or excluded: FP-41 in FH-01, G-01 and G-08 ("LC-05 (FP-41's finding ...)"); RQ-11 in FH-36 ("RQ-11 does not cite FH-36 or OP L3565") and G-22 ("(not RQ-11)"); RQ-06 ("not RQ-06") and XF-09 ("XF-09's dependency is not supported") in H-1.
- Right text: FH-01, G-01, G-08 without FP-41 (or "LC-05 (FP-41's finding)"); FH-36 "FP-27, FP-15, FP-19, RQ-05, RQ-26, RQ-29"; G-22 without RQ-11; H-1 without RQ-06 and XF-09.
