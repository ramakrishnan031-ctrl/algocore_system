"""Batch 6 (part LR) register update for A09 step 8. Working file; never committed (D-17).
Usage: python3 -I build_batch6_registers.py <algocore_repo_root> <chatgpt_decision_sheet_txt>
Base: the registers at bb61798. Reads nothing from the legacy clone."""
import re
import sys

ROOT, GUIDE = sys.argv[1], sys.argv[2]
R = ROOT + '/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
AFR = R + 'AUDIT_FINDINGS_REGISTER_2026-11-06.md'
OIR = R + 'OPEN_ISSUES_REGISTER_2026-11-05.md'
TCR = R + 'TOPIC_COMPLETION_REGISTER_2026-11-04.md'

g = open(GUIDE, encoding='utf-8').read()
parts = re.findall(r"CHATGPT'S FUTURE-SYSTEM SUGGESTIONS — FOR PHASE 2 CONSIDERATION\n(.*?)\nYOUR DECISION", g, re.S)
assert len(parts) == 5, len(parts)
cons = [' '.join(l.strip() for l in p.strip().split('\n') if l.strip()) for p in parts]

RLIM = ('"This acceptance is separate from the treatment decisions above. It does NOT change any of the 17 T3 / OPEN treatments. These '
        'suggestions are not approved V2 requirements, architecture decisions, implementation instructions or permission to begin Phase 2 '
        'or development. No legacy behaviour is to be carried forward automatically." His acceptance answers no earlier historical, intent '
        'or records question')
LIMITS = 'in Rama\'s words: ' + RLIM
RAISED = ('08-Dec-2026 (A09 batch 6), after ChatGPT\'s reviews of the batch draft and answer sheet (first version, NOT PASS on the sheet\'s '
          'Q2; Revision 1, PASS, 08-Dec-2026); Claude\'s neutral answer sheet and ChatGPT\'s plain-English decision sheet with its '
          'future-system suggestions (separate, no answer preselected), 08-Dec-2026; Rama answered in the ChatGPT chat on 08-Dec-2026 (T3 for '
          'every group, no finding-specific exception; ChatGPT\'s future-system suggestions accepted as Phase 2 inputs), and ChatGPT relayed '
          'his reply to Claude the same day; Claude\'s read-back was confirmed by Rama in the Claude chat on 08-Dec-2026 ("Confirmed as '
          'written"); none of these files kept, D-17.')

