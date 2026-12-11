#!/usr/bin/env python3
"""Owner field of a record in a topic AUDIT: '- **Owner:**' bullet under '#### <ID> — ' or the Owner/Result cell of a table row. Read-only."""
import re, glob, sys, json
TW = '/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/'
_cache = {}
def lines(topic):
    if topic not in _cache:
        f = glob.glob(TW + f'{topic}_*/{topic}_AUDIT_*.md')[0]
        _cache[topic] = (f.split('/')[-1], open(f, encoding='utf-8').read().split('\n'))
    return _cache[topic]
def owner(topic, rid):
    fn, t = lines(topic)
    # record heading
    for i, l in enumerate(t):
        if re.match(r'^#{4,6} ' + re.escape(rid) + r' — ', l):
            for j in range(i + 1, min(i + 80, len(t))):
                if t[j].startswith('- **Owner:**'):
                    return dict(file=fn, kind='record', head=i + 1, line=j + 1, title=l.split(' — ', 1)[1][:150], owner=t[j][len('- **Owner:** '):])
                if t[j].startswith('#'):
                    break
            return dict(file=fn, kind='record', head=i + 1, line=None, title=l.split(' — ', 1)[1][:150], owner=None)
    # table row whose first cell is the ID, inside a table with an Owner/Result column
    for i, l in enumerate(t):
        if l.startswith('| ' + rid + ' |'):
            hdr = None
            for k in range(i, 0, -1):
                if t[k].startswith('|---'):
                    hdr = [c.strip() for c in t[k - 1].strip().strip('|').split('|')]; break
            cells = [c.strip() for c in l.strip().strip('|').split('|')]
            oc = None
            if hdr:
                for n, h in enumerate(hdr):
                    if h.lower().startswith('owner') or h.lower().startswith('result'):
                        oc = n
            ti = next((n for n, h in enumerate(hdr or []) if h.lower() == 'title'), 1)
            return dict(file=fn, kind='table', head=None, line=i + 1, title=(cells[ti] if len(cells) > ti else '')[:150], owner=(cells[oc] if oc is not None and oc < len(cells) else None), header=(hdr[oc] if hdr and oc is not None else None))
    return None
if __name__ == '__main__':
    for a in sys.argv[1:]:
        tp, i = a.split(':')
        print(tp, i, json.dumps(owner(tp, i), ensure_ascii=False)[:700])
