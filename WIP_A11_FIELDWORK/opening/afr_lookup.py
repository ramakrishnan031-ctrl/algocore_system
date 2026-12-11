#!/usr/bin/env python3
"""Look up AFR rows (classification, status, treatment, finding) for given topic/ID pairs. Read-only."""
import re, sys, json
AFR = '/home/user/algocore_system/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_2026-11-06.md'
t = open(AFR, encoding='utf-8').read().split('\n')
topic = None; rows = {}
for i, l in enumerate(t):
    m = re.match(r'^## (A\d\d) ', l)
    if m: topic = m.group(1); continue
    if topic and l.startswith('| ') and not l.startswith('| Finding ID') and not l.startswith('|---'):
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if len(c) >= 15:
            rows[(topic, c[0])] = dict(line=i+1, finding=c[3], cls=c[10], raised=c[12], treat=c[13], status=c[14], component=c[1])
if __name__ == '__main__':
    for a in sys.argv[1:]:
        tp, i = a.split(':')
        r = rows.get((tp, i))
        print(tp, i, json.dumps(r, ensure_ascii=False)[:900] if r else 'NOT IN AFR')