GROUPS = [
    dict(key='LR-A', oi='A09-57', ids=['LR-01', 'LR-02', 'LR-03', 'LR-04'], title='The broker seed, the 09:15 sync and the drift ladder',
         ev=('the live seed assumes broker `net` already contains today\'s realized P&L (M-C1) while the later G3 text says it excludes it, '
             'and the reconciler uses the second premise and the seed the first, so after a mid-day restart with realized P&L one component '
             'is wrong whichever reading holds (LR-01, not established; IC-501); the seed and the 09:15 sync accept any broker figure with no '
             'guard for zero, negative or non-finite values, so a pre-market boot reading zero turns FIX-164\'s re-sync into a hard kill at '
             '09:15 for any cash of Rs 2,500 or more, while G3 has a zero guard the sync lacks (LR-02, no severity word for parts (i) to (v); '
             'part (vi) latent); the drift ladder on the 09:15 delta is single-sample, absolute and sign-blind and makes no distinction '
             'between a deposit, a withdrawal, charges, a credited P&L or an adapter default, so a deposit soft-kills at 09:15 from Rs 1,000 '
             'and hard-kills from Rs 2,500 (LR-03, no severity word for the main part; latent for an infinite threshold); at a mid-day restart '
             'the intraday carry is forced to 0.0, so the replay deducts an open intraday position\'s margin from a seed that already lacks '
             'it, understating availability and `_total` for the session, and with a large positional carry the boot fails (LR-04, not '
             'established).'),
         earlier=('LR-01\'s intent question, A09-26 (A09-Q-13), stays OPEN and is not re-asked. LR-01 is A09\'s side of A01 B-22 and LR-03 of '
                  'A01 C22; LR-02 bears on A04 RD-06 (A04 treatment group TG15) and A01 S-27; the Open Issues Register entries A04-20 and '
                  'A01-12 stay as recorded. These records stay unchanged and are not reopened.')),
    dict(key='LR-B', oi='A09-58', ids=['LR-05', 'LR-06', 'LR-07', 'LR-08', 'LR-16'], title='What the restart replay rebuilds wrongly or skips',
         ev=('an OPEN or PARTIAL trade can have a RESERVE row but no applied COMMIT (when the commit fails before its COMMIT row while the '
             'placer records the fill); after a restart the rebuild uses only the RESERVE amount while check 7 compares the full ledger chain, '
             'so a TOP_UP creates repeated drift and a soft kill and a RELEASE of Rs 2,500 or more a hard kill at the first cycle (LR-05, not '
             'established); partial closes are invisible to the replay, so a restart puts the full committed margin back into `used` and the '
             'released slice stays there (LR-06, not established); a trade returned twice by the open-trade read would be counted twice, and '
             'no current writer produces a duplicate ENTRY row (LR-07, not established); a trade skipped or excluded at a restart (for example '
             'one in EXITING) is left without its margin in `used`, and its later close can deduct margin that is not held (LR-08, not '
             'established); a second COMMIT row for one reservation would raise `KeyError` and take the generic exit 2, with no persisted hard '
             'kill, rather than the exit 3 that the `main.py` comment reserves for a persisted inconsistency, and no writer produces such a row '
             '(LR-16, no severity word; its MATCH part, an ordinary database error taking the generic route, is not treated).'),
         earlier=('LR-06\'s KNOWN DEFECT reading, A09-09, stays OPEN and is not decided by this treatment. LR-07 bears on A03 P-09 (A03 '
                  'treatment group TG4) and A04 CS-08 (A04 treatment group TG18); LR-08 on A03 Z-01 (A03 treatment group TG11) and the Open '
                  'Issues Register entries A03-47 and A03-16; LR-05, LR-06 and LR-08 cite part FL\'s FL-06, FL-16, FL-27 and FL-09 (batch 5, '
                  'OPEN). These records stay unchanged and are not reopened.')),
    dict(key='LR-C', oi='A09-59', ids=['LR-09', 'LR-10', 'LR-17'], title='The carry, the ledger\'s record and the timing of profits',
         ev=('the rehydrate\'s carry lift changes `_total` and the positional availability with no ledger row, so on a day with a positional '
             'carry the INIT row records the cash seed while the fund manager works from a larger total; no capital decision reads the total '
             'back from the ledger (LR-09, minor; with MATCH parts); P7a\'s rule that profits are not usable until T+1 against the fund '
             'manager\'s crediting of every profit to availability at once, so a same-day profit can fund new trades (LR-10, not established; '
             'with a MATCH part; IC-528); the carry fields are set only by the rehydrate and never reduced when a carried position closes, so '
             'for a carried position already sold at the broker before the boot the carry overstates `_total` and the positional availability '
             'by the position\'s margin for the rest of the process (LR-17, not established).'),
         earlier=('LR-17\'s KNOWN DEFECT reading, A09-11, stays OPEN and is not decided by this treatment. LR-09 bears on A03 Q-19 (A03 '
                  'treatment group TG6). These records stay unchanged and are not reopened.')),
    dict(key='LR-D', oi='A09-60', ids=['LR-11', 'LR-14'], title='The invariant\'s tolerance and the drift counter',
         ev=('the invariant\'s tolerance is Rs 1.0 (FIX-113) against the module\'s and the locked decisions\' 0.01 (IC-527), the guards do not '
             'round, against INV7 (IC-502), a guard failure replaces the caller\'s mutation type, and a parameter is unused; parts (i) and (ii) '
             'move the line at which a hard-kill check fires by up to about one rupee (LR-11, parts (i) and (ii) no severity word, parts (iii) '
             'and (iv) minor; with MATCH parts); the DH4 counter counts LOG_ONLY events, not cycles, across three sources, so three drifting '
             'records escalate within one 15-second cycle while a persistent drift on one record never escalates if another record\'s '
             'NOISE-tier drift is published each cycle, and the counter has a lost-update case (LR-14, no severity word; with a latent part, a '
             'NaN reconciler tolerance).'),
         earlier=('LR-11\'s intent question, A09-34 (ISB-R3), stays OPEN and is not re-asked. LR-14 bears on A02 L-11 (A02 batch T1, group G3). '
                  'These records stay unchanged and are not reopened.')),
    dict(key='LR-E', oi='A09-61', ids=['LR-12', 'LR-13', 'LR-15'], title='The ledger\'s texts, the overflow warning and the event payload',
         ev=('legacy texts against the code: the SYNC row\'s stated purpose, the ledger\'s column comments for total rows, FM18\'s helper list '
             'and its "corruption", the rehydrate docstring\'s "does NOT touch buckets", the replay docstring, DH1, DH2 and DH4\'s source lists, '
             'the loader\'s "consecutive fund_manager events", and others (LR-12, minor); the drift handler\'s zero-expected warning ("possible '
             'publisher bug") rests on a stale premise, so it is written for every bucket-overflow event (LR-13, minor; with a MATCH part); '
             'neither the drift event nor the kill reason identifies a reservation, trade, bucket or cause, although check 7\'s docstring makes '
             'each event per reservation "so ops can grep the trail" (LR-15, minor; with MATCH parts).'),
         earlier=('LR-12, LR-13 and LR-15 bear on A01 M-11 (A01 group I; its drift-handler part is A09\'s); LR-12\'s item 2 is part FL\'s FL-11 '
                  '(batch 5, OPEN) and bears on A03 H-03 (A03 treatment group TG4). These records stay unchanged and are not reopened.')),
]
for gr, c in zip(GROUPS, cons):
    gr['cons'] = c
