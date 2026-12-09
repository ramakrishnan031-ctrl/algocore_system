# A10 STUDY ASSEMBLY CHECK

Status: DRAFT — assembly check of the A10 STUDY and its six evidence files, for Claude (proposed D-49; effective only
after Rama's approval). Date 2026-12-09. Checker: A10 STUDY ASSEMBLY CHECKER helper. Read-only; no assembled file edited.

## A. Completeness
STATUS: DONE (09-Dec-2026 15:13 IST)

Method: script checkwork/ids.py + compl.py + text.py + verd.py + madd.py (python3 -I; reads only the working drafts, checks and
assembled files). A statement "start" is a line beginning (after an optional bullet/bold) with the ID followed by a label word,
"(", "." or ":"; quoted "Draft wording" lines (starting with ">") are excluded.

| Part | Draft statements (draft starts) | Check additions | Expected in file | Starts found in file | Missing | Duplicates |
|---|---|---|---|---|---|---|
| P1 -> evidence 1 | 131 (P1-S001..S131) | 7 (P1-M01..M07) | 138 | 138 | none | none |
| P2 -> evidence 2 | 144 (P2-S001..S144) | 7 (P2-M01..M07) | 151 | 152 (151 unique) | none | none real (see note 1) |
| P3 + P3A -> evidence 3 | 134 + 21 | 6 + 1 (P3-M01..M06, P3A-M01) | 162 | 162 | none | none |
| P5 s1-5, 7-9 -> evidence 4 | 88 (92 less S054-S057) | 7 (P5-M01..M07) | 95 | 95 | none | none |
| P5 s6 -> evidence 5 | 4 (P5-S054..S057) | 0 | 4 | 4 | none | none |
| Total | 522 | 28 | 550 | 550 unique | 0 | 0 |

- No ID appears as a statement start in more than one evidence file; no ID outside the expected sets.
- Order: the S-statements in each evidence file are in exactly the draft order (P1 131, P2 144, P3+P3A 155, P5 88: identical
  sequences).
- Note 1: the second "start" of P2-S054 (evidence 2, L556) is a wrapped continuation line of P2-M04 ("P2-S054 (trade keeps
  PENDING ..."), not a second copy. Not a defect.
- Text fidelity (stronger than presence): after removing the assembler's own lines ("Check (...)", "(corrected at check ...)",
  "(added at check ...)", "(superseded by D-49)", "Draft wording" and its quoted lines), the text of every one of the 489
  uncorrected statements is identical to the draft text (whitespace-normalised). The only 33 statements whose text differs are
  exactly the 33 CORRECTED statements (section B). P5-S090 is carried word for word with its superseded marker.
- Every one of the 522 statements carries a "Check (<part> CHECK A...)" line; for all of them the verdict word and the note equal
  the checker's verdict row (444 CONFIRMED, 33 CORRECTED, 1 SUPERSEDED; 44 CONFIRMED rows with an empty note shown as
  "CONFIRMED" alone). Every CORRECTED statement has both the "(corrected at check: ...)" marker and a "Draft wording:" block; no
  uncorrected statement carries a corrected marker.
- All 28 check additions are present once, marked "(added at check: <part> CHECK section B)", and their text is identical to the
  check text (P1-M01..M07, P2-M01..M07, P3-M01..M06, P3A-M01, P5-M01..M07). Placement: each in a section of its subject (e.g.
  P1-M02 in 4.11, P2-M06 in 7, P3A-M01 in 14.2, P5-M04..M06 in 3). Observation only: P3-M02 (publish-failure catchers) sits in
  evidence 3 section 6 after P3-S070, which is where P3-S070 itself sits; acceptable.
- Counts reconcile: drafts 131/144/134/21/92 = 522, + 28 additions = 550 (matches the assembler's log and each file's revision
  history line).

## B. Corrections
STATUS: DONE

Method: line diff (checkwork/diffs.py) of each CORRECTED statement against its draft, read beside the check's verdict note.

