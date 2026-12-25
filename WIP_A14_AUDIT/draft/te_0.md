The places where a text in A14's files or settings and the program differ (FACT, both sides read again). "Held by" names the record on the behaviour; "–" means that the difference is in the text only. The table is the evidence of TE-04.

| No. | Place | What the text says | What the program does | Held by |
|---|---|---|---|---|
| 1 | TN L12-13 | the constructor has eight arguments | it has fifteen (TN L196-212) | – |
| 2 | TN L20 | after a 5xx answer or a time limit pauses of 0.5 and 1 second | the same pause each time, 2 seconds at the committed settings; the text of the function says that the old ladder was replaced (TN L660-661, L712, L742) | OW-32 |
| 3 | TN L26 | four sources of imports | `core/logger.py` as well, for its JSON class (TN L47) | TE-31 |
| 4 | CRT L15-16 | an alert file has eight fields | up to four more for a caller's own subject and HTML text (CRT L108-114) | SV-34 |
| 5 | CRT L22 | the file "never reads/modifies existing files" | four of its functions list, read and rename them (CRT L135-199), as the next lines of the same text say (L23-29) | WT-33 |
| 6 | DEL L32-35 | "PHASE 0 CONVERTS TWO SITES ONLY" | seven places use the recorder (NS-S062) | NC-02 |
| 7 | DEL L43-45 | the same three words as in the notifier's own line | the notifier has a fourth, `suppressed_disabled` (TN L379-381) | DV-02, DV-30 |
| 8 | AW L6-7, L12-14 | started by a timer, "not daemon", with three options | the service starts a loop; there are two more options, `--loop` and `--interval` (AW L782-786; AWU L24-25) | WT-30 |
| 9 | AW L22-23 | the subject holds the name of the machine and the process number; the mail is plain text | the subject holds a label of the account, or it is the caller's own; a report goes out with HTML (AW L186-225) | SV-34 |
| 10 | AW L25 | one log file with a fixed name | the date of the start stands in the name (AW L472) | A03 G-04, A03 Z-08 |
| 11 | AW L26, L275, L495, L757-760 | code 2 after a refused sign-in | a pass always gives 0 (AW L720-724), so the branch at L764-766 is never reached | WT-31, WT-36 |
| 12 | AW L27 | three sources of imports | also `alerts/delivery.py`, `core/time_authority.py`, `core/account_registry.py` and, when it is needed, the notifier (AW L61, L69-70, L381) | WT-35 |
| 13 | MSN L7-8, L63-70, L327-328 | four critical states, "The orchestrator states F exists to carry" (IS-131) | MIS gives seven words at ten places, and MSN passes on every one (CM-S024) | – |
| 14 | MSN L31-35, L217, L377-378 | 15:05, 15:07, 15:12 and a budget of 120 seconds | at the committed settings 15:01, 15:03 and 15:09, and 180 seconds from the second pass to the end (SYC L59, L90-91) | JN-33, OW-04 |
| 15 | SYC L425-429 | the notifier's own way by mail is "INERT IN PRODUCTION" | it works as soon as its three variables are set; a later commit says that they were (IS-263) | TE-04 (IC-10) |
| 16 | TN L666-668; SYC L406-408 | giving up a send "costs no alert", "never a warning" | an INFO or a WARNING that is given up is lost | SV-31 (IC-13) |
| 17 | CFL L1102 | the failed-alerts log is for the step ERROR | also for CRITICAL (TN L508-517) | SV-33 (IC-15) |

Not in the table are texts that say what the program should do and does not do: they are the sources of other records (CFL L936-938 and AW L292-294 in WT-01, AW L378-379 in DV-02, TN L19 in OW-03; CRA L7-8 in A02 K-15 and AW L441-442 in A16 CW-01, both kept). Two programs of other topics describe the way of their alert file as if Telegram always belonged to it ("alert-watcher → email + Telegram", `scripts/reconstruct_excursions.py` L387; "Telegram sentinel", `scripts/forward_shadow_record.py` L271); what such a file does stands in NC-32. That is noted for A15 and A18 and not counted.
