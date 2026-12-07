#!/usr/bin/env bash
# probe_at.sh <sha> <doc...> - build the engine as of <sha> and measure the given documents.
set -uo pipefail
cd /scratch/work/CS || exit 1
SHA="$1"; shift
git checkout "$SHA" -- app/src/main/java/com/kavopdf/app/engine tools/engine-verify/ConvertAll.java tools/engine-verify/ConvertOne.java || { echo "CHECKOUT FAILED $SHA"; exit 1; }
touch tools/engine-verify/out/ConvertAll.class.tmp 2>/dev/null; rm -f tools/engine-verify/out/ConvertAll.class.tmp
bash tools/p2w-bench/build-engine.sh 2>&1 | grep -E "engine built|unchanged|error|did not compile" | head -3
echo -n "AT $SHA  "
python3 tools/p2w-bench/measure1.py "$@" 2>/dev/null | sed 's/^/  /'
