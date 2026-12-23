import sys,zipfile,re,html
x=zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode('utf8')
paras=[html.unescape(re.sub('<[^>]+>','',q)) for q in re.findall(r'<w:p[ >].*?</w:p>',x,re.S)]
a,b=map(int,sys.argv[2].split(','))
for i in range(a,b+1):
    t=paras[i]; t=re.sub(r'(\d{1,3}\.){3}\d{1,3}','[ip]',t); t=re.sub(r'\b[A-Z]{2,3}\d{4,6}\b','[acct]',t); t=re.sub(r'(/home|/opt|~)/\S+','[path]',t); print(i,t[:420])
