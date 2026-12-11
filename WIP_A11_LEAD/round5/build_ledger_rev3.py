"""Ledger Revision 3 (Claude's own working file): (1) row FH-11's ranges at the baseline (decorator rule of the
briefs: ExitLegsResult LIM:73-109, TgtOnlyResult LIM:112-128); (2) row FH-04's part marking (D-52 D1: A11 studies its
exit-leg branches; P4); (3) the header's revision note and status line. Nothing else changes."""
import sys
T = sys.argv[1]  # HH:MM IST
SRC = '/home/user/a11_fieldwork/inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt'
OUT = sys.argv[2]
t = open(SRC, encoding='utf-8').read()
def rep(a, b):
    global t
    assert t.count(a) == 1, a[:70]
    t = t.replace(a, b)
rep("A11 INHERITED-HANDOFF LEDGER, REVISION 2 (for ChatGPT's review)",
    "A11 INHERITED-HANDOFF LEDGER, REVISION 3 (for ChatGPT's review)")
rep("Responds to: A11_INVESTIGATION_DIRECTION",
    "Revision 3: 11-Dec-2026, " + T + " IST, the one later revision that the Round 2 report (points M-1 and M-2) and\n"
    "ChatGPT's reviews of Rounds 2 and 4 asked for before the P7 writer and the assembler: (1) row FH-11's ranges at the\n"
    "baseline, by the briefs' rule that a range starts at the decorator: ExitLegsResult LIM:73-109 (decorator L73, class\n"
    "L74; was LIM:74-109) and TgtOnlyResult LIM:112-128 (decorator L112, class L113, last field L126-128; was\n"
    "LIM:113-133); (2) row FH-04's part marking: \"P4 (studied: exit legs, D-52 D1)\" in place of \"P4 (cited)\", since D-52 D1\n"
    "and the part plan (section D, P4; annex 2) put its exit-leg side in A11's study; (3) the status line below. Nothing\n"
    "else changes: every L1, L2, M1, M2 and L4 entry, every other L3 row and every count are as in Revision 2.\n"
    "Responds to: A11_INVESTIGATION_DIRECTION")
rep("Status: a working list for review. Nothing committed; no helper or STUDY fieldwork started; no earlier record changed.",
    "Status: a working list for review. Nothing committed; no earlier record changed. Rounds 1 to 4 used Revision 2.")
rep("FH-04  New: OM._on_order_status_changed (OM:148-171) as it applies to       A10 STUDY 5.5         P4 (cited)\n"
    "       exit-leg orders rows (A10 studied it for the entry lifecycle)        (entry side only)\n",
    "FH-04  New: OM._on_order_status_changed (OM:148-171) as it applies to       A10 STUDY 5.5         P4 (studied:\n"
    "       exit-leg orders rows (A10 studied it for the entry lifecycle)        (entry side only)     exit legs,\n"
    "                                                                                                  D-52 D1)\n")
rep("FH-11  LIM.ExitLegsResult LIM:74-109; TgtOnlyResult LIM:113-133             P5-S009               P1; P2",
    "FH-11  LIM.ExitLegsResult LIM:73-109; TgtOnlyResult LIM:112-128             P5-S009               P1; P2")
open(OUT, 'w', encoding='utf-8').write(t)
print('written', OUT)
