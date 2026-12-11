# Readable companion to the exact approval diff: each changed line, cut to its changed words with context.
# [-old-] = removed, {+new+} = added. For the new record, the comparison is with Revision 1 (passed by ChatGPT).
# Usage: python3 make_readable.py <out>
import re, subprocess, sys
REPO = '/home/claude/algocore_system'
REV1 = '/home/claude/a10_fieldwork/STEP9/rev1/A10_RECONCILED_TOPIC_RECORD_2026-12-10.md'
TOPIC = 'doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/'
CTX = 220
def wd(args):
    return subprocess.run(['git', '-C', REPO, 'diff', '-U0', '--word-diff=plain'] + args, capture_output=True, text=True).stdout
def trim(body):
    segs = [(m.start(), m.end()) for m in re.finditer(r'\[-.*?-\]|\{\+.*?\+\}', body, flags=re.S)]
    if not segs:
        return None
    out, last = [], None
    for s, e in segs:
        if last is not None and s - last <= 2 * CTX:
            out[-1] = (out[-1][0], e)
        else:
            out.append((s, e))
        last = e
    pieces = []
    for s, e in out:
        a, b = max(0, s - CTX), min(len(body), e + CTX)
        pieces.append(('…' if a > 0 else '') + body[a:b] + ('…' if b < len(body) else ''))
    return '\n    '.join(pieces)
def render(raw, title):
    res = ['=' * 100, title, '=' * 100]
    for block in re.split(r'(?=^@@ )', raw, flags=re.M):
        if not block.startswith('@@'):
            continue
        head, _, body = block.partition('\n')
        m = re.match(r'@@ -(\d+)(?:,\d+)? \+(\d+)(?:,(\d+))? @@', head)
        for k, line in enumerate(body.rstrip('\n').split('\n')):
            t = trim(line)
            if t is None:
                if line.strip():
                    t = line[:2 * CTX] + ('…' if len(line) > 2 * CTX else '')
                else:
                    continue
            res.append(f'[new line {int(m.group(2)) + k}]\n    {t}')
    return '\n'.join(res) + '\n'
files = subprocess.run(['git', '-C', REPO, 'diff', '--name-only', 'HEAD'], capture_output=True, text=True).stdout.split()
out = ['A10 approval changes, readable form (companion to the exact diff; not the review object).',
       'Each changed line is cut to its changed words with context: [-removed-] {+added+}. "new line N" = line in the changed file.',
       'The RECONCILED TOPIC RECORD is compared with its Revision 1 (SHA-256 63ee15ac…, passed by ChatGPT); the other files with GitHub main 90c9bc9.', '']
for f in files:
    out.append(render(wd(['HEAD', '--', f]), f))
rec = REPO + '/' + TOPIC + 'A10_RECONCILED_TOPIC_RECORD_2026-12-10.md'
raw = subprocess.run(['git', 'diff', '--no-index', '-U0', '--word-diff=plain', REV1, rec], capture_output=True, text=True).stdout
out.append(render(raw, TOPIC + 'A10_RECONCILED_TOPIC_RECORD_2026-12-10.md  (Revision 2 against Revision 1)'))
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(out))
print('readable written', sys.argv[1])
