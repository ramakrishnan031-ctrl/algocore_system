"""Batch 5 (part FL) register update for A09 step 8. Working file; never committed (D-17).
Usage: python3 -I build_batch5_registers.py <algocore_repo_root> <chatgpt_decision_sheet_txt>
Base: the registers at 051ccd9. Reads nothing from the legacy clone."""
import re
import sys

ROOT, GUIDE = sys.argv[1], sys.argv[2]
R = ROOT + '/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
AFR = R + 'AUDIT_FINDINGS_REGISTER_2026-11-06.md'
OIR = R + 'OPEN_ISSUES_REGISTER_2026-11-05.md'
TCR = R + 'TOPIC_COMPLETION_REGISTER_2026-11-04.md'

g = open(GUIDE, encoding='utf-8').read()
parts = re.findall(r"CHATGPT'S FUTURE-SYSTEM SUGGESTIONS \u2014 PHASE 2 INPUTS ONLY\n(.*?)\nRAMA'S ANSWER", g, re.S)
assert len(parts) == 6, len(parts)
cons = [' '.join(l.strip() for l in p.strip().split('\n') if l.strip()) for p in parts]

RLIM = ('"This acceptance is separate from the treatment decisions above. It does NOT change any of the 19 T3 / OPEN treatments. These '
        'suggestions are not approved V2 requirements, architecture decisions, implementation instructions or permission to begin Phase 2 '
        'or development. No legacy behaviour is to be carried forward automatically." His acceptance answers no earlier historical, intent '
        'or records question')
LIMITS = 'in Rama\'s words: ' + RLIM
RAISED = ('08-Dec-2026 (A09 batch 5), after ChatGPT\'s reviews of the batch draft and answer sheet (first version, PASS with required wording '
          'corrections to the sheet; Revision 1, PASS, the committed legacy 3 % example accepted, 08-Dec-2026); Claude\'s neutral answer sheet '
          'and ChatGPT\'s plain-English decision sheet with its future-system suggestions (separate, no answer preselected), 08-Dec-2026; Rama '
          'answered in the ChatGPT chat on 08-Dec-2026 (T3 for every group, no finding-specific exception; ChatGPT\'s future-system '
          'suggestions accepted as Phase 2 inputs), and ChatGPT relayed his reply to Claude the same day; Claude\'s read-back was confirmed '
          'by Rama in the Claude chat on 08-Dec-2026 ("Confirmed as written"); none of these files kept, D-17.')

