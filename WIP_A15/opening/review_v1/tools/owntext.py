"""All AUDIT records whose Owner text names TOPIC (three layouts: Owner bullet, Owner column, result cell that names the owners).
Second, independent count. Usage: python3 -I -B owntext.py CLONE TOPIC"""
import re,glob,sys
root,T=sys.argv[1:3]; P=re.compile(rf'\b{T}\b')
TW=root+"/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
ID=r"([A-Z]{1,3}-?\d+[a-z]?)"
cells=lambda l:[x.strip() for x in re.split(r"(?<!\\)\|",l.rstrip("\n"))[1:-1]]
def run():
    out={}
    for f in sorted(glob.glob(TW+"*/A*_AUDIT_20*.md")):
        t=f.split('/')[-1][:3]; L=open(f,encoding='utf-8').read().split('\n'); cur=None; hdr=None; r=out.setdefault(t,{})
        for i,l in enumerate(L):
            h=re.match(r"(?:#{2,6} +(?:\d[\d.]* +)?|\- |\*\*)[`*]*"+ID+r"\b",l)
            if h: cur=h.group(1)
            if re.match(r"\s*[-*] +[`*]*Owner",l):
                j=i; txt=l
                while j+1<len(L) and L[j+1].strip() and not re.match(r"\s*[-*] ",L[j+1]) and not L[j+1].startswith(('#','|')): j+=1; txt+=' '+L[j].strip()
                if P.search(txt) and (cur not in r or r[cur][1].startswith('[')): r[cur]=(i+1,txt.strip())
            if l.startswith('|'):
                c=cells(l)
                if c and all(re.fullmatch(r':?-+:?',x) for x in c): hdr=cells(L[i-1]); continue
                if hdr and c and len(c)==len(hdr):
                    m=re.match(r"[`*]*"+ID+r"\b",c[0])
                    if m and not re.fullmatch(r"A\d\d",m.group(1)):
                        for k,x in sorted(enumerate(hdr),key=lambda q:'owner' not in q[1].lower()):
                            if re.search(r"owner|result|classif",x.lower()) and P.search(c[k]): r.setdefault(m.group(1),(i+1,f"[{x[:30]}] "+c[k]))
            else: hdr=None
    return out
if __name__=='__main__':
    for t,r in run().items():
        print(t,len(r)); 
        for k,(n,x) in r.items(): 
            print('  ',k,n,re.search(r'.{0,60}\b'+T+r'\b.{0,60}',x).group(0))
