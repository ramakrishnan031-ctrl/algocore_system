import ast, sys, json
root = sys.argv[1]
files = ["smart_tgt_manager","breakeven_manager","sl_breach_monitor","structure_exit_manager","tgt_retry_manager",
         "slippage_recorder","shadow_tracker","cnc_gtt","cnc_gtt_monitor"]
out = {}
for f in files:
    p = f"{root}/orders/{f}.py"
    src = open(p, encoding="utf-8").read()
    tree = ast.parse(src)
    n = src.count("\n")
    items = []
    def walk(node, prefix=""):
        for ch in ast.iter_child_nodes(node):
            if isinstance(ch, (ast.FunctionDef, ast.AsyncFunctionDef)):
                items.append((prefix + ch.name, ch.lineno, ch.end_lineno))
                walk(ch, prefix + ch.name + ".")
            elif isinstance(ch, ast.ClassDef):
                items.append((prefix + "class " + ch.name, ch.lineno, ch.end_lineno))
                walk(ch, prefix + ch.name + ".")
    walk(tree)
    out[f] = {"lines": n, "items": items}
json.dump(out, open("/home/user/a11_fieldwork/opening/inventory.json","w"), indent=1)
tot = 0; totf = 0
for f, d in out.items():
    funcs = [i for i in d["items"] if not i[0].split(".")[-1].startswith("class ")]
    tot += d["lines"]; totf += len(funcs)
    print(f"orders/{f}.py  {d['lines']} lines  {len(funcs)} functions/methods")
    print("   " + "; ".join(f"{i[0]} {i[1]}-{i[2]}" for i in d["items"]))
print("TOTAL", tot, "lines", totf, "functions/methods")
