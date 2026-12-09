import sys; sys.path.insert(0, "/home/claude/a10_fieldwork/ASSEMBLY/work")
import build as B
F = "/home/claude/a10_fieldwork/"
def d(p, chk):
    return f"`{B.DRAFTS[p].split('/')[-1]}` (SHA-256 `{B.sha(B.DRAFTS[p])}`) and its check `{chk}` (SHA-256 `{B.sha(F+p[:2]+'/'+chk)}`)"
res = {}
# ---- file 1: P1
st = B.newstats(); body = B.body("P1", None, st)
f1 = "A10_ENTRY_HANDOFF_AND_ORDER_CONSTRUCTION_2026-12-09.md"
lines = B.header("A10 evidence: entry handoff and order construction (part P1)",
  "Part P1 of the A10 STUDY fieldwork: the three entry routes into `OrderPlacer.place()` (caller side, in A06's "
  "`signals/signal_processor.py`; call sites only); what reaches `place()` (the A09 prices, quantity, strategy and identifiers, "
  "consumed, not re-derived); the module-level slippage functions of `orders/order_placer.py` (L251-390); `OrderPlacer.__init__` "
  "and its `main.py` construction (A01's file, call site only); and `place()` up to the protocol choice and the values handed to "
  "the engine (OP:871-1356): every check, default, transformation and omission before submission; the configuration keys read in "
  "that range; the A10 side of the inherited items in P1 scope; UNKNOWNs and points for the AUDIT; boundary pointers. Direction "
  "questions 1-5 and 8 (with parts of 14, 15, 17, 20).", "part P1", st)
lines += B.conventions("part P1 as above (plan section 4, P1).",
  "OP = orders/order_placer.py; SP = signals/signal_processor.py; OM = orders/order_manager.py; yaml = config/system_config.yaml.",
  d("P1", "A10_P1_CHECK.md"))
lines += body
res[f1] = (B.write(f1, lines), st)
# ---- file 2: P2
st = B.newstats(); body = B.body("P2", None, st)
f2 = "A10_ENTRY_PROTOCOLS_AND_BROKER_SUBMISSION_2026-12-09.md"
lines = B.header("A10 evidence: entry protocols, engines and broker submission (part P2)",
  "Part P2 of the A10 STUDY fieldwork: `EntryResult` and `EntryEngine` (orders/entry_engine.py); protocol selection in "
  "`FullEntryEngine` (orders/full_entry_engine.py); the CO and LIMIT entry execution (`CoPlusTgtProtocol.execute`, "
  "`LimitTripleProtocol.execute`, with `_circuit_limits` only as far as the entry uses it); `place()` from submission on "
  "(OP:1345-1763); `_handle_placement_failure` and the entry-side cancels; `_persist_entry_orders` and the OrderManager writes "
  "(`create_trade`, `insert_orders_atomic`, `insert_order`, `update_trade_status`, `link_signal_trade`); each entry `place_order` "
  "call into the A04 adapter as a call and its return/exception contract; duplicate submission; configuration keys read; the "
  "A10 side of the inherited items in P2 scope; UNKNOWNs and points for the AUDIT; boundary pointers. `place_exits`, "
  "`place_tgt_only` and `place_deferred_exits` / `_tgt_only` are not studied (A11 pointers in evidence file 4). Direction "
  "questions 6-8, 11, 14-16, 19, 21-22.", "part P2", st)
lines += B.conventions("part P2 as above (plan section 4, P2).",
  "file references are repository-relative at the baseline (for example `order_placer.py:1345`; `:1345` = the file named last).",
  d("P2", "A10_P2_CHECK.md"))
