# fx.py LIST : blocks separated by a line "===": "ID ||| old ||| new"; ID = record, MATCH row, IS-nnn, IC-nn or a file path below the audit folder. Each old must occur once in its place.
import sys,glob,re
BAK={}
def load(f):
    if f not in BAK: BAK[f]=open(f,encoding='utf-8').read()
    return BAK[f]
recs=['draft/sd_1.md','draft/jr_1.md','draft/cw_1.md']; rows=['draft/sd_match.md','draft/jr_match.md','draft/cw_match.md']; iss=sorted(glob.glob('is_rows/f*.txt')); bad=0; n=0
def seg(i):
    if '/' in i: return i,0,len(load(i))
    if i.startswith('IS-') or i.startswith('IC-'):
        for f in (iss if i[:2]=='IS' else ['ic/ic.txt']):
            t=load(f); m=re.search(r'^'+i+r' \|.*$',t,re.M)
            if m: return f,m.start(),m.end()
    for f in rows:
        t=load(f); m=re.search(r'^\| '+i+r' \|.*$',t,re.M)
        if m: return f,m.start(),m.end()
    for f in recs:
        t=load(f); m=re.search(r'^##### '+i+r' .*?(?=^##### |\Z)',t,re.M|re.S)
        if m: return f,m.start(),m.end()
    raise SystemExit('NO PLACE '+i)
for b in open(sys.argv[1],encoding='utf-8').read().split('\n===\n'):
    b=b.strip('\n')
    if not b.strip() or b.startswith('#!'): continue
    p=[z.strip('\n') for z in b.split(' ||| ')]
    if len(p)!=3: print('BAD BLOCK',b[:100]); bad+=1; continue
    i,o,w=p; f,s,e=seg(i); t=load(f); x=t[s:e]
    if o=='T:':
        nl=x.index('\n'); BAK[f]=t[:s]+'##### '+i+' — '+w+x[nl:]+t[e:]; n+=1; continue
    if o[:2] in ('F:','+:','P:'):
        m=re.search(r'^- \*\*'+re.escape(o[2:])+r':\*\* (.*)$',x,re.M)
        if not m: print('NO FIELD',i,o); bad+=1; continue
        v={'F:':w,'+:':m.group(1)+' '+w,'P:':w+' '+m.group(1)}[o[:2]]
        BAK[f]=t[:s]+x[:m.start(1)]+v+x[m.end(1):]+t[e:]; n+=1; continue
    c=x.count(o)
    if c!=1: print('COUNT',c,i,'::',o[:110]); bad+=1; continue
    BAK[f]=t[:s]+x.replace(o,w)+t[e:]; n+=1
print('EDITS',n,'BAD',bad)
if not bad:
    for f,t in BAK.items(): open(f,'w',encoding='utf-8').write(t)
    print('WRITTEN')
