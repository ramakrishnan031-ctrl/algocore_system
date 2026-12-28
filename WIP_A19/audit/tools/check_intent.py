import re,subprocess,sys
P='/home/user/a19plain/'; A='/home/user/a19/WIP_A19/audit/'
def norm(s):
    s=re.sub(r'[*`\\⛔⭐️⚠🔴]','',s)
    s=re.sub(r'(?m)^\s*(>|#+|-|│|\|)+\s*',' ',s)
    s=s.replace('≈','').replace('"','')
    return re.sub(r'\s+',' ',s).strip().lower()
def rows():
    for l in open(A+'asm/intent.txt'):
        if l.startswith('IS-'):
            a=l.rstrip('\n').split(' | ',3); assert len(a)==4,l; yield a
def text(src,lines):
    if src.startswith('commit'):
        return '\n'.join(subprocess.run(['git','log','-1','--format=%B',h],cwd='/home/user/a19hist.git',capture_output=True,text=True).stdout for h in re.findall(r'`([0-9a-f]{7,8})`',src))
    f=re.findall(r'`([^`]+)`',src)[0]; L=open(P+f,encoding='utf-8',errors='replace').read().split('\n'); out=[]
    for a,b in re.findall(r'L(\d+)(?:-(\d+))?',lines):
        a=int(a); b=int(b or a); assert b<=len(L),(src,b); out+=L[a-1:b]
    return '\n'.join(out)
if __name__=='__main__':
    n=bad=0
    for i,s,l,t in rows():
        T=norm(text(s,l))
        for q in re.findall(r'"([^"]+)"',t):
            n+=1
            if norm(q) not in T: bad+=1; print(i,'NOT FOUND:',q)
    print('quotes',n,'bad',bad)
