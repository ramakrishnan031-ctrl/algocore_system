## 9. The cross-part synthesis (P7): reachability, states, races, idempotency, the A12 handoff, sources of truth, precision

Part P7 consolidates across P1 to P6 from their drafts, checks and the ledger, re-proving at the code every fact it relies on (evidence file `evidence/A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md`, EV-P7). Its sections 1 to 6 and 11 are summarised here (A4, D16, E18, E20, G27, G28, C11); its sections 7 to 10 and 12 are sections 10 to 14 of this STUDY.

### 9.1 Inputs and reachability at the committed configuration

- FACT: P7's inputs, the baselines proved again and the cross-part corrections it carries (P7-S001 to P7-S003).
- FACT: main.py builds the one OrderPlacer without `default_order_protocol` or `breakeven_manager`, so every new trade carries LIMIT_TRIPLE (P7-S004); the switches as committed are at P7-S005. The reachability of every A11 component on the committed wiring is tabulated at P7-S006; INTERPRETATION: the live A11 paths are rows 1 and 3 to 11, 16 and 18, with SmartTgtManager running but holding only recovered rows (P7-S007). UNKNOWN / NOT ESTABLISHED: whether production equalled the committed configuration and whether any DELIVERY entry, LTP-validation error, emergency exit or hard kill occurred (P7-S008).

### 9.2 States and transitions (A3, A4)

- FACT: every `trades.status` write on an A11 path is tabulated at P7-S009, with the other topics' writers of the same rows as pointers (P7-S010); INTERPRETATION: the code-defined transitions after the entry fill (P7-S011).
- FACT: the non-status trades columns written by A11 paths and what the flags mean as written; a trade that leaves OPEN or PARTIAL keeps its retry flag (P7-S012, P7-S013).
- FACT: the exit-leg orders-row writes (P7-S014); the A11 cancels write no orders row (P7-S015, with its Resolution line: SS L1125 is paper-only, Round 8 record, P-5); on an exit-leg COMPLETE, OrderStatusChanged is published before OrderFilled (P7-S016).
- FACT and INTERPRETATION: every `gtt_state` write and `gtt_state` as a state machine (P7-S017, P7-S018).
- FACT and INTERPRETATION (A3): the in-memory maps and sets that hold A11 state; a protected LIMIT_TRIPLE trade is known through three structures that no single writer keeps together (P7-S019, P7-S020).
- INTERPRETATION: of the A11 status writers, only the two raw EXITING writes without a from-state predicate (OP L3823, SEM L354) can reach the terminal-state trigger (P7-S021).

### 9.3 Races, duplicate actions and sequencing between the paths (D16, E18)

- FACT: the only cross-path guards in the code and the path-local re-reads before a broker action (P7-S022, P7-S023).
- FACT and INTERPRETATION: each pair of paths with its shared state, threads, guards and reachability (P7-S024); the exit of a LIMIT_TRIPLE trade is decided by whichever exit trigger reaches the broker first (P7-S025); the OCO cancel skips EOD legs (P7-S026); the shutdown window (P7-S027); get-then-pop on OrderFilled (P7-S028).
- FACT and INTERPRETATION: no per-trade lock or in-flight exit marker is shared across the A11 exit paths; the duplicate broker actions the code permits; in every A11 placement the broker call precedes the local record (P7-S029 to P7-S031). INTERPRETATION: no pair is labelled KNOWN DEFECT (provisional) (P7-S032). UNKNOWN / NOT ESTABLISHED: how often two threads acted on one trade within these windows (P7-S033).

### 9.4 Idempotency across paths (E20)

- FACT: what deduplicates each repeated event, retry or callback (P7-S034); no A11 broker call carries an idempotency key that the A11 code checks (P7-S035); INTERPRETATION: the writes idempotent by value (P7-S036).
- FACT and INTERPRETATION: restart and repeated events at the boundary of FH-37 (P7-S037); concurrent callbacks (P7-S038); what is not idempotent across a restart (P7-S039). INTERPRETATION (E20 answer): the close and the capital release are idempotent across paths by compare-and-swap, the first protective placement is single per ENTRY event, and one GTT is kept per trade by the cache (P7-S040). UNKNOWN / NOT ESTABLISHED: P7-S041. The recorder's duplicate rows and the KNOWN DEFECT test for this section are at P7-S042 and P7-S043.

### 9.5 The consolidated handoff to A12 (G27)

- FACT: every point where A12 code acts on A11 state, or A11 code hands a trade, an order or a GTT to A12, is tabulated at P7-S044 (pointers; the decisions are A12's).
- FACT and INTERPRETATION: no code cancels an emergency exit's EOD leg (P7-S045); exits placed by A12 close no trade on the A11 side in the same process (P7-S046); after a partial close by A12 (P7-S047); CHECK9's cascade guard and the emergency exit (P7-S048); the adopt flag and TRM's first attempt (P7-S049); the A12 paths that do not select an A11 trade in EXITING (P7-S050); the threads at the boundary (P7-S051). UNKNOWN / NOT ESTABLISHED: P7-S052. KNOWN DEFECT test: P7-S053.

### 9.6 Sources of truth and divergent updates (G28)

- FACT: what each A11 decision reads (P7-S054); state updated by more than one path, from different sources (P7-S055).
- FACT and INTERPRETATION: a DELIVERY trade closed by an OP exit leg (P7-S056); `closure_source` per close path (P7-S057); `exits_verified`, written only by `record_exits_verification` and read only by a report (P7-S058); quantity sources and where they can disagree (P7-S059, P7-S060); the entry price used for P&L (P7-S061). UNKNOWN / NOT ESTABLISHED: P7-S062. KNOWN DEFECT test: P7-S063.

### 9.7 Precision, tick sources, quote keys and non-finite values (C11; L1-054, L1-067, L1-085)

- FACT and INTERPRETATION (L1-054): every tick function on an A11 path, the rounding helpers (M2 A09 PD-03) and where the tick sources differ (P7-S097 to P7-S099).
- FACT (L1-067): quote keys and tick literals (P7-S100).
- INTERPRETATION (L1-085): how each A11 exit path treats a NaN or +inf price; no A11 exit path tests for a non-finite value; the `> 0` tests drop a NaN but keep +inf (P7-S101, P7-S102, both with Claude's precision P-1, Round 8 record, section 5: +inf on the first placement; the gate runs when either limit exists; a LONG SL at +inf is unplaceable; a SHORT SL is clamped to the upper edge only when an upper limit is present).
- FACT: the KNOWN DEFECT test for section 11 (P7-S103, with P-1); UNKNOWN / NOT ESTABLISHED: P7-S104; precision of stored values (P7-S105).
