#!/usr/bin/env bash
# Build the PDF engine for a measurement run - and nothing else.
#
# Two things were wrong with how a run built this.
#
# 1. It called tools/verify-engine.sh, which downloads the libraries and then runs the
#    whole 39-check behavioural suite. That suite measures the engine; a measurement run
#    measures the corpus. It is minutes of the run's budget spent on a question that is
#    not being asked.
#
# 2. verify-engine.sh puts the libraries in tools/engine-verify/libs/, but the brief then
#    pointed javac at /scratch/work/libs/ - an absolute path outside the clone that only
#    exists if someone built them by hand in that sandbox. /scratch/work does not survive
#    a sandbox being recycled, so on a fresh pod the compile failed, there was nothing to
#    convert, and the run ended without committing anything.
#
# Everything here is inside the clone, so a fresh clone is a working build. javac is
# fetched from Adoptium if the image does not have one - the same download the JDK came
# from when this was worked out by hand.
set -euo pipefail
HERE_SELF="$(cd "$(dirname "$0")" && pwd)"
P2W_ROOT="$(cd "$HERE_SELF/../.." && pwd)"
tr() { python3 "$HERE_SELF/trace.py" >/dev/null 2>&1; python3 -c "
import sys; sys.path.insert(0,'$HERE_SELF')
try:
    from trace import note
    note('build-engine', '''$1''')
except Exception:
    pass
" 2>/dev/null || true; }
tr "started"
cd "$(dirname "$0")/../engine-verify"

# /tmp on this image is 64 MB and already full - a JDK is 180 MB, so it goes on /scratch.
JDK_DIR=/scratch/work/.p2w-jdk
if ! command -v javac >/dev/null 2>&1; then
  echo "== no javac on this image, fetching a JDK ==" >&2
  # ONE DOWNLOADER, NOT TWO. This block used to be a copy of jdk-fetch.sh's download - same single
  # adoptium URL, same blind `tar xzf`. On 24 Dec 2026 adoptium served an HTML "temporarily
  # offline" page, curl exited 0, and this block's tar died with "Error is not recoverable", which
  # the pre-push gate reported as "build-engine.sh failed (2)" and refused every push with. A run
  # could not even claim its slot. jdk-fetch.sh now tries three verified sources and rejects a
  # non-tar download; calling it here means the fallback reaches this path too, and there is one
  # place to fix the next time a mirror moves.
  bash "$HERE_SELF/jdk-fetch.sh" || {
    echo "no JDK could be fetched - the engine cannot be built" >&2
    exit 1
  }
  export JAVA_HOME="$JDK_DIR/jdk"
  export PATH="$JAVA_HOME/bin:$PATH"
fi
command -v javac >/dev/null 2>&1 || { echo "still no javac - cannot build" >&2; exit 1; }

if [ ! -f libs/aar/classes.jar ]; then
  echo "== fetching PDFBox-Android and its dependencies ==" >&2
  mkdir -p libs
  curl -sSL -o libs/pdfbox.aar https://repo1.maven.org/maven2/com/tom-roush/pdfbox-android/2.0.27.0/pdfbox-android-2.0.27.0.aar
  curl -sSL -o libs/bcprov.jar https://repo1.maven.org/maven2/org/bouncycastle/bcprov-jdk15to18/1.72/bcprov-jdk15to18-1.72.jar
  curl -sSL -o libs/bcpkix.jar https://repo1.maven.org/maven2/org/bouncycastle/bcpkix-jdk15to18/1.72/bcpkix-jdk15to18-1.72.jar
  curl -sSL -o libs/bcutil.jar https://repo1.maven.org/maven2/org/bouncycastle/bcutil-jdk15to18/1.72/bcutil-jdk15to18-1.72.jar
  rm -rf libs/aar && mkdir -p libs/aar
  ( cd libs/aar && unzip -oq ../pdfbox.aar )
fi

echo "== compiling stubs, engine and ConvertAll ==" >&2
mkdir -p out
# MEASURED, 16 Nov: a full compile of this engine is 42-46 s. It is NOT the reason an
# attempt costs seventeen minutes - the 09:12 fixer report put that on the scipy ladder
# (soffice on a 4088-run form exceeded the 290 s call limit twice) and that is fixed in
# p2w.py. javac recompiles every file it is handed regardless of -d, so removing the
# `rm -rf out` below bought nothing measurable; what it does buy is not deleting a
# directory we are about to rewrite. Keep the wipe out, but do not pretend it is the win.
#
# The real saving available here is skipping the compile when no source is newer than the
# newest class file - a run that rebuilds to prove the tree is unchanged should not spend
# 45 s doing it.
# THE CLASSES ARE JUDGED BY THE SOURCE THEY WERE COMPILED FROM, NOT BY A CLOCK.
#
# Measured 19 Dec 2026, this run, on a warm pod. The staleness test below was
# `find app/src/main/java -newer out/ConvertAll.class`, and a fresh clone stamps every
# source with the time it was checked out. So when a previous run on the same pod had left
# its ARM's classes in out/ a few minutes later than the clone, the sources read OLDER than
# the classes, the compile was skipped, and the corpus was converted by the previous arm's
# binary while `corpus-convert.py` wrote the stamp for THIS tree's source hash.
#
# The cost of that, measured this run with tools/p2w-bench/cache-vs-build.py --all:
# **57 of 244 cached .docx do not rebuild from this tree's source** - and the three
# documents STAGE A is stuck on are three of them. The store says
# 041122-Account_Opening_Form renders 12 Google pages; the bytes a clean build of HEAD emits
# (50ae43c7...) render **14**, and Prakashan_Print_Fidelity_Handbook 11 where a clean build
# renders **19**. Every page-count arm judged against that control was judged against a
# document this tree does not produce.
#
# So the decision is a content fingerprint of the engine sources, written beside the classes
# after a successful compile. Same fingerprint -> nothing to do. Different, or missing ->
# compile, whatever the mtimes say. `corpus-convert.py` now calls this script instead of
# keeping its own mtime copy of the same question (see ensure_engine_built there).
_fp_sources() {
  # HERE_SELF and P2W_ROOT are ABSOLUTE and were captured before this script cd'd into
  # tools/engine-verify. `dirname "$0"` is relative and resolves against the NEW cwd, so a
  # fingerprint built from it hashes nothing and the gate silently never matches.
  {
    ( cd "$P2W_ROOT" && find app/src/main/java -name '*.java' -print0 | sort -z | xargs -0 sha256sum )
    ( cd "$P2W_ROOT/tools/engine-verify" && sha256sum ConvertAll.java ConvertOne.java )
    ( cd "$P2W_ROOT/tools/engine-verify" && find stubs -name '*.java' -print0 | sort -z | xargs -0 sha256sum )
  } 2>/dev/null | sha256sum | cut -d' ' -f1
}
FP="$(_fp_sources)"
[ -n "$FP" ] || { echo "could not fingerprint the engine sources - refusing to guess" >&2; exit 1; }
FP_FILE=out/.engine-src.fp
if [ -f out/ConvertAll.class ] && [ -f out/ConvertOne.class ] && [ -f "$FP_FILE" ] \
   && [ "$(cat "$FP_FILE" 2>/dev/null)" = "$FP" ]; then
  echo "engine unchanged (source fingerprint $FP) - skipping compile" >&2
  tr "engine unchanged, compile skipped"
  exit 0
fi
if [ -f "$FP_FILE" ] && [ "$(cat "$FP_FILE" 2>/dev/null)" != "$FP" ]; then
  echo "engine source fingerprint moved since the classes were built - recompiling" >&2
fi
_t0=$(date +%s)
javac -nowarn -d out $(find stubs -name '*.java')
# libs/aar/assets is NOT optional. pdfbox-android ships the 14 Standard-14 AFM metric
# files in the AAR's assets/ directory, not in classes.jar (classes.jar contains zero
# .afm entries - they are Android assets by design). Standard14Fonts.loadMetrics()
# falls back to PDType1Font.class.getResourceAsStream("/com/tom_roush/pdfbox/resources/
# afm/<name>.afm") on a plain JVM, so with assets off the classpath every PDType1Font
# dies with "resource 'com/tom_roush/pdfbox/resources/afm/Times-Roman.afm' not found".
# That is what made TestPdfToWord unrunnable: an asset-bootstrap bug, not engine code.
CP="out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar"
javac -nowarn -cp "$CP" -d out $(find ../../app/src/main/java/com/kavopdf/app/engine -name '*.java')
javac -nowarn -cp "$CP" -d out ConvertAll.java ConvertOne.java

test -f out/ConvertAll.class || { echo "ConvertAll did not compile" >&2; exit 1; }
test -f out/ConvertOne.class || { echo "ConvertOne did not compile" >&2; exit 1; }
printf '%s' "$FP" > "$FP_FILE"
echo "engine built - ConvertAll ready ($(( $(date +%s) - _t0 ))s)" >&2
tr "engine built in $(( $(date +%s) - _t0 ))s"
