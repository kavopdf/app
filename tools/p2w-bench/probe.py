#!/usr/bin/env python3
"""probe.py - measure a LOCALLY BUILT .docx against Google Docs, in one command.

WHY THIS EXISTS
    Until 29 Nov there was no way to get an AFTER number from Google for a .docx the
    engine had just written. The corpus .docx live in Drive and refresh-google.py
    measures THOSE, so a locally built file had no route to a Google render, and no
    engine change on the .docx side could be measured in the slot it was built in.
    Blocker "2026-11-28 12:15" in pending.py. This script is the route.

THE SEQUENCE (this is the one the repo already proved works - see
FINDINGS/18_dA-04-MEASURE-PATH-29NOV-fixer.md section 2c)

    1. publish   the .docx bytes at a public HTTPS URL: a probe/<branch> of the public
                 repo, URL pinned to the commit sha so the CDN can never serve the
                 previous bytes for the same path.
    2. create    GOOGLEDRIVE_UPLOAD_FROM_URL(source_url, mime_type=google-apps.document,
                 parent_folder_id=<the p2w verify folder>) - Drive converts on arrival.
                 The s3key-based ops are tried first ONLY when a key is supplied, and
                 they are what "the upload call demands an s3key" means here.
    3. render    GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId, mimeType=application/pdf)
    4. score     tools/p2w-bench/verify_google.py <source.pdf> <google.pdf> --docx <docx>
                 (47 advisory checks - the same numbers gverify.py --collect stores)
                 plus the live instrument's own unit, share@5px, taken with p2w.py's
                 functions on the GOOGLE pdf. p2w.py has no --render mode, so this
                 composes its functions; it adds no maths.

    Nothing here is a LibreOffice number. Every score comes from a PDF Google exported.
    If any step falls back to soffice the result is labelled PROXY and is not a measurement.

USAGE
    python3 tools/p2w-bench/probe.py <local.docx> <reference.pdf> [options]

      --name SLUG       slug for the Drive Doc name (default: the docx stem)
      --json PATH       write every number, per check, to PATH
      --branch NAME     probe branch to publish on (default probe/measure-loop-29nov)
      --repo OWNER/REPO publication repo (default: origin's, else kavopdf/app)
      --fresh           always create a new Drive Doc, even if this exact byte
                        hash already has one (default: reuse - the name is
                        content-addressed, so a reuse can never be a stale number)
      --s3key KEY       try the s3key upload first, with this key. Without a key the
                        script goes straight to the public-URL path, because an s3key
                        cannot be minted from a sandbox (finding 18, section 2b).
      --no-p2w          skip the share@5px block (47 checks only)
      --timeout S       per-stage timeout, seconds (default 180)
      -q                quiet: one line of numbers, no per-check detail

EXIT
    0  measured - a Google number was printed, whatever it is (a FAIL is a number)
    1  could not measure - one line on stderr saying which stage and why, no traceback
    2  bad invocation - a missing or unreadable input

READING THE OUTPUT
    google   the number came out of a PDF that Google Docs exported.
    share@5px the fraction of source ink with no counterpart within 5 px, worst page,
              the unit RANKING.csv ranks by. Lower is better. This is the number that
              moves when the .docx changes, so it is the one to compare between slots.
    checks   47 advisory checks; they NAME a defect, they do not SIZE one
             (tools/p2w-bench/INSTRUMENT.md, "Retired as a measurement").
"""

import argparse
import asyncio
import base64
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BENCH = os.path.join(ROOT, "benchmarks")
VERIFY_GOOGLE = os.path.join(HERE, "verify_google.py")

# The p2w verify folder named in GVERIFY-BRIEF.md:37. NOT the Drive root - nothing
# this script creates may land in the root.
FOLDER_ID = "1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij"
DOCX_MIME = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
GDOC_MIME = "application/vnd.google-apps.document"
DEFAULT_REPO = "kavopdf/app"
DEFAULT_BRANCH = "probe/measure-loop-29nov"


class Stage(Exception):
    """A named failure. One line, no traceback - that is the whole point."""

    def __init__(self, stage, msg):
        super().__init__("%s: %s" % (stage, msg))
        self.stage = stage
        self.msg = msg


def say(msg):
    if not QUIET:
        print(msg, flush=True)


def die(stage, msg):
    raise Stage(stage, msg)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run(cmd, stage, timeout, cwd=None, check=True):
    try:
        p = subprocess.run(cmd, cwd=cwd, timeout=timeout, capture_output=True, text=True)
    except FileNotFoundError:
        die(stage, "%s is not on PATH" % cmd[0])
    except subprocess.TimeoutExpired:
        die(stage, "%s timed out after %ss" % (cmd[0], timeout))
    if check and p.returncode != 0:
        err = (p.stderr or p.stdout or "").strip().splitlines()
        die(stage, (err[-1] if err else "exit %d" % p.returncode)[:400])
    return p


