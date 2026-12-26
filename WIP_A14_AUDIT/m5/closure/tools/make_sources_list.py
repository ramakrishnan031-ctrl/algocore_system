"""List for the A14 Sources refresh. args: SRC_DIR OUT_DIR HH:MM COMMIT_FULL ISO DAY"""
import hashlib, os, shutil, sys
S,O,HM,N,ISO,DAY=sys.argv[1:7]; os.makedirs(O,exist_ok=True)
c=N[:7]
new=[f"TOPIC_COMPLETION_REGISTER_2026-11-04_AT_{c}.md",f"DECISION_REGISTER_2026-11-04_AT_{c}.md",f"OPEN_ISSUES_REGISTER_2026-11-05_AT_{c}.md",f"AUDIT_FINDINGS_REGISTER_2026-11-06_AT_{c}.md",f"A01_TO_A14_A16_A17_AND_A20_RECONCILED_TOPIC_RECORDS_COMBINED_{ISO}_APPROVED.md",f"A14_STUDY_2026-12-24_AT_{c}.md",f"A14_AUDIT_AND_INTENT_SOURCES_AT_{c}.txt"]
old=["TOPIC_COMPLETION_REGISTER_2026-11-04_AT_db6a338.md","DECISION_REGISTER_2026-11-04_AT_db6a338.md","OPEN_ISSUES_REGISTER_2026-11-05_AT_3bca834.md","AUDIT_FINDINGS_REGISTER_2026-11-06_AT_3bca834.md","A01_TO_A13_A16_A17_AND_A20_RECONCILED_TOPIC_RECORDS_COMBINED_2026-12-24_APPROVED.md","A20_STUDY_2026-12-24_AT_3bca834.md","A20_AUDIT_AND_INTENT_SOURCES_AT_3bca834.txt"]
assert sorted(new)==sorted(os.listdir(S))
sha=lambda p: hashlib.sha256(open(p,"rb").read()).hexdigest()
for n in new: shutil.copyfile(os.path.join(S,n),os.path.join(O,n))
nl="\n"
t=f"""A14 CLOSURE - CHATGPT SOURCES REFRESH LIST
Prepared by Claude, {DAY}, {HM} IST.
All files are copies of algocore_system main at the closure commit {c} ({N}).
The count stays at 25.

DELETE these 7 files from ChatGPT's Sources:
{nl.join(f"{i}. {o}" for i,o in enumerate(old,1))}

ADD these 7 files (SHA-256):
{nl.join(f"{i}. {n:<69} {sha(os.path.join(S,n))}" for i,n in enumerate(new,1))}

Files 1 to 4 and 6 are byte-identical to the committed files. File 5 joins the seventeen approved RECONCILED TOPIC RECORDS, A01 to
A14, A16, A17 and A20 (A06 now with the note of D-75, R-2), and file 7 the A14 AUDIT and its intent-sources evidence file, each part byte-identical to the committed file, with
its own SHA-256 in the file's header (in file 5 a line break is added after A10's record, which ends without one). The A14 STUDY's evidence files stay in the repository only,
as before. The A20 STUDY and AUDIT leave the Sources because A20 is closed: its approved record stays in file 5, and both remain in the repository.

UNCHANGED (18): Documents 01 to 10; MASTER_SYSTEM_INVESTIGATION_INDEX, SOURCE_INVENTORY, WHOLE_SYSTEM_OVERVIEW,
OPERATIONAL_WORKFLOWS, PHASE1_METHODOLOGY_APPLICATION, BASE_FILES_REVISION_5_REPORT, BASE_FILES_REVISION_6_REPORT,
GITHUB_ALGOCORE_SYSTEM_SETUP_RECORD. The index stays as the copy at db6a338 (its order of topics, D-74); no later commit
changed it.

Rama makes the replacement; it does not open A15. ChatGPT: after it, please confirm that the 7 added files match the SHA-256 values above. You may not see the total count;
Rama can check in the Sources panel that it shows 25.
"""
q=os.path.join(O,f"A14_CLOSURE_CHATGPT_SOURCES_REFRESH_LIST_{ISO}.txt"); open(q,"w",encoding="utf-8").write(t); print(sha(q)[:8])
