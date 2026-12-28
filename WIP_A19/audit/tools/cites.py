"""cites.py: every `file` Lnn of the records: does the file exist, does the line exist; prints the first line of each range. Then the quoted words of the records against the sources."""
import re,os,sys,glob
A='/home/user/a19/WIP_A19/audit/'; P='/home/user/a19plain/'; sys.path[:0]=[A+'tools','/home/user/a19/WIP_A19/study/tools']
import check_intent as ci
files=[os.path.relpath(os.path.join(d,f),P) for d,_,fs in os.walk(P) for f in fs]
def loc(n):
    c=[f for f in files if f==n] or [f for f in files if f.endswith('/'+n)]
    if len(c)>1:
        for pre in ('tests/unit/','tests/integration/','tests/crash_test/','scripts/'):
            d=[f for f in c if f==pre+n]
            if d: return d[0]
    return c[0] if len(c)==1 else None
bad=n=0; seen=set(); al=''
for f in ['rec_ru_gu','rec_ee','rec_un','rec_xt','rec_xs','rec_ts']:
    rid=''
    for l in open(A+f'asm/{f}.txt',encoding='utf-8'):
        if l.startswith('@@ '): rid=l[3:8]
        elif re.match(r'[A-Z]{2}-\d\d \| ',l): rid=l[:5]
        if re.match(r'(evid|xref|owner|intent|%%)',l): continue
        toks=re.finditer(r'`([\w./-]+\.(?:py|yaml|md|sql|txt|sh|service)|\.gitignore|deploy/hooks/[\w-]+)`((?:[ ,]*(?:\([^)`]*\))?[ ,]*(?:and )?L\d+(?:-\d+)?)*)',l)
        for t in toks:
            p=loc(t[1])
            if t[1]=='test_webhook.py' : p='scripts/test_webhook.py'
            if t[1]=='ct….yaml': continue
            if not p: print('NOFILE',rid,t[1]); bad+=1; continue
            L=open(P+p,encoding='utf-8',errors='replace').read().split('\n')
            for a,b in re.findall(r'L(\d+)(?:-(\d+))?',t[2]):
                n+=1; a=int(a); b=int(b or a)
                if b>len(L) or a>b: print('BADLINE',rid,p,a,b,len(L)); bad+=1; continue
                if '-v' in sys.argv: print(f'{rid} {t[1]} L{a}-{b}: {L[a-1].strip()[:70]} … {L[b-1].strip()[:50]}')
print('cites',n,'bad',bad)
# quotes in records
allsrc=None; q=0
IS={x[0]:ci.norm(ci.text(x[1],x[2])) for x in ci.rows()}
import subprocess
def big():
    return ci.norm('\n'.join(open(P+f,encoding='utf-8',errors='replace').read() for f in files if f.endswith(('.py','.md','.txt','.yaml','.sh','.sql')) and os.path.getsize(P+f)<3e6))
B=big()
for f in ['rec_ru_gu','rec_ee','rec_un','rec_xt','rec_xs','rec_ts']:
    for l in open(A+f'asm/{f}.txt',encoding='utf-8'):
        if l.startswith('@@ '): rid=l[3:8]
        for m in re.findall(r'"([^"]+)"',l):
            q+=1; x=ci.norm(m.replace('CT-','CT')); 
            if not any(x in v for v in IS.values()) and x not in B: print('QUOTE',rid,m)
print('quotes in records',q)
