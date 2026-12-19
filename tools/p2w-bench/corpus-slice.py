#!/usr/bin/env python3
"""corpus-slice.py - build the corpus cache in slices that each fit one 290 s call.

WHY THIS EXISTS
  corpus-convert.py --ensure builds all 213 documents in ONE call. Measured on this engine at
  11 s/document with 4 workers that is ~10 minutes, and the platform kills a call at 290 s. So the
  build dies half way, no stamp is written, and the NEXT call re-converts every document from
  scratch - including the ones already on disk. Every fixer run on a fresh pod therefore starts
  from a cold cache, cannot pass the pre-commit gate, and ends with an unlandable patch. That is
  the mechanical reason a slot lands nothing, and it is not the engine's fault.

  This driver converts ONLY the documents that have no .docx on disk yet, up to --budget seconds,
  and exits 0 with "N to go". Run it repeatedly until it says DONE; the last slice writes the
  stamp corpus-convert.py would have written, using the tool's own write_stamp(), so --ensure then
  reads WARM and regress.py --check gates immediately.

  Nothing is deleted. A document already converted is never re-converted.

USAGE
  python3 tools/p2w-bench/corpus-slice.py            # convert as many as fit in 240 s
  python3 tools/p2w-bench/corpus-slice.py --budget 200 -j 6
  python3 tools/p2w-bench/corpus-slice.py --status   # what is left, cost nothing

EXIT 0  more work may remain ("N to go") or the corpus is DONE and stamped
EXIT 1  a document failed to convert - it is named, and the stamp is NOT written
"""
import argparse
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
EXEMPT_FILE = os.path.join(HERE, "EXEMPT.json")


def _docx_exempt():
    """The documents EXEMPT.json says cannot be measured, so their absence is not work.

    THE EIGHT IMAGE-ONLY SCANS CAN NEVER PRODUCE A .docx AND THAT IS NOT A FAILED CONVERSION.
    Added 03 Dec: eight scanned and handwritten documents, all image-only, all measured at 1
    paragraph and 0 characters because the measurement harness passes a null OCR hook
    (ConvertAll.java:62) while the app passes a real one (ToolsActivity.kt:582). The engine is not
    broken; the harness has no OCR.

    Without this, missing() returned those eight for ever, the corpus never closed, the stamp was
    never written and regress.py --check could not run its .docx leg at all - the same deadlock the
    comment in missing() describes for 24 Nov, reached from a different direction.
    """
    try:
        import json
        d = json.load(open(EXEMPT_FILE, encoding="utf-8"))
        return set((d.get("docx") or {}).keys())
    except Exception:
        return set()


