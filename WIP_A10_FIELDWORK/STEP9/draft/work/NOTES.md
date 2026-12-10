# Drafter working notes (resume aid)
- HEAD verified 0899107697e614d3838b1e6ec6f341b0ef15ebbb at 21:07 IST.
- AUDIT read so far: header, 1.1-1.10, 2.1-2.5, 3, 4.2-4.3, 9, 10, 11, 12, 13, 14, 15.1-15.4.
- AUDIT key counts (sec 14): 204 items; 94 IDs; ISSUE 40 (AE16 AS13 AL9 AX2); UNKNOWN 5 (AE-15, AS-13, AS-14, AL-10, AX-03); MATCH 47 (AE15 AS15 AL10 AX7); not counted 2 (AS-21 pointer, AS-32 RO); KD given 1 (AS-08 (i) provisional); considered not given 24 (AE9 AS8 AL5 AX2), 1 contested (AE-16). minor 14, latent 21.
- Candidate check: sec 2.2 AE-01 "(ISSUE, with MATCH parts)" vs sec 11.1 "ISSUE (minor), with MATCH parts" -> check record result field.
- AE-16 and AE-36 headlines in 11.1 contain "(latent; ...)" while sec 14 and CD-11 say no severity word.
- Avoid writing "AGREED in part" anywhere (brief).
- Run python with -I -B (no __pycache__; scanner fails on .pyc).
- Step 9 checks C1-C10 written (21:20 IST). D1 = OIR question wording (A10-03/04/06/07); D2 = AL-M02 not in registers. R1-R8 points.
- NEXT: the record, section by section. Generate verbatim lists (considerations, questions, IDs) by script from registers.
