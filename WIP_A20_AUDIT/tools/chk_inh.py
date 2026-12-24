# compare inh_a / inh_r with the ledger's dispositions (A20): python3 -I -B tools/chk_inh.py LEDGER
import re,sys
H=open(sys.argv[1],encoding='utf-8').read()
def sec(a,b):
    i=H.index(a); return H[i:H.index(b,i)]
led={}
for a,b in (('## 2. The 65','## 3.'),('## 4. The 19','### 4.1')):
    k=0
    for l in sec(a,b).splitlines():
        if not re.match(r'\| \d+ \|',l): continue
        x=[y.strip() for y in l.strip().strip('|').split(' | ')]; d=x[-1].strip(' |'); assert d in 'ARC',l[:80]
        assert x[1] not in led,x[1]; led[x[1]]=d; k+=1
    print(a,k)
led['A17 SE-11']='A'
n={k:sum(v==k for v in led.values()) for k in 'ARC'}; print('LEDGER',len(led),n)
def items(p):
    o=[l.split(' | ')[0].strip() for l in open(p,encoding='utf-8') if l.strip()]
    d=[x for x in o if o.count(x)>1]
    if d: print('DOUBLE',p,sorted(set(d)))
    return set(o)
A,R=items('tpl/inh_a.txt'),items('tpl/inh_r.txt')
print('A missing',sorted(k for k,v in led.items() if v=='A' and k not in A)); print('A extra',sorted(k for k in A if led.get(k)!='A'))
print('R missing',sorted(k for k,v in led.items() if v=='R' and k not in R)); print('R extra',sorted(k for k in R if led.get(k)!='R'))
print('C',sorted(k for k,v in led.items() if v=='C'))
