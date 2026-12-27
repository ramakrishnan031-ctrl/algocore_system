"""pi3.py: the made parts of part 3 of the ledger: register rows, lists and counts. Read-only."""
import re
def extra(L, T, O, PL, v, n, rest):
    import afrfiles15 as F
    side = T.rd("side_afr.txt"); assert [(r[0], r[1]) for r in side] == rest, "order of side_afr"
    r9 = []
    for t, x, d, a, s in side:
        i = T.item(t, x); r9.append(f"| {t} {x} | {i[0]} | {i[1]} | {i[2]} | {i[3]} | {a} | {s} | {d} |")
    rows = F.rows(); new = [k for k, kn, m, c in rows if not kn]
    sf = T.rd("side_files.txt"); assert [(r[0], r[1]) for r in sf] == new, "order of side_files"
    r30 = []
    for t, x, a, s in sf:
        i = T.item(t, x); r30.append(f"| {t} {x} | {i[0]} | {i[2]} | {i[3]} | {a} | {s} |")
    w = F.words({k for k, *_ in rows}); per = {}
    for (t, x), m, c in w: per.setdefault(t, []).append(x)
    V = {"NFIL": len(rows), "NFIN": sum(kn for _, kn, _, _ in rows), "NFR": len(new), "NAFRALL": f"{len(L.A):,}", "NWOR": len(w), "WORL": "; ".join(f"{t} " + ", ".join(x) for t, x in per.items())}
    for i, k in enumerate(("own", "item", "bound", "oth"), 1): V[f"R{i}"] = n(PL.REC[k]); V[f"RP{i}"] = PL.show(PL.REC[k])
    V.pop("RP4")
    for i, k in enumerate(("hand", "bound", "oth"), 1): V[f"U{i}"] = n(PL.AUD[k]); V[f"UP{i}"] = PL.show(PL.AUD[k])
    V["AROW"] = v["audrow"]; V["APRO"] = v["aud"] - v["audrow"]; V["AOUT"] = v["audother"]; V["AIN"] = v["aud"] - v["audother"]
    V["PSTU"] = ", ".join(f"{a} {c}" for a, c in v["study"].items()); V["PEV"] = ", ".join(f"{a} {c}" for a, c in v["ev"].items())
    o = v["other"]; g = lambda s: next(c for f, c in o.items() if f.startswith(s))
    V["NDR"] = g("DECISION_REGISTER"); V["NTCR"] = g("TOPIC_COMPLETION"); V["NIX"] = g("MASTER_SYSTEM"); assert len(o) == 3, o
    V["NPAR"] = len(PL.AFR["par"]); V["NOLR"] = sum(len(x) for x in PL.OIR["more"].values())
    return {"blocks": {"AFR9": r9, "FIL": r30}, "values": V}
def check(t, PL):
    """the hand-written tables must name exactly the lines of the sorted lists"""
    seg = t.split("| Record, lines |")[1].split("### 6.2")[0]; got = []
    for l in seg.split("\n"):
        if l.startswith("| A"):
            for p in l.split("|")[1].split(";"):
                tt = p.split()[0]; got += [(tt, int(x)) for x in re.findall(r"L(\d+)", p)]
    want = {(a, x) for a, c in PL.REC["oth"].items() for x in c}
    assert len(got) == len(set(got)) and set(got) == want, sorted(set(got) ^ want)
    seg = t.split("| OIR lines |")[1].split("| AFR lines |")[0]
    assert sorted(int(x) for l in seg.split("\n") if l.startswith("| L") for x in re.findall(r"L(\d+)", l.split("|")[1])) == sorted(x for c in PL.OIR["more"].values() for x in c)
    seg = t.split("| AFR lines |")[1].split("### 6.3")[0]
    assert sorted(int(x) for l in seg.split("\n") if l.startswith("| L") for x in re.findall(r"L(\d+)", l.split("|")[1])) == PL.AFR["par"]
    print("hand-written tables name exactly the sorted lines")
