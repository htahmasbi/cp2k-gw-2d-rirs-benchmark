#!/bin/bash
set -euo pipefail

LOCAL_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
REMOTE_ROOT="/bigdata/casus/fwuk/tahmas41/gw_benchmark_2d_20261201"
SSH_OPTS=(-o BatchMode=yes -o RemoteCommand=none)

while IFS=$'\t' read -r case_id material basis method ri rs nk source dir; do
  if [[ "$case_id" == "case_id" || -z "$case_id" ]]; then
    continue
  fi

  if ! ssh "${SSH_OPTS[@]}" rosi "grep -q 'PROGRAM ENDED AT' '$REMOTE_ROOT/$case_id/run.out'"; then
    echo "SKIP not finished: $case_id"
    continue
  fi

  mkdir -p "$LOCAL_ROOT/results/$case_id"
  scp -o BatchMode=yes "rosi:$REMOTE_ROOT/$case_id/run.out" "$LOCAL_ROOT/results/$case_id/run.out"

  if ssh "${SSH_OPTS[@]}" rosi "test -f '$REMOTE_ROOT/$case_id/bandstructure_SCF_and_G0W0'"; then
    scp -o BatchMode=yes "rosi:$REMOTE_ROOT/$case_id/bandstructure_SCF_and_G0W0" "$LOCAL_ROOT/results/$case_id/bandstructure_SCF_and_G0W0"
  fi
done < "$LOCAL_ROOT/metadata/manifest.tsv"
