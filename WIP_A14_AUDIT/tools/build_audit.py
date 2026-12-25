#!/usr/bin/env python3
# build_audit.py AU_DIR ALGOCORE_DIR OUT_DIR : assemble the AUDIT and its intent-sources file from the drafts and templates
import re,sys,glob,os
AU,NEW,OUT=sys.argv[1:4]
rd=lambda p: open(os.path.join(AU,p),encoding='utf-8').read()
TP=NEW+'/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A20_PRE_FLIGHT_ORCHESTRATION_AND_READINESS_CHECKS'
rows=lambda p: [[c.strip() for c in l.split(' | ')] for l in rd(p).splitlines() if l.strip()]
V=dict((l.split('=',1)[0],l.split('=',1)[1].replace('\\n','\n')) for l in rd('tpl/values.txt').splitlines() if '=' in l)
# records
PARTS=[('TR','5','The trust in the readiness result'),('NT','6','What is hidden or not notified'),('CH','7','What the checks test'),('FX','8','Repairs'),('LG','9','Logs, declared times, texts and the predecessor')]
PL=[p for p,_,_ in PARTS]; EV=['PF','RC','PD','FI','PI']
rec={};order=[];txt={}
for p,_,_ in PARTS:
    t='\n'.join(rd(f).strip('\n')+'\n' for f in sorted(os.path.relpath(x,AU) for x in glob.glob(AU+'/draft/%s_[0-9].md'%p.lower())))
    i=t.index('##### '+p+'-'); t=t[i:].rstrip()+'\n'; txt[p]=t
    for m in re.finditer(r'^##### (%s-\d+) — (.*?)\n(.*?)(?=^##### |\Z)'%p,t,re.S|re.M):
        rid,title,body=m.groups(); r=re.search(r' \(((?:ISSUE|UNKNOWN).*)\)$',title)
        f=dict((a.strip(),b.strip()) for a,b in re.findall(r'^- \*\*(.*?):\*\* (.*)$',body,re.M))
        rec[rid]=dict(title=title[:r.start()],res=r.group(1),f=f,body=body,part=p); order.append(rid)
mat={};mt={}
for p,_,_ in PARTS:
    t=rd('draft/%s_match.md'%p.lower()); t=t[t.index('| ID |'):].rstrip()+'\n'; mt[p]=t
    for l in t.splitlines()[2:]:
        c=[x.strip() for x in l.strip().strip('|').split(' | ')]; assert len(c)==6,(len(c),l[:80]); mat[c[0]]=c
F11=['Area and flow','Issue category','Intended behaviour and source','Actual code path','Actual behaviour and effective value','Evidence','Result and classification','Severity or impact','Owner','Cross-reference','Rama']
for r in order:
    miss=[x for x in F11 if x not in rec[r]['f']]
    if miss: print('FIELD MISSING',r,miss)
def kd(r):
    b=rec[r]['f']['Result and classification']
    if rec[r]['res'].startswith('UNKNOWN'): return 'n/a'
    if 'KNOWN DEFECT contested' in b: return 'contested'
    if 'KNOWN DEFECT considered' in b: return 'considered'
    if 'KNOWN DEFECT: not considered' in b: return 'none'
    return 'MISSING'
for r in order:
    if kd(r)=='MISSING': print('KD NOTE MISSING',r)
    if ('contested' in rec[r]['res'])!=(kd(r)=='contested'): print('KD TITLE DIFFERS',r)
def tab(head,rs,al=None):
    return '\n'.join(['| '+' | '.join(head)+' |','|'+'|'.join(al or ['---']*len(head))+'|']+['| '+' | '.join(map(str,r)) +' |' for r in rs])
def rng(a):
    a=sorted(int(x[-2:]) for x in a); return '%02d to %02d'%(a[0],a[-1]) if a[-1]-a[0]+1==len(a) else ', '.join('%02d'%x for x in a)
