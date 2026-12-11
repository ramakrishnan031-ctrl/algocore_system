# A11 ASSEMBLY LOG (working file; not part of the STUDY)

Round 9, run 15 of 16. Assembler: one read-only helper (Claude Opus 5.5). Written only inside
/home/user/a11_fieldwork/ASSEMBLY/. Inputs as listed, with their SHA-256, in A11_ASSEMBLY_START_LOG.md (all MATCH).
Record abbreviations used below: R2 = inputs/assembly/A11_ROUND2_CLAUDE_RESOLUTION_RECORD_2026-12-11.txt; R4 =
A11_ROUND4_CLAUDE_RESOLUTION_RECORD_2026-12-11.txt; R6 = A11_ROUND6_CLAUDE_RESOLUTION_RECORD_2026-12-11.txt; R8 =
A11_ROUND8_CLAUDE_RESOLUTION_RECORD_2026-12-12.txt; R8A = A11_ROUND8_E4_ADDENDUM_SCOPE_QUESTIONS_FOR_ASSEMBLY_REV1_2026-12-12.txt;
BCR = A11_ASSEMBLY_BINDING_CORRECTIONS_RECORD_REV1.md. "Pn CHECK A/B/C/D" = the section of Pn/A11_Pn_CHECK.md.
Evidence files (ASSEMBLY/evidence/): EV-P1 A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md; EV-P2
A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md; EV-P3 A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md;
EV-P4 A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md; EV-P5 A11_CNC_GTT_PROTECTION_2026-12-12.md; EV-P6
A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md; EV-P7 A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md; EV-HO
A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md; EV-INV A11_SOURCE_FILE_INVENTORY_2026-12-12.md.

## 1. Correction ledger

One row per CORRECTED verdict, adopted MISSED item, E4 precision, E4-added correction, E4 non-adoption or removal,
held-point resolution and BC entry (BRIEF_ASSEMBLY section 4). Status: PENDING until applied; then DONE with the
evidence file, section and statement where it now stands, or CONFLICT (listed in section 3).

