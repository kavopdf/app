#!/usr/bin/env python3
"""gverify.py - run the corpus through Google's renderer and the 42 checks, in batches.

VERIFY-GOOGLE.md describes this and has since 13 Nov; what it does not have is a driver, so every
run rebuilt the loop by hand. This is that driver.

    python3 gverify.py --plan 20                 # the next 20 documents that have no Google result
    python3 gverify.py --stage <name>            # copy out/<name>.docx somewhere stable, print it
    python3 gverify.py --collect <name> <url>    # fetch the export, check it, run the 42 checks
                                                 # <url> is whatever GOOGLEDRIVE_DOWNLOAD_FILE
                                                 # handed back: an s3url, a local workspace_path,
                                                 # or the tool result itself as JSON
    python3 gverify.py --report                  # what the corpus looks like so far

WHY IT IS SPLIT THIS WAY. Three of the four steps are Drive API calls and a plain script cannot make
them - VERIFY-GOOGLE.md says so - so the caller does them:

    a. cp <stage output> /scratch/output/<probe>.docx          # MANDATORY - see below
       upload(path="/scratch/output/<probe>.docx",
              tool_slug="GOOGLEDRIVE_CREATE_FILE", toolkit="googledrive")

       WHY THE COPY. The platform `upload` tool only stages a file that is already saved, and the only
       saved locations are /scratch/output, /scratch/input, /scratch/saved and /scratch/downloads.
       --stage writes under /scratch/work/p2w/gverify/stage, which `upload` refuses BEFORE any Drive
       call - and the refusal surfaces as the Drive tool's 403 "file key does not belong to this
       project or session". Three runs read that 403 as a missing permission and gave up on the
       Google after-side. It is a path rule. Measured 26 Nov 2026, end to end on one document:
       FINDINGS/GOOGLE-LOOP-UNBLOCKED-COPY-TO-OUTPUT-FIRST-26NOV-fixer.md.
    b. GOOGLEDRIVE_CREATE_FILE(name=..., mimeType="application/vnd.google-apps.document",
                               parents=[<folder>], file_to_upload={name,mimetype,s3key})
    c. GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=<id>, mimeType="application/pdf")
    d. gverify.py --collect <name> <what GOOGLEDRIVE_DOWNLOAD_FILE returned>

    WHAT STEP d ACCEPTS, AND WHY IT CHANGED. It used to be the s3url out of
    `downloaded_file_content.s3url`, and on 23 Nov 2026 the tool stopped returning one:
    it now hands back `artifacts[0].workspace_path`, a local path. `--collect` takes either -
    an s3url, a local path, or the whole tool result as a JSON string - because a cron that
    cannot be called with what the tool actually returns does not collect anything. See
    download_source() for the accepted shapes and the error it raises when neither is present.

`--collect` verifies the bytes before it scores them: a page-count mismatch or a copy identical to
the source is refused, because a score computed against the wrong file looks exactly like a layout
error and is not one.

WHAT IT STORES. One JSON per document in gverify/, keyed by name, holding the pass/fail of each of
the 42 checks. That is the only thing that needs to survive, and it is what `--report` groups into
classes. The Google Doc itself is deleted after each document - VERIFY-GOOGLE.md's rule - so nothing
accumulates in the user's Drive.

RATE LIMITS. Google Drive allows ~1000 requests per 100 s per user and this is three per document, so
twenty documents per run is comfortable and leaves room for the retry the doc describes: on 403 with
userRateLimitExceeded, wait 60 s and retry once; if it fails again record SKIPPED, never PASS.
"""
import argparse, glob, hashlib, json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = "/scratch/work/p2w/out"
CORPUS = "/scratch/work/p2w/corpus"
STAGE = "/scratch/work/p2w/gverify/stage"
GD = "/scratch/work/p2w/gverify/gd"
# THE COMMITTED DIRECTORY IS THE RECORD; THE WORK ONE IS A SCRATCH AREA.
#
# These read /scratch/work/p2w/*, which does not survive a sandbox. So on a fresh run --report said
# "90 verified, 32_stroke_lines 53 docs" while the committed results said 192 scored and 145 - and a
# report generated from that would have been wrong in every number while looking entirely reasonable.
# Found 20 Nov while checking why a real number failed verification.
#
# The committed benchmarks/ copies win whenever they exist. The work path stays as the fallback for
# a run that has just measured something and not yet committed it.
_RES_WORK = "/scratch/work/p2w/gverify/results"
_RES_REPO = os.path.normpath(os.path.join(HERE, "..", "..", "benchmarks", "gverify"))
RES = _RES_REPO if os.path.isdir(_RES_REPO) and os.listdir(_RES_REPO) else _RES_WORK


def _names():
    return sorted(f[:-5] for f in os.listdir(OUT) if f.endswith(".docx"))


def _checks_now():
    """A fingerprint of the check code that produced a verdict: a hash of the file's BYTES.

    It used to be size and mtime, on the argument that "a rewrite always changes one of the two".
    That is true of a rewrite and false of a clone: `git checkout` and `git clone` write the file
    with a fresh mtime and the same bytes, so every verdict in the store was stamped against a
    fingerprint that the next clone could not reproduce. Measured 19 Dec on this clone: 244 of 244
    records read as "measured against an older check" while not one line of verify_google.py had
    changed - the staleness test was measuring the checkout, not the check.

    A content hash is stable across clones and moves on exactly the edit that matters. It is read
    from the file, not from git, so a shallow clone cannot fail the lookup.
    """
    try:
        with open(os.path.join(HERE, "verify_google.py"), "rb") as f:
            return "sha1:" + hashlib.sha1(f.read()).hexdigest()[:16]
    except Exception:
        return "unknown"


def stale_by_check():
    """(count, names, reason) for verdicts that predate the current check code.

    THE REPORT SAID "25_invisible_text: Google fails 43" ON 24 NOV, hours after the check was fixed and
    measured to fail 0 of 43. Those verdicts were real measurements of a check that no longer exists, and
    nothing in the pipeline could say so: `engine` had not moved, and the records carried no `at` at all.

    A verdict with no `checks` stamp cannot be vouched for, because it was written before the stamp
    existed; those are counted separately rather than assumed current.
    """
    cur = _checks_now()
    older, unstamped = [], []
    try:
        for f in sorted(os.listdir(RES)):
            if not f.endswith(".json"):
                continue
            try:
                d = json.load(open(os.path.join(RES, f), encoding="utf-8"))
            except Exception:
                continue
            # THE STAMP LIVES UNDER ITS OWN KEY. `checks` is the dict of per-check results on a
            # record that carries them, and it was ALSO the fingerprint on a record that did not -
            # one key, two meanings, so every reader that treats `checks` as a dict is blind on
            # exactly the records that have the most evidence (measured 19 Dec: 0 of 244 google
            # records carried a per-check `18_displacement` detail, so the displacement data the
            # next arm was told to fit against did not exist). The fingerprint now has its own
            # key; a legacy record that carries the old string under `checks` is still read, so
            # no past verdict changes state.
            got = d.get("checks_stamp")
            if not got:
                legacy = d.get("checks")
                got = legacy if isinstance(legacy, str) else None
            if not got:
                unstamped.append(f[:-5])
            elif got != cur:
                older.append(f[:-5])
    except Exception:
        return 0, [], "could not read the results"
    why = []
    if older:
        why.append("%d measured against an older check" % len(older))
    if unstamped:
        why.append("%d carry no check stamp" % len(unstamped))
    return len(older) + len(unstamped), older + unstamped, "; ".join(why)


def _unshallow_if_needed():
    """A DEPTH-1 CLONE ANSWERS EVERY PATH WITH THE TIP COMMIT, SO THE ENGINE LOOKS LIKE HEAD.

    Measured 25 Nov: on `git clone --depth 1` this pipeline's checkout is shallow, and
    `git log -1 --format=%h -- <engine path>` then returns the tip commit (9f00dc0, a claim
    commit) instead of the commit that last touched the engine (b7699196, confirmed with
    `gh api repos/kavopdf/app/commits?path=.../engine/`). The engine is unchanged in the tree,
    so the result is not stale data - it is a read that can never match. It cost the pipeline
    its Google verdict: report.py printed "0 of 191 scored were read as current" and
    gverify._done() saw 22 of 213 documents as done, both from one missing history.
    """
    import subprocess as _sp
    try:
        sh = _sp.run(["git", "-C", ROOT, "rev-parse", "--is-shallow-repository"],
                     capture_output=True, text=True, timeout=20).stdout.strip()
        if sh == "true":
            _sp.run(["git", "-C", ROOT, "fetch", "-q", "--unshallow"],
                    capture_output=True, text=True, timeout=240)
    except Exception:
        pass


def _engine_now():
    """The engine the corpus is built from right now - THE SAME QUANTITY THE STORE IS STAMPED WITH.

    A COMMIT IS NOT THAT QUANTITY. gvbatch.py - the instrument that actually writes the verdicts -
    stamps each row with the engine id from /scratch/work/p2w/.stamp, which is
    `sha256(name+bytes of every app/.../engine/*.java)[:16]` (corpus-convert.py:engine_sources(),
    the same quantity as regress.py:engine_fingerprint()). This function answered
    `git log -1 --format=%h -- engine/`, an 8-char git abbreviation, so `_done()` below matched
    nothing: measured 25 Nov, the store held 212 rows all stamped 981ff1fa35e2cf67 - this tree's
    engine hash - and `_done()` returned 1 (the page-count refusal). `plan()` then said
    "1 of 213 documents have a Google result; 212 to go" and the cron re-measured all 212 every
    hour for ever, which is the starvation the other way round.

    Falls back to the corpus stamp file, then to the commit abbreviation.
    """
    # 27 Nov: the writer and the reader disagreed by one file. corpus-convert.py stamps .stamp with
    # engine_sources("docx"), which excludes TxtWriter.java (fixer commit 571f5b7c, 27 Nov, the .txt
    # half cannot change a converted .docx byte). This function hashed EVERY .java, so after a corpus
    # rebuild the store held 211 rows stamped d28ca7516c3f9165 and this returned 74a152e7d3fb3d26 -
    # _done() saw 2 of 213 and the next run would have re-measured 211 documents, four hours, for a
    # hash that differed by one file the .docx pipeline never reads. The quantity is the one the store
    # is stamped with, so it is computed the same way: regress.engine_fingerprint("docx").
    # THE TREE COMES FIRST. THE STAMP IS A BUILD ARTIFACT AND CAN LAG.
    #
    # This read /scratch/work/p2w/.stamp before hashing anything, and that file is written by whatever
    # corpus build last ran on THIS pod - not a property of the commit. Measured 08 Dec: at 01:43 the
    # stamp still held e2e92d44fae74de4 from an older build while the tree hashed 08755fe5a1d35dd9, so
    # `--matrix` printed "tree now : e2e92d44 <- MOVED: this table is stale" about a table that was
    # current. Ten minutes later a rebuild rewrote the stamp and the same tree reported 08755fe5. An id
    # that changes when a file outside the repository changes is not an id for the tree.
    #
    # The fingerprint is the tree, so it is computed first; the stamp stays as the fallback for a pod
    # with no engine sources to hash.
    try:
        import regress as _rg
        fp = _rg.engine_fingerprint("docx")
        if fp and fp != "NO-ENGINE-DIR":
            return fp
    except Exception:
        pass
    try:
        return (json.load(open("/scratch/work/p2w/.stamp", encoding="utf-8")).get("engine") or "")[:16]
    except Exception:
        pass
    try:
        import regress as _rg
        fp = _rg.engine_fingerprint("docx")
        if fp and fp != "NO-ENGINE-DIR":
            return fp
    except Exception:
        pass
    import subprocess as _sp
    _unshallow_if_needed()
    try:
        r = _sp.run(["git", "-C", ROOT, "log", "-1", "--format=%h", "--",
                     "app/src/main/java/com/kavopdf/app/engine/"],
                    capture_output=True, text=True, timeout=20)
        return (r.stdout or "").strip()
    except Exception:
        return ""


# name -> sha256 of word/document.xml in this build's .docx, or None. See `_docxml_sha`.
_DOCXML_CACHE = {}


def _same_engine(e, now):
    """Is `e` the engine `now`? The stamp's length is not the same everywhere - see `_done()`.

    A 16-character sha of the engine sources is what verify_google.py writes today; results written
    before 25 Nov carry a 7- or 8-character git abbreviation of the same tree, and an abbreviation is
    a prefix of nothing, so the two are compared only when one is a prefix of the other. An empty
    stamp is never a match: nobody can say which engine wrote it.
    """
    if not e or not now:
        return False
    return e == now or now.startswith(e) or e.startswith(now)


