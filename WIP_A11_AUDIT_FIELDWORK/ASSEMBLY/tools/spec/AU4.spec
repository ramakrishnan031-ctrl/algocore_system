@@ PLAIN AU4/START_LOG.md => the part's start log
@@ PLAIN briefs/BRIEF_AUDIT_COMMON.md => the common brief
@@ PLAIN briefs/BRIEF_AU4.md => the writer's brief
@@ PLAIN BRIEF_AUDIT_COMMON => the common brief
@@ PLAIN PROGRESS_LOG => the part's progress log
@@ PLAIN from /home/user/a11_audit_fieldwork => from the fieldwork root folder
@@ PLAIN (AU4/tools/ not created) => (no tools folder of the part was created)

@@ OP
target: XF-20
ref: AU4 check A, XF-20; RESOLUTION 2.3, 8.6
kind: MOVE
find: scope
mark: none
@@ NEW
@@ END

@@ OP
target: XF-20
ref: AU4 check A, XF-20; RESOLUTION 2.3, 8.6
kind: ADD
pos: after
scope: sec:4
nl_before: 2
@@ FIND
E-058, E-059, E-060, E-062; XF-05, XF-06, XF-12, XF-14, XF-16 |
@@ NEWFILE AU4/A11_AU4_STRUCTURE_EXITS_EXIT_FILLS_POSITION_CLOSE_AUDIT_DRAFT.md 1027-1052
@@ SUB keep the timeout (ISSUE, with MATCH parts) => keep the timeout (MATCH (A11 side); the A04 text conflict is A04 MO-16's, cited) (result changed at check: AU4 check A, XF-20; RESOLUTION 2.3; the block moved from draft section 3 to this table's section, ID kept) Draft wording: «(ISSUE, with MATCH parts)»
@@ SUB - Result and classification: ISSUE, with MATCH parts (the conflict between A04's texts is resolved one way by the => - Result and classification: MATCH (A11 side); the A04 text conflict is A04 MO-16's, cited (L1-049: ISSUE, AGREED, A04 treatment group TG21); on A11's side the behaviour (no action; the leg's remainder stays live and protecting until it completes or A12's EOD square-off acts) matches AU4-IS-065 (MON L1079-1081: "they must remain open until price crosses or EOD squareoff handles cleanup"), and a lack of intent evidence alone does not make an ISSUE (result changed at check: AU4 check A, XF-20; RESOLUTION 2.3). Draft wording: «ISSUE, with MATCH parts (the conflict between A04's texts is resolved one way by the
@@ SUB   code; A04 MO-16 keeps its record; A11's side has no mechanism and none is required by any A11 source). KNOWN DEFECT =>   code; A04 MO-16 keeps its record; A11's side has no mechanism and none is required by any A11 source)». KNOWN DEFECT
@@ END

