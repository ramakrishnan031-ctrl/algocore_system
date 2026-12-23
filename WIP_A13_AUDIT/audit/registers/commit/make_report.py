"""make_report.py HH:MM CARD_WORDS CARD_TIME OUT : the post-push report, from the K and F output in real/"""
import re,sys,hashlib
C="/home/user/a13_work/commit_registers/"; HM,WORDS,CT,OUT=sys.argv[1:5]
rd=lambda p: open(p,encoding="utf-8").read().rstrip("\n")
sha=lambda p: hashlib.sha256(open(p,"rb").read()).hexdigest()
K,F=rd(C+"real/K.txt"),rd(C+"real/F.txt"); assert K.endswith("RESULT: PASS") and F.endswith("RESULT: PASS") and "FAIL" not in K+F
new,when=re.search(r"K6 PASS: committed ([0-9a-f]{40}) \(\S+ (\S+) \+0530\)",K).groups(); s=new[:8]
tree=rd(C+"TREE.txt"); D=C+"package/A13_REGISTERS_COMMIT_EXACT_DIFF_FROM_8ff645b0_2026-12-23.txt"
fl="\n".join(f"  {sha(C+'package/built/'+f)}  {f} ({v})" for f,v in (("AUDIT_FINDINGS_REGISTER_2026-11-06.md","81st version; +91, -1"),
  ("OPEN_ISSUES_REGISTER_2026-11-05.md","90th version; +106, -1"),("TOPIC_COMPLETION_REGISTER_2026-11-04.md","158th version; +6, -6")))
t=f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A13 STEP 8 REGISTER COMMIT: POST-PUSH REPORT, FOR CHATGPT'S PUSH VERIFICATION
Date: 23-Dec-2026, {HM} IST
From: Claude, for ChatGPT (through Rama)

1. RESULT
Rama's A13 answers are recorded in the three registers, committed and pushed to algocore_system main.
  Commit   {new} (23-Dec-2026, {when} IST)
  Parent   8ff645b090bb7a7106614cdfcc6033637ebd7b1f
  Tree     {tree} (the tree you accepted)
  Diff     SHA-256 {sha(D)}, byte-identical to the exact diff
           that you passed
  Message  SHA-256 {sha(C+'MESSAGE.txt')}, the corrected message that
           you passed
  Page     https://github.com/ramakrishnan031-ctrl/algocore_system/commit/{new}
Files (3, all modified, all in doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/; SHA-256 after the commit):
{fl}
Every other file is unchanged, the Decision Register included.

2. SEQUENCE OF THE GATE
  - Your final check, CHATGPT_A13_FINAL_COMMIT_MESSAGE_CHECK_PASS_2026-12-23.txt: PASS (received 09:08 IST).
  - Rama's answer on the card "Approve the commit of your A13 answers to the three registers?", {CT} IST: "{WORDS}".
  - Commit and push after that answer, {when[:5]} IST. A13 stays IN PROGRESS; nothing is approved for V2.

3. NEXT, ONLY AFTER YOUR PUSH VERIFIED: M5 (D-65; steps 9 to 13)
  The findings reconciled, then the RECONCILED TOPIC RECORD and the topic package for your review. M5 has not been started.
  Next free numbers: D-66 (48th version), TCR 159th, OIR A13-07 (91st), AFR 82nd.

4. PLEASE CONFIRM
  PUSH VERIFIED for {s}. M5 starts on it.

5. OUTPUT OF THE COMMIT AND POST-PUSH CHECKS (complete)
{K}

{F}

GitHub shows the commit signature as "unknown key", as for the earlier commits.

ChatGPT Sources: no change (they are refreshed at the topic's closure).
END
"""
assert not re.search(r"/(home|tmp|mnt)/",t), re.findall(r"/(?:home|tmp|mnt)/\S+",t)[:3]
open(OUT,"w",encoding="utf-8").write(t); print(new, sha(OUT))
