"""Batch 3 (part PS) register update for A09 step 8. Working file; never committed (D-17).
Usage: python3 -I build_batch3_registers.py <algocore_repo_root> <chatgpt_decision_guide_txt>
Base: the registers at 85f498f. Reads nothing from the legacy clone."""
import re
import sys

ROOT, GUIDE = sys.argv[1], sys.argv[2]
R = ROOT + '/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
AFR = R + 'AUDIT_FINDINGS_REGISTER_2026-11-06.md'
OIR = R + 'OPEN_ISSUES_REGISTER_2026-11-05.md'
TCR = R + 'TOPIC_COMPLETION_REGISTER_2026-11-04.md'

g = open(GUIDE, encoding='utf-8').read()
parts = re.findall(r"CHATGPT'S FUTURE-SYSTEM SUGGESTION\n(.*?)\nYOUR TREATMENT:", g, re.S)
assert len(parts) == 4, len(parts)
cons = [' '.join(l.strip() for l in p.strip().split('\n') if l.strip()) for p in parts]

LIMITS = ('as Rama stated, the acceptance does not change any legacy audit classification or finding; does not resolve any historical '
          'intent question; does not constitute a V2 requirement, architecture decision or design approval; does not authorise '
          'implementation or development; and does not change the T3 (OPEN) treatment of any batch-3 finding')
RAISED = ('07-Dec-2026 (A09 batch 3), after ChatGPT\'s reviews of the batch draft and answer sheet (first version, PASS with one required '
          'clarification; Revision 1, PASS with one wording clarification to the sheet, made the same day; final check PASS, 07-Dec-2026); '
          'Claude\'s neutral answer sheet and ChatGPT\'s plain-English decision guide with its future-system suggestions (separate, no answer '
          'preselected), 07-Dec-2026; Rama answered in the ChatGPT chat on 07-Dec-2026 (T3 for every group; ChatGPT\'s future-system '
          'suggestions accepted as Phase 2 inputs), and ChatGPT relayed his reply to Claude the same day; Claude\'s read-back was confirmed '
          'by Rama in the Claude chat on 07-Dec-2026 ("Confirmed as written"); none of these files kept, D-17.')

