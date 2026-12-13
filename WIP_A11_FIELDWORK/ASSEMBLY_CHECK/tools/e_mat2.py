"""Section E.4, second pass: pairs left by e_mat.py, accepting bare line references in the function's own part
(no other abbreviation or path before the reference list). Prints what remains for reading."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
import io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    import e_mat
from acparse import norm
FUNCS = {r[3]: (r[2], r[4], r[5], r[6]) for r in e_mat.rows}
def chains(t):
    for m in re.finditer(r'(?:(\S+)\s+)?((?:L\d+(?:-\d+)?(?:,? (?:and )?|/)?)+)', t):
        yield m.group(1) or '', [(int(a), int(b or a)) for a, b in re.findall(r'L(\d+)(?:-(\d+))?', m.group(2))]
left = []
for n, name, id_ in e_mat.unverified:
    ab, a, b, part = FUNCS[name]
    t = e_mat.EV[id_]
    ok = False
    for w, rs in chains(t):
        w2 = w.strip('(`;,:')
        foreign = (w2.isupper() and w2 != ab and len(w2) >= 2) or '.py' in w2 or '/' in w2 or w2.endswith('.sql')
        if w2 == ab or (id_.startswith(part) and not foreign):
            if any(x <= b and y >= a for x, y in rs): ok = True; break
    if not ok: left.append((n, name, id_))
print('pairs left after own-part bare references:', len(left))
for n, name, id_ in left:
    print('L%d %s | %s | %s' % (n, name, id_, e_mat.EV[id_][:260]))
print('\n=== context of any in-range line reference or partial name, per pair left')
for n, name, id_ in left:
    ab, a, b, part = FUNCS[name]
    t = e_mat.EV[id_]
    hits = []
    for m in re.finditer(r'L(\d+)(?:-(\d+))?', t):
        x, y = int(m.group(1)), int(m.group(2) or m.group(1))
        if x <= b and y >= a: hits.append(t[max(0, m.start() - 70):m.end() + 10])
    short = name.split('.')[-1].strip('_')
    for m in re.finditer(re.escape(short), t):
        hits.append('NAME: ' + t[max(0, m.start() - 50):m.end() + 30])
    print('L%d %s | %s | %s' % (n, name, id_, ' || '.join(hits[:3]) if hits else 'NO HIT'))
print('\n=== third pass: nearest file token before each in-range reference')
PATHS = {'STM': 'smart_tgt_manager.py', 'BEM': 'breakeven_manager.py', 'SBM': 'sl_breach_monitor.py', 'SEM': 'structure_exit_manager.py',
         'TRM': 'tgt_retry_manager.py', 'SR': 'slippage_recorder.py', 'ST': 'shadow_tracker.py', 'CG': 'cnc_gtt.py', 'CGM': 'cnc_gtt_monitor.py'}
TOK = re.compile(r'(?<![\w/.])([A-Z][A-Z0-9]{1,5})(?![\w])|([\w./-]+\.(?:py|sql|yaml|md|txt|cron|html))|\bindex\b|\brecord\b|\bAFR\b')
final = []
for n, name, id_ in left:
    ab, a, b, part = FUNCS[name]
    t = e_mat.EV[id_]
    ok = False; why = ''
    for m in re.finditer(r'L(\d+)(?:-(\d+))?', t):
        x, y = int(m.group(1)), int(m.group(2) or m.group(1))
        if not (x <= b and y >= a): continue
        toks = [mm for mm in TOK.finditer(t[:m.start()]) if not re.match(r'^L\d+$', mm.group(1) or '') and (mm.group(1) or '') not in ('FACT', 'TABLE', 'NOT', 'UNKNOWN', 'INTERPRETATION', 'OPEN', 'QUESTION', 'ISSUE', 'MATCH', 'LONG', 'SHORT', 'LTP', 'SL', 'TGT', 'CO', 'MIS', 'CNC', 'GTT', 'EOD', 'ENTRY', 'NULL', 'AND', 'OR', 'IN', 'UPDATE', 'SET', 'WHERE', 'INSERT', 'DELETE', 'SELECT', 'INFO', 'ERROR', 'WARNING', 'CRITICAL', 'DEBUG', 'OPEN', 'PARTIAL', 'EXITING', 'CLOSED', 'COMPLETE', 'CANCELLED', 'ACTIVE', 'NaN', 'BUY', 'SELL', 'API', 'AP', 'IST', 'DB', 'SQL', 'RLock', 'ID', 'LIVE', 'MARKET', 'LIMIT', 'TRIGGER', 'PENDING', 'EXPIRED', 'REJECTED', 'FAILED', 'NSE', 'HTTP', 'D', 'UNIQUE', 'PRIMARY', 'KEY', 'BEGIN', 'IMMEDIATE')]
        last = toks[-1].group(0) if toks else ''
        if last == ab or last.endswith(PATHS[ab]) or (not toks and id_.startswith(part)):
            ok = True; why = t[max(0, m.start() - 60):m.end()]; break
    if not ok: final.append((n, name, id_))
print('pairs with no in-range reference attributable to the function\'s own file:', len(final))
for f in final: print('  L%d %s | %s' % f)
print('\n=== ranges and in-range numbers for the pairs left by the third pass')
for n, name, id_ in final:
    ab, a, b, part = FUNCS[name]
    t = e_mat.EV[id_]
    hs = []
    for m in re.finditer(r'L(\d+)(?:-(\d+))?', t):
        x, y = int(m.group(1)), int(m.group(2) or m.group(1))
        if x <= b and y >= a: hs.append(t[max(0, m.start() - 45):m.end()])
    print('L%d %s (%s L%d-%d) | %s | %s' % (n, name, ab, a, b, id_, ' || '.join(hs) or 'no in-range number'))
