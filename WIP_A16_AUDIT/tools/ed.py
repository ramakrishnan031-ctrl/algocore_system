# ed.py FILE_WITH_EDITS : lines "file ||| old ||| new" ; each old must occur exactly once
import sys
ok=1
for l in open(sys.argv[1],encoding='utf-8').read().split('\n===\n'):
    if not l.strip(): continue
    f,a,b=[x for x in l.strip('\n').split(' ||| ')]
    t=open(f,encoding='utf-8').read(); n=t.count(a)
    if n!=1: print('COUNT',n,f,a[:90]); ok=0; continue
    open(f,'w',encoding='utf-8').write(t.replace(a,b))
print('OK' if ok else 'PROBLEMS')
