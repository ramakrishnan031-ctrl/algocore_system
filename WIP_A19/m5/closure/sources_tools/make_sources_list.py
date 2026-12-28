"""List for the A19 Sources refresh. args: DIR HH:MM COMMIT_FULL"""
import hashlib, os, sys
S, HM, N = sys.argv[1:4]; c = N[:8]; D = "2026-12-28"
new = [f"TOPIC_COMPLETION_REGISTER_2026-11-04_AT_{c}.md", f"DECISION_REGISTER_2026-11-04_AT_{c}.md", f"OPEN_ISSUES_REGISTER_2026-11-05_AT_{c}.md", f"AUDIT_FINDINGS_REGISTER_2026-11-06_AT_{c}.md",
       f"A01_TO_A17_A19_AND_A20_RECONCILED_TOPIC_RECORDS_COMBINED_{D}_APPROVED.md", f"A19_STUDY_2026-12-27_AT_{c}.md", f"A19_AUDIT_AND_INTENT_SOURCES_AT_{c}.txt"]
old = ["TOPIC_COMPLETION_REGISTER_2026-11-04_AT_55ceb355.md", "DECISION_REGISTER_2026-11-04_AT_55ceb355.md", "OPEN_ISSUES_REGISTER_2026-11-05_AT_21c873e.md", "AUDIT_FINDINGS_REGISTER_2026-11-06_AT_21c873e.md",
       "A01_TO_A17_AND_A20_RECONCILED_TOPIC_RECORDS_COMBINED_2026-12-27_APPROVED.md", "A15_STUDY_2026-12-27_AT_21c873e.md", "A15_AUDIT_AND_INTENT_SOURCES_AT_21c873e.txt"]
assert sorted(new) == sorted(os.listdir(S)); sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest(); nl = "\n"
t = f"""A19 CLOSURE - CHATGPT SOURCES REFRESH LIST
Prepared by Claude, 28-Dec-2026, {HM} IST.
All files are copies of algocore_system main at the A19 closure commit {c}
({N}). The count stays at 25.

DELETE these 7 files from ChatGPT's Sources:
{nl.join(f"{i}. {o}" for i, o in enumerate(old, 1))}

ADD these 7 files (SHA-256 under each name):
{nl.join(f"{i}. {n}{nl}   {sha(os.path.join(S, n))}" for i, n in enumerate(new, 1))}

Files 1 to 4 and 6 are byte-identical to the committed files. File 5 joins the nineteen approved RECONCILED TOPIC RECORDS (A01 to A17,
A19 and A20); file 7 joins the A19 AUDIT and its intent-sources file. Each part is byte-identical to the committed file, with its own
SHA-256 in the header; a line break is added where a committed file ends without one, and the header says where. The A19 coverage
ledger and the STUDY's evidence files stay in the repository only. The A15 STUDY and AUDIT leave the Sources because A15 is closed;
its approved record stays in file 5.

UNCHANGED (18): Documents 01 to 10; MASTER_SYSTEM_INVESTIGATION_INDEX (copy at 55ceb355, unchanged since), SOURCE_INVENTORY, WHOLE_SYSTEM_OVERVIEW,
OPERATIONAL_WORKFLOWS, PHASE1_METHODOLOGY_APPLICATION, BASE_FILES_REVISION_5_REPORT, BASE_FILES_REVISION_6_REPORT,
GITHUB_ALGOCORE_SYSTEM_SETUP_RECORD.

Rama makes the replacement; it starts none of S1 to S5. ChatGPT: after it, please confirm that the 7 added files match the SHA-256 values.
END
"""
open(os.path.join(S, f"A19_CLOSURE_CHATGPT_SOURCES_REFRESH_LIST_{D}.txt"), "w", encoding="utf-8").write(t); print(len(t), max(map(len, t.split("\n"))))