def beat(doing):
    """Say the run is alive from inside a loop that can go minutes without printing anything.

    Two consecutive relay reports named this exact silence as the reason a watchdog released the claim:
    "pod-prep.sh's conversion step beats once and then goes quiet for four minutes at a time, four times
    over" and "Longest silence 38.7 min - from 08:35:19, after heartbeat before any claim: gverify:
    converting corpus slices". A conversion costs about 4.5 s a document here, so a beat every few
    documents is under half a minute of silence, well inside any window.

    round.py --heartbeat exists for precisely this: a run doing a long ratchet looked identical to a run
    that had died. Every failure is swallowed - a beat that cannot be written must never cost a
    conversion, and a conversion is the thing this process is for.
    """
    try:
        import subprocess
        subprocess.run([sys.executable, os.path.join(HERE, "round.py"), "--heartbeat",
                        "--slot", _beat_slot(), "--doing", doing],
                       timeout=10, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass


def _beat_slot():
    """WHICH SLOT THIS CONVERSION BELONGS TO.

    `round.py --heartbeat` writes the FIXER's fields when it is given no `--slot`, and this call never
    gave one. So every baseline conversion stamped `fixer_last_beat` / `fixer_doing`. Measured on the
    remote 10 Dec: `baseline_started` 18:38:03Z and `fixer_last_beat` 18:37:49Z - fourteen seconds
    apart, the beacon carrying "corpus-slice: 16 of 16 converted" - which is the same signature
    BLOCKERS.md records at 16:50 for a fixer that had been dead 26 minutes. `status.py` then answers
    "verdict: WORKING, beacon 2 min ago" about a slot whose only beat is another run's, and the relay
    stands aside from a slot nobody holds.

    That fix - "the newest claim wins" - was half right and half a new fault. Measured 11 Dec 23:14
    IST: a clone that held NO slot ran `install-gate.sh` -> `pod-prep.sh` -> this conversion, and
    because a dead baseline's claim (17:37:57Z, never beaten) was newer than the live fixer's
    (17:25:31Z), all 244 documents' worth of beats were stamped on the DEAD slot's beacon - 228 of
    them, every ten documents. A conversion in a sandbox that holds nothing is not evidence about
    anyone's slot.

    So the answer is the slot THIS sandbox holds, which only the sandbox-local marker claim() writes
    can prove (round.owned_slot). With no claim at all the beat names no slot, which round.py answers
    with a timeline entry and no state - correct, because an unclaimed conversion has no slot to
    refresh.
    """
    try:
        import json
        import round as _round
        d = json.load(open(os.path.join(HERE, "ROUND.json"), encoding="utf-8"))
        return _round.owned_slot(d) or "unclaimed"
    except Exception:
        return "unclaimed"

import importlib.util

# The module name must be REGISTERED in sys.modules, not just executed: convert_one is shipped to
# the worker processes by reference, and a function whose __module__ is not importable raises
# "Can't pickle <function convert_one>: import of module 'cc' failed". Registering it under a real
# name makes the fork's inherited sys.modules resolve it.
_spec = importlib.util.spec_from_file_location("corpus_convert", os.path.join(HERE, "corpus-convert.py"))
cc = importlib.util.module_from_spec(_spec)
sys.modules["corpus_convert"] = cc
_spec.loader.exec_module(cc)


def heal_carriers():
    """Fold the anchorShape carriers of every .docx in the cache that still has them.

    A SLICE THAT IS KILLED LEAVES A .docx THE MERGE NEVER SAW, AND NOTHING EVER GOES BACK TO IT.

    convert_shard() runs the conversion in a child JVM and merges the carriers in the parent,
    after the child returns (corpus-convert.py:821). When the 290 s call limit kills the parent
    between those two moments, the .docx is already on disk with its carriers unfolded, its .txt
    is already newer than the newest engine source, and every later `--force` therefore treats it
    as done. The document ships unmerged for ever, and no number anywhere says so.

    Measured 19 Dec on 041122-Account_Opening_Form: the killed slice left it with 200 carrier
    paragraphs where the merge folds them to 21, Google rendered that .docx in 14 pages, and the
    merged bytes - the ones the Google store was actually measured on - render in 12. The whole
    of the difference between "the store says 12" and "the build renders 14" was this one file
    left half-converted by a killed slice.

    The merge is idempotent and cheap (folded==0 on an already-merged document), so the honest
    place to run it is HERE, at the start of every slice: it heals a previous run's kill before
    this run measures anything, and it costs a zip read per document that is already clean.
    """
    if not hasattr(cc, "_merge_carriers"):
        return
    healed = []
    for f in sorted(os.listdir(cc.CACHE)):
        if not f.endswith(".docx"):
            continue
        p = os.path.join(cc.CACHE, f)
        try:
            n = cc._merge_carriers(p)
            if hasattr(cc, "_merge_baselines"):
                cc._merge_baselines(p)
        except Exception as e:
            print("  heal: %s failed: %s: %s" % (f, type(e).__name__, e))
            continue
        if n:
            healed.append((f[:-5], n))
    if healed:
        print("  healed %d .docx left unmerged by an earlier slice (%d carrier(s) folded)"
              % (len(healed), sum(n for _, n in healed)))
        for name, n in healed[:10]:
            print("    %-46s %d" % (name, n))
        if len(healed) > 10:
            print("    ... and %d more" % (len(healed) - 10))


def missing():
    """Every document this build still has to convert, or None if there is no corpus.

    MEASURED 24 Nov, cold pod: this function used to require a STAMP for this engine before it would
    count a .docx on disk as done, and a stamp is written only when this function returns empty. On a
    cold pod that is a deadlock - every slice converted the same first 51 documents, printed
    "213 to go", and never wrote the stamp, so regress.py --check could never pass and NO commit could
    ever land. Six slices, 51 documents each, zero progress: the run reported it as "corpus could not
    be built".

    The stamp is the wrong instrument for resume, because the stamp is the END of the build and resume
    needs the MIDDLE. corpus-convert.build() already keeps that middle: the PROGRESS file names the
    engine a rebuild is for. Same engine in the progress file = a good .docx on disk is this build's
    progress and is not work. A different engine, or no progress file, = nothing on disk may be
    trusted, which is the original rule and stays.
    """
    d = cc.pdf_dir()
    if not d:
        return None
    eng = cc.engine_now()
    # A .docx ON DISK IS NOT A .docx FROM THIS ENGINE, and until 27 Nov this function could only
    # approximate that with a build start time compared against mtime (see the comment below). It now
    # asks the file in front of it: cc.doc_fresh() requires a per-document key naming this engine
    # fingerprint and this pdf's content hash, so an engine move, a re-fetched PDF, a restored cache
    # or a clock change all answer correctly instead of relying on timestamps that agree by luck.
    #
    # THE PROGRESS FILE IS STILL READ, FOR ONE PURPOSE ONLY: adopting a cache that predates the keys.
    # cc.adopt_legacy() takes an unkeyed .docx in only when the OLD rule would have trusted it (the
    # progress file names this engine and the .docx is newer than that build's start), so a pod that
    # is already warm stays warm instead of paying a 16-minute rebuild for a bookkeeping change. Once
    # adopted, the trust is per document and permanent; a key that is present and stale is never
    # adopted, it is re-converted.
    _prog = cc._read_progress()
    _since = 0.0
    if _prog.get('engine') == eng and _prog.get('at'):
        try:
            _since = time.mktime(time.strptime(_prog['at'], "%Y-%m-%dT%H:%M:%S"))
        except Exception:
            _since = 0.0
    if _prog.get('engine') != eng:
        # Claim the build for this engine before the first conversion, so the log names the build these
        # slices belong to. Nothing decides anything from it any more; the keys do.
        cc._write_progress(eng)
    out = []
    for f in sorted(os.listdir(d)):
        if not f.endswith(".pdf"):
            continue
        stem = f[:-4]
        src = os.path.join(d, f)
        # EXEMPT.json EXEMPTS A DOCUMENT FROM MEASUREMENT, NOT FROM PRODUCTION.
        #
        # This skipped an exempt document entirely, so it was never converted - and the exemption is
        # about the .docx COMPARISON (416_many_tiny_pages needs three chunked 290 s calls to score),
        # not about whether a .docx and a .txt can be produced. They can: ConvertAll converts it in
        # 10 s. Measured 05 Dec on a cold pod: --status printed "converted 244, to go 0" while the
        # out directory held 243 pairs, and restamp_txt.py --apply refused the WHOLE corpus with
        # "416_many_tiny_pages errored (missing pdf or txt)" - one phantom record, from a progress
        # claim that had no artefact behind it, blocking every .txt publication.
        #
        # corpus-convert.build() converts every PDF in the corpus directory and never consults this
        # file, so the slicer and the builder were answering two different questions about what "done"
        # means. The slicer now asks the builder's question. An exempt document that genuinely cannot
        # be converted belongs in EXEMPT.json's own reason, not in a silent skip here.
        if cc.doc_fresh(stem, src, eng):
            continue
        if cc.adopt_legacy(stem, src, eng, _prog, _since):
            continue
        out.append(src)
    return out


def main(argv):
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument("--budget", type=int, default=240, help="seconds of conversion this slice may use")
    ap.add_argument("-j", "--jobs", type=int, default=4)
    ap.add_argument("--status", action="store_true")
    # ONE NAMED DOCUMENT. The corpus is 213 documents and a full build is ~16 minutes on 2 cores;
    # a fixer that changed one code path wants to see ONE document converted, not wait for the
    # whole corpus. Until now the closest thing was `--budget 0 -j 1`, which converts exactly one
    # document - but it converts todo[0], the first pending document alphabetically, so the
    # document is not chosen, it is whatever sorts first. --only names it.
    ap.add_argument("--only", default="", metavar="STEM",
                    help="convert just this one document (stem or .pdf name)")
    # A .txt-SCOPED ENGINE CHANGE IS INVISIBLE TO THIS CACHE, AND THAT IS NOT A THEORY.
    # cc.engine_now() hashes the engine sources with TxtWriter.java EXCLUDED (corpus-convert.py
    # DOCX_EXCLUDES) because the cache is a .docx cache and TxtWriter cannot move a .docx byte.
    # That is right for the .docx and wrong for the .txt: on 28 Nov a TxtWriter patch was compiled
    # at 05:39, this tool converted the 165 documents it thought were missing, and left the other
    # 49 - including the one document the patch was written for - on the pre-patch engine. The
    # slice printed DONE, 214 documents converted, and the .txt of 305 was still the old one.
    # A run that does not know this measures the old engine and reports that its patch did nothing.
    ap.add_argument("--force", action="store_true",
                    help="re-convert every document whose .txt predates the newest engine source")
    a = ap.parse_args(argv)

    # THE BINARY BEFORE THE CORPUS - and before --status, which is the command a fixer runs to
    # decide whether there is anything to do. A slice that converts with classes older than the
    # source writes .docx from the previous binary under the new source's fingerprint; see
    # corpus-convert.engine_classes_stale() for the 05 Dec measurement.
    if not a.status and cc.ensure_engine_built():
        return 1

    d = cc.pdf_dir()
    if not d:
        print("  no corpus PDFs found - run corpus-fetch.sh first")
        return 1
    todo = missing()
    total = len([f for f in os.listdir(d) if f.endswith(".pdf")])
    if a.force and not a.only:
        # RESUME BY FILE TIME, NOT BY A BOOKKEEPING FILE. A forced rebuild has to be sliceable, and
        # "all documents" is not: every slice would redo the first N. The .txt's own mtime answers
        # "was this output written before the newest engine source", so each slice converts exactly
        # the stale ones and the next slice sees the rest. crtime is not used - the engine sources'
        # mtime is the moment the behaviour last changed.
        eng_src = os.path.join(os.path.dirname(os.path.dirname(HERE)), "app", "src", "main",
                               "java", "com", "kavopdf", "app", "engine")
        newest = 0.0
        for n in os.listdir(eng_src):
            if n.endswith(".java"):
                newest = max(newest, os.path.getmtime(os.path.join(eng_src, n)))
        all_pdfs = sorted(os.path.join(d, f) for f in os.listdir(d) if f.endswith(".pdf"))
        stale = []
        for p in all_pdfs:
            t = os.path.join(cc.CACHE, os.path.basename(p)[:-4] + ".txt")
            if not os.path.exists(t) or os.path.getmtime(t) < newest:
                stale.append(p)
        if a.status:
            print("  --force : %d of %d .txt predate the newest engine source"
                  % (len(stale), len(all_pdfs)))
        todo = stale
    have = total - len(todo)

    if a.status:
        print("  corpus PDFs : %d" % total)
        print("  converted   : %d" % have)
        print("  to go       : %d" % len(todo))
        st = cc.read_stamp()
        print("  stamp       : %s" % (st if st else "none"))
        return 0

    if a.only:
        want = os.path.basename(a.only)
        if want.endswith(".pdf"):
            want = want[:-4]
        if not os.path.exists(os.path.join(d, want + ".pdf")):
            print("  no such document: %s (not in %s)" % (want, d))
            return 1
        named = [p for p in todo if os.path.basename(p)[:-4] == want]
        if not named:
            print("  %s is already converted on this engine - nothing to do, no stamp written" % want)
            return 0
        todo = named
        print("  --only %s : 1 document, %d of %d still to go in the corpus"
              % (want, len(missing()), total))

    if not todo:
        cc.write_stamp(cc.engine_now(), total)
        print("  DONE - %d documents converted, stamp written for engine %s"
              % (total, cc.engine_now()))
        return 0

    java = cc.java_bin()
    if not java:
        print("  no java on PATH and no JAVA_HOME - run jdk-fetch.sh")
        return 1
    os.makedirs(cc.CACHE, exist_ok=True)
    heal_carriers()

    # MEASURED 30 Nov: convert_one() gives every document its own JVM. At 4 workers that is 3.8 s of
    # WALL time per document, so a 240 s slice carried ~53 documents and a cold corpus needed five
    # slices (53+53+53+53+2) before the stamp could be written - which is why the gate could not be
    # fed inside a slot. ConvertAll converts every PDF in a directory in ONE JVM and
    # corpus-convert.build() already uses it that way; the same 52 documents took 58 s sharded
    # (1.1 s/doc) and the whole 214 took 162 s. The unit of work here is therefore a shard of
    # SHARD documents, converted by cc.convert_shard(), which writes the same per-document key and
    # validates each .docx with the same _docx_ok() - the output is unchanged, only the JVM count is.
    per_doc = 1.05
    SHARD = 10
    n = max(1, int(a.budget / per_doc))
    batch = todo[:n]
    print("  %d to go, converting %d this slice (%d workers, %d s budget, %d per shard)"
          % (len(todo), len(batch), a.jobs, a.budget, SHARD))

    t0 = time.time()
    shards = [[] for _ in range(max(1, min(a.jobs, len(batch))))]
    for i, p in enumerate(batch):
        shards[i % len(shards)].append(p)
    work = [(sh[i:i + SHARD], cc.CACHE, cc.DEFAULT_CP, java)
            for sh in shards for i in range(0, len(sh), SHARD)]
    import concurrent.futures as cf
    ok = bad = 0
    failures = []
    with cf.ProcessPoolExecutor(max_workers=max(1, min(a.jobs, len(batch)))) as ex:
        for res in ex.map(cc.convert_shard, work, chunksize=1):
            for name, good, secs, msg in res:
                _done = ok + bad + 1
                if _done % 10 == 0 or _done == len(batch):
                    beat("corpus-slice: %d of %d converted" % (_done, len(batch)))
                if good:
                    ok += 1
                else:
                    bad += 1
                    failures.append((name, msg))
    took = time.time() - t0
    print("  %d converted, %d failed in %.0f s" % (ok, bad, took))
    for name, msg in failures[:5]:
        last = (msg or "").strip().splitlines()
        print("    %s : %s" % (name, last[-1][:160] if last else "no message"))
    if bad:
        print("  no stamp written - a partial corpus must not look like a whole one")
        return 1

    # A ONE-DOCUMENT RUN MUST NOT CERTIFY A CORPUS. write_stamp() is the statement "every document
    # in this cache is this engine's output"; one named document is not evidence for the other 212,
    # and a stamp written here would make the next --ensure read WARM over a corpus that is 212
    # documents short. The per-document key convert_one() already wrote is the whole of this run's
    # claim.
    if a.only:
        print("  --only %s converted - stamp NOT written (a one-document run cannot certify a corpus)"
              % want)
        return 0

    left = missing()
    if left:
        print("  %d to go - run this again" % len(left))
        return 0
    cc.write_stamp(cc.engine_now(), total)
    print("  DONE - %d documents converted, stamp written for engine %s"
          % (total, cc.engine_now()))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
