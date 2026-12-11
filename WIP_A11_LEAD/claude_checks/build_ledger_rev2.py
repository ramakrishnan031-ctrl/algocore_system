"""Ledger Revision 2: (1) four entries whose AFR rows contain escaped pipes ('\\|') get their Classification, Status and
Treatment fields re-read with a pipe-safe split (the Revision 1 builder split on every '|'); (2) three line ranges in
table L3 corrected at the baseline (found in Claude's check of the Round 1 drafts). Nothing else changes."""
import re, sys
T = sys.argv[1]  # HH:MM IST
SRC = '/home/user/a11_fieldwork/inputs/A11_INHERITED_HANDOFF_LEDGER_REV1_2026-12-11.txt'
OUT = '/home/user/a11_fieldwork/round1/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt'
AFR = '/home/user/algocore_system/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_2026-11-06.md'
A = open(AFR, encoding='utf-8').read().split('\n')
def cells(l): return [c.strip() for c in re.split(r'(?<!\\)\|', l.strip().strip('|'))]
def short(s, n):
    s = ' '.join((s or '').split())
    return s if len(s) <= n else s[:n - 1].rstrip() + '…'
def hdr_for(n):
    for i in range(n - 1, 0, -1):
        if A[i - 1].startswith('| Finding ID'):
            return cells(A[i - 1])
t = open(SRC, encoding='utf-8').read()
L = t.split('\n')
fixes = {'L1-057': 970, 'L1-062': 1018, 'L1-090': 1748, 'L1-093': 1874}
for lid, afrl in fixes.items():
    h = hdr_for(afrl); r = cells(A[afrl - 1]); assert len(h) == len(r) == 15, (lid, len(h), len(r))
    d = dict(zip(h, r))
    cls, st, tr = d['Classification'], d['Status'], d['Agreed treatment (Phase 2 input), or OPEN']
    i = next(k for k, l in enumerate(L) if l.startswith(lid + ' '))
    ci = next(k for k in range(i, i + 6) if L[k].startswith('   Classification: '))
    si = next(k for k in range(i, i + 6) if L[k].startswith('   Status: '))
    L[ci] = f"   Classification: {short(cls, 150)}"
    L[si] = f"   Status: {short(st, 150)}  |  Treatment: {short(tr, 120)}"
t2 = '\n'.join(L)
reps = [("       (OP:1955-1966; docstring OP:1925-1928)", "       (OP:1948-1959; docstring OP:1931-1933)"),
        ("FEE:121-211 (DELIVERY branch FEE:150-175    ", "FEE:121-211 (DELIVERY branch FEE:151-177    "),
        ("       to cnc_gtt.place_for_fill)", "       to cnc_gtt.place_for_fill; its comment FEE:146-150)"),
        ("FH-21  OP._ExitRetryParams OP:454-477 and", "FH-21  OP._ExitRetryParams OP:453-472 and")]
for a, b in reps:
    assert t2.count(a) == 1, a
    t2 = t2.replace(a, b)
old_title = "A11 INHERITED-HANDOFF LEDGER, REVISION 1 (for ChatGPT's review)"
assert t2.startswith(old_title)
t2 = t2.replace(old_title, "A11 INHERITED-HANDOFF LEDGER, REVISION 2 (for ChatGPT's review)", 1)
anchor = "version. This ledger is a working file for review; it is not kept in the repository (D-17).\n"
assert t2.count(anchor) == 1
note = (anchor +
 f"Revision 2: 11-Dec-2026, {T} IST, after Claude's check of the Round 1 drafts (P1 and P2 writers):\n"
 "(1) Four L1 entries had their Classification, Status and Treatment fields shifted, because their Audit Findings\n"
 "Register rows contain escaped pipes ('\\|') and the Revision 1 builder split every '|'. Re-read with a pipe-safe split:\n"
 "L1-057 (A05 LF-12), L1-062 (A05 IN-03), L1-090 (A09 GA-02) and L1-093 (A10 AS-11). The same check found no other\n"
 "effect: the IDs of the owner rows, the 100 L1 and 9 L2 items, the 54 M1 records, the L4 entries and every count are\n"
 "unchanged.\n"
 "(2) Table L3 line ranges corrected at the baseline: FH-03 the CANCELLED/REJECTED/FAILED/EXPIRED exit-leg skip is\n"
 "OP:1948-1959 (docstring OP:1931-1933), not OP:1955-1966 (docstring OP:1925-1928); FH-08 the DELIVERY branch is\n"
 "FEE:151-177 with its comment FEE:146-150, not FEE:150-175; FH-21 _ExitRetryParams is OP:453-472 (decorator L453),\n"
 "not OP:454-477. The same ranges in the part plan (Revision 1, sections B and D and annex 2) are superseded by these.\n"
 "FH-38's OP:4677-4701 are the SL and TGT blocks inside _persist_entry_orders (the method spans OP:4637-4706), as the\n"
 "row and D-52 describe them; unchanged.\n")
t2 = t2.replace(anchor, note, 1)
open(OUT, 'w', encoding='utf-8').write(t2)
print('written', OUT)
