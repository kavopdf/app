#!/usr/bin/env python3
"""gprobe.py - render ONE docx through Google Docs and save the exported PDF locally.

Same four Drive calls gcheck.py makes, but it does NOT call gverify.collect, so it writes no
record into benchmarks/gverify and cannot stamp a verdict with an engine that did not produce
the bytes. For synthetic probes only.
"""
import asyncio
import os
import sys

FOLDER = "1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA"


async def main(url, name, out):
    from sarvam_tools import (GOOGLEDRIVE_UPLOAD_FROM_URL, GOOGLEDRIVE_FIND_FILE,
                              GOOGLEDRIVE_COPY_FILE_ADVANCED,
                              GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE,
                              GOOGLEDRIVE_DELETE_FILE)
    made = []
    up = await GOOGLEDRIVE_UPLOAD_FROM_URL(
        source_url=url, name=name,
        mime_type="application/vnd.google-apps.document", parent_folder_id=FOLDER)
    fid = (up or {}).get("id") or ((up or {}).get("file") or {}).get("id")
    if not fid:
        r = await GOOGLEDRIVE_FIND_FILE(
            query="name = '%s' and '%s' in parents" % (name, FOLDER), fields="files(id,name)")
        fs = (r or {}).get("files") or []
        fid = fs[0]["id"] if fs else None
    print("upload id", fid)
    if not fid:
        return 1
    made.append(fid)
    try:
        c = await GOOGLEDRIVE_COPY_FILE_ADVANCED(
            fileId=fid, name=name, mimeType="application/vnd.google-apps.document")
        did = (c or {}).get("id")
        print("convert id", did)
        if not did:
            return 1
        made.append(did)
        e = await GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(
            fileId=did, mimeType="application/pdf")
        arts = (e or {}).get("artifacts") or []
        print("artifacts", [a.get("workspace_path") for a in arts])
        if not arts:
            return 1
        src = arts[0]["workspace_path"]
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        with open(src, "rb") as f, open(out, "wb") as g:
            g.write(f.read())
        print("saved", out, os.path.getsize(out), "bytes")
        return 0
    finally:
        for i in made:
            try:
                await GOOGLEDRIVE_DELETE_FILE(fileId=i)
            except Exception as ex:
                print("delete failed", i, ex)


if __name__ == "__main__":
    sys.exit(asyncio.run(main(sys.argv[1], sys.argv[2], sys.argv[3])))
