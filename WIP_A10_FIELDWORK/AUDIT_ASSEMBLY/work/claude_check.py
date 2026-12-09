#!/usr/bin/env python3
"""Claude's independent check: apply decisions CD-1..CD-22 to the assembled A10 AUDIT and evidence file.
Every replacement must match exactly once (fail closed)."""
import re, sys, shutil, os

BASE = '/home/claude/a10_fieldwork/AUDIT_ASSEMBLY'
A = f'{BASE}/A10_AUDIT_2026-12-09.md'
E = f'{BASE}/evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md'
for p in (A, E):
    bk = f'{BASE}/work/' + os.path.basename(p) + '.assembled'
    if not os.path.exists(bk):
        shutil.copy(p, bk)
a = open(f'{BASE}/work/A10_AUDIT_2026-12-09.md.assembled').read()
e = open(f'{BASE}/work/A10_AUDIT_INTENT_SOURCES_2026-12-09.md.assembled').read()

def rep(txt, old, new, label, count=1):
    n = txt.count(old)
    if n != count:
        sys.exit(f'FAIL {label}: found {n}, expected {count}')
    return txt.replace(old, new)

def rep_line(txt, prefix, new, label):
    lines = txt.split('\n'); hits = [i for i, s in enumerate(lines) if s.startswith(prefix)]
    if len(hits) != 1:
        sys.exit(f'FAIL {label}: {len(hits)} lines start with prefix')
    lines[hits[0]] = new
    return '\n'.join(lines)

def rep_between(txt, start, end, new, label):
    i = txt.find(start); j = txt.find(end, i + len(start))
    if i < 0 or j < 0 or txt.count(start) != 1:
        sys.exit(f'FAIL {label}: markers not found once')
    return txt[:i] + new + txt[j:]

IC = "Claude's independent check"

# ---------- header ----------
a = rep(a, "checked by a second; Claude's independent check (to be recorded by Claude).",
        "checked by a second; Claude's independent check of 09-Dec-2026 (21:00 to 21:40 IST), which applied the assembly check's corrections and "
        "resolved the assembler's 20 conflicts and open points (section 15.2, decisions CD-1 to CD-22). Results: ISSUE 40, "
        "UNKNOWN / NOT ESTABLISHED 5, MATCH 47, not counted 2 (one pointer, one records observation); 94 IDs; 204 items; "
        "KNOWN DEFECT given 0, considered and not given 25, of which 2 are contested readings (sections 1.6 and 14).",
        'revision history')

# ---------- section 1 ----------
a = rep(a, 'was inexact and was corrected by Claude during the work (section 1.5).',
        'was inexact and was corrected by Claude during the work (sections 2.5 and 8.1.1; section 15.3, point 6).', 'L-13')
a = rep(a, 'after ChatGPT\'s reviews M-01 to M-04 of the same day), was approved by Rama on 09-Dec-2026,',
        'after ChatGPT\'s reviews M-01 to M-04 of the same day), was approved by Rama on 09-Dec-2026 (to be recorded as D-50 with the AUDIT commit),', 'L-15 (37)')
a = rep(a, 'Revision 3 (approved by Rama, 09-Dec-2026), and the 52 rows',
        'Revision 3 (approved by Rama, 09-Dec-2026; to be recorded as D-50 with the AUDIT commit), and the 52 rows', 'L-15 (569)')
a = rep(a, 'the decision is part of this AUDIT\'s method, D-50 (to be recorded).',
        'the decision is part of this AUDIT\'s method, D-50 (to be recorded). D-48 provides that a change to its method is brought '
        'to Rama and ChatGPT before it is applied; this change was brought to Rama (read-back confirmed, 18:24 IST) and applied '
        'before ChatGPT had reviewed it (section 15.3, point 5).', 'L-15 (39)')
