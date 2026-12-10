import sys, re
sys.path.insert(0, '/home/claude/a10_fieldwork/STEP9/check/work'); import lib
A = lib.lines('AFR'); R = lib.rec()
for i,l in enumerate(R,1):
    m = re.match(r'\| ((?:AE|AS|AL|AX)-\d+) \| (.*) \(Audit Findings Register line (\d+)\) \| (A10-\d+) \|$', l)
    if not m: continue
    rid, clause, ln, ent = m.groups(); ln=int(ln)
    src = A[ln-1]
    ok1 = clause in src
    starts = src.lstrip('- ').startswith(f'**{rid}') or rid in src[:40]
    ok3 = ('The finding\'s classification is unchanged, and ' + clause) in src
    print(i, rid, 'clause-in-line' if ok1 else 'CLAUSE NOT IN LINE', 'prefixed' if ok3 else 'NOT AFTER PREFIX', 'rid@start' if starts else 'RID?', ent, (ent in src))
