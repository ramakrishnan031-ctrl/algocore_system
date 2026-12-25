import zipfile,re,sys
z=zipfile.ZipFile(sys.argv[1]); x=z.read('word/document.xml').decode('utf8')
P=[re.sub(r'<[^>]+>','',p) for p in re.findall(r'<w:p[ >].*?</w:p>',x,flags=re.S)]
P=[p.strip() for p in P if p.strip()]
for i,p in enumerate(P,1):
    if 'push' in p.lower(): print(i,p[:120])
