#!/usr/bin/env python3
"""mread.py FILE [START [END]]: print a legacy file from the plain copy with line numbers, masking values that could identify
a person, a destination or a secret (D-07): e-mail addresses, IPv4 addresses other than 127.x.x.x and 0.0.0.0, home-folder user
names, Telegram-style chat ids, bot tokens, long digit runs (9+), and long secret-like strings (32+ characters of hex or base64).
Names of test functions (test_ and lower-case words) and crash-test scenario ids (CTnnn) are not masked.
Reads text only; nothing is imported or run."""
import re, sys
P = '/home/user/a19plain/'
EXCL = re.compile(r'(^|/)\.env[^/]*$|\.local\.yaml$|token[^/]*\.json$|^config/accounts\.csv$|step2_cleanup_env_files\.txt$')
R = [
    (re.compile(r'data:(?:image|font)/[a-z0-9.+-]+;base64,[A-Za-z0-9+/=]+'), '[DATA-URI]'),
    (re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'), '[EMAIL]'),
    (re.compile(r'\b\d{8,10}:[A-Za-z0-9_-]{30,}\b'), '[BOT-TOKEN]'),
    (re.compile(r'(?<![\d.])(?!127\.)(?!0\.0\.0\.0)(?:25[0-5]|2[0-4]\d|1?\d?\d)(?:\.(?:25[0-5]|2[0-4]\d|1?\d?\d)){3}(?![\d.])'), '[IP]'),
    (re.compile(r'/home/(?!user\b)[A-Za-z0-9._-]+'), '/home/[USER]'),
    (re.compile(r'/Users/[A-Za-z0-9._-]+'), '/Users/[USER]'),
    (re.compile(r'-100\d{6,}'), '[CHAT-ID]'),
    (re.compile(r'(?<![\w.])\d{9,}(?![\w.])'), '[DIGITS]'),
    (re.compile(r'\b(?!(?:SHA(?:224|256|384|512)|ISO8601|RFC\d+|AES(?:128|192|256)|CT\d{3})\b)[A-Z]{2,4}\d{3,6}\b'), '[ACCOUNT-ID?]'),
    (re.compile(r'\b[A-Fa-f0-9]{32,}\b'), '[HEX32+]'),
    (re.compile(r'\b(?!_?test_[a-z][a-z0-9_]*\b)[A-Za-z0-9+_-]{40,}={0,2}'), '[LONG-STRING]'),
]
def mask(s):
    for rx, rep in R:
        s = rx.sub(rep, s)
    return s
f = sys.argv[1]
if EXCL.search(f):
    sys.exit('REFUSED: excluded by D-07')
a = int(sys.argv[2]) if len(sys.argv) > 2 else 1
b = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
with open(P + f, encoding='utf-8', errors='replace') as fh:
    for i, line in enumerate(fh, 1):
        if i < a: continue
        if i > b: break
        print(f'{i:5d}  {mask(line.rstrip(chr(10)))}')