GROUPS = [
    dict(key='PS-A', oi='A09-42', q='Q1', ids=['PS-01', 'PS-02'], title='The sizer\'s texts and its telemetry description',
         ev=('code-carried descriptions in the sizer that its code does not match: the five-value constraint list, "eight return sites", '
             'the docstring formula and its "Raises" text, "no I/O" and "no side effects", PS1\'s "no broker calls", FIX-066\'s premise, '
             'M-C6\'s "2 lots" example, BUG-NI17\'s reachability figures and "None of these can ENLARGE a position"; no effect on behaviour '
             'at the committed values (PS-01, minor; with MATCH parts); the registry\'s `sizer.risk_bind` entry says the risk term "cannot '
             'bind for any legal config" and "acted>0 = the algebra changed", while at every committed stop percentage the counter can '
             'increment only on a zero-size failure and legal configurations exist in which the risk rung bounds a size; no effect on '
             'sizing; whether any increment occurred is UNKNOWN / NOT ESTABLISHED (PS-02, minor; with a MATCH part).'),
         earlier=('PS-02\'s registry text is A02\'s file and A15\'s mechanism at the interface (as the A08 AUDIT assigned them, VO-29); '
                  'PS-14 (UNKNOWN / NOT ESTABLISHED; A09-28) stays OPEN and untreated.')),
    dict(key='PS-B', oi='A09-43', q='Q2', ids=['PS-03', 'PS-04', 'PS-10', 'PS-12'], title='The sizer\'s guards, limits and unchecked inputs',
         ev=('the tick guard is a strict float comparison with no tolerance, so a stop exactly one tick from the entry can be computed as '
             'below 0.05 and rejected as `INVALID_SL_DISTANCE`, against FIX-041\'s "sub-tick" purpose (PS-03, minor, latent); the quantity '
             'guard tests the risk quantity alone, before the minimum, so from a total capital of about Rs 50,000 it rejects signals whose '
             'ordered quantity, bounded by the concentration rung, would be far below the cap, the ordering itself being a MATCH part with a '
             'recorded conflict (PS-04, no severity word: its occurrence depends on the production capital, UNKNOWN / NOT ESTABLISHED); '
             'the tier weights are bare floats, `min_tick_size` and `max_single_order_qty` have no range check, `perf_weight` and '
             '`entry_offset_pct` are not checked and `score_tier` defaults silently to "MEDIUM", none at the committed values (PS-10, '
             'latent); the two FIX-041 `position_sizing` keys are required and committed but `main.py` passes neither, so the guards use '
             '0.05 and 10000 from the constructor, equal to the committed values (PS-12, minor).'),
         earlier=('PS-04\'s intent question, A09-29 (PS-R2), stays OPEN and is not re-asked. PS-12 is A09\'s side of A02 K-08 (A02 batch '
                  'T5, group G1), unchanged and not reopened.')),
    dict(key='PS-C', oi='A09-44', q='Q3', ids=['PS-05', 'PS-09'],
         title='Margin sizing and consistency between sizing, reservation and placement',
         ev=('the live-margin branch (FIX-072) is not wired, so the static leverage map decides every size, while the sources conflict on '
             'which margin sizing should use; wired, the branch would convert a 0.0, negative or NaN margin to a leverage of 1.0 rather '
             'than the static value, accept any large leverage, count before checking, keep a live value on its except path, and size on a '
             'leverage that the reservation and the risk engine do not use (PS-05, latent; with a MATCH part); the capital rung divides the '
             'availability by the unbuffered margin per share while `reserve` adds the 5 % SL-M buffer, so a size the capital rung allows '
             'can fail at reservation; on the gate path the placer may place a BUY up to Rs 2.00 above the sized and reserved price, and '
             'FIX-066\'s offset parameter, meant for such a gap, is never passed (PS-09, no severity word for the buffer case at the '
             'committed values; with latent parts).'),
         earlier=('PS-05\'s intent question, A09-18 (A09-Q-06), stays OPEN and is not re-asked. PS-05 bears on A04 CS-07 (A04 treatment '
                  'group TG18), A04 RD-10 (A04 treatment group TG15) and A04 RD-27; part FL\'s A09-25 (A09-Q-12, the buffer itself) stays '
                  'as recorded. These records stay unchanged and are not reopened.')),
    dict(key='PS-D', oi='A09-45', q='Q4', ids=['PS-06', 'PS-07', 'PS-11'],
         title='What the sizer reports, its silent paths and its inert elements',
         ev=('when the tier weight lowers the size, the result and the stored `binding_constraint` still name the rung that bound the raw '
             'quantity, while M16 listed "TIER" among "what bound the qty", and the `trades` row keeps no raw or tiered quantity (PS-06, '
             'minor; with a latent part); a symbol missing from the instrument cache keeps the passed lot size 1 with no log (`except '
             'Exception: pass`), against SPEC\'s "fail fast, no silent" principle, while the IC7 comment states the silent default, and the '
             'zero exits, `REJECTED_LOT_SKEW` and `BELOW_MIN` log nothing in the sizer (PS-07, minor; with a MATCH part); inert or unused '
             'elements in the `main.py` build: the FIX-066 offset parameter (never passed), the COVER_ORDER and BRACKET_ORDER routes and '
             'their leverage values, the performance weight (always 1.0), the flat mode (off at the committed files) and an unused `field` '
             'import (PS-11, minor; with MATCH parts).'),
         earlier=('PS-06 bears on A07 QS-05 (A07 batch 4, T1); PS-07 bears on A05 IN-09 (UNKNOWN / NOT ESTABLISHED, no treatment), A05-02 '
                  '(OPEN, not re-asked) and A06 EV-07 (A06 treatment group TG9) for the status writer; PS-11 bears on A02 K-06 (A02 batch '
                  'T5, group G2) and A02 K-09 (A02 batch T5, group G1); part GA\'s A09-27 (A09-Q-14, the performance weighting) stays as '
                  'recorded. These records stay unchanged and are not reopened.')),
]
for gr, c in zip(GROUPS, cons):
    gr['cons'] = c
PS_GROUP = {i: gr for gr in GROUPS for i in gr['ids']}
assert len(PS_GROUP) == 11


def once(t, old, new):
    assert t.count(old) == 1, (old[:80], t.count(old))
    return t.replace(old, new)


