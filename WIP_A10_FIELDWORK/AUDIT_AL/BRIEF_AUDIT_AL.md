# A10 AUDIT PART AL — ACKNOWLEDGEMENT, FILL AND ENTRY LIFECYCLE (read tools/BRIEF_COMMON.md and tools/BRIEF_AUDIT_COMMON.md first)
Scope: STUDY section 5 (evidence file 3, parts P3 and P3A, including P3/A10_P3_CARVEOUT_ADDENDUM.md): the fill map and event
delivery; partial fills; status changes and the zero-fill path; the full fill; OrderManager entry-lifecycle writes (callers);
correlation; B1 entry-side consequences of cancelling an unfilled entry (A04 keeps broker/order_monitor.py); the
protective-placement handoff point only (Q1 (b): all protective-leg placement is A11's); caller-side facts at
clamp_exit_into_band and calc_tgt_price only (D-44 P4; D-49 carve-out (ii)); configuration consumed in this range.
Allocated items: manifest rows with part = AL (13 AUDIT points, 4 UNKNOWNs, 38 inherited items).
Already counted by Round 1 (read AUDIT_AE/A10_AUDIT_AE_DRAFT.md and AUDIT_AS/A10_AUDIT_AS_DRAFT.md only to avoid double
counting; do not re-audit them): AE-08 holds the method facts of update_order_status and record_entry_fill (cite AE-08; audit
their callers and A10-AP-35/AP-36 here); AS-11 (iii) counts the "Smart TGT monitoring: ACTIVE" alert text (count only the
registration under A10-AP-34 here); AE-11 (ii) needs this part's account of the fill-time target at the carve-out (caller facts
only; say what AE-11 (ii) can rely on).
Record IDs AL-01 ...; output AUDIT_AL/A10_AUDIT_AL_DRAFT.md (writer) or AUDIT_AL/A10_AUDIT_AL_CHECK.md (checker).
Progress logs: AUDIT_AL/PROGRESS_LOG.md (writer), AUDIT_AL/PROGRESS_LOG_CHECK.md (checker).
