#!/usr/bin/env python3
"""gpage.py - how many pages Google Docs makes of a .docx, by a name nobody else is using.

WHY THIS EXISTS. `refresh-google.py` resolves a document with

    GOOGLEDRIVE_FIND_FILE(query="name = '<stem>.docx' and '<folder>' in parents")   ->  fs[0]

and `fs[0]` is ONE of however many files carry that name. The staging folder is not emptied
between runs, so the second upload of a stem does not replace the first - it sits beside it, and
the next render measures whichever one the API happens to list first.

Measured 13 Dec: three different engine builds were uploaded under the same 20 names, each was
rendered, and all three reported the SAME page counts - 19, 21, 4, 3, 3 - because all three
round trips exported the FIRST upload. A run reading that would have concluded that two constructs
it never measured had been refuted. A measurement that cannot tell two builds apart is not a
measurement.

So this tool never reuses a name: every upload is `<stem>__<suffix>`, it finds and exports exactly
that, and it deletes what it made when it is done. The suffix is the caller's label for the arm.

USAGE
    gpage.py --tag <release tag> --suffix arm3 --stems 320_balance_sheet_statutory,341_shipping_manifest
    gpage.py --tag <tag> --suffix arm3 --stems-from /scratch/work/ref20.txt
    gpage.py --tag <tag> --suffix arm3 --stems-from FILE --keep     # leave the Drive copies

The release assets must already exist: `gh release upload <tag> /scratch/work/p2w/out/*.docx`.

EXIT 0 measured every stem | 1 a stem could not be measured (named on stderr)
"""
import argparse
import asyncio
import json
import os
import sys

FOLDER_DEFAULT = "1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA"


def docx_defect(url):
    """Why this .docx will not open, or None if it will.

    Google answers 400 for a body it cannot import, and so does a zip with a missing part, and so
    does an XML part with one unclosed tag. All three used to reach the caller as the same
    "GOOGLEDRIVE_UPLOAD_FROM_URL: an error occurred", which is a message about the transport for a
    defect in the document. Measured 14 Dec 2026 on a published control: the parse error was
    "Opening and ending tag mismatch: tc line 1 and txbxContent" and the run before had read the
    400 as an outage.
    """
    import io
    import urllib.request
    import zipfile
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            data = r.read()
    except Exception as ex:
        return None            # cannot fetch it here: say nothing about the document
    try:
        z = zipfile.ZipFile(io.BytesIO(data))
    except Exception as ex:
        return "not a zip: %s" % str(ex)[:90]
    bad = z.testzip()
    if bad:
        return "corrupt part %s" % bad
    if "word/document.xml" not in z.namelist():
        return "no word/document.xml"
    from lxml import etree
    for part in z.namelist():
        if not part.endswith(".xml") and not part.endswith(".rels"):
            continue
        try:
            etree.fromstring(z.read(part))
        except Exception as ex:
            return "%s: %s" % (part, str(ex)[:110])
    return None


async def measure(stem, suffix, tag, repo, folder, jobs, keep):
    from sarvam_tools import (GOOGLEDRIVE_UPLOAD_FROM_URL, GOOGLEDRIVE_FIND_FILE,
                              GOOGLEDRIVE_COPY_FILE_ADVANCED, GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE,
                              GOOGLEDRIVE_DELETE_FILE)
    base = "https://github.com/%s/releases/download/%s/" % (repo, tag)
    name = "%s__%s" % (stem, suffix)
    made = []
    try:
        up = await GOOGLEDRIVE_UPLOAD_FROM_URL(
            source_url=base + stem + ".docx", name=name,
            mime_type="application/vnd.google-apps.document", parent_folder_id=folder)
        fid = (up or {}).get("id") or ((up or {}).get("file") or {}).get("id")
        if not fid:
            r = await GOOGLEDRIVE_FIND_FILE(
                query="name = '%s' and '%s' in parents" % (name, folder), fields="files(id,name)")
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
        with open(arts[0]["workspace_path"], "rb") as f:
            data = f.read()
        p = "/scratch/work/gpage-%s-%s.pdf" % (suffix, stem)
        with open(p, "wb") as f:
            f.write(data)
        import pymupdf
        d = pymupdf.open(p)
        n = d.page_count
        d.close()
        return stem, n, None
    except Exception as ex:
        # A 400 FROM DRIVE IS NOT ALWAYS DRIVE. Measured 14 Dec: the 11:56 run published a
        # "shape-free control" whose word/document.xml had an unclosed txbxContent, Google answered
        # 400, and the run recorded "GOOGLEDRIVE_UPLOAD_FROM_URL failed twice" and stopped - a whole
        # attempt lost to a message that named the transport instead of the document. So before this
        # reports anything about Drive, it opens the arm and parses it.
        why = docx_defect(base + stem + ".docx")
        if why:
            return stem, None, "docx-malformed: " + why
        return stem, None, type(ex).__name__ + ":" + str(ex)[:80]
    finally:
        if not keep:
            for fid in made:
                try:
                    await GOOGLEDRIVE_DELETE_FILE(fileId=fid)
                except Exception:
                    pass


async def run(a):
    stems = [s.strip() for s in a.stems.split(",") if s.strip()] if a.stems else []
    if a.stems_from:
        stems += [s.strip() for s in open(a.stems_from, encoding="utf-8").read().split() if s.strip()]
    stems = list(dict.fromkeys(stems))
    if not stems:
        print("no stems given", file=sys.stderr)
        return 1
    sem = asyncio.Semaphore(a.jobs)

    async def one(s):
        async with sem:
            return await measure(s, a.suffix, a.tag, a.repo, a.folder, a.jobs, a.keep)

    res = await asyncio.gather(*[one(s) for s in stems])
    bad = 0
    out = {}
    for stem, pages, err in res:
        if pages is None:
            bad += 1
            print("%-45s FAILED %s" % (stem, err), file=sys.stderr)
        else:
            out[stem] = pages
            print("%-45s %d" % (stem, pages))
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=1, sort_keys=True)
        print("wrote %s (%d documents)" % (a.json, len(out)))
    return 1 if bad else 0


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--suffix", required=True, help="the arm's label; must be new for every build")
    ap.add_argument("--repo", default="kavopdf/app")
    ap.add_argument("--folder", default=FOLDER_DEFAULT)
    ap.add_argument("--stems", default="")
    ap.add_argument("--stems-from", default="")
    ap.add_argument("--jobs", type=int, default=5)
    ap.add_argument("--keep", action="store_true", help="leave the Drive copies behind")
    ap.add_argument("--json", default="", help="write {stem: pages} here")
    return asyncio.run(run(ap.parse_args(argv)))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