GROUPS = [
    dict(key='FL-A', oi='A09-51', q='section 2', ids=['FL-05', 'FL-11', 'FL-14', 'FL-17', 'FL-18'],
         title='The fund manager\'s texts, uncalled methods and a missing guard',
         ev=('the result dataclasses\' field comments do not match the returns (FL-05, minor); stated design against the code: "before '
             'commit" and "rolled back" against the write-ahead order with nothing rolled back (IC-539), "does not deduct broker costs" '
             'against `release_used` deducting them (IC-526), "first RESERVE row" against the latest, "frozen" and "in-place" against a plain '
             'dataclass rebuilt, and others (FL-11, minor; with MATCH parts); five methods have no non-test caller (`release_slm_buffer`, '
             '`_bucket_reserved`, `_bucket_used`, `remove_unrealized_mtm`, `get_total_unrealized_mtm`) (FL-14, minor); the intent sets are '
             'held in two files and imported privately by a third, inside a `try` that falls back silently to an account-wide scope (FL-17, '
             'minor); `reset_daily_pnl`, `get_snapshot` and `get_live_reservations` do not call the initialization guard that every mutator '
             'calls (FL-18, minor).'),
         earlier=('FL-17\'s fallback scope is part RE\'s RE-26 (a MATCH) and the sizer\'s copy part PS\'s PS-22, cited and not treated '
                  'here.')),
    dict(key='FL-B', oi='A09-52', q='section 3', ids=['FL-04', 'FL-19'], title='Numeric inputs the lifecycle does not check',
         ev=('`reserve` refuses NaN and infinity as A17 states, but does not enforce positive values, whole-number quantities or upper '
             'bounds (a negative quantity or price raises availability and ends in a violation and a hard kill), its "Raises" omits several '
             'exceptions and its `except TypeError` cannot be reached (FL-04, minor; with a latent part and a MATCH part); a NaN top-up '
             'passes the `<= 0` test and stops only at the ledger write, `commit_to_used` does not validate fill price or quantity, so a '
             'missing, NaN or infinite fill price ends in BL-4\'s hard kill and a 0.0 price or quantity commits no margin for a held '
             'position, with similar gaps on the MTM path (FL-19, latent; with a MATCH part).'),
         earlier=('FL-04 cites A04 OA-10 (A04 treatment group TG13); FL-19 cites A02 L-11 (A02 batch T1, group G3); part PS\'s PS-08 '
                  '(UNKNOWN part; A09-17) stays as recorded. These records stay unchanged and are not reopened.')),
    dict(key='FL-C', oi='A09-53', q='section 4', ids=['FL-01', 'FL-02', 'FL-03'], title='The top-up, the 5 % buffer and the strategy tag',
         ev=('a topped-up reservation\'s chain is replayed without its TOP_UP row while the COMMIT row\'s excess includes it, so the '
             'end-of-replay check fails for any top-up above about Rs 1.005, and a topped-up delivery trade held across days would fail every '
             'boot while it is held (FL-01, no severity word: none established at runtime, A09-U-17); 5 % is added to every reservation for '
             'an SL-M margin that no order uses since stop legs became stop-limit, the named release has no caller, the key is not passed and '
             'the placer\'s drift top-up ignores the buffer held (FL-02, no severity word; with a MATCH part); the strategy tag is dropped '
             'when a record is topped up, restored or (were it wired) buffer-released, and replayed records carry none, so the per-strategy '
             'cap undercounts after a top-up while another reservation of the same strategy has no trade row yet (FL-03, not established; '
             'with MATCH parts).'),
         earlier=('The KNOWN DEFECT readings of FL-01 (A09-08) and FL-03 (A09-10) and FL-02\'s intent question, A09-25 (A09-Q-12), stay OPEN '
                  'and are not decided by this treatment. FL-02 bears on A02 K-08 (A02 batch T5, group G1) and part PS\'s PS-09 (batch 3, '
                  'A09-44, OPEN). These records stay unchanged and are not reopened.')),
    dict(key='FL-D', oi='A09-54', q='section 5', ids=['FL-06', 'FL-07', 'FL-09'],
         title='The commit and the release: single-shot commits, fills beyond the buffer, unchecked releases',
         ev=('`commit_to_used` is single-shot per reservation and treats a commit for an absent record as corruption, so a second commit '
             'attempt against an already committed reservation, which the method\'s own M-C5 text calls "a SPURIOUS emergency halt", ends in '
             'BL-4\'s hard kill on the normal fill path, and a fill after a release ends there too, as BL-4 states (FL-06, not established; '
             'with a MATCH part); a broker-confirmed fill that requires more margin than the reservation plus its held buffer, where the '
             'bucket has insufficient remaining availability, drives the availability below -1.0, the guard raises after the COMMIT row and '
             'the mutation, the fill is escalated as corruption with a hard kill and nothing is rolled back (FL-07, not established; latent '
             'in part); `release_used` frees the committed margin of the caller\'s bucket and quantity with no check against the commit, no '
             'exactly-once guard of its own and no validation of its prices, quantity or costs (FL-09, not established; with latent parts and '
             'a MATCH part).'),
         earlier=('FL-06 bears on A03 R-07 and A03 R-02 (A03 treatment group TG5) and A06 EV-04 (A06 treatment group TG10); FL-09 on A03 '
                  'Q-06 and A03 Q-18 (A03 treatment group TG2). These records stay unchanged and are not reopened.')),
    dict(key='FL-E', oi='A09-55', q='section 6', ids=['FL-08', 'FL-12', 'FL-16'],
         title='Reservations held with no holder, a stopped close, and the unreached recovery',
         ev=('the three adopted-entry recovery methods are not reached by the baseline `main.py` wiring (the reconciler\'s recovery never runs, '
             'A04 CS-08), and would restore records incorrectly in the ways the record lists if they were reached (FL-08, minor at the '
             'baseline, where it is unreached; with a MATCH part); on the identified failure paths (after a violation in `reserve`, a failing '
             'status write, an exception in the EOD cancel, a rolled-back EOD write, a manual cleanup, and on the ordinary placement-timeout '
             'route whose recovery the wiring never runs) a reservation is left held with no corresponding holder or trade, stays counted and '
             'keeps its margin out of availability until a restart (FL-12, not established; with MATCH parts); A03 P-11\'s A09 side: after an '
             'interruption between CHECK1\'s claim and `release_used`, a trade\'s committed margin stays in `used` and its realised P&L never '
             'enters the day\'s sum, and an interrupted adopt-then-commit recovery would leave an OPEN trade with a RESERVE-only chain that the '
             'replay accepts (FL-16, not established).'),
         earlier=('FL-12\'s intent question, A09-15 (A09-Q-02), stays OPEN and is not re-asked; the Open Issues Register entry A03-12 (OPEN) '
                  'is not re-asked. FL-08 and FL-12 bear on A04 CS-08 (A04 treatment group TG18) and A06 EV-04 and EV-03 (A06 treatment '
                  'group TG10); FL-12 on A06 EV-08 and PQ-02 (A06 treatment group TG7) and A03 R-05 and U-01 (A03 treatment groups TG2 and '
                  'TG14); FL-16 is A09\'s side of A03 P-11 (A03 treatment group TG2). These records stay unchanged and are not reopened.')),
    dict(key='FL-F', oi='A09-56', q='section 7', ids=['FL-10', 'FL-13', 'FL-15'],
         title='The daily-loss check under the lock, the MTM\'s freshness stamp and the two-book split',
         ev=('when the configured daily-loss limit is hit, the post-trade check runs its callback inside the capital lock, so FIX-128\'s '
             'sequence (the alert, the whole EOD square-off, then `soft_kill`) holds the lock through broker cancels and exits, a notifier '
             'send, a 2-second sleep and a database checkpoint (FL-10, not established; with a MATCH part); the unrealized MTM carries one '
             'freshness stamp for the whole map, so a refresh that updates one open trade and skips another stamps the map fresh with the '
             'skipped entry\'s old value, and the stored MTM is gross of costs beside a net realized figure; no effect on enforcement at the '
             'committed values (FL-13, latent); the configured `intraday_pct` is ignored on the enabled two-book path, allowing a malformed '
             'allocation pair to pass validation silently; dormant at the committed values (FL-15, latent).'),
         earlier=('The KNOWN DEFECT readings of FL-13 and FL-15 follow the Open Issues Register entry A08-01 (OPEN) and are not decided by '
                  'this treatment. FL-10 bears on A04 RL-16 (A04 treatment group TG28), A01 C27 (cited by part LR) and A03 D-14 (A03 '
                  'treatment group TG3). These records stay unchanged and are not reopened.')),
]
for gr, c in zip(GROUPS, cons):
    gr['cons'] = c
