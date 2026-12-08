"""Batch 7 (part GA) register update for A09 step 8. Working file; never committed (D-17).
Usage: python3 -I build_batch7_registers.py <algocore_repo_root> <chatgpt_decision_guide_txt>
Base: the registers at f7b7ba2. Reads nothing from the legacy clone."""
import re
import sys

ROOT, GUIDE = sys.argv[1], sys.argv[2]
R = ROOT + '/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
AFR = R + 'AUDIT_FINDINGS_REGISTER_2026-11-06.md'
OIR = R + 'OPEN_ISSUES_REGISTER_2026-11-05.md'
TCR = R + 'TOPIC_COMPLETION_REGISTER_2026-11-04.md'

g = open(GUIDE, encoding='utf-8').read()
parts = re.findall(r"CHATGPT'S FUTURE-SYSTEM SUGGESTIONS\n\n(.*?)\n\nYOUR TREATMENT", g, re.S)
assert len(parts) == 3, len(parts)
cons = [' '.join(l.strip() for l in p.strip().split('\n') if l.strip()) for p in parts]

RLIM = ('"This acceptance is for consideration during Phase 2 only. It does not approve any V2 requirement, architecture, design, '
        'implementation instruction or development activity. It does not authorise the Phase 2 transition. It does not mean that any legacy '
        'behaviour or dormant module should be copied, revived or carried forward automatically." and "This acceptance is separate from my '
        'treatment decisions. All five findings remain T3 / OPEN." His acceptance answers no earlier historical, intent or records question')
LIMITS = 'in Rama\'s words: ' + RLIM
RAISED = ('08-Dec-2026 (A09 batch 7), after ChatGPT\'s review of the batch draft and answer sheet (PASS, 08-Dec-2026); Claude\'s neutral '
          'answer sheet and ChatGPT\'s plain-English decision guide with its future-system suggestions (separate, no answer preselected), '
          '08-Dec-2026; Rama answered in the ChatGPT chat on 08-Dec-2026 (T3 for every group, no finding-specific exception; ChatGPT\'s '
          'future-system suggestions accepted as Phase 2 consideration inputs), and ChatGPT relayed his reply to Claude the same day; Claude\'s '
          'read-back was confirmed by Rama in the Claude chat on 08-Dec-2026 ("Confirmed as written"); none of these files kept, D-17.')

