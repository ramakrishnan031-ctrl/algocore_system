"""Batch 2 (part PD) register update for A09 step 8. Working file; never committed (D-17).
Usage: python3 -I build_batch2_registers.py <algocore_repo_root> <chatgpt_guide_txt>
Writes the three registers in place; reads nothing from the legacy clone."""
import re
import sys

ROOT, GUIDE = sys.argv[1], sys.argv[2]
R = ROOT + '/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
AFR = R + 'AUDIT_FINDINGS_REGISTER_2026-11-06.md'
OIR = R + 'OPEN_ISSUES_REGISTER_2026-11-05.md'
TCR = R + 'TOPIC_COMPLETION_REGISTER_2026-11-04.md'

# ChatGPT's five considerations, taken verbatim from its guide (whitespace normalised).
g = re.sub(r'\s+', ' ', open(GUIDE, encoding='utf-8').read())
cons = re.findall(r'Possible Phase 2 consideration \(not a requirement\): (.*?)(?= Q\d — | IMPORTANT BOUNDARIES)', g)
assert len(cons) == 5, len(cons)
cons = [c.strip() for c in cons]

LIMITS = ('as Rama stated, it does not resolve or close any legacy finding or treatment; does not change any classification, '
          'severity, latent label or count; does not establish legacy intent or give any KNOWN DEFECT classification; is not a V2 '
          'design decision, requirement or implementation instruction; and does not authorise legacy-system changes or development')
RAISED = ('07-Dec-2026 (A09 batch 2), after ChatGPT\'s reviews of the batch draft (first version, PASS with required clarifications; '
          'Revision 1 and the answer sheet, PASS, 07-Dec-2026); Claude\'s neutral answer sheet and ChatGPT\'s plain-English guide with its '
          'future-system considerations (separate, no answer preselected), 07-Dec-2026; Rama answered in the ChatGPT chat on 07-Dec-2026 '
          '(T3 for every group and for both of PD-11\'s issue parts; ChatGPT\'s future-system considerations accepted as Phase 2 inputs), '
          'and ChatGPT relayed his reply to Claude the same day; Claude\'s read-back was confirmed by Rama in the Claude chat on '
          '07-Dec-2026 ("Confirmed as written"); none of these files kept, D-17.')