# A VERDICT IS A FACT ABOUT A .DOCX, AND THE ENGINE HASH IS A COARSE PROXY FOR ONE.
#
# Google renders the bytes it was uploaded and nothing else, and the 42 checks compare the PDF
# Google exported against the source PDF - so both halves of a verdict are a function of
# `word/document.xml` and of the source, and of nothing else in the engine. The engine source hash
# moves when ANY engine file changes, so it answers a different question, and the difference has a
# price: measured 16 Dec, the store held 244 rows on `7cef7b3b4a2da27c`, and the engine change
# immediately before it had moved 9 documents (`benchmarks/DOCX-CHANGED.json`: "changed 9 of 244 ...
# word/document.xml byte-identical to HEAD's on the other 235"). Keying on the engine hash threw
# those 235 verdicts away as stale and asked for a 244-document Drive restamp to get back 235
# answers that had not changed - which is the mechanical reason every run since 10 Dec has ended
# "measured, not landed": no run could afford the restamp an engine commit triggers, so no engine
# commit could be landed, so no document could be fixed.
#
# This does not loosen the rule, it sharpens it. A document whose `word/document.xml` is unchanged
# cannot have a different Google verdict, and the old key was only ever an approximation of exactly
# that fact. `word/document.xml` is deterministic for a given engine - corpus-changed.py:34 says so
# and this run re-measured it: two full conversions of 300_prescription_rx, eq-matrix-05 and
# 01_stamp_rotated_15deg_upright produced identical sha256 on all three.
#
# A record with no `docxml` field keeps the old behaviour exactly: it is current only when its
# engine is the engine in the tree. Nothing is assumed about a record that does not carry the fact.

def _docxml_sha(name, path=None):
    """sha256 of `word/document.xml` in the .docx this build emits for `name`, or None.

    None when the document is not built, or the archive cannot be read - and None never matches.
    Cached: `--report` asks this question once per record and there are 244 of them.

    `path` NAMES THE .DOCX THE VERDICT IS ABOUT WHEN IT IS NOT THE CORPUS BUILD.
    `collect()` used to hash `OUT/<name>.docx` unconditionally, so a verdict measured on an arm
    build (gcheck.py --build-from) was written with the TREE build's hash and `_record_current()`
    then read it as current for ever. Measured 24 Dec: gverify.collect() stamped the tree docxml
    over 54 arm records and --report printed 31 clean where the tree's own bytes were 28.
    The cache is keyed on the path too, so a named path can never answer with OUT's hash.
    """
    _default = os.path.join(OUT, name + ".docx")
    p = path or _default
    _key = name if p == _default else (name, p)
    if _key in _DOCXML_CACHE:
        return _DOCXML_CACHE[_key]
    v = None
    if os.path.exists(p):
        try:
            import zipfile
            with zipfile.ZipFile(p) as z:
                v = hashlib.sha256(z.read("word/document.xml")).hexdigest()
        except Exception:
            v = None
    _DOCXML_CACHE[_key] = v
    return v


# A POD THAT HAS NOT BUILT THE CORPUS CAN STILL SAY WHICH BYTES THIS BUILD EMITS.
#
# THE GATE WAS A PROPERTY OF THE POD, NOT OF THE REPOSITORY.
#
# Measured 25 Dec 2026 on two clones of one commit (engine f909929be1cbc03c):
#
#   pod with the corpus built   gverify._record_current: 244 of 244 Google records current
#                               pending.py: 153 rows, 66 regression rows
#                               snapshot.status(): 17 frozen rows open
#   fresh clone, no .docx       gverify._record_current: 212 of 244 current
#                               pending.py: 154 rows, 75 regression rows
#                               snapshot.status(): 19 frozen rows open
#
# The two extra frozen rows are regression:332_bom_on_drawing and
# regression:333_datasheet_spec_tables. Both carry a store `docxml` that IS the hash the tree's
# build emits (ec9c1c63... and ccb75243..., measured on this pod), so on a built pod they are
# proxy rows and are not work; on a cold pod `_docxml_sha` answers None, `_record_current` falls
# back to the engine string, the record's engine is 64b0ff96 and the tree's is f909929b, and the
# document re-enters the queue as a fresh regression. Nine documents do that, two of them frozen -
# so the gate a run reads says 19 on a fresh clone and 17 on a warm pod for one commit.
#
# benchmarks/DOCX-HASHES.json IS THE MISSING EVIDENCE. corpus-changed.py --record writes it after a
# corpus build, committed, holding the sha256 of word/document.xml per document - the same
# quantity `_docxml_sha` hashes out of the build and `_record_current` compares with the record's
# `docxml`. regress.py:moved_vs_head() already reads it as "the manifest of the last landed build".
# It is a fact about the bytes, committed, and it does not depend on which pod is asking.
#
# FRESHNESS, AND WHY IT FAILS CLOSED. A manifest is a statement about the build that wrote it. If
# the engine source has moved since, the manifest describes bytes this build no longer emits and
# using it would report a record current on bytes that moved - exactly the fault the 19 Dec bytes
# rule was written to stop. So the manifest is trusted only when its `at` is at or after the newest
# commit touching the engine source (git, on this clone); otherwise this answers None and the
# engine rule decides, exactly as before. A pod with no git gets None too - never a guess.
_MANIFEST_CACHE = {}


def _engine_commit_recorded_manifest():
    """Did the newest commit touching app/src also rewrite benchmarks/DOCX-HASHES.json?

    THE MANIFEST IS RECORDED BEFORE THE COMMIT THAT LANDS ITS ENGINE EXISTS.

    `_manifest_docxml` trusted the manifest only when its `at` was at or after the newest engine
    commit's timestamp, and that comparison cannot be met by the run that LANDS the engine change:
    it builds, runs corpus-changed.py --record (which stamps `at` = the build time) and commits a
    minute later, so `at` is always a little BEFORE the commit timestamp of its own commit.
    Measured 28 Dec: the manifest recorded 2026-12-27T03:08:41 was committed with the engine change
    e62d3309d at 03:20:21, so the rule said "untrusted" for a manifest that is exactly that
    engine's build.

    So a second, equally mechanical proof is accepted: if the newest engine commit rewrote the
    manifest itself, the manifest in the tree is that engine's build. The docxml compare is
    unchanged - this only decides whether the manifest may be read at all.
    """
    try:
        h = subprocess.run(["git", "-C", ROOT, "log", "-1", "--format=%H", "--", "app/src"],
                           capture_output=True, text=True, timeout=60)
        sha = (h.stdout or "").strip()
        if not sha:
            return False
        n = subprocess.run(
            ["git", "-C", ROOT, "diff-tree", "--no-commit-id", "--name-only", "-r", sha],
            capture_output=True, text=True, timeout=60)
        return "benchmarks/DOCX-HASHES.json" in (n.stdout or "").split()
    except Exception:
        return False


def _manifest_docxml(name):
    """sha256 of word/document.xml for `name` from HEAD's committed build manifest, or None."""
    if "map" not in _MANIFEST_CACHE:
        _MANIFEST_CACHE["map"] = {}
        try:
            import datetime as _dt
            _p = os.path.join(ROOT, "benchmarks", "DOCX-HASHES.json")
            _j = json.load(open(_p, encoding="utf-8"))
            _docs = _j.get("docx") or {}
            _at = (_j.get("at") or "").strip()
            _t = _dt.datetime.strptime(_at, "%Y-%m-%dT%H:%M:%S").replace(
                tzinfo=_dt.timezone.utc).timestamp() if _at else None
            _r = subprocess.run(
                ["git", "-C", ROOT, "log", "-1", "--format=%ct", "--", "app/src"],
                capture_output=True, text=True, timeout=60)
            _eng = float((_r.stdout or "").strip()) if _r.returncode == 0 and _r.stdout.strip() else None
            _trusted = _t is not None and _eng is not None and _t >= _eng
            if not _trusted and _eng is not None:
                _trusted = _engine_commit_recorded_manifest()
            if _trusted:
                _MANIFEST_CACHE["map"] = _docs if isinstance(_docs, dict) else {}
        except Exception:
            _MANIFEST_CACHE["map"] = {}
    return _MANIFEST_CACHE["map"].get(name)


_STAMP_PATH = "/scratch/work/p2w/.stamp"


def _local_build_certified():
    """True only when the pod's .docx cache is a WHOLE build of the engine in the tree.

    corpus-convert.py writes CACHE/.stamp (engine fingerprint + document count) only after every
    conversion in the batch succeeded, so a stamp naming the tree's engine and the whole corpus is
    the one certificate a local .docx has that it is what this tree emits. Anything else - no
    stamp, a partial build, a build of another engine - is a fact about the pod, not about the tree,
    and `_record_current` must not read it as "the bytes moved".
    """
    try:
        import json as _json
        st = _json.load(open(_STAMP_PATH, encoding="utf-8"))
        return (st.get("engine") == _engine_now()
                and (st.get("documents") or 0) >= 244)
    except Exception:
        return False


def _record_current(name, d):
    """Does this stored record describe the document as this build emits it now?

    Two ways to be current, and both are a measurement rather than a policy:

      * the record's engine is the engine in the tree (the original rule, unchanged), or
      * the record carries the `word/document.xml` hash it was measured on and the document this
        build emits hashes to the same value.

    A refusal is a recorded outcome and this applies to it too - a refused page count is a fact
    about the bytes, so a refused document whose bytes did not move is still refused.
    """
    if not isinstance(d, dict):
        return False
    # THE BYTES DECIDE WHEN THE RECORD NAMES THEM.
    #
    # This returned True the moment the record's engine hash matched the tree's, and only fell back
    # to `docxml` when it did not - so a verdict measured on a .docx this build does NOT emit read
    # as current for as long as the engine hash matched. Measured 19 Dec 2026: five records carry
    # `engine 76ea28c21e01ef34` (the tree's) and a `docxml` the tree does not emit -
    # Prakashan_Print_Fidelity_Handbook e26d74a2 vs 447288bd, 322_mutual_fund_factsheet,
    # 412_page_labels_roman, 416_many_tiny_pages, 600_reviewed_invoice_with_annotations - and
    # `--report` printed "244 of 244 current". The page-count refusal for Prakashan was one of them:
    # a number quoted as true of the tree and measured on bytes it no longer builds.
    #
    # An engine hash says which CODE was compiled. It cannot say which .docx was rendered, because
    # the shipped .docx is not only the engine's output: corpus-convert.py folds anchor carriers and
    # same-baseline fragments after the conversion, so two builds of one engine differ by three
    # Google pages on 041122-Account_Opening_Form (14 raw, 11 post-passed).
    #
    # So: a record that carries the document's own hash is current only if that hash is the one this
    # build emits. A record from before `docxml` existed still falls back to the engine rule, which
    # is the only evidence it has.
    was = d.get("docxml")
    if was:
        now = _docxml_sha(name)
        if now == was:
            return True
        # A STALE OR PARTIAL BUILD ON THIS POD IS NOT EVIDENCE ABOUT THE TREE.
        #
        # Measured 27 Dec 2026 on this clone at boot: /scratch/work/p2w/out held 155 .docx built by
        # an OLDER engine and no stamp, so `_docxml_sha` answered a real hash for the other 89 - the
        # stale one - and the `now == was` test below returned False for every record whose docxml
        # is the hash the tree emits. `snapshot.py` then read 5 frozen rows open + 1 undecided and
        # `classpick.py` refused on 5, while the SAME COMMIT on a built pod (and on a fresh clone,
        # which takes the manifest path) read 4 open and 0 undecided. The gate was a property of the
        # pod again - the exact defect the committed manifest was added to end on 25 Dec - only now
        # for the pod that holds a partial build instead of the pod that holds none.
        #
        # The stamp is what certifies the cache: corpus-convert writes CACHE/.stamp with the engine
        # fingerprint and the document count only after a whole build succeeded. When the stamp does
        # not name the engine in the tree, the local bytes are a build of something else and the
        # committed manifest (which `_manifest_docxml` trusts only when it is at or after the newest
        # engine commit) is the better evidence. When the stamp DOES certify the cache, the bytes
        # decide exactly as they did before.
        if not _local_build_certified():
            mf = _manifest_docxml(name)
            if mf:
                return mf == was
        if now:
            return False
        # THE DOCUMENT IS NOT BUILT ON THIS POD, SO THE BYTE CHECK CANNOT RUN - AND "CANNOT RUN"
        # IS NOT "THE BYTES MOVED".
        #
        # This returned False whenever `_docxml_sha` was None, which conflates two different facts:
        # the bytes moved (a real staleness) and this pod has no .docx to hash (a fact about the
        # pod). `_docxml_sha` answers None when /scratch/work/p2w/out does not hold the document,
        # and a fresh sandbox never holds it. Measured 19 Dec 2026, this relay run, on the tree
        # engine 76ea28c21e01ef34: all 244 Google records carry that engine AND a `docxml`, the
        # pod had no build, `_done()` returned 0, and `--report` printed "244 record(s) in the
        # store, 0 of them measured on the engine in the tree" - a sentence that is false about
        # the engine and only true about the bytes. `pending.py` read the same store as "Google on
        # this engine 39/42" for row 1, so two tools gave opposite answers about one store.
        #
        # The cost of that sentence is the waste OWNERSHIP.md §4b names: a run that believes the
        # whole store is stale re-renders 244 documents through Google - about a thousand Drive
        # calls - to re-learn what the engine stamp already records.
        #
        # So: with no bytes to compare, fall back to the engine rule, which is the only evidence
        # this pod has, exactly as a record from before `docxml` existed already does. The report
        # prints how many rows are current on that weaker evidence, so nobody reads it as a byte
        # proof. When the document IS built nothing changes: the bytes still decide.
        #
        # AND BEFORE THE ENGINE STRING, THE COMMITTED MANIFEST OF THE BUILD - because the engine
        # string is the weakest evidence in the room and it made the GATE pod-dependent. Measured
        # 25 Dec on two clones of one commit: 17 frozen rows open on a built pod, 19 on a fresh
        # clone, the two extra being regression rows whose `docxml` is the hash the tree's build
        # emits. `_manifest_docxml` answers with that hash from HEAD's committed manifest when the
        # manifest is not older than the newest engine commit; None otherwise, and the engine rule
        # below still decides exactly as it did. Nothing changes when the document IS built.
        mf = _manifest_docxml(name)
        if mf:
            return mf == was
        return _same_engine(d.get("engine"), _engine_now())
    return _same_engine(d.get("engine"), _engine_now())


