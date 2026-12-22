"""A12 Sources refresh list. Usage: python3 -I -B make_list.py BUILD_RUN OUT_FILE_DIR HH:MM"""
import hashlib, os, sys
run, O, HM = sys.argv[1:4]
new = [l.split() for l in open(run, encoding="utf-8").read().splitlines()]
order = [0, 1, 2, 3, 6, 4, 5]
new = [new[i] for i in order]
for n, h, s in new:
    b = open(os.path.join(O, n), "rb").read()
    assert hashlib.sha256(b).hexdigest() == h and len(b) == int(s), n
old = ["TOPIC_COMPLETION_REGISTER_2026-11-04_AT_855499a.md", "DECISION_REGISTER_2026-11-04_AT_855499a.md",
       "OPEN_ISSUES_REGISTER_2026-11-05_AT_855499a.md", "AUDIT_FINDINGS_REGISTER_2026-11-06_AT_855499a.md",
       "A01_TO_A11_RECONCILED_TOPIC_RECORDS_COMBINED_2026-12-21_APPROVED.md", "A11_STUDY_2026-12-12_AT_855499a.md",
       "A11_AUDIT_AND_INTENT_SOURCES_AT_855499a.txt"]
w = max(len(n) for n, _, _ in new) + 2
t = f"""A12 CLOSURE - CHATGPT SOURCES REFRESH LIST
Prepared by Claude, 22-Dec-2026, {HM} IST.
All files are copies of algocore_system main at the closure commit c694505 (c6945056564d0776865d7ec4999f1a7f5462bef9).
The count stays at 25.

DELETE these 7 files from ChatGPT's Sources:
""" + "\n".join(f"{i}. {n}" for i, n in enumerate(old, 1)) + """

ADD these 7 files (SHA-256):
""" + "\n".join(f"{i}. {n:<{w}}{h}" for i, (n, h, _) in enumerate(new, 1)) + """

Files 1 to 4 and 6 are byte-identical to the committed files. File 5 joins the twelve approved RECONCILED TOPIC RECORDS, A01 to
A12, and file 7 the A12 AUDIT and its intent-sources evidence file, each part byte-identical to the committed file, with its own
SHA-256 in the file's header. The A12 STUDY's evidence files stay in the repository only, as before. The A11 STUDY and AUDIT leave
the Sources because A11 is closed: its approved record stays in file 5, and both remain in the repository.

UNCHANGED (18): Documents 01 to 10; MASTER_SYSTEM_INVESTIGATION_INDEX, SOURCE_INVENTORY, WHOLE_SYSTEM_OVERVIEW,
OPERATIONAL_WORKFLOWS, PHASE1_METHODOLOGY_APPLICATION, BASE_FILES_REVISION_5_REPORT, BASE_FILES_REVISION_6_REPORT,
GITHUB_ALGOCORE_SYSTEM_SETUP_RECORD. None of them changed in A12 (A12's commits changed only the four registers and the A12 topic
folder).

ChatGPT: after the replacement, please confirm that the Sources hold 25 files and that the 7 added files match the SHA-256 values
above.
"""
open(os.path.join(O, "A12_CLOSURE_CHATGPT_SOURCES_REFRESH_LIST_2026-12-22.txt"), "w", encoding="utf-8").write(t)
print(t)
