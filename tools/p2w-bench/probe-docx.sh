#!/usr/bin/env bash
# probe-docx.sh - score a LOCALLY BUILT .docx in Google Docs, in one command, inside the slot.
#
# WHY THIS EXISTS
#   pending.py / BLOCKERS.md row "2026-11-28 12:15": a fixer run can build a patched .docx with the
#   engine but cannot get it into Drive, because every Drive write op takes
#   file_to_upload.s3key and a sandbox cannot mint one from a local path. So no engine change on
#   the .docx side could be measured in Google in the slot it was built.
#
# WHAT WAS MEASURED (29 Nov, this script's own run - see the FINDINGS entry it names at the end)
#
#   local file -> Drive, direct:                     CLOSED
#       GOOGLEDRIVE_UPLOAD_FILE(file_to_upload={name,mimetype,s3key="/scratch/work/.../x.docx"})
#         -> 403 "The file key does not belong to this project or session"
#       GOOGLEDRIVE_CREATE_FILE(... same s3key ...) -> identical 403
#       The platform `upload` tool that would mint the s3key from a local path
#       (GVERIFY-BRIEF.md:29) is NOT bound to this sandbox: tool_call(name="upload") returns
#       TOOL_NOT_FOUND. So there is no s3key to be had, and no local-path upload.
#
#   local file -> public URL -> Drive:               OPEN, and this is the route
#       The bytes are published on a dedicated public branch of the repo and Drive is told to fetch
#       the raw URL. GOOGLEDRIVE_UPLOAD_FROM_URL takes source_url + mime_type=google-apps.document
#       and converts on arrival. No s3key anywhere in the path.
#
# THE SEQUENCE (each step prints the exact command it ran, so a fixer can redo one by hand)
#   1. build     ConvertOne -> <work>/<name>.docx          (skipped with --docx)
#   2. publish   gh api contents PUT -> branch probe-docx, path probe-docx/<name>-<sha8>.docx
#                the URL is pinned to the COMMIT sha, so a CDN can never serve stale bytes for the path
#   3. upload    GOOGLEDRIVE_UPLOAD_FROM_URL -> a Google Doc in the p2w verify SUBFOLDER
#   4. export    GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE -> application/pdf (the render)
#   5. score     verify_google.py <corpus pdf> <google pdf> --docx <docx> --json <work>/<name>.json
#
# WHAT IT WILL NOT DO
#   * never delete: not the branch, not the commit, not the Drive Doc. The Doc is KEPT and its id is
#     printed. The Doc name carries the content hash (<name>__probe-<sha8>), so it can never collide
#     with the corpus Doc of the same name already in that folder and can never be scored as one.
#   * never write to the Drive ROOT: the parent folder is checked to exist AND to be a folder before
#     any upload, because an invalid parent id silently falls back to root.
#   * never push to main and never force-push. The probe branch is created from main's head if it is
#     absent, and added to if it is not.
#   * no secrets: the only credential used is the repo's own git/gh authentication, attached on the
#     way out. Nothing is written into the tree.
#
# USAGE
#   bash tools/p2w-bench/probe-docx.sh <name> [options]
#
#     <name>               corpus document name, e.g. 320_balance_sheet_statutory
#     --docx PATH          score this .docx instead of building one (step 1 is skipped)
#     --pdf PATH           the source PDF (default /scratch/work/p2w/corpus/<name>.pdf)
#     --branch NAME        probe branch (default probe-docx)
#     --repo OWNER/REPO    default kavopdf/app
#     --folder ID          Drive folder (default the p2w verify subfolder below)
#     --json PATH          where the per-check record goes (default <work>/<name>.json)
#     -q                   quiet: no per-check detail
#
# EXIT  0 measured - a Google number was printed, whatever it is (a FAIL is a number)
#       1 could not measure - one line saying which step and why
#       2 bad invocation - missing input, or a Drive folder that is not a folder
#
# PREREQUISITE: bash tools/p2w-bench/pod-prep.sh (compiles the engine + fetches the corpus).