def _done():
    """Documents whose Google result is a measurement OF THE CURRENT ENGINE.

    A FILE ON DISK IS NOT A MEASUREMENT. This returned every .json in the directory, so once all 213
    existed `plan()` printed "213 of 213 have a Google result; 0 to go" and the gverify cron did nothing,
    every hour, reporting success - while the results were two days old and 21 of them were
    page_count_refused, which is not a score at all. Measured 21 Nov: the newest real Google result was
    19 Nov 19:02, four engine commits behind, and the fixer was optimising against it.

    So a document counts as done only when its result carries the CURRENT engine stamp. Results written
    before the stamp existed carry none, which is the honest answer - nobody can say what engine they
    measured - and they are re-measured once.

    A page_count_refused result IS done: it is a real, recorded outcome (Google reflowed the document)
    and re-running it every hour would loop for ever. It is counted, reported, and left alone.
    """
    if not os.path.isdir(RES):
        return set()
    now = _engine_now()
    out = set()
    for f in os.listdir(RES):
        if not f.endswith(".json"):
            continue
        name = f[:-5]
        try:
            d = json.load(open(os.path.join(RES, f), encoding="utf-8"))
        except Exception:
            continue
        if d.get("status") == "page_count_refused":
            # A REFUSAL IS A RECORDED OUTCOME - ON THE ENGINE THAT RECORDED IT.
            #
            # The rule above is right for one engine: re-running a refusal every hour loops for ever.
            # It is wrong across an engine change, and that is what it did. Measured 08 Dec: all 190
            # refusals were left alone while the engine moved three times, so 190 of 244 documents
            # carried a verdict from code the tree no longer contains - and the fixer was sent to rows
            # that could not move because their document had no check to pass. cc0e28669 proved the
            # point from the other side: on that engine 31 of 31 refusals re-measured stopped being
            # refusals. A refusal is done only while its engine is the engine in the tree.
            if _record_current(name, d):
                out.add(name)
            continue   # inside the refused branch: only a refusal skips the rest
        # THE ENGINE ID IS A GIT ABBREVIATION, AND ITS LENGTH IS NOT THE SAME EVERYWHERE.
        #
        # `git log --format=%h` prints 7 characters in a repository that has never needed 8 and 8
        # once a collision forces it - and the machine that wrote the committed results printed 7.
        # A plain string compare therefore matched NOTHING: measured 22 Nov, `--report` said
        # "21 verified | 0 pass every check offered | 0 fail at least one" while 192 documents were scored and
        # 6 passed all 42. An instrument that reports zero is not a quiet instrument, it is a wrong
        # one, and it was one character away from being believed.
        if _record_current(name, d):
            out.add(name)
    return out


def _was_clean():
    """Names whose last Google verdict was CLEAN, whatever engine stamped it.

    WHY THIS ORDER EXISTS. `unverified_clean()` in regress.py found 91 documents that were clean
    and are no longer measured on this engine - 21 Google, 70 LibreOffice. Those 91 are the only
    place a NEW refusal can hide, because the gate cannot see a refusal it never measured. So the
    plan measures them first: 21 Google documents is two or three runs, against 215 for the whole
    corpus. The hiding place closes in an hour instead of in a week.
    """
    out = set()
    for f in glob.glob(os.path.join(ROOT, "benchmarks", "gverify", "*.json")):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        name = d.get("document") or os.path.basename(f)[:-5]
        if str(name).startswith("."):
            continue
        if d.get("status") == "page_count_refused":
            continue
        if d.get("failed"):
            continue
        out.add(name)
    return out


def plan(n, restamp=False, _changed_only=False):
    """The next documents that have no Google result yet, oldest work first.

    THE DENOMINATOR WAS WHATEVER THIS POD HAD BUILT, AND IT SAID SO IN SILENCE.

    `_names()` reads the local .docx output, so a pod that converted 213 of the 244
    corpus documents got a plan that covered 213 and looked complete. Measured 08 Dec:
    the plan read "0 of 213 documents have a Google result; 213 to go" while the corpus
    held 244 and RANKING.csv held 244 rows. A plan that shrinks to the build is a plan
    that quietly stops measuring 31 documents, which is the 213/244 contradiction the
    user refused to have.
    """
    built = _names()
    # `--restamp` MEASURES EVERY DOCUMENT ON THE ENGINE IN THE TREE, INCLUDING THE ONES WHOSE BYTES
    # ALREADY MATCH. `_record_current()` treats a row whose word/document.xml hash is the one this
    # build emits as current even when its engine stamp is older - right for "is this verdict still
    # true of these bytes", wrong for "has this document been measured on the code in the tree".
    #
    # Measured 22 Dec: 29 of 244 Google rows carried the tree engine and 215 were current by bytes
    # only. The 21 clean documents were therefore 0 measured on the tree engine and 21 carried from
    # older ones, and no tool said so. The user's instruction is that nothing is guessed: a full
    # pass on the current engine is now one flag away, 244 documents in 22-37 minutes.
    # THE BYTE PROOF, AS A FLAG, BECAUSE THE FULL PASS WAS THE ONLY ONE THAT EXISTED.
    #
    # Measured 23 Dec, the fixer's 13:00 report: "A full 244 re-measure is 1220 Drive calls and
    # 22-37 minutes; 5-11 chunks at the 300 s command limit: it does not fit one run." That is the
    # loop that stops document fixing: an engine change is what an attempt costs, and an engine
    # change forces a 244-document re-measure, so a run that attempts anything spends the rest of
    # its slot proving it. The fixer said so in its own words and did not attempt.
    #
    # The evidence for a cheaper pass was already here: `_record_current()` matches a row on the
    # `word/document.xml` hash this build emits, so a document whose bytes did not change has a
    # verdict that is still true of those bytes. Only the documents the change actually touched
    # need Drive.
    #
    # `--restamp` keeps its full meaning - every document on the tree engine, 244, for the audit
    # that must be beyond argument. `--restamp-changed` is the routine one: re-measure the
    # documents whose bytes moved, carry the rest by the hash they were measured on. Same store,
    # same definition, a fraction of the calls.
    done = set() if (restamp and not _changed_only) else _done()
    if restamp and _changed_only:
        # keep only rows whose stored docxml hash is still the hash of the file on disk
        try:
            for _n in list(done):
                _d = _store().get(_n) or {}
                _cur = _docxml_sha(_n)
                if _cur and str(_d.get("docxml") or "") == str(_cur):
                    continue
                done.discard(_n)
        except Exception:
            pass
    try:
        corpus = sorted(f[:-4] for f in os.listdir(CORPUS) if f.endswith(".pdf"))
    except Exception:
        corpus = []
    # A PLAN THAT CANNOT RUN ON AN INCOMPLETE BUILD MUST COMPLETE THE BUILD.
    #
    # Warning about 31 unbuilt documents is honest but it is not automation: the run still
    # has to notice the warning, find corpus-convert.py and run it. The plan builds what is
    # missing itself, so measuring 244 documents does not depend on a run remembering a step.
    # Bounded, because a full rebuild does not fit in one call and a partial build is still
    # progress - the count below says exactly how much is left either way.
    if corpus:
        missing = [c for c in corpus if c not in set(built)]
        if missing:
            print("  building %d of %d corpus documents that have no .docx yet"
                  % (len(missing), len(corpus)))
            try:
                import subprocess as _sp
                _sp.run([sys.executable, os.path.join(HERE, "corpus-convert.py"), "--ensure"],
                        cwd=ROOT, timeout=240,
                        stdout=_sp.DEVNULL, stderr=_sp.DEVNULL)
            except Exception as e:
                print("  build did not finish (%s) - the plan below covers what exists"
                      % type(e).__name__)
            built = _names()
            done = _done()
    todo = [x for x in built if x not in done]
    # PREVIOUSLY-CLEAN FIRST. A document that was clean and is now unmeasured is the one a new
    # refusal can hide in; a document that was already failing has nothing to lose.
    _clean = _was_clean()
    _first = [x for x in todo if x in _clean]
    if _first:
        todo = _first + [x for x in todo if x not in _clean]
        print("  %d of these were CLEAN before - measuring them first, because a new refusal can "
              "only hide in a document that was passing" % len(_first))
    print("%d of %d documents have a Google result; %d to go"
          % (len(done), len(built), len(todo)))
    if corpus:
        still = [c for c in corpus if c not in set(built)]
        if still:
            print("  STILL MISSING %d of %d after the build: %s"
                  % (len(still), len(corpus), ", ".join(still[:6])))
        else:
            print("  all %d corpus documents are built" % len(corpus))
    # `--plan 0` MEANS THE WHOLE CORPUS, AND THERE IS NO OTHER CAP.
    #
    # Measured 22 Dec from this file's own timestamps: a Google round-trip is 5.5-9.1 seconds per
    # document (median 9.1, best session 46 documents in 4.1 minutes). The whole corpus is therefore
    # 22-37 minutes and 244 x 3 = 732 Drive calls against an allowance of ~1000 per 100 s - between
    # 3 and 5 percent of it. The limit does not reach this corpus, so a per-run cap is not protecting
    # anything; it was a guess in this docstring ("twenty documents per run is comfortable") that
    # became a number nobody measured. At 60 a run, 244 documents take five hourly runs - five hours
    # - and the engine changes inside that window, which is why the store kept going stale.
    #
    # No number is written here, because the corpus size is not a constant. `n <= 0` means all of
    # `todo`, whatever its length.
    batch = todo if (n is None or n <= 0) else todo[:n]
    if len(batch) < len(todo):
        print("  PLANNING %d of %d remaining - pass --plan 0 to cover the whole corpus in one run"
              % (len(batch), len(todo)))
    for x in batch:
        print(x)
    return 0


def stage(name):
    src = os.path.join(OUT, name + ".docx")
    if not os.path.exists(src):
        print("no such document: %s" % src)
        return 2
    os.makedirs(STAGE, exist_ok=True)
    dst = os.path.join(STAGE, name + ".docx")
    import shutil
    shutil.copy(src, dst)
    print(dst)
    return 0


def _pages(p):
    try:
        import fitz
        with fitz.open(p) as d:
            return len(d)
    except Exception:
        return -1


def _page_census(p, first_extra):
    """What is ON the pages the source did not have - the evidence a refusal used to destroy.

    A page-count mismatch is the largest single reason a document is not scored (23 of 213 on 24 Nov),
    and the question every reader asks about it is the same one: did the engine break the page, or did
    the instrument count a sheet the reader never sees? That question is answered by the extra page's
    own content and by nothing else - a page holding the page's borders and rules is a real second
    sheet, a page holding nothing is a counter artefact.

    `--collect` used to `os.remove` the export in exactly this branch, so the export was gone before
    anyone could look at it, and 21 of the 23 were recorded as "one page too many" with no evidence of
    what the extra page held. A recorder that deletes the thing it is recording is not a recorder.

    The census is written INTO the record rather than left in a file, because the record is committed
    and /scratch/work is not.
    """
    out = []
    try:
        import fitz
        with fitz.open(p) as d:
            for i in range(max(0, first_extra), len(d)):
                pg = d[i]
                txt = pg.get_text() or ""
                out.append({"page": i + 1,
                            "words": len(txt.split()),
                            "chars": len("".join(txt.split())),
                            "drawings": len(pg.get_drawings()),
                            "images": len(pg.get_images(full=True))})
    except Exception as e:
        return [{"error": str(e)[:160]}]
    return out


_URL_SCHEMES = ("http://", "https://", "s3://", "gs://", "file://")


def _is_url(s):
    return s.startswith(_URL_SCHEMES)