# ---------------------------------------------------------------- Audit Findings Register
t = open(AFR, encoding='utf-8').read()
t = once(t, 'tent label, count or UNKNOWN / NOT ESTABLISHED row changed; no entry of A01 to A08 changed.',
         'tent label, count or UNKNOWN / NOT ESTABLISHED row changed; no entry of A01 to A08 changed. Fifty-first version, 2026-12-07: '
         'A09\'s issue discussion, batch 3 (part PS) recorded under "A09 treatment decisions": Rama chose T3 for the four groups PS-A to '
         'PS-D, so the 11 part PS treatments stay OPEN (Open Issues Register A09-42 to A09-45), with ChatGPT\'s future-system suggestion for '
         'each group accepted as a Phase 2 input, after the read-back Rama confirmed the same day; the 11 PS rows\' "Raised with Rama" and '
         'treatment cells updated (status OPEN QUESTION); the other 54 pending ISSUE rows\' treatment cells read "pending (step 8, batches '
         '4 to 8)"; no result, classification, severity, latent label, count, batch-2 row or UNKNOWN / NOT ESTABLISHED row changed; no '
         'entry of A01 to A08 changed.')
t = once(t, 'all left OPEN (T3: "A09 treatment decisions", below); every other entry is not yet raised;',
         'all left OPEN (T3: "A09 treatment decisions", below); batch 3 (07-Dec-2026) raised the treatments of the 11 part PS ISSUE '
         'findings, all left OPEN (T3); every other entry is not yet raised;')
td = ['',
      'Batch 3 of A09\'s issue discussion (part PS, the position sizer), 07-Dec-2026: Rama answered on 07-Dec-2026 in the ChatGPT chat, '
      'on Claude\'s answer sheet (batch 3 draft Revision 1 and the sheet with one wording clarification, ChatGPT PASS; the first draft '
      'passed with one required clarification the same day) with ChatGPT\'s plain-English decision guide, which gave ChatGPT\'s '
      'future-system suggestions separately and preselected no answer; ChatGPT relayed his reply to Claude the same day; the record was '
      'read back to Rama in the Claude chat on 07-Dec-2026 and confirmed by him the same day ("Confirmed as written"); none of these files '
      'kept, D-17. Rama chose T3 for each of the four groups; in his words: "No ISSUE finding in batch 3 is being recorded as T1 or T2. Do '
      'not interpret any of these answers as agreement to close or resolve the findings." Separately, he accepted ChatGPT\'s future-system '
      'suggestion for each group, in its decision guide\'s wording, as a Phase 2 input only; ' + LIMITS + '. No history, intent or records '
      'question was asked; the batch-1 entries that touch these findings (A09-17, A09-18, A09-28, A09-29 and A09-33) stay OPEN as '
      'recorded. PS-08, PS-13, PS-14, PS-15 and PS-29 (UNKNOWN / NOT ESTABLISHED) receive no treatment.',
      '']
for gr in GROUPS:
    n = len(gr['ids'])
    td.append('- **Group %s — %s (%d findings: %s).** Rama\'s choice: T3, treatment OPEN (Open Issues Register %s). Earlier items: %s '
              'Future-system suggestion accepted by Rama (ChatGPT\'s wording in its batch 3 decision guide, %s, its line breaks and bullet '
              'points joined into running text; a Phase 2 input, not a design decision): "%s"'
              % (gr['key'], gr['title'], n, ', '.join(gr['ids']), gr['oi'], gr['earlier'], gr['q'], gr['cons']))
m = re.search(r'\n\n### A09 findings', t)
t = t[:m.start()] + '\n'.join(td) + t[m.start():]

lines = t.split('\n')
a09 = next(i for i, l in enumerate(lines) if l.startswith('## A09 '))
done = set()
for i in range(a09, len(lines)):
    mm = re.match(r'\| (PS-\d\d) \|', lines[i])
    if not mm or mm.group(1) not in PS_GROUP:
        continue
    gr = PS_GROUP[mm.group(1)]
    c = lines[i].rsplit(' | ', 3)
    assert c[2] == 'pending (step 8, batches 3 to 8)' and c[3] == 'OPEN QUESTION |', (mm.group(1), c[2], c[3])
    add = '07-Dec-2026, A09 issue discussion batch 3 (treatment decision, group %s); read-back confirmed by Rama on 07-Dec-2026' % gr['key']
    if c[1].strip() == 'Not yet raised (A09\'s issue discussion continues)':
        c[1] = add
    else:
        assert c[1].endswith('; treatment not yet raised'), (mm.group(1), c[1][-60:])
        c[1] = c[1][:-len('; treatment not yet raised')] + '; ' + add
    c[2] = 'A09 batch 3, group %s, T3: treatment OPEN (Open Issues Register %s)' % (gr['key'], gr['oi'])
    lines[i] = ' | '.join(c)
    done.add(mm.group(1))
