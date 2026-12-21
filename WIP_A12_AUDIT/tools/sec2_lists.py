"""Print, per STUDY file prefix, which allocated items each part disposes of (from disp.json of coverage.py)."""
import json
d = json.load(open("/home/user/a12_work/audit/tools/disp.json"))
sec = {"AM": "5.2", "EQ": "6.2", "AR": "7.2", "EJ": "8.2", "S4": "4.3"}
for kind in ["P", "U"]:
    for pre in ["EM", "RC", "SN", "HO"]:
        items = sorted(k for k in d if k.startswith(pre + "-" + kind))
        byp = {}
        for k in items:
            for p in d[k]:
                byp.setdefault(p, []).append(k)
        print(pre, kind, len(items), {p: " ".join(v) for p, v in byp.items()})