FL_GROUP = {i: gr for gr in GROUPS for i in gr['ids']}
assert len(FL_GROUP) == 19


def once(t, old, new):
    assert t.count(old) == 1, (old[:80], t.count(old))
    return t.replace(old, new)


# ---------------------------------------------------------------- Audit Findings Register
t = open(AFR, encoding='utf-8').read()
t = once(t, 'count, batch-2 or batch-3 row or UNKNOWN / NOT ESTABLISHED row changed; no entry of A01 to A08 changed.',
         'count, batch-2 or batch-3 row or UNKNOWN / NOT ESTABLISHED row changed; no entry of A01 to A08 changed. Fifty-third version, '
         '2026-12-08: A09\'s issue discussion, batch 5 (part FL) recorded under "A09 treatment decisions": Rama chose T3 for the six groups '
         'FL-A to FL-F, so the 19 part FL treatments stay OPEN (Open Issues Register A09-51 to A09-56), with ChatGPT\'s future-system '
         'suggestions for each group accepted as a Phase 2 input, after the read-back Rama confirmed the same day; the 19 FL rows\' "Raised '
         'with Rama" and treatment cells updated (status OPEN QUESTION; FL-13\'s and FL-15\'s A08-01 note kept); the other 24 pending ISSUE '
         'rows\' treatment cells read "pending (step 8, batches 6 to 8)"; no result, classification, severity, latent label, count, batch-2 '
         'to batch-4 row or UNKNOWN / NOT ESTABLISHED row changed; no entry of A01 to A08 changed.')
