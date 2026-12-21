CLS = {
 12: ("A01", "W-15", "MATCH; FACT"),
 44: ("A03", "P-28", "MATCH; FACT; HISTORICAL"),
 45: ("A03", "P-39", "MATCH; FACT"),
 48: ("A03", "Q-48", "MATCH; FACT"),
 49: ("A03", "Q-49", "MATCH; FACT"),
 50: ("A03", "Q-50", "MATCH; FACT, INTERPRETATION"),
 65: ("A03", "J-30", "MATCH; FACT"),
 81: ("A04", "RD-22", "MATCH; FACT; HISTORICAL"),
 82: ("A04", "RD-31", "MATCH; FACT; UNKNOWN / NOT ESTABLISHED"),
 87: ("A04", "CS-26", "MATCH (the A04 side); FACT"),
 109: ("A06", "EV-21", "MATCH"),
 113: ("A07", "SR-20", "MATCH"),
 115: ("A07", "RP-17", "MATCH (A07 side); FACT; INTERPRETATION"),
 116: ("A07", "XS-20", "MATCH"),
 118: ("A08", "VO-34", "MATCH (A08 side)"),
 123: ("A08", "RT-33", "MATCH"),
 127: ("A09", "PD-20", "MATCH (A09 side)"),
 128: ("A09", "RE-22", "MATCH"),
 137: ("A09", "FL-29", "MATCH (A09 side)"),
}
EDITS = []
for n, (t, i, c) in CLS.items():
    EDITS.append((f"| {n} | {t} | {i} | AUDIT row (no AFR finding) |", f"| {n} | {t} | {i} | {c} (AUDIT row; no AFR finding) |"))
