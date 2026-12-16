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

### AC-020
- Place: intent-sources file, section 2, column "what it states (quoted)" (and the citing cell) of IS-034 (L102), IS-041 (L109), IS-104 (L177), IS-169 (L247), IS-171 (L249), IS-172 (L250), IS-245 (L328), IS-303 (L391), IS-328 (L421), IS-429 (L532), IS-430 (L533), IS-465 (L568), IS-468 (L571), IS-469 (L572), IS-470 (L573), IS-489 (L592), IS-504 (L607).
- Source: the defining rows (AU1 draft L1160, L1169; AU2 draft L1519; AU3 draft L1609, L1611, L1612; AU4 draft L1769; AU5 draft L1606; AU6 draft L759; AU2 check L321, L322; AU4 check L389; AU5 check L330, L331, L332; AU6 check L455; AU7 check L289); BRIEF_AUDIT_ASSEMBLY section 6 ("what it states (quoted)"); the assembler's ASSEMBLY/tools/is_collect.py (its cell splitter splits on every "|" outside backticks, also on the escaped "\|").
- What is wrong: in 16 rows the quote holds an escaped pipe ("\|", one row a raw pipe in the AU7 check's own row, IS-504), and the quote cell stops at it, ending in a bare backslash (for example IS-328: 'spec: "exit_reason: Optional[str]    # "SL" \'); the rest of the quote stands inside the citing cell, in the parenthesis where the citing records belong (IS-328: 'AU6-IS-004 (AU6; "TGT" \ \| "EOD" ...)'). In IS-245 the escaped pipe inside code is escaped again ("\\|"), adding a backslash to the rendered quote. Only these 17 rows are affected (the other 487 quotes equal their defining rows).
- Right text: each quote cell equal to its defining row's quoted words in full (the escaped pipe kept as "\|"), and the citing cell holding only the parts, local IDs, records and check notes.

### AC-021
- Place: intent-sources file, section 2.7 (and 2.1 where shared), the citing cell of the 46 rows that map AU6-IS-001 to AU6-IS-047 (AU6-IS-040 unassigned): IS-325 to IS-370; each reads "AU6-IS-nnn (AU6; -)".
- Source: BRIEF_AUDIT_ASSEMBLY section 6 (a row gives the "parts and records citing it"); the AU6 draft's records, which cite every one of the 46 (for example AU6-IS-002 in SH-01, SH-06, SH-15, SH-30 and SH-38; AU6-IS-004 in SH-02, SH-05 and SH-08); the AU6 draft's section 9 table has no "cited by" column (AU6 draft L749-L807).
- What is wrong: no citing record is given for any AU6 source, so the intent-sources file does not show which AU6 records rest on which source; the defining table lacks the column, but the records are in the AU6 draft.
- Right text: the records citing each source, as found in the AU6 draft's sections 3 and 4 (listed per row in section G, from tools/out/g/au6_cites.tsv), for example "AU6-IS-002 (AU6; SH-01, SH-06, SH-15, SH-30, SH-38)".

### AC-022
- Place: intent-sources file, section 2, columns "kind" and "label" of 42 rows: IS-185 to IS-211 (AU4-IS-001 to AU4-IS-027, SEM docstrings and comments), IS-360, IS-367, IS-401 (code comments), IS-024, IS-279, IS-368, IS-369, IS-442, IS-443, IS-444 (docs/locked_decisions.yaml), IS-052, IS-251, IS-354 (docstrings), IS-111 (a docs/SYSTEM_MAP.md entry), IS-504 (the A01 AUDIT).
- Source: the defining rows (for example AU4 draft L1704 "SEM L5-17 (module docstring, ACTION B)"; AU4 draft section 9 preamble: "Every source is a legacy text at 970aabf and is HISTORICAL"); the intent-sources file's own section 1.3 (a committed configuration value is FACT about the file; project records are quoted as recorded); plan 6.6 (no source mischaracterised); the assembler's is_build.py kind_of(), which types a row "configuration" when its source or quote contains "em l", "sys l" or "key" ("SEM L..." contains "em l"; "JOIN KEY" contains "key").
- What is wrong: the 27 SEM texts and three code comments are typed "configuration" and labelled "HISTORICAL (a committed value is FACT about the file only)", though none is a configuration value; the seven docs/locked_decisions.yaml rows (a legacy decision document, "the legacy design authority files" in the AU3 check) carry the same configuration kind and committed-value label; three docstrings are typed "document"; IS-111 (a SYSTEM_MAP entry that names a test) is typed "test"; IS-504 (an approved project record) is typed "document" and labelled HISTORICAL as the AU7 check labels it, while IS-427 and IS-439 (approved A04 AUDIT records) are "earlier project record" with the project-record label.
- Right text: kind "docstring" or "comment" (code text) and label "HISTORICAL" for IS-185 to IS-211, IS-360, IS-367, IS-401; kind "document" and label "HISTORICAL" for the locked_decisions.yaml rows; kind "docstring" for IS-052, IS-251, IS-354; kind "document" for IS-111; for IS-504 kind "earlier project record", the label for Claude to decide (the AU7 check gives HISTORICAL; the file's section 1.3 rule gives the project-record label).

### AC-023
- Place: intent-sources file, section 2, column "date" of 27 rows: event dates given as the source's date in IS-016 (L79), IS-310, IS-311, IS-435, IS-457, IS-477, IS-490; one of two dates in IS-014 (L77); "not stated" although the file name dates the source in IS-046, IS-062, IS-122, IS-170, IS-171, IS-255, IS-256, IS-259, IS-263, IS-323, IS-353, IS-424, IS-449, IS-451, IS-470, IS-476, IS-487, IS-489, IS-504. Section 4 rows RS-02 (IS-014), RS-09 (IS-449), RS-10 (IS-451) and RS-14 (IS-476) repeat these dates.
- Source: the intent-sources file's section 1.3 ("The date column gives the date the source states, else "not stated""); BRIEF_AUDIT_ASSEMBLY section 6 (date); plan 6.6 (not misdated); the assembler's is_build.py date_of(), which takes the first date-like token in the source or quote and misses dates joined to a file name by "_" (for example "forensics_22jul2026.md": no word boundary).
- What is wrong: "4-Aug" (IS-016, IS-311) and "04-Aug" (IS-310) are the planned delivery flip the texts name; "19-Jun" (IS-435) is the incident the docstring names; "16-Jun" (IS-457) is a commit the passage lists; "08-Jul" (IS-477) and "24-Jul" (IS-490) are dates of counted events: none is the date of the source. IS-014 gives 11-Nov-2026 only, though its cell names A08-23 (30-Nov-2026). The 19 rows whose file names carry a date say "not stated", while rows of the same kind carry their file's date (for example IS-028, IS-428, IS-432).
- Right text: "not stated" for IS-016, IS-310, IS-435, IS-477; the file's own date for IS-311 (01-Aug-2026), IS-457 (22-Jul-2026), IS-490 (28-Jul-2026, the first file); "11-Nov-2026 (A03-31); 30-Nov-2026 (A08-23)" for IS-014; the file-name date for the 19 rows (listed per row in section G).

### AC-024
- Place: intent-sources file, section 2, rows IS-218 and IS-371 (file:lines) and IS-168, IS-223, IS-247, IS-373, IS-386, IS-393, IS-003 (no check note); section 1.4, second bullet.
- Source: BRIEF_AUDIT_ASSEMBLY section 5 item 3 (the parts' sections 5 to 9 as the check's section F corrects them); BRIEF_AUDIT_ASSEMBLY_CHECK section 10 (the row equals the local source rows it maps); operations AU4-OP-043, AU7-OP-062 (CORRECT) and AU3-OP-080, AU4-OP-044, AU4-OP-045, AU7-OP-063 to AU7-OP-066, which correct or annotate these source rows in the AUDIT's n.9 tables on the checks' section D corrections (RESOLUTION 6); section 1.4 says "section 2 below quotes the defining rows and lists the check notes".
- What is wrong: the rows quote the drafts' uncorrected source rows: IS-218 keeps "KS L1600-1603, L1642-1648" (corrected "KS L1642-1646"), IS-371 keeps "L1526-1532" (corrected "L1526-1531 (L1532 continues)"); the other seven carry no note of the check's correction, because only table rows keyed by the local ID were taken as check notes (the AU3, AU4 and AU7 checks state these corrections in lists). Section 1.4 names only AUDIT section 11.9 beside the citing records, though the corrections were also applied in 7.9 and 8.9. Rows whose correction is carried as a check note (IS-025, IS-053, IS-133, IS-278, IS-316) are right.
- Right text: IS-218 "KS L1642-1646 (...)" and IS-371 "capital/kill_switch.py L1526-1531 (L1532 continues)" as the AUDIT's n.9 rows read after the operations, or a check note in each of the nine rows giving the correction; section 1.4 naming every n.9 section the operations changed (5.9, 6.9, 7.9, 8.9, 9.9, 10.9, 11.9).

### AC-025
- Place: intent-sources file, section 3 (L609-L646), column "What conflicts (quoted from the record)", and the list of IC rows.
- Source: the section's own rule ("One row per record of the assembled AUDIT whose text states a conflict between sources"); BRIEF_AUDIT_ASSEMBLY section 6 ("3 conflicts between sources (IC-nnn), none chosen"); the assembled records SB-18 (AUDIT L4978-L4996: "intended against actual (conflicting docstrings)"; "the docstring conflict"; IS-142 against IS-143) and SH-59 (AUDIT L10184-L10190: "The sources state both the grain and the trigger; for a partial fill that never reaches COMPLETE they conflict").
- What is wrong: (a) every IC row names an existing record with its result, and each excerpt is text of that record, but the excerpts are fixed-length windows: ten start inside a word (IC-001 "ill is reserved...", IC-003 "acement raised...", IC-009, IC-012, IC-016, IC-018, IC-019, IC-024, IC-026, IC-027), and IC-009, IC-011, IC-013, IC-014 and IC-015 show the record's heading or area line rather than the sentence that states the conflict; (b) SB-18 and SH-59 state a conflict between sources in words the phrase search did not catch ("conflicting docstrings", "they conflict") and have no IC row.
- Right text: for each IC row the record's whole sentence that states the conflict (for example IC-002's "The sources conflict (A10 AS-01)."); two more rows: SB-18 (AU3, ISSUE; IS-142 against IS-143, the tick-snap direction) and SH-59 (AU6; the grain and the trigger of order_execution_log), numbered by Claude (IC-031, IC-032 or by place); or Claude records the section's limits.

### AC-026
- Place: AUDIT L1366 (5.1.3), L2657 (6.1.3), L4090 (6.9 status), L6036 and L7697 (8.1 and 8.9 status), L6077 (8.1.3), L7889 (9.1.3), L9383 (9.9 status), L10482 (11.1.3), L11646 and L11697 (11.6 and 11.9), L12799 (15.1); intent-sources file section 5 (the excerpts of the same 1.3 rows).
- Source: BRIEF_AUDIT_ASSEMBLY section 3 (B) (each local ID replaced by its IS number); the mapping table (intent-sources file section 6); the drafts' ranges of local IDs (for example AU1 draft L99 "AU1-IS-025 to AU1-IS-029", AU2 draft L104 "AU2-IS-012 to AU2-IS-030", AU5 draft L98, AU7 draft L89, L1219, L1267) and the AU1 check's short form "AU1C-IS-001, -002".
- What is wrong: the replacement was made ID by ID, so a range of local IDs became a range of IS numbers that denotes other sources, because shared sources moved to section 2.1: "IS-042 to IS-004" and "IS-002 to IS-037" (L1366), "IS-001 to IS-099" and "IS-100 to IS-002" (L2657), "IS-006 to IS-307" and "IS-020 to IS-322" (L7889), "IS-371 to IS-020" (L10482), "IS-411 to IS-504" for the 13 AU7 check sources (L11646; the numbers between are other parts' sources); "IS-025 to IS-027", "IS-220 to IS-236", "IS-265 to IS-271", "IS-391 to IS-402", "IS-409 to IS-411" and the whole-part ranges "IS-072 to IS-136", "IS-185 to IS-264", "IS-265 to IS-324", "IS-371 to IS-414" leave out the part's sources numbered in 2.1; at L12799 "(IS-415, -002)" leaves "-002" (AU1C-IS-002, IS-416) unmapped. 18 such ranges in the drafts (55 ranges map correctly); the same rule in this checker's own rebuild (section C) reproduces them, so section C's byte-equality does not cover this.
- Right text: each range written as the list of the IS numbers it denotes, for example L1366 "IS-042 to IS-045, IS-004" for AU1-IS-025 to AU1-IS-029, L2657 "IS-001, IS-083 to IS-087, IS-005, IS-088 to IS-099" for AU2-IS-012 to AU2-IS-030, L12799 "(IS-415, IS-416)"; or Claude records the rule's limit at the independent check.

### AC-027
- Place: AUDIT section 3, table "Coverage of the Document 04 section 5.1 families" (AUDIT L996-L1005), third column "IS numbers named in the checks' additions ("Added at the checks")".
- Source: the intent-sources file's section 5, column "Added at the checks" (L678-L687), and its section 6 mapping; BRIEF_AUDIT_ASSEMBLY section 10 (counts by script from the assembled material).
- What is wrong: the column gives 7, 0, 0, 13, 11, 0, 1, 9, 3, 4 for the ten families. The cells it counts name 8, 0, 0, 41, 32, 0, 1, 9, 3, 4 local IDs once ranges ("AU3C-IS-001 to AU3C-IS-011", "AU5C-IS-004 to AU5C-IS-012", "AU7C-IS-001, -002, -006 to -011") are expanded, and these are 8, 0, 0, 41, 32, 0, 1, 8, 3, 4 IS numbers (AU2C-IS-011, in the tests family, is retired). The assembler's script (ASSEMBLY/tools/sec3.py L106, read only, not run) counts distinct "IS-nnn" strings: it drops the part prefix, so IDs of different parts with the same number count once (for example AU2C-IS-012 and AU3C-IS-012), and it does not expand ranges or short forms.
- Right text: third column 8, 0, 0, 41, 32, 0, 1, 8, 3, 4 (IS numbers), or the heading changed to local IDs with 8, 0, 0, 41, 32, 0, 1, 9, 3, 4.

### AC-028
- Place: AUDIT 13.2, Part AU4 (L12399-L12401): "The check's section F (lines naming section 11) on draft section 11: (the check's section F has no separate entry on draft section 11)"; AUDIT 15.1, Part AU4 (L13021-L13023): the same sentence for draft section 12.
- Source: the AU4 check's section F (AU4_CHECK L458-L521), table "Item | Verdict | Note": L513 "11 Records observations | CORRECTED | "No statement was found ... wrong at the baseline" does not hold for P4-S077's last clause (section B, G statements line; section I); precision notes 1 to 5 CONFIRMED (note 2 re-proved: SEM L654 ...; ZA L1397 ...)"; L514-L520 "12 point 1 (OWN_KILL)" to "12 point 7 (dependencies)" (points 1 to 5 CONFIRMED; point 6 CORRECTED: "The contest stands but on attribution, not on (d)"; point 7 CORRECTED: "Three records (XF-18, XF-32, XF-48), not four"); BRIEF_AUDIT_ASSEMBLY section 4 (13.2: "each part's draft section 11 with its check's corrections"; 15.1: each scope note "with its outcome (check section H, RESOLUTION item) or "open"").
- What is wrong (MISSED): the AU4 check's section F entries on draft sections 11 and 12 exist as table rows (not as "F.n" subsections) and are not quoted; the AUDIT states that there is none. In 13.2 the P4-S077 correction remains visible through the AU4 check's I-1; in 15.1 the outcomes of AU4 notes 6 and 7 (CORRECTED; RESOLUTION 3.4 and 6 (AU4), 9.1) are not shown beside the notes.
- Right text: under each of the two AU4 headings, the AU4 check's rows quoted unchanged (L513 for 13.2; L514-L520 for 15.1) in place of the parenthesis.

### AC-029
- Place: AUDIT 14.3 (L12699-L12707), column "Part entries by outcome kind", rows A ("CONFIRMED 128; ... cited only (D-49, D-52 D1) 2") and C ("stays as recorded 24; reference only 4; cited only (D-49, D-52 D1) 1"); AUDIT 4.3 (L1270), last sentence "The manifest states 25 and 4 (section 14 compares)".
- Source: AUDIT 2.5 (L566, "stays as recorded" 25 rows, "reference only" 4) and its row C-06 (L575: "AU7: stays as recorded (manifest section C heading); A11's side: ... (cited only by AU2) ..."); rows A-011 (L167: "AU7: CONFIRMED: LC-11 ... rehydrated, FH-37, cited only, ...") and A-130 (L286: "AU4: CONFIRMED (FH-37 cited only)"); the manifest section C (25 and 4); BRIEF_AUDIT_ASSEMBLY section 10 ("coverage-matrix keys per manifest section with their outcome kinds").
- What is wrong: the kind is "the first of these words found in the entry", with "cited only" ahead of "stays as recorded" and "CONFIRMED"; so C-06 is counted as "cited only (D-49, D-52 D1)" though its outcome is "stays as recorded" (the C-06 entry's "cited only by AU2" describes how AU2 cites the TGT retry's reads), and A-011 and A-130 are counted as "cited only (D-49, D-52 D1)" though their disposition is CONFIRMED (the words name FH-37's own outcome). The C row then gives 24 where 2.5, 4.3 and the manifest give 25, and section 14 makes no comparison of the 25 and 4, though 4.3 says it does.
- Right text: row A "CONFIRMED 130; EXTENDED 48; NARROWED 15; OPEN FOR RAMA, preserved 1; answered 1; allocation note 1; CORRECTED 1"; row C "stays as recorded 25; reference only 4"; and in 14.7 a row comparing the 25 and 4 with the manifest (or 4.3's parenthesis removed). Claude may also review the kind of FH-07's AU1 entry ("FP-23 (MATCH); cited only for L3166 (citing FP-19)") and G-09's ("cited only (2.5)"), which the same rule counts as "cited only (D-49, D-52 D1)".

### AC-030
- Place: AUDIT 15.1, the seven "Status: open (each note), ..." lines (L12820, L12888, L12973, L13025, L13104, L13142, L13182), the part "RESOLUTION items naming one of them: ..."; and the status "open" given to every note.
- Source: RESOLUTION sections 2 to 9 (L63-L314): section 6 is a set of unnumbered paragraphs by part (L211-L254), and sections 10 to 14 follow 9.2; the assembler's ASSEMBLY/tools/sec13.py L108-L122 (read only, not run: the current item is the last "n.m" paragraph seen, kept over every later unnumbered line); BRIEF_AUDIT_ASSEMBLY section 4 (15.1: "every scope note of the drafts' section 12 with its outcome (check section H, RESOLUTION item) or "open"") and section 8 ("feeds 15.1 with each note's outcome"); section 9 (a judgement: POINT FOR CLAUDE marker and a 15.4 row).
- What is wrong: (1) "5.9" (LC-25: section 4 and question Q3) is listed for every part, but what names the part's IDs is section 6's paragraph for the part; "9.2" is listed for AU1, AU2, AU3, AU4, AU5, AU6 and AU7 although 9.2 names none of their section-12 IDs: the hits are in sections 10 to 14 (for example 12 item 1, "FP-16's FP-41 reference"; 13's table). (2) No note is given its own outcome: every note is "open", with the list as a hint, and the assembler states that it does not decide which item decides a note; no POINT FOR CLAUDE marker or 15.4 row records that judgement. Several notes are decided by named items (for example AU7 note 1's proposals SH-57, GT-51, LC-25 and FP-41 by RESOLUTION 4, 5.2, 5.3 and 5.6; AU4 notes 6 and 7 by RESOLUTION 3.4 and 9.1, and by the AU4 check's rows "12 point 6" and "12 point 7", AC-028).
- Right text: (1) per part, the items as this checker lists them in section H.9 (row "15.1 status lines"), with section 6 paragraphs written "6 (AU<k>)" and items outside sections 2 to 9 named by their own numbers if kept; (2) each note's outcome stated (the check's row, the RESOLUTION item) or "open", or a POINT FOR CLAUDE row in 15.4 recording that the outcomes were left to Claude.

### AC-031
- Place: AUDIT 15.1, quoted draft text: AU1 draft section 12, SN-01 (AUDIT L12782): "| briefs/the common brief L9-23, L71; ..."; AU3 draft section 12, note 13 (AUDIT L12945): "script was written (no the part's tools folder folder exists)."
- Source: AU1 draft L1235 ("| briefs/BRIEF_AUDIT_COMMON.md L9-23, L71; ..."); AU3 draft L1719 ("script was written (no AU3/tools/ folder exists)."); BRIEF_AUDIT_ASSEMBLY section 3 (PLAIN operations "replace working references by plain words ...; they change nothing else") and section 4 (15.1 quoted unchanged except plain words).
- What is wrong: the plain-word replacement left a path fragment ("briefs/the common brief") in one place and doubled a word ("the part's tools folder folder") in the other, so the quoted words read wrongly; nothing else in the 25 replacements is affected.
- Right text: "| the common brief L9-23, L71; ..." and "script was written (no tools folder of the part exists)."
