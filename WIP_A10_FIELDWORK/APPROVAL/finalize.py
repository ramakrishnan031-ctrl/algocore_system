# Finalises the A10 approval package after Rama's read-back confirmation.
# Usage: READBACK='<his words>' READBACK_WHEN='11-Dec-2026, 07:05 IST' python3 finalize.py
import hashlib, os, subprocess, sys, datetime, re
RB, RBW = os.environ['READBACK'], os.environ['READBACK_WHEN']
PKG = '/home/claude/pkg'; REPO = '/home/claude/algocore_system'; OUT = os.environ.get('OUTDIR', '/mnt/project-files/a10_package/approval/')
TOPIC = 'doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/'
run = lambda *a, **k: subprocess.run(list(a), check=True, capture_output=True, text=True, **k).stdout
print(run('python3', PKG + '/build_approval.py', env=dict(os.environ)).splitlines()[0])
diff = OUT + 'A10_APPROVAL_EXACT_DIFF_2026-12-11.txt'
md = run('bash', PKG + '/make_diff.sh', diff); print(md)
dsha = re.search(r'DIFF SHA-256: ([0-9a-f]{64})', md).group(1)
stat = re.search(r'(\d+ files changed.*)', md).group(1).strip()
assert 'git apply --check: PASS' in md
val = run('python3', '-I', 'doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py', '.', cwd=REPO)
assert 'RESULT: PASS (0 failed)' in val and 'CHECKS RUN: 95' in val
rec = open(os.path.join(REPO, TOPIC, 'A10_RECONCILED_TOPIC_RECORD_2026-12-10.md'), 'rb').read()
assert b'<<' not in rec
dr = open(os.path.join(REPO, 'doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/DECISION_REGISTER_2026-11-04.md'), encoding='utf-8').read()
assert '<<' not in dr and RB in dr and RBW in dr
rsha = hashlib.sha256(rec).hexdigest()
open(OUT + 'A10_RECONCILED_TOPIC_RECORD_2026-12-10_REV2_APPROVAL.md', 'wb').write(rec)
print(run('python3', PKG + '/make_readable.py', OUT + 'A10_APPROVAL_READABLE_CHANGES_2026-12-11.txt').strip())
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5, minutes=30)))
t = open(PKG + '/report_template.txt', encoding='utf-8').read()
for k, v in {'{DATE}': now.strftime('%d-%b-%Y'), '{TIME}': now.strftime('%H:%M'), '{DIFF_SHA}': dsha, '{STAT}': stat,
             '{REC_SHA}': rsha, '{READBACK}': RB, '{READBACK_WHEN}': RBW, '{VALIDATOR}': '95 checks, PASS (0 failed)'}.items():
    assert k in t, k
    t = t.replace(k, v)
assert '{' not in t.split('Proposed commit message')[0]
open(OUT + 'A10_APPROVAL_CHANGE_REPORT_FOR_CHATGPT_2026-12-11.txt', 'w', encoding='utf-8').write(t)
print('DIFF', dsha); print('RECORD', rsha); print('STAT', stat)