GROUPS = [
    dict(key='GA-A', oi='A09-62', ids=['GA-01'], title='The governor\'s pause: how long it lasts',
         ev=('the pause lives only in an in-memory set, so a restart at or after the cutoff (12:00) drops a pause that can no longer be '
             're-created and the strategy trades "however large the loss", against the module\'s "for the rest of the trading day" and the '
             'later D3 ruling (04-Aug-2026) that "the pause should PERSIST" and that the cutoff "should stop doing two jobs" (part (i)); the '
             'interim alert\'s "RE-PAUSES (self-heals)" for a restart before the cutoff holds only if a check runs before the cutoff with the '
             'loss still beyond the threshold (part (ii)); the set is never dated or cleared, so a process kept alive past midnight carries '
             'every pause into the next trading day, against "resets on ... new day" (part (iii)) (GA-01: parts (i) and (ii) no severity '
             'word; part (iii) latent on its start-option route only, no severity word on its stay-up route; its MATCH part, the alert\'s '
             'at-or-after-cutoff branch and the re-derivation before the cutoff, is not treated).'),
         earlier=('the KNOWN DEFECT readings of GA-01 part (i) (A09-22, with A09-Q-09) and part (iii) (A09-12) stay OPEN and are not decided '
                  'or re-asked by this treatment. GA-01\'s notes to A01, A14, A17 and A19 (AUDIT section 10.5) are interface notes, '
                  'unchanged.')),
    dict(key='GA-B', oi='A09-63', ids=['GA-03', 'GA-04'], title='The governor\'s error and input handling, and its concurrency',
         ev=('the handler catches any exception in the two queries, wider than the documented "any DB error", so a non-database exception '
             'also fails open, with one ERROR line per check and no traceback; a malformed quoted `cutoff_time` silently becomes 12:00; no '
             'parameter is bounded (a `loss_multiplier` of 0 pauses on any realised loss, a negative one pauses a strategy still in profit, '
             'NaN and +infinity switch the rule off, -infinity pauses on any losing history; a `lookback_days` of 0 or below, or a cutoff at '
             'or before the global entry start, switches it off); an infinite money value in `trades` would reach the sums; none is in '
             'effect at the committed files (GA-03, latent; with MATCH parts); the class has no lock, so two checks of one strategy at the '
             'same moment can each make the pause and each log the WARNING and send the alert; `is_paused` has no non-test caller; the '
             'comment on the no-pause branch names a "net-positive average" that the losing-dates query cannot produce (GA-04, minor; with '
             'MATCH parts, among them the verdict and the set, the same with or without the race).'),
         earlier=('GA-03 bears on A02 L-11 and L-12 item 3 (A02 batch T1, group G3) and A02 K-72 (MATCH); its engine analogue RE-08 is part '
                  'RE\'s (batch 4, group RE-A, OPEN, A09-46). GA-04\'s notes to A14 and A06 are interface notes. These records stay '
                  'unchanged and are not reopened.')),
    dict(key='GA-C', oi='A09-64', ids=['GA-05', 'GA-06'],
         title='The two modules that are never built: the performance allocator and the shadow engine',
         ev=('the performance allocator is never constructed, while the configuration ("PerformanceAllocator weights applied to sizing"), '
             'the boot print ("x perf_weights"), two dashboard texts, the sizer\'s M-C6 comment and two test docstrings describe it as '
             'running (IC-516\'s allocator side; DEC06 holds the choice "OPEN — Rama\'s call"); its own texts differ from its code (PA2, PA4, '
             'PA5, PA7, PA9, PA10); were it built, it would take the process\'s local date, report a read failure as "no_sufficient_history", '
             'weight a lone sufficient strategy with no win apart from the fallbacks, date times before 05:30 IST to the previous day and '
             'accept any parameters; every sizing call applies a weight of 1.0 (PS-11) (GA-05, minor; with MATCH parts); the shadow engine\'s '
             'own texts against its code ("Only active when mode=LIVE" with no mode test; "simulates fills at the signal trigger price" and '
             '"SL/TGT from strategy config" while every value is the caller\'s), and, were it built, a zero result for a symbol absent from '
             'the end-of-day prices, every direction but "LONG" simulated as a short, a `None` value raising `TypeError`, a failed INSERT '
             'only logged with a later UPDATE that silently changes no row, the UPDATE run under the lock, an active map never pruned and an '
             'unused import; the absent wiring is counted by A03 H-49, A05 XC-06 and A06 EV-10, not again (GA-06, minor at the baseline; '
             'with MATCH parts).'),
         earlier=('A09-Q-14 (A09-27) and A09-Q-03 (A09-16) stay OPEN and are not re-asked. GA-05 bears on A02 K-09 (A02 batch T5, group G1), '
                  'A02 L-12 item 4 (A02 batch T1, group G3) and A03 R-12 (A03 treatment group TG6), and cites part PS\'s PS-11 and PS-01 '
                  '(batch 3, OPEN). GA-06 bears on A03 H-10 (A03 treatment group TG13; its item 3, the `live_status` defaults, counted by '
                  'H-10) and H-49 (A03 treatment group TG7), A05 XC-06 (A05 treatment group TG8) and A06 EV-10 (A06 treatment group TG14); '
                  'the Open Issues Register entries A03-17 and A05-55 stay as recorded. These records stay unchanged and are not reopened.')),
]
for gr, c in zip(GROUPS, cons):
    gr['cons'] = c
GA_GROUP = {i: gr for gr in GROUPS for i in gr['ids']}
assert len(GA_GROUP) == 5


def once(t, old, new):
    assert t.count(old) == 1, (old[:80], t.count(old))
    return t.replace(old, new)


