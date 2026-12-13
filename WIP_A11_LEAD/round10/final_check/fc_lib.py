import re, textwrap, pathlib
BASE = pathlib.Path('/home/user/a11_lead/final')
EV = BASE / 'evidence'
FILES = {
 'P1': EV/'A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md',
 'P2': EV/'A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md',
 'P3': EV/'A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md',
 'P4': EV/'A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md',
 'P5': EV/'A11_CNC_GTT_PROTECTION_2026-12-12.md',
 'P6': EV/'A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md',
 'P7': EV/'A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md',
 'INV': EV/'A11_SOURCE_FILE_INVENTORY_2026-12-12.md',
 'HO': EV/'A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md',
 'STUDY': BASE/'A11_STUDY_2026-12-12.md',
}
LOG = []
def rd(k): return FILES[k].read_text()
def wr(k, t): FILES[k].write_text(t)
def wrap(text, indent='  ', width=118):
    return '\n'.join(textwrap.wrap(text, width=width, initial_indent=indent, subsequent_indent=indent,
                                   break_long_words=False, break_on_hyphens=False))
def replace_once(k, old, new, tag):
    t = rd(k); n = t.count(old)
    assert n == 1, f'{tag}: {k} expected 1 occurrence, found {n}: {old[:80]!r}'
    wr(k, t.replace(old, new)); LOG.append(f'{tag} {k}: replaced 1')
def block_bounds(lines, sid):
    st = [i for i, l in enumerate(lines) if l.startswith(f'- {sid} ')]
    assert len(st) == 1, f'{sid}: {len(st)} starts'
    s = st[0]; e = s + 1
    while e < len(lines) and not (lines[e].startswith('- ') or lines[e].startswith('#') or lines[e].strip() == ''):
        e += 1
    return s, e
def text_end(lines, s, e):
    j = s + 1
    while j < e and not (lines[j].startswith('  (corrected') or lines[j].startswith('  (added') or
                         lines[j].startswith('  (binding') or lines[j].startswith('  Check (') or
                         lines[j].startswith('  Resolution (') or lines[j].startswith('  Draft wording')):
        j += 1
    return j
def edit_statement(k, sid, tag, repl=(), marker=None, resolution=None, draft='auto', draft_lines=None):
    t = rd(k); lines = t.split('\n'); s, e = block_bounds(lines, sid)
    te = text_end(lines, s, e)
    body = lines[s:te]
    orig_body = list(body)
    btxt = '\n'.join(body)
    for old, new in repl:
        assert btxt.count(old) == 1, f'{tag} {sid}: {btxt.count(old)} x {old[:70]!r}'
        btxt = btxt.replace(old, new)
    body = btxt.split('\n')
    tail = lines[te:e]
    # markers: after existing markers (lines starting '  (')
    mi = 0
    while mi < len(tail) and tail[mi].startswith('  ('):
        mi += 1
    if marker:
        tail.insert(mi, '  ' + marker); mi += 1
    has_draft = any(l.startswith('  Draft wording') for l in tail)
    if resolution:
        if has_draft:
            di = [i for i, l in enumerate(tail) if l.startswith('  Draft wording')][0]
        else:
            di = len(tail)
        tail[di:di] = wrap(resolution).split('\n')
    if draft == 'auto' and not has_draft and repl:
        dl = draft_lines if draft_lines is not None else orig_body
        q = ['  Draft wording:' if draft_lines is None else draft_lines[0]]
        src = dl if draft_lines is None else dl[1:]
        for i, l in enumerate(src):
            q.append('  > ' + (l if (draft_lines is None and i == 0) else l.strip()))
        tail.extend(q)
    lines[s:e] = body + tail
    wr(k, '\n'.join(lines)); LOG.append(f'{tag} {k} {sid}: edited')
