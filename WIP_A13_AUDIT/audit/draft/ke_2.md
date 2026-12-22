##### KE-07 — A HARD_KILL neither cancels nor marks an entry order that is still working at the broker, although the sources say that it cancels the open orders (ISSUE)
- **Area and flow:** the flatten's selection of trades and orders (KS L1598-1668, L1690-1716) for a trade whose entry works at the broker (status PENDING).
- **Issue category:** intended against actual; flow and state (examined: consistency across components, failure handling).
- **Intended behaviour and source:** M18 KS6: `hard_kill` "MUST attempt to cancel all known open orders", failed cancels give a CRITICAL alert (IS-073); "attempt broker cancellation" (KS L6-7, IS-001); decision 11: the flatten "cancels resting orders" (IS-111); "all open broker orders" (IS-171, IS-173); the order placer relies on it: "soft_kill has no order-cancellation backstop; only hard_kill cancels" (OP L1325-1326, IS-218); FM19 "cancels open orders immediately" (IS-227). Rama's rule Q4: "leaves no live INTRADAY position" (IS-117). HISTORICAL; every source found agrees.
- **Actual code path:** KS L1697-1705 (trades OPEN, PARTIAL or PENDING_FILL), L1606-1611 (orders of leg SL or TGT only), L1911-1984 (sweep: positions, not orders).
- **Actual behaviour and effective value:** FACT: the trade of a working entry is PENDING; the flatten does not select it and no line of KS cancels an ENTRY order. FACT: a fill after the sweep has read the positions is not seen by the flatten. INTERPRETATION: the reconciler's check 2 closes such a position in a later cycle while the trade is PENDING or PENDING_FILL (IS-224); once the fill is recorded the trade is OPEN with a stop and a target, and nothing of the kill closes it any more. After the order monitor's own breaker nobody records the fill, and the entry's time-out cancel does not run either (BK-06).
- **Evidence:** KW-S043 to KW-S045, KW-S055, KW-S089; TB-S025, TB-S064.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) holds; (a) fails: no code of the flatten handles a working entry (a missing step is not a failing mechanism). Not given.
- **Severity or impact:** not minor: a new position can arise after a HARD_KILL. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A13; A10 (the entry, unchanged); A12 (check 2: AR-26, AR-28, unchanged).
- **Cross-reference:** KW-P07; A12-10 (the contested reading of AR-28 stays OPEN).
- **Rama:** not needed to classify.

##### KE-08 — A failed read of the local trades ends the whole flatten, and a failed read of the broker positions ends the sweep; neither is repeated, and after a failed sweep the closing line can still say that all positions are flat (ISSUE)
- **Area and flow:** the two reads on which the flatten rests (KS L1696-1710, L1916-1917, L2012-2013) and its closing line (KS L1237-1249).
- **Issue category:** failure handling; consistency across components (examined: intended against actual).
- **Intended behaviour and source:** "during HARD_KILL the system MUST NOT give up on flattening" (KS L1075-1081, IS-020); FIX-181 LAYER A: "A HARD_KILL must leave NO live broker position, even one with no matching local ... trade" and "do NOT early-return on an empty local set" (KS L1712-1716, L1911-1916, IS-031); the closing line names what is unexited (IS-023); the retry limit of 2 hours (IS-009). HISTORICAL.
- **Actual code path:** KS L1706-1710: `return CancellationReport(... failed=["fetch_failed"])`; KS L2012-2013: one ERROR line.
- **Actual behaviour and effective value:** FACT: when the trades cannot be read, no order is cancelled or sent and the broker positions are not looked at, though the sweep does not need the local read; the worker writes "1 UNEXITED trade(s) ['fetch_failed'] — MANUAL INTERVENTION REQUIRED" and sends no message. FACT: when the positions cannot be read, the sweep is skipped, nothing enters the report, and if no trade failed the closing line reads "all N attempted position(s) flat". FACT: a further `hard_kill` starts a new flatten (KW-S040), but no code calls it for this reason.
- **Evidence:** KW-S043, KW-S053, KW-S055; the lines above.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a), (b) and (d) hold (one try, then the end, against "MUST NOT give up"); (c) not established: no source shows either read failing during a kill (the reading of the A09 AUDIT, section 1.6). Not given.
- **Severity or impact:** not minor: positions stay open under a HARD_KILL with a log line only. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A13.
- **Cross-reference:** KW-P07; A04 PR-11 (A04-32: the fallback of the per-trade position read is another case).
- **Rama:** not needed to classify.

