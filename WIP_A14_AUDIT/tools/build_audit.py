#!/usr/bin/env python3
# build_audit.py AU_DIR ALGOCORE_DIR OUT_DIR : assemble the A14 AUDIT and its intent-sources file from the drafts and templates
import re,sys,glob,os
AU,NEW,OUT=sys.argv[1:4]
rd=lambda p: open(os.path.join(AU,p),encoding='utf-8').read()
TW=NEW+'/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION'
TP=TW+'/A14_ALERTS_AND_NOTIFICATIONS'
rows=lambda p: [[c.strip() for c in l.split(' | ')] for l in rd(p).splitlines() if l.strip()]
V=dict((l.split('=',1)[0],l.split('=',1)[1].replace('\\n','\n')) for l in rd('tpl/values.txt').splitlines() if '=' in l)
TOPIC=r'A(?:0\d|1[0-367]|20)'
PARTS=[('SV','5','Severity and channels'),('DV','6','Results and delivery state'),('WT','7','The watcher'),('OW','8','Order and waiting'),('NC','9','Calls that cannot send or that nobody checks'),('JN','10','Job alerts and square-off notices'),('TE','11','Traces, readers and texts')]
PL=[p for p,_,_ in PARTS]; PX='|'.join(PL); EV=['NS','SW','CM','CS','SR','FI','PI']; EX='|'.join(EV)
rec={};order=[];txt={};sec0={}
for p,_,_ in PARTS:
    t=rd('draft/%s_1.md'%p.lower()).strip('\n')+'\n'
    i=t.index('##### '+p+'-'); t=t[i:].rstrip()+'\n'; txt[p]=t; sec0[p]=rd('draft/%s_0.md'%p.lower()).strip('\n')
    for m in re.finditer(r'^##### (%s-\d+) — (.*?)\n(.*?)(?=^##### |\Z)'%p,t,re.S|re.M):
        rid,title,body=m.groups(); r=re.search(r' \(((?:ISSUE|UNKNOWN).*)\)$',title)
        f=dict((a.strip(),b.strip()) for a,b in re.findall(r'^- \*\*(.*?):\*\* (.*)$',body,re.M))
        rec[rid]=dict(title=title[:r.start()],res=r.group(1),f=f,body=body,part=p); order.append(rid)
te4=rd('draft/te_4.md').strip('\n')
mat={};mt={}
for p,_,_ in PARTS:
    t=rd('draft/%s_match.md'%p.lower()); t=t[t.index('| ID |'):].rstrip()+'\n'; mt[p]=t
    for l in t.splitlines()[2:]:
        c=[x.strip() for x in l.strip().strip('|').split(' | ')]; assert len(c)==6,(len(c),l[:80]); mat[c[0]]=c
F11=['Area and flow','Issue category','Intended behaviour and source','Actual code path','Actual behaviour and effective value','Evidence','Result and classification','Severity or impact','Owner','Cross-reference','Rama']
for r in order:
    miss=[x for x in F11 if x not in rec[r]['f']]
    if miss: print('FIELD MISSING',r,miss)
    if list(rec[r]['f'])!=F11: print('FIELD ORDER',r,list(rec[r]['f']))
def kd(r):
    b=rec[r]['f']['Result and classification']
    if rec[r]['res'].startswith('UNKNOWN'): return 'n/a'
    if 'Given (provisional)' in b: return 'given'
    if 'KNOWN DEFECT contested' in b: return 'contested'
    if 'KNOWN DEFECT considered' in b: return 'considered'
    if 'KNOWN DEFECT: not considered' in b: return 'none'
    return 'MISSING'
for r in order:
    if kd(r)=='MISSING': print('KD NOTE MISSING',r)
    if ('contested' in rec[r]['res'])!=(kd(r)=='contested'): print('KD TITLE DIFFERS (contested)',r)
    if ('KNOWN DEFECT (provisional)' in rec[r]['res'])!=(kd(r)=='given'): print('KD TITLE DIFFERS (given)',r)
    for w in ('minor','latent'):
        if w in rec[r]['res'] and w not in rec[r]['body']: print('WORD ONLY IN THE TITLE',w,r)
def tab(head,rs,al=None):
    for r in rs: assert len(r)==len(head),(head,r)
    return '\n'.join(['| '+' | '.join(head)+' |','|'+'|'.join(al or ['---']*len(head))+'|']+['| '+' | '.join(map(str,r)) +' |' for r in rs])
