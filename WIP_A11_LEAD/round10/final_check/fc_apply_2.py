import sys; sys.path.insert(0, '/home/user/a11_lead/round10/final_check')
from fc_lib import *
FC = "Claude's Round 10 final check record"
MK = lambda n: f"(corrected at final check: {FC}, {n})"
# ---------- F-11 (AC-11): paper-mode sentences in P2 ----------
PAPER = ("Resolution ({FC}, F-11; assembly check AC-11): Live-only (Document 08, section 2; BRIEF_COMMON section 3): "
         "{what} not carried, as the Round 2 record did for the paper note at P2-S088 (section 7, M03); the Live facts are "
         "unchanged.")
edit_statement('P2', 'P2-S143', 'F-11', repl=[(
 '"order_placer.fetch_ltp_failed" (L4059-4064). get_quote_raw returns {} in paper mode (ZA L1816-1817); in live it takes a\n'
 '  rate-limiter token outside its try (ZA L1818), translates a kite exception (L1819-1824) and returns the raw dict or {}\n'
 '  (L1826). So in paper mode the emergency exit always takes the MARKET branch (P2-S145).',
 '"order_placer.fetch_ltp_failed" (L4059-4064). In Live, get_quote_raw takes a\n'
 '  rate-limiter token outside its try (ZA L1818), translates a kite exception (L1819-1824) and returns the raw dict or {}\n'
 '  (L1826).')], marker=MK('F-11'),
 resolution=PAPER.format(FC=FC, what="the paper-mode clause and the paper-mode conclusion (\"So in paper mode ... MARKET branch\") are"))
edit_statement('P2', 'P2-S161', 'F-11', repl=[(
 'In paper mode it marks a known paper order CANCELLED and\n  returns success=True for any id, known or not (L1043-1056). In live mode it takes',
 'In Live it takes')], marker=MK('F-11'),
 resolution=PAPER.format(FC=FC, what="the paper-mode sentence is"))
edit_statement('P2', 'P2-S164', 'F-11', repl=[(
 'For that None: in paper mode the adapter reports success (ZA L1043-1056) and OP logs\n'
 '  "cancel_ok"; in live mode the adapter spends a rate-limiter token and passes order_id=None to the SDK (ZA L1058-1064).',
 'For that None: in Live the adapter spends a rate-limiter token and passes order_id=None\n'
 '  to the SDK (ZA L1058-1064).')], marker=MK('F-11'),
 resolution=PAPER.format(FC=FC, what="the paper-mode clause is"))
# ---------- F-04 (AC-04, N-13; ChatGPT item 3): P6-S142 ----------
edit_statement('P6', 'P6-S142', 'F-04', repl=[
 ('- P6-S142 [OPEN QUESTION] SQ-1', '- P6-S142 [FACT] SQ-1'),
 ('pointers to A15 (reports/daily_report.py, reports/daily_trade_review.py) and to A03 (scripts/backup_restore_drill.py). Which\n'
  '  topic holds them? None of them feeds a trading decision (P6-S088, P6-S133), so this is a question of placement, not\n'
  '  of material omitted behaviour.',
  'pointers to A15 (reports/daily_report.py, reports/daily_trade_review.py) and to A03 (scripts/backup_restore_drill.py).\n'
  '  None of them feeds a trading decision (P6-S088, P6-S133). Answered by the approved index (Round 6 record, section 4,\n'
  '  H5-1; P7-S131; STUDY section 19.2): not a scope question and not a question for Rama.')],
 marker=MK('F-04'),
 resolution=(f"Resolution ({FC}, F-04; ChatGPT's Round 9 review, item 3; assembly check AC-04): H5-1 answers SQ-1 by the "
  "approved index, so the statement no longer presents it as open: the label OPEN QUESTION becomes FACT, the question "
  "\"Which topic holds them?\" and the closing words \"so this is a question of placement, not of material omitted "
  "behaviour\" are removed, and the answer is stated. The index clause that the assembly added gives H5-1's own grounds "
  "(index L183 and Appendix A, L290, both read at final check) and is kept under this correction. Every fact is "
  "unchanged; no owner, classification or status of another topic changes."))
