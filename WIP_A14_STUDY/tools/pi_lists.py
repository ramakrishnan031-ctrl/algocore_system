"""Claude's classification of every line that names A14 outside A14's own records (line numbers at db6a3384). verify() proves that the lists hold exactly the lines that a search finds. Read-only."""
import re,glob,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import mentions as M
def L(s):
    d={}
    for p in s.split(";"):
        t,n=p.split(":"); d.setdefault(t.strip(),[]).extend(int(x) for x in n.split(","))
    return d
REC={
"own":L("A01:310;A02:347;A03:411;A04:420;A05:472;A06:537;A07:548;A09:641;A10:494;A11:1275;A12:620;A13:498;A16:489;A17:503;A20:441"),
"letter":L("A09:19,353,361,658,701,792"),
"bound":L("A01:154;A02:136;A03:147;A04:144;A05:43,205;A06:45,229,763;A07:47,168;A08:41,181;A09:39,138;A10:43,159;A11:187;A12:137;A13:147;A16:36,136;A17:36,140;A20:20,36,123"),
"item":L("A13:362,371,376,395;A16:347,373,380,385,386,390;A17:397,398;A20:370"),
"oth":L("A03:419,502,592,612;A05:165,192,213,249,480,493,590,603,683,702,707;A06:61,205,213,548,659,668,735;A07:560;A08:520,765;A09:648;A11:944;A13:313;A16:498,506;A17:511;A20:110,447")}
OIR={"own":15,"more":{"A03-45":[1407,1409],"A11-58":[7530],"A09-62":[5839],"A09-63":[5854]},"letter":[4846,4861,5082,5095]}
AFR={"rows":[269,396,491,740,762,1056,1750,1874,1882,2180,2206,2235,2336,2654,2736],"par":[211,913,915,941,1097,1099,1103,1107,1115,1121,1647,1648,2049,2054,2087,2120,2692,2780]}
AUD={
"hand":L("A02:539,2443;A03:1088,1490,3183,3894,4454,4867,5334,5383;A04:1286,1948,4205,5047;A05:734,2396,2724,2970,3278,3333;A06:1521,2272,3232,4015,4956,5218,5981,6634;A07:1211,3803,4437;A08:3430,3441;A09:1188,2098,3522,3922;A10:1442,1844,2217;A11:2443,4071,5840,7674,9331,10352,11681,12136,12140,12141,12142,12143,12144,12145,12146;A12:704,1745,2067;A13:708,901,1147,1171;A16:826,1135,1167;A17:521,920,1109;A20:490,647,846"),
"bound":L("A01:2574,2581;A03:1135;A05:24,3556;A06:24,4079,6866;A07:24,4689;A08:23;A09:23,3266,3273;A10:2364;A11:25,7659;A12:26;A13:25;A16:25;A17:25;A20:25,55"),
"oth":L("A01:2653;A03:1307,3600;A04:3732,3803;A05:2113,2141,2523,2813,2999,3106,3562;A07:1243,3778,4246;A08:592,716,718,1257,1682,3096,3103,3214;A09:5,62,162,232,586,640,826,858,1181,1211,2132,3293,3328,3480,3550,3558,3586,3915,4068,4242,4363,4532;A10:1064,1066,1584,1702,1914,2431;A11:538,1074,1516,10914,11735,11762,11789,12685,12710,13249,13265;A20:662")}
n=lambda d: sum(len(v) for v in d.values())
def show(d): return "; ".join(f"{t} "+", ".join(f"L{x}" for x in v) for t,v in d.items())
def verify():
    out={}
    f={(os.path.basename(x)[:3],a) for x in M.files("rec") for a,_,_ in M.lines(x)}
    w=[(t,x) for d in REC.values() for t,v in d.items() for x in v]; assert len(w)==len(set(w)) and set(w)==f,(set(w)^f)
    out["rec"]=len(f)
    o=M.lines(M.files("oir")[0]); body=open(M.files("oir")[0],encoding="utf-8").read().split("\n")
    own=[a for a,_,l in o if re.match(r"\| *\**Owner",l)]; rest=[a for a,_,l in o if a not in own]
    assert len(own)==OIR["own"] and sorted(rest)==sorted(OIR["letter"]+[x for v in OIR["more"].values() for x in v]),(len(own),rest)
    out["oir"]=len(o)
    a=M.lines(M.files("afr")[0]); assert sorted(AFR["rows"]+AFR["par"])==[x for x,_,_ in a]; assert all(l.startswith("|") for x,_,l in a if x in AFR["rows"]) and not any(l.startswith("|") for x,_,l in a if x in AFR["par"])
    out["afr"]=len(a)
    av=sys.argv; sys.argv=["x"]; import auditother as AO; sys.argv=av
    g={(t,x) for t,x,k,c,l in AO.run()}; w=[(t,x) for d in AUD.values() for t,v in d.items() for x in v]; assert len(w)==len(set(w)) and set(w)==g,(set(w)^g)
    out["audother"]=len(g)
    al=[(os.path.basename(x)[:3],l.startswith("|")) for x in M.files("audit") for _,_,l in M.lines(x)]
    out["aud"]=len(al); out["audrow"]=sum(b for _,b in al); out["audper"]={t:sum(1 for q,_ in al if q==t) for t in sorted({q for q,_ in al})}
    for k in ("study","ev"): out[k]={}; 
    for k in ("study","ev"):
        for x in M.files(k):
            c=len(M.lines(x)); t=os.path.basename(x)[:3]; out[k][t]=out[k].get(t,0)+c
    return out
if __name__=="__main__":
    v=verify(); print(v); print({k:n(d) for k,d in REC.items()},{k:n(d) for k,d in AUD.items()}); print(sum(v["study"].values()),sum(v["ev"].values()))
