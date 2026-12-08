# Independent source loader for the A09 RTR check (checker's own parsing; read only on the repository).
import re, subprocess
REPO = '/home/claude/algocore_system'
T = REPO + '/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/'
R = REPO + '/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
REC = '/home/claude/a09_fieldwork/STEP9/A09_RECONCILED_TOPIC_RECORD_2026-12-08.md'

def show(path):
    # content at c31c79d (not the working tree), to be sure
    rel = path.replace(REPO + '/', '')
    return subprocess.run(['git', '-C', REPO, 'show', 'c31c79d:' + rel], capture_output=True, text=True, check=True).stdout

AUD = show(T + 'A09_AUDIT_2026-12-06.md'); AL = AUD.split('\n')
STU = show(T + 'A09_STUDY_2026-12-01.md'); SL = STU.split('\n')
OIR = show(R + 'OPEN_ISSUES_REGISTER_2026-11-05.md'); OL = OIR.split('\n')
AFR = show(R + 'AUDIT_FINDINGS_REGISTER_2026-11-06.md'); FL_ = AFR.split('\n')
TCR = show(R + 'TOPIC_COMPLETION_REGISTER_2026-11-04.md')
DR = show(R + 'DECISION_REGISTER_2026-11-04.md')
SI = show(R + 'SOURCE_INVENTORY_2026-11-04.md')
EVN = ['A09_AUDIT_INTENT_SOURCES_2026-12-06.md', 'A09_CONFIGURATION_AND_CROSS_TOPIC_ITEMS_2026-12-01.md',
       'A09_FUND_MANAGER_LIFECYCLE_2026-12-01.md', 'A09_GOVERNOR_ALLOCATOR_AND_SHADOW_ENGINE_2026-12-01.md',
       'A09_LEDGER_REHYDRATION_INVARIANT_AND_DRIFT_2026-12-01.md', 'A09_POSITION_SIZER_2026-12-01.md',
       'A09_PRICE_DERIVATION_AND_PRICE_MATH_2026-12-01.md', 'A09_PRIOR_TOPIC_HANDOFFS_2026-12-01.md',
       'A09_RISK_ENGINE_AND_PROCESSOR_CAPS_2026-12-01.md', 'A09_SOURCE_FILE_INVENTORY_2026-12-01.md']
EV = {n: show(T + 'evidence/' + n) for n in EVN}
RECT = open(REC, encoding='utf-8').read()

def sec(lines, start_pred, end_pred):
    s = next(i for i, l in enumerate(lines) if start_pred(l))
    e = next(i for i, l in enumerate(lines) if i > s and end_pred(l))
    return lines[s:e]

# ---- AUDIT record blocks
def audit_records():
    res = {}; cur = None
    for l in AL:
        if l.startswith('## 12.'): break
        m = re.match(r'##### ([A-Z]{2}-\d+) — (.*)', l)
        if m: cur = m.group(1); res[cur] = {'title': m.group(2), 'rc': None}; continue
        if cur and l.startswith('- **Result and classification:**') and res[cur]['rc'] is None:
            res[cur]['rc'] = l.split(':**', 1)[1].strip()
    return res

def match_rows():
    rows = {}
    for n in range(5, 12):
        blk = sec(AL, lambda l, n=n: l.startswith(f'### {n}.4 '), lambda l, n=n: l.startswith(f'### {n}.5 '))
        for l in blk:
            m = re.match(r'\| ([A-Z]{2}-\d+) \|', l)
            if m: rows[m.group(1)] = l
    return rows

# ---- AUDIT 15 lines
def a15():
    blk = sec(AL, lambda l: l.startswith('## 15.'), lambda l: l.startswith('## 16.'))
    out = {}; part = None
    for l in blk:
        if l.startswith('(a)'): part = 'a'
        elif l.startswith('(b)'): part = 'b'
        elif l.startswith('(c)'): part = 'c'
        elif l.startswith('(d)'): part = 'd'
        elif l.startswith('(e)'): part = 'e'
        m = re.match(r'- \*\*([A-Z]{2}-\d+)\*\* \(', l)
        if m and part in 'ab':
            rest = l[l.index('** (') + 3:]
            d = 0
            for j, ch in enumerate(rest):
                if ch == '(': d += 1
                elif ch == ')':
                    d -= 1
                    if d == 0: break
            head = rest[1:j]; after = rest[j + 1:]
            assert after.startswith(': '), (m.group(1), after[:20])
            after = after[2:]
            k = after.find(' Severity or impact: ')
            title = after[:k] if k >= 0 else after
            out[m.group(1)] = dict(part=part, head=head, title=title, line=l)
    return out, blk

# ---- AFR A09 rows
def afr_rows():
    s = FL_.index('### A09 findings'); e = FL_.index('### A09 counts')
    hdr = None; rows = {}
    for l in FL_[s:e]:
        if l.startswith('| ID ') or l.startswith('| Finding ID'): hdr = l
        if re.match(r'\| [A-Z]{2}-\d+ \|', l):
            c = [x.strip() for x in re.split(r'(?<!\\)\|', l)[1:-1]]
            rows[c[0]] = c
    return rows, hdr, FL_[s:e]

def afr_treat_block():
    return FL_[FL_.index('### A09 treatment decisions'):FL_.index('### A09 findings')]

# ---- OIR A09 entries
def oir_entries():
    s = next(i for i, l in enumerate(OL) if l.startswith('## A09 '))
    ents = {}; summ = {}; cur = None
    for l in OL[s:]:
        if l.startswith('## ') and not l.startswith('## A09'): break
        m = re.match(r'### (A09-\d+) — (.*)', l)
        if m: cur = m.group(1); ents[cur] = {'title': m.group(2)}; continue
        ms = re.match(r'\| (A09-\d\d) \| (.*) \|$', l)
        if ms and cur is None:
            c = [x.strip() for x in re.split(r'(?<!\\)\|', l)[1:-1]]
            summ[c[0]] = c
            continue
        if cur and l.startswith('| ') and not l.startswith('| Field') and not l.startswith('|---'):
            c = l[2:].split(' | ', 1)
            if len(c) == 2: ents[cur][c[0].strip()] = c[1][:-2] if c[1].endswith(' |') else c[1]
    return ents, summ, OL[s:]
