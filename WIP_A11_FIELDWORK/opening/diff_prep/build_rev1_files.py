#!/usr/bin/env python3
"""Revision 1 of the A11 opening ledger and part plan: adds Table L3 row FH-38 (cited only) after ChatGPT's NOT PASS of
the opening register diff (point 1). Reads the first versions, writes *_REV1_* files next to them. Argument: HH:MM IST."""
import itertools, re, sys

t = sys.argv[1]
assert re.fullmatch(r'[0-9]{2}:[0-9]{2}', t), t
D = '/home/user/a11_fieldwork/opening/'
LED0 = D + 'A11_INHERITED_HANDOFF_LEDGER_2026-12-11.txt'
LED1 = D + 'A11_INHERITED_HANDOFF_LEDGER_REV1_2026-12-11.txt'
PLN0 = D + 'A11_OPENING_CHECKPOINT_AND_STUDY_PART_PLAN_2026-12-11.txt'
PLN1 = D + 'A11_OPENING_CHECKPOINT_AND_STUDY_PART_PLAN_REV1_2026-12-11.txt'


def once(s, old, new):
    assert s.count(old) == 1, (old[:90], s.count(old))
    return s.replace(old, new)


# ------------------------------------------------------------------ ledger
s = open(LED0, encoding='utf-8').read()
s = once(s, 'A11 INHERITED-HANDOFF LEDGER (for ChatGPT\'s review)\n',
         'A11 INHERITED-HANDOFF LEDGER, REVISION 1 (for ChatGPT\'s review)\n')
s = once(s, 'Prepared by Claude: 11-Dec-2026, 10:08 IST\n',
         'Prepared by Claude: 11-Dec-2026, 10:08 IST\n'
         'Revision 1: 11-Dec-2026, ' + t + ' IST, after ChatGPT\'s review of the opening register diff (NOT PASS, point 1):\n'
         'Table L3 gains row FH-38 (CITED ONLY), with its line ranges re-verified at the baseline, and the L3 count becomes\n'
         '38 rows. Nothing else changes: L1, L2, L4, the reconciliation and every count other than L3\'s are as in the first\n'
         'version. This ledger is a working file for review; it is not kept in the repository (D-17).\n')
s = once(s, 'Companion file: A11_OPENING_CHECKPOINT_AND_STUDY_PART_PLAN_2026-12-11.txt (the part plan uses',
         'Companion file: A11_OPENING_CHECKPOINT_AND_STUDY_PART_PLAN_REV1_2026-12-11.txt (the part plan uses')
s = once(s, '- Counts were re-derived twice by script;',
         '- Revision 1: FH-38 comes from Claude\'s completeness check of all 80 functions of A10\'s six order files (static\n'
         '  parse at the baseline, opening/a10_sweep.py), made on Rama\'s caution of 11-Dec-2026, 10:53 IST, that A10 ran at\n'
         '  high effort; its line ranges were re-read at the baseline by statement boundaries and agree with A10\'s evidence.\n'
         '- Counts were re-derived twice by script;')
s = once(s, '(functional handoff; D-49 Q1 (b), D-48 B2) ...... 37 rows\n',
         '(functional handoff; D-49 Q1 (b), D-48 B2) ...... 38 rows\n'
         '          FH-36, FH-37 and FH-38 are cited only (FH-38 added in Revision 1).\n')


def row(rid, code, src, part):
    out = []
    for i, (c, a, p) in enumerate(itertools.zip_longest(code, src, part, fillvalue='')):
        assert len(c) <= 68 and len(a) <= 21 and len(p) <= 20, (c, a, p)
        lead = rid if i == 0 else ''
        out.append((lead.ljust(7) + c.ljust(69) + a.ljust(22) + p).rstrip())
    return '\n'.join(out)


fh38 = row('FH-38', [
    'New (Revision 1), CITED ONLY: the entry-path branches that touch the',
    'SL and TGT legs, studied by A10 as entry-side work; A11 points to',
    'them and does not study them again. OP.place OP:1563-1731 (fill-map',
    'and order-monitor registration; its SL and TGT blocks OP:1623-1650',
    'and OP:1652-1675 run only when the protocol returns their ids, and',
    'both protocols return them empty at the baseline);',
    'OP._persist_entry_orders OP:4677-4701 (the SL and TGT order rows,',
    '"normally empty here; kept for safety"); LIM.execute LIM:239-248 and',
    'CO.execute CO:156-165 (the EntryResult returned with empty SL and',
    'TGT ids, deferred to place_exits); CO.execute CO:123-133 (the CO',
    'entry call with its built-in SL bracket, trigger_price=sl_price)',
], [
    'P2-S060, P2-S063,',
    'P2-S064 (place);',
    'P2-S086 (persist);',
    'P2-S008, P2-S030,',
    'P2-S042 (returns);',
    'P2-S027, P2-S032',
    '(CO entry call)',
], [
    'P1 (cited, all of',
    'it; A3, B5);',
    'P3 (cited,',
    'CO:123-133: the SL',
    'that SmartTgtManager',
    '._modify_co_sl',
    'modifies; C9)',
])
s = once(s, 'FH-37  OP.rehydrate_fill_map OP:773-839 (A10\'s): its SL, TGT and EOD rows   A10 STUDY 8.2         P7 (cited)\n'
            '       are the restart source of exit-leg events\n',
         'FH-37  OP.rehydrate_fill_map OP:773-839 (A10\'s): its SL, TGT and EOD rows   A10 STUDY 8.2         P7 (cited)\n'
         '       are the restart source of exit-leg events\n' + fh38 + '\n')
