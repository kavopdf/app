#!/usr/bin/env bash
# fonts-fetch.sh - put the faces GOOGLE has on the pod, so the LibreOffice proxy models the right renderer.
#
# WHY THIS EXISTS
#
# The commit gate's docx leg is a LibreOffice ink score: share@5 is the share of the page's ink that
# lands more than 5 px from where the source PDF drew it. That score is only a model of Google if the
# pod has the same fonts Google has, and on 02 Dec it did not:
#
#     fc-list | grep -ci dejavu      -> 22      # LibreOffice has every DejaVu face
#     fc-list | grep -ci baskerville ->  0      # Google has Libre Baskerville; the pod had none
#
# The corpus's DejaVu documents are drawn in DejaVu. So today's .docx, which asks for "DejaVuSerif",
# rendered as a near-perfect match (313_power_of_attorney: share@5 = 0.11), and the same document
# renamed to "Libre Baskerville" fell back to a face that is not DejaVu at all and read 10.94.
# Measured on the rename, on the same engine, same corpus:
#
#     pod without Libre Baskerville   9 documents worse, worst +11.25
#     pod with    Libre Baskerville   27 documents worse, worst  +1.22
#
# The proxy inflated the penalty by an order of magnitude, and nothing in the pipeline records which
# fonts a table was measured under. A face-substitution change is the one class of change that score
# cannot judge when the inventory is wrong.
#
# READ THIS BEFORE RUNNING IT: THIS CHANGES THE BASELINE.
#
# Installing a face changes every future render of every document that declares it, so the committed
# table stops reproducing on a fresh pod and regress.py reports regressions on an engine nobody touched.
# The safe order is therefore:
#
#     bash tools/p2w-bench/fonts-fetch.sh
#     P2W_ENGINE_SRC=<tree> python3 benchmarks/p2w.py --budget 240     # repeat until 213/213
#     python3 tools/p2w-bench/rank.py && python3 tools/p2w-bench/regress.py --stamp --only docx
#
# and commit the font script, the re-measure and the table TOGETHER. That is why this is NOT called from
# pod-prep.sh: it is a prerequisite of a re-measure, not of a pod.
#
# Idempotent: a face already installed is skipped. Nothing is overwritten and nothing is deleted.
set -euo pipefail

DEST="${HOME}/.fonts"
BASE="https://raw.githubusercontent.com/google/fonts/main/ofl/librebaskerville"
mkdir -p "$DEST"

fetch() {  # fetch <remote-name> <local-name>
  local url="$BASE/$1" out="$DEST/$2"
  if [ -s "$out" ]; then echo "  $2 : already installed"; return 0; fi
  if curl -fsSL --max-time 120 -o "$out.part" "$url"; then
    mv "$out.part" "$out"; echo "  $2 : fetched"
  else
    rm -f "$out.part"
    echo "  $2 : FETCH FAILED - $url" >&2; return 1
  fi
}

echo "== fonts: Libre Baskerville (the face Google substitutes nothing for, and Docs has) =="
fetch "LibreBaskerville%5Bwght%5D.ttf"        "LibreBaskerville.ttf"        || exit 1
fetch "LibreBaskerville-Italic%5Bwght%5D.ttf" "LibreBaskerville-Italic.ttf" || exit 1

fc-cache -f >/dev/null 2>&1 || true
n=$(fc-list 2>/dev/null | grep -ci baskerville || true)
echo "  fc-list: $n face(s) named Libre Baskerville"
if [ "$n" -eq 0 ]; then
  echo "  FAILED - fontconfig does not see the face; the proxy is still not modelling Google" >&2
  exit 1
fi
echo "  ok - now re-measure the corpus on the engine in the tree before committing anything"
