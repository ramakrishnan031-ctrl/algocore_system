import re
R = [
    (re.compile(r'data:(?:image|font)/[a-z0-9.+-]+;base64,[A-Za-z0-9+/=]+'), '[DATA-URI]'),
    (re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'), '[EMAIL]'),
    (re.compile(r'\b\d{8,10}:[A-Za-z0-9_-]{30,}\b'), '[BOT-TOKEN]'),
    (re.compile(r'(?<![\d.])(?!127\.)(?!0\.0\.0\.0)(?:25[0-5]|2[0-4]\d|1?\d?\d)(?:\.(?:25[0-5]|2[0-4]\d|1?\d?\d)){3}(?![\d.])'), '[IP]'),
    (re.compile(r'/home/(?!user\b)[A-Za-z0-9._-]+'), '/home/[USER]'),
    (re.compile(r'/Users/[A-Za-z0-9._-]+'), '/Users/[USER]'),
    (re.compile(r'-100\d{6,}'), '[CHAT-ID]'),
    (re.compile(r'(?<![\w.])\d{9,}(?![\w.])'), '[DIGITS]'),
    (re.compile(r'\b(?!(?:SHA(?:224|256|384|512)|ISO8601|RFC\d+|AES(?:128|192|256))\b)[A-Z]{2,4}\d{3,6}\b'), '[ACCOUNT-ID?]'),
    (re.compile(r'\b[A-Fa-f0-9]{32,}\b'), '[HEX32+]'),
    (re.compile(r'\b[A-Za-z0-9+_-]{40,}={0,2}'), '[LONG-STRING]'),
]
def mask(s):
    for rx, rep in R:
        s = rx.sub(rep, s)
    return s