replace_once('P6', 'The record changes only that\n  phrase, so the label and the question sentence are carried as drafted (reported to Claude).',
             'For the label and the question\n  sentence, see the final check\'s Resolution line below.', 'F-04')
# ---------- F-14 (N-07; ChatGPT item 1): P4-S192 ----------
edit_statement('P4', 'P4-S192', 'F-14', repl=[
 ('- P4-S192 [OPEN QUESTION] SQ-2', '- P4-S192 [FACT] SQ-2'),
 ("  that row later. Is the row's content A04's to examine (the monitor's event figures) or A11's (the exit-leg record),\n"
  "  given that ledger Revision 2 marks FH-04 \"P4 (cited)\" and D-52 D1 places its exit-leg branch in A11's study?",
  "  that row later. Ledger Revision 3 marks FH-04 \"P4 (studied: exit legs, D-52 D1)\" (Revision 2 had \"P4 (cited)\").\n"
  "  Allocation note (D-52 D1; ledger Revision 3, row FH-04; P7-S127; Round 8 E4 addendum Rev 1, P-8): split by code:\n"
  "  the exit-leg row write (FH-04's exit-leg branch) is A11's and is studied here (P4-S085 to P4-S087); how the monitor\n"
  "  fills the event's figures is A04's, cited. Not a question for Rama (STUDY section 19.3).")],
 marker=MK('F-14'),
 resolution=(f"Resolution ({FC}, F-14; ChatGPT's Round 9 review, item 1; assembler's note N-07): the question rested on "
  "ledger Revision 2's marking \"P4 (cited)\". Ledger Revision 3 (revision note (2)) marks FH-04 \"P4 (studied: exit legs, "
  "D-52 D1)\", and D-52 D1 puts FH-04's exit-leg branch in A11's study, so the question is answered by D-52 D1 and ledger "
  "Revision 3, as P7-S127 already records (allocation note under P-8, accepted by ChatGPT). The label OPEN QUESTION "
  "becomes FACT; every fact is unchanged; the question sentence is replaced by the allocation note. Not a new scope "
  "decision."))
# ---------- F-17 (consistency with P-7/P-8): P4-S191, P4-S193, P5-S121 ----------
ALIGN = (f"Resolution ({FC}, F-17): aligned with {{p7}}, the allocation note for this question (Round 8 E4 addendum Rev 1, "
         "{{p}}, accepted by ChatGPT in its Round 9 readiness review): the label OPEN QUESTION becomes FACT; every fact "
         "is unchanged; the question sentence is replaced by the allocation note. Not a new scope decision.")
edit_statement('P4', 'P4-S191', 'F-17', repl=[
 ('- P4-S191 [OPEN QUESTION] SQ-1', '- P4-S191 [FACT] SQ-1'),
 ("  flatten rests (P4-S140). Is the end-to-end outcome of a structure exit (its closure classification, costs and capital\n"
  "  release) to be followed further inside A11 (P7), or left to A12 at the handoff recorded in P4-S142?",
  "  flatten rests (P4-S140). Allocation note (P7-S126; Round 8 E4 addendum Rev 1, P-8): the end of a structure exit (its\n"
  "  closure classification, costs and capital release) is left to A12 at the handoff recorded in P4-S142 (the\n"
  "  stuck-EXITING check is A12's); P7 consolidates A11's side only. Not a question for Rama (STUDY section 19.3).")],
 marker=MK('F-17'), resolution=ALIGN.format(p7='P7-S126', p='P-8'))
