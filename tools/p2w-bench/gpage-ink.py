#!/usr/bin/env python3
"""gpage-ink.py - Google page count AND per-page ink extents for a set of staged .docx.

WHY THIS EXISTS. Every page-count finding in this directory quotes a COUNT, and a count cannot say
whether a surplus sheet carries a paragraph or is a counter. `gpage-local.py` prints the count and
the last page's bottom; a refusal whose surplus page holds a 2.2 pt block and one that holds 116 pt
of real content need different fixes and read the same. This prints every page's first and last ink
y, so the surplus is a height.

The upload path is the platform one: `upload(toolkit="google_drive", tool_slug=
"GOOGLEDRIVE_UPLOAD_FILE", path="/scratch/output/...")` returns an s3key, which is what this file
takes. `GOOGLEDRIVE_UPLOAD_FILE` rejects a local path ("the file key does not belong to this project
or session") - measured 14 Dec, recorded in gpage-local.py's header.

USAGE
    cat > keys.json <<'EOF'
    {"base_041122": "project_scope/.../files/abc.docx"}
    EOF
    python3 tools/p2w-bench/gpage-ink.py keys.json

Prints one line per tag: page count, then (page, first ink y, last ink y, block count) per page.
Keeps the export at /scratch/work/gink-<tag>.pdf for a content comparison, and deletes every Drive
file it made, in a finally, including on failure.
"""
import asyncio, json, sys

FOLDER = "1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA"
DOCX = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
GDOC = "application/vnd.google-apps.document"


async def one(tag, s3key, keep=True):
    from sarvam_tools import (GOOGLEDRIVE_UPLOAD_FILE, GOOGLEDRIVE_COPY_FILE_ADVANCED,
                              GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE, GOOGLEDRIVE_DELETE_FILE)
    made = []
    try:
        up = await GOOGLEDRIVE_UPLOAD_FILE(
            file_to_upload={"name": "%s.docx" % tag, "mimetype": DOCX, "s3key": s3key},
            folder_to_upload_to=FOLDER)
        r = up if isinstance(up, dict) else {}
        fid = r.get("id") or (r.get("file") or {}).get("id")
        if not fid:
            return tag, None, "upload no id %s" % list(r)[:5]
        made.append(fid)
        c = await GOOGLEDRIVE_COPY_FILE_ADVANCED(fileId=fid, name=tag, mimeType=GDOC)
        did = (c or {}).get("id")
        if not did:
            return tag, None, "no gdoc id"
        made.append(did)
        e = await GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=did, mimeType="application/pdf")
        arts = (e or {}).get("artifacts") or []
        if not arts:
            return tag, None, "no artifact"
        p = "/scratch/work/gink-%s.pdf" % tag
        with open(arts[0]["workspace_path"], "rb") as f, open(p, "wb") as g:
            g.write(f.read())
        import pymupdf
        d = pymupdf.open(p)
        rows = []
        for i, pg in enumerate(d, 1):
            bl = pg.get_text("blocks")
            ys = [b[1] for b in bl] + [b[3] for b in bl]
            rows.append((i, round(min(ys), 1) if ys else 0.0, round(max(ys), 1) if ys else 0.0,
                         len(bl)))
        n = d.page_count
        d.close()
        return tag, n, rows
    except Exception as ex:
        return tag, None, "%s: %s" % (type(ex).__name__, str(ex)[:160])
    finally:
        for fid in made:
            try:
                await GOOGLEDRIVE_DELETE_FILE(fileId=fid)
            except Exception:
                pass


async def main(path):
    m = json.load(open(path, encoding="utf-8"))
    out = await asyncio.gather(*[one(t, k) for t, k in m.items()], return_exceptions=True)
    for r in out:
        if isinstance(r, BaseException):
            print("EXC", r); continue
        tag, n, info = r
        print("%-46s pages=%s  %s" % (tag, n, info))

asyncio.run(main(sys.argv[1]))