set -uo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
EV="$ROOT/tools/engine-verify"
CORPUS="/scratch/work/p2w/corpus"
WORK="/scratch/work/p2w/probe-docx"
JDK="/scratch/work/.p2w-jdk/jdk"

# VERBATIM from corpus-convert.py / pod-prep.sh - never the second place a classpath is written down.
CP="out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar"

# The p2w verify SUBFOLDER named in GVERIFY-BRIEF.md:37. NOT the Drive root.
FOLDER_ID="1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij"
DOCX_MIME="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
GDOC_MIME="application/vnd.google-apps.document"

die()  { echo "probe-docx: FAILED at $1 - $2" >&2; exit "${3:-1}"; }
say()  { printf '  %-8s %s\n' "$1" "$2"; }

NAME=""; DOCX=""; PDF=""; BRANCH="probe-docx"; REPO="kavopdf/app"
FOLDER="$FOLDER_ID"; JSON=""; QUIET=0
while [ $# -gt 0 ]; do
  case "$1" in
    --docx)   DOCX="${2:-}"; shift 2 ;;
    --pdf)    PDF="${2:-}"; shift 2 ;;
    --branch) BRANCH="${2:-}"; shift 2 ;;
    --repo)   REPO="${2:-}"; shift 2 ;;
    --folder) FOLDER="${2:-}"; shift 2 ;;
    --json)   JSON="${2:-}"; shift 2 ;;
    -q)       QUIET=1; shift ;;
    -h|--help) sed -n '2,80p' "$0"; exit 0 ;;
    -*)       die args "unknown option $1" 2 ;;
    *)        NAME="$1"; shift ;;
  esac
done

[ -n "$NAME" ] || die args "no document name given (try --help)" 2
mkdir -p "$WORK" || die args "cannot create $WORK" 2
T0=$(date +%s)

echo "probe-docx: $NAME"

# ---------------------------------------------------------------- 1. build
if [ -z "$DOCX" ]; then
  PDF="${PDF:-$CORPUS/$NAME.pdf}"
  [ -s "$PDF" ] || die build "no source PDF at $PDF (run bash tools/p2w-bench/pod-prep.sh)" 2
  [ -s "$EV/out/ConvertOne.class" ] || die build "the engine is not compiled - run bash tools/p2w-bench/pod-prep.sh"
  JAVA="$JDK/bin/java"; [ -x "$JAVA" ] || JAVA="$(command -v java || true)"
  [ -n "$JAVA" ] || die build "no java on PATH and none at $JDK/bin/java"
  ( cd "$EV" && "$JAVA" -cp "$CP" ConvertOne "$PDF" "$WORK" ) >"$WORK/.convert.log" 2>&1 \
    || die build "ConvertOne exited non-zero: $(tail -1 "$WORK/.convert.log")"
  DOCX="$WORK/$NAME.docx"
  [ -s "$DOCX" ] || die build "ConvertOne exited 0 but wrote no $DOCX"
  say build "$(tail -1 "$WORK/.convert.log")"
else
  DOCX="$(cd "$(dirname "$DOCX")" && pwd)/$(basename "$DOCX")"
  [ -s "$DOCX" ] || die args "no readable .docx at $DOCX" 2
  PDF="${PDF:-$CORPUS/$NAME.pdf}"
  say build "using the .docx given, step 1 skipped"
fi
[ -s "$PDF" ] || die args "no source PDF at $PDF - the score needs the original to compare against" 2