LR_GROUP = {i: gr for gr in GROUPS for i in gr['ids']}
assert len(LR_GROUP) == 17


def once(t, old, new):
    assert t.count(old) == 1, (old[:80], t.count(old))
    return t.replace(old, new)


# ---------------------------------------------------------------- Audit Findings Register
t = open(AFR, encoding='utf-8').read()
t = once(t, 'to batch-4 row or UNKNOWN / NOT ESTABLISHED row changed; no entry of A01 to A08 changed.',
         'to batch-4 row or UNKNOWN / NOT ESTABLISHED row changed; no entry of A01 to A08 changed. Fifty-fourth version, 2026-12-08: '
         'A09\'s issue discussion, batch 6 (part LR) recorded under "A09 treatment decisions": Rama chose T3 for the five groups LR-A to LR-E, '
         'so the 17 part LR treatments stay OPEN (Open Issues Register A09-57 to A09-61), with ChatGPT\'s future-system suggestions for each '
         'group accepted as a Phase 2 input, after the read-back Rama confirmed the same day; the 17 LR rows\' "Raised with Rama" and '
         'treatment cells updated (status OPEN QUESTION); the other 7 pending ISSUE rows\' treatment cells read "pending (step 8, batches 7 '
         'and 8)"; no result, classification, severity, latent label, count, batch-2 to batch-5 row or UNKNOWN / NOT ESTABLISHED row '
         'changed; no entry of A01 to A08 changed.')
t = once(t, 'batch 5 (08-Dec-2026) raised the treatments of the 19 part FL ISSUE findings, all left OPEN (T3); every other entry',
         'batch 5 (08-Dec-2026) raised the treatments of the 19 part FL ISSUE findings, all left OPEN (T3); batch 6 (08-Dec-2026) raised '
         'the treatments of the 17 part LR ISSUE findings, all left OPEN (T3); every other entry')
