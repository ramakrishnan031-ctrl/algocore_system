# A10 AUDIT PART AE — ENTRY HANDOFF AND ORDER CONSTRUCTION (read tools/BRIEF_COMMON.md and tools/BRIEF_AUDIT_COMMON.md first)
Scope: STUDY section 3 (evidence file 1, part P1): the three entry routes into OrderPlacer.place() (A06 call sites only); the
module-level slippage functions; OrderPlacer construction and its main.py wiring (A01 call site only) and the settings it
receives or defaults; place() up to the engine call (validation and its absence, the R:R gate, create_trade/link_signal_trade
call sites, kill-switch checks as calls, EOD cut-off, slippage, drift top-up call site, liquidity check, failure-handler calls);
the values handed to the engine; the configuration consumed in this range. Allocated items: manifest rows with part = AE
(10 AUDIT points, 5 UNKNOWNs, 37 inherited items).
Record IDs AE-01 ...; output AUDIT_AE/A10_AUDIT_AE_DRAFT.md (writer) or AUDIT_AE/A10_AUDIT_AE_CHECK.md (checker).
Progress logs: AUDIT_AE/PROGRESS_LOG.md (writer), AUDIT_AE/PROGRESS_LOG_CHECK.md (checker).
