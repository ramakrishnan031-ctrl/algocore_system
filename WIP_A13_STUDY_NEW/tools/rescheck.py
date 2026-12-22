import re,sys,glob,os
# usage: rescheck.py OLDDIR NEWDIR FINDINGS_A FINDINGS_B
old,new,fa,fb=sys.argv[1:5]
def load(d):
    st={};secs={}
    for f in glob.glob(d+'/**/*.md',recursive=True):
        t=open(f,encoding='utf-8').read()
        name='STUDY' if 'A13_STUDY' in f else None
        lines=t.split('\n')
        i=0
        for i,l in enumerate(lines):
            m=re.match(r'^- ((?:KW|TB|RR|IV|IH)-[SUP]\d+)',l)
            if m:
                blk=[l];j=i+1
                while j<len(lines) and not re.match(r'^(- (KW|TB|RR|IV|IH)-|#)',lines[j]): blk.append(lines[j]);j+=1
                st[m.group(1)]='\n'.join(blk).strip()
        if name:
            cur=None
            for l in lines:
                m=re.match(r'^#+ (\d+(?:\.\d+)?)[. ]',l)
                if m: cur=m.group(1);secs[cur]=''
                elif cur: secs[cur]+=l+'\n'
        else:
            pre=[k for k in('KILL','TRIG','HALT','SOURCE','PRIOR') if k in os.path.basename(f)][0]
            p={'KILL':'KW','TRIG':'TB','HALT':'RR','SOURCE':'IV','PRIOR':'IH'}[pre]
            cur=None
            for l in lines:
                m=re.match(r'^#+ (\d+(?:\.\d+)?)[. ]',l)
                if m: cur=p+' '+m.group(1);secs[cur]=''
                elif cur: secs[cur]+=l+'\n'
    return st,secs
os_,osec=load(old);ns,nsec=load(new)
ren={'1.5':'1.6','1.6':'1.7','1.7':'1.8','1.8':'1.9'}
def ids(txt):
    out=set()
    for m in re.finditer(r'((?:KW|TB|RR|IV|IH)-[SUP])(\d+)(?: to (?:(?:KW|TB|RR|IV|IH)-)?[SUP](\d+))?',txt):
        a=int(m.group(2));b=int(m.group(3) or a)
        for k in range(a,b+1): out.add(f"{m.group(1)}{k:0{len(m.group(2))}d}")
    return out
def secsof(txt):
    out=set()
    for m in re.finditer(r'(KW|TB|RR|IV|IH|STUDY)(?: file)?,? ?(?:sections?|table)? ?(\d+(?:\.\d+)?)(?: (?:and|to|,) ?(\d+(?:\.\d+)?))?',txt):
        for g in (m.group(2),m.group(3)):
            if g: out.add((m.group(1),g))
    return out
for fn in (fa,fb):
    n=0;none=[]
    for l in open(fn,encoding='utf-8'):
        if not re.match(r'^[AB]-\d{3} \|',l): continue
        n+=1;p=l.rstrip('\n').split(' | ')
        t=p[2];ch=[];un=[]
        for i in sorted(ids(t)):
            (ch if os_.get(i)!=ns.get(i) else un).append(i)
        for a,g in sorted(secsof(t)):
            if a=='STUDY': o=osec.get(g,'');w=nsec.get(ren.get(g,g),'')
            else: o=osec.get(a+' '+g,'');w=nsec.get(a+' '+g,'')
            (ch if o!=w else un).append(f'{a} {g}')
        print(p[0],'| applied in:',', '.join(ch),('| named, unchanged (supporting or already right): '+', '.join(un)) if un else '')
        if not ch: none.append(p[0])
    print(os.path.basename(fn),'findings',n,'no named target changed',none)
