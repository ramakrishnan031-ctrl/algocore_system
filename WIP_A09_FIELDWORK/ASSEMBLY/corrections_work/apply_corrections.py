#!/usr/bin/env python3
"""A09 assembly - corrections helper (working file, not a project record; D-17).

Applies the corrections of A09_ASSEMBLY_CHECK.md under the lead's decisions 1-6 of 01-Dec-2026.
Each target is REBUILT from its unchanged copy in pre_correction/ plus every edit listed for it,
so a run is repeatable and never applies an edit twice.

Usage:  IST_TIME=HH:MM python3 -I apply_corrections.py KEY [KEY ...]   (KEY in FILES; STUDY last)
        python3 -I apply_corrections.py --verify                         (checks; writes CORRECTIONS_LOG.md table)
"""
import os, re, sys, textwrap

A = '/home/claude/a09_fieldwork/ASSEMBLY'
PRE = A + '/pre_correction'
CHECKFILE = A + '/A09_ASSEMBLY_CHECK.md'
LOGFILE = A + '/CORRECTIONS_LOG.md'
FILES = {
    'P01': 'evidence/A09_PRICE_DERIVATION_AND_PRICE_MATH_2026-12-01.md',
    'P02': 'evidence/A09_POSITION_SIZER_2026-12-01.md',
    'P03': 'evidence/A09_RISK_ENGINE_AND_PROCESSOR_CAPS_2026-12-01.md',
    'P04': 'evidence/A09_FUND_MANAGER_LIFECYCLE_2026-12-01.md',
    'P05': 'evidence/A09_LEDGER_REHYDRATION_INVARIANT_AND_DRIFT_2026-12-01.md',
    'P06': 'evidence/A09_GOVERNOR_ALLOCATOR_AND_SHADOW_ENGINE_2026-12-01.md',
    'P07': 'evidence/A09_CONFIGURATION_AND_CROSS_TOPIC_ITEMS_2026-12-01.md',
    'H': 'evidence/A09_PRIOR_TOPIC_HANDOFFS_2026-12-01.md',
    'INV': 'evidence/A09_SOURCE_FILE_INVENTORY_2026-12-01.md',
    'STUDY': 'A09_STUDY_2026-12-01.md',
}
STYLE = {'P01': 'A', 'P02': 'B', 'P03': 'B', 'P04': 'A', 'P05': 'A', 'P06': 'B', 'P07': 'A'}
TIME = os.environ.get('IST_TIME', 'HH:MM')
RH = (' Checked by a second helper (A09_ASSEMBLY_CHECK, not kept, D-17) and corrected by Claude in the '
      'independent check, 01-Dec-2026 %s (IST)' % TIME)
EVID = ('`A09_PRICE_DERIVATION_AND_PRICE_MATH_2026-12-01.md`, `A09_POSITION_SIZER_2026-12-01.md`, '
        '`A09_RISK_ENGINE_AND_PROCESSOR_CAPS_2026-12-01.md` and `A09_FUND_MANAGER_LIFECYCLE_2026-12-01.md`')
INTRO_NEW = ('Added in the independent check (Claude, 01-Dec-2026): facts that the part\'s check noted on confirmed '
             'statements and that no evidence statement held, each added as a new statement numbered after the '
             'last, marked "(added at check)" and naming the statement it adds to.')

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

def E(item, mode, old=None, new=None, result='verbatim', note='', chk='new', verify='new', gone='old', ci=False,
      prefix=None, start=None, end=None):
    """One correction. chk: text that must occur in the checker's file ('new' = the new text; None = none).
    verify: text that must occur in the target after all edits. gone: text that must no longer occur."""
    return dict(item=item, mode=mode, old=old, new=new, result=result, note=note, chk=chk, verify=verify,
                gone=gone, ci=ci, prefix=prefix, start=start, end=end)

# ---------------------------------------------------------------- new statements (decision 3; doubt 2)
NEW_STATEMENTS = {
 'P02': [
  ('P02-S196', 'FACT', 'interface, P01\'s subject; adds to P02-S037', '17',
   'On the retest path the bad-structure reject runs before sizing (`signals/signal_processor.py` L2446-2452), '
   'so a wrong-side stop cannot reach the sizer there.', ''),
  ('P02-S197', 'FACT', 'the tier route in force; adds to P02-S139', '18',
   'The default tier route is the one in force at the committed files, since `v3_hardgate_mode` is "shadow" '
   '(`config/scoring_weights.yaml` L39; `screening/secondary_screener.py` L96, L202, L310: only "enforce" changes '
   'the live tier).', ''),
 ],
 'P04': [
  ('P04-S144', 'INTERPRETATION', 'A03 P-11 point (4); adds to P04-S102', '13',
   'For A03 P-11 point (4), the record stays held in the running process only when the step between the CANCELLED '
   'commit and the release fails by an exception (for example in the lookup at `orders/eod_squareoff.py` L908, '
   'caught at L937-940); after a process stop the restart rebuilds memory at once.', 'Evidence: the lines named.'),
  ('P04-S145', 'FACT, HISTORICAL', 'the initialisation guard; adds to P04-S034', '14',
   '`get_live_reservations` (L1543-1560) and `today_realized_pnl_carryover` (L1938-1965; by design, docstring '
   'L1953-1954) also skip the initialisation guard.', 'Evidence: the lines named.'),
  ('P04-S146', 'FACT, HISTORICAL', 'a comment in A01\'s file; adds to P04-S009', '15',
   'The `main.py` comment at L2692 ("While force_intraday_only=true (current state)") is stale against the '
   'committed file (HISTORICAL; A01\'s file).', 'Evidence: `main.py` L2692; the committed value at P04-S009.'),
  ('P04-S147', 'INTERPRETATION', 'arithmetic; adds to P04-S080', '16',
   'With the buffer, the original COVER_ORDER RESERVE row holds 1,050.00, so the restored commit at the same price '
   'has an excess of 1,050.00 − 1,200.00 = −150.00, which reaches the per-bucket guard if the bucket has less than '
   'about 149.00 of slack (P04-S072\'s mechanism).', 'Evidence: P04-S080 and P04-S072.'),
 ],
 'P05': [
  ('P05-S096', 'FACT', 'the 09:15 test at the thread\'s start; adds to P05-S020', '1',
   'The 09:15 test runs when the thread starts (`main.py` L997, L1004-1007), late in the boot (L4113), so a process '
   'that began before 09:15 but reaches L4113 after it skips the sync ("started after 09:15, skipping re-sync").',
   'Evidence: the lines named.'),
  ('P05-S097', 'INTERPRETATION, HISTORICAL, UNKNOWN / NOT ESTABLISHED', 'the 41 % threshold; adds to P05-S044', '2',
   'The 41 % example assumes that the broker blocks exactly the fund manager\'s margin; the G3 docstring itself '
   'records the broker\'s MIS margin as per instrument and marked to market (`orders/order_reconciler.py` '
   'L3739-3741), so the exact threshold is UNKNOWN / NOT ESTABLISHED as well.', 'Evidence: the lines named.'),
  ('P05-S098', 'FACT', 'the boot route\'s log; adds to P05-S040', '8',
   '`main.py` L2823 logs `exc_info=True` without the exception\'s context, so on this route the anomaly list is not '
   'logged at all.', 'Evidence: the lines named.'),
  ('P05-S099', 'FACT', 'the reconciler\'s two sources; adds to P05-S067', '9',
   'CHECK5 and G3 both publish `source_module="order_reconciler"` (`orders/order_reconciler.py` L2569, L3915), so '
   'the handler cannot tell those two apart even by source; among the three escalating sources it applies one '
   'rule.', 'Evidence: the lines named.'),
  ('P05-S100', 'INTERPRETATION', 'the shared counter; adds to P05-S017', '10',
   '"counted once" assumes that the shared counter is not already at 2 from check-7 LOG_ONLY events, which would '
   'make a LOG_ONLY 09:15 event SOFT_ESCALATED (P05-S071).', 'Evidence: P05-S017 and P05-S071.'),
  ('P05-S101', 'FACT', 'the generic boot route; adds to P05-S003 and P05-S049', '11',
   'An uncaught exception leaves `_main_locked` through `main()`\'s `finally` (`main.py` L2187-2190) to the module '
   'handlers: a `TradingSystemError` exits 1 (L4288-4290), any other exception 2 (L4291-4293).',
   'Evidence: the lines named.'),
 ],
 'P06': [
  ('P06-S133', 'INTERPRETATION', 'the loader side of the cutoff; library behaviour as documented, nothing run; adds '
   'to P06-S008', '3',
   'Through `load_all` a non-string never reaches `_parse_hhmm`: PyYAML resolves an unquoted `12:00` as the YAML 1.1 '
   'base-60 integer 720 (`requirements.txt` L6), and Pydantic does not convert an integer into a `str` field by '
   'default (`requirements.txt` L7; the class sets no `coerce_numbers_to_str`), so such a file fails the load '
   '(`ConfigSchemaError`, `core/config_loader.py` L2506-2514) instead of becoming 12:00.', ''),
  ('P06-S134', 'FACT, INTERPRETATION', 'the strategies\' own windows; adds to P06-S101', '4',
   'Fifteen committed strategy files end their own window at 15:00 and `config/strategies/pb01_breakout_retest.yaml` '
   'L73 ends it at 11:00; for a strategy whose own window closes earlier, the per-strategy check '
   '(`signals/signal_processor.py` L977) rejects its signals first from that time, so "rejected by the governor for '
   'the rest of the global window" holds for strategies whose own window ends at 15:00.', ''),
  ('P06-S135', 'FACT', 'records; A03 AUDIT L1017-1029; adds to P06-S083 and P06-S105', '6',
   'A03 H-49 records the ownership in its Owner field as "A09 or A18 (index question)" under the classification '
   'ISSUE; OPEN QUESTION is this part\'s label for that open point only.', ''),
  ('P06-S136', 'FACT', 'the close writers\' gross P&L; adds to P06-S024', '12',
   'Both financial close writers set `gross_pnl` to `net_pnl` when no gross is passed ("a zero-cost close", '
   '`core/state_store.py` L1846-1850, L1857, L2454-2457); the reconciler\'s manual-close call passes '
   '`gross_pnl = pnl_delta + charges` (`orders/order_reconciler.py` L1396).', ''),
 ],
 'P07': [
  ('P07-S061', 'FACT', 'configuration; adds to P07-S019', '5',
   'Of the ten strategies without pullback wait, `pb01_breakout_retest` is disabled (`enabled: false`, '
   '`config/strategies/pb01_breakout_retest.yaml` L30), so strategy control refuses it before the re-anchor; nine '
   'enabled strategies can reach it.', 'Evidence: the lines named.'),
 ],
}

