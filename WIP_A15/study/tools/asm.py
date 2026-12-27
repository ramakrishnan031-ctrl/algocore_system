"""asm.py: turns the working notes of one part into the text of an evidence file. Import only; reads and writes text.
parse(notes file) -> list of ("H", text) and ("S", id, text); a statement is one bullet "- XX-Snnn ..." with its wrapped lines joined.
build(...) applies the edits (each old text must stand exactly once in its statement), drops, replaces and inserts statements, and writes the file."""
import re, sys
IDP = re.compile(r"^- ((?:CL|RP|SP|CT|DB|DP|FI|PI|CH)-[SUPQ]\d{2,3})\b[:,]? ?")
def parse(path):
    out = []; cur = None
    for l in open(path, encoding="utf-8").read().split("\n"):
        if l.startswith("#"):
            cur = None; out.append(["H", l.strip()]); continue
        m = IDP.match(l)
        if m:
            cur = ["S", m.group(1), l[2:].strip()]; out.append(cur); continue
        if cur is not None and l.strip() and (l.startswith("  ") or not l.startswith(("-", "|"))):
            cur[2] += " " + l.strip()
        elif l.strip():
            cur = None; out.append(["T", l.rstrip()])
    return out
GLOBAL = [("(search 26-Dec)", "(text search of 26-Dec-2026)"), ("(search 27-Dec)", "(text search of 27-Dec-2026)"), (" -> ", " → ")]
def text(notes):
    d = {}
    for x in parse(notes):
        if x[0] == "S":
            assert x[1] not in d, "twice in the notes: " + x[1]
            t = x[2]
            for a, b in GLOBAL: t = t.replace(a, b)
            d[x[1]] = t
    return d
class Asm:
    def __init__(s, notes):
        s.d = {}
        for n in ([notes] if isinstance(notes, str) else notes):
            for k, v in text(n).items():
                assert k not in s.d, k
                s.d[k] = v
        s.used = set(); s.out = []
    def ed(s, i, *pairs):
        for a, b in pairs:
            c = s.d[i].count(a)
            assert c == 1, f"{i}: found {c} times: {a[:70]!r}"
            s.d[i] = s.d[i].replace(a, b)
    def new(s, i, t):
        s.d[i] = i + " " + t
    def add(s, i, t):
        assert i not in s.d, "exists: " + i
        s.d[i] = i + " " + t
    def raw(s, t): s.out.append(t.rstrip("\n"))
    def h(s, t): s.out.append(""); s.out.append(t); s.out.append("")
    def st(s, *ids):
        for i in ids:
            for k in s.span(i):
                assert k not in s.used, "used twice: " + k
                s.used.add(k); s.out.append("- " + s.d[k])
    def span(s, i):
        m = re.match(r"^([A-Z]{2}-[SUPQ])(\d{2,3})\.\.(\d{2,3})$", i)
        if not m: return [i]
        a, b = int(m.group(2)), int(m.group(3))
        return sorted((k for k in s.d if k.startswith(m.group(1)) and a <= int(k[len(m.group(1)):]) <= b), key=lambda k: int(k[len(m.group(1)):]))
    def drop(s, *ids):
        for i in ids:
            assert i in s.d, i
            s.used.add(i)
    def other(s, name, *ids):
        """statements that stand in another evidence file built from the same notes"""
        for i in ids:
            for k in s.span(i):
                assert k in s.d and k not in s.used, k
                s.used.add(k)
    def write(s, path):
        left = [k for k in s.d if k not in s.used]
        assert not left, "not placed: " + ", ".join(left)
        t = re.sub(r"\n{3,}", "\n\n", "\n".join(s.out)).strip("\n") + "\n"
        open(path, "w", encoding="utf-8").write(t)
        print(path.split("/")[-1], "lines", t.count("\n"), "characters", len(t), "bytes", len(t.encode()))
