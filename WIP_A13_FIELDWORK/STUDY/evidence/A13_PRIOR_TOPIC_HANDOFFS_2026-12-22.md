# A13 evidence: prior-topic handoffs ledger

**Status:** DRAFT — evidence for the A13 STUDY; not yet checked by the independent helpers.
**Date:** 2026-12-22
**Revision history:** First version, 2026-12-22: written by Claude from the approved project records and the A13 evidence files (D-65 D1 and D4, method M2).
**Purpose and scope:** The inherited-items ledger of D-65 D4: (a) the 90 entries of the A13 owner rows of the approved A01 to A10 records, the 7 rows under "Owner topic A13" in the A11 AUDIT's section 13.1 and the A13 row of the A12 record's section 15.3, with the six findings of A12's treatment group TG10 that ChatGPT's direction names; (b) the 22 Open Issues Register entries whose Owner field names A13, with the entries that name A13 elsewhere as context; (c) the AUDIT records of A01 to A12 whose Owner text names A13 with no owner-row handoff. For each item the ledger gives the A13 statement that reads its A13 side and a disposition. Each item keeps its original owner, ID, classification, status and treatment; nothing is reopened, answered or reclassified here. Statement IDs HO-S001 onward.
**Source:** algocore_system `main` at `c6945056564d0776865d7ec4999f1a7f5462bef9` (written `c6945056`): the topic records, AUDITs and STUDY evidence of A01 to A12, the Audit Findings Register, the Open Issues Register and the Decision Register, read only on 22-Dec-2026; the A13 evidence files (KL, BR, HR, INV) for the pointers. Counts are the output of read-only counting scripts run on 22-Dec-2026; each count names its step.
**Related documents:** the A13 STUDY (`A13_STUDY_2026-12-22.md`); the other A13 evidence files; the Decision Register, D-13, D-64 and D-65; the A01 to A12 RECONCILED TOPIC RECORDS; the A11 AUDIT, section 13.1; the A12 record, sections 15.3 and 16; the investigation direction for A13, section 5.

## 0. Conventions

- Labels and boundaries as in `A13_KILL_SWITCH_STATE_AND_HARD_KILL_FLATTEN_2026-12-22.md`, section 0. A13 statements are cited by ID: KL (kill switch and flatten), BR (breakers, callbacks, enforcement points), HR (halt, resume, restart), INV (inventory).
- Disposition of an item on the A13 side: **R** — the cited A13 statements re-read the same mechanism on the A13 side at `970aabf3`; **A** — the A13 side is examined further in the AUDIT (the pointer names the nearest A13 statement); **C** — context only: A13's code does not carry the item's mechanism. A disposition is A13's working note only.
- "Original classification; status" is copied from the Audit Findings Register row of the item where one exists, otherwise marked "AUDIT row"; it is shortened to its first clause. Short texts are cut at a word boundary and marked "…"; the record named in the row is the authority.

## 1. Counts

