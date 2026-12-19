#!/usr/bin/env python3
"""engine-bisect.py - measure ONE document at every Nth engine commit, with a CLEAN build each step.

WHY THIS EXISTS
  pending.py's regression rows are documents that were better on 15 Nov and are worse now, and the
  only way to find which commit moved one is to build the engine at commits and measure it. The
  first bisect of this kind, on 19 Dec, was wrong at all eight steps it visited: `javac -d out`
  does not delete classes whose sources no longer exist, so rebuilding over an older build leaves
  two engines in one directory and every step measured the mixture (share5 10.44 at eight
  different commits, where a clean build of HEAD reads 28.55). This tool deletes `out/` per step.

USAGE
  python3 tools/p2w-bench/engine-bisect.py <doc> <good-sha> <step>          # every Nth commit
  LO=100 HI=121 python3 tools/p2w-bench/engine-bisect.py <doc> <sha> 4     # a window of the list

  The commit list is every commit touching app/src/main/java between <good-sha> and HEAD, oldest
  first. Only app/src/main/java is checked out per step, so tools/ and the corpus path stay at
  HEAD; `git checkout HEAD -- app/src/main/java` when the ladder is finished.

  This measures the LibreOffice leg (measure1.py -> p2w.measure_doc). A document that moves here
  still needs a Google page count before any change is called a fix: Google is the primary
  renderer and this is the secondary one.
"""
#!/usr/bin/env python3
"""Coarse ladder: measure share5 for one document at every Nth engine commit between a
good commit and HEAD, with a CLEAN build at each step (javac -d out leaves stale classes)."""
import os, re, subprocess, sys

ROOT = "/scratch/work/CS"
ENG = os.path.join(ROOT, "tools/engine-verify")
CP = "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar"
JAVAC = "/scratch/work/.p2w-jdk/jdk/bin/javac"
DOC, GOOD_SHA, STEP = sys.argv[1], sys.argv[2], int(sys.argv[3])
LO = int(os.environ.get("LO","0")); HI = int(os.environ.get("HI","0"))

def sh(cmd, cwd=ROOT):
    return subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True, timeout=280)

def subject(rev):
    return sh("git log -1 --format='%h %ad %s' --date=short " + rev).stdout.strip()

cs = list(reversed([l.strip() for l in sh("git log --format=%H " + GOOD_SHA +
                                         "..HEAD -- app/src/main/java").stdout.split() if l.strip()]))
print("commits:", len(cs), "step:", STEP, flush=True)
idx = list(range(LO, HI or len(cs), STEP)) + [len(cs) - 1]
seen = set()
for i in idx:
    if i in seen:
        continue
    seen.add(i)
    sha = cs[i]
    sh("git checkout %s -- app/src/main/java" % sha)
    sh("rm -rf out && mkdir -p out", cwd=ENG)
    subprocess.run([JAVAC, "-nowarn", "-d", "out"] +
                   sh("find stubs -name '*.java'", cwd=ENG).stdout.split(), cwd=ENG,
                   capture_output=True, text=True, timeout=280)
    b = subprocess.run([JAVAC, "-nowarn", "-cp", CP, "-d", "out"] +
                       sh("find ../../app/src/main/java -name '*.java'", cwd=ENG).stdout.split() +
                       ["ConvertAll.java", "ConvertOne.java"], cwd=ENG,
                       capture_output=True, text=True, timeout=280)
    if b.returncode != 0:
        print("i=%d %s BUILD FAILED" % (i, subject(sha)[:80]), flush=True)
        continue
    sh("rm -rf /scratch/work/measure1")
    r = sh("python3 tools/p2w-bench/measure1.py " + DOC)
    m = re.search(r"share5\s+([0-9.]+)\s+share10\s+([0-9.]+)\s+median\s+([0-9.]+)", r.stdout)
    print("i=%3d share5=%s %s" % (i, m.group(1) if m else "None", subject(sha)[:90]), flush=True)
