import sys, re
sys.path.insert(0, '/home/claude/a10_fieldwork/STEP9/check/work'); import lib
A = lib.lines('AUDIT'); R = lib.rec(); E = lib.oir_entries()
print('entries', len(E), sorted(E)[:2], sorted(E)[-1]); print('fields', list(E['A10-01'].keys()))
for i,l in enumerate(R,1):
    m = re.match(r'- \*\*Part (A[ESLX]), (\S+) \((.*?)\)\*\* \(AUDIT (\d\.\d), line (\d+)\): "(.*)" — (.*); status: "(.*)"\.$', l)
    if not m: continue
    part, q, recs, sec, ln, qtext, mid, status = m.groups(); ln=int(ln)
    src = A[ln-1]
    inline = qtext in src
    # also check in section 11 repeated
    in11 = any(qtext in A[j] for j in range(2222,2308))
    ents = re.findall(r'A10-\d+', mid)
    st_ok = [e for e in ents if status in E[e].get('Status',(0,''))[1]]
    print(i, part, q, 'q@line', inline, 'in11', in11, 'entries', ents, 'status found in', st_ok)
