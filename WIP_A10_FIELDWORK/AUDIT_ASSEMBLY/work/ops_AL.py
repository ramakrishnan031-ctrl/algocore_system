OPEN = "(OPEN POINT — for Claude"
CONF = "(CONFLICT — reported to Claude"
RAMA_RULE = OPEN + ": the source of this instruction attributed to Rama is not found in the project records read at `2a43913`)"

OPS = [
# ---------------- D-17 clean-up of AL.1 ----------------
("sub", "- **Part scope (BRIEF_AUDIT_AL):**", "- **Part scope:**"),
("sub", "the 55 manifest rows with part = AL (`AUDIT_PLAN/A10_AUDIT_ALLOCATION_MANIFEST.tsv`):",
 "the 55 rows of the allocation manifest allocated to part AL (a working input, not kept: D-17):"),
("sub", "- **Not re-audited (Round 1, cited only):**", "- **Not re-audited (parts AE and AS, cited only):**"),
("sub", "Document 04, sections 5.1 to 5.4, and Document 08, section 6, as BRIEF_AUDIT_COMMON sets out:",
 "Document 04, sections 5.1 to 5.4, and Document 08, section 6, as the AUDIT part plan, Revision 3, sets out:"),
("sub", "Rama asked that wording-only points not be raised as findings unless they change meaning.",
 "Rama asked that wording-only points not be raised as findings unless they change meaning " + RAMA_RULE + "."),
("sub", "read for their Owner fields and their A10 questions; the Round 1 drafts AE and AS (for double counting only)",
 "read for their Owner fields and their A10 questions; parts AE and AS (read for double counting only)"),
("sub", "| Rama's recorded intent | Decision Register (`DECISION_REGISTER_AT_2a43913.md`):", "| Rama's recorded intent | Decision Register (at `2a43913`):"),
("sub", "| Decision Register D-44 P4, D-48, D-49 (`DECISION_REGISTER_AT_2a43913.md`) |", "| Decision Register D-44 P4, D-48, D-49 (at `2a43913`) |"),

# ---------------- AL.2.1 ----------------
("sub", "(handed off to A12 and A04; the timeout queue is A10-AP-24, part AX) | AL-01 (ISSUE, with a MATCH part) |",
 "(handed off to A12 and A04; the timeout queue is A10-AP-24, part AX: AX-01) | AL-01 (ISSUE, with a MATCH part) |"),
("sub", "no source assigns CANCELLED or REJECTED to these routes; the refused-cancel route is AL-02 | AL-14 (MATCH) |",
 "no source assigns CANCELLED or REJECTED to these routes; the refused-cancel route is AL-02; FIX-071 Part A (OP:1061-1063) states PENDING while working (source added at check: AL check A.2.8) | AL-14 (MATCH) |"),
("sub", "CONFIRMED; SPLIT: the missing argument (KNOWN DEFECT (provisional), all four conditions tested); the fixed body (minor) | AL-04 (ISSUE; KNOWN DEFECT (provisional) for part (i)) |",
 "CONFIRMED; SPLIT: the missing argument (KNOWN DEFECT (provisional), all four conditions tested); the fixed body (minor) " + OPEN + ": the check finds condition (c) not established and the KNOWN DEFECT not given; AL check A.2.1) | AL-04 (ISSUE; KNOWN DEFECT (provisional) for part (i), as given by the writer) |"),
("corr", "CONFIRMED; NARROWED: two texts change meaning (the FIX-028 retry / soft_kill text; the rehydrate key text) (minor); the others are wording only or counted elsewhere (FIX-068 queue comment, A10-AP-24, part AX; the EOD marker comment, A12's file)",
 "CONFIRMED; NARROWED: one text changes meaning (the FIX-028 retry / soft_kill text, against OP-NS5's later-dated `hard_kill`) (minor); the rehydrate key text, read whole, is wording only; the others are wording only or counted elsewhere (FIX-068 queue comment, A10-AP-24, part AX: AX-01; the EOD marker comment, A12's file)",
 "AL check A.1, AL-09; E"),

# ---------------- AL.2.3 ----------------
("corr", "pointer: counted in part AX's record for A10-AP-24 (the queue and its unwired reader)",
 "pointer: counted in part AX's record for A10-AP-24, AX-01 (iv) (the queue and its unwired reader); CS-08's second half, A12's fallback read of A10's private `_fill_map` (OR L3447-L3465), is stated in AX-01's cross-reference (added at check: AX-M01)",
 "AL check A.2.6: the pointer names AX-01 (iv)"),
("corr", "in the window the trade is 'PENDING' (or 'PENDING_FILL' only if the FIX-071 write failed), a status the floors do not count (handoff)",
 "in the window the trade is 'PENDING' (or 'PENDING_FILL' only if the FIX-071 write failed); the floors count PENDING_FILL, so only 'PENDING' is uncounted (handoff, section 7.5)",
 "AL check A.2.5"),
("sub", "exactly-once rests on the pops and the monitor (the get-then-pop window is A10-AP-26, part AX);",
 "exactly-once rests on the pops and the monitor (the get-then-pop window is A10-AP-26, part AX: AX-02);"),

# ---------------- AL-01 ----------------
("corr", "The same silent return covers a timeout-queued trade (no fill-map entry from `place()`, P3-S015) and an attempt of the retry loop that produced a broker order but did not return (P3-S088).",
 "The timeout-queue and lost-attempt routes produce no event at A10 (no orders row, no watch): the timeout route raises at OP:1465 before the orders-row insert (OP:1525, `_persist_entry_orders`, reached only after a successful return) and before the fill-map insert and `track()` (OP:1588-1620) (P3-S015 check; P5-S050 (e)); an earlier retry-loop attempt that raised has neither row nor watch (P3-S088); at restart the monitor skips rows without a broker id (MON:421-422); they are part AX's (AX-01) and P2-S092 (d)'s (UNKNOWN), not instances of the silent return.",
 "AL check A.1, AL-01: the draft statement was NOT SUPPORTED"),
("corr", "ISSUE part: (i) the silent return treats an A10 trade's own fill, partial termination or zero-fill end as \"not our trade\" on the restart, timeout-queue and lost-attempt routes, leaving no record in A10 that the event arrived; the position's protection and the trade's capital then depend wholly on components outside A10 (failure handling; weakness against LD's \"failures are loud\").",
 "ISSUE part: (i) after a restart, every fill, partial termination or zero-fill end of a still-working ENTRY order reaches the three handlers and is dropped with no log, commit, record, release, status write or protective handoff, under a comment whose \"not our trade\" premise does not hold for it; the timeout-queue and lost-attempt routes produce no event at A10 (no orders row, no watch) and are part AX's (AX-01) and P2-S092 (d)'s (UNKNOWN), not instances of the silent return; basis: LD L572 (EV4) concerns subscriber exceptions on the bus and LD L434-437 (`fail_fast_no_silent`) concerns exceptions, neither covering a lookup miss, so the ISSUE rests on the weakness the code demonstrates (A09 AUDIT section 1.6, ISSUE definition), not on a contradiction of LD (failure handling; weakness).",
 "AL check A.1, AL-01: scope of part (i) and basis wording"),
("sub", "- **Cross-reference:** A10-AP-27; A04 MO-11 (A10 side here); part AX (A10-AP-24, the timeout queue); AL-03 (the stale entry the other way round); AL-10 point 1.",
 "- **Cross-reference:** A10-AP-27; A04 MO-11 (A10 side here); part AX (A10-AP-24, the timeout queue: AX-01); AL-03 (the stale entry the other way round); AL-10 point 1."),

# ---------------- AL-03 ----------------
("sub", "- **Actual code path:** A10 has no code on this route: no handler is invoked (no event), no timer or sweep of `_fill_map` exists in OP (searched: every `_fill_map` access is listed at P3-S007; none ages entries).",
 "- **Actual code path:** A10 has no code on this route: no handler is invoked (no event), no timer or sweep of `_fill_map` exists in OP (searched: every `_fill_map` access is listed at P3-S007; none ages entries). Precision (FACT; added at check: AL check A.1, AL-03): on R3 the monitor first publishes `OrderStatusChanged(PARTIAL)` carrying the stored quantity (MON:908; publish MON:1334-1342), which A10's status handler ignores as non-terminal (OP:1938-1940) and OrderManager writes (orders row PARTIAL, OM:154-163); only the refused-cancel branch itself publishes nothing (MON:931-939, `_fire_orphan` MON:871-875); so \"A10 has no code on this route: no handler is invoked (no event)\" holds for the failure branch only: A10 receives the partial quantity once and discards it by design (FIX-017's handler acts only on terminal statuses, OP:1916-1920; FIX-028 commits at termination). The ISSUE is unchanged; its cause stays A04 MO-13."),

# ---------------- AL-04 ----------------
("sub", "the FIX-130 partial-fill alert is never sent; its body would in any case assert \"SL placed\" and \"unfilled portion cancelled\" whatever the handoff and the reason (ISSUE; KNOWN DEFECT (provisional) for part (i))",
 "the FIX-130 partial-fill alert is never sent; its body would in any case assert \"SL placed\" and \"unfilled portion cancelled\" whatever the handoff and the reason (ISSUE; KNOWN DEFECT (provisional) for part (i)) " + OPEN + ": the check finds condition (c) not established; see the result field)"),
("sub", "Basis of \"minor\" for (ii): alert text; no admission, size, capital figure or stored status changes.",
 "Basis of \"minor\" for (ii): alert text; no admission, size, capital figure or stored status changes. " + OPEN + ": AL-04 (i)'s KNOWN DEFECT, given by the writer and disputed by the check on condition (c). The check (AL check A.2.1) does not agree that the KNOWN DEFECT should be given: (a) holds; (b) holds (one `TelegramNotifier`, built unconditionally at `main.py` L2628 in `_main_locked` and passed at L3078; stored unwrapped at OP:634; `send` has a required `severity`, no default, no `**kwargs`, no decorator, subclass, wrapper or rebinding; the `TypeError` is caught at OP:1911 and logged at OP:1912; no other code sends the FIX-130 alert); (c) NOT ESTABLISHED: its first limb holds (FIX-028 docstring OP:1788-1800; FIX-130 comment OP:1898; the monitor's FIX-130 Option A, MON:891-892, 910-930), but the step is reached only through `OrderPartiallyTerminated`, which the monitor publishes only when `entry.filled_qty > 0` (MON:1033), assigned only in `_handle_partial` (MON:895-897), which runs only when the polled broker status is the literal \"PARTIAL\" (MON:86, 773-774), whose return under the documented set-up is not established (A04 AUDIT L4239, P06-S276; A04 MO-02 gave \"(c) not established\" on the same dependency, A04 AUDIT L3795; the A09 AUDIT's reading of (c), A09 AUDIT section 1.6); HISTORICAL only, not runtime evidence: \"no PARTIAL has ever been observed\" over 205 entry fills (`docs/audit/integrity_audit_2026.md` L1548, L1693); the monitor comment \"These are the exact Zerodha order status strings as documented in the SDK\" (MON:84) is a legacy claim that A04 did not accept as establishing the broker's vocabulary; (d) holds (FIX-130 Item 16, comment OP:1898; the commit message as A04 MO-13 quotes it, `0cc0009`, 2026-05-30: \"ENTRY leg cancelled immediately on first PARTIAL; Telegram alert\"; the notifier contract L357-363; the locked principle `fail_fast_no_silent`, LD L434-437; `docs/SYSTEM_MAP.md` L1409, the same missing-argument defect at another site recorded as \"a lost circuit-breaker ALERT\"). The check's corrected classification for part (i): \"ISSUE. FACT; INTERPRETATION. KNOWN DEFECT considered and not given: (a), (b) and (d) hold; (c) not established: the alert step is reached only after a broker status 'PARTIAL', whose return under the documented set-up is not established (A04 P06-S276; A04 MO-02's precedent; A09 AUDIT section 1.6 reading of (c)).\" The ISSUE stands with no severity word; on the writer's reading (the broker's return of \"PARTIAL\" an ordinary case of the documented set-up) all four conditions hold.)"),

# ---------------- AL-06 pointers ----------------
("sub", "`trigger_pct` / `step_pct` read without fallback (A10-AP-04, part AX);", "`trigger_pct` / `step_pct` read without fallback (A10-AP-04, part AX: AX-04);"),
("sub", "AS-01, AS-11 (iii) (part AS); A10-AP-04 (part AX); AL-20.", "AS-01, AS-11 (iii) (part AS); A10-AP-04 (part AX; AX-04); AL-20."),

# ---------------- AL-07 ----------------
("sub", "not a finding (Rama: wording-only points are not raised).",
 "not a finding (Rama: wording-only points are not raised " + RAMA_RULE + ")."),
("corr", "KNOWN DEFECT not considered on A10's side: the writer works as designed; the failing mechanism, if any, is the payload (A04) and the overwrite (A03, R-04's own test).",
 "A03 R-04's KNOWN DEFECT (provisional) is carried on A10's side (the writer) as A03 records it; it is not counted as a new A10 KNOWN DEFECT (the approved A03 R-04's condition (a) names the OMgr10 subscriber as the mechanism that fails and its Owner field gives \"A10 (the writer)\"; the A04 MO-04 precedent, A04 AUDIT L381, L4226) " + OPEN + ": AL-07's KNOWN DEFECT wording, A03 R-04 on A10's side).",
 "AL check A.1, AL-07: KNOWN DEFECT statement"),

# ---------------- AL-08 ----------------
("sub", "FACT: the cancel-time figures A10 commits and records on every cancel route are the monitor's last polled quantity and price, not a figure read after the cancel (P3-S064; A04 MO-12, unchanged).",
 "FACT: the cancel-time figures A10 commits and records on every cancel route are the monitor's last polled quantity and price, not a figure read after the cancel (P3-S064; A04 MO-12, unchanged). FACT (caller side under carve-out (ii); added at check: AL check A.1, AL-08, extension; AL-M01): the 0.0 also reaches a gate through the stored price: `retry_tgt_for_trade` reads `entry_price = float(trade[\"entry_actual_price\"] or 0.0)` (OP:2706) and passes it as `entry_fill` to the target-retry clamp (OP:2736-2740 → `orders/full_entry_engine.py` L213-235 → OPL:560-563; P3A-S011, P3A-S012, P3A-S018), so a stored 0.0 (this record) or a NULL left by a failed `record_entry_fill` (AL-15) arrives there as 0.0; the caller's `entry_price > 0` guard (OP:2714) skips only the target computation and falls back to `tgt_initial` (OP:2723-2724); OPL:281-282 states \"0.0 -> fail open, no polarity check\" for the same gate; what the clamp does with 0.0 is A09's (handoff). Same latent ISSUE, not a new record."),
("corr", "(c) not established: the case needs a positive filled quantity with no positive average from the broker poll, or a direct-route cancel of a partly filled entry, and whether the broker's history can report the first is outside the admitted evidence (UNKNOWN);",
 "(c) not established: the 0.0 requires a PARTIAL poll (a broker status string whose return is not established, A04 P06-S276) whose average is falsy (MON:765, 895-897); the \"direct-route cancel\" alternative is not independent, since a direct-route event carries `None`, and so 0.0 at OP:2024, only when the stored average is not positive (MON:1324-1326);",
 "AL check A.1, AL-08 (1)"),
("corr", "(the four direct cancel routes with a stored fill, which follow a failed R3 cancel, P3-S064)",
 "(the four direct cancel routes with a stored fill, which meet a stored fill only when the entry stayed watched after its first PARTIAL: the R3 cancel raised, A04 MO-13, or the R3 publish raised, P3-S062 R4 note, A04 MO-26; a refused R3 cancel untracks the order, MON:931-939, so no direct route follows it; P3-S064)",
 "AL check A.1, AL-08 (2)"),

# ---------------- AL-09 ----------------
("sub", "##### AL-09 — Fill-lifecycle texts that state behaviour the A10 code does not have: the FIX-028 docstring's \"retry up to 4 times with backoff; on final failure, trigger soft_kill\" for a handler with no retry or kill call, and the rehydrate docstring's \"broker-order-id-keyed _fill_map\" while every in-session entry is keyed by the internal id (ISSUE (minor))",
 "##### AL-09 — The FIX-028 docstring states a retry and a soft_kill for exit-placement failure, against OP-NS5's later-dated hard_kill (ISSUE (minor)) (corrected at check: AL check A.1, AL-09: narrowed to one text)\n"
 "- **Draft heading:** «Fill-lifecycle texts that state behaviour the A10 code does not have: the FIX-028 docstring's \"retry up to 4 times with backoff; on final failure, trigger soft_kill\" for a handler with no retry or kill call, and the rehydrate docstring's \"broker-order-id-keyed _fill_map\" while every in-session entry is keyed by the internal id (ISSUE (minor))»"),
("corr", "Both texts describe behaviour differently in a way that changes meaning (an escalation the handler does not make, and the opposite of OP-NS5's kill level; a key space the session does not use).",
 "The FIX-028 text describes behaviour differently in a way that changes meaning: its \"on final failure, trigger soft_kill (not hard_kill)\" (OP:1802-1804) conflicts with OP-NS5 (OP:141-160), whose update of 22-Jul-2026 keeps `hard_kill` (Rama, Decision 7), a later-dated source on the same behaviour; whether the protective methods retry is inside A11's code (pointer). The rehydrate docstring's \"broker-order-id-keyed _fill_map\" (OP:780) is not raised: the same docstring states at OP:784-788 that the original key is the ord_-prefixed internal id and that the broker id is the post-restart synthetic key, so, read whole, the phrase describes the post-restart lookup (wording only).",
 "AL check A.1, AL-09: the rehydrate-key text NOT SUPPORTED as meaning-changing"),
("sub", "Not raised (wording only, or counted elsewhere): the FIX-068 queue comment (A10-AP-24, part AX);",
 "Not raised (wording only, or counted elsewhere): the FIX-068 queue comment (A10-AP-24, part AX: AX-01);"),
("sub", "\"cannot double-process\" (A10-AP-26, part AX); LD P11b's \"force-exit the filled portion\" (A10-AP-40, part AX).",
 "\"cannot double-process\" (A10-AP-26, part AX: AX-02); LD P11b's \"force-exit the filled portion\" (A10-AP-40, part AX: AX-06)."),
("sub", "- **Cross-reference:** A10-AP-37; part AX (A10-AP-24, AP-26, AP-40).",
 "- **Cross-reference:** A10-AP-37; part AX (A10-AP-24, AX-01; AP-26, AX-02; AP-40, AX-06)."),

# ---------------- AL-10 ----------------
("sub", "HISTORICAL, not admitted as runtime evidence: IA26 L1440 reports counts of zero-fill log lines and orders statuses, and A04 records that no PARTIAL was observed live; none of these is surviving evidence read here.",
 "HISTORICAL, not admitted as runtime evidence: IA26 L1440 reports counts of zero-fill log lines and orders statuses, and A04 records that no PARTIAL was observed live; none of these is surviving evidence read here. For point 1 only, HISTORICAL context: IA26 L1548 and L1693 (\"no PARTIAL has ever been observed\" live; not admitted runtime evidence) (added at check: AL check A.1, AL-10)."),

# ---------------- MATCH rows ----------------
("sub", "the get-then-pop window and the idempotency texts are A10-AP-26 (part AX); the absent log on a missing entry is AL-01 |",
 "the get-then-pop window and the idempotency texts are A10-AP-26 (part AX; AX-02); the absent log on a missing entry is AL-01 " + CONF + ": AX-09 (part AX) counts as a MATCH the same lock-guarded fill-map accesses, OP8, and the three synchronous subscriptions with OrderManager's handler first) |"),
("corr", "handoff: A09 RE-28's floors count PENDING_FILL, OPEN and PARTIAL (`core/state_store.py` L635, L654, L706, L734-736), not 'PENDING' (AL.5)",
 "handoff: the floors and the executed set (`core/state_store.py` L635, L654, L706, L734-736) count PENDING_FILL, OPEN and PARTIAL but not 'PENDING'; already recorded on the readers' side by A03 P-07 and A09 RE-11; new from A10's side: the executed set, recorded by A03 P-17 as MATCH against FIX-181's \"live (or live-bound) position\" (L729-733), omits 'PENDING', and A09 RE-28's analysis, like the evidence of Open Issues Register A09-07, takes a committed-not-yet-OPEN row to be PENDING_FILL while A10 leaves it 'PENDING'; after the commit pops the reservation (`capital/fund_manager.py` L2206) such a row is counted by neither the floors nor the reservation term (section 7.5) " + OPEN + ": AL-M02 bears on Open Issues Register A09-07, answered OPEN by Rama on 07-Dec-2026 on a premise of PENDING_FILL rows, and on A03 P-17's MATCH; whether and how to put it to Rama through ChatGPT; records unchanged)",
 "AL check A.2.5; AL-M02"),
("sub", "double processing through the get-then-pop window is A10-AP-26 (part AX) |",
 "double processing through the get-then-pop window is A10-AP-26 (part AX; AX-02) |"),
("sub", "LD P11b's \"force-exit the filled portion\" against this path is A10-AP-40 (part AX) |",
 "LD P11b's \"force-exit the filled portion\" against this path is A10-AP-40 (part AX; AX-06) |"),
("sub", "the trades CHECK comment (`core/schema.sql` L152-159) lists the vocabulary without assigning statuses to routes |",
 "the trades CHECK comment (`core/schema.sql` L152-159) lists the vocabulary without assigning statuses to routes; for \"PENDING while working\": FIX-071 Part A, OP:1061-1063 (\"Transition trade to PENDING before broker call\"), none of the sources above stating it; the other side: texts in other topics' files describe the placed-but-unfilled status as PENDING_FILL (`core/state_store.py` L630-631, L641-642; `capital/fund_manager.py` L1565-1569), defining their own counts and stating nothing about what A10 writes; the inconsistency is counted on the readers' side (A03 P-07, ISSUE; A09 RE-11), not re-counted (added at check: AL check A.1, AL-14; A.2.8) |"),
("corr", "UNKNOWN_IN_FLIGHT and EXITING trades have no fill-map entry for these callers (P3-S015).",
 "UNKNOWN_IN_FLIGHT trades have no fill-map entry for these callers (P3-S015, which covers the timeout route); EXITING trades: the hard-kill flatten marks EXITING only rows with a non-zero `trades.qty_filled` (`capital/kill_switch.py` L1734-1739, A13's file read as interface), which A10 writes only after popping the entry (OP:2098-2100, 2139-2144); a row whose quantity another component wrote while A10's entry was still mapped is outside A10's files (A12, A13).",
 "AL check A.1, AL-19: basis precision"),
("sub", "(P3A-S014, P3A-S016, P3A-S018) | P3A-S001 to P3A-S021, P3A-M01 |",
 "(P3A-S014, P3A-S016, P3A-S018). One caller input added (FACT, carve-out (ii); added at check: AL check A.1, AL-20; AL-M01): at the target retry the clamp's `entry_fill` is `float(trades.entry_actual_price or 0.0)` (OP:2706, 2739 → OPL:560; P3A-S011, P3A-S012, P3A-S018), that is 0.0 when the stored price is NULL (a failed record, AL-15) or 0.0 (AL-08) | P3A-S001 to P3A-S021, P3A-M01 |"),

# ---------------- AL.5 handoffs ----------------
("corr", "(the PARTIAL FILL call's `TypeError` therefore arises on every run)",
 "(the PARTIAL FILL call's `TypeError` would arise each time the step is reached, that is each partial termination of an in-session entry, whatever the notifier's `enabled` setting: argument binding precedes the body, `alerts/telegram_notifier.py` L348-375)",
 "AL check A.1, AL-04: a runtime overstatement"),
("sub", "the floors' status sets (`core/state_store.py` L635, L654, L706, L734-736) omit 'PENDING' (with A09, below) | AL-02, AL-07, AL-12 |",
 "the floors' status sets (`core/state_store.py` L635, L654, L706, L734-736) omit 'PENDING' (with A09, below); the records it bears on: A03 P-07 (PENDING's absence from the active set, already recorded) and A03 P-17 (the executed set, MATCH against FIX-181's text, which also omits 'PENDING') (added at check: AL check A.2.5; AL-M02) | AL-02, AL-07, AL-12 |"),
("corr", "RE-28: A10's in-flight status from OP:1064-1071 to the OPEN write is 'PENDING' (FIX-071), or 'PENDING_FILL' only if that write failed; the floors and the executed set (`core/state_store.py` L635, L654, L706, L734-736) count PENDING_FILL, OPEN and PARTIAL but not PENDING, so the commit-to-OPEN window and the whole working stage are seen only through the reservation term; whether the composites were meant to see PENDING is A09's (RE-28 and A03 P-13 unchanged);",
 "RE-28: A10's in-flight status from OP:1064-1071 to the OPEN write is 'PENDING' (FIX-071), or 'PENDING_FILL' only if that write failed; the floors and the executed set (`core/state_store.py` L635, L654, L706, L734-736) count PENDING_FILL, OPEN and PARTIAL but not PENDING; only the working stage (reservation held) is seen through the reservation term: `commit_to_used` pops the reservation (`capital/fund_manager.py` L2206), so between the commit and the OPEN write a 'PENDING' trade is counted by neither the floors nor the reservation term, and the same holds for a trade left 'PENDING' after a committed but failed record (AL-15) for the rest of the session; after a restart a 'PENDING' row whose reservation was lost is counted by no floor; the records it bears on: A03 P-07 and P-17, A09 RE-11 and RE-28, and Open Issues Register A09-07 (A03 P-13, the lock and write-order UNKNOWN, is not the record that bears on the sets); whether the composites were meant to see PENDING is A09's (RE-28 unchanged) " + OPEN + ": AL-M02 and Open Issues Register A09-07);",
 "AL check A.2.5; AL-M02"),
("sub", "what the formula returns, and whether formula A or B was meant to govern, are A09's (PD-10, Rama OPEN, A09-23).",
 "what the formula returns, and whether formula A or B was meant to govern, are A09's (PD-10, Rama OPEN, A09-23). Precisions (added at check: AL check A.2.4): (1) \"the caller makes no R:R or minimum-ratio test\" rests on the code (OP:2863-2907 contains no ratio test), P3A-S008 covering only sign, finiteness, side and rounding; (2) \"the target sent is not the signal-time target that the R:R gate tested\" means a separate computation from the fill (OP:2872-2879) whose value equals the gate-tested target only when the fill price, the carried stop and the ratio reproduce it; the gate tests the placement-time target (OP:933-958, AE-11); (3) at the committed files the fill-time ratio is 1.5 (every one of the 16 strategy files sets `tgt_method: \"RISK_REWARD\"` and `tgt_risk_reward: 1.5`; `strategies/schema.py` L95, L229-233), so `_resolve_fill_rr`'s 2.0 fallback is reached only for a trade with no stored ratio (OP:4156-4164); (4) the target retry's `entry_fill` input (AL-20)."),
("sub", "Part AX: A10-AP-04 (`smart_tgt.enabled` and `trigger_pct` / `step_pct` consumption), A10-AP-24 (the timeout queue; A04 CS-08's count), A10-AP-26 (idempotency texts, the get-then-pop window; A09 FL-06's double-processing side), A10-AP-40 (LD P11b's force-exit),",
 "Part AX: A10-AP-04 (`smart_tgt.enabled` and `trigger_pct` / `step_pct` consumption: AX-04, with AL-06 (ii) holding the registration), A10-AP-24 (the timeout queue; A04 CS-08's count: AX-01 (iv)), A10-AP-26 (idempotency texts, the get-then-pop window; A09 FL-06's double-processing side: AX-02), A10-AP-40 (LD P11b's force-exit: AX-06),"),

# ---------------- AL.6 totals ----------------
("sub", "| KNOWN DEFECT (provisional) given | 1 | AL-04 part (i) (all four conditions (a) to (d) hold, each stated); within the ISSUE count |",
 "| KNOWN DEFECT (provisional) given | 1 | AL-04 part (i) (all four conditions (a) to (d) hold, each stated); within the ISSUE count " + OPEN + ": the check finds (c) not established and gives 0) |"),
("sub", "| KNOWN DEFECT considered and not given | 4 | AL-01 ((a), (b), (c) hold; (d) fails); AL-02 ((a) holds; (b) fails); AL-06 part (i) ((a), (b) hold; (c) fails); AL-08 ((a), (b) hold; (c) not established) |",
 "| KNOWN DEFECT considered and not given | 4 | AL-01 ((a), (b), (c) hold; (d) fails); AL-02 ((a) holds; (b) fails); AL-06 part (i) ((a), (b) hold; (c) fails); AL-08 ((a), (b) hold; (c) not established); on the check's reading 5, adding AL-04 (i) ((a), (b), (d) hold; (c) not established) " + OPEN + ": AL-04 (i)) |"),
("sub", "| KNOWN DEFECT not considered | 5 | AL-03 ((a) fails on A10's side),",
 "| KNOWN DEFECT not considered | 4 | AL-03 ((a) fails on A10's side),"),
("corr", "AL-03 ((a) fails on A10's side), AL-05 ((a) fails), AL-06 part (ii) ((a) fails), AL-07 (A10's writer works as designed), AL-09 (texts)",
 "AL-03 ((a) fails on A10's side), AL-05 ((a) fails), AL-06 part (ii) ((a) fails), AL-09 (texts); AL-07 carries A03 R-04's KNOWN DEFECT (provisional) on A10's side, not a new A10 KNOWN DEFECT " + OPEN + ": AL-07's wording)",
 "AL check A.1, AL-07; E; the count, 5 in the draft, becomes 4"),
("sub", "- **Not counted here, cited only:** AE-03, AE-08, AE-11 (part AE); AS-01, AS-11, AS-12, AS-17, AS-24 (part AS); A10-AP-04, AP-24, AP-26, AP-40 and ten D-49 items (part AX);",
 "- **Not counted here, cited only:** AE-03, AE-08, AE-11 (part AE); AS-01, AS-11, AS-12, AS-17, AS-24 (part AS); A10-AP-04 (AX-04), AP-24 (AX-01), AP-26 (AX-02), AP-40 (AX-06) and ten D-49 items (part AX, section 8.2.3);"),
("sub", "- **Records not tied to a single allocated item** (components of STUDY section 5 audited under method step 1): AL-11, AL-13, AL-16, AL-17, AL-18 (in part) and AL-20 (also carrying inherited items' A10 sides).",
 "- **Records not tied to a single allocated item** (components of STUDY section 5 audited under method step 1): AL-11, AL-13, AL-16, AL-17, AL-18 (in part) and AL-20 (also carrying inherited items' A10 sides).\n"
 "- **The check (summary):** 20 records checked, 13 CONFIRMED (AL-03 and AL-19 with a precision) and 7 CORRECTED (AL-01, scope of part (i) narrowed to the restart route; AL-04, part (i)'s KNOWN DEFECT not given on the check's reading; AL-07, the KNOWN DEFECT wording after A04 MO-04; AL-08, two precisions and one extension; AL-09, narrowed to one text; AL-12, the handoff wording; AL-14, a source added); none NOT SUPPORTED as a whole record (two parts inside corrected records: AL-01's timeout-queue and lost-attempt routes; AL-09's rehydrate-key text); none OUT OF SCOPE; 55 of 55 items disposed once (script); six inline and pointer dispositions confirmed; two missed items, AL-M01 (carried as an extension of AL-08 and an input of AL-20) and AL-M02 (carried in AL-12 and section 7.5), with no new count. Totals unchanged: ISSUE 9, UNKNOWN / NOT ESTABLISHED 1, MATCH 10; KNOWN DEFECT given 1 as carried, 0 on the check's reading " + OPEN + ": AL-04 (i))."),
# ---------------- pointer IDs (assembly) ----------------
("sub", "(A04 CS-08, to part AX's record for A10-AP-24;", "(A04 CS-08, to part AX's record for A10-AP-24, AX-01 (iv);"),
]
