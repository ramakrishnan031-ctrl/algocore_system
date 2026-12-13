"""Replace one section (## X. ...) of A11_ASSEMBLY_CHECK.md with the content of a text given on stdin."""
import sys, re
P = '/home/user/a11_fieldwork/ASSEMBLY_CHECK/A11_ASSEMBLY_CHECK.md'
letter = sys.argv[1]
body = sys.stdin.read().rstrip('\n') + '\n'
txt = open(P, encoding='utf-8').read()
m = re.search(r'^## %s\. [^\n]*\n' % letter, txt, re.M)
assert m, letter
n = re.search(r'^## [A-L]\. ', txt[m.end():], re.M)
end = m.end() + n.start() if n else len(txt)
txt = txt[:m.end()] + body + '\n' + txt[end:]
open(P, 'w', encoding='utf-8').write(txt)
print('section', letter, 'written,', body.count('\n'), 'lines')