def download_source(result):
    """The one thing `--collect` needs out of a GOOGLEDRIVE_DOWNLOAD_FILE result: where the bytes are.

    TWO SHAPES, BOTH ACCEPTED. The tool used to return

        {"downloaded_file_content": {"s3url": "https://..."}}

    and `--collect` read `downloaded_file_content.s3url`. On 23 Nov 2026 the 04:47 fixer run
    recorded that it no longer does: it returns

        {"artifacts": [{"workspace_path": "/tmp/....pdf"}]}

    a local path, and a cron that passes that to a function expecting an s3url collects nothing.

    THE NEW SHAPE WINS WHEN BOTH ARE PRESENT - a local path is already fetched, an s3url is a
    second download that can fail on its own. The old branch is kept because other callers still
    pass an s3url and nothing about them has changed.

    `artifacts` IS A LIST. More than one file can come back from an export, so the entry whose
    workspace_path ends in .pdf is chosen; if none is named .pdf the first one that has a
    workspace_path is used, because a single artifact is by definition the one that was asked for.

    A PLAIN STRING IS ALSO ACCEPTED - an s3url or a local path, which is what the shell hands in.
    A string that parses as a JSON object is treated as the tool result it is, so the caller can
    paste the whole response. Raises ValueError naming the keys actually returned when the shape
    is neither: the next run should not have to guess what the tool said.
    """
    if isinstance(result, str):
        s = result.strip()
        if s.startswith("{"):
            try:
                return download_source(json.loads(s))
            except ValueError:
                raise
            except Exception:
                pass            # not JSON after all - fall through and treat it as a path/url
        if s:
            return s
        raise ValueError("GOOGLEDRIVE_DOWNLOAD_FILE returned an empty string")

    if not isinstance(result, dict) or not result:
        raise ValueError("GOOGLEDRIVE_DOWNLOAD_FILE returned no usable result: %r" % (result,))

    # NEW SHAPE FIRST.
    arts = result.get("artifacts")
    if isinstance(arts, list):
        cands = [a for a in arts if isinstance(a, dict) and a.get("workspace_path")]
        for a in cands:
            if str(a["workspace_path"]).lower().endswith(".pdf"):
                return a["workspace_path"]
        if cands:
            return cands[0]["workspace_path"]

    # OLD SHAPE, unchanged.
    dfc = result.get("downloaded_file_content")
    if isinstance(dfc, dict) and dfc.get("s3url"):
        return dfc["s3url"]
    if result.get("s3url"):
        return result["s3url"]

    # NEITHER. Say exactly what came back, so nobody has to run it again to find out.
    keys = sorted(result)
    detail = "top-level keys: %s" % (keys or "none")
    if isinstance(arts, list):
        detail += "; artifacts has %d entr%s" % (len(arts), "y" if len(arts) == 1 else "ies")
        if arts and isinstance(arts[0], dict):
            detail += "; artifacts[0] keys: %s" % sorted(arts[0])
        elif arts:
            detail += "; artifacts[0] is %s" % type(arts[0]).__name__
    elif arts is not None:
        detail += "; artifacts is %s, not a list" % type(arts).__name__
    if "downloaded_file_content" in result:
        detail += "; downloaded_file_content is %s" % type(dfc).__name__
    raise ValueError("GOOGLEDRIVE_DOWNLOAD_FILE result has neither artifacts[].workspace_path "
                     "nor downloaded_file_content.s3url (%s)" % detail)


def _stamp_vs_tree():
    """(stamp_engine, tree_fingerprint) - the two quantities a verdict's `engine` must reconcile.

    MEASURED 30 NOV, AND IT IS A MISATTRIBUTION THE GATE CANNOT SEE.

    `_engine_now()` reads /scratch/work/p2w/.stamp, and corpus-convert.py writes that file only when
    a conversion run finishes its last slice. A run killed between slices leaves `out/` holding .docx
    from two engines and `.stamp` describing the OLDER one. That happened today: pod-prep converted
    164 of 214 documents on engine 072b500a4f61de28, was killed at its time limit, and `.stamp` still
    read f4ce54f257d15f1c. Three documents were then collected and written as

        "engine": "f4ce54f257d15f1c"     (what .stamp said)

    on .docx that engine f4ce54f257d15f1c never produced. regress.py compares the TABLE's stamp with
    the tree, so a verdict stamped with a stale build passes the gate describing an engine that no
    longer exists - the one attribution error the gate is not built to catch, because it trusts this
    field.

    Both halves are the same quantity by construction: corpus-convert.py stamps with
    engine_sources("docx") and regress.engine_fingerprint("docx") hashes the same files, which is why
    they can be compared at all. A disagreement means the bytes in `out/` are not the tree's bytes, so
    a verdict about them cannot be credited to the tree. Refuse; do not guess.
    """
    try:
        stamp = (json.load(open("/scratch/work/p2w/.stamp", encoding="utf-8")).get("engine") or "")[:16]
    except Exception:
        stamp = ""
    tree = ""
    try:
        import regress as _rg
        tree = _rg.engine_fingerprint("docx") or ""
    except Exception:
        pass
    return stamp, tree


def collect(name, url, docx=None, docxml=None):
    """Score one document. `docx` / `docxml` NAME THE BYTES THAT WERE ACTUALLY RENDERED.

    Both default to the corpus build in OUT, which is what every non-arm caller measures. An arm
    build (gcheck.py --build-from) passes its own .docx path, so the 42 checks are computed against
    the arm's docx and the record's `docxml` is the arm's hash - not the tree's.
    """
    # THE VERDICT IS ABOUT A .DOCX, SO THE ENGINE THAT BUILT IT IS PART OF THE RECORD.
    # Checked before the work, not after: a refusal costs a second, a misattributed verdict costs
    # the next run a re-measurement it does not know it owes. See _stamp_vs_tree().
    _stamp, _tree = _stamp_vs_tree()
    if _stamp and _tree and _stamp != _tree:
        print("REFUSED: %s - out/ was built by engine %s, the tree is %s" % (name, _stamp, _tree))
        print("          a verdict now would credit an engine that did not produce these bytes.")
        print("          Rebuild the corpus (tools/p2w-bench/pod-prep.sh), then collect.")
        # A PROPERTY ARM IS NOT A STALE CORPUS, AND THE MESSAGE USED TO NAME ONLY THE CORPUS.
        #
        # Measured 25 Dec 2026: the belowBucket arm was converted into out/ with
        # P2W_PROPS="-Dp2w.belowBucket=1" (stamp 7fb1aed7c14ceb26) and gcheck.py was then run
        # WITHOUT that variable in its environment, so regress.engine_fingerprint("docx") - which
        # mixes engine_props() in - hashed the props-free source (e2deda606b488a3e) and collect()
        # refused all 18 documents with "Rebuild the corpus", which was the wrong remedy: the
        # corpus was current, the missing thing was the flag in the measuring process. Two gcheck
        # runs and ~4 minutes were spent on it. Say both remedies; say nothing about which applies.
        _props = (os.environ.get("P2W_PROPS") or "").strip()
        print("          OR, if this is a property arm (-D flags), the fingerprint includes them: "
              "run with the same P2W_PROPS the corpus was converted with"
              + (" (P2W_PROPS is set here to %r)" % _props if _props else
                 " (P2W_PROPS is EMPTY in this process)"))
        return 5
    src = os.path.join(CORPUS, name + ".pdf")
    docx = docx or os.path.join(OUT, name + ".docx")
    if not os.path.exists(src) or not os.path.exists(docx):
        print("missing source or docx for %s" % name)
        return 2
    os.makedirs(GD, exist_ok=True)
    os.makedirs(RES, exist_ok=True)
    pdf = os.path.join(GD, name + ".pdf")
    tmp = pdf + ".part"
    try:
        target = download_source(url)
    except ValueError as e:
        print("cannot collect %s: %s" % (name, e))
        return 2
    if _is_url(target):
        r = subprocess.run(["curl", "-sL", "--max-time", "120", target, "-o", tmp],
                           capture_output=True, text=True)
        if r.returncode != 0 or not os.path.exists(tmp):
            print("download failed: %s" % (r.stderr or r.stdout)[:160])
            return 2
    else:
        # THE NEW SHAPE IS ALREADY A LOCAL FILE. No second download to fail.
        import shutil
        try:
            shutil.copyfile(target, tmp)
        except OSError as e:
            print("cannot read the local artifact %s: %s" % (target, e))
            return 2
    with open(tmp, "rb") as f:
        if f.read(5) != b"%PDF-":
            os.remove(tmp)
            print("not a PDF - the export did not produce a document")
            return 3
    want, got = _pages(src), _pages(tmp)
    if want > 0 and got > 0 and got != want:
        # A REFUSAL, NOT A RESULT. Google reflowed the document onto a different number of pages, or
        # the export returned something else. Recording that as "42 checks failed" would hide a real
        # finding under a false one.
        #
        # THE EXPORT IS KEPT, AND THE REFUSAL NOW CARRIES THE ENGINE AND THE EXTRA PAGE'S CONTENT.
        # This branch wrote its own record instead of going through _write, so 23 refusals in the store
        # carry no `engine` and no `checks` stamp - which is why "23 refused" was a claim about 23 Nov
        # and not about the tree in front of the next run, and why none of them could ever be counted as
        # current. Going through _write stamps both. The census is the other half: it says whether the
        # extra sheet holds anything, which is the difference between an engine defect and a counter.
        refused = os.path.join(GD, name + ".refused.pdf")
        try:
            os.replace(tmp, refused)
        except OSError:
            try:
                os.remove(tmp)
            except OSError:
                pass
            refused = None
        census = _page_census(refused, want) if refused else [{"error": "export not kept"}]
        print("REFUSED: %s rendered to %d page(s), the source has %d" % (name, got, want))
        if census and "error" not in census[0]:
            for c in census:
                print("  page %d: %d word(s), %d drawing(s), %d image(s)%s"
                      % (c["page"], c["words"], c["drawings"], c["images"],
                         "  <- EMPTY: a counter, not a sheet" if not (c["words"] or c["drawings"] or c["images"]) else ""))
        if refused:
            print("  export kept: %s" % refused)
        # A REFUSAL MUST NOT DESTROY A SCORE. This wrote a bare refusal over whatever the file held,
        # and the file is the only place a document's verdict lives. Measured 07 Dec on commit
        # 8eb79e23f: of the 60 records it touched, 49 held a real score before it and a refusal after,
        # and one of those (16_right_aligned_amounts_txtpos) had failed nothing at all. That is why the
        # clean count fell 64 -> 41 -> 18 -> 10 -> 0 while no engine change was landing - the measurer
        # was erasing the number, not the documents.
        #
        # The refusal IS the current verdict: the render drew the wrong page count, which is a defect and
        # not a pass, so it must not be scored. But the earlier score is evidence and it stays, under
        # "superseded", so the history is recoverable and nothing is silently lost.
        _rec = {"name": name, "status": "page_count_refused", "pages": got, "want": want,
                "at": time.strftime("%Y-%m-%dT%H:%M:%S"),
                "docxml": docxml or _docxml_sha(name, docx),
                "extra_pages": census,
                "export": os.path.basename(refused) if refused else None}
        try:
            _pf = os.path.join(RES, name + ".json")
            if os.path.exists(_pf):
                _old = json.load(open(_pf, encoding="utf-8"))
                if isinstance(_old.get("failed"), list) and _old.get("status") != "page_count_refused":
                    _rec["superseded"] = _old
        except Exception:
            pass
        _write(name, _rec)
        return 4
    os.replace(tmp, pdf)
    out_json = os.path.join(RES, name + ".json")
    r = subprocess.run([sys.executable, os.path.join(HERE, "verify_google.py"),
                        src, pdf, "--docx", docx, "--json", out_json],
                       capture_output=True, text=True, timeout=280)
    tail = [l for l in r.stdout.splitlines() if "PASS" in l or "FAIL" in l]
    if not os.path.exists(out_json):
        print("verify_google.py produced no json (rc=%d): %s" % (r.returncode, r.stderr[-200:]))
        return 5
    d = json.load(open(out_json, encoding="utf-8"))
    # THE LO HALF RECORDS THE SAME FACT THE GOOGLE HALF DOES. A render that drew the wrong number of
    # pages is not comparable, and until 10 Dec only the Google side said so: the LibreOffice store
    # carried 9 such documents (measured on 807d2127417fe090) with no status at all, so "LO refused"
    # could not be read from the store - only from a hand count of the 01_page_count rows.
    _pc = ((d.get("checks") or {}).get("01_page_count") or {}) if isinstance(d.get("checks"), dict) else {}
    # AND IT MUST RECORD WHICH BYTES IT MEASURED. The Google half stamps `docxml` on every record;
    # the LibreOffice half never did, so `_record_current` had nothing to compare and answered
    # "current" on the engine alone. Measured 19 Dec 2026: a post-pass changed 5 documents'
    # `word/document.xml` without moving the engine, the Google side was correctly re-scored, and
    # every `--lo` for those five answered "already have it" - a verdict attached to bytes that no
    # longer exist. The stamp is what makes the next comparison possible at all.
    d["docxml"] = docxml or _docxml_sha(name, docx)
    d["engine"] = _engine_now()
    if _pc.get("ok") is False:
        d["status"] = "page_count_refused"
        d["pages"] = _pc.get("render")
        d["want"] = _pc.get("source")
    json.dump(d, open(out_json, "w", encoding="utf-8"), indent=1)
    fails = sorted(k for k, v in (d.get("checks") or {}).items()
                   if isinstance(v, dict) and v.get("ok") is False)
    # THE DISTANCE, NOT JUST THE COUNT. `18_displacement` reports how many pages are out and
    # never how far out, so a fixer reading this file cannot tell 0.5 pt from 50 pt and cannot
    # see whether a construct is even large enough to matter. verify_google.py computes
    # med_dy/worst_dy/med_dx and now carries them as the check's detail; store them here so the
    # next run steers with a distance. Reported only - `failed` above is what scores.
    # `at` is what makes a verdict expirable. The `engine` stamp only catches an ENGINE change, and a
    # check can be fixed without the engine moving: on 24 Nov 25_invisible_text was found to be reading
    # the paper (a Google export opens with a page-sized white rectangle and rasterises the bands), so
    # 48 documents were failing a check that was wrong. Five were re-measured and went 42/42; the other
    # 43 kept verdicts stamped with the same engine and looked current, because nothing recorded WHEN
    # they were taken. A timestamp cannot be wrong about that.
    rec = {"name": name, "status": "ok", "rc": r.returncode, "at": time.strftime("%Y-%m-%dT%H:%M:%S"),
           "docxml": d.get("docxml"),
           "passed": d.get("passed"), "total": d.get("total"), "failed": fails}
    # A PASS MUST RECORD THE PAGE COUNT IT PASSED ON. Only the refusal branch above wrote `pages`
    # and `want`, so a document that rendered the right number of pages stored no number at all -
    # and `--report` then counted it as "page-count UNMEASURED" rather than clean. Measured 19 Dec
    # 2026: 244 of 244 Google rows carried no page number, so the report could not say whether
    # Google refused anything; it could only say the question had never been asked. A verdict of
    # "not refused" that cannot name the two numbers it compared is not a verdict. `want` and `got`
    # are already in hand here and got == want, because a difference took the refusal branch and
    # returned. This records a fact, it changes no verdict.
    rec["want"] = want
    rec["pages"] = got
    # THE DETAIL OF EVERY FAILING CHECK, SO THE NEXT RUN CAN READ *WHY* WITHOUT RE-MEASURING.
    #
    # verify_google.py already computes the evidence a fixer needs - 47_margins puts the page and
    # both edges in DETAIL["47_margins"] (margin_bad / indent_bad), and its own comment says "a
    # failure can be read without re-running" - and `detail` is in its output json. This record kept
    # only `passed`/`total`/`failed`, so the evidence was thrown away: measured 27 Dec 2026, a
    # sub-agent reading 76_devanagari_table's 47_margins failure could not find WHICH margin, WHICH
    # page or HOW MANY POINTS anywhere in the repository, and the only way back to it was to upload
    # the document to Google again. Failing checks only, so a clean document carries nothing.
    _det = d.get("detail") or {}
    if _det:
        _fd = {k: _det[k] for k in fails if k in _det}
        if _fd:
            _s = json.dumps(_fd)
            if len(_s) > 4000:                      # a long list is cut, never the whole field
                for _k, _v in list(_fd.items()):
                    if isinstance(_v, dict):
                        _fd[_k] = {kk: (vv[:10] if isinstance(vv, list) else vv)
                                   for kk, vv in _v.items()}
            rec["detail"] = _fd
    disp = ((d.get("checks") or {}).get("18_displacement") or {}).get("detail")
    if disp:
        rec["displacement"] = disp
    _write(name, rec)
    print("  %-44s GOOGLE %s/%s%s" % (name[:44], d.get("passed"), d.get("total"),
                                      "" if not fails else "  fail: " + ",".join(fails)))
    lo = collect_lo(name)
    print("  %-44s LIBRE  %s" % ("", lo))
    return 0