def rng(a):
    a=sorted(int(x[-2:]) for x in a); o=[];i=0
    while i<len(a):
        j=i
        while j+1<len(a) and a[j+1]==a[j]+1: j+=1
        o.append('%02d'%a[i] if i==j else ('%02d, %02d'%(a[i],a[j]) if j==i+1 else '%02d to %02d'%(a[i],a[j]))); i=j+1
    return ', '.join(o)
lst=lambda a: a[0] if len(a)==1 else ', '.join(a[:-1])+' and '+a[-1]
G={}
isx=lambda r: rec[r]['res'].startswith('ISSUE')
xr=lambda t: re.sub(r'\b(%s)-(\d\d) to (?:\1-)?(\d\d)\b'%PX,lambda m:' '.join('%s-%02d'%(m.group(1),i) for i in range(int(m.group(2)),int(m.group(3))+1)),t)
own=lambda t: set(re.findall(r'\b(?:%s)-\d\d\b'%PX,re.sub(r'\b%s (?:NT|CH|TR|FX|LG|[A-Z]{1,3})-?\d+[a-z]?(?:(?:, | and )[A-Z]{1,3}-?\d+[a-z]?)*'%TOPIC,' ',xr(t))))
# points
ev={k:open(glob.glob(TP+'/evidence/'+g)[0],encoding='utf-8').read() for k,g in dict(NS='A14_SEND_PATH*',SW='A14_CRITICAL_FILES*',CM='A14_CRON_ALERTS*',CS='A14_ALERT_CALL*',SR='A14_STORED*',FI='A14_SOURCE*',PI='A14_PRIOR*').items()}
allpts=set()
for k,t in ev.items():
    for x in re.findall(r'\b%s-[PU]\d\d\b'%k,t): allpts.add(x)
pts=rows('tpl/points.txt'); have={r[0] for r in pts}
print('POINTS NOT IN TABLE',sorted(allpts-have),'EXTRA',sorted(have-allpts),'POINTS',sum('-P' in r[0] for r in pts),'UNKNOWN',sum('-U' in r[0] for r in pts))
G['T_POINTS']=tab(['Point or item','A14 record'],pts)
noiss=[r[0] for r in pts if '-P' in r[0] and not any(x in rec and isx(x) for x in own(r[1]))]
G['N_NOISSUE']=str(len(noiss)); G['NOISSUE']=lst(noiss); print('POINTS WITHOUT AN ISSUE',len(noiss),noiss)
def pl(a):
    o=[]
    for k in EV:
        for q in 'PU':
            n=sorted(int(x[-2:]) for x in a if x.startswith(k+'-'+q))
            if n: o.append('%s-%s%s'%(k,q,rng(['x%02d'%i for i in n]).replace(' to ',' to %s%s'%('',q)).replace(', ',', '+q)))
    return '; '.join(o) or 'none'
G['T_PARTS']=tab(['Part','Subject','ISSUE and UNKNOWN records','MATCH rows','Points and UNKNOWN items of the STUDY that lead to it'],[['%s (section %s)'%(p,s),n,p+'-'+rng([r for r in order if r[:2]==p]),p+'-'+rng([m for m in mat if m[:2]==p]),pl([r[0] for r in pts if any(x[:2]==p for x in own(r[1]))])] for p,s,n in PARTS])
ptxt=own(' '.join(r[1] for r in pts)); _np=[r for r in order if r not in ptxt and isx(r)]; G['NOPOINT']=lst(_np); print('ISSUE WITHOUT A POINT',_np,'UNKNOWN WITHOUT',[r for r in order if r not in ptxt and not isx(r)])
def refsok(s,where):
    for x in sorted(own(s)):
        if x not in rec and x not in mat and x!='JN-05': print('BAD RECORD REF',x,where)