def wrap(text, indent=''):
    lines = textwrap.wrap(text, width=120, subsequent_indent=indent, break_long_words=False, break_on_hyphens=False)
    for ln in lines[1:]:
        body = ln[len(indent):]
        assert not re.match(r'([-*+] |#|>|\d+[.)] )', body), 'unsafe wrapped line: ' + ln
    return '\n'.join(lines)

def statement_text(style, sid, label, subject, body, evidence):
    tail = (' ' + evidence) if evidence else ''
    if style == 'A':
        return wrap('- **%s** | %s | (added at check) (%s) %s%s' % (sid, label, subject, body, tail), '  ')
    return wrap('**%s** — %s. (added at check) (%s) %s%s' % (sid, label, subject, body, tail))

def new_block(key):
    st = STYLE[key]
    items = [statement_text(st, *(s[:3] + s[4:])) for s in NEW_STATEMENTS[key]]
    sep = '\n' if st == 'A' else '\n\n'
    return '\n' + wrap(INTRO_NEW) + '\n\n' + sep.join(items) + '\n'

def new_edits(key):
    out = []
    for sid, label, subject, item, body, evidence in NEW_STATEMENTS[key]:
        out.append(E('4 doubt 2, item %s (decision 3): new statement %s' % (item, sid), 'none', new=body,
                     chk=body[1:], verify='**%s**' % sid, gone=None, ci=True,
                     note='the checker\'s proposed text as a new statement marked "(added at check)", numbered after '
                          'the last; its prefix "Note carried from the P0n check:" replaced by the marker and the '
                          'subject "(%s)", its first letter capitalised where the checker\'s text began lower case; '
                          'label %s' % (subject, label)))
    return out

