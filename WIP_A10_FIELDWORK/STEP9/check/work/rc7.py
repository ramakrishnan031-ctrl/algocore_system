# Checker's re-check of step-9 C7: AUDIT section 10 against the parts' n.5 handoff rows.
import sys,re,collections;sys.path.insert(0,'.')
import lib
A=lib.lines('AUDIT')
der=collections.defaultdict(lambda: collections.defaultdict(set))
for sec,part in (('5.5','AE'),('6.5','AS'),('7.5','AL'),('8.5','AX')):
    s=[i for i,l in enumerate(A) if l.startswith('### '+sec)][0]; e=[i for i,l in enumerate(A) if i>s and l.startswith('#')][0]
    for i in range(s,e):
        l=A[i]
        if not l.startswith('| A') : continue
        c=[x.strip() for x in re.split(r'(?<!\\)\|',l)[1:-1]]
        tos=re.findall(r'\bA\d\d\b',c[0])
        recs=set(re.findall(r'\b'+part+r'-\d+\b',c[-1]))
        sec_ref=re.findall(r'section \d\.\d',c[-1])
        for t in tos:
            if t=='A10': continue
            der[t][part]|=recs
            if not recs and sec_ref: der[t][part].add('('+sec_ref[0]+')')
row={}
for i in range(2206,2220):
    c=[x.strip() for x in A[i].split('|')[1:-1]]
    if c and re.match(r'A\d\d$',c[0]):
        d=collections.defaultdict(set)
        for m in re.finditer(r'(A[ESLX]) \(([^)]*(?:\([^)]*\)[^)]*)*)\)',c[1]):
            d[m.group(1)]|=set(re.findall(r'A[ESLX]-\d+',m.group(2))) or {'('+m.group(2)+')'}
        row[c[0]]=d
print('section 10 topics',sorted(row)); print('derived topics',sorted(der))
for t in sorted(set(row)|set(der)):
    a={p:sorted(v) for p,v in row.get(t,{}).items()}; b={p:sorted(v) for p,v in der.get(t,{}).items() if v}
    print(t,'EQUAL' if a==b else ('DIFF', a, b))
