#!/usr/bin/env python3
"""tread.py FILE: intent reader for a test file of the plain copy. Prints, masked as in mread.py: the module docstring, every
function/class with its line, docstring and decorators, the messages of assert statements, and the comment lines that state a
decision, a measurement or a rule. Parses the text with ast only; nothing is imported or run."""
import ast, io, re, sys, tokenize, runpy
P = '/home/user/a15/plain/'
src_m = open('/home/user/a15/study/tools/mread.py', encoding='utf-8').read()
ns = {}
exec(compile(src_m[src_m.index('R = ['):src_m.index("f = sys.argv[1]")], 'mask', 'exec'), {'re': re}, ns)
def mask(s):
    for rx, rep in ns['R']:
        if rep == '[LONG-STRING]':   # keep plain lower-case identifiers (test names), mask every other long string
            s = rx.sub(lambda m: m.group(0) if re.fullmatch(r'[A-Za-z][A-Za-z]*(?:_[A-Za-z0-9]+)+', m.group(0)) else rep, s)
        else:
            s = rx.sub(rep, s)
    return s
f = sys.argv[1]
assert f.startswith('ops_dashboard/tests/') and f.endswith('.py')
src = open(P + f, encoding='utf-8', errors='replace').read()
tree = ast.parse(src)
out = []
d = ast.get_docstring(tree)
out.append((1, 'MODULE DOC: ' + ' '.join((d or '(none)').split())))
def msg(n):
    try:
        return ' '.join(ast.unparse(n).split())
    except Exception:
        return ''
def walk(body, ind):
    for n in body:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            doc = ast.get_docstring(n)
            k = 'class' if isinstance(n, ast.ClassDef) else 'def'
            out.append((n.lineno, '%s%s %s%s' % (ind, k, n.name, (': ' + ' '.join(doc.split())) if doc else '')))
            walk(n.body, ind + '  ')
            if not isinstance(n, ast.ClassDef):
                for a in ast.walk(n):
                    if isinstance(a, ast.Assert) and a.msg is not None:
                        out.append((a.lineno, ind + '    msg: ' + msg(a.msg)[:260]))
walk(tree.body, '')
KEY = re.compile('\u26d4|\u26a0|\u2b50|\U0001f534|\U0001f511|Rama|MEASURED|measured|ruling|RULING|decision|must never|never |NOT |honest', re.I)
block = []
def flush():
    if block:
        t = ' '.join(x[1].lstrip('# ').rstrip() for x in block)
        if KEY.search(t):
            out.append((block[0][0], '      # ' + t))
        block.clear()
last = -5
for tok in tokenize.generate_tokens(io.StringIO(src).readline):
    if tok.type == tokenize.COMMENT:
        if tok.start[0] != last + 1:
            flush()
        block.append((tok.start[0], tok.string)); last = tok.start[0]
flush()
seen = set()
for ln, t in sorted(out, key=lambda x: x[0]):
    if (ln, t) in seen: continue
    seen.add((ln, t))
    print('%5d  %s' % (ln, mask(t)))
