"""Replace the <<HEADER>> and <<CONVENTIONS>> placeholders of an evidence file with the text of two block files.
Usage: fill_header.py <evidence file> <header block> <conventions block>"""
import sys
p, h, c = sys.argv[1:4]
s = open(p, encoding='utf-8').read()
assert s.count('<<HEADER>>') == 1 and s.count('<<CONVENTIONS>>') == 1
s = s.replace('<<HEADER>>', open(h, encoding='utf-8').read().rstrip('\n'))
s = s.replace('<<CONVENTIONS>>', open(c, encoding='utf-8').read().rstrip('\n'))
open(p, 'w', encoding='utf-8').write(s)
print('filled')