edit_statement('P4', 'P4-S193', 'F-17', repl=[
 ('- P4-S193 [OPEN QUESTION] SQ-3', '- P4-S193 [FACT] SQ-3'),
 ("(P4-S090, P4-S130). Is the\n"
  "  eventual end of such a leg (the monitor's, A04; the reconciler's, A12) a path the plan should place, or does A11 stop\n"
  "  at the consequence recorded in P4-S127 to P4-S134?",
  "(P4-S090, P4-S130).\n"
  "  Allocation note (P7-S128; Round 8 E4 addendum Rev 1, P-8): A11 stops at the consequence recorded in P4-S127 to\n"
  "  P4-S134; the leg's eventual end is the monitor's (A04; L1-049, A04 MO-16, cited) and the reconciler's (A12):\n"
  "  pointers. Not a question for Rama (STUDY section 19.3).")],
 marker=MK('F-17'), resolution=ALIGN.format(p7='P7-S128', p='P-8'))
edit_statement('P5', 'P5-S121', 'F-17', repl=[
 ('- P5-S121 OPEN QUESTION (SQ-1', '- P5-S121 FACT (SQ-1'),
 ("for all call sites (FEE L146-150; P5-S035). Is this P5 side enough for SQ-1, or is a DELIVERY trade that holds an\n"
  "  SL orders row by another route (one P5 code does not see) to be followed further by P2 or P7?",
  "for all call sites (FEE L146-150; P5-S035). Allocation note (P7-S119; ChatGPT's Round 1 review; Round 8 E4\n"
  "  addendum Rev 1, P-7): the retry-side facts stay in P2, the CO and CNC protective paths in P3 and P5, and A12's\n"
  "  recovery adoption is a pointer; the route is consolidated in P7-S119. Not a question for Rama (STUDY section 19.3).")],
 marker=MK('F-17'), resolution=ALIGN.format(p7='P7-S119', p='P-7'))
replace_once('P2', "  orders table) involves A12's code: record it as an A12 pointer only, or study it in A11 under P7's E20 consolidation?\n",
 "  orders table) involves A12's code: record it as an A12 pointer only, or study it in A11 under P7's E20 consolidation?\n"
 f"- Treatment ({FC}, F-17): SQ-1 and SQ-2 are consolidated as P7-S119 and P7-S120, allocation notes under ChatGPT's\n"
 "  Round 1 review (Round 8 E4 addendum Rev 1, P-7; STUDY section 19.3); neither is a question for Rama.\n", 'F-17')
replace_once('P3', "  side, as L1-009 asks, enough?\n",
 "  side, as L1-009 asks, enough?\n"
 f"- Treatment ({FC}, F-17): P3-SQ1 to P3-SQ5 are consolidated as P7-S121 to P7-S125, allocation notes (Round 8 E4\n"
 "  addendum Rev 1, P-8, accepted by ChatGPT; STUDY section 19.3); none is a question for Rama.\n", 'F-17')
# ---------- F-15 (N-09; ChatGPT item 2): P5-S119 (l) ----------
OLD_L = ("  (l) A19 (scripts): scripts/t2_cnc_gtt_realtest.py L377, L492, L583-592 and scripts/backfill_closure_source_w8.py\n"
         "  L246 -> P5-S114 to P5-S116, P5-S091.")
edit_statement('P5', 'P5-S119', 'F-15', repl=[(OLD_L,
 "  (l) A19 (scripts): scripts/t2_cnc_gtt_realtest.py L377, L492, L583-592 -> P5-S114 to P5-S116; A12 (scripts):\n"
 "  scripts/backfill_closure_source_w8.py L246 (index, Appendix A, L309; as P5-S091 reads since the Round 6 record,\n"
 "  section 4, H5-4) -> P5-S091.")], marker=MK('F-15'),
 resolution=(f"Resolution ({FC}, F-15; ChatGPT's Round 9 review, item 2; assembler's note N-09): the Round 6 record "
  "(section 4, H5-4) corrected P5-S091: scripts/backfill_closure_source_w8.py is A12's (Master System Investigation "
  "Index, Appendix A, L309, read at final check). Item (l) still listed it under A19 and is corrected the same way; "
  "scripts/t2_cnc_gtt_realtest.py stays A19's (index, Appendix A, L371). No earlier topic's ownership changes: the index "
  "already gives both owners."),
 draft_lines=['  Draft wording (item (l)):'] + OLD_L.split('\n'))