G['T_QUESTIONS']=tab(['No.','Subject','Records'],rows('tpl/questions.txt'))
G['T_CHECKS']=tab(['To be checked','Records'],rows('tpl/checks.txt'))
G['T_DEFECTS']=tab(['No.','The defect','Where the old project wrote it','At the baseline','A14 record'],rows('tpl/defects.txt'))
G['T_NEAR']=tab(['A14 record','Nearest earlier records','What the earlier ones do not hold'],rows('tpl/near.txt'))
G['T_S020']=tab(['Place in the AUDIT','Point','Answered in'],rows('tpl/s020.txt'))
oirt=rows('tpl/oir.txt'); assert len(oirt)==15; G['T_OIR']=tab(['Entry','Row of the sources','What A14\'s files do','A14 record'],oirt)
# kinds
K=['intended against actual','logic and calculation','flow and state','failure handling','consistency across components','weakness']
def kinds(r):
    c=rec[r]['f']['Issue category'].lower(); ex=''
    m=re.search(r'\((?:also )?examined: ([^)]*)\)',c)
    if m: ex=m.group(1); c=c.replace(m.group(0),'')
    f=lambda s:[k for k in K if k in s]
    return f(c),f(ex)
kr=[]
for k in K:
    a=[r for r in order if k in kinds(r)[0]]; b=[r for r in order if k in kinds(r)[1]]
    kr.append([k[0].upper()+k[1:],len(a),', '.join(a) or 'none',', '.join(b) or 'none'])
G['T_KINDS']=tab(['Kind','Records','Found in','Also examined, not found, in'],kr,['---','---:','---','---'])
for r in order:
    if isx(r) and not kinds(r)[0]: print('NO KIND',r)
# inherited
A=rows('tpl/inh_a.txt'); R=rows('tpl/inh_r.txt'); C=rows('tpl/inh_c.txt')
def bytopic(q):
    o={}
    for a,b in q: t,i=a.split(' ',1); o.setdefault(t,[]).append((i,b))
    return [[t,len(o[t]),'; '.join('%s: %s'%(i,b) for i,b in o[t])] for t in sorted(o)]
G['T_INHA']=tab(['Item','A14 record','Result for A14'],A)
G['T_INHR']=tab(['Topic','Items','Item: A14 record'],bytopic(R),['---','---:','---']); G['T_INHC']=tab(['Topic','Items','Item: A14 record'],bytopic(C),['---','---:','---'])
G['N_INHA']=str(len(A)); G['N_INHR']=str(len(R)); G['N_INHC']=str(len(C))
comp=dict(rows('tpl/comp.txt'))
def afr_cat(r):
    c=rec[r]['f']['Issue category']; c=re.sub(r' \((?:examined: )[^)]*\)','',c); return c.rstrip('.').replace('|','/')
G['T_AFR']=tab(['Finding ID','Component','Finding (the record\'s title)','Result','Issue category','Owner','Rama'],[[r,comp[r],rec[r]['title'],rec[r]['res'],afr_cat(r),rec[r]['f']['Owner'].rstrip('.'),rec[r]['f']['Rama'].rstrip('.')] for r in order])
def cnt(p):
    o=[r for r in order if r[:2]==p or p=='all']; i=[r for r in o if isx(r)]
    return [len(i),len(o)-len(i),len([m for m in mat if m[:2]==p or p=='all'])]+[sum(kd(r)==k for r in i) for k in ('given','contested','considered','none')]+[sum('minor' in rec[r]['res'] for r in i),sum('latent' in rec[r]['res'] for r in i)]
H=['Part','ISSUE','UNKNOWN / NOT ESTABLISHED','MATCH','Records','KNOWN DEFECT given (provisional)','contested','considered, not given','not considered','minor','latent']
tr=[]
for p in PL+['all']:
    c=cnt(p); row=[('**Total**' if p=='all' else p)]+c[:3]+[sum(c[:3])]+c[3:]; tr.append(row)
    if sum(c[3:7])!=c[0]: print('KD COLUMNS DO NOT ADD',p,c)
G['T_TOTALS']=tab(H,tr,['---']+['---:']*(len(H)-1)); TOT=tr[-1]
G['N_ISSUE'],G['N_UNK'],G['N_MATCH'],G['N_REC']=map(str,TOT[1:5])
for k,n in (('minor','minor'),('latent','latent')): print(n.upper(),[r for r in order if n in rec[r]['res']])
G['KD_GIVEN']=lst([r for r in order if kd(r)=='given']); G['N_GIVEN']=str(sum(kd(r)=='given' for r in order))
G['KD_CONTESTED']=lst([r for r in order if kd(r)=='contested']); G['N_CONT']=str(sum(kd(r)=='contested' for r in order))
for p in PL: G[p+'_REC']=txt[p].rstrip(); G[p+'_MATCH']=mt[p].rstrip(); G[p+'_0']=sec0[p]
G['TE_4']=te4
for p,s,n in PARTS: G['TITLE_'+p]=n
# IS
isr={};secs=[];cur=None
for n in sorted(glob.glob(AU+'/is_rows/f*.txt'),key=lambda x:int(re.search(r'f(\d+)',x).group(1))):
    for l in open(n,encoding='utf-8'):
        l=l.rstrip('\n')
        if l.startswith('# '): cur=[re.sub(r'^# 2\.\S+ ','',l),[]]; secs.append(cur)
        elif l.strip():
            c=[x.strip() for x in l.split(' | ',2)]; assert len(c)==3,l[:80]; cur[1].append(c); isr[c[0]]=c
