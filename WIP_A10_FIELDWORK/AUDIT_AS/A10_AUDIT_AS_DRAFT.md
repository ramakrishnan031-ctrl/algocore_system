# A10 AUDIT — PART AS (Protocols, entry engines and broker submission) — WRITER DRAFT

Prepared by the AUDIT AS writer helper, 09-Dec-2026 (IST). Baseline: legacy trading-system-prod-snapshot at 970aabf
(read only); project records algocore_system main at 2a43913 (read only). Authority: A10 AUDIT part plan Revision 3;
D-48 (B1, B2); D-49. STUDY section 4 (evidence file 2, part P2).

## AS.1 Scope, method and the intent-source search record
STATUS: IN PROGRESS, continues at the intent-source search record (families 5.1 (c) onward)

- **Scope (FACT).** STUDY section 4 and evidence file 2 (part P2, `A10_ENTRY_PROTOCOLS_AND_BROKER_SUBMISSION_2026-12-09.md`):
  `EntryResult` and `EntryEngine` (`orders/entry_engine.py`); protocol selection (`orders/full_entry_engine.py` L56 to L119 and the
  OrderPlacer default, `orders/order_placer.py` L572, L617, L960 to L961); the CO and LIMIT entry `execute` methods
  (`orders/order_protocol_co.py` L91 to L165; `orders/order_protocol_limit.py` L171 to L248); `place()` from the engine call on
  (`orders/order_placer.py` L1307 to L1763); `_handle_placement_failure`, `_resolve_adapter` and `_cancel_broker_orders` (L4391 to
  L4466, L4568 to L4635); `_persist_entry_orders` (L4637 to L4706); OrderManager `create_trade`, `insert_order`,
  `insert_orders_atomic`, `update_trade_status`, `link_signal_trade` (`orders/order_manager.py` L66 to L391, L700 to L724); the
  adapter calls as calls (A04's internals not audited). Allocated items: the 65 manifest rows with part = AS (13 AUDIT points,
  9 UNKNOWNs, 43 inherited items). `place_exits`, `place_tgt_only`, `place_deferred_exits` / `_tgt_only` and every exit-side caller
  of `_cancel_broker_orders` are A11 pointers (Q1 (b); D-49).
- **Clone checks before the work** (09-Dec-2026, 17:13 IST; FACT): legacy clone `git rev-parse HEAD` =
  `970aabf3c78d777d9d34549e021f7c8e756c7bdb`, `git status --short` printed nothing, shallow `true`, one commit; algocore_system
  clone `git rev-parse HEAD` = `2a4391357ff594a36077670da774dae2d0ade8be`, branch `main`, `git status --short` printed nothing.
- **Inputs read (working inputs, not kept: D-17):** the common brief, the common AUDIT brief, the part AS brief, the AUDIT part
  plan Revision 3 and the 65 AS rows of the allocation manifest.
- **Model of form:** the approved A09 AUDIT (`A09_AUDIT_2026-12-06.md`), sections 1.5 to 1.7 and section 5 (part PD); the KNOWN
  DEFECT rule of the A01 AUDIT, section 1.6, as the A09 AUDIT section 1.6 applies it (the single reading of condition (b), the
  VO-04 test, the clarified reading of condition (c)).
- **Factual baseline read:** the STUDY sections 1 to 4, 7, 9 to 12 in full; evidence file 2 in full (P2-S001 to P2-S144,
  P2-M01 to P2-M07, with every check verdict); evidence file 5, map rows of the 43 inherited items; the direction Revision 1,
  section 5 entries of those items.
- **Method.** The eight steps of the common AUDIT brief (Document 04, sections 5.1 to 5.4; Document 08, section 6), for every
  allocated item and every component and flow of STUDY section 4. Code re-read at the baseline with `git show HEAD:<path> | nl -ba`
  (lines named in each record). Every repository-wide `git grep -n -I` carried
  `':(exclude)config/accounts.csv' ':(exclude,glob)**/.env*' ':(exclude,glob)**/*.local.yaml' ':(exclude,glob)**/*token*.json'`.
  Tests read as documents only. Nothing in either clone was written, run or imported; no endpoint contacted.

## AS.2 Disposition of every allocated item
STATUS: IN PROGRESS

## AS.3 ISSUE and UNKNOWN records
STATUS: IN PROGRESS

## AS.4 MATCH records
STATUS: IN PROGRESS

## AS.5 Handoffs to other topics
STATUS: IN PROGRESS

## AS.6 Totals
STATUS: IN PROGRESS

## AS.7 Could not establish
STATUS: IN PROGRESS

## AS.8 Draft questions about intent for Rama
STATUS: IN PROGRESS

## AS.9 Intent sources cited
STATUS: IN PROGRESS