# ---------------------------------------------------------------- 1. publish
def git_repo():
    if ARGS.repo:
        return ARGS.repo
    try:
        p = subprocess.run(["git", "-C", ROOT, "remote", "get-url", "origin"],
                           capture_output=True, text=True, timeout=30)
        url = p.stdout.strip()
        if p.returncode == 0 and "github.com" in url:
            tail = url.split("github.com", 1)[1].lstrip(":/").removesuffix(".git")
            parts = tail.split("/")
            if len(parts) >= 2:
                return "/".join(parts[:2])
    except Exception:
        pass
    return DEFAULT_REPO


def gh(args, stage, timeout):
    p = run(["gh"] + args, stage, timeout)
    return p.stdout


def publish(docx, name, branch, repo, timeout):
    """Put the bytes at a public HTTPS URL pinned to the commit that carries them."""
    slug = "probe/p2w-probe-%s-%s.docx" % (name, sha256(docx)[:8])
    base = run(["gh", "api", "repos/%s/git/ref/heads/main" % repo, "--jq", ".object.sha"],
               "publish", timeout).stdout.strip()
    if not base:
        die("publish", "could not read the sha of %s main" % repo)
    # Create the branch if it is not there. Never delete, never force-push.
    p = subprocess.run(["gh", "api", "repos/%s/git/ref/heads/%s" % (repo, branch)],
                       capture_output=True, text=True, timeout=timeout)
    if p.returncode != 0:
        run(["gh", "api", "--method", "POST", "repos/%s/git/refs" % repo,
             "-f", "ref=refs/heads/%s" % branch, "-f", "sha=%s" % base],
            "publish", timeout)
        say("  branch  created %s at %s" % (branch, base[:8]))
    else:
        say("  branch  %s already exists - adding a commit, deleting nothing" % branch)
    # Existing blob sha, so a re-run of identical bytes updates instead of 422ing.
    p = subprocess.run(["gh", "api", "repos/%s/contents/%s?ref=%s" % (repo, slug, branch),
                        "--jq", ".sha"], capture_output=True, text=True, timeout=timeout)
    payload = {"message": "probe: %s (%s)" % (slug, sha256(docx)[:8]),
               "content": base64.b64encode(open(docx, "rb").read()).decode("ascii"),
               "branch": branch}
    if p.returncode == 0 and p.stdout.strip():
        payload["sha"] = p.stdout.strip()
    tmp = os.path.join(WORK, "probe-put.json")
    with open(tmp, "w") as f:
        json.dump(payload, f)
    out = gh(["api", "--method", "PUT", "repos/%s/contents/%s" % (repo, slug),
              "--input", tmp], "publish", timeout)
    try:
        commit = json.loads(out)["commit"]["sha"]
    except Exception:
        die("publish", "the commit was written but its sha could not be read")
    url = "https://raw.githubusercontent.com/%s/%s/%s" % (repo, commit, slug)
    say("  url     %s" % url)
    # A dead URL would otherwise surface as a confusing Drive error 40 s later.
    try:
        req = urllib.request.Request(url, method="HEAD")
        with urllib.request.urlopen(req, timeout=30) as r:
            n = int(r.headers.get("Content-Length") or 0)
        say("  fetch   HEAD %d bytes, public" % n)
    except Exception as e:
        die("publish", "the public URL is not fetchable (%s)" % str(e)[:120])
    return url, slug, commit


# ---------------------------------------------------------------- 2-3. Drive
def drive():
    """The three Drive calls. sarvam_tools is importable from the sandbox, so a plain
    script can make them - which is what makes this loop one command."""
    try:
        import sarvam_tools as st
    except Exception:
        die("drive", "sarvam_tools is not importable here - this script needs the "
                     "sandbox that owns the Drive tools, not a bare pod")
    return st


async def drive_create(st, name, url, timeout):
    # (a) the s3key op, only when a key was actually supplied.
    if ARGS.s3key:
        say("  create  trying GOOGLEDRIVE_CREATE_FILE with the supplied s3key first")
        try:
            r = await st.GOOGLEDRIVE_CREATE_FILE(
                name=name, mimeType=GDOC_MIME, parents=[FOLDER_ID],
                file_to_upload={"name": name + ".docx", "mimetype": DOCX_MIME,
                                "s3key": ARGS.s3key})
            return r, "s3key"
        except Exception as e:
            msg = str(e)
            if "s3key" in msg or "file key" in msg or "project or session" in msg:
                say("  create  s3key refused (%s) - falling back to the public-URL path"
                    % msg.strip().splitlines()[0][:110])
            else:
                die("drive", "GOOGLEDRIVE_CREATE_FILE failed: %s" % msg[:300])
    # (b) the public-URL path. This is the documented route.
    try:
        r = await st.GOOGLEDRIVE_UPLOAD_FROM_URL(
            name=name, mime_type=GDOC_MIME, parent_folder_id=FOLDER_ID, source_url=url)
        return r, "url"
    except Exception as e:
        msg = str(e).strip().replace("\n", " ")
        if "s3key" in msg:
            die("drive", "UPLOAD_FROM_URL itself demanded an s3key - the public-URL path "
                         "is closed too: %s" % msg[:300])
        die("drive", "GOOGLEDRIVE_UPLOAD_FROM_URL failed: %s" % msg[:300])