##### KE-09 — Three texts say that a running flatten also covers positions that appear later; the code never looks for them again (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** a second `hard_kill`, or a late fill, while the flatten worker runs (KS L693-720, L1165-1187, L2015-2140).
- **Issue category:** intended against actual; logic and calculation (examined: flow and state).
- **Intended behaviour and source:** "the running loop already re-derives from broker truth on every retry, so it covers late-appearing positions" (KS L713-717, IS-014); "it already picks up anything that appeared after it started" (KS L1173-1176) and the WARNING "so it covers new positions too" (KS L1181-1186, IS-022); M18 KS6: a second `hard_kill` runs the cancel again "in case orders re-appeared" (IS-073). HISTORICAL.
- **Actual code path:** KS L1180-1187 (no second worker); KS L2022-2140: the loop goes over `failed_trades` only; the trades and the position list are read once, before it (L1697, L1917).
- **Actual behaviour and effective value:** FACT: each retry reads the broker quantity again for the symbols whose exit failed, and adds no other symbol. FACT: with no failed exit the worker ends after the sweep. INTERPRETATION: a position that arises while the worker runs, for up to two hours, gets no exit from it, and a `hard_kill` in that time adds nothing.
- **Evidence:** KW-S040, KW-S045, KW-S055, KW-S056.
- **Result and classification:** ISSUE; KNOWN DEFECT contested. FACT; HISTORICAL; INTERPRETATION. (a) holds: the refusal of a second worker rests on this cover; (c) holds: the texts name the case, and the entry that the flatten leaves working (KE-07) makes it possible; (d) holds: every source found expects the later position to be closed. (b): the loop never adds a symbol, so it fails for certain if the case is that a position arises while a flatten runs; on the reading of the A12 AUDIT, section 1.6, a fault that needs a second event in a time window does not fail each time. Not given; both outcomes stated.
- **Severity or impact:** not minor: an intraday position can stay open under a HARD_KILL. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A13.
- **Cross-reference:** KW-P07, KW-P10; IC-16; KE-07; KE-14 (the texts).
- **Rama:** the contested reading (KD-2, section 10.2).

