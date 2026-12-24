#!/usr/bin/env python3
"""gcheck.py - run the WHOLE corpus through Google's renderer and the 42 checks, from a release tag.

WHY THIS EXISTS. `gverify.py` is split so that a caller makes the Drive calls (see its docstring:
"Three of the four steps are Drive API calls and a plain script cannot make them"). That was true of
the tool it was written for and it is not true of this sandbox: the same Drive operations are
importable and awaitable, which is how `gpage.py` measured a page count for all 244 documents on
16 Dec. But `gpage.py` counts PAGES and nothing else, so the leg that decides a document - the 42
checks on the exported PDF - still had no full-corpus driver, and every page-count arm since 13 Dec
has been blocked on it:

    gate blockers ... the google leg needs 244 Drive exports (a platform `upload` call per file -
    244 tool calls this run cannot make)                              (17 Dec 06:53, attempt 105)

A measurement a run cannot take is not a measurement. This takes it: it uploads each release asset
to Drive, converts it to a Google Doc, exports the PDF, hands the PDF to `gverify.collect()` - which
is the same code path `--collect` uses, so the record it writes is the record `--report` reads - and
deletes what it made. One program, four calls per document, no per-file tool call.

USAGE
    # publish the build first, one release per arm:
    gh release create <tag> --title "..." && gh release upload <tag> /scratch/work/p2w/out/*.docx

    python3 gcheck.py --tag <tag> --suffix <label> --stems-from /scratch/work/chunk1.txt --jobs 4

    --suffix MUST be new for every arm. The name it uploads is `<stem>__<suffix>`, so a re-used
    label measures whatever the earlier upload left behind - the 13 Dec defect `gpage.py` was
    written to end.

EXIT 0 every stem measured | 1 a stem could not be measured (named on stderr)
"""
import argparse
import asyncio
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

FOLDER_DEFAULT = "1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA"
REPO_DEFAULT = "kavopdf/app"
OUT = "/scratch/work/p2w/out"   # the corpus build this tree emits, as corpus-convert.py writes it


def _docxml(data):
    """sha256 of `word/document.xml` in a .docx, or None. The part that decides the page count."""
    import hashlib
    import io
    import zipfile
    try:
        z = zipfile.ZipFile(io.BytesIO(data))
        return hashlib.sha256(z.read("word/document.xml")).hexdigest()[:16]
    except Exception:
        return None


def _docxml_full(data):
    """The FULL 64-char sha256 of `word/document.xml` in .docx bytes - the form the store carries.

    `_docxml` truncates to 16 and is only the asset-vs-build comparison. The record's `docxml` is
    compared with `gverify._docxml_sha`, which returns the whole hexdigest, so the two must not be
    mixed: a 16-char value in the record matches nothing and reads as a stale verdict for ever.
    """
    import hashlib
    import io
    import zipfile
    try:
        z = zipfile.ZipFile(io.BytesIO(data))
        return hashlib.sha256(z.read("word/document.xml")).hexdigest()
    except Exception:
        return None


def _foreign_asset(stem, asset, build_from=None):
    """A reason string when the release asset is not the bytes this tree emits, else None.

    Cannot fetch the asset, or cannot find the local build: say nothing - an absence is not a
    mismatch, and refusing on it would make the tool unusable where it has no evidence.
    """
    if asset is None:
        return None
    local = os.path.join(build_from or OUT, stem + ".docx")
    if not os.path.exists(local):
        return None
    try:
        with open(local, "rb") as f:
            mine = _docxml(f.read())
    except Exception:
        return None
    theirs = _docxml(asset)
    if not mine or not theirs or mine == theirs:
        return None
    return ("asset-is-not-this-build: the release holds word/document.xml %s, this tree emits %s - "
            "measuring it would stamp a verdict with an engine that did not produce the bytes"
            % (theirs, mine))