G={}
isx=lambda r: rec[r]['res'].startswith('ISSUE')
G['T_PARTS']=tab(['Part','Subject','ISSUE and UNKNOWN records','MATCH rows','Points of the STUDY'],[[ '%s (section %s)'%(p,s),n,p+'-'+rng([r for r in order if r[:2]==p]),p+'-'+rng([m for m in mat if m[:2]==p]),pp] for (p,s,n),pp in zip(PARTS,['PF-P02, PF-P06, PF-P07; RC-P04, RC-P08; PD-P01, PD-P02','PF-P01, PF-P03; PD-P05; PF-U01, PF-U03, PD-U01, PD-U02','RC-P01 to RC-P03, RC-P05 to RC-P07; RC-U01 to RC-U03','PF-P04, PF-P08; RC-P09; PF-U02','PF-P05, PF-P09; PD-P03, PD-P04'])])
def refsok(s,where):
    for x in re.findall(r'\b(?:TR|NT|CH|FX|LG)-\d\d\b',s):
        if x in ('CH-05','FX-03') and all(re.search(r'Revision 1|the first version|are the MATCH rows',l) for l in s.split('\n') if x in l): continue
        if x not in rec and x not in mat: print('BAD RECORD REF',x,where)
# points
ev={k:open(glob.glob(TP+'/evidence/'+g)[0],encoding='utf-8').read() for k,g in dict(PF='A20_FRAMEWORK*',RC='A20_READINESS*',PD='A20_DECLARED*',FI='A20_SOURCE*',PI='A20_PRIOR*').items()}
allpts=set()
for k,t in ev.items():
    for x in re.findall(r'\b%s-[PU]\d\d\b'%k,t): allpts.add(x)
pts=rows('tpl/points.txt'); have={r[0] for r in pts}
G['T_POINTS']=tab(['Point or item','A20 record'],pts)
print('POINTS NOT IN TABLE',sorted(allpts-have),'EXTRA',sorted(have-allpts))
xr=lambda t: re.sub(r'\b(TR|NT|CH|FX|LG)-(\d\d) to (?:\1-)?(\d\d)\b',lambda m:' '.join('%s-%02d'%(m.group(1),i) for i in range(int(m.group(2)),int(m.group(3))+1)),t)
ptxt=xr(' '.join(' '.join(r[1:]) for r in pts)); _np=[r for r in order if r not in ptxt]; G['NOPOINT']=', '.join(_np[:-1])+' and '+_np[-1]
G['T_QUESTIONS']=tab(['No.','Subject','Records'],rows('tpl/questions.txt'))
rw=rows('tpl/rows.txt'); cov=[]
for r in rw:
    a,_,b=r[0].partition('-'); cov+=list(range(int(a),int(b or a)+1))
if cov!=list(range(1,65)): print('ROWS NOT COVERED ONCE',cov)
G['T_ROWS']=tab(['Rows','What they look at','Records'],[[(r[0].replace('-',' and ') if '-' in r[0] and int(r[0].split('-')[1])==int(r[0].split('-')[0])+1 else r[0].replace('-',' to ')),r[1],r[2]] for r in rw])
rtxt=xr(' '.join(r[2] for r in rw)); print('CH/other records without a row',[r for r in order+sorted(mat) if r[:2]=='CH' and r not in rtxt])
oirt=rows('tpl/oir.txt'); G['T_OIR']=tab(['Entry','Row of the sources','What A20\'s files do','A20 record'],oirt); assert len(oirt)==10; G['T_CHECKS']=tab(['To be checked','Records'],rows('tpl/checks.txt'))
# kinds
K=['intended against actual','logic and calculation','flow and state','failure handling','consistency across components','weakness']
def kinds(r):
    c=rec[r]['f']['Issue category'].lower(); ex=''
    m=re.search(r'\((?:also )?examined: ([^)]*)\)',c)
    if m: ex=m.group(1); c=c.replace(m.group(0),'')
    c2=c
    for m in re.finditer(r'(intended against actual|logic[a-z ]*|flow and state|failure handling|consistency across components|weakness) \(examined[^)]*\)',c): ex+=', '+m.group(1); c2=c2.replace(m.group(0),'')
    f=lambda s:[k for k in K if (k.split(' and ')[0] if k.startswith('logic') else k) in s]
    return f(c2),f(ex)
kr=[]
for k in K:
    a=[r for r in order if k in kinds(r)[0]]; b=[r for r in order if k in kinds(r)[1]]
    kr.append([k[0].upper()+k[1:],len(a),', '.join(a),', '.join(b) or 'none'])
G['T_KINDS']=tab(['Kind','Records','Found in','Also examined, not found, in'],kr,['---','---:','---','---'])
for r in order:
    if isx(r) and not kinds(r)[0]: print('NO KIND',r)
