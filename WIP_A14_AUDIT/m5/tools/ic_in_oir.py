import re,sys
t=open(sys.argv[1],encoding='utf-8').read().split('\n')
cur=None;d={}
for l in t:
    m=re.match(r'^#{2,5} .*?\b(A(?:12|13|16|17|20))\b',l)
    m2=re.match(r'^#{2,5} .*?\b(A\d\d)\b',l)
    if m2: cur=m2.group(1)
    if cur in('A12','A13','A16','A17','A20'):
        for x in re.findall(r'IC-\d+',l): d.setdefault(cur,set()).add(x)
for k in d: print(k,sorted(d[k]))