td = ['',
      'Batch 6 of A09\'s issue discussion (part LR, the ledger, rehydration, invariant, drift and broker sync), 08-Dec-2026: Rama answered on '
      '08-Dec-2026 in the ChatGPT chat, on Claude\'s answer sheet (batch 6 draft Revision 1 and the sheet with Q2 and Q4 corrected, ChatGPT '
      'PASS; the first version NOT PASS on the sheet\'s Q2 the same day) with ChatGPT\'s plain-English decision sheet, which gave ChatGPT\'s '
      'future-system suggestions separately and preselected no answer; ChatGPT relayed his reply to Claude the same day; the record was read '
      'back to Rama in the Claude chat on 08-Dec-2026 and confirmed by him the same day ("Confirmed as written"); none of these files kept, '
      'D-17. Rama chose T3 for each of the five groups, with no finding-specific exception; in his words: "All 17 ISSUE findings in Batch 6 '
      'remain OPEN for treatment." Separately, he accepted ChatGPT\'s future-system suggestions for each group, in its decision sheet\'s '
      'wording, as Phase 2 consideration inputs only; ' + LIMITS + '. No history, intent or records question was asked; the batch-1 entries '
      'that touch these findings (A09-09, A09-11, A09-26 and A09-34) stay OPEN as recorded. LR-18 (UNKNOWN / NOT ESTABLISHED) receives no '
      'treatment.',
      '']
for k, gr in enumerate(GROUPS):
    td.append('- **Group %s — %s (%d findings: %s).** Rama\'s choice: T3, treatment OPEN (Open Issues Register %s). Earlier items: %s '
              'Future-system suggestions accepted by Rama (ChatGPT\'s wording in its batch 6 decision sheet, Q%d, its line breaks joined into '
              'running text; a Phase 2 input, not a design decision): "%s"'
              % (gr['key'], gr['title'], len(gr['ids']), ', '.join(gr['ids']), gr['oi'], gr['earlier'], k + 1, gr['cons']))
m = re.search(r'\n\n### A09 findings', t)
t = t[:m.start()] + '\n'.join(td) + t[m.start():]

lines = t.split('\n')
a09 = next(i for i, l in enumerate(lines) if l.startswith('## A09 '))
done = set()
for i in range(a09, len(lines)):
    mm = re.match(r'\| (LR-\d\d) \|', lines[i])
    if not mm or mm.group(1) not in LR_GROUP:
        continue
    gr = LR_GROUP[mm.group(1)]
    c = lines[i].rsplit(' | ', 3)
    assert c[2] == 'pending (step 8, batches 6 to 8)' and c[3] == 'OPEN QUESTION |', (mm.group(1), c[2], c[3])
    add = '08-Dec-2026, A09 issue discussion batch 6 (treatment decision, group %s); read-back confirmed by Rama on 08-Dec-2026' % gr['key']
    r = c[1].strip()
    if r == 'Not yet raised (A09\'s issue discussion continues)':
        c[1] = add
    else:
        assert r.endswith('; treatment not yet raised'), (mm.group(1), r[-80:])
        c[1] = r[:-len('; treatment not yet raised')] + '; ' + add
    c[2] = 'A09 batch 6, group %s, T3: treatment OPEN (Open Issues Register %s)' % (gr['key'], gr['oi'])
    lines[i] = ' | '.join(c)
    done.add(mm.group(1))
assert done == set(LR_GROUP), set(LR_GROUP) - done
t = '\n'.join(lines)
head, sec = t[:t.index('\n## A09 ')], t[t.index('\n## A09 '):]
assert sec.count('| pending (step 8, batches 6 to 8) |') == 7, sec.count('| pending (step 8, batches 6 to 8) |')
t = head + sec.replace('| pending (step 8, batches 6 to 8) |', '| pending (step 8, batches 7 and 8) |')
open(AFR, 'w', encoding='utf-8').write(t)

