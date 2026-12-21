#!/usr/bin/env python3
"""gone.py - put ONE built .docx through Google Docs, keep Google's render on disk, and score it.

WHY THIS EXISTS. Two tools bracket this job and neither does it:

  * `gcheck.py` measures a whole release through Google and writes the verdict, but it deletes
    the exported PDF. Every question of the form "WHERE did Google lay it" - which is the only
    question that fixes a displacement check - needs that PDF afterwards.
  * `gmeasure.py` keeps the render and reports pages and ink, but it is not a scorer: it never
    writes a `gverify/` record, so an arm measured with it leaves the store unchanged.

So a run that wants to fix `18_displacement` on one document had to hand-assemble the Drive loop
and then re-derive the record. That is the same "measurement a run cannot take" the pipeline keeps
paying for, one document at a time.

WHAT IT DOES, in order, for each stem:

    upload the release asset as a Google Doc -> copy it to a Doc -> export the PDF
    -> save the PDF under /scratch/work/exp/<stem>__<suffix>.pdf
    -> hand the PDF to gverify.collect(), the same entry point `--collect` uses
    -> delete the two files it made in Drive

The verdict it writes is the record `--report` reads, so measuring here and reporting there cannot
disagree. The render it keeps is what `gdisp.py --source <src.pdf> --render <saved.pdf>` reads.

USAGE

    # publish the build first (one release per arm; the tag must hold THIS tree's bytes):
    gh release create <tag> --title "..." && gh release upload <tag> /scratch/work/p2w/out/<stem>.docx

    python3 tools/p2w-bench/gone.py --tag <tag> --suffix <label> --stems <stem>[,<stem>...]
    python3 tools/p2w-bench/gone.py --tag <tag> --suffix <label> --stems-from /scratch/work/s.txt

    --suffix MUST be new for every arm: the Doc is named `<stem>__<suffix>`, so a reused label
    measures whatever the earlier upload left behind. That is the 13 Dec defect gpage.py ended.

    --no-collect    keep the render and do NOT write a verdict (an arm that must not be recorded)
    --allow-foreign measure a release whose bytes are not this tree's build. The record is then
                    stamped with the tree's engine and is a lie; only for comparing two builds.

Exit 0 every stem measured | 1 a stem could not be measured (named on stderr).
"""
import argparse
import asyncio
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

FOLDER_DEFAULT = "1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA"
REPO_DEFAULT = "kavopdf/app"
OUT = "/scratch/work/p2w/out"
EXP = "/scratch/work/exp"


async def measure(stem, suffix, tag, repo, folder, collect=True, allow_foreign=False):
    """One document: upload -> convert -> export -> save -> collect. Returns (stem, code, why)."""
    from sarvam_tools import (GOOGLEDRIVE_UPLOAD_FROM_URL, GOOGLEDRIVE_FIND_FILE,
                              GOOGLEDRIVE_COPY_FILE_ADVANCED,
                              GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE,
                              GOOGLEDRIVE_DELETE_FILE)
    import gverify

    name = "%s__%s" % (stem, suffix)
    base = "https://github.com/%s/releases/download/%s/" % (repo, tag)
    made = []

    # The asset must be the build this tree emits, or the record lies about what was measured.
    # gcheck.py's rule, reused rather than rewritten: one definition of "the same document".
    if not allow_foreign:
        try:
            import gcheck
            import gpage
            _asset = gpage.fetch_asset(base + stem + ".docx")
            why = gcheck._foreign_asset(stem, _asset)
            if why:
                return stem, None, why
            if _asset is not None:
                bad = gpage.docx_defect(data=_asset)
                if bad:
                    return stem, None, "docx-malformed: " + bad
        except ImportError:
            pass
        except Exception:
            pass

    try:
        up = await GOOGLEDRIVE_UPLOAD_FROM_URL(
            source_url=base + stem + ".docx", name=name,
            mime_type="application/vnd.google-apps.document", parent_folder_id=folder)
        fid = (up or {}).get("id") or ((up or {}).get("file") or {}).get("id")
        if not fid:
            r = await GOOGLEDRIVE_FIND_FILE(
                query="name = '%s' and '%s' in parents" % (name, folder),
                fields="files(id,name)")
            fs = (r or {}).get("files") or []
            fid = fs[0]["id"] if fs else None
        if not fid:
            return stem, None, "upload-then-not-found"
        made.append(fid)

        c = await GOOGLEDRIVE_COPY_FILE_ADVANCED(
            fileId=fid, name=name, mimeType="application/vnd.google-apps.document")
        did = (c or {}).get("id")
        if not did:
            return stem, None, "convert"
        made.append(did)

        e = await GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(
            fileId=did, mimeType="application/pdf")
        arts = (e or {}).get("artifacts") or []
        if not arts:
            return stem, None, "no-artifact"
        src = arts[0].get("workspace_path")
        if not src or not os.path.exists(src):
            return stem, None, "artifact-missing-on-disk"

        os.makedirs(EXP, exist_ok=True)
        keep = os.path.join(EXP, "%s__%s.pdf" % (stem, suffix))
        shutil.copy(src, keep)

        if not collect:
            return stem, 0, "kept " + keep

        code = gverify.collect(stem, keep)
        return stem, code, "kept " + keep
    except Exception as ex:
        return stem, None, type(ex).__name__ + ":" + str(ex)[:140]
    finally:
        for fid in made:
            try:
                await GOOGLEDRIVE_DELETE_FILE(fileId=fid)
            except Exception:
                pass


async def run(a):
    stems = [s.strip() for s in (a.stems or "").split(",") if s.strip()]
    if a.stems_from:
        stems += [s.strip() for s in open(a.stems_from, encoding="utf-8").read().split() if s.strip()]
    stems = list(dict.fromkeys(stems))
    if not stems:
        print("no stems given", file=sys.stderr)
        return 1
    sem = asyncio.Semaphore(a.jobs)

    async def one(s):
        async with sem:
            return await measure(s, a.suffix, a.tag, a.repo, a.folder,
                                 collect=not a.no_collect,
                                 allow_foreign=a.allow_foreign)

    res = await asyncio.gather(*[one(s) for s in stems])
    bad = ok = 0
    for stem, code, why in res:
        if code is None:
            bad += 1
            print("%-45s NOT MEASURED %s" % (stem, why), file=sys.stderr)
        elif code == 0:
            ok += 1
            print("%-45s ok   %s" % (stem, why))
        elif code == 1:
            bad += 1
            print("%-45s REFUSED (page count)  %s" % (stem, why))
        else:
            bad += 1
            print("%-45s collect exit %d  %s" % (stem, code, why), file=sys.stderr)
    print("measured %d of %d (%d not measured, %d refused-or-failed)"
          % (ok, len(stems), bad, bad))
    return 1 if bad else 0


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--suffix", required=True)
    ap.add_argument("--repo", default=REPO_DEFAULT)
    ap.add_argument("--folder", default=FOLDER_DEFAULT)
    ap.add_argument("--stems", default="")
    ap.add_argument("--stems-from", default="")
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--no-collect", action="store_true", dest="no_collect")
    ap.add_argument("--allow-foreign", action="store_true", dest="allow_foreign")
    a = ap.parse_args(argv)
    return asyncio.run(run(a))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
