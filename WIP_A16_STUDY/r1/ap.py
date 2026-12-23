"""ap.py SRC DST EDITS.py: apply tagged exact replacements (IDS, old, new); each old text must occur exactly once.
new == None with old starting 'AFTER:' is not used. Writes DST and appends the finding map to r1/map_<name>.json."""
import sys, json, re, runpy
src, dst, ed = sys.argv[1:4]
t = open(src, encoding='utf-8').read()
E = runpy.run_path(ed)['E']
bad = 0; m = []
for n, (ids, old, new) in enumerate(E, 1):
    c = t.count(old)
    if c != 1:
        bad += 1; print(f'EDIT {n} ({ids}): old text occurs {c} times: {old[:90]!r}')
        continue
    t = t.replace(old, new)
    m.append([ids.split(), old, new])
if bad:
    print('NOT WRITTEN,', bad, 'bad edits'); sys.exit(1)
open(dst, 'w', encoding='utf-8').write(t)
name = re.sub(r'\W', '_', ed.split('/')[-1][:-3])
json.dump({'file': dst, 'edits': m}, open(f'r1/map_{name}.json', 'w'), ensure_ascii=False)
print('OK', len(E), 'edits ->', dst)