GROUPS = [
    dict(key='PD-A', oi='A09-37', q='Q1', ids=['PD-03', 'PD-04', 'PD-05', 'PD-06', 'PD-07'],
         title='The price helpers\' contracts at edge values',
         ev=('`round_to_tick` compares the rounding-mode text exactly and does not check it, so any other text silently rounds to the '
             'nearest tick (PD-03, minor, latent); `calc_sl_limit_price` returns 0.0 without an error for a SELL trigger below about '
             '0.0503 at the default offset and tick, against "Always > 0 for a positive trigger", and its "Raises" omits the '
             'negative-offset error (PD-04, minor, latent); `marketable_limit_price` returns 0.0 without an error for a SELL at a last '
             'price of about one tick, and its "Raises" omits the negative-buffer error (PD-05, minor, latent); `clamp_exit_into_band` '
             'returns a price outside its stated safe band when the band\'s ratio is at most 1.0408 (above about 1.02 still inside the '
             'exchange band), returns an unclamped price unsnapped, ignores moves of half a tick or less in `was_clamped`, and checks '
             'neither margin nor tick (PD-06, minor; parts (iv) and (v) latent); `ClampResult`\'s "Frozen on purpose: placeable cannot '
             'be silently ignored" claims more than freezing gives, while every caller reads `placeable` (PD-07, minor, wording).'),
         earlier=('PD-06\'s KNOWN DEFECT reading, A09-01, stays OPEN and is not decided by this treatment. PD-06 is A09\'s side of A07 '
                  'HG-28; A07 HG-22 stays UNKNOWN / NOT ESTABLISHED (no treatment); PD-04 cites A04 OA-11 (A04 treatment group TG13) '
                  'as context; these records stay unchanged and are not reopened.')),
    dict(key='PD-B', oi='A09-38', q='Q2', ids=['PD-01', 'PD-02'],
         title='"Single source of truth" and the tick default',
         ev=('the price-math module calls itself the "Single source of truth for SL and target price calculations", while the prices '
             'that size, reserve and place every trade come from the processor\'s own inline copies, the shadow tracker holds a third '
             'derivation (not reached in the committed wiring) that differs from the one its docstring says it mirrors, and the kill '
             'switch has its own exit-price formula; at the baseline the copies give the same values (PD-01, minor); `DEFAULT_TICK`\'s '
             'comment confines the constant to callers with no instrument cache ("recovery paths, tests"), while live exit paths whose '
             'caller holds an adapter with a cache use it; the adapter re-snaps every submitted price with the instrument tick (PD-02, '
             'minor).'),
         earlier=('PD-01 bears on A04 CS-10 (A04 treatment group TG18), A02 K-07 (two parts: the SL offset with A02-11; the emergency '
                  'exit buffer, A02 batch T5, group G2), A02 T-14 (A02 batch T3, group G3) and A04 CG-12 (A04 treatment group TG27); '
                  'PD-02 is A09\'s side of A05 XC-04 (A05 treatment group TG17) and of A04 OA-36; these records stay unchanged and are '
                  'not reopened.')),
    dict(key='PD-C', oi='A09-39', q='Q3', ids=['PD-08', 'PD-09', 'PD-10', 'PD-12'],
         title='The signal-time stop and target, and retest pricing',
         ev=('`_derive_prices`\'s docstring names none of its four rejects, a stop the file puts exactly at a bound can take the adjust '
             'branch through float rounding, and the gap buffer\'s percent unit follows its field comment against LOCKED S4 (PD-08, '
             'minor; part (ii) and the unit slip of part (iii) latent); `_derive_target`\'s minimum-distance guard tests the target\'s '
             'distance, not its side, and `tgt_pct` has no upper bound, so a loss-side or non-positive target can pass (PD-09, minor; '
             'the side, sign and bound cases latent); the target derived at signal time is replaced at the fill by A10\'s recomputed '
             'target, the legacy sources conflict on which governs (IC-507), and the fill-time formula uses `tgt_risk_reward` even for '
             'a FIXED_PCT or ATR target method (PD-10, minor; part (ii) latent); on the dormant retest path the buffer is not checked, '
             'the band-edge fallback is silent, the "R:R-preserving" target holds for RISK_REWARD only and `float(fallback)` lies '
             'outside the `try` (PD-12, minor, latent).'),
         earlier=('PD-10\'s intent question, A09-23 (A09-Q-10), stays OPEN and is not re-asked. PD-08 bears on A02 T-07 (A02 batch T3, '
                  'group G2) and A02 T-11 (decided with A02-05); A06-09 stays OPEN and is not re-asked. PD-12 bears on A02 K-22 '
                  '(A02 batch T5, group G3) and uses A08\'s values as A08 RT-32 records them; A08-29 is not reopened. These records '
                  'stay unchanged.')),
    dict(key='PD-D', oi='A09-40', q='Q4', ids=['PD-11'],
         title='The live-quote re-anchor, its issue parts only',
         ev=('part (i): the pullback strategies skip the re-anchor on the premise that the entry gate waits for the current price, which '
             'the code does not do, so the six enabled pullback strategies are sized and reserved on the trigger price (no severity '
             'word, Revision 1); part (ii): the re-anchor repeats no circuit-proximity check on the fresh price, which Rama\'s recorded '
             'answer says was meant (RS-09; severity not established). Not treated here: PD-11\'s MATCH parts and its UNKNOWN part (no '
             'deviation bound or quote-age test, whose intent is not established).'),
         earlier=('A09-02 (part (i)\'s KNOWN DEFECT reading), A09-24 (A09-Q-11) and A09-36 (the option letter of RS-09) stay OPEN and are '
                  'not decided by this treatment. PD-11 bears on A07 EG-01 (A07 batch 5, T1), A07 RP-09 (A07 batch 6, T1; where the '
                  'circuit rule tests is A07\'s, D-44 P4) and A06 WA-06 (A06 treatment group TG1); A06 EV-22 and A07 RP-21 stay as '
                  'recorded. These records stay unchanged and are not reopened.')),
    dict(key='PD-E', oi='A09-41', q='Q5', ids=['PD-14', 'PD-15', 'PD-30'],
         title='Bad values: non-finite prices, side text and the stored reject name',
         ev=('no A09-side function refuses a NaN or infinite price: `_derive_prices` passes one past its "<= 0" reject, against the M-4 '
             'comment ("invalid derived input is a rejection"), and the signal ends `PLACEMENT_FAILED` at the sizer; `_derive_target` '
             'returns NaN past its guard; the clamp returns a NaN price as placeable (PD-14, latent); the ATR HALT reject\'s check name '
             'already carries the "REJECTED_" prefix that A06\'s handlers add, so the stored status would be '
             '`REJECTED_REJECTED_NO_ATR_DATA`, not the `REJECTED_NO_ATR_DATA` that other texts name (PD-15, minor, latent); `_is_long` '
             'and its users send any side text other than LONG or BUY down the short path without checking it (PD-30, minor, latent).'),
         earlier=('PD-14 part (iii)\'s KNOWN DEFECT reading, A09-03, stays OPEN and is not decided by this treatment; A09-17 (A09-Q-05, '
                  'part PS\'s) stays as recorded. PD-14 is A09\'s side of A06 WA-07 (A06 treatment group TG1) and bears on A02 L-11 '
                  '(A02 batch T1, group G3); PD-15 is A09\'s side of A06 EV-07\'s double prefix (A06 treatment group TG9); PD-30 is '
                  'A09\'s side of A07 HG-06 (A07 batch 4, T1). These records stay unchanged and are not reopened.')),
]
for gr, c in zip(GROUPS, cons):
    gr['cons'] = c