# ---------------------------------------------------------------- evidence edits
EDITS = {}
EDITS['P01'] = [
 E('5.4 (decision 4): P01-S110 neutral wording', 'ws',
   old='This agrees with A02 T-07\'s own INTERPRETATION that "at the baseline file values it may never act", and is recorded as an A09-side code reading only (D-44 P2).',
   new='A02 T-07\'s own INTERPRETATION, unchanged, says that "at the baseline file values it may never act"; this statement is an A09-side code reading only, not a confirmation of T-07 (D-44 P2).',
   note='wording only, label unchanged; listed in the revision history (checker 7, point 4)'),
 E('2.5: P01-S156 unresolved ID', 'ws', old='Evidence: A04 AUDIT, OA-36 and P02-S321\'s row.',
   new='Evidence: A04 AUDIT, OA-36, and the A04 AUDIT\'s row for A04\'s own statement P02-S321 ("stays UNKNOWN", A04 AUDIT L2034).',
   gone=None, note='A04 AUDIT L2034 re-read: the row says "stays UNKNOWN"'),
 E('4 doubt 1, 1C: section 12 preface', 'exact', old='The checker\'s omissions (CHECK section 3, O-01 to O-09)',
   new='The checker\'s omissions (O-01 to O-09)', chk='(O-01 to O-0n)', result='implemented',
   note='the checker\'s proposed form "(O-01 to O-0n)"; applied because decision 2 wants nothing pointing to a check file (section 3 of it)'),
 E('decision 6 / checker 7 point 4: revision history', 'line_append', prefix='**Revision history:**',
   new=RH + ': P01-S110\'s last sentence is reworded to the neutral form that the part\'s check proposed (A02 T-07\'s own INTERPRETATION set beside this A09-side reading, unchanged and not confirmed; D-44 P2), wording only, its label unchanged; P01-S156\'s evidence names the A04 AUDIT\'s row for A04\'s own statement P02-S321 (an A04 ID, not an A09 statement); the section 12 preface no longer names a section of the check file. The file holds 166 statements; none is added.',
   chk=None, gone=None, result='implemented', note='lists P01-S110 as the checker asked'),
]
EDITS['P02'] = [
 E('4 doubt 1, 1C: section 9.4 preface', 'exact', old='The checker\'s omissions (CHECK, O-01 to O-07)',
   new='The checker\'s omissions (O-01 to O-07)', chk='(O-01 to O-0n)', result='implemented',
   note='the checker\'s proposed form; decision 2 (no pointer to a check file)'),
 E('decision 6: section 9.4 count', 'ws', old='with these seven, this file holds 195).',
   new='with these seven, the part holds 195, and with the two statements added in the independent check below, this file holds 197).',
   chk=None, result='implemented', note='count updated after the statements added under decision 3'),
] + new_edits('P02') + [
 E('decision 6: revision history', 'line_append', prefix='**Revision history:**',
   new=RH + ': two facts that the part\'s check noted on confirmed statements, found in no evidence statement, are added as P02-S196 and P02-S197, each marked "(added at check)" (section 9.4); the section 9.4 preface no longer names the check file. The file holds 197 statements.',
   chk=None, gone=None, result='implemented'),
]
EDITS['P03'] = [
 E('2.6: P03 revision-history O-03 mapping', 'ws',
   old='Cross-references to the P02 check\'s omissions O-02 and O-04 are written as P02-S190 and P02-S192',
   new='Cross-references to the P02 check\'s omissions O-02, O-03 and O-04 are written as P02-S190, P02-S191 and P02-S192'),
 E('4 doubt 1, 1B: P03 L361 (P03-S035)', 'ws', old='(as P02-S144, corrected by its CHECK,', new='(as P02-S144, corrected at check,'),
 E('4 doubt 1, 1B: P03 L1122 (P03-S113)', 'ws', old='(committed "shadow", P02 CHECK at P02-S150)',
   new='(committed "shadow", P02-S150, corrected at check)'),
 E('4 doubt 1, 1C: P03 L17 context-part note', 'ws',
   old='with their CHECK files, which govern where they correct a draft statement;',
   new='as checked (their evidence files `A09_PRICE_DERIVATION_AND_PRICE_MATH_2026-12-01.md` and `A09_POSITION_SIZER_2026-12-01.md`);',
   chk=None, result='implemented', note='alike the checker\'s P04 proposal; decision 2 (the note named the check files, which are not kept)'),
 E('4 doubt 1, 1C: section 11.4 preface', 'exact', old='The checker\'s omissions (CHECK, O-01 to O-07)',
   new='The checker\'s omissions (O-01 to O-07)', chk='(O-01 to O-0n)', result='implemented',
   note='the checker\'s proposed form; decision 2'),
 E('decision 6: revision history', 'line_append', prefix='**Revision history:**',
   new=RH + ': P03-S035 and P03-S113 name the corrected statements P02-S144 and P02-S150 instead of the P02 check; the section 0 note on the context parts and the section 11.4 preface name the parts\' evidence files instead of the check files; the mapping of the P02 check\'s omission O-03 is added above. The file holds 155 statements; none is added.',
   chk=None, gone=None, result='implemented'),
]
EDITS['P04'] = [
 E('4 doubt 1, 1B: P04 L408 (P04-S046)', 'ws', old='P02-S120 (CHECK correction).', new='P02-S120 (corrected at check).'),
 E('4 doubt 1, 1C: P04 L36-37 context-part note', 'ws',
   old='- Checked parts used for context (the CHECK governs where it corrects): P01 (`A09_P01_CHECK.md`) and P02 (`A09_P02_CHECK.md`). Cross-references name their statement IDs.',
   new='- Parts used for context: P01 and P02 as checked (their evidence files `A09_PRICE_DERIVATION_AND_PRICE_MATH_2026-12-01.md` and `A09_POSITION_SIZER_2026-12-01.md`). Cross-references name their statement IDs.',
   chk='Parts used for context: P01 and P02 as checked (their evidence files `A09_PRICE_DERIVATION_AND_PRICE_MATH_2026-12-01.md` and `A09_POSITION_SIZER_2026-12-01.md`). Cross-references name their statement IDs.',
   note='the checker\'s proposed text; decision 2 (the note named the check files, which are not kept)'),
 E('4 doubt 1, 1C: section 13 preface', 'exact', old='The checker\'s omissions (CHECK section 7, O-01 to O-07)',
   new='The checker\'s omissions (O-01 to O-07)', chk='(O-01 to O-0n)', result='implemented',
   note='the checker\'s proposed form; decision 2'),
] + new_edits('P04') + [
 E('decision 6: revision history', 'line_append', prefix='**Revision history:**',
   new=RH + ': P04-S046 names P02-S120 as corrected at check; the section 0 note on the context parts and the section 13 preface name the parts\' evidence files instead of the check files; four facts that the part\'s check noted on confirmed statements, found in no evidence statement, are added as P04-S144 to P04-S147, each marked "(added at check)". The file holds 147 statements.',
   chk=None, gone=None, result='implemented'),
]
EDITS['P05'] = [
 E('4 doubt 1, 1B: P05 L166 (P05-S012)', 'ws', old='P04-S030 as corrected by the P04 CHECK', new='P04-S030, corrected at check'),
 E('4 doubt 1, 1B: P05 L277 (P05-S024)', 'ws', old='the P04 CHECK corrects its line references',
   new='its schema line references are corrected at check'),
 E('4 doubt 1, 1B: P05 L458 (P05-S040)', 'ws',
   old='(P04-S062, CONFIRMED by the P04 CHECK\'s line-by-line trace; not re-proved here)', new='(P04-S062; not re-proved here)'),
 E('4 doubt 1, 1B: P05 L461 (P05-S040)', 'ws', old='(P04 CHECK precisions (iii) and (iv))',
   new='(for example a DELIVERY entry of 10 at 2,500, topped up by 200.00 on a drift to 2,520 and filled there, leaves the replayed buckets 200.00 above `_total` once the carry is added, `capital/fund_manager.py` L1832-1837)'),
 E('4 doubt 1, 1B: P05 L462 (P05-S040)', 'ws', old='(P04 CHECK precision (i))',
   new='(`main.py` L2814-2825 logs CRITICAL `capital_state_inconsistent`, closes the store and returns 3)'),
 E('4 doubt 1, 1B: P05 L479 (P05-S041)', 'ws', old='(P04-S123 and its CHECK note)', new='(P04-S123; P04-S101)'),
 E('4 doubt 1, 1B: P05 L580 (P05-S051)', 'ws',
   old='(P04-S044; by the P04 CHECK\'s correction of P04-S104 (b), replayed records cause no per-strategy cap gap)',
   new='(P04-S044; replayed records cause no per-strategy cap gap, P04-S104, corrected at check, case (b))'),
 E('4 doubt 1, 1B: P05 L619 (P05-S056)', 'ws', old='(the P04 CHECK\'s note to P04-S066)',
   new='(`capital/invariant.py` L155-160, L232-233; for NaN the per-bucket guards, L2427-2443, do not fire)'),
 E('4 doubt 1, 1C: P05 L35 context-part note', 'ws',
   old='- Checked parts used for context (the CHECK governs where it corrects): P01 to P04 (`A09_P0n_CHECK.md`). Cross-references name their statement IDs;',
   new='- Parts used for context: P01 to P04 as checked (their evidence files ' + EVID + '). Cross-references name their statement IDs;',
   chk=None, result='implemented', note='alike the checker\'s P04 proposal; decision 2'),
 E('4 doubt 1, 1C: section 10 preface', 'exact', old='The checker\'s omissions (CHECK section 6, O-01 to O-03)',
   new='The checker\'s omissions (O-01 to O-03)', chk='(O-01 to O-0n)', result='implemented',
   note='the checker\'s proposed form; decision 2'),
] + new_edits('P05') + [
 E('decision 6: revision history', 'line_append', prefix='**Revision history:**',
   new=RH + ': the references to the P04 check\'s notes and precisions in P05-S012, P05-S024, P05-S040, P05-S041, P05-S051 and P05-S056 are written as the statements and lines that hold their content; the section 0 note on the context parts and the section 10 preface name the parts\' evidence files instead of the check files; six facts that the part\'s check noted on confirmed statements, found in no evidence statement, are added as P05-S096 to P05-S101, each marked "(added at check)". The file holds 101 statements.',
   chk=None, gone=None, result='implemented'),
]
EDITS['P06'] = [
 E('4 doubt 2, item 7 / decision 5: P06-S039 lines (new factual error)', 'ws',
   old='L890, L904 to L998, L2029, L2035 to L2094, L2388, L2394 to L2431',
   new='L890, L904 to L998, L2030, L2035 to L2094, L2389, L2394 to L2431', chk=None, result='implemented',
   note='"L2029" -> "L2030" and "L2388" -> "L2389" as the checker states; re-read at the baseline: `reservation_id: Optional[str] = None` at L890, L2030, L2389; L2029 and L2388 are the `start_mono` lines'),
 E('4 doubt 1, 1B: P06 L409 (section 3 preface)', 'ws',
   old='(P02-S061 to P02-S066, P02-S131, P02-S136, P02-S158, P02-S167; all confirmed in the P02 CHECK)',
   new='(P02-S061 to P02-S066, P02-S131, P02-S136, P02-S158, P02-S167)'),
 E('4 doubt 1, 1B: P06 L534 (P06-S062)', 'ws', old='FACT (P02-S136, confirmed in the P02 CHECK; restated from the allocator side)',
   new='FACT (P02-S136; restated from the allocator side)'),
 E('4 doubt 1, 1B: P06 L968 (P06-S110)', 'ws', old='(P03-S134, confirmed in the P03 CHECK)', new='(P03-S134)'),
 E('4 doubt 1, 1B: P06 L1068 (P06-S123)', 'ws', old='P02-S062 with its CHECK note',
   new='P02-S062; P02-S136 (no performance weight reaches the sizer)'),
 E('4 doubt 1, 1C: P06 L26-27 context-part note', 'ws',
   old='- **Context parts:** P01 to P04 (DRAFT and CHECK files; where a CHECK corrects a draft statement, the CHECK governs). Cross-references are by statement ID (for example P02-S136, confirmed in the P02 CHECK).',
   new='- **Context parts:** P01 to P04 as checked (their evidence files ' + EVID + '). Cross-references are by statement ID (for example P02-S136).',
   chk=None, result='implemented', note='alike the checker\'s P04 proposal; decision 2'),
 E('4 doubt 1, 1C: section 8.4 preface', 'exact', old='The checker\'s omissions (CHECK, O-01 to O-04)',
   new='The checker\'s omissions (O-01 to O-04)', chk='(O-01 to O-0n)', result='implemented',
   note='the checker\'s proposed form; decision 2'),
] + new_edits('P06') + [
 E('decision 6: revision history', 'line_append', prefix='**Revision history:**',
   new=RH + ': P06-S039\'s evidence lines for `reservation_id = None` are corrected to L2030 and L2389 (L2029 and L2388 are the `start_mono` lines; re-read at the baseline); the references to the P02 and P03 checks in the section 3 preface, P06-S062, P06-S110 and P06-S123 are written as the statements that hold their content; the section 0 note on the context parts and the section 8.4 preface name the parts\' evidence files instead of the check files; four facts that the part\'s check noted on confirmed statements, found in no evidence statement, are added as P06-S133 to P06-S136, each marked "(added at check)". The file holds 136 statements.',
   chk=None, gone=None, result='implemented'),
]
P07_S016_NEW = ('Corrections and additions from the parts\' checks that this section carries: P04-S116\'s line for `conditional_allocation_enabled` is L340 (P04-S116, corrected at check); P04-S117: A02 K-07 covers `emergency_exit_buffer_pct` and `sl_limit_offset_pct`, not `gtt_sl_limit_offset_pct`, and `product_map` spans L157-162 (P04-S117, corrected at check); P02-S161: the readers of `position_sizing` also include `reports/daily_trade_review.py` L1209 and further dashboard files (P02-S161, corrected at check; none changes what the sizer receives); P03-S120: the "production" 0.05 for `risk.daily_loss_limit_pct` in `scripts/revert_temp_config.py` is A02 F-22 with Open Issues A02-01 (b), F-20 being the "TEMP" substring test (P03-S120, corrected at check); the three performance keys are also displayed by the dashboard (`ops_dashboard/backend/services/capacity.py` L272-274, `config_view.py` L822-831; P02-S161, corrected at check); check 7 uses `capital_drift_tolerance` alone, while `capital_drift_tolerance_pct` and `human_order_margin_tolerance` widen only G3\'s tolerance (`orders/order_reconciler.py` L4024, L3871-3880); P01-S159 (added at the P01 check) (no validator on `sr_detector.sl_buffer_pct`) and P01-S166 (added at the P01 check) (the strategy entry-window fields); P04-S143 (added at the P04 check) (the auditor\'s reads of the fund-manager default and its G2 leverage warning). Evidence: the statements and lines named.')
ROWS3 = [  # identical rows in STUDY 13.2/13.3, P07 Tables 3.1/3.2 and the handoffs file
 ('13-1 / 4 doubt 1, 1A-1B: A01 C36d Check cell', 'none CORRECTED; P01 CHECK note on S137',
  'none CORRECTED; P01-S035 (`_safe_tick` falls back to `DEFAULT_TICK`)'),
 ('13-1 / 4 doubt 1, 1A-1B: A03 R-05 Check cell', 'P04-S124 CORRECTED; P04 CHECK on S124 (R-05 case (i))',
  'P04-S124 CORRECTED (R-05 case (i))'),
]
def rows3(where):
    out = [E(i + ' (' + where + ')', 'exact', old=o, new=n) for i, o, n in ROWS3]
    out.append(E('13-1 / 4 doubt 1, 1A-1B: A06-09 Check cell (' + where + ')', 'exact',
                 old='| none CORRECTED; P01 CHECK point (c) |', new='| none CORRECTED |', chk=None,
                 verify='| P07-S029 | P01-S109 to P01-S117 | none CORRECTED |' if where != 'STUDY' else '| A06-09 | OIR L3135 (Owner) | P07-S029 | none CORRECTED |',
                 note='"none CORRECTED", the checker\'s text for the case that P01-S110 is reworded (decision 4)'))
    return out
