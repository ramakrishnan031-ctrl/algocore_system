#!/usr/bin/env python3
"""mgrep.py [grep options...] PATTERN [PATHS...]: grep -rn in the plain copy (/home/user/a15/plain), output masked like mread.py.
Never searches the D-07 excluded files (they are not in the plain copy)."""
import subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
spec = importlib.util.spec_from_file_location('m', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mread_lib.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
args = sys.argv[1:]
paths = []
r = subprocess.run(['grep', '-rn', '-I'] + args, cwd='/home/user/a15/plain', capture_output=True, text=True, errors='replace')
for line in r.stdout.splitlines():
    print(m.mask(line))
if r.stderr: print(r.stderr.strip(), file=sys.stderr)