G['N_IS']=str(len(isr)); G['N_FAM']=str(len(secs))
ic=rows('ic/ic.txt'); G['N_IC']=str(len(ic))
tpl=rd('tpl/audit_tpl.md')
# earlier findings and open items named by each part
known={}
for d in sorted(glob.glob(TW+'/A[012][0-9]_*')):
    k=os.path.basename(d)[:3]
    if k=='A14' or not glob.glob(d+'/'+k+'_AUDIT*.md'): continue
    s=open(sorted(glob.glob(d+'/'+k+'_AUDIT*.md'))[0],encoding='utf-8').read()
    known[k]=set(re.findall(r'\b([A-Z]{1,3}-?\d+[a-z]?)\b',s))
oir=open(glob.glob(NEW+'/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES*.md')[0],encoding='utf-8').read()
oids=set(re.findall(r'^### (%s-\d\d)\b'%TOPIC,oir,re.M))
bad=set()
def earlier(p):
    s=' '.join(rec[r]['title']+' '+rec[r]['body']+' ' for r in order if r[:2]==p)+' '.join(' '.join(c) for m,c in mat.items() if m[:2]==p)+' '+sec0[p]+(' '+te4 if p=='TE' else '')
    s=re.sub(r'`[^`]*`',' ',s); out={}; op=set()
    # "Axx ID, ID and ID" : every ID after a topic's name belongs to that topic until another word follows
    I=r'(?!A\d\d\b)[A-Z]{1,3}-?\d+[a-z]?'
    for m in re.finditer(r'\b(%s) ((?:%s)(?:(?:, | and | to |, and )(?:%s)\b)*)'%(TOPIC,I,I),s):
        k=m.group(1)
        for c in re.findall(r'[A-Z]{1,3}-?\d+[a-z]?',m.group(2)):
            if re.fullmatch(r'(?:%s|%s|IS|IC|KD|Q)-\d+'%(PX,'NS|SW|CM|CS|SR|FI|PI'),c) and not c in known[k]: continue
            if c in known[k]: out.setdefault(k,set()).add(c)
            else: bad.add((k,c,p))
    for x in re.findall(r'\b(%s-\d\d)\b'%TOPIC,s): (op.add(x) if x in oids else bad.add(('OIR',x,p)))
    for x in re.findall(r"\b(%s)'s ([A-Z]{1,3}-?\d+[a-z]?)\b"%TOPIC,s):
        if x[1] in known[x[0]]: out.setdefault(x[0],set()).add(x[1])
    return '; '.join('%s %s'%(k,', '.join(sorted(out[k],key=lambda x:(re.sub(r'\d.*','',x),int(re.search(r'\d+',x).group()),x)))) for k in sorted(out))+('; and, of the Open Issues Register, '+', '.join(sorted(op)) if op else '')
for p in PL: G[p+'_EARLIER']=earlier(p); print('EARLIER',p,G[p+'_EARLIER'])
if bad: print('EARLIER ID NOT KNOWN',sorted(bad))
def fill(t,g):
    return re.sub(r'\{\{(\w+)\}\}',lambda m:g[m.group(1)] if m.group(1) in g else V.get(m.group(1),m.group(0)),t)
# statements
defs={k:set(re.findall(r'^- (?:\*\*)?(%s-S\d{3})\b'%k,t,re.M)) for k,t in ev.items()}
print('STATEMENTS',{k:len(v) for k,v in defs.items()},sum(len(v) for v in defs.values()))
def expand(t):
    out=set()
    for m in re.finditer(r'\b(%s)-S(\d{3}) to (?:\1-)?S?(\d{3})\b'%EX,t):
        for i in range(int(m.group(2)),int(m.group(3))+1):
            if '%s-S%03d'%(m.group(1),i) in defs[m.group(1)]: out.add('%s-S%03d'%(m.group(1),i))
    out|=set(re.findall(r'\b(?:%s)-S\d{3}\b'%EX,t)); return out