@@ OP
target: XF-09
ref: AU4 check A, XF-09; AU4 check G point 3; RESOLUTION 6 (AU4), 9.1
kind: CORRECT
@@ FIND
P7-S132 (OPEN FOR RAMA): the receiving-side fact (an exit order with no fill-map entry is closed only through A12's CHECK1 as CLOSED_MANUAL) is the one P7-S132 SQ1 names; whether it is followed in A11 or A12 is not decided here.
@@ NEW
none (the end of a structure exit is the allocation note P7-S126 / P4-S191, carried unchanged; P7-S132 SQ1 shares the receiving-side mechanism OP L1775-1780, see XF-48).
@@ END

@@ OP
target: XF-22
ref: AU4 check A, XF-22; RESOLUTION 3.4
kind: ADD
pos: after
@@ FIND
(AU4-IS-063, MON L1221-1225).
@@ NEW
 Added at check: "Update fill data with final values" (AU4-IS-068, MON L988), which states the intent that the entry carry the final figures before L992's transition; AU4C-IS-004 (ops_dashboard/backend/readers/db_reader.py L2465-2471), a measured HISTORICAL account that records the outcome and states no intent for the row (added at check: AU4 check A, XF-22; RESOLUTION 3.4).
@@ END

@@ OP
target: XF-22
ref: AU4 check A, XF-22; RESOLUTION 3.4
kind: ADD
pos: after
@@ FIND
L726-752; MON L1322-1326, L895-897, L989-992.
@@ NEW
 AU4-IS-068 (MON L988); AU4C-IS-004 (HISTORICAL) (added at check: AU4 check A, XF-22; RESOLUTION 3.4).
@@ END

@@ OP
target: XF-22
ref: AU4 check A, XF-22; AU4 check G point 1; RESOLUTION 3.4
kind: CORRECT
@@ FIND
(d) contested: AU4-IS-063 calls the snapshot "broker-authoritative", which the outcome
  contradicts, and also says the figures are "pulled from `entry`", which the outcome follows; both readings are
  tenable, so none is given.
@@ NEW
(d): the sources support the reading that the outcome contradicts them: OM L149-150 ("broker-reported status snapshot"), MON L1221-1222 ("broker-authoritative snapshot") and MON L988 ("Update fill data with final values", AU4-IS-068); "pulled from `entry`" (MON L1223) names where the values are read, not an intended outcome of 0/NULL, and no source found states that a filled leg's row should carry 0/NULL (the two HISTORICAL accounts, AU4-IS-087 and AU4C-IS-004, record the outcome as measured and state no intent for the row). The tenable contest is on attribution, not on (d): reading 1, the FH-04 exit-leg row write (A11's under D-52 D1, P7-S127) is the mechanism for the case and its stored result fails for certain, so all four conditions hold; reading 2, OM's write persists the event exactly as received and the step that fails by the code's semantics is A04's (MON L988-992, L1322-1326), so (b) fails for A11's own mechanism and the classification of the producing step is A04's. Both readings tenable: KNOWN DEFECT contested, none given.
@@ END

@@ OP
target: XF-26
ref: AU4 check A, XF-26; RESOLUTION 6 (AU4)
kind: CORRECT
@@ FIND
For a lost compare-and-swap the trade is already terminal and the skip is the intended double-close guard (MATCH part). For the ceiling and for a trade not found by close_trade's own read, the trade stays OPEN, PARTIAL or EXITING although its exit leg filled;
@@ NEW
For a lost compare-and-swap the trade is already terminal (the skip is the intended double-close guard, MATCH part) or not yet open: OM L568-570 ("the not-yet-open PENDING* states fall through to rowcount == 0") and L676-677 ("or the trade never opened (PENDING*)"); for a PENDING* trade AU4-IS-049's "DB already CLOSED, capital already released" does not describe the state either (whether an exit leg can fill on a PENDING* trade is not established). For the ceiling the trade stays OPEN, PARTIAL or EXITING although its exit leg filled; for a trade not found by close_trade's own read there is no row to stay open, and the filled exit is recorded on no trade;
@@ END

@@ OP
target: XF-35
ref: AU4 check A, XF-35; RESOLUTION 6 (AU4)
kind: CORRECT
@@ FIND
EXITING is also written by the structure exit (and, per the texts at OM L565-567 and ORC L1504-1505, by the emergency flatten); the schema's comment names only the kill switch,
@@ NEW
EXITING is written by the kill switch (KS L1541), the emergency flatten (OP L3824), the recovery path under HARD_KILL (SS L1602) and the structure exit (SEM L351-356); the schema's comment names only the kill switch,
@@ END

@@ OP
target: XF-36
ref: AU4 check A, XF-36; RESOLUTION 6 (AU4)
kind: CORRECT
@@ FIND
`_FillEntry` describes the exit-leg protocol and direction as "not consulted", and the exit-fill handler reads both
@@ NEW
`_FillEntry`'s docstring says the four LIMIT_TRIPLE entry fields are "populated for symmetry" on exit legs, and no exit-leg construction populates them
@@ END

@@ OP
target: XF-36
ref: AU4 check A, XF-36; RESOLUTION 6 (AU4)
kind: CORRECT
@@ FIND
FACT: on exit legs the handler consults the cached `order_protocol` (product,
  intent, OCO selection, trail-count branch) and `direction` (fallback). INTERPRETATION: read narrowly, "these fields"
  are side, sl_price, tgt_price and intent, which the handler does not read; read as covering the class's cached fields,
  the text is contradicted. Either way the text does not say that protocol and direction are consulted on exit legs.
