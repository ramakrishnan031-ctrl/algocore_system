"""Extract ChatGPT's four batch 3 future-system suggestions verbatim (line breaks joined). Working file; never committed."""
import re, sys
t = open(sys.argv[1], encoding='utf-8').read()
parts = re.findall(r"CHATGPT'S FUTURE-SYSTEM SUGGESTION\n(.*?)\nYOUR TREATMENT:", t, re.S)
assert len(parts) == 4, len(parts)
out = []
for p in parts:
    lines = [l.strip() for l in p.strip().split('\n') if l.strip()]
    out.append(' '.join(lines))
if __name__ == '__main__':
    for i, o in enumerate(out, 1):
        print('Q%d: %s\n' % (i, o))
