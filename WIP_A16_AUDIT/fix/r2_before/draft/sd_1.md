##### SD-01 — The registry is read by two loaders, and the one that makes and installs the crontab validates almost nothing: a registry that every reader with the validating loader refuses can still be installed, down to a crontab without a single job (ISSUE (latent))
- **Area and flow:** the declaration on its way to the crontab (GEN `load_jobs`; PCM; POST) against the readers that use `CronRegistry.load` (OFF, DRF pass 1, the per-job alert, the control tower, the pre-flight check).
- **Issue category:** consistency across components (two readers of one file); weakness (a missing validation) (examined: failure handling).
- **Intended behaviour and source:** one "SINGLE EXECUTABLE SOURCE OF TRUTH" (REG L1-3, IS-001; GEN L5-10, IS-035; CRG L4-9, IS-020); the loader refuses a file without `jobs`, a weekly job without `weekday`, a monthly one without `day_of_month` (IS-034); the hook "WARNs + skips — self-protecting" (IS-182) and keeps "a bad canonical off the live crontab" (IS-189). An audit of 05-Jul-2026 names the missing check as a gap: "No schema validation for" this file, "generator round-trip is the only structural check" (IS-337). HISTORICAL.
- **Actual code path:** GEN L313-332 (`load_jobs`, `generate_canonical`), L72-88 (`compose`); CRG L65-113, L199-235; PCM L24-29; POST L34-39.
- **Actual behaviour and effective value:** FACT: the generator stops on a missing or unreadable file, on a top level or a `jobs` block that is neither a mapping nor empty, on a job that is no mapping, on an unknown wrapper or a missing `cron_expression` or `command` of an enabled job, and with `--out` on a character outside ASCII; it checks nothing else. An unknown field, a wrong `cadence` or a misspelt flag does not stop it. The text "false" for `enabled` is enabled for GEN, DRF and the dashboard's reader and disabled for CRG. Without the key `jobs` it writes a header, a `SHELL` line and no job, and ends with 0 (DG-S013). FACT: both sides of the hook's comparison come from this loader, so such a crontab passes it. INTERPRETATION: after that installation the officer and the drift check end without a message (CW-11), and the per-job alert sends every failure as CRITICAL and no success; as long as the crontab still holds its line, the pre-flight run of 08:30 reports the invalid registry as CRITICAL on the next trading day. With an empty crontab none of them starts by cron; then only the watchdog, if it is installed, or a start of the trading process between 08:30 and 09:20, which runs that check, can speak (CW-15). At the committed file every reader accepts the registry and the lines agree (SD-30).
- **Evidence:** DG-S010 to DG-S013, DG-S041, DG-S042; OF-S064; own reading of GEN L313-332, `alerts/cron_alerts.py` L45-57, L78-92 and `scripts/preflight/checks/config_integrity.py` L185-204.
- **Result and classification:** ISSUE (latent: it needs a faulty registry). FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (a) fails (the generator has no mechanism that validates; the hook's comparison does what it says). Not given.
- **Severity or impact:** not established beyond the case; when it occurs, jobs are missing or the watchers are down until the next change; while its line is still installed, the pre-flight run names the faulty registry on the next trading morning.
- **Owner:** A16 (loader, generator); A17 (the hooks).
- **Cross-reference:** DG-P01, DG-P10; SD-06, SD-30, SD-34; CW-11, CW-15.
- **Rama:** not needed to classify.

##### SD-02 — Times of scheduled jobs are written a second time in other programs, which would not follow a change of the registry (ISSUE (latent))
- **Area and flow:** programs that act or print by the time of a registry job (`ops/control_tower/freshness.py`, `scripts/preflight/startup_hook.py`, `core/config_loader.py`, RND, `ops_dashboard/backend/services/holdings.py`, `scripts/liveness_probe.py`).
- **Issue category:** consistency across components (a value kept in several places) (examined: intended against actual).
- **Intended behaviour and source:** the registry is "the single source of truth for every cron job" (CRG L4-9, IS-020; IS-001, IS-170); jobs are edited "HERE" and the crontab is regenerated (IS-001). HISTORICAL.
- **Actual code path:** control tower L17, L82-85, L107-112 (15:40, 15:50); start hook L32 (08:30, 09:14); configuration loader L62-83, L180 (18:15); RND L287, L379, L626 (18:50); holdings L256, L279-282, L595 (15:45); the window of the liveness check L95-114 (09:00 to 16:00), whose comment wants "the cron AND this bound moved together".
- **Actual behaviour and effective value:** FACT: none of these places reads REG; at the committed values they agree with it, and a test holds one of them (18:15) against REG (DG-S005). INTERPRETATION: after a change of one of these times in the registry the control tower would report a punctual job as OVERDUE or miss a late one, the start hook would start a phase at the wrong time, the loader would accept a stop time of the trading process that is later than the moved recorder's line, which only the test would show, the liveness check would do nothing outside its own window, and the texts would be wrong.
- **Evidence:** DG-S005; OF-S039, OF-S061; HB-S041; own reading of `scripts/liveness_probe.py` L95-114.
- **Result and classification:** ISSUE (latent: the values agree today; it needs a change of a time in the registry). FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT: not considered (no mechanism ties the copies to the registry).
- **Severity or impact:** none at the baseline; the next change of a time meets it.
- **Owner:** A16 (the declaration); A15, A20, A02 with A01 (their copies).
- **Cross-reference:** DG-P01; CW-16, CW-19 (texts of the officer); SD-13 (texts at the head of programs).
- **Rama:** not needed.

##### SD-03 — `schedule` is called documentation, but the registry's answer whether a job was due by now rests on it, and nothing compares it with the field from which the crontab is made (ISSUE (latent))
- **Area and flow:** the two descriptions of one job in REG: `schedule`, `cadence`, `weekday`, `day_of_month` for the watchers, `cron_expression` for the crontab.
- **Issue category:** consistency across components; weakness (a missing check) (examined: intended against actual).
- **Intended behaviour and source:** the generation fields "are authoritative; `schedule` is documentation" (REG L4-5, IS-002); `cron_expression` is "AUTHORITATIVE for generation" (IS-025); on the other hand `due_time` is the "Leading HH:MM of the schedule" (IS-026) and `cadence` "drives" whether a job is due today (IS-174). HISTORICAL.
- **Actual code path:** CRG L115-124 (`due_time`), L253-263 (`is_due_on`), L268-309; readers: OFF L404-416, L690-692; DRF L70-71; control tower L105-107; GEN L72-88.
- **Actual behaviour and effective value:** FACT: the crontab follows `cron_expression`; whether a job counts as due, pending, missed or expected follows the other four fields. No code compares the two sides, except the officer's mode `--check-change`, which has no schedule (CW-17). FACT: at the baseline the times agree for the 44 jobs that state one; two day statements do not (SD-05). INTERPRETATION: whoever changes only `cron_expression`, as the header of the file allows, gets a false MISSED or a job that is never expected; whoever changes only `schedule` changes the watch and not the run.
- **Evidence:** DG-S002, DG-S003, DG-S012, DG-S014, DG-S015.
- **Result and classification:** ISSUE (latent for the times; the two day statements are SD-05). FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT: not considered (no mechanism compares the fields).
- **Severity or impact:** a wrong word in the reports and a false or missing alarm after a change of one side.
- **Owner:** A16.
- **Cross-reference:** DG-P02; SD-05, SD-10; CW-17.
- **Rama:** not needed.

##### SD-04 — A disabled job still counts as due: the retired `daily_report` stands in every trading day's report, and two documents say that the expectation "now skips disabled jobs" (ISSUE (minor))
- **Area and flow:** `enabled: false` in the loader's questions which jobs are due and which signs are expected; the officer's report.
- **Issue category:** intended against actual; consistency across components (the generator and the drift check's comparison of the crontab honour `enabled`; the loader's questions, and with them the drift check's search for missing signs, do not).
- **Intended behaviour and source:** `expected_heartbeat_jobs` "now skips disabled jobs" (IS-196, IS-200, both of 01-Jul-2026); "True if `job` is scheduled to run on date `d`" (CRG L254, IS-031); the retired report must not be "reported MISSED" (REG L530-538, IS-011); by the test of 29-Aug-2026 a retired job left marked monitored "would be reported MISSED every single day" (IS-286). Against the first two texts stands the function's own, which names monitored jobs that are due (IS-033) (IC-03). HISTORICAL.
- **Actual code path:** CRG L253-266, L290-309; OFF L690-692, L647-652 (the roster line does look at `enabled`); REG L542-555.
- **Actual behaviour and effective value:** FACT: neither function asks for `enabled`. `daily_report` is disabled and not monitored, so it is never MISSED, as the registry's comment wants; but it is in the officer's list on every trading day, PENDING in the briefing and "No signal" in the evening, and it lowers the completion figure (OF-S012, OF-S038). A disabled job that stays `monitored: true`, which is what the runbook describes, would be MISSED in the reports of every day on which it is due and make them CRITICAL, and the drift check would list it as a job without a sign (DRF L70-71); none exists at the baseline (DG-S016).
- **Evidence:** DG-S006, DG-S015, DG-S016; OF-S012.
- **Result and classification:** ISSUE (minor: one line and a figure of a report; the case with a monitored job is latent). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) fails (no mechanism for a disabled job is in either function), and (d) fails too: by the configuration guide `cadence` drives whether a job is due (IS-174), and for the expected sign the sources differ (IC-03). Not given.
- **Severity or impact:** minor; the reader sees a job without a signal that does not exist any more.
- **Owner:** A16.
- **Cross-reference:** DG-P03; OF-P02; IC-03; SD-12 (another program that still expects it), SD-32.
- **Rama:** not needed.

##### SD-05 — The two database clean-up jobs carry one text, one cadence and one marker, so the monitoring cannot say anything true about the Sunday job (ISSUE)
- **Area and flow:** `db_retention` (Monday to Saturday) and `db_retention_vacuum` (Sunday), their declaration, their marker and the officer's look-up.
- **Issue category:** consistency across components; logic and calculation (a wrong day) (examined: flow and state).
- **Intended behaviour and source:** both jobs carry "scripts/db_retention.py (Sun: --vacuum)", "02:30 daily" and one marker name (REG L125-154, IS-005); the guide: "DB row pruning + Sunday VACUUM" (IS-177); the markers let the officer read unmonitored jobs in the evening (GEN L184-188, IS-040; IS-023); `cadence` says when a job is due (IS-174). HISTORICAL.
- **Actual code path:** REG L125-154; CRON L37, L40; CRG L253-255; OFF L359-371, L418-422 (marker by `job.name`); DRF L75 (marker by `marker_name`); GEN L67-69.
- **Actual behaviour and effective value:** FACT: both jobs are `daily`, so both count as due every day; the crontab runs each on its own days only. The officer looks for `db_retention_vacuum.done`, which no line writes (A03 G-22, kept); what this record adds: because the job counts as due every day, it stands as "No signal" in the report of every trading day. FACT: the Sunday run writes the marker of the other job; no report exists on a Sunday (CW-03), and the run of Monday 02:30 overwrites it. INTERPRETATION: whether the Sunday clean-up failed can be seen nowhere in the monitoring; on a weekday its line "No signal" speaks of a run that was never due.
- **Evidence:** DG-S003, DG-S050 (rows 8, 9); HB-S035; OF-S016, OF-S017.
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (a) holds for the officer's reading of markers; (d) fails: on the days on which a report exists the job has not run, so "No signal" is no wrong result of the look-up; what is wrong is that the job counts as due. Not given.
- **Severity or impact:** not minor: a failed Sunday clean-up stays unknown. Whether one failed: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A16 (declaration, officer); A03 (the job; G-22, whose readers are named there).
- **Cross-reference:** DG-P04; OF-P04; A03 G-22, Z-33, Z-02, Z-24 (kept) and the hand-off row at A03 AUDIT L5331 ("02:30 daily" for both); CW-03.
- **Rama:** not needed.

##### SD-06 — A refused installation leaves a new registry beside the old crontab; the push ends as "Deployment complete.", and in one of the three ways no warning is printed (ISSUE (latent))
- **Area and flow:** the installation of the crontab after a push (POST L28-41).
- **Issue category:** failure handling (examined: flow and state, intended against actual).
- **Intended behaviour and source:** the hook installs only when the generated text equals the committed file, "else WARNs + skips — self-protecting" (IS-182; POST L33-37, IS-126); the operator watches the output of the push and on the warning is to "STOP and investigate line endings / registry drift — do not proceed" (IS-202). Later the drift check is to tell: it "alerts daily at 18:00 on live-vs-registry drift" (IS-335); a note of 01-Aug-2026 records that the hook keeps the old crontab "with no persistent alert" (IS-336). HISTORICAL.
- **Actual code path:** POST L31-39.
- **Actual behaviour and effective value:** FACT, MATCH part: on a difference, or when the generator fails while the committed file is not empty, a warning is printed and the old crontab stays (the empty file: SD-33). FACT, the rest: when both texts agree but the command `crontab` refuses the file, neither the success line nor the warning is printed, only the command's own message; "Deployment complete." follows in all three ways, and the hook ends normally (DG-S042). The files are deployed before the comparison, so REG on the machine is new and the crontab old. INTERPRETATION: from then on the watchers judge the old crontab by the new registry; the next to speak is the briefing of the next trading day, if the new registry sets a monitored job before 09:18, else the drift check at 18:00 and the officer's evening report, provided that the old lines still start them, and only for a difference that the comparison sees: the old line of a job that the new registry only disables runs on without a notice (CW-09). FACT: the result of the checkout is not looked at either (POST L31); INTERPRETATION: when it fails and both old files stay, they agree, the old crontab is installed again and the success line is printed.
- **Evidence:** DG-S041, DG-S042; OF-S020, OF-S031.
- **Result and classification:** ISSUE (latent: it needs a faulty commit or a failing `crontab`), with a MATCH part. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (a) fails for the third way (no branch exists for it). Not given.
- **Severity or impact:** jobs run by the old declaration until someone installs the new crontab; where the comparison sees the difference, the notice comes at the latest on the next evening of a trading day, after a push on a Friday evening three days later; the old line of a job that the new registry only disables runs on without a notice (CW-09).
- **Owner:** A17 (the hook); A16 (the crontab and what notices the difference).
- **Cross-reference:** DG-P05; SD-01, SD-33; CW-09.
- **Rama:** not needed.

##### SD-07 — The crontab's own header says that a guard rejects a crontab edited by hand; that guard is not installed by default, and as it stands it would reject every push (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** the comparison of REG and CRON before a push (PRE L48-75) and the sentence about it in the header that GEN writes.
- **Issue category:** intended against actual (conflicting sources, IC-02); logic and calculation (a comparison that never finds equality).
- **Intended behaviour and source:** "A pre-receive guard rejects a hand-edited canonical" (GEN L177-182 and so CRON L1-11, IS-039); "drift) is UN-PUSHABLE" (PRE L10-13, IS-122); ASCII and LF "so the pre-receive byte-equality guard holds cross-platform" (IS-042); the guard "never rejects a valid push" (IS-036), a normal commit "never trips" it (IS-120), and a push that "doesn't touch cron" is meant to pass (IS-338). On the other side: "NOT INSTALLED by default", a dry run first, "then switch to enforcing" (IS-121); "arm later" (IS-189, IS-197, IS-205); "WOULD FALSELY REJECT EVERY PUSH" (IS-240); "DO NOT arm as-is" (IS-242); a "One-line fix direction" was written down and not applied (IS-241). HISTORICAL.
- **Actual code path:** PRE L3, L20-26, L49-75; GEN L177-189.
- **Actual behaviour and effective value:** FACT: the generated text passes through a command substitution, which removes the newline at its end, and is compared with a file that has one; an own test of that construction outside the clone found a difference (DG-S044). INTERPRETATION: armed, it would refuse every push to `main`, apart from its dry run, the override word and a commit that lacks one of the three files (DG-S043); its second check, the limit on mass changes, would never be reached. Whether it was armed at the baseline is UNKNOWN / NOT ESTABLISHED; the last record found says no: "remains UNARMED" (01-Aug-2026, IS-334). FACT: without it a crontab edited by hand can be pushed; POST then refuses to install it, with a warning (SD-06, SD-33). FACT: the header's next sentence, by which the daily drift check compares the live crontab "against this", does not hold either: the drift check compares it with REG (DRF L103-108, L195), so no scheduled check notices an edit by hand of the committed file; the warning of POST at a push is the only notice.
- **Evidence:** DG-S031, DG-S043, DG-S044, DG-S047.
- **Result and classification:** ISSUE; KNOWN DEFECT contested. FACT; HISTORICAL; INTERPRETATION. (a) holds (the comparison is the mechanism); (b) holds (the two texts differ for certain while the committed file ends with a newline, which it does). (d) holds: no source wants a guard that refuses every push. Reading 1: the documented set-up is a machine without this hook (IS-121, IS-182), and the later notes say not to arm it as it stands (IS-242); then (c) fails and no label is due. Reading 2: the header of the installed crontab names the guard as working (IS-039), the baseline's own texts say that it never refuses a valid push (IS-036, IS-042, IS-120), and three documents plan its installation after a dry run (IS-189, IS-197, IS-205); then the case arises with the first push, as a false "WOULD REJECT" in the dry run and as a refusal afterwards; (c) holds. Both stated; not given.
- **Severity or impact:** without the hook (reading 1) nothing is refused before the push, and the header's sentence is not true; armed as it stands, no change could be deployed until someone uses the override.
- **Owner:** A17 (the hook's file); A16 (the header and the subject of the comparison). The market-hours part of the hook (IS-123) is A17's and is not examined.
- **Cross-reference:** DG-P06; IC-02; A17 (next topic: what was installed).
- **Rama:** the contested reading (section 10.2).

##### SD-08 — When the change of folder or the loading of `.env` fails, the reason reaches neither the job's log nor, by the declaration, any reader (ISSUE)
- **Area and flow:** the prefix of the 41 Python lines and the log redirect (GEN L42-53, L72-88).
- **Issue category:** failure handling (examined: weakness).
- **Intended behaviour and source:** without bash and the loading of `.env` "every job dies silently" (IS-175, IS-194), which FIX-189 was to end; the crontab's header: markers "let the Cron Officer read shell/ unmonitored jobs at EOD" (IS-040). No source says where the message of a failed prefix should go. HISTORICAL.
- **Actual code path:** CRON (every Python line: `cd … && set -a && . ./.env && set +a && … >> log 2>&1; rc=$? …`); GEN L67-69, L177-189.
- **Actual behaviour and effective value:** FACT: the redirect belongs to the interpreter's command only; the message of a failed `cd` or of the shell that reads `.env` goes to cron's own output, and the crontab sets no `MAILTO` (DG-S021, DG-S023). Where cron sends it on that machine is UNKNOWN / NOT ESTABLISHED. The marker, where the line has one (17 of the 41), holds the code of the failed step. INTERPRETATION: while the fault lasts, the officer and the drift check do not start either, because their lines have the same prefix; then only the watchdog can speak, which was made for a "broken shared env" (IS-108) and names `.env` in its alert, if it is installed (CW-15, SD-15). A lasting fault of the folder stops the watchdog too, whose unit starts in the same folder (CW-11). When the fault has passed before the evening, the officer shows a job judged by its marker as FAILED with the code and a job judged by its heartbeat as MISSED; no report names the cause, and the job's own log gets no line.
- **Evidence:** DG-S020, DG-S021, DG-S023; HB section 3 (routes of a run).
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT: not considered (no mechanism exists for the message).
- **Severity or impact:** a passing fault is noticed, its reason is not; a lasting fault of `.env` is noticed by the watchdog alone, if it is installed, a lasting fault of the folder by no watcher; it concerns all Python jobs at once, because all use the same folder and load the same file.
- **Owner:** A16; A17 (the machine's mail and `.env`).
- **Cross-reference:** DG-P07; A02 F-15 (three ways in which `.env` reaches a process; the crontab's is this one); A03 E-44 (the folder `logs/`); SD-31, JR-11.
- **Rama:** not needed.

##### SD-09 — `critical: true` promises a message on success and on failure, but the flag brings one for two of the nine critical jobs only; five have a message of their own whatever the flag says, the two backups have none, and the watchers do not ask for the flag (ISSUE)
- **Area and flow:** the flag `critical` of REG and what the code makes of it.
- **Issue category:** intended against actual (conflicting sources, IC-04); consistency across components.
- **Intended behaviour and source:** "critical: true" means "a SUCCESS run also alerts (and FAILED always alerts)" (the configuration guide, IS-172); the timer: "FAILED always; SUCCESS only for jobs marked critical in the registry" (IS-095); the policy (IS-098); the registry answers "which jobs are critical?" (IS-020); the officer's `critical_miss`: a critical job without a heartbeat (IS-058). On the other side the officer's severity: "CRITICAL on any FAILED/MISSED" (IS-062). HISTORICAL.
- **Actual code path:** REG (nine jobs with the flag); HBT L156-169; `alerts/cron_alerts.py` L37-75; CRG L249-250 (`critical_jobs`, called by tests only); OFF L429-434; `ops/control_tower/aggregator.py` L131.
- **Actual behaviour and effective value:** FACT: the message is sent only for jobs that use the timer; of the nine critical jobs these are `refresh_instruments` and `reconcile_positions` (HB-S063). For `db_backup` and `analytics_backup` no message exists. `auto_refresh_token`, `cron_officer_briefing`, `eod_verify`, `eod_broker_reconcile` and `system_manager_eod` send one of their own when a run is completed, whatever the flag says; apart from the token refresh, which reports its failures as CRITICAL, a run that ends early sends none. FACT: a missing critical job is graded higher in one place, the control tower (HIGH instead of MEDIUM); the officer, the drift check and the watchdog treat all jobs alike.
- **Evidence:** DG-S017; HB-S016, HB-S061, HB-S063; OF-S014, OF-S060.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) fails for the other seven jobs (they never call the timer); (d) fails for the severity, because the sources differ. Not given.
- **Severity or impact:** not minor: a reader of the registry or of the guide expects a message on every failure; the two backups send none at all, and four others none when a run ends early.
- **Owner:** A16 (flag, timer); A14 (the policy); A03, A04, A12, A15 (the seven jobs).
- **Cross-reference:** DG-P09; HB-P12; IC-04; JR-13, CW-02; A12 EJ-09 (kept: the two end-of-day checks send INFO and do not use the timer) and the hand-off row at A12 AUDIT L2069.
- **Rama:** a question about the intent (section 10.1).

##### SD-10 — Fields, options and texts of the registry, the loader and the generator that have no effect (ISSUE (minor))
- **Area and flow:** REG's officer block, the job fields of CRG, the options of GEN.
- **Issue category:** intended against actual; weakness (settings that look as if they worked).
- **Intended behaviour and source:** the "counter window start (reset)" and its end (REG L757-762, IS-016; CRG L157-158, IS-028); `log_marker`, "a success token grepped from a log" (IS-023); `heartbeat_required`, "default = monitored" (IS-024); `eod_report_time`, "Used to derive the crontab line" (IS-032); `--check`, "diff generate(registry) vs live (bidirectional)" (GEN L24-28, IS-038; PATHS, IS-197); `market_day_only: true`: "the script self-skips on NSE holidays" (IS-173), which the audit of 16-Jul-2026 calls "decorative" (IS-220); the briefing's time, "earliest the EOD report fires" and "fire +N min after the last expected job" (IS-028); the loader's comment speaks of "33 jobs" (IS-022). HISTORICAL.
- **Actual code path:** CRG L52-53, L78-84, L157-158, L249-250, L279-288; GEN L238-298, L360-403; OFF L68-72, L144-151, L424-426, L924-927, L939-940.
- **Actual behaviour and effective value:** FACT: the day window is read by nothing, the officer counts from midnight in every case; `log_marker` is treated as not tracked; no job sets `heartbeat_required`, `category` or `personal_tooling: true`; `critical_jobs()` has no caller outside the tests; the crontab line of the officer is written by hand in REG, not derived; the briefing's time, the evening floor and the gap are used only when a report for another date is simulated (OFF L925-927, L939-940), so a change of them moves no scheduled report; the option `--check` does not exist and ends in the parser's error; `market_day_only` is copied by the one-time `--bootstrap` (GEN L192, L260) and has no effect on any run, the skip is each job's own (HB-S007); the registry holds 47 jobs. INTERPRETATION: `--bootstrap`, the step that once made this registry from a live crontab, would stop at the baseline, as its text wants for a job without a live line (IS-339), because the disabled `daily_report` has none (GEN L262-282).
- **Evidence:** DG-S017 to DG-S019, DG-S025; HB-S007.
- **Result and classification:** ISSUE (minor). FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (a) fails (the fields and the option have no code); for the three settings of the officer (b) fails, because they are not wired for a scheduled run (the time gate of the briefing is by its own text a stub, and nothing uses its answer; the rule for the evening report is called in a simulated run only). Not given.
- **Severity or impact:** minor: a change of these values changes nothing, which the texts do not say.
- **Owner:** A16.
- **Cross-reference:** DG-P09; JR-01 (`market_day_only`); SD-37 (the options that work).
- **Rama:** not needed.

##### SD-11 — The pre-flight starts two scheduled jobs again by another route than the declared line: with the `python` of the search path instead of the declared interpreter (ISSUE)
- **Area and flow:** `scripts/preflight/checks/broker.py` L101-111 (repairs of `auto_refresh_token` and `refresh_instruments`) beside CRON L52 and the line of `refresh_instruments`.
- **Issue category:** consistency across components; failure handling (examined: flow and state).
- **Intended behaviour and source:** the crontab "is generated from this file" (IS-170), with one prefix for folder, environment and interpreter, which FIX-189 calls necessary (IS-175, IS-194); a job is edited in the registry (IS-001). The repairs are meant: "Every fix is idempotent + has a timeout (default 30s)", "a stray slow fix finishing late is harmless" (IS-156). HISTORICAL. No source says that the two routes should be equal.
- **Actual code path:** broker checks L101-111; `scripts/preflight/autofix.py` L45, L89-109; GEN L42-53.
- **Actual behaviour and effective value:** FACT: the repair starts `python` from the search path, with a limit of 120 seconds of its own and a wait of 30 seconds; after 30 seconds the repair counts as failed while the program goes on (DG-S061; for the token A04 TT-05). When cron starts the phase, the crontab sets no search path, and whether a program named `python` exists there, and which one, is UNKNOWN / NOT ESTABLISHED; when the trading process starts it, its unit names the project's interpreter first. Folder and `.env` are the same on both routes. The run writes the job's normal heartbeat (JR-14).
- **Evidence:** DG-S060, DG-S061; HB-S037.
- **Result and classification:** ISSUE, with an UNKNOWN part (the interpreter). FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (b) fails (whether the name resolves depends on the machine), and (c) is not established (that it does not resolve there is not shown). Not given.
- **Severity or impact:** the repair is the only second attempt of the day for the token (JR-10); if the name does not resolve under cron, there is none.
- **Owner:** A20 (the repair); A04, A05 (the two programs); A16 (the declared line).
- **Cross-reference:** DG-P08; A04 TT-05 (kept: the time limits and the `python` of the search path for the token repair; new here are the instrument refresh and the comparison with the declared line), TT-48; A05 XC-02 (folder and environment), IN-05, IN-10; A04 CL-13 (all kept); JR-10, JR-14.
- **Rama:** not needed.

##### SD-12 — `daily_report` was retired in the registry, but the evening run of the system manager still expects its file and warns every trading day (ISSUE)
- **Area and flow:** the retirement of a job (REG L530-555) and the check of its product (`scripts/system_manager.py` L391-407).
- **Issue category:** consistency across components; flow and state (a step of the retirement left out).
- **Intended behaviour and source:** the cut-over runbook: when `daily_report` is retired, set `enabled: false`, take it out of the officer's list and "remove the daily_report.xlsx _check(...) line in scripts/system_manager.py" (IS-203); the script's own comment says that the check is removed when the report is retired (DG-S007); after the retirement a job that no longer runs "cannot be reported MISSED" (IS-011). HISTORICAL; every source on the retirement agrees.
- **Actual code path:** `scripts/system_manager.py` L391-394, L404-407, L1349; REG L542-555.
- **Actual behaviour and effective value:** FACT: the runbook's first two steps were made (the second is the officer's list `_PENDING_REDESIGN_JOBS`, OFF L65, which is empty), the third was not: the line is still there at the baseline. INTERPRETATION: by the code, every evening run therefore holds at least one warning about a missing file and ends with 2 or more, unless someone ran the module by hand that day. No reader of A16 receives that code (JR-05), so the effect is a standing warning in the evening message.
- **Evidence:** DG-S006, DG-S007.
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (a) fails (no mechanism ties the check to the registry; the step was a manual one), and (d) fails too: by its own text the check gives a WARNING also for a report that is rightly missing (`scripts/system_manager.py` L386-388). Not given.
- **Severity or impact:** not minor: a warning that is always there hides a true one, for example a missing trade review.
- **Owner:** A15 (the script); A16 (the retirement of a job).
- **Cross-reference:** DG-P11; SD-04; A04 CG-13 (what the report computes, kept); A15 (later topic).
- **Rama:** not needed.

##### SD-13 — Texts in the code name schedules, runs and jobs that the registry does not hold (ISSUE (minor))
- **Area and flow:** heads and comments of programs and of the schema that name a time or a run.
- **Issue category:** intended against actual (documentation against code; IC-05).
- **Intended behaviour and source:** the texts themselves: "Run by cron at 16:15 IST" (`scripts/reconcile_pnl.py`, IS-144), "Runs daily at 08:00 IST Mon-Fri" (the token refresh, IS-140), a crontab line "0 10 UTC" (`wal_checkpoint`, IS-141), "0 16 * * 1-5" (the metrics summary, IS-142), 16:35 (the log review, IS-145), "after the Cron Officer EOD at 18:30" (the system manager, IS-143). HISTORICAL.
- **Actual code path:** REG and CRON (DG section 6); `core/schema.sql` L1417, L1582-1584; `core/state_store.py` L3136-3138; `core/daily_stats.py` L7; `scripts/premarket_healthcheck.py` L3-9, L26-28; `ops/control_tower/size_logger.py` L16.
- **Actual behaviour and effective value:** FACT: `reconcile_pnl.py` has no schedule; the token refresh is declared at 08:15, the metrics summary at 16:16, the log review at 16:20; the checkpoint is declared at 16:00 Indian time, not at 10:00 of a machine on UTC (A03 Z-16); the system manager runs before the officer's evening report, not after it; the retired report still stands as a run at 16:05 in its own head, in the comment of `daily_trade_review` (REG L556-560) and in `core/config_loader.py` L70; a script named as the filler of `daily_symbol_stats` does not exist; the schema names control tower runs at 17:00 and on Sunday, the registry 17:05 on weekdays; the predecessor of the pre-flight prints a crontab line for itself (DG-S076). The comment of `strategy_registry_officer` in REG still names the tracked file as the one that the job writes (IS-014; A02 T-19).
- **Evidence:** DG-S073, DG-S076; SI-S042 (n), (o).
- **Result and classification:** ISSUE (minor). FACT; HISTORICAL. KNOWN DEFECT: not considered (texts only).
- **Severity or impact:** minor; a reader who trusts the head of a file looks for a run at the wrong time.
- **Owner:** the owners of the files (A03, A04, A07, A12, A15, A20); A16 (REG).
- **Cross-reference:** DG-P11; IC-05; A03 Z-16, Q-22, H-16; A04 TT-01; A05 FB-06; A07 SL-19; A02 T-19; A12 EJ-01 (all kept); CW-19 (the officer's own texts).
- **Rama:** not needed.

##### SD-14 — The operator documents give other jobs, times, numbers of lines, tables and ways to install than the baseline (ISSUE (minor))
- **Area and flow:** the guides and runbooks that speak about scheduled jobs.
- **Issue category:** intended against actual (documentation conflicts IC-01, IC-05, IC-06, IC-07, IC-08).
- **Intended behaviour and source:** install by hand (IS-171, IS-207, IS-209) against "must NEVER be manually edited", "post-receive auto-installs" (IS-181, IS-201); "expect 20+ lines" (IS-213), 43 and 44 lines (IS-185, IS-198); a daily review at 16:00 or 16:05 and the Excel report at 16:05 (IS-184, IS-211, IS-212, IS-260); the token refresh at 08:00 and a "Premarket healthcheck" at 08:30 (IS-208, IS-210); heartbeats in the table `system_events` (IS-214, IS-269); the four lines of a private tool in the committed crontab (IS-152) or in the live crontab only (IS-188, IS-206). HISTORICAL.
- **Actual code path:** REG, CRON (46 lines); POST L28-41; `core/schema.sql` L1014-1025; `core/state_store.py` L3305-3325.
- **Actual behaviour and effective value:** FACT: at the baseline 46 lines are generated, none for a daily review or the Excel report; heartbeats stand in `cron_heartbeat` only, so the check of `docs/RUNBOOK.md` L127-131 finds nothing on a day when all is well; neither REG nor CRON holds a line of the private tool. HISTORICAL: the committed crontab held the four lines from 23-Jun to 04-Aug-2026 (commits `9513b0d` and `71f331b`). INTERPRETATION: with the hook armed, each push replaces the whole crontab of that user, so lines that stood only there could not survive a push; a later record says that they were removed (IS-216).
- **Evidence:** DG-S028, DG-S045, DG-S047; SI-S042, SI-S050.
- **Result and classification:** ISSUE (minor: documents; the code follows the registry). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT: not considered (documents, no mechanism).
- **Severity or impact:** minor for the running system; an operator who follows the runbook looks in the wrong table and for jobs that do not exist.
- **Owner:** no topic (index rule 11; synthesis item S3 collects the operator documents); A16 (the facts).
- **Cross-reference:** IC-01, IC-05 to IC-08; A05 IR-12; SD-13, SD-33.
- **Rama:** not needed.

##### SD-15 — What was installed on the machine is not established: the crontab in force, the three hooks, the watchdog's units (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the installation as a runtime fact.
- **Issue category:** none; the answer needs evidence from the machine.
- **Intended behaviour and source:** the hook installs on every push (IS-124); the comparison before a push and the watchdog are installed by hand, if at all (IS-121, IS-127, IS-205); live equals committed equals generated (IS-185, IS-249). HISTORICAL.
- **Actual code path:** none in the repository; the routes are SD-06, SD-07, SD-33.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED. HISTORICAL pointers: equality recorded several times from 23-Jun to 06-Aug-2026; on 05-Jul-2026 only the post-receive hook was present and the watchdog's timer active; on 01-Aug-2026 the same hook equal to its file and the guard before the push "UNARMED" (IS-334); on 29-Aug-2026 the machine still held the line of `daily_report` and lacked that of `output_retention`; the watchdog's timer seen to fire on 17-Aug-2026 (DG-S047). None is of the baseline's date.
- **Evidence:** DG-S045 to DG-S047, DG-U01; SI-S050; `docs/audit/audit_05jul2026.md` L179-180, L192; `docs/audit/integrity_audit_2026.md` L3088-3092.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED.
- **Severity or impact:** every statement of this AUDIT about a scheduled run is a statement about the declaration.
- **Owner:** A17 (the installation); A16 (the declaration).
- **Cross-reference:** DG-U01, SI-U01; A03 J-05; A17 (next topic).
- **Rama:** nothing is asked; a recollection of what was installed is not requested.