EDITS['P07'] = [
 E('decision 5 / 4 doubt 1, 1C: stale P07 convention line', 'ws',
   old='"Pnn CHECK O-xx" is an omission recorded by that part\'s checker.',
   new='"(added at check, O-xx)" marks a statement added from omission O-xx of that part\'s check; "(added at check)" alone marks a statement added in the independent check (section 6).',
   chk='"(added at check, O-xx)" marks a statement added from omission O-xx of that part\'s check', result='verbatim',
   note='the checker\'s sentence, with one clause added for the plain marker of the statement added under decision 3'),
 E('4 doubt 1, 1B: P07 L71 (Table 1.1, entry_method)', 'line_cell', prefix='| `entry_method` |',
   old='P01-S129 (CHECK note)', new='P01-S129', chk=None, verify=None, result='implemented',
   note='the checker\'s parenthesis explains that the note\'s texts are already in the read-location cells; only "(CHECK note)" is dropped'),
 E('4 doubt 1, 1B: P07 L75 (Table 1.1, sl_min_pct)', 'line_cell', prefix='| `sl_min_pct` |',
   old='P01-S129 (CHECK note)', new='P01-S129', chk=None, verify=None, result='implemented',
   note='as for L71'),
 E('4 doubt 1, 1B: P07 L90 (P07-S003)', 'ws', old='P06-S101 CHECK note);', new='P06-S101; P06-S134 (added at check));',
   chk='P01-S166 (added at the P01 check); P06-S101', result='implemented',
   note='the checker\'s text; its instruction "carry the note into P06-S101" is done as the new P06-S134 (decision 3), which is cited'),
 E('4 doubt 1, 1B: P07 L144 (Table 1.4)', 'ws', old='P02-S151 (CHECK note); P06-S099', new='P02-S161, corrected at check; P06-S099'),
 E('4 doubt 1, 1B: P07 L187 (Table 1.7 note)', 'ws', old='(P05-S080, CHECK note):',
   new='(P05-S080; `orders/order_reconciler.py` L4024 for check 7, L3871-3880 for G3):'),
 E('4 doubt 1, 1B: P07 L239 (P07-S011)', 'ws',
   old='(the A15 dashboard displays all three from the raw file, P02-S151 CHECK note)',
   new='(the A15 dashboard displays all three from the raw file, P02-S161, corrected at check)'),
 E('4 doubt 1, 1B: P07 L280-289 (P07-S016 body)', 'span', start='CHECK results carried into this section (the CHECK governs):',
   end='Evidence: the CHECK files named.', new=P07_S016_NEW, gone='CHECK results carried into this section'),
 E('4 doubt 1, 1B: P07 L438 (P07-S028)', 'ws',
   old='(CONFIRMED in the P04 CHECK: a RESERVE row and then a RELEASE row with the reasons',
   new='(a RESERVE row and then a RELEASE row with the reasons', gone='CONFIRMED in the P04 CHECK'),
 E('4 doubt 1, 1B: P07 L441 (P07-S028)', 'ws', old='Evidence: P04-S120, P04-S127 and their CHECK verdicts.',
   new='Evidence: P04-S120, P04-S127; `signals/signal_processor.py` L1403, L2220, L2526.'),
 E('4 doubt 1, 1B: P07 L452 (P07-S029)', 'ws', old='(as CORRECTED in the P04 CHECK, the shared description fits U-01)',
   new='(as corrected at check: the shared description fits U-01)'),
 E('4 doubt 1, 1B: P07 L454 (P07-S029)', 'ws', old='lines as corrected in the P04 CHECK', new='lines as corrected at check'),
 E('4 doubt 1, 1B: P07 L457 (P07-S029)', 'ws',
   old='(P01 draft section 7 preface; P01 CHECK point (c), with its wording note on P01-S110)',
   new='(the P01 evidence file, section 7 preface; P01-S110)'),
 E('4 doubt 1, 1B: P07 L458 (P07-S029)', 'ws', old='Evidence: the statements and CHECK files named;',
   new='Evidence: the statements named;'),
 E('4 doubt 1, 1C: P07 L500 (P07-S032 provenance note)', 'ws', old='(found at check, P07 check of P07-S032)',
   new='(found at the P07 check)', result='verbatim', note='the checker\'s 1C proposal; decision 2 (it named a check entry)'),
 E('4 doubt 1, 1B: P07 L515 (P07-S034)', 'ws', old='as the P04 check of P04-S120 notes', new='A04 AUDIT L3575'),
] + rows3('P07') + [
 E('4 doubt 1, 1B: P07 L651 (Table 3.3, A02 F-20)', 'exact', old='P03 draft and CHECK (S120 CORRECTED)',
   new='P03-S120 (corrected at check)'),
 E('4 doubt 1, 1B: P07 L724 (P07-S036)', 'ws', old='(P06-S127 (a), CONFIRMED in the P06 CHECK)', new='(P06-S127 (a))'),
 E('4 doubt 1, 1B: P07 L751 (P07-S038)', 'ws', old='P03-S001 and its CHECK',
   new='P03-S001; RE13 at `config/system_config.yaml` L261, RE15 at `core/state_store.py` L614',
   note='RE13 and RE15 re-read at the baseline lines named'),
 E('4 doubt 1, 1B: P07 L817 (Table 4.1, rulings verification row)', 'ws', old='P03-S128 (and its CHECK note); A06 RS-12',
   new='P03-S128; A06 RS-12', chk='P03-S128; A06 RS-12', result='implemented',
   note='the checker\'s parenthesis "(the row already lists L705-744 and L822, which the note adds)" is its explanation, not cell text'),
 E('4 doubt 1, 1B / 7 point 5: P07 L1210 (P07-S047, new factual error)', 'ws',
   old='`tests/unit/test_sr_v2_continue.py`, P06-S062 CHECK; `tests/conftest.py`, P06-S063 CHECK;',
   new='`tests/unit/test_sr_v2_continue.py` L109 (writes `_perf_weights`); `ops_dashboard/tests/conftest.py` L204 (a fixture holding the three performance keys);',
   note='re-read at the baseline: L109 `sp._perf_weights = {}`; the three keys only at `ops_dashboard/tests/conftest.py` L204; the checker\'s "— this also corrects a wrong path ..." is its comment'),
 E('4 doubt 1, 1B: P07 L1296-1297 (P07-S056 point 1)', 'ws',
   old='are CORRECTED in their CHECK (P07-S032; rows of Tables 3.1 and 3.2), so the assembled STUDY should carry the CHECK\'s text for them (for example',
   new='are corrected at check (P07-S032; rows of Tables 3.1 and 3.2), and the STUDY carries their corrected text (for example',
   chk=None, result='implemented', note='the checker gives the change with "(...)" elisions; the elided parts kept'),
 E('4 doubt 1, 1B: P07 L1298 (P07-S056 point 1)', 'ws', old='P03-S088\'s file count, also CORRECTED in its CHECK, is cited',
   new='P03-S088\'s file count, also corrected at check, is cited', chk=None, result='implemented', note='as above'),
 E('4 doubt 1, 1B: P07 L1308 (P07-S056 point 6)', 'ws',
   old='(6) A06-09 stays OPEN (D-44 P2), with the P01 CHECK\'s wording note on P01-S110\'s "agrees with" (P07-S029);',
   new='(6) A06-09 stays OPEN (D-44 P2) (P07-S029; P01-S110);'),
 E('4 doubt 1, 1C: section 6 preface', 'exact', old='The checker\'s omissions (CHECK section 6, O-01 to O-03)',
   new='The checker\'s omissions (O-01 to O-03)', chk='(O-01 to O-0n)', result='implemented',
   note='the checker\'s proposed form; decision 2'),
 E('4 doubt 1, 1C: P07 L39 ("with their CHECK verdicts, notes and omissions applied")', 'none', result='not applied',
   chk=None, verify=None, gone=None, note='decision 2: process provenance kept as in the A07 and A08 records; it names no check file, section or entry'),
 E('4 doubt 1, 1C: P07 L483-485 Table 3.1 preface and the "CHECK" column headings (P07 L522, L605; handoffs)', 'none',
   result='not applied', chk=None, verify=None, gone=None,
   note='decision 2: the column and its preface are check provenance, kept as in A07 and A08 (STUDY 13.2 and 13.3 already head it "Check")'),
 E('4 doubt 1, 1C: P07 L498 ("25 of them CORRECTED in their CHECK")', 'none', result='not applied', chk=None,
   verify=None, gone=None, note='decision 2: generic check provenance, same meaning as "corrected at check"; kept'),
] + [E('4 doubt 2, item 19: P07-S059\'s dropped pointer "P02 CHECK on P02-S007"', 'none', result='not applied', chk=None,
        verify=None, gone=None, note='the checker: none needed (the note is P02-S149 and P07-S059 itself)')] + new_edits('P07') + [
 E('decision 6: revision history', 'line_append', prefix='**Revision history:**',
   new=RH + ': the references to the parts\' check notes and verdicts are written as the statements and lines that hold their content (P07-S003 with Table 1.1, P07-S006 with Table 1.4, P07-S008 with Table 1.7, P07-S011, P07-S016, P07-S028, P07-S029, P07-S034, P07-S036, P07-S038, P07-S041 with Table 4.1, and P07-S056); P07-S047 names `tests/unit/test_sr_v2_continue.py` L109 and the fixture `ops_dashboard/tests/conftest.py` L204 (`tests/conftest.py` holds no such line; re-read at the baseline); in Tables 3.1 to 3.3 the Check cells of A01 C36d, A03 R-05, A06-09 and A02 F-20 name statements instead of check notes (P01-S110 being reworded in the P01 evidence file); the section 0 convention on omission markers, P07-S032\'s provenance note and the section 6 preface no longer name the check file; one fact that the part\'s check noted on a confirmed statement, found in no evidence statement, is added as P07-S061, marked "(added at check)". The file holds 61 statements.',
   chk=None, gone=None, result='implemented'),
]
EDITS['H'] = rows3('handoffs') + [
 E('4 doubt 1, 1B: handoffs L151 last sentence (deleted)', 'ws',
   old='A04-20\'s history stays OPEN (P05-S005, P05-S006). The "P01 CHECK point (c)" in the A06-09 row refers to the P01 check\'s note that the draft keeps A06-09 OPEN and that P01-S110\'s words "agrees with" A02 T-07 can be read as a confirmation (a working note of the part\'s check, not an evidence statement).',
   new='A04-20\'s history stays OPEN (P05-S005, P05-S006).', chk=None,
   gone='The "P01 CHECK point (c)" in the A06-09 row', note='deleted, as the checker proposes once the A06-09 row is changed (P01-S110 reworded)'),
 E('4 doubt 1, 1B: handoffs L197 (A02 F-20)', 'exact', old='P03 draft and CHECK (S120 CORRECTED)', new='P03-S120 (corrected at check)'),
 E('decision 6: revision history', 'line_append', prefix='**Revision history:**',
   new=RH + ': the Check cells of A01 C36d, A03 R-05, A06-09 and A02 F-20 are changed as in the P07 evidence file\'s Tables 3.1 to 3.3, with which the rows stay identical, and the last sentence of the section 3 preface, which explained the A06-09 row\'s reference to a check note, is removed.',
   chk=None, gone=None, result='implemented'),
]
EDITS['INV'] = [
 E('4 doubt 3: INV-S10 sources', 'ws',
   old='UNKNOWN / NOT ESTABLISHED in this fieldwork: whether any of the nine A09 files changed after `7d4970a`, and whether',
   new='UNKNOWN / NOT ESTABLISHED in this fieldwork: whether any of the nine A09 files changed after `7d4970a` (at most one `capital/` file and one `orders/` file besides `orders/mis_autosquareoff.py` can have: Source Inventory (changes after the last recorded deployment); A04 STUDY L56), and whether',
   chk='Source Inventory (changes after the last recorded deployment); A04 STUDY L56', result='implemented',
   note='the checker\'s source names added, with the bound its STUDY 1.8 replacement states'),
 E('decision 6: revision history', 'line_append', prefix='**Revision history:**',
   new=RH + ': INV-S10 names two further records that narrow its UNKNOWN: the Source Inventory, row "Changes after the last recorded deployment" (one `capital/` file and two `orders/` files changed in the 33 commits after `686df1c`, 32 after `7d4970a`), and the A04 STUDY L56 (`orders/mis_autosquareoff.py`, changed after `7d4970a`).',
   chk=None, gone=None, result='implemented'),
]

