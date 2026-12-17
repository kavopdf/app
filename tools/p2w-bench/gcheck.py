#!/usr/bin/env python3
"""gcheck.py - run the WHOLE corpus through Google's renderer and the 42 checks, from a release tag.

WHY THIS EXISTS. `gverify.py` is split so that a caller makes the Drive calls (see its docstring:
"Three of the four steps are Drive API calls and a plain script cannot make them"). That was true of
the tool it was written for and it is not true of this sandbox: the same Drive operations are
importable and awaitable, which is how `gpage.py` measured a page count for all 244 documents on
16 Dec. But `gpage.py` counts PAGES and nothing else, so the leg that decides a document - the 42
checks on the exported PDF - still had no full-corpus driver, and every page-count arm since 13 Dec
has been blocked on it:

    gate blockers ... the google leg needs 244 Drive exports (a platform `upload` call per file -
    244 tool calls this run cannot make)                              (17 Dec 06:53, attempt 105)

A measurement a run cannot take is not a measurement. This takes it: it uploads each release asset
to Drive, converts it to a Google Doc, exports the PDF, hands the PDF to `gverify.collect()` - which
is the same code path `--collect` uses, so the record it writes is the record `--report` reads - and
deletes what it made. One program, four calls per document, no per-file tool call.

USAGE
    # publish the build first, one release per arm:
    gh release create <tag> --title "..." && gh release upload <tag> /scratch/work/p2w/out/*.docx

    python3 gcheck.py --tag <tag> --suffix <label> --stems-from /scratch/work/chunk1.txt --jobs 4

    --suffix MUST be new for every arm. The name it uploads is `<stem>__<suffix>`, so a re-used
    label measures whatever the earlier upload left behind - the 13 Dec defect `gpage.py` was
    written to end.

EXIT 0 every stem measured | 1 a stem could not be measured (named on stderr)
"""
import argparse
import asyncio
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

FOLDER_DEFAULT = "1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA"
REPO_DEFAULT = "kavopdf/app"


async def measure(stem, suffix, tag, repo, folder, keep):
    """One document: upload -> convert -> export -> collect. Returns (stem, code, why)."""
    from sarvam_tools import (GOOGLEDRIVE_UPLOAD_FROM_URL, GOOGLEDRIVE_FIND_FILE,
                              GOOGLEDRIVE_COPY_FILE_ADVANCED,
                              GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE,
                              GOOGLEDRIVE_DELETE_FILE)
    import gverify

    name = "%s__%s" % (stem, suffix)
    base = "https://github.com/%s/releases/download/%s/" % (repo, tag)
    made = []
    # A 400 FROM DRIVE IS NOT ALWAYS DRIVE. Measured 17 Dec: an arm emitted `w:before=163"` (a lost
    # escape in the spacing string) and Drive answered "Failed to finalize Drive file", which reads
    # as an outage and is a defect in the document. `gpage.py` has parsed the asset before reporting
    # since 14 Dec; this does the same, so a malformed arm says so instead of looking like a limit.
    try:
        import gpage
        _asset = gpage.fetch_asset(base + stem + ".docx")
        _why = gpage.docx_defect(data=_asset) if _asset is not None else None
        if _why:
            return stem, None, "docx-malformed: " + _why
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
        # gverify.collect() takes a local path, verifies it is a PDF, counts its pages against the
        # source, refuses on a mismatch and runs the 42 checks. It is the same entry point
        # `--collect` uses, so this writes the same record a manual collect would.
        code = gverify.collect(stem, arts[0]["workspace_path"])
        return stem, code, None
    except Exception as ex:
        return stem, None, type(ex).__name__ + ":" + str(ex)[:100]
    finally:
        if not keep:
            for fid in made:
                try:
                    await GOOGLEDRIVE_DELETE_FILE(fileId=fid)
                except Exception:
                    pass


async def run(a):
    stems = []
    if a.stems:
        stems += [s.strip() for s in a.stems.split(",") if s.strip()]
    if a.stems_from:
        stems += [s.strip() for s in open(a.stems_from, encoding="utf-8").read().split() if s.strip()]
    stems = list(dict.fromkeys(stems))
    if not stems:
        print("no stems given", file=sys.stderr)
        return 1
    sem = asyncio.Semaphore(a.jobs)

    async def one(s):
        async with sem:
            return await measure(s, a.suffix, a.tag, a.repo, a.folder, a.keep)

    res = await asyncio.gather(*[one(s) for s in stems])
    bad = 0
    ok = 0
    for stem, code, why in res:
        if code is None:
            bad += 1
            print("%-45s NOT MEASURED %s" % (stem, why), file=sys.stderr)
        elif code == 0:
            ok += 1
            print("%-45s scored" % stem)
        elif code == 1:
            bad += 1
            print("%-45s REFUSED (page count)" % stem)
        else:
            bad += 1
            print("%-45s collect exit %d" % (stem, code), file=sys.stderr)
    print("measured %d of %d (%d not measured, %d refused-or-failed)"
          % (ok, len(stems), bad, bad))
    return 1 if bad else 0


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--suffix", required=True, help="the arm's label; must be new for every build")
    ap.add_argument("--repo", default=REPO_DEFAULT)
    ap.add_argument("--folder", default=FOLDER_DEFAULT)
    ap.add_argument("--stems", default="")
    ap.add_argument("--stems-from", default="")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--keep", action="store_true")
    a = ap.parse_args(argv)
    return asyncio.run(run(a))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
