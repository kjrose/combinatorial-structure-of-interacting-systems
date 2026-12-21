#!/bin/sh
# EXP-017: recheck in fresh output and scratch directories; never overwrite the archived run.
# sh run_audit.sh lr_wiod_niot_final.csv wiot_cur.parquet wiot_pyp.parquet
set -eu
[ "$#" -eq 3 ] || { echo "Usage: $0 niot.csv wiot_cur.parquet wiot_pyp.parquet" >&2; exit 2; }
N=$(realpath "$1"); W=$(realpath "$2"); WP=$(realpath "$3")
HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(git -C "$HERE" rev-parse --show-toplevel)
BASE=695f29f5971139a64908dd109830a1515ac8baac
git -C "$ROOT" cat-file -e "$BASE^{commit}" || { echo "Fetch the protocol-parent commit $BASE first." >&2; exit 2; }
# EXP017_WORK designates a parent directory only; never delete the parent.
WORK_PARENT=${EXP017_WORK:-${TMPDIR:-/tmp}}
[ -d "$WORK_PARENT" ] || { echo "EXP017_WORK must be an existing parent directory" >&2; exit 2; }
WORK=$(mktemp -d "$WORK_PARENT/exp017.XXXXXXXX")
WORK=$(realpath "$WORK")
trap 'rm -rf -- "$WORK"' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
if [ -n "${EXP017_OUT:-}" ]; then
  mkdir "$EXP017_OUT" || { echo "EXP017_OUT must name a new directory; refusing to overwrite" >&2; exit 2; }
  OUT=$(realpath "$EXP017_OUT")
else
  OUT=$(mktemp -d "$HERE/out/recheck.XXXXXXXX")
fi
printf 'Recheck output: %s\n' "$OUT"
printf '%s\n' "$BASE" > "$OUT/baseline_commit.txt"
sha256sum "$N" "$W" "$WP" > "$OUT/input_sha256.txt"
python3 - <<'PY' > "$OUT/software_versions.txt"
import platform, importlib.metadata
print("Python", platform.python_version())
for package in ("numpy", "pandas", "statsmodels", "scipy", "matplotlib", "pyarrow"):
    print(package, importlib.metadata.version(package))
PY
# A is the frozen archived baseline, not an independent computational rerun.
mkdir "$WORK/A" "$WORK/B" "$WORK/S"
git -C "$ROOT" archive -o "$WORK/baseline.tar" "$BASE" experiments
tar -xf "$WORK/baseline.tar" -C "$WORK/A"
cp -r "$WORK/A/experiments" "$WORK/B/experiments"
cp -r "$WORK/A/experiments" "$WORK/S/experiments"
for v in B S; do
  for e in EXP-003-information-indices-real-tables EXP-004-ami-and-growth EXP-006-return-probability-decomposition EXP-007-irreversibility-and-hierarchy; do
    rm -rf -- "$WORK/$v/experiments/$e/out"; mkdir "$WORK/$v/experiments/$e/out"
  done
done
python3 "$HERE/build_inputs.py" "$N" "$WORK/A/experiments" "$WORK/B/experiments" "$WORK/S/experiments" "$OUT"
NE="$OUT/work/lr_wiod_niot_eligible.csv"; HM="$OUT/history_national_masked.csv"
cp "$HERE/out/audit_patches.diff" "$OUT/audit_patches.diff"
( cd "$WORK/S/experiments" && patch -p1 < "$OUT/audit_patches.diff" )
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
python3 "$HERE/world_clipping.py" "$W" "$WP" "$OUT"
for v in B S; do for e in EXP-003-information-indices-real-tables EXP-004-ami-and-growth EXP-006-return-probability-decomposition EXP-007-irreversibility-and-hierarchy; do
  mkdir -p "$OUT/runs/$v/$e"; cp "$WORK/$v/experiments/$e/out/"*.csv "$WORK/$v/experiments/$e/out/"*.txt "$OUT/runs/$v/$e/"; rm -f "$OUT/runs/$v/$e/real_va_growth.csv"
done; done
python3 "$HERE/claims.py" "$OUT"
python3 "$HERE/test_exp017.py" --out "$OUT" --baseline "$WORK/A/experiments" --diagnostics
# Keep a machine-readable comparison of every rerun artifact against the frozen archived run.
python3 - "$HERE/out/runs" "$OUT/runs" "$OUT" <<'PYCOMPARE'
import csv, hashlib, pathlib, sys
a, b, out = map(pathlib.Path, sys.argv[1:])
keys = sorted({p.relative_to(a) for p in a.rglob('*') if p.is_file()} |
              {p.relative_to(b) for p in b.rglob('*') if p.is_file()})
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else ''
with (out/'recheck_artifact_comparison.csv').open('w', newline='') as f:
    w = csv.writer(f); w.writerow(['path','archived_sha256','recheck_sha256','byte_identical'])
    for k in keys:
        x, y = digest(a/k), digest(b/k)
        w.writerow([str(k),x,y,bool(x and x==y)])
print('Archive comparison written; inspect any differences before sign-off.')
PYCOMPARE
printf 'Recheck complete: %s\n' "$OUT"
