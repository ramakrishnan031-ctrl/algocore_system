"""Claude's mechanical check of the Round 1 drafts (static; reads the drafts and the legacy files' line counts only)."""
import re, sys, os, json, random, collections
LEG = '/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot'
DRAFTS = {'P1': '/home/user/a11_fieldwork/P1/A11_P1_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_DRAFT.md',
          'P2': '/home/user/a11_fieldwork/P2/A11_P2_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_DRAFT.md'}
ABBR = {'OP': 'orders/order_placer.py', 'OM': 'orders/order_manager.py', 'FEE': 'orders/full_entry_engine.py',
        'CO': 'orders/order_protocol_co.py', 'LIM': 'orders/order_protocol_limit.py', 'TRM': 'orders/tgt_retry_manager.py',
        'SS': 'core/state_store.py', 'MW': 'core/market_windows.py', 'KS': 'capital/kill_switch.py',
        'CL': 'core/config_loader.py', 'SYS': 'config/system_config.yaml', 'ZA': 'broker/zerodha_adapter.py',
        'ORC': 'orders/order_reconciler.py', 'order_monitor': 'broker/order_monitor.py'}
LABELS = ['KNOWN DEFECT (provisional)', 'UNKNOWN / NOT ESTABLISHED', 'INTERPRETATION', 'HISTORICAL', 'OPEN QUESTION', 'FACT']
EXCL = ('config/accounts.csv',)
def nlines(rel):
    p = os.path.join(LEG, rel)
    if any(rel.endswith(e) for e in EXCL) or '.env' in rel or rel.endswith('.local.yaml') or 'token' in os.path.basename(rel):
        return None
    if not os.path.isfile(p):
        return -1
    with open(p, 'rb') as f:
        return f.read().count(b'\n')
res = {}
for part, path in DRAFTS.items():
    text = open(path, encoding='utf-8').read()
    lines = text.split('\n')
    # statements: start at "- Px-Snnn"; continue until next "- " bullet at col 0 or heading or blank-then-non-indented
    stm = collections.OrderedDict(); cur = None
    for ln in lines:
        m = re.match(r'^- (P[12])-S(\d{3})\b(.*)$', ln)
        if m:
            cur = int(m.group(2)); stm.setdefault(cur, []).append(ln); continue
        if cur is not None and (ln.startswith('  ') ):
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
    # references
    bad = []; checked = 0; unknown_abbr = collections.Counter()
    for n, body in stm.items():
        s = ' '.join(x.strip() for x in body)
        last = None
        for m in re.finditer(r'([A-Za-z_][A-Za-z0-9_./-]*\.(?:py|yaml|yml|sql|md|txt|json|cfg|ini)|\b[A-Z]{2,4}\b|order_monitor)?\s*\bL(\d+)(?:\s*-\s*L?(\d+))?', s):
            tok, a, b = m.group(1), int(m.group(2)), m.group(3)
            if tok:
                if tok in ABBR: last = ABBR[tok]
                elif '.' in tok and '/' in tok: last = tok
                elif '.' in tok:
                    cands = [k for k in ABBR.values() if k.endswith('/' + tok)]
                    last = cands[0] if cands else tok
                else:
                    unknown_abbr[tok] += 1; continue
            if last is None: continue
            nl = nlines(last)
            if nl is None: continue
            checked += 1
            if nl == -1: bad.append((n, last, a, b, 'file not found')); continue
            hi = int(b) if b else a
            if a < 1 or hi > nl + 1 or (b and int(b) < a):
                bad.append((n, last, a, b, 'beyond file end %d' % nl if hi > nl + 1 else 'range'))
    res[part] = dict(statements=len(stm), first=min(nums), last=max(nums), duplicates=dup, missing=missing,
                     labels=dict(labs), unlabelled=nolabel, refs_checked=checked, bad_refs=bad[:40],
                     n_bad=len(bad), unknown_tokens=dict(unknown_abbr.most_common(15)))
    json.dump({k: ' '.join(x.strip() for x in v) for k, v in stm.items()}, open('/home/user/a11_fieldwork/claude_checks/%s_statements.json' % part, 'w'), indent=0)
print(json.dumps(res, indent=1, default=str))
