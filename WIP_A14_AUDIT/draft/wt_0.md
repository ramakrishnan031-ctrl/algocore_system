What ends a pass and what holds up other files (FACT, by reading; the places were read again for this AUDIT; column 1 follows SW-S040 and adds the text of another kind):

| Case | Up to three files waiting (single mails) | More than three (digest) | Way by Telegram | Holds up the other files |
|---|---|---|---|---|
| The file cannot be read or is not JSON | set aside as `.failed` with its reason (AW L536-544) | the same | set aside before; a file that goes bad in between is left for the next pass (L395-399) | no |
| JSON, but no object; or a context that is no object; or a body that is not a text | error in the mail thread, leaves the pass at L641 | leaves at L562 or L568 | leaves at L400 or L423 | yes, all of them, until the file is gone |
| HTML without a plain text | the same, on purpose (L198-204) | not checked: title and first line go out | not checked: title and body go out | yes, but only while at most three files wait |
| The variable of the password is empty | leaves at L641 (WT-01) | leaves at L582 | not needed in the pause after refusals | yes |
| A file whose mail was taken cannot be renamed | leaves at L642; its mail goes out again at each new start | taken for a mail error and counted for every file; the files not yet renamed go out again in the next pass | the file stays, the others go on (L428-433) | single mails: yes; digest: until the renaming works |
| The marker cannot be removed, or the counters cannot be written | leaves at L715 or L719, after the sending | the same | the counters: the same | the files not sent in this pass (A03 G-57 for the counters) |
| The folder cannot be listed, or a file disappears while the list is made | leaves at L510, L705 or L718 | the same | the same | yes, while it lasts |
| The files of the counters or of the sign-in state hold JSON that is no object | leaves at L354, or at the first use of a counter | the same | the same | yes |
| 1,025 refused sign-ins in a row (by the pauses written in the code at least three weeks without a success) | leaves at L521, at each start with a waiting file | the same | not reached | yes |

"Leaves" means: no clause of the pass, of the loop or of the main function catches it (AW L762-773, L812-835); the program ends with code 1, the service starts it again after 10 seconds, and after five starts within 300 seconds the unit stays in the state `failed` (AWU L6-10, L32-33). So one bad file can block all other alerts: always when its content is no object, and for an HTML file without a plain text exactly when at most three files wait.
