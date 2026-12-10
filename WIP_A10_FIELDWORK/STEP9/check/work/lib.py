# Checker's read-only loader: reads committed files with git show at 0899107 (no copies written).
import subprocess, functools, re
REPO='/home/claude/algocore_system'; C='0899107'
T='doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/'
A10=T+'A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/'
R='doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
F='doc/00_PROJECT_CONTROL/01_PROJECT_FOUNDATION/'
P={
 'AUDIT':A10+'A10_AUDIT_2026-12-09.md','STUDY':A10+'A10_STUDY_2026-12-09.md',
 'IS':A10+'evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md',
 'P5B':A10+'evidence/A10_BOUNDARY_MAP_CONFIGURATION_CONCURRENCY_AND_RECOVERY_2026-12-09.md',
 'P1':A10+'evidence/A10_ENTRY_HANDOFF_AND_ORDER_CONSTRUCTION_2026-12-09.md',
 'P2':A10+'evidence/A10_ENTRY_PROTOCOLS_AND_BROKER_SUBMISSION_2026-12-09.md',
 'P3':A10+'evidence/A10_FILL_ACKNOWLEDGEMENT_AND_ENTRY_LIFECYCLE_2026-12-09.md',
 'P5H':A10+'evidence/A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md',
 'INV':A10+'evidence/A10_SOURCE_FILE_INVENTORY_2026-12-09.md',
 'AFR':R+'AUDIT_FINDINGS_REGISTER_2026-11-06.md','OIR':R+'OPEN_ISSUES_REGISTER_2026-11-05.md',
 'TCR':R+'TOPIC_COMPLETION_REGISTER_2026-11-04.md','DR':R+'DECISION_REGISTER_2026-11-04.md',
 'A09':T+'A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/A09_RECONCILED_TOPIC_RECORD_2026-12-08.md',
}
@functools.lru_cache(None)
def src(k, commit=C):
    p=P.get(k,k)
    return subprocess.run(['git','-C',REPO,'show',f'{commit}:{p}'],capture_output=True,check=True).stdout.decode('utf-8')
def lines(k, commit=C): return src(k,commit).split('\n')
REC='/home/claude/a10_fieldwork/STEP9/check/A10_RECONCILED_TOPIC_RECORD_2026-12-10.md'
DRAFT='/home/claude/a10_fieldwork/STEP9/draft/A10_RECONCILED_TOPIC_RECORD_2026-12-10.md'
def rec(): return open(REC,encoding='utf-8').read().split('\n')
def find(k, s):
    return [i+1 for i,l in enumerate(lines(k)) if s in l]

def blocks():
    """AUDIT record blocks: id -> (start line, end line, text lines)."""
    A = lines('AUDIT'); out = {}; cur=None; start=None
    for i,l in enumerate(A,1):
        m = re.match(r'##### ((?:AE|AS|AL|AX)-\d+)\b', l)
        if m or (cur and (l.startswith('### ') or l.startswith('## ') or l.startswith('#### '))):
            if cur: out[cur]=(start,i-1,A[start-1:i-1])
            cur=None
        if m: cur=m.group(1); start=i
    return out

def oir_entries():
    """Open Issues Register A10 entries: id -> dict(field -> (line, text)), plus '_head' -> (line, heading)."""
    O = lines('OIR'); out = {}; cur=None
    for i,l in enumerate(O,1):
        m = re.match(r'### (A10-\d+) — ', l)
        if m: cur=m.group(1); out[cur]={'_head':(i,l)}; continue
        if l.startswith('## ') or (l.startswith('### ') and not m): cur=None
        if cur and l.startswith('| ') and not l.startswith('| Field') and not l.startswith('|---'):
            k = l[2:].split(' | ',1)
            if len(k)==2: out[cur][k[0].strip()]=(i, k[1].rstrip(' |'))
    return out
