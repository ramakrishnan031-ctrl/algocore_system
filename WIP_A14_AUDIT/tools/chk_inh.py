# compare tpl/inh_a, inh_r, inh_c, oir and points with the ledger (A14): python3 -I -B tools/chk_inh.py LEDGER
import re,sys
H=open(sys.argv[1],encoding='utf-8').read()
def sec(a,b):
    i=H.index(a); return H[i:H.index(b,i)]
led={};n={}
for a,b,exp in (('### 2.1 The 104','### 2.2'),('### 2.2 The 20','## 3.'),('## 4. The 46','## 5.')) and ((('### 2.1 The 104','### 2.2',104)),(('### 2.2 The 20','## 3.',20)),(('## 4. The 46','## 5.',46))):
    k={'A':0,'R':0,'C':0}
    for l in sec(a,b).splitlines():
        if not re.match(r'\| \d+ \|',l): continue
        x=[y.strip() for y in l.strip().strip('|').split(' | ')]; d=x[-1].strip(' |'); assert d in 'ARC',l[:80]
        if x[1] in led: print('TWICE IN LEDGER',x[1],led[x[1]],d)
        led[x[1]]=d; k[d]+=1; n[x[1]]='MATCH' if x[3].startswith('MATCH') else 'UNKNOWN' if x[3].startswith('UNKNOWN') else 'MERGED' if x[3].startswith('MERGED') else 'ISSUE'
    print(a,k,sum(k.values())); assert sum(k.values())==exp
print('LEDGER ITEMS',len(led),{k:sum(v==k for v in led.values()) for k in 'ARC'})
def items(p):
    o=[l.split(' | ')[0].strip() for l in open(p,encoding='utf-8') if l.strip()]
    d=[x for x in o if o.count(x)>1]
    if d: print('DOUBLE',p,sorted(set(d)))
    return set(o)
for d,p in (('A','tpl/inh_a.txt'),('R','tpl/inh_r.txt'),('C','tpl/inh_c.txt')):
    I=items(p); print(d,len(I),'missing',sorted(k for k,v in led.items() if v==d and k not in I),'extra',sorted(k for k in I if led.get(k)!=d))
    print('  kinds',{q:sum(n[k]==q for k in I if k in n) for q in ('ISSUE','UNKNOWN','MATCH','MERGED')}, 'MATCH:',', '.join(k for k in led if k in I and n[k]=='MATCH'))
o=set(re.findall(r'^\| (A\d\d-\d\d) \|',sec('## 3. The 15','## 4.'),re.M)); I=items('tpl/oir.txt'); print('OIR',len(o),'missing',sorted(o-I),'extra',sorted(I-o))
