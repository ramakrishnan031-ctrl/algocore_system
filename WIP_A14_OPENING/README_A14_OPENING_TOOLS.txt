A14 opening tools (24-Dec-2026). Work folder: any folder with tools/ inside; algocore clone at /home/user/algocore_system (paths are fixed in make.sh).
bash tools/make.sh 2026-12-24        builds the 3-file change, exact diff, scan, rehearsal, vars.sh, built/
make_inherited.py CLONE OUT HH:MM    the inherited list (uses rows.py, owntext.py, final_c.py; their folder is fixed inside: /home/user/a14/open/tools)
make_request.py DIR HH:MM DATE       the review request
commit_and_push_opening.sh / post_push_verify_opening.sh   for the commit after ChatGPT's PASS and Rama's approval (arguments: see headers and make.sh)
For a new topic: owntext.py CLONE TOPIC and rows.py CLONE give correct counts; a16/opening/tools/inherited.py misses the A09, A10 rows and some IDs.
make_inherited_rev1.py CLONE OUTDIR HH:MM / make_request_rev1.py DIR HH:MM   Revision 1 (24-Dec): the complete list in 5 parts under 11,500 characters, and its request