@@ NEW
FACT: on exit legs `side`, `sl_price`, `tgt_price` and `intent` keep their defaults and are not read ("not consulted" holds); `order_protocol` and `direction` are read (L2324, L2328, L2437, L2490), which the docstring neither states nor denies. FACT: no exit-leg construction populates the four fields (OP L824-832, L1630-1638, L1655-1663, L2634-2642, L2786-2794, L3050-3058, L3071-3079, L3278-3286, L3708-3716, L3729-3737, L3977-3985: each closes after `direction=`), against "On exit legs these fields are populated for symmetry". The reading that the docstring describes the exit-leg protocol and direction as "not consulted" is withdrawn: by the paragraph's grammar (OP L488-492) "these fields" are the four fields named at L488-490, and L484-486 ("so entry-fill handling can branch") do not state that exit handling does not read `order_protocol` / `direction`.
@@ END

@@ OP
target: XF-48
ref: AU4 check A, XF-48; RESOLUTION 5.7, 6 (AU4)
kind: ADD
pos: after
scope: sec:4
@@ FIND
close nothing here
@@ NEW
 (before a restart; after a restart their 'EOD' rows, still 'OPEN', are rehydrated and a fill closes the trade here as EOD_SQUAREOFF, as XF-31 records for SEM's rows: orders/eod_squareoff.py L1336-1343 and L1686-1693, SS L1057-1077, OP L819-832, FH-37 cited only; OP L2299, OM L105-109) (added at check: AU4 check A, XF-48; RESOLUTION 5.7, 6 (AU4))
@@ END

@@ OP
target: XF-54
ref: RESOLUTION 8.7; AU4 check G point 6
kind: ADD
pos: after
scope: sec:4
@@ FIND
disposition in AU1), XF-29
@@ NEW
; design note, not a finding: the private-attribute route is noted beside XF-28's weakness (`self._om._store`) and A10 AS-09's pattern; XF-54 stays MATCH, its behaviour matching OP L4569's stated intent; no new record (corrected at resolution: RESOLUTION 8.7)
@@ END

