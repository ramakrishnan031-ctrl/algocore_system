"""Existing legacy technical records: check A12's entries (record 02) and record 03 s3.11.1 anchors at the baseline."""
import re
R='/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/'
B='/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot/'
t=open(R+'02_REPOSITORY_AND_FILE_MAP.md',encoding='utf-8').read().split('\n')
mods=['core/closure_source','core/mis_blocklist','core/mis_squareoff_timing','orders/closure_classifier','orders/eod_squareoff','orders/mis_autosquareoff','orders/order_reconciler','scripts/eod_broker_reconcile','scripts/eod_cleanup','scripts/eod_verify','scripts/reconcile_positions','scripts/reconcile_pnl','scripts/backfill_closure_source_w8']
for m in mods:
    h='#### `%s` - `%s.py`'%(m.replace('/','.'),m)
    idx=[i for i,l in enumerate(t) if l.startswith(h)]
    src=open(B+m+'.py',encoding='utf-8').read().split('\n'); n=len(src)-1
    if not idx: print(m,'NO ENTRY; baseline lines',n); continue
    i=idx[0]; e=[]
    for l in t[i+1:]:
        if l.startswith('#### ') or l.startswith('### ') or l.startswith('## '): break
        e.append(l)
    body='\n'.join(e)
    ln=int(re.search(r'\*\*Lines:\*\* ([\d,]+)',body)[1].replace(',',''))
    ks=re.search(r'\*\*Key symbols:\*\*(.*)',body)[1]
    ok=bad=0
    for name,no in re.findall(r'`([A-Za-z_\.0-9]+)` \(L(\d+)\)',ks):
        s=name.split('.')[-1]
        if s in src[int(no)-1]: ok+=1
        else: bad+=1; print('   BAD',m,name,no,'|',src[int(no)-1][:90])
    print(m,'record L%d-%d'%(i+1,i+1+len(e)),'lines',ln,'baseline',n,'symbols ok',ok,'bad',bad)
