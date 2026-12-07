#!/bin/bash
# Copy run.out of every finished case from ROSI. Bandstructure files stay on ROSI
# (REMOTE_ROOT/<case>/bandstructure_*) to keep the repository small.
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

done < "$LOCAL_ROOT/metadata/manifest.tsv"
