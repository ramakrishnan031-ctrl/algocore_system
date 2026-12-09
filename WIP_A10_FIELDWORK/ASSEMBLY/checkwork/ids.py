import re,sys,collections,json
W='/home/claude/a10_fieldwork/'
DR={'P1':W+'P1/A10_P1_ENTRY_HANDOFF_AND_CONSTRUCTION_DRAFT.md','P2':W+'P2/A10_P2_ENTRY_PROTOCOLS_AND_SUBMISSION_DRAFT.md',
'P3':W+'P3/A10_P3_FILL_AND_ENTRY_LIFECYCLE_DRAFT.md','P3A':W+'P3/A10_P3_CARVEOUT_ADDENDUM.md','P5':W+'P5/A10_P5_BOUNDARY_CONFIG_CONCURRENCY_INHERITED_DRAFT.md'}
E=W+'ASSEMBLY/evidence/'
EV={1:E+'A10_ENTRY_HANDOFF_AND_ORDER_CONSTRUCTION_2026-12-09.md',2:E+'A10_ENTRY_PROTOCOLS_AND_BROKER_SUBMISSION_2026-12-09.md',
3:E+'A10_FILL_ACKNOWLEDGEMENT_AND_ENTRY_LIFECYCLE_2026-12-09.md',4:E+'A10_BOUNDARY_MAP_CONFIGURATION_CONCURRENCY_AND_RECOVERY_2026-12-09.md',
5:E+'A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md',6:E+'A10_SOURCE_FILE_INVENTORY_2026-12-09.md'}
START=re.compile(r'^\s*(?:[-*]\s+)?\**(P\dA?-[SM]\d+)\**\s*(?:\(|FACT|INTERPRETATION|UNKNOWN|HISTORICAL|OPEN|KNOWN|AUDIT|\.|:)')
def starts(path, skipquote=True):
    out=[]
    for i,l in enumerate(open(path,encoding='utf-8'),1):
        if skipquote and l.lstrip().startswith('>'): continue
        m=START.match(l)
        if m: out.append((m.group(1),i))
    return out
if __name__=='__main__':
    for k,p in DR.items():
        s=starts(p); c=collections.Counter(x for x,_ in s)
        print(k,len(s),len(c),[x for x in c if c[x]>1][:10])
    for k,p in EV.items():
        s=starts(p); c=collections.Counter(x for x,_ in s)
        print('EV',k,len(s),len(c),[ (x,c[x]) for x in c if c[x]>1][:20])