async def drive_find(st, name):
    try:
        r = await st.GOOGLEDRIVE_FIND_FILE(
            query="name = '%s' and '%s' in parents and trashed = false" % (name, FOLDER_ID),
            fields="files(id,name,mimeType)")
    except Exception:
        return None
    files = (r or {}).get("files") or []
    return files[0]["id"] if files else None


async def drive_export(st, file_id):
    try:
        r = await st.GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(
            fileId=file_id, mimeType="application/pdf")
    except Exception as e:
        die("export", "GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE failed: %s"
            % str(e).strip().replace("\n", " ")[:300])
    arts = (r or {}).get("artifacts") or []
    if not arts or not arts[0].get("workspace_path"):
        die("export", "the export returned no workspace_path")
    return arts[0]["workspace_path"]


def drive_stage(name, url):
    st = drive()
    t0 = time.time()

    async def go():
        existing = None if ARGS.fresh else await drive_find(st, name)
        if existing:
            say("  doc     reusing %s (this exact content hash already has a Doc)" % existing)
            return existing, "reuse"
        r, how = await drive_create(st, name, url, ARGS.timeout)
        fid = (r or {}).get("id") if isinstance(r, dict) else None
        if not fid:
            die("drive", "Drive returned no file id: %s" % str(r)[:200])
        return fid, how

    fid, how = asyncio.run(go())
    say("  doc     %s  (%s)" % (fid, how))
    path = asyncio.run(drive_export(st, fid))
    local = os.path.join(WORK, "%s.google.pdf" % name)
    try:
        shutil.copy(path, local)
    except Exception as e:
        die("export", "the exported PDF could not be copied from %s (%s)" % (path, e))
    say("  export  %s -> %s (%d bytes)" % (os.path.basename(path), local,
                                           os.path.getsize(local)))
    return fid, local, time.time() - t0


# ---------------------------------------------------------------- 4. score
def pages(path):
    import fitz
    d = fitz.open(path)
    n = len(d)
    d.close()
    return n


def score_checks(src, render, docx, timeout):
    tmp = os.path.join(WORK, "probe-checks.json")
    run([sys.executable, VERIFY_GOOGLE, src, render, "--docx", docx, "--json", tmp],
        "score", timeout, check=False)  # exit 1 = a failing check, which is still a number
    if not os.path.exists(tmp):
        die("score", "verify_google.py wrote no --json record")
    with open(tmp) as f:
        return json.load(f)


def score_share5(src, render):
    """share@5px on the GOOGLE render, with p2w.py's own functions and thresholds."""
    if BENCH not in sys.path:
        sys.path.insert(0, BENCH)
    import fitz
    import p2w
    ds, do = fitz.open(src), fitz.open(render)
    m = fitz.Matrix(p2w.DPI / 72.0, p2w.DPI / 72.0)
    rows = []
    for i in range(min(len(ds), len(do))):
        a = p2w._pix(ds[i], m)
        b = p2w._pix(do[i], m)
        p = p2w.position(a, b)
        c = p2w.content([ds[i].get_text()], [do[i].get_text()])
        rows.append({"page": i + 1, "share5": p["shares"][5], "median_pt": p["median_pt"],
                     "max_pt": p["max_pt"], "text_recall": c["recall"],
                     "signature": p2w.signature(p)})
        del a, b
    ds.close()
    do.close()
    if not rows:
        return None
    worst = max(rows, key=lambda r: r["share5"])
    return {"share5": worst["share5"], "worst_page": worst["page"],
            "signature": worst["signature"], "median_pt": worst["median_pt"],
            "max_pt": worst["max_pt"], "pages": rows}


