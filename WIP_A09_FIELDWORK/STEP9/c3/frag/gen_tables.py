import json,re
S='/home/claude/a09_fieldwork/STEP9/c3/frag/'
iss=json.load(open(S+'issues.json')); I=iss['I']; U=iss['U']
afr=json.load(open(S+'afr.json')); oir=json.load(open(S+'oir.json'))
P='/home/claude/algocore_system/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_2026-11-06.md'
AL=open(P,encoding='utf-8').read().split('\n')
blk=AL[AL.index('### A09 treatment decisions'):AL.index('### A09 findings')]
groups=[];batch=None
for l in blk:
    mb=re.match(r'Batch (\d) of A09',l)
    if mb: batch=int(mb.group(1))
    m=re.match(r'- \*\*Group ([A-Z]{2}-[A-Z]) — (.*?) \((\d+) findings?: (.*?)\)\.\*\* Rama\'s choice: (.*?) \(Open Issues Register (A09-\d+)\)[.;] (.*)',l)
    if m:
        g,t,n,ids,ch,oi,rest=m.groups()
        q=re.search(r'not a design decision\): "(.*)"\s*$',rest) or re.search(r'not a design decision\): "(.*)',rest)
        quote=q.group(1) if q else ''
        earlier=rest[:rest.find('Future-system')] if 'Future-system' in rest else rest
        groups.append(dict(batch=batch,g=g,t=t,n=int(n),ids=[x.strip() for x in ids.split(',')],ch=ch,oi=oi,quote=quote,earlier=earlier))
assert len(groups)==30 and sum(x['n'] for x in groups)==80
gof={i:x for x in groups for i in x['ids']}
def short(s,n=170):
    s=s.strip()
    if len(s)<=n: return s
    cut=s[:n]
    for sep in ['; ',', ',' ']:
        k=cut.rfind(sep)
        if k>n*0.5: return cut[:k]+' (…)'
    return cut+' (…)'
def esc(s): return s.replace('|','\\|')
def t_issues(part):
    def f():
        out=['| Record | Result, as headed in AUDIT 15 (a) | Finding (the record\'s title, shortened where marked "(…)") | Treatment group (entry) |','|---|---|---|---|']
        for k,v in I.items():
            if k[:2]!=part: continue
            g=gof[k]
            out.append(f"| {k} | {esc(v['head'])} | {esc(short(v['title']))} | {g['g']} ({g['oi']}) |")
        return '\n'.join(out)
    return f
def raised_u(k):
    r=afr[k]['raised']
    if r.startswith('07-Dec-2026, A09 issue discussion batch 1'):
        m=re.search(r'\((.*?); answered OPEN',r); return 'batch 1, '+m.group(1)+'; answered OPEN'
    if r.startswith('Not raised'): return 'not raised (no question bears on it)'
    if r.startswith('No question of its own'):
        ents=sorted(set(re.findall(r'A09-\d\d',r)))
        return 'no question of its own; related batch-1 question(s) answered OPEN: '+', '.join(ents)
    return r[:80]
def t_unknown():
    out=['| Record | Result, as headed in AUDIT 15 (b) | What it concerns (the record\'s title, shortened where marked "(…)") | Raised with Rama (Audit Findings Register cell, in brief) |','|---|---|---|---|']
    for k,v in U.items():
        out.append(f"| {k} | {esc(v['head'])} | {esc(short(v['title'],190))} | {esc(raised_u(k))} |")
    return '\n'.join(out)
def first_sentence(q,n=200):
    q=q.replace('“','"').replace('”','"')
    m=re.match(r'(.+?[.])(\s|$)',q)
    s=m.group(1) if m else q
    return short(s,n)
def summary():
    P2='/home/claude/algocore_system/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md'
    summ={}
    for l in open(P2,encoding='utf-8').read().split('\n'):
        m=re.match(r'\| (A09-\d\d) \| (.*?) \| (.*?) \| (.*?) \|$',l)
        if m: summ[m.group(1)]=m.group(2)
    return summ
def t_b1():
    out=['| Entry (item) | Records named | Question, in brief (the entry\'s title) | Rama\'s answer (07-Dec-2026) | Accepted Phase 2 consideration, in brief (first sentence of ChatGPT\'s wording, quoted in full in the entry\'s Resolution (3)) |','|---|---|---|---|---|']
    P2='/home/claude/algocore_system/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md'
    OL=open(P2,encoding='utf-8').read().split('\n')
    summ={}
    for l in OL:
        m=re.match(r'\| (A09-\d\d) \| (.*?) \| (.*?) \| (.*?) \|$',l)
        if m: summ[m.group(1)]=m.group(2)
    for i in range(1,37):
        k='A09-%02d'%i; v=oir[k]
        title=v['title']; item=title.split(':')[0]; tq=title[len(item)+1:].strip().replace('Your note','[Rama\'s] note').replace('your answer','[Rama\'s] answer')
        r=v['Resolution']; q=re.search(r'\(3\).*?: "(.*?)" Accepted',r) or re.search(r'\(3\).*?: "(.*)"',r)
        rec=re.sub(r'\s*\(([^()]*\([^()]*\))*[^()]*;\s*batch-1 item [AB]\d+\)$','',summ[k])
        out.append(f"| {k} ({item}) | {esc(summ[k])} | {esc(tq)} | OPEN | {esc(first_sentence(q.group(1)) if q else '?')} |")
    return '\n'.join(out)