# ---------------------------------------------------------------- Open Issues Register
t = open(OIR, encoding='utf-8').read()
t = once(t, 'day; for ChatGPT\'s review; A09-01 to A09-50 and every other entry unchanged.',
         'day; for ChatGPT\'s review; A09-01 to A09-50 and every other entry unchanged. Sixtieth version, 2026-12-08: A09-57 to A09-61 '
         'added (A09\'s issue discussion, batch 6, part LR: the treatments of the 17 part LR ISSUE findings, in five groups, left OPEN by Rama '
         '(T3) on 08-Dec-2026, no finding-specific exception; ChatGPT\'s future-system suggestions for the five groups accepted by him as '
         'Phase 2 inputs, quoted in each entry; no requirement created), after the read-back Rama confirmed the same day; for ChatGPT\'s '
         'review; A09-01 to A09-56 and every other entry unchanged.')
t = once(t, 'and A09-51 to A09-56 (batch 5, the part FL treatments left OPEN, raised with Rama on 08-Dec-2026).',
         'A09-51 to A09-56 (batch 5, the part FL treatments left OPEN, raised with Rama on 08-Dec-2026) and A09-57 to A09-61 (batch 6, the '
         'part LR treatments left OPEN, raised with Rama on 08-Dec-2026).')
t = once(t, '56 entries so far: A09-01 to A09-36', '61 entries so far: A09-01 to A09-36')
t = once(t, 'the batch-1 to batch-4 entries and A08-01 unchanged.\n',
         'the batch-1 to batch-4 entries and A08-01 unchanged. Batch 6 (part LR) asked the treatments of the 17 part LR ISSUE findings in '
         'five groups and no history question; Rama chose T3 for every group, with no finding-specific exception, so each treatment stays '
         'OPEN and is kept traceable here (A09-57 to A09-61; no earlier entry recorded these questions, so no duplicate); ChatGPT\'s '
         'future-system suggestions for the five groups accepted as Phase 2 inputs; the batch-1 to batch-5 entries unchanged.\n')
rows = ['| %s | %s (treatment, group %s; batch-6 question Q%d) | 08-Dec-2026, batch 6; read-back confirmed | Treatment: OPEN QUESTION '
        '(T3); new-system input: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |'
        % (gr['oi'], ', '.join(gr['ids']), gr['key'], k + 1) for k, gr in enumerate(GROUPS)]
