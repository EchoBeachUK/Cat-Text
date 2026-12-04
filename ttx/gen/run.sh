#!/bin/bash
# usage: run.sh PAGE FRAMES "extra keys" "shots" prefix
cd ~/ttx/build
P=$1; d1=${P:0:1}; d2=${P:1:1}; d3=${P:2:1}
KEYS="~:20-23,$d1:40-43,$d2:46-49,$d3:52-55"
[ -n "$3" ] && KEYS="$KEYS,$3"
~/tools/harness catfax.sna 0 $2 "$KEYS" "$4" $5 $6
