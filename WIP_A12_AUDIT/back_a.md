
## 9. Records observations (not counted)

- **HO-P01** (HO-S006): D-61 D4 (b) gave 20 Open Issues Register entries that mention A12 only in other fields; the ledger counts 19, the opening having included A08-36. Rama decided at the STUDY commit (21-Dec-2026, 22:29 IST) to record 19, and the Decision Register records it in D-62. No further action; listed here as the disposition of HO-P01.
- No other discrepancy in a project record or in the committed STUDY was found by the four parts. The facts of section 13 are facts that the STUDY does not state, not errors in it.

## 10. Cross-topic ownership and handoffs (consolidated, by owner topic)

Each part's section n.5, gathered by owner. A handoff names what the owner may examine; it changes no record of that topic and is not counted as an A12 ISSUE. The A12 side of each is in the record named.

| Owner | What to examine | A12 record |
|---|---|---|
| A01 | the boot order (the EOD recovery fire before the startup reconcile) and the unguarded `post_wire_init`, as A01 C13 and C15 record them; the restart route's process side | EQ-03; AM-04 |
| A04 | the positions coercion of a `None` or non-dictionary answer (A04 RD-05); the adapter's `market_protection` field, sent only when the caller passes it; the 15:15 force-close mechanics (A04 MO-17; OIR A04-23) | AR-09; EQ-08, AR-16; EJ-08 |
| A09 | whether `reset_daily_pnl` changes the read that re-triggers the daily-loss callback | EQ-06, EQ-07 |
| A10 (with A01) | the in-flight entry recovery that the committed wiring does not reach | AR-23 |
| A11 | the target side after CHECK4; the trailed stop in `smart_tgt_state.current_sl` that G5b does not read; the emergency-exit row that CHECK9's guard does not count; with A10, the fill-map rebuild after a restart (OIR A11-64) | AR-12; AR-17; AR-15; EJ-11 |
| A13 | `KillSwitch.resume` accepting a HARD_KILL from an automatic caller against its "Manual operator action only" docstring; whether a producer of `OWN_KILL` is intended; the restart clears and the HALT, and the operator documents' conflict on them | EQ-02; AR-08; EJ-10 |
| A14 | none new: the notifier's signature is unchanged; A12 records its own call | AM-02 |
| A16 | the jobs' declared `critical` flags against the absence of the heartbeat wrapper in EVF and EBR; the RPL and BF entries absent from the registry | EJ-09; EJ-01, EJ-12 |
| A07 and A10 | none new: the blocklist's call sites | AM-11, AM-30 |

The STUDY's single cross-topic boundary table (SN section 12; direction, section 4, item 6) is unchanged; the rows above add only what the AUDIT found at those boundaries.

## 11. Findings for discussion with Rama

Every ISSUE and UNKNOWN record goes to Rama in the one combined issue sheet of step 8 (D-61, M4), one line per finding (section 12 gives the 71 lines). The items below need Rama's intent or decision; they are not asked here.

### 11.1 Questions about intent (plain wording; drafted in the parts, not asked)

- **Q-01** (AM-03, AR-10; IC-02, IC-07; OPEN FOR RAMA): Does the broker account the system uses also hold your own (manual) positions? For a position the system did not open, what should happen: at the close, square it off or leave it alone; during the day, only note it, alert you, or stop new trades (the reconciler's choice, AR-10)?
- **Q-02** (AM-10; IC-03): The broker's current page gives 3:25 PM for the MIS auto-square-off. Is the 15:03 / 15:06 / 15:09 schedule still what you intend, or should the passes be placed relative to the broker's time?
- **Q-03** (EQ-08, AR-16): When the end-of-day exit cannot use a limit price (no price available, or a limit has not filled after two minutes), what should happen: a market order with a protection band, or stop and alert you?
- **Q-04** (AR-17; IC-08): When the system re-places a missing stop-loss after a crash, should it use the trade's first stop-loss or the latest one (after any trailing)?

### 11.2 Items carried OPEN, and the open question

- **OIR A11-03** (lead 6; HO-P04): who follows exits placed by A12 stays OPEN FOR RAMA, carried; EQ-17 and EJ-11 record the A12-side facts and resolve nothing.
- **EJ-07**, OPEN QUESTION: whether the broker's `realised` figure is before or after charges, which decides whether the local net P&L and the broker figure are comparable at all.
- **The three provisional KNOWN DEFECTs** (AM-06, EQ-02, EQ-21) go to Rama after ChatGPT's step-7 review (section 15.3).

### 11.3 Rule conflicts

No conflict between project rules was met. The thirteen conflicts between legacy sources (IC-01 to IC-13) are recorded, not resolved; those that leave the intent with Rama are in Q-01, Q-02 and Q-04.

## 12. Audit Findings Register proposal

The direction's M3 deliverable: one proposed register line for each ISSUE and UNKNOWN record (66 + 5 = 71), built by script from the records (finding = the record's title without its result; issue category = the record's field, without the categories also examined; owner and Rama = the record's fields). MATCH records are not entered (Document 04, section 5.4; the register's own rule). At the register update (D-61, M5), the remaining register fields (intended behaviour and its source, code path, actual behaviour and effective value, evidence, with this AUDIT's line numbers) are taken from the records, and the fields "Raised with Rama", "Agreed treatment" and "Status" from Rama's decisions at step 8. Nothing is written to the register here.

