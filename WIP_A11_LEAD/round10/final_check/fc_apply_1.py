import sys; sys.path.insert(0, '/home/user/a11_lead/round10/final_check')
from fc_lib import *
FC = "Claude's Round 10 final check record"
# ---------- F-01 (AC-01): record's lines in P1-M01, P4-M01, P4-M02 ----------
edit_statement('P1', 'P1-M01', 'F-01', repl=[('(broker/rate_limiter.py\n  L235-244)', '(broker/rate_limiter.py\n  L236-244)')],
  marker='(corrected at E4: Round 2 record, section 4, M01; applied in the text at final check, F-01)', draft=None)
edit_statement('P4', 'P4-M01', 'F-01', repl=[('(MON L1252-1262)', '(MON L1250-1262)')],
  marker='(corrected at E4: Round 4 record, section 3, MISSED; applied in the text at final check, F-01)', draft=None)
edit_statement('P4', 'P4-M02', 'F-01', repl=[('kill_switch.py L1602-1603, L1642-1659', 'kill_switch.py L1600-1603, L1642-1659')],
  marker='(corrected at E4: Round 4 record, section 3, MISSED; applied in the text at final check, F-01)', draft=None)
# ---------- F-02 (AC-02): Resolution lines on seven P1 statements ----------
R = {
 'P1-S120': "Resolution (Round 2 record, section 2 (F-1)): UPHELD: the check's correction stands as applied: `system.smart_tgt.enabled` is read (OP L1749, the ORDER PLACED alert line; ops_dashboard/backend/services/capacity.py L127, L304, a display row) but not by the registration gate (OP L2204-2208). (Line added at final check, F-02.)",
 'P1-S123': "Resolution (Round 2 record, section 2 (F-1), row system.smart_tgt.enabled; section 3, row system.delivery_enabled): the enabled row: UPHELD as the check gives it. The delivery_enabled row: a correction added by Claude (the checker called the row right): the adapter also reads the key (main.py L2406 -> ZA L420), and ZA L593-602 refuses a real CNC order with OrderRejectedError when it is false (A04's). (Line added at final check, F-02.)",
 'P1-S124': "Resolution (Round 2 record, section 2 (F-1)): UPHELD: \"no code reads the key\" is replaced by the readers given in P1-S123; what holds is that the registration gate does not test it. (Line added at final check, F-02.)",
 'P1-S145': "Resolution (Round 2 record, section 2 (F-1)): UPHELD: the INTERPRETATION gains route (b)'s PARTIAL FILL alert, sent when the protective call returns (OP L1898-1912; P1-S021 as corrected), and the ORDER PLACED body's line \"Smart TGT monitoring: ACTIVE (FIXED mode)\", shown whenever a manager, a config and enabled are set, as they are on the committed wiring, while the registration it announces is never reached for a LIMIT_TRIPLE trade (P1-S028). (Line added at final check, F-02.)",
 'P1-S154': "Resolution (Round 2 record, section 2 (F-1)): UPHELD: \"no code reads the key\" is replaced by the readers given in P1-S123; what holds is that the registration gate does not test it. (Line added at final check, F-02.)",
 'P1-S159': "Resolution (Round 2 record, section 2 (F-1); section 3, P1-S055): UPHELD: in (j), enabled is read (alert text; dashboard display), not by the registration gate; in (h), the label follows P1-S055 (condition (c) fails; no KNOWN DEFECT). (Line added at final check, F-02.)",
 'P1-S164': "Resolution (Round 2 record, section 3, S164; section 5): UPHELD: item (4) is resolved by ledger Revision 2; item (5) follows P1-S055. (Line added at final check, F-02.)",
}
for sid, res in R.items():
    edit_statement('P1', sid, 'F-02', resolution=res, draft=None)
# ---------- F-03 (AC-03): E4 markers ----------
edit_statement('P2', 'P2-S044', 'F-03', marker='(corrected at E4: Round 2 record, section 6, S044; marker added at final check, F-03)',
  resolution="Resolution (Round 2 record, section 6, S044): UPHELD: \"crash-looping\" (TRM L204) and \"recovered\" (TRM L151) are sent from _loop's _record_cycle_failure / _record_cycle_success (L135, L137), after run_once has released the cycle lock; the record gives the release as L264-267 (the try/finally), which the text uses in place of the check's L266-267; all four on the manager thread. (Line added at final check, F-03.)", draft=None)
for k, sid, src in [('P3','P3-S034','Round 4 record, section 2'), ('P3','P3-S036','Round 4 record, section 2'),
                    ('P3','P3-S046','Round 4 record, section 2'), ('P6','P6-S087','Round 6 record, section 3, S087'),
                    ('P6','P6-S102','Round 6 record, section 3, S102')]:
    edit_statement(k, sid, 'F-03', marker=f'(corrected at E4: {src}; marker added at final check, F-03)', draft=None)
# ---------- F-21: rewrap the P3-S036 line that begins with ">=" (it would render as a quote) ----------
replace_once('P3', 'for `direction == "SHORT"` (L573), the rounded value is\n  >= current_sl (L571-574);',
             'for `direction == "SHORT"` (L573), the rounded value\n  is >= current_sl (L571-574);', 'F-21')
print('\n'.join(LOG))