##### KE-10 — The flatten takes the broker's acceptance of an exit for the exit itself: it removes the stop and the target first, does not follow the order to its fill and reports the position as flat (ISSUE)
- **Area and flow:** the exit of one trade (KS L1855-1909) and of a swept position (KS L1985-2011); the closing line (KS L1246-1249); what follows in the reconciler.
- **Issue category:** intended against actual; flow and state; failure handling (examined: weakness).
- **Intended behaviour and source:** Rama's rule Q4: a HARD_KILL "leaves no live INTRADAY position" (IS-117; KS L1741-1746, IS-032); an exit that does not succeed is retried and then escalated (IS-020, IS-028), "after all trades are flat" (IS-030); FIX-190: the cancel comes "BEFORE flattening" so that no orphan re-fires (IS-029). The integrity audit of the legacy system states the gap: the flatten "claims an invariant it never verifies" (IA-P7-01, IS-133). HISTORICAL.
- **Actual code path:** KS L1858 (cancel stop and target), L1866 (position), L1882-1901 (order; accepted: EXITING and "exited successfully"); no later read of the order; ORC L1500-1608, L3159-3404.
- **Actual behaviour and effective value:** FACT: an order ID counts as success; a LIMIT order 1 percent through the last price (0.01, CFG L206; deployed value UNKNOWN) that stays unfilled is not retried and gives no alert. FACT: N in "all N attempted position(s) flat" also counts trades without a filled quantity (KW-S053). INTERPRETATION: such a position has no stop, no target and, as far as the kill switch is concerned, no further exit. The reconciler sets the trade back to OPEN after 30 minutes if the position is held (CFG L474) and then places a new stop; its text expects "an active kill switch's own flatten loop" (IS-223) to close it, and that loop has ended or no longer holds the trade (KW-S089).
- **Evidence:** KW-S049, KW-S052 to KW-S056, KW-S089.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) fails: no code of the flatten checks a fill (a missing check is not a failing mechanism). Not given.
- **Severity or impact:** not minor: a live position without protection under a HARD_KILL, reported as flat. Occurrence: UNKNOWN / NOT ESTABLISHED (KW-U03).
- **Owner:** A13; A12 (the stuck trade, unchanged: AR-30's MATCH and AR-17); A11 (RQ-17, unchanged).
- **Cross-reference:** KW-P07; A12 EQ-26, AR-07; A04 CS-01 (the unread cancel result, a separate finding, kept).
- **Rama:** not needed to classify.

##### KE-11 — The flatten sends its exit without looking for a closing order that is still open, so two can work for one position (ISSUE)
- **Area and flow:** the first pass, the sweep and the retries of the flatten beside the exits of OP, EOD, MIS and ORC.
- **Issue category:** flow and state (duplicate exits); weakness (a missing guard); consistency across components.
- **Intended behaviour and source:** the EXITING mark "keeps a concurrent flatten path ... from re-selecting and double-selling" (KS L1521-1524, IS-028); "handled" symbols keep the sweep from firing twice (KS L1726-1728); an exit on a flat position "would open a NEW naked position" (IS-025); the stop and target go first so that none can "later re-fire into a naked position" (IS-029). HISTORICAL.
- **Actual code path:** KS L1866-1889 (quantity from the position, no read of open orders), L1916-2002 (sweep: every position not handled, an EXITING trade's included), L2094-2117 (retry).
- **Actual behaviour and effective value:** FACT: the mark guards the trade query only; the sweep looks at positions and does not know it. INTERPRETATION, three ways to two orders: (a) an emergency exit, a square-off or a reconciler exit is working when the sweep sends the full quantity, and on three routes of the order placer the emergency exit is sent just before the kill (OP L2940-2944, L3622-3626, L3643-3647); (b) a retry after a time-out whose first order is live; (c) the reconciler's new stop beside a retry of a trade whose exit failed (KW-S089). If both fill, the position turns round.
- **Evidence:** KW-S053, KW-S055, KW-S056, KW-S088, KW-S089; TB-S054.
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (a) fails (no code tests for a working order). Not given.
- **Severity or impact:** not minor: a reversed position is possible. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A13 (the flatten); A10, A11, A12 (their exits, unchanged).
- **Cross-reference:** KW-P07; A11 LC-02, RQ-13, RQ-14; A12 EQ-26, AR-26, which hand this side to A13.
- **Rama:** not needed to classify.

##### KE-12 — A selected trade without a filled quantity is skipped, and its symbol is then kept away from the sweep as well (ISSUE (latent))
- **Area and flow:** the first pass for a PENDING_FILL trade with quantity 0 (KS L1734-1739) and the sweep's test (KS L1921).
- **Issue category:** logic and calculation; consistency across components.
- **Intended behaviour and source:** FIX-181 LAYER A: the sweep exists for "an entry LIMIT that filled during/after the kill" (KS L1712-1716, L1911-1916, IS-031). The comment at the skip says only "pre-existing semantics preserved" (KS L1736-1737). HISTORICAL.
- **Actual code path:** KS L1735-1739 (`handled_symbols.add(symbol)`), L1921 (`psym in handled_symbols: continue`).
- **Actual behaviour and effective value:** FACT: the symbol counts as handled although nothing was done for it, so a broker position of that symbol, of whatever origin, is not swept. FACT: a trade has this status and quantity only between the creation of its row and the write of PENDING before the broker call (OMGR L236; OP L1064-1071), or after that write failed (KW-S044).
- **Evidence:** KW-S044, KW-S055.
- **Result and classification:** ISSUE (latent). FACT; HISTORICAL. KNOWN DEFECT considered: (c) not established (the state lasts for one step of the placement; no source shows it at a kill). Not given.
- **Severity or impact:** latent: basis, the state needs a kill inside one step of the placement or a failed write.
- **Owner:** A13; A10 (the statuses, unchanged).
- **Cross-reference:** KW-P07; KE-07.
- **Rama:** not needed.

##### KE-13 — An empty or missing position list reads as flat: the flatten then sends no exit and marks the trade EXITING (ISSUE (latent))
- **Area and flow:** the position read before each exit (KS L1866-1875, L2094-2103) and in the sweep (KS L1917).
- **Issue category:** failure handling; weakness.
- **Intended behaviour and source:** "the kill switch must always err toward flattening, never toward leaving a position open" (KS L1308-1332, IS-025); on a read error the intended exit is sent (KS L1860-1866, IS-034). HISTORICAL.
- **Actual code path:** PH L27-45, L61-68; the adapter's reduction of an answer without rows (A04 RD-05).
- **Actual behaviour and effective value:** FACT: a failed read sends the local exit, as intended (MATCH part); an answer that the adapter turned into an empty list gives net 0, the trade is marked EXITING, the stop and target are already cancelled, and the log says "already flat at broker". In the sweep an empty list means that nothing is swept.
- **Evidence:** KW-S049 to KW-S051; A04 RD-05 and its handoff to A13 (A04 AUDIT L2900).
- **Result and classification:** ISSUE (latent), with a MATCH part. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (c) not established (the form of such an answer is not known). Not given.
- **Severity or impact:** latent: basis, a server answer whose form is not established; the effect would be an unprotected open position.
- **Owner:** A13 (the use); A04 (RD-05, the reduction, unchanged).
- **Cross-reference:** KW-P07; A04 PR-11 (A04-32), RD-05 (A04-20); A12 AR-09.
- **Rama:** not needed.