- HO-S001 FACT (count step C3, owner rows): a read-only script read the row whose first cell is "A13" in the owner-row table of each approved A01 to A10 RECONCILED TOPIC RECORD, split it into item IDs (expanding "X-nn to X-mm" ranges and keeping A01's "C23 (e) and (g)" as one entry) and looked each up in the Audit Findings Register. Output: 90 items; 78 with a register row, 12 without; per topic A01 21, A02 2, A03 2, A04 30, A05 4, A06 6, A07 2, A08 1, A09 16, A10 6. The totals agree with D-65 D4 (a).
- HO-S002 FACT (count step C3b): the generator of section 4 reported "ROWS 90; R 64, A 17, C 9", with no item left without a pointer.
- HO-S003 FACT (count step C4, Owner text): a read-only script read every Owner line of the A01 to A12 AUDITs that contains the token "A13" and attributed it to the record of the nearest preceding heading: 118 records, of which 87 are covered by an owner row, a section 13.1 row or the section 15.3 row, and 31 are not. The 31 are in section 5; one is a section-level line (A01, "12. Coverage gaps").
- HO-S004 FACT (count step C5, Open Issues Register): 22 entries name A13 in the Owner field; 6 more name it elsewhere, of which A09-22 uses "A13" only as an item label. They are in section 6.

## 2. The A12 handoffs (direction, section 5; A12 record, section 15.3)

The six findings of TG10 have treatment T1, "Accepted as Phase 2 investigation input: Not approved." (D-64). They are read here on A13's side; their classification, their open questions (OIR A12-05 and A12-07) and their treatment stand.

| # | A12 item | What A13's code shows | A13 statements | Disp. |
|---|---|---|---|---|
| 1 | EQ-01: `auto_resume_kill_switch` is not read | the kill switch has no setting for an automatic resume; end of day calls `resume` directly | HR-S029, HR-S050, KL-S029 | R |
| 2 | EQ-02: end of day clears whatever kill is active at its end, a HARD_KILL included (its KNOWN DEFECT reading stays contested: A12-07) | `resume` takes any state from any caller and compares nothing; its docstring says "Manual operator action only" | KL-S028, KL-S029, HR-S029 | R |
| 3 | AR-13: CHECK5 neither kills nor alerts (A12-05 stays OPEN) | the event's source is one that the drift handler does not escalate | BR-S043 | R |
| 4 | AR-42: G3 alerts and does not kill (A12-05 stays OPEN) | the same source rule | BR-S043 | R |
| 5 | EJ-08: on a normal day the 15:15 force close's kill is the one active at end of day | the first reason wins, and only a kill that end of day set itself is resumed | BR-S010, KL-S014, KL-S015, KL-S030 | R |
| 6 | EJ-10: the runbooks and the code disagree on which restart gives exit 4 | the two clears at the start, by date and by scheduled reason, and the gate after them | HR-S001 to HR-S004, HR-S011, HR-S016, HR-S048 | R |
| 7 | AR-08: whether a producer of the closure source `OWN_KILL` is intended | the flatten stores no closure source; no caller in production code passes `OWN_KILL` (search of the clone's Python files, 22-Dec-2026; tests excluded) | KL-S049 | A |
| 8 | EQ-26, AR-26: the flatten writes no order row that end of day, the MIS square-off or the reconciler could see | confirmed on A13's side: the exit's order ID is only logged | KL-S049, KL-S050, BR-S041 | R |
| 9 | AUDIT 4.4, row 8: the daily-loss alert "Closing all positions" | the alert is sent before `fire_now`, which leaves delivery positions alone | BR-S012 | R |

- HO-S010 INTERPRETATION: rows 1, 2 and 5 meet in one rule of the kill switch: it keeps one reason and no owner (KL-S002), so neither it nor its callers can tell whose kill a resume ends. What the rule should be is Phase 2's subject (TG10) and is not proposed here.
- HO-S011 FACT: OIR A11-04 (context, section 6), A12-05 and A12-07 stay OPEN and are not asked again.

## 3. The seven rows under "Owner topic A13" (A11 AUDIT 13.1)

| # | Part, place | A13 side named in the row (shortened) | A13 statements | Disp. |
|---|---|---|---|---|
| 1 | AU1, 5.5 | the resting-exit cancel reads the `orders` table, so a stop-loss without a row, or one that timed out, is not seen; one cancel per trade, against legs placed later; the "blocks all orders" texts against a placement under a kill | KL-S045, BR-S034, KL-S055 | R |
| 2 | AU2, 6.5 | `is_active()` under SOFT_KILL; the hard kill's state, event and cancel; the status set against EXITING; the stored `triggered_by`; the sweep of broker positions, which reaches an EXITING trade's position | KL-S026, KL-S022, KL-S043, KL-S052, KL-S028 | R |
| 3 | AU3, 7.5 | the trailing and breakeven managers read no kill state; the queue-full soft kill | BR-S034, BR-S014 | R |
| 4 | AU4, 8.5 | the structure exit reads no kill state; the cancel helper compared; a soft kill and an orphan exit leg; kill exits classified by the filled leg | BR-S034, KL-S054, BR-S036, KL-S049 | A |
| 5 | AU5, 9.5 | the hard kill reached through the fill path's emergency exit; the soft kill for more than one active GTT | BR-S018, BR-S019 | R |
| 6 | AU6, 10.5 | the daily-loss sequence while the fund manager's lock is held; the forced exit's quote read | BR-S012, KL-S049 | R |
| 7 | AU7, 11.5 | the hard kill after the emergency exit and its shutdown-window route; the conditional EXITING write; the flatten that spares a CNC trade | BR-S018, KL-S049, KL-S046 | A |

## 4. The 90 entries of the A01 to A10 owner rows

| # | Item | Finding (short) | Original classification; status | Disp. | A13 statements |
|---|---|---|---|---|---|
| 1 | A01 C3 | KNOWN DEFECT: the token-invalidation guard (FIX-062) can never fire. | ISSUE; AGREED | R | BR-S015 |
| 2 | A01 C4 | The exit-code list: exit 6 restarted, exit 9 undocumented, wrong descriptions of 0, 1, 5 and 7, an old "3 4" left in comments, the April start limit … | ISSUE; AGREED | R | HR-S008, HR-S030 |
| 3 | A01 C5 | --status and --dry-run are not read-only. | ISSUE; AGREED | R | HR-S001, HR-S002 |
| 4 | A01 C7b | With no session record, the start is "fresh" before the kill state is read; a same-day kill without a record gives exit 3, not 4. | ISSUE; AGREED | R | HR-S003 |
| 5 | A01 S-05 | The kill state is auto-cleared before the start-up scenario is detected | AUDIT row | R | HR-S001, HR-S004 |
| 6 | A01 C17 | The stop signal is set before the close-out finishes. | ISSUE; AGREED | R | KL-S042, HR-S027 |
| 7 | A01 C22 | The 09:15 re-sync and the drift kill ladder: a deposit can trip it | AUDIT row | R | BR-S011 |
| 8 | A01 C23 (e) and (g) | Fixed 14:45 and 09:15 times; the warning lists delivery positions and omits part-filled trades. | ISSUE; AGREED | R | BR-S007, BR-S010, BR-S025 |
| 9 | A01 C27 | Failure handling in the callbacks: an unwrapped `soft_kill` skips the alert; the lock scope | AUDIT row | R | BR-S012, BR-S022, BR-S024 |
| 10 | A01 C29 | An event-delivery failure is not reported to the sender; one log line is lost at start-up; two descriptions do not match the code. | ISSUE; AGREED | R | BR-S040, KL-S033 |
| 11 | A01 C30 | The clock-skew warning tiers are not wired; a status flag misreports; the NTP check is hard-coded. | ISSUE; AGREED in part; OPEN QUESTION in part (A01-15: the NTP … | R | BR-S013 |
| 12 | A01 C41 | No kill check after the second reconciliation. | ISSUE; AGREED | R | HR-S014 |
| 13 | A01 B-05 | The --resume help text leaves out two of its effects. | ISSUE; AGREED | R | HR-S005 |
| 14 | A01 B-19 | The token watcher claims to mirror main.py's check; it has not since 25-Jul-2026. | ISSUE; AGREED | R | HR-S028, HR-S031 |
| 15 | A01 B-28 | The instance lock is released slightly before the process ends, against "held for the whole life". | ISSUE; AGREED | R | HR-S010 |
| 16 | A01 B-03 | The invalidation helper's intended exit 6 is not what the next start gives (exit 2, via C2). | ISSUE; AGREED | R | BR-S015 |
| 17 | A01 B-40 | Whether the declared service unit was installed on the VM, and how it behaved. | UNKNOWN / NOT ESTABLISHED; UNKNOWN / NOT ESTABLISHED | A | HR-U05 |
| 18 | A01 M-12 | Several event descriptions do not match the code that sends them. | ISSUE; AGREED | R | KL-S033, BR-S040 |
| 19 | A01 M-28 | Unknown product types fall back to "INTRADAY", "" or nothing, depending on the place. | ISSUE; AGREED | R | KL-S046 |
| 20 | A01 M-30 | NRML is mapped to DELIVERY while a comment calls it unrecognised (the exit behaviour is A13's). | ISSUE; AGREED | R | KL-S046 |
| 21 | A01 IS-9.14 | Intent source: the April operations documents on what a soft and a hard kill do (positions managed; "cancel everything"; `/health` read after each kill) | intent source (no finding) | R | BR-S036, KL-S045, HR-S008 |
| 22 | A02 K-06 | Broker product codes compared as literals beside `product_map` | ISSUE; AGREED | R | KL-S046 |
| 23 | A02 K-14 | `eod_squareoff.auto_resume_kill_switch` has no consumer | ISSUE; AGREED | R | HR-S029, HR-S050 |
| 24 | A03 N-08 | `--status` and `--dry-run` write to the database, and can migrate it, against A01-05's agreed treatment | ISSUE; AGREED | R | HR-S001 |
| 25 | A03 Q-03 | `system_events` vocabulary: two required types are never written, two written types are undocumented, and nothing enforces a set | ISSUE; AGREED | R | HR-S044, HR-S045 |
| 26 | A04 AU-09 | The expiry latch is set before the soft-kill callback runs, so a soft kill that fails is not attempted again while the token stays rejected | ISSUE; AGREED | R | BR-S021, HR-S041 |
| 27 | A04 AU-10 | The token monitor's alert says the order monitor keeps managing stop-loss and target orders, while the order monitor stops itself and hard-kills … | ISSUE; AGREED | R | BR-S009 |
| 28 | A04 AU-11 | No in-session recovery: the running process never re-reads the token file or gives the client a new token, while the incident procedure expects the … | ISSUE; AGREED | R | BR-S009, HR-S019 |
| 29 | A04 AU-13 | The auth classifier tells a token failure from an IP-allowlist refusal by message text alone, and classes every "permission denied" as the IP case | ISSUE; AGREED | R | KL-S036 |
| 30 | A04 TT-14 | UNKNOWN: the inactive branch starts the unit for every non-running, non-failed state other than "status 0 dated today" (a signal-ended stop, a unit … | UNKNOWN / NOT ESTABLISHED; UNKNOWN / NOT ESTABLISHED (no treatment) | A | HR-S031 |
| 31 | A04 TT-15 | The crash branch's alert always says "restart backoff limit reached", also when no restart was attempted because the token was missing or stale or … | ISSUE; AGREED | C | HR-S032 |
| 32 | A04 TT-17 | The watcher keeps its alert flags and its restart count in a folder under the host's `/tmp` that it creates only at start; if the folder disappears … | ISSUE; AGREED | C | HR-S031 |
| 33 | A04 TT-19 | The watcher's HALT alert and log line tell the operator to run `main.py --resume`, while `deploy/resume.sh` and the later runbooks direct the … | ISSUE; AGREED | R | HR-S033 |
| 34 | A04 TT-24 | The incident procedure for a token that fails mid-session runs the morning script first, whose date-only test treats a PC token dated today as … | ISSUE; AGREED | A | HR-S052 |
| 35 | A04 TT-39 | The watcher's exit-4 and exit-3 branches / Header L9 to L12; FIX-188 commit: "exit 4 (HALT) / exit 3 (startup-fail) TODAY -> do NOT restart; ONE … | AUDIT row | R | HR-S031, HR-S034 |
| 36 | A04 OA-16 | The protection band is opt-in at the chokepoint: only the MIS auto-square-off sends one, and every other MARKET request leaves the adapter without … | ISSUE; AGREED | R | KL-S049 |
| 37 | A04 RD-01 | `get_quote_raw`: a broker 429 freezes and counts the `order` bucket, not the `quote` bucket the call took | ISSUE; AGREED | C | BR-S038 |
| 38 | A04 RD-05 | `get_positions` turns a `None` or unexpected response, and five other list reads a `None` one, into `[]`, the same value as "no positions" or "no … | ISSUE; AGREED | R | KL-S053 |
| 39 | A04 RD-07 | `get_open_orders` keeps `OPEN` and `TRIGGER PENDING` only, while its own docstring and its callers use it as the list of orders that still exist | ISSUE; AGREED | C | KL-S045 |
| 40 | A04 CS-01 | Two cancel helpers mark resting exits CANCELLED without reading the `CancelResult` | ISSUE; AGREED | R | KL-S054 |
| 41 | A04 CS-03 | The callers answer the same adapter exception classes in different ways: an authentication failure, a timeout, a broker 429 and a client-side limit … | ISSUE; AGREED | R | BR-S001, BR-S009, BR-S037 |
| 42 | A04 CS-10 | The marketable-exit price is built in two ways for one gesture: the kill switch leaves the rounding to the adapter's nearest-tick snap, the other … | ISSUE; AGREED | R | KL-S049 |
| 43 | A04 RL-01 | No escalation of sustained broker 429s to a soft kill anywhere in the code: G7's 1 s / 5 s / 30 s / soft-kill ladder and `backoff_sequence_sec` are … | ISSUE; AGREED | R | BR-S005, HR-S050 |
| 44 | A04 RL-02 | The limiter's outcomes at the two failure breakers: a client-side bucket timeout counts toward the kill switch's soft kill and the order monitor's … | ISSUE; AGREED | R | KL-S036, BR-S038 |
| 45 | A04 RL-03 | During a stop, the order monitor counts shutdown aborts as broker API failures, so three aborted history polls fire a hard kill | ISSUE; AGREED | R | BR-S038 |
| 46 | A04 MO-07 | The two failure counters count failed polls across all orders, not cycles: the threshold can be reached in one cycle and the critical callback … | ISSUE; AGREED | R | BR-S006, BR-S007 |
| 47 | A04 MO-13 | A failed or timed-out cancel is handled six different ways; on the two PARTIAL paths the order is dropped from polling with no transition and no … | ISSUE; AGREED | A | BR-S020, BR-S035 |
| 48 | A04 MO-17 | The force close's "once per calendar day" lives only in memory and fires again after a restart past the configured time; three texts still promise … | ISSUE; AGREED | R | BR-S010, HR-S028 |
| 49 | A04 MO-19 | The orphan callback as wired: the monitor passes `(internal id, broker id)` to a callback that takes `(order_id, reason)`, gives no cause, and calls … | ISSUE; AGREED | R | BR-S020 |
| 50 | A04 PR-07 | While `force_intraday_only` is on, `place_order` coerces every intent other than the exact string "INTRADAY" to INTRADAY before the resolver runs … | ISSUE; AGREED | A | KL-S047 |
| 51 | A04 PR-09 | Variety and product are never checked against each other: a Cover Order entry is resolved to "MIS" or "CNC" with variety "co", while a stored "CO" … | ISSUE; AGREED | R | KL-S046 |
| 52 | A04 PR-10 | `broker_net_qty` nets every row of a symbol across products (and, having no exchange, across exchanges), while each caller exits under one product's … | ISSUE; AGREED | R | KL-S047, KL-S048 |
| 53 | A04 PR-11 | The helpers discard a failed positions read without any record, and their fallback result cannot be told from a broker-confirmed one; the reader they … | ISSUE; AGREED | R | KL-S047 |
| 54 | A04 PR-13 | A symbol's broker position is derived by at least four rules: the helper sums every row, end of day keeps the last intraday row's absolute quantity … | ISSUE; AGREED | R | KL-S047, KL-S052, KL-S056 |
| 55 | A04 CG-15 | UNKNOWN: in Live every stored charge is an estimate from configured rates (on CHECK1, CHECK4 and GTT closes sometimes on an estimated exit price) … | UNKNOWN / NOT ESTABLISHED; UNKNOWN / NOT ESTABLISHED (no treatment) | C | BR-S012 |
| 56 | A05 LF-06 | UNKNOWN: whether `_on_noreconnect` could run more than once per outage, repeating the escalation | UNKNOWN / NOT ESTABLISHED; UNKNOWN / NOT ESTABLISHED (no treatment) | R | BR-S014, KL-S013 |
| 57 | A05 LF-07 | UNKNOWN: the 600-second gap test repeats at every later attempt of one outage and measures from the latest close; whether it can be reached with 10 … | UNKNOWN / NOT ESTABLISHED; UNKNOWN / NOT ESTABLISHED (no treatment) | R | BR-S014 |
| 58 | A05 XC-04 | Symbol text, `NSE:<symbol>` quote keys and the 0.05 tick fallback are each handled separately at several sites; no shared helper normalises a symbol … | ISSUE; AGREED | A | KL-S049 |
| 59 | A05 XC-06 | Three consumers are documented as fed by the live feed or its candles, but nothing constructs them: the shadow engine's and the breach monitor's … | ISSUE; AGREED | C | BR-S014 |
| 60 | A06 WI-04 | End-of-day alerts skip the kill switch and the excluded-symbol list as well as the entry window; only the window skip has a stated reason | ISSUE (minor); AGREED | R | BR-S029 |
| 61 | A06 WI-25 | The receiver has exactly the two routes WR2 names; the operator procedures of 18-Apr-2026 send kill requests to routes on port 5000 that never existed | ISSUE (minor); AGREED | R | BR-S023 |
| 62 | A06 PQ-12 | Worker-side expiry: order of checks, limit, time zone, base / M20 SP6 step 1, L65 to L70: pre-flight in order: kill switch, entry window, then … | AUDIT row | R | BR-S029 |
| 63 | A06 EV-04 | Placement timeout: a failing kill-switch call or `TIMEOUT` write sends the reservation to the `PLACEMENT_FAILED` handler, which releases it, against … | ISSUE; AGREED | R | KL-S016, BR-S002 |
| 64 | A06 EV-05 | Two release calls for one reservation: after a `BrokerError` from `place()` (including a client-side limit that FIX-069 re-queues), after a failing … | ISSUE; AGREED | A | BR-S030 |
| 65 | A06 ET-03 | The `INTRADAY SIGNAL` alert, which reads as an entry ticket, is sent before the throttle on all three paths; a signal the throttle then refuses has … | ISSUE (minor); AGREED | C | BR-S029 |
| 66 | A07 RP-01 | The FIX-069 rate-limit retry re-enters processing from the start and screens the same signal again: up to four screening runs per signal, each … | ISSUE; AGREED | R | BR-S002, KL-S038 |
| 67 | A07 RP-11 | UNKNOWN: the effective production values of the configuration on which the end-to-end paths depend (A07-SU-03) | UNKNOWN / NOT ESTABLISHED; UNKNOWN / NOT ESTABLISHED (no treatment) | C | BR-S004 |
| 68 | A08 RT-31 | The confirmation handoff: the binding, the caller, the thread, what the monitor passes in and what comes back (D-41 P1; A07 SL-30's and note N5's A08 … | AUDIT row | A | BR-S029 |
| 69 | A09 PD-01 | The module's "Single source of truth for SL and target price calculations" against the copies: the signal-time stop and targets written inline in the … | ISSUE (minor); OPEN QUESTION | A | KL-S049 |
| 70 | A09 PD-20 | The two default constants: `EMERGENCY_EXIT_BUFFER_PCT` and `DEFAULT_SL_LIMIT_OFFSET_PCT` (components of STUDY section 3.1; A02 K-47's `capital` keys … | AUDIT row | R | KL-S049 |
| 71 | A09 PS-08 | What leaves the sizer as an exception: the six PS8 `ValueError`s and `_require_delivery`'s, as documented, and also raw Python errors from inputs … | UNKNOWN / NOT ESTABLISHED; UNKNOWN / NOT ESTABLISHED (no treatment) | A | BR-S002, BR-S037 |
| 72 | A09 RE-09 | UNKNOWN: the engine's and the two rules' exception contract: a store, snapshot, reservation-count or MTM exception (and, unreachably in the `main.py` … | UNKNOWN / NOT ESTABLISHED; UNKNOWN / NOT ESTABLISHED (no treatment) | A | BR-S029 |
| 73 | A09 RE-18 | Check 1 (KILL_SWITCH) and check 2 (SIZING_VALID) / RE8 L27 to L28 and M17 RE8 L108 to L116: the check calls the injected kill switch's `is_active()` … | AUDIT row | R | BR-S029 |
| 74 | A09 FL-01 | A topped-up reservation's chain (RESERVE, TOP_UP, COMMIT) is replayed without its TOP_UP row while the COMMIT row's excess includes it, so the … | ISSUE; OPEN QUESTION | A | BR-S018 |
| 75 | A09 FL-06 | `commit_to_used` is single-shot per reservation and treats a commit for an absent record as corruption: a second commit for an already committed … | ISSUE; OPEN QUESTION | R | BR-S018 |
| 76 | A09 FL-07 | A fill priced above the reservation beyond the buffer, in a bucket whose availability is smaller than the deficit, drives the availability below … | ISSUE (latent in part); OPEN QUESTION | R | BR-S018 |
| 77 | A09 FL-10 | The post-trade daily-loss check runs its callback inside the capital lock: FIX-128's sequence (the alert, the whole EOD square-off through … | ISSUE; OPEN QUESTION | R | BR-S012 |
| 78 | A09 LR-02 | The seed and the 09:15 sync accept any broker figure: no guard for a zero (reported, or defaulted by the adapter), a negative or a non-finite value … | ISSUE; OPEN QUESTION | A | BR-S011 |
| 79 | A09 LR-04 | The intraday bucket at a mid-day restart: the carry is forced to 0.0, so under the premise that FIX 1's own constructor comment states and the later … | ISSUE; OPEN QUESTION | A | BR-S011 |
| 80 | A09 LR-08 | A trade that the replay skips (no signal ID, no RESERVE row, no chain rows, or no product and no RESERVE row) or excludes (a trade in EXITING at the … | ISSUE; OPEN QUESTION | A | HR-S037, HR-S038 |
| 81 | A09 LR-11 | The invariant's mechanics: the per-bucket equality is never reached and the global guards act on the summed partitions, as the M-C3 comment and the … | ISSUE in part; OPEN QUESTION | R | BR-S018, BR-S026 |
| 82 | A09 LR-14 | The DH4 counter counts LOG_ONLY events, not cycles, across three sources: three drifting records escalate within one 15-second cycle, while a … | ISSUE; OPEN QUESTION | R | BR-S011 |
| 83 | A09 LR-15 | The event's payload and the handler's use of it: the three escalating sources all carry rupees and the handler tiers on `abs(delta)`, so units and … | ISSUE (minor); OPEN QUESTION | R | BR-S011 |
| 84 | A09 GA-02 | UNKNOWN: the governor's measure of a strategy's day (today's gross P&L of the trades whose `updated_at` falls today, against the mean of the losing … | UNKNOWN / NOT ESTABLISHED; no treatment | C | BR-S005 |
| 85 | A10 AS-02 | Exceptions that are not `BrokerError` subclasses (an unknown protocol's `ValueError`, the limiter's `RateLimitAbortedError`, a raising kill-switch … | ISSUE; OPEN QUESTION | A | BR-S029, KL-S018 |
| 86 | A10 AS-23 | The persist-failure and registration-failure routes; `hard_kill` on one, not the other; a missing kill switch (A10-AP-21) (STUDY 4.6) / OP-BL8b (OP … | AUDIT row | R | BR-S018, BR-S027 |
| 87 | A10 AL-02 | A failed fill-timeout cancel (route R5) reaches A10 as a zero-fill FAILED: A10 releases the reservation, marks the trade FAILED and sends "Broker … | ISSUE; OPEN QUESTION | R | BR-S020, BR-S035 |
| 88 | A10 AL-03 | A failed first-PARTIAL or stuck-partial cancel (routes R3 and R4) publishes nothing: A10 keeps a stale fill-map entry until process exit, the … | ISSUE; OPEN QUESTION | A | BR-S035, BR-S042 |
| 89 | A10 AL-15 | Failure continuation after a commit or record failure (A10-AP-29; A09 FL-07, FL-16, LR-05: A10 side) / the handler docstring OP:2094-2096 … | AUDIT row | R | BR-S018, BR-S034 |
| 90 | A10 AX-06 | Intent texts that differ from the code met in P5 (A10-AP-40): P11b; OP4; the kill-switch usage example; the EOD leg; the monitor's orphan docstrings … | AUDIT row | R | KL-S055 |

## 5. AUDIT records whose Owner text names A13 with no owner-row handoff (D-65 D4 (c))

- HO-S050 FACT: the table lists the 31 of count step C4. They were not handed to A13 in an owner row; the Owner text names A13 as a co-owner, caller or consumer. They keep their topic's classification and status.

| # | Record | Heading (short) | Disp. | A13 statements |
|---|---|---|---|---|
| 1 | A01 W-04 | Flow 8: every path that sets the shutdown event, and every kill or worker path that … | R | KL-S040, HR-S008, BR-S036 |
| 2 | A01 AUDIT section 12 (coverage gaps) | 12. Coverage gaps | A | whole STUDY (A13 internals not audited in A01) |
| 3 | A02 K-07 | `emergency_exit_buffer_pct` and `sl_limit_offset_pct` bypassed by constants | R | KL-S049 |
| 4 | A03 R-01 | OrderManager is documented as the owner of all `trades` and `orders` INSERT and … | R | KL-S049, KL-S054 |
| 5 | A03 R-09 | Order and trade status sets are copied as literals in the runtime raw SQL and … | R | KL-S031, KL-S043 |
| 6 | A03 R-14 | UNKNOWN: `LIMIT 1` and single-row reads of a trade's ENTRY or SL order without … | A | KL-S043 |
| 7 | A03 E-47 | Token file (path only): a `.tmp` left by a failed FIX-040 copy stops the token … | C | HR-S031 |
| 8 | A04 CL-17 | No broker-adapter interface: the design's abstract `BrokerBase` was never built … | C | KL-S024 |
| 9 | A04 TT-18 | The `.tmp` hold is silent: FIX-040 logged a line at every skipped poll, and FIX-188 … | C | HR-S031 |
| 10 | A04 TT-26 | The operator card's control "stop the watcher and nothing calls `start_service`" … | R | BR-S023 |
| 11 | A04 MO-24 | EXPIRED: OM1 says the monitor handles it, and the state machine and the consumers' … | A | KL-S045 |
| 12 | A04 MO-25 | Status vocabularies and sets across files: three vocabularies, four "broker open" … | A | KL-S045 |
| 13 | A04 MO-46 | The monitor's two fixed thresholds: the authentication breaker's literal 3 (A01 C23 … | R | BR-S004, BR-S025 |
| 14 | A04 PR-14 | UNKNOWN: what a successful CO bracket cancel establishes about the position, and … | A | KL-S046 |
| 15 | A05 LF-02 | The feed's own kill-switch calls and notifier are never wired, although its … | R | BR-S014 |
| 16 | A09 LR-03 | The drift ladder on the 09:15 delta is single-sample and absolute, as decision 11 … | R | BR-S011 |
| 17 | A09 LR-05 | A replayed RESERVE-only record (an OPEN or PARTIAL trade whose chain has a RESERVE … | A | BR-S011 |
| 18 | A10 AE-01 | `place()`'s decline contract: eight placer-side declines raise the same … | R | BR-S002, KL-S036 |
| 19 | A11 RQ-11 | An SL-only result on the exit retry fails the persist, cancels the live SL and … | R | BR-S018 |
| 20 | A11 RQ-15 | The resting-exit cancel query omits REJECTED (ISSUE) | A | KL-S045 |
| 21 | A11 RQ-16 | The emergency quantity is the symbol's net across products, sent under the trade's … | R | KL-S047 |
| 22 | A11 RQ-22 | A failed emergency order, and an "already flat" skip, send no alert from P2's code … | R | BR-S027, KL-S051 |
| 23 | A11 GT-31 | L1-055 (A04 CG-15): the GTT close's exit-price source and estimated charges … | C | BR-S012 |
| 24 | A11 LC-02 | No per-trade lock or in-flight exit marker is shared by the A11 exit paths; the … | R | KL-S048, KL-S052 |
| 25 | A12 EQ-04 | Unguarded steps of the fire leave the log row IN_PROGRESS with zero counts and, on … | R | KL-S016 |
| 26 | A12 EQ-07 | A mid-day `fire_now` resets the daily P&L mid-day and, when it succeeds, blocks the … | R | BR-S012 |
| 27 | A12 EQ-23 | After a crash with an intraday trade open, the kill of the same day stops the … | R | HR-S009 |
| 28 | A12 AR-13 | CHECK5 neither soft-kills nor alerts, publishes share quantities in a capital event … | R | section 2 |
| 29 | A12 AR-15 | CHECK9's cascade guard counts only MARKET 'EOD' rows; its emergency-close rows stay … | R | BR-S019, KL-S013 |
| 30 | A12 AR-42 | G3 alerts on capital drift but does not kill, against M25's "DO soft_kill"; its … | R | section 2 |
| 31 | A12 EJ-08 | On a normal day the 15:15 force close's soft kill is active when EOD fires, so EOD … | R | section 2 |

## 6. Open Issues Register entries that name A13

- HO-S060 FACT: the first table lists the 22 entries whose Owner field names A13, each with the classification that the Audit Findings Register gives its items and with its status as the Open Issues Register records it at `c6945056`. They are not 22 open issues: A01-04 has nothing open; in 5 the history is an OPEN QUESTION and the treatment is AGREED; in 16 a part of the treatment or of the new-system input is an OPEN QUESTION. Each stays as recorded: an OPEN QUESTION of history is not answered by the A13 STUDY, and a recorded treatment is not reopened.

| # | Entry | Item (short) | Classification | Status as recorded | A13 statements |
|---|---|---|---|---|---|
| 1 | A01-04 | C4 (R4, narrowed) | ISSUE | history: ANSWERED BY RAMA; treatment: AGREED | HR-S030 |
| 2 | A01-05 | C5 (R5 part 3) | ISSUE | history: OPEN QUESTION; treatment: AGREED | HR-S001 |
| 3 | A01-11 | C17 (R15, second half) | ISSUE | history: OPEN QUESTION; treatment: AGREED | KL-S042 |
| 4 | A01-12 | C22 (R16; handed off to A09) | no finding in the register | history: OPEN QUESTION; treatment: AGREED | BR-S011 |
| 5 | A01-13 | C23 (R17, remaining part) | ISSUE | history: OPEN QUESTION; treatment: AGREED | BR-S010 |
| 6 | A01-14 | C25, W-04 (R13, narrowed) | ISSUE | history: OPEN QUESTION; treatment: AGREED in part, OPEN QUESTION in part | HR-S008, BR-S036 |
| 7 | A01-19 | C41 (R24) | ISSUE | history: OPEN QUESTION; treatment: AGREED | HR-S014 |
| 8 | A03-34 | P-06, R-09, P-36 (STUDY question 16(e)): Which order statuses count as finished … | P-06: ISSUE; R-09: ISSUE; P-36: no finding in the register | history: OPEN QUESTION; treatment: AGREED in part, OPEN QUESTION in part | KL-S031, KL-S043 |
| 9 | A04-04 | AU-13, UNKNOWN component, intent part (STUDY question 7): Who the "IP not … | ISSUE | history: OPEN QUESTION; treatment: AGREED in part, OPEN QUESTION in part | KL-S036 |
| 10 | A04-09 | AU-10, CS-03, MO-07 (STUDY question 8): One response when the broker rejects the … | ISSUE | history: OPEN QUESTION; treatment: AGREED in part, OPEN QUESTION in part | BR-S009 |
| 11 | A04-17 | OA-16, OA-15 related (STUDY question 12): The protected-MARKET band: MIS … | OA-16: ISSUE; OA-15: UNKNOWN / NOT ESTABLISHED | history: OPEN QUESTION; treatment: AGREED in part, OPEN QUESTION in part | KL-S049 |
| 12 | A04-18 | OA-20 (STUDY question 13): A cancel or modification: a refusal against an unknown … | ISSUE | history: OPEN QUESTION; treatment: AGREED in part, OPEN QUESTION in part | KL-S054 |
| 13 | A04-20 | RD-05, RD-06 (STUDY question 16): A broker response of an unexpected shape | ISSUE | history: OPEN QUESTION; treatment: AGREED in part, OPEN QUESTION in part | KL-S053 |
| 14 | A04-23 | MO-17 (STUDY question 23): The force close again after a late restart | ISSUE | history: OPEN QUESTION; treatment: AGREED in part, OPEN QUESTION in part | BR-S010 |
| 15 | A04-25 | MO-13 (STUDY question 25): A cancel that failed because the broker call timed out | ISSUE | history: OPEN QUESTION; treatment: AGREED in part, OPEN QUESTION in part | BR-S020 |
| 16 | A04-27 | RL-01 (STUDY question 17): G7's escalation of persistent broker 429s | ISSUE | history: OPEN QUESTION; treatment: AGREED in part, OPEN QUESTION in part | BR-S005 |
| 17 | A04-29 | RL-02 (STUDY question 19, part a): A client-side pacing timeout and the hard-kill … | ISSUE | history: OPEN QUESTION; treatment: AGREED in part, OPEN QUESTION in part | BR-S038 |
| 18 | A04-30 | RL-03 (STUDY question 19, part b): A shutdown abort and the hard-kill breaker | ISSUE | history: OPEN QUESTION; treatment: AGREED in part, OPEN QUESTION in part | BR-S038 |
| 19 | A04-32 | PR-11 (STUDY question 26, part 2): Recording a failed positions read in the … | ISSUE | history: OPEN QUESTION; treatment: AGREED in part, OPEN QUESTION in part | KL-S047 |
| 20 | A04-33 | PR-10 (STUDY question 27): A later direction for netting across products | ISSUE | history: OPEN QUESTION; treatment: AGREED in part, OPEN QUESTION in part | KL-S047, KL-S048 |
| 21 | A05-09 | LF-02 (STUDY question 1): How the live feed raises a serious failure | ISSUE | history: OPEN QUESTION; treatment: AGREED in part, OPEN QUESTION in part | BR-S014 |
| 22 | A06-08 | STUDY section 17, point 1: The A06-to-A07 hand-over line | no finding in the register | decision: AGREED (D-38); new-system input: AGREED in part, OPEN QUESTION in part | — (hand-over line; context) |

Entries that name A13 outside the Owner field (context only; five name the topic, A09-22 only an item label):

| # | Entry | Item (short) | Status as recorded | Nearest A13 statement |
|---|---|---|---|---|
| 1 | A09-22 | B10: A governor pause and a restart | history: OPEN QUESTION; new-system input: AGREED in part, OPEN QUESTION in part | — (label only) |
| 2 | A10-34 | Batch 7, item 3: a refused cancel of a partly filled entry leaves the trade … | history: OPEN QUESTION; treatment: OPEN QUESTION | BR-S035 |
| 3 | A11-04 | Batch B00, item 4: the rate-limit route in the shutdown window (P7-S132 SQ2) | OPEN FOR RAMA | BR-S018 |
| 4 | A11-53 | Batch B20, AU7-Q1: whether the "exiting" mark was meant to apply only while the … | history: OPEN QUESTION; treatment: AGREED | KL-S049, BR-S041 |
| 5 | A11-68 | Batch B22, item A7: Legacy texts with stale or wrong cross-references (RESOLUTION … | OPEN | — |
| 6 | A11-76 | Batch B22, items B8 to B20: The other part-level observations (one answer for all … | OPEN | — |

## 7. UNKNOWN / NOT ESTABLISHED

- HO-U01: which inherited mechanisms acted on which days: no live runtime record survives in the baseline; every runtime part stays as its owner recorded it.

## 8. Points for the AUDIT

- HO-P01: the AUDIT examines the A13 side of every item marked A: 17 entries in section 4, 7 records in section 5, two rows in section 3 and one in section 2. Items marked R go into the AUDIT by their statements; items marked C are not examined further unless the AUDIT finds A13 code that carries them.
- HO-P02: the TG10 findings are cited as facts already recorded. The AUDIT records A13's own findings on the same rule (one reason, no owner, no condition on a resume) under A13 IDs, with a cross-reference, and does not settle A12-05 or A12-07.
