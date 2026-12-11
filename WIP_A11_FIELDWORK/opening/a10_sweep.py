# Static completeness sweep of the five A10 files (+ entry_engine.py): every function, whether a ledger L3 row covers it,
# and, for uncovered ones, exit-related words in its body. Reads source text only (ast.parse); imports nothing.
import ast, re, sys, json
root = sys.argv[1]
files = {"OP":"orders/order_placer.py","OM":"orders/order_manager.py","FEE":"orders/full_entry_engine.py",
         "CO":"orders/order_protocol_co.py","LIM":"orders/order_protocol_limit.py","EE":"orders/entry_engine.py"}
# L3 row ranges (ledger section 4), by file
L3 = {"OP":[(1767,1786,"FH-02"),(1817,1830,"FH-03"),(1955,1966,"FH-03"),(2172,2240,"FH-05"),(2825,3126,"FH-06"),(3128,3328,"FH-07"),
            (2554,2658,"FH-13"),(4213,4385,"FH-14"),(4182,4211,"FH-15"),(4576,4635,"FH-17"),(2660,2823,"FH-18"),(450,477,"FH-21"),
            (650,653,"FH-21"),(3361,3429,"FH-22"),(3431,3489,"FH-23"),(3491,3778,"FH-24"),(3330,3359,"FH-25"),(3780,3815,"FH-26"),
            (3817,3829,"FH-27"),(3831,3858,"FH-28"),(3860,4024,"FH-29"),(4026,4064,"FH-29"),(2275,2528,"FH-30"),(2243,2273,"FH-31"),
            (4468,4574,"FH-32"),(2530,2552,"FH-34"),(773,839,"FH-37"),(4153,4178,"FH-36")],
      "OM":[(148,171,"FH-04"),(272,287,"FH-16"),(508,707,"FH-33")],
      "FEE":[(121,211,"FH-08"),(213,236,"FH-19")],
      "CO":[(169,255,"FH-09"),(61,62,"FH-09")],
      "LIM":[(270,525,"FH-10"),(135,137,"FH-10"),(74,109,"FH-11"),(113,133,"FH-11"),(252,268,"FH-12"),(527,622,"FH-20")],
      "EE":[]}
WORDS = re.compile(r"\b(SL|TGT|EOD|exit\w*|protect\w*|close_trade|square\w*|stop_loss|target\w*|retry\w*|breakeven\w*|gtt\w*|_cancel\w*|cancel_order|modify_order)\b", re.I)
out = {}
for k, rel in files.items():
    src = open(f"{root}/{rel}", encoding="utf-8").read()
    lines = src.splitlines()
    tree = ast.parse(src)
    funcs = []
    def walk(node, prefix=""):
        for ch in ast.iter_child_nodes(node):
            if isinstance(ch, (ast.FunctionDef, ast.AsyncFunctionDef)):
                funcs.append((prefix + ch.name, ch.lineno, ch.end_lineno)); walk(ch, prefix + ch.name + ".")
            elif isinstance(ch, ast.ClassDef):
                walk(ch, prefix + ch.name + ".")
    walk(tree)
    res = []
    for name, a, b in funcs:
        cov = [r for (x, y, r) in L3[k] if not (b < x or a > y)]
        full = [r for (x, y, r) in L3[k] if x <= a and b <= y]
        body = "\n".join(lines[a-1:b])
        hits = sorted({m.group(0) for m in WORDS.finditer(body)}, key=str.lower)
        res.append({"name": name, "a": a, "b": b, "full": full, "overlap": cov, "hits": hits[:12], "n": b-a+1})
    out[k] = {"file": rel, "lines": len(lines), "funcs": res}
json.dump(out, open("/home/user/a11_fieldwork/opening/a10_sweep.json", "w"), indent=1)
for k, d in out.items():
    print(f"== {k} {d['file']} ({d['lines']} lines, {len(d['funcs'])} functions)")
    for f in d["funcs"]:
        tag = ",".join(sorted(set(f["full"]))) if f["full"] else ("PART:" + ",".join(sorted(set(f["overlap"]))) if f["overlap"] else "-")
        if tag == "-" or tag.startswith("PART"):
            print(f"  {f['name']} L{f['a']}-{f['b']} ({f['n']}) [{tag}] hits: {' '.join(f['hits'])}")
