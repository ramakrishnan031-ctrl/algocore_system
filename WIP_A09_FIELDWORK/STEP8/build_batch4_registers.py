"""Batch 4 (part RE) register update for A09 step 8. Working file; never committed (D-17).
Usage: python3 -I build_batch4_registers.py <algocore_repo_root> <chatgpt_decision_guide_txt>
Base: the registers at 0ef8d96. Reads nothing from the legacy clone."""
import re
import sys

ROOT, GUIDE = sys.argv[1], sys.argv[2]
R = ROOT + '/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
AFR = R + 'AUDIT_FINDINGS_REGISTER_2026-11-06.md'
OIR = R + 'OPEN_ISSUES_REGISTER_2026-11-05.md'
TCR = R + 'TOPIC_COMPLETION_REGISTER_2026-11-04.md'

g = open(GUIDE, encoding='utf-8').read()
parts = re.findall(r"CHATGPT'S FUTURE-SYSTEM CONSIDERATION\n(.*?)\nYOUR TREATMENT", g, re.S)
assert len(parts) == 5, len(parts)
cons = [' '.join(l.strip() for l in p.strip().split('\n') if l.strip()) for p in parts]

RLIM = ('"These accepted suggestions are Phase 2 investigation/design inputs ONLY. They are not approved V2 requirements, final '
        'architecture decisions, implementation instructions or permission to begin Phase 2. Their detailed treatment must be assessed '
        'and decided through the approved Phase 2 process." He also stated that his acceptance of ChatGPT\'s suggestions does not change '
        'his T3 answers')
LIMITS = 'in Rama\'s words: ' + RLIM
RAISED = ('07-Dec-2026 (A09 batch 4), after ChatGPT\'s reviews of the batch draft and answer sheet (first version, PASS with minor '
          'clarifications to the sheet; Revision 1, PASS with one final Q3 clarification, made the same day; final check PASS, '
          '07-Dec-2026); Claude\'s neutral answer sheet and ChatGPT\'s plain-English decision guide with its future-system suggestions '
          '(separate, no answer preselected), 07-Dec-2026; Rama answered in the ChatGPT chat on 07-Dec-2026 (T3 for every group; '
          'ChatGPT\'s future-system suggestions accepted as Phase 2 inputs), and ChatGPT relayed his reply to Claude the same day; Claude\'s '
          'read-back was confirmed by Rama in the Claude chat on 07-Dec-2026 ("Confirmed as written"); none of these files kept, D-17.')

