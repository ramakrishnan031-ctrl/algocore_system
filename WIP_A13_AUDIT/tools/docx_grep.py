import sys,zipfile,re,html
p,pat=sys.argv[1],re.compile(sys.argv[2],re.I)
x=zipfile.ZipFile(p).read('word/document.xml').decode('utf8')
paras=[html.unescape(re.sub('<[^>]+>','',q)) for q in re.findall(r'<w:p[ >].*?</w:p>',x,re.S)]
for i,t in enumerate(paras):
    if pat.search(t):
        t=re.sub(r'(\d{1,3}\.){3}\d{1,3}','[ip]',t); t=re.sub(r'\b[A-Z]{2,3}\d{4,6}\b','[acct]',t); t=re.sub(r'(/home|/opt|~)/\S+','[path]',t)
        print(i,t[:230])
