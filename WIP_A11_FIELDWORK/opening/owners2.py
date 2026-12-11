#!/usr/bin/env python3
"""Second pass: records in the A01-A10 AUDITs whose Owner text names A11: '- **Owner:**' bullets under record headings,
and table rows whose header has a cell containing 'owner' (e.g. 'Owner', 'Result; owner; cross-reference', 'Result and classification'
is NOT included unless it says owner). Only rows whose first cell is an ID of the AUDIT's own scheme (no topic prefix) are kept."""
import re, json, glob, os
TW = '/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/'
OUT = os.path.dirname(os.path.abspath(__file__))
IDRX = re.compile(r'^(?:[A-Z]{1,3}-\d{1,3}[a-z]?|[A-Z]\d{1,3}[a-z]?)$')
res = []
for f in sorted(glob.glob(TW + '*/*_AUDIT_*.md')):
    topic = os.path.basename(f)[:3]
    t = open(f, encoding='utf-8').read().split('\n')
    cur = None; hdr = None; oc = None
    for i, l in enumerate(t):
        m = re.match(r'^#{4,6} ([^ ]+) — (.*)', l)
        if m and IDRX.match(m.group(1)):
            cur = dict(id=m.group(1), title=m.group(2)[:160], line=i + 1); hdr = None; continue
        if l.startswith('#'):
            cur = None; hdr = None; continue
        if cur and l.startswith('- **Owner:**'):
            if re.search(r'\bA11\b', l):
                res.append(dict(topic=topic, id=cur['id'], kind='record', line=i + 1, head_line=cur['line'], title=cur['title'], owner=l[len('- **Owner:** '):]))
            cur = None
        if l.startswith('|'):
            cells = [c.strip() for c in l.strip().strip('|').split('|')]
            if l.startswith('|---'):
                continue
            if i + 1 < len(t) and t[i + 1].startswith('|---'):
                hdr = cells
                oc = next((k for k, c in enumerate(hdr) if 'owner' in c.lower()), None)
                continue
            if hdr is not None and oc is not None and len(cells) == len(hdr) and IDRX.match(cells[0]):
                if re.search(r'\bA11\b', cells[oc]):
                    res.append(dict(topic=topic, id=cells[0], kind='table', line=i + 1, head_line=None, title=(cells[1] if len(cells) > 1 else '')[:160], header=hdr[oc], owner=cells[oc]))
        elif not l.strip():
            hdr = None; oc = None
json.dump(res, open(OUT + '/owners2.json', 'w'), indent=1, ensure_ascii=False)
from collections import Counter
print(len(res), Counter(r['topic'] for r in res))
