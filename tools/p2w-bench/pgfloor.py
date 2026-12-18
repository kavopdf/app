#!/usr/bin/env python3
"""pgfloor.py - measure what Google Docs charges for ONE hairline paragraph.

The engine writes a line's pitch as w:before plus a hairline w:line="1" w:lineRule="exact".
LibreOffice and Word honour "exact"; Google Docs does not, and lays its own line box. The
per-paragraph charge Google actually applies is the single unknown behind every page-count arm
in this repo, and nothing has measured it directly: the dose probes only reproduce the page
COUNT, which many charges can do.

Method: a document of N paragraphs, every one identical, each at a known declared height.
Export Google's own PDF and read the y of the first and the Nth paragraph's text. The advance
per paragraph is (y_N - y_1)/(N-1). The charge is that minus what the engine declares.

Usage:  python3 pgfloor.py keys.json
"""
import asyncio, json, sys, os

FOLDER = "1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA"
DOCX = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
GDOC = "application/vnd.google-apps.document"


async def one(tag, s3key, declared_tw, keep=False):
    from sarvam_tools import (GOOGLEDRIVE_UPLOAD_FILE, GOOGLEDRIVE_COPY_FILE_ADVANCED,
                              GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE, GOOGLEDRIVE_DELETE_FILE)
    made = []
    try:
        up = await GOOGLEDRIVE_UPLOAD_FILE(
            file_to_upload={"name": "%s.docx" % tag, "mimetype": DOCX, "s3key": s3key},
            folder_to_upload_to=FOLDER)
        fid = (up or {}).get("id") or ((up or {}).get("file") or {}).get("id")
        if not fid:
            return tag, None, "upload returned no id: %s" % list(up or {})[:6]
        made.append(fid)
        c = await GOOGLEDRIVE_COPY_FILE_ADVANCED(fileId=fid, name=tag, mimeType=GDOC)
        did = (c or {}).get("id")
        if not did:
            return tag, None, "copy->Doc returned no id"
        made.append(did)
        e = await GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=did, mimeType="application/pdf")
        arts = (e or {}).get("artifacts") or []
        if not arts:
            return tag, None, "export returned no artifact"
        p = "/scratch/work/pgfloor-%s.pdf" % tag
        with open(arts[0]["workspace_path"], "rb") as f, open(p, "wb") as g:
            g.write(f.read())
        import pymupdf
        d = pymupdf.open(p)
        n = d.page_count
        # every 'X' in reading order, with its page and baseline
        marks = []
        for pi in range(n):
            for b in d[pi].get_text("dict")["blocks"]:
                for l in b.get("lines", []):
                    for s in l.get("spans", []):
                        if "X" in s["text"]:
                            marks.append((pi, s["origin"][1]))
        d.close()
        if len(marks) < 2:
            return tag, n, "only %d marks found in the export" % len(marks)
        # advance per paragraph, taken page by page and stitched with the page height
        h = 841.89
        first, last = marks[0], marks[-1]
        span_pages = last[0] - first[0]
        advance = ((span_pages * h) + last[1] - first[1]) / (len(marks) - 1)
        charge_pt = advance - declared_tw / 20.0
        return tag, n, ("pages=%d marks=%d first=(p%d,%.2f) last=(p%d,%.2f) "
                        "advance=%.3fpt declared=%.3fpt GOOGLE_CHARGE=%.3fpt (%.1f tw)"
                        % (n, len(marks), first[0] + 1, first[1], last[0] + 1, last[1],
                           advance, declared_tw / 20.0, charge_pt, charge_pt * 20))
    except Exception as ex:
        return tag, None, "%s: %s" % (type(ex).__name__, str(ex)[:160])
    finally:
        if not keep:
            for f in made:
                try:
                    await GOOGLEDRIVE_DELETE_FILE(fileId=f)
                except Exception:
                    pass


async def main(path):
    spec = json.load(open(path, encoding="utf-8"))
    jobs = [(t, v["s3key"], v["declared_tw"]) for t, v in spec.items()]
    out = await asyncio.gather(*[one(t, k, d) for t, k, d in jobs], return_exceptions=True)
    bad = 0
    for r in out:
        if isinstance(r, BaseException):
            print("EXC", r); bad += 1; continue
        tag, n, why = r
        print("%-26s %s" % (tag, why))
        if n is None:
            bad += 1
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main(sys.argv[1])))
