#!/usr/bin/env bash
# usage: L.sh path a b  -- print baseline lines a..b of a legacy file (static read only)
git -C /home/claude/ramakrishnan031-ctrl/trading-system-prod-snapshot show "970aabf:$1" | sed -n "$2,$3p" | nl -ba -v "$2" | cut -c1-170