# ---------------------------------------------------------------- Audit Findings Register
t = open(AFR, encoding='utf-8').read()
t = once(t, 'to batch-5 row or UNKNOWN / NOT ESTABLISHED row changed; no entry of A01 to A08 changed.',
         'to batch-5 row or UNKNOWN / NOT ESTABLISHED row changed; no entry of A01 to A08 changed. Fifty-fifth version, 2026-12-08: '
         'A09\'s issue discussion, batch 7 (part GA) recorded under "A09 treatment decisions": Rama chose T3 for the three groups GA-A to '
         'GA-C, so the 5 part GA treatments stay OPEN (Open Issues Register A09-62 to A09-64), with ChatGPT\'s future-system suggestions for '
         'each group accepted as a Phase 2 consideration input, after the read-back Rama confirmed the same day; the 5 GA rows\' "Raised with '
         'Rama" and treatment cells updated (status OPEN QUESTION); the 2 remaining pending ISSUE rows\' treatment cells read "pending (step '
         '8, batch 8)"; no result, classification, severity, latent label, count, batch-2 to batch-6 row or UNKNOWN / NOT ESTABLISHED row '
         'changed; no entry of A01 to A08 changed.')
t = once(t, 'batch 6 (08-Dec-2026) raised the treatments of the 17 part LR ISSUE findings, all left OPEN (T3); every other entry',
         'batch 6 (08-Dec-2026) raised the treatments of the 17 part LR ISSUE findings, all left OPEN (T3); batch 7 (08-Dec-2026) raised '
         'the treatments of the 5 part GA ISSUE findings, all left OPEN (T3); every other entry')
td = ['',
      'Batch 7 of A09\'s issue discussion (part GA, the strategy governor, the performance allocator and the shadow engine), 08-Dec-2026: '
      'Rama answered on 08-Dec-2026 in the ChatGPT chat, on Claude\'s answer sheet (batch 7 draft and answer sheet, ChatGPT PASS the same '
      'day) with ChatGPT\'s plain-English decision guide, which gave ChatGPT\'s future-system suggestions separately and preselected no '
      'answer; ChatGPT relayed his reply to Claude the same day; the record was read back to Rama in the Claude chat on 08-Dec-2026 and '
      'confirmed by him the same day ("Confirmed as written"); none of these files kept, D-17. Rama chose T3 for each of the three groups, '
      'with no finding-specific exception; in his words: "All five ISSUE findings in Batch 7 remain OPEN for treatment. None is AGREED." '
      'Separately, he accepted ChatGPT\'s future-system suggestions for each group, in its decision guide\'s wording, as Phase 2 '
      'consideration inputs only; ' + LIMITS + '. No history, intent, records or scope question was asked; the batch-1 entries that touch '
      'these findings (A09-12, A09-16, A09-22 and A09-27) stay OPEN as recorded, the KNOWN DEFECT readings of GA-01 parts (i) and (iii) '
      'included. GA-02, GA-07 and GA-08 (UNKNOWN / NOT ESTABLISHED) receive no treatment.',
      '']
for k, gr in enumerate(GROUPS):
    td.append('- **Group %s — %s (%d %s: %s).** Rama\'s choice: T3, treatment OPEN (Open Issues Register %s). Earlier items: %s '
              'Future-system suggestions accepted by Rama (ChatGPT\'s wording in its batch 7 decision guide, Q%d, its line breaks joined into '
              'running text; a Phase 2 consideration input, not a design decision): "%s"'
              % (gr['key'], gr['title'], len(gr['ids']), 'finding' if len(gr['ids']) == 1 else 'findings', ', '.join(gr['ids']), gr['oi'],
                 gr['earlier'][0].upper() + gr['earlier'][1:], k + 1, gr['cons']))
m = re.search(r'\n\n### A09 findings', t)
t = t[:m.start()] + '\n'.join(td) + t[m.start():]

lines = t.split('\n')
a09 = next(i for i, l in enumerate(lines) if l.startswith('## A09 '))
done = set()
for i in range(a09, len(lines)):
    mm = re.match(r'\| (GA-\d\d) \|', lines[i])
    if not mm or mm.group(1) not in GA_GROUP:
        continue
    gr = GA_GROUP[mm.group(1)]
    c = lines[i].rsplit(' | ', 3)
    assert c[2] == 'pending (step 8, batches 7 and 8)' and c[3] == 'OPEN QUESTION |', (mm.group(1), c[2], c[3])
    add = '08-Dec-2026, A09 issue discussion batch 7 (treatment decision, group %s); read-back confirmed by Rama on 08-Dec-2026' % gr['key']
    r = c[1].strip()
    if r == 'Not yet raised (A09\'s issue discussion continues)':
        c[1] = add
    else:
        assert r.endswith('; treatment not yet raised'), (mm.group(1), r[-80:])
        c[1] = r[:-len('; treatment not yet raised')] + '; ' + add
    c[2] = 'A09 batch 7, group %s, T3: treatment OPEN (Open Issues Register %s)' % (gr['key'], gr['oi'])
    lines[i] = ' | '.join(c)
    done.add(mm.group(1))