PD_GROUP = {i: gr for gr in GROUPS for i in gr['ids']}
assert len(PD_GROUP) == 15


def once(t, old, new):
    assert t.count(old) == 1, (old[:80], t.count(old))
    return t.replace(old, new)


# ---------------------------------------------------------------- Audit Findings Register
t = open(AFR, encoding='utf-8').read()
t = once(t, 'Forty-ninth version, 2026-12-07: A09 section added at A09\'s issue discussion, batch 1 (Rama\'s answers of 07-Dec-2026): 99 '
            'entries (80 ISSUE, 19 UNKNOWN / NOT ESTABLISHED; no KNOWN DEFECT given), built by program from the AUDIT committed at '
            '`1d6e62a`; treatments not yet raised (batches 2 to 8); for ChatGPT\'s review; no entry of A01 to A08 changed.',
         'Forty-ninth version, 2026-12-07: A09 section added at A09\'s issue discussion, batch 1 (Rama\'s answers of 07-Dec-2026): 99 '
         'entries (80 ISSUE, 19 UNKNOWN / NOT ESTABLISHED; no KNOWN DEFECT given), built by program from the AUDIT committed at '
         '`1d6e62a`; treatments not yet raised (batches 2 to 8); for ChatGPT\'s review; no entry of A01 to A08 changed. Fiftieth '
         'version, 2026-12-07: A09\'s issue discussion, batch 2 (part PD) recorded under "A09 treatment decisions": Rama chose T3 for the '
         'five groups PD-A to PD-E and for both of PD-11\'s issue parts, so the 15 part PD treatments stay OPEN (Open Issues Register '
         'A09-37 to A09-41), with ChatGPT\'s future-system consideration for each group accepted as a Phase 2 input, after the read-back '
         'Rama confirmed the same day; the 15 PD rows\' "Raised with Rama" and treatment cells updated (status OPEN QUESTION); the other '
         '65 ISSUE rows\' treatment cells read "pending (step 8, batches 3 to 8)"; no result, classification, severity, latent label, '
         'count or UNKNOWN / NOT ESTABLISHED row changed; no entry of A01 to A08 changed.')
