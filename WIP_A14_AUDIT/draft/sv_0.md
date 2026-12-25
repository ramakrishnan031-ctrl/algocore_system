What each way does in each state of its channel, at the committed settings (FACT, by reading; the places were read again for this AUDIT). A message is called lost when its text is kept nowhere and no second try follows; the audit line of the trading program keeps the first 120 characters of the title (TN L435). The own mail is the notifier's own way by mail, which only the trading program's notifier has.

| Way | Switch off | A variable is missing | Not reachable (refused connection, time limit, 5xx, 429) | Refused by the other side (another 4xx, sign-in) | One of several targets fails |
|---|---|---|---|---|---|
| `send()`, CRITICAL, trading program | nothing; the answer is success (SV-04) | channel: the alert file is written, no target is tried, no failed-alerts line, no own mail; the answer is failure. Token: the program does not start (A01 C12) | the alert file first; then up to 8 seconds; a failed-alerts line; the own mail, when its three variables are set (OW-02) | the same without the wait, and the reason in an ERROR line | success, a failed-alerts line, no own mail (SV-37) |
| `send()`, ERROR, trading program | the same | the text is lost (DV-06) | a failed-alerts line | the same, and the reason in an ERROR line | success and a failed-alerts line |
| `send()`, INFO, WARNING and every other word, trading program | the same | lost | lost (SV-31) | lost; the reason in an ERROR line | success |
| `send()` of the factory's notifier (the scripts and the watcher) | the same | there is no notifier, so nothing at all happens, for a CRITICAL too (JN-01) | as above, by the step; no own mail (A02 K-15) | as above | it has one target only |
| alert file that a program writes itself (16 calls) | written at 13 calls; at three not, because they take the notifier's answer for a delivery (DV-02) | written | written | written | – |
| mail of the watcher | goes out; it has no switch (NS-S071) | the watcher breaks off (WT-01) | five passes, then `.failed` (WT-03) | sign-in: the way by Telegram, a pause and the marker (WT-31); any other refusal: as in the column before | the settings name one recipient; with more, the library's answer about the others is not read (AW L297, L584) |
| the watcher's way by Telegram | the files become `.delivered`, nothing is sent (DV-02) | the files stay | the files stay, without a count and without a limit | the same | it has one target only |
| square-off notice, mail half | goes out (SV-04) | recorded as accepted (DV-01) | recorded as `TIMEOUT` after 5 seconds, or as accepted when the function comes back earlier (DV-01) | recorded as accepted (DV-01) | it has one recipient only |
| square-off notice, Telegram half | recorded as accepted (DV-01) | recorded as accepted (DV-01); for a critical state the alert file is written | as the mail half; for a critical state the alert file is written | recorded as accepted (DV-01); for a critical state the alert file is written | recorded as accepted, because `send()` reports success |
| message at a start on a holiday (A01), "Silent on failure" (IS-196) | goes out (A01 C10e) | nothing, no line | nothing, no line | nothing, no line | it has one target only |

What each way makes of the word of severity (FACT, by reading):

| Way | Word that it reads | A word that it does not know, or none | Held by |
|---|---|---|---|
| `send()` | the argument, compared letter by letter with `CRITICAL` and `ERROR` | goes to the weakest step, with INFO and WARNING | SV-30, SV-02 |
| single mail of the watcher | `context.severity` of the file, printed as it stands | none: CRITICAL | SV-03, SV-38 |
| digest of the watcher | the same for each file; the subject and the first line always say CRITICAL | none: CRITICAL | SV-03, WT-06 |
| the watcher's way by Telegram | the same, compared with four words | CRITICAL for both cases | SV-01 |
| square-off notices | none: the subject decides, INFO for a self-test and CRITICAL for the rest; the text of the mail always says critical | – | JN-02, DV-33 |
| job alerts | the status of the job and its criticality | no alert for an unknown status; CRITICAL for a failure whose criticality cannot be read | JN-30, JN-31 |

The alert files that a program writes itself are a separate way (ChatGPT's review of the STUDY, 25-Dec-2026): they do not pass `send()`, so its four steps, its switch, its limit of time, its failed-alerts line and its audit line do not apply to them (CS-S070, CS-S072).
