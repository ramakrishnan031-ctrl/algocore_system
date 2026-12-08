"""Batch 8 (part XC) register update for A09 step 8. Working file; never committed (D-17).
Usage: python3 -I build_batch8_registers.py <algocore_repo_root> <chatgpt_decision_guide_txt> <rama_reply_txt>
Base: the registers at 3ab778c. Reads nothing from the legacy clone."""
import re
import sys

ROOT, GUIDE, REPLY = sys.argv[1], sys.argv[2], sys.argv[3]
R = ROOT + '/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
AFR = R + 'AUDIT_FINDINGS_REGISTER_2026-11-06.md'
OIR = R + 'OPEN_ISSUES_REGISTER_2026-11-05.md'
TCR = R + 'TOPIC_COMPLETION_REGISTER_2026-11-04.md'


def join(b):
    return ' '.join(l.strip() for l in b.strip().split('\n') if l.strip())


g = open(GUIDE, encoding='utf-8').read()
parts = re.findall(r"CHATGPT'S FUTURE-SYSTEM SUGGESTION FOR XC-[AB]\n\(Separate from T1/T2/T3\)\n\n(.*?)\n\nYOUR RESPONSE TO CHATGPT'S "
                   r"XC-[AB] SUGGESTION", g, re.S)
assert len(parts) == 2, len(parts)
cons = [join(p) for p in parts]
rp = open(REPLY, encoding='utf-8').read()
lim = join(re.search(r'3\. IMPORTANT LIMITS ON THESE ACCEPTANCES\n\n(.*?)\n\n4\. EXPECTED', rp, re.S).group(1))
assert lim.startswith('Both suggestions are accepted only as inputs') and lim.endswith('stated above.'), lim[-60:]

LIMITS = 'in Rama\'s words (his section 3, its bullet points joined into running text): "' + lim + '"'
RAISED = ('08-Dec-2026 (A09 batch 8), after ChatGPT\'s review of the batch draft and answer sheet (PASS with one clarification, then '
          'Revision 1, PASS, 08-Dec-2026); Claude\'s neutral answer sheet and ChatGPT\'s plain-English decision guide with its future-system '
          'suggestions (separate, no answer preselected), 08-Dec-2026; Rama answered in the ChatGPT chat on 08-Dec-2026 (T3 for both groups, '
          'no exception or qualification; ChatGPT\'s future-system suggestions accepted without amendment as Phase 2 consideration inputs), '
          'and ChatGPT relayed his reply to Claude the same day; Claude\'s read-back (ChatGPT PASS) was confirmed by Rama in the Claude chat '
          'on 08-Dec-2026 ("Confirmed as written"); none of these files kept, D-17.')