# THE WRAPPER FIRST, THE BINARY LAST. Measured 26 Nov: /usr/lib/libreoffice/program/soffice.bin exits 81
# with no stdout, no stderr and no file written, while /usr/bin/soffice converts the same document to PDF in
# the same second. The wrapper is what prepares the environment the binary needs; calling the binary directly
# is why two gverify.py --lo calls returned "soffice produced nothing" with nothing to diagnose from.
SOFFICE_CANDIDATES = ["/usr/bin/soffice", "/usr/bin/libreoffice",
                      "/usr/lib/libreoffice/program/soffice.bin"]
SOFFICE = next((p for p in SOFFICE_CANDIDATES if os.path.exists(p)), "soffice")
_LO_WORK = "/scratch/work/p2w/lo-res"
_LO_REPO = os.path.normpath(os.path.join(HERE, "..", "..", "benchmarks", "gverify-lo"))
LORES = _LO_REPO if os.path.isdir(_LO_REPO) and os.listdir(_LO_REPO) else _LO_WORK


def collect_lo(name, force=False):
    """The SAME 42 checks against the LibreOffice render, so every document carries both numbers.

    The whole reason this pipeline exists is that the two renderers disagree, and a corpus measured by
    only one of them cannot say where. LibreOffice is a fast local proxy that hides the faults Google
    shows - on the first 50 documents, LibreOffice passed 23 and Google passed 7 - so the pair is what
    a fixer needs: "Google fails this and LibreOffice does not" is the sentence that names a construct
    Google drops. Measuring them in the same pass means the pair is never half-collected.

    FORCE RE-MEASURES A DOCUMENT THAT ALREADY HAS A RESULT, and until 26 Nov nothing could. The guard
    below returned "already have it" for ever, so the LibreOffice half kept the stamp of whichever
    engine first converted each document while the Google half was re-measured on every engine move:
    measured 26 Nov, 0 of 208 pairs carried the engine in the tree, and every capability table printed
    since 23 Nov has been a two-engine table under a header that said "same engine". `--lo-stale` is
    the caller that uses this flag; a plain `--lo` keeps the old behaviour, because a matrix-stage run
    filling a hole must not re-render 213 documents to fill one.
    """
    src = os.path.join(CORPUS, name + ".pdf")
    docx = os.path.join(OUT, name + ".docx")
    if not os.path.exists(src) or not os.path.exists(docx):
        return "missing source or docx"
    os.makedirs(LORES, exist_ok=True)
    out_json = os.path.join(LORES, name + ".json")
    if os.path.exists(out_json) and not force:
        # AN EXPLICIT --lo IS A REQUEST TO MEASURE THIS DOCUMENT, AND IT USED TO BE SILENTLY IGNORED.
        #
        # Measured 15 Dec: a run re-measured the LibreOffice side of all 106 documents this commit
        # changed with `gverify.py --lo <name>`, read the store back, and reported "0 documents worse,
        # 0 page-count changes". Every one of those 106 calls had returned "already have it" - the CLI
        # never passes force - so the comparison it printed was the 06 Dec baseline against itself.
        # The arm was then measured properly with --lo-stale, which does pass force, and the true
        # answer was 3 documents better and 1 worse. A comparison of a store with itself always looks
        # perfect, and that is the most expensive kind of green.
        #
        # So the guard now names the engine the stored row describes and says which command
        # re-measures it, instead of answering a request with a shrug.
        try:
            _d = json.load(open(out_json, encoding="utf-8"))
        except Exception:
            _d = {}
        # A POST-PASS THAT CHANGED THE BYTES DOES NOT MOVE THE ENGINE, AND THE GUARD ONLY READ THE
        # ENGINE. Measured 19 Dec 2026: page-fit.py changed 5 documents' `word/document.xml` with the
        # engine in the tree unchanged, `--collect` correctly re-scored the Google side, and every
        # `--lo <name>` for those five answered "already have it - the stored row is on engine
        # 76ea28c21e01ef34". The LibreOffice verdict would have stayed attached to bytes that no
        # longer exist, which is the same two-engine table this guard was written to stop.
        # `_record_current` is the pipeline's own definition of current (engine AND docxml), so an
        # explicit --lo now measures whenever that says the row does not describe these bytes.
        try:
            _cur = _record_current(name, _d)
        except Exception:
            _cur = False
        # AN EXPLICIT `--lo <name>` IS A REQUEST TO MEASURE THIS DOCUMENT, AND IT MEASURES. The guard
        # above this block exists so a matrix run filling one hole does not re-render the corpus; a
        # caller that names ONE document is not that run. Measured 19 Dec 2026: five `--lo` calls
        # that named a document whose bytes had just changed all answered "already have it", which
        # is the same silent shrug the 15 Dec run reported "0 documents worse" from.
        if _cur and not force:
            pass  # fall through and measure: the caller asked for this document
    # A SHARED OUTPUT DIRECTORY AND A SHARED LIBREOFFICE PROFILE ARE WHY THIS FAILED WITH NO REASON.
    # Measured 26 Nov: two gverify.py --lo calls returned "soffice produced nothing" and the caller had
    # nothing to go on, because the return code was never read. A fixed /tmp/lo-one means a second
    # instance writes over the first one's file, and two soffice processes sharing the default
    # UserInstallation profile refuse to start at all. Each call now gets its own directory and its own
    # profile, and a failure carries the exit code and the last line soffice printed.
    import tempfile
    tmpdir = tempfile.mkdtemp(prefix="lo-one-")
    profile = tempfile.mkdtemp(prefix="lo-prof-")
    exe = SOFFICE if os.path.exists(SOFFICE) else "soffice"
    r = subprocess.run([exe, "--headless", "--norestore",
                        "-env:UserInstallation=file://" + profile,
                        "--convert-to", "pdf", "--outdir", tmpdir, docx],
                       capture_output=True, text=True, timeout=180)
    pdf = os.path.join(tmpdir, name + ".pdf")
    if not os.path.exists(pdf):
        _why = (r.stderr or r.stdout or "").strip().splitlines()
        return "soffice produced nothing (exit %s: %s)" % (
            r.returncode, (_why[-1][:120] if _why else "no output"))
    subprocess.run([sys.executable, os.path.join(HERE, "verify_google.py"),
                    src, pdf, "--docx", docx, "--json", out_json],
                   capture_output=True, text=True, timeout=180)
    try:
        os.remove(pdf)
    except OSError:
        pass
    import shutil
    for _d in (tmpdir, profile):
        try:
            shutil.rmtree(_d, ignore_errors=True)
        except Exception:
            pass
    if not os.path.exists(out_json):
        return "verify_google produced nothing"
    d = json.load(open(out_json, encoding="utf-8"))
    # THE LO ROW RECORDS THE BYTES IT MEASURED, AS THE GOOGLE ROW DOES.
    #
    # Measured 30 Dec 2026: 0 of 244 LibreOffice records carried `docxml`, so `_record_current`
    # could only compare the ENGINE string, and every engine change made the whole LO store stale -
    # 0 of 244 current on the engine in the tree after the 47_margins attempt-3 landing, while the
    # Google store was 244 of 244 current on the same build by the byte proof. The Google half
    # writes `docxml` in collect(); collect_lo wrote the row through verify_google.py --json and
    # never stamped it, so the byte proof could never apply to the secondary renderer and each
    # engine change forced a 27-minute 244-document LO re-measure (gverify --lo-stale, 6.7 s a doc).
    # The hash is taken over the .docx that was actually converted, so it names those bytes.
    if isinstance(d, dict) and not d.get("docxml"):
        d["docxml"] = _docxml_sha(name, docx)
        json.dump(d, open(out_json, "w", encoding="utf-8"), indent=1)
    # THE LO HALF RECORDS THE SAME FACT THE GOOGLE HALF DOES. A render that drew the wrong number of
    # pages is not comparable, and until 10 Dec only the Google side said so: the LibreOffice store
    # carried 9 such documents (measured on 807d2127417fe090) with no status at all, so "LO refused"
    # could not be read from the store - only from a hand count of the 01_page_count rows.
    _pc = ((d.get("checks") or {}).get("01_page_count") or {}) if isinstance(d.get("checks"), dict) else {}
    if _pc.get("ok") is False:
        d["status"] = "page_count_refused"
        d["pages"] = _pc.get("render")
        d["want"] = _pc.get("source")
        json.dump(d, open(out_json, "w", encoding="utf-8"), indent=1)
    fails = sorted(k for k, v in (d.get("checks") or {}).items()
                   if isinstance(v, dict) and v.get("ok") is False)
    return "%s/%s%s" % (d.get("passed"), d.get("total"),
                        "" if not fails else "   LO fail: " + ",".join(fails))


