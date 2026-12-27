#!/bin/bash
# cread.sh FILE [START END]: the masking reader with narrow line numbers and without blank lines
python3 -I /home/user/a19/WIP_A19/study/tools/mread.py "$@" | sed -E 's/^ *([0-9]+)  /\1 /' | grep -vE '^[0-9]+ *$'
