"""Insert a 'Resolution (...)' line (wrapped, indented two spaces) after the Check line of a statement.
Usage: add_res.py <file> <ID> <text> [<ID> <text> ...]"""
import re, sys, textwrap
p = sys.argv[1]; args = sys.argv[2:]
L = open(p, encoding='utf-8').read().split('\n')
STMT = re.compile(r'^- (P\d-[SM]\d{2,3})\b')
for sid, text in zip(args[0::2], args[1::2]):
    i0 = [i for i, l in enumerate(L) if STMT.match(l) and STMT.match(l).group(1) == sid]
    assert len(i0) == 1, sid
    k = i0[0] + 1
    while not L[k].startswith('  Check ('):
        assert not STMT.match(L[k]), sid
        k += 1
    k += 1
    while L[k].startswith('  Resolution (') or (L[k].startswith('  ') and not L[k].startswith(('  Draft wording', '  >', '  Check'))
                                                 and L[k - 1].startswith('  ') and any(L[j].startswith('  Resolution (') for j in range(max(0, k - 8), k))):
        k += 1
    w = textwrap.wrap(text, width=118, break_long_words=False, break_on_hyphens=False)
    L[k:k] = ['  ' + x for x in w]
    print(sid, 'inserted at', k + 1)
open(p, 'w', encoding='utf-8').write('\n'.join(L))
