"""ChatGPT Sources refresh after A13's closure (build_sources_a12.py pattern), from algocore_system main at the closure commit.
Writes OUT_DIR: the four registers, the A13 STUDY, the A13 AUDIT with its intent-sources file (combined), the A01 to A13
RECONCILED TOPIC RECORDS (combined), and prints each file's SHA-256 and size.
Usage: python3 -I -B build_sources_a13.py REPO COMMIT_FULL OUT_DIR
"""
import glob
import hashlib
import os
import subprocess
import sys

R, CF, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
C = CF[:7]
REG = 'doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
TW = 'doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/'
T = TW + 'A13_KILL_SWITCH_CIRCUIT_BREAKERS_FAILURE_AND_RECOVERY/'
os.makedirs(OUT, exist_ok=True)
assert not os.listdir(OUT), 'output folder not empty'


def git(*a):
    return subprocess.run(['git', '-C', R, *a], capture_output=True, check=True).stdout


assert len(CF) == 40 and git('rev-parse', 'HEAD').decode().strip() == CF, 'HEAD is not the given commit'


# A shallow clone gives wrong 'last changed at' commits: use a full clone.
assert git('rev-parse', '--is-shallow-repository').decode().strip() == 'false', 'shallow clone: use a full clone'


def show(p):
    return git('show', f'{CF}:{p}')


res = []


def write(name, b):
    with open(os.path.join(OUT, name), 'wb') as f:
        f.write(b)
    res.append((name, hashlib.sha256(b).hexdigest(), len(b)))


for src in ['TOPIC_COMPLETION_REGISTER_2026-11-04.md', 'DECISION_REGISTER_2026-11-04.md',
            'OPEN_ISSUES_REGISTER_2026-11-05.md', 'AUDIT_FINDINGS_REGISTER_2026-11-06.md']:
    write(src[:-3] + f'_AT_{C}.md', show(REG + src))
write(f'A13_STUDY_2026-12-22_AT_{C}.md', show(T + 'A13_STUDY_2026-12-22.md'))


def block(p):
    b = show(p)
    t = b.decode('utf-8')
    n = t.count('\n')
    h = hashlib.sha256(b).hexdigest()
    return (f"=== FILE: {p} ({n} lines; sha256 {h}) ===\n" + t + ("" if t.endswith('\n') else "\n")
            + f"=== END OF FILE: {p} ===\n\n", p, n, h)


def combined(name, title, files, note):
    parts = [block(p) for p in files]
    hd = ["TRADING_SYSTEM-v2_redesign (algocore_system)", title,
          f"As committed at algocore_system main {C} ({CF}), 23-Dec-2026 (A13 closed).", "", note, "",
          "Files (each begins at its '=== FILE:' line; text byte-identical to the committed file; SHA-256 of the "
          "committed file):"]
    for _, p, n, h in parts:
        last = git('log', '-1', '--format=%h', CF, '--', p).decode().strip()
        hd.append(f"- {p} ({n} lines; last changed at {last}; sha256 {h})")
    write(name, ('\n'.join(hd) + '\n\n' + ''.join(x[0] for x in parts)).encode('utf-8'))


combined(f'A13_AUDIT_AND_INTENT_SOURCES_AT_{C}.txt',
         'A13 AUDIT AND ITS INTENT-SOURCES EVIDENCE FILE (COMBINED COPY FOR SOURCES)',
         [T + 'A13_AUDIT_2026-12-22.md', T + 'evidence/A13_AUDIT_INTENT_SOURCES_2026-12-22.md'],
         'The AUDIT and its intent-sources evidence file, APPROVED by Rama with the topic package (D-66; approval commit '
         '4aca163).')
rtrs = sorted(p[len(R.rstrip('/')) + 1:] for p in glob.glob(R.rstrip('/') + '/' + TW + 'A*/A*_RECONCILED_TOPIC_RECORD_*.md'))
assert [os.path.basename(p)[:3] for p in rtrs] == [f'A{i:02d}' for i in range(1, 14)], rtrs
combined('A01_TO_A13_RECONCILED_TOPIC_RECORDS_COMBINED_2026-12-23_APPROVED.md',
         'A01 TO A13 RECONCILED TOPIC RECORDS, ALL APPROVED BY RAMA (COMBINED COPY FOR CHATGPT SOURCES)', rtrs,
         'The thirteen approved RECONCILED TOPIC RECORDS, A01 to A13, in index order; A01 to A13 are CLOSED (Topic '
         'Completion Register, 160th version).')
for r in res:
    print(*r)