# ---------------------------------------------------------------- STUDY edits
def study_edits(counts=None, lines=None):
    S = []
    add = S.append
    # header (decision 6)
    add(E('decision 6: STUDY revision history', 'line_append', prefix='**Revision history:**', new=RH + '.',
          chk=None, gone=None, result='verbatim', note='the lead\'s sentence, with the IST time of `TZ=Asia/Kolkata date`'))
    # 1.5 (decision 6)
    add(E('decision 6: 1.5 assembly decision recorded', 'exact',
          old=' (a clarification of D-44\'s working method, to be recorded at the next register commit)',
          new=', a clarification of D-44\'s working method (Decision Register, D-45, recorded with the commit of this STUDY)',
          chk=None, verify='(Decision Register, D-45, recorded with the commit of this STUDY)', result='verbatim',
          note='the lead\'s parenthesis; "to be recorded at the next register commit" replaced'))
    if counts:
        rows = [('P02', 'the position sizer', '188', '10', '7 (P02-S189 to P02-S195)', '195', '2 (P02-S196, P02-S197)'),
                ('P04', 'the fund manager\'s reservation, commit and release', '136', '12', '7 (P04-S137 to P04-S143)', '143', '4 (P04-S144 to P04-S147)'),
                ('P05', 'the fund manager\'s ledger, rehydration, invariant, drift and broker sync', '92', '6', '3 (P05-S093 to P05-S095)', '95', '6 (P05-S096 to P05-S101)'),
                ('P06', 'the governor, the performance allocator and the shadow engine', '128', '2', '4 (P06-S129 to P06-S132)', '132', '4 (P06-S133 to P06-S136)'),
                ('P07', 'configuration keys and cross-topic items', '57', '10', '3 (P07-S058 to P07-S060)', '60', '1 (P07-S061)')]
        for p, subj, w, c, a, tot, a2 in rows:
            assert counts[p] == int(tot) + int(a2.split()[0]), (p, counts[p])
            add(E('decision 6: 1.5 table row ' + p, 'exact', old='| %s | %s | %s | %s | %s | %s |' % (p, subj, w, c, a, tot),
                  new='| %s | %s | %s | %s | %s; %s | %d |' % (p, subj, w, c, a, a2, counts[p]), chk=None, result='implemented',
                  note='count after the statements added under decision 3'))
        total = sum(counts[k] for k in ('P01', 'P02', 'P03', 'P04', 'P05', 'P06', 'P07'))
        assert total == 963, total
        add(E('decision 6: 1.5 table total', 'exact', old='| Total | | 906 | 64 | 40 | 946 |',
              new='| Total | | 906 | 64 | 40; 17 | %d |' % total, chk=None, result='implemented', note='946 + 17 = 963'))
    add(E('decision 3 and 6: 1.5 sentence on the independent check', 'insert_after',
          old='working notes addressed to the lead or the checker dropped or neutralised, wording only (each evidence file\'s revision history lists them).',
          new=' In the independent check (Claude, 01-Dec-2026) the corrections of the assembly check were applied, and 17 facts that the parts\' checks had noted on confirmed statements, found in no evidence statement, were added in the same way, as new statements numbered after the last, each marked "(added at check)" and naming the statement it adds to (the second figure in the table\'s "Added at check" column: P02-S196, P02-S197; P04-S144 to P04-S147; P05-S096 to P05-S101; P06-S133 to P06-S136; P07-S061); references to the checks\' working notes were rewritten as the statements and lines that hold their content, so that no evidence file depends on a check file, which is not kept (D-17).',
          chk=None, gone=None, result='implemented', note='states the additions and the count change'))
    # 1.8 (doubt 3)
    add(E('4 doubt 3: 1.8 record sentence inserted', 'insert_after',
          old='and `main.py` by one line at L3622 (`evidence=evidence_recorder`) (INV-S10).',
          new=' FACT (record; Source Inventory, row "Changes after the last recorded deployment"): the 33 commits after `686df1c` (32 after `7d4970a`) change 52 files, one of them under `capital/` and two under `orders/`; the approved A04 STUDY names `orders/mis_autosquareoff.py` (commit `1955ae1`, 10-Sep-2026) as changed after `7d4970a`. Which `capital/` file changed (an A09 file or `capital/kill_switch.py`) and which the second `orders/` file is are not named in the records.',
          chk='change 52 files, one of them under `capital/` and two under `orders/`; the approved A04 STUDY names `orders/mis_autosquareoff.py` (commit `1955ae1`, 10-Sep-2026) as changed after `7d4970a`. Which `capital/` file changed (an A09 file or `capital/kill_switch.py`) and which the second `orders/` file is are not named in the records.',
          gone=None, result='implemented',
          note='verbatim except "the 32 commits after `7d4970a`", written as the record words it, "the 33 commits after `686df1c` (32 after `7d4970a`)": the Source Inventory row counts the 52 files over the 33 commits (re-read at `a4a2c12`); the bounds are unchanged'))
    add(E('4 doubt 3: 1.8 UNKNOWN narrowed', 'exact',
          old='UNKNOWN / NOT ESTABLISHED: whether any of the nine A09 files changed after `7d4970a`',
          new='UNKNOWN / NOT ESTABLISHED: whether any of the nine A09 files changed after `7d4970a` (at most one `capital/` file and one `orders/` file besides `orders/mis_autosquareoff.py` can have)'))
    # 1.9 (decision 1)
    add(E('1, STUDY 1.9 (decision 1): intro and table replaced', 'block', start='### 1.9 Where the direction\'s requirements are answered\n\n',
          end='\n\n### 1.10 Security restriction', new='@19', chk='@19', verify='@19',
          gone='was not available to the assembly', note='the checker\'s replacement (its lines 82 to 122), "> " removed'))
    # section 2
    add(E('2-1', 'exact',
          old='FACT: at boot the fund manager is seeded with broker net minus the day\'s realized P&L, replays only the OPEN and PARTIAL trades\' RESERVE and COMMIT rows, adds the positional carry and checks the invariant once; a failure exits with code 3 and leaves a hard kill for the rest of the day (P05-S002 to P05-S004, P05-S034, P05-S047; P05-S095, added at check).',
          new='FACT: at boot the fund manager is seeded with broker net minus the day\'s realized P&L, replays only the OPEN and PARTIAL trades\' RESERVE and COMMIT rows, adds the positional carry, adds the day\'s realized P&L back and checks the invariant once, so that after every live boot the total is broker net plus the positional carry; a failure exits with code 3 and leaves a hard kill for the rest of the day (P05-S002 to P05-S004, P05-S008, corrected at check, P05-S034, P05-S045, P05-S047; P05-S095, added at check).'))
    add(E('2-2 (pointer)', 'exact', old='(P06-S010, P06-S011, P06-S017, P06-S019, P06-S028)',
          new='(P06-S010, P06-S011, P06-S017, P06-S019, P06-S028, P06-S035, P06-S037)'))
    add(E('2-2 (wording)', 'exact', old='so every sizing weight is 1.0', new='so every performance weight passed to the sizer is 1.0'))
    add(E('2-3 (wording)', 'exact', old='the gate path fed by nothing',
          new='the gate path fed only by rows rehydrated from `gate_state` (no route adds a new entry)'))
    add(E('2-3 (pointer)', 'exact', old='P06-S044, P06-S061, P06-S080;', new='P06-S044, P06-S061, P06-S080; P07-S024;'))
    add(E('2-4', 'exact', old='(P03-S033, P03-S068, P03-S086, P03-S093 to P03-S096)',
          new='(P03-S033, P03-S068, P03-S086, P03-S088, corrected at check, P03-S093 to P03-S096, P03-S102)'))
    add(E('2-5', 'exact', old='(sections 13 and 14; P07-S032 to P07-S036; P02-S183, P03-S145)',
          new='(sections 13 and 14; P07-S032 to P07-S036; P06-S125; P02-S183, P03-S145)'))
    # doubt 2 item 1 (7.2 first, then section 2)
    add(E('4 doubt 2, item 1: STUDY 7.2', 'exact',
          old='which returns at once on a holiday or when started at or after 09:15, so the sync runs only after a start before 09:15 (P05-S020)',
          new='which returns at once on a holiday or when the thread itself starts at or after 09:15 (it starts late in the boot), so the sync runs only when the boot reaches that thread before 09:15 (P05-S020; P05-S096, added at check)',
          chk='which returns at once on a holiday or when the thread itself starts at or after 09:15 (it starts late in the boot), so the sync runs only when the boot reaches that thread before 09:15 (P05-S020',
          result='verbatim', note='the checker\'s text; the new P05-S096 cited beside P05-S020 (decision 3)'))
    add(E('4 doubt 2, item 1: STUDY 2', 'exact', old='only after a start before 09:15',
          new='only when the boot reaches the 09:15 thread before 09:15'))
    add(E('4 doubt 2, item 1: STUDY 2 citation', 'exact',
          old='tiers the absolute change against 250, 1,000 and 2,500 rupees (P05-S011, P05-S017, P05-S020, P05-S075).',
          new='tiers the absolute change against 250, 1,000 and 2,500 rupees (P05-S011, P05-S017, P05-S020, P05-S075; P05-S096, added at check).',
          chk=None, result='implemented', note='the new P05-S096 cited for the changed clause (decision 3)'))
    # section 3
    add(E('3-1', 'exact', old='the adapter re-snaps every submitted price with the instrument tick (P01-S006; P01-S120)',
          new='the adapter re-snaps the price of every `place_order` and of every `modify_order` that carries a symbol, with the instrument tick or the 0.05 fallback (P01-S006; P01-S120, corrected at check)'))
    add(E('3-2 (FACT on INTERPRETATION)', 'exact',
          old='FACT: `tier_slippage_tolerance_rs` returns the slippage allowance of the first price tier above the price, or a default; it validates nothing (a NaN price returns the default; a malformed tier raises in the sort key or on unpacking); its one non-test caller is A10\'s `_compute_slippage_tolerance`, which caps the result at `hard_max_slippage_rs` (P01-S015 to P01-S017, corrected at check; P01-S018, corrected at check).',
          new='FACT: `tier_slippage_tolerance_rs` returns the slippage allowance of the first price tier above the price, or a default, and validates nothing; INTERPRETATION: a NaN price returns the default, and a malformed tier raises in the sort key or on unpacking; FACT: its one non-test caller is A10\'s `_compute_slippage_tolerance`, which caps the result at `hard_max_slippage_rs` (P01-S015 to P01-S017, P01-S017 corrected at check; P01-S018, corrected at check).'))
    add(E('4 doubt 2, item 5: STUDY 3.4', 'exact',
          old='FACT: 10 of the 16 committed strategy files have `pullback_wait_enabled: false` (P01-S093).',
          new='FACT: 10 of the 16 committed strategy files have `pullback_wait_enabled: false` (P01-S093); one of the ten, `pb01_breakout_retest`, is disabled, so nine enabled strategies can reach the re-anchor (P07-S019; P07-S061, added at check).',
          chk='; one of the ten, `pb01_breakout_retest`, is disabled, so nine enabled strategies can reach the re-anchor (P07-S019',
          note='the checker\'s text; the new P07-S061 (FACT) cited beside P07-S019, an INTERPRETATION, so the FACT clause rests on a FACT statement'))
    # section 4
    add(E('4 doubt 2, item 17: STUDY 4.2 citation', 'exact',
          old='it is sized exactly as a stop on the right side at the same distance (P02-S036, P02-S037).',
          new='it is sized exactly as a stop on the right side at the same distance (P02-S036, P02-S037; P02-S196, added at check).',
          chk=None, result='implemented', note='the checker names STUDY 4.2 for item 17; citation only (decision 3)'))
    add(E('4 doubt 2, item 18: STUDY 4.5 citation', 'exact', old='the tier comes from the screener (P02-S139; A07 QS-01, QS-05).',
          new='the tier comes from the screener (P02-S139; P02-S197, added at check; A07 QS-01, QS-05).',
          chk=None, result='implemented', note='the checker names STUDY 4.5 for item 18; citation only'))
    # section 6
    add(E('4 doubt 2, item 15: STUDY 6.1 citation', 'exact', old='so `main.py` passes 0.70 and 0.30 (P04-S007, P04-S009)',
          new='so `main.py` passes 0.70 and 0.30 (P04-S007, P04-S009; P04-S146, added at check)', chk=None, result='implemented',
          note='the checker names 12.3, which holds no sentence on this comment; cited beside P04-S009, the statement it adds to'))
    add(E('6-1', 'exact', old='10 shares at 2,500 INTRADAY reserve 5,250.00, the same as DELIVERY 26,250.00',
          new='10 shares at 2,500 INTRADAY reserve 5,250.00, and the same order as DELIVERY reserves 26,250.00'))
    # section 7
    add(E('7-1', 'exact', old='the boot fails unless that P&L is zero or split about 70/30 between the buckets (P05-S006, corrected at check)',
          new='the boot fails unless that P&L is zero or split about 70/30 between the buckets and no intraday trade is open (P05-S006, corrected at check)'))
    add(E('4 doubt 2, item 2: STUDY 7.4', 'exact', old='if it does not, the boot passes (P05-S044).',
          new='if it does not, the boot passes (the exact threshold is UNKNOWN / NOT ESTABLISHED: the broker\'s margin is per instrument and marked to market) (P05-S044; P05-S097, added at check).',
          chk='(the exact threshold is UNKNOWN / NOT ESTABLISHED: the broker\'s margin is per instrument and marked to market)',
          note='the checker\'s insertion; the new P05-S097 cited beside P05-S044'))
    add(E('4 doubt 2, item 11: STUDY 7.4 citation', 'exact',
          old='FACT: exceptions other than the invariant\'s take A01\'s generic boot route (P05-S049).',
          new='FACT: exceptions other than the invariant\'s take A01\'s generic boot route (P05-S049; P05-S101, added at check).',
          chk=None, result='implemented', note='the checker names STUDY 7.4 for item 11; citation only'))
    # section 8
    add(E('4 doubt 2, item 3: STUDY 8.1', 'exact', old='a malformed cutoff silently becomes 12:00 (P06-S007, P06-S008; A02 K-72)',
          new='a malformed cutoff string silently becomes 12:00, while an unquoted time fails the load (P06-S007, P06-S008; P06-S133, added at check, an INTERPRETATION of library behaviour; A02 K-72)',
          chk='a malformed cutoff string silently becomes 12:00, while an unquoted time fails the load',
          note='the checker\'s text; the new P06-S133 cited with its label, so the added clause is not read as FACT (the check labels the library behaviour INTERPRETATION)'))
    add(E('8-1 (FACT on INTERPRETATION)', 'exact',
          old='a read failure returns no weights, logged as "no_sufficient_history" (P06-S059); its docstrings',
          new='a read failure returns no weights (P06-S057); INTERPRETATION: the INFO line then gives the reason "no_sufficient_history" for what was a read failure (P06-S059); FACT: its docstrings',
          chk='a read failure returns no weights (P06-S057); INTERPRETATION: the INFO line then gives the reason "no_sufficient_history" for what was a read failure (P06-S059); FACT:',
          gone='logged as "no_sufficient_history"', note='the "; " that followed the Old text dropped, so the sentence continues "its docstrings ..." as the checker says'))
    add(E('5.5: H-49 wording, STUDY 8.4', 'exact', old='OPEN QUESTION (A03 H-49, unchanged; for Rama, not decided here):',
          new='OPEN QUESTION (the ownership point of A03 H-49, which stays an ISSUE with the Owner field "A09 or A18 (index question)", unchanged; for Rama, not decided here):'))
    add(E('4 doubt 2, item 6: STUDY 8.4 citation', 'exact',
          old='unchanged; for Rama, not decided here): whether the shadow engine and `shadow_trades` are recorded under A09 or A18 (P06-S083, P06-S125; section 16).',
          new='unchanged; for Rama, not decided here): whether the shadow engine and `shadow_trades` are recorded under A09 or A18 (P06-S083, P06-S125; P06-S135, added at check; section 16).',
          chk=None, result='implemented', note='the new P06-S135 (H-49\'s classification ISSUE, OPEN QUESTION as the label of the open point) cited'))
    add(E('4 doubt 2, item 12: STUDY 8.5 citation', 'exact', old='the allocator and the script read `net_pnl` (P06-S088)',
          new='the allocator and the script read `net_pnl` (P06-S088; P06-S136, added at check)', chk=None, result='implemented',
          note='the checker names 8.5 (gross against net) for item 12; citation only'))
    add(E('8-2', 'insert_after', old='(P06-S094); when each runs is recorded at P06-S095.',
          new=' FACT: no file under `capital/` refers to `strategy_metrics`, and nothing passes from the metrics script to the governor or to any `capital/` module; the governor\'s inputs are the `trades` rows of its two queries and its configuration (P06-S094, P06-S112). No reading of the index sentence on the script\'s "capital and governor handoff" is adopted; A07-33 stays A07\'s OPEN records question and A07 SL-09 is unchanged (P06-S112, P06-S114).',
          gone=None))
    add(E('4 doubt 2, item 4: STUDY 8.6', 'exact',
          old='and a paused strategy\'s signals are rejected by it for the rest of the global window (P06-S101)',
          new='and a paused strategy\'s signals are rejected by it for the rest of the global window, or until its own window closes first (11:00 in `pb01_breakout_retest`) (P06-S101; P01-S166; P06-S134, added at check)',
          chk='and a paused strategy\'s signals are rejected by it for the rest of the global window, or until its own window closes first (11:00 in `pb01_breakout_retest`) (P06-S101; P01-S166',
          note='the checker\'s text; the new P06-S134 cited'))
    # section 10
    add(E('10-1', 'exact', old='and passes no `perf_weights` and no broker adapter to the sizer',
          new='and passes no `perf_weights` to the processor and no broker adapter to the sizer'))
    add(E('10-2 (FACT on INTERPRETATION)', 'exact',
          old='the signal\'s age enters no A09 decision, and on the resume paths no age test precedes the A09 steps (P07-S018, P07-S019).',
          new='INTERPRETATION: the signal\'s age enters no A09 decision (P07-S019); FACT: on the resume paths no age test precedes the A09 steps (P07-S018).'))
    add(E('10-3 (FACT on INTERPRETATION)', 'exact',
          old='FACT: a zero or absent broker funds value is not told apart from a valid zero, and a malformed one raises (P05-S006, corrected at check; P05-S093, added at check); a cache miss keeps lot size 1 silently (P02-S030);',
          new='INTERPRETATION: a zero or absent broker funds value cannot be told apart from a valid zero (P05-S006, corrected at check; P05-S093, added at check). FACT: a present but malformed funds value raises (P05-S093, added at check); a cache miss keeps lot size 1 silently (P02-S030);'))
    # section 11
    add(E('11-1', 'exact', old='P01-S103, P01-S119, P01-S122, P01-S124, P01-S051, P01-S052; P02-S144',
          new='P01-S103, P01-S119, P01-S122, P01-S124, P01-S051, P01-S052, P01-S018, P01-S027, P01-S033; P02-S144'))
    add(E('11-2', 'exact', old='P01-S033, P01-S035, P01-S052, P01-S053; P04-S112',
          new='P01-S014, P01-S021, P01-S023, P01-S027, P01-S033, P01-S035, P01-S052, P01-S053; P04-S112'))
    add(E('11-3', 'exact', old='P01-S006, P01-S027; P04-S030', new='P01-S006, P01-S027, P01-S033; P04-S030'))
    # section 13
    S.extend(rows3('STUDY'))
    add(E('13-2', 'exact',
          old='P01-S110\'s wording ("agrees with A02 T-07\'s own INTERPRETATION") was flagged at the P01 check as readable as a confirmation, and this STUDY states the point neutrally (section 3.7).',
          new='the A09-side reading of T-07 is set beside A02 T-07\'s own INTERPRETATION, unchanged, without confirming it (section 3.7; P01-S110).'))
    add(E('13-3', 'exact', old='A07 IC-011 is not closed by D-44 (D-44; P06-S115).',
          new='A07 IC-011 is not closed by D-44, and A07 XS-17, the records observation on the same owner cells, is unchanged (D-44; P06-S115; P07 Table 3.3).'))
    add(E('5.5: H-49 wording, STUDY 13.5', 'exact', old='OPEN QUESTION (A03 H-49, unchanged):',
          new='OPEN QUESTION (the ownership point of A03 H-49, whose ISSUE classification and Owner field are unchanged):'))
    add(E('4 doubt 2, item 6: STUDY 13.5 citation', 'exact',
          old='whose ISSUE classification and Owner field are unchanged): whether the shadow engine and `shadow_trades` are recorded under A09 or A18 (P06-S083, P06-S125; section 16).',
          new='whose ISSUE classification and Owner field are unchanged): whether the shadow engine and `shadow_trades` are recorded under A09 or A18 (P06-S083, P06-S125; P06-S135, added at check; section 16).',
          chk=None, result='implemented', note='the new P06-S135 cited'))
    # section 14
    add(E('14-1', 'exact',
          old='FACT: a `ValueError` raised by the sizer (for example for an empty retest tier) and any exception raised inside the risk engine or the processor\'s two A09 rules leave the call sites\' `try`, which catches only `BrokerError`, and each path\'s outer handler records the signal `PLACEMENT_FAILED`, not as a rejection',
          new='FACT: a `ValueError` raised by the sizer (for example for an empty retest tier) and any exception raised inside the risk engine pass through the call sites\' `try`, which catches only `BrokerError`; the processor\'s two A09 rules are called outside that `try` and catch nothing, so their exceptions propagate too; each path\'s outer handler records the signal `PLACEMENT_FAILED`, not as a rejection'))
    add(E('4 doubt 2, item 6: STUDY 14 citation', 'exact', old='stays an OPEN QUESTION (A03 H-49; P06-S083, P06-S125)',
          new='stays an OPEN QUESTION (A03 H-49; P06-S083, P06-S125; P06-S135, added at check)', chk=None, result='implemented',
          note='the checker names STUDY 14 for item 6 ("8.4, 13.5 and 14"); citation only, so H-49 is not read as an OPEN QUESTION classification'))
    # section 15
    add(E('15-1', 'exact', old='Facts added at the parts\' checks that bear on these points (the P01 and P05 additions are already named in their rows):',
          new='Facts added at the parts\' checks that bear on these points (the P01 additions P01-S158 to P01-S163 and the P05 additions are already named in their rows; P01-S164 to P01-S166, P03-S151 and P07-S058 are context or records only and bear on no point):'))
    add(E('4 doubt 2 (decision 3): 15.1 list of the facts added in the independent check', 'insert_after',
          old='- P07-S060: A09-AP-11, A09-AP-12.',
          new='\n\nFacts added in the independent check (from notes of the parts\' checks on confirmed statements) that bear on these points:\n\n- P04-S144: A09-AP-52.\n- P04-S145: A09-AP-61.\n- P04-S147: A09-AP-48.\n- P05-S098: A09-AP-67.\n- P05-S099: A09-AP-77.\n- P05-S100: A09-AP-64, A09-AP-76.\n- P05-S101: A09-AP-78.\n- P06-S133: A09-AP-86.\n- P06-S136: A09-AP-85, A09-AP-90.',
          chk=None, gone=None, result='implemented',
          note='the points the checker\'s "Bears on" column names (items 3, 8 to 14, 16); the point tables, copied from the parts, are not changed'))
    for uid, o, n in [('04', '| P01-S153; P02-S175 |', '| P01-S153, P01-S104; P02-S175 |'),
                      ('15', '| P04-S130; P05-S091 |', '| P04-S130; P05-S091, P05-S036, P05-S041 |'),
                      ('19', '| P04-S134 |', '| P04-S134; P05-S084 |'),
                      ('22', '| P05-S088; P05-S009 |', '| P05-S088; P05-S009, P05-S044 |'),
                      ('23', '| P05-S089 |', '| P05-S089, P05-S019 |')]:
        add(E('15-2 (section 3.4): U-%s pointer' % uid, 'line_cell', prefix='| A09-U-%s |' % uid, old=o, new=n,
              chk=n.strip(' |')))
    add(E('4 doubt 2, item 2 (decision 3): U-22 pointer to P05-S097', 'line_cell', prefix='| A09-U-22 |',
          old='| P05-S088; P05-S009, P05-S044 |', new='| P05-S088; P05-S009, P05-S044, P05-S097 |', chk=None, result='implemented',
          note='as correction 15-2 does for the other statements with an UNKNOWN clause'))
    add(E('4 doubt 3: U-34 statements cell', 'line_cell', prefix='| A09-U-34 |', old='| INV-S10; section 1.8 |',
          new='| INV-S10; section 1.8; Source Inventory (changes after the last recorded deployment); A04 STUDY L56 |',
          chk='Source Inventory (changes after the last recorded deployment); A04 STUDY L56'))
    # section 16
    add(E('16-1 (pointer)', 'exact', old='(assembly brief; P05-S083; P01-S149)',
          new='(the direction\'s section 6, points 5 and 6; P05-S083; P01-S149)'))
    add(E('16-1 (sentence)', 'insert_after', old='RP-09 is settled by D-44 P4 and is not asked (section 13.5).',
          new=' The direction\'s focused questions 8 and 9 were decided at the first checkpoint (D-44 P1 and P3; A07 IC-011 is not closed), and its question 10, A07-33, is A07\'s records question, cited only (section 13.3).',
          gone=None))
    add(E('16-2', 'exact', old='Which capital metric did the note have in mind, and which measure of a strategy\'s daily result was the governor meant to use?',
          new='If you remember, which capital metric, behaviour or incident did the note have in mind (if not, the history stays OPEN)? Separately: which measure of a strategy\'s daily result was the governor meant to use?'))
    add(E('16-3 (question)', 'exact',
          old='Active reservations (focused question; A03 P-28): the ledger lookup by signal returns the latest RESERVE row\'s ID whether or not a RELEASE or COMMIT row followed it, and the live-reservation counts include every record held in memory, among them records that no caller can release. What was an "active" reservation meant to include?',
          new='Active reservations (focused question; A03 P-28): the ledger lookup by signal returns the latest RESERVE row\'s ID whether or not a RELEASE or COMMIT row followed it, which A03 P-28 records as matching the EOD11 intent source ("the most recent RESERVE row with matching signal_id"), while the store docstring\'s word "active" is not a release check; the live-reservation counts include every record held in memory, among them records that no caller can release. If the AUDIT finds the intended meaning still material and not settled by these sources: what was an "active" reservation meant to include?'))
    add(E('16-3 (facts)', 'exact', old='| P04-S100 to P04-S104 (P04-S104 corrected at check), P04-S125; P05-S037, P05-S050 |',
          new='| P04-S100 to P04-S104 (P04-S104 corrected at check), P04-S125; P05-S037, P05-S050; P07-S041 (EOD11); A03 P-28 |',
          chk='; P07-S041 (EOD11); A03 P-28'))
    add(E('16-4', 'exact', old='(A02 K-09\'s record should be checked first, so that the question is not put twice.)',
          new='(A02 K-09 records the unwired keys as an ISSUE without a question to Rama ("Rama: not needed"), and its treatment is A02\'s batch T5, group G1; this question is about intent and changes nothing in K-09.)'))
    # section 17
    add(E('decision 6: 17.2 preface', 'exact',
          old='and the check\'s omissions added after the last statement, marked "(added at check)" (section 1.5).',
          new='and the check\'s omissions added after the last statement, marked "(added at check)", followed by the facts added in the independent check, also marked "(added at check)" (section 1.5).',
          chk=None, result='implemented'))
    if lines:
        spec = [('INV', '| INV-S01 to INV-S13 | 89 |', '| INV-S01 to INV-S13 | %d |'),
                ('P01', '| P01-S001 to P01-S166 (157 written; 11 corrected; 9 added) | 1147 |', '| P01-S001 to P01-S166 (157 written; 11 corrected; 9 added) | %d |'),
                ('P02', '| P02-S001 to P02-S195 (188 written; 10 corrected; 7 added) | 1421 |', '| P02-S001 to P02-S197 (188 written; 10 corrected; 7 + 2 added) | %d |'),
                ('P03', '| P03-S001 to P03-S155 (148 written; 13 corrected; 7 added) | 1523 |', '| P03-S001 to P03-S155 (148 written; 13 corrected; 7 added) | %d |'),
                ('P04', '| P04-S001 to P04-S143 (136 written; 12 corrected; 7 added) | 1224 |', '| P04-S001 to P04-S147 (136 written; 12 corrected; 7 + 4 added) | %d |'),
                ('P05', '| P05-S001 to P05-S095 (92 written; 6 corrected; 3 added) | 990 |', '| P05-S001 to P05-S101 (92 written; 6 corrected; 3 + 6 added) | %d |'),
                ('P06', '| P06-S001 to P06-S132 (128 written; 2 corrected; 4 added) | 1144 |', '| P06-S001 to P06-S136 (128 written; 2 corrected; 4 + 4 added) | %d |'),
                ('P07', '| P07-S001 to P07-S060 (57 written; 10 corrected; 3 added) | 1345 |', '| P07-S001 to P07-S061 (57 written; 10 corrected; 3 + 1 added) | %d |'),
                ('H', 'the rows of P07\'s Tables 3.1 to 3.3 and of P07-S058 | 267 |', 'the rows of P07\'s Tables 3.1 to 3.3 and of P07-S058 | %d |')]
        for k, o, n in spec:
            add(E(('17-1: 17.2 Lines, P05 (990 -> final wc -l)' if k == 'P05' else 'decision 6: 17.2 row ' + k), 'exact',
                  old=o, new=n % lines[k], chk=None, result='implemented',
                  note=('the checker\'s 991 was the count before the corrections; now the final `wc -l`' if k == 'P05' else 'range, counts and `wc -l` after the corrections')))
    return S

