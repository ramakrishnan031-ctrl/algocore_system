OPEN = "(OPEN POINT — for Claude"
CONF = "(CONFLICT — reported to Claude"

OPS = [
# ---------------- D-17 clean-up ----------------
("sub", "- **Inputs read (working inputs, not kept: D-17):** the common brief, the common AUDIT brief, the part AS brief, the AUDIT part plan Revision 3 and the 65 AS rows of the allocation manifest.",
 "- **Inputs read (working inputs, not kept: D-17):** the AUDIT part plan, Revision 3, and the 65 rows of its allocation manifest allocated to part AS."),
("sub", "STATUS: DONE (counted by script over sections AS.2 to AS.4 and the manifest; the script read only this draft and the manifest and\nwas deleted after use, not kept: D-17)",
 "Counted by script over sections AS.2 to AS.4 and the allocation manifest (the script, not kept: D-17); re-counted by script at assembly."),

("sub", "- **Method.** The eight steps of the common AUDIT brief (Document 04, sections 5.1 to 5.4; Document 08, section 6),",
 "- **Method.** The eight steps of the AUDIT method (the AUDIT part plan, Revision 3; Document 04, sections 5.1 to 5.4; Document 08, section 6),"),
# ---------------- AS.2 dispositions ----------------
("corr", "CONFIRMED; EXTENDED: the same file's H-3 \"No cross-module private attribute access\" and the stale comment at OP L4590",
 "CONFIRMED; EXTENDED: the same file's H-3 \"No cross-module private attribute access\" (its subject is FundManager's leverage map; read as a file-wide rule: INTERPRETATION) and the stale comment at OP L4590",
 "AS check A.1, AS-09"),
("corr", "pointer to A04 (CL-17): the absence of an adapter interface is the adapter contract's; A10's annotations follow the only adapter that exists; the 16388 branch's reachability is AS-13",
 "A10 side recorded inline: the protocols' `ZerodhaAdapter` annotations and the placer's Kite-code test bind A10 to the one adapter, against the broker abstraction CL-17's sources state (FACT; HISTORICAL); the finding is CL-17's, unchanged, and is not recounted here; the reachability of the 16388 branch is AS-13 (A04 CL-17's Owner field gives \"the consumers' owners for their annotations and branches (A10, A11, A12, A13 ...)\"; the A04 RECONCILED TOPIC RECORD hands CL-17 to A10, owner row A10, L416; evidence file 5 map row 27 has no \"pointer only\" note) " + OPEN + ": whether this inline A10 side is counted as an A10 ISSUE, part AS's ISSUE total then 14, or recorded as a non-counted A10-side note, 13; AS check A.2 and E.3 point 1)",
 "AS check A.2, A04 CL-17: a pointer back to the owner is not a proper disposition of A10's side"),
("sub", "| pointer to A04 (RD-01): the bucket chosen and its pacing are the limiter's and the adapter's; no A10 mechanism is involved on the submission side |",
 "| pointer to A04 (RD-01): the bucket chosen and its pacing are the limiter's and the adapter's; no A10 mechanism is involved on the submission side " + OPEN + ": the check confirms the pointer (map row 36, \"entry pacing pointer only\") and asks Claude to confirm that no A10 result is expected for the P1 side, part AE holding no RD-01 disposition and citing P1-S070 and P1-S100 in AE-06 and AE-13; AS check A.2 and E.3 point 3) |"),
("sub", "| pointer: counted in part AE's record for A10-AP-06 (absent validation in `place()` and in the protocols, P2-S136) |",
 "| pointer: counted in part AE's record for A10-AP-06, AE-05 (absent validation in `place()` and in the protocols, P2-S136) |"),
("sub", "| confirmed: no finiteness check in the protocols (P2-S044) | pointer: counted in part AE's record for A10-AP-06 |",
 "| confirmed: no finiteness check in the protocols (P2-S044) | pointer: counted in part AE's record for A10-AP-06, AE-05 |"),
("sub", "| confirmed: the protocols do not refuse a non-finite price (P2-S044) | pointer: counted in part AE's record for A10-AP-06 |",
 "| confirmed: the protocols do not refuse a non-finite price (P2-S044) | pointer: counted in part AE's record for A10-AP-06, AE-05 |"),
("sub", "| pointer: the contract of `place()` against its texts is counted in part AE's record for A10-AP-01; A10 side recorded here as FACT |",
 "| pointer: the contract of `place()` against its texts is counted in part AE's record for A10-AP-01, AE-01; A10 side recorded here as FACT |"),
("sub", "AS-08 (the release step, MATCH part); the two-release pattern counted in part AE's record for A10-AP-02 |",
 "AS-08 (the release step, MATCH part); the two-release pattern counted in part AE's record for A10-AP-02, AE-02 |"),
("sub", "AS-31 (MATCH, A10 side: the trade status); the recovery path is counted in part AX's record for A10-AP-24 |",
 "AS-31 (MATCH, A10 side: the trade status); the recovery path is counted in part AX's record for A10-AP-24, AX-01 (part (iv); confirmed at the AX check) |"),
("sub", "NARROWED: the 16388 retry and the shared budget are MATCH with recorded conflicts (FIX-072 names the loop; H-10 names the starved case and accepts it); OP-LM2 against the timeout route left to A10-AP-24 (part AX) |",
 "NARROWED: the 16388 retry and the shared budget are MATCH with recorded conflicts (FIX-072 names the loop; H-10 names the starved case and accepts it); OP-LM2 against the timeout route left to A10-AP-24 (part AX; AX-01 part (ii)) |"),

# ---------------- AS-01 ----------------
("sub", "with the schema that validates the field as required (`strategies/schema.py` L57 to L60, L161 to L167; A02's).",
 "with the schema that validates the field as required (`strategies/schema.py` L57 to L60, L161 to L167; A02's); and two operator guides on the same side: `docs/CONFIG_GUIDE.md` L301 to L304 (\"order protocol (per-strategy)\": \"CO_PLUS_TGT (Cover Order with broker SL + our target — intraday), LIMIT_TRIPLE (... positional)\") and `docs/02_strategy_yaml_guide.md` L15 (\"`order_protocol` ... Order placement method\") and L124 (example \"CO_PLUS_TGT\") (added at check: AS check C.1 (c); they widen group (1) and do not change the result)."),
("sub", "L668 (\"[HIGH] Config-vs-execution divergence on the protocol axis\"),",
 "L668 (\"[HIGH] Config-vs-execution divergence on the protocol axis\"; its full sentence: \"12/15 YAMLs declare CO_PLUS_TGT (validated by schema, displayed by dashboards) while the machine runs LIMIT_TRIPLE unconditionally\"; added at check: AS check C.1 (c) and D, AS-M01),"),
("sub", "no read of a strategy object's `order_protocol` in `orders/`, `signals/` or `main.py` (P2-S018, confirmed).",
 "no read of a strategy object's `order_protocol` in `orders/`, `signals/` or `main.py` (P2-S018, confirmed); the only other reader of the YAML field is the ops dashboard (`ops_dashboard/backend/readers/config_reader.py` L79, display only; A15's) (added at check: AS check A.1, AS-01; AS-M01)."),

# ---------------- AS-02 pointer ----------------
("sub", "A04 CS-05, A06 PQ-02 (A10 side here); AS-08 (the handler); A10-AP-02 (part AE: reservation ownership).",
 "A04 CS-05, A06 PQ-02 (A10 side here); AS-08 (the handler); A10-AP-02 (part AE: reservation ownership; AE-02); AE-05 relies on this record's escape route for adapter-refused inputs (AE check A.1, AE-05)."),

# ---------------- AS-03 pointer ----------------
("sub", "The comparison of OP-LM2 with the timeout route (P2-M02 (c)) is A10-AP-24's subject (part AX); it is not counted here.",
 "The comparison of OP-LM2 with the timeout route (P2-M02 (c)) is A10-AP-24's subject (part AX; AX-01 part (ii)); it is not counted here."),

# ---------------- AS-04 ----------------
("corr", "LD OP-LM3 L687 to L688 (\"CO_PLUS_TGT TGT: soft success\").",
 "LD OP-LM3 L687 to L688 states a soft SUCCESS (success=True, empty TGT id) for a CO TGT failure (\"CO_PLUS_TGT TGT: soft success (return success=True, tgt_broker_order_id=\"\") identical to OPC4 BrokerError on TGT path\"), conflicting with OPC4 and OP-BL8f (success=False); FIX-016 (CO L73 to L75, L106 to L110) moves the TGT out of `execute`, so neither reading applies to `execute` at the baseline; LD's 2026-07-22 header (L669 to L675) says the \"CO_PLUS_TGT scope lines still hold\".",
 "AS check A.1, AS-04: one source mis-assigned"),
("sub", "Basis of \"minor\": no admission decision, size, capital figure or stored status changes — the branch never runs. KNOWN DEFECT not considered (no failing mechanism).",
 "Basis of \"minor\": no admission decision, size, capital figure or stored status changes — the branch never runs. KNOWN DEFECT not considered (no failing mechanism). The conflict among the stale texts is wider than first stated: OP-LM3's success=True reading is a third (HISTORICAL; result unchanged) (added at check: AS check A.1, AS-04)."),

# ---------------- AS-07 pointers ----------------
("sub", "(b) on the timeout route (no orders row is ever written by `place()`; the recovery queue's reader is unwired, A10-AP-24, part AX);",
 "(b) on the timeout route (no orders row is ever written by `place()`; the recovery queue's reader is unwired, A10-AP-24, part AX: AX-01);"),
("sub", "route (b) is A10-AP-24's (part AX); routes (d) and (e) rest on adapter behaviour not established ((c) not established).",
 "route (b) is A10-AP-24's (part AX; AX-01); routes (d) and (e) rest on adapter behaviour not established ((c) not established)."),
("sub", "A09 RE-03 (A10 side here); AS-02, AS-23, AS-24; A10-AP-24 (part AX).",
 "A09 RE-03 (A10 side here); AS-02, AS-23, AS-24; A10-AP-24 (part AX; AX-01)."),

# ---------------- AS-08 ----------------
("sub", "the notifier's own design LD TG6 (L1936 to L1945, A14's): a POST with a timeout, a 429 sleep of up to 5 s and retries on 5xx.",
 "the notifier's own design LD TG6 (L1936 to L1945, A14's): a POST with a timeout, a 429 sleep of up to 5 s and retries on 5xx. Later texts bound TG6's retries: `config/system_config.yaml` L393 to L396 (`alerts.telegram.send_deadline_seconds: 8`, \"M-A2: hard wall-clock cap on ONE send() ... Alert sends are synchronous on live threads ... a hung endpoint must not hold them\") and `core/config_loader.py` L989 to L996 (code default 8.0; \"Sends are synchronous on live threads, so this is what stops a hung Telegram endpoint from holding an order/kill/signal path\"); interface fact (A14's): `alerts/telegram_notifier.py` `send` L348 to L396 runs in the caller's thread, under the whole-send deadline L249 to L256, L610 to L615 (added at check: AS check A.1, AS-08; C.1 (a))."),
("corr", "INTERPRETATION: if `notifier.send` follows TG6 synchronously, the cancel on the three routes that pass broker ids can wait for its timeouts and retries; the notifier's behaviour is A14's (A10-U-13).",
 "INTERPRETATION: `notifier.send` is a synchronous call (A14's; stated by M-A2), so on the three routes that pass broker ids the cancel always waits for the send to return, up to the configured deadline (committed 8 s; code default 8.0; production-effective UNKNOWN); the duration in any case is runtime (A10-U-13, narrowed).",
 "AS check A.1, AS-08"),
("sub", "(b) fails (that the alert delays the cancel is not certain: it depends on the notifier, A14's);",
 "(b) fails (that the alert delays the cancel is not certain: it depends on the notifier, A14's) " + OPEN + ": AS-08 (i) condition (b). The check: with the synchronous send stated (M-A2) and confirmed at the call contract, this basis no longer holds as written: the cancel always waits for the alert, up to 8 s at the committed value; only the wait's length is runtime; whether a bounded wait counts as the mechanism failing for certain under the A09 AUDIT's single reading of (b) (cancellation is never first) or the material outcome, a harmful delay, is runtime, is a reading question; if (b) holds, (c) (persist and registration failures, documented as handled) and (d) (the docstring \"Cancellation is first\" is the only source on the order) are to be tested explicitly; AS check A.1, AS-08, and E.3 point 2);"),

# ---------------- AS-09 ----------------
("corr", "the H-3 comment in `place()` (OP L966 to L970): \"No cross-module private attribute access -- FundManager.required_margin() encapsulates its leverage map internally\";",
 "the H-3 comment in `place()` (OP L966 to L970): \"No cross-module private attribute access -- FundManager.required_margin() encapsulates its leverage map internally\" (its subject is FundManager's leverage map: it replaces a hard-coded 0.20 with `required_margin`; reading it as a file-wide rule against `_engine._co._adapter` is an INTERPRETATION);",
 "AS check A.1, AS-09: one intent source over-read"),
("sub", "ZA17 (CO L132): cover orders have variety \"co\".",
 "ZA17 (CO L132): cover orders have variety \"co\". For part (i): OP L3927 to L3928 (\"Bug B (P0 2026-06-15): FullEntryEngine has no `adapter` attribute; OrderPlacer holds the broker adapter directly as self._adapter\"), which contradicts the comment at L4590 to L4591 in the same file and confirms it stale; for part (ii): the Open Issues Register entry A04-26 (Resolution, external context checked 13-Nov-2026: Kite's modify and cancel \"carry the variety in the request, and the documentation says it is important to send the right one\"), an earlier approved record that states the expectation without establishing the broker's answer (A10-U-11 stays UNKNOWN) (added at check: AS check A.1, AS-09; two sources missed)."),
("corr", "against the file's own \"No cross-module private attribute access\" and with a stale comment",
 "against the H-3 comment's \"No cross-module private attribute access\" read as a file-wide rule (INTERPRETATION) and with a stale comment",
 "AS check A.1, AS-09"),

# ---------------- AS-11 pointers ----------------
("sub", "(the configuration-consumption side of `smart_tgt.enabled` is A10-AP-04, part AX, and the registration gate is A10-AP-34, part AL; here only the alert text is counted)",
 "(the configuration-consumption side of `smart_tgt.enabled` is A10-AP-04, part AX (AX-04, which sends the registration side to AL-06 (ii)), and the registration gate is A10-AP-34, part AL (AL-06 (ii)); here only the alert text is counted)"),
("sub", "- **Cross-reference:** A10-AP-23; A10-AP-04 (part AX), A10-AP-34 (part AL); AS-15 (the MARKET entry); A02 K-28 (cited).",
 "- **Cross-reference:** A10-AP-23; A10-AP-04 (part AX; AX-04), A10-AP-34 (part AL; AL-06 (ii)); AS-15 (the MARKET entry); A02 K-28 (cited)."),

# ---------------- AS-12 pointers ----------------
("sub", "and the fill-time handoff's if/elif would find no branch (A10-AP-33, part AL).",
 "and the fill-time handoff's if/elif would find no branch (A10-AP-33, part AL; AL-05)."),
("sub", "- **Cross-reference:** A10-AP-25; A10-AP-33 (part AL); AS-01.",
 "- **Cross-reference:** A10-AP-25; A10-AP-33 (part AL; AL-05); AS-01."),

# ---------------- AS-14 point 8 ----------------
("corr", "(8) whether the notifier call in `_handle_placement_failure` can delay the broker cancel (A10-U-13; AS-08 (i); the notifier is A14's);",
 "(8) how long the synchronous `notifier.send` call (bounded by the configured whole-send deadline, committed 8 s) delays the broker cancel at runtime (A10-U-13; AS-08 (i); the notifier is A14's);",
 "AS check A.1, AS-14, point 8, consequential on AS-08"),

# ---------------- AS-15 ----------------
("sub", "(A04's record, unchanged; not re-read here beyond the record).",
 "(A04's record, unchanged; not re-read here beyond the record). In A10's own file, on the same side: OP-NS4's superseded note, OP L134 to L140, records the broker's rejection text \"Market orders without market protection are not allowed\" (the 15-Jun rejection; there about SL-M orders); it does not establish the broker's answer to a MARKET entry (added at check: AS check A.1, AS-15; result and KNOWN DEFECT test unchanged)."),

# ---------------- AS-32 ----------------
("corr", "(2) L1891 (`orders.order_placer`, Outputs)",
 "(2) L1895 (`orders.order_placer`, Outputs)",
 "AS check A.1, AS-32: line reference"),

# ---------------- MATCH rows ----------------
("sub", "the stale \"~:944\" / \"~:959\" references in the comment are A10-AP-10's (part AE); AS-02 (a raising check) |",
 "the stale \"~:944\" / \"~:959\" references in the comment are A10-AP-10's (part AE; AE-09); AS-02 (a raising check) " + CONF + ": AE-21 (part AE) counts the same A-3 re-check as a MATCH against OP-LM1) |"),
("sub", "the stale OP4 \"inside place()\" is A01 M-44 / A10-AP-10 (part AE) |",
 "the stale OP4 \"inside place()\" is A01 M-44 / A10-AP-10 (part AE; AE-09; A01 M-44's A10 side is AX-08) |"),
("sub", "A09 (the unrounded basis, PD-13 unchanged); FIX-025's adjustment is part AE's |",
 "A09 (the unrounded basis, PD-13 unchanged); FIX-025's adjustment is part AE's (AE-04) " + CONF + ": AE-32 (part AE) counts the same finding, prices passed unrounded with the adapter as the sole snap point, OP L928 to L931, within its MATCH) |"),
("sub", "the pre-submission statuses are part AE's (A10-AP-01, P1-S079) |",
 "the pre-submission statuses are part AE's (A10-AP-01, P1-S079; AE-01) |"),
("sub", "the link's call site and its unchecked row count are part AE's (P1-S063; A10-AP-09) |",
 "the link's call site and its unchecked row count are part AE's (P1-S063; A10-AP-09; AE-08) |"),
("corr", "MATCH (A10 side: the trade status as FIX-068 states)",
 "MATCH, with a recorded conflict (M21 OP5 step 7, L69 to L75, and its test list L183, \"Adapter raises BrokerTimeoutError -> same handling\": orders row FAILED and `fund_manager.release` on any adapter exception; FIX-068, OP L1434 to L1437, \"Do NOT mark FAILED, do NOT release capital\", names and reverses that handling) (A10 side: the trade status as FIX-068 states)",
 "AS check A.1, AS-31: recorded conflict missed"),
("sub", "the queue, its unwired reader and the G7 docstring are A10-AP-24 (part AX) |",
 "the queue, its unwired reader and the G7 docstring are A10-AP-24 (part AX; AX-01) |"),

# ---------------- AS.5 handoffs ----------------
("sub", "the \"ORDER PLACED — <symbol>\" title parsed by `scripts/generate_screened_stocks_csv.py` L9 and L183 and described in `docs/symbol_logging_audit_2026-05-09.md` L31 to L96 | AS-06, AS-11 |",
 "the \"ORDER PLACED — <symbol>\" title parsed by `scripts/generate_screened_stocks_csv.py` L9 and L183 and described in `docs/symbol_logging_audit_2026-05-09.md` L31 to L96; the ops dashboard reads and shows the declared `order_protocol` of each strategy file (`ops_dashboard/backend/readers/config_reader.py` L60 to L88, L79), which no placement code reads (AS-01; AUD05 L668) (added at check: AS-M01, an A15 interface fact, not counted) | AS-01, AS-06, AS-11 |"),
("sub", "| Other A10 parts | part AE: the contract of `place()` (A10-AP-01; A06 ET-01), reservation ownership and the two releases (A10-AP-02; A06 EV-05), the absent validation in `place()` and the protocols (A10-AP-06; A06 WA-07, A08 RT-19, A09 PD-14), unchecked writes (A10-AP-09), the stale texts before submission incl. \"does not send Telegram alerts\" and the A-3 comment's line references (A10-AP-10); part AL: the unknown protocol at the handoff (A10-AP-33), the smart-target registration (A10-AP-34); part AX: `smart_tgt.enabled` consumption (A10-AP-04), the timeout route, its queue and the G7 docstring (A10-AP-24; A08 VO-04's recovery side) |",
 "| Other A10 parts | part AE: the contract of `place()` (A10-AP-01; A06 ET-01: AE-01), reservation ownership and the two releases (A10-AP-02; A06 EV-05: AE-02), the absent validation in `place()` and the protocols (A10-AP-06; A06 WA-07, A08 RT-19, A09 PD-14: AE-05), unchecked writes (A10-AP-09: AE-08), the stale texts before submission incl. \"does not send Telegram alerts\" and the A-3 comment's line references (A10-AP-10: AE-09); part AL: the unknown protocol at the handoff (A10-AP-33: AL-05), the smart-target registration (A10-AP-34: AL-06 (ii)); part AX: `smart_tgt.enabled` consumption (A10-AP-04: AX-04, with AL-06 (ii)), the timeout route, its queue and the G7 docstring (A10-AP-24; A08 VO-04's recovery side: AX-01) |"),

# ---------------- AS.6 totals ----------------
("sub", "Of the 43 inherited items, 36 are disposed by an AS record, 6 by a pointer that counts nothing here, and 1 inline (A06 ET-07): A04 CL-17 and A04 RD-01 (to A04, reason stated);",
 "Of the 43 inherited items, 36 are disposed by an AS record, 6 by a pointer that counts nothing here, and 1 inline (A06 ET-07), as the writer disposed them; at the check A04 CL-17's disposition became an inline A10-side record (AS check A.2) " + OPEN + ": its count), so 36 by a record, 5 by a pointer and 2 inline: A04 CL-17 (inline since the check) and A04 RD-01 (to A04, reason stated);"),
("corr", "AS-16 to AS-31 (AS-19 and AS-23 with a recorded conflict)",
 "AS-16 to AS-31 (AS-19, AS-23 and AS-31 with a recorded conflict)",
 "AS check A.1, AS-31; B"),
("sub", "AS-08 part (i) ((a) holds; (b) fails);",
 "AS-08 part (i) ((a) holds; (b) fails " + OPEN + ": AS-08 (i) condition (b), reopened by the check));"),
("sub", "No contested reading arises in this part. |",
 "No contested reading arises in the writer's records; the check opens one (AS-08 (i) condition (b)). |"),
("sub", "- **Not counted here, cited only:** A10-AP-01, AP-02, AP-04, AP-06, AP-09, AP-10, AP-24, AP-33, AP-34 (other parts);",
 "- **Not counted here, cited only:** A10-AP-01 (AE-01), AP-02 (AE-02), AP-04 (AX-04, AE-12), AP-06 (AE-05), AP-09 (AE-08), AP-10 (AE-09), AP-24 (AX-01), AP-33 (AL-05), AP-34 (AL-06) (other parts);"),
("sub", "- **Records not tied to a single allocated item** (components of STUDY section 4 audited under method step 1): AS-16 to AS-19, AS-21 (and the components also carried by inherited items in AS-20, AS-22, AS-24 to AS-31).",
 "- **Records not tied to a single allocated item** (components of STUDY section 4 audited under method step 1): AS-16 to AS-19, AS-21 (and the components also carried by inherited items in AS-20, AS-22, AS-24 to AS-31).\n"
 "- **The check (summary):** 32 records checked, 26 CONFIRMED and 6 CORRECTED (AS-04, one source mis-assigned; AS-08, an intent source missed and the KNOWN DEFECT basis of part (i); AS-09, one source over-read and two missed; AS-14 point 8; AS-31, a recorded conflict missed; AS-32, a line reference), none NOT SUPPORTED or OUT OF SCOPE; 65 of 65 items disposed once (script); 64 dispositions confirmed and one corrected (A04 CL-17); one missed item, AS-M01, an A15 interface fact carried in section 6.5 and not counted; totals after the corrections: ISSUE 13 (14 if the A04 CL-17 inline side is counted), UNKNOWN / NOT ESTABLISHED 2, MATCH 16, records observation 1."),
# ---------------- pointer IDs and list wording (assembly) ----------------
("sub", "the queue's reader is unwired (A10-AP-24, part AX) |", "the queue's reader is unwired (A10-AP-24, part AX: AX-01) |"),
("sub", "the two-release pattern in part AE's record for A10-AP-02);", "the two-release pattern in part AE's record for A10-AP-02, AE-02);"),
("sub", "so 36 by a record, 5 by a pointer and 2 inline: A04 CL-17 (inline since the check) and A04 RD-01 (to A04, reason stated);",
 "so 36 by a record, 5 by a pointer and 2 inline (A06 ET-07; A04 CL-17 since the check). The writer's six pointers: A04 CL-17 and A04 RD-01 (to A04, reason stated);"),
("sub", "(to part AE's record for A10-AP-06); A06 ET-01 (to part AE's record for A10-AP-01).", "(to part AE's record for A10-AP-06, AE-05); A06 ET-01 (to part AE's record for A10-AP-01, AE-01)."),
("sub", "(part AE, A10-AP-02; part AX, A10-AP-24).", "(part AE, A10-AP-02: AE-02; part AX, A10-AP-24: AX-01)."),
("sub", "- Production-effective configuration (A10-U-01, part AX's):", "- Production-effective configuration (A10-U-01, part AX: AX-03, point 1):"),
# ---------------- another topic's IS number qualified (convention, section 1.7) ----------------
("sub", "; IS-580: MARKET \"only for the SNR-V2", "; A08 IS-580: MARKET \"only for the SNR-V2"),
]