# inherited
inh=lambda p:[[c for c in r] for r in rows(p)]
A=inh('tpl/inh_a.txt'); R=inh('tpl/inh_r.txt')
G['T_INHA']=tab(['Item','A20 record','Result for A20'],A); G['T_INHR']=tab(['Item','A20 record'],R)
G['N_INHA']=str(len(A)); G['N_INHR']=str(len(R))
comp=dict(rows('tpl/comp.txt'))
def afr_cat(r):
    c=rec[r]['f']['Issue category']; c=re.sub(r' \(examined: [^)]*\)','',c); return c.rstrip('.').replace('|','/')
G['T_AFR']=tab(['Finding ID','Component','Finding (the record\'s title)','Result','Issue category','Owner','Rama'],[[r,comp.get(r,comp.get(r[:2])),rec[r]['title'],rec[r]['res'],afr_cat(r),rec[r]['f']['Owner'].rstrip('.'),rec[r]['f']['Rama'].rstrip('.')] for r in order])
if any('KNOWN DEFECT given' in rec[r]['f']['Result and classification'] for r in order): print('KD GIVEN?')
def cnt(p):
    o=[r for r in order if r[:2]==p or p=='all']; i=[r for r in o if isx(r)]
    return [len(i),len(o)-len(i),len([m for m in mat if m[:2]==p or p=='all']),0,sum(kd(r)=='contested' for r in i),sum(kd(r)=='considered' for r in i),sum(kd(r)=='none' for r in i),sum('minor' in rec[r]['res'] for r in i),sum('latent' in rec[r]['res'] for r in i)]
H=['Part','ISSUE','UNKNOWN / NOT ESTABLISHED','MATCH','Records','KNOWN DEFECT given','contested','considered, not given','not considered','minor','latent']
tr=[]
for p in PL+['all']:
    c=cnt(p); row=[('**Total**' if p=='all' else p)]+c[:3]+[sum(c[:3])]+c[3:]; tr.append(row)
    if sum(c[3:7])!=c[0]: print('KD COLUMNS DO NOT ADD',p,c)
G['T_TOTALS']=tab(H,tr,['---']+['---:']*(len(H)-1)); TOT=tr[-1]
G['N_ISSUE'],G['N_UNK'],G['N_MATCH'],G['N_REC']=map(str,TOT[1:5])
for p in PL: G[p+'_REC']=txt[p].rstrip(); G[p+'_MATCH']=mt[p].rstrip()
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
TW=os.path.dirname(TP); known={}
for d in sorted(glob.glob(TW+'/A[01][0-9]_*')):
    k=os.path.basename(d)[:3]
    if not glob.glob(d+'/'+k+'_AUDIT*.md'): continue
    s=open(sorted(glob.glob(d+'/'+k+'_AUDIT*.md'))[0],encoding='utf-8').read()
    known[k]=set(re.findall(r'\b([A-Z]{1,3}-?\d+[a-z]?)\b',s))
