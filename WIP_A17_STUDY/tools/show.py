# show.py: print cited lines (path:a-b ...) of the read-only copy, cut and masked
import sys,re
W=200
def mask(s):
    s=re.sub(r'\b(?!127\.|0\.0\.0\.0)\d{1,3}(\.\d{1,3}){3}\b','<ADDR>',s)
    s=re.sub(r'SHA'+r'256:\S+','<FP>',s); s=re.sub(r'\b[A-Z]{2,4}\d{3,6}\b','<ACCT>',s)
    s=re.sub(r'[\w.+-]+@[\w-]+\.[\w.]+','<MAIL>',s)
    return s
for a in sys.argv[1:]:
    if a.startswith('-w'): W=int(a[2:]); continue
    p,_,r=a.rpartition(':')
    try: L=open('/home/user/a17/legacy/'+p,encoding='utf-8',errors='replace').read().split('\n')
    except Exception as e: print('!!',p,e); continue
    print('##',p,r)
    for q in r.split(','):
        x,_,y=q.partition('-'); y=y or x
        for i in range(int(x),int(y)+1):
            if i<=len(L): print(i,mask(L[i-1].rstrip())[:W])
