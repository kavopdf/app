#!/usr/bin/env python3
"""grefresh.py - put the built .docx into Drive as Google Docs, export Google's render, trash the doc.

WHY THIS EXISTS
    `refresh-all.sh` published the .docx as release assets and then called `gh-to-drive.py` (which
    creates a Google Doc named `n`) followed by `refresh-google.py` (which looks the document up by
    `name = 'n.docx'`). Those two names never match, so on a folder that also holds the 25 Nov upload
    the second step copies an OLD .docx and scores it - a verdict that looks current and describes
    bytes that are not the build. This driver never looks a document up by name: the id that
    UPLOAD_FROM_URL returns is the id that gets exported, so the render is the build's render by
    construction, and a duplicate in the folder cannot be measured in its place.

    It also never leaves anything behind: each Google Doc is trashed as soon as its render is on disk,
    which is VERIFY-GOOGLE.md's rule.

USAGE (from inside run_program, which is where the Drive tools live)

    import sys, asyncio; sys.path.insert(0, "tools/p2w-bench")
    import grefresh
    print(asyncio.run(grefresh.run(tag=..., folder=..., renders=..., budget=240, jobs=8)))

RESUMABLE. A document whose render is already on disk is skipped, so a run that finishes fewer keeps
every render it wrote and the next call continues.
"""
import asyncio
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CORPUS = "/scratch/work/p2w/corpus"
DOCX = "/scratch/work/p2w/out"
RES = os.path.join(ROOT, "benchmarks", "gverify")
DOC_MIME = "application/vnd.google-apps.document"


def engine_now():
    try:
        return json.load(open("/scratch/work/p2w/.stamp", encoding="utf-8")).get("engine") or ""
    except Exception:
        return ""


def todo(eng, renders):
    """Names with no verdict on this engine and no render already on disk."""
    out = []
    for f in sorted(os.listdir(DOCX)):
        if not f.endswith(".docx"):
            continue
        n = f[:-5]
        if not os.path.exists(os.path.join(CORPUS, n + ".pdf")):
            continue
        rp = os.path.join(renders, n + ".pdf")
        if os.path.exists(rp) and os.path.getsize(rp) > 1000:
            continue
        j = os.path.join(RES, n + ".json")
        if os.path.exists(j):
            try:
                if (json.load(open(j, encoding="utf-8")).get("engine") or "") == eng:
                    continue
            except Exception:
                pass
        out.append(n)
    return out


async def run(tag, folder, renders, budget=240, jobs=8, repo="kavopdf/app", slice_n=0,
              names=None):
    from sarvam_tools import (GOOGLEDRIVE_UPLOAD_FROM_URL, GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE,
                              GOOGLEDRIVE_TRASH_FILE)
    os.makedirs(renders, exist_ok=True)
    eng = engine_now()
    # `names` renders an explicit list. A run that is re-measuring a KNOWN set - the documents a
    # class names - must not be handed the first N in sort order, which is a different set on every
    # corpus and can be all clean. Added 11 Dec by the fixer, which had to re-measure 21 refused
    # documents and had no way to say which 21.
    if names:
        names = [n for n in names
                 if os.path.exists(os.path.join(DOCX, n + ".docx"))
                 and os.path.exists(os.path.join(CORPUS, n + ".pdf"))
                 and not (os.path.exists(os.path.join(renders, n + ".pdf"))
                          and os.path.getsize(os.path.join(renders, n + ".pdf")) > 1000)]
    else:
        names = todo(eng, renders)
    if slice_n:
        names = names[:slice_n]
    if not names:
        print("nothing to do - every render is on disk or every verdict is on %s" % eng[:16])
        return 0
    base = "https://github.com/%s/releases/download/%s/" % (repo, tag)
    print("%d documents need a Google render on engine %s" % (len(names), eng[:16]))

    sem = asyncio.Semaphore(jobs)
    t0 = time.time()
    stats = {"ok": 0, "skip-budget": 0}
    fails = {}

    def fail(k):
        fails[k] = fails.get(k, 0) + 1

    async def one(n):
        async with sem:
            if time.time() - t0 > budget:
                stats["skip-budget"] += 1
                return
            try:
                r = await GOOGLEDRIVE_UPLOAD_FROM_URL(
                    source_url=base + n + ".docx", name=n, mime_type=DOC_MIME,
                    parent_folder_id=folder)
            except Exception as e:
                fail("upload:" + type(e).__name__)
                return
            did = (r or {}).get("id") or ((r or {}).get("file") or {}).get("id")
            if not did:
                fail("upload:no-id")
                return
            try:
                ex = await GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=did,
                                                                    mimeType="application/pdf")
            except Exception as e:
                fail("export:" + type(e).__name__)
                await _trash(GOOGLEDRIVE_TRASH_FILE, did)
                return
            arts = (ex or {}).get("artifacts") or []
            if not arts or not arts[0].get("workspace_path"):
                fail("export:no-artifact")
                await _trash(GOOGLEDRIVE_TRASH_FILE, did)
                return
            try:
                with open(arts[0]["workspace_path"], "rb") as f:
                    data = f.read()
                if len(data) < 1000:
                    fail("export:empty")
                    await _trash(GOOGLEDRIVE_TRASH_FILE, did)
                    return
                with open(os.path.join(renders, n + ".pdf"), "wb") as f:
                    f.write(data)
            except Exception as e:
                fail("write:" + type(e).__name__)
                await _trash(GOOGLEDRIVE_TRASH_FILE, did)
                return
            await _trash(GOOGLEDRIVE_TRASH_FILE, did)
            stats["ok"] += 1

    await asyncio.gather(*[one(n) for n in names])
    left = len(todo(eng, renders))
    print("rendered %d | left on disk to do %d | %s | %.0fs"
          % (stats["ok"], left, fails or "no failures", time.time() - t0))
    return stats["ok"]


async def _trash(tool, fid):
    try:
        await tool(fileId=fid)
    except Exception:
        pass


if __name__ == "__main__":
    print(__doc__)
    sys.exit(0)
