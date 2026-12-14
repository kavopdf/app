#!/usr/bin/env python3
"""gpage-local.py - how many pages Google Docs makes of a .docx that exists only in this sandbox.

WHY THIS EXISTS. `gpage.py` measures an arm by uploading it from a **published GitHub release
asset**, and `GOOGLEDRIVE_UPLOAD_FROM_URL` is the only Drive entry point it uses. That leaves a run
with a locally built .docx and no release tag with two bad options: publish a release for a throwaway
arm, or skip the Google leg. Measured 14 Dec, the run that wrote
`FINDINGS/401-MODEL-UNDERCHARGE-IS-THE-FULL-SHEET-PANEL-14DEC-agent.md` skipped it and said so:

    "No Google render. I could not put an arm in front of Google Docs from this sandbox:
     GOOGLEDRIVE_UPLOAD_FILE will only accept a file key produced by this session's own download
     path (it answered 403 'the file key does not belong to this project or session' for a local
     /scratch path)"

That 403 is correct and it is not the end of the road: the platform `upload` tool turns a sandbox
file into exactly that file key. So the path is

    agent:  upload(toolkit="google_drive", tool_slug="GOOGLEDRIVE_UPLOAD_FILE",
                   path="/scratch/output/<file>.docx")        -> {"s3key": ...}
    tool:   this file, with that s3key                              -> page count

`upload` is a platform tool and cannot be called from inside a program, so the s3keys are handed in
on the command line as a JSON map. Everything after that is ordinary Drive.

USAGE

    # 1. copy the arms somewhere the platform upload tool can see them (it only sends saved files)
    mkdir -p /scratch/output/arm && cp /scratch/work/p2w/out/300_prescription_rx.docx /scratch/output/arm/

    # 2. one `upload` call per file, then write the map it returns
    cat > /scratch/work/keys.json <<'EOF'
    {"arm_300": "project_scope/.../files/abc.docx", "head_300": "project_scope/.../files/def.docx"}
    EOF

    # 3. measure
    python3 tools/p2w-bench/gpage-local.py --keys /scratch/work/keys.json

    # or one at a time
    python3 tools/p2w-bench/gpage-local.py --tag arm_300 --s3key project_scope/.../files/abc.docx

The upload name is `<tag>.docx` and the tag must be unique per arm per run - the same rule gpage.py
exists for: a re-used stem measures the FIRST upload and a number from a re-used stem is not a
number. Every file this tool creates in Drive is deleted in a `finally`, including on failure, and
it never writes to the Drive root: the folder is the staging folder, passed or defaulted.

EXIT 0 measured every arm | 1 an arm could not be measured (named on stdout)
"""
import argparse
import asyncio
import json
import sys

FOLDER_DEFAULT = "1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA"
DOCX = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
GDOC = "application/vnd.google-apps.document"


async def one(tag, s3key, folder, keep):
    from sarvam_tools import (GOOGLEDRIVE_UPLOAD_FILE, GOOGLEDRIVE_COPY_FILE_ADVANCED,
                              GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE, GOOGLEDRIVE_DELETE_FILE)
    made = []
    try:
        up = await GOOGLEDRIVE_UPLOAD_FILE(
            file_to_upload={"name": "%s.docx" % tag, "mimetype": DOCX, "s3key": s3key},
            folder_to_upload_to=folder)
        r = up if isinstance(up, dict) else {}
        fid = r.get("id") or (r.get("file") or {}).get("id")
        if not fid:
            return tag, None, "upload returned no id (keys: %s)" % list(r)[:6]
        made.append(fid)
        c = await GOOGLEDRIVE_COPY_FILE_ADVANCED(fileId=fid, name=tag, mimeType=GDOC)
        did = (c or {}).get("id")
        if not did:
            return tag, None, "convert to a Google Doc returned no id"
        made.append(did)
        e = await GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=did, mimeType="application/pdf")
        arts = (e or {}).get("artifacts") or []
        if not arts:
            return tag, None, "export returned no artifact"
        p = "/scratch/work/gpage-local-%s.pdf" % tag
        with open(arts[0]["workspace_path"], "rb") as f, open(p, "wb") as g:
            g.write(f.read())
        import pymupdf
        d = pymupdf.open(p)
        n = d.page_count
        # The last page's ink extent is the second reading: a surplus sheet is usually empty or
        # carries one footer line, and that is what tells "one page too many" from "one page of
        # real content". 0.0 means the page drew nothing at all.
        last = d[n - 1]
        ymax = max([b[3] for b in last.get_text("blocks")], default=0.0)
        d.close()
        return tag, n, "lastpage_ink_bottom=%.1fpt export=%s" % (ymax, p)
    except Exception as ex:
        return tag, None, "%s: %s" % (type(ex).__name__, str(ex)[:140])
    finally:
        if not keep:
            for fid in made:
                try:
                    await GOOGLEDRIVE_DELETE_FILE(fileId=fid)
                except Exception:
                    pass


async def main(a):
    jobs = []
    if a.keys:
        m = json.load(open(a.keys, encoding="utf-8"))
        jobs = [(k, v) for k, v in m.items()]
    if a.tag:
        jobs.append((a.tag, a.s3key))
    if not jobs:
        print("nothing to measure: pass --keys FILE or --tag/--s3key", file=sys.stderr)
        return 2
    out = await asyncio.gather(*[one(t, k, a.folder, a.keep) for t, k in jobs],
                               return_exceptions=True)
    bad = 0
    for r in out:
        if isinstance(r, BaseException):
            print("EXC %s" % r)
            bad += 1
            continue
        tag, n, why = r
        print("%-40s %s  %s" % (tag, "%-3s" % n if n is not None else "ERR", why))
        if n is None:
            bad += 1
    return 1 if bad else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--keys", help="JSON file: {tag: s3key}")
    ap.add_argument("--tag")
    ap.add_argument("--s3key")
    ap.add_argument("--folder", default=FOLDER_DEFAULT,
                    help="Drive staging folder (never the root)")
    ap.add_argument("--keep", action="store_true", help="leave the Drive copies")
    a = ap.parse_args()
    sys.exit(asyncio.run(main(a)))
