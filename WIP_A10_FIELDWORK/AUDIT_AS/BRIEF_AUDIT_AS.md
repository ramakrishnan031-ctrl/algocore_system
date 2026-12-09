# A10 AUDIT PART AS — ENTRY PROTOCOLS, ENGINES AND BROKER SUBMISSION (read tools/BRIEF_COMMON.md and tools/BRIEF_AUDIT_COMMON.md)
Scope: STUDY section 4 (evidence file 2, part P2): EntryResult/EntryEngine; protocol selection (the order_protocol field and the
placer default); the CO and LIMIT entry execution (entry only: place_exits/place_tgt_only are A11 pointers); place() from the
engine call on (result handling, exceptions caught or not, retries 429/16388 and duplicate-submission risk, timeout,
persistence and its failure route, monitor tracking as calls, return); _handle_placement_failure and the entry-failure cancels;
OrderManager create_trade / insert_order / insert_orders_atomic and the order of local writes against the broker call; the
adapter call contract (A04 internals not audited); configuration consumed. Allocated items: manifest rows with part = AS
(13 AUDIT points, 9 UNKNOWNs, 43 inherited items).
Record IDs AS-01 ...; output AUDIT_AS/A10_AUDIT_AS_DRAFT.md (writer) or AUDIT_AS/A10_AUDIT_AS_CHECK.md (checker).
Progress logs: AUDIT_AS/PROGRESS_LOG.md (writer), AUDIT_AS/PROGRESS_LOG_CHECK.md (checker).
