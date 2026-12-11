#!/usr/bin/env python3
"""gmeasure.py - put ONE .docx through Google Docs and read where Google lays it.

WHY THIS EXISTS. Every page-count arm this pipeline has landed or refuted was decided by a
byte-level experiment that had to be hand-assembled: edit a .docx, get it into Drive, convert it
to a Doc, export a PDF, count pages, and - when the page count did not move - open the export and
find out whether Google laid the document differently at all. On 12 Dec four such variants
(`tcPr/noWrap`, `tblLayout autofit` with no `tcW`/`gridCol`, `trHeight hRule="exact"`, and a
control) were built and measured by hand, and the only thing that made them conclusive was that
the four exports came back BYTE-IDENTICAL in layout. That check was an ad-hoc `python3 - <<EOF`.

This tool is that loop, and it answers the question a page-count arm actually asks:

    did Google's layout move, and if it did not, is the lever dead?

It is NOT a scorer. `gverify.py` scores; this only counts pages and reports where the ink sits.
A page-count refusal is decided on the page count alone, so that is what it prints first.

TWO HALVES, because the upload step is not importable from a sandbox program.

 1. The platform `upload` tool must turn a local file into an s3key first - a program cannot do it:

        upload(toolkit="googledrive", tool_slug="GOOGLEDRIVE_UPLOAD_FILE",
               path="/scratch/output/my-variant.docx")
        -> {"name": ..., "mimetype": ..., "s3key": "project_scope/.../files/xxxx.docx"}

    then

        python3 tools/p2w-bench/gmeasure.py --drive my-variant.docx <s3key> [--folder <id>]

    which uploads it into the experiment folder, copies it to a Google Doc, exports the PDF into
    /scratch/work/exp/, and then analyses it.

 2. `--analyze <name> <exported.pdf>` on a PDF you already have (a render from an earlier run, or
    one this tool saved) prints the same report with no Drive traffic at all.

WHAT THE REPORT SAYS, and why each line is there:

    pages      source N -> Google M. This is the refusal, and nothing else in the report can
               overturn it: a document at the wrong page count scores nothing.
    ink        the source's own lowest ink, and Google's, per page. A page Google breaks is
               usually a page whose content is spread over MORE points than the source drew - not
               one that is a hair too tall. 12 Dec, eq-matrix-05: source 68.8..496.8 (428 pt of
               content), Google page 1 83.4..815.6 (732 pt) plus 79 pt on page 2 - 811 pt for the
               same 149 words. That is a layout difference, not an overrun.
    lines      the source's lines and Google's lines side by side, matched by order. When a source
               line has no Google line and two Google lines carry its words, the construct that
               split it is the defect. 12 Dec, eq-matrix-05: the source's `a11 a12` is one line at
               y=132.3; Google lays `a` at 184.3 and `11` at 197.7 - one cell per line.

WHY THE `lines` TABLE MATTERS MORE THAN THE PAGE COUNT. A page-count arm that only counts pages
cannot tell "Google laid it the same and it is 3 pt too tall" from "Google laid it twice as tall",
and those two need opposite fixes. Every arm in FINDINGS/ that was refuted for "not moving the
page count" would have been refuted in one line by this table.

NOTHING IS WRITTEN OUTSIDE /scratch/work/exp. No document in Drive is deleted, moved or overwritten;
each variant becomes a new Doc named after its file, in a folder of the run's own.

USAGE
    python3 tools/p2w-bench/gmeasure.py --analyze eq-matrix-05 /scratch/work/exp/my-export.pdf
    python3 tools/p2w-bench/gmeasure.py --drive exp12dec-eq-nowrap.docx project_scope/.../x.docx
    python3 tools/p2w-bench/gmeasure.py --drive a.docx <s3> --drive b.docx <s3>   # one run, many
    python3 tools/p2w-bench/gmeasure.py --folder            # print the experiment folder id in use

Exit codes: 0 the render was produced and analysed, 2 nothing to do or a missing input,
3 Drive or export failed (the message names which step).
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CORPUS = "/scratch/work/p2w/corpus"
OUT = "/scratch/work/p2w/out"
EXP = "/scratch/work/exp"
# The corpus folder every measured .docx already lives in. The experiment folder is created INSIDE
# it rather than at the Drive root, because a file in the user's Drive root is forbidden and a
# subfolder is a container, not a corpus document: refresh-google.py looks documents up by
# "'<folder>' in parents", so a subfolder can never be mistaken for one.
CORPUS_FOLDER = "1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA"
EXP_FOLDER_NAME = "p2w-exp-12dec"
DOCX_MIME = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
DOC_MIME = "application/vnd.google-apps.document"


def _fitz():
    try:
        import pymupdf as fitz
    except ImportError:
        import fitz
    return fitz


def _lines(page, tol=3.0):
    """One entry per drawn line: (y, text). Words within `tol` points of the previous y share it."""
    ws = sorted(page.get_text("words"), key=lambda w: (round(w[1], 0), w[0]))
    out = []
    for w in ws:
        if out and abs(w[1] - out[-1][0]) < tol:
            out[-1][1].append(w[4])
        else:
            out.append([w[1], [w[4]]])
    return [(round(y, 1), " ".join(t)) for y, t in out]


def _extent(page):
    ws = page.get_text("words")
    if not ws:
        return None
    return (round(min(w[1] for w in ws), 1), round(max(w[3] for w in ws), 1),
            round(min(w[0] for w in ws), 1), round(max(w[2] for w in ws), 1), len(ws))


def analyse(name, render_pdf, show_lines=40):
    """Print the page-count verdict and, when it is refused, where the two layouts part company."""
    fitz = _fitz()
    src = os.path.join(CORPUS, name + ".pdf")
    if not os.path.exists(src):
        print("no source PDF for %s at %s - cannot say whether the page count is right" % (name, src))
        return 2
    s = fitz.open(src)
    g = fitz.open(render_pdf)
    print("%s" % name)
    print("  pages      source %d -> Google %d%s"
          % (s.page_count, g.page_count,
             "   REFUSED (page count)" if s.page_count != g.page_count else "   page count matches"))
    for tag, d in (("source", s), ("Google", g)):
        for i, pg in enumerate(d):
            e = _extent(pg)
            if e is None:
                print("  %-7s page %d  EMPTY" % (tag, i + 1))
                continue
            print("  %-7s page %d  words %-4d  y %6.1f .. %6.1f  (%.1f pt of content)  x %.1f .. %.1f"
                  % (tag, i + 1, e[4], e[0], e[1], e[1] - e[0], e[2], e[3]))
    if s.page_count == g.page_count and s.page_count > 0:
        # A MATCH IS THE WHOLE ANSWER. A document Google renders at its source page count is not a
        # page-count row, and printing a line diff over it invites someone to "fix" a page that is
        # already right.
        return 0
    sl = _lines(s[0])
    gl = _lines(g[0])
    print("  lines      source page 1 vs Google page 1, matched by order (first %d)" % show_lines)
    print("             %-6s %-46s | %-6s %s" % ("SRC y", "text", "GOOG y", "text"))
    for i in range(min(max(len(sl), len(gl)), show_lines)):
        a = sl[i] if i < len(sl) else (0, "")
        b = gl[i] if i < len(gl) else (0, "")
        print("             %-6s %-46s | %-6s %s"
              % (a[0], a[1][:46], b[0], b[1][:46]))
    print("  (%d source lines, %d Google lines on page 1 - %d more lines is %s)"
          % (len(sl), len(gl), len(gl) - len(sl),
             "the same content laid taller" if len(gl) > len(sl) else "content moved off this page"))
    return 0


async def _drive(pairs, folder):
    """Upload each (local .docx, s3key) into the experiment folder, convert, export, analyse."""
    from sarvam_tools import (GOOGLEDRIVE_UPLOAD_FILE, GOOGLEDRIVE_COPY_FILE_ADVANCED,
                              GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE)
    os.makedirs(EXP, exist_ok=True)
    rc = 0
    for local, s3 in pairs:
        name = os.path.basename(local)[:-5]
        try:
            up = await GOOGLEDRIVE_UPLOAD_FILE(
                file_to_upload={"name": os.path.basename(local), "mimetype": DOCX_MIME, "s3key": s3},
                folder_to_upload_to=folder)
        except Exception as e:
            print("%s: upload failed (%s)" % (name, type(e).__name__))
            rc = 3
            continue
        fid = (up or {}).get("id") or ((up or {}).get("file") or {}).get("id")
        if not fid:
            print("%s: upload returned no file id - %s" % (name, json.dumps(up)[:200]))
            rc = 3
            continue
        try:
            c = await GOOGLEDRIVE_COPY_FILE_ADVANCED(fileId=fid, name=name, mimeType=DOC_MIME)
        except Exception as e:
            print("%s: convert-to-Doc failed (%s)" % (name, type(e).__name__))
            rc = 3
            continue
        did = (c or {}).get("id")
        if not did:
            print("%s: convert returned no id - %s" % (name, json.dumps(c)[:200]))
            rc = 3
            continue
        try:
            e = await GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=did, mimeType="application/pdf")
        except Exception as ex:
            print("%s: export failed (%s)" % (name, type(ex).__name__))
            rc = 3
            continue
        arts = (e or {}).get("artifacts") or []
        if not arts:
            print("%s: export returned no artifact" % name)
            rc = 3
            continue
        dest = os.path.join(EXP, name + ".pdf")
        with open(arts[0]["workspace_path"], "rb") as f:
            data = f.read()
        with open(dest, "wb") as f:
            f.write(data)
        print("  render kept: %s" % dest)
        # The variant's own file stem is the corpus name only when it is the corpus name; a variant
        # called exp12dec-eq-nowrap has no source PDF, so the caller names the source with --as.
        src_name = getattr(_drive, "as_name", None) or name
        analyse(src_name, dest)
    return rc


def main(argv):
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument("--drive", nargs=2, action="append", default=[], metavar=("DOCX", "S3KEY"),
                    help="a local .docx and the s3key the platform upload tool returned for it")
    ap.add_argument("--analyze", nargs=2, default=None, metavar=("NAME", "PDF"),
                    help="analyse an already-exported Google PDF against the corpus source NAME")
    ap.add_argument("--as", dest="as_name", default=None,
                    help="with --drive: the corpus document name this variant is a copy of")
    ap.add_argument("--folder", action="store_true", help="print the experiment folder id and stop")
    ap.add_argument("--show-lines", type=int, default=40)
    a = ap.parse_args(argv)

    if a.folder:
        print(EXP_FOLDER_NAME)
        return 0
    if a.analyze:
        return analyse(a.analyze[0], a.analyze[1], a.show_lines)
    if not a.drive:
        print(__doc__)
        return 2

    import asyncio
    from sarvam_tools import GOOGLEDRIVE_FIND_FILE, GOOGLEDRIVE_CREATE_FOLDER

    async def run():
        # FIND THE EXPERIMENT FOLDER BEFORE MAKING ONE. Every run that creates a second folder with
        # the same name leaves the previous run's renders in a folder nobody looks at, and Drive
        # holds 9 duplicate Docs named 300_prescription_rx already for exactly this reason.
        f = await GOOGLEDRIVE_FIND_FILE(
            query="name = '%s' and '%s' in parents and mimeType = 'application/vnd.google-apps.folder'"
                  % (EXP_FOLDER_NAME, CORPUS_FOLDER),
            fields="files(id,name)")
        fs = (f or {}).get("files") or []
        if fs:
            folder = fs[0]["id"]
        else:
            made = await GOOGLEDRIVE_CREATE_FOLDER(name=EXP_FOLDER_NAME, parents=[CORPUS_FOLDER])
            folder = (made or {}).get("id")
            if not folder:
                print("could not create the experiment folder: %s" % json.dumps(made)[:200])
                return 3
        print("experiment folder %s (%s)" % (folder, EXP_FOLDER_NAME))
        _drive.as_name = a.as_name
        return await _drive([tuple(p) for p in a.drive], folder)

    return asyncio.run(run())


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
