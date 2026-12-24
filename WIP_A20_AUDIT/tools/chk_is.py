# chk_is.py ROWSDIR LEGACY [NEWREPO]: every quoted text of an IS row must stand in the cited lines of its file
import re,sys,glob,os,zipfile,html
rows,leg=sys.argv[1],sys.argv[2]; new=sys.argv[3] if len(sys.argv)>3 else None
AB={'TSV': 'deploy/systemd/trading-system.service', 'TKV': 'deploy/systemd/token-watcher.service', 'SEV': 'deploy/systemd/security-watcher.service', 'CWS': 'deploy/systemd/cron-watchdog.service', 'CWT': 'deploy/systemd/cron-watchdog.timer', 'INS': 'deploy/install_vm_services.sh', 'LRT': 'deploy/logrotate/trading-system', 'UPT': 'deploy/setup_uptimerobot.md', 'POST': 'deploy/hooks/post-receive', 'PRE': 'deploy/hooks/pre-receive', 'PCM': 'deploy/hooks/pre-commit', 'MHG': 'deploy/hooks/market_hours_guard.sh', 'SSC': 'deploy/hooks/secret_scan.py', 'CGD': 'deploy/security/bin/copy-guard', 'RQC': 'deploy/security/bin/request-copy', 'ICP': 'deploy/security/install_copy_protection.sh', 'JAIL': 'deploy/security/jail.local', 'SSHD': 'deploy/security/sshd_config.d/99-trading-security.conf', 'AUD': 'deploy/security/trading-security.rules', 'SMN': 'scripts/security_monitor.py', 'CPG': 'scripts/copy_gate.py', 'RCP': 'scripts/request_copy.py', 'ASK': 'scripts/approve_ssh_keys.py', 'DAS': 'scripts/deploy_assert.py', 'DPF': 'scripts/deploy_preflight.py', 'DEP': 'DEPLOYMENT.md', 'REQ': 'requirements.txt', 'RQD': 'requirements-dev.txt', 'TCS': 'deploy/tools/claude/settings.json', 'TCA': 'deploy/tools/claude/AGENTS.md', 'TRD': 'deploy/tools/claude/README.md', 'SMAP': 'docs/SYSTEM_MAP.md', 'SEC': 'config/security.yaml', 'CFG': 'config/system_config.yaml'}
def norm(s):
    s=s.replace('₹','Rs ').replace('\u2014','--').replace('\u2013','-').replace('≥','>=').replace('⇒','=>').replace('→','->').replace('…','...').replace('\u201c','"').replace('\u201d','"').replace('\u2019',"'").replace('·','-').replace('Rs.','Rs ')
    s=re.sub(r'^\s*(#+|//|>|\*|\|)\s?','',s,flags=re.M); s=re.sub(r'[*`_"\'\\|#>~]','',s); s=re.sub(r'\s+',' ',s); s=re.sub(r'\s*--\s*',' -- ',s); s=re.sub(r'[⚠️⭐⛔✅❌🔴🔓]','',s); return re.sub(r'\s+','',s).lower()
ids=[];bad=0;q=0
for f in sorted(glob.glob(os.path.join(rows,'f*.txt'))):
    for ln in open(f,encoding='utf-8'):
        ln=ln.rstrip('\n')
        if not ln or ln.startswith('#'): continue
        p=ln.split(' | ',2)
        if len(p)!=3: print('SHAPE',ln[:80]); bad+=1; continue
        i,src,txt=p; ids.append(i)
        seg=[]
        for tk in re.finditer(r'`([^`]+)`|\b([A-Z][A-Z0-9]{1,3})(?= (?:L\d|G\d|EV|OP-|EOD\d|RC\d))|\bL(\d+)(?:-(\d+))?|par\. (\d+)(?:-(\d+))?',src):
            if tk.group(1): seg.append([tk.group(1),[]])
            elif tk.group(2) and tk.group(2) in AB: seg.append([AB[tk.group(2)],[]])
            elif tk.group(3): seg[-1][1].append((int(tk.group(3)),int(tk.group(4) or tk.group(3))))
            elif tk.group(5): seg[-1][1].append((int(tk.group(5)),int(tk.group(6) or tk.group(5))))
        if not seg: print('NOFILE',i,src); bad+=1; continue
        t='';L=[]
        for path,rg in seg:
            base=leg
            if path.startswith('NEW:'): path=path[4:]; base=new
            fp=os.path.join(base,path)
            if not os.path.exists(fp): print('MISSING',i,path); bad+=1; continue
            if path.endswith('.docx'):
                x=zipfile.ZipFile(fp).read('word/document.xml').decode('utf8')
                L=[html.unescape(re.sub('<[^>]+>','',z)) for z in re.findall(r'<w:p[ >].*?</w:p>',x,re.S)]; off=0
            else: L=open(fp,encoding='utf-8',errors='replace').read().split('\n'); off=1
            if not rg: print('NO LINES',i,path); bad+=1
            for a,b in rg:
                if b>len(L) or a>b: print('RANGE',i,a,b,len(L)); bad+=1
            t+=norm('\n'.join('\n'.join(L[a-off:b+1-off]) for a,b in rg))
        for s in re.findall(r'"([^"]+)"',txt):
            q+=1
            parts=[x for x in re.split(r'\s*\.\.\.\s*',s) if x.strip()]
            for x in parts:
                if norm(x) not in t:
                    w=norm(x); hit=[k+1 for k in range(len(L)) if w[:24] in norm('\n'.join(L[k:k+3]))]
                    print('NOT IN LINES',i,'|',x[:70],'| near',hit[:4]); bad+=1
d=[x for x in ids if ids.count(x)>1]
print('ROWS',len(ids),'QUOTES',q,'DUPLICATES',sorted(set(d)),'PROBLEMS',bad)