t = once(t, 'every other entry is not yet raised; UNKNOWN / NOT ESTABLISHED items receive no treatment.',
         'batch 2 (07-Dec-2026) raised the treatments of the 15 part PD ISSUE findings, all left OPEN (T3: "A09 treatment decisions", '
         'below); every other entry is not yet raised; UNKNOWN / NOT ESTABLISHED items receive no treatment.')

old_td = re.search(r'### A09 treatment decisions\n\n(None yet\. Batch 1 of A09.*?)\n\n### A09 findings', t, re.S).group(1)
td = [
    'Batch 1 (07-Dec-2026) asked no treatment; its answers and the future-system considerations Rama accepted are in the Open Issues '
    'Register, A09-01 to A09-36. Treatment options put to Rama from batch 2 on: T1, agree with the finding and carry it forward as a '
    'Phase 2 input; T2, agree but do not carry it forward; T3, leave the treatment OPEN. T1 records an input to the Phase 2 proposal only '
    '(Document 04, section 5.5): it is not a V2 design decision, it changes no legacy finding, and no legacy behaviour becomes a '
    'new-system requirement automatically. T3 is not an agreed treatment: the treatment stays OPEN and is kept traceable in the Open '
    'Issues Register (Document 05, sections 8, 11.2 and 11.3). A treatment applies only to a record\'s ISSUE component or components: it '
    'changes no MATCH or UNKNOWN component, no result, classification, severity, latent label or count, and no OPEN history, intent, '
    'records or KNOWN DEFECT reading.',
    '',
    'Batch 2 of A09\'s issue discussion (part PD, price derivation and price math), 07-Dec-2026: Rama answered on 07-Dec-2026 in the '
    'ChatGPT chat, on Claude\'s answer sheet (batch 2 draft Revision 1 and the sheet, ChatGPT PASS; the first draft passed with required '
    'clarifications the same day) with ChatGPT\'s plain-English guide, which gave ChatGPT\'s future-system considerations separately and '
    'preselected no answer; ChatGPT relayed his reply to Claude the same day; the record was read back to Rama in the Claude chat on '
    '07-Dec-2026 and confirmed by him the same day ("Confirmed as written"); none of these files kept, D-17. Rama chose T3 for each of '
    'the five groups and for both of PD-11\'s issue parts; in his words: "the treatment of every finding/issue component raised in Batch '
    '2 remains OPEN. Do not record any of these treatments as AGREED." Separately, he accepted ChatGPT\'s future-system consideration for '
    'each group as a Phase 2 input only; as he stated, these accepted inputs do not resolve or close any legacy finding or treatment; do '
    'not change any classification, severity, latent label or count; do not establish legacy intent or give any KNOWN DEFECT '
    'classification; are not V2 design decisions, requirements or implementation instructions; and do not authorise legacy-system '
    'changes or development. No history, intent or records question was asked; the batch-1 entries that touch these findings (A09-01, '
    'A09-02, A09-03, A09-23, A09-24 and A09-36) stay OPEN as recorded. PD-13 and PD-16 (UNKNOWN / NOT ESTABLISHED) receive no treatment.',
    '',
]
for gr in GROUPS:
    n = len(gr['ids'])
    lst = ', '.join(gr['ids'])
    choice = ('Rama\'s choice: part (i), T3, treatment OPEN; part (ii), T3, treatment OPEN (Open Issues Register A09-40); PD-11\'s MATCH '
              'parts and UNKNOWN part are not treated and stay as classified.' if gr['key'] == 'PD-D' else
              'Rama\'s choice: T3, treatment OPEN (Open Issues Register %s).' % gr['oi'])
    td.append('- **Group %s — %s (%d finding%s: %s).** %s Earlier items: %s Future-system consideration accepted by Rama (ChatGPT\'s '
              'wording in its batch 2 guide, %s; a Phase 2 input, not a design decision): "%s"'
              % (gr['key'], gr['title'], n, '' if n == 1 else 's', lst, choice, gr['earlier'], gr['q'], gr['cons']))
t = t.replace(old_td, '\n'.join(td))