GROUPS = [
    dict(key='XC-A', oi='A09-65', ids=['XC-01'], title='A deleted strategy-file line silently takes the code\'s default',
         ev=('A09\'s readers take whatever the loader supplies, so a line deleted from a strategy file would silently give an entry at the '
             'trigger (`entry_offset_pct` 0.0: LONG trigger 100 gives 100.0 instead of 99.9), a target and a fill-time ratio of 2.0 instead '
             'of 1.5 (`tgt_risk_reward`: LONG trigger 100, `sl_pct` 0.01, target 101.898 instead of 101.3985) or a cap of 2 instead of 3 on a '
             'gap strategy (`max_concurrent_positions`), with no report from the loader, the processor or the placer, against LOCKED S5\'s '
             '"No reliance on Pydantic defaults for absent keys" and the schema\'s own "YAMLs must include all of them", with CL3 and the '
             '"No Silent Fallbacks" standard; every ISSUE route needs a strategy file other than the committed ones (XC-01, latent; its MATCH '
             'parts, a deleted `sl_pct` and a misspelt field stopping the load, the other differing defaults changing nothing at the '
             'committed methods and windows and the readers\' own fallbacks not reached, are not treated; part (2), '
             '`risk.price_drift_threshold`, records no A09-side finding and is not treated; its KNOWN DEFECT test, none given on either '
             'reading, is not decided by a treatment).'),
         earlier=('XC-01 is A09\'s side of A02 T-08 (treatment decided with A02-02: AGREED in part, OPEN QUESTION in part, the design '
                  'details; A02-02\'s history OPEN, not re-asked); it bears on A02 L-04 (A02 batch T1, group G2), L-11 (A02 batch T1, group '
                  'G3) and K-08 (A02 batch T5, group G1), all AGREED, and A02 L-42 (MATCH); part RE\'s RE-08 part (1), the same mechanism for '
                  'the `risk` switch, stays OPEN (batch 4, group RE-A, A09-46). XC-01\'s notes to A02, A10 and A01 (AUDIT section 11.5) are '
                  'interface notes. These records stay unchanged and are not reopened.')),
    dict(key='XC-B', oi='A09-66', ids=['XC-02'], title='The legacy architecture document\'s account of A09\'s components',
         ev=('the architecture document places three of the risk engine\'s checks (sector exposure, consecutive losses, position limits) in '
             'the screening layer\'s step executor and the sizer\'s lot-size and minimum-quantity rules in the secondary screener\'s '
             '"post-sizing validation", while at the baseline those checks run after sizing inside `portfolio_lock` and the sizer applies the '
             'lot and minimum rules itself; its capital layer names neither the sizer nor the risk engine (context, not counted); no code '
             'reads either document, which is kept unchanged (Document 08, section 9) (XC-02, minor, documentation; its MATCH part, the tier '
             'measurement note\'s account of the sizer\'s tier steps and the fund manager\'s line, is not treated).'),
         earlier=('A07 XS-08 counts the same document\'s account of A07\'s components (A07 batch 6, T1, AGREED); A06 CD-32, counted in A06 '
                  'XA-03 (A06 treatment group TG16, AGREED), covers the processor\'s part. These records stay unchanged and are not '
                  'reopened.')),
]
for gr, c in zip(GROUPS, cons):
    gr['cons'] = c
XC_GROUP = {i: gr for gr in GROUPS for i in gr['ids']}
assert len(XC_GROUP) == 2


def once(t, old, new):
    assert t.count(old) == 1, (old[:80], t.count(old))
    return t.replace(old, new)


# ---------------------------------------------------------------- Audit Findings Register
t = open(AFR, encoding='utf-8').read()
t = once(t, 'to batch-6 row or UNKNOWN / NOT ESTABLISHED row changed; no entry of A01 to A08 changed.',
         'to batch-6 row or UNKNOWN / NOT ESTABLISHED row changed; no entry of A01 to A08 changed. Fifty-sixth version, 2026-12-08: '
         'A09\'s issue discussion, batch 8 (part XC), the last batch, recorded under "A09 treatment decisions": Rama chose T3 for the two '
         'groups XC-A and XC-B, so the 2 part XC treatments stay OPEN (Open Issues Register A09-65 and A09-66), with ChatGPT\'s future-system '
         'suggestion for each group accepted without amendment as a Phase 2 consideration input, after the read-back Rama confirmed the same '
         'day; the XC-01 and XC-02 rows\' "Raised with Rama" and treatment cells updated (status OPEN QUESTION); no pending treatment cell '
         'remains; the A09 "How this section is built" clause now states that batches 2 to 8 raised the treatments of all 80 ISSUE '
         'findings, that batch 1 also raised questions on six UNKNOWN / NOT ESTABLISHED records and that 13 have not been raised (it '
         'previously read "every other entry is not yet raised", which did not fit those six); no result, classification, severity, latent label, count, batch-1 to batch-7 row or UNKNOWN / NOT ESTABLISHED row '
         'changed; no entry of A01 to A08 changed.')
