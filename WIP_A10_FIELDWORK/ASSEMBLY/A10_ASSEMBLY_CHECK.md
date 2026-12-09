# A10 STUDY ASSEMBLY CHECK

Status: DRAFT — assembly check of the A10 STUDY and its six evidence files, for Claude (proposed D-49; effective only
after Rama's approval). Date 2026-12-09. Checker: A10 STUDY ASSEMBLY CHECKER helper. Read-only; no assembled file edited.
Check status: COMPLETE. Baselines: legacy 970aabf (static reading only); algocore_system ac94171 (read only). Working scripts in
ASSEMBLY/checkwork/ (python3 -I -B; read only on the working files).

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
STATUS: DONE

Method: script (checkwork/study.py) over all 441 lines for citations, ID existence (range endpoints expanded) and
classification wording; then every bullet of sections 2-12 read beside its cited statements (checkwork/show.py prints each
cited statement as carried in the evidence files); the line numbers that STUDY sentences quote were compared with the cited
statements and, for the spot set of section F, with the code.

Script results:
- Cited IDs: every Pn-Snnn / Pn-Mnn / P3A-Snnn / INV-Snn cited in the STUDY exists in the evidence files (0 unresolved),
  including all range endpoints. Section 13's line counts (1002, 1155, 1147, 791, 368, 121) equal `wc -l` of the six files; its
  statement counts equal section A's.
- Classification wording: ISSUE / MATCH / KNOWN DEFECT occur only in the method sentences (1.7 "No statement is labelled KNOWN
  DEFECT", 1.8 row 28, 12 preamble "No point is classified ..."); no finding is classified. "fix" occurs only in "No V2 design,
  recommendation or fix". No recommendation found.
- Sentences without a statement citation: only framing text (part introductions at L98, L150, L207, L267; L337; L356; L385) and
  one section-2 bullet, L94 ("UNKNOWN / NOT ESTABLISHED: every runtime question ... (section 11)"), which cites a section, not
  statements (point D-6). No new fact found that is not in a cited statement.
- Boundaries: no Q1 (b) breach (protective construction, acceptance, verification, retry and failure handling are absent;
  section 5.8 stops at the handoff; section 5.9 stays inside the seven-call carve-out as the P3 check found for P3A); the eleven
  items are pointers with the explanation (6.1, 9); B1 respected (5.7 records the entry-side consequences; monitor mechanics only
  at the interface, from P3-S011/S062); B2 respected (6.1/6.2 pointers); A09 formulas not described (call sites, inputs and uses
  only; release semantics cited as A09's docstring); A04 adapter only by call and contract; A03 only by A10's writes/reads; A13
  only by calls. Observation (not a breach; two checkers accepted it as a pointer): 6.1 L273 records that the exit-side call at
  OP:3267 passes one argument where two are required (P5-S011, P2-S079) — an A11 code fact stated as a pointer.

Sentences needing correction (wording vs cited statements; all minor except D-1 and D-2):
- D-1 (L88, section 2) "the trade queued for a reconciler that the committed wiring never runs": not what P5-S015 says. The
  reconciler is constructed and runs; it is its in-flight prepass that is gated on `order_placer`, which main.py does not pass,
  and P5-S015 labels "never read" as INTERPRETATION. Correct text: "... the trade queued in an in-memory timeout-recovery list
  that, INTERPRETATION, is never read on the committed wiring, because the reconciler's prepass needs the placer, which
  `main.py` does not pass (P5-S014, P5-S015) ...".
- D-2 (L87, section 2) "FACT: every entry uses the LIMIT_TRIPLE protocol ...; the strategy files' `order_protocol` ... is read by
  nothing": P2-S110 says "Code-effective protocol for every entry on the committed wiring"; production protocol is UNKNOWN /
  NOT ESTABLISHED (P2-S116; A10-U-06); P2-S018 says no non-test code reads a strategy object's `order_protocol` attribute (the
  schema validator and the dashboard do read the key). Correct text: "FACT: on the committed wiring every entry uses the
  LIMIT_TRIPLE protocol (code-effective value), the unwired OrderPlacer default; no non-test code reads a strategy's
  `order_protocol` attribute (13 of 16 files CO_PLUS_TGT); the protocol production used is UNKNOWN / NOT ESTABLISHED; ..."
  (add P2-S116).
- D-3 (L93, section 2) "PENDING_FILL and UNKNOWN_IN_FLIGHT trades are read by no start-up path" under FACT: P5-S051 states it as
  INTERPRETATION (as the STUDY itself does at L332). Insert "INTERPRETATION:" before that clause.
- D-4 (L85, section 2) "(and a dormant allocator path)" under FACT: dormancy at the committed configuration is P1-S006's
  INTERPRETATION. Suggested: "(and the allocator path, INTERPRETATION: dormant at the committed configuration)".
- D-5 (L213, 5.1) "In live operation all three events come from `broker/order_monitor.py` (P3-S009)" under FACT: P3-S009 labels
  this INTERPRETATION (the publishers listed are FACT). Insert "INTERPRETATION:".
- D-6 (L94, section 2): the UNKNOWN bullet cites "(section 11)" only; the brief asks every section-2 sentence to cite
  statements. Suggested citation: (P2-S116; P1-S108 to P1-S111; P2-S120; P3-S111; P5-S053).
- D-7 (L160, 4.2) "FACT: an omitted or unsupported strategy value fails at strategy load under the schema": for an omitted value
  P2-S019 says "INTERPRETATION: an omitted field fails schema validation at load"; only the unsupported-value case is FACT.
  Suggested: "an unsupported strategy value fails at strategy load (FACT); an omitted one, INTERPRETATION, also fails schema
  validation (no default) (P2-S019)".
- D-8 (L175, 4.5) "the loop runs up to `max_placer_retries + 1` engine executions (committed 3)": reads as three executions;
  the committed value 3 is `max_placer_retries`, so up to four executions (P2-S047, P2-S107; P2 CHECK D3). Suggested:
  "(`max_placer_retries` committed 3, so up to four executions)".
- D-9 (L342, 9) "the four A10 leads ... are answered as code facts": lead 4 is not answered but left unresolved by design
  (P5-S061, "resolves none"). Suggested: "leads 1 to 3 are answered as code facts ...; lead 4: A09's 19 UNKNOWN and 66 OPEN items
  are carried, none resolved (P5-S061)". Also note the tension with 1.5 (lead 3 listed as left to Claude) — see H.
- D-10 (presentation) L278 "removed at 4259-4261" is right (P5-S014: the remover's guarded call spans 4259-4261, the call at
  4261, as P3-S014 corrected); no change needed. Listed only because P3-S014 and P5-S014 quote it differently.

Interpretations and unknowns otherwise kept as such (spot-read: 3.2 route 1, 3.3, 3.4 drift, 4.3, 4.5, 5.2-5.4, 5.7, 8.1-8.2);
section 11's 24 UNKNOWNs and section 12's 40 points each rest on existing UNKNOWN / AUDIT POINT / OPEN QUESTION statements.
Counts: 441 lines; 8 framing lines without statement citation (acceptable) + 1 section-2 bullet (D-6); 0 unresolved IDs;
0 classifications; 0 boundary breaches; 9 wording corrections (D-1 to D-9).

## E. Direction-question table (1-28)
STATUS: DONE

Method: script (all IDs in STUDY L49-L77 resolved against the evidence files, ranges expanded) and a read of each row's cited
statements for relevance.
- 28 questions covered in 27 rows (25 and 26 share a row). Every statement ID and range cited in the table exists (0 missing).
  Q27 cites A10-U-01 to A10-U-24, which exist in section 11 (24 items); Q25/26 point to the AUDIT and section 12 ("—"); Q28 to
  1.7 ("none assigned"). The section numbers given in each row exist and hold the cited statements.
- Relevance spot-read (all rows): each row's statements address its question (e.g. Q6 P2-S011..S019 protocol selection and the
  ValueError; Q9 P3A-S001, S013..S020 clamps; Q10 P3A-S002..S012, P3A-M01, P1-S052; Q13 P3-S042, P2-S091; Q16 P3-S086..S092,
  P2-S049, P2-S103; Q22 P2-S091..S093; Q23 P5-S045..S053, P5-M02, P5-M03, P3-S094..S099, P3-M03).
- Minor: Q4 cites P1-S120, which is an OPEN QUESTION/AUDIT-list statement restating P1-S025 (acceptable); Q12 could also cite
  P3-M01 (EXPIRED never published) — optional.
- Result: PASS (0 missing references).

## F. Spot check against the code
STATUS: DONE

Method: each statement's cited baseline lines opened with `git show 970aabf:<path> | sed -n` (checkwork/L.sh; static read of
the read-only clone; nothing run or imported), and enclosing-method checks with awk over the same blob. 53 items checked
(evidence 1: 12; evidence 2: 13; evidence 3: 12; evidence 4: 10; evidence 5: 6 rows), all against the text as carried in the
evidence files (corrected form where corrected).

