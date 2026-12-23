"""List for the A13 Sources refresh. args: SRC_DIR OUT_DIR HH:MM"""
import hashlib, os, shutil, sys
S,O,HM=sys.argv[1:4]; os.makedirs(O,exist_ok=True)
N="e4227f877f3121a7b8ba1b6d9f8cbb7f1799e0a8"; c=N[:7]
new=[f"TOPIC_COMPLETION_REGISTER_2026-11-04_AT_{c}.md",f"DECISION_REGISTER_2026-11-04_AT_{c}.md",f"OPEN_ISSUES_REGISTER_2026-11-05_AT_{c}.md",f"AUDIT_FINDINGS_REGISTER_2026-11-06_AT_{c}.md","A01_TO_A13_RECONCILED_TOPIC_RECORDS_COMBINED_2026-12-23_APPROVED.md",f"A13_STUDY_2026-12-22_AT_{c}.md",f"A13_AUDIT_AND_INTENT_SOURCES_AT_{c}.txt"]
old=["TOPIC_COMPLETION_REGISTER_2026-11-04_AT_c694505.md","DECISION_REGISTER_2026-11-04_AT_c694505.md","OPEN_ISSUES_REGISTER_2026-11-05_AT_c694505.md","AUDIT_FINDINGS_REGISTER_2026-11-06_AT_c694505.md","A01_TO_A12_RECONCILED_TOPIC_RECORDS_COMBINED_2026-12-22_APPROVED.md","A12_STUDY_2026-12-21_AT_c694505.md","A12_AUDIT_AND_INTENT_SOURCES_AT_c694505.txt"]
assert sorted(new)==sorted(os.listdir(S)) and all(os.path.exists("/mnt/project-files/a12/m5/sources_refresh/"+o) for o in old)
sha=lambda p: hashlib.sha256(open(p,"rb").read()).hexdigest()
for n in new: shutil.copyfile(os.path.join(S,n),os.path.join(O,n))
nl="\n"
t=f"""A13 CLOSURE - CHATGPT SOURCES REFRESH LIST
Prepared by Claude, 23-Dec-2026, {HM} IST.
All files are copies of algocore_system main at the closure commit {c} ({N}).
The count stays at 25.

DELETE these 7 files from ChatGPT's Sources:
{nl.join(f"{i}. {o}" for i,o in enumerate(old,1))}

ADD these 7 files (SHA-256):
{nl.join(f"{i}. {n:<69} {sha(os.path.join(S,n))}" for i,n in enumerate(new,1))}

Files 1 to 4 and 6 are byte-identical to the committed files. File 5 joins the thirteen approved RECONCILED TOPIC RECORDS, A01 to
A13, and file 7 the A13 AUDIT and its intent-sources evidence file, each part byte-identical to the committed file, with its own
SHA-256 in the file's header. The A13 STUDY's evidence files stay in the repository only, as before. The A12 STUDY and AUDIT leave
the Sources because A12 is closed: its approved record stays in file 5, and both remain in the repository.

UNCHANGED (18): Documents 01 to 10; MASTER_SYSTEM_INVESTIGATION_INDEX, SOURCE_INVENTORY, WHOLE_SYSTEM_OVERVIEW,
OPERATIONAL_WORKFLOWS, PHASE1_METHODOLOGY_APPLICATION, BASE_FILES_REVISION_5_REPORT, BASE_FILES_REVISION_6_REPORT,
GITHUB_ALGOCORE_SYSTEM_SETUP_RECORD. None of them changed in A13 (A13's commits changed only the four registers and the A13 topic
folder).

ChatGPT: after the replacement, please confirm that the 7 added files match the SHA-256 values above. You may not see the total count;
Rama can check in the Sources panel that it shows 25.
"""
q=os.path.join(O,"A13_CLOSURE_CHATGPT_SOURCES_REFRESH_LIST_2026-12-23.txt"); open(q,"w",encoding="utf-8").write(t); print(sha(q)[:8])