lines = t.split('\n')
a09_start = next(i for i, l in enumerate(lines) if l.startswith('## A09 '))
done = set()
for i in range(a09_start, len(lines)):
    l = lines[i]
    m = re.match(r'\| (PD-\d\d) \|', l)
    if not m or m.group(1) not in PD_GROUP:
        continue
    gr = PD_GROUP[m.group(1)]
    c = l.rsplit(' | ', 3)
    raised, treat, status = c[-3], c[-2], c[-1]
    assert treat == 'pending (step 8, batches 2 to 8)' and status == 'OPEN QUESTION |', (m.group(1), treat, status)
    add = '07-Dec-2026, A09 issue discussion batch 2 (treatment decision, group %s); read-back confirmed by Rama on 07-Dec-2026' % gr['key']
    if raised.strip() == 'Not yet raised (A09\'s issue discussion continues)':
        raised = add
    else:
        assert raised.endswith('; treatment not yet raised'), raised[-60:]
        raised = raised[:-len('; treatment not yet raised')] + '; ' + add
    treat = 'A09 batch 2, group %s, T3: treatment OPEN (Open Issues Register %s)' % (gr['key'], gr['oi'])
    if gr['key'] == 'PD-D':
        treat = ('A09 batch 2, group PD-D, T3 for part (i) and T3 for part (ii): treatment OPEN (Open Issues Register A09-40); the MATCH '
                 'and UNKNOWN parts not treated')
    c[-3], c[-2] = raised, treat
    lines[i] = ' | '.join(c)
    done.add(m.group(1))
assert done == set(PD_GROUP), set(PD_GROUP) - done
t = '\n'.join(lines)
sec = t[t.index('\n## A09 '):]
assert sec.count('| pending (step 8, batches 2 to 8) |') == 65, sec.count('| pending (step 8, batches 2 to 8) |')
t = t[:t.index('\n## A09 ')] + sec.replace('| pending (step 8, batches 2 to 8) |', '| pending (step 8, batches 3 to 8) |')
open(AFR, 'w', encoding='utf-8').write(t)

# ---------------------------------------------------------------- Open Issues Register
t = open(OIR, encoding='utf-8').read()
t = once(t, 'Fifty-fifth version, 2026-12-07: A09 section added: A09-01 to A09-36 (A09\'s issue discussion, batch 1: twelve contested '
            'KNOWN DEFECT readings and 24 intent and records questions, every one answered OPEN by Rama on 07-Dec-2026; ChatGPT\'s 36 '
            'future-system considerations accepted by him as Phase 2 inputs, quoted in each entry; no requirement created), after the '
            'read-back Rama confirmed the same day; for ChatGPT\'s review; no other entry changed.',
         'Fifty-fifth version, 2026-12-07: A09 section added: A09-01 to A09-36 (A09\'s issue discussion, batch 1: twelve contested '
         'KNOWN DEFECT readings and 24 intent and records questions, every one answered OPEN by Rama on 07-Dec-2026; ChatGPT\'s 36 '
         'future-system considerations accepted by him as Phase 2 inputs, quoted in each entry; no requirement created), after the '
         'read-back Rama confirmed the same day; for ChatGPT\'s review; no other entry changed. Fifty-sixth version, 2026-12-07: A09-37 '
         'to A09-41 added (A09\'s issue discussion, batch 2, part PD: the treatments of the 15 part PD ISSUE findings, in five groups, '
         'left OPEN by Rama (T3) on 07-Dec-2026, both of PD-11\'s issue parts included; ChatGPT\'s five future-system considerations '
         'accepted by him as Phase 2 inputs, quoted in each entry; no requirement created), after the read-back Rama confirmed the same '
         'day; for ChatGPT\'s review; A09-01 to A09-36 and every other entry unchanged.')
t = once(t, '36 entries so far: A09-01 to A09-36 (batch 1, raised with Rama on 07-Dec-2026).',
         '41 entries so far: A09-01 to A09-36 (batch 1, raised with Rama on 07-Dec-2026) and A09-37 to A09-41 (batch 2, the part PD '
         'treatments left OPEN, raised with Rama on 07-Dec-2026).')
