### A.2 MATCH records

| Record | Verdict | Note |
|---|---|---|
| AE-21 | CONFIRMED | OP:1049-1058 and OP:1320-1343 (raised before the `try`, so the loop cannot retry it); `is_active("entry")` True for SOFT_KILL or HARD_KILL (`capital/kill_switch.py` L510-520); locked text L626-640 and "locked wins" L620-621; module 21 OP2 L22, L27-28 and test L204-205 as quoted. The recorded conflict and its resolution by the locked file's own rule are stated, not decided. |
| AE-22 | CONFIRMED | `create_trade` OP:996 and `link_signal_trade` OP:1028 precede the first quote read (OP:1108) and `engine.execute` (OP:1345); link exception → `_handle_placement_failure(..., broker_order_ids=())` and raise (OP:1029-1037); OMgr2 PENDING_FILL (OM:12-13, OM:197-198). |
| AE-23 | CONFIRMED | SP:2251-2266: stored `entry_price`, `sl_price`, `tgt_price`, `release_ltp` (L2262) and `entry.trigger_price` (L2263); `place()` re-derives no price; FIX-025 OP:905-926; target fallback only for `None` OP:934-935. |
| AE-24 | CONFIRMED | `PROCESSED` only after a normal return (SP:1543, 2290, 2583); TIMEOUT branches SP:1464-1484, 2269-2282, 2565-2577; every decline raises (AE-01). |
| AE-25 | CONFIRMED | `place()`'s first statement is the telemetry count (OP:901-904); no throttle in `place()`; `admit(symbol)` at SP:1410, 2225, 2530 precedes each call (SP:1446, 2251, 2553). |
| AE-26 | CONFIRMED | OP:355-361 (`flat_tiers` only), OP:674-677 (`getattr` fallback `[]`), committed `mode: sl_fraction` (YAML L670), "kept for A/B" (YAML L675). |
| AE-27 | CONFIRMED | `main.py` L3074-3077; `get_price_band` only for the override band (OP:989). |
| AE-28 | CONFIRMED | OP:279-322 returns a list, no I/O, no raise by design (docstring OP:287-293). |
| AE-29 | CONFIRMED | Units as stated at OP:1111, 1124, 1128, 388 (percent), OP:4097-4098 (percent), OP:1204-1209 (fraction), OP:739-744 (fraction, shown ×100), OP:352 (fraction of the stop distance); YAML comments L323, L325, L655-656, L671. |
| AE-30 | CONFIRMED | `entry_order_type` passed unchanged (OP:1355); `entry_est` stored and passed as `entry_price` (OP:1003, 1349); LIMIT protocol sends price 0.0 for MARKET (`orders/order_protocol_limit.py` L210). |
| AE-31 | CONFIRMED | OP:971-973, written at OP:1007; `required_margin` docstring `capital/fund_manager.py` L503-508; dashboard docstring `ops_dashboard/backend/readers/db_reader.py` L490-504 (quoted correctly, including the 5 % SL-M buffer note L501-504); schema comment L136; H-3 comment OP:966-970. |
| AE-32 | CONFIRMED (one citation corrected) | Ten keyword arguments OP:1345-1356 against `orders/full_entry_engine.py` L72-86; "Does not compute prices (caller supplies entry/sl/tgt)" L20-21. Citation: the V3 gap map's sentence "never derives an SL — it accepts `sl_price` as an input parameter the whole way down" is at `docs/v3/V3_STEP7_ENTRY_ENGINE_GAPMAP.md` L27, not L12-20 (also in AE.9's row). |
| AE-33 | CONFIRMED | Seven required collaborators (OP:562-570); BL-7b validation OP:597-603; subscriptions OP:693, 697, 700; construction `main.py` L3061-3087. Observation for part AS, not a change here: the construction also omits `rr_ratio` and `default_order_protocol` (defaults 2.0 and "LIMIT_TRIPLE", OP:571-572), already covered by A10-AP-03 and P1-S052. |
| AE-34 | CONFIRMED | OP:4066-4151 as described; LIVE test uses `mode_label` = `args.mode.upper()` (`main.py` L2241, L2645), so "LIVE" matches the live CLI mode. |
| AE-35 | CONFIRMED | OP:251-276, 325-390, 975-991, 1011-1012, 1117-1121; YAML L662-674, L682-694; `docs/SYSTEM_MAP.md` L1671-1681. |

STATUS: DONE (A.1 and A.2)