assert done == set(GA_GROUP), set(GA_GROUP) - done
t = '\n'.join(lines)
head, sec = t[:t.index('\n## A09 ')], t[t.index('\n## A09 '):]
assert sec.count('| pending (step 8, batches 7 and 8) |') == 2, sec.count('| pending (step 8, batches 7 and 8) |')
t = head + sec.replace('| pending (step 8, batches 7 and 8) |', '| pending (step 8, batch 8) |')
open(AFR, 'w', encoding='utf-8').write(t)

# ---------------------------------------------------------------- Open Issues Register
t = open(OIR, encoding='utf-8').read()
t = once(t, 'for ChatGPT\'s review; A09-01 to A09-56 and every other entry unchanged.',
         'for ChatGPT\'s review; A09-01 to A09-56 and every other entry unchanged. Sixty-first version, 2026-12-08: A09-62 to A09-64 added '
         '(A09\'s issue discussion, batch 7, part GA: the treatments of the 5 part GA ISSUE findings, in three groups, left OPEN by Rama (T3) '
         'on 08-Dec-2026, no finding-specific exception; ChatGPT\'s future-system suggestions for the three groups accepted by him as Phase 2 '
         'consideration inputs, quoted in each entry; no requirement created), after the read-back Rama confirmed the same day; for '
         'ChatGPT\'s review; A09-01 to A09-61 and every other entry unchanged.')
t = once(t, 'and A09-57 to A09-61 (batch 6, the part LR treatments left OPEN, raised with Rama on 08-Dec-2026).',
         'A09-57 to A09-61 (batch 6, the part LR treatments left OPEN, raised with Rama on 08-Dec-2026) and A09-62 to A09-64 (batch 7, the '
         'part GA treatments left OPEN, raised with Rama on 08-Dec-2026).')
t = once(t, '61 entries so far: A09-01 to A09-36', '64 entries so far: A09-01 to A09-36')
t = once(t, 'the batch-1 to batch-5 entries unchanged.\n',
         'the batch-1 to batch-5 entries unchanged. Batch 7 (part GA) asked the treatments of the 5 part GA ISSUE findings in three groups '
         'and no history question; Rama chose T3 for every group, with no finding-specific exception, so each treatment stays OPEN and is '
         'kept traceable here (A09-62 to A09-64; no earlier entry recorded these questions, so no duplicate); ChatGPT\'s future-system '
         'suggestions for the three groups accepted as Phase 2 consideration inputs; the batch-1 to batch-6 entries unchanged.\n')
rows = ['| %s | %s (treatment, group %s; batch-7 question Q%d) | 08-Dec-2026, batch 7; read-back confirmed | Treatment: OPEN QUESTION '
        '(T3); new-system input: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |'
        % (gr['oi'], ', '.join(gr['ids']), gr['key'], k + 1) for k, gr in enumerate(GROUPS)]
