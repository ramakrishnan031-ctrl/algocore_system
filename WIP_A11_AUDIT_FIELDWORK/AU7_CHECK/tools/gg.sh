#!/bin/bash
# git grep in the legacy clone with the four D-07 exclusions always appended.
# Usage: gg.sh [git grep options and pattern] [-- paths...]
cd /home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot || exit 1
has=0; for a in "$@"; do [ "$a" = "--" ] && has=1; done
if [ $has = 1 ]; then
  exec git grep "$@" ':(exclude)config/accounts.csv' ':(exclude,glob)**/.env*' ':(exclude,glob)**/*.local.yaml' ':(exclude,glob)**/*token*.json'
else
  exec git grep "$@" -- ':(exclude)config/accounts.csv' ':(exclude,glob)**/.env*' ':(exclude,glob)**/*.local.yaml' ':(exclude,glob)**/*token*.json'
fi