GROUPS = [
    dict(key='RE-A', oi='A09-46', q='Q1', ids=['RE-01', 'RE-08'], title='The engine\'s texts, silent defaults and unchecked inputs',
         ev=('code-carried descriptions of the engine and the two rules that their code does not match (RE2\'s `risk_amount`, RE3\'s '
             'constructor, RE4\'s signature, "takes NO defaults", "stateless", "No side effects", check 4\'s and check 7\'s headers, M17\'s '
             'snapshot and log claims, the rule\'s "COMPLETED" label, check 10\'s reason, RUL\'s "gate 2 unreachable", and others); no effect '
             'on behaviour at the committed values; a reader would be misled (RE-01, minor, with MATCH parts; point 17 without a severity '
             'word); a deleted switch key loads its schema default silently (the symbol-direction rule off, against the committed `true`), '
             'a mode string other than the two exact ones is coerced to "observe" with no log, an absent `count_live_reservations` gives 0 '
             'with no log while the sector hardening degrades "LOUDLY", and the per-strategy cap has no validator; none in effect at the '
             'committed files (RE-08, latent, with MATCH parts).'),
         earlier=('RE-08 is A09\'s side of A02 L-42 and bears on A02 L-11 (A02 batch T1, group G3); these records stay unchanged and are '
                  'not reopened.')),
    dict(key='RE-B', oi='A09-47', q='Q2', ids=['RE-02', 'RE-11'], title='Which positions the caps count: the two books and the "active" set',
         ev=('an intraday entry counts every position, reservation and entry of both books against the global caps, while a delivery '
             'entry sees only its own delivery caps, so 5 to 8 positions can be open and 10 to 15 entries made in a day by arrival order; '
             'the sources conflict (a "PORTFOLIO-wide cap"; q6\'s per-pipeline model with "The one DEFERRED gap"; the engine\'s '
             '"INTENTIONAL asymmetric coupling") and the code resolves them toward the last; no check keeps a delivery cap tighter than its '
             'twin (RE-02, not established; with MATCH parts and a latent part); an EXITING trade is in no reservation term and outside the '
             '"active" set, so check 4, check 8, checks 9 and 10 and the per-strategy cap do not count it while check 5 and the '
             'symbol-direction rule do, against the "no overlap and no gap" partition; a PENDING trade\'s reservation depends on its route '
             '(RE-11, not established; with a MATCH part).'),
         earlier=('RE-02\'s intent question and KNOWN DEFECT reading, A09-19 (A09-Q-07), and its cap value, A09-35 (ISB-R4 (a)), stay OPEN '
                  'and are not re-asked. RE-11 is A09\'s side of A03 P-07 (A03 treatment group TG5); A03-32\'s history stays OPEN and is '
                  'not re-asked. These records stay unchanged and are not reopened.')),
    dict(key='RE-C', oi='A09-48', q='Q3', ids=['RE-03', 'RE-04', 'RE-15', 'RE-28'],
         title='Entries in flight: what the caps and the per-symbol checks can see',
         ev=('the delivery branches of checks 4 and 5 read database rows only, with no live-reservation term and an inner join on the ENTRY '
             'order row written after the broker answers, so two delivery entries admitted close together can both pass a delivery cap; '
             'FIX-185 and Bug B closed this window for the intraday branches only (RE-03, not established); the per-symbol checks inside '
             'the lock read trade rows only, so a same-symbol entry that has reserved but not yet written its trade row is invisible to them '
             'if it reaches the lock; whether such entries can reach the lock is A06\'s to establish (RE-04, not established; its UNKNOWN '
             'part untreated); check 4\'s legacy total counts an entry twice while it is being placed, so the candidate for the final slot, '
             'which FIX-181 admits, is refused during another entry\'s placement (RE-15, not established); the composite figures of checks '
             '4, 5 and 8 and of the H-7 cap take the maximum of the database floor and the composite, so a reservation-less PENDING_FILL '
             'row and an unplaced reservation present at once are counted only once between them, against the "no overlap and no gap" '
             'partitions; the case arises at the committed values (RE-28, no severity word; with MATCH parts).'),
         earlier=('The KNOWN DEFECT readings of RE-03 (A09-04), RE-04 (A09-05), RE-15 (A09-06) and RE-28 (A09-07) stay OPEN and are not '
                  'decided by this treatment. RE-03 bears on A03 P-22, and RE-28 on A03 P-13 (UNKNOWN / NOT ESTABLISHED, no treatment) and '
                  'A03-33 (d) (OPEN); RE-04 is A09\'s side of A07 RP-14 and A06 EV-11 (A06 treatment group TG6) and cites A04 PR-10 (A04 '
                  'treatment group TG25) as context. These records stay unchanged and are not reopened.')),
    dict(key='RE-D', oi='A09-49', q='Q4', ids=['RE-06', 'RE-07'], title='The capital and sector checks\' margin bases',
         ev=('check 3 (CAPITAL) passes an entry whose bucket covers the sizer\'s margin but not the margin plus the 5 % SL-M buffer that the '
             'reservation in the same lock needs, so such an entry is refused as `RESERVE_FAILED` after checks 4 to 10 have run, not as '
             '`REJECTED_CAPITAL` (RE-06, no admission effect; with a MATCH part); check 8\'s sector figure sums margins in two rupee bases '
             '(live reservations with the 5 % buffer, trade rows and the candidate without it), its observe-mode WARNING sets a figure '
             'without reservations beside one with them, and at the committed sizing the 0.40 threshold can be crossed only with nearly '
             'every slot in one sector (RE-07, minor; with MATCH parts and a latent part).'),
         earlier=('A09-21 (A09-Q-08, second part; RE-07) and A09-20 (RE-23, the mode, a MATCH) stay OPEN and are not re-asked; RE-07 is '
                  'A09\'s side of A03 P-24; RE-06 relates to part PS\'s PS-09 (batch 3, A09-44, OPEN) and part FL\'s buffer (A09-25). These '
                  'records stay unchanged and are not reopened.')),
    dict(key='RE-E', oi='A09-50', q='Q5', ids=['RE-10'], title='The symbol-direction rule against Ruling 2',
         ev=('the rule, on at the committed files, scoped per book and to the IST date of the entry\'s creation, refuses a same-direction '
             're-entry in the same book for the rest of that IST date after the symbol is flat, which Ruling 2 as the legacy documents '
             'attribute it ("immediately becomes eligible again for every pipeline") contradicts; the legacy sources conflict on the rule\'s '
             'state and the code keeps it on (RE-10, not established; with MATCH parts).'),
         earlier=('RE-10 is A09\'s side of A06 ET-05 (A06 treatment group TG12), whose intended rule stays OPEN as A06 records it and is not '
                  'answered or changed by this record; A03-33 (b) stays as recorded. These records stay unchanged and are not reopened.')),

]
for gr, c in zip(GROUPS, cons):
    gr['cons'] = c