body=''.join(G[p+'_REC']+G[p+'_MATCH']+G[p+'_0'] for p in PL)+te4
cited=expand(body+''.join(G[x] for x in ('T_POINTS','T_INHA','T_INHR','T_INHC','T_DEFECTS','T_S020','T_OIR','T_CHECKS','T_QUESTIONS','T_NEAR'))+tpl)
for x in sorted(cited):
    if x not in defs[x[:2]]: print('BAD STATEMENT',x)
unc={k:sorted(defs[k]-cited) for k in EV}
G['STMT_ROWS']=tab(['File','Statements','Cited in this AUDIT','Not cited','Which'],[[k,len(defs[k]),len(defs[k])-len(unc[k]),len(unc[k]),', '.join(unc[k]) or 'none'] for k in EV]+[['**Total**',sum(len(defs[k]) for k in EV),sum(len(defs[k])-len(unc[k]) for k in EV),sum(len(unc[k]) for k in EV),'']],['---','---:','---:','---:','---'])
os.makedirs(OUT+'/evidence',exist_ok=True)
open(AU+'/notes/uncited_statements.txt','w').write('\n'.join(k+': '+', '.join(v) for k,v in unc.items())+'\n')
print('NOT CITED',{k:len(v) for k,v in unc.items()},sum(len(v) for v in unc.values()))
def expis(t):
    t=re.sub(r'\b%s IS-\d+(?:\.\d+)?(?: to IS-\d+)?'%TOPIC,'',t)
    out=set(re.findall(r'\bIS-\d{3}\b',t))
    for m in re.finditer(r'\bIS-(\d{3}) to (?:IS-)?(\d{3})\b',t):
        for i in range(int(m.group(1)),int(m.group(2))+1):
            if 'IS-%03d'%i in isr: out.add('IS-%03d'%i)
    return out
use={}
def add(t,w):
    for x in expis(t): use.setdefault(x,[]).append(w)
for r in order: add(rec[r]['title']+rec[r]['body'],r)
for m,c in mat.items(): add(' '.join(c),m)
for p,s,n in PARTS: add(sec0[p],'AUDIT %s.1'%s)
add(te4,'AUDIT 11.4')
rama=rows('tpl/rama.txt')
for c in ic: add(' '.join(c),c[0])
add(' '.join(' '.join(r) for r in rama),'section 4')
for r in oirt: use.setdefault(r[1],[]).append('AUDIT 4.3')
add(G['T_DEFECTS'],'AUDIT 2.6'); add(tpl[tpl.index('## 3. Sources'):tpl.index('## 4. Inherited')],'AUDIT 3')
for x in use:
    if x not in isr: print('BAD IS',x,use[x])
unw=dict(rows('tpl/uncited.txt'))
recs=lambda x:[w for w in use.get(x,[]) if re.match(r'(?:%s)-\d\d$'%PX,w)]
norec=[x for x in isr if not recs(x)]
nouse=[x for x in isr if x not in use]
print('IS ROWS IN NO RECORD',len(norec),norec); print('IS ROWS USED NOWHERE',len(nouse),nouse,'REASONS MISSING',[x for x in nouse if x not in unw],'REASON THOUGH USED',[x for x in unw if x not in nouse])
G['N_NOREC']=str(len(norec)); G['NOUSE']=', '.join(nouse); G['N_NOUSE']=str(len(nouse))
G['IS_TABLES']='\n\n'.join('### 2.%d %s\n\n'%(i+1,s[0])+tab(['IS','File and lines','Subject (short)','Cited by'],[[c[0],c[1],c[2].replace('|','/'),', '.join(use.get(c[0],[])) or 'no record: '+unw.get(c[0],'REASON MISSING')] for c in s[1]]) for i,s in enumerate(secs))
strip2=lambda s: re.sub(r'\b%s IC-\d+(?:(?:, | and | to )IC-\d+)*'%TOPIC,'',s)
icr=[]
for c in ic:
    u=[r for r in order if re.search(r'\b%s\b'%c[0],strip2(rec[r]['body']))]+[m for m,x in mat.items() if re.search(r'\b%s\b'%c[0],strip2(' '.join(x)))]
    if c[3].startswith('section'): 
        if c[0] not in te4 and c[0] not in body: print('IC NOT NAMED IN',c[3],c[0])
        u=[c[3]]+u
    elif c[3] not in u: print('IC HOLDER DOES NOT NAME IT',c[0],c[3],u)
    else: u=[c[3]]+[x for x in u if x!=c[3]]
    icr.append([c[0],c[1],c[2],', '.join(u)])
