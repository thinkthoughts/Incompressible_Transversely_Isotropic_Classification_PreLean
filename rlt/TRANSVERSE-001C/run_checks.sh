#!/bin/sh
# run_checks.sh PYTHON LAWS44_TSV [OUTPUT_DIR]   Reruns every check. PYTHON needs SymPy 1.14.0. About one minute.
set -u
here=$(cd "$(dirname "$0")" && pwd); py=$1; laws=$2; out=${3:-$here/results}; mkdir -p "$out"; bad=0
for s in i1_rank i1_laws i3_sphere i3_extra i2_restriction i2_search; do
  if [ $s = i1_rank ]; then "$py" -B "$here/checks/$s.py" "$laws" > "$out/$s.txt" 2>&1; else "$py" -B "$here/checks/$s.py" > "$out/$s.txt" 2>&1; fi
  c=$?; [ $c = 0 ] || bad=1; echo "$s exit $c: $(tail -1 "$out/$s.txt")"
done
exit $bad
