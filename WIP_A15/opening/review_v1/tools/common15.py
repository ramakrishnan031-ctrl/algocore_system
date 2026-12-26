import re, sys, glob
sys.path.insert(0, '/tmp/w/tools')
ROOT = '/home/user/algocore_system'
sys.argv = ['x', ROOT, 'A15']
import owntext, rows_a15 as R
R.root = ROOT; owntext.root = ROOT
R.TW = ROOT + "/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"; R.REG = ROOT + "/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
owntext.TW = R.TW
ID = r"[A-Z]{1,3}-?\d+(?:\.\d+)?[a-z]?"
LAST = ("A12", "A13", "A14", "A16", "A17", "A20")
def rowraw(t, c):
    if t in LAST: return c[-1].split("; AUDIT")[0]
    if t in ("A09", "A10"): return c[1]
    return " ".join(c[1:])
def owner_rows():
    O = R.own("A15"); out = {}
    for t, v in O.items():
        assert len(v) == 1, (t, len(v))
        ln, c = v[0]; ids = re.findall(ID, rowraw(t, c)); out[t] = (ln, c, ids)
    return out
A11H = [  # (row line in A11 AUDIT, part, records)
    (12152, "AU1, 5.5", ["FP-10"]),
    (12153, "AU2, 6.5", ["RQ-21", "RQ-26", "RQ-36"]),
    (12154, "AU3, 7.5", ["SB-03", "SB-04"]),
    (12155, "AU4, 8.5", ["XF-02"]),
    (12156, "AU5, 9.5", ["GT-07"]),
    (12157, "AU6, 10.5", ["SH-54", "SH-25", "SH-28", "SH-12", "SH-24"]),
    (12158, "AU7, 11.5", ["LC-08"]),
]
def handed():
    h = {t: set(ids) for t, (ln, c, ids) in owner_rows().items()}
    h["A11"] = set(x for _, _, r in A11H for x in r)
    return h
FALSE_D = {("A01", "IS-9"): "the counting program's cut of IS-9.14, which the owner row holds",
           ("A01", "B-34"): "its Owner text is a scope note, not the record's own",
           ("A07", "SX-18"): "a part's scope-and-method bullet (section 8.1), not a record's Owner field",
           ("A08", "FC-18"): "a part's scope-and-method bullet (section 7.1), not a record's Owner field",
           ("A08", "SC-14"): "a part's scope-and-method bullet (section 10.1), not a record's Owner field",
           ("A09", "LR-22"): "a part's scope-and-method bullet (section 10.1), not a record's Owner field"}
for _x in "B-001 B-109 B-068 B-122 B-079 B-017 B-018 B-019 B-134".split():
    FALSE_D[("A11", _x)] = "an inherited-items ledger row quoting another topic's Owner text"
def group_d():
    h = handed(); W = owntext.run(); out = {}
    for t, r in W.items():
        out[t] = [x for x in r if x not in h.get(t, set()) and (t, x) not in FALSE_D]
    return out, W
