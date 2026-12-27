| What was counted or compared | Result | Used in |
|---|---|---|
| Log calls of the trading program that name a trade, a signal or an order, against the filter of the trades file | 473 calls; 266 carry one of the three fields, 207 do not, 39 of these CRITICAL | LG-01 |
| Debug calls whose message is a bare name and whose values stand in added fields only | 12 | LG-02 |
| Words of severity in the project, and names of added context fields against the names that the logging library reserves | 29 declarations with four words; 60 names, none reserved | LG-33 |
| The list of covered files against the files that the fingerprint covers | 110 names, equal | EV-34 |
| The parts that MAIN builds against the list of expected parts | 70 entries; three newer parts missing, and two older ones; for one more the contract gives a reason | TL-01 |
| Names that report themselves against the entries with a counter | 43 and 43, equal | TL-30 |
| Names of the heartbeats of the audited programs against the registry | equal for five programs; one differs; two programs leave none | XU-30 |
