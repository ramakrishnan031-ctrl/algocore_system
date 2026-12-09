# A10 AUDIT PART AX — CROSS-CUTTING: BOUNDARY MAP, CONFIGURATION, CONCURRENCY, RESTART (read tools/BRIEF_COMMON.md and tools/BRIEF_AUDIT_COMMON.md first)
Scope: STUDY sections 6 to 8 (evidence files 4 and 5, part P5): the A11/A12 boundary map as pointers only (the eleven D-49
"A11 pointers, explained" items and the other A11/A12 pointer items: confirm owner and A10's side, never audit A11/A12 code);
configuration consumed, consolidated (every place a value is read, set, overridden or defaulted; environment variables by key,
NAME only); locks and contexts; restart recovery (entry side). Also record "what stays as recorded" for the 26 + 6 Open Issues
Register entries naming or mentioning A10 (they stay under their topics, as in A09 AUDIT 4.2).
Allocated items: manifest rows with part = AX (4 AUDIT points, 6 UNKNOWNs, 22 inherited items, 13 of them A11/A12 pointers).
Already counted by Round 1 (read AUDIT_AE/A10_AUDIT_AE_DRAFT.md and AUDIT_AS/A10_AUDIT_AS_DRAFT.md only to avoid double
counting; do not re-audit them): AE-12 holds the unpassed liquidity and drift settings (committed liquidity_check_enabled: true
overridden by the constructor default False; A02 K-08, K-29; A07 XS-21; A09 XC-01) — dispose of A10-AP-04 here, citing AE-12
for that part, and count only what AE-12 does not cover (for example smart_tgt.enabled consumption); AS-11 (iii) counts the
"Smart TGT monitoring: ACTIVE" alert text. AS-03 leaves OP-LM2 against the timeout route (P2-M02 (c)) to A10-AP-24 here; AS
points A08 VO-04's recovery side to A10-AP-24 here. Give your record IDs for AP-04 and AP-24 in the summary, so the assembler
can fill AS's pointers.
Record IDs AX-01 ...; output AUDIT_AX/A10_AUDIT_AX_DRAFT.md (writer) or AUDIT_AX/A10_AUDIT_AX_CHECK.md (checker).
Progress logs: AUDIT_AX/PROGRESS_LOG.md (writer), AUDIT_AX/PROGRESS_LOG_CHECK.md (checker).
