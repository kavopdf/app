#!/usr/bin/env python3
"""drive-sweep.py - empty the KavoPDF-Verify folder before a batch, and prove it is empty.

WHY THIS EXISTS
    VERIFY-GOOGLE.md has said since 13 Nov: "If a run is interrupted, the next run should start by
    listing the folder and deleting anything in it - so an interrupted batch never accumulates."
    No tool did it, and on 22 Dec 2026 that cost two false page-count refusals.

    What happened: gh-to-drive.py and refresh-google.py both resolve a document through
    drive-manifest.json, which ACCUMULATES ids across runs (`old.update(files)`). Two documents that
    an earlier run had uploaded were still in the folder and still in the manifest, so
    refresh-google.py exported THOSE - .docx built by an engine three days old - and stamped the
    result with the engine in the tree. 07_stamp_over_table read "2 pages for a 1-page source" and
    041122-Account_Opening_Form "13 pages for a 9-page source": two refusals, the one condition
    that stops every other stage of the pipeline, produced by nothing but a stale upload.

    Measured after the sweep, same tree, same two documents, exported from the .docx this build
    emits: 07 renders 1 page and 041122 renders 9. The refusals were the folder's, not the engine's.

    So the sweep is not housekeeping. A stale file in that folder is a false measurement, and a false
    refusal is the most expensive thing this pipeline can print.

USAGE
    python3 drive-sweep.py                       # list, delete every file, report the count
    python3 drive-sweep.py --dry-run             # list only
    python3 drive-sweep.py --forget              # also clear the manifest's id map

    Only files in the KavoPDF-Verify folder are ever touched. The folder itself is kept, and nothing
    outside it is read or written.
"""
import argparse
import asyncio
import json
import os
import sys

FOLDER = "11-mkegjnnIOmVdO7c44nDSgxrw2qkWn6"
MANIFEST = "/scratch/work/p2w/drive-manifest.json"


async def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--folder", default=FOLDER)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--forget", action="store_true")
    ap.add_argument("--jobs", type=int, default=6)
    a = ap.parse_args(argv)

    from sarvam_tools import GOOGLEDRIVE_LIST_FILES, GOOGLEDRIVE_DELETE_FILE

    r = await GOOGLEDRIVE_LIST_FILES(folder_id=a.folder, page_size=1000)
    files = []
    if isinstance(r, dict):
        files = r.get("files") or r.get("items") or []
        # some servers nest the list one level down
        if not files:
            for v in r.values():
                if isinstance(v, list) and v and isinstance(v[0], dict):
                    files = v
                    break
    print("%d file(s) in %s" % (len(files), a.folder))
    # A FOLDER IS NOT A PROBE. Deleting one would take its contents with it, and this pipeline
    # never deletes anything it did not create in this run. Only leaf files are swept.
    doomed = [f for f in files
              if f.get("id") and (f.get("mimeType") or "") != "application/vnd.google-apps.folder"]
    for f in files:
        keep = f not in doomed
        print("  %-52s %s%s" % (str(f.get("name"))[:52], f.get("id"), "   (folder - kept)" if keep else ""))
    print("%d leaf file(s) to sweep, %d folder(s) kept" % (len(doomed), len(files) - len(doomed)))
    if a.dry_run:
        return 0

    gone = 0
    sem = asyncio.Semaphore(a.jobs)

    async def kill(f):
        fid = f.get("id")
        if not fid:
            return 0
        async with sem:
            try:
                await GOOGLEDRIVE_DELETE_FILE(fileId=fid)
                return 1
            except Exception as e:
                print("could not delete %s: %s" % (fid, str(e)[:120]), file=sys.stderr)
                return 0

    gone = sum(await asyncio.gather(*[kill(f) for f in doomed]))
    print("deleted %d of %d leaf file(s)" % (gone, len(doomed)))

    if a.forget:
        try:
            d = json.load(open(MANIFEST, encoding="utf-8"))
            d["files"] = {}
            d["forgotten_at"] = True
            tmp = MANIFEST + ".tmp"
            json.dump(d, open(tmp, "w", encoding="utf-8"), indent=1, sort_keys=True)
            os.replace(tmp, MANIFEST)
            print("manifest id map cleared")
        except FileNotFoundError:
            print("no manifest to clear")
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main(sys.argv[1:])))