| # | Statement (file) | Lines opened | Result |
|---|---|---|---|
| 1 | P1-S004 (1) | OP:871-890 | CONFIRMED (keyword-only `*` L873; `-> None` at L889, as the check noted) |
| 2 | P1-S029 (1) | OP:251-256; git grep callers | CONFIRMED (only non-test call OP:990) |
| 3 | P1-S050 (1) | OP:905-915 | CONFIRMED (min/max with release_ltp ± buffer) |
| 4 | P1-S053 (1) | OP:936-946 | CONFIRMED (gate only if min_effective_rr > 0 and entry != sl) |
| 5 | P1-S055 (1) | OP:959-962 | CONFIRMED (`order_protocol = self._default_protocol`) |
| 6 | P1-S065 (1) | OP:1063-1071 | CONFIRMED (non-fatal PENDING write) |
| 7 | P1-S075 (1) | OP:1291-1294, 4073-4077 | CONFIRMED (LIVE + adapter; early return when disabled) |
| 8 | P1-S079 (1, corrected) | OP:1030, 1055, 1092, 1186, 1254, 1300, 1340 | CONFIRMED (seven calls; finals; symbol absent at 1030 and 1254) |
| 9 | P1-M02 (1) | core/schema.sql:158-161, 291-300 | CONFIRMED (GLOB clause; trigger with NEW<>OLD) |
| 10 | P1-S064 (1, corrected) | capital/kill_switch.py:517-521 | CONFIRMED (code L519-520) |
| 11 | P1-S012 (1) | SP:1486-1532 | CONFIRMED (retry_count >= 3; put timeout 1.0; release "requeued_transient_error"; queue.Full) |
| 12 | P1-M01 (1) | OP:1466-1475 | CONFIRMED (generic BrokerError -> handler -> raise) |
| 13 | P2-S013 (2) | FEE:93-103 | CONFIRMED |
| 14 | P2-S016 (2, corrected) / P2-S049 | OP:1345-1356 | CONFIRMED (call at 1345; ten keywords; no tag) |
| 15 | P2-S025 (2) | order_protocol_co.py:101-104 | CONFIRMED (entry_order_type comment L103) |
| 16 | P2-S027 CO call (2) | order_protocol_co.py:120-135 | CONFIRMED (order_type "SL", trigger_price=sl_price, variety "co"; `except BrokerError: raise`) |
| 17 | P2-S038/S039 (2) | order_protocol_limit.py:207-220; zerodha_adapter.py:495-506 | CONFIRMED (price 0.0 for MARKET; adapter defaults 0.0 / "regular" / None) |
| 18 | P2-S038 tag (2) | core/ids.py:118-124 | CONFIRMED (`tag[:16]`) |
| 19 | P2-S051 (2) | OP:1403-1433 | CONFIRMED (no sleep; acquire() comment) |
| 20 | P2-S052 (2) | OP:1448-1465 | CONFIRMED (best-effort UNKNOWN_IN_FLIGHT; queue; raise; no release) |
| 21 | P2-S072 (2) | fund_manager.py:637-643; OP:4450-4454 | CONFIRMED (docstring "Idempotent"; return ignored) |
| 22 | P2-S082 (2, corrected) | OM:222-228 | CONFIRMED (ten sizing columns) |
| 23 | P2-S087/S088 (2) | OP:4663-4676 | CONFIRMED (no price/trigger; order_type "SL" for CO else "LIMIT"; leg "ENTRY") |
| 24 | P2-M01 (2) | OP:4404-4446 | CONFIRMED (docstring "Cancellation is first"; log 4422 and alert 4425-4437 before cancel 4442) |
| 25 | P2-M06 (2) | OM:375-378 | CONFIRMED (literal 'PENDING') |
| 26 | P3-S007 / P3-S020 (3) | OP:1773-1786, 2097-2101 | CONFIRMED (get under lock, released; separate pop, result unchecked) |
| 27 | P3-S026 (3) | OP:1849-1863 | CONFIRMED (result unread; logged and swallowed; BL-4 comment) |
| 28 | P3-S030 (3) | OP:1904-1912; alerts/telegram_notifier.py:348-356 | CONFIRMED (severity is a required positional, not passed) |
| 29 | P3-S033 (3) | OP:1936-1946 | CONFIRMED (four statuses; pop; return on None) |
| 30 | P3-S035 (3) | OP:1961-2016 | CONFIRMED (alert only FAILED/REJECTED; release; FAILED; each step in try) |
| 31 | P3-S055/S059, P5-S001 (3/4) | OP:1880-1899, 2070-2088, 2155-2173 | CONFIRMED (if/elif at 1881/1889, 2071/2079, 2156/2164; calls 1882/1890, 2072/2080, 2157/2165; no try; no else) |
| 32 | P3-M01 (3) | MON:85-89 | CONFIRMED (no EXPIRED status set) |
| 33 | P3A-S004 (3) | OP:2872-2879 | CONFIRMED |
| 34 | P3A-S013/S014 (3) | LIM:319-330 | CONFIRMED (`if upper_c or lower_c`; SL clamp with entry_fill) |
| 35 | P3A-S015 (3) | LIM:328-330 | CONFIRMED (`not sl_res.placeable` -> CRITICAL) |
| 36 | P3A-S019 (3) | LIM:556-577 | CONFIRMED (placeable read; TgtOnlyResult(placed=False, clamped=True, unplaceable=True)) |
| 37 | P3-S014 (3, corrected) / P5-S014 | order_reconciler.py:4255-4263 | CONFIRMED (remover call at 4261 inside the 4259 guard) |
| 38 | P5-S006 (4) | OP:1783-1786 | CONFIRMED |
| 39 | P5-S015 (4) | order_reconciler.py:301, 321, 844-845; main.py:3124-3139 | CONFIRMED (no order_placer passed) |
| 40 | P5-S029 (4, corrected) | OM:38-40, 355-356; state_store.py:517-519 | CONFIRMED (callers must not wrap) |
| 41 | P5-S038 / P5-M07 (4, corrected) | main.py:3651, 3797, 3955 | CONFIRMED |
| 42 | P5-S046 (4) | OP:790-795, 819-820 | CONFIRMED |
| 43 | P5-M04 (4) | yaml:48; main.py:2326, 3082 | CONFIRMED |
| 44 | P5-S011 (4) | OP:4576-4580, 3267, 4442-4445 | CONFIRMED (reason required; one-argument call at 3267) |
| 45 | P5-S028 (4) | OP:646-647 | CONFIRMED (threading.Lock) |
| 46 | P5-S003 (4) | OP:1895-1899, 2085-2088, 2170-2173 | CONFIRMED (no else) |
| 47 | P5-S032 (4, corrected) | screening/retest_monitor.py:185-190 | CONFIRMED (on_confirm call L187; error log L189) |
| 48 | Evidence 5 row 6 (M-31) | OP:421-428 | CONFIRMED (comment 421-424, map 425-428) |
| 49 | Evidence 5 row 62 (CG-05) | OP:2347-2352; cost_calculator.py:272-280 | CONFIRMED (no direction parameter or argument) |
| 50 | Evidence 5 rows 5/63 | OP:2323-2338 | CONFIRMED ("MIS" default with WARNING; _PRODUCT_TO_INTENT) |
| 51 | Evidence 5 rows 43/59/60/103 handoff | OP:2940, 3622, 3643 (enclosing defs 2825, 3491) | CONFIRMED (inside _place_limit_triple_exits / _retry_limit_triple_exits) |
| 52 | Evidence 5 row 71 (IN-07) handoff | OP:2911-2912 (in def 2825), 3407-3409 (in def 3361) | CONFIRMED |
| 53 | Evidence 5 rows 61-64, 129, 135 handoff | OP:1783-1786 | CONFIRMED (dispatcher to _handle_exit_fill) |

