"""A11 assembly checker: parsing helpers (standard library only). Read-only on every input."""
import re, os
F = '/home/user/a11_fieldwork'
PARTS = {
 1: ('P1/A11_P1_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_DRAFT.md', 'P1/A11_P1_CHECK.md', 'ASSEMBLY/evidence/A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md'),
 2: ('P2/A11_P2_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_DRAFT.md', 'P2/A11_P2_CHECK.md', 'ASSEMBLY/evidence/A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md'),
 3: ('P3/A11_P3_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_DRAFT.md', 'P3/A11_P3_CHECK.md', 'ASSEMBLY/evidence/A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md'),
 4: ('P4/A11_P4_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_DRAFT.md', 'P4/A11_P4_CHECK.md', 'ASSEMBLY/evidence/A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md'),
 5: ('P5/A11_P5_CNC_GTT_PROTECTION_DRAFT.md', 'P5/A11_P5_CHECK.md', 'ASSEMBLY/evidence/A11_CNC_GTT_PROTECTION_2026-12-12.md'),
 6: ('P6/A11_P6_SLIPPAGE_AND_SHADOW_RECORDS_DRAFT.md', 'P6/A11_P6_CHECK.md', 'ASSEMBLY/evidence/A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md'),
 7: ('P7/A11_P7_CROSS_PART_SYNTHESIS_DRAFT.md', 'P7/A11_P7_CHECK.md', 'ASSEMBLY/evidence/A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md'),
}
EVSHORT = {1:'EV-P1',2:'EV-P2',3:'EV-P3',4:'EV-P4',5:'EV-P5',6:'EV-P6',7:'EV-P7'}

def lines(rel):
    with open(os.path.join(F, rel), encoding='utf-8') as fh:
        return fh.read().split('\n')

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

def blocks(L, p):
    """Statement blocks: list of (id, start_line_1based, [lines])."""
    out = []
    rx = re.compile(r'^- (P%d-(?:S\d{3}|M\d{2}))\b' % p)
    i = 0
    while i < len(L):
        m = rx.match(L[i])
        if not m:
            i += 1; continue
        j = i + 1
        while j < len(L) and (L[j] == '' or L[j].startswith(' ')):
            j += 1
        k = j
        while k > i + 1 and L[k-1].strip() == '':
            k -= 1
        out.append((m.group(1), i + 1, L[i:k]))
        i = j
    return out

KW = [('mark', re.compile(r'^\s+\((corrected at check:|corrected at E4:|binding correction|added at check)')),
      ('check', re.compile(r'^\s+Check \(P\d CHECK')),
      ('res', re.compile(r'^\s+Resolution \(')),
      ('dw', re.compile(r'^\s+Draft wording')),
      ('q', re.compile(r'^\s+>( |$)'))]

def split_ev(blk):
    """Split an evidence statement block into final text and segments."""
    final = []; segs = []
    started = False
    for ln in blk:
        kind = None
        for k, rx in KW:
            if rx.match(ln):
                kind = k; break
        if kind == 'q' and not started:
            kind = None  # quote inside the final text
        if kind:
            started = True
            segs.append([kind, [ln]])
        elif not started:
            final.append(ln)
        else:
            if segs[-1][0] == 'q':
                segs.append(['tail', [ln]])
            else:
                segs[-1][1].append(ln)
    return final, segs

def check_verdicts(p):
    L = lines(PARTS[p][1])
    d = {}
    rx = re.compile(r'^\| (P%d-S\d{3}) \| ([^|]+?) \| (.*) \|\s*$' % p)
    for n, ln in enumerate(L, 1):
        m = rx.match(ln)
        if m and m.group(1) not in d:
            d[m.group(1)] = (m.group(2).strip(), m.group(3).strip(), n)
    return d
