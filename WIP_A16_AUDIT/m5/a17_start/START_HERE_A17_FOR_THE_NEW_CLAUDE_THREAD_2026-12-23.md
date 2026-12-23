# A17 opening: where it stands (23-Dec-2026, 22:35 IST, prepared in "Discussion - 27")

A17: Deployment, environment, security controls and dependencies. **Nothing is started, drafted or committed for A17.**
A16 is CLOSED: closure commit `89e118ae1e7b0e48ab4c8abb11dd86562b12cc9a` = algocore_system main, PUSH VERIFIED by ChatGPT (23-Dec-2026).

**What must come first:** Rama's instruction to open A17, and ChatGPT's A17 investigation direction (.txt). ChatGPT said so in its closure
verification. Order fixed by D-67: A17, A20, A18, A14, A15, A19. Rama's $100 plan ends on 24-Dec-2026: work fast, save often.

## Steps
1. Read ChatGPT's direction in full, then the A17 entry of the index (section "### A17"), Document 04 and Document 10.
2. Opening commit: Decision Register 52nd (D-70), Topic Completion Register 167th, and the index only if the direction needs it. Model:
   `/mnt/project-files/a16/opening/tools_v2/` (build, make.sh with rehearsal, commit, post-push check, scan). Confirm with Rama on a card the
   method and the helpers (A16: "Same as A13, two helpers at max"; Claude Opus 5.6 xhigh, helpers Opus 5.6 max, read-only check).
3. ChatGPT's PASS on the exact diff, Rama's card, commit, push, fresh-clone check, PUSH VERIFIED. No STUDY work before that.
4. Then STUDY, AUDIT, issue sheet and registers, topic package, approval, closure: six commits, each reviewed once.
Next free numbers: D-70 (DR 52nd), TCR 167th, OIR A17-01 (94th), AFR 85th.

## Inherited (from the approved records and registers at 89e118ae, by `a16/opening/tools/inherited.py REPO A17`)
- 96 entries in the A17 owner rows: A01 8, A02 3, A03 23, A04 14, A05 10, A06 19, A07 3, A08 5, A13 2, A16 9; none in A09's row. The
  script prints no line for A10, A11 and A12: check these three records by hand.
- 14 Open Issues Register entries by Owner: A01-04, A01-09, A01-16, A01-20, A03-04, A03-05, A03-09, A03-46, A03-49, A03-51, A04-13, A04-17,
  A06-06, A07-29. Three more name A17 elsewhere in the entry: A09-52, A09-62, A16-06.
- 10 Audit Findings Register rows name A17 (A03 3, A04 3, A05 1, A09 3).
- From A16 (record section 15.2): what is installed of the hooks and the units, the comparison before a push, the watchdog's units, the
  security watcher: SD-01, SD-06, SD-07, SD-08, SD-15, CW-13, CW-14, CW-15, CW-32. SD-15 is UNKNOWN / NOT ESTABLISHED.
Count them again at the opening; the numbers above are a start, not study evidence.

## Rules that matter most for A17
- D-07: no credential value in any file, no separate investigation of credentials or suspected leaks, no public report. Exclude
  `config/accounts.csv`, `.env*`, `*.local.yaml` and `*token*.json` from every search and open none of them. Write only names and locations.
- The legacy clone (`trading-system-prod-snapshot`, 970aabf3) is read-only. Run nothing in it: no hook, no install or deploy script, no unit.
- What was installed on the machine is UNKNOWN / NOT ESTABLISHED without surviving evidence.

## Lessons to follow
Branch `wip/lessons-a12-to-a20` (49ba7da2), newest `A16_LESSONS_FOR_A17_AND_LATER_2026-12-23.md`; copy in `/mnt/project-files/a16/lessons/`.
Memory notes: `phase1_lessons_a12_a20`, `agent_execution_rules`, `core_topics_a12_a20`, `chatgpt_handover`.
In a new clone, git's default author is not Rama's address: set the name and Rama's GitHub noreply address before any commit, wip branches
included.
