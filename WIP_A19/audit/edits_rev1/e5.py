import sys; sys.path.insert(0,'/home/user/a19/WIP_A19/audit/edits_rev1')
from lib import F
f=F('asm/places.txt')
f.r("test_invariant.py | documented contradiction: the STUDY counted 72 tests without a check (FI-S013, point A19-P007), this AUDIT 41 (note M-04); 12 of the 31 tests on which the two counts differ stand here (UN-01); no fault found",
 "test_invariant.py | documented contradiction: the STUDY counted 72 tests without a check (FI-S013, point A19-P007), this AUDIT 41 (note M-04); 12 of the 72 stand here and had to be read to say which count is right: 11 do check, one does not (L634, one of the 41 of UN-01)")
f.r("the test at L162 is one of the 31 on which the two counts differ, and had to be read to say which count is right (UN-01); no fault found",
 "the test at L162 is one of the 72 and had to be read to say which count is right: it holds no check and stays among the 41 of UN-01")
f.r("and had to be read to say which count is right (UN-01); no fault found","and had to be read to say which count is right (UN-01): it does check",4)
f.save()
