What goes out for one event at the committed settings, when every variable is set and every way works (FACT, by reading; CM-S001, CM-S007, CM-S011, CM-S040):

| Event | E-mail of the notifier's own route | Telegram | Alert file, and by it a mail of the watcher | When Telegram fails |
|---|---|---|---|---|
| a job ends as FAILED and is critical, or its criticality cannot be read | no; a notifier of `from_env` has no such route (A02 K-15) | CRITICAL | yes | the watcher's mail remains |
| a job ends as FAILED and is not critical | no | ERROR | no | a line in the failed-alerts log |
| a critical job ends as SUCCESS | no | INFO | no | nothing |
| a self-test of the square-off notices, at each start and at 15:01 | yes, first; its text calls it critical (JN-02) | INFO | no | that mail remains |
| a critical state of the MIS square-off | yes, first (JN-02) | CRITICAL | yes | one more mail by the notifier's own route |

A coverage observation without a result: one critical state of the square-off so brings a Telegram message and two e-mails, and a third e-mail when Telegram fails (CM-S040). The texts want two channels with two results (IS-134, IS-261) and speak of "no third channel" (IS-130); that the second channel brings mails of its own is said nowhere. Elsewhere the project avoids a second mail for one event (IS-087, IS-197, IS-211). For these notices no source asks for it.

Two points on the job alerts belong to other topics and are not counted here. That a job which found differences ends as FAILED, and so as a CRITICAL alert, is held by A12 EJ-02 and A16 JR-05 (CM-S005, CM-S006; a text of the old project wants such findings in a status field, IS-279). That a job can end as SUCCESS with a bad functional status (IS-216, IS-280), and then gives no alert by this way, follows from the policy as it is written (JN-30; the rule that every job has both a status of its run and one of its result is held by A16 JR-06); that the officer, whom the texts name as the reader of that status, does not show it is A16's CW-01, and of the ten jobs two write such a status: the canary, which sends a message of its own, and `generate_screened_csv`, which sends none (CM-S008; `scripts/monitoring_canary.py` L341; `scripts/generate_screened_stocks_csv.py` L348-352). Seven of the nine jobs that the list calls critical do not use this way at all: A16 SD-09 (CM-S012).
