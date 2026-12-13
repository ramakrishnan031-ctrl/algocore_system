"""Section B mechanical tests: IDs, order, Check lines, unchanged texts, Draft wording quotes."""
import sys, re, difflib
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
verbose = '-v' in sys.argv
only = [int(a) for a in sys.argv[1:] if a.isdigit()]
def strip_q(ln):
    return re.sub(r'^\s*>( |$)', '', ln)
for p in (only or range(1, 8)):
    D = blocks(lines(PARTS[p][0]), p); EL = lines(PARTS[p][2]); E = blocks(EL, p)
    V = check_verdicts(p)
    dids = [b[0] for b in D]; eids = [b[0] for b in E]
    es = [i for i in eids if '-S' in i]; em = [i for i in eids if '-M' in i]
    print('== P%d: draft %d ids (unique %d); ev S %d (unique %d), M %s' % (p, len(dids), len(set(dids)), len(es), len(set(es)), em))
    print('   S order equal to draft order:', es == dids)
    dmap = {b[0]: b for b in D}
    stats = {'unchanged_ok':0,'unchanged_diff':0,'changed':0,'added':0}
    for id_, ln, blk in E:
        fin, segs = split_ev(blk)
        kinds = [s[0] for s in segs]
        marks = [norm(' '.join(s[1])) for s in segs if s[0]=='mark']
        chk = [s for s in segs if s[0]=='check']
        res = [norm(' '.join(s[1])) for s in segs if s[0]=='res']
        dws = [i for i,s in enumerate(segs) if s[0]=='dw']
        if '-M' in id_:
            stats['added'] += 1
            if chk: print('   %s L%d: has a Check line' % (id_, ln))
            continue
        verdict, note, cl = V[id_]
        # Check line verbatim
        if len(chk) != 1:
            print('   %s L%d: %d Check segments' % (id_, ln, len(chk)))
        else:
            got = ' '.join(x.strip() for x in chk[0][1])
            exp = 'Check (P%d CHECK A): %s — %s' % (p, verdict, note)
            if got != exp:
                tag = 'WS-only' if norm(got)==norm(exp) else 'TEXT'
                print('   %s L%d: Check line differs (%s) [check L%d]' % (id_, ln, tag, cl))
                if verbose or tag=='TEXT':
                    for d in difflib.ndiff([exp], [got]):
                        if d[0] in '?': continue
                        print('      ', d[:400])
        dtext = norm(' '.join(dmap[id_][2]))
        ftext = norm(' '.join(fin))
        changed = bool(marks) or bool(dws)
        if not changed:
            if ftext == dtext:
                stats['unchanged_ok'] += 1
            else:
                stats['unchanged_diff'] += 1
                print('   %s L%d: UNCHANGED-FORM BUT TEXT DIFFERS from draft L%d' % (id_, ln, dmap[id_][1]))
                sm = difflib.SequenceMatcher(None, dtext.split(), ftext.split())
                for op,a1,a2,b1,b2 in sm.get_opcodes():
                    if op!='equal': print('      %s: draft[%s] -> ev[%s]' % (op, ' '.join(dtext.split()[a1:a2])[:300], ' '.join(ftext.split()[b1:b2])[:300]))
            if verdict.startswith('CORRECTED'):
                print('   %s L%d: verdict %s but statement carried unchanged (res=%d)' % (id_, ln, verdict, len(res)))
        else:
            stats['changed'] += 1
            if verdict == 'CONFIRMED' and not any('E4' in m or 'binding' in m for m in marks):
                print('   %s L%d: changed, verdict CONFIRMED, no E4/BC marker: %s' % (id_, ln, marks))
            if verdict.startswith('CORRECTED') and not any('corrected at check' in m for m in marks):
                print('   %s L%d: verdict CORRECTED but no check marker: %s' % (id_, ln, marks))
            for m in marks:
                if 'corrected at check' in m and m != '(corrected at check: P%d CHECK A, %s)' % (p, id_):
                    print('   %s L%d: odd check marker %r' % (id_, ln, m))
            # Draft wording
            for di in dws:
                head = norm(' '.join(segs[di][1]))
                q = []
                k = di + 1
                while k < len(segs) and segs[k][0] == 'q':
                    q += [strip_q(x) for x in segs[k][1]]; k += 1
                qn = norm(' '.join(q))
                if head == 'Draft wording:':
                    if qn != dtext:
                        print('   %s L%d: Draft wording quote != draft text (draft L%d)' % (id_, ln, dmap[id_][1]))
                        sm = difflib.SequenceMatcher(None, dtext.split(), qn.split())
                        for op,a1,a2,b1,b2 in sm.get_opcodes():
                            if op!='equal': print('      %s: draft[%s] -> quote[%s]' % (op, ' '.join(dtext.split()[a1:a2])[:200], ' '.join(qn.split()[b1:b2])[:200]))
                else:
                    # table rows: each quoted non-empty line must be a line of the draft block
                    draw = [norm(x) for x in dmap[id_][2]]
                    for x in q:
                        if x.strip() and norm(x) not in draw:
                            print('   %s L%d: %s quoted line not in draft block: %s' % (id_, ln, head, x[:160]))
            if verbose:
                print('   %s L%d changed; marks=%s; res=%d; dw=%s' % (id_, ln, marks, len(res), [norm(" ".join(segs[i][1])) for i in dws]))
    print('   stats', stats)
