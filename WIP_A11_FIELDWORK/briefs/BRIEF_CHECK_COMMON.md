# A11 CHECKER — TASK BRIEF (read briefs/BRIEF_COMMON.md first; it governs security, boundaries and saving)

You check one writer's STUDY draft statement by statement against the baseline code and the records. You do not edit
the draft. You receive the part allocation (the writer's brief), the common brief, the code, the records and the
writer's draft; you do not receive Claude's conclusions. Your verdicts govern the assembly.

1. Read the writer's brief (briefs/BRIEF_<part>.md) and the whole draft before checking. Record the draft's SHA-256
   when you start.
2. For EVERY statement (<part>-S001 to the last), open the cited lines at the baseline and record one verdict:
   CONFIRMED / CORRECTED (give the correct fact, label and file:line) / NOT SUPPORTED (say what the evidence shows) /
   OUT OF SCOPE (breaches a boundary of the common brief, section 3: say which). Check the label too: a runtime claim
   without surviving evidence must be UNKNOWN / NOT ESTABLISHED, and an interpretation must not be labelled FACT.
3. References taken from A10 (D-52): every statement that cites an A10 lead, and every fact that matches an A10
   statement, is verified by you against the code, never against A10's text.
4. Completeness: list everything in the writer's scope that the draft missed (functions, branches, exceptions, writes
   and their predicates, locks, configuration keys, routes), each with file:line, as numbered MISSED items <part>-M01,
   <part>-M02 ...
5. Inherited items and M1 records: for each one allocated to the part, check that the ID exists and belongs to the
   stated topic, that the owner, classification, status and treatment are unchanged and nothing is reclassified, and
   that the A11-side facts cited are right.
6. The writer's open points (listed in your part's checker brief): give a verdict on each.
7. Output: /home/user/a11_fieldwork/<part>/A11_<part>_CHECK.md with: a header (the draft file, its SHA-256 at the start,
   the IST time); section A, the verdict table (statement | verdict | note); section B, the MISSED items; section C,
   the inherited-item and M1 check; section D, the writer's open points; section E, the summary counts. FIRST ACTION:
   create the skeleton and back it up. Then save, log and back up after every 25 statements and at least every 15
   minutes.