oir=open(glob.glob(NEW+'/doc/00_PROJECT_CONTROL/*OPEN_ISSUES*.md')[0] if glob.glob(NEW+'/doc/00_PROJECT_CONTROL/*OPEN_ISSUES*.md') else glob.glob(NEW+'/doc/**/*OPEN_ISSUES*.md',recursive=True)[0],encoding='utf-8').read()
oids=set(re.findall(r'\bA(?:0\d|1[0-367])-\d\d\b',oir))
A02T=open(sorted(glob.glob(glob.glob(TW+'/A02_*')[0]+'/A02_AUDIT*.md'))[0],encoding='utf-8').read()
def earlier(p):
    s=' '.join(rec[r]['body']+' ' for r in order if r[:2]==p)+' '.join(' '.join(c) for m,c in mat.items() if m[:2]==p)
    s=re.sub(r'`[^`]*`',' ',s)
    s=re.sub(r'\bQ-\d\d \(section',' ',s)
    cur=None; out={}; op=set()
    for m in re.finditer(r'\b(A(?:0\d|1[0-367])-\d\d)\b|\b(A(?:0\d|1[0-367]))(?= )|\b((?:TR|NT|CH|FX|LG|PF|RC|PD|FI|PI|KD|IA|BL|M)-[A-Z]?[A-Z0-9-]*\d+)\b|\b(IS|IC|SN|D|L|OP|FIX)-?\d+|\b([A-Z]{1,3}-?\d+[a-z]?)\b|([.;]) |\bassumption (A\d\d)',s):
        if m.group(1): (op.add(m.group(1)) if m.group(1) in oids else print('BAD OIR',m.group(1),p)); cur=m.group(1)[:3] if False else cur
        elif m.group(2): cur=m.group(2)
        elif m.group(3):
            if m.group(3).startswith('M-') and cur=='A01': out.setdefault(cur,set()).add(m.group(3))
            elif not m.group(3).startswith(('M-','IA','BL')): cur=None if re.match(r'(TR|NT|CH|FX|LG)-',m.group(3)) else cur
        elif m.group(4) and m.group(0).startswith('D-') and cur=='A03' and m.group(0) in known['A03']: out.setdefault(cur,set()).add(m.group(0))
        elif m.group(4) and m.group(0).startswith('L-') and cur=='A02' and re.search(r'\b'+re.escape(m.group(0))+r'\b',A02T): out.setdefault(cur,set()).add(m.group(0))
        elif m.group(6)=='.': cur=None
        elif m.group(5) and cur:
            c=m.group(5)
            if c in known[cur] and re.match(r'[A-Z]{2}-\d\d$|[CSBWM]-?\d+[a-z]?$|EQ-|R1[89]$',c) or (c in known[cur] and cur in('A02','A03') and re.match(r'[A-Z]-\d\d$',c)): out.setdefault(cur,set()).add(c)
    return '; '.join('%s %s'%(k,', '.join(sorted(out[k],key=lambda x:(re.sub(r'\d.*','',x),int(re.search(r'\d+',x).group()),x)))) for k in sorted(out))+('; and, of the Open Issues Register, '+', '.join(sorted(op)) if op else '; of the Open Issues Register none')
for p in PL: G[p+'_EARLIER']=earlier(p)
def fill(t,g):
    return re.sub(r'\{\{(\w+)\}\}',lambda m:g[m.group(1)] if m.group(1) in g else V.get(m.group(1),m.group(0)),t)
# statements
sts={}
for k,t in ev.items():
    for x in re.findall(r'\b%s-S\d{3}\b'%k,t): sts.setdefault(k,set()).add(x)
defs={k:set(re.findall(r'^- (%s-S\d{3})\b'%k,t,re.M)) for k,t in ev.items()}
print('STATEMENTS',{k:len(v) for k,v in defs.items()},sum(len(v) for v in defs.values()))
def expand(t):
    out=set()
    for m in re.finditer(r'\b(PF|RC|PD|FI|PI)-S(\d{3}) to (?:\1-)?S?(\d{3})\b',t):
        for i in range(int(m.group(2)),int(m.group(3))+1):
            if '%s-S%03d'%(m.group(1),i) in defs[m.group(1)]: out.add('%s-S%03d'%(m.group(1),i))
    out|=set(re.findall(r'\b(?:PF|RC|PD|FI|PI)-S\d{3}\b',t)); return out
body=''.join(G[p+'_REC']+G[p+'_MATCH'] for p in PL)
cited=expand(body+G['T_INHA']+G['T_INHR']+tpl)
for x in sorted(cited):
    if x not in defs[x[:2]]: print('BAD STATEMENT',x)
unc={k:sorted(defs[k]-cited) for k in EV}
G['STMT_ROWS']=tab(['File','Statements','Cited in this AUDIT','Not cited','Which'],[[k,len(defs[k]),len(defs[k])-len(unc[k]),len(unc[k]),', '.join(unc[k]) or 'none'] for k in EV],['---','---:','---:','---:','---'])
open(OUT+'/uncited.txt','w').write('\n'.join(k+': '+', '.join(v) for k,v in unc.items())+'\n')
G['STMT_COUNT']=fill(V.get('STMT_COUNT','{{STMT_ROWS}}').replace('\\n','\n'),G)
G['KD_CONTESTED']=', '.join(r for r in order if kd(r)=='contested'); G['N_CONT']=str(sum(kd(r)=='contested' for r in order))
for p,s,n in PARTS: G['TITLE_'+p]=n
a=fill(fill(tpl,G),G)
refsok(a,'audit')
def expis(t):
    out=set(re.findall(r'\bIS-\d{3}\b',t))
    for m in re.finditer(r'\bIS-(\d{3}) to (?:IS-)?(\d{3})\b',t):
        for i in range(int(m.group(1)),int(m.group(2))+1):
            if 'IS-%03d'%i in isr: out.add('IS-%03d'%i)
    return out
