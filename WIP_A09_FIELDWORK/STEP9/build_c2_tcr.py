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
         'started on Rama\'s decision; the STUDY field now states that 13 of the STUDY\'s 14 draft questions were raised in batch 1 and '
         'answered OPEN, A09-Q-04 being settled by D-44, P1 and P5 (it said "none yet raised"), and the Status no longer ends "The STUDY '
         'stage." (ChatGPT\'s package review of 08-Dec-2026, M-01); "Issues raised with Rama" now gives batch 1 as 36 questions, twelve readings '
         'asked directly and 24 intent and records questions, two of which also addressed contested readings, instead of listing those two '
         'readings beside the 24 (ChatGPT\'s fresh review of 08-Dec-2026, M-05). No other field, entry or topic changed.')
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
t = once(t, 'its section 16 holds draft intent questions, none yet raised with Rama. |',
         'its section 16 holds 14 draft intent questions (A09-Q-01 to A09-Q-14): 13 were raised with Rama in step 8, batch 1, on 07-Dec-2026, '
         'and answered OPEN (Open Issues Register, A09 section); A09-Q-04 was not raised, its boundary being settled by D-44, P1 and P5. |')
t = once(t, 'no broker, scanner, webhook or other endpoint is contacted. The STUDY stage. |',
         'no broker, scanner, webhook or other endpoint is contacted. The STUDY stage was followed by the AUDIT (step 7) and the issue '
         'discussion (step 8, in eight batches), both completed, and by the preparation of the RECONCILED TOPIC RECORD (steps 9 and 10). |')
t = once(t, 'Batch 1, 07-Dec-2026: the twelve contested KNOWN DEFECT readings (PD-06, PD-11, PD-14, RE-03, RE-04, RE-15, RE-28, FL-01, LR-06, '
         'FL-03, LR-17, GA-01 part (iii); RE-02 and GA-01 part (i) through their intent questions) and 24 intent and records questions (',
         'Batch 1, 07-Dec-2026: 36 questions, namely the twelve contested KNOWN DEFECT readings asked directly (PD-06, PD-11, PD-14, RE-03, '
         'RE-04, RE-15, RE-28, FL-01, LR-06, FL-03, LR-17, GA-01 part (iii)) and 24 intent and records questions (')
t = once(t, 'ISB-R4 (a) and ISA-Q1), all answered OPEN, with ChatGPT',
         'ISB-R4 (a) and ISA-Q1), two of which also addressed contested readings (A09-Q-07, item B7, the reading of RE-02; A09-Q-09, item B10, '
         'that of GA-01 part (i)), all answered OPEN, with ChatGPT')
open(TCR, 'w', encoding='utf-8').write(t)
print('OK')
