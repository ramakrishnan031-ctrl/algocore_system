"""Extract A-disposition items from the A12 HO evidence (sections 4-7) and look for AUDIT records citing them."""
import re, sys, json
ho, *parts = sys.argv[1:]
lines = open(ho, encoding='utf-8').read().split('\n')
sec = None; items = []
for ln in lines:
    m = re.match(r'^## (\d+)\.', ln)
    if m: sec = int(m.group(1)); continue
    if sec in (4, 5, 6, 7) and re.match(r'^\| \d+ \|', ln):
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        items.append({'sec': sec, 'cells': cells})
out = []
for it in items:
    c = it['cells']; disp = c[-1]
    if not re.search(r'\bA\b', disp): continue
    out.append(it)
text = {p: open(p, encoding='utf-8').read() for p in parts}
# record blocks
blocks = []
for p, t in text.items():
    for m in re.finditer(r'^##### ([A-Z]{2}-\d+) — (.*?)(?=^##### |^### |\Z)', t, re.S | re.M):
        blocks.append((m.group(1), m.group(0)))
    for m in re.finditer(r'^\| ([A-Z]{2}-\d+) \|(.*)$', t, re.M):
        blocks.append((m.group(1), m.group(0)))
counts = {4: 0, 5: 0, 6: 0, 7: 0}
for it in out:
    counts[it['sec']] += 1
print('A items per section', counts, 'total', len(out))
json.dump({'items': out}, open('/home/user/a12_work/audit/tools/ho_A_items.json', 'w'), indent=1)
