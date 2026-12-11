# A11 Round 1 — Claude's check notes (working file; plan E4)

## A. Mechanical checks (12:51-12:56 IST)
- Remote copies on wip/a11-fieldwork @ e50c562 byte-identical to local: P1 draft b44a1652..., P2 draft 9bdb3487..., both logs.
- Numbering: P1 S001-S164, P2 S001-S210; no gaps, no duplicates; every statement carries one allowed label.
  P1 labels: FACT 157, INTERPRETATION 2, HISTORICAL 1, UNKNOWN 1, OPEN QUESTION 2, KNOWN DEFECT (provisional) 1.
  P2 labels: FACT 170, INTERPRETATION 35, HISTORICAL 3, UNKNOWN 2.
- References: 940 (P1) and 1,026 (P2) explicit file/abbreviation line references parsed; 40 flags, all parser artefacts
  (bare "Lnnn" = the sub-section's file per the drafts' convention; "price_math.py" without folder; ZA lines after "ZA";
  one project-record line). No reference beyond its file's end.
- Identifier scan (backup script): 0 findings at every save.

## B. Writers' open points verified against the code
- P1-OP1 FH-08 DELIVERY branch: FEE L151-177 (comment L146-150). CONFIRMED -> ledger REV2.
- P1-OP2 FH-03 exit-leg skip (route c): OP L1948-1959 (docstring L1931-1933); ledger had L1955-1966 / L1925-1928.
  CONFIRMED -> ledger REV2 (P4's brief to use it). FH-03 first range OP L1817-1830 is right.
- P1-OP3 FH-38: L4677-4701 = SL and TGT blocks in _persist_entry_orders (method L4637-4706). CONFIRMED; D-52 wording
  ("branches") accurate; no change.
- P1-OP4 Ledger L1-093 fields shifted. CONFIRMED. Root cause: builder split AFR rows on every '|' including '\|'.
  Re-check of all 163 ledger entries: 4 affected (L1-057, L1-062, L1-090, L1-093), display fields only. Owner scan
  (179 records) identical with a pipe-safe split; RTR owner rows have no escaped pipes; OIR has none. Counts unchanged.
  -> ledger REV2 (round1/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt).
- P1-OP5 P1-S055: _cancel_broker_orders(self, broker_order_ids, reason) has no default for reason (OP L4576-4579);
  L3267 passes one argument -> TypeError when reached. CONFIRMED (reachability per P1-S012 to be checked).
- P1-OP6 emergency_exit_buffer_pct read only at OP L3905 (in _emergency_market_exit, P2). CONFIRMED.
- P2-OP10 FH-21 _ExitRetryParams OP L453-472. CONFIRMED -> ledger REV2.
