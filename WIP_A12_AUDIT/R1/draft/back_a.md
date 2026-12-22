
## 9. Records observations (not counted)

- **HO-P01** (HO-S006): D-61 D4 (b) gave 20 Open Issues Register entries that mention A12 only in other fields; the ledger counts 19, the opening having included A08-36. Rama decided at the STUDY commit (21-Dec-2026, 22:29 IST) to record 19, and the Decision Register records it in D-62. No further action; listed here as the disposition of HO-P01.
- **STUDY statements that the check showed to be incomplete or wrong** (the STUDY at `b3bea6fd` is not changed; the correct facts are in the records named and in section 13):
  - SN-S073 ends "No surviving evidence in the baseline shows these figures or whether the script ran". The baseline holds the backfill's run record of 28-Jul-2026 with these figures (`docs/audit/w8_backfill_run_28jul2026.md` L3-8, L30-76; EJ-12).
  - The INTERPRETATIONs of EM-S044, EM-S045 and RC-S045 take a working or part-filled entry to be in PENDING_FILL or PARTIAL. At the baseline its trade is in PENDING (OP L1060-1071, FIX-071; EQ-13, AR-14). For the same reason EBR's count of pending entries in SN-S054 leaves out working entries (EJ-06).
- No other discrepancy in a project record was found. The other facts of section 13 are facts that the STUDY does not state, not errors in it.

## 10. Cross-topic ownership and handoffs (consolidated, by owner topic)

Each part's section n.5, gathered by owner. A handoff names what the owner may examine; it changes no record of that topic and is not counted as an A12 ISSUE. The A12 side of each is in the record named.

| Owner | What to examine | A12 record |
|---|---|---|
| A01 | the boot order (the EOD recovery fire before the startup reconcile), the unguarded `post_wire_init` and the HALT gate before the recovery, as A01 C7b, C13 and C15 record them | EQ-03; EQ-23 |
| A01 and A17 | the host time zone behind the clean-up's `localtime` stamp, as recorded (SN-U05) | EJ-04 |
| A04 | the positions coercion of a `None` or non-dictionary answer (A04 RD-05); the adapter's `market_protection` field, sent only when the caller passes it; the 15:15 force-close mechanics (A04 MO-17; OIR A04-23) | AR-09; EQ-08, AR-16; EJ-08 |
| A09 | whether `reset_daily_pnl` changes the read that re-triggers the daily-loss callback | EQ-06, EQ-07 |
| A10 (with A01) | the in-flight entry recovery that the committed wiring does not reach, and the entry left PENDING or UNKNOWN_IN_FLIGHT | AR-23; AR-28 |
| A11 | the target side after CHECK4; the trailed stop in `smart_tgt_state.current_sl` that G5b does not read; the emergency-exit row that CHECK9's guard does not count; the exit-fill handler's release after CHECK4 has already released a slice; the finalised GTT exit that CHECK2 meets as a negative CNC row; exit legs placed without an `orders` row; with A10, the fill-map rebuild after a restart (OIR A11-64) | AR-12; AR-17; AR-15; AR-29; AR-47; EJ-11 |
| A13 | `KillSwitch.resume` accepting a HARD_KILL from an automatic caller against its "Manual operator action only" docstring; whether a producer of `OWN_KILL` is intended; the HARD_KILL flatten that writes no row which EOD, MIS or the reconciler could see; the restart clears and the HALT, and the operator documents' conflict on them; the daily-loss alert "Closing all positions" | EQ-02; AR-08; EQ-26, AR-26; EJ-10; section 4.4, row 8 |
| A14 | the alert watcher behind CHECK8's text (A11 LC-08 hands over the same point); the notifier's signature is unchanged and A12 records its own call | AR-21; AM-02 |
| A15 | the dashboard's reading of `reconciliation_log.success` and of `exit_reason`; `/health` without an MIS entry (with A01) | AR-05, AR-50; AM-13 |
| A16 | the jobs' declared `critical` flags against the absence of the heartbeat wrapper in EVF and EBR; EVF's exit status and SUCCESS heartbeat; the RPL and BF entries absent from the registry | EJ-09; EJ-15; EJ-01, EJ-12 |
| A07 and A10 | none new: the blocklist's call sites | AM-11, AM-30 |

The STUDY's single cross-topic boundary table (SN section 12; direction, section 7, tip 6) is unchanged; the rows above add only what the AUDIT found at those boundaries.

## 11. Findings for discussion with Rama

