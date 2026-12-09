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
STATUS: IN PROGRESS

## D. STUDY sentences
STATUS: IN PROGRESS

## E. Direction-question table (1-28)
STATUS: IN PROGRESS

## F. Spot check against the code
STATUS: IN PROGRESS

## F2. Evidence file 5 (prior-topic handoff map)
STATUS: IN PROGRESS

## F3. Evidence file 6 (source-file inventory)
STATUS: IN PROGRESS

## G. Summary counts and corrections for Claude
STATUS: IN PROGRESS

## H. The assembler's reported conflicts and its own additions
STATUS: IN PROGRESS
