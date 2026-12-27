"""build_pi15.py [1|2|3]: builds the three files of A15's ledger of inherited items from the registers, the approved records, the AUDITs and Claude's texts. Read-only on the records."""
import sys, re, os, subprocess
PARTS = [a for a in sys.argv[1:]] or ["1", "2", "3"]
sys.argv = ["x"]; HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; sys.path.insert(0, HERE)
import lists15 as L, pitab as T, owners15 as O, pi_lists15 as PL, rows_a15 as R
from collections import Counter
EV = "/home/user/a15/study/ev/"
OUT = {"1": "A15_INHERITED_ITEMS_PART_1_COUNTS_MAP_AND_A01_TO_A07_2026-12-27.md", "2": "A15_INHERITED_ITEMS_PART_2_A08_TO_A20_AND_OPEN_ISSUES_2026-12-27.md", "3": "A15_INHERITED_ITEMS_PART_3_OTHER_RECORDS_AND_MENTIONS_2026-12-27.md"}
SO = ["side_owner_1.txt", "side_owner_2.txt", "side_owner_3.txt"]
early = {f"A{i:02d}" for i in range(1, 8)}
W1 = [k for k in L.OWNER if k[0] in early]; W2 = [k for k in L.OWNER if k[0] not in early]
def dsp(d): return ", ".join(f"{q} {d.get(q, 0)}" for q in "RAC")
def add(a, b): return {q: a.get(q, 0) + b.get(q, 0) for q in "RAC"}
own1, d1, k1 = T.table(SO, W1, 1); own2, d2, k2 = T.table(SO, W2, len(W1) + 1)
a11, da, ka = T.table(["side_a11.txt"], L.A11, 1); txt, dt, kt = T.table(["side_text.txt"], L.TEXT, 1)
kO = Counter({**k1, **k2}.values()); kA = Counter(ka.values()); kT = Counter(kt.values())
sO, sA, sT = set(L.OWNER), set(L.A11), set(L.TEXT); rest = [k for k in L.AFR if k not in sO | sA | sT]
assert len(sO) == len(L.OWNER) and not (sO & sA) and not (sT & (sO | sA)) and len(sA) == len(L.A11)
inn = lambda s: sum(k in s for k in L.AFR)
v = PL.verify(); n = PL.n
allk = L.OWNER + L.A11 + L.TEXT + rest
no15 = [k for k in allk if "A15" not in O.topics(*k)]
ST = ["T1 AGREED, Phase 2", "AGREED", "AGREED in part, OPEN QUESTION in part", "OPEN QUESTION", "covered by another item's treatment", "no treatment (UNKNOWN)", "no register row"]
def status(ks):
    c = Counter()
    for k in ks:
        r = L.A.get(k)
        if not r: c[ST[6]] += 1; continue
        s = r[14]
        c[ST[2] if s.startswith("AGREED in part") else ST[0] if s.startswith("T1 AGREED") else ST[4] if s.startswith("Covered") else ST[5] if s.startswith("UNKNOWN") else s] += 1
    assert set(c) <= set(ST), c
    return [c[q] for q in ST]
# Open Issues Register
OI = L.E; per = Counter(t for t, _ in L.OWNER); pt = Counter(t for t, _ in L.TEXT); po = Counter(k[:3] for k in L.OIR); pr = Counter(t for t, _ in rest); per["A11"] = len(L.A11)
S = {"PER": ", ".join(f"{t} {c}" for t, c in per.items() if t != "A11"), "NOWN": len(L.OWNER), "OISS": kO["ISSUE"], "OUNK": kO["UNKNOWN"], "OMAT": kO["MATCH"], "DOWN": dsp(add(d1, d2)),
"NA11": len(L.A11), "AISS": kA["ISSUE"], "AMAT": kA["MATCH"], "DA11": dsp(da), "OIRN": len(OI), "NOIR": len(L.OIR), "NAFR": len(L.AFR), "CO": inn(sO), "CA": inn(sA), "CT": inn(sT), "CR": len(rest),
"NTXT": len(L.TEXT), "TMAT": kT["MATCH"], "TISS": kT["ISSUE"], "TUNK": kT["UNKNOWN"], "TOTH": kT["OTHER"], "DTXT": dsp(dt), "NNO": len(no15),
"STAT": "\n".join(["| Group | " + " | ".join(ST) + " |", "|" + "---|" * 8] + [f"| {g} | " + " | ".join(str(x) for x in status(ks)) + " |" for g, ks in (("owner rows", L.OWNER), ("items of A11's rows", L.A11), ("(d), Owner text only", L.TEXT), ("rows of section 5.1", rest))]),
"NREC": v["rec"], "NOL": v["oir"], "NAL": v["afr"], "NAUD": f"{v['aud']:,}", "NSTU": sum(v["study"].values()), "NEV": f"{sum(v['ev'].values()):,}", "N21": len(W1), "N22": len(W2)}
assert kO["OTHER"] == 1 and kO["ISSUE"] + kO["MATCH"] + kO["UNKNOWN"] + 1 == len(L.OWNER)
for t in ("A01", "A02", "A03", "A04", "A05", "A06", "A07", "A08", "A09", "A10", "A11", "A12", "A13", "A14", "A16", "A17", "A20"): S["M" + t[1:]] = f"{per[t]} / {pt[t]} / {po[t]} / {pr[t]}"
BLK = {"OWN1": own1, "OWN2": own2, "A11": a11, "TXT": txt}
def fill(part, blocks, extra=None):
    t = open(HERE + f"pi{part}_tpl.md", encoding="utf-8").read()
    for k in blocks:
        x = BLK[k]; assert t.count(f"\n@@{k}@@\n") == 1, k; t = t.replace(f"\n@@{k}@@\n", "\n" + "\n".join(x) + "\n")
    for k, x in {**S, **(extra or {})}.items(): t = t.replace(f"@@{k}@@", str(x))
    assert "@@" not in t, re.findall(r"@@\w+@@", t)
    assert t.endswith("\n") and not t.endswith("\n\n")
    open(EV + OUT[part], "w", encoding="utf-8").write(t); print(part, "LINES", t.count("\n"), "CHARS", len(t)); return t
if __name__ == "__main__":
    if "1" in PARTS: fill("1", ["OWN1"])
    if "2" in PARTS:
        import pi2
        BLK["OIR"] = pi2.oir_rows(L); fill("2", ["OWN2", "A11", "OIR"])
    if "3" in PARTS:
        import pi3
        x = pi3.extra(L, T, O, PL, v, n, rest); BLK.update(x["blocks"]); fill("3", ["TXT"] + list(x["blocks"]), x["values"])
        pi3.check(open(HERE + "pi3_tpl.md", encoding="utf-8").read(), PL)