m = re.search(r'\| A09-56 \|[^\n]*\n', t)
t = t[:m.end()] + '\n'.join(rows) + '\n' + t[m.end():]
blocks = []
for k, gr in enumerate(GROUPS):
    lst = ', '.join(gr['ids'])
    extra = (' LR-16\'s ordinary database-error route (the generic exit for a database error, as the `main.py` comment intends) is a MATCH '
             'part and is not treated.' if gr['key'] == 'LR-B' else '')
    blocks.append('\n'.join([
        '', '### %s — Batch 6, group %s: the treatment of %s (%s)' % (gr['oi'], gr['key'], gr['title'][0].lower() + gr['title'][1:], lst),
        '', '| Field | Entry |', '|---|---|',
        '| Issue ID | %s |' % gr['oi'],
        '| Topic | A09 |',
        '| Question or discrepancy | Treatment question (batch 6, group %s, question Q%d): what treatment do the findings %s receive? T1, '
        'agree and carry forward as a Phase 2 input; T2, agree but do not carry forward; T3, leave the treatment OPEN. |' % (gr['key'], k + 1, lst),
        '| Evidence | AUDIT records %s (section 9.3): %s Earlier items: %s (The records as committed at `1d6e62a`.) |'
        % (lst, gr['ev'][0].upper() + gr['ev'][1:], gr['earlier']),
        '| Impact | No result, classification, severity, latent label or MATCH / ISSUE / UNKNOWN / NOT ESTABLISHED count changes on any '
        'treatment; no KNOWN DEFECT is given; the treatment applies to the ISSUE components only. |',
        '| Owner | Rama decides; Claude records. Topic: A09. |',
        '| Raised with Rama | %s |' % RAISED,
        '| Next action | The treatment stays OPEN and is carried into the RECONCILED TOPIC RECORD (step 10) as an unresolved treatment '
        '(Document 05, sections 8, 11.2 and 11.3); it changes only by Rama\'s later decision, recorded in the Decision Register (D-13). |',
        '| Status | Treatment: OPEN QUESTION (Rama chose T3 on 08-Dec-2026). New-system input: AGREED in part (ChatGPT\'s future-system '
        'suggestions, accepted by Rama as a Phase 2 input); OPEN QUESTION in part (their design details, left for Phase 2). Not a V2 design '
        'decision. |',
        '| Resolution | (1) The findings\' results, classifications, severity words and latent labels as in the AUDIT, unchanged; MATCH '
        'and UNKNOWN components not treated. (2) Rama\'s treatment: T3, OPEN; not an agreed treatment.%s (3) Future-system suggestions '
        'accepted by Rama (ChatGPT\'s wording in its batch 6 decision sheet of 08-Dec-2026, Q%d, its line breaks joined into running text; a '
        'Phase 2 input, not a design decision): "%s" Accepted as a Phase 2 input only; %s. |'
        % (extra, k + 1, gr['cons'], LIMITS),
    ]))
t = t.rstrip('\n') + '\n' + '\n'.join(blocks) + '\n'
open(OIR, 'w', encoding='utf-8').write(t)

# ---------------------------------------------------------------- Topic Completion Register
t = open(TCR, encoding='utf-8').read()
t = once(t, 'Batches 6 to 8 remain (24 ISSUE findings pending). |',
         'Batch 6, 08-Dec-2026: the treatments of the 17 ISSUE findings of part LR, in five groups (LR-A to LR-E), all left OPEN by Rama '
         '(T3), with no finding-specific exception, and ChatGPT\'s future-system suggestions for each group accepted as a Phase 2 input; '
         'read-back confirmed by Rama the same day. Batches 7 and 8 remain (7 ISSUE findings pending). |')
t = once(t, 'batch 5: A09-51 to A09-56, the part FL treatments left OPEN).',
         'batch 5: A09-51 to A09-56, the part FL treatments left OPEN; batch 6: A09-57 to A09-61, the part LR treatments left OPEN).')
t = once(t, '| Open issues | A09-01 to A09-56 (', '| Open issues | A09-01 to A09-61 (')
t = once(t, 'Its findings are being raised with Rama in step 8 (batches 1 to 5 recorded). |',
         'Its findings are being raised with Rama in step 8 (batches 1 to 6 recorded). |')
t = once(t, 'reads "batches 1 to 5 recorded"; A09 stays IN PROGRESS. No other entry or topic changed.',
         'reads "batches 1 to 5 recorded"; A09 stays IN PROGRESS. No other entry or topic changed. Hundred-and-eighth version, 2026-12-08: '
         'A09\'s issue discussion, batch 6 of 8 (part LR), recorded: the treatments of the 17 part LR ISSUE findings left OPEN by Rama (T3) on '
         '08-Dec-2026, with ChatGPT\'s future-system suggestions accepted as Phase 2 inputs (Open Issues Register A09-57 to A09-61; Audit '
         'Findings Register, "A09 treatment decisions"); the AUDIT field\'s closing sentence reads "batches 1 to 6 recorded"; A09 stays IN '
         'PROGRESS. No other entry or topic changed.')
open(TCR, 'w', encoding='utf-8').write(t)
print('OK: AFR LR rows 17, pending 7-and-8 rows 7; OIR A09-57..A09-61; TCR updated')