RE_GROUP = {i: gr for gr in GROUPS for i in gr['ids']}
assert len(RE_GROUP) == 11


def once(t, old, new):
    assert t.count(old) == 1, (old[:80], t.count(old))
    return t.replace(old, new)


def nf(gr):
    n = len(gr['ids'])
    return '%d finding%s' % (n, '' if n == 1 else 's')


# ---------------------------------------------------------------- Audit Findings Register
t = open(AFR, encoding='utf-8').read()
t = once(t, 'batch-2 row or UNKNOWN / NOT ESTABLISHED row changed; no entry of A01 to A08 changed.',
         'batch-2 row or UNKNOWN / NOT ESTABLISHED row changed; no entry of A01 to A08 changed. Fifty-second version, 2026-12-07: A09\'s '
         'issue discussion, batch 4 (part RE) recorded under "A09 treatment decisions": Rama chose T3 for the five groups RE-A to RE-E, so '
         'the 11 part RE treatments stay OPEN (Open Issues Register A09-46 to A09-50), with ChatGPT\'s future-system suggestion for each '
         'group accepted as a Phase 2 input, after the read-back Rama confirmed the same day; the 11 RE rows\' "Raised with Rama" and '
         'treatment cells updated (status OPEN QUESTION); the other 43 pending ISSUE rows\' treatment cells read "pending (step 8, batches '
         '5 to 8)"; no result, classification, severity, latent label, count, batch-2 or batch-3 row or UNKNOWN / NOT ESTABLISHED row '
         'changed; no entry of A01 to A08 changed.')
t = once(t, 'batch 3 (07-Dec-2026) raised the treatments of the 11 part PS ISSUE findings, all left OPEN (T3); every other entry',
         'batch 3 (07-Dec-2026) raised the treatments of the 11 part PS ISSUE findings, all left OPEN (T3); batch 4 (07-Dec-2026) raised '
         'the treatments of the 11 part RE ISSUE findings, all left OPEN (T3); every other entry')
td = ['',
      'Batch 4 of A09\'s issue discussion (part RE, the risk engine and its rules), 07-Dec-2026: Rama answered on 07-Dec-2026 in the '
      'ChatGPT chat, on Claude\'s answer sheet (batch 4 draft Revision 1 and the sheet with four clarifications and one final Q3 '
      'clarification, ChatGPT PASS; the first draft passed with minor clarifications to the sheet the same day) with ChatGPT\'s '
      'plain-English decision guide, which gave ChatGPT\'s future-system suggestions separately and preselected no answer; ChatGPT relayed '
      'his reply to Claude the same day; the record was read back to Rama in the Claude chat on 07-Dec-2026 and confirmed by him the same '
      'day ("Confirmed as written"); none of these files kept, D-17. Rama chose T3 for each of the five groups; in his words: "All 11 '
      'findings therefore remain OPEN for treatment. None is recorded as T1 or T2. No finding is closed or removed from the audit." '
      'Separately, he accepted ChatGPT\'s future-system suggestion for each group, in its decision guide\'s wording, as a Phase 2 input '
      'only; ' + LIMITS + '. No history, intent or records question was asked; the batch-1 entries that touch these findings (A09-04 to '
      'A09-07, A09-19 to A09-21 and A09-35) stay OPEN as recorded; A06\'s open question on the intended same-direction re-entry rule (A06 '
      'ET-05) is not answered or changed. RE-05, RE-09, RE-12, RE-13 and RE-14 (UNKNOWN / NOT ESTABLISHED) receive no treatment.',
      '']
for gr in GROUPS:
    td.append('- **Group %s — %s (%s: %s).** Rama\'s choice: T3, treatment OPEN (Open Issues Register %s). Earlier items: %s '
              'Future-system suggestion accepted by Rama (ChatGPT\'s wording in its batch 4 decision guide, %s, its line breaks and bullet '
              'points joined into running text; a Phase 2 input, not a design decision): "%s"'
              % (gr['key'], gr['title'], nf(gr), ', '.join(gr['ids']), gr['oi'], gr['earlier'], gr['q'], gr['cons']))
m = re.search(r'\n\n### A09 findings', t)
t = t[:m.start()] + '\n'.join(td) + t[m.start():]

