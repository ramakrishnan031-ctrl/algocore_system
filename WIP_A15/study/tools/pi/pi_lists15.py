"""pi_lists15.py: Claude's sorting of every line that names A15 outside A15's own records (line numbers at 5b4adb07). verify() proves that the lists hold exactly the lines that a search finds. Read-only."""
import re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mentions15 as M
def L(s):
    d = {}
    for p in s.split(";"):
        t, n = p.split(":"); d.setdefault(t.strip(), []).extend(int(x) for x in n.split(","))
    return d
REC = {
"own": L("A01:311;A02:348;A03:412;A04:421;A05:473;A06:538;A07:549;A08:513;A09:642;A10:495;A11:1276;A12:621;A13:499;A14:571;A16:490;A17:504;A20:442"),
"item": L("A13:359,372,373,376,395,396,400;A14:406,411,418,420,425,433,443,444,463,464,466,467,485;A16:340,347,350,351,358,360,362,365,366,368,369,370,372,374,392,395,399;A17:365,368,369,396,397,412,419;A20:337,338,353"),
"bound": L("A01:154;A02:136;A03:147;A04:39,144;A05:39,43,205;A06:45,229,763;A07:47,164,168;A08:41,181;A09:39,138;A10:159;A11:50,187;A12:137;A13:147;A14:36,139;A16:36,136;A17:36,140;A20:36,123"),
"oth": L("A02:77,355,472;A03:40,41,120,177,178,419,611;A04:428;A05:59,119,165,173,174,188,189,192,198,213,480,493,702,707,760;A06:78,150,205,213,215,218,243,290,341,345,396,548,659,661,669,735;A07:88,126,183,373,416,560;A08:165,214,246,520,765;A09:921;A10:498,743;A11:165,359;A14:71,110,131,199,592;A16:498,506;A17:57,70,116,127,207,264,511")}
OIR = {"own": 31, "more": {"A03-33": [1223], "A07-12": [3935], "A09-42": [5539], "A10-24": [6309], "A11-76": [7800], "A16-11": [8509, 8510], "A16-15": [8570]}}
AFR = {"letter": [371], "par": [202, 913, 1097, 1101, 1107, 1109, 1115, 1117, 1119, 1619, 2037, 2085, 2103, 2106, 2107, 2598, 2692, 2780]}
BOUND = re.compile(r"^(?:1\.3 |(?:\d+\.)+\d* ?(?:Scope and method|Scope and search|Code read|Searches|Clone checks)|1\.5 Method|18\. Coverage|\d+\.\d+ (?:Scope|Boundaries)|[5-9]\. Part|1\d\. Part)")
n = lambda d: sum(len(v) for v in d.values())
def show(d): return "; ".join(f"{t} " + ", ".join(f"L{x}" for x in v) for t, v in d.items())
def audit_lists():
    av = sys.argv; sys.argv = ["x"]
    import auditother15 as AO, handrows as HR
    sys.argv = av
    hand = {(t, x) for t, x, *_ in HR.rows()}; out = {"hand": {}, "bound": {}, "oth": {}}
    for t, x, k, c, l in AO.run():
        q = "hand" if (t, x) in hand else "bound" if BOUND.search(c.strip()) else "oth"
        out[q].setdefault(t, []).append(x)
    assert n(out["hand"]) == len(hand)
    return out
AUD = audit_lists()
def verify():
    out = {}
    f = {(os.path.basename(x)[:3], a) for x in M.files("rec") for a, _, _ in M.lines(x)}
    w = [(t, x) for d in REC.values() for t, v in d.items() for x in v]
    assert len(w) == len(set(w)) and set(w) == f, sorted(set(w) ^ f)
    out["rec"] = len(f)
    o = M.lines(M.files("oir")[0]); own = [a for a, _, l in o if re.match(r"\| *\**Owner", l)]; rest = [a for a, _, l in o if a not in own]
    assert len(own) == OIR["own"] and sorted(rest) == sorted(x for v in OIR["more"].values() for x in v), (len(own), rest)
    out["oir"] = len(o)
    a = M.lines(M.files("afr")[0]); rows = [x for x, _, l in a if l.startswith("|")]; par = [x for x, _, l in a if not l.startswith("|")]
    # paragraphs of the treatment sections may stand as list lines or as table rows of a decisions table
    out["afr"] = len(a); out["afrrows"] = rows; out["afrpar"] = par
    out["aud"] = sum(len(M.lines(x)) for x in M.files("audit")); out["audother"] = sum(n(d) for d in AUD.values())
    out["audrow"] = sum(l.startswith("|") for x in M.files("audit") for _, _, l in M.lines(x))
    for k in ("study", "ev"):
        d = {}
        for x in M.files(k):
            c = len(M.lines(x)); t = os.path.basename(x)[:3]
            if c: d[t] = d.get(t, 0) + c
        out[k] = d
    out["other"] = {os.path.basename(x): len(M.lines(x)) for x in M.files("other") if M.lines(x)}
    return out
if __name__ == "__main__":
    v = verify(); print({k: x for k, x in v.items() if k not in ("afrrows",)}); print(len(v["afrrows"]))
    print({k: n(d) for k, d in REC.items()}, {k: n(d) for k, d in AUD.items()}); print(sum(v["study"].values()), sum(v["ev"].values()))
    heads = {}
    av = sys.argv; import auditother15 as AO
    for t, x, k, c, l in AO.run():
        if x in AUD["bound"].get(t, []): heads[c.strip()[:40]] = heads.get(c.strip()[:40], 0) + 1
    print(heads)