Every ISSUE and UNKNOWN record goes to Rama in the one combined issue sheet of step 8 (D-61, M4), one line per finding (section 12 gives the 97 lines). A record that joins several points numbers them, or names them as parts, so that each can be answered apart on the issue sheet. The items below need Rama's intent or decision; they are not asked here.

### 11.1 Questions about intent (plain wording; drafted in the parts, not asked)

- **Q-01** (AM-03, AR-10, and the sweep's side in EQ-18; IC-02, IC-07; OPEN FOR RAMA): Does the broker account the system uses also hold your own (manual) positions? For a position the system did not open, what should happen: at the close, square it off or leave it alone; during the day, only note it, alert you, or stop new trades (the reconciler's choice, AR-10)?
- **Q-02** (AM-10; IC-03; OPEN FOR RAMA): The broker's current page gives 3:25 PM for the MIS auto-square-off. The schedule was set early because the broker had given 15:10 or 15:12 for closing-auction (F&O-listed) stocks; the legacy notes give 15:25 for the others. Is the 15:03 / 15:06 / 15:09 schedule still what you intend, or should the passes be placed relative to the broker's time?
- **Q-03** (EQ-08, AR-16; IC-16; OPEN FOR RAMA): An exit of the end of the day, or an emergency exit of the reconciler, can be left without a working limit order in two cases: (i) no usable price is available; (ii) a limit order has not filled before its deadline. What should happen in each case: a market order with a protection band, or stop and alert you? The answer may be the same for both cases or different.
- **Q-04** (AR-17; IC-08, IC-22; OPEN FOR RAMA): When the system finds one of its trades without a stop-loss (after a crash or a partial close), (a) should the new stop use the trade's first stop-loss level or the latest one (after any trailing), and (b) should it put the stop back first and exit only if that fails, or exit at once?
- **Q-05** (AR-13, AR-42; IC-11, IC-21; OPEN FOR RAMA): When the broker shows more shares than the system has recorded, or a capital figure that differs from the system's by more than the allowed amount, should the system stop new trades (soft kill) and alert you, or only alert you?

### 11.2 Items carried OPEN, and the open question

- **OIR A11-03** (lead 6; HO-P04): who follows exits placed by A12 stays OPEN FOR RAMA, carried; EQ-17 and EJ-11 record the A12-side facts and resolve nothing, and AM-05 bears on the same open point for the MIS exits.
- **EJ-07**, OPEN QUESTION: whether the broker's `realised` figure is before or after charges, which decides whether the local net P&L and the broker figure are comparable at all.
- **The four provisional KNOWN DEFECTs** (AM-02, AM-06, EQ-13, EQ-21) and the nine contested records (section 1.6) go to Rama after ChatGPT's step-7 review (section 15.3).

### 11.3 Rule conflicts

No conflict between project rules was met. The twenty-eight conflicts between sources (IC-01 to IC-28) are recorded, not resolved. Eight leave the intent with Rama (IC-02, IC-03, IC-07, IC-08, IC-11, IC-16, IC-21 and IC-22 in Q-01 to Q-05). The others leave no question of their own, for these reasons:

- a later, dated decision of the legacy states what was wanted, and the older text was not updated: IC-01 (the 10-Sep protected MARKET), IC-12 (LD RC5 (f)), IC-15 (Audit 5.2), IC-20 (the 05-Aug record), IC-23 (LD EOD8), IC-25 (EOD6 and the 03-Aug texts);
- the finding is the difference itself, and each record gives both sides for the issue sheet: IC-04, IC-05, IC-06, IC-13, IC-14, IC-17, IC-18, IC-19, IC-24, IC-26;
- the conflict is between a document and the code's fixed behaviour, or between figures of reports, and changes no trading decision: IC-09, IC-10, IC-27, IC-28.

## 12. Audit Findings Register proposal

The direction's M3 deliverable: one proposed register line for each ISSUE and UNKNOWN record (92 + 5 = 97), built by script from the records (finding = the record's title without its result; issue category = the record's field, without the categories also examined; owner and Rama = the record's fields). MATCH records are not entered (Document 04, section 5.4; the register's own rule). At the register update (D-61, M5), the remaining register fields (intended behaviour and its source, code path, actual behaviour and effective value, evidence, with this AUDIT's line numbers) are taken from the records, and the fields "Raised with Rama", "Agreed treatment" and "Status" from Rama's decisions at step 8. Nothing is written to the register here.

