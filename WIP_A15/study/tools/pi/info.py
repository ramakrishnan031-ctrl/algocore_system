"""info.py TOPIC [IDs…]: short facts of inherited items: AFR 'actual behaviour' and code path, or the AUDIT record's own lines. Read-only."""
import sys, re, os
T = sys.argv[1]; want = sys.argv[2:]; n1 = int(os.environ.get("N", "330")); n2 = int(os.environ.get("M", "150"))
sys.argv = ["x"]
import common15 as K, rows_a15 as R, owntext
A = R.afr(); H = K.owner_rows(); W = owntext.run()
hdr = None
for t, (ln, c, ids) in H.items():
    if t != T: continue
    lst = want or ids
    for x in lst:
        a = A.get((t, x)); o = W.get(t, {}).get(x)
        if a:
            print(f"## {x} | {a[3][:170]}\n   ACT: {re.sub(r"\s+"," ",a[8])[:n1]}\n   PATH: {a[7][:n2]}")
        else: print(f"## {x} | no AFR row")
        if o: print("   OWN:", o[1][:n2])