t = once(t, 'batch 7 (08-Dec-2026) raised the treatments of the 5 part GA ISSUE findings, all left OPEN (T3); every other entry is not yet '
         'raised; UNKNOWN / NOT ESTABLISHED items receive no treatment.',
         'batch 7 (08-Dec-2026) raised the treatments of the 5 part GA ISSUE findings, all left OPEN (T3); batch 8 (08-Dec-2026) raised '
         'the treatments of the 2 part XC ISSUE findings, both left OPEN (T3). Batches 2 to 8 raised the treatments of all 80 ISSUE '
         'findings; batch 1 also raised questions on six UNKNOWN / NOT ESTABLISHED records (PS-08, PS-13, PS-14, FL-20, GA-02 and GA-07), '
         'answered OPEN. The remaining 13 UNKNOWN / NOT ESTABLISHED entries have not been raised; no UNKNOWN / NOT ESTABLISHED entry '
         'receives a treatment.')
td = ['',
      'Batch 8 of A09\'s issue discussion (part XC, configuration, wiring and cross-topic items; the last batch), 08-Dec-2026: Rama answered '
      'on 08-Dec-2026 in the ChatGPT chat, on Claude\'s answer sheet (batch 8 draft, Revision 1, and answer sheet, ChatGPT PASS the same '
      'day) with ChatGPT\'s plain-English decision guide, which gave ChatGPT\'s future-system suggestions separately and preselected no '
      'answer; ChatGPT relayed his reply to Claude the same day; the record was read back to Rama in the Claude chat on 08-Dec-2026 '
      '(ChatGPT PASS) and confirmed by him the same day ("Confirmed as written"); none of these files kept, D-17. Rama chose T3 for both '
      'groups; in his words: "There are no exceptions or qualifications to these two answers." Separately, he accepted ChatGPT\'s '
      'future-system suggestion for each group, complete and without amendment, in its decision guide\'s wording, as a Phase 2 '
      'consideration input only; ' + LIMITS + '. No history, intent, records or scope question was asked; A02-02 (A02\'s; history OPEN) '
      'stays as recorded and no batch-1 entry concerns XC-01 or XC-02. XC-03 (UNKNOWN / NOT ESTABLISHED) receives no treatment. With this '
      'batch the treatment of every A09 ISSUE finding has been raised with Rama.',
      '']
for k, gr in enumerate(GROUPS):
    td.append('- **Group %s — %s (1 finding: %s).** Rama\'s choice: T3, treatment OPEN (Open Issues Register %s). Earlier items: %s '
              'Future-system suggestion accepted by Rama without amendment (ChatGPT\'s wording in its batch 8 decision guide, question %d, '
              'complete, its line breaks and numbered points joined into running text; a Phase 2 consideration input, not a design '
              'decision): "%s"'
              % (gr['key'], gr['title'], gr['ids'][0], gr['oi'], gr['earlier'], k + 1, gr['cons']))
m = re.search(r'\n\n### A09 findings', t)
t = t[:m.start()] + '\n'.join(td) + t[m.start():]

lines = t.split('\n')
a09 = next(i for i, l in enumerate(lines) if l.startswith('## A09 '))
done = set()
for i in range(a09, len(lines)):
    mm = re.match(r'\| (XC-\d\d) \|', lines[i])
    if not mm or mm.group(1) not in XC_GROUP:
        continue
    gr = XC_GROUP[mm.group(1)]
    c = lines[i].rsplit(' | ', 3)
    assert c[2] == 'pending (step 8, batch 8)' and c[3] == 'OPEN QUESTION |', (mm.group(1), c[2], c[3])
    assert c[1].strip() == 'Not yet raised (A09\'s issue discussion continues)', (mm.group(1), c[1][-80:])
    c[1] = '08-Dec-2026, A09 issue discussion batch 8 (treatment decision, group %s); read-back confirmed by Rama on 08-Dec-2026' % gr['key']
    c[2] = 'A09 batch 8, group %s, T3: treatment OPEN (Open Issues Register %s)' % (gr['key'], gr['oi'])
    lines[i] = ' | '.join(c)
    done.add(mm.group(1))
assert done == set(XC_GROUP), set(XC_GROUP) - done
t = '\n'.join(lines)
sec = t[t.index('\n## A09 '):]
assert sec.count('| pending (step 8') == 0, sec.count('| pending (step 8')
assert sec.count('Not yet raised (A09') == 13, sec.count('Not yet raised (A09')  # 13 UNKNOWN / NOT ESTABLISHED rows, unchanged (flagged)
open(AFR, 'w', encoding='utf-8').write(t)