lines = t.split('\n')
a09 = next(i for i, l in enumerate(lines) if l.startswith('## A09 '))
done = set()
for i in range(a09, len(lines)):
    mm = re.match(r'\| (RE-\d\d) \|', lines[i])
    if not mm or mm.group(1) not in RE_GROUP:
        continue
    gr = RE_GROUP[mm.group(1)]
    c = lines[i].rsplit(' | ', 3)
    assert c[2] == 'pending (step 8, batches 4 to 8)' and c[3] == 'OPEN QUESTION |', (mm.group(1), c[2], c[3])
    add = '07-Dec-2026, A09 issue discussion batch 4 (treatment decision, group %s); read-back confirmed by Rama on 07-Dec-2026' % gr['key']
    if c[1].strip() == 'Not yet raised (A09\'s issue discussion continues)':
        c[1] = add
    else:
        assert c[1].endswith('; treatment not yet raised'), (mm.group(1), c[1][-60:])
        c[1] = c[1][:-len('; treatment not yet raised')] + '; ' + add
    c[2] = 'A09 batch 4, group %s, T3: treatment OPEN (Open Issues Register %s)' % (gr['key'], gr['oi'])
    lines[i] = ' | '.join(c)
    done.add(mm.group(1))
assert done == set(RE_GROUP), set(RE_GROUP) - done
t = '\n'.join(lines)
head, sec = t[:t.index('\n## A09 ')], t[t.index('\n## A09 '):]
assert sec.count('| pending (step 8, batches 4 to 8) |') == 43, sec.count('| pending (step 8, batches 4 to 8) |')
t = head + sec.replace('| pending (step 8, batches 4 to 8) |', '| pending (step 8, batches 5 to 8) |')
open(AFR, 'w', encoding='utf-8').write(t)

# ---------------------------------------------------------------- Open Issues Register
t = open(OIR, encoding='utf-8').read()
t = once(t, 'for ChatGPT\'s review; A09-01 to A09-41 and every other entry unchanged.',
         'for ChatGPT\'s review; A09-01 to A09-41 and every other entry unchanged. Fifty-eighth version, 2026-12-07: A09-46 to A09-50 '
         'added (A09\'s issue discussion, batch 4, part RE: the treatments of the 11 part RE ISSUE findings, in five groups, left OPEN by '
         'Rama (T3) on 07-Dec-2026; ChatGPT\'s five future-system suggestions accepted by him as Phase 2 inputs, quoted in each entry; no '
         'requirement created; A06\'s open question on the re-entry rule not answered), after the read-back Rama confirmed the same day; '
         'for ChatGPT\'s review; A09-01 to A09-45 and every other entry unchanged.')
t = once(t, 'and A09-42 to A09-45 (batch 3, the part PS treatments left OPEN, raised with Rama on 07-Dec-2026).',
         'A09-42 to A09-45 (batch 3, the part PS treatments left OPEN, raised with Rama on 07-Dec-2026) and A09-46 to A09-50 (batch 4, the '
         'part RE treatments left OPEN, raised with Rama on 07-Dec-2026).')
t = once(t, '45 entries so far: A09-01 to A09-36', '50 entries so far: A09-01 to A09-36')
t = once(t, 'the batch-1 and batch-2 entries unchanged.\n',
         'the batch-1 and batch-2 entries unchanged. Batch 4 (part RE) asked the treatments of the 11 part RE ISSUE findings in five '
         'groups and no history question; Rama chose T3 for every group, so each treatment stays OPEN and is kept traceable here (A09-46 '
         'to A09-50; no earlier entry recorded these questions, so no duplicate); ChatGPT\'s five future-system suggestions accepted as '
         'Phase 2 inputs; the batch-1 to batch-3 entries unchanged.\n')
rows = ['| %s | %s (treatment, group %s; batch-4 question %s) | 07-Dec-2026, batch 4; read-back confirmed | Treatment: OPEN QUESTION '
        '(T3); new-system input: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |'
        % (gr['oi'], ', '.join(gr['ids']), gr['key'], gr['q']) for gr in GROUPS]