def earlier_items(e):
    # earlier-topic IDs named in a group's record: "A0n XX-nn", "A0n-nn", and bare "XX-nn" continuing a list
    # whose nearest preceding topic prefix (A01 to A08) in the same clause gives the topic (checker's fix)
    found=set(re.findall(r'\bA0[1-8] [A-Z]{1,3}-\d+\b|\bA0[1-8]-\d+\b|\bA0[1-8] C\d+[a-z]?\b',e))
    for m in re.finditer(r'\b([A-Z]{1,3})-(\d+)\b',e):
        tok=m.group(0); pre=e[:m.start()]
        if re.search(r'A0\d[ -]$',pre) or re.search(r'A09-$',pre): continue
        if m.group(1) in ('PD','PS','RE','FL','LR','GA','XC','D','IC','IS','RS','CD','Q','TG'): continue
        tops=list(re.finditer(r'\bA0([1-9])[ -]',pre))
        if not tops: continue
        t=tops[-1]
        if t.group(1)=='9': continue
        found.add('A0'+t.group(1)+' '+tok)
    return sorted(found,key=lambda s:(s[:3],s))
def t_groups():
    out=['| Batch, group — subject (Audit Findings Register) | Findings (count) | Rama\'s choice (entry) | Earlier topics\' items named in the group\'s record (by script) | Accepted suggestion, in brief (its opening words; quoted in full in the register) |','|---|---|---|---|---|']
    for x in groups:
        ear=earlier_items(x['earlier'])
        out.append(f"| {x['batch']}, {x['g']} — {esc(x['t'])} | {', '.join(x['ids'])} ({x['n']}) | {esc(x['ch'])} ({x['oi']}) | {', '.join(ear) if ear else '—'} | {esc(short(x['quote'],150))} |")
    return '\n'.join(out)
def t_treat_open():
    out=['| Entry | Batch, group | Findings | Status (as recorded in the entry) |','|---|---|---|---|']
    for x in groups:
        v=oir[x['oi']]
        st=v['Status']
        st=st.split(' New-system input:')[0]
        out.append(f"| {x['oi']} | {x['batch']}, {x['g']} | {', '.join(x['ids'])} | {esc(st)} |")
    return '\n'.join(out)
def t_b1_open():
    out=['| Entry (item) | Kind (its Status) | Records (the summary table\'s AUDIT IDs cell) | Next action (as recorded) |','|---|---|---|---|']
    sm=summary()
    for i in range(1,37):
        k='A09-%02d'%i; v=oir[k]; item=v['title'].split(':')[0]
        kind=v['Status'].split(':')[0]
        out.append(f"| {k} ({item}) | {kind} | {esc(sm[k])} | {esc(v.get('Next action',''))} |")
    return '\n'.join(out)
GEN={'<!-- ISSUES_PD -->':t_issues('PD'),'<!-- ISSUES_PS -->':t_issues('PS'),'<!-- ISSUES_RE -->':t_issues('RE'),'<!-- ISSUES_FL -->':t_issues('FL'),'<!-- ISSUES_LR -->':t_issues('LR'),'<!-- ISSUES_GA -->':t_issues('GA'),'<!-- ISSUES_XC -->':t_issues('XC'),'<!-- UNKNOWN_TABLE -->':t_unknown,'<!-- B1_TABLE -->':t_b1,'<!-- GROUPS_TABLE -->':t_groups,'<!-- TREAT_OPEN -->':t_treat_open,'<!-- B1_OPEN -->':t_b1_open}
if __name__=='__main__':
    for k,f in GEN.items(): print(k); print(f()[:1500]); print()
AUD='/home/claude/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/A09_AUDIT_2026-12-06.md'
AUL=open(AUD,encoding='utf-8').read().split('\n')
def t_ic():
    s=next(i for i,l in enumerate(AUL) if l.startswith('| Conflict | Behaviour or record point'))
    out=['| Conflict | Behaviour or record point (the intent-sources file) | Records that carry it |','|---|---|---|']
    for l in AUL[s+2:]:
        if not l.startswith('| IC-'): break
        out.append(l)
    return '\n'.join(out)
def t_handoff():
    s=next(i for i,l in enumerate(AUL) if l.startswith('| Topic | Parts and records named'))
    out=['| Receiving topic | A09 records named in the parts\' handoff rows (AUDIT 13, second column) | Count |','|---|---|---:|']
    tot=0
    for l in AUL[s+2:]:
        if not l.startswith('| A'): break
        c=l.split(' | ')
        topic=c[0].strip('| ')
        ids=[]
        for x in re.findall(r'\b(?:PD|PS|RE|FL|LR|GA|XC)-\d+\b',c[1]):
            if x not in ids: ids.append(x)
        ids=sorted(ids,key=lambda z:(['PD','PS','RE','FL','LR','GA','XC'].index(z[:2]),int(z[3:])))
        out.append(f"| {topic} | {', '.join(ids)} | {len(ids)} |")
    return '\n'.join(out)
GEN['<!-- IC_TABLE -->']=t_ic
GEN['<!-- HANDOFF_TABLE -->']=t_handoff
