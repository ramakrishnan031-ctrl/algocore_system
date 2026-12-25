Five steps lie between an event and a person, and they are kept apart here: (1) a program hands a message over; (2) a provider accepts it, the Telegram interface with the answer 200 or the mail server at the end of its dialogue; (3) the watcher changes the name of the file; (4) the message arrives on the device or in the mailbox; (5) a person reads it. The table says what each word of the system proves (FACT, by reading; the places were read again for this AUDIT).

| Word or mark | When the program sets it | What it proves | What it does not prove; record |
|---|---|---|---|
| `send()` came back | after a sending, a refusal, a sending that was given up, or at once with the switch off | step 1 | anything about the message |
| `success` in the result | at least one target answered 200 (TN L526, L560, L587); also with the switch off (L379) | step 2, when the list of targets is not empty | nothing about the alert file (DV-04); with an empty list nothing was sent (DV-02) |
| `delivered` in the line `alert_send` | at least one target answered 200 (TN L426-427) | step 2 | steps 4 and 5 |
| `delivered` in the line `alert_send_caller` | `success` was true (DEL L119-124) | step 2, but not with the switch off | DV-02 |
| `failed` in both lines | no target answered 200, or an error came out of the call | that nobody confirmed step 2 | that the message did not go out: after a time limit the interface may have taken it, and the next try sends it again (note below) |
| the file name `.delivered` and the watcher's lines with this word | the mail server took the message, or the notifier reported success (AW L427-431, L589-594, L641-644) | steps 2 and 3; with the switch off step 3 only (DV-02) | steps 4 and 5, although an audit of 01-Aug-2026 takes the mark for the arrival in the mailbox (IS-319) |
| the file name `.failed` | the watcher gave up, or the file could not be read | step 3 | that no mail went out (WT-04, WT-05) |
| `ACCEPTED_BY_PROVIDER`, `BOTH_ACCEPTED` in the square-off notices | the function came back without an error (MSN L386-387, L352-354) | step 1 | step 2, although the word says so (DV-01) |
| `email_fallback.sent` | the mail server took the message and the closing command (TN L838-844) | step 2 | steps 4 and 5 |
| "sent" in the text of a caller | the line after the call was reached | step 1 | step 2 (NC-04) |
| SUCCESS in the heartbeat of a job | the job ended without an error | nothing about its alert | whether an alert went out or arrived, as a text of July 2026 says itself (IS-312); A16 CW-06, A16 JR-05 (kept) |
| the canary's and the officer's good word on the ways | the Telegram service knows the token; for the canary also: the mail server takes the sign-in | that step 2 is possible as far as the sign-in goes | that the target can be reached (TE-03) |

Nothing in the baseline proves step 4 or step 5, and nothing asks for them (NS-S019). No program repeats or raises an alert because nobody has answered, and no text was found that wants it. In the control tower (A15) a person can mark a finding, which then is not reported again; the mark belongs to the finding and is no receipt of a message (CS-S065).

Note on a time limit (INTERPRETATION, from the code and the way of such requests; NS-S020): when the interface takes a message but its answer comes after 5 seconds, the notifier counts a failure and tries again (TN L706-713), so the same message can appear twice. No source speaks of the case, and it is not counted.