# ---------------------------------------------------------------- Open Issues Register
t = open(OIR, encoding='utf-8').read()
t = once(t, 'ChatGPT\'s review; A09-01 to A09-61 and every other entry unchanged.',
         'ChatGPT\'s review; A09-01 to A09-61 and every other entry unchanged. Sixty-second version, 2026-12-08: A09-65 and A09-66 added '
         '(A09\'s issue discussion, batch 8, part XC, the last batch: the treatments of the 2 part XC ISSUE findings, in two groups, left OPEN '
         'by Rama (T3) on 08-Dec-2026, no exception or qualification; ChatGPT\'s future-system suggestion for each group accepted by him '
         'without amendment as a Phase 2 consideration input, quoted in each entry; no requirement created), after the read-back Rama '
         'confirmed the same day; for ChatGPT\'s review; A09-01 to A09-64 and every other entry unchanged.')
t = once(t, 'and A09-62 to A09-64 (batch 7, the part GA treatments left OPEN, raised with Rama on 08-Dec-2026).',
         'A09-62 to A09-64 (batch 7, the part GA treatments left OPEN, raised with Rama on 08-Dec-2026) and A09-65 and A09-66 (batch 8, the '
         'part XC treatments left OPEN, raised with Rama on 08-Dec-2026).')
t = once(t, '64 entries so far: A09-01 to A09-36', '66 entries so far: A09-01 to A09-36')
t = once(t, 'the batch-1 to batch-6 entries unchanged.\n',
         'the batch-1 to batch-6 entries unchanged. Batch 8 (part XC), the last batch, asked the treatments of the 2 part XC ISSUE findings '
         'in two groups and no history question; Rama chose T3 for both, with no exception or qualification, so each treatment stays OPEN '
         'and is kept traceable here (A09-65 and A09-66; no earlier entry recorded these questions, so no duplicate); ChatGPT\'s '
         'future-system suggestions for the two groups accepted without amendment as Phase 2 consideration inputs; the batch-1 to batch-7 '
         'entries unchanged.\n')
rows = ['| %s | %s (treatment, group %s; batch-8 question %d) | 08-Dec-2026, batch 8; read-back confirmed | Treatment: OPEN QUESTION '
        '(T3); new-system input: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |'
        % (gr['oi'], gr['ids'][0], gr['key'], k + 1) for k, gr in enumerate(GROUPS)]
m = re.search(r'\| A09-64 \|[^\n]*\n', t)
t = t[:m.end()] + '\n'.join(rows) + '\n' + t[m.end():]
blocks = []
for k, gr in enumerate(GROUPS):
    fid = gr['ids'][0]
    blocks.append('\n'.join([
        '', '### %s — Batch 8, group %s: the treatment of %s (%s)' % (gr['oi'], gr['key'], fid, gr['title'][0].lower() + gr['title'][1:]),
        '', '| Field | Entry |', '|---|---|',
        '| Issue ID | %s |' % gr['oi'],
        '| Topic | A09 |',
        '| Question or discrepancy | Treatment question (batch 8, group %s, question %d): what treatment does the finding %s receive? T1, '
        'agree and carry forward as a Phase 2 input; T2, agree but do not carry forward; T3, leave the treatment OPEN. |'
        % (gr['key'], k + 1, fid),
        '| Evidence | AUDIT record %s (section 11.3): %s Earlier items: %s (The record as committed at `1d6e62a`.) |'
        % (fid, gr['ev'][0].upper() + gr['ev'][1:], gr['earlier']),
        '| Impact | No result, classification, severity, latent label or MATCH / ISSUE / UNKNOWN / NOT ESTABLISHED count changes on any '
        'treatment; no KNOWN DEFECT is given; the treatment applies to the ISSUE components only. |',
        '| Owner | Rama decides; Claude records. Topic: A09. |',
        '| Raised with Rama | %s |' % RAISED,
        '| Next action | The treatment stays OPEN and is carried into the RECONCILED TOPIC RECORD (step 10) as an unresolved treatment '
        '(Document 05, sections 8, 11.2 and 11.3); it changes only by Rama\'s later decision, recorded in the Decision Register (D-13). |',
        '| Status | Treatment: OPEN QUESTION (Rama chose T3 on 08-Dec-2026). New-system input: AGREED in part (ChatGPT\'s future-system '
        'suggestion, accepted by Rama as a Phase 2 consideration input); OPEN QUESTION in part (its design details, left for Phase 2). Not a '
        'V2 design decision. |',
        '| Resolution | (1) The finding\'s result, classification, severity word and latent label as in the AUDIT, unchanged; MATCH '
        'components not treated. (2) Rama\'s treatment: T3, OPEN; not an agreed treatment. (3) Future-system suggestion accepted by Rama '
        'without amendment (ChatGPT\'s wording in its batch 8 decision guide of 08-Dec-2026, question %d, complete, its line breaks and '
        'numbered points joined into running text; a Phase 2 consideration input, not a design decision): "%s" Accepted as a Phase 2 '
        'consideration input only; %s. |' % (k + 1, gr['cons'], LIMITS),
    ]))