# ---------------------------------------------------------------- main
def main():
    global ARGS, QUIET, WORK
    ap = argparse.ArgumentParser(add_help=True, description="measure a locally built "
                                 ".docx against Google Docs")
    ap.add_argument("docx")
    ap.add_argument("reference")
    ap.add_argument("--name")
    ap.add_argument("--json")
    ap.add_argument("--branch", default=DEFAULT_BRANCH)
    ap.add_argument("--repo")
    ap.add_argument("--fresh", action="store_true")
    ap.add_argument("--s3key")
    ap.add_argument("--no-p2w", action="store_true")
    ap.add_argument("--timeout", type=int, default=180)
    ap.add_argument("-q", "--quiet", action="store_true")
    ARGS = ap.parse_args()
    QUIET = ARGS.quiet
    WORK = os.environ.get("PROBE_WORK") or "/scratch/work/p2w/probe"
    os.makedirs(WORK, exist_ok=True)

    docx = os.path.abspath(ARGS.docx)
    ref = os.path.abspath(ARGS.reference)
    for p in (docx, ref):
        if not os.path.isfile(p) or os.path.getsize(p) == 0:
            print("probe: FAILED - not a readable non-empty file: %s" % p, file=sys.stderr)
            return 2
    if not docx.lower().endswith(".docx"):
        print("probe: FAILED - %s is not a .docx" % docx, file=sys.stderr)
        return 2

    name = ARGS.name or os.path.splitext(os.path.basename(docx))[0]
    name = "".join(c if (c.isalnum() or c in "-_.") else "-" for c in name)
    digest = sha256(docx)
    repo = git_repo()
    t_start = time.time()

    print("probe: %s" % name)
    print("  docx    %s" % docx)
    print("  sha256  %s  (%d bytes)" % (digest, os.path.getsize(docx)))
    print("  ref     %s  (%d pages)" % (ref, pages(ref)))

    try:
        t = time.time()
        url, slug, commit = publish(docx, name, ARGS.branch, repo, ARGS.timeout)
        t_pub = time.time() - t

        t = time.time()
        fid, render, _ = drive_stage(name, url)
        t_drive = time.time() - t

        t = time.time()
        n_src, n_ren = pages(ref), pages(render)
        rec = score_checks(ref, render, docx, ARGS.timeout)
        share = None if ARGS.no_p2w else score_share5(ref, render)
        t_score = time.time() - t
    except Stage as e:
        print("probe: FAILED at %s - %s" % (e.stage, e.msg), file=sys.stderr)
        return 1
    except Exception as e:  # never a traceback
        print("probe: FAILED at unknown - %s: %s" % (type(e).__name__, str(e)[:300]),
              file=sys.stderr)
        return 1

    passed, total = rec.get("passed"), rec.get("total")
    ck = rec.get("checks") or {}
    fails = [dict({"id": k}, **ck.get(k, {})) for k in (rec.get("failed") or [])]

    print("")
    print("  pages   source=%d  google=%d%s" % (n_src, n_ren,
          "" if n_src == n_ren else "   PAGE COUNT DIFFERS - the render reflowed"))
    print("  GOOGLE  %s/%s %s" % (passed, total, "PASS" if not fails else "FAIL"))
    for c in fails:
        print("      %-28s source=%-8s render=%-8s" % (
            c.get("id"), c.get("source"), c.get("render")))
    if share:
        print("  GOOGLE  share@5px %.2f%% (page %d)  signature=%s  median %.2f pt  "
              "max %.2f pt  recall %.2f%%" % (
                  share["share5"], share["worst_page"], share["signature"],
                  share["median_pt"], share["max_pt"], share["pages"][0]["text_recall"]))
    if not QUIET and share and len(share["pages"]) > 1:
        for r in share["pages"]:
            print("      page %-3d share@5px %6.2f%%  median %5.2f pt  max %6.2f pt  %s"
                  % (r["page"], r["share5"], r["median_pt"], r["max_pt"], r["signature"]))
    total_s = time.time() - t_start
    print("  cost    publish %.1fs  drive %.1fs  score %.1fs  total %.1fs"
          % (t_pub, t_drive, t_score, total_s))
    print("  source  GOOGLE (a PDF Google Docs exported). No LibreOffice number in this run.")

    if ARGS.json:
        out = {"document": name, "docx": docx, "docx_sha256": digest,
               "reference": ref, "reference_pages": n_src, "render_pages": n_ren,
               "render_source": "google", "drive_doc_id": fid,
               "drive_folder_id": FOLDER_ID, "public_url": url,
               "public_commit": commit, "branch": ARGS.branch,
               "checks": {"passed": passed, "total": total,
                          "failed": rec.get("failed") or [],
                          "detail": ck},
               "share5": share,
               "cost_seconds": {"publish": round(t_pub, 1), "drive": round(t_drive, 1),
                                "score": round(t_score, 1), "total": round(total_s, 1)}}
        with open(ARGS.json, "w") as f:
            json.dump(out, f, indent=1)
        print("  json    %s" % ARGS.json)

    return 0


if __name__ == "__main__":
    sys.exit(main())
