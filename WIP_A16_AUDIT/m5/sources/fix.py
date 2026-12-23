p="/home/user/a16_work/m5/closure/tools/build_sources_a16.py"; s=open(p).read()
a="    write(name, ('\\n'.join(hd)"
assert s.count(a)==1
s=s.replace(a,"""    nonl = [os.path.basename(p)[:3] for p in files if not show(p).endswith(b'\\n')]
    if nonl:
        hd.append(f"Only difference: the committed file of {', '.join(nonl)} ends without a line break; one is added here before its end marker.")
"""+a); open(p,"w").write(s)
p="/home/user/a16_work/m5/closure/tools/make_sources_list.py"; s=open(p).read()
a="its own SHA-256 in the file's header. The A16 STUDY's"; assert s.count(a)==1
s=s.replace(a,"its own SHA-256 in the file's header (in file 5 a line break is added after A10's record, which ends without one). The A16 STUDY's")
open(p,"w").write(s)
