# Re-extract the 41 considerations with nesting-aware closing-quote detection (read-only on the repository).
import sys, re, json
sys.path.insert(0, "/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *
R = lines("AFR"); s, e = section_range(R, "### A10 treatment decisions")
bul = {}
for i in range(s - 1, e):
    m = re.match(r"^- \*\*((?:AE|AS|AL|AX)-\d+) — (.*?)\*\* (.*)$", R[i])
    if m: bul[m.group(1)] = (i + 1, m.group(2), m.group(3))
ents = json.load(open("oir_entries.json")); afr_map = json.load(open("afr_map.json"))
def close_at(txt, k):
    depth = 0
    for j in range(k, len(txt)):
        if txt[j] != '"': continue
        prev = txt[j - 1] if j > 0 else " "
        if prev in " (—[": depth += 1
        elif depth > 0: depth -= 1
        else: return j
    return None
def cons(txt):
    i = txt.find("Phase 2 consideration (")
    if i < 0: return None, None, None
    j = txt.find('): "', i)
    src = txt[i + len("Phase 2 consideration ("):j]
    k = j + 4
    c = close_at(txt, k)
    return src, txt[k:c], txt[c + 1:c + 60]
old = json.load(open("considerations.json"))
new = {}; changed = []
for rid, (ln, title, txt) in bul.items():
    sa, ca, after_a = cons(txt)
    eid = afr_map[rid][2]
    so, co, after_o = cons(ents[eid]["Resolution"][1])
    new[rid] = dict(old[rid]); new[rid]["text"] = ca; new[rid]["same_text"] = (ca == co); new[rid]["src_same"] = (sa == so)
    if ca != old[rid]["text"]: changed.append(rid)
    print(rid, eid, "AFR==OIR:", ca == co, "src==:", sa == so, "len", len(ca), "quotes", ca.count('"'), "| after:", repr(after_a[:40]))
so, co, after = cons(ents["A10-41"]["Resolution"][1])
new["AX-06"] = dict(old["AX-06"]); new["AX-06"]["text"] = co
if co != old["AX-06"]["text"]: changed.append("AX-06")
print("AX-06 A10-41 len", len(co), "quotes", co.count('"'), "| after:", repr(after[:40]))
print("changed:", changed)
print("all AFR==OIR:", all(v.get("same_text", True) for k, v in new.items() if k != "AX-06"))
json.dump(new, open("considerations_fixed.json", "w"), ensure_ascii=False, indent=0)
