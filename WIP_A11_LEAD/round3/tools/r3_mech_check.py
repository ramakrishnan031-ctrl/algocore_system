"""Claude's mechanical check of the Round 3 drafts (static; reads the drafts and legacy line counts only)."""
import re, os, json, collections
LEG = '/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot'
F = '/home/user/a11_fieldwork'
DRAFTS = {'P3': F + '/P3/A11_P3_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_DRAFT.md',
          'P4': F + '/P4/A11_P4_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_DRAFT.md'}
ABBR = {'OP': 'orders/order_placer.py', 'OM': 'orders/order_manager.py', 'FEE': 'orders/full_entry_engine.py',
        'CO': 'orders/order_protocol_co.py', 'LIM': 'orders/order_protocol_limit.py', 'TRM': 'orders/tgt_retry_manager.py',
        'SS': 'core/state_store.py', 'KS': 'capital/kill_switch.py', 'CL': 'core/config_loader.py',
        'SYS': 'config/system_config.yaml', 'ZA': 'broker/zerodha_adapter.py', 'ORC': 'orders/order_reconciler.py',
        'STM': 'orders/smart_tgt_manager.py', 'BEM': 'orders/breakeven_manager.py', 'SBM': 'orders/sl_breach_monitor.py',
        'SEM': 'orders/structure_exit_manager.py', 'MON': 'broker/order_monitor.py', 'CS': 'data/candle_store.py',
        'PM': 'orders/price_math.py', 'EV': 'core/events.py'}
LABELS = ['KNOWN DEFECT (provisional)', 'UNKNOWN / NOT ESTABLISHED', 'INTERPRETATION', 'HISTORICAL', 'OPEN QUESTION', 'FACT']
ALLOC = {'P3': ('L1-004 L1-005 L1-009 L1-010 L1-015 L1-026 L1-030 L1-031 L1-035 L1-040 L1-044 L1-047 L1-053 L1-058 '
                'L1-059 L1-060 L1-062 L1-068 L1-083 L1-087 L1-094 L1-025 L1-091 R-07 R-13 R-15 R-24 R-30 R-40 R-42 '
                'R-43 R-44 R-52 R-53 R-09').split(),
         'P4': ('L1-007 L1-008 L1-011 L1-014 L1-028 L1-029 L1-033 L1-043 L1-045 L1-049 L1-061 L1-071 L1-072 L1-073 '
                'L1-074 L1-075 L1-076 L1-077 L1-078 L1-079 L1-080 L1-081 L1-086 L2-04 L2-05 L2-06 L2-07 L1-048 L1-052 '
                'L1-059 L1-089 L1-092 R-10 R-16 R-23 R-45 R-46 R-47 R-48 R-51 R-07 R-09 R-15 R-41 R-43').split()}
MAXS = {'P1': 164, 'P2': 210}
def nlines(rel):
    if rel.endswith('accounts.csv') or '.env' in rel or rel.endswith('.local.yaml') or 'token' in os.path.basename(rel):
        return None
    p = os.path.join(LEG, rel)
    if not os.path.isfile(p):
        return -1
    with open(p, 'rb') as f:
        return f.read().count(b'\n')
res = {}
for part, path in DRAFTS.items():
    text = open(path, encoding='utf-8').read(); lines = text.split('\n')
    stm = collections.OrderedDict(); cur = None
    for ln in lines:
        m = re.match(r'^- (P[34])-S(\d{3})\b(.*)$', ln)
        if m:
            cur = int(m.group(2)); stm.setdefault(cur, []).append(ln); continue
        if cur is not None and ln.startswith('  '):
            stm[cur].append(ln); continue
        cur = None
    nums = list(stm.keys())
    dup = [n for n, c in collections.Counter(re.findall(r'^- %s-S(\d{3})\b' % part, text, re.M)).items() if c > 1]
    missing = sorted(set(range(1, max(nums) + 1)) - set(nums))
    labs = collections.Counter(); nolabel = []
    for n, body in stm.items():
        head = body[0][len('- %s-S%03d' % (part, n)):].strip().lstrip('[')
        hit = [L for L in LABELS if head.startswith(L)]
        if hit: labs[hit[0]] += 1
        else: nolabel.append(n)
    xref_bad = []
    for m in re.finditer(r'\b(P[1-7])-S(\d{3})\b', text):
        p, n = m.group(1), int(m.group(2))
        if p == part and n not in stm: xref_bad.append(m.group(0))
        if p in MAXS and n > MAXS[p]: xref_bad.append(m.group(0))
        if p not in MAXS and p != part: xref_bad.append(m.group(0) + ' (other R3/R5+ part)')
    bad = []; checked = 0; unknown = collections.Counter()
    for n, body in stm.items():
        s = ' '.join(x.strip() for x in body); last = None
        for m in re.finditer(r'([A-Za-z_][A-Za-z0-9_./-]*\.(?:py|yaml|yml|sql|md|txt|json)|\b[A-Z]{2,4}\b)?\s*\bL(\d+)(?:\s*-\s*L?(\d+))?', s):
            tok, a, b = m.group(1), int(m.group(2)), m.group(3)
            if tok:
                if tok in ABBR: last = ABBR[tok]
                elif '.' in tok and '/' in tok: last = tok
                elif '.' in tok:
                    c = [k for k in ABBR.values() if k.endswith('/' + tok)]
                    last = c[0] if c else tok
                else:
                    unknown[tok] += 1; continue
            if last is None: continue
            nl = nlines(last)
            if nl is None: continue
            checked += 1
            if nl == -1: bad.append((n, last, a, b, 'file not found')); continue
            hi = int(b) if b else a
            if a < 1 or hi > nl + 1 or (b and int(b) < a):
                bad.append((n, last, a, b, 'beyond end %d' % nl if hi > nl + 1 else 'range'))
    miss_alloc = [i for i in ALLOC[part] if not re.search(r'\b%s\b' % re.escape(i), text)]
    res[part] = dict(statements=len(stm), first=min(nums), last=max(nums), duplicates=dup, missing=missing,
                     labels=dict(labs), unlabelled=nolabel, xref_bad=sorted(set(xref_bad)), refs_checked=checked,
                     n_bad=len(bad), bad_refs=bad[:40], unknown_tokens=dict(unknown.most_common(12)),
                     alloc_not_mentioned=miss_alloc)
    json.dump({k: ' '.join(x.strip() for x in v) for k, v in stm.items()},
              open('/home/user/a11_lead/claude_checks/%s_statements.json' % part, 'w'), indent=0)
print(json.dumps(res, indent=1, default=str))