m = re.search(r'\| A09-61 \|[^\n]*\n', t)
t = t[:m.end()] + '\n'.join(rows) + '\n' + t[m.end():]
blocks = []
for k, gr in enumerate(GROUPS):
    lst = ', '.join(gr['ids'])
    extra = ''
    blocks.append('\n'.join([
        '', '### %s — Batch 7, group %s: the treatment of %s (%s)' % (gr['oi'], gr['key'], gr['title'][0].lower() + gr['title'][1:], lst),
        '', '| Field | Entry |', '|---|---|',
        '| Issue ID | %s |' % gr['oi'],
        '| Topic | A09 |',
        '| Question or discrepancy | Treatment question (batch 7, group %s, question Q%d): what treatment do%s %s %s receive? T1, '
        'agree and carry forward as a Phase 2 input; T2, agree but do not carry forward; T3, leave the treatment OPEN. |'
        % (gr['key'], k + 1, 'es' if len(gr['ids']) == 1 else '', 'the finding' if len(gr['ids']) == 1 else 'the findings', lst),
        '| Evidence | AUDIT %s %s (section 10.3): %s Earlier items: %s (The records as committed at `1d6e62a`.) |'
        % ('record' if len(gr['ids']) == 1 else 'records', lst, gr['ev'][0].upper() + gr['ev'][1:], gr['earlier'][0].upper() + gr['earlier'][1:]),
        '| Impact | No result, classification, severity, latent label or MATCH / ISSUE / UNKNOWN / NOT ESTABLISHED count changes on any '
        'treatment; no KNOWN DEFECT is given; the treatment applies to the ISSUE components only. |',
        '| Owner | Rama decides; Claude records. Topic: A09. |',
        '| Raised with Rama | %s |' % RAISED,
        '| Next action | The treatment stays OPEN and is carried into the RECONCILED TOPIC RECORD (step 10) as an unresolved treatment '
        '(Document 05, sections 8, 11.2 and 11.3); it changes only by Rama\'s later decision, recorded in the Decision Register (D-13). |',
        '| Status | Treatment: OPEN QUESTION (Rama chose T3 on 08-Dec-2026). New-system input: AGREED in part (ChatGPT\'s future-system '
        'suggestions, accepted by Rama as a Phase 2 input); OPEN QUESTION in part (their design details, left for Phase 2). Not a V2 design '
        'decision. |',
        '| Resolution | (1) The %s results, classifications, severity words and latent labels as in the AUDIT, unchanged; MATCH '
        'and UNKNOWN components not treated. (2) Rama\'s treatment: T3, OPEN; not an agreed treatment.%s (3) Future-system suggestions '
        'accepted by Rama (ChatGPT\'s wording in its batch 7 decision guide of 08-Dec-2026, Q%d, its line breaks joined into running text; a '
        'Phase 2 consideration input, not a design decision): "%s" Accepted as a Phase 2 consideration input only; %s. |'
        % ('finding\'s' if len(gr['ids']) == 1 else 'findings\'', extra, k + 1, gr['cons'], LIMITS),
    ]))
t = t.rstrip('\n') + '\n' + '\n'.join(blocks) + '\n'
open(OIR, 'w', encoding='utf-8').write(t)

# ---------------------------------------------------------------- Topic Completion Register
t = open(TCR, encoding='utf-8').read()
t = once(t, 'Batches 7 and 8 remain (7 ISSUE findings pending). |',
         'Batch 7, 08-Dec-2026: the treatments of the 5 ISSUE findings of part GA, in three groups (GA-A to GA-C), all left OPEN by Rama '
         '(T3), with no finding-specific exception, and ChatGPT\'s future-system suggestions for each group accepted as a Phase 2 '
         'consideration input; read-back confirmed by Rama the same day. Batch 8 remains (2 ISSUE findings pending). |')
t = once(t, 'batch 6: A09-57 to A09-61, the part LR treatments left OPEN).',
         'batch 6: A09-57 to A09-61, the part LR treatments left OPEN; batch 7: A09-62 to A09-64, the part GA treatments left OPEN).')
t = once(t, '| Open issues | A09-01 to A09-61 (', '| Open issues | A09-01 to A09-64 (')
t = once(t, 'Its findings are being raised with Rama in step 8 (batches 1 to 6 recorded). |',
         'Its findings are being raised with Rama in step 8 (batches 1 to 7 recorded). |')
t = once(t, 'reads "batches 1 to 6 recorded"; A09 stays IN PROGRESS. No other entry or topic changed.',
         'reads "batches 1 to 6 recorded"; A09 stays IN PROGRESS. No other entry or topic changed. Hundred-and-ninth version, 2026-12-08: '
         'A09\'s issue discussion, batch 7 of 8 (part GA), recorded: the treatments of the 5 part GA ISSUE findings left OPEN by Rama (T3) on '
         '08-Dec-2026, with ChatGPT\'s future-system suggestions accepted as Phase 2 consideration inputs (Open Issues Register A09-62 to '
         'A09-64; Audit Findings Register, "A09 treatment decisions"); the AUDIT field\'s closing sentence reads "batches 1 to 7 recorded"; '
         'A09 stays IN PROGRESS. No other entry or topic changed.')
open(TCR, 'w', encoding='utf-8').write(t)
print('OK: AFR GA rows 5, pending batch-8 rows 2; OIR A09-62..A09-64; TCR updated')