def checker_19_block():
    L = open(CHECKFILE, encoding='utf-8').read().split('\n')
    i = next(n for n, l in enumerate(L) if l.startswith('> The table maps each requirement'))
    j = i
    while j < len(L) and L[j].startswith('>'):
        j += 1
    out = []
    for l in L[i:j]:
        out.append(l[2:] if l.startswith('> ') else l[1:])
    assert out[-1].startswith('| The checks the AUDIT is to make |'), out[-1]
    return '\n'.join(out)

# ---------------------------------------------------------------- engine
def ws_pattern(s):
    return r'\s+'.join(re.escape(t) for t in s.split())

def apply_one(text, e):
    m = e['mode']
    if m == 'none':
        return text
    if m == 'exact':
        c = text.count(e['old']); assert c == 1, ('exact count %d' % c, e['item'], e['old'][:80])
        return text.replace(e['old'], e['new'], 1)
    if m == 'ws':
        ms = list(re.finditer(ws_pattern(e['old']), text)); assert len(ms) == 1, ('ws count %d' % len(ms), e['item'], e['old'][:80])
        return text[:ms[0].start()] + e['new'] + text[ms[0].end():]
    if m == 'insert_after':
        ms = list(re.finditer(ws_pattern(e['old']), text)); assert len(ms) == 1, ('anchor count %d' % len(ms), e['item'])
        return text[:ms[0].end()] + e['new'] + text[ms[0].end():]
    if m == 'span':
        pat = ws_pattern(e['start']) + r'.*?' + ws_pattern(e['end'])
        ms = list(re.finditer(pat, text, re.S)); assert len(ms) == 1, ('span count %d' % len(ms), e['item'])
        return text[:ms[0].start()] + e['new'] + text[ms[0].end():]
    if m in ('line_cell', 'line_append'):
        L = text.split('\n'); idx = [n for n, l in enumerate(L) if l.startswith(e['prefix'])]
        assert len(idx) == 1, ('prefix count %d' % len(idx), e['item'])
        n = idx[0]
        if m == 'line_append':
            L[n] = L[n].rstrip() + e['new']
        else:
            assert L[n].count(e['old']) == 1, ('cell count', e['item']); L[n] = L[n].replace(e['old'], e['new'], 1)
        return '\n'.join(L)
    if m == 'block':
        a = text.index(e['start']) + len(e['start']); b = text.index(e['end'])
        assert text.count(e['start']) == 1 and text.count(e['end']) == 1 and a < b
        assert text[a:b].startswith('ChatGPT\'s A09 investigation direction (Revision 3, 01-Dec-2026) is not kept as a file')
        return text[:a] + e['new'] + text[b:]
    raise ValueError(m)

