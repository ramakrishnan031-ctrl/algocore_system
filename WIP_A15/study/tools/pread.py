#!/usr/bin/env python3
"""Functional page reader: prints a page with line numbers after removing only styling noise
(class / style / SVG geometry attributes). Text goes through the same masking as mread.py."""
import re, sys, subprocess
P = sys.argv[1]
a = int(sys.argv[2]) if len(sys.argv) > 2 else 1
b = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
raw = subprocess.run([sys.executable, '-I', '/home/user/a15/study/tools/mread.py', P], capture_output=True, text=True).stdout
lines = []
for ln in raw.split('\n'):
    m = re.match(r'\s*(\d+) {2}(.*)$', ln)
    if m: lines.append((int(m.group(1)), m.group(2)))
    elif re.match(r'\s*(\d+)\s*$', ln): lines.append((int(ln.strip()), ''))
txt = '\n'.join('%d\x01%s' % x for x in lines)
def nl(s): return ''.join(re.findall(r'\n\d+\x01', s))
def drop(pat, t, flags=re.S): return re.sub(pat, lambda m: nl(m.group(0)), t, flags=flags)
txt = re.sub(r'src="data:[^"]*"', 'src="[DATA-URI]"', txt)
txt = drop(r'\s(?:class|style|d|viewBox|xmlns|stroke|stroke-width|stroke-linecap|stroke-linejoin|fill|cx|cy|r|x1|x2|y1|y2|points|aria-hidden|width|height|rx|ry|colspan|transform|tabindex|role)="[^"]*"', txt)
def drop_tag(m):
    g = m.group(0)
    return g if re.search(r'\s(?:x-|:|@)', g) else nl(g)
txt = re.sub(r'</?(?:svg|path|circle|rect|line|polyline|polygon|g|defs|linearGradient|stop|i|b|small|em|strong)\b(?:[^>"\']|"[^"]*"|\'[^\']*\')*>', drop_tag, txt, flags=re.S)
out = []
for ln in txt.split('\n'):
    n, _, s = ln.partition('\x01')
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(r'^(?:</?(?:div|span|td|tr|th|tbody|thead|table|section|article|header|footer|ul|li|nav|aside|p|button|a|template|label|select|option|main)>\s*)+$', '', s)
    if s and a <= int(n) <= b: out.append('%5s %s' % (n, s))
print('\n'.join(out))
