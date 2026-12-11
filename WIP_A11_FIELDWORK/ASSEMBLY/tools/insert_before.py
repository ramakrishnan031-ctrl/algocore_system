"""Insert a text block (read from a file in ASSEMBLY/tools/blocks/) before a heading line.
Usage: insert_before.py <evidence file> <exact heading line> <block file>
The heading must occur exactly once. A blank line separates the block from the heading."""
import sys
p, heading, blockf = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(p, encoding='utf-8').read().split('\n')
idx = [i for i, l in enumerate(s) if l == heading]
if len(idx) != 1:
    sys.exit('heading found %d times' % len(idx))
i = idx[0]
block = open(blockf, encoding='utf-8').read().rstrip('\n').split('\n')
# remove trailing blank lines before heading, then add block and one blank line
j = i
while j > 0 and s[j - 1].strip() == '':
    j -= 1
new = s[:j] + block + [''] + s[i:]
open(p, 'w', encoding='utf-8').write('\n'.join(new))
print('inserted %d lines before line %d' % (len(block), i + 1))
