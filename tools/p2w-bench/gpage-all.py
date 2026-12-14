#!/usr/bin/env python3
"""gpage-all.py - the whole-corpus Google page-count leg, concurrent and resumable.

WHY THIS EXISTS.

`gpage.py` measures page counts correctly (unique name per upload, copies deleted) but it is sized
for the decisive set: `--jobs 5`, one `asyncio.gather` over every stem it was handed, and a result
that only exists in the process that produced it. Measured 14 Dec: the full-corpus leg was quoted as
~3.4 hours, i.e. ~50 s a document, which is longer than any slot this pipeline has had. Six
consecutive runs ended "measured, not landed" for that reason alone, and OWNERSHIP.md 4b requires
the full corpus before an engine change may land. The instrument, not the corpus, was the wall.

WHAT WAS MEASURED, 14 Dec 2026, on the three refused documents `eq-matrix-05`, `363_warranty_card`
and `401_trifold_brochure`, through the same four Drive calls `gpage.py` makes:

    upload-from-URL  5.5-5.8 s      (Drive fetches the GitHub release asset server-side)
    copy-to-Doc      3.5-4.1 s      (this is the conversion; it is where the page count is decided)
    export PDF       3.3-3.8 s
    two deletes      2.2-3.6 s
    ------------------------------
    WALL 16.6 s for three documents at concurrency 3, i.e. 5.5 s a document

So the per-document cost is ~15 s of latency, not ~50 s, and it is latency - the four calls are
independent per document. This tool keeps that shape and adds the two things a whole-corpus leg
needs: a JSONL that is written as each document lands (a call cut off at 200 of 244 loses nothing),
and a wall-clock budget so a caller can stop between documents instead of being killed mid-flight.

USAGE (from a program, because the Drive calls are async platform operations)

    import sys; sys.path.insert(0, "tools/p2w-bench")
    import importlib; g = importlib.import_module("gpage-all")
    await g.leg(tag="p2w-floorx-relay-14dec", suffix="floorx", out="/scratch/work/gpage-arm.jsonl",
                stems=open("/scratch/work/changed77.txt").read().split(), jobs=10, budget=280)

Output, one line per document, appended and flushed:

    {"stem": "...", "pages": 2, "t": 15.3, "at": "..."}      measured
    {"stem": "...", "pages": null, "why": "..."}             could not be measured

The `why` is never silently dropped: a stem with no page number is a document whose refusal status
is unknown, and the caller must count it as unmeasured rather than as clean.
"""
import asyncio
import json
import os
import time

FOLDER_DEFAULT = "1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA"
BASE = "https://github.com/%s/releases/download/%s/"


def done(path):
    """Stems already measured in `path`, so a second call never pays for them again."""
    got = {}
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except Exception:
                continue
            if r.get("pages"):
                got[r["stem"]] = r["pages"]
    return got


async def _one(stem, suffix, base, folder, jobs, keep, fh):
    from sarvam_tools import (GOOGLEDRIVE_UPLOAD_FROM_URL, GOOGLEDRIVE_COPY_FILE_ADVANCED,
                              GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE, GOOGLEDRIVE_DELETE_FILE)
    t0 = time.time()
    name = "%s__%s" % (stem, suffix)
    made = []
    rec = {"stem": stem, "pages": None, "at": time.strftime("%Y-%m-%dT%H:%M:%S"),
           "release_base": base, "suffix": suffix, "docx_sha256": None,
           "docx_content_sha256": None}
    # THE RECORD NAMED NO INPUT. A page count that cannot say which .docx produced it is what let
    # 14 Dec report 12/12/13 and 14/14/19 for "the same" three documents with no way to tell whether
    # the bytes or the renderer differed. The hash is the answer to that question, and it costs one
    # GET of an asset the upload is already fetching.
    try:
        import gpage as _g
        _data = _g.fetch_asset(base + stem + ".docx")
        rec["docx_sha256"] = _g.sha256_bytes(_data)
        rec["docx_bytes"] = len(_data) if _data else None
        rec["docx_content_sha256"] = _g.content_sha256(_data)
    except Exception:
        pass
    try:
        up = await GOOGLEDRIVE_UPLOAD_FROM_URL(
            source_url=base + stem + ".docx", name=name,
            mime_type="application/vnd.google-apps.document", parent_folder_id=folder)
        fid = (up or {}).get("id") or ((up or {}).get("file") or {}).get("id")
        if not fid:
            rec["why"] = "upload-then-not-found"
            return rec
        made.append(fid)
        c = await GOOGLEDRIVE_COPY_FILE_ADVANCED(
            fileId=fid, name=name, mimeType="application/vnd.google-apps.document")
        did = (c or {}).get("id")
        if not did:
            rec["why"] = "convert"
            return rec
        made.append(did)
        e = await GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=did, mimeType="application/pdf")
        arts = (e or {}).get("artifacts") or []
        if not arts:
            rec["why"] = "no-artifact"
            return rec
        import pymupdf
        d = pymupdf.open(arts[0]["workspace_path"])
        rec["pages"] = d.page_count
        d.close()
        try:
            import gpage as _g
            with open(arts[0]["workspace_path"], "rb") as _f:
                rec["pdf_sha256"] = _g.sha256_bytes(_f.read())
        except Exception:
            pass
        return rec
    except Exception as ex:
        rec["why"] = type(ex).__name__ + ":" + str(ex)[:90]
        return rec
    finally:
        if not keep:
            for f in made:
                try:
                    await GOOGLEDRIVE_DELETE_FILE(fileId=f)
                except Exception:
                    pass
        rec["t"] = round(time.time() - t0, 1)
        if fh is not None:
            fh.write(json.dumps(rec) + "\n")
            fh.flush()


async def leg(tag, suffix, out, stems, jobs=10, budget=280.0, folder=FOLDER_DEFAULT,
              repo="kavopdf/app", keep=False, verbose=True):
    """Measure `stems` and return (measured, unmeasured, skipped, seconds_used).

    THE BUDGET IS CHECKED BETWEEN DOCUMENTS, NOT BY KILLING THEM. A call that is killed mid-flight
    leaves the Drive copies behind (the delete is in `finally`, and a killed process runs no
    finally) and loses the page counts it had. So the semaphore is filled only while the clock
    allows, and the rest of the list is left for the next call.
    """
    t0 = time.time()
    got = done(out)
    todo = [s for s in dict.fromkeys(stems) if s not in got]
    skipped = len(got)
    base = BASE % (repo, tag)
    sem = asyncio.Semaphore(jobs)
    fh = open(out, "a", encoding="utf-8")
    started = []

    async def one(s):
        async with sem:
            if time.time() - t0 > budget:
                return None
            started.append(s)
            return await _one(s, suffix, base, folder, jobs, keep, fh)

    try:
        res = await asyncio.gather(*[one(s) for s in todo])
    finally:
        fh.close()
    ok = [r for r in res if r and r.get("pages")]
    bad = [r for r in res if r and not r.get("pages")]
    left = [s for s in todo if s not in set(started)]
    if verbose:
        print("measured %d, unmeasured %d, already had %d, left for next call %d, %.0f s"
              % (len(ok), len(bad), skipped, len(left), time.time() - t0))
        for r in bad:
            print("  FAILED %-45s %s" % (r["stem"], r.get("why")))
    return len(ok), len(bad), skipped, time.time() - t0, left
