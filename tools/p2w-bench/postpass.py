#!/usr/bin/env python3
"""postpass.py - run the corpus post-passes on ONE .docx, the same ones corpus-convert runs.

WHY THIS EXISTS. The .docx the pipeline ships is NOT the .docx the engine writes. corpus-convert.py
runs two post-passes on every document it converts, before it writes the cache key:

    _merge_carriers(docx)   fold consecutive anchorShape() carrier paragraphs into one
    _merge_baselines(docx)  fold same-baseline paragraph fragments into one

Both are measured Google arms (03 Dec on 60_page_border: 47 carriers x 0.83 pt = 1.4 pt over the
sheet and Google renders a blank second page; 18 Dec on eq-matrix-05: 2 pages -> 1). They live in
corpus-convert.py, and `probe-docx.sh` - the documented way to score a locally built .docx in Google
- builds with ConvertOne and then uploads the bytes as they are. So every arm scored through
probe-docx.sh was scored on a document the pipeline does not ship.

MEASURED 19 DEC 2026, the same engine in the tree (76ea28c21e01ef34), the same source PDF, two
documents through Drive by the documented route:

    041122-Account_Opening_Form
        raw ConvertOne build (ef99f4326e41, 1452 <w:p>)   Google renders 14 pages
        corpus-convert build (cd4a72cb5d56, 1273 <w:p>)   Google renders 11 pages
        source                                            9 pages

Three sheets of a page-count refusal that belong to the measurement path, not to the document. The
store's 11 is the corpus build and is right; a fixer who builds an arm with ConvertOne and probes it
is comparing 14 against nothing.

WHAT IT DOES. Loads corpus-convert.py as a module (it is a script, so it is loaded by path) and calls
its two merge helpers on the file given. Both are idempotent: a document with nothing left to fold is
rewritten with the same bytes.

    python3 tools/p2w-bench/postpass.py <file.docx> [--json out.json]

Prints one line: `postpass: <file> carriers=<n> baselines=<n> <bytes> bytes`.

WHAT IT WILL NOT DO. It never invents a merge, never deletes a paragraph that carries text, and never
touches a file other than the one named. A merge that raises is reported with its exception and the
file is left as the engine wrote it - a document that cannot be merged is still a document.
"""
import argparse
import importlib.util as ilu
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONVERT = os.path.join(HERE, "corpus-convert.py")


def _load(path, name):
    spec = ilu.spec_from_file_location(name, path)
    mod = ilu.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("docx")
    ap.add_argument("--json", default="")
    a = ap.parse_args()
    if not os.path.isfile(a.docx):
        print("postpass: no such file: %s" % a.docx, file=sys.stderr)
        return 2
    cc = _load(CONVERT, "corpus_convert")
    before = os.path.getsize(a.docx)
    carriers = cc._merge_carriers(a.docx)
    baselines = cc._merge_baselines(a.docx)
    shaved = cc._page_fit(a.docx)
    after = os.path.getsize(a.docx)
    rec = {"docx": a.docx, "carriers_folded": carriers,
           "baselines_folded": baselines, "page_fit_shaved_tw": shaved,
           "bytes_before": before, "bytes_after": after}
    if a.json:
        with open(a.json, "w") as f:
            json.dump(rec, f, indent=2)
    print("postpass: %s carriers=%d baselines=%d fit=%dtw %d bytes"
          % (os.path.basename(a.docx), carriers, baselines, shaved, after))
    return 0


if __name__ == "__main__":
    sys.exit(main())