lines += body
res[f2] = (B.write(f2, lines), st)
# ---- file 3: P3 + addendum
st = B.newstats(); body = B.body("P3", None, st)
sta = B.newstats(); bodya = B.body("P3A", None, sta, heading_shift=1)
# addendum preamble (Claude's boundary paragraph) kept as the intro of the final section
import re
apre = open(B.DRAFTS["P3A"]).read().split("\n")
k = next(i for i, l in enumerate(apre) if l.startswith("## "))
intro = [l for l in apre[1:k] if l.strip()]
bodya = [re.sub(r'^### (\d+)\. ', r'### 14.\1 ', l) if isinstance(l, str) and l.startswith("### ") else l for l in bodya]
f3 = "A10_FILL_ACKNOWLEDGEMENT_AND_ENTRY_LIFECYCLE_2026-12-09.md"
stall = {k2: st[k2] + sta[k2] for k2 in st}
lines = B.header("A10 evidence: acknowledgement, fill and the entry lifecycle (part P3, with the carve-out addendum)",
  "Part P3 of the A10 STUDY fieldwork: `_FillEntry` and the fill map, the event subscriptions (interface only), the "
  "timeout-recovery accessors (entry side), `rehydrate_fill_map`; the partial-fill, status-change and full-fill handlers (entry "
  "side), with the A09 capital calls on fill events (caller-side sequencing and call-site inputs and outputs only); the "
  "protective-placement handoff points (handoff only, Q1 (b)); the entry-side consequences of cancelling an unfilled entry (B1); "
  "the OrderManager entry-lifecycle writes (`update_order_status`, `record_entry_fill`, latency, `update_trade_status`, "
  "`link_signal_trade`); correlation; restart (entry side); configuration keys; the A10 side of the inherited items in P3 scope; "
  "UNKNOWNs and points for the AUDIT; boundary pointers. Section 14 carries the carve-out addendum (plan section 3a, D-49): the "
  "caller-side facts at the seven `clamp_exit_into_band` and fill-time `calc_tgt_price` calls. Direction questions 9, 10, 12-14, "
  "16-18, 20, 23.", "part P3 and the P3 carve-out addendum (written by Claude, the lead)", stall,
  extra_rev=f" Of these, the carve-out addendum (section 14) holds {len(sta['asis'])+len(sta['corrected'])} statements P3A-S001 to P3A-S021 and 1 added at check (P3A-M01); the P3 draft {len(st['asis'])+len(st['corrected'])} and {len(st['added'])} added at check.")
lines += B.conventions("part P3 as above (plan section 4, P3; plan section 3a for section 14).",
  "OP = orders/order_placer.py; OM = orders/order_manager.py; MON = broker/order_monitor.py (A04's file; interface facts only); "
  "EV = core/events.py; SS = core/state_store.py; OSM = broker/order_state_machine.py; FM = capital/fund_manager.py; "
  "OPL = orders/order_protocol_limit.py.",
  d("P3", "A10_P3_CHECK.md") + f"; the addendum `A10_P3_CARVEOUT_ADDENDUM.md` (SHA-256 `{B.sha(B.DRAFTS['P3A'])}`), checked in the same check (section A2)")
lines += body
lines += ["", "## 14. Caller-side facts at the clamp and fill-time target calls (D-44 P4; D-49 carve-out)", ""] + intro + [""] + bodya
res[f3] = (B.write(f3, lines), stall)
# ---- file 4: P5 sections 1-5, 7-9
st = B.newstats(); body = B.body("P5", {1, 2, 3, 4, 5, 7, 8, 9}, st)
f4 = "A10_BOUNDARY_MAP_CONFIGURATION_CONCURRENCY_AND_RECOVERY_2026-12-09.md"
lines = B.header("A10 evidence: boundary map, configuration, concurrency and restart recovery (part P5, sections 1-5 and 7-9)",
  "Part P5 of the A10 STUDY fieldwork, sections 1-5 and 7-9: the A11 handoff map (pointers and boundary facts only; nothing below "
  "the Q1 (b) handoff is studied); the A12 handoff map (pointers only); the configuration keys consumed by the A10 files (consumer "
  "side; A02 owns the definitions); locks, threads, callbacks and ordering across the A10 files; restart recovery (entry side); "
  "the A10 leads of direction section 5; the intent-source inventory for the AUDIT (question 24); UNKNOWNs and points for the "
  "AUDIT. Section 6 of the part (the 140-item inherited map, P5-S054 to P5-S057) is evidence file "
  "`A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md`. Direction questions 20, 23 and 24, and section 5.", "part P5 (sections 1-5 and 7-9)", st,
  extra_rev=" Statements P5-S054 to P5-S057 (part section 6) are carried in evidence file A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md.")
lines += B.conventions("part P5 sections 1-5 and 7-9 as above (plan section 4, P5).",
  "OP = orders/order_placer.py, OM = orders/order_manager.py, FEE = orders/full_entry_engine.py, CO = orders/order_protocol_co.py, "
  "LIM = orders/order_protocol_limit.py, OR = orders/order_reconciler.py, SS = core/state_store.py, CL = core/config_loader.py, "
  "yaml = config/system_config.yaml, BL = config/broker_limits.yaml.",
  d("P5", "A10_P5_CHECK.md"))
lines += body
res[f4] = (B.write(f4, lines), st)
for f, (n, s) in res.items():
    print(f, n, {k2: len(v) for k2, v in s.items()})