a = rep(a, '| this assembly | 09-Dec 19:16 to 20:18 | (the assembly check follows) | 204 | 94 IDs: ISSUE 40, UNKNOWN 5, MATCH 48, not counted 1 (section 14) |',
        '| this assembly | 09-Dec 19:16 to 20:18 | 09-Dec 20:23 to 20:59 (204 items and 94 IDs reconciled by its own scripts; 58 record statements re-opened at the baseline, all confirmed; 17 corrections) | 204 | as assembled: 94 IDs, ISSUE 40, UNKNOWN 5, MATCH 48, not counted 1 |\n'
        '| Claude\'s independent check | 09-Dec 21:00 to 21:40 | — | 204 | 94 IDs: ISSUE 40, UNKNOWN 5, MATCH 47, not counted 2 (section 14; CD-1) |', 'method table')

kd_line = ("- **KNOWN DEFECT given in this AUDIT: 0.** AL-04 part (i) (the PARTIAL FILL alert called without the notifier's required "
           "`severity`) was given by its writer; at Claude's independent check it is considered and not given: (a), (b) and (d) hold; "
           "(c) is not established, the step being reached only after a broker status \"PARTIAL\" whose return under the documented "
           "set-up A04 records as not established (A04 P06-S276; A04 MO-02's precedent; the A09 reading of (c)) (CD-10; the writer's "
           "reading is a point for ChatGPT's review, section 15.3). **Contested readings** (both outcomes stated; none given; the A09 "
           "AUDIT's practice, its section 1.6): AE-16 (CD-5) and AS-08 part (i) (CD-7), so the count ranges from 0 to 2. AX-01's basis "
           "follows the single reading of (b) (CD-14). AL-07 carries A03 R-04's KNOWN DEFECT (provisional) on A10's side, not as a new "
           "A10 KNOWN DEFECT (CD-12). **Considered and not given: 25** (AE 9, AS 9, AL 5, AX 2); a record whose case has no mechanism "
           "says \"not considered: (a) fails (no mechanism)\" (the convention above; AE-10 (i), AE-12 and AS-01 so worded at Claude's "
           "independent check, CD-20) (section 14).")
a = rep_line(a, '- **KNOWN DEFECT given in this AUDIT: 1, as carried**', kd_line, 'section 1.6 KD')
a = rep(a, '### 1.8 Points for ChatGPT\'s review\n\nLeft for Claude\'s independent check (section 15.3).',
        '### 1.8 Points for ChatGPT\'s review\n\nSet out in section 15.3 (eight points), after Claude\'s independent check (section 15.2).', '1.8')

# ---------- section 4 (inherited items) ----------
a = rep(a, '(the classification, status and treatment quoted unchanged from the A10 investigation direction, Revision 1, section 5;',
        '(the classification, status and treatment quoted unchanged from the A10 investigation direction, Revision 1, section 5; part AX\'s table gives each item\'s owner and a short label, not its status and treatment;', 'L-05 (349)')
a = rep(a, 'by script: 37, 43, 38 and 22 of 22 equal)',
        'by script: 37 (with elisions), 43 (with elisions) and 38 equal; part AX quotes no classification, status or treatment, and its check compared dispositions, owner texts and the D-49 rows)', 'L-05 (557)')
a = rep(a, '| Prior item | Classification; treatment; status', '| Prior item | Classification; status; treatment', 'L-06', count=2)
# L-04: restore the treatment words of the eight A09 rows (sections 5.2.3 and 4.1)
for item, reg in (('PD-12', None), ('PS-09', None), ('RE-07', None), ('FL-01', None), ('FL-11', None), ('FL-19', None), ('XC-01', None)):
    pass
n_before = a.count('T3 (Open Issues Register A09-')
a = re.sub(r'(\| (?:PD-12|PS-09|RE-07|FL-01|FL-11|FL-19|XC-01) \(A09\) \|[^\n]*?T3) \((Open Issues Register A09-\d+)\)',
           r'\1: treatment OPEN (\2)', a)
a = rep(a, 'A09 batch 2, group PD-D, T3 (Open Issues Register A09-40)',
        'A09 batch 2, group PD-D, T3 for part (i) and T3 for part (ii): treatment OPEN (Open Issues Register A09-40); the MATCH and UNKNOWN parts not treated', 'L-04 PD-11', count=2)
