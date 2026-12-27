#!/usr/bin/env python3
"""gcache.py - save the Google export PDF of a stem locally, so a check-side change can be
re-scored offline without another Drive round trip.

    python3 gcache.py --tag p2w-colsplit-27dec --suffix gexp27dec --stems a,b,c
    python3 gcache.py --stems-from file.txt --jobs 4

Writes /scratch/work/gexp/<stem>.pdf. Same upload -> convert -> export path gcheck.py uses.
"""
import argparse, asyncio, os, sys, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
FOLDER = "1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA"
REPO = "kavopdf/app"
DEST = os.environ.get("P2W_GEXP", "/scratch/work/gexp")


async def one(stem, suffix, tag, jobsem):
    from sarvam_tools import (GOOGLEDRIVE_UPLOAD_FROM_URL, GOOGLEDRIVE_COPY_FILE_ADVANCED,
                              GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE, GOOGLEDRIVE_DELETE_FILE)
    async with jobsem:
        name = "%s__%s" % (stem, suffix)
        base = "https://github.com/%s/releases/download/%s/" % (REPO, tag)
        made = []
        try:
            up = await GOOGLEDRIVE_UPLOAD_FROM_URL(
                source_url=base + stem + ".docx", name=name,
                mime_type="application/vnd.google-apps.document", parent_folder_id=FOLDER)
            fid = (up or {}).get("id") or ((up or {}).get("file") or {}).get("id")
            if not fid:
                return stem, "no-upload-id"
            made.append(fid)
            c = await GOOGLEDRIVE_COPY_FILE_ADVANCED(
                fileId=fid, name=name, mimeType="application/vnd.google-apps.document")
            did = (c or {}).get("id")
            if not did:
                return stem, "convert"
            made.append(did)
            e = await GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(
                fileId=did, mimeType="application/pdf")
            arts = (e or {}).get("artifacts") or []
            if not arts:
                return stem, "no-artifact"
            wp = arts[0]["workspace_path"]
            os.makedirs(DEST, exist_ok=True)
            shutil.copy(wp, os.path.join(DEST, stem + ".pdf"))
            return stem, None
        except Exception as ex:
            return stem, type(ex).__name__ + ":" + str(ex)[:120]
        finally:
            for f in made:
                try:
                    await GOOGLEDRIVE_DELETE_FILE(fileId=f)
                except Exception:
                    pass


async def run(a):
    stems = [s.strip() for s in a.stems.split(",") if s.strip()]
    if a.stems_from:
        stems += [s.strip() for s in open(a.stems_from).read().split() if s.strip()]
    stems = list(dict.fromkeys(stems))
    sem = asyncio.Semaphore(a.jobs)
    res = await asyncio.gather(*[one(s, a.suffix, a.tag, sem) for s in stems])
    bad = 0
    for stem, why in res:
        if why:
            bad += 1
            print("%-45s FAILED %s" % (stem, why), file=sys.stderr)
        else:
            print("%-45s cached" % stem)
    print("cached %d of %d" % (len(stems) - bad, len(stems)))
    return 1 if bad else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--suffix", required=True)
    ap.add_argument("--stems", default="")
    ap.add_argument("--stems-from", default="")
    ap.add_argument("--jobs", type=int, default=4)
    sys.exit(asyncio.run(run(ap.parse_args())))