t = once(t, 'batch 4 (07-Dec-2026) raised the treatments of the 11 part RE ISSUE findings, all left OPEN (T3); every other entry',
         'batch 4 (07-Dec-2026) raised the treatments of the 11 part RE ISSUE findings, all left OPEN (T3); batch 5 (08-Dec-2026) raised '
         'the treatments of the 19 part FL ISSUE findings, all left OPEN (T3); every other entry')
td = ['',
      'Batch 5 of A09\'s issue discussion (part FL, the fund manager\'s reservation, commit and release), 08-Dec-2026: Rama answered on '
      '08-Dec-2026 in the ChatGPT chat, on Claude\'s answer sheet (batch 5 draft Revision 1 and the sheet with six wording corrections, '
      'ChatGPT PASS; the first draft passed with required wording corrections the same day) with ChatGPT\'s plain-English decision sheet, '
      'which gave ChatGPT\'s future-system suggestions separately and preselected no answer; ChatGPT relayed his reply to Claude the same '
      'day; the record was read back to Rama in the Claude chat on 08-Dec-2026 and confirmed by him the same day ("Confirmed as written"); '
      'none of these files kept, D-17. Rama chose T3 for each of the six groups, with no finding-specific exception; in his words: "All 19 '
      'ISSUE findings in Batch 5 remain OPEN for treatment." Separately, he accepted ChatGPT\'s future-system suggestions for each group, '
      'in its decision sheet\'s wording, as Phase 2 consideration inputs only; ' + LIMITS + '. No history, intent or records question was '
      'asked; the batch-1 entries that touch these findings (A09-08, A09-10, A09-15, A09-25 and A09-30) and A08-01 stay OPEN as recorded. '
      'FL-20 and FL-21 (UNKNOWN / NOT ESTABLISHED) receive no treatment.',
      '']
for gr in GROUPS:
    td.append('- **Group %s — %s (%d findings: %s).** Rama\'s choice: T3, treatment OPEN (Open Issues Register %s). Earlier items: %s '
              'Future-system suggestions accepted by Rama (ChatGPT\'s wording in its batch 5 decision sheet, %s, its line breaks joined '
              'into running text and its numbering kept; a Phase 2 input, not a design decision): "%s"'
              % (gr['key'], gr['title'], len(gr['ids']), ', '.join(gr['ids']), gr['oi'], gr['earlier'], gr['q'], gr['cons']))
m = re.search(r'\n\n### A09 findings', t)
t = t[:m.start()] + '\n'.join(td) + t[m.start():]