EDITS += [
("""| 68 | A04 | CL-29 | AUDIT row (no AFR finding) | The paper or live path, and so whether a client is built, in the three reconcile scripts … | — | C |""",
 """| 68 | A04 | CL-29 | MATCH; FACT; INTERPRETATION (AUDIT row; no AFR finding) | The paper or live path, and so whether a client is built, in the three reconcile scripts … | SN-S010, SN-S040, SN-S052 | A |"""),
("""| 147 | A09 | LR-20 | AUDIT row (no AFR finding) | a pointer to FL-10 (A09 AUDIT 9.3) | EM-S039 | R |""",
 """| 147 | A09 | LR-20 | pointer to FL-10 (A09 AUDIT 9.3); no classification of its own; no AFR finding | a pointer to FL-10 (A09 AUDIT 9.3) | EM-S039 | R |"""),
("""Every round trip is costed as a BUY at the entry and a SELL at the exit, so for a SHORT trade … | RC-S016 | A |""",
 """Every round trip is costed as a BUY at the entry and a SELL at the exit, so for a SHORT trade … | RC-S018, RC-S038 | A |"""),
("""One calculator, three sources for its `product`: the normal exit path derives it from the … | — | A |""",
 """One calculator, three sources for its `product`: the normal exit path derives it from the … | RC-S015, RC-S018 | A |"""),
("""The replay trusts the open-trade read: a trade returned twice (two ENTRY order rows, with no … | — | A |""",
 """The replay trusts the open-trade read: a trade returned twice (two ENTRY order rows, with no … | SN-S054 | A |"""),
("""| 38 | A09 | (no ID) | 8.1 Scope and method | section 8.1: A12 code read at the interface; the recovery wiring | RC-S064 | C |""",
 """| 38 | A09 | (no ID) | 8.1 Scope and method | section 8.1: A12 code read at the interface; the recovery wiring | RC-S064 | R |"""),
("""| 7 | A11-02 | Batch B00, item 2: a delivery trade lost from the … | history OPEN FOR RAMA | RC-S066 |""",
 """| 7 | A11-02 | Batch B00, item 2: a delivery trade lost from the … | OPEN FOR RAMA | RC-S066 |"""),
("""| 8 | A11-03 | Batch B00, item 3: exits that A12 places, and who follows … | history OPEN FOR RAMA | RC-S071 |""",
 """| 8 | A11-03 | Batch B00, item 3: exits that A12 places, and who follows … | OPEN FOR RAMA | RC-S071 |"""),
("""| 18 | A11-64 | Batch B22, item A3: The wording of an item Rama answered … | history OPEN | RC-S071 |""",
 """| 18 | A11-64 | Batch B22, item A3: The wording of an item Rama answered … | OPEN (records; no R1 or R2 decision) | RC-S071 |"""),
("""| 19 | A11-68 | Batch B22, item A7: Legacy texts with stale or wrong … | history OPEN | INV-S022 |""",
 """| 19 | A11-68 | Batch B22, item A7: Legacy texts with stale or wrong … | OPEN (records; no R1 or R2 decision) | INV-S022 |"""),
# section 3 row 14 (B-031)
("""| 14 | Closure classification: OM's `close_trade` and CHECK1 |""",
 """| 14 | Closure classification: OrderManager's `close_trade` (`orders/order_manager.py`) and CHECK1 |"""),
# section 4 row 4 (B-032)
("""| 4 | AU4, 8.5 | stuck-EXITING resolution of a flatten whose fill closes no trade (XF-09); CHECK4; the oversell flatten; closure classification; the EOD close |""",
 """| 4 | AU4, 8.5 | stuck-EXITING resolution of a flatten whose fill closes no trade (XF-09); the remainder after a partial exit fill (XF-27); the reverse position after the close (XF-30); closure classification (XF-31, XF-58, IS-465); the backstop for routes that leave a trade open (XF-18, XF-19, XF-32); the EOD square-off (XF-08, XF-48), its restart split included; SEM reading no square-off state (XF-03); the re-protection and capital backstops (XF-60, XF-61) |"""),
# lead 2 row (A-039)
("""| EOD exits are tracked with leg 'EOD' (EM-S056); MIS and residual exits are untracked (EM-S029, EM-S060, EM-S061); the local trade stays OPEN or PARTIAL until CHECK1 finds the broker symbol gone | close as CLOSED_MANUAL with `exit_reason` MANUAL; `closure_source` OWN_EOD only for a COMPLETE or broker-named 'EOD' row, otherwise EXTERNAL_UNATTRIBUTED |""",
 """| EOD PASS 2, promotion and residual exits are tracked with leg 'EOD', the first two with an 'EOD' row (EM-S056, EM-S060, EM-S061); MIS exits and the reconciler's own exits are untracked (EM-S029, RC-S074); the local trade stays OPEN or PARTIAL until CHECK1 finds the broker symbol gone | close as CLOSED_MANUAL with `exit_reason` MANUAL; `closure_source` OWN_EOD only for a COMPLETE or broker-named 'EOD' row with evidence that is not contradictory or ambiguous, otherwise EXTERNAL_UNATTRIBUTED; OWN_EOD covers every 'EOD' row alike (EOD's exits, the reconciler's emergency close, A11's emergency exit) |"""),
("""| INTERPRETATION on FACTs | RC-S011, RC-S013, RC-S020, RC-S022, RC-S023, RC-S071 |""",
 """| INTERPRETATION on FACTs | RC-S011, RC-S013, RC-S020, RC-S022, RC-S023, RC-S071, RC-S074 |"""),
# lead 3 row (A-032)
("""compare-and-set of `qty_filled`, then always the SL and TGT cancel; no TGT flag; G5b places an SL only, on a later cycle | SL only after a partial close; neither leg between the cancel and the next G5b |""",
 """compare-and-set of `qty_filled`, then always the SL and TGT cancel; no TGT flag; G5b places an SL only, later in the same cycle on a fresh read unless one of its skips applies (RC-S053), otherwise in a later cycle | at most an SL after a partial close; neither leg between the cancel and G5b's re-placement |"""),
("""| A11 (the target side), A03 | INTERPRETATION on FACTs | RC-S038, RC-S039, RC-S040, RC-S057 |""",
 """| A11 (the target side), A03 | INTERPRETATION on FACTs | RC-S038, RC-S039, RC-S040, RC-S053, RC-S057 |"""),
# lead 4 row (B-035, A-039 / RC-S074)
("""after a naked confirmation, no new exit only when an 'EOD' row with order type MARKET and status PENDING, SUBMITTED or OPEN exists (FIX-155, L2884-2898); the soft kill follows on every detection | an 'EOD' row stored as LIMIT (EOD's 15:17 first phase; A11's emergency exit with an LTP) does not stop a second exit |""",
 """after a naked confirmation, no new exit when an 'EOD' MARKET row is PENDING, SUBMITTED or OPEN (FIX-155, L2884-2898) or the trade is on the CHECK9 block list (L2899-2913); the soft kill follows on every detection | an 'EOD' row stored as LIMIT (EOD's 15:17 first phase; A11's emergency exit with an LTP) does not stop a second exit; the reconciler's own emergency-close row stays PENDING (no `track` call), so it stops every later emergency exit for its trade (RC-S074) |"""),
("""| A11 (the emergency-exit row), A13 (the soft kill) | INTERPRETATION on FACTs | RC-S047, RC-S048, RC-S049, EM-S051 |""",
 """| A11 (the emergency-exit row), A13 (the soft kill) | INTERPRETATION on FACTs | RC-S047, RC-S048, RC-S049, RC-S074, EM-S051 |"""),
# lead 5 row (A-038)
("""(b) G5b writes an SL `orders` row for any OPEN or PARTIAL trade with no ACTIVE `gtt_state` row, a delivery trade included | (b) gives such a trade the SL row that A11's target-only route needs for its first guard |""",
 """(b) G5b writes an SL `orders` row, when its skips do not apply and the placement succeeds (RC-S053), for any OPEN or PARTIAL trade with no ACTIVE `gtt_state` row, a delivery trade included | (b) gives such a trade the SL row that A11's target-only route needs for its Guard 1 (OP L2687-2695); the row alone places no target: the route is reached through the `needs_tgt_retry` flag (OP L2620 at the committed wiring) or OP's exit-retry diversion (OP L3532-3542) |"""),
("""| INTERPRETATION on FACTs; occurrence UNKNOWN / NOT ESTABLISHED (RC-U03) | RC-S052, RC-S055, RC-S064, RC-S065 |""",
 """| INTERPRETATION on FACTs; occurrence UNKNOWN / NOT ESTABLISHED (RC-U03) | RC-S052, RC-S053, RC-S055, RC-S064, RC-S065 |"""),
# lead 7 row (B-025)
("""| no runtime database, log or report survives in the baseline (INV-S015) |""",
 """| no live runtime record (database, log or report) survives in the baseline; paper-mode crash-test reports are HISTORICAL (INV-S015, SN-S085) |"""),
# HO-U01 (B-025)
("""- HO-U01: which inherited mechanisms acted on which days: no runtime evidence survives in the baseline (INV-S015);""",
 """- HO-U01: which inherited mechanisms acted on which days: no live runtime evidence survives in the baseline; the paper-mode crash-test reports are HISTORICAL (INV-S015, SN-S085);"""),
# section 0 convention (B-028)
("""- "Original classification; status" is copied from the Audit Findings Register row of the item where one exists, otherwise from the topic AUDIT's table row ("AUDIT row (no AFR finding)"), shortened to its first clause.""",
 """- "Original classification; status" is copied from the Audit Findings Register row of the item where one exists, otherwise from the topic AUDIT's table row, marked "(AUDIT row; no AFR finding)"; both are shortened to their first clause. A09 LR-20 is a pointer to FL-10 and has no classification of its own."""),
# header
("""**Status:** DRAFT — Claude's A12 STUDY fieldwork (D-61, M2); not checked; not reviewed by ChatGPT; not approved.""",
 """**Status:** DRAFT — Claude's A12 STUDY fieldwork (D-61, M2); checked by an independent helper (helper B); not yet formally reviewed by ChatGPT; not approved."""),
("""**Revision history:** First version, 2026-12-21: written by Claude from the approved project records and the A12 evidence files (D-61 D1 and D4, method M2).""",
 """**Revision history:** First version, 2026-12-21: written by Claude from the approved project records and the A12 evidence files (D-61 D1 and D4, method M2). Revision 1, 2026-12-21: corrected after the independent check (helper B, findings B-012, B-025 and B-028 to B-035 as they concern this file; helper A, findings A-032, A-038 and A-039 for the lead rows); each finding was re-verified before it was applied; rows 68 (section 5) and 38 (section 6) changed disposition, and the disposition counts were recounted by a read-only script (HO-S002, HO-S004); the commit IDs are written with 8 characters."""),
# HO-S002 / HO-S004 / HO-P03 counts
("""the generator reported "ROWS 156; MISSING MAP 0; R 70 A 79 C 7".""",
 """the generator reported "ROWS 156; MISSING MAP 0; R 70 A 79 C 7". Revision 1: row 68 (A04 CL-29) moved from C to A after the independent check (B-029); a read-only recount of the table gives "ROWS 156; R 70 A 80 C 6"."""),
("""the generator reported "OWNER-TEXT ROWS 53; MISSING MAP 0; R 17 A 33 C 3".""",
 """the generator reported "OWNER-TEXT ROWS 53; MISSING MAP 0; R 17 A 33 C 3". Revision 1: row 38 (A09 "8.1 Scope and method") moved from C to R after the independent check (B-033); a read-only recount of the table gives "ROWS 53; R 18 A 33 C 2"."""),
("""79 owner-row entries (section 5), 33 Owner-text records (section 6)""",
 """80 owner-row entries (section 5), 33 Owner-text records (section 6)"""),
]
