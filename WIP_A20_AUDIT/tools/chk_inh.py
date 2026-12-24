# compare inh_a / inh_r with the ledger's dispositions
import re,sys
H=open(sys.argv[1],encoding='utf-8').read()
def sec(a,b): 
    i=H.index(a); return H[i:H.index(b,i)]
led={}
for a,b,c in (('## 2.','## 3.',1),('## 3.','### 3.1',0),('## 4.','## 5.',1),('### 5.1','## 6.',1)):
    for l in sec(a,b).splitlines():
        x=[y.strip() for y in l.strip().strip('|').split(' | ')]
        if len(x)>5 and x[-1].strip(' |') in 'ARC' and x[-1]: led[x[c]]=x[-1].strip(' |')
n={k:sum(v==k for v in led.values()) for k in 'ARC'}; print('LEDGER sections 2-4',len(led),n)
def items(p):
    o=set()
    for l in open(p,encoding='utf-8'):
        k=l.split(' | ')[0].strip(); t=k.split(' ')[0]
        for m in ([k] if re.match(r'A\d\d-\d\d$',k) else [t+' '+z for z in re.sub(r'^A\d\d ','',k).split(', ')]): o.add(m)
    return o
A,R=items('tpl/inh_a.txt'),items('tpl/inh_r.txt')
print('A missing',sorted(k for k,v in led.items() if v=='A' and k not in A)); print('A extra',sorted(k for k in A if led.get(k)!='A'))
print('R missing',sorted(k for k,v in led.items() if v=='R' and k not in R)); print('R extra',sorted(k for k in R if led.get(k)!='R'))
print('C',sorted(k for k,v in led.items() if v=='C'))