G['IC_TABLE']=tab(['IC','Sources in conflict','Subject','Recorded in'],icr)
for x in set(re.findall(r'\bIC-\d\d\b',strip2(body+tpl))):
    if x not in {c[0] for c in ic}: print('BAD IC',x)
G['RAMA_TABLE']=tab(['Date in the legacy file','What it says','Row','AUDIT record'],rama)
n=lambda *w: ', '.join('2.%d'%(i+1) for i,s in enumerate(secs) if any(s[0].startswith(k) for k in w))
G.update(S_CFG=n('Settings','Readers of the traces'),S_DOC=n('The locked','The build','Documents'),S_COM=n('The notifier','The alert file','The job alerts','The watcher','Words','Readers'),S_LOG=n('The notifier','The job alerts','The watcher','Words'),S_DEC=n('The locked','Commit','Audit notes'),S_TST=n('Tests'),S_PRJ=n("Rama's"))
G['STMT_COUNT']=fill(V.get('STMT_COUNT','{{STMT_ROWS}}'),G); G['UNCITED_IS']=fill(V.get('UNCITED_IS',''),G)
a=fill(fill(tpl,G),G); b=fill(fill(rd('tpl/is_tpl.md'),G),G); refsok(a,'audit'); refsok(b,'is')
# section 13 against the owner fields; questions and contested readings against the field "Rama"
s13=a[a.index('## 13. Ownership'):a.index('## 14. For the discussion')]; t13={}
for l in s13.splitlines():
    c=[x.strip() for x in l.strip().strip('|').split(' | ')]
    if re.match(r'A\d\d$',c[0]): t13[c[0]]=own(c[2])
for r in order:
    for k in set(re.findall(r'\b(A\d\d)\b(?!-)',rec[r]['f']['Owner']))-{'A14'}:
        if r not in t13.get(k,()): print('SECTION 13 LACKS',k,r)
for m,c in mat.items():
    for k in set(re.findall(r'\b(A\d\d)\b(?! [A-Z]|-)',re.split(r'\. |: ',c[5])[0]))-{'A14'}:
        if m not in t13.get(k,()): print('SECTION 13 LACKS (MATCH)',k,m)
for k,v in t13.items():
    for r in v:
        o=rec[r]['f']['Owner'] if r in rec else mat[r][5]
        if k not in o: print('SECTION 13 HAS MORE THAN THE OWNER FIELD',k,r)
s14=a[a.index('## 14. For the discussion'):a.index('## 15. Proposal')]
for q in ('Q-01','Q-02','KD-1','KD-2'):
    l=[x for x in s14.splitlines() if x.startswith('- **'+q)]; assert len(l)==1,q
    named=own(re.search(r'\*\*%s \(([^)]*)\)'%q,l[0]).group(1)); inrec={r for r in order if q in rec[r]['f']['Rama']}
    print(q,'section 14:',sorted(named),'records:',sorted(inrec),'' if named==inrec else 'DIFFERS')
ic14=set(re.findall(r'\bIC-\d\d\b',s14)); print('CONFLICTS IN 14.3',len(ic14),'MISSING',sorted({c[0] for c in ic}-ic14))
for x,y in re.findall(r'\b(IC-\d\d) \(((?:%s)-\d\d)\)'%PX,s14):
    h=[c[3] for c in ic if c[0]==x][0]
    if h!=y: print('HOLDER IN 14.3 DIFFERS',x,y,h)
for nme,t in (('AUDIT',a),('IS',b)):
    l=re.findall(r'\{\{\w+\}\}',t)
    if l: print('UNFILLED',nme,l)
open(OUT+'/A14_AUDIT_2026-12-25.md','w',encoding='utf-8').write(a.rstrip()+'\n'); open(OUT+'/evidence/A14_AUDIT_INTENT_SOURCES_2026-12-25.md','w',encoding='utf-8').write(b.rstrip()+'\n')
print('TOTAL',TOT,'IS',G['N_IS'],'IC',G['N_IC'],'INH',G['N_INHA'],G['N_INHR'],G['N_INHC'],'LINES',a.count('\n'),b.count('\n'),'CHARS',len(a),len(b))