Result: 53 of 53 CONFIRMED; no discrepancy between the carried statements and the baseline code. Minimum per file met (12 / 13 /
12 / 10 for evidence 1-4).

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
STATUS: DONE

Counts per check section:
- A: 550/550 statements present exactly once (522 draft + 28 additions); 0 missing; 0 duplicates; order preserved; 489
  uncorrected statements verbatim; 522 verdict lines match the checks.
- B: 33/33 CORRECTED verdicts applied with draft wording kept; P5-S090 superseded marker present; 0 not applied; 0 misapplied
  (2 cosmetic notes).
- C: 140/140 rows, IDs and owner topics identical to direction Revision 1 section 5 and the nine RECONCILED records; 0
  reclassifications; 11/11 D-49 rows with verbatim owner text, AUDIT line, handoff point and A11 sentence; 5 minor points
  (C-1 to C-5).
- D: 0 unresolved citations; 0 classifications; 0 boundary breaches; 9 sentences to reword (D-1 to D-9); 1 section-2 bullet
  without statement citation (D-6).
- E: 28 questions, 0 missing references.
- F: 53 statements opened at the baseline (12 / 13 / 12 / 10 / 6 for evidence 1-5): 53 CONFIRMED.
- F2: 140/140 rows; 0 unresolved A10-side citations; 4 rows citing no statement ID; 34 register entries as listed.
- F3: 88/88 paths exact, line counts and byte counts equal; 1 listed file cited by no statement (AGENTS.md); 1 name in quoted
  register text not listed (sr_detector/detector.py; acceptable).
