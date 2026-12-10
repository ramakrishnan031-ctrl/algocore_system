# Checker's independent re-check of step-9 C2 (A10-41 details), C4 and D1.
import sys,re,collections;sys.path.insert(0,'.')
import lib
A=lib.lines('AUDIT'); F=lib.lines('AFR'); O=lib.lines('OIR'); E=lib.oir_entries()
row41=[l for l in O[5912:5960] if l.startswith('| A10-41 |')][0]
print('41 ids', "AX-06 (part AX's intent question Q2, asked as a question only; a MATCH, no treatment; batch-8 item 6)" in row41)
print('41 status', "History: OPEN QUESTION (part AX's Q2); Treatment: none (MATCH); Phase 2 consideration: carried forward, not approved" in row41)
print('b8 para', any('a MATCH with a recorded conflict that has no entry in this register' in F[i] for i in range(1774,1842)))
hist=collections.defaultdict(list)
for e in sorted(E):
    s=E[e]['Status'][1]
    m=re.match(r'History: (OPEN QUESTION(?: \([^)]*\))?|not asked)',s)
    hist['OPEN' if m and m.group(1).startswith('OPEN') else (m.group(1) if m else '?'+s[:40])].append(e)
print({k:(len(v),v) for k,v in hist.items()})
for e in ('A10-04','A10-07','A10-33','A10-34'): print(e, E[e]['Status'][1][:90])
print('AL-03 cell', any('the intent question Q2 (asked in item 2)' in F[i] for i in range(1846,1891) if F[i].startswith('| AL-03 |')))
# D1
for n,q in [(5993,"(a) intent (the AUDIT's question Q4, section 11.1): \"Was a trade record meant to exist for an R:R refusal too, as for every other refusal?\""),
            (6008,"presented as two answer fields, its question and source wording unchanged: (a) order behaviour: \"When the system could not obtain a current price, was the order meant to proceed without the slippage check, or should the order have been stopped until the check could be completed?\"; (b) operator visibility: \"When the slippage check could not be completed, was the operator meant to be notified that the check had been skipped?\""),
            (6038,"(a) intent (the AUDIT's question Q2, section 11.1): \"The early build note said the order step should refuse an order with a zero quantity, a zero or negative price, or an unknown intent before writing anything. Was that early check still wanted?\""),
            (6053,"presented as two answer fields, its question and source wording unchanged: (a) trade record: \"Was the trade record meant to show the price actually sent?\"; (b) stop, target and size: \"Were the stop, target or size meant to follow the new price, or stay as calculated at the signal?\"")]:
    print('OIR',n,q in O[n-1])
for n,q in [(984,'Was a trade record meant to exist for a reward-to-risk refusal too?'),(2252,'Was a trade record meant to exist for a reward-to-risk refusal too?'),
            (983,'Was the order meant to go ahead without the check in that case, and should a skipped check have been visible to you?'),(2251,'Was the order meant to go ahead without the check in that case, and should a skipped check have been visible to you?'),
            (982,'An early build note for the order placer said it should refuse an order with a zero quantity, a zero or negative price, or an unknown intent before writing anything. The final system writes the trade record first and leaves the checking to the broker connection. Was the early check still wanted?'),(2250,'An early build note for the order placer said it should refuse an order with a zero quantity, a zero or negative price, or an unknown intent before writing anything. The final system writes the trade record first and leaves the checking to the broker connection. Was the early check still wanted?'),
            (981,'Was the trade record meant to show the price actually sent, and were the stop, target or size meant to follow the new price, or stay as calculated at the signal?'),(2249,'Was the trade record meant to show the price actually sent, and were the stop, target or size meant to follow the new price, or stay as calculated at the signal?')]:
    print('AUDIT',n,q in A[n-1])
# verbatim check of other entries' questions against AUDIT 11 lines
Q={}
for i in range(2223,2307):
    for m in re.finditer(r'\*\*((?:AS-)?Q\d)\*\*',A[i]): Q.setdefault(i+1,[]).append(m.group(1))
print('question lines in 11:',Q)
