# A11 ROUND 5 — CLAUDE'S RETURN CHECK AND E4 NOTES (lead notes; never given to a checker)

Prepared by Claude: 11-Dec-2026, 19:37 IST. Round 5 ran 19:00-19:33 IST (P5 and P6 writers, Opus 5.5 xhigh, in
parallel; Rama's go 18:59 IST on the card after ChatGPT's readiness PASS).

## 1. Return checks (mechanical)
- P5 draft A11_P5_CNC_GTT_PROTECTION_DRAFT.md 738b1ff17f227a6e0f4efbbafdc0174b9e750c4bca7cf84192b7b73e75aee6c5
  (1482 lines; P5-S001 to P5-S123, numbered in order, every reference resolves; 14 sections DONE; AP-01 to AP-30;
  SQ-1 to SQ-3). Matches the hand-back.
- P6 draft A11_P6_SLIPPAGE_AND_SHADOW_RECORDS_DRAFT.md a82ef1bb0f14d5f269d3a046e846ada0e2dbf42a490642e72196ca89c3e9e5f5
  (1351 lines; P6-S001 to P6-S143, in order, every reference resolves; 13 sections DONE; AP-01 to AP-30; SQ-1).
  Matches the hand-back.
- Exactly six files written (each part: draft, start log, PROGRESS_LOG). Briefs, inputs and the P1 to P4 files
  unchanged (hashes). Nothing new under /tmp.
- Start logs: brief and ledger hashes MATCH for both.
- Every allocated item and M1 record appears in its draft (P5: 21 items, 10 records, CL-10; P6: 14 items, 6 records).
- No statement is labelled KNOWN DEFECT; where the rule was tested, (c) fails on the committed configuration.
- Identifier scans P5/ and P6/: 0 findings. Remote wip/a11-fieldwork @ 41ca9971 holds both drafts at the hashes
  above (P5's final 6cb17ecc is an ancestor).
- algocore_system main = 1c164c9, clean; legacy 970aabf, clean, no writable file.
- Lines over 120 characters: P5 79, P6 58 (no width rule for drafts; P1 to P4 also have them). Assembly formats.

## 2. Writers' open points re-read against the code (all agree)
P5: (1) S020: round_to_tick "down" = ROUND_FLOOR on Decimal(str(price))/Decimal(str(tick)) (orders/price_math.py
L30-57); 0.05 * 0.97 = 0.0485 -> 0.97 ticks -> 0 -> 0.0; calc_gtt_limit_price checks only trigger > 0 and offset >= 0
(L243-252). (2) S017: _resolve_tick returns DEFAULT_TICK for None or <= 0 (ZA L1383-1407); a NaN tick would pass it
(NaN <= 0 is False) but CG._safe_tick's `t > 0` test then returns DEFAULT_TICK (CG L229-234), so the conclusion holds.
(3) S105(c): data/live_feed.py's single consumer thread (L526-535). (5) S081: adoption inserts gtt_state with no
hot-cache write (CGM L234; CG writes the cache only at L141 in place_for_fill and L184 in hydrate, reads it at L89
and L124, pops it at L96); _persist_state inserts on a fresh place (CG L216-221).
(6) S123: ORC L743-753 docstring as quoted.
P6: (1) S134/S135: _CATEGORY_MAP has no get_quote_raw (ZA L254-269); acquire on "quote" (L1818); translator falls
back to "order" (L2053). (2) S117/S122: only SR subscribes async (git grep); publish submits with no try (EV
L317-319); EventBus.shutdown (EV L347-351) has no non-test caller. (3) S119/S120: lock held across
update_inning_close (ST L560-580); comment L261 is on_tick's loop. (5) S113/S114: schema L738, L761; CL L1145-1150.
(6) S099: SS L1300-1308 has no status filter. (7) S093: no predicate in the close; (c) fails (SYS L504).

## 3. Points held for Claude's E4 after the Round 6 check (not in any brief)
- H5-1 (P6 SQ-1): the three readers have owners in the approved index: reports/ is in A15's Paths
  (MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md L183); scripts/backup_restore_drill.py is A03's (Appendix A, L290).
  So SQ-1 is answerable from the index, not a scope question; resolve at E4 (pointers to A15 and A03).
- H5-2 (P5-S017): add the NaN path (handled by _safe_tick) only if the checker raises it; not a correction.
- H5-3 (P5 SQ-1 to SQ-3): cross-part items for P7 (SQ-1 with P2's SQ-1; SQ-3 with H31 and the A12 handoff).
- H5-4 (P5-S091): calls scripts/backfill_closure_source_w8.py "A19's"; the index gives it to A12 (Appendix A, L309).
- P5-S105(c): direct evidence OP L3408 (register_callback) and L3431 (callback), per ChatGPT; require at E4 if absent.

## 4. Deviations to report (not corrections)
- P5 access slip 1: `wc -l` over P1/*.md to P4/*.md read the line counts (not contents) of the P1 to P4 PROGRESS_LOG
  and START_LOG files, which the prompt did not allow.
- P5 access slip 2: one legacy `git grep -i UNIQUE` without a file filter printed lines of two legacy docs; the writer
  says the output included a credential variable NAME, which it did not write anywhere and on which it took no action
  (names only are allowed; no investigation, per direction s8 and D-07). Scans: 0 findings.
- P6: the legacy AGENTS.md came up in a read and was treated as a legacy document only (never instructions).
