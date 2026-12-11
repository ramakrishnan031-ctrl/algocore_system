## 8. Slippage and shadow records (P6)

Part P6 studies `orders/slippage_recorder.py` (SR) and `orders/shadow_tracker.py` (ST): their construction, events, decisions influenced, writes, restart, configuration, threads, errors and the A15 boundary (evidence file `evidence/A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md`, EV-P6).

### 8.1 Construction, wiring and reachability

- FACT: the two files and their functions (P6-S001, P6-S002). main.py builds the tracker on the main thread with no try, gives it the instrument cache and calls it from the tick dispatcher, which has no try (P6-S003 to P6-S006; INTERPRETATION P6-S007); the tracker stores `bus` and `live_feed` and never reads them (P6-M01).
- FACT and INTERPRETATION: main.py builds the recorder inside a try; it subscribes asynchronously and is reachable only through the bus (P6-S008 to P6-S010).
- FACT and INTERPRETATION: both are subscribed before any Live publisher can publish; `shadow_tracker.enabled` is false as committed, so at the committed configuration the slippage recorder is the only one of the two that writes records (P6-S011 to P6-S014).

### 8.2 The slippage recorder

- FACT and INTERPRETATION: the recorder is the only asynchronous subscriber; its work runs on its own executor threads (P6-S015, P6-S016).
- FACT and INTERPRETATION: on OrderFilled it enriches from the orders row, writes a 20-key execution-log row with an adverse-slip figure, and loses some information (a 0.0 slippage stored as NULL) (P6-S017 to P6-S024).
- FACT and INTERPRETATION: it then reads one quote through A04's `get_quote_raw` and writes the market-context row, whose `ltp` column holds the fill price when the event carried one (P6-S025 to P6-S028).
- FACT: on PositionClosed it reads the trade and writes the trade-slippage roll-up from the trades row and the price bands (P6-S029 to P6-S031); the arithmetic, sign conventions, price band and reward-to-risk damage are at P6-S032 to P6-S036; INTERPRETATION: the roll-up's references are the trade's initial stop and target (P6-S037).
- FACT and INTERPRETATION (ledger L1-048, P6 side): the recorder receives the monitor's substituted figures and cannot tell them (P6-S038, P6-S039).

### 8.3 The shadow tracker

- FACT: both handlers are synchronous; `enabled` false makes every entry point return (P6-S040, P6-S041).
- FACT and INTERPRETATION: on PositionClosed it writes inning 1 from the trades row and the event and may cascade to inning 2; a repeated event cannot add a second inning 1 (P6-S042 to P6-S048, with Resolution lines at P6-S048).
- FACT and INTERPRETATION (ledger L1-057): `on_tick` tests hits with bid or ask when positive, else the LTP; the feed sets bid and ask to 0.0 unless the raw tick has depth (P6-S049 to P6-S052, P6-S051 labelled FACT; INTERPRETATION).
- FACT and INTERPRETATION: inning start, inning close (the "reconciler recovery" named in a log text has no counterpart), the EOD completion and `_eod_fired`, which nothing resets (P6-S053 to P6-S064).
- FACT (ledger L1-010, L1-082): `_compute_sl_tgt` derives from strategies only when a strategy dict is passed, and main.py passes none (P6-S065 to P6-S068).
- FACT and INTERPRETATION: alerts, effect telemetry, and time and market-hours reads (P6-S069 to P6-S072).

### 8.4 Events: publishers, thread and dispatch mode (G26)

- FACT and INTERPRETATION: OrderFilled has one Live publisher (the order monitor) and a paper-only one; PositionClosed has three publishers (OP's exit-fill handler, the reconciler's manual close and the CNC GTT monitor); EodSquareoffComplete has one; the dispatch summary and one ordering consequence are at P6-S079, P6-S080 (P6-S073 to P6-S080).

### 8.5 Decisions influenced (G26)

- FACT and INTERPRETATION: `is_tracking` at the signal processor returns False at the committed `enabled: false` (P6-S081 to P6-S083; ledger L1-069, L1-070); `get_price_band` at the order placer influences no fraction at the committed values (P6-S084, P6-S085); the other readers are reporting and dashboard modules, so the four records influence no trading decision (P6-S086 to P6-S088, with Resolution lines at P6-S087).

### 8.6 Writes, status setters and sources of written figures (G28 and A4 input)

- FACT: six writes, all through A03's store, five plain INSERTs with no predicate and best-effort failures (P6-S089 to P6-S091). FACT and INTERPRETATION (ledger L1-025): innings have no status column, and the close setter has neither a from-state predicate nor a match check (P6-S092, P6-S093, P6-S093 as corrected). Sources of each figure and the pairs that can disagree are at P6-S094 to P6-S096; the recorder has no duplicate check (P6-M02).

### 8.7 Tracking and restart (A3, H31)

- FACT: in-memory and durable state (P6-S097, P6-S098); start-up restores only `_eod_fired`; innings left open by an earlier process stay open (P6-S099, P6-S100; ledger L1-027); how the tracker learns the EOD completed (P6-S101, P6-S102, P6-S102 as corrected; ledger L1-019). INTERPRETATION: the bus has no durable queue, so events are lost across a stop (P6-S103, P6-S104).

### 8.8 Configuration keys read (H29)

- FACT: neither file reads configuration itself; the `shadow_tracker.*` keys and `slippage_bands` reach them through main.py, with committed values; production values are UNKNOWN / NOT ESTABLISHED (P6-S105 to P6-S110). They read no `entry_gate` or `slippage_control` key (P6-S111, P6-S112; ledger L1-056). The schema comment on the innings cap against the key (P6-S113 to P6-S115; ledger L1-017, R-22, R-25).

### 8.9 Threads, locks, errors and precision (H30, H32, C11)

- FACT and INTERPRETATION: the threads per path and the tracker's synchronous delay of its publishers (P6-S116, P6-S117, P6-M03); SR has no lock, ST one RLock (P6-S118 to P6-S120); exceptions and their final handlers (P6-S121 to P6-S124, P6-S122 with its E4 precision); precision (P6-S125, P6-S126); invalid and missing values (P6-S127 to P6-S129).

### 8.10 The A15 boundary

- FACT and INTERPRETATION: the excursion script, the other readers of the four tables and the effect-telemetry handle, none feeding a trading decision (P6-S130 to P6-S133).

### 8.11 Inherited items and M1 records (P6 side)

- FACT: P6-S134 to P6-S136 record facts for the items; P6 answers 12 primary L1 items, adds two, and six M1 records first; the L1-019 and L1-025 answers follow the corrections (section 15; handoffs file).

### 8.12 UNKNOWNs and points for the AUDIT

- P6-S137 (UNKNOWN / NOT ESTABLISHED) and P6-S138, P6-S139 (points for the AUDIT) are carried in sections 17 and 18.

### 8.13 Boundary pointers and scope questions

- P6-S140 to P6-S143 are carried in sections 14 and 19 (P6-S142 as corrected at E4: Round 6 record, section 4, H5-1).