async def measure(stem, suffix, tag, repo, folder, keep, allow_foreign=False, build_from=None):
    """One document: upload -> convert -> export -> collect. Returns (stem, code, why)."""
    from sarvam_tools import (GOOGLEDRIVE_UPLOAD_FROM_URL, GOOGLEDRIVE_FIND_FILE,
                              GOOGLEDRIVE_COPY_FILE_ADVANCED,
                              GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE,
                              GOOGLEDRIVE_DELETE_FILE)
    import gverify

    name = "%s__%s" % (stem, suffix)
    base = "https://github.com/%s/releases/download/%s/" % (repo, tag)
    made = []
    # A 400 FROM DRIVE IS NOT ALWAYS DRIVE. Measured 17 Dec: an arm emitted `w:before=163"` (a lost
    # escape in the spacing string) and Drive answered "Failed to finalize Drive file", which reads
    # as an outage and is a defect in the document. `gpage.py` has parsed the asset before reporting
    # since 14 Dec; this does the same, so a malformed arm says so instead of looking like a limit.
    try:
        import gpage
        _asset = gpage.fetch_asset(base + stem + ".docx")
        _why = gpage.docx_defect(data=_asset) if _asset is not None else None
        if _why:
            return stem, None, "docx-malformed: " + _why
    except Exception:
        _asset = None
    # THE ASSET MUST BE THE BUILD THE TREE EMITS, OR THE RECORD LIES ABOUT WHAT WAS MEASURED.
    #
    # `gverify.collect()` stamps the record with the engine in the TREE (`_engine_now()`), which is
    # correct only when the bytes it renders came from that tree. Measured 18 Dec: a run measured
    # release `p2w-shaperun-full-18dec-relay` - which holds the build from BEFORE `7b38fcc0f` was
    # reverted - and its record for 041122-Account_Opening_Form was written as
    # `engine 4c4ab5349244b4f2, pages 11`. The same tree builds that document at 12 pages (measured
    # twice, same run). The asset's `word/document.xml` is e71e43fbecf3fd0a and the tree's is
    # eb49bacc387c0f0b, so the record described bytes the tree does not emit, and a refusal count
    # read off the store moved by one page with no engine change behind it.
    #
    # The zip container is NOT the test: two builds of this engine give different .docx bytes
    # (timestamps) and identical `word/document.xml`. That part is what decides the page count, so
    # that part is what is compared.
    if not allow_foreign:
        _why = _foreign_asset(stem, _asset, build_from)
        if _why:
            return stem, None, _why
    try:
        up = await GOOGLEDRIVE_UPLOAD_FROM_URL(
            source_url=base + stem + ".docx", name=name,
            mime_type="application/vnd.google-apps.document", parent_folder_id=folder)
        fid = (up or {}).get("id") or ((up or {}).get("file") or {}).get("id")
        if not fid:
            r = await GOOGLEDRIVE_FIND_FILE(
                query="name = '%s' and '%s' in parents" % (name, folder),
                fields="files(id,name)")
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
        # gverify.collect() takes a local path, verifies it is a PDF, counts its pages against the
        # source, refuses on a mismatch and runs the 42 checks. It is the same entry point
        # `--collect` uses, so this writes the same record a manual collect would.
        #
        # THE RECORD MUST NAME THE BYTES THAT WERE RENDERED, AND AN ARM IS NOT THE CORPUS BUILD.
        # Measured 24 Dec: `--build-from` uploaded the arm's .docx, collect() hashed OUT's .docx,
        # and the record said "arm verdict, tree docxml" - so `_record_current()` read it as current
        # for ever and --report printed 31 clean where the tree's own bytes were 28. Passing the arm
        # path here (and the asset's own hash under --allow-foreign, where the uploaded bytes are the
        # in-memory asset and not any file on disk) makes the record describe what was measured.
        _docx = os.path.join(build_from, stem + ".docx") if build_from else None
        _docxml = None
        if allow_foreign and _asset is not None:
            _docxml = _docxml_full(_asset)
            _docx = None
        code = gverify.collect(stem, arts[0]["workspace_path"], docx=_docx, docxml=_docxml)
        return stem, code, None
    except Exception as ex:
        return stem, None, type(ex).__name__ + ":" + str(ex)[:100]
    finally:
        if not keep:
            for fid in made:
                try:
                    await GOOGLEDRIVE_DELETE_FILE(fileId=fid)
                except Exception:
                    pass


async def run(a):
    stems = []
    if a.stems:
        stems += [s.strip() for s in a.stems.split(",") if s.strip()]
    if a.stems_from:
        stems += [s.strip() for s in open(a.stems_from, encoding="utf-8").read().split() if s.strip()]
    stems = list(dict.fromkeys(stems))
    if not stems:
        print("no stems given", file=sys.stderr)
        return 1
    sem = asyncio.Semaphore(a.jobs)

    async def one(s):
        async with sem:
            return await measure(s, a.suffix, a.tag, a.repo, a.folder, a.keep,
                                getattr(a, "allow_foreign", False),
                                getattr(a, "build_from", "") or None)

    res = await asyncio.gather(*[one(s) for s in stems])
    bad = 0
    ok = 0
    for stem, code, why in res:
        if code is None:
            bad += 1
            print("%-45s NOT MEASURED %s" % (stem, why), file=sys.stderr)
        elif code == 0:
            ok += 1
            print("%-45s scored" % stem)
        elif code == 1:
            bad += 1
            print("%-45s REFUSED (page count)" % stem)
        else:
            bad += 1
            print("%-45s collect exit %d" % (stem, code), file=sys.stderr)
    print("measured %d of %d (%d not measured, %d refused-or-failed)"
          % (ok, len(stems), bad, bad))
    return 1 if bad else 0


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--suffix", required=True, help="the arm's label; must be new for every build")
    ap.add_argument("--repo", default=REPO_DEFAULT)
    ap.add_argument("--folder", default=FOLDER_DEFAULT)
    ap.add_argument("--stems", default="")
    ap.add_argument("--stems-from", default="")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--keep", action="store_true")
    ap.add_argument("--build-from", default="", dest="build_from",
                    help="the directory holding the .docx THIS ARM built, when it is not the "
                         "corpus build in %s. An arm in this pipeline is a property, not a "
                         "source change ('the props ARE the change and the compiled classes are "
                         "identical between HEAD and the arm'), so its .docx live wherever that "
                         "build was written - tools/p2w-bench/variant-convert.py writes them "
                         "under /scratch/work/variant/out. Without this the only way to measure "
                         "such an arm was to overwrite the corpus build and copy the HEAD bytes "
                         "back afterwards, by hand, which is exactly how a store gets a record "
                         "that describes bytes nobody built." % OUT)
    ap.add_argument("--allow-foreign", action="store_true", dest="allow_foreign",
                    help="measure a release whose bytes are NOT this tree's build (a historical "
                         "arm). The record is then stamped with the tree engine and is a lie; "
                         "only use it to compare two builds, never to write a verdict.")
    a = ap.parse_args(argv)
    return asyncio.run(run(a))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