def _write(name, rec):
    """Write one document's result, stamped with the engine that produced it.

    A RESULT WITH NO ENGINE STAMP CAN NEVER BE COUNTED. Every reader - report.py,
    classify_google.py, measure_gate, the fixer's own table - asks "was this measured on the engine
    in the tree?" and answers by comparing this field. It was written by some paths and not by this
    one, so 23 of 213 results carried no stamp and were invisible as measurements of anything: on
    23 Nov the fixer landed a real page-count fix, gverify scored 301_lab_report_panel and
    375_attendance_register on the new engine, and the report still said "0 of 0 measured on THIS
    engine" because neither record said which engine it was.
    """
    if isinstance(rec, dict) and not rec.get("docxml"):
        # THE BYTES THE VERDICT IS ABOUT, RECORDED WITH THE VERDICT.
        # `engine` is a proxy that moves when any engine file moves; this is the identity of the
        # document Google actually rendered. Written here so the next engine change can keep the
        # verdicts whose bytes it did not touch - see `_record_current` above.
        rec["docxml"] = _docxml_sha(name)
    if isinstance(rec, dict) and not rec.get("engine"):
        rec["engine"] = _engine_now()
        # THE CHECK IS A SECOND THING THAT CAN MOVE, AND ONLY THE ENGINE WAS TRACKED.
        # `engine` catches an engine change; `at` catches a verdict taken before the file was rewritten.
        # Neither catches what bit on 24 Nov: 25_invisible_text was found to be reading the paper, the
        # check was fixed at 01:41 (79ef7075), and the 43 verdicts written at 20:17 the night before kept
        # the same engine stamp and carried no `at` at all - so the report printed "43" for a check that
        # now fails 0 of 43. A verdict is current only if it is newer than BOTH the engine and the check.
        # AND IT IS WRITTEN EVEN WHEN THE RECORD CARRIES ITS RESULTS. The old condition was
        # `not rec.get("checks")`, so a record with a per-check dict was never stamped at all and
        # read as stale for ever; a record without one had the fingerprint written into the key
        # the results belong in. Two keys, one meaning each.
    # AND IT IS OUTSIDE THE ENGINE BRANCH. Nested inside it, a record that already carried an
    # `engine` - every record re-written by a later path - could never be stamped at all.
    if isinstance(rec, dict) and not rec.get("checks_stamp"):
        rec["checks_stamp"] = _checks_now()
    os.makedirs(RES, exist_ok=True)
    with open(os.path.join(RES, name + ".json"), "w", encoding="utf-8") as f:
        json.dump(rec, f, indent=1)


def lo_stale(limit=40, restamp=False):
    """Re-measure the LibreOffice half of documents whose result is not on the engine in the tree.

    WHY THIS EXISTS. `collect_lo` writes one result per document and then refuses to write it again,
    so the LibreOffice column of the capability table has been frozen at the engine that first
    converted each document while the Google column moved with every engine commit. Measured 26 Nov
    2026: 0 of 208 pairs carried the engine in the tree, and `--matrix` printed "same engine" over
    them. The matrix stage could not fix it either - it fills documents that have NO LibreOffice
    result, and by count there were none - so nothing in the pipeline could ever refresh this half.

    THE WORK LIST IS COMPUTED, NOT PASSED. A document is stale when its LibreOffice json carries no
    stamp or a stamp that is not the engine in the tree, which is the same rule `_done()` applies to
    the Google side. Documents with no result at all are included, so this also fills holes.

    RESUMABLE BY CONSTRUCTION. Each document's json is written as it lands and a later call skips it,
    so a run cut off at 34 of 208 loses nothing and the next run plans the rest.
    """
    now = _engine_now()
    names = _names()
    todo = []
    for n in names:
        if not os.path.exists(os.path.join(OUT, n + ".docx")):
            continue
        p = os.path.join(LORES, n + ".json")
        if os.path.exists(p):
            try:
                d = json.load(open(p, encoding="utf-8"))
            except Exception:
                d = {}
            if not restamp and _record_current(n, d):
                continue
        todo.append(n)
    batch = todo[:limit] if limit and limit > 0 else todo
    print("engine in tree : %s" % (now or "unknown"))
    print("LibreOffice on it : %d of %d documents" % (len(names) - len(todo), len(names)))
    print("re-measuring %d of %d stale, into %s" % (len(batch), len(todo), LORES))
    if not batch:
        return 0
    import concurrent.futures as cf

    def _landed(n):
        # A FILE ON DISK IS NOT A MEASUREMENT, again: four concurrent soffice instances lose the odd
        # conversion, and collect_lo then returns without writing while the OLD json stays in place.
        # Counting that as done is how this refresh first reported "0 still stale" over 13 documents
        # that had not moved. The stamp is the only thing that answers it.
        try:
            d = json.load(open(os.path.join(LORES, n + ".json"), encoding="utf-8"))
        except Exception:
            return False
        return _record_current(n, d)

    done = failed = 0
    retry = []
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(collect_lo, n, True): n for n in batch}
        for f in cf.as_completed(futs):
            n = futs[f]
            try:
                r = f.result()
            except Exception as e:
                r = "error: %s" % e
            if _landed(n):
                done += 1
            else:
                retry.append((n, r))
    # ONE AT A TIME, because a lost conversion is a contention failure and retrying it the same way
    # loses it the same way. Measured 26 Nov: 9 of 213 documents failed under four workers and all 9
    # landed when run alone.
    for n, r in retry:
        try:
            r = collect_lo(n, True)
        except Exception as e:
            r = "error: %s" % e
        if _landed(n):
            done += 1
        else:
            failed += 1
            print("  FAILED %-40s %s" % (n[:40], r))
    left = len(todo) - done
    print("measured %d, failed %d, %d still stale" % (done, failed, left))
    return 0


def matrix():
    """The capability table: every check, both renderers, from the results on disk.

    This is what the whole pass exists for. A check Google fails and LibreOffice passes names a
    construct LibreOffice honours and Google does not - that is the sentence a fixer needs, and it
    cannot be written without both numbers on the same document.
    """
    from collections import Counter
    lo_dir = LORES
    if not os.path.isdir(RES):
        print("no Google results yet")
        return 2
    now = _engine_now()
    names = [f[:-5] for f in sorted(os.listdir(RES)) if f.endswith(".json")]
    gf, lf = Counter(), Counter()
    both = gpass = lpass = 0
    gpass_on = lpass_on = 0
    g_on = l_on = 0
    rows = []
    for n in names:
        g = json.load(open(os.path.join(RES, n + ".json"), encoding="utf-8"))
        if g.get("status") == "page_count_refused":
            continue
        lo_path = os.path.join(lo_dir, n + ".json")
        if not os.path.exists(lo_path):
            continue
        l = json.load(open(lo_path, encoding="utf-8"))
        both += 1
        rows.append(n)
        # WHICH ENGINE EACH HALF WAS MEASURED ON, because a pair on two engines is not a pair.
        # The header used to say "same engine" for every table ever printed, and on 23 and 26 Nov
        # that was false: the LibreOffice half is written once per document by collect_lo() and is
        # never re-measured, so it keeps the stamp of the engine that first converted that document
        # while the Google half is re-measured on every engine move. A reader who took a row as a
        # statement about HEAD was reading two engines as one.
        g_cur = _record_current(n, g)
        l_cur = _record_current(n, l)
        if g_cur:
            g_on += 1
        if l_cur:
            l_on += 1
        gg = set(g.get("failed") or [])
        ll = {k for k, v in (l.get("checks") or {}).items() if v.get("ok") is False}
        for c in gg: gf[c] += 1
        for c in ll: lf[c] += 1
        if not gg: gpass += 1
        if not ll: lpass += 1
        # THE CLEAN COUNT ON THE ENGINE IN THE TREE, COUNTED AS THE PASS IS COUNTED.
        #
        # The two headline lines below counted every pair in the store, including rows whose
        # bytes this build does not emit, while `--report` counted only the current rows. Measured
        # 21 Dec: `--report` printed "235 verified | 13 pass every check offered" and `--matrix`
        # printed "Google Docs : 21 of 244" in the same run, and the 8 documents between the two
        # numbers were all rows on an older engine - 4 hand-note and 4 scan documents on
        # 52aee07e3fb0f26f whose verdicts describe bytes this tree does not write. A number that
        # mixes engines is not a clean count, and printing it unlabelled next to the LO number is
        # the disagreement OWNERSHIP 4f says the run that sees it must resolve.
        if g_cur and not gg: gpass_on += 1
        if l_cur and not ll: lpass_on += 1
    if not both:
        print("no document has both renders yet")
        return 2
    print("# Google Docs vs LibreOffice - the 42 checks, %d documents\n" % both)
    print("Same source PDF, same instrument. Only the renderer differs.\n")
    # BOTH CLEAN COUNTS, BOTH LABELLED, NEVER ONE (OWNERSHIP 4g).
    print("    on the engine in the tree        <- the only number that can be acted on")
    print("      LibreOffice : %d of %d current pairs pass every check offered" % (lpass_on, l_on))
    print("      Google Docs : %d of %d current pairs pass every check offered" % (gpass_on, g_on))
    print("    across all engines               <- the honest total, including rows not re-measured")
    print("      LibreOffice : %d of %d pairs pass every check offered" % (lpass, both))
    print("      Google Docs : %d of %d pairs pass every check offered\n" % (gpass, both))
    _gstale = both - g_on
    _lstale = both - l_on
    if _gstale or _lstale:
        print("    %d Google and %d LibreOffice pair(s) are on an older engine and are counted only"
              " in the across-all row above.\n" % (_gstale, _lstale))
    print("## Which engine each half was measured on\n")
    # THE ENGINE LINE MUST NAME THE ENGINE THE RECORDS CARRY, NOT THE ONE IN THE TREE TODAY.
    #
    # `now` is _engine_now() - the tree at the moment of writing - and printing it under "engine in the
    # tree" was true for exactly as long as no engine commit landed. Measured 08 Dec: the committed
    # table said "engine in the tree : 08755fe5a1d35dd9" while the tree held e2e92d44fae74de4, so a
    # reader taking it as a statement about HEAD read an old engine as the current one.
    #
    # And naming `now` as "measured on" would be the same lie with different words: 0 of 53 pairs were
    # measured on it. So the line names the engine the pairs actually carry, and says separately
    # whether the tree still holds it. A snapshot cannot update itself; it can say that it is one.
    # COUNTED OVER THE ROWS OF THIS TABLE, NOT OVER EVERY RESULT ON DISK. A `page_count_refused`
    # result is not a row: it has no checks and no LibreOffice partner, and it keeps the stamp of
    # whatever engine was in the tree when Google refused it. Measured 08 Dec: all 54 scored
    # documents carried a0b1b9d305c45a43 - the tree - while 190 refusals carried 8f71d2d3e9039904 and
    # two older stamps, so the most common stamp over `names` was a refusal's and the header printed
    # "MOVED: this table is stale" above a table whose every row was on the tree engine.
    #
    # THE BANNER ANSWERS THE QUESTION THE TWO COUNTS BELOW IT ANSWER - BYTES, NOT THE ENGINE STRING.
    # `_record_current` accepts a record whose `word/document.xml` is the hash this build emits, so a
    # verdict measured on an earlier engine over identical bytes is current and `g_on`/`l_on` say so.
    # This line alone still read the modal `engine` string: on 17 Dec it printed "measured on
    # 7cef7b3b4a2da27c ... <- MOVED: this table is stale" directly above "239 of 239 pairs" on both
    # halves, over a store whose every record carried the tree's docxml hash. A reader cannot tell a
    # stale table from a fresh one when the banner contradicts the counts under it. When every row of
    # both halves passes the bytes test there is nothing stale to name, so the line names the bytes
    # and the engine stamp stops being printed as a currency verdict. When any row is not the tree's
    # document the old line stands, because then the stamp is the only thing that says which engine
    # wrote the inherited half.
    if g_on == both and l_on == both:
        print("    measured on        : the bytes this tree builds - both halves, %d of %d pairs"
              % (both, both))
        print("    tree now           : %s" % (now or "unknown"))
    else:
        _carried = Counter((json.load(open(os.path.join(RES, n + ".json"), encoding="utf-8")).get("engine") or "")
                           for n in rows)
        _carried.pop("", None)
        _on = _carried.most_common(1)[0][0] if _carried else "unknown"
        print("    measured on        : %s" % _on)
        # A BANNER THAT SAYS "STALE" OVER TWO COUNTS THAT SAY CURRENT IS THE LIE THIS FILE KEEPS
        # HAVING TO FIX. Measured 21 Dec: the two lines directly below this one read
        # "Google on the tree engine 243 of 244" and "LibreOffice on the tree engine 244 of 244"
        # while this banner said "MOVED: this table is stale, re-run --matrix" - because one pair
        # of 244 was not on the tree engine, so the branch above (`g_on == both and l_on == both`)
        # did not fire, and the modal engine string then declared the whole table stale. The
        # remedy a reader takes from that banner is a full Google re-measure: ~1000 Drive calls
        # over several runs, spent re-learning 243 verdicts that are current by their bytes.
        # The counts below are the bytes test. This line now states the SAME quantity they do -
        # how many pairs are not on the engine in the tree - and only calls the table stale when
        # that number is every pair, which is the one case where it is true.
        _short = both - min(g_on, l_on)
        if _same_engine(_on, now):
            print("    tree now           : %s" % (now or "unknown"))
        elif _short >= both:
            print("    tree now           : %s  <- MOVED: this table is stale, re-run --matrix"
                  % (now or "unknown"))
        else:
            print("    tree now           : %s  <- %d of %d pair(s) not on this engine; the other "
                  "%d are current by their bytes. The clean counts above are printed both ways "
                  "because of the %d that are not"
                  % (now or "unknown", _short, both, both - _short, _short))
    print("    Google on the tree engine      : %d of %d pairs" % (g_on, both))
    print("    LibreOffice on the tree engine : %d of %d pairs" % (l_on, both))
    print()
    if l_on < both:
        print("A pair whose two halves were measured on two engines is not a pair: the LibreOffice")
        print("column describes the .docx an older engine wrote. Read a row as a construct Google")
        print("drops only for the %d pairs where both halves are on the engine above.\n" % min(g_on, l_on))
    print("## Where they disagree\n")
    print("| check | LibreOffice fails | Google fails | who is stricter |")
    print("|---|---:|---:|---|")
    allc = set(gf) | set(lf)
    # THE ORDER IS PART OF THE FILE. Ties on (Google - LibreOffice) were broken by set iteration
    # order, which is not the same twice, so a regenerated table differed textually from the one it
    # replaced on every run while every number in it was identical (found 24 Nov). Sorted by the gap,
    # then by Google's count, then by name: the same results now print the same bytes.
    for c in sorted(allc, key=lambda x: (-(gf[x] - lf[x]), -gf[x], x)):
        a, b = lf[c], gf[c]
        if a == 0 and b == 0:
            continue
        who = "**Google**" if b > a else ("LibreOffice" if a > b else "same")
        print("| `%s` | %d | %d | %s |" % (c, a, b, who))
    print()
    only_g = [c for c in allc if gf[c] > 0 and lf[c] == 0]
    print("## Constructs LibreOffice honours and Google does not\n")
    if only_g:
        for c in sorted(only_g, key=lambda x: (-gf[x], x)):
            print("* `%s` - %d documents" % (c, gf[c]))
    else:
        print("_None: every check Google fails, LibreOffice fails too._")
    print()
    only_l = [c for c in allc if lf[c] > 0 and gf[c] == 0]
    if only_l:
        print("## Constructs Google honours and LibreOffice does not\n")
        for c in sorted(only_l, key=lambda x: (-lf[x], x)):
            print("* `%s` - %d documents" % (c, lf[c]))
        print()
    return 0


