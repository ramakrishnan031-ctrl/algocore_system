# A19 AUDIT notes: sources of intent (working notes)
D37 = module_37_integration_smoke.txt; DH = phase_h_chaos_tests.txt; DW = v2_foundation_wrapup.txt; F1 fix1; F4 fix4; CB0 = 00_index; CB1 = 01_framework_bible; CB2 = 02_scenario_catalog
- D37 L5-20 purpose E2E no mocks; L22-44 IT3/IT4 SimKiteClient with place_order, order_history, positions, margins; "Each method has a script attribute"
- D37 L46-71 SC1 happy path to COMPLETE + commit, ledger rows; L73-78 SC2 status REJECTED_vwap_position; L80-84 SC3; L86-89 SC4; L91-95 SC5; L97-105 SC6 EOD opposite side exit, eod log row, kill SOFT then resumed; L107-114 SC7 CLOSED_MANUAL, release_used, log row
- D37 L141-144 IT9 thread leaks: fail test if threads remain; L149-152 IT11 marker integration; L154-158 IT12 diagnostics; L160-185
- DH L9, L25-32 test_chaos.py + marker; L34-42 injection methods; CX4-CX13 ten scenarios; L192 "If any scenario test FAILS: system has a real bug. Fix before paper trial"; file test_chaos.py is NOT in baseline (git ls-tree)
- DW L41-43 test commands pytest tests\ -q; 
- F1 L8-9 "Tests should be deterministic regardless of real-world date."
- F4 L18-23, L53-60 dev split; "tests don't run in production"; "Production VMs should NOT install"; but L77-81 and L103 run suite on VM
- CB0 L205-233 RTO measurement; L364-392 anti-hallucination: L367 every PASS must have evidence; L379 fix tools; L381 ambiguous => PASS_WITH_RISK
- CB1 L22-24 ANY invariant violation = CRITICAL finding; L26-76 invariants A-H; L82-83; L93-97 exit codes; L99-111 injector modes/types; L113-128 inspector; L130-145 network safety: max 300 s cap, never SSH; L147-169 runner flow: precondition checks, assertions, 7-tier; L187-195 cleanup; L197-202 idempotency; L204-213 exactly once; L215-220 every state transition; L222-230 forensic compare; L232-243 monitor alerts
- CB1 L249-261 PASS = exactly as designed, all invariants hold; FAIL = violated an invariant
- CB1 L436-473 prerequisites: revert TEMP values, full DB backup, config backup
- CB2 per scenario asserts; L800-803 CT135 cleanup should REFUSE; L971-1012 gold standard "ANYTHING ELSE = fix and re-run"; L1070-1104 Phase 3 pre-live certification; L1146-1160 success criteria => PLACE that says which tests must pass (STUDY 15.2 answer)
- PI9 = phase_i_final_verdict.txt L194-198 deferral of Phase H; L295 "1187+ tests pass on every check"; L318-325 LIVE prerequisites (all must be green): "Chaos tests run and green"; "Kill switch manually triggered at least once in paper and resume tested"
- PLA = pre_live_audit_response.txt L112-124 missing from integration tests; L130 action BEFORE live: GAP A, B, C; L190 "Run ALL chaos scenarios in controlled environment before first real rupee"
- PIS = pending_items_snapshot.txt L126-144; M41 = consolidated_module_41 L14-16 Rama decided to run chaos tests AFTER paper trial
- DS = v2_design_spec.md L275-290 tests tree: test_recovery_scenarios, test_paper_live_parity, chaos/ test_api_failure, test_websocket_drop, test_kill_mid_position: none exist
=> answers STUDY 15.2