def statement_ids(text):
    ids = re.findall(r'^(?:- )?\*\*((?:P0\d-S\d{3})|(?:INV-S\d\d))\*\*', text, re.M)
    return ids

def counts_and_lines():
    c, ln = {}, {}
    for k, f in FILES.items():
        t = open(os.path.join(A, f), encoding='utf-8').read()
        ln[k] = t.count('\n')
        if k.startswith('P0'):
            ids = statement_ids(t); c[k] = len(set(ids))
    return c, ln

def edits_for(key):
    if key == 'STUDY':
        c, ln = counts_and_lines()
        return study_edits(c, ln)
    return EDITS[key]

def build(key):
    src = open(os.path.join(PRE, FILES[key]), encoding='utf-8').read()
    t = src
    for e in edits_for(key):
        if e['new'] == '@19':
            e = dict(e, new=checker_19_block())
        t = apply_one(t, e)
    if key in NEW_STATEMENTS:
        t = t.rstrip('\n') + '\n' + new_block(key)
    open(os.path.join(A, FILES[key]), 'w', encoding='utf-8').write(t)
    print('BUILT %s: %d -> %d lines; %d edits' % (key, src.count('\n'), t.count('\n'), len(edits_for(key))))

# ---------------------------------------------------------------- verification and log
def line_of(text, needle, ci=False):
    """1-based line of the first occurrence of needle (whitespace-normalised)."""
    T = text.lower() if ci else text
    nd = needle.lower() if ci else needle
    ms = re.search(ws_pattern(nd), T)
    return None if not ms else T.count('\n', 0, ms.start()) + 1

