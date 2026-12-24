"""Apply edits to the draft records. Usage: setf.py DRAFTDIR EDITFILE...
Blocks: '#T ID' new title text (without the class in brackets kept as given);
'#F ID | Field' new field text; '#S ID | Field-or-column' old '=>' new; '#C ID | n' new cell;
'#N file' append record text; '#D ID' delete row."""
import sys,re,glob,os
d=sys.argv[1]; files={f:open(f,encoding='utf8').read() for f in sorted(glob.glob(d+'/*.md'))}
def find(i):
    for f,t in files.items():
        m=re.search(r'^##### '+i+r' — .*$',t,re.M)
        if m: return f,'R',m
        m=re.search(r'^\| '+i+r' \|.*$',t,re.M)
        if m: return f,'M',m
    raise SystemExit('NOT FOUND '+i)
def body(f,m):
    t=files[f]; e=re.search(r'^(##### |\| )',t[m.end():],re.M)
    return m.start(), (m.end()+e.start()) if e else len(t)
def field(f,m,name):
    a,b=body(f,m); r=re.search(r'^- \*\*'+re.escape(name)+r':\*\* (.*)$',files[f][a:b],re.M)
    if not r: raise SystemExit('NO FIELD %s'%name)
    return a+r.start(1),a+r.end(1)
n=0
for ef in sys.argv[2:]:
    src=open(ef,encoding='utf8').read()
    parts=re.split(r'^#([TFSCND]) (.*)$',src,flags=re.M)
    for k in range(1,len(parts),3):
        op,arg,txt=parts[k],parts[k+1].strip(),parts[k+2].strip('\n')
        if op=='N':
            f=os.path.join(d,arg); files[f]=files[f].rstrip('\n')+'\n\n'+txt.strip()+'\n'; n+=1; continue
        i,_,rest=arg.partition(' | '); f,kind,m=find(i.strip())
        if op=='D':
            assert kind=='M'; files[f]=files[f].replace(m.group(0)+'\n','',1) if m.group(0)+'\n' in files[f] else files[f].replace('\n'+m.group(0),'',1); n+=1; continue
        if '\n' in txt.strip() and op in 'TFC': raise SystemExit('MULTILINE %s %s'%(op,arg))
        txt=txt.strip()
        if op=='T':
            assert kind=='R'; new='##### %s — %s'%(i,txt); files[f]=files[f][:m.start()]+new+files[f][m.end():]
        elif op=='F':
            a,b=field(f,m,rest); files[f]=files[f][:a]+txt+files[f][b:]
        elif op=='C':
            c=m.group(0).split(' | '); assert len(c)==6,(i,len(c)); j=int(rest)
            c[j]=txt+(' |' if j==5 else ''); files[f]=files[f][:m.start()]+' | '.join(c)+files[f][m.end():]
        elif op=='S':
            old,new=[x.strip() for x in txt.split('\n=>\n')] if '\n=>\n' in txt else (_ for _ in ()).throw(SystemExit('NO => '+arg))
            if kind=='M': a,b=m.start(),m.end()
            elif rest=='T': a,b=m.start(),m.end()
            else: a,b=field(f,m,rest)
            seg=files[f][a:b]; c=seg.count(old)
            if c!=1: raise SystemExit('OLD x%d in %s: %s'%(c,arg,old[:80]))
            files[f]=files[f][:a]+seg.replace(old,new)+files[f][b:]
        n+=1
for f,t in files.items(): open(f,'w',encoding='utf8').write(t)
print('edits',n)