| Statement | Check instruction (short) | Applied in carried text | Draft wording kept |
|---|---|---|---|
| P1-S064 | code is kill_switch.py:519-520; 510-516 docstring | yes | yes |
| P1-S072 | clause on "LTP below ... price*qty" is INTERPRETATION; OP:1272 comment an intent source that conflicts | yes (clause relabelled INTERPRETATION, A09 formula cited, conflict noted). Minor: "(comment OP:1272)" became "(OP:1272)" — harmless | yes |
| P1-S079 | GLOB clause in the CHECK at schema.sql:158-161; production schema UNKNOWN | yes | yes |
| P1-S086 | get_quote_raw call lines OP:4051 and OP:4078 | yes | yes |
| P1-S091 | schema default_factory = six labels (config_loader.py:2027-2029) | yes | yes |
| P1-S105 | PS-09 add P1-S050; B-36 A10 side = now_ist() at OP:1077; EV-05 cite P1-S012, P1-M01, S079, S080 | yes, all three lines | yes (three lines) |
| P1-S114 | case list per D1 (single vs two releases; no "link-path-before-handler") | yes | yes |
| P1-S117 | drift check runs whenever the adapter is set; only top-up/replacement need additional_margin > 0 | yes | yes |
| P2-S016 | call at :1345 | yes | yes |
| P2-S082 | ten sizing columns, named | yes | yes |
| P2-S093 | part (b): soft route writes no orders row; only registration route leaves PENDING row | yes | yes |
| P2-S108 | config_loader.py:1687 | yes | yes |
| P3-S002 | grep-hit parenthesis completed | yes | yes |
| P3-S012 | label to FACT; only two subscribers | yes (INTERPRETATION removed; text as the check's "Correct text") | yes |
| P3-S014 | add order_reconciler.py:4261 | yes | yes |
| P3-S023 | first-PARTIAL-poll cancel; name zero-fill path | yes | yes |
| P3-S041 | three rows (OPEN only; EXPIRED not produced; PARTIAL transient); COMPLETE row stale figures | yes, all four points | yes (changed rows) |
| P3-S062 | R4 qualifier; "in practice" as INTERPRETATION; filled_qty > 0 condition | yes | yes (changed rows) |
| P3-S070 | catchers differ by event | yes | yes |
| P3-S080 | FAILED -> FAILED passes the trigger | yes | yes |
| P3-S132 | add :4261 and :3447-3464 | yes | yes |
| P3A-S009 | used at P3A-S006, S007, S010 lines and OP:3212 | yes | yes |
| P5-S009 | FEE:165-177 | yes | yes (changed row) |
| P5-S016 | fallback also when broker_orders_fn raises (OR:3443-3446) | yes | yes |
| P5-S023 | reader lines: drift OP:668/1207/1209; liquidity OP:683-684/4073-4074 | yes (three rows) | yes (changed rows) |
| P5-S029 | OM forbids an outer transaction (OM:38-40, 355-356; SS:517-519) | yes | yes |
| P5-S032 | screening/retest_monitor.py, call L187, L189 error log | yes | yes |
| P5-S035 | OM:164-171 | yes | yes |
| P5-S038 | committed-configuration qualifier; main.py:3651, 3797 | yes | yes |
| P5-S054 | six map rows (5/63, 6, 62, 93, 102; 94 flagged) | see sections C/F2 and H (rows 94, 102 carried as CONFLICT) | yes (changed rows) |
| P5-S060 | lead 3 now answerable: P3-S026/S028/S035/S038/S039/S044, P3A-S004..S019 | yes | yes |
| P5-S068 | list is not "largest by mention count"; four omitted files | yes (wording awkward: the four files are inserted inside the opening parenthesis after "also:"; meaning correct) | yes |
| P5-S071 | L421-424; OP-AR1-2 to L173 | yes | yes |

- P5-S090: carried in its draft wording with "(superseded by D-49) (P5 CHECK A, P5-S090; D (plan section 3b, Rama 09-Dec-2026
  13:52 IST))" and the SUPERSEDED verdict line. Correct per the assembler brief. (The P5 check, D, also says the statement "should
  be rewritten as a record of that decision"; the brief chose the superseded marker instead; the decision itself is recorded in
  evidence 5 section 2 and STUDY 1/9. No action needed.)
- Not-CORRECTED check additions carried only in the verdict note (acceptable under the brief, listed for completeness): P2-S092
  addition (f) (retry case) and (c) nuance; P1-S009, S012, S015, S021, S027, S030, S031, S052, S065, S076, S081, S122 notes; P5-S091
  "now resolvable". All are present in the "Check" lines.
- Result: 33 of 33 corrections applied; 0 not applied; 0 misapplied (one cosmetic wording point at P5-S068, one harmless
  parenthesis change at P1-S072; neither changes a fact). P5-S054's row-level corrections are verified in C/F2.

## C. The 140-row map
STATUS: DONE