strip=lambda s: re.sub(r'\bA(?:0\d|1[0-367]) IS-\d+(?:\.\d+)?(?: to IS-\d+)?','',s)
use={}
for r in order:
    for x in expis(strip(rec[r]['title']+rec[r]['body'])): use.setdefault(x,[]).append(r)
for m,c in mat.items():
    for x in expis(strip(' '.join(c))): use.setdefault(x,[]).append(m)
rama=rows('tpl/rama.txt')
for c in ic:
    for x in expis(strip(' '.join(c))): use.setdefault(x,[]).append(c[0])
for x in expis(strip(' '.join(' '.join(r) for r in rama))): use.setdefault(x,[]).append('section 4')
for r in oirt: use.setdefault(r[1],[]).append('AUDIT 4.3')
for x in expis(strip(tpl[tpl.index('### 7.6 '):tpl.index('## 8. Part FX')])): use.setdefault(x,[]).append('AUDIT 7.6')
for x in use:
    if x not in isr: print('BAD IS',x,use[x])
G['IS_TABLES']='\n\n'.join('### 2.%d %s\n\n'%(i+1,s[0])+tab(['IS','File and lines','Subject (short)','Cited by'],[[c[0],c[1],c[2].replace('|','/'),', '.join(use.get(c[0],[])) or 'context; no record'] for c in s[1]]) for i,s in enumerate(secs))
nocite=[x for x in isr if x not in use]; print('IS ROWS NOT CITED',len(nocite),nocite)
def icuse(n):
    o=[r for r in order if re.search(r'(?<!A\d\d )\b%s\b'%n,strip2(rec[r]['body']))]+[m for m,c in mat.items() if re.search(r'\b%s\b'%n,strip2(' '.join(c)))]
    return o
strip2=lambda s: re.sub(r'\bA(?:0\d|1[0-367]) IC-\d+(?:(?:, | and | to )IC-\d+)*','',s)
icr=[]
for c in ic:
    u=icuse(c[0]);
    if not u: print('IC NOT USED',c[0])
    icr.append([c[0],c[1],c[2],', '.join(u)])
G['IC_TABLE']=tab(['IC','Sources in conflict','Subject','Recorded in'],icr)
for x in set(re.findall(r'\bIC-\d\d\b',strip2(body))):
    if x not in {c[0] for c in ic}: print('BAD IC',x)
G['RAMA_TABLE']=tab(['Date in the legacy file','What it says','Row','AUDIT record'],rama)
n=lambda *w: ', '.join('2.%d'%(i+1) for i,s in enumerate(secs) if any(k in s[0] for k in w))
G.update(S_CFG=n('The predecessor'),S_DOC=n('The map','approval folder',"The operator's own documents"),S_COM=n('The package','The entry point','The delivery','The checks of Phase A','The checks of Phase B','The predecessor','The readers','The messages','Two days of July 2026'),S_DEC=n('approval folder','The audit notes','Two days of July 2026','Two notes of the project'),S_TST=n('The tests'),S_PRJ=n("Rama's answers"))
b=fill(fill(rd('tpl/is_tpl.md'),G),G); refsok(b,'is')
for nme,t in (('AUDIT',a),('IS',b)):
    l=re.findall(r'\{\{\w+\}\}',t); 
    if l: print('UNFILLED',nme,l)
os.makedirs(OUT+'/evidence',exist_ok=True)
open(OUT+'/A20_AUDIT_2026-12-24.md','w',encoding='utf-8').write(a.rstrip()+'\n'); open(OUT+'/evidence/A20_AUDIT_INTENT_SOURCES_2026-12-24.md','w',encoding='utf-8').write(b.rstrip()+'\n')
print('TOTAL',TOT,'IS',G['N_IS'],'IC',G['N_IC'],'INH',G['N_INHA'],G['N_INHR'],'LINES',a.count('\n'),b.count('\n'))