# ---------- F-16 (N-21; ChatGPT item 7): P7-S133 ----------
t = rd('P7'); lines = t.split('\n'); s, e = block_bounds(lines, 'P7-S133'); te = text_end(lines, s, e)
old_body = '\n'.join(lines[s:te])
NEW_TEXT_S_133 = (
 "- P7-S133 FACT (the points this writer could not settle from static reading, each with its outcome at the P7 check\n"
 "  and in the Round 8 record).\n"
 "  1. P7-S095, row 7 of P7-S091: KNOWN DEFECT conditions (a) to (c) hold for CGM's payload read before the parse try\n"
 "     (CGM L261-267), and (d) fails, because the reconciler's stated intent for a prepass failure is met (ORC\n"
 "     L691-707): no KNOWN DEFECT (P7-S095 row 7; Round 8 record, section 4, D1, and section 5, P-2). The writer had\n"
 "     judged (d) not established and left it for the AUDIT.\n"
 "  2. P7-S092: a placement during shutdown waits for tokens, and can be aborted, only while the order bucket cannot\n"
 "     supply them (broker/rate_limiter.py L204-211, L225-245); whether that happened at any shutdown is UNKNOWN / NOT\n"
 "     ESTABLISHED (P7-S092 and P7-M01 as corrected; Round 8 record, section 4, D2).\n"
 "  3. P7-S101 row 1: the adapter's handling of a NaN price on the first placement is A04's and is not traced in A11\n"
 "     (P7-S101 row 1 as corrected, precision P-1; Round 8 record, section 4, D3).\n"
 "  4. P7-S006 row 3 and P7-S119: a DELIVERY trade reaches the TGT-only route only through A12's writers; whether any\n"
 "     did is UNKNOWN / NOT ESTABLISHED (Round 8 record, section 4, D4).")
edit_statement('P7', 'P7-S133', 'F-16', repl=[(old_body, NEW_TEXT_S_133)], marker=MK('F-16'),
 resolution=(f"Resolution ({FC}, F-16; ChatGPT's Round 9 review, item 7; assembler's note N-21): the writer's open "
  "points were carried as written, so point 1 still said that (d) was \"not established\" while the Round 8 record "
  "(P-2) holds that (d) fails. The final text now states each point's outcome as the P7 check and the Round 8 record "
  "give it, so it no longer contradicts P-2; the writer's wording is kept below. The label OPEN QUESTION becomes FACT, "
  "with the inline UNKNOWN / NOT ESTABLISHED parts kept; nothing here is open for Rama."))
replace_once('P7', "The writer's open points are carried as written.",
             "For the writer's open points, see the final check's Resolution line below.", 'F-16')
# ---------- F-05 (AC-05): EV-P7 revision history ----------
replace_once('P7', "each of these takes the label FACT in place of OPEN QUESTION, and only its final OPEN FOR RAMA sentence is replaced by the addendum's text.",
 "P7-S119 to P7-S128 and P7-S131 take the label FACT in place of OPEN QUESTION, and in each only the final OPEN FOR RAMA sentence is replaced by the addendum's text (P7-S095 keeps its label FACT).", 'F-05')
# ---------- F-07 (AC-07): EV-INV owner of regime/runner.py ----------
replace_once('INV', '| `regime/runner.py` | 118 | 4433 | A07 (index L111) | P2, P7 |', '| `regime/runner.py` | 118 | 4433 | A18 (index L219) | P2, P7 |', 'F-07')
print('\n'.join(LOG))
