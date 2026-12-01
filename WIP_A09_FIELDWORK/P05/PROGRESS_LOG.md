# A09 P05 — progress log
Format: <DD-Mon-YYYY HH:MM IST> | <helper role: DRAFT or CHECK> | <section done> | <file(s) saved> | <next step>
Rule: append after every section; a resumed helper reads this log and the WIP branch first and continues from the last saved section.

01-Dec-2026 14:28 IST | DRAFT | Header, section 0 and section 1 (initialize and the start-up seed, interface; P05-S001 to P05-S009) | A09_P05_LEDGER_REHYDRATION_INVARIANT_DRIFT_DRAFT.md | section 2 (sync_from_broker)
01-Dec-2026 14:30 IST | DRAFT | Section 2 (sync_from_broker and its 09:15 caller; P05-S010 to P05-S023) | A09_P05_LEDGER_REHYDRATION_INVARIANT_DRIFT_DRAFT.md | section 3 (ledger writes)
01-Dec-2026 14:31 IST | DRAFT | Section 3 (ledger writes: writer, ordering, identifiers per entry type, write-ahead against replay, readers, failure handling, retention; P05-S024 to P05-S032) | A09_P05_LEDGER_REHYDRATION_INVARIANT_DRIFT_DRAFT.md | section 4 (rehydration and replay)
01-Dec-2026 14:35 IST | DRAFT | Section 4 (rehydration and replay: contract, open-trade read, per-trade replay, TOP_UP and O-04 replay side, partial closes, carry and intraday, Phase 2, Phase 3, failure routes, recovery helpers, boot order; P05-S033 to P05-S052) | A09_P05_LEDGER_REHYDRATION_INVARIANT_DRIFT_DRAFT.md | section 5 (invariant)
01-Dec-2026 14:37 IST | DRAFT | Section 5 (invariant: capital/invariant.py in full, _check_invariant, violation route; P05-S053 to P05-S064) | A09_P05_LEDGER_REHYDRATION_INVARIANT_DRIFT_DRAFT.md | section 6 (drift handler and the event)
01-Dec-2026 14:39 IST | DRAFT | Section 6 (drift handler and the CapitalDriftDetected event: publishers, four meanings, tiers, counter, dispatch, legacy texts, configuration, wiring; P05-S065 to P05-S077) | A09_P05_LEDGER_REHYDRATION_INVARIANT_DRIFT_DRAFT.md | section 7 (A03 contract and configuration keys)
01-Dec-2026 14:40 IST | DRAFT | Section 7 (A03 storage contract used; configuration keys, constants; P05-S078 to P05-S082) | A09_P05_LEDGER_REHYDRATION_INVARIANT_DRIFT_DRAFT.md | section 8 (inherited items)
01-Dec-2026 14:41 IST | DRAFT | Section 8 (inherited items, ID to statements; D-14, C27 and Q-19 statements; P05-S083 to P05-S086) | A09_P05_LEDGER_REHYDRATION_INVARIANT_DRIFT_DRAFT.md | section 9 (UNKNOWNs and points for the AUDIT)
01-Dec-2026 14:42 IST | DRAFT | Section 9 (UNKNOWNs P05-S087 to P05-S092; 22 points for the AUDIT; draft status) | A09_P05_LEDGER_REHYDRATION_INVARIANT_DRIFT_DRAFT.md | final self-check (cross-references, labels, line numbers)