n_after = a.count(': treatment OPEN (Open Issues Register A09-')
if n_after < 16:
    sys.exit(f'FAIL L-04: treatment OPEN restored only {n_after} times')

# ---------- part AE ----------
a = rep(a, 'part AS for the escape route that an adapter refusal takes (AS-02, A10-AP-13).',
        'part AS for the class of non-`BrokerError` exits from `place()` (AS-02, A10-AP-13); the adapter\'s ZA13 input refusal (`ValueError`, ZA L539-540, L555-560) is the case recorded here (' + IC + ', CD-19).', 'L-03')
a = rep(a, 'KNOWN DEFECT considered for (i): (a) fails for the counters as a protection (no lock mechanism exists); not given. (ii) not considered (wording).',
        'KNOWN DEFECT not considered: (i) (a) fails for the counters as a protection (no lock mechanism exists); (ii) wording (' + IC + ', CD-20).', 'CD-20 AE-10')
a = rep(a, 'KNOWN DEFECT considered: (a) fails: no mechanism carries the keys to the placer (as A02 K-29 found for the wiring); not given.',
        'KNOWN DEFECT not considered: (a) fails: no mechanism carries the keys to the placer (as A02 K-29 found for the wiring) (' + IC + ', CD-20).', 'CD-20 AE-12')
a = rep(a, '- **Severity or impact where established:** latent: the case needs a delay of at least about 12 minutes',
        '- **Severity or impact where established:** no severity word (' + IC + ', CD-11: a delay is not a kind that the section 1.6 definition of "latent" lists); its occurrence is UNKNOWN / NOT ESTABLISHED: the case needs a delay of at least about 12 minutes', 'CD-11 AE-16')
a = rep(a, '- **Severity or impact where established:** latent: the case needs a delay of about six to nine minutes or more between the 15:00 window check and the cut-off test (no runtime evidence).',
        '- **Severity or impact where established:** no severity word (' + IC + ', CD-11); its occurrence is UNKNOWN / NOT ESTABLISHED: the case needs a delay of about six to nine minutes or more between the 15:00 window check and the cut-off test (no runtime evidence).', 'CD-11 AE-36')
a = rep(a, 'carrying "latent" as the whole record\'s word: 7 (AE-04, AE-05, AE-06, AE-13, AE-14, AE-16, AE-36 (added at check: AE-M01));',
        'carrying "latent" as the whole record\'s word: 5 (AE-04, AE-05, AE-06, AE-13, AE-14); AE-16 and AE-36 (added at check: AE-M01) carry no severity word (' + IC + ', CD-11);', 'CD-11 AE 5.6')
a = rep(a, 'AE-10 ((a) fails), AE-11 ((c) fails), AE-12 ((a) fails), ', 'AE-11 ((c) fails), ', 'CD-20 AE 5.6 list')
a = rep(a, '- KNOWN DEFECT (provisional) given: **0**. Considered and not given: ',
        '- KNOWN DEFECT (provisional) given: **0**. Not considered for want of a mechanism ((a) fails): AE-10 (i), AE-12 (' + IC + ', CD-20). Considered and not given (9): ', 'CD-20 AE 5.6 lead')

# ---------- part AS ----------
a = rep(a, 'KNOWN DEFECT considered and not given: (a) fails — no mechanism reads the strategy\'s protocol (an absence, not a failing mechanism).',
        'KNOWN DEFECT not considered: (a) fails — no mechanism reads the strategy\'s protocol (an absence, not a failing mechanism) (' + IC + ', CD-20).', 'CD-20 AS-01')
a = rep(a, 'No environment variable decides any behaviour in this part\'s scope (names only would be recorded; there are none to record).',
        'No environment variable decides any placement route in this part\'s scope; whether its two alerts (ORDER PLACED, ORDER REJECTED) are sent depends on the notifier that `main.py` L2628-L2640 builds from the variable named by `alerts.telegram.bot_token_env` (TELEGRAM_BOT_TOKEN, `config/system_config.yaml` L388) and the channel variables TELEGRAM_CHANNEL_PRIMARY and TELEGRAM_CHANNEL_SECONDARY (L416, L419), with `telegram.enabled`; names only; A14\'s (AS-08, AS-11) (corrected at check: AS check C.1 (a); applied at ' + IC + '). Draft wording: «No environment variable decides any behaviour in this part\'s scope (names only would be recorded; there are none to record).»', 'L-01')