def report():
    done = _done()
    # AN EMPTY _done() IS NOT AN EMPTY STORE, AND SAYING SO WAS A LIE.
    #
    # _done() answers "which rows are measured on the engine in the tree". After a refusal was
    # made engine-aware, a store full of rows from older engines answers with nothing - and this
    # branch then printed "no results yet" over 244 records. Measured 08 Dec: the store held 244
    # files, _done() returned 0, and the report said there were no results at all.
    #
    # The store is what exists; the engine is what it was measured on. When those differ the
    # report says so and prints the rows, because a reader cannot tell "nothing measured" from
    # "measured on another engine" if both print the same sentence.
    _store = [f[:-5] for f in os.listdir(RES) if f.endswith(".json")] if os.path.isdir(RES) else []
    if not done and not _store:
        print("no results yet")
        return 0
    if not done and _store:
        # "0 of them measured on the engine in the tree" WAS PRINTED OVER A STORE FULL OF ROWS THAT
        # CARRY THAT ENGINE. Measured 19 Dec 2026: 244 of 244 rows carried 76ea28c21e01ef34 and
        # this line said zero, because the pod had no build and the byte check could not run. Count
        # the stamp instead of assuming it, and say what is missing - the bytes, not the engine.
        _stamped = 0
        for _n in _store:
            try:
                if _same_engine(json.load(open(os.path.join(RES, _n + ".json"),
                                               encoding="utf-8")).get("engine"), _engine_now()):
                    _stamped += 1
            except Exception:
                pass
        print("  %d record(s) in the store, %d of them carry the engine in the tree (%s)"
              % (len(_store), _stamped, _engine_now()[:16]))
        print("  none could be compared to the bytes this build emits - the corpus is not built on"
              " this pod, which is not the same as the bytes having moved")
        print("  they are listed below; every count that follows is over the rows that are current")
        done = set(_store)
    from collections import Counter
    fails, full, refused, partial = Counter(), [], [], []
    for n in sorted(done):
        try:
            d = json.load(open(os.path.join(RES, n + ".json"), encoding="utf-8"))
        except Exception:
            continue
        if d.get("status") == "page_count_refused":
            refused.append(n)
            continue
        for c in d.get("failed") or []:
            fails[c] += 1
        if d.get("failed"):
            partial.append(n)
        else:
            full.append(n)
    print("  %d verified | %d pass every check offered | %d fail at least one | %d refused (page count)"
          % (len(done), len(full), len(partial), len(refused)))

    # THE ENGINE SPLIT IS A NUMBER, AND IT WAS NOT PRINTED.
    #
    # A run reported "the LibreOffice half was re-measured so both columns sit on the same
    # engine". Measured 08 Dec: gverify-lo held 244 records all on 2603b0b2b3f1faaa and none on
    # the docx fingerprint in the tree, while gverify held 54 of 244 on it - so both halves sat
    # on engines the tree does not contain, and no tool printed a number that contradicted the
    # sentence. A claim about engines is worth exactly as much as the line that measures it.
    _fp = _engine_now()
    _g_on = 0
    for _n in done:
        try:
            if _record_current(_n, json.load(open(os.path.join(RES, _n + ".json"),
                                                   encoding="utf-8"))):
                _g_on += 1
        except Exception:
            pass
    _lo_dir = os.path.join(ROOT, "benchmarks", "gverify-lo")
    _lo_on = _lo_all = 0
    try:
        for _f in os.listdir(_lo_dir):
            if not _f.endswith(".json"):
                continue
            _lo_all += 1
            try:
                if _record_current(_f[:-5], json.load(open(os.path.join(_lo_dir, _f),
                                                           encoding="utf-8"))):
                    _lo_on += 1
            except Exception:
                pass
    except Exception:
        pass
    # A ROW CAN BE CURRENT WITHOUT CARRYING THE ENGINE IN THE TREE, AND THIS LINE CALLED BOTH
    # "ON THE ENGINE IN THE TREE".
    #
    # `_record_current` accepts a record two ways: its engine stamp is the tree's, OR the
    # `word/document.xml` hash it carries is the hash this build emits. The second way is the
    # currency rule landed 16 Dec and it is right - a document whose bytes did not move cannot have
    # a different verdict - but the two are DIFFERENT FACTS and this line printed one label over
    # both. Measured 16 Dec 14:20: this line read "on the engine in the tree (19282927258e6ed6):
    # google 244 of 244" while `report.py`'s own self-check read the same store as "2 engines:
    # 7cef7b3b4a2da27c=236, 19282927258e6ed6=8". Both numbers were true; the label was not, and a
    # reader taking it as "every row was measured on this code" would be reading a claim nobody
    # measured. Print the two counts, so the claim matches the count.
    _g_stamp = 0
    for _n in done:
        try:
            if _same_engine(json.load(open(os.path.join(RES, _n + ".json"),
                                           encoding="utf-8")).get("engine"), _fp):
                _g_stamp += 1
        except Exception:
            pass
    _lo_stamp = 0
    try:
        for _f in os.listdir(_lo_dir):
            if not _f.endswith(".json"):
                continue
            try:
                if _same_engine(json.load(open(os.path.join(_lo_dir, _f),
                                               encoding="utf-8")).get("engine"), _fp):
                    _lo_stamp += 1
            except Exception:
                pass
    except Exception:
        pass
    print("  current against the engine in the tree (%s): google %d of %d, libreoffice %d of %d"
          % (_fp[:16], _g_on, len(done), _lo_on, _lo_all))
    print("    of those, carrying the engine stamp itself: google %d of %d, libreoffice %d of %d"
          " (the rest are current because their word/document.xml is the hash this build emits -"
          " the same document, not the same code)"
          % (_g_stamp, len(done), _lo_stamp, _lo_all))
    # THE CLEAN COUNT SPLIT BY WHAT IT WAS MEASURED ON, WHICH IS THE NUMBER THAT WAS MISSING.
    #
    # Measured 22 Dec: the report said "21 pass every check offered" and a reader took that as 21
    # documents measured on the code in the tree. It was 0 on the tree engine and 21 carried from
    # older ones, because _record_current() accepts a row whose bytes match. The user's words: "yeh
    # number pichle kai engine ka addition hai". A clean count that does not say which engine
    # produced it is the same disease as every other number in this file.
    def _clean_split(pattern, label):
        on = carried = 0
        try:
            files = glob.glob(os.path.join(ROOT, pattern))
        except Exception:
            return None
        for f in files:
            try:
                d = json.load(open(f, encoding="utf-8"))
            except Exception:
                continue
            if str(d.get("name") or d.get("document") or "").startswith("."):
                continue
            if d.get("status") == "page_count_refused" or d.get("failed"):
                continue
            if _same_engine(d.get("engine"), _engine_now()):
                on += 1
            else:
                carried += 1
        return label, on, carried

    for _lab, _pat in (("google", os.path.join("benchmarks", "gverify", "*.json")),
                       ("libreoffice", os.path.join("benchmarks", "gverify-lo", "*.json"))):
        _r = _clean_split(_pat, _lab)
        if _r is None:
            continue
        _lab, _on, _car = _r
        print("    CLEAN on %-11s %d measured on THIS engine + %d carried from older engines = %d"
              % (_lab, _on, _car, _on + _car))
    if True:
        pass

    if _g_on != len(done) or _lo_on != _lo_all:
        print("    the two halves are NOT on one engine - a pass-rate that compares them is a"
              " comparison across engines, and the table cannot say which code produced which row")

    # A VERDICT THAT CANNOT BE COMPARED BECAUSE THE CORPUS IS NOT BUILT IS NOT A VERDICT THAT THE
    # BYTES MOVED - AND THIS REPORT COULD NOT TELL THE TWO APART.
    #
    # `_record_current` answers False in three different situations: the engine moved AND the bytes
    # moved (a real staleness), the record carries no docxml at all (an old row), and the record
    # carries a docxml but THIS POD HAS NOT BUILT THE DOCUMENT, so `_docxml_sha` returns None and
    # nothing can be compared. The third one is not a fact about the corpus, it is a fact about the
    # pod: a fresh sandbox has no /scratch/work/p2w/out, so every verdict that the 16 Dec currency
    # rule made comparable reads as stale again.
    #
    # Measured 16 Dec 16:59: on a fresh pod this report printed "8 verified | 0 pass every check
    # offered | 8 fail at least one | 0 refused (page count)" over a store holding 244 rows, and
    # report.py's headline read "Documents clean in Google: 0" - while 13 rows were clean and 236 of
    # them were byte-identical to the build. Two minutes of `corpus-convert.py --ensure` turned the
    # same store into "244 verified | 13 pass every check offered | 9 refused". A run reading the
    # first number plans against a corpus nobody has ever measured; the honest statement is that the
    # comparison could not be made, and it names the command that makes it.
    _unbuilt = []
    for _n in _store:
        try:
            _d = json.load(open(os.path.join(RES, _n + ".json"), encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(_d, dict):
            continue
        # A ROW ON ANOTHER ENGINE WAS SKIPPED HERE, AND THAT IS THE CASE THE LINE BELOW EXISTS FOR.
        # `_same_engine(...)` used to `continue` before the docxml test, so the rows most in need of
        # the sentence - verdicts from code the tree no longer contains, with no build to compare
        # them against - were the ones it never printed for. Measured 19 Dec 2026: 244 of 244 rows
        # carried the tree engine and were therefore skipped, while the header called all of them
        # unmeasured. Both cases are a corpus that is not built; count both.
        if _d.get("docxml") and _docxml_sha(_n) is None:
            _unbuilt.append(_n)
    if _unbuilt:
        print("  NOT BUILT HERE: %d of %d verdict(s) carry a word/document.xml hash whose .docx is"
              " not on this pod," % (len(_unbuilt), len(_store)))
        print("    so they cannot be compared to the engine in the tree. That is a corpus that is"
              " not built - NOT 'the bytes moved' and NOT 'nothing was measured'.")
        print("    A row that carries the tree's own engine is counted current on the stamp alone"
              " until the build exists; a row on any other engine is not counted at all.")
        print("    Build it and this report answers over all %d:"
              "  python3 tools/p2w-bench/corpus-convert.py --ensure" % len(_store))

    # THE SECOND GATE'S REFUSAL COUNT WAS NEVER PRINTED, AND THE STAGE DECISION IS MADE ON IT.
    #
    # The line above prints `refused (page count)` over the GOOGLE store and nothing else, so a run
    # reading this report sees "15 refused" and no LibreOffice number at all. The order in
    # OWNERSHIP.md §4 turns on BOTH ("Google refusals zero AND LibreOffice refusals zero - while
    # either is above zero the only row you may take is [page-count]"), so a report that prints one
    # of the two cannot support the decision it is read for. Measured 14 Dec, this engine: google
    # 15, libreoffice 6 - a run reading only the printed number concludes the second gate is clean
    # and stops driving it. Commit b80003e0c fixed exactly this for pending.py and left it here.
    #
    # Counted over the LO records on the engine in the tree, for the same reason the Google count
    # is: a refusal on an engine the tree does not contain is not a refusal the tree has.
    _lo_refused = []
    _lo_unmarked = []
    try:
        for _f in sorted(os.listdir(_lo_dir)):
            if not _f.endswith(".json"):
                continue
            try:
                _d = json.load(open(os.path.join(_lo_dir, _f), encoding="utf-8"))
            except Exception:
                continue
            if not _record_current(_f[:-5], _d):
                continue
            if _d.get("status") == "page_count_refused":
                _lo_refused.append(_f[:-5])
                continue
            # A detector that is silently not firing is evidence too: a row whose two page
            # numbers disagree and which is not marked refused is either a silenced detector or
            # a stale record, and both are worth a line rather than a silent zero.
            _w, _p = _d.get("want"), _d.get("pages")
            if _w is not None and _p is not None and _w != _p:
                _lo_unmarked.append(_f[:-5])
    except Exception:
        pass
    # HOW MANY ROWS THIS COUNT WAS COMPUTED OVER - IT WAS PRINTED AS IF IT WERE ALL OF THEM.
    #
    # A refusal is recorded only as `status == "page_count_refused"`, and a row that never had its
    # page count read carries neither `want` nor `pages`. Measured 19 Dec 2026 on this store: 244
    # Google rows, 2 of them carrying a page number, 242 with none - and this line printed
    # "google 0 of 244", which reads as "244 documents were page-count checked and none refused".
    # It was 0 of 2. Two documents were refused on that engine at the time (`041122` and its
    # fillable twin render 14 sheets for a 9-sheet source, re-collected and recorded this run), and
    # the stage decision in OWNERSHIP.md 4 turned on a zero measured over two documents.
    #
    # A row with no page number is not a clean row. It is a row nobody has page-counted, and the
    # only honest thing to print beside the count is how many of those there are.
    _g_nopage = []
    for _n in sorted(done):
        try:
            _d = json.load(open(os.path.join(RES, _n + ".json"), encoding="utf-8"))
        except Exception:
            continue
        if _d.get("status") == "page_count_refused":
            continue
        if _d.get("want") is None or _d.get("pages") is None:
            _g_nopage.append(_n)
    print("  refused (page count), both gates: google %d of %d, libreoffice %d of %d"
          % (len(refused), len(done), len(_lo_refused), _lo_all))
    print("    google: %d of %d row(s) carry a page number at all - the other %d are NOT page-count"
          " clean, they are page-count UNMEASURED"
          % (len(done) - len(_g_nopage), len(done), len(_g_nopage)))
    # GOOGLE IS PRIMARY AND ITS REFUSED DOCUMENTS WERE NEVER NAMED.
    #
    # The LO loop at the bottom of this block prints every LO refusal by name; the Google one
    # printed a count and nothing else. Recorded 15 Dec by the relay run, which found four of its
    # nine Google refusals in no pending.py row at all - a run reading this report and pending.py
    # could not see the primary renderer's refused documents, only how many there were. Naming
    # them costs one line per refusal and cannot be wrong in a way the count is not already wrong
    # in: it reads the same records the count reads.
    for _n in refused:
        try:
            _d = json.load(open(os.path.join(RES, _n + ".json"), encoding="utf-8"))
            print("    Google refused: %-40s renders %s, source %s"
                  % (_n, _d.get("pages"), _d.get("want")))
        except Exception:
            print("    Google refused: %s" % _n)
    if refused or _lo_refused:
        print("    STAGE A: both must read 0 before any other row may be taken. Google is primary;"
              " a change that clears LO and adds Google is not a fix.")
    elif _g_nopage:
        print("    GOOGLE PAGE COUNT IS NOT ZERO, IT IS UNKNOWN: %d of %d Google row(s) carry no page"
              " number, so they are neither clean nor refused. The pending list is NOT the work"
              " until they are page-counted: %s"
              % (len(_g_nopage), len(done), _g_nopage[0]))
    else:
        # NOT THE PENDING LIST. Measured 23 Dec: this line and snapshot.py disagreed on one screen -
        # this one sent the run at pending.py while the gate was the 31 frozen rows with no attempt.
        print("    refusals are zero on both renderers - the gate is the frozen snapshot; run "
              "snapshot.py and work the rows it names")
    for _n in _lo_refused:
        try:
            _d = json.load(open(os.path.join(_lo_dir, _n + ".json"), encoding="utf-8"))
            print("    LO refused: %-44s renders %s, source %s"
                  % (_n, _d.get("pages"), _d.get("want")))
        except Exception:
            print("    LO refused: %s" % _n)
    if _lo_unmarked:
        print("    %d LO record(s) carry want != pages but are NOT marked refused - the detector"
              " did not fire, and a zero read off that is not a pass: %s"
              % (len(_lo_unmarked), ", ".join(_lo_unmarked[:8])))
    # A ZERO COMPUTED FROM A FIELD THAT IS NOT THERE IS NOT A MEASUREMENT.
    #
    # The 19:17 run printed "Page count matches: 0 of the 54 scored documents". Verified 08 Dec:
    # all 54 `status: ok` records carry NO `pages` and NO `want` field - so the count was taken
    # over an absence and reported as if 54 documents had failed a comparison. The status IS the
    # record of the match: --collect writes page_count_refused when the pages differ, and ok when
    # they do not. Printing 0 there says the opposite of what the record says.
    _scored = len(full) + len(partial)
    _with_pages = 0
    _mismatch = 0
    for _n in done:
        try:
            _d = json.load(open(os.path.join(RES, _n + ".json"), encoding="utf-8"))
        except Exception:
            continue
        # THE NUMBERS LIVE IN TWO PLACES, AND THIS LINE READ NEITHER OF THEM FOR 223 RECORDS.
        # gvbatch.py's records keep them inside checks.01_page_count; gverify.py --collect writes
        # them at the top level. Reading only the top level and only when status == "ok" - a status
        # this store does not write on a scored record - printed "0 of 223" over 223 records that
        # every one of which carried the pair. Fixed 12 Dec alongside gvbatch.py's --restamp-pages,
        # which lifts them to the top level so this is a fallback and not the only path.
        _want, _pages = _d.get("want"), _d.get("pages")
        if _want is None or _pages is None:
            _ch = _d.get("checks")
            _c = (_ch.get("01_page_count") or {}) if isinstance(_ch, dict) else {}
            if _want is None:
                _want = _c.get("source")
            if _pages is None:
                _pages = _c.get("render")
        if _want is not None and _pages is not None:
            _with_pages += 1
            # THE VERDICT, RECOMPUTED FROM ITS OWN EVIDENCE. If these two disagree the document is
            # refused whatever its status says; if they agree it is not. A run can now audit the
            # refusal count instead of trusting a string.
            if _want != _pages and _d.get("status") != "page_count_refused":
                _mismatch += 1
    print("  page count: %d of %d record(s) carry both numbers; %d do not, and a zero read off a"
          % (_with_pages, len(done), max(0, len(done) - _with_pages)))
    print("              missing field is not a failed comparison")
    if _mismatch:
        print("  page count: %d record(s) carry want != pages but are NOT marked refused - the"
              " status field and the numbers disagree, and the numbers are the evidence" % _mismatch)

    # THE REFUSALS DID NOT DISAPPEAR BECAUSE THEY STOPPED COUNTING.
    #
    # Once a refusal is engine-aware, a stale one leaves `done` and the summary line stops
    # mentioning it - so the report read "0 refused (page count)" over a store that still holds
    # 190 refusals. A reader takes that as "nothing is refused", which is the opposite of the
    # fact: they are refused, on an older engine, and queued to be measured again.
    _stale = {}
    for _n in _store:
        if _n in done:
            continue
        try:
            _sd = json.load(open(os.path.join(RES, _n + ".json"), encoding="utf-8"))
        except Exception:
            continue
        _k = _sd.get("status") or "unknown"
        _stale[_k] = _stale.get(_k, 0) + 1
    if _stale:
        print("  %d record(s) in the store are on an older engine and are queued for re-measure:"
              % sum(_stale.values()))
        print("    " + ", ".join("%s %d" % (k, v) for k, v in sorted(_stale.items())))
    print()
    if fails:
        print("  failures by check - fix the class, not the document:")
        for c, n in fails.most_common():
            print("    %-30s %3d docs" % (c, n))
    return 0


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", type=int)
    ap.add_argument("--restamp", action="store_true",
                    help="with --plan: measure every document on the engine in the tree, including "
                         "the ones whose bytes already match")
    ap.add_argument("--restamp-changed", action="store_true", dest="restamp_changed",
                    help="with --plan: re-measure only the documents whose word/document.xml bytes "
                         "moved, and carry the rest on the hash they were measured on")
    ap.add_argument("--stage")
    ap.add_argument("--collect", nargs=2)
    ap.add_argument("--lo", help="measure the LibreOffice side of one document")
    ap.add_argument("--lo-stale", type=int, const=40, nargs="?", default=None,
                    help="re-measure the LibreOffice side of up to N documents whose result is not "
                         "on the engine in the tree (default 40). Resumable: a run that finishes "
                         "fewer keeps every result it wrote.")
    ap.add_argument("--matrix", action="store_true")
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args(argv)
    # `--plan 0` IS A REAL REQUEST: the whole corpus. `if a.plan:` read 0 as "not asked" and fell
    # through to the help text, so the one value that means "no cap" was the one value that did
    # nothing. Measured 22 Dec, the first run of this change printed usage instead of a plan.
    if a.plan is not None:
        # THE .TXT HALF RUNS FIRST, AND THE ORDER IS NOT ARBITRARY.
        # docx commits per document - --collect writes each verdict as it lands - so a pass cut off at
        # 35 of 60 loses nothing; the cron's own prompt says so. txt_rank.py does not: it writes
        # RANKING-TXT.csv once, at the end, so a pass killed part-way keeps none of what it scored.
        # Running the half that must finish FIRST puts the slot's edge on the half that can afford it.
        # 60 documents at the ~10 s each measured on 24 Nov is about ten minutes, inside the 900 s cap.
        try:
            import subprocess as _sp
            import time as _t
            # A FIXED 60 IS A STOPPING POINT, AND THE CORPUS IS 244.
            #
            # Measured 06 Dec: restamp_txt.py scored all 244 documents in 56 s, so five runs were being
            # spent on work one run could finish. A hard-coded batch is the same mistake as a hard-coded
            # minute count - it answers "how much is enough" with a number that was true once.
            #
            # This loops instead, with a time budget and a progress test. txt_gate.py --score writes the
            # table at the end of each pass, so every completed iteration is banked and a run that is cut
            # off keeps what it scored.
            def _scored():
                try:
                    import csv as _c
                    with open(os.path.join(HERE, "txt", "RANKING-TXT.csv"), encoding="utf-8") as _f:
                        _rows = list(_c.DictReader(_f))
                    _ok = sum(1 for _r in _rows if str(_r.get("failed") or "0").strip() not in ("", "-"))
                    return len(_rows), _ok
                except Exception:
                    return 0, 0

            _total, _done = _scored()
            _t0 = _t.time()
            _passes = 0
            _budget = 700.0          # inside the 900 s call, leaving room for plan() after it
            while _t.time() - _t0 < _budget:
                _sp.run([sys.executable, os.path.join(HERE, "txt_gate.py"), "--score", "60"],
                        timeout=300, capture_output=True, text=True)
                _passes += 1
                _new_total, _new_done = _scored()
                if _new_total >= 244 or _new_done <= _done:
                    _total, _done = _new_total, _new_done
                    break
                _total, _done = _new_total, _new_done
            print("  .txt half - %d pass(es) in %.0f s, %d of %d rows scored"
                  % (_passes, _t.time() - _t0, _done, _total))
            print("")
        except Exception as _e:
            print("  .txt scoring did not run: %s" % _e)
            # REALWORLD IS A SUBSET OF RANKING, SO IT IS REBUILT, NOT MEASURED.
            #
            # Measured 06 Dec: REALWORLD-RANKING.csv had nine rows, no tool wrote it and no tool read
            # it. A ranking nobody regenerates is a ranking nobody can trust. All nine documents are
            # already scored in RANKING.csv, so this costs a second and runs on every pass.
            try:
                _sp.run([sys.executable, os.path.join(HERE, "realworld.py")],
                        timeout=60, capture_output=True, text=True)
            except Exception:
                pass
        rc = plan(a.plan, restamp=a.restamp, _changed_only=bool(getattr(a, "restamp_changed", False)))
        return rc
    if a.stage:   return stage(a.stage)
    if a.collect: return collect(*a.collect)
    if a.lo:
        print(collect_lo(a.lo))
        return 0
    if a.lo_stale is not None:
        return lo_stale(a.lo_stale, restamp=a.restamp)
    if a.matrix:  return matrix()
    if a.report:  return report()
    ap.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
