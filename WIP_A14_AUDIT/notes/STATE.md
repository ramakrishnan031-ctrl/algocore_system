# A14 AUDIT (M3): state of the work (read first to resume)

- Started 25-Dec-2026 07:46 IST after ChatGPT's PUSH VERIFIED of the STUDY commit (8c7fcaa0) and its AUDIT direction (priorities A to G). Alone, no helpers, effort max.
- Baseline 970aabf3c78d777d9d34549e021f7c8e756c7bdb (D-21, D-74). The direction names it with a slip (970aabf3c78d1caf...), no valid object; the approved one stays.
- Records: SV (severity and routing, A), DV (results and delivery state, B), WT (watcher, C), OW (order and waiting, D), NC (calls that cannot send, E), JN (jobs and MIS notices), TE (traces, readers, texts, F).
- Files: is_src (intent rows, source form), is_rows (with line numbers, made by tools/mkis.py), ic (conflicts between sources), draft (records), tpl (templates and tables), out (built documents).
- Commands: python3 -I tools/mkis.py is_src is_rows LEGACY NEWREPO; python3 -I tools/chk_is.py is_rows LEGACY NEWREPO; bash tools/ckpt.sh "message".
- State: the sources in the programs, settings, locked decisions, build instruction and commit messages are read; IS rows in work.