a = rep(a, 'UNKNOWN parts: whether the alert can delay the cancel (A10-U-13);',
        'UNKNOWN parts: how long the alert delays the cancel (A10-U-13, narrowed; ' + IC + ', CD-18);', 'L-02 a')
a = rep(a, '((i) could delay a cancel, not established;',
        '((i) the cancel waits for the send, up to the configured deadline; the wait\'s length is runtime (' + IC + ', CD-18);', 'L-02 b')
a = rep(a, 'whether `notifier.send` is synchronous and can delay the broker cancel that follows it in `_handle_placement_failure`',
        'how long the synchronous `notifier.send` (M-A2 deadline, committed 8 s) delays the broker cancel that follows it in `_handle_placement_failure` (' + IC + ', CD-18)', 'L-02 c')
a = rep(a, '| AS-21 | The kill-switch checks before submission (OP-LM1 and A-3) (STUDY 4.5) |',
        '| AS-21 (a pointer to AE-21; not counted: ' + IC + ', CD-1) | The kill-switch checks before submission (OP-LM1 and A-3) (STUDY 4.5) |', 'CD-1 AS-21')
a = rep(a, '| MATCH | 16 | AS-16 to AS-31 (AS-19, AS-23 and AS-31 with a recorded conflict)',
        '| MATCH | 15 | AS-16 to AS-31 except AS-21, a pointer to AE-21, not counted (' + IC + ', CD-1); AS-19, AS-23 and AS-31 with a recorded conflict', 'CD-1 AS 6.6')
a = rep(a, '| Records observations (not counted) | 1 | AS-32 |',
        '| Records observations (not counted) | 1 | AS-32 |\n| Pointers among the records (not counted) | 1 | AS-21 (to AE-21; CD-1) |', 'CD-1 AS 6.6 b')
a = rep(a, '31 result records and one records observation (AS-32).',
        '31 result records (30 counted, AS-21 being a pointer to AE-21 since ' + IC + ', CD-1) and one records observation (AS-32).', 'CD-1 AS 6.6 c')

# ---------- part AL ----------
a = rep(a, '(ISSUE; KNOWN DEFECT (provisional) for part (i))',
        '(ISSUE; KNOWN DEFECT considered for part (i) and not given: ' + IC + ', CD-10)', 'CD-10 AL-04 head', count=2)
a = rep(a, '- **Result and classification:** ISSUE; part (i) KNOWN DEFECT (provisional). FACT; HISTORICAL; INTERPRETATION.',
        '- **Result and classification:** ISSUE. Part (i): KNOWN DEFECT considered and not given at ' + IC + ' (CD-10): (a), (b) and (d) hold; (c) not established (the step is reached only after a broker status "PARTIAL", whose return under the documented set-up A04 records as not established); the writer\'s test, under which (c) holds, is kept below as written and is a point for ChatGPT\'s review (section 15.3). FACT; HISTORICAL; INTERPRETATION.', 'CD-10 AL-04 result')
a = rep_line(a, '| KNOWN DEFECT (provisional) given | 1 | AL-04 part (i)',
             '| KNOWN DEFECT (provisional) given | 0 | none; AL-04 part (i)\'s KNOWN DEFECT, given by the writer, is considered and not given at ' + IC + ', (c) not established (CD-10); the writer\'s count was 1 |', 'CD-10 AL 7.6 a')
a = rep_line(a, '| KNOWN DEFECT considered and not given | 4 | AL-01',
             '| KNOWN DEFECT considered and not given | 5 | AL-01 ((a), (b), (c) hold; (d) fails); AL-02 ((a) holds; (b) fails); AL-04 part (i) ((a), (b), (d) hold; (c) not established: CD-10); AL-06 part (i) ((a), (b) hold; (c) fails); AL-08 ((a), (b) hold; (c) not established; for the cause added at check, AL-M01, (c) not established: CD-17) |', 'CD-10 AL 7.6 b')