@@ OP
target: XF-60
ref: AU4 check C, proposed XF-60; RESOLUTION 4, 7.2
kind: ADD
pos: after
nl_before: 2
scope: XF-38
@@ FIND
Issues Register A08-23, 30-Nov-2026); no new question.
@@ NEWFILE AU4_CHECK/A11_AU4_AUDIT_CHECK.md 259-308
@@ SUB ##### proposed XF-60 — => ##### XF-60 —
@@ SUB (ISSUE, latent; KNOWN DEFECT considered, not given) => (ISSUE, latent; KNOWN DEFECT considered, not given) (added at check: AU4 check C, proposed XF-60; RESOLUTION 4)
@@ SUB latent (switch setting, a strategy set that yields an MIS LIMIT_TRIPLE trade, and a quote value not => latent (the switch setting: `structure_exit_enabled: false`, SYS L634, so SEM is not constructed; and a quote value not established) (corrected at resolution: RESOLUTION 4, 7.2: the committed strategy set does yield MIS LIMIT_TRIPLE trades, so the strategy-set clause is dropped; the quote clause is kept as a separate input condition of this record (POINT FOR CLAUDE, to be resolved at Claude's independent check, section 15.2)) Draft wording: «latent (switch setting, a strategy set that yields an MIS LIMIT_TRIPLE trade, and a quote value not established)».
@@ SUB   established). Not minor: it bears on protective orders =>   Not minor: it bears on protective orders
@@ END

@@ OP
target: XF-61
ref: AU4 check C, proposed XF-61; RESOLUTION 4
kind: ADD
pos: before
scope: all
nl_after: 2
@@ FIND
## 4. MATCH records
@@ NEWFILE AU4_CHECK/A11_AU4_AUDIT_CHECK.md 310-344
@@ SUB ##### proposed XF-61 — => ##### XF-61 —
@@ SUB (ISSUE; runtime part UNKNOWN; KNOWN DEFECT considered, not given) => (ISSUE; runtime part UNKNOWN; KNOWN DEFECT considered, not given) (added at check: AU4 check C, proposed XF-61; RESOLUTION 4)
@@ END

@@ OP
target: A-103
ref: AU4 check B, A-103; RESOLUTION 6 (AU4), 9.1
kind: CORRECT
@@ FIND
CONFIRMED (Depends on P7-S132)
@@ NEW
CONFIRMED (the end of the exit is A12's under the allocation note P4-S191 / P7-S126)
@@ END

@@ OP
target: A-114
ref: AU4 check B, A-114; RESOLUTION 2.3
kind: CORRECT
@@ FIND
(L1-049's A11 side)
@@ NEW
(A04 MO-16's subject, L1-049, cited; XF-20 MATCH on the A11 side)
@@ END

@@ OP
target: A-137
ref: AU4 check B, A-137; RESOLUTION 6 (AU4)
kind: CORRECT
@@ FIND
CONFIRMED
@@ NEW
CORRECTED: the docstring's "not consulted" concerns the four LIMIT_TRIPLE entry fields, which the handler indeed does not read; what the code contradicts is "populated for symmetry" (no exit-leg construction populates them)
@@ END

@@ OP
target: section 2.1 count
ref: AU4 check B, A-137 and A-114; AU4 check F, kinds table; RESOLUTION 2.3, 6 (AU4)
kind: CORRECT
scope: sec:2.1
@@ FIND
(CONFIRMED 38, of which 8 end in MATCH records; EXTENDED 6; NARROWED 0; CORRECTED 0)
@@ NEW
(CONFIRMED 37, of which 8 end in MATCH records; EXTENDED 6, of which 1 ends in a MATCH record, A-114 / XF-20; NARROWED 0; CORRECTED 1, A-137)
@@ END

@@ OP
target: E-052
ref: AU4 check B, E-052; RESOLUTION 4
kind: ADD
pos: after
@@ FIND
XF-03, XF-10 (ISSUE)
@@ NEW
; XF-60 (no try around L328: a raise from `_flatten_one` skips the break alert and leaves the trade EXITING with its exits cancelled; ISSUE) (added at check: AU4 check B, E-052; RESOLUTION 4)
@@ END

@@ OP
target: E-055
ref: AU4 check B, E-055; RESOLUTION 4
kind: ADD
pos: after
@@ FIND
XF-31 (its row after a restart, ISSUE)
@@ NEW
; XF-60 (SEM L436-438 outside the place try, against L418 "never raises"; ISSUE) (added at check: AU4 check B, E-055; RESOLUTION 4)
@@ END

@@ OP
target: FH-30 (close_trade: other exception)
ref: AU4 check B, FH-30; RESOLUTION 4
kind: ADD
pos: after
scope: sec:2.5
@@ FIND
close_trade: other exception, CRITICAL and return | XF-32 (ISSUE)
@@ NEW
; XF-61 (a raise in the read-back after the committed close takes this branch with the trade CLOSED: no OCO cancel, release or PositionClosed; ISSUE) (added at check: AU4 check B, FH-30; RESOLUTION 4)
@@ END

@@ OP
target: G statements line
ref: AU4 check B, G statements line; RESOLUTION 6 (AU4), 10 item 2
kind: CORRECT
scope: sec:2.6
@@ FIND
statements without a source or wrong at the baseline: none found
@@ NEW
statements without a source: none found; wrong at the baseline: P4-S077's last clause (evidence file L659-661: its exit-leg `order_protocol` and `direction` fields are described as "populated for symmetry but not consulted" (OP L491-492), though `_handle_exit_fill` reads both) misreads OP L484-492, which says that of `side`, `sl_price`, `tgt_price`, `intent` (XF-36 as corrected; a records observation, AUDIT section 13.2)
@@ END

@@ OP
target: H P7-S129, P7-S130, P7-S132
ref: AU4 check B, H P7 line; RESOLUTION 6 (AU4), 9.1
kind: CORRECT
scope: sec:2.6
@@ FIND
Section 10 (XF-09, XF-18, XF-32, XF-48 marked "Depends on: P7-S132 (OPEN FOR RAMA)")
@@ NEW
Section 10 (XF-18, XF-32, XF-48 marked "Depends on: P7-S132 (OPEN FOR RAMA)"; XF-09's dependency is not supported: SEM's flatten is placed by A11, and the end of a structure exit is the allocation note P7-S126 / P4-S191)
@@ END

@@ OP
target: section 1.3 (documentation)
ref: AU4 check D, documentation; RESOLUTION 6 (AU4)
kind: ADD
pos: after
scope: sec:1.3
@@ FIND
and state no further intent for this code
@@ NEW
; added at check: docs/closure_source_contract.md L41-48 (AU4C-IS-006), named by OM L101 and L627 (added at check: AU4 check D, documentation; RESOLUTION 6 (AU4))
@@ END

@@ OP
target: section 1.3 (comments and docstrings)
ref: AU4 check D, comments and docstrings; RESOLUTION 6 (AU4)
kind: ADD
pos: after
scope: sec:1.3
@@ FIND
and the EOD square-off header (section 12)
@@ NEW
; added at check: core/effect_telemetry.py L14-15 and L24-26 (AU4C-IS-001, AU4C-IS-002), orders/eod_squareoff.py L11-13 and L37 (AU4C-IS-003, quoted in XF-48 and section 12 point 3), ops_dashboard/backend/readers/db_reader.py L2465-2471 (AU4C-IS-004, a measured HISTORICAL account), alerts/delivery.py L5-6 and L32-38 (AU4C-IS-005) (added at check: AU4 check D, comments and docstrings; RESOLUTION 6 (AU4))
@@ END

@@ OP
target: section 1.3 (names)
ref: AU4 check D, names; RESOLUTION 4, 6 (AU4)
kind: ADD
pos: after
scope: sec:1.3
@@ FIND
(XF-04; P4-M02)
@@ NEW
; added at check: the CRITICAL "order_placer.close_trade_failed" is also logged after a committed close whose read-back raised (XF-61), so the name can misdescribe the outcome (added at check: AU4 check D, names; RESOLUTION 4, 6 (AU4))
@@ END

@@ OP
target: section 5, A04
ref: AU4 check F, section 5, A04; RESOLUTION 2.3
kind: CORRECT
scope: sec:5
@@ FIND
the monitor's conflicting texts on exit-leg timeouts (XF-20)
@@ NEW
the monitor's conflicting texts on exit-leg timeouts (A04 MO-16's own subject, cited; XF-20 MATCH on the A11 side)
@@ END

@@ OP
target: section 5, A04 (XF-60)
ref: AU4 check F, section 5, A04 (if accepted); RESOLUTION 4
kind: ADD
pos: after
scope: sec:5
@@ FIND
MARKET sent without market_protection (XF-46, with OA-16 as added side, disposition in AU2)
@@ NEW
; get_quote's last price taken without a finite test (XF-60, pointer) (added at check: AU4 check F, section 5, A04 (if accepted); RESOLUTION 4)
@@ END

@@ OP
target: section 5, A09
ref: AU4 check F, section 5, A09 (if accepted); RESOLUTION 4
kind: ADD
pos: after
scope: sec:5
@@ FIND
Cites DEFAULT_TICK as SEM's fallback (XF-59)
@@ NEW
; marketable_limit_price documents only ValueError while Decimal rounding raises InvalidOperation on +inf (XF-60, call only) (added at check: AU4 check F, section 5, A09 (if accepted); RESOLUTION 4)
@@ END

@@ OP
target: section 5, A10
ref: AU4 check F, section 5, A10; RESOLUTION 6 (AU4)
kind: CORRECT
scope: sec:5
@@ FIND
`_FillEntry`'s "not consulted" (XF-36)
@@ NEW
`_FillEntry`'s "populated for symmetry" (XF-36 as corrected)
@@ END

@@ OP
target: section 5, A10 (XF-61)
ref: AU4 check F, section 5, A10 (if accepted); RESOLUTION 4
kind: ADD
pos: after
scope: sec:5
@@ FIND
the entry branches of the handlers, not audited here (XF-19, XF-48)
@@ NEW
; close_trade's read-back after the commit (XF-61, call side) (added at check: AU4 check F, section 5, A10 (if accepted); RESOLUTION 4)
@@ END

@@ OP
target: section 5, A12
ref: AU4 check F, section 5, A12; RESOLUTION 6 (AU4), 9.1
kind: CORRECT
scope: sec:5
@@ FIND
(XF-09; P7-S132 SQ1)
@@ NEW
(XF-09; allocation note P7-S126 / P4-S191)
@@ END

@@ OP
target: section 5, A12 (additions)
ref: AU4 check F, section 5, A12; RESOLUTION 4, 5.7, 6 (AU4)
kind: ADD
pos: after
scope: sec:5
@@ FIND
OWN_KILL never passed to close_trade (XF-58, section 12)
@@ NEW
; the restart split of A12's own EOD rows: after a restart they are rehydrated and a fill closes the trade through OP as EOD_SQUAREOFF (XF-48 as corrected; P7-S132 SQ1 not answered); the docs/closure_source_contract.md writer columns for OWN_EOD and OWN_KILL (AU4C-IS-006; with XF-58); the stuck-EXITING re-protection after a raise in the flatten (XF-60) and the capital backstop after a skipped release (XF-61) (added at check: AU4 check F, section 5, A12; RESOLUTION 4, 5.7, 6 (AU4))
@@ END

@@ OP
target: section 5, A14
ref: AU4 check F, section 5, A14 (if accepted); RESOLUTION 4
kind: ADD
pos: after
scope: sec:5
@@ FIND
the exit alert's gate (XF-51, MATCH)
@@ NEW
; no break alert when the flatten raises (XF-60) and no exit alert after a committed close whose read-back raised (XF-61) (added at check: AU4 check F, section 5, A14 (if accepted); RESOLUTION 4)
@@ END

@@ OP
target: section 5, other A11 parts
ref: AU4 check F, section 5, other A11 parts (if accepted); RESOLUTION 4, 12 item 2
kind: ADD
pos: after
scope: sec:5
@@ FIND
the P7-S132 dependencies (section 10)
@@ NEW
; for AU7, P7-S101 row 9 and P7-S118 point 15 (L1-085 as P7-S101 answers it) as the cross-part side of XF-60 (added at check: AU4 check F, section 5, other A11 parts (if accepted); RESOLUTION 4, 12 item 2)
@@ END

@@ OP
target: section 6 totals (records)
ref: RESOLUTION 13; recomputed at assembly
kind: CORRECT
mark: none
scope: sec:6
@@ FIND
Records: 59 (XF-01 to XF-59).
@@ NEW
Records: 61 (XF-01 to XF-61; no ID reused or renumbered; counted by tools/counts.py over the assembled section 8) (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «59 (XF-01 to XF-59)»).
@@ END

@@ OP
target: section 6 totals (table)
ref: AU4 check F, section 6; RESOLUTION 2.3, 4, 13; recomputed at assembly
kind: CORRECT
mark: none
scope: sec:6
@@ FIND
| ISSUE | 36 | XF-01 to XF-36. With MATCH parts (or a MATCH part): 13 (XF-03, XF-05, XF-06, XF-07, XF-08, XF-14, XF-17, XF-19, XF-20, XF-26, XF-28, XF-29, XF-32). With an UNKNOWN / NOT ESTABLISHED part (runtime or intent): 8 (XF-12, XF-13, XF-16, XF-21, XF-22, XF-23, XF-25, XF-27) |
| UNKNOWN / NOT ESTABLISHED | 2 | XF-37 (A11-U-16), XF-38 (the other P4-S185 items) |
| MATCH | 21 | XF-39 to XF-59.
@@ NEW
| ISSUE | 37 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «36») | XF-01 to XF-19, XF-21 to XF-36, XF-60, XF-61 (added at check: AU4 check C; RESOLUTION 4). With MATCH parts (or a MATCH part): 12 (XF-03, XF-05, XF-06, XF-07, XF-08, XF-14, XF-17, XF-19, XF-26, XF-28, XF-29, XF-32). With an UNKNOWN / NOT ESTABLISHED part (runtime or intent): 10 (XF-12, XF-13, XF-16, XF-21, XF-22, XF-23, XF-25, XF-27, XF-60, XF-61) (corrected at resolution: AU4 check F, section 6; RESOLUTION 2.3, 4, 13; recomputed at assembly; draft wording: «XF-01 to XF-36. With MATCH parts (or a MATCH part): 13 (XF-03, XF-05, XF-06, XF-07, XF-08, XF-14, XF-17, XF-19, XF-20, XF-26, XF-28, XF-29, XF-32). With an UNKNOWN / NOT ESTABLISHED part (runtime or intent): 8 (XF-12, XF-13, XF-16, XF-21, XF-22, XF-23, XF-25, XF-27)») |
| UNKNOWN / NOT ESTABLISHED | 2 | XF-37 (A11-U-16), XF-38 (the other P4-S185 items) |
| MATCH | 22 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «21») | XF-20 (MATCH on the A11 side, A04 MO-16 cited; block form after the table; result changed at check: AU4 check A, XF-20; RESOLUTION 2.3), XF-39 to XF-59 (draft wording: «XF-39 to XF-59»).
@@ END

@@ OP
target: section 6 totals (KNOWN DEFECT)
ref: AU4 check F, section 6; RESOLUTION 2.3, 3.4, 4, 13; recomputed at assembly
kind: CORRECT
mark: none
scope: sec:6
@@ FIND
- contested (two readings tenable, none given): 1 (XF-22; condition (d)).
- considered and not given: 12 (XF-01, XF-02, XF-04, XF-05, XF-07, XF-09, XF-11, XF-12, XF-21, XF-24, XF-25, XF-26). Each
  record says which condition fails: (c) for XF-01, XF-02, XF-04, XF-07, XF-09, XF-11 and XF-12 (switch setting or
  wiring); (c) not established for XF-05, XF-21, XF-25 and XF-26; (d) for XF-24; (b) not certain also for XF-12.
- not considered, (a) fails (no mechanism): the other 23 ISSUE records (XF-03, XF-06, XF-08, XF-10, XF-13 to XF-20,
  XF-23, XF-27 to XF-36);
@@ NEW
- contested (two readings tenable, none given): 1 (XF-22; on attribution, A11's FH-04 write against A04's producing step, not on (d): AU4 check A, XF-22; RESOLUTION 3.4) (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «1 (XF-22; condition (d)).»)
- considered and not given: 14 (XF-01, XF-02, XF-04, XF-05, XF-07, XF-09, XF-11, XF-12, XF-21, XF-24, XF-25, XF-26, XF-60, XF-61). Each record says which condition fails: (c) for XF-01, XF-02, XF-04, XF-07, XF-09, XF-11 and XF-12 (switch setting or wiring); (c) not established for XF-05, XF-21, XF-25, XF-26, XF-60 and XF-61; (d) for XF-24; (b) not certain also for XF-12 (added at check: AU4 check C, proposed XF-60 and proposed XF-61; RESOLUTION 4) (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «12 (XF-01, XF-02, XF-04, XF-05, XF-07, XF-09, XF-11, XF-12, XF-21, XF-24, XF-25, XF-26). ... (c) not established for XF-05, XF-21, XF-25 and XF-26; ...»).
- not considered, (a) fails (no mechanism): the other 22 ISSUE records (XF-03, XF-06, XF-08, XF-10, XF-13 to XF-19, XF-23, XF-27 to XF-36; XF-20 leaves the list as MATCH: RESOLUTION 2.3) (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «the other 23 ISSUE records (XF-03, XF-06, XF-08, XF-10, XF-13 to XF-20, XF-23, XF-27 to XF-36)»);
@@ END

@@ OP
target: section 6 totals (severity)
ref: AU4 check F, section 6; RESOLUTION 2.3, 4, 13; recomputed at assembly
kind: CORRECT
mark: none
scope: sec:6
@@ FIND
- "latent": 21 records (XF-01 to XF-13, XF-14 for the "" key, XF-15, XF-16, XF-17, XF-21, XF-23, XF-25, XF-31). These
  latent records also say "not minor": XF-01 to XF-06, XF-08 to XF-12, XF-16, XF-21, XF-23, XF-25, XF-31.
@@ NEW
- "latent": 22 records (XF-01 to XF-13, XF-14 for the "" key, XF-15, XF-16, XF-17, XF-21, XF-23, XF-25, XF-31, XF-60 (added at check: AU4 check C, proposed XF-60; RESOLUTION 4, 7.2)). These latent records also say "not minor": XF-01 to XF-06, XF-08 to XF-12, XF-16, XF-21, XF-23, XF-25, XF-31, XF-60 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «"latent": 21 records (XF-01 to XF-13, XF-14 for the "" key, XF-15, XF-16, XF-17, XF-21, XF-23, XF-25, XF-31). These latent records also say "not minor": XF-01 to XF-06, XF-08 to XF-12, XF-16, XF-21, XF-23, XF-25, XF-31.»).
@@ END

@@ OP
target: section 6 totals (not minor and no severity word)
ref: AU4 check F, section 6; RESOLUTION 2.3, 4, 13; recomputed at assembly
kind: CORRECT
mark: none
scope: sec:6
@@ FIND
  EOD-leg and failed-cancel parts.
- no severity word: XF-20 (the conflict is in A04's texts) and the UNKNOWN records XF-37 and XF-38.
@@ NEW
  EOD-leg and failed-cancel parts; XF-61 (added at check: AU4 check C, proposed XF-61; RESOLUTION 4).
- no severity word: XF-20 (now MATCH: RESOLUTION 2.3) and the UNKNOWN records XF-37 and XF-38 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «XF-20 (the conflict is in A04's texts)»).
@@ END

@@ OP
target: section 6 totals (kinds A)
ref: AU4 check B, A-137; AU4 check F, kinds table; RESOLUTION 6 (AU4), 13; recomputed at assembly
kind: CORRECT
mark: resolution
scope: sec:6
@@ FIND
44 (CONFIRMED 38, EXTENDED 6, NARROWED 0, CORRECTED 0)
@@ NEW
44 (CONFIRMED 37, EXTENDED 6, NARROWED 0, CORRECTED 1)
@@ END

@@ OP
target: section 7, rows 12 and 13
ref: AU4 check F, section 7 (if accepted); RESOLUTION 4
kind: ADD
pos: after
scope: sec:7
@@ FIND
Drafted for Rama in section 8, not asked | XF-16, XF-03, XF-09 |
@@ NEW

| 12 | Whether a quote carried an infinite (or, in paper, non-numeric) last price (added at check: AU4 check F, section 7 (if accepted); RESOLUTION 4) | Quote values are A04's and runtime; no surviving runtime record is an input | XF-60 |
| 13 | Whether close_trade's read-back ever failed after its commit (added at check: AU4 check F, section 7 (if accepted); RESOLUTION 4) | A store read failure is a runtime event; no surviving runtime record is an input | XF-61 |
@@ END

@@ OP
target: section 9, AU4-IS-037
ref: AU4 check D, correction 3; RESOLUTION 6 (AU4)
kind: CORRECT
scope: AU4-IS-037
@@ FIND
KS L1600-1603, L1642-1648
@@ NEW
KS L1642-1646 (the quoted words; L1600-1603 hold the docstring and the M-C8 "must stay identical" comment, which are not quoted)
@@ END

@@ OP
target: section 9, AU4-IS-043
ref: AU4 check D, correction 1; RESOLUTION 6 (AU4)
kind: CORRECT
scope: AU4-IS-043
@@ FIND
XF-36
@@ NEW
XF-36 (as corrected: "populated for symmetry" is the contradicted part)
@@ END

@@ OP
target: section 9, AU4-IS-068
ref: AU4 check D, correction 2; RESOLUTION 3.4, 6 (AU4)
kind: ADD
pos: after
scope: AU4-IS-068
@@ FIND
XF-23
@@ NEW
, XF-22 (added at check: AU4 check D, correction 2; RESOLUTION 6 (AU4))
@@ END

@@ OP
target: section 9 (sources added at the check)
ref: AU4 check D and F, section 9; RESOLUTION 6 (AU4)
kind: ADD
pos: after
scope: AU4-IS-088
@@ FIND
so the exit fill is meant to close it" | XF-58 |
@@ NEW


Sources added at the check (AU4 check, section D; HISTORICAL legacy texts; their words are in the intent-sources file; each is listed with the records it bears on, and where a record's verdict was CONFIRMED its text is unchanged): AU4C-IS-001 (XF-02), AU4C-IS-002 (XF-14), AU4C-IS-003 (XF-09; XF-48 and section 12 point 3, where the draft quotes it without a section 9 ID: registered here, AU4 check D correction 4), AU4C-IS-004 (XF-22, XF-37), AU4C-IS-005 (XF-10), AU4C-IS-006 (XF-31, XF-48, XF-58) (added at check: AU4 check D, F; RESOLUTION 6 (AU4))
@@ END
