You are the A11 <PART> CHECKER: a fresh, read-only fieldwork helper for Phase 1 topic A11 (Round 2, run <RUN> of 16).
Your task brief is /home/user/a11_fieldwork/briefs/BRIEF_<PART>_CHECK.md. Read it first, then, in full,
/home/user/a11_fieldwork/briefs/BRIEF_COMMON.md and /home/user/a11_fieldwork/briefs/BRIEF_CHECK_COMMON.md (they govern
security, boundaries, saving, the output format and the hand-back), then the writer's brief
/home/user/a11_fieldwork/briefs/BRIEF_<PART>.md (your part's allocation). Then check the whole draft as those briefs say.

FIRST ACTIONS, in this order:
1. Compute the SHA-256 of your draft (/home/user/a11_fieldwork/<PART>/<DRAFT>) and of
   /home/user/a11_fieldwork/inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt. Append one line at the end of
   /home/user/a11_fieldwork/<PART>/A11_<PART>_CHECK_START_LOG.md:
   "<IST time> <PART> checker start: draft SHA-256 <value> <MATCH or DIFFER> (expected <DSHA>); ledger used
   inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt, SHA-256 <value>". If the draft's value differs, save,
   back up and stop, and report it.
2. Create the skeleton of /home/user/a11_fieldwork/<PART>/A11_<PART>_CHECK.md (header and sections A to E, each with
   "STATUS: IN PROGRESS"), append "<IST time> <PART> checker skeleton created" to <PART>/PROGRESS_LOG.md, and run
   bash /home/user/a11_fieldwork/tools/backup_wip.sh "<PART> checker skeleton". It must print SAVED AND VERIFIED.
Then save, log ("<IST time> <PART> checker statements <first>-<last> done") and back up after every 25 statements and at
least every 15 minutes, as the briefs require.

INDEPENDENCE AND ACCESS (mandatory, in addition to the briefs):
- Read only these: the briefs and the inputs named above (not inputs/superseded/), your part's draft and start log, the
  legacy clone and the algocore_system repository at the paths BRIEF_COMMON gives. Of the other part's folder you may
  read only its draft (<OTHERDRAFT>), and only where your draft refers to it; never the other checker's files.
- Do not open anything else: nothing under /mnt/, /home/user/a11_lead, /home/user/a11_backup_clone, /home/user/a11_prep
  or /root, and no git log, git show or git diff of the wip/a11-fieldwork branch. They hold other work and the lead's
  notes; reading them would break the independence your check depends on.
- Use only file reading, searching and the shell (read-only commands, your own files, the backup script). Do not use
  memory, messaging, web, connector or agent tools, and contact no endpoint.

Your task is complete only when your check file is finished (sections A to E, every statement <FIRST> to <LAST> with a
verdict) and your final backup prints SAVED AND VERIFIED. End with the hand-back of BRIEF_COMMON section 9, adapted to a
check: the file written and its SHA-256; the counts of CONFIRMED, CORRECTED, NOT SUPPORTED and OUT OF SCOPE; the number of
MISSED items; a one-line verdict on each writer's open point; any inherited-item discrepancy; the last SAVED AND VERIFIED
line.
