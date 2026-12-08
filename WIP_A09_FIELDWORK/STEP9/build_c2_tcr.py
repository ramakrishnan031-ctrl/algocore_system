"""C2: Topic Completion Register, entry A09 UNDER REVIEW (package submitted). Working file; never committed (D-17)."""
import sys
TCR = sys.argv[1] + '/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/TOPIC_COMPLETION_REGISTER_2026-11-04.md'
t = open(TCR, encoding='utf-8').read()
def once(t, o, n):
    assert t.count(o) == 1, (o[:70], t.count(o)); return t.replace(o, n)
t = once(t, 'the RECONCILED TOPIC RECORD is not started. No other entry or topic changed.',
         'the RECONCILED TOPIC RECORD is not started. No other entry or topic changed. Hundred-and-eleventh version, 2026-12-08: A09 UNDER '
         'REVIEW since 08-Dec-2026, the topic package with the proposed RECONCILED TOPIC RECORD (DRAFT, kept outside the repository until '
         'Rama\'s decision) submitted for ChatGPT\'s package review; the Status records the submission and that the record\'s helpers were '
         'started on Rama\'s decision. No other field, entry or topic changed.')
t = once(t, '| Status | IN PROGRESS, since 2026-12-01: opened on ChatGPT',
         '| Status | UNDER REVIEW, since 2026-12-08: the topic package (the proposed RECONCILED TOPIC RECORD, DRAFT, with the STUDY, the AUDIT '
         'and the ten committed evidence files) submitted for ChatGPT\'s review of every package file (Document 04, section 4, step 12), after '
         'the eighth and last issue-discussion batch (`9509fe7`) and the wording of the 13 unraised UNKNOWN / NOT ESTABLISHED rows (`c31c79d`) '
         'were committed and ChatGPT verified them; the record was drafted by one read-only helper and checked by a second, each started on '
         'Rama\'s decision of 08-Dec-2026 (D-44: the model and effort named by Rama), then checked by Claude. Before that, IN PROGRESS, since '
         '2026-12-01: opened on ChatGPT')
t = once(t, '| RECONCILED TOPIC RECORD | Not started (step 10). |',
         '| RECONCILED TOPIC RECORD | `A09_RECONCILED_TOPIC_RECORD_2026-12-08.md`, DRAFT, prepared on 08-Dec-2026 (steps 9 and 10) and submitted '
         'with the topic package for ChatGPT\'s review (step 12). As for A04 to A08, it is kept outside the repository until Rama\'s decision on '
         'the package and committed with his approval. |')
open(TCR, 'w', encoding='utf-8').write(t)
print('OK')
