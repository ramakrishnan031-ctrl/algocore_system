# Checker's quotation check: every double-quoted span in the record must occur verbatim in a committed source.
import sys, subprocess, re, json
sys.path.insert(0, '/home/claude/a10_fieldwork/STEP9/check/work'); import lib
target = sys.argv[1] if len(sys.argv) > 1 else lib.REC
names = subprocess.run(['git','-C',lib.REPO,'ls-tree','-r','--name-only',lib.C],capture_output=True,text=True).stdout.split('\n')
names = [n for n in names if n.startswith('doc/') and n.endswith(('.md','.txt'))]
pri = {k: lib.src(k) for k in lib.P}
allsrc = {}
for n in names:
    try: allsrc[n] = lib.src(n)
    except Exception: pass
def where(s):
    hits = [k for k,v in pri.items() if s in v]
    if hits: return hits
    hits = [n.split('/')[-1] for n,v in allsrc.items() if s in v]
    return ['OTHER:'+h for h in hits]
L = open(target, encoding='utf-8').read().split('\n')
res = []
for i,l in enumerate(L, 1):
    if l.count('"') % 2: res.append((i,'ODD-QUOTES','',[]))
    parts = l.split('"')
    for j in range(1, len(parts), 2):
        s = parts[j]
        if not s.strip(): continue
        w = where(s)
        if w: res.append((i,'FOUND',s,w)); continue
        pieces = [p.strip() for p in re.split(r'\.\.\.|…', s) if p.strip()]
        if len(pieces) > 1 and all(where(p) for p in pieces):
            res.append((i,'FOUND-PIECES',s,sorted(set(sum([where(p) for p in pieces],[]))))); continue
        res.append((i,'NOTFOUND',s,[]))
out = '/home/claude/a10_fieldwork/STEP9/check/work/qcheck_out.json'
json.dump(res, open(out,'w'), ensure_ascii=False, indent=0)
import collections
print(collections.Counter(r[1] for r in res))
for r in res:
    if r[1] in ('NOTFOUND','ODD-QUOTES') or (r[1].startswith('FOUND') and all(x.startswith('OTHER:') for x in r[3])):
        print(r[0], r[1], repr(r[2][:200]), r[3][:3])