s = once(s, 'CO about 90). The nine A11 index files total 4,886 lines.\n',
         'CO about 90). The nine A11 index files total 4,886 lines.\nFH-36 to FH-38 are cited only and are not in that count.\n')
open(LED1, 'w', encoding='utf-8').write(s)

# ------------------------------------------------------------------ plan
p = open(PLN0, encoding='utf-8').read()
p = once(p, 'A11 OPENING CHECKPOINT AND STUDY PART PLAN (for ChatGPT\'s review)\n',
         'A11 OPENING CHECKPOINT AND STUDY PART PLAN, REVISION 1 (for ChatGPT\'s review)\n')
p = once(p, 'Prepared by Claude: 11-Dec-2026, 10:24 IST\n',
         'Prepared by Claude: 11-Dec-2026, 10:24 IST\n'
         'Revision 1: 11-Dec-2026, ' + t + ' IST, after ChatGPT\'s review of the opening register diff (NOT PASS, point 1):\n'
         'ledger row FH-38 (cited only) added in B6, D1, P1, P3, E3 and annex 2, and the L3 count is now 38 rows; the\n'
         'companion ledger is its Revision 1. Rama decided D1 (a), D2 (a), D3 (a), D4 (a) and D5 (1) on 11-Dec-2026 and\n'
         'confirmed the read-back (Revision 1) at 11:23 IST; this revision changes none of that. Nothing else changes.\n')
p = once(p, 'Companion files: A11_INHERITED_HANDOFF_LEDGER_2026-12-11.txt (the itemised ledger',
         'Companion files: A11_INHERITED_HANDOFF_LEDGER_REV1_2026-12-11.txt (the itemised ledger')
p = once(p, 'B6 The protective and exit workflow inside A10-owned files: ledger Table L3, rows FH-01 to FH-37 (about 3,000 lines in\n'
            '   five A10 files). This is the receiving-side workflow that D-49 Q1 (b) gives to A11; the files stay A10\'s (D1).\n',
         'B6 The protective and exit workflow inside A10-owned files: ledger Table L3, rows FH-01 to FH-38 (about 3,000 lines in\n'
         '   five A10 files; FH-36 to FH-38 cited only). This is the receiving-side workflow that D-49 Q1 (b) gives to A11;\n'
         '   the files stay A10\'s (D1).\n')
p = once(p, 'only; FH-36 (the seven carve-out calls) and\n'
            '   FH-37 (rehydrate_fill_map) cited only, A09\'s formulas not re-audited [Claude\'s recommendation]. (b) The nine files\n',
         'only; FH-36 (the seven carve-out calls),\n'
         '   FH-37 (rehydrate_fill_map) and FH-38 (the entry-path branches that touch the SL and TGT legs; Revision 1) cited\n'
         '   only, A09\'s formulas not re-audited [Claude\'s recommendation]. (b) The nine files\n')
p = once(p, '   L3267; FH-35 where used; FH-36 cited only (LIM L324, L346; OP L2872, L3166).\n',
         '   L3267; FH-35 where used; FH-36 cited only (LIM L324, L346; OP L2872, L3166); FH-38 cited only (OP place L1563 to\n'
         '   L1731, OP _persist_entry_orders L4677 to L4701, LIM execute L239 to L248, CO execute L123 to L133 and L156 to\n'
         '   L165; questions A3 and B5).\n')
p = once(p, '   Code: orders/smart_tgt_manager.py (22), orders/breakeven_manager.py (11), orders/sl_breach_monitor.py (10); the\n'
            '   managers\' side of FH-05.\n',
         '   Code: orders/smart_tgt_manager.py (22), orders/breakeven_manager.py (11), orders/sl_breach_monitor.py (10); the\n'
         '   managers\' side of FH-05; FH-38 cited only (CO execute L123 to L133: the cover order\'s built-in stop-loss, which\n'
         '   SmartTgtManager._modify_co_sl modifies; question C9).\n')
p = once(p, '(all 140 functions and 37 L3 rows to a part and a STUDY section)',
         '(all 140 functions and 38 L3 rows to a part and a STUDY section)')
p = once(p, 'FH-37 P7 (cited for\nexit-leg restart only).\n',
         'FH-37 P7 (cited for\nexit-leg restart only). FH-38 cited only (Revision 1): P1 (all of it; questions A3 and B5), P3 (CO L123 to L133;\n'
         'question C9).\n')
open(PLN1, 'w', encoding='utf-8').write(p)

for f in (LED1, PLN1):
    long = [i + 1 for i, l in enumerate(open(f, encoding='utf-8').read().split('\n')) if len(l) > 120]
    print(f.split('/')[-1], 'long lines:', long)