t = once(t, 'approved future-system requirements, none.\n',
         'approved future-system requirements, none. Batch 2 (part PD) asked the treatments of the 15 part PD ISSUE findings in five '
         'groups (PD-11\'s two issue parts named separately) and no history question; Rama chose T3 for every group and for both PD-11 '
         'parts, so each treatment stays OPEN and is kept traceable here (A09-37 to A09-41; no earlier entry recorded these questions, so '
         'no duplicate); ChatGPT\'s five future-system considerations accepted as Phase 2 inputs; the batch-1 entries unchanged.\n')
rows = []
for gr in GROUPS:
    if gr['key'] == 'PD-D':
        ids = 'PD-11 parts (i) and (ii), the ISSUE components only (treatment, group PD-D; batch-2 question Q4)'
        st = 'Treatment of part (i): OPEN QUESTION (T3); treatment of part (ii): OPEN QUESTION (T3)'
    else:
        ids = '%s (treatment, group %s; batch-2 question %s)' % (', '.join(gr['ids']), gr['key'], gr['q'])
        st = 'Treatment: OPEN QUESTION (T3)'
    rows.append('| %s | %s | 07-Dec-2026, batch 2; read-back confirmed | %s; new-system input: AGREED in part (the Phase 2 input as '
                'recorded); OPEN QUESTION in part (its design details) |' % (gr['oi'], ids, st))
m = re.search(r'\| A09-36 \|[^\n]*\n', t)
t = t[:m.end()] + '\n'.join(rows) + '\n' + t[m.end():]
blocks = []
for gr in GROUPS:
    lst = ', '.join(gr['ids'])
    if gr['key'] == 'PD-D':
        q = ('Treatment question (batch 2, group PD-D, question Q4): what treatment do PD-11\'s ISSUE components receive, part (i) (the '
             'skipped live-price re-anchor on the unmet premise) and part (ii) (the missing circuit-proximity re-check on the fresh '
             'price), each on its own? T1, agree and carry forward as a Phase 2 input; T2, agree but do not carry forward; T3, leave the '
             'treatment OPEN.')
        status = ('Treatment of part (i): OPEN QUESTION (Rama chose T3 on 07-Dec-2026); treatment of part (ii): OPEN QUESTION (Rama '
                  'chose T3 on 07-Dec-2026); PD-11\'s MATCH parts and UNKNOWN part not treated, as classified. New-system input: AGREED '
                  'in part (ChatGPT\'s future-system consideration, accepted by Rama as a Phase 2 input); OPEN QUESTION in part (its '
                  'design details, left for Phase 2). Not a V2 design decision.')
        res2 = ('(2) Rama\'s treatment: part (i), T3, OPEN; part (ii), T3, OPEN; neither is an agreed treatment; PD-11\'s MATCH parts and '
                'UNKNOWN part are not treated and stay as classified; A09-02, A09-24 and A09-36 stay OPEN as recorded.')
        heading = '### A09-40 — Batch 2, group PD-D: the treatment of the live-quote re-anchor (PD-11, its issue parts)'
    else:
        q = ('Treatment question (batch 2, group %s, question %s): what treatment do the findings %s receive? T1, agree and carry forward '
             'as a Phase 2 input; T2, agree but do not carry forward; T3, leave the treatment OPEN.' % (gr['key'], gr['q'], lst))
        status = ('Treatment: OPEN QUESTION (Rama chose T3 on 07-Dec-2026). New-system input: AGREED in part (ChatGPT\'s future-system '
                  'consideration, accepted by Rama as a Phase 2 input); OPEN QUESTION in part (its design details, left for Phase 2). '
                  'Not a V2 design decision.')
        res2 = '(2) Rama\'s treatment: T3, OPEN; not an agreed treatment.'
        heading = '### %s — Batch 2, group %s: the treatment of %s (%s)' % (gr['oi'], gr['key'], gr['title'][0].lower() + gr['title'][1:], lst)
    blocks.append('\n'.join([
        '', heading, '', '| Field | Entry |', '|---|---|',
        '| Issue ID | %s |' % gr['oi'],
        '| Topic | A09 |',
        '| Question or discrepancy | %s |' % q,
        '| Evidence | AUDIT records %s (section 5.3): %s Earlier items: %s (The records as committed at `1d6e62a`.) |'
        % (lst if gr['key'] != 'PD-D' else 'PD-11', gr['ev'][0].upper() + gr['ev'][1:], gr['earlier']),
        '| Impact | No result, classification, severity, latent label or MATCH / ISSUE / UNKNOWN / NOT ESTABLISHED count changes on any '
        'treatment; no KNOWN DEFECT is given; the treatment applies to the ISSUE components only. |',
        '| Owner | Rama decides; Claude records. Topic: A09. |',
        '| Raised with Rama | %s |' % RAISED,
        '| Next action | The treatment stays OPEN and is carried into the RECONCILED TOPIC RECORD (step 10) as an unresolved treatment '
        '(Document 05, sections 8, 11.2 and 11.3); it changes only by Rama\'s later decision, recorded in the Decision Register (D-13). |',
        '| Status | %s |' % status,
        '| Resolution | (1) The findings\' results, classifications, severity words and latent labels as in the AUDIT, unchanged; MATCH '
        'and UNKNOWN components not treated. %s (3) Future-system consideration accepted by Rama (ChatGPT\'s wording in its batch 2 guide '
        'of 07-Dec-2026, %s; a Phase 2 input, not a design decision): "%s" Accepted as a Phase 2 input only: %s. |'
        % (res2, gr['q'], gr['cons'], LIMITS),
    ]))
