EDITS = [
('''registration gate and call L2173-2199, the unregistration L2517-2525); a logger-name list
  (ops_dashboard/backend/services/system_logs.py L84); the effect-telemetry registry entry
  (config/expected_managers.yaml L335-338: `state: expected-absent`, reason "NEVER constructed — 0 refs in main.py
  (X6) ..."); and two comments''','''registration gate and call L2173-2199, the unregistration L2517-2526); a logger-name list
  (ops_dashboard/backend/services/system_logs.py L84); the effect-telemetry registry entry
  (config/expected_managers.yaml L335-338: `state: expected-absent`, reason "NEVER constructed — 0 refs in main.py
  (X6) ..."); a file-list entry (core/evidence_artefact_manifest.txt L63, a plain file list hashed by
  core/evidence_contract.py, docstring L265; it imports and constructs nothing); and two comments'''),
('''expected-absent`, reason "zero importers repo-wide (IA-P4-01b)") and documents.''','''expected-absent`, reason "zero importers repo-wide (IA-P4-01b)"), a file-list entry
  (core/evidence_artefact_manifest.txt L78; not an importer) and documents.''', 1),
('''"cache miss; smart_tgt tolerates 0 (LTP lookup fallback)" (OP L2220), names''','''"cache miss; smart_tgt tolerates 0 (LTP lookup fallback)" (OP L2221), names''', 1),
('''`qty` and `initial_sl`
  are stored (L271-273, L187-189, L289-291) and read by no STM logic (grep of STM: their only other use is the INFO
  text, L298).''','''`qty` and `initial_sl`
  are stored (L271-273, L187-189, L289-291) and the stored keys are read by no STM logic (grep of STM): `qty`'s only
  uses are the stored values (L273, L189, L291), and the INFO text (L296-300) does not contain it; `initial_sl` also
  seeds `current_sl` (L272, L290) and appears in the INFO text (L298).'''),
('''example after an unregistration whose DELETE failed, P3-S026) is recovered''','''example after an unregistration whose DELETE failed, P3-S025) is recovered''', 1),
]
