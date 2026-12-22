#!/bin/bash
# print line ranges: p.sh FILE a b [a b]...
f=$1; shift
while [ $# -gt 1 ]; do awk -v a=$1 -v b=$2 'NR>=a && NR<=b{printf "%d\t%s\n",NR,$0}' "$f"; echo "---- $f"; shift 2; done