assert done == set(PS_GROUP), set(PS_GROUP) - done
t = '\n'.join(lines)
head, sec = t[:t.index('\n## A09 ')], t[t.index('\n## A09 '):]
assert sec.count('| pending (step 8, batches 3 to 8) |') == 54, sec.count('| pending (step 8, batches 3 to 8) |')
t = head + sec.replace('| pending (step 8, batches 3 to 8) |', '| pending (step 8, batches 4 to 8) |')
open(AFR, 'w', encoding='utf-8').write(t)

# ---------------------------------------------------------------- Open Issues Register
t = open(OIR, encoding='utf-8').read()
t = once(t, 'after the read-back Rama confirmed the same day; for ChatGPT\'s review; A09-01 to A09-36 and every other entry unchanged.',
         'after the read-back Rama confirmed the same day; for ChatGPT\'s review; A09-01 to A09-36 and every other entry unchanged. '
         'Fifty-seventh version, 2026-12-07: A09-42 to A09-45 added (A09\'s issue discussion, batch 3, part PS: the treatments of the 11 '
         'part PS ISSUE findings, in four groups, left OPEN by Rama (T3) on 07-Dec-2026; ChatGPT\'s four future-system suggestions accepted '
         'by him as Phase 2 inputs, quoted in each entry; no requirement created), after the read-back Rama confirmed the same day; for '
         'ChatGPT\'s review; A09-01 to A09-41 and every other entry unchanged.')
t = once(t, '41 entries so far: A09-01 to A09-36 (batch 1, raised with Rama on 07-Dec-2026) and A09-37 to A09-41 (batch 2, the part PD '
            'treatments left OPEN, raised with Rama on 07-Dec-2026).',
         '45 entries so far: A09-01 to A09-36 (batch 1, raised with Rama on 07-Dec-2026), A09-37 to A09-41 (batch 2, the part PD '
         'treatments left OPEN, raised with Rama on 07-Dec-2026) and A09-42 to A09-45 (batch 3, the part PS treatments left OPEN, raised '
         'with Rama on 07-Dec-2026).')
t = once(t, 'the batch-1 entries unchanged.\n',
         'the batch-1 entries unchanged. Batch 3 (part PS) asked the treatments of the 11 part PS ISSUE findings in four groups and no '
         'history question; Rama chose T3 for every group, so each treatment stays OPEN and is kept traceable here (A09-42 to A09-45; no '
         'earlier entry recorded these questions, so no duplicate); ChatGPT\'s four future-system suggestions accepted as Phase 2 inputs; '
         'the batch-1 and batch-2 entries unchanged.\n')
rows = ['| %s | %s (treatment, group %s; batch-3 question %s) | 07-Dec-2026, batch 3; read-back confirmed | Treatment: OPEN QUESTION '
        '(T3); new-system input: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |'
        % (gr['oi'], ', '.join(gr['ids']), gr['key'], gr['q']) for gr in GROUPS]
