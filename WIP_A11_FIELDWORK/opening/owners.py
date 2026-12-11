#!/usr/bin/env python3
"""Records in the A01-A10 AUDITs whose Owner field (record bullet or MATCH-table owner cell) names A11."""
import re, json, glob, os
TW = '/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/'
OUT = os.path.dirname(os.path.abspath(__file__))
res = []
for f in sorted(glob.glob(TW + '*/*_AUDIT_*.md')):
    topic = os.path.basename(f)[:3]
    t = open(f, encoding='utf-8').read().split('\n')
    cur = None; hdr = None
    for i, l in enumerate(t):
        m = re.match(r'^#{4,6} ([A-Z]{1,3}\d?-?[A-Z]?\d+[a-z]?|[A-Z]\d+[a-z]?) — (.*)', l)
        if m:
            cur = dict(id=m.group(1), title=m.group(2)[:160], line=i + 1); hdr = None; continue
        if l.startswith('#'):
            cur = None; hdr = None; continue
        if cur and l.startswith('- **Owner:**'):
            if re.search(r'\bA11\b', l):
                res.append(dict(topic=topic, id=cur['id'], kind='record', line=i + 1, head_line=cur['line'], title=cur['title'], owner=l[len('- **Owner:** '):][:400]))
            cur = None
        # MATCH and other tables: header with an Owner column
        if l.startswith('|'):
            cells = [c.strip() for c in l.strip().strip('|').split('|')]
            if hdr is None and any(c.lower().startswith('owner') for c in cells):
                hdr = cells; continue
            if hdr and not l.startswith('|---') and len(cells) == len(hdr):
                oi = next(k for k, c in enumerate(hdr) if c.lower().startswith('owner'))
                if re.search(r'\bA11\b', cells[oi]):
                    res.append(dict(topic=topic, id=cells[0], kind='table', line=i + 1, head_line=None, title=(cells[1] if len(cells) > 1 else '')[:160], owner=cells[oi][:400]))
        elif hdr is not None and not l.strip():
            hdr = None
json.dump(res, open(OUT + '/owners.json', 'w'), indent=1, ensure_ascii=False)
from collections import Counter
print(len(res), Counter(r['topic'] for r in res), Counter(r['kind'] for r in res))