Method: checkwork/mapchk.py (python3 -I -B). The A10 owner rows were parsed from the nine approved RECONCILED TOPIC RECORDS at
algocore_system ac94171 (A01 L306, A02 L343, A03 L407, A04 L416, A05 L468, A06 L533, A07 L545, A08 L509, A09 L637) and from
direction Revision 1 section 5; the map rows from evidence 5, P5-S054.

- Rows: 140, numbered 1-140 without gap (evidence 5 L57-L196).
- IDs and owner topics: the (owner topic, ID) sequence of the map is identical, row by row and in order, to direction Revision 1
  section 5, which is itself identical to the A10 owner rows of the nine RECONCILED records (140 = A01 7, A02 9, A03 10, A04 40,
  A05 12, A06 12, A07 7, A08 4, A09 39). No duplicate pair, no duplicate bare ID.
- No reclassification: the map carries no classification, status or treatment column, and no row assigns one; the only
  classification word in the rows is the quoted fact that FL-27 "is a MATCH row whose owner is A09" (row 135), which restates the
  A09 AUDIT (L2625). Owner topics unchanged in all 140 rows.
- Check corrections of P5-S054: rows 5 and 63 (OP:2329-2338 "MIS" default), 6 (OP:421-424 / 425-428), 62 (CG-05: no direction
  passed, OP:2347-2352, cost_calculator.py:272-280), 93 (RP-09: "P1; P3 carve-out addendum (post-fill side)", P3A-S013 to S016)
  applied as the check states; row 59 part column "P5 (A11 pointer)" (P5 CHECK D point 8) applied. Rows 94 (RP-16) and 102 (PD-02)
  carried unchanged with "(CONFLICT — reported to Claude)" (see H). Draft wording of all changed rows kept below the table.
- The eleven D-49 rows (43 CS-10, 59 PR-10, 60 PR-11, 61 CG-02, 62 CG-05, 63 CG-06, 64 CG-07, 71 IN-07, 103 PD-05, 129 FL-09,
  135 FL-27): each carries (a) the owner text, verbatim, with its AUDIT file and line: all ten Owner lines compared character for
  character with A04_AUDIT_2026-11-13.md L3143, L4483, L4497, L4752, L4794, L4808, L4822, A05_AUDIT_2026-11-15.md L1910,
  A09_AUDIT_2026-12-06.md L971, L2423: identical; each line lies inside its item's block (headings CS-10 L3133, PR-10 L4473,
  PR-11 L4487, CG-02 L4742, CG-05 L4784, CG-06 L4798, CG-07 L4812, IN-07 L1900, PD-05 L961, FL-09 L2412); FL-27 is the MATCH row
  at A09 AUDIT L2625 whose result cell says "owner A09": quoted correctly; (b) the A10 handoff point: P5-S001 for IN-07, CS-10,
  PR-10, PR-11, PD-05 and P5-S006 for CG-02, CG-05, CG-06, CG-07, FL-09, FL-27, exactly as the assembler brief; (c) the sentence
  "The code is exit work that D-48 B2 and Q1 (D-49) give to A11; A11 records its substance." (capitalised; otherwise the brief's
  text). Evidence 5 section 2 indexes the eleven with the same lines and handoff points. No owner, classification, status or
  treatment changed; the carve-out is not extended to any of them (none marked for the addendum).
- Result: PASS, with the presentation/consistency points below (none changes an ID, owner or classification):
  C-1 (minor) P5-S055 (count check, carried unchanged and CONFIRMED) states part counts "P3 18 ... P3 carve-out addendum 5"; after
      the assembly changes the part column counts are P1 66, P2 57, P3 32, P5 32, addendum 6 (script recount). The check note
      already warns "Counts change if the RP-09 correction is applied"; any STUDY sentence using these counts must use the new ones.
  C-2 (minor) Row 107 (PD-10) cites P3-S053 but its part column reads "P1; P3 carve-out addendum" without "P3".
  C-3 (minor) Row 4 (M-08) cites P3-S070 twice (in the P3-S108 list and again "as corrected at check").
  C-4 (minor) Rows 73 (IR-01), 74 (DC-08), 75 (DC-09) and 131 (FL-11) cite no A10 statement ID. For 73-75 the A10 side is the
      P5 row text itself (part of P5-S054); row 131 cites only "P1 section 4.14"; the statement holding the OP:1272 comment is
      P1-S072 (as corrected). These rows are the draft's, unchanged and not flagged by the P5 check.
  C-5 (presentation) The map is a list of pipe rows inside the P5-S054 bullet with no header/separator row (as in the draft), so
      it does not render as a table; the CONFLICT notes of rows 3, 61, 94, 102, 123, 130, 132, 139 and the row-59 marker sit after
      the closing pipe. Text is complete; rendering only.