t = t.rstrip('\n') + '\n' + '\n'.join(blocks) + '\n'
open(OIR, 'w', encoding='utf-8').write(t)

# ---------------------------------------------------------------- Topic Completion Register
t = open(TCR, encoding='utf-8').read()
t = once(t, 'Batch 8 remains (2 ISSUE findings pending). |',
         'Batch 8, 08-Dec-2026: the treatments of the 2 ISSUE findings of part XC, in two groups (XC-A and XC-B), both left OPEN by Rama (T3), '
         'with no exception or qualification, and ChatGPT\'s future-system suggestion for each group accepted without amendment as a Phase 2 '
         'consideration input; read-back confirmed by Rama the same day. All eight batches recorded: the treatment of every A09 ISSUE '
         'finding has been raised with Rama. |')
t = once(t, 'batch 7: A09-62 to A09-64, the part GA treatments left OPEN).',
         'batch 7: A09-62 to A09-64, the part GA treatments left OPEN; batch 8: A09-65 and A09-66, the part XC treatments left OPEN).')
t = once(t, '| Open issues | A09-01 to A09-64 (', '| Open issues | A09-01 to A09-66 (')
t = once(t, 'Its findings are being raised with Rama in step 8 (batches 1 to 7 recorded). |',
         'The treatments of its 80 ISSUE findings were raised with Rama in step 8 (batches 2 to 8 recorded). |')
t = once(t, 'reads "batches 1 to 7 recorded"; A09 stays IN PROGRESS. No other entry or topic changed.',
         'reads "batches 1 to 7 recorded"; A09 stays IN PROGRESS. No other entry or topic changed. Hundred-and-tenth version, 2026-12-08: '
         'A09\'s issue discussion, batch 8 of 8 (part XC), recorded: the treatments of the 2 part XC ISSUE findings left OPEN by Rama (T3) on '
         '08-Dec-2026, with ChatGPT\'s future-system suggestions accepted without amendment as Phase 2 consideration inputs (Open Issues '
         'Register A09-65 and A09-66; Audit Findings Register, "A09 treatment decisions"); all eight batches recorded (batch 1, the contested '
         'KNOWN DEFECT readings and the intent and records questions; batches 2 to 8, the treatments of the 80 ISSUE findings); the AUDIT '
         'field\'s closing sentence reads "The treatments of its 80 ISSUE findings were raised with Rama in step 8 (batches 2 to 8 '
         'recorded)."; A09 stays IN PROGRESS; the RECONCILED TOPIC RECORD is not started. No other '
         'entry or topic changed.')
open(TCR, 'w', encoding='utf-8').write(t)
print('OK: AFR XC rows 2, no pending row left; OIR A09-65, A09-66; TCR updated')