m = re.search(r'\| A09-41 \|[^\n]*\n', t)
t = t[:m.end()] + '\n'.join(rows) + '\n' + t[m.end():]
blocks = []
for gr in GROUPS:
    lst = ', '.join(gr['ids'])
    blocks.append('\n'.join([
        '', '### %s — Batch 3, group %s: the treatment of %s (%s)' % (gr['oi'], gr['key'], gr['title'][0].lower() + gr['title'][1:], lst),
        '', '| Field | Entry |', '|---|---|',
        '| Issue ID | %s |' % gr['oi'],
        '| Topic | A09 |',
        '| Question or discrepancy | Treatment question (batch 3, group %s, question %s): what treatment do the findings %s receive? T1, '
        'agree and carry forward as a Phase 2 input; T2, agree but do not carry forward; T3, leave the treatment OPEN. |' % (gr['key'], gr['q'], lst),
        '| Evidence | AUDIT records %s (section 6.3): %s Earlier items: %s (The records as committed at `1d6e62a`.) |'
        % (lst, gr['ev'][0].upper() + gr['ev'][1:], gr['earlier']),
        '| Impact | No result, classification, severity, latent label or MATCH / ISSUE / UNKNOWN / NOT ESTABLISHED count changes on any '
        'treatment; no KNOWN DEFECT is given; the treatment applies to the ISSUE components only. |',
        '| Owner | Rama decides; Claude records. Topic: A09. |',
        '| Raised with Rama | %s |' % RAISED,
        '| Next action | The treatment stays OPEN and is carried into the RECONCILED TOPIC RECORD (step 10) as an unresolved treatment '
        '(Document 05, sections 8, 11.2 and 11.3); it changes only by Rama\'s later decision, recorded in the Decision Register (D-13). |',
        '| Status | Treatment: OPEN QUESTION (Rama chose T3 on 07-Dec-2026). New-system input: AGREED in part (ChatGPT\'s future-system '
        'suggestion, accepted by Rama as a Phase 2 input); OPEN QUESTION in part (its design details, left for Phase 2). Not a V2 design '
        'decision. |',
        '| Resolution | (1) The findings\' results, classifications, severity words and latent labels as in the AUDIT, unchanged; MATCH '
        'and UNKNOWN components not treated. (2) Rama\'s treatment: T3, OPEN; not an agreed treatment. (3) Future-system suggestion '
        'accepted by Rama (ChatGPT\'s wording in its batch 3 decision guide of 07-Dec-2026, %s, its line breaks and bullet points joined '
        'into running text; a Phase 2 input, not a design decision): "%s" Accepted as a Phase 2 input only: %s. |'
        % (gr['q'], gr['cons'], LIMITS),
    ]))
t = t.rstrip('\n') + '\n' + '\n'.join(blocks) + '\n'
open(OIR, 'w', encoding='utf-8').write(t)

# ---------------------------------------------------------------- Topic Completion Register
t = open(TCR, encoding='utf-8').read()
t = once(t, 'Batches 3 to 8 remain. |',
         'Batch 3, 07-Dec-2026: the treatments of the 11 ISSUE findings of part PS, in four groups (PS-A to PS-D), all left OPEN by Rama '
         '(T3), with ChatGPT\'s future-system suggestion for each group accepted as a Phase 2 input; read-back confirmed by Rama the same '
         'day. Batches 4 to 8 remain (54 ISSUE findings pending). |')
t = once(t, '| Open issues | A09-01 to A09-41 (Open Issues Register; batch 1: A09-01 to A09-36; batch 2: A09-37 to A09-41, the part PD '
            'treatments left OPEN).',
         '| Open issues | A09-01 to A09-45 (Open Issues Register; batch 1: A09-01 to A09-36; batch 2: A09-37 to A09-41, the part PD '
         'treatments left OPEN; batch 3: A09-42 to A09-45, the part PS treatments left OPEN).')
t = once(t, 'Its findings are being raised with Rama in step 8 (batches 1 and 2 recorded). |',
         'Its findings are being raised with Rama in step 8 (batches 1 to 3 recorded). |')
t = once(t, 'batch 2 register diff); A09 stays IN PROGRESS. No other entry or topic changed.',
         'batch 2 register diff); A09 stays IN PROGRESS. No other entry or topic changed. Hundred-and-fifth version, 2026-12-07: A09\'s '
         'issue discussion, batch 3 of 8 (part PS), recorded: the treatments of the 11 part PS ISSUE findings left OPEN by Rama (T3) on '
         '07-Dec-2026, with ChatGPT\'s future-system suggestions accepted as Phase 2 inputs (Open Issues Register A09-42 to A09-45; Audit '
         'Findings Register, "A09 treatment decisions"); the AUDIT field\'s closing sentence reads "batches 1 to 3 recorded"; A09 stays IN '
         'PROGRESS. No other entry or topic changed.')
open(TCR, 'w', encoding='utf-8').write(t)
print('OK: AFR PS rows 11, pending 4-to-8 rows 54; OIR A09-42..A09-45; TCR updated')
