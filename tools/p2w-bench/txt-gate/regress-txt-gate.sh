#!/usr/bin/env bash
# regress-txt-gate.sh - the gate a change to TxtWriter must pass.
#
# Builds the engine in the tree, converts the whole corpus with it, measures the five
# quantities the gate compares (row integrity, t02, t13, t08, cells pushed right) and
# diffs them against a recorded baseline. Exit 0 = no document got worse; exit 1 = at
# least one did, or a document could not be measured.
#
# USAGE
#   bash regress-txt-gate.sh                       # measure against the shipped baseline
#   bash regress-txt-gate.sh --baseline my.json    # against another baseline
#   bash regress-txt-gate.sh --jobs 2 --out /scratch/work/gate-run
#   bash regress-txt-gate.sh --baseline b.json --baseline-from-txt /scratch/work/base/txt
#         # re-record the baseline from .txt files already on disk (no conversion)
#
# WHAT IT COSTS on a 2-core pod: JDK+corpus fetch once (~40 s warm), engine build 36 s,
# conversion 3 x ~85 s, measurement 65 s, comparison 1 s. About 5 minutes cold.
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
# THE DEFAULT PATH WAS A GUESS AND IT WAS WRONG FOR EVERY CALLER.
#
# It said /scratch/work/repo. Measured 06 Dec: no clone lives there - the fixer's prompt clones to
# /scratch/work/CS and this session's clone is at /scratch/work/RG - so the gate died on
# "jdk-fetch.sh: No such file or directory / no JDK - cannot build" before it measured anything, and
# a gate that cannot start reads exactly like a gate that refused. The fixer's own 15:00 report had
# to work around it.
#
# This file sits at <repo>/tools/p2w-bench/txt-gate/, so the repo root is three levels up and does
# not need to be guessed at all. REPO still overrides, for a checkout somewhere else.
REPO="${REPO:-$(cd "$HERE/../../.." && pwd)}"
BENCH="$REPO/tools/p2w-bench"
# gate_metrics.py reads $P2W_BENCH; give it the tree this script already resolved, so the two
# halves of the gate cannot disagree about where the bench directory is.
export P2W_BENCH="$BENCH"
CORPUS="/scratch/work/p2w/corpus"
BASELINE="$HERE/baseline.json"
OUT="/scratch/work/gate-run"
JOBS=2
FROM_TXT=""
while [ $# -gt 0 ]; do
  case "$1" in
    --baseline) BASELINE="$2"; shift 2 ;;
    --baseline-from-txt) FROM_TXT="$2"; shift 2 ;;
    --out) OUT="$2"; shift 2 ;;
    --jobs) JOBS="$2"; shift 2 ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
done
mkdir -p "$OUT"

# ---- the inputs ------------------------------------------------------------
bash "$BENCH/jdk-fetch.sh" >/dev/null || { echo "no JDK - cannot build" >&2; exit 1; }
export PATH=/scratch/work/.p2w-jdk/jdk/bin:$PATH
bash "$BENCH/corpus-fetch.sh" >/dev/null || { echo "corpus incomplete - do not measure" >&2; exit 1; }
n=$(ls "$CORPUS"/*.pdf 2>/dev/null | wc -l)
[ "$n" -ge 244 ] || { echo "corpus has $n PDFs, expected 244 - do not measure" >&2; exit 1; }

# ---- the engine ------------------------------------------------------------
bash "$BENCH/build-engine.sh" || { echo "engine did not build - nothing to measure" >&2; exit 1; }

# ---- convert (chunked: one JVM for the whole corpus exceeds a 300 s call) ---
TXT="$OUT/txt"
mkdir -p "$TXT"
if [ -n "$FROM_TXT" ]; then
  TXT="$FROM_TXT"
  echo "== using the .txt already on disk: $TXT"
else
  rm -rf "$OUT/chunks"; mkdir -p "$OUT/chunks/c1" "$OUT/chunks/c2" "$OUT/chunks/c3"
  i=0
  for f in "$CORPUS"/*.pdf; do i=$((i+1)); ln -s "$f" "$OUT/chunks/c$(( (i % 3) + 1 ))/"; done
  cd "$REPO/tools/engine-verify" || exit 1
  CP="out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar"
  for c in c1 c2 c3; do
    echo "== converting $c"
    java -Dp2w.noDocx=true -cp "$CP" ConvertAll "$OUT/chunks/$c" "$TXT" | tail -1 || exit 1
  done
  got=$(ls "$TXT"/*.txt 2>/dev/null | wc -l)
  [ "$got" -ge 244 ] || { echo "only $got .txt produced - do not compare a partial run" >&2; exit 1; }
fi

# ---- measure ---------------------------------------------------------------
python3 "$HERE/gate_metrics.py" --pdf "$CORPUS" --txt "$TXT" \
        --out "$OUT/run.json" --jobs "$JOBS" || exit 1

# ---- compare ---------------------------------------------------------------
python3 "$HERE/gate_compare.py" --baseline "$BASELINE" --run "$OUT/run.json" \
        --out "$OUT/report.json"
rc=$?
echo
if [ "$rc" = "0" ]; then
  echo "GATE PASSED - no document got worse in rows, t02, t13, t08 or pushed cells."
else
  echo "GATE FAILED - see $OUT/report.json for the rows and cells that changed."
fi
exit "$rc"
