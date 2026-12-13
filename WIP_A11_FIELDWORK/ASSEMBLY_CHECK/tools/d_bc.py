"""Section D: BC-01 and BC-02 binding texts against the evidence files and the STUDY (exact and whitespace-joined)."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
R = lines('inputs/assembly/A11_ASSEMBLY_BINDING_CORRECTIONS_RECORD_REV1.md')
def binding(after):
    i = next(k for k, l in enumerate(R) if l.startswith(after))
    out = []
    j = i + 1
    while True:
        out.append(R[j][2:]); 
        if R[j].rstrip().endswith('"') and j > i + 1 or (j == i + 1 and R[j].rstrip().endswith('"') and R[j].count('"') >= 2 and len(out) > 1):
            break
        j += 1
    t = '\n'.join(out)
    assert t.startswith('"') and t.endswith('"')
    return t[1:-1].replace('[[', '').replace(']]', ''), i + 2
S = lines('ASSEMBLY/A11_STUDY_2026-12-12.md')
for bc, after, p, sid in (('BC-01', 'P3-S033 as it must read', 3, 'P3-S033'), ('BC-02', 'P4-S145 as it must read', 4, 'P4-S145')):
    bt, bl = binding(after)
    blk = next(b for b in blocks(lines(PARTS[p][2]), p) if b[0] == sid)
    fin, segs = split_ev(blk[2])
    ev = [fin[0][len('- %s ' % sid):]] + [x[2:] if x.startswith('  ') else x for x in fin[1:]]
    while ev and ev[-1].strip() == '': ev.pop()
    evt = '\n'.join(ev)
    print(bc, 'record from L%d, %d chars; evidence %s L%d' % (bl, len(bt), sid, blk[1]))
    print('  evidence exact (line breaks kept):', evt == bt, '| joined:', norm(evt) == norm(bt), '| chars', len(evt))
    if norm(evt) != norm(bt):
        a, b = norm(evt), norm(bt); k = next(i for i in range(min(len(a), len(b))) if a[i] != b[i]) if a != b else -1
        print('  first difference at', k, repr(a[k-40:k+40]), repr(b[k-40:k+40]))
    # STUDY: every quote block whose joined text contains the binding text's first 60 chars
    key = norm(bt)[:60]
    i = 0; found = 0
    while i < len(S):
        if S[i].startswith('>'):
            j = i
            while j < len(S) and S[j].startswith('>'): j += 1
            q = '\n'.join(re.sub(r'^> ?', '', x) for x in S[i:j])
            if key in norm(q) or norm(bt)[-60:] in norm(q):
                found += 1
                qq = q
                m = re.match(r'^(P\d-S\d{3}) ', qq)
                if m: qq = qq[len(m.group(0)):]
                print('  STUDY quote L%d-%d: exact %s | joined %s | contains %s' % (i + 1, j, qq == bt, norm(qq) == norm(bt), norm(bt) in norm(q)))
                if norm(bt) not in norm(q):
                    a, b = norm(q), norm(bt)
                    print('   ', repr(a[:200]))
            i = j
        else:
            i += 1
    # any other STUDY line mentioning the statement
    print('  STUDY lines citing %s:' % sid, [k + 1 for k, l in enumerate(S) if sid in l])
