#!/bin/bash
W=/home/user/a17/audit/au; L=/home/user/a17/legacy_check; N=/home/user/algocore_system
rm -f $W/is_rows/*; python3 -I -B $W/tools/mkis.py $W/is_src $W/is_rows $L $N; python3 -I -B $W/tools/chk_is.py $W/is_rows $L $N