| Row | Source | Target | Kind | What is applied | Status |
|---|---|---|---|---|---|
| C001 | P1 CHECK A; R2 s.3 | P1-S002 | CORRECTED + E4 precision | thread of route (c) (main thread at shutdown); poll-loop lines with Claude's precision (_process_order called at monitor L624 inside the try at L623, except L625-630; L620 is the lock of the skip test; other route (c) publishers reached only from _poll_cycle) | DONE — EV-P1 s.1.1 P1-S002 |
| C002 | P1 CHECK A; R2 s.3 | P1-S010 | CORRECTED | route (b)'s price published at monitor L1045 | DONE — EV-P1 s.1.2 P1-S010 |
| C003 | P1 CHECK A; R2 s.3 | P1-S015 | CORRECTED | UNKNOWN_IN_FLIGHT cannot be the status at the protective call | DONE — EV-P1 s.1.3 P1-S015 |
| C004 | P1 CHECK A; R2 s.3 | P1-S021 | CORRECTED | scope of the PARTIAL FILL alert (sent only when the protective call returns); body's first line | DONE — EV-P1 s.1.5 P1-S021 |
| C005 | P1 CHECK A; R2 s.3 | P1-S023 | CORRECTED | thread exception (shutdown cancel on the main thread) | DONE — EV-P1 s.1.5 P1-S023 |
| C006 | P1 CHECK A; R2 s.3 | P1-S029 | CORRECTED | label: the NULL-column TypeError clause is INTERPRETATION | DONE — EV-P1 s.2 P1-S029 |
| C007 | P1 CHECK A; P1 CHECK D 5; R2 s.3, s.10 | P1-S055 | CORRECTED | KNOWN DEFECT (provisional) not supported ((c) fails); FACT and INTERPRETATION, latent | DONE — EV-P1 s.3.2 P1-S055 |
| C008 | P1 CHECK A; R2 s.3 | P1-S074 | CORRECTED | side check at pm L358; in-band price returned unsnapped | DONE — EV-P1 s.3.5 P1-S074 |
| C009 | P1 CHECK A; R2 s.3 | P1-S081 | CORRECTED | pm L358; the clamp-down is conditional | DONE — EV-P1 s.3.5 P1-S081 |
| C010 | P1 CHECK A; R2 s.3 | P1-S097 | CORRECTED | second caller of _exit_price_mismatch; SL NULL-trigger reading | DONE — EV-P1 s.4.3 P1-S097 |
| C011 | P1 CHECK A; R2 s.3 | P1-S100 | CORRECTED | INTERPRETATION narrowed (older non-terminal row of the same leg) | DONE — EV-P1 s.4.4 P1-S100 |
| C012 | P1 CHECK A; R2 s.3 | P1-S102 | CORRECTED + E4 precision | get_trade_for_tgt_retry reads the flag; precision: neither caller uses the field | DONE — EV-P1 s.4.4 P1-S102 |
| C013 | P1 CHECK A; R2 s.3 | P1-S108 | CORRECTED | label of the third row (INTERPRETATION) | DONE — EV-P1 s.5 P1-S108 |
| C014 | P1 CHECK A; R2 s.3 | P1-S115 | CORRECTED | "only by" removed: written L3387, re-written L3595, deleted L3485 | DONE — EV-P1 s.6 P1-S115 |
| C015 | P1 CHECK A; R2 s.3 | P1-S116 | CORRECTED | no cancel attempted on the CO persist route | DONE — EV-P1 s.6 P1-S116 |
| C016 | P1 CHECK A; R2 s.2 (F-1) | P1-S120 | CORRECTED | OP also reads enabled at L1749 (ORDER PLACED alert) | DONE — EV-P1 s.7.1 P1-S120 |
| C017 | P1 CHECK A; R2 s.2 (F-1) | P1-S123 | CORRECTED | row system.smart_tgt.enabled: readers OP L1749 and capacity.py L127, L304; not the registration gate; main.py L2979 literal | DONE — EV-P1 s.7.2 P1-S123 |
| C018 | R2 s.3 (added by Claude) | P1-S123 | E4-added correction | row system.delivery_enabled: also read by the adapter (main.py L2406 -> ZA L420; ZA L593-602, A04's) | DONE — EV-P1 s.7.2 P1-S123 |
| C019 | P1 CHECK A; R2 s.2 (F-1) | P1-S124 | CORRECTED | "no code reads the key" replaced by the readers; the gate does not test it | DONE — EV-P1 s.7.2 P1-S124 |
| C020 | P1 CHECK A; R2 s.3 | P1-S126 | CORRECTED | thread clause (main thread at shutdown) | DONE — EV-P1 s.8.1 P1-S126 |
| C021 | P1 CHECK A; R2 s.3 | P1-S131 | CORRECTED | label of two cells (INTERPRETATION) | DONE — EV-P1 s.8.3 P1-S131 |
| C022 | P1 CHECK A; R2 s.3 | P1-S132 | CORRECTED | "snapped only when the clamp runs" corrected | DONE — EV-P1 s.8.4 P1-S132 |
| C023 | P1 CHECK A; R2 s.3 | P1-S136 | CORRECTED | the rule's other places (FEE L152; OP L1574, L2705, L3665, L3875, L4656) | DONE — EV-P1 s.8.4 P1-S136 |
| C024 | P1 CHECK A; R2 s.3 | P1-S138 | CORRECTED | range pm L331-373 | DONE — EV-P1 s.9 P1-S138 |
| C025 | P1 CHECK A; R2 s.3 | P1-S144 | CORRECTED | KNOWN DEFECT label not supported; TypeError clauses INTERPRETATION | DONE — EV-P1 s.10.1 P1-S144 |
| C026 | P1 CHECK A; R2 s.2 (F-1) | P1-S145 | CORRECTED | INTERPRETATION gains the PARTIAL FILL alert and the ORDER PLACED smart-target line | DONE — EV-P1 s.10.1 P1-S145 |
| C027 | P1 CHECK A; R2 s.3 | P1-S148 | CORRECTED | label of one clause (INTERPRETATION) | DONE — EV-P1 s.10.1 P1-S148 |
| C028 | P1 CHECK A; R2 s.2 (F-1) | P1-S154 | CORRECTED | enabled is read (alert; display), not by the gate | DONE — EV-P1 s.10.2 P1-S154 |
| C029 | P1 CHECK A; R2 s.2, s.3 | P1-S159 | CORRECTED | (h) KNOWN DEFECT not supported; (j) enabled is read, not by the gate | DONE — EV-P1 s.11.2 P1-S159 |
| C030 | P1 CHECK A; R2 s.3 | P1-S160 | CORRECTED | pointer to A05 added (instrument-cache read) | DONE — EV-P1 s.12.1 P1-S160 |
| C031 | P1 CHECK A; R2 s.3 | P1-S164 | CORRECTED | item (4) resolved by the ledger revision; item (5) follows P1-S055 | DONE — EV-P1 s.12.3 P1-S164 |
| C032 | P1 CHECK B; R2 s.4 | P1-M01 | MISSED adopted | route (c) on the main thread at shutdown | DONE — EV-P1 s.1.1 P1-M01 |
| C033 | P1 CHECK B; R2 s.4 | P1-M02 | MISSED adopted + E4 precision | route (c)'s exception path; precision: the bus logs its own ERROR per failed subscriber (core/events.py L329-335) before EventDispatchError, then the monitor's ERROR; two ERROR lines, no re-raise | DONE — EV-P1 s.8.3 P1-M02 |
| C034 | P1 CHECK B; R2 s.2, s.4 | P1-M03 | MISSED adopted + E4 precision | the reader of smart_tgt.enabled; precision: OP makes no registration for any trade placed on the committed wiring; SmartTgtManager.start() restores from its own stored state (P3's) | DONE — EV-P1 s.7.2 P1-M03 |
| C035 | P1 CHECK B; R2 s.4 | P1-M04 | MISSED adopted | the strategies' tgt_risk_reward 1.5 at the first placement | DONE — EV-P1 s.7.2 P1-M04 |
| C036 | R2 s.2 (F-1) | P1-S024, P1-S143 | E4 (notes) | the checker's notes carried as it gives them (in the Check lines) | DONE — EV-P1 s.1.5 P1-S024; s.10.1 P1-S143 |
| C037 | R2 s.7 (M04), s.11 C-1 | P1-S037 | E4 cross-reference | pointer from P1-S037 to P2-M04 (recorded once in P2) | DONE — EV-P1 s.3.1 P1-S037 |
| C038 | R2 s.5; P1 CHECK C, D 4; ledger Rev 3 | L1-093 (P1 s.10.1) | E4 field replacement | Classification, Status and Treatment replaced by Revision 3's; preamble's "Revision 1" read with Revision 3 | DONE — EV-P1 s.10.1 L1-093 |
| C039 | P2 CHECK A; R2 s.6 | P2-S026 | CORRECTED | label: naive-datetime TypeError clause INTERPRETATION; SS L1680 | DONE — EV-P2 s.1.5 P2-S026 |
| C040 | P2 CHECK A; R2 s.6 | P2-S027 | CORRECTED | loader line CL L1934, L1940 | DONE — EV-P2 s.1.5 P2-S027 |
| C041 | P2 CHECK A; R2 s.6 | P2-S044 | CORRECTED | where the four notifications are sent | DONE — EV-P2 s.1.7 P2-S044 |
| C042 | P2 CHECK A; R2 s.6 | P2-S060 | CORRECTED | price_math L326, L333 | DONE — EV-P2 s.2.3 P2-S060 |
| C043 | P2 CHECK A; R2 s.6, s.8; ledger Rev 3 FH-11 | P2-S064 | CORRECTED | TgtOnlyResult LIM L112-128 | DONE — EV-P2 s.2.3 P2-S064 |
| C044 | P2 CHECK A; R2 s.6 | P2-S093 | CORRECTED | an entry re-queued during the first call can fire twice in one batch | DONE — EV-P2 s.3.3 P2-S093 |
| C045 | P2 CHECK A; R2 s.6, s.8 (FH-08) | P2-S103 | CORRECTED | FEE L179-180; DELIVERY gate FEE L151-177, comment L146-150 | DONE — EV-P2 s.3.5 P2-S103 |
| C046 | P2 CHECK A; R2 s.6 | P2-S114 | CORRECTED | label: the None comparison's TypeError is INTERPRETATION | DONE — EV-P2 s.3.5 P2-S114 |
| C047 | P2 CHECK A; R2 s.6 | P2-S129 | CORRECTED | structure-exit method name _mark_exiting | DONE — EV-P2 s.4.2 P2-S129 |
| C048 | P2 CHECK A; R2 s.6 | P2-S140 | CORRECTED | except Exception; BrokerRateLimitError from ZA L1266; parse errors after the try | DONE — EV-P2 s.5.2 P2-S140 |
| C049 | P2 CHECK A; R2 s.6 | P2-S141 | CORRECTED | which payloads read as flat | DONE — EV-P2 s.5.2 P2-S141 |
| C050 | P2 CHECK A; R2 s.6 | P2-S149 | CORRECTED | one InstrumentCache; ticks differ only for a NaN tick | DONE — EV-P2 s.5.3 P2-S149 |
| C051 | P2 CHECK A; R2 s.6 | P2-S193 | CORRECTED | (c): the exit retry's store reads also escape (P2-M01) | DONE — EV-P2 s.9.4 P2-S193 |
| C052 | P2 CHECK A; R2 s.6 | P2-S203 | CORRECTED | price_math L326, L333 | DONE — EV-P2 s.10 P2-S203 |
| C053 | P2 CHECK A; R2 s.6 | P2-S208 | CORRECTED | point 18 (flat payloads) and point 12 (label) | DONE — EV-P2 s.12.2 P2-S208 |
| C054 | P2 CHECK A; R2 s.6, s.8 (FH-08) | P2-S209 | CORRECTED | (j) FEE L151-177, comment L146-150 | DONE — EV-P2 s.13.1 P2-S209 |
| C055 | R2 s.6 (added by Claude) | P2-S139 | E4-added correction | "a CNC holding row" -> "a row of another product (for example a CNC row)" | DONE — EV-P2 s.5.2 P2-S139 |
| C056 | R2 s.6 | P2-S079, P2-S125 | E4 (no change) | Claude's two cosmetic points: no change; the Check notes already state both facts | DONE — EV-P2 s.3.1 P2-S079; s.4.1 P2-S125: no change (Round 2 record, section 6); the Check lines carry both facts |
| C057 | P2 CHECK B; R2 s.7 | P2-M01 | MISSED adopted | the exit retry's store reads outside any try | DONE — EV-P2 s.3.5 P2-M01 |
| C058 | P2 CHECK B; R2 s.7, s.9 | P2-M02 | MISSED adopted | the TGT-only route has no DELIVERY gate | DONE — EV-P2 s.2.3 P2-M02 |
| C059 | P2 CHECK B; R2 s.7 | P2-M03 | E4 non-adoption | NOT carried (paper mode; Document 08 s.2); named in the revision history | DONE — not carried; named in EV-P2's revision history (Round 2 record, section 7, M03) |
| C060 | R2 s.7 | P2-S088 | E4 removal | the paper note is not carried; removal recorded in the Resolution line | DONE — EV-P2 s.3.3 P2-S088 |
| C061 | P2 CHECK B; R2 s.7 | P2-M04 | MISSED adopted | non-BrokerError from the TGT leg on the exit retry; SL live and unrecorded (pointer from P1-S037, C037) | DONE — EV-P2 s.3.5 P2-M04 |
| C062 | P2 CHECK B; R2 s.7 | P2-M05 | MISSED adopted | the limiter's own BrokerRateLimitError | DONE — EV-P2 s.9.4 P2-M05 |
| C063 | R2 s.8; P2 CHECK C.3 (1); ledger Rev 3 | L1-090 (P2 s.11.1) | E4 field replacement | Classification, Status and Treatment replaced by Revision 3's | DONE — EV-P2 s.11.1, item L1-090 (fields replaced; assembly note in the s.11 preamble) |
| C064 | R2 s.8; P2 CHECK C.3 (2); BRIEF_ASSEMBLY rule 11 | P2 ss.8, 10, 11 | E4 citation fix | "ledger Lnnn" (Revision 1 lines) -> item IDs or ledger sections | DONE — EV-P2 s.8.1 (FH-35), s.10 (FH-36), s.11 (every item, OIR entries A10-40, A03-33, A03-34; M2 pointer): ledger lines replaced by item IDs and ledger tables; s.11 preamble note |
| C065 | R2 s.8; P2 CHECK C.3 (3) | R-49 (P2 s.11.3) | E4 text restored | owner text: the ledger's parenthesis restored in place of "(…)" | DONE — EV-P2 s.11.3, item R-49 (owner text restored) |
| C066 | R2 s.8; ledger Rev 3 (1) | P2 s.2 intro (FH-11) | E4 range | TgtOnlyResult LIM L112-128 as Revision 3 gives it | DONE — EV-P2 s.2 intro (FH-11 LIM L112-128) and s.2.3 P2-S064 |
| C067 | P3 CHECK A; R4 s.2 | P3-S007 | CORRECTED (minor) | manifest L63 is a file list | DONE — EV-P3 s.1.2 P3-S007 |
| C068 | P3 CHECK A; R4 s.2 | P3-S008 | CORRECTED (minor) | manifest L78 is a file list | DONE — EV-P3 s.1.2 P3-S008 |
| C069 | P3 CHECK A; R4 s.2 | P3-S014 | CORRECTED (line) | OP comment at L2221 | DONE — EV-P3 s.1.3 P3-S014 |
| C070 | P3 CHECK A; R4 s.2 | P3-S016 | CORRECTED (minor) | the INFO text carries initial_sl, not qty | DONE — EV-P3 s.2.1 P3-S016 |
| C071 | P3 CHECK A; R4 s.2 | P3-S032 | CORRECTED (minor) + E4 | float arithmetic and int() truncation; SL in [best - step x entry, best]; R4: same point as P3-M02 (cross-reference) | DONE — EV-P3 s.2.4 P3-S032 |
| C072 | P3 CHECK A; R4 s.2 | P3-S034 | CORRECTED (minor) | the "reconnect recompute that found no candles" case cannot occur | DONE — EV-P3 s.2.4 P3-S034 |
| C073 | P3 CHECK A; R4 s.2 | P3-S036 | CORRECTED (minor) | second post-rounding test is direction == "SHORT" | DONE — EV-P3 s.2.5 P3-S036 |
| C074 | P3 CHECK A; R4 s.2 | P3-S046 | CORRECTED | gap minutes are in the history as synthetic flat candles | DONE — EV-P3 s.2.6 P3-S046 |
| C075 | P3 CHECK A; R4 s.2 | P3-S076 | CORRECTED | NOT NULL columns; the NULL case needs a row the schema does not allow | DONE — EV-P3 s.4.2 P3-S076 |
| C076 | P3 CHECK A; R4 s.2 | P3-S113 | CORRECTED (interpretation) | OP4 right about the call chain (OP L996 -> OM L208); import unused | DONE — EV-P3 s.10.1 P3-S113 |
| C077 | P3 CHECK B; R4 s.2 | P3-M01 | MISSED adopted | shutdown and start-up windows leave smart_tgt_state rows | DONE — EV-P3 s.8.3 P3-M01 |
| C078 | P3 CHECK B; R4 s.2 | P3-M02 | MISSED adopted | float step count one short (same point as P3-S032) | DONE — EV-P3 s.8.5 P3-M02 (own ID; cross-referenced from s.2.4 P3-S032; see Notes for Claude, N-03) |
| C079 | P3 CHECK B; R4 s.2 | P3-M03 | MISSED adopted | check8 as the stored trail's next reader (A12 pointer) | DONE — EV-P3 s.12.1 P3-M03 |
| C080 | P3 CHECK B; R4 s.2 | P3-M04 | MISSED adopted | _enabled read unlocked | DONE — EV-P3 s.8.1 P3-M04 |
| C081 | P3 CHECK B; R4 s.2 | P3-M05 | MISSED adopted | on_reconnect runs before the feed's gap check | DONE — EV-P3 s.2.6 P3-M05 |
| C082 | R4 s.2; P3 CHECK C (i) | L1-004 answer (P3 s.10.2) | E4 rewording | "none of them is a registration condition" -> "none selects which trades register" | DONE — EV-P3 s.10.2, item L1-004 (answer reworded; draft wording kept inline) |
| C083 | R4 s.2; P3 CHECK C (iv) | L1-026, L1-031 answers (P3 s.10.2) | E4 (answers follow corrections) | P3-M01 added to both answers' statements | DONE — EV-P3 s.10.2, items L1-026 and L1-031 (answers cite P3-M01) |
| C084 | R4 s.2; P3 CHECK C (ii), (iii) | L1-009, L1-059, L1-060 answers | E4 (answers follow corrections) | no text change; the corrected P3-S113, P3-S046, P3-S034 govern; dispositions say so (EV-HO) | DONE — EV-P3 s.10.2, items L1-009, L1-059, L1-060: answers consistent with the corrected statements; no text change |
| C085 | R4 s.5 (H-2) | P3-S018 | E4-added correction | cites P3-S025 (not P3-S026) for the failed-DELETE case | DONE — EV-P3 s.2.1 P3-S018 |
| C086 | R4 s.2 | P3 open point 1 (s.12.3) | E4 | the unqualified "is sent" is governed by BC-01 | DONE — the open point's text is in P3 CHECK section D (not carried in the evidence file; the P3 draft has no open-points section); governed by BC-01 at EV-P3 s.2.4 P3-S033 |
| C087 | BCR s.1; R4 s.4 | P3-S033 | BC-01 | the binding text, character for character | DONE — EV-P3 s.2.4 P3-S033 |
| C088 | P4 CHECK A; R4 s.3 | P4-S127 | CORRECTED | PARTIAL -> PARTIAL published on every PARTIAL poll | DONE — EV-P4 s.7 P4-S127 |
| C089 | P4 CHECK A; R4 s.3 | P4-S150 | CORRECTED | breakeven L387-412 near-miss, not unrelated; KS M-C8 guard | DONE — EV-P4 s.9.1 P4-S150 |
| C090 | P4 CHECK A; R4 s.3 | P4-S159 | CORRECTED | SEM L452 | DONE — EV-P4 s.10.1 P4-S159 |
| C091 | P4 CHECK A; R4 s.3 | P4-S168 | CORRECTED | SEM L452 | DONE — EV-P4 s.10.2 P4-S168 |
| C092 | P4 CHECK A; R4 s.3 | P4-S181 | CORRECTED | a NaN close does not stop the trail | DONE — EV-P4 s.11.4 P4-S181 |
| C093 | P4 CHECK A; R4 s.3 | P4-S188 | CORRECTED | AP-41's span KS L956-1017 | DONE — EV-P4 s.13.2 P4-S188 |
| C094 | P4 CHECK B; R4 s.3 | P4-M01 | MISSED adopted | the leg stays watched after the dispatch error | DONE — EV-P4 s.4.2 P4-M01 |
| C095 | P4 CHECK B; R4 s.3 | P4-M02 | MISSED adopted | the kill switch's guarded CANCELLED write (M-C8) | DONE — EV-P4 s.2.4 P4-M02 |
| C096 | P4 CHECK B; R4 s.3 | P4-M03 | MISSED adopted | OP.place's SL and TGT fill-map writers (FH-38) | DONE — EV-P4 s.4.1 P4-M03 |
| C097 | R4 s.3 (P4-M03; H-3 revised) | P4-S077 | E4-added pointer | pointer to the FH-38 sites (OP L1624-1631, L1653-1656) | DONE — EV-P4 s.4.1 P4-S077 |
| C098 | R4 s.3 (open point 9) | P4-S090 | E4-added correction | grep list adds OP L2672 and L3959 comment sites | DONE — EV-P4 s.4.4 P4-S090 |
| C099 | R4 s.5 (H-4) | P4-S026 | E4 format fix | "models.py" with its directory | DONE — EV-P4 s.2.2 P4-S026 |
| C100 | R4 s.5 (H-4) | P4-S174 | E4 format fix | "zone_cache.py" with its directory | DONE — EV-P4 s.11.2 P4-S174 |
| C101 | R4 s.5 (H-4) | P4 draft line 441 | E4 format fix | broken path "broker/" + "rate_limiter.py" joined | DONE — EV-P4 s.3.2 P4-S066 (the statement holding draft line 441; path joined; marker and Resolution line) |
| C102 | R4 s.3 | P4-S087 | E4 addition (no text change) | Claude takes no position; A04's records checked; candidate point for the AUDIT | DONE — EV-P4 s.4.4 P4-S087 (Resolution line; text unchanged) |
| C103 | BCR s.2; R4 s.4 | P4-S145 | BC-02 | the binding text, character for character | DONE — EV-P4 s.8.3 P4-S145 |
| C104 | P5 CHECK A; R6 s.2 | P5-S007 | CORRECTED | main.py L3880 runs the first reconcile_once | DONE — EV-P5 s.1.2 P5-S007 |
| C105 | P5 CHECK A; R6 s.2 | P5-S010 | CORRECTED | further readers of the switches | DONE — EV-P5 s.1.3 P5-S010 |
| C106 | P5 CHECK A; R6 s.2 | P5-S013 | CORRECTED | intent-source citations | DONE — EV-P5 s.1.3 P5-S013 |
| C107 | P5 CHECK A; R6 s.2 | P5-S014 | CORRECTED | the call is conditional (qty_filled <= 0 return; FH-36 calls before the try) | DONE — EV-P5 s.1.3 P5-S014 |
| C108 | P5 CHECK A; R6 s.2 (H5-2) | P5-S017 | CORRECTED + E4 precision | NaN tick falls back without a raise; precision: an infinite tick makes round_to_tick raise decimal.InvalidOperation at CG L115 before any broker call | DONE — EV-P5 s.2.1 P5-S017 |
| C109 | P5 CHECK A; R6 s.2 | P5-S027 | CORRECTED + E4 precision | more exceptions before the broker call; precision: int(qty) raises OverflowError (not ValueError) for an infinite quantity | DONE — EV-P5 s.2.3 P5-S027 |
| C110 | P5 CHECK A; R6 s.2 | P5-S035 | CORRECTED | grep report completed | DONE — EV-P5 s.3.1 P5-S035 |
| C111 | P5 CHECK A; R6 s.2 (H5-3) | P5-S039 | CORRECTED | "never diverts" too strong (G5b SL row) | DONE — EV-P5 s.3.2 P5-S039 |
| C112 | P5 CHECK A; R6 s.2 | P5-S060 | CORRECTED | the ladder's outcomes for empty broker answers | DONE — EV-P5 s.4.4 P5-S060 |
| C113 | P5 CHECK A; R6 s.2 | P5-S079 | CORRECTED | the try covers only CGM L267-275 | DONE — EV-P5 s.6.3 P5-S079 |
| C114 | P5 CHECK A; R6 s.2 | P5-S095 | CORRECTED | start-up order (main.py L3880) | DONE — EV-P5 s.7 P5-S095 |
| C115 | P5 CHECK A; R6 s.2 | P5-S096 | CORRECTED | grep report completed | DONE — EV-P5 s.8 P5-S096 |
| C116 | P5 CHECK A; R6 s.2 | P5-S098 | CORRECTED | first adoption prepass at main.py L3880 | DONE — EV-P5 s.8 P5-S098 |
| C117 | P5 CHECK A; R6 s.2 | P5-S105 | CORRECTED + E4 removal | (b), (c), (e) corrected; the two paper-mode sentences of the check not carried | DONE — EV-P5 s.10.1 P5-S105 |
| C118 | P5 CHECK A; R6 s.2 | P5-S107 | CORRECTED (UPHELD IN PART) + E4 removal | "in Live" added to the first clause; the paper list not carried; notifier detail added | DONE — EV-P5 s.10.1 P5-S107 |
| C119 | P5 CHECK A; R6 s.2 | P5-S110 | CORRECTED | persist failure: later modify branch can bind the GTT | DONE — EV-P5 s.10.2 P5-S110 |
| C120 | P5 CHECK A; R6 s.2 | P5-S118 | CORRECTED | AP-01, AP-30 (CG L9-12 not a gate); AP-26 line | DONE — EV-P5 s.13.2 P5-S118 |
| C121 | P5 CHECK A; R6 s.2 (H5-3) | P5-S121 | CORRECTED | the diversion is taken when another writer puts an SL row | DONE — EV-P5 s.14.3 P5-S121 |
| C122 | P5 CHECK A; R6 s.2 (H5-3) | P5-S123 | CORRECTED | the persist-failure case is met by P5 code | DONE — EV-P5 s.14.3 P5-S123 |
| C123 | P5 CHECK B; R6 s.2 | P5-M01 | MISSED adopted | selection-gate readers | DONE — EV-P5 s.1.3 P5-M01 |
| C124 | P5 CHECK B; R6 s.2 | P5-M02 | MISSED adopted | fill-path guards before FEE | DONE — EV-P5 s.1.3 P5-M02 |
| C125 | P5 CHECK B; R6 s.2 | P5-M03 | MISSED adopted + E4 precision | unguarded payload reads; precision on the sweep order (sweep after the ladder; what is lost) | DONE — EV-P5 s.6.3 P5-M03 |
| C126 | P5 CHECK B; R6 s.2 | P5-M04 | MISSED adopted | synchronous start-up reconcile | DONE — EV-P5 s.8 P5-M04 |
| C127 | P5 CHECK B; R6 s.2 | P5-M05 | MISSED adopted | more callers and the shutdown path | DONE — EV-P5 s.10.1 P5-M05 |
| C128 | R6 s.2 (citation fix) | P5-S105, P5-M05 | E4 citation fix | the check's "OM" for monitor lines means broker/order_monitor.py | DONE — EV-P5 s.0 Abbreviations; s.10.1 P5-S105 and P5-M05 (broker/order_monitor.py in the statement text; Check line verbatim; Resolution line) |
| C129 | P5 CHECK C; R6 s.2 | L1-046 answer (P5 s.12.1) | CORRECTED answer | unexpected shapes raise outside the try (P5-M03) | DONE — EV-P5 s.12.1 L1-046 (answer completed; check note quoted; Resolution line) |
| C130 | P5 CHECK C; R6 s.2 | L1-016, L1-034, L1-088, R-19, R-10 | E4 (precision notes accepted) | carried in the dispositions (EV-HO) | DONE: EV-HO s.2 (L1-016, L1-034, L1-088), s.4 (R-19, R-10), P5 entries, disposition "precision note accepted at E4 (Round 6 record, section 2 ...; ledger row C130)" |
| C131 | R6 s.4 (H5-4) | P5-S091 | E4-added correction | scripts/backfill_closure_source_w8.py is "A12's" | DONE — EV-P5 s.7 P5-S091 |
| C132 | P6 CHECK A; R6 s.3 | P6-S042 | CORRECTED | fetch_all SS L576-586 | DONE — EV-P6 s.3.2 P6-S042 |
| C133 | P6 CHECK A; R6 s.3 | P6-S048 | CORRECTED | _parse_ts can raise (OverflowError) | DONE — EV-P6 s.3.2 P6-S048 |
| C134 | P6 CHECK A; R6 s.3 | P6-S051 | CORRECTED | set_mode grep; "in Live bid and ask 0.0" INTERPRETATION | DONE — EV-P6 s.3.3 P6-S051 |
| C135 | P6 CHECK A; R6 s.3 | P6-S053 | CORRECTED | inning 3's entry is always a tick LTP | DONE — EV-P6 s.3.4 P6-S053 |
| C136 | P6 CHECK A; R6 s.3 | P6-S078 | CORRECTED | eod_squareoff try L513, publish L514-525, except L526-527 | DONE — EV-P6 s.4 P6-S078 |
| C137 | P6 CHECK A; R6 s.3 | P6-S087 | CORRECTED | names also in comments and display text | DONE — EV-P6 s.5.3 P6-S087 |
| C138 | P6 CHECK A; P6 CHECK D 7; R6 s.3 | P6-S093 | CORRECTED | KNOWN DEFECT test: (a) fails as well as (c) | DONE — EV-P6 s.6.2 P6-S093 |
| C139 | P6 CHECK A; R6 s.3 | P6-S102 | CORRECTED | a raise on the no-row recovery route ends start-up | DONE — EV-P6 s.7.2 P6-S102 |
| C140 | P6 CHECK A; R6 s.3 | P6-S104 | CORRECTED | only main.py L3880 runs before the monitor starts | DONE — EV-P6 s.7.3 P6-S104 |
| C141 | P6 CHECK A; R6 s.3 | P6-S122 | CORRECTED + E4 precision | submit can raise outside process exit; precision: a submit made before a worker has been started | DONE — EV-P6 s.9.3 P6-S122 |
| C142 | P6 CHECK A; R6 s.3 | P6-S123 | CORRECTED | except L526-527 | DONE — EV-P6 s.9.3 P6-S123 |
| C143 | P6 CHECK A; R6 s.3 | P6-S139 | CORRECTED | AP-28 "may be lost at a stop (P6-S103)" | DONE — EV-P6 s.12.2 P6-S139 |
| C144 | P6 CHECK B; R6 s.3 | P6-M01 | MISSED adopted | bus and live_feed stored, never read | DONE — EV-P6 s.1.2 P6-M01 |
| C145 | P6 CHECK B; R6 s.3 | P6-M02 | MISSED adopted | recorder has no duplicate check | DONE — EV-P6 s.6.3 P6-M02 |
| C146 | P6 CHECK B; R6 s.3 | P6-M03 | MISSED adopted + E4 line fix | synchronous handlers delay their publishers; BEGIN IMMEDIATE is SS L531 | DONE — EV-P6 s.9.1 P6-M03 |
| C147 | R6 s.4 (H5-1) | P6-S142 | E4-added correction | pointers to A15 (reports/daily_report.py, reports/daily_trade_review.py) and A03 (backup_restore_drill.py) | DONE — EV-P6 s.13.3 P6-S142 |
| C148 | R6 s.5 | P6 abbreviations (EV-P6 s.0) | E4 fix | MON = broker/order_monitor.py | DONE — EV-P6 s.0 Abbreviations (MON not carried; broker/order_monitor.py in full) and header |
| C149 | R6 s.3 | L1-019, L1-025 answers (P6 s.11) | E4 (answers follow corrections) | follow P6-S102 and P6-S093 | DONE — EV-P6 s.11.2 L1-019 and L1-025 (answers follow P6-S102 and P6-S093; check notes quoted; Resolution lines) |
| C150 | P7 CHECK A; R8 s.2 | P7-S009 | CORRECTED (table) | row 1: close_trade on the order-monitor thread only | DONE — EV-P7 s.2.1 P7-S009 |
| C151 | P7 CHECK A; R8 s.2 | P7-S010 | CORRECTED | OM record_entry_fill omitted | DONE — EV-P7 s.2.1 P7-S010 |
| C152 | P7 CHECK A; R8 s.2 | P7-S012 | CORRECTED (table) | row 5 line fix OP L2494-2502 | DONE — EV-P7 s.2.2 P7-S012 |
| C153 | P7 CHECK A; R8 s.2 | P7-S013 | CORRECTED | SS L1718 selects needs_tgt_retry; "no decision reader" | DONE — EV-P7 s.2.2 P7-S013 |
| C154 | P7 CHECK A; R8 s.2 | P7-S014 | CORRECTED (table) | row 3 OM L324 | DONE — EV-P7 s.2.3 P7-S014 |
| C155 | P7 CHECK A; R8 s.2, s.5 (P-5) | P7-S015 | CORRECTED + E4 precision | SS L1125 paper-only (one line, not traced); ORC L3095, L3339 inserts | DONE — EV-P7 s.2.3 P7-S015 |
| C156 | P7 CHECK A; R8 s.2 | P7-S023 | CORRECTED | store read before the order (OP L3879 -> L3835-3840) | DONE — EV-P7 s.3.1 P7-S023 |
| C157 | P7 CHECK A; R8 s.2 | P7-S024 | CORRECTED (table) | rows 3 and 7 | DONE — EV-P7 s.3.2 P7-S024 |
| C158 | P7 CHECK A; R8 s.2 | P7-S029 | CORRECTED | EXITING with no order when flat (OP L3889-3895) | DONE — EV-P7 s.3.3 P7-S029 |
| C159 | P7 CHECK A; R8 s.2 | P7-S035 | CORRECTED | tags OP L2906, L3584; L3936 | DONE — EV-P7 s.4 P7-S035 |
| C160 | P7 CHECK A; R8 s.2 | P7-S037 | CORRECTED | schema L158-161; ORC L494-496 | DONE — EV-P7 s.4 P7-S037 |
| C161 | P7 CHECK A; R8 s.2 | P7-S038 | CORRECTED | SR async handlers; start-up on main | DONE — EV-P7 s.4 P7-S038 |
| C162 | P7 CHECK A; R8 s.2 | P7-S043 | CORRECTED | KNOWN DEFECT reasons for two rows | DONE — EV-P7 s.4 P7-S043 |
| C163 | P7 CHECK A; R8 s.2 | P7-S044 | CORRECTED (table) | rows 4, 6 and 8 (G5b guards; CHECK9 skip) | DONE — EV-P7 s.5.1 P7-S044 |
| C164 | P7 CHECK A; R8 s.2 | P7-S047 | CORRECTED | exit retry's TGT-only call needs no flag | DONE — EV-P7 s.5.2 P7-S047 |
| C165 | P7 CHECK A; R8 s.2 | P7-S050 | CORRECTED | CHECK2 works on broker positions (ORC L926-937) | DONE — EV-P7 s.5.2 P7-S050 |
| C166 | P7 CHECK A; R8 s.2 | P7-S051 | CORRECTED | OP _timeout_recovery_lock; CGM and CG locks | DONE — EV-P7 s.5.2 P7-S051 |
| C167 | P7 CHECK A; R8 s.2 | P7-S053 | CORRECTED | KNOWN DEFECT reasons for P7-S046, P7-S047 | DONE — EV-P7 s.5.2 P7-S053 |
| C168 | P7 CHECK A; R8 s.2 | P7-S054 | CORRECTED (table) | row 1 TGT recomputed (OP L2872-2879) | DONE — EV-P7 s.6.1 P7-S054 |
| C169 | P7 CHECK A; R8 s.2 | P7-S055 | CORRECTED (table) | rows 1, 4, 5, 6 and 8 | DONE — EV-P7 s.6.2 P7-S055 |
| C170 | P7 CHECK A; R8 s.2 | P7-S056 | CORRECTED | the TGT retry route (FEE L213-236; OP L2786-2794) | DONE — EV-P7 s.6.2 P7-S056 |
| C171 | P7 CHECK A; R8 s.2 | P7-S060 | CORRECTED | (b) G5b order of checks; (c) CGM start-up correction | DONE — EV-P7 s.6.2 P7-S060 |
| C172 | P7 CHECK A; R8 s.2 | P7-S061 | CORRECTED | OP L2706; CGM L558-560 | DONE — EV-P7 s.6.2 P7-S061 |
| C173 | P7 CHECK A; R8 s.2 | P7-S063 | CORRECTED | reachability reason completed | DONE — EV-P7 s.6.2 P7-S063 |
| C174 | P7 CHECK A; R8 s.2 | P7-S064 | CORRECTED (table) | row 4: main.py L2406, L3190 | DONE — EV-P7 s.7.1 P7-S064 |
| C175 | P7 CHECK A; R8 s.2 | P7-S072 | CORRECTED (table) | rows 1 and 7 | DONE — EV-P7 s.8.1 P7-S072 |
| C176 | P7 CHECK A; R8 s.2 | P7-S081 | CORRECTED | main.py L3504-3797 threads start between steps 9 and 10 | DONE — EV-P7 s.9.2 P7-S081 |
| C177 | P7 CHECK A; R8 s.2 | P7-S090 | CORRECTED | LIM except BrokerError class tests; main.py L4288-4293 | DONE — EV-P7 s.10.1 P7-S090 |
| C178 | P7 CHECK A; R8 s.2 | P7-S091 | CORRECTED (table) | rows 1, 4 and 7 | DONE — EV-P7 s.10.1 P7-S091 |
| C179 | P7 CHECK A; P7 CHECK D 2; R8 s.2 | P7-S092 | CORRECTED | rate_limiter L190-191 capacity, L214-223 wait, L236-244 abort; ZA L622; ZA L255-256 | DONE — EV-P7 s.10.1 P7-S092 |
| C180 | P7 CHECK A; R8 s.2 | P7-S094 | CORRECTED (table) | row 7 backstop (every reconcile cycle; no per-GTT try) | DONE — EV-P7 s.10.2 P7-S094 |
| C181 | P7 CHECK A; P7 CHECK D 3; R8 s.2, s.5 (P-1) | P7-S101 | CORRECTED (table) + E4 precision | row 1 band gate; P-1 (NaN and +inf apart; LONG/SHORT; the adapter's NaN handling stays A04's) | DONE — EV-P7 s.11.3 P7-S101 |
| C182 | P7 CHECK A; R8 s.2, s.5 (P-1) | P7-S102 | CORRECTED + E4 precision | (1) +inf per P-1; (2) OM ceiling | DONE — EV-P7 s.11.3 P7-S102 |
| C183 | P7 CHECK A; R8 s.2 | P7-S106 | CORRECTED (table) | rows 3, 14 and 18 | DONE — EV-P7 s.12 P7-S106 |
| C184 | P7 CHECK A; R8 s.2 | P7-S111 | CORRECTED | SEM L75-76 unreferenced | DONE — EV-P7 s.13.1 P7-S111 |
| C185 | P7 CHECK A; R8 s.2 | P7-S112 | CORRECTED | main.py L2974, L3098 | DONE — EV-P7 s.13.1 P7-S112 |
| C186 | P7 CHECK A; P7 CHECK C; R8 s.2, s.5 (P-1) | P7-S113 | CORRECTED + E4 precision | L1-085 answer; +inf per P-1 | DONE — EV-P7 s.13.2 P7-S113 |
| C187 | P7 CHECK A; P7 CHECK C; R8 s.2 | P7-S114 | CORRECTED | R-08, R-06 answers | DONE — EV-P7 s.13.2 P7-S114 |
| C188 | P7 CHECK A; R8 s.2 | P7-S118 | CORRECTED | points 5 and 11 | DONE — EV-P7 s.14.2 P7-S118 |
| C189 | P7 CHECK B; R8 s.3, s.5 (P-3) | P7-M01 | MISSED adopted + E4 precision | the closing order "is then attempted"; labels and KNOWN DEFECT test as given (no KNOWN DEFECT) | DONE — EV-P7 s.10.1 P7-M01 |
| C190 | P7 CHECK B; R8 s.3 | P7-M02 | MISSED adopted | the exit retry's SL-only result (P2 check D1); (a) fails; no KNOWN DEFECT | DONE — EV-P7 s.10.1 P7-M02 |
| C191 | P7 CHECK D 1; R8 s.4, s.5 (P-2) | P7-S095 row 7 | E4 precision + addition | condition (d) FAILS; the D1 addition adopted as INTERPRETATION | DONE — EV-P7 s.10.3 P7-S095 row 7: (d) fails, citing P-2; D1 addition as INTERPRETATION; Resolution line |
| C192 | R8 s.5 (P-4); P7 CHECK D 5 | P7 open points (s.15.3) | E4 label fix | "P7-S054 row 9" -> "P7-S055 row 9" (the line fix itself right) | DONE — no text in the P7 draft carries the label "P7-S054 row 9" (it is in the P7 check, section D5, and in the writer's hand-back; the draft cites OP L2707 in P7-S055 row 9); EV-P7 unchanged; recorded in the log (N-19) and in the P7-S133 Resolution line context |
| C193 | R8A P-6 | P7-S131 | E4 (corrected at E4) | label FACT; last sentence replaced by the given text | DONE — EV-P7 s.15.1 P7-S131 |
| C194 | R8A P-7 | P7-S119 | E4 (corrected at E4) | label FACT; final OPEN FOR RAMA sentence replaced by the given allocation note | DONE — EV-P7 s.15.1 P7-S119 |
| C195 | R8A P-7 | P7-S120 | E4 (corrected at E4) | as C194, with the P7-S120 text | DONE — EV-P7 s.15.1 P7-S120 |
| C196 | R8A P-8 | P7-S121 | E4 (corrected at E4) | allocation note (P3-SQ1) | DONE — EV-P7 s.15.1 P7-S121 |
| C197 | R8A P-8 | P7-S122 | E4 (corrected at E4) | allocation note (P3-SQ2) | DONE — EV-P7 s.15.1 P7-S122 |
| C198 | R8A P-8 | P7-S123 | E4 (corrected at E4) | allocation note (P3-SQ3) | DONE — EV-P7 s.15.1 P7-S123 |
| C199 | R8A P-8 | P7-S124 | E4 (corrected at E4) | allocation note (P3-SQ4) | DONE — EV-P7 s.15.1 P7-S124 |
| C200 | R8A P-8 | P7-S125 | E4 (corrected at E4) | allocation note (P3-SQ5) | DONE — EV-P7 s.15.1 P7-S125 |
| C201 | R8A P-8 | P7-S126 | E4 (corrected at E4) | allocation note (P4 SQ-1) | DONE — EV-P7 s.15.1 P7-S126 |
| C202 | R8A P-8 | P7-S127 | E4 (corrected at E4) | allocation note (P4 SQ-2) | DONE — EV-P7 s.15.1 P7-S127 |
| C203 | R8A P-8 | P7-S128 | E4 (corrected at E4) | allocation note (P4 SQ-3) | DONE — EV-P7 s.15.1 P7-S128 |
| C204 | P7 CHECK C; R8 s.2 | L1-085, R-08, R-06 answers (P7 s.13.2) | CORRECTED answers | follow P7-S113, P7-S114 | DONE — EV-P7 s.13.2 P7-S113 (L1-085 answer) and P7-S114 (R-08, R-06 A11-side lines) |
| C205 | R4 s.6 | STUDY s.14 | E4 lead | the ORC L4088-4089 alert_watcher pointer, citing R4 s.6 and P1-S085, P3-S020, P7-S093 | DONE — STUDY s.14, last bullet ("Lead outside A11 (pointer only; Round 4 record, section 6)"), citing P1-S085, P3-S020 and P7-S093 |

## 2. BC table (binding record, section 4)

STATUS: DONE (12-Dec-2026 02:44 IST)

| Entry | STUDY section | STUDY statement ID | Applied text = section 1 or 2 | Verified by R10 | Claude's final check |
|---|---|---|---|---|---|
| BC-01 | 5.2 (block quote after the bullet on P3-S030 to P3-S032; STUDY line 304); evidence: EV-P3 s.2.4, P3-S033 | P3-S033 | YES: equal to section 1 "as it must read after the change", [[ ]] removed, character for character with the record's line breaks (self-check; marker "(binding correction BC-01, binding record Rev 1)") | | |
| BC-02 | 6.8 (block quote after the bullet on P4-S143, P4-S144 and P4-S146; STUDY line 411); evidence: EV-P4 s.8.3, P4-S145 | P4-S145 | YES: equal to section 2 "as it must read after the change", [[ ]] removed, character for character with the record's line breaks (self-check; marker "(binding correction BC-02, binding record Rev 1)") | | |

Applied text, BC-01 (STUDY 5.2 and EV-P3 P3-S033; in the evidence file the first line carries the prefix "- P3-S033 " and the others a two-space indent):

  > INTERPRETATION (adverse moves): `distance_pct` is an absolute value (L508), so it also grows when price moves
  > against the trade. For a LONG trade whose highest high since registration is at least trigger_pct below entry
  > (price fell after the fill and stayed there), the function returns entry x (1 + trigger + steps x step), above entry
  > and above every high seen; SHORT symmetrically (a lowest low at least trigger_pct above entry yields an SL below
  > entry). It is submitted only if it passes the existing ratchet comparison with current_sl (L521-528) and still
  > passes after tick rounding (L570-574); with current_sl on the ordinary protective side of entry, it passes the
  > comparison. The docstring (ST4, L17-20) states no sign, and the committed yaml comment says "arm trailing once
  > price moves this fraction toward target" (config/system_config.yaml L643): intent sources for the AUDIT. Reachable
  > only with a tracked trade (P3-S012), so the KNOWN DEFECT test fails at (c).

Applied text, BC-02 (STUDY 6.8 and EV-P4 P4-S145; same form, prefix "- P4-S145 "):

  > [INTERPRETATION] (L1-029) Of the direct SQL writes in the structure-exit helper, the write in (2) sets
  > orders.status = 'CANCELLED' without a status predicate and without reading the cancel call's returned result (a
  > raised exception skips the write). Nothing guards it against overwriting a row that has meanwhile become
  > COMPLETE or PARTIAL (P4-S039). Separately, the event-driven write in (6) writes the status reported by
  > OrderStatusChanged, including CANCELLED. The OCO path leaves the row to the monitor's report (P4-S123). Of the
  > trades status writes, (1) relies on the trigger alone for its from-state, and (4) carries its predicate in the WHERE
  > clause.

No part checker's verdict changed either statement (P3 CHECK A: CONFIRMED for P3-S033; P4 CHECK A: CONFIRMED for
P4-S145), so no checker correction meets a binding text; the Resolution lines in EV-P3 and EV-P4 say so.

## 3. Notes for Claude

STATUS: DONE (N-01 to N-29; 12-Dec-2026 02:44 IST)

Each note: what was found, where (file:line at the time of writing), and what the assembler did. Nothing here is
decided by the assembler; every item is for Claude.

- N-01 (placement of adopted MISSED items; BRIEF_ASSEMBLY rule 2 "where its check places it"). The checks give the
  affected statements and questions but, except P3-M02 ("Section 8.5"), no section. Placed by subject: P1-M01 at the
  end of EV-P1 section 1.1 (route (c)'s publishers); P1-M02 at the end of section 8.3 (errors); P1-M03 and P1-M04 at
  the end of section 7.2 (configuration keys read). P2-M02 at the end of EV-P2 section 2.3 (FH-19); P2-M01 and P2-M04 at
  the end of section 3.5 (FH-24); P2-M05 at the end of section 9.4 (errors). P3-M05 at the end of EV-P3 section 2.6
  (reconnect); P3-M04 at the end of 8.1 (locks); P3-M01 at the end of 8.3 (restart); P3-M02 at the end of 8.5; P3-M03
  at the end of 12.1 (pointer to A12).
- N-02 (P1-M01, rate-limiter lines). The check's item gives broker/rate_limiter.py L235-244; the Round 2 record's
  adoption line gives L236-244. At the baseline L235 is the "# FIX-060" comment line and L236 the `if` test. Carried:
  the check's text, with the record's lines in the item's Resolution line (EV-P1 section 1.1, P1-M01). No conflict of
  substance.
- N-03 (P3-M02 and P3-S032). The Round 4 record says of S032 "Merged at assembly with MISSED P3-M02 (same point)" and
  of P3-M02 "as S032"; BRIEF_ASSEMBLY rule 2 says nothing is merged and every adopted MISSED item is carried under its
  own ID. Carried both: P3-S032 in corrected form and P3-M02 under its own ID in EV-P3 section 8.5, each pointing to
  the other. If Claude reads "merged" as "one entry", P3-M02's block can be dropped to a pointer.
- N-04 (line ranges where the E4 record and the check differ slightly). P2-S044: the check gives the cycle lock's
  release as TRM L266-267, the Round 2 record L264-267 (try/finally); the record's lines are used. P3-S034: the check
  gives the synthetic-candle lines as data/candle_store.py L284-287, the Round 4 record L281-287; the record's lines are
  used, with a Resolution line. Both ranges contain the cited lines.
- N-05 (P2-S139, exact wording). Claude's correction (Round 2 record, section 6) replaces "a CNC holding row" with "a
  row of another product (for example a CNC row)". Applied literally, the sentence reads "(for example a row of another
  product (for example a CNC row) and this trade's MIS row)": two "for example" in one parenthesis. Left as applied.
- N-06 (P1-S024, P1-S143). Both CONFIRMED with notes; the Round 2 record (section 2) says "notes added as the checker
  gives them". The notes are in the Check lines; a Resolution line says so. Statement text unchanged.
- N-07 (P4-S192, SQ-2, and ledger Revision 3). P4-S192 (OPEN QUESTION, EV-P4 section 14.3) asks about FH-04 "given
  that ledger Revision 2 marks FH-04 'P4 (cited)' and D-52 D1 places its exit-leg branch in A11's study". Ledger
  Revision 3 (its revision note (2)) changed FH-04's marking to "P4 (studied: exit legs, D-52 D1)". No E4 record
  resolves P4-S192 itself; carried unchanged (the Round 4 record, section 3, says only "FH-04 checked as study
  statements (D-52 D1)"). Whether P4-S192 stays a scope question is for Claude (P7's consolidated scope questions are
  P7-S129 to P7-S132).
- N-08 (P4-M01, monitor lines). The check's item gives MON L1252-1262 for the refused COMPLETE -> COMPLETE; the Round 4
  record gives L1250-1262. The check's text is carried and the record's lines are in the Resolution line.
- N-09 (P5-S119 (l) and H5-4). The Round 6 record (section 4, H5-4) corrects P5-S091 only: scripts/backfill_closure_source_w8.py
  is A12's (index, Appendix A, L309), and EV-P5 s.7 P5-S091 now reads "A12's". P5-S119 (l) (EV-P5 s.14.1, CONFIRMED) still
  lists the same script under "A19 (scripts)". No record changes S119, so it is carried as drafted. Reported to Claude.
- N-10 (placement of P5's adopted MISSED items; same basis as N-01). P5-M01 and P5-M02 at the end of EV-P5 s.1.3 (the
  route selection and fill path they affect, P5-S010, P5-S014); P5-M03 at the end of s.6.3 (adoption, P5-S079);
  P5-M04 at the end of s.8 (the reconciler's calls, P5-S095 to P5-S098); P5-M05 at the end of s.10.1 (threads and
  callers, P5-S105, P5-S106). The check names the statements each affects, not the section.
- N-11 (P5-S039, P5-S121, line range). The check gives the G5b SL insert as ORC L3327-3342; the Round 6 record (section 2,
  S039 and S121; section 4, H5-3) gives ORC L3339-3342 for `insert_order` with leg "SL". The statements use the record's
  lines; the check's text is kept verbatim in the Check lines (EV-P5 s.3.2 and s.14.3). Same treatment as N-04.
- N-12 (L1-016, L1-034, L1-088, R-19, R-10: precision notes). The P5 check (section C) adds precision notes to these items
  and the Round 6 record accepts them (section 2, "Section C"). They change no answer in EV-P5 s.12; they are carried in
  the dispositions of the handoffs file (EV-HO), ledger row C130.
- N-13 (P6-S142, label after H5-1). The Round 6 record (section 4, H5-1) says SQ-1 is "ANSWERED BY THE APPROVED INDEX,
  not a scope question" and directs one replacement only ("recorded here as pointers with no owner" -> pointers to A15
  and A03). EV-P6 s.13.3 P6-S142 applies that replacement and keeps the label [OPEN QUESTION] and the sentence "Which
  topic holds them?" as drafted, since no record changes them. Whether the label should change is for Claude. Reported
  to Claude.
- N-14 (placement of P6's adopted MISSED items; same basis as N-01). P6-M01 at the end of EV-P6 s.1.2 (construction,
  P6-S003, P6-S004); P6-M02 at the end of s.6.3 (G28 / A4 input); P6-M03 at the end of s.9.1 (threads, H30).
- N-15 (P6-S102, line range; same treatment as N-04). The check gives the caller's try/finally as main.py L2187-2190; the
  Round 6 record gives L2187-2192 (L2191-2192 are blank lines at the baseline). The statement uses the record's lines.
- N-16 (P6-S048, P6-S087). The corrected texts follow the check's wording; the record's added detail (P6-S048: "for a
  timestamp near year 1"; P6-S087: its five examples, used in the corrected sentence with "the check lists the others")
  is in the Resolution lines.
- N-17 (placement of P7's adopted MISSED items; same basis as N-01). The check says P7-M01 fits "P7-S091 row 4, P7-S092
  and P7-S118 point 5" and P7-M02 "P7-S091 row 6 and P7-S118"; both are carried at the end of EV-P7 s.10.1 (escaping
  paths), after P7-S092.
- N-18 (Round 8 record, section 2, summary ranges). The Round 8 record directs the assembler to apply the check's
  corrected wording with precisions P-1 to P-5. Its section 2 summary gives some ranges that differ slightly from the
  check's notes: P7-S055 row 1 KS L1539-1541 (check: KS L1535-1543, the UPDATE at L1539-1543), row 4 KS L1651 (check: KS
  L1649-1654), row 8 ORC L2466-2471 (check: ORC L2470); P7-S094 ORC L686-707, L833 and CGM L182-200 (check: ORC L833,
  L660-667). The check's ranges are used. Not a conflict in substance; recorded for Claude.
- N-19 (precision P-4). No text in the P7 draft carries the label "P7-S054 row 9": it occurs in the P7 check (section D,
  point D5) and, per the record, in the writer's hand-back and BRIEF_P7_CHECK; the draft already cites OP L2707 in
  P7-S055 row 9. EV-P7 is unchanged on this point (ledger row C192).
- N-20 (precision P-8 and its acceptance). The addendum (Revision 1) says P-8 "is put to ChatGPT for acceptance in the
  Round 9 readiness report, Revision 1, section 3" and that, if not accepted, Claude removes the section and restores
  P7-S121 to P7-S128 to section 19.1. The assembler applied P-8 as the pinned addendum and BRIEF_ASSEMBLY direct; the
  acceptance itself is not among the assembler's inputs. Reported to Claude.
- N-21 (P7-S133, point 1). The writer's open point says condition (d) "was judged not established ... the judgement on
  (d) is for the AUDIT". The statement is carried as written (CONFIRMED; it records the writer's open points), with a
  Resolution line giving the Round 8 outcome ((d) fails, P-2). Reported to Claude in case the open-point text should
  also change.
- N-22 (OPEN FOR RAMA in replaced statements). In P7-S119 to P7-S128 and P7-S131 the final text holds no "OPEN FOR
  RAMA"; the words remain only inside their "Draft wording" quotes and in the Resolution lines that name the replaced
  sentence.
- N-23 ("approved" outside "not approved"; BRIEF_ASSEMBLY section 11). Literal occurrences remain: the STUDY's Related
  documents line names "the approved A01 to A10 records" as BRIEF_ASSEMBLY section 8 requires (STUDY L8); the STUDY
  section 1.5 notes (L52, L57) and P7-S131 in 19.2 (L978) quote "answered by the approved index" (P-6, H5-1). In the
  evidence files the occurrences are carried texts (P6-S142, P7-S131 and the P7 revision history, the D-52 quotation
  and the ledger's texts in EV-HO) and the evidence files' Related documents lines. None says that the STUDY or any
  evidence file is approved. Counts per file in section 4 (INFO lines). Reported to Claude; also STUDY 1.5.
- N-24 (STUDY section 17). The A11-U-01 to A11-U-18 numbering and grouping by subject are the assembler's: U-01 to
  U-11 follow P7-S116 (1) to (11); U-12 to U-18 gather the parts' items P7-S116 does not name; a map at the end of
  section 17 places every item of P1-S158, P2-S206/S207, P3-S112/S115-S118, P4-S135/S185, P5-S117 and P6-S137. No
  item is new. Reported to Claude; also STUDY 1.5.
- N-25 (STUDY section 18). The 197 AUDIT points (P7-S118 18, P1-S159 17, P2-S208 29, P3-AP01 to AP29 29, P4 AP-01 to
  AP-44 44, P5 AP-01 to AP-30 30, P6 AP-01 to AP-30 30) are copied from their final texts by tools/gen_s18.py under
  their own IDs, without an A11-AP numbering (A10's STUDY used A10-AP-nn); nothing is merged. Reported to Claude;
  also STUDY 1.5.
- N-26 (STUDY 1.8). The statements per question come from P1-S156 (P1's index), EV-P2 s.11.5 (P2's) and, for P3 to
  P7, the parts' sections whose headings name the question (for A4 the inputs P4 s.8.3, P5 s.7, P6 s.6). The plan's
  question map gives the parts. Reported to Claude; also STUDY 1.5.
- N-27 (STUDY sections 2, 15, 16 and the 1.7 table). These are the assembler's summaries of the cited statements;
  each sentence cites its statements; the 1.7 table's "Result as carried" column summarises the tests in final texts,
  check notes and Resolution lines. Reported to Claude for the independent check.
- N-28 (P1-S164 and P7-S133, the writers' open points). Carried as written; listed in STUDY 1.5 and named in the
  section 19 introduction, not treated as scope questions. Reported to Claude.
- N-29 (writes outside ASSEMBLY/). A find for files newer than A11_ASSEMBLY_START_LOG.md outside ASSEMBLY/ lists only
  /home/user/a11_fieldwork/tools/.backup.lock (the backup script's lock) and, in /tmp, the environment's own
  env-manager logs; /tmp's directory time changed during the run (last about 02:42 IST). The assembler's own commands
  wrote no file there (its files were written with the Write tool or with small here-documents, which bash 5.2 passes
  through pipes). Reported to Claude.

## 4. Self-check

STATUS: DONE (12-Dec-2026 02:44 IST; tools/selfcheck.py, output below, 38 PASS, 0 FAIL)

```
PASS | IDs P1 | draft 164, carried 164 in draft order, adopted P1-M01,P1-M03,P1-M04,P1-M02, total 168 (expected 168)
PASS | IDs P2 | draft 210, carried 210 in draft order, adopted P2-M02,P2-M01,P2-M04,P2-M05, total 214 (expected 214)
PASS | IDs P3 | draft 118, carried 118 in draft order, adopted P3-M05,P3-M04,P3-M01,P3-M02,P3-M03, total 123 (expected 123)
PASS | IDs P4 | draft 193, carried 193 in draft order, adopted P4-M02,P4-M03,P4-M01, total 196 (expected 196)
PASS | IDs P5 | draft 123, carried 123 in draft order, adopted P5-M01,P5-M02,P5-M03,P5-M04,P5-M05, total 128 (expected 128)
PASS | IDs P6 | draft 143, carried 143 in draft order, adopted P6-M01,P6-M02,P6-M03, total 146 (expected 146)
PASS | IDs P7 | draft 133, carried 133 in draft order, adopted P7-M01,P7-M02, total 135 (expected 135)
PASS | IDs total | 1110
PASS | ledger rows DONE or CONFLICT | rows 205, DONE 205, CONFLICT 0
PASS | BC-01 evidence text = binding text, character for character (line breaks kept) | P3-S033, 973 characters
PASS | BC-01 STUDY block quote = binding text | STUDY line 304
PASS | BC-02 evidence text = binding text, character for character (line breaks kept) | P4-S145, 658 characters
PASS | BC-02 STUDY block quote = binding text | STUDY line 411
PASS | P7-S095 row 7 '(d) fails' with P-2 | final text has '(d) fails': True
PASS | P7-M01 'attempted' | 
PASS | P7-S119 per P-7; no OPEN FOR RAMA in final text | - P7-S119 FACT (P2 SQ-1, with P2-M02 and P5 SQ-1 as corrected by the P
PASS | P7-S120 per P-7; no OPEN FOR RAMA in final text | - P7-S120 FACT (P2 SQ-2). Facts: the H-3 comment names "a G5b recovery
PASS | P7-S121 per P-8; no OPEN FOR RAMA in final text | - P7-S121 FACT (P3-SQ1). Facts: neither BEM nor SBM is constructed on 
PASS | P7-S122 per P-8; no OPEN FOR RAMA in final text | - P7-S122 FACT (P3-SQ2). Facts: SBM's row is leg 'EOD', type 'MARKET',
PASS | P7-S123 per P-8; no OPEN FOR RAMA in final text | - P7-S123 FACT (P3-SQ3). Facts: STM sends its trailed stop through the
PASS | P7-S124 per P-8; no OPEN FOR RAMA in final text | - P7-S124 FACT (P3-SQ4). Facts: `SlBreachMonitor(` has no non-test cal
PASS | P7-S125 per P-8; no OPEN FOR RAMA in final text | - P7-S125 FACT (P3-SQ5, with P3-S113 as corrected). Facts: OP imports 
PASS | P7-S126 per P-8; no OPEN FOR RAMA in final text | - P7-S126 FACT (P4 SQ-1). Facts: SEM is not built at the committed con
PASS | P7-S127 per P-8; no OPEN FOR RAMA in final text | - P7-S127 FACT (P4 SQ-2). Facts: an exit leg's orders row receives its
PASS | P7-S128 per P-8; no OPEN FOR RAMA in final text | - P7-S128 FACT (P4 SQ-3). Facts: an exit leg the broker reports with a
PASS | P7-S131 per P-6; no OPEN FOR RAMA in final text | - P7-S131 FACT (P6 SQ-1). Facts from the index (rule 11): reports/ is 
PASS | STUDY 19.1 = P7-S129, P7-S130, P7-S132 | P7-S129,P7-S130,P7-S132
PASS | OPEN FOR RAMA in the STUDY only in section 19 (and 1.5's note) | lines [55, 963, 965, 967, 969, 971, 973]; outside 19: [55]
PASS | 34 questions mapped in 1.8 | 34 rows
PASS | matrix A: 140 functions, none NOT COVERED | 140 rows
PASS | matrix B: 38 FH rows | 38 rows
PASS | handoffs: 100 + 9 + 54 + 6 + 25, each once | [100, 9, 54, 6, 25]
PASS | handoffs: 200 part entries, each with one disposition | 200 dispositions
PASS | handoffs: every L4 entry has its A11-side line | 25
PASS | no statement labelled KNOWN DEFECT | 
PASS | STUDY: ISSUE or MATCH only in negations or quoted inherited text | lines 66, 724
INFO | 'approved' in A11_STUDY_2026-12-12.md | 9 occurrences, 2 of them 'not approved'
INFO | 'approved' in A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md | 2 occurrences, 1 of them 'not approved'
INFO | 'approved' in A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md | 2 occurrences, 1 of them 'not approved'
INFO | 'approved' in A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md | 2 occurrences, 1 of them 'not approved'
INFO | 'approved' in A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md | 2 occurrences, 1 of them 'not approved'
INFO | 'approved' in A11_CNC_GTT_PROTECTION_2026-12-12.md | 2 occurrences, 1 of them 'not approved'
INFO | 'approved' in A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md | 3 occurrences, 1 of them 'not approved'
INFO | 'approved' in A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md | 6 occurrences, 1 of them 'not approved'
INFO | 'approved' in A11_SOURCE_FILE_INVENTORY_2026-12-12.md | 1 occurrences, 1 of them 'not approved'
INFO | 'approved' in A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md | 6 occurrences, 1 of them 'not approved'
PASS | Status line in the STUDY and the nine evidence files | 
PASS | every statement ID cited in the STUDY exists | 906 IDs cited; missing: [] (P2-M03 is named only as the item not adopted)
```

Not checkable by script and checked by reading: nothing was written outside ASSEMBLY/ by the assembler (N-29); the
STUDY's ISSUE/MATCH lines 66 and 724 are the negations of sections 1.7 and 18; the OPEN FOR RAMA at STUDY line 55 is
the 1.5 note on P7-S119 to P7-S128 and P7-S131; the "approved" occurrences are as N-23.

## 5. Counts

STATUS: DONE (12-Dec-2026 02:44 IST)

| Evidence file | Draft statements carried | As written | Corrected | Added at check (adopted) | Not adopted | Total |
|---|---|---|---|---|---|---|
| EV-P1 | 164 | 133 | 31 | 4 (P1-M01 to M04) | 0 | 168 |
| EV-P2 | 210 | 193 | 17 | 4 (P2-M01, M02, M04, M05) | 1 (P2-M03, paper mode) | 214 |
| EV-P3 | 118 | 106 | 12 (incl. BC-01) | 5 (P3-M01 to M05) | 0 | 123 |
| EV-P4 | 193 | 181 | 12 (incl. BC-02) | 3 (P4-M01 to M03) | 0 | 196 |
| EV-P5 | 123 | 103 | 20 | 5 (P5-M01 to M05) | 0 | 128 |
| EV-P6 | 143 | 130 | 13 | 3 (P6-M01 to M03) | 0 | 146 |
| EV-P7 | 133 | 82 | 51 (39 at check, 12 at E4 only) | 2 (P7-M01, M02) | 0 | 135 |
| Total | 1,084 | 928 | 156 | 26 | 1 | 1,110 |

EV-INV: INV-S01 to INV-S10; 107 legacy files (9 A11 paths, 4,886 lines, 219,589 bytes; 98 others); 38 FH rows; 4
unresolved names (INV-S06); matrix A 140 functions, 140 covered; matrix B 38 rows, 38 cited.
EV-HO: 100 L1, 9 L2, 54 M1, 6 M2, 25 L4 (a), each once, and the 4 L4 (b) entries; 200 part entries (P1 11, P2 23,
P3 36, P4 47, P5 32, P6 20, P7 31): 179 answered, 14 stays UNKNOWN (12 items), 7 pointer to; 15 with answer text or
fields changed; 5 precision notes (C130).
Correction ledger: 205 rows, 205 DONE, 0 CONFLICT. BC table: 2 entries applied (section 2).
STUDY: 20 sections, 1,018 lines; 34 questions mapped (1.8); A11-U-01 to A11-U-18 (section 17); 197 AUDIT points
(section 18); 19.1 = P7-S129, P7-S130, P7-S132.

## 6. Deviations from the brief and the launch instructions

- D-1 (scripts run only as `python3 -I -B .../tools/<script>.py`). Six stray interpreter invocations ran no code and
  wrote no file: `python3 -` with empty standard input at about 01:52 IST (without -I -B), and `python3 -I -B -` with
  an empty here-document at about 01:58, 01:59, 02:07 and 02:27 IST; and, at about 02:43 IST,
  `python3 -I -B /home/user/a11_fieldwork/ASSEMBLY/show.py`, a path that does not exist (the script is in tools/),
  which failed without running anything.
- D-2 (a batch of more than 25 correction-ledger rows between saves). EV-P2: rows C039 to C066 (28) between the saves
  of 01:35 and 01:40 IST; EV-P5: rows C104 to C129 and C131 (27) between the saves of 01:45 and 01:52 IST. No
  15-minute gap between saves (PROGRESS_LOG.md).
- D-3 (reading). Directory listings (`ls`) of P1/ and P7/ printed the names of the parts' start and progress logs, and
  a listing of /tmp printed the names of files that are not the assembler's; none of those files was opened.
- No loss of work; no write outside ASSEMBLY/ by the assembler (N-29); no change to any repository; every backup
  printed SAVED AND VERIFIED (FINDINGS 0).