def verify():
    check = open(CHECKFILE, encoding='utf-8').read()
    check = re.sub(r'(?m)^> ?', '', check)
    ncheck = norm(check).lower()
    rows, fails = [], []
    n = 0
    for key in ['STUDY', 'P01', 'P02', 'P03', 'P04', 'P05', 'P06', 'P07', 'H', 'INV']:
        text = open(os.path.join(A, FILES[key]), encoding='utf-8').read()
        ntext = norm(text)
        for e in edits_for(key):
            n += 1
            new = checker_19_block() if e['new'] == '@19' else e['new']
            ver = new if e['verify'] in ('new', '@19') else e['verify']
            chk = (new if e['chk'] == 'new' else (checker_19_block() if e['chk'] == '@19' else e['chk']))
            gone = e['old'] if e['gone'] == 'old' else e['gone']
            if gone and e['old'] and gone == e['old'] and norm(e['old']) in norm(new or ''):
                gone = None
            line = '—'
            if e['result'] != 'not applied':
                if e['mode'] == 'line_cell':
                    L = text.split('\n'); idx = [i for i, l in enumerate(L) if l.startswith(e['prefix'])]
                    ok = len(idx) == 1 and new.strip(' |') in L[idx[0]] and (e['old'] in new or e['old'] not in L[idx[0]])
                    if not ok: fails.append(('cell', key, e['item']))
                    line = idx[0] + 1 if idx else '?'
                elif e['mode'] == 'line_append':
                    L = text.split('\n'); idx = [i for i, l in enumerate(L) if l.startswith(e['prefix'])]
                    rx = re.escape(new).replace(re.escape(TIME), r'\d{2}:\d{2}') + r'$'
                    if not (len(idx) == 1 and re.search(rx, L[idx[0]])): fails.append(('append', key, e['item']))
                    line = idx[0] + 1 if idx else '?'
                else:
                    if new is not None and new != '':
                        nn = norm(new)
                        if (nn.lower() not in ntext.lower()) if e['ci'] else (nn not in ntext):
                            fails.append(('new-not-present', key, e['item']))
                    if ver:
                        lv = line_of(text, ver, e['ci'])
                        if lv is None: fails.append(('verify', key, e['item']))
                        line = lv if lv else '?'
                if gone and norm(gone) in ntext:
                    fails.append(('gone', key, e['item']))
                if chk and norm(chk).lower() not in ncheck:
                    fails.append(('chk-not-in-checker', key, e['item']))
            fshort = 'STUDY' if key == 'STUDY' else os.path.basename(FILES[key]).replace('_2026-12-01.md', '')
            rows.append((n, e['item'], fshort, line, e['result'], e['note']))
    return rows, fails

def write_log(rows):
    old = open(LOGFILE, encoding='utf-8').read()
    head = old.split('| # | Checker item |')[0]
    marker = '\n## Results of the verification scripts'
    foot = old[old.index(marker):] if marker in old else ''
    out = [head.rstrip('\n'), '', '| # | Checker item | File | Line after edit | Result | Note |', '|---|---|---|---|---|---|']
    for n, item, f, line, res, note in rows:
        out.append('| %d | %s | %s | %s | %s | %s |' % (n, item.replace('|', '/'), f, line, res, note.replace('|', '/')))
    open(LOGFILE, 'w', encoding='utf-8').write('\n'.join(out) + '\n' + foot)

if __name__ == '__main__':
    args = sys.argv[1:]
    if args == ['--verify']:
        rows, fails = verify()
        write_log(rows)
        from collections import Counter
        print('EDITS', len(rows), dict(Counter(r[4] for r in rows)))
        print('FAILS', len(fails))
        for f in fails: print('  FAIL', f)
        sys.exit(1 if fails else 0)
    for k in args:
        build(k)
