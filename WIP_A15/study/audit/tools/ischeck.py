"""Checks each quoted part of is.tsv against the baseline text or commit message."""
import re,subprocess,sys
R='/home/user/a15/plain/';G='/home/user/a15/hist/snap.git'
nz=lambda t:re.sub(r'\s+',' ',re.sub(r'(?m)^\s*(#:?|\*|--|>)\s?','',t).replace('**','').replace('`',''))
bad=n=0
for ln in open('/home/user/a15/study/audit/is.tsv'):
    if not ln.startswith('IS-'): continue
    i,f,l,t=ln.rstrip('\n').split('\t')
    if f.startswith('MSG:'):
        src='\n'.join(subprocess.run(['git','-C',G,'show','-s','--format=%B',h],capture_output=True,text=True).stdout for h in re.findall(r'MSG:(\w+)',f))
    else:
        L=open(R+f).read().split('\n'); src=''
        if l.startswith('L'):
            for a in re.findall(r'L(\d+)(?:-L?(\d+))?',l): src+='\n'.join(L[int(a[0])-1:int(a[1] or a[0])])+'\n'
        else: src='\n'.join(L)
    s=nz(src)
    for q in re.findall(r'"([^"]+)"',t):
        n+=1
        for part in re.split(r'\s*\.\.\.\s*',q):
            if nz(part).strip() not in s: bad+=1;print(i,f,l,'NOT FOUND:',part)
print('quotes',n,'bad',bad)