## D. STUDY sentences
STATUS: IN PROGRESS

## E. Direction-question table (1-28)
STATUS: IN PROGRESS

## F. Spot check against the code
STATUS: IN PROGRESS

## F2. Evidence file 5 (the prior-topic handoff map)
STATUS: DONE

Method: script (checkwork/mapchk.py) for rows, IDs, owners, order and citations; manual line-by-line comparison for the ten
Owner texts (section C); script/grep of the Open Issues Register for section 3.

- All 140 rows present exactly once; source topic and ID of every row match the A10 owner row of the approved RECONCILED record
  of that topic and the direction order (140/140).
- Owner text and AUDIT line: the map quotes owner text only for the eleven D-49 rows (the brief requires it only there); 11/11
  verbatim and at the cited lines (section C). For the other 129 rows only the owner topic is given, and it matches.
- A10-side citations: every Pn-Snnn / Pn-Mnn / P3A-Snnn ID cited in the 140 rows (including range endpoints) exists as a
  statement in evidence files 1-5: 0 unresolved. Two bare references ("S054", "S059" in row 84) are P1-S054 / P1-S059 by context
  and exist. Rows citing no statement ID: 73, 74, 75, 131 (point C-4).
- Assembler's additions to the rows (P3 citations from P3-S108; P3 CHECK C suggestions; P3A citations from the addendum section 7):
  all verified against the source lists; details in H.
- Open Issues Register list (section 3): 26 + 8 = 34 entries, exactly the IDs of direction Revision 1 section 5, each under its
  own topic, quoted from OPEN_ISSUES_REGISTER_2026-11-05.md at ac94171 without change. Spot-checked lines: A01-13 L40/L243,
  A03-51 L734, A04-34 L2051, A08-36 L4300 (summary rows and Owner fields as quoted). A03-51 and A08-36: see H.
- No change to prior ownership, classification, status or treatment found anywhere in evidence 5.

## F3. Evidence file 6 (the source-file inventory)
STATUS: DONE

Method: script (checkwork/inv.py, python3 -I -B). The tracked-file list of the baseline was taken with `git ls-tree -r
--name-only 970aabf` in the read-only clone (security exclusions applied; nothing opened beyond blob byte/newline counts via
`git show 970aabf:<path>`). A file counts as cited when its full path, or its basename where unique in the tree, occurs in the
STUDY or in evidence files 1-5; part references were resolved the same way against each part's draft and check.

- Inventory entries: 88 (6 A10 index paths + 82 others), as INV-S03 states.
- Every path is an exact tracked path at 970aabf: 88/88. Line counts (newline count = `wc -l`) match for 88/88; byte counts
  match for 88/88. The six A10 paths agree with the part plan section 1 (4706, 769, 255, 622, 119, 236).
- Every legacy file cited in the STUDY and evidence files 1-5 is listed, with one exception that is not a source citation:
  `sr_detector/detector.py` occurs only inside a verbatim Open Issues Register Owner field quoted in evidence 5 (A08-19, L348).
  Acceptable as is; Claude may add a sentence to INV-S04 if wanted.
- No inventory entry is uncited by its convention ("draft or check names the file"); every listed part reference resolves
  (0 failures). One presentation point: `AGENTS.md` (listed "P1") is named by no P1 draft statement; it appears only in the P1
  CHECK's security line ("met during reading ... not as instructions") and in the STUDY's security sentence (section 1, L81).
  It is therefore presented in the INV-S02 table as a cited source although no statement cites it (finding F3-1, minor).
- INV-S04's notes (two `locked_decisions.yaml` files; untracked `data_store/mis_blocklist.json`; the strategy glob) verified:
  both locked_decisions.yaml paths exist in the tree; data_store/mis_blocklist.json is not tracked.
- Counts: 88 checked; 0 path errors; 0 line-count errors; 0 byte errors; 0 unresolved part references; 1 cited name not listed
  (quoted register text only); 1 listed file not cited by any statement (AGENTS.md).

## G. Summary counts and corrections for Claude
STATUS: IN PROGRESS

## H. The assembler's reported conflicts and its own additions
STATUS: IN PROGRESS