lines = t.split('\n')
a09 = next(i for i, l in enumerate(lines) if l.startswith('## A09 '))
done = set()
for i in range(a09, len(lines)):
    mm = re.match(r'\| (FL-\d\d) \|', lines[i])
    if not mm or mm.group(1) not in FL_GROUP:
        continue
    gr = FL_GROUP[mm.group(1)]
    c = lines[i].rsplit(' | ', 3)
    assert c[2] == 'pending (step 8, batches 5 to 8)' and c[3] == 'OPEN QUESTION |', (mm.group(1), c[2], c[3])
    add = '08-Dec-2026, A09 issue discussion batch 5 (treatment decision, group %s); read-back confirmed by Rama on 08-Dec-2026' % gr['key']
    r = c[1].strip()
    if r == 'Not yet raised (A09\'s issue discussion continues)':
        c[1] = add
    elif r.startswith('Not yet raised: its KNOWN DEFECT reading') and r.endswith('; treatment not yet raised (A09\'s issue discussion continues)'):
        c[1] = 'Its' + r[len('Not yet raised: its'):-len('; treatment not yet raised (A09\'s issue discussion continues)')] + '; ' + add
    else:
        assert r.endswith('; treatment not yet raised'), (mm.group(1), r[-80:])
        c[1] = r[:-len('; treatment not yet raised')] + '; ' + add
    c[2] = 'A09 batch 5, group %s, T3: treatment OPEN (Open Issues Register %s)' % (gr['key'], gr['oi'])
    lines[i] = ' | '.join(c)
    done.add(mm.group(1))
assert done == set(FL_GROUP), set(FL_GROUP) - done
t = '\n'.join(lines)
head, sec = t[:t.index('\n## A09 ')], t[t.index('\n## A09 '):]
assert sec.count('| pending (step 8, batches 5 to 8) |') == 24, sec.count('| pending (step 8, batches 5 to 8) |')
t = head + sec.replace('| pending (step 8, batches 5 to 8) |', '| pending (step 8, batches 6 to 8) |')
open(AFR, 'w', encoding='utf-8').write(t)

# ---------------------------------------------------------------- Open Issues Register
t = open(OIR, encoding='utf-8').read()
t = once(t, 'for ChatGPT\'s review; A09-01 to A09-45 and every other entry unchanged.',
         'for ChatGPT\'s review; A09-01 to A09-45 and every other entry unchanged. Fifty-ninth version, 2026-12-08: A09-51 to A09-56 '
         'added (A09\'s issue discussion, batch 5, part FL: the treatments of the 19 part FL ISSUE findings, in six groups, left OPEN by '
         'Rama (T3) on 08-Dec-2026, no finding-specific exception; ChatGPT\'s future-system suggestions for the six groups accepted by him '
         'as Phase 2 inputs, quoted in each entry; no requirement created; A08-01 not answered), after the read-back Rama confirmed the same '
         'day; for ChatGPT\'s review; A09-01 to A09-50 and every other entry unchanged.')
t = once(t, 'and A09-46 to A09-50 (batch 4, the part RE treatments left OPEN, raised with Rama on 07-Dec-2026).',
         'A09-46 to A09-50 (batch 4, the part RE treatments left OPEN, raised with Rama on 07-Dec-2026) and A09-51 to A09-56 (batch 5, the '
         'part FL treatments left OPEN, raised with Rama on 08-Dec-2026).')
t = once(t, '50 entries so far: A09-01 to A09-36', '56 entries so far: A09-01 to A09-36')
t = once(t, 'the batch-1 to batch-3 entries unchanged.\n',
         'the batch-1 to batch-3 entries unchanged. Batch 5 (part FL) asked the treatments of the 19 part FL ISSUE findings in six groups '
         'and no history question; Rama chose T3 for every group, with no finding-specific exception, so each treatment stays OPEN and is '
         'kept traceable here (A09-51 to A09-56; no earlier entry recorded these questions, so no duplicate); ChatGPT\'s future-system '
         'suggestions for the six groups accepted as Phase 2 inputs; the batch-1 to batch-4 entries and A08-01 unchanged.\n')
rows = ['| %s | %s (treatment, group %s; batch-5 question %s) | 08-Dec-2026, batch 5; read-back confirmed | Treatment: OPEN QUESTION '
        '(T3); new-system input: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |'
        % (gr['oi'], ', '.join(gr['ids']), gr['key'], 'Q%d' % (k + 1)) for k, gr in enumerate(GROUPS)]