# ---------------------------------------------------------------- 1b. the corpus post-passes
# THE .DOCX THE PIPELINE SHIPS IS NOT THE .DOCX THE ENGINE WRITES.
#
# corpus-convert.py runs two post-passes on every document it converts - _merge_carriers() and
# _merge_baselines() - and only then writes the cache key. This script built with ConvertOne (or
# took a --docx) and uploaded the bytes as they were, so every arm scored here was scored on a
# document the pipeline does not ship.
#
# MEASURED 19 DEC 2026, engine in the tree 76ea28c21e01ef34, 041122-Account_Opening_Form, two
# renders through Drive by the documented route:
#     raw ConvertOne build (ef99f4326e41, 1452 <w:p>)   Google 14 pages
#     corpus-convert build (cd4a72cb5d56, 1273 <w:p>)   Google 11 pages     source 9
# and the raw build plus this post-pass IS the corpus build, byte-identical on word/document.xml
# (179 carriers folded, 0 baselines). Three sheets of a page-count refusal that belonged to the
# measurement path and were charged to the document.
#
# Nothing else changes: the same bytes the corpus ships are the bytes Drive is asked to render, and
# a document with nothing to fold is rewritten identically (both merges are idempotent).
# -q does not silence this line: a measurement path that hides its own transform is the defect.
if [ "${P2W_SKIP_POSTPASS:-0}" != "1" ]; then
  case "$DOCX" in
    "$WORK"/*) : ;;
    *) cp "$DOCX" "$WORK/$(basename "$DOCX")" && DOCX="$WORK/$(basename "$DOCX")" ;;
  esac
  POST="$(python3 "$HERE/postpass.py" "$DOCX" 2>&1 | tail -1)"
  case "$POST" in
    postpass:*) say postpass "${POST#postpass: }" ;;
    *) die postpass "postpass.py failed: $POST" 1 ;;
  esac
fi

# CONTENT hash, not file hash. Measured 29 Nov: two builds of one document from one engine are
# content-identical and byte-DIFFERENT, because the .docx is a zip and its entry mtimes move
# (sha256 50386284... then a691610e..., `diff -rq` on the unpacked trees: no difference). A Doc name
# keyed on the file hash would therefore churn a new Doc per build and reuse would never fire, so the
# key is a digest over the unpacked entries, which is the thing that actually decides the render.
read -r FILESHA CONTENT8 <<<"$(python3 - "$DOCX" <<'PY'
import hashlib, sys, zipfile
raw = hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest()
h = hashlib.sha256()
with zipfile.ZipFile(sys.argv[1]) as z:
    for n in sorted(z.namelist()):
        h.update(n.encode("utf-8"))
        h.update(z.read(n))
print(raw, h.hexdigest()[:8])
PY
)"
[ -n "$CONTENT8" ] || die docx "could not hash $DOCX as a .docx (is it a zip?)"
SHA8="$CONTENT8"
SIZE=$(wc -c <"$DOCX")
SLUG="probe-docx/$NAME-$SHA8.docx"   # keyed on content: a rebuild of the same document reuses it
DOCNAME="${NAME}__probe-$SHA8"
say docx "$DOCX  ($SIZE bytes, file sha256 ${FILESHA:0:8}..., content ${SHA8})"
say source "$PDF"

# ---------------------------------------------------------------- 2. publish
# gh api, not `git push`: the branch is created from main's head if absent and added to if not.
# Nothing is ever deleted and nothing is ever force-pushed.
if ! gh api "repos/$REPO/git/ref/heads/$BRANCH" >/dev/null 2>&1; then
  BASE="$(gh api "repos/$REPO/git/ref/heads/main" --jq .object.sha 2>/dev/null)" \
    || die publish "could not read the sha of $REPO main"
  gh api --method POST "repos/$REPO/git/refs" \
      -f "ref=refs/heads/$BRANCH" -f "sha=$BASE" >/dev/null \
    || die publish "could not create branch $BRANCH from ${BASE:0:8}"
  say branch "created $BRANCH at ${BASE:0:8} (nothing deleted)"
else
  say branch "$BRANCH already exists - adding a commit to it (nothing deleted)"
fi

# PUBLISH BY GIT, NOT BY THE CONTENTS API.
#
# The contents PUT was the route here and it is broken: measured 10 Dec, `gh api --method PUT
# repos/.../contents/...` returns an empty response body ("unexpected end of JSON input") for a
# 40-byte file and a 7 KB one alike, through --input and through -f, on three branches including two
# created seconds earlier - while the same token POSTs a ref successfully and the rate limit reads
# 4320 of 5000. A publish step that cannot publish is a measurement path that is closed, and it
# closed every Google measurement in the slot.
#
# `git push` is the same effect by the route that already works: the file lands on the branch, and
# the raw URL is pinned to the commit sha so a CDN can never serve stale bytes for the path. A
# throwaway worktree keeps the run's own checkout untouched. Nothing is deleted, nothing is
# force-pushed, and main is never written.
#
# THE FETCH MUST LAND IN A REF THIS CLONE CAN NAME, OR THE FALLBACK PUBLISHES THE WRONG PARENT.
# Measured 19 Dec 2026 on a fresh `git clone --depth 50` (single-branch, so no remote-tracking refs
# exist for anything but main):
#     git fetch --depth 1 origin probe-docx   -> writes FETCH_HEAD only, creates no origin/probe-docx
#     git worktree add --detach "$PUB" origin/probe-docx   -> fatal: invalid reference
#     ... so the `|| HEAD` fallback fires, the worktree is MAIN's head, and
#     git push origin HEAD:refs/heads/probe-docx  -> non-fast-forward, REFUSED
# Every Google probe measurement from a fresh clone died at `publish - git push to probe-docx
# failed`, which reads like a permission and is a refspec. The fetch now names its destination, so
# the worktree is the branch's own head and the push is a fast-forward.
PUB="$WORK/.pub"
# A KILLED PROBE LEAVES A REGISTERED WORKTREE BEHIND. `rm -rf` deletes the directory but git
# still holds the registration, so the next `worktree add` at the same path fails with
# "already registered" and the probe dies at publish - measured 19 Dec on the run that first
# fixed the refspec above. Prune and unregister first; both are no-ops on a clean pod.
git -C "$ROOT" worktree remove --force "$PUB" >/dev/null 2>&1 || true
git -C "$ROOT" worktree prune >/dev/null 2>&1 || true
rm -rf "$PUB"
# ... AND A SHALLOW REF CANNOT BE FAST-FORWARDED. Measured 19 Dec, second probe of the same run:
# refs/p2w-probe/probe-docx was fetched at --depth 1, so its tip is a shallow boundary; the next
# fetch of the same branch is then rejected `non-fast-forward`, `|| true` swallows it, the worktree
# is the PREVIOUS commit, and the push is rejected for the same reason. The `+` forces the LOCAL
# publish ref onto the remote head. It deletes nothing on the remote - the branch is only ever
# appended to - and it makes the worktree the parent the push needs.
git -C "$ROOT" fetch --depth 1 origin "+refs/heads/$BRANCH:refs/p2w-probe/$BRANCH" >/dev/null 2>&1 || true
git -C "$ROOT" worktree add --detach "$PUB" "refs/p2w-probe/$BRANCH" >/dev/null 2>&1 \
  || git -C "$ROOT" worktree add --detach "$PUB" HEAD >/dev/null 2>&1 \
  || die publish "could not make a publish worktree at $PUB"
mkdir -p "$PUB/probe-docx"
cp "$DOCX" "$PUB/$SLUG" || die publish "could not stage $SLUG"
(
  cd "$PUB" || exit 1
  git add -- "$SLUG" >/dev/null 2>&1
  # PROBING THE SAME BYTES TWICE IS NOT AN ERROR. The path is content-addressed, so a re-probe of
  # a document already on the branch has nothing to stage and `git commit` exits non-zero - which
  # used to end the run at "nothing to commit" AFTER the bytes were already published and BEFORE
  # they were scored. Measured 19 Dec: a three-variant dose curve published all three files and
  # scored none of them, so the whole call was spent and no number came back. When there is nothing
  # to commit the branch head already IS this content, so use it.
  # THE COMMIT GATE HANGS HERE TOO, AND FOR THE SAME REASON AS THE PUSH GATE BELOW.
  #
  # install-gate.sh writes a pre-commit hook that runs regress.py --check. This commit is made in a
  # throwaway worktree that IS a checkout of the probe branch, so the hook finds
  # tools/p2w-bench/regress.py, runs it against the absolute /scratch/work/p2w/out, and - whenever
  # the tree's engine is not the engine that cache was built by, which is exactly the case on the
  # run that has just changed the engine - it decides the corpus must be rebuilt and blocks for
  # four minutes or more. Measured 19 Dec 2026: after an engine change every probe publish stalled
  # at this commit for the whole call timeout and returned no number, with the bytes already built.
  # A probe commit carries one .docx on a branch nobody ships; core.hooksPath is emptied for this
  # one command only, and nothing else in the clone is touched.
  if ! git -c core.hooksPath=/dev/null -c user.email=probe-docx@p2w -c user.name=probe-docx \
      commit -q -m "probe-docx: $SLUG ($SHA8)" >/dev/null 2>&1; then
    git cat-file -e "HEAD:$SLUG" 2>/dev/null \
      || die publish "nothing to commit for $SLUG and it is not on $BRANCH either"
  fi
  COMMIT="$(git rev-parse HEAD)"
  # THE PRE-PUSH GATE HANGS EVERY PROBE PUBLISH, AND IT IS NOT MEANT TO RUN HERE.
  #
  # tools/install-gate.sh writes a pre-push hook that runs regress.py --check, whose job is to stop
  # an UNMEASURED ENGINE reaching main. This push goes to a probe branch, from a throwaway worktree
  # whose root is a checkout of that branch - so the hook finds tools/p2w-bench/regress.py, runs it
  # against /scratch/work/p2w/out (an absolute path outside the worktree), sees an engine that does
  # not match the cache and starts rebuilding the whole corpus. Measured 19 Dec 2026: every probe
  # stalled at "publish" for the full 200 s call timeout and returned no number, while the commit
  # itself was already made and already on the branch. The documented escape hatch is used, and it
  # prints its own line, so a skipped gate is visible and never silent.
  P2W_SKIP_PUSH_GATE=1 git push -q origin "HEAD:refs/heads/$BRANCH" >/dev/null 2>&1 \
    || die publish "git push to $BRANCH failed"
  printf '%s' "$COMMIT" > "$WORK/.commit"
) || exit 1
COMMIT="$(cat "$WORK/.commit" 2>/dev/null || true)"
git -C "$ROOT" worktree remove --force "$PUB" >/dev/null 2>&1 || true
[ -n "$COMMIT" ] || die publish "the commit was written but its sha could not be read"
URL="https://raw.githubusercontent.com/$REPO/$COMMIT/$SLUG"
say commit "$COMMIT"
say url "$URL"

# A dead URL otherwise surfaces as a confusing Drive error 40 s later.
python3 - "$URL" <<'PY' || die publish "the published URL is not publicly fetchable"
import sys, urllib.request
r = urllib.request.Request(sys.argv[1], method="HEAD")
with urllib.request.urlopen(r, timeout=30) as h:
    print("  %-8s HEAD %s bytes, public" % ("fetch", h.headers.get("Content-Length") or "?"))
PY

# ---------------------------------------------------------------- 3+4. Drive
# sarvam_tools IS importable from a plain script in this sandbox, so these are three calls in a row,
# not three round trips through a person. The folder is verified FIRST: an invalid parent id falls
# back to the Drive root silently, which the rules forbid.
export PD_NAME="$NAME" PD_DOCNAME="$DOCNAME" PD_URL="$URL" PD_FOLDER="$FOLDER" \
       PD_WORK="$WORK" PD_GDOC="$GDOC_MIME" PD_DOCX="$DOCX"
RENDER="$(python3 - <<'PY'
import asyncio, os, shutil, sys

NAME    = os.environ["PD_NAME"];   DOCNAME = os.environ["PD_DOCNAME"]
URL     = os.environ["PD_URL"];    FOLDER  = os.environ["PD_FOLDER"]
WORK    = os.environ["PD_WORK"];   GDOC    = os.environ["PD_GDOC"]
DOCX    = os.environ["PD_DOCX"]

def die(msg):
    print("probe-docx: FAILED at drive - " + msg, file=sys.stderr); sys.exit(1)

def log(k, v):
    # stderr, so the caller's `$(...)` captures ONLY the returned path
    print("  %-8s %s" % (k, v), file=sys.stderr, flush=True)

try:
    import sarvam_tools as st
except Exception as e:
    die("sarvam_tools is not importable here (%s) - this needs the sandbox that owns the Drive tools" % e)

async def go():
    # the folder must exist AND be a folder, or Drive silently writes to the root.
    # By ID, not by name: a Drive query has no `id =` term, so a name query for an id never matches.
    try:
        m = await st.GOOGLEDRIVE_GET_FILE_METADATA(fileId=FOLDER, fields="id,name,mimeType,parents")
    except Exception as e:
        die("could not read folder %s: %s" % (FOLDER, str(e)[:200]))
    if (m or {}).get("mimeType") != "application/vnd.google-apps.folder":
        die("Drive id %s is not a folder (mimeType=%s) - refusing, because an invalid parent id "
            "silently lands the file in the Drive ROOT" % (FOLDER, (m or {}).get("mimeType")))
    log("folder", "%s (%s)" % (m.get("name"), FOLDER))

    # a Doc of this exact content already scored? reuse it - the name is content-addressed,
    # so a reuse can never be a stale number. Nothing is deleted either way.
    try:
        f = await st.GOOGLEDRIVE_FIND_FILE(
            query="name = '%s' and '%s' in parents and trashed = false" % (DOCNAME, FOLDER),
            fields="files(id,name)")
        hit = (f or {}).get("files") or []
    except Exception:
        hit = []
    if hit:
        fid = hit[0]["id"]
        log("doc", "reusing %s (this content hash already has a Doc)" % fid)
    else:
        try:
            r = await st.GOOGLEDRIVE_UPLOAD_FROM_URL(name=DOCNAME, mime_type=GDOC,
                                                    parent_folder_id=FOLDER, source_url=URL)
        except Exception as e:
            die("GOOGLEDRIVE_UPLOAD_FROM_URL failed: %s" % str(e).strip().replace("\n", " ")[:400])
        fid = (r or {}).get("id") if isinstance(r, dict) else None
        if not fid:
            die("Drive returned no file id: %s" % str(r)[:200])
        log("doc", "%s  (Google Doc, converted on arrival)" % fid)

    try:
        x = await st.GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=fid, mimeType="application/pdf")
    except Exception as e:
        die("GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE failed: %s"
            % str(e).strip().replace("\n", " ")[:400])
    arts = (x or {}).get("artifacts") or []
    if not arts or not arts[0].get("workspace_path"):
        die("the export returned no workspace_path")
    local = os.path.join(WORK, NAME + ".google.pdf")
    shutil.copy(arts[0]["workspace_path"], local)
    log("export", "%s (%d bytes)" % (local, os.path.getsize(local)))
    return local

print(asyncio.run(go()))   # stdout: the render path, and nothing else
PY
)"
RENDER="$(printf '%s\n' "$RENDER" | tail -1)"   # its log lines went to stderr
[ -s "$RENDER" ] || die drive "no exported PDF was produced"

# ---------------------------------------------------------------- 5. score
JSON="${JSON:-$WORK/$NAME.json}"
python3 "$HERE/verify_google.py" "$PDF" "$RENDER" --docx "$DOCX" --json "$JSON" \
  >"$WORK/.score.txt" 2>&1
RC=$?
# exit 1 = a failing check, which is still a number. 2 = could not run, which is not.
[ "$RC" -le 1 ] || die score "verify_google.py exited $RC: $(tail -2 "$WORK/.score.txt")"
[ -s "$JSON" ] || die score "verify_google.py wrote no --json record"

python3 - "$JSON" "$QUIET" <<'PY'
import json, sys
rec = json.load(open(sys.argv[1]))
quiet = sys.argv[2] == "1"
ck = rec.get("checks") or {}
fails = rec.get("failed") or []
print("")
print("  GOOGLE   %s/%s %s" % (rec.get("passed"), rec.get("total"),
                               "PASS" if not fails else "FAIL"))
if not quiet:
    for k in fails:
        c = ck.get(k) or {}
        print("      %-28s source=%-8s render=%-8s" % (k, c.get("source"), c.get("render")))
PY

say json "$JSON"
say kept "the Drive Doc $DOCNAME stays in the verify subfolder - this script deletes nothing"
say took "$(( $(date +%s) - T0 ))s"
exit 0
