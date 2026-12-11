# Print draft statements by id: st.py P1 2 15 21 ...
import json, sys
part = sys.argv[1]
d = json.load(open(f'/home/user/a11_lead/claude_checks/{part}_statements.json'))
for i in sys.argv[2:]:
    print(d[str(int(i))]); print()