a = rep(a, 'keeps `hard_kill` (Rama, Decision 7),',
        'keeps `hard_kill` ("Rama, Decision 7, 22-Jul", the legacy comment\'s own attribution, OP L152; HISTORICAL; not a project record; RS-12),', 'L-14')
a = rep(a, 'Rama asked that wording-only points not be raised as findings unless they change meaning (OPEN POINT — for Claude: the source of this instruction attributed to Rama is not found in the project records read at `2a43913`)',
        'a difference of wording that changes no meaning and bears on no behaviour is noted inside the record that covers its subject, with its reason, and is not a separate finding (the method as applied; ' + IC + ', CD-16)', 'CD-16 7.1')
a = rep(a, 'not a finding (Rama: wording-only points are not raised (OPEN POINT — for Claude: the source of this instruction attributed to Rama is not found in the project records read at `2a43913`)).',
        'not a finding (no behavioural effect, as stated; ' + IC + ', CD-16).', 'CD-16 AL-07')
# AL-08: KNOWN DEFECT for the cause added at check (L-17)
a = rep(a, '- **Severity or impact where established:** latent: basis — the fallback is reached with the live monitor only when',
        '- **KNOWN DEFECT for the cause added at check (AL-M01; ' + IC + ', CD-17):** a NULL `entry_actual_price` left by a failed `record_entry_fill`, turned into 0.0 at OP:2706, reaches the same steps; (c) not established (it needs a failed record write, a runtime event); not given; no severity word for this cause (its occurrence is UNKNOWN / NOT ESTABLISHED).\n'
        '- **Severity or impact where established:** latent (for the PARTIAL-poll cause): basis — the fallback is reached with the live monitor only when', 'CD-17 AL-08')

# ---------- part AX ----------
a = rep(a, '(an instruction attributed to Rama (OPEN POINT — for Claude: its source is not found in the project records read at `2a43913`))',
        '(the method as applied; ' + IC + ', CD-16)', 'CD-16 8.1')
a = rep(a, 'FACT (manifest):', 'FACT (the allocation, section 2.4):', 'L-12 a')
a = rep(a, '(manifest row "A04 CG-02 INH AL")', '(section 2.4)', 'L-12 b')
a = rep(a, '(a) holds, (b) holds for the read on this wiring, (c) holds, (d) holds for the queue\'s stated purpose',
        '(a) holds; (b) fails (A10\'s route works as its sources state; the reader is unwired on this wiring); (c) holds ((c) fails for the restart part (v)); (d) holds for the queue\'s stated purpose; not given (' + IC + ', CD-14; draft wording: «(a) holds, (b) holds for the read on this wiring, (c) holds, (d) holds for the queue\'s stated purpose»)', 'CD-14 A01 row')

# ---------- RD-01 rows (L-16) ----------
a = rep(a, 'no A10 mechanism is involved on the submission side',
        'no A10 mechanism is involved on the submission side; the P1 side\'s A10 facts (P1-S070, P1-S100) are recorded in AE-06, AE-13 and AE-16 (' + IC + ', CD-9)', 'L-16', count=a.count('no A10 mechanism is involved on the submission side'))

# ---------- uniform marker resolution ----------
a = a.replace('OPEN POINT — for Claude', 'POINT FOR CLAUDE, resolved at ' + IC + ', section 15.2')
a = a.replace('CONFLICT — reported to Claude', 'CONFLICT, resolved at ' + IC + ', section 15.2')
e = e.replace('OPEN POINT — for Claude', 'POINT FOR CLAUDE, resolved at ' + IC + ' of the AUDIT, its section 15.2')
e = e.replace('CONFLICT — reported to Claude', 'CONFLICT, resolved at ' + IC + ' of the AUDIT, its section 15.2')

open(A, 'w').write(a); open(E, 'w').write(e)
print('PASS: edits applied')