m = re.search(r'\| A09-50 \|[^\n]*\n', t)
t = t[:m.end()] + '\n'.join(rows) + '\n' + t[m.end():]
blocks = []
for k, gr in enumerate(GROUPS):
    lst = ', '.join(gr['ids'])
    extra = ''
    if gr['key'] == 'FL-E':
        extra = (' FL-16 is grouped here by its interrupted-close/recovery outcome, not because its code path is unrelated to '
                 '`release_used` (ChatGPT\'s review of 08-Dec-2026).')
    if gr['key'] == 'FL-F':
        extra = (' The KNOWN DEFECT readings of FL-13 and FL-15 follow the Open Issues Register entry A08-01 (OPEN) and are not decided by '
                 'this entry.')
    blocks.append('\n'.join([
        '', '### %s — Batch 5, group %s: the treatment of %s (%s)' % (gr['oi'], gr['key'], gr['title'][0].lower() + gr['title'][1:], lst),
        '', '| Field | Entry |', '|---|---|',
        '| Issue ID | %s |' % gr['oi'],
        '| Topic | A09 |',
        '| Question or discrepancy | Treatment question (batch 5, group %s, question Q%d): what treatment do the findings %s receive? T1, '
        'agree and carry forward as a Phase 2 input; T2, agree but do not carry forward; T3, leave the treatment OPEN. |' % (gr['key'], k + 1, lst),
        '| Evidence | AUDIT records %s (section 8.3): %s Earlier items: %s (The records as committed at `1d6e62a`.) |'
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
        'accepted by Rama (ChatGPT\'s wording in its batch 5 decision sheet of 08-Dec-2026, %s, its line breaks joined into running text and '
        'its numbering kept; a Phase 2 input, not a design decision): "%s" Accepted as a Phase 2 input only; %s. |'
        % (extra, gr['q'], gr['cons'], LIMITS),
    ]))
t = t.rstrip('\n') + '\n' + '\n'.join(blocks) + '\n'
open(OIR, 'w', encoding='utf-8').write(t)

# ---------------------------------------------------------------- Topic Completion Register
t = open(TCR, encoding='utf-8').read()
t = once(t, 'Batches 5 to 8 remain (43 ISSUE findings pending). |',
         'Batch 5, 08-Dec-2026: the treatments of the 19 ISSUE findings of part FL, in six groups (FL-A to FL-F), all left OPEN by Rama '
         '(T3), with no finding-specific exception, and ChatGPT\'s future-system suggestions for each group accepted as a Phase 2 input; '
         'read-back confirmed by Rama the same day. Batches 6 to 8 remain (24 ISSUE findings pending). |')
t = once(t, 'batch 4: A09-46 to A09-50, the part RE treatments left OPEN).',
         'batch 4: A09-46 to A09-50, the part RE treatments left OPEN; batch 5: A09-51 to A09-56, the part FL treatments left OPEN).')
t = once(t, '| Open issues | A09-01 to A09-50 (', '| Open issues | A09-01 to A09-56 (')
t = once(t, 'Its findings are being raised with Rama in step 8 (batches 1 to 4 recorded). |',
         'Its findings are being raised with Rama in step 8 (batches 1 to 5 recorded). |')
t = once(t, 'the AUDIT field\'s closing sentence reads "batches 1 to 4 recorded"; A09 stays IN PROGRESS. No other entry or topic changed.',
         'the AUDIT field\'s closing sentence reads "batches 1 to 4 recorded"; A09 stays IN PROGRESS. No other entry or topic changed. '
         'Hundred-and-seventh version, 2026-12-08: A09\'s issue discussion, batch 5 of 8 (part FL), recorded: the treatments of the 19 part '
         'FL ISSUE findings left OPEN by Rama (T3) on 08-Dec-2026, with ChatGPT\'s future-system suggestions accepted as Phase 2 inputs '
         '(Open Issues Register A09-51 to A09-56; Audit Findings Register, "A09 treatment decisions"); the AUDIT field\'s closing sentence '
         'reads "batches 1 to 5 recorded"; A09 stays IN PROGRESS. No other entry or topic changed.')
open(TCR, 'w', encoding='utf-8').write(t)
print('OK: AFR FL rows 19, pending 6-to-8 rows 24; OIR A09-51..A09-56; TCR updated')
