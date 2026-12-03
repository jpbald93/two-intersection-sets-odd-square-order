#!/bin/bash
# usage: repro_run.sh LABEL WORKDIR CMD...
set -u
label="$1"; wd="$2"; shift 2
log="logs/${label}.log"
start=$(date +%s)
( cd "$wd" && /usr/bin/time -f 'WALL_SECONDS=%e MAXRSS_KB=%M' /tmp/paperA-venv/bin/python "$@" ) > "$log" 2>&1
st=$?
end=$(date +%s)
echo "EXIT_STATUS=$st" >> "$log"
echo "[$label] exit=$st elapsed=$((end-start))s log=$log"