t = t.rstrip('\n') + '\n' + '\n'.join(blocks) + '\n'
open(OIR, 'w', encoding='utf-8').write(t)

# ---------------------------------------------------------------- Topic Completion Register
t = open(TCR, encoding='utf-8').read()
t = once(t, 'read-back confirmed by Rama the same day. No treatment raised yet (batches 2 to 8). |',
         'read-back confirmed by Rama the same day. Batch 2, 07-Dec-2026: the treatments of the 15 ISSUE findings of part PD, in five '
         'groups (PD-A to PD-E; PD-11\'s two issue parts named separately), all left OPEN by Rama (T3), with ChatGPT\'s future-system '
         'consideration for each group accepted as a Phase 2 input; read-back confirmed by Rama the same day. Batches 3 to 8 remain. |')
t = once(t, '| Open issues | A09-01 to A09-36 (Open Issues Register; batch 1).',
         '| Open issues | A09-01 to A09-41 (Open Issues Register; batch 1: A09-01 to A09-36; batch 2: A09-37 to A09-41, the part PD '
         'treatments left OPEN).')
t = once(t, 'the publication reference adds the AUDIT; A09 stays IN PROGRESS. No other entry or topic changed.',
         'the publication reference adds the AUDIT; A09 stays IN PROGRESS. No other entry or topic changed. Hundred-and-fourth version, '
         '2026-12-07: A09\'s issue discussion, batch 2 of 8 (part PD), recorded: the treatments of the 15 part PD ISSUE findings left '
         'OPEN by Rama (T3) on 07-Dec-2026, with ChatGPT\'s future-system considerations accepted as Phase 2 inputs (Open Issues Register '
         'A09-37 to A09-41; Audit Findings Register, "A09 treatment decisions"); A09 stays IN PROGRESS. No other entry or topic changed.')
t = once(t, '(15 records would carry one on a contested reading, left for the issue discussion). Nothing has yet been raised with Rama. |',
         '(15 records would carry one on a contested reading, left for the issue discussion). Its findings are being raised with Rama in '
         'step 8 (batches 1 and 2 recorded). |')
t = once(t, "(Open Issues Register A09-37 to A09-41; Audit Findings Register, \"A09 treatment decisions\"); A09 stays IN PROGRESS. No other entry or topic changed.",
         "(Open Issues Register A09-37 to A09-41; Audit Findings Register, \"A09 treatment decisions\"); the AUDIT field's closing sentence "
         "brought up to date (ChatGPT's review of the batch 2 register diff); A09 stays IN PROGRESS. No other entry or topic changed.")
open(TCR, 'w', encoding='utf-8').write(t)
print('OK: AFR PD rows 15, pending 3-to-8 rows 65; OIR A09-37..A09-41; TCR updated')