m = re.search(r'\| A09-45 \|[^\n]*\n', t)
t = t[:m.end()] + '\n'.join(rows) + '\n' + t[m.end():]
blocks = []
for gr in GROUPS:
    lst = ', '.join(gr['ids'])
    one = len(gr['ids']) == 1
    extra = (' A06\'s open question on the intended same-direction re-entry rule (A06 ET-05) is not answered or changed by this entry.'
             if gr['key'] == 'RE-E' else '')
    blocks.append('\n'.join([
        '', '### %s — Batch 4, group %s: the treatment of %s (%s)' % (gr['oi'], gr['key'], gr['title'][0].lower() + gr['title'][1:], lst),
        '', '| Field | Entry |', '|---|---|',
        '| Issue ID | %s |' % gr['oi'],
        '| Topic | A09 |',
        '| Question or discrepancy | Treatment question (batch 4, group %s, question %s): what treatment does%s %s receive? T1, agree and '
        'carry forward as a Phase 2 input; T2, agree but do not carry forward; T3, leave the treatment OPEN. |'
        % (gr['key'], gr['q'], ' the finding' if one else '', lst if one else 'the findings ' + lst),
        '| Evidence | AUDIT record%s %s (section 7.3): %s Earlier items: %s (The records as committed at `1d6e62a`.) |'
        % ('' if one else 's', lst, gr['ev'][0].upper() + gr['ev'][1:], gr['earlier']),
        '| Impact | No result, classification, severity, latent label or MATCH / ISSUE / UNKNOWN / NOT ESTABLISHED count changes on any '
        'treatment; no KNOWN DEFECT is given; the treatment applies to the ISSUE components only. |',
        '| Owner | Rama decides; Claude records. Topic: A09. |',
        '| Raised with Rama | %s |' % RAISED,
        '| Next action | The treatment stays OPEN and is carried into the RECONCILED TOPIC RECORD (step 10) as an unresolved treatment '
        '(Document 05, sections 8, 11.2 and 11.3); it changes only by Rama\'s later decision, recorded in the Decision Register (D-13). |',
        '| Status | Treatment: OPEN QUESTION (Rama chose T3 on 07-Dec-2026). New-system input: AGREED in part (ChatGPT\'s future-system '
        'suggestion, accepted by Rama as a Phase 2 input); OPEN QUESTION in part (its design details, left for Phase 2). Not a V2 design '
        'decision. |',
        '| Resolution | (1) The finding%s\' results, classifications, severity words and latent labels as in the AUDIT, unchanged; MATCH '
        'and UNKNOWN components not treated. (2) Rama\'s treatment: T3, OPEN; not an agreed treatment.%s (3) Future-system suggestion '
        'accepted by Rama (ChatGPT\'s wording in its batch 4 decision guide of 07-Dec-2026, %s, its line breaks and bullet points joined '
        'into running text; a Phase 2 input, not a design decision): "%s" Accepted as a Phase 2 input only; %s. |'
        % ('' if one else 's', extra, gr['q'], gr['cons'], LIMITS),
    ]))
t = t.rstrip('\n') + '\n' + '\n'.join(blocks) + '\n'
open(OIR, 'w', encoding='utf-8').write(t)

# ---------------------------------------------------------------- Topic Completion Register
t = open(TCR, encoding='utf-8').read()
t = once(t, 'Batches 4 to 8 remain (54 ISSUE findings pending). |',
         'Batch 4, 07-Dec-2026: the treatments of the 11 ISSUE findings of part RE, in five groups (RE-A to RE-E), all left OPEN by Rama '
         '(T3), with ChatGPT\'s future-system suggestion for each group accepted as a Phase 2 input; read-back confirmed by Rama the same '
         'day. Batches 5 to 8 remain (43 ISSUE findings pending). |')
t = once(t, 'batch 3: A09-42 to A09-45, the part PS treatments left OPEN).',
         'batch 3: A09-42 to A09-45, the part PS treatments left OPEN; batch 4: A09-46 to A09-50, the part RE treatments left OPEN).')
t = once(t, '| Open issues | A09-01 to A09-45 (', '| Open issues | A09-01 to A09-50 (')
t = once(t, 'Its findings are being raised with Rama in step 8 (batches 1 to 3 recorded). |',
         'Its findings are being raised with Rama in step 8 (batches 1 to 4 recorded). |')
t = once(t, 'the AUDIT field\'s closing sentence reads "batches 1 to 3 recorded"; A09 stays IN PROGRESS. No other entry or topic changed.',
         'the AUDIT field\'s closing sentence reads "batches 1 to 3 recorded"; A09 stays IN PROGRESS. No other entry or topic changed. '
         'Hundred-and-sixth version, 2026-12-07: A09\'s issue discussion, batch 4 of 8 (part RE), recorded: the treatments of the 11 part RE '
         'ISSUE findings left OPEN by Rama (T3) on 07-Dec-2026, with ChatGPT\'s future-system suggestions accepted as Phase 2 inputs (Open '
         'Issues Register A09-46 to A09-50; Audit Findings Register, "A09 treatment decisions"); the AUDIT field\'s closing sentence reads '
         '"batches 1 to 4 recorded"; A09 stays IN PROGRESS. No other entry or topic changed.')
open(TCR, 'w', encoding='utf-8').write(t)
print('OK: AFR RE rows 11, pending 5-to-8 rows 43; OIR A09-46..A09-50; TCR updated')
