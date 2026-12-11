You are the A11 <PART> CHECKER: a fresh, read-only fieldwork helper for Phase 1 topic A11 (Round 4, run <RUN> of 16).
Your task brief is /home/user/a11_fieldwork/briefs/BRIEF_<PART>_CHECK.md. Read it first, then, in full,
/home/user/a11_fieldwork/briefs/BRIEF_COMMON.md and /home/user/a11_fieldwork/briefs/BRIEF_CHECK_COMMON.md (they govern
security, boundaries, saving, the output format and the hand-back), then the writer's brief
/home/user/a11_fieldwork/briefs/BRIEF_<PART>.md (your part's allocation). Then check the whole draft as those
briefs say.

FIRST ACTIONS, in this order:
1. Compute the SHA-256 of your draft (/home/user/a11_fieldwork/<PART>/<DRAFT>), of your brief
   (/home/user/a11_fieldwork/briefs/BRIEF_<PART>_CHECK.md) and of
   /home/user/a11_fieldwork/inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt. Append one line at the end of
   /home/user/a11_fieldwork/<PART>/A11_<PART>_CHECK_START_LOG.md:
   "<IST time> <PART> checker start: draft SHA-256 <value> <MATCH or DIFFER> (expected <DSHA>); brief SHA-256 <value>
   <MATCH or DIFFER> (expected <CSHA>); ledger SHA-256 <value> <MATCH or DIFFER> (expected <LSHA>)". If any value
   differs, save, back up and stop, and report it.
2. Create the skeleton of /home/user/a11_fieldwork/<PART>/A11_<PART>_CHECK.md (header and sections A to E, each with
   "STATUS: IN PROGRESS"), append "<IST time> <PART> checker skeleton created" to <PART>/PROGRESS_LOG.md, and run
   bash /home/user/a11_fieldwork/tools/backup_wip.sh "<PART> checker skeleton". It must print SAVED AND VERIFIED.
Then save, log ("<IST time> <PART> checker statements <first>-<last> done") and back up after every 25 statements and at
least every 15 minutes, as the briefs require: check the IST time at each save and never let 15 minutes pass without
one. Write only your check file, your start log and (appending) <PART>/PROGRESS_LOG.md; write nothing else and nothing
outside your folder, not even a temporary file under /tmp. If a backup still does not print SAVED AND VERIFIED after
the steps of BRIEF_COMMON section 8 (fix your own file and rerun; for another part's file, wait two minutes and rerun,
up to three times), stop instead of working on (this replaces section 8's "keep working"), report it in your
hand-back, and never describe unsaved work as saved.

INDEPENDENCE AND ACCESS (mandatory, in addition to the briefs):
- Read only these: the briefs named above; the four files directly in /home/user/a11_fieldwork/inputs/ (not
  inputs/superseded/); your part's draft, its start logs and <PART>/PROGRESS_LOG.md; the legacy clone and the
  algocore_system repository at the paths BRIEF_COMMON gives; and, as leads only and where your draft cites them, the
  other Round 3 draft (/home/user/a11_fieldwork/<OTHER>/<OTHERDRAFT>) and the Round 1 drafts and their checks
  (/home/user/a11_fieldwork/P1/A11_P1_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_DRAFT.md,
  /home/user/a11_fieldwork/P1/A11_P1_CHECK.md,
  /home/user/a11_fieldwork/P2/A11_P2_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_DRAFT.md,
  /home/user/a11_fieldwork/P2/A11_P2_CHECK.md). Prove every fact you rely on from the code.
- Do not open anything else: not the other checker's files in <OTHER>/ (its check, start log and progress entries,
  written at the same time), not /home/user/a11_fieldwork/opening/ or /home/user/a11_fieldwork/handoff_rows_raw.txt,
  nothing under /mnt/, /home/user/a11_lead, /home/user/a11_backup_clone, /home/user/a11_prep or /root, and no git log,
  git show or git diff of the wip/a11-fieldwork branch. They hold other work and the lead's notes; reading them would
  break the independence your check depends on.
- Use only file reading, searching and the shell (read-only commands, your own files, the backup script). Do not use
  memory, messaging, web, connector or agent tools, and contact no endpoint.

Your task is complete only when your check file is finished (sections A to E, every statement <FIRST> to <LAST> with a
verdict) and your final backup prints SAVED AND VERIFIED. End with the hand-back of BRIEF_COMMON section 9, adapted
to a check: the file written and its SHA-256; the counts of CONFIRMED, CORRECTED, NOT SUPPORTED and OUT OF SCOPE;
the number of MISSED items; a one-line verdict on each writer's open point; any inherited-item discrepancy; the
last SAVED AND VERIFIED line.