- H: 9 items examined; evidence given for each; 15 + 4 + 1 + 3 assembler additions verified.

Corrections for Claude (file, location, current text, correct text, evidence):

| # | File | Location | Current text | Correct text | Evidence |
|---|---|---|---|---|---|
| G-1 | A10_STUDY_2026-12-09.md | L88 (section 2) | "the trade queued for a reconciler that the committed wiring never runs" | "the trade queued in an in-memory timeout-recovery list that, INTERPRETATION, is never read on the committed wiring (the reconciler's prepass needs the placer, which `main.py` does not pass)" (+ cite P5-S014) | P5-S014, P5-S015; order_reconciler.py:844-845; main.py:3124-3139 |
| G-2 | A10_STUDY_2026-12-09.md | L87 (section 2) | "FACT: every entry uses the LIMIT_TRIPLE protocol ...; the strategy files' `order_protocol` ... is read by nothing" | "FACT: on the committed wiring every entry uses LIMIT_TRIPLE (code-effective value) ...; no non-test code reads a strategy's `order_protocol` attribute ...; the protocol production used is UNKNOWN / NOT ESTABLISHED" (+ cite P2-S116) | P2-S110, P2-S018, P2-S116 |
| G-3 | A10_STUDY_2026-12-09.md | L93 (section 2) | "and PENDING_FILL and UNKNOWN_IN_FLIGHT trades are read by no start-up path" | "and, INTERPRETATION, PENDING_FILL and UNKNOWN_IN_FLIGHT trades are read by no start-up path" | P5-S051 (INTERPRETATION); STUDY L332 |
| G-4 | A10_STUDY_2026-12-09.md | L85 (section 2) | "(and a dormant allocator path)" | "(and the allocator path, INTERPRETATION: dormant at the committed configuration)" | P1-S006 |
| G-5 | A10_STUDY_2026-12-09.md | L213 (5.1) | "In live operation all three events come from `broker/order_monitor.py` (P3-S009)." | "INTERPRETATION: in live operation all three events come from `broker/order_monitor.py` (P3-S009)." | P3-S009 |
| G-6 | A10_STUDY_2026-12-09.md | L94 (section 2) | "... production configuration (section 11)." | add statement citations, e.g. "(P2-S116; P1-S108 to P1-S111; P2-S120; P3-S111; P5-S053; section 11)" | assembler brief: every section-2 sentence cited |
| G-7 | A10_STUDY_2026-12-09.md | L160 (4.2) | "FACT: an omitted or unsupported strategy value fails at strategy load under the schema" | "FACT: an unsupported strategy value fails at strategy load; INTERPRETATION: an omitted one also fails schema validation (no default)" | P2-S019 |
| G-8 | A10_STUDY_2026-12-09.md | L175 (4.5) | "up to `max_placer_retries + 1` engine executions (committed 3)" | "up to `max_placer_retries + 1` engine executions (`max_placer_retries` committed 3, so up to four)" | P2-S047, P2-S107; P2 CHECK D3 |
| G-9 | A10_STUDY_2026-12-09.md | L342 (9) and L37 (1.5) | "the four A10 leads ... are answered as code facts"; 1.5 lists lead 3 as left to Claude | "leads 1 to 3 are answered as static code facts ...; lead 4: A09's 19 UNKNOWN and 66 OPEN items are carried, none resolved"; and either close lead 3 in 1.5 or mark it open in 9 (Claude's choice, H5) | P5-S058 to P5-S061; P5 CHECK A (P5-S060) |
| G-10 | A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md | row 131 (FL-11) | "P1 section 4.14 (the OP:1272 comment lies in the drift block, OP:1194-1289)" | add "P1-S072 (corrected; the OP:1272 comment as intent source)" | P1-S072; P1 CHECK A (P1-S072) |
| G-11 | A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md | row 107 (PD-10), part column | "P1; P3 carve-out addendum" | "P1; P3; P3 carve-out addendum" (the row cites P3-S053) | row text; P3-S108 |
| G-12 | A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md | row 4 (M-08) | P3-S070 cited twice | cite once ("P3-S070 (as corrected at check)") | cosmetic |
| G-13 | A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md | P5-S055 (carried, CONFIRMED) | part counts "P3 18 ... addendum 5" | leave the statement; add an assembly note: after assembly the part column counts are P1 66, P2 57, P3 32, P5 32, addendum 6 | script recount (checkwork/); P5 CHECK A note on P5-S055 |
| G-14 | A10_SOURCE_FILE_INVENTORY_2026-12-09.md | INV-S02 table, `AGENTS.md` row; Purpose line | listed as cited by P1 | remove from the cited-source table (count 81 others / 87 total) or move to INV-S04 as "named only in the security notes (P1 CHECK; STUDY 1.9)" | P1 draft has no AGENTS.md citation; P1 CHECK L273 |
| G-15 | A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md | rows 94, 102, 3, 61, 123, 130, 132, 139 | CONFLICT notes | resolve per H1-H3 (Claude's mapping choice; evidence given) | section H |
| G-16 (optional) | A10_BOUNDARY_MAP_..._2026-12-09.md | P5-S068 corrected text | "(a selection, not the largest by mention count, ..., git grep -c, docs/ only; also: <four files>): <list>" | move the "also:" list after the main list for readability | P5 CHECK A (P5-S068) |
| G-17 (optional) | A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md | P5-S054 table | pipe rows with no header row; CONFLICT notes after the closing pipe | add a header and separator row, or keep as text | presentation only |

No identifier, credential, personal name (other than Rama) or absolute legacy machine path was written in this check. No legacy
file was run, imported or tested; no endpoint was contacted; no assembled file, part or log was edited.

## H. The assembler's reported conflicts and its own additions
STATUS: DONE

For each item: what the evidence shows (file:line at baseline 970aabf or at algocore_system ac94171), so Claude can resolve it.
Nothing here edits a file or decides an item.

H1. Map row 94 (A07 RP-16; marked "P3 carve-out addendum"; addendum section 7 does not list it).
- RP-16 is a MATCH row; its owner cell reads "A07; A09 (the constant); A10 (the post-fill gate)" and its finding says the rule
  "reads A09's DEFAULT_CIRCUIT_MARGIN_PCT (0.02), which is also the default margin of `clamp_exit_into_band` that A10's limit
  protocol calls at placement" (A07_AUDIT_2026-11-24.md L3736).
- Code: `clamp_exit_into_band` has keyword parameters `tick: float = DEFAULT_TICK` and `margin_pct: float =
  DEFAULT_CIRCUIT_MARGIN_PCT` (orders/price_math.py:284-294; A09's, signature only); the three A10-file calls pass neither
  (LIM:324-327, 346-349, 560-563: price, leg, direction, entry_fill, upper_circuit, lower_circuit only).
- Existing statements that hold this A10 side: P3A-S013 (precondition), P3A-S014, P3A-S016, P3A-S018 (the argument lists, quoted
  in full; they show no margin argument, though none says "no margin" in words). So the evidence supports citing P3A-S013,
  S014, S016, S018 on row 94 (an addendum-side mapping), or recording it as a pointer; either way no reclassification. If Claude
  wants the "no margin passed" fact stated explicitly, it is not yet a statement (the A09 AUDIT L378 wording "A10's three call
  sites pass no margin" is the owner's, per the P5 check).

H2. Map row 102 (A09 PD-02; carried unchanged).
- PD-02's code path names the A10 callers "orders/order_protocol_limit.py L324 to L327, L346 to L349, L375 to L379, L560 to L563
  (no tick; A10's)" (A09_AUDIT_2026-12-06.md L924; block heading L919).
- Code: the three clamp calls pass no `tick` (LIM:324-327, 346-349, 560-563, as above); `calc_sl_limit_price(exit_side=...,
  trigger_price=sl_price, offset_pct=self._sl_limit_offset_pct)` passes no `tick_size` (LIM:375-379; signature
  orders/price_math.py:162-167), an exit-leg (A11) call; `_tick_for` returns DEFAULT_TICK when no cache, when the lookup fails or
  when the tick is not positive (OP:4026-4034), used at OP:3902 inside _emergency_market_exit (A11). DEFAULT_TICK = 0.05 with
  the "fallback when a caller has no cache wired" comment (orders/price_math.py:23-27).
- So the P5 check's wording correction ("the emergency-exit constant" -> "the DEFAULT_TICK fallback in OP._tick_for
  (OP:4026-4034, used OP:3902; A11)") is borne out by the code, and the clamp-side A10 facts are held by P3A-S014, S016, S018
  (argument lists). The open choice (addendum section 7 vs pointer) is the same as H1.

H3. Rows 3 (M-07), 61 (CG-02), 123 (RE-28), 130 (FL-10), 132 (FL-16), 139 (GA-02): name P3, but P3-S108 does not map them and
P3-S109 lists all six outside P3 scope (verified: P3-S109 text includes M-07, CG-02, RE-28, FL-10, FL-16, GA-02). P3 statements
that already hold the A10 side, by subject:
- M-07 (A01 AUDIT L1530-1552: the publisher/subscriber map; OrderPlacer's three subscribers sync, no outer try; MATCH with an
  ISSUE for InstrumentsRefreshed): P3-S008 (the three sync subscriptions, publish semantics), P3-S009 (publishers), P3-S012
  (corrected: the only two OrderStatusChanged subscribers), P3-S022 (no try in _on_order_filled); P5-M01 (slippage recorder
  async subscriber).
- CG-02 (A04 AUDIT L4752: "A10 (the normal exit path's 0.0 default ...)"): the exit-path part is A11 (D-49 item; handoff P5-S006).
  The row's entry-side sentence "trades.entry_actual_price is set only by record_entry_fill (OM:414; P3)" is held by P3-S076
  (record_entry_fill sets entry_actual_price = avg_fill_price, OM:408-421).
- RE-28 (A09 AUDIT block L2045: the fill path "commit_to_used, which pops the reservation ..., then record_entry_fill",
  OP:2116-2145, takes no fund-manager lock for the OPEN write): P3-S044 (commit, then record), P3-S085 (write order on one fill,
  separate transactions), P3-S028 (order on the partial path), P3-S007 (no lock held during capital or DB calls).
- FL-10 (A09 AUDIT L2438, Owner "... A10 (OP-NS2's order) ..."): P3-S085 (commit -> record -> handoff order), P3-S119 (quotes
  OP-NS2, OP:121-124, as the intent text; an AUDIT-point statement), P5-S002 (already cited).
- FL-16 (A09 AUDIT block L2517; point (2) "on the placer's route, whether a commit failed before its COMMIT row and the trade was
  later closed"): P3-S044 (continues after a commit failure; records the fill), P3-S026 (same on the partial path), P3-S085.
- GA-02 (A09 AUDIT L3395, Owner "... A10, A11, A12 and A13 (the callers that stamp `updated_at`, interface)"): P3-S076
  (record_entry_fill sets updated_at = now, OM:408-421) and P3-S080 (update_trade_status); P2-S143 is already cited.
- None of these is a new fact; adding them would be a mapping choice for Claude (P5 CHECK C5 asked for "P3's own mapping", which
  P3-S108 does not give for these six).

H4. Open Issues Register A03-51 and A08-36 (direction Revision 1 lists them as "other fields mention A10").
- A03-51 block: OPEN_ISSUES_REGISTER_2026-11-05.md L1486-L1500 (next heading "## A04 — ..." at L1501); no "A10" text inside it.
  The nearest "A10" after it is in the A04 section's Source preamble, L1503 ("... asked only if A10 or A11 establishes their path
  as reachable").
- A08-36 block: L4827-L4841 (next heading "## A09 — ..." at L4842); no "A10" text inside it. The nearest "A10" after it is in the
  A09 summary table, L4858 (the A09-09 row, "batch-1 item A10").
- INTERPRETATION: both are the last entry of their topic, and the "A10" text lies in the next topic's preamble, which a search
  that ran each block to the next "### " heading would have attributed to them. The assembler's statement (no A10 text found) is
  correct; the direction list is approved text, so any change to it is for Claude to report to ChatGPT/Rama.

H5. Direction lead 3 (STUDY 1.5 "left to Claude"; STUDY 9 presents it as answered; P5-S060 carried in corrected form).
- The P5 check's verdict on P5-S060 is CORRECTED with explicit text ("Lead 3 can be closed as 'answered at P1-S072 to S074, P3 and
  the addendum' at assembly (Claude)"); the assembler applied the corrected text and also listed closure as Claude's decision.
- The cited statements exist and say what P5-S060 (corrected) attributes to them: drift top-up trigger P1-S071 to P1-S074; commit
  on fill events P3-S026 (partial), P3-S038/S039 (fallback), P3-S044 (full); release on zero fill P3-S035; fill-time target
  P3A-S004 to S012; post-fill clamp P3A-S013 to S019 (all spot-read; P3-S026, S035, S044, P3A-S004, S013-S015, S019 verified
  against the code in F). Runtime parts remain UNKNOWN. The evidence supports "answered as static code facts"; the STUDY should
  not show it both as open (1.5) and answered (9) — Claude to choose one wording (see D-9).

H6. P5-S092 (P2 CHECK C4's four suggestions "taken up"; Claude to confirm).
- Row 19 P-06 cites P2-S085, P2-S112, P2-M06; row 24 R-04 cites P2-S081; row 48 RL-16 cites P2-S051: all exist and match the P2
  check's suggestions. Row 36 RD-01 cites P1-S070, P1-S100 and "P2 CHECK C4 (entry pacing pointer only)": the P2 part is a check
  reference, not a statement (the P2 check itself called RD-01 "entry pacing only, pointer"). Evidence: taken up as stated.

H7. P5 check C2 (P5's own P1/P2 citations for items P1 placed outside its scope: WA-06, WA-07, RE-07, RE-10, RE-12, FL-02, FL-07,
FL-11, Q-24, R-14, XS-17, VO-12, GA-02, EV-07, M-28).
- Every cited ID exists (script). Subject fit spot-read: WA-06 -> P1-M06, P1-S049 (no age check); RE-07 -> P1-S056 (unbuffered
  margin_reserved); RE-10 -> P1-S079, P2-S068..S073 (final status per decline); Q-24/R-14 -> P2-S086, P2-S104 (one ENTRY spec per
  call; new trade id per call); XS-17 -> P2-M05, P2-S070 (MIS-block recording); EV-07 -> P1-S063 (link_signal_trade); M-28 ->
  P2-S089 (product from the resolver). FL-11 cites no statement ID (point C-4: P1-S072 holds the OP:1272 comment). No
  reclassification in any of them.

H8. P5-M06 (P3 monitor keys in the consolidated configuration table; carried as OPEN QUESTION, and added by the assembler in
STUDY section 7, last row).
- P3-S101 lists the keys and committed values; verified at the baseline: fill_timeout_sec 60 (config/system_config.yaml:194),
  partial_fill_timeout_minutes 5 (L739), force_close_time "15:15" (L740), entry_gate.min_pending_rr 1.0 (L660). The STUDY row
  matches P3-S101. The P5 check called this "OPEN QUESTION for Claude (assembly)"; the assembler both added the row and kept
  the question open (STUDY L314) — consistent with the check; Claude may close it.

H9. P5-S090 (superseded) and P5 check D point 8: applied as the brief requires (sections B and C). No conflict found.

Assembler's own additions to map rows (verified against their sources):
- P3 citations on rows 1, 12, 15, 20, 23, 25, 26, 42, 52, 55, 69, 96, 107, 126, 128: each equals the IDs P3-S108 gives for that item
  (C36a/K-28 -> P3-S051, S052, S100; T-14/XS-19 -> P3-S029, S052, S100(d); P-09/R-14 -> P3-S079; R-01 -> P3-S071 to S085;
  R-06 -> P3-S107; CS-08 -> P3-S013, S014, S098; MO-11 -> P3-S017, S019, S107; MO-14 -> P3-S062 (S065-S067); IN-02 -> P3-S051;
  PD-10 -> P3-S053; FL-02 -> P3-S041; FL-07 -> P3-S026, S044). 15/15 match. Rows 4, 19, 24, 49-51, 53, 54, 56, 99, 127, 136
  (rows that already named P3) also carry exactly the P3-S108 IDs.
- P3-S070 / P3-M02 on rows 4 (M-08), 53 (MO-12), 54 (MO-13), 56 (MO-26): exactly P3 CHECK C suggestion (1). Row 4 cites P3-S070
  twice (C-3).
- P3-S050 on row 12 (T-14): exactly P3 CHECK C suggestion (2).
- P3A citations on rows 104 (PD-06), 105 (PD-07): P3A-S013 to S019; row 107 (PD-10): P3A-S004 to S012: exactly the addendum's
  section 7 (A10_P3_CARVEOUT_ADDENDUM.md L109-113). Row 93 (RP-09) P3A-S013 to S016 likewise (a check correction).
- Result: all additions are supported by the sources named; none changes an owner or classification.
