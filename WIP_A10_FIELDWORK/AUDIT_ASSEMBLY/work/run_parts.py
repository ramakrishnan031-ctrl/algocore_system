import sys; sys.dont_write_bytecode = True
import sys, importlib.util, re
sys.path.insert(0, "/home/claude/a10_fieldwork/AUDIT_ASSEMBLY/work")
from opslib import apply_ops, renumber, drop_status_lines, OpError, unwrap_indented

F = "/home/claude/a10_fieldwork"
W = F + "/AUDIT_ASSEMBLY/work"
DRAFT = {"AE": "AUDIT_AE/A10_AUDIT_AE_DRAFT.md", "AS": "AUDIT_AS/A10_AUDIT_AS_DRAFT.md",
         "AL": "AUDIT_AL/A10_AUDIT_AL_DRAFT.md", "AX": "AUDIT_AX/A10_AUDIT_AX_DRAFT.md"}
HEADER_LINES = {"AE": 4, "AS": 5, "AL": 4, "AX": 5}   # title/status/baseline lines dropped (A09 precedent)

def load_ops(part):
    spec = importlib.util.spec_from_file_location(f"ops_{part}", f"{W}/ops_{part}.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.OPS

def build(part):
    text = open(f"{F}/{DRAFT[part]}", encoding="utf-8").read()
    if part == "AS":
        text = unwrap_indented(text)
    ops = load_ops(part)
    text, log = apply_ops(text, ops, part)
    lines = text.split("\n")[HEADER_LINES[part]:]
    text = "\n".join(lines).lstrip("\n")
    text = drop_status_lines(text)
    text = renumber(text, part)
    text = re.sub(r"\n{3,}", "\n\n", text)
    open(f"{W}/part_{part}.md", "w", encoding="utf-8").write(text)
    return len(ops), log

if __name__ == "__main__":
    ok = True
    import json, os
    cfile = f"{W}/ops_counts.json"
    counts = json.load(open(cfile)) if os.path.exists(cfile) else {}
    for p in sys.argv[1:]:
        try:
            n, log = build(p)
            counts[p] = n
            print(f"{p}: {n} ops applied; corr {sum(1 for x in log if x[1]=='corr')}, sub {sum(1 for x in log if x[1]=='sub')}")
        except OpError as e:
            ok = False
            print("FAIL", e)
    if ok: json.dump(counts, open(cfile, "w"))
    sys.exit(0 if ok else 1)
