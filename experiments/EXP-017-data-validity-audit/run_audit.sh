#!/bin/sh
# EXP-017: reproduce the audit.  sh run_audit.sh path/to/lr_wiod_niot_final.csv path/to/wiot_cur.parquet path/to/wiot_pyp.parquet
# Makes three copies of the experiments tree in a temporary directory: A (original), B (eligible sample), S (repair sensitivity).
set -e
N=$(realpath "$1"); W=$(realpath "$2"); WP=$(realpath "$3"); HERE=$(cd "$(dirname "$0")" && pwd); EXP=$(dirname "$HERE"); WORK="${EXP017_WORK:-$(mktemp -d)}"   # outside the repository, so the copy cannot contain itself
rm -rf "$WORK"; mkdir -p "$WORK"
for v in A B S; do mkdir -p "$WORK/$v"; cp -r "$EXP" "$WORK/$v/experiments"; rm -rf "$WORK/$v/experiments/EXP-017-data-validity-audit"; done
python3 "$HERE/build_inputs.py" "$N" "$WORK/A/experiments" "$WORK/B/experiments" "$WORK/S/experiments" "$HERE/out"
NE="$HERE/out/work/lr_wiod_niot_eligible.csv"; HM="$HERE/out/history_national_masked.csv"
# S: the only code change (protocol section 6), recorded in out/audit_patches.diff
( cd "$WORK/S/experiments" && patch -p1 < "$HERE/out/audit_patches.diff" )
cd "$WORK/B/experiments"
( cd EXP-003-information-indices-real-tables && python3 exp003.py "$NE" "$W" out && cp out/history_national.csv out/history_national_eligible_only.csv && cp "$HM" out/history_national.csv )
( cd EXP-004-ami-and-growth && python3 exp004.py "$W" "$WP" out )
( cd EXP-006-return-probability-decomposition && python3 exp006.py "$NE" "$W" out )
( cd EXP-007-irreversibility-and-hierarchy && python3 exp007.py "$NE" "$W" out )
cd "$WORK/S/experiments"
( cd EXP-003-information-indices-real-tables && python3 exp003.py "$N" "$W" out )
( cd EXP-004-ami-and-growth && python3 exp004.py "$W" "$WP" out )
( cd EXP-006-return-probability-decomposition && python3 exp006.py "$N" "$W" out )
( cd EXP-007-irreversibility-and-hierarchy && python3 exp007.py "$N" "$W" out )
python3 "$HERE/world_clipping.py" "$W" "$WP" "$HERE/out"
for v in B S; do for e in EXP-003-information-indices-real-tables EXP-004-ami-and-growth EXP-006-return-probability-decomposition EXP-007-irreversibility-and-hierarchy; do
  mkdir -p "$HERE/out/runs/$v/$e"; cp "$WORK/$v/experiments/$e/out/"*.csv "$WORK/$v/experiments/$e/out/"*.txt "$HERE/out/runs/$v/$e/"; rm -f "$HERE/out/runs/$v/$e/real_va_growth.csv"; done; done
python3 "$HERE/claims.py" "$HERE/out"
