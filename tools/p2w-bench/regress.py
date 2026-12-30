#!/usr/bin/env python3
"""regress.py - THE COMMIT GATE. Nothing lands without a full-corpus regression check.

THE RULE, AND IT IS UNIVERSAL: no commit may land, for the .docx or the .txt, unless the whole
corpus has been measured with the engine as it stands and **no document got worse**. Not one. Not
by one point. Not "only a little". A fix that improves 20 documents and damages 1 is not a fix, it
is a trade, and nobody authorised the trade.

This is enforced in three ways, because a rule in a document is not a rule:

    1. tools/p2w-bench/regress.py --check          exit 1 on any regression
    2. .git/hooks/pre-commit                       runs it; a non-zero exit aborts the commit
    3. tools/p2w-bench/step.py                     refuses to release a fixer slot while it fails

WHAT "WORSE" MEANS, PER FORMAT

    .docx   share@5px went UP for any document. share5 is the share of the page's ink that sits
            more than 5 px from where the page drew it, so a larger number is a worse document.
            The bar for FIXED is share5 <= 1.0 (99 %), but the bar for NOT WORSE is zero movement
            upward - a document at 40 may not drift to 40.1.

    .txt    any document that fails a check it did not fail in the baseline. Checks are pass/fail,
            so the comparison is the failing set, and a new member of that set is a regression
            however small the check looks.

THE SECOND HALF, WHICH IS EASIER TO FORGET: AN UNMEASURED CHANGE IS NOT A PASS.

    If the engine has changed since the corpus was last measured, the tables describe an engine
    that no longer exists, and "no regressions" is a statement about nothing. This tool compares
    the current engine fingerprint against the one stamped into the tables and REFUSES when they
    differ. That is why the 411 fix could be committed and the t13 patch could not: 411 was
    measured across 213 documents and proved to move exactly one; t13 was measured and moved 101
    the wrong way.

    python3 tools/p2w-bench/regress.py --check
    python3 tools/p2w-bench/regress.py --check --allow-engine-change   (never for a commit)

THE THIRD HALF, WHICH IS THE ONE THIS FILE GOT WRONG: THE DEBT LEVEL IS RATCHETED TOO.

    "No document got worse than the last commit" is a comparison, and a comparison is only as good
    as the thing on the left. It was HEAD's table. So a commit that landed a worse table moved the
    left-hand side and every later run compared the table with itself and answered PASS - 72
    documents joining the debt, debt 63 -> 135, gate PASS, post-commit hook silent.

    The debt level is now frozen in tools/p2w-bench/DEBT-SNAPSHOT.json, which does not move when a
    table lands, and the gate compares the tree against it. `--stamp` runs the same check, so a
    stamp can record a new engine and can never record a new debt. A document may still join the
    debt, or deepen in it - but only when tools/p2w-bench/DEBT-JUSTIFIED.json names it with a
    reason IN THE COMMIT BEING JUDGED. There is no flag for it: the justification is a line in the
    diff, so it is reviewable, and it has to be written again for the next one.
"""
import argparse, csv, glob, hashlib, json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
RANK = os.path.join(ROOT, "benchmarks", "RANKING.csv")
RANK_BASE = os.path.join(ROOT, "benchmarks", "RANKING-BASELINE.csv")
TXT = os.path.join(HERE, "txt", "RANKING-TXT.csv")
TXT_BASE = os.path.join(HERE, "txt", "RANKING-TXT-BASELINE.csv")
STAMP = os.path.join(HERE, "txt", "ENGINE-STAMP.json")
ENGINE_DIR = os.path.join(ROOT, "app", "src", "main", "java", "com", "kavopdf", "app", "engine")


def _cat_file_batch(specs, timeout=180):
    """Read many git objects in ONE process. Returns {spec: text} for the ones that exist.

    `git show <spec>` per object is 0.8-2.7 s on this pod and this file asks for 214 of them;
    the pre-commit hook runs that and could not finish. `git cat-file --batch` answers the whole
    list in one process (8.2 s measured 29 Nov). A missing object comes back as "<spec> missing"
    on one line and is skipped, which is the same outcome the per-object call had.
    """
    if not specs:
        return {}
    try:
        r = subprocess.run(["git", "cat-file", "--batch"], input="\n".join(specs) + "\n",
                           capture_output=True, text=True, timeout=timeout, cwd=ROOT)
    except Exception:
        return {}
    if r.returncode != 0:
        return {}
    out = {}
    buf = r.stdout
    i = 0
    for spec in specs:
        nl = buf.find("\n", i)
        if nl < 0:
            break
        head = buf[i:nl]
        i = nl + 1
        parts = head.split()
        if len(parts) == 3 and parts[1] == "blob":
            n = int(parts[2])
            out[spec] = buf[i:i + n]
            i += n + 1
        # "<spec> missing" / "<spec> ambiguous": one line, nothing to skip
    return out


def sh(cmd, timeout=120):
    try:
        return subprocess.run(cmd, shell=True, capture_output=True, text=True,
                              timeout=timeout, cwd=ROOT)
    except Exception:
        return None


# THE FINGERPRINT HAS TO DESCRIBE THE ARTEFACT IT STAMPS, OR A .TXT CHANGE IS UNCOMMITTABLE.
#
# It hashed every .java in the engine, so an edit to TxtWriter.java moved the hash the DOCX table
# was stamped with. The docx path never calls TxtWriter - DocxWriter.write() reads the Result that
# PdfToWord.convert() built, and TxtWriter.write() is the only caller of that class - so the docx
# table was being refused as "measured on another engine" by a change that cannot reach a docx byte.
# Measured 20 Nov: it refused the engine commit AND every state commit after it, which is the
# mechanical reason the .txt half had never landed one.
#
# So the docx fingerprint leaves TxtWriter.java out. Nothing else is excluded: DocxWriter.java stays
# in the txt fingerprint, because DocxWriter.orderStamps() reorders page.blocks and TxtWriter walks
# them - the one place a docx-side method can move the .txt.
DOCX_EXCLUDES = ("TxtWriter.java",)
# THE .TXT FINGERPRINT MUST NOT MOVE WHEN ONLY THE .DOCX WRITER CHANGED.
#
# The .docx half already excluded TxtWriter.java, because the .txt writer cannot change a
# converted .docx byte. The other direction was never written, so DocxWriter.java sat inside the
# .txt fingerprint and a change to the .docx page model forced a full .txt re-measure of a table
# that could not possibly have moved. Measured 08 Dec: the txt engine went cc3c64b -> 8feb0bdf
# when only DocxWriter.java changed, and regress.py --stamp then refused the whole commit with
# "RANKING-TXT.csv is older than the last engine change" - a stamp block bought with a hash that
# describes the wrong thing.
TXT_EXCLUDES = ("DocxWriter.java",)


def engine_props(fmt=None):
    """The -D flags the conversion JVM was actually given, as a stable string.

    THE FLAG WAS INVISIBLE TO THE FINGERPRINT, SO A MEASUREMENT COULD SAY "THIS ENGINE" AND
    DESCRIBE ANOTHER ONE. engine_fingerprint() hashed the .java sources and nothing else. The engine
    carries switches that change how a page is laid out and that are passed at CONVERSION time, not
    compiled in - `-Dp2w.lineRule=auto|autoflow` (DocxWriter.LINE_MODE), `-Dp2w.pitchinline=1`,
    `-Dp2w.autoEm=`, `-Dp2w.fitreserve=`. A corpus converted with one of those stamped itself with
    the same 16 hex as the default build, so the store described a document it had never seen.

    Measured 11 Dec: the relay run found the auto construct clears 3 of 3 refusals through Drive and
    could not record it, naming this function as the first of two blockers
    (FINDINGS/THE-LINE-BOX-IS-1-18EM-IN-GOOGLE-11DEC-relay.md, "the flag is invisible to the engine
    fingerprint"). corpus-convert.py:engine_sources() keys the .docx cache on the same quantity and
    carried the same defect, so it is fixed there too.

    EMPTY PROPS DO NOT MOVE THE HASH. The suffix is mixed in only when a flag is present, so the
    default build keeps its id (docx 318146e030145fdf) and no table is invalidated by this change.
    A build WITH a flag gets a different id, which is the whole point: the rows it writes cannot be
    mistaken for the default engine's.
    """
    raw = os.environ.get("P2W_PROPS", "").strip()
    return " ".join(sorted(t for t in raw.split() if t.startswith("-D")))


def engine_fingerprint(fmt=None):
    """A hash of the engine sources AND the layout flags it was converted with."""
    h = hashlib.sha256()
    if not os.path.isdir(ENGINE_DIR):
        return "NO-ENGINE-DIR"
    for name in sorted(os.listdir(ENGINE_DIR)):
        if not name.endswith(".java"):
            continue
        if fmt == "docx" and name in DOCX_EXCLUDES:
            continue
        if fmt == "txt" and name in TXT_EXCLUDES:
            continue
        h.update(name.encode())
        with open(os.path.join(ENGINE_DIR, name), "rb") as f:
            h.update(f.read())
    props = engine_props(fmt)
    if props:
        h.update(b"\x00p2w-props\x00")
        h.update(props.encode())
    return h.hexdigest()[:16]


def read_rank(path):
    """{document: share5} for rows that carry a score."""
    out = {}
    if not os.path.exists(path):
        return out
    for r in csv.DictReader(open(path, encoding="utf-8")):
        d = r.get("document")
        s = (r.get("share5") or "").strip()
        if not d or not s:
            continue
        try:
            out[d] = float(s)
        except ValueError:
            continue
    return out


def read_documents(path):
    """Every document that has a ROW in the table, scored or not.

    read_rank() keeps only rows that carry a share5, so an exempt row - present, blank, and named
    problem=exempt - is invisible to it. This is what separates an EXEMPTION (row there, score
    blank) from a DELETION (row gone).
    """
    out = set()
    if not os.path.exists(path):
        return out
    for r in csv.DictReader(open(path, encoding="utf-8")):
        d = (r.get("document") or "").strip()
        if d:
            out.add(d)
    return out


def exempt_docx():
    """The documents EXEMPT.json says cannot be measured, so their blank score is not a regression.

    A BLANK SCORE MEANS "NOT MEASURED", NOT "NOT THERE". gate.py blanks an exempt row's scores and
    names the problem "exempt" (the settled shape, SETTLED.md); read_rank() then drops the row, the
    current table has no entry for the document, and the `c is None` branch below called that
    "MISSING from the current table" - an exemption reported as a regression, for a document
    EXEMPT.json says by design cannot be measured inside one command. Measured 22 Nov:
    416_many_tiny_pages, 300 pages, killed at 290 s even chunked, so the honest table carries it
    blank and the gate refused the honest table.
    """
    try:
        return set(json.load(open(os.path.join(HERE, "EXEMPT.json"),
                                  encoding="utf-8")).get("docx") or {})
    except Exception:
        return set()


def read_txt(path):
    """{document: set(failing check ids)}. '-' is the published placeholder for 'fails nothing'.

    A DOCUMENT WITH NO APPLICABLE CHECK HAS NO STATE TO REGRESS FROM.

    The table carries `applicable` per document. When it is 0 every check abstained, and the row's
    `failed_ids` is "-" only because nothing was ever asked. Reading that "-" as "fails nothing"
    invents a known-good state that was never measured, and the first real measurement then reads
    as a regression.

    Measured 05 Dec on a TxtWriter-only change (column reordering). Five documents -
    hand-note-plain-02, scan-form-clean-05, scan-form-shadow-06, scan-receipt-07, scan-tilted-08 -
    sat in RANKING-TXT-BASELINE.csv as `0,0,0,12,-`: zero applicable, twelve abstained. After the
    re-conversion each became `1,0,1,11,t07_symbol_counts`, so this gate reported five regressions
    on a change that provably cannot reach them: every guard in the patched function sits after the
    `xs.size() < 6` early return, and running those five documents with -Dp2w.gdbg=1 produced not
    one debug line from that function. The change never executed on them.

    So an abstained row is dropped here, and a document with no applicable check is simply absent
    from the map. Every row that HAS an applicable check is compared exactly as before, and a
    document that loses its applicability is reported as MISSING rather than silently forgiven.
    """
    out = {}
    if not os.path.exists(path):
        return out
    for r in csv.DictReader(open(path, encoding="utf-8")):
        d = r.get("document")
        if not d:
            continue
        try:
            if int((r.get("applicable") or "0").strip() or 0) <= 0:
                continue
        except ValueError:
            pass
        out[d] = {x for x in (r.get("failed_ids") or "").split() if x and x != "-"}
    return out


def previous_table(path):
    """The committed version of a table, read out of git - the real floor for the ratchet.

    A BASELINE IS NOT ENOUGH ON ITS OWN. RANKING-BASELINE.csv is the 15 Nov starting point, so a
    document that improved from 10.78 to 0.50 could drift back to 5.00 and this gate would still
    say "no regression", because 5.00 is better than 10.78. That is a ratchet with a slack rope.
    Whatever a document last measured at, it may not be worse than that now.
    """
    rel = os.path.relpath(path, ROOT)
    r = sh("git show HEAD:%s" % rel, timeout=60)
    # A REVERT IS NOT JUDGED AGAINST THE THING IT UNDOES.
    #
    # The floor is the last commit's table, and that is right for every ordinary change. It is
    # impossible for a revert: taking a bad commit out restores the table from before it, so every
    # row it improved reads as a rise against the very table being removed, and the gate refuses
    # the only action that can make the tree correct. Measured 15 Dec 2026: f4fba2ddf re-refused
    # four documents in Google (live renders, HEAD control in the same batch - see
    # FINDINGS/THE-KEEPAUTO-ARM-IS-LOAD-BEARING-ON-GOOGLE-NARROWING-IT-RE-REFUSES-FOUR-14DEC-fixer.md)
    # and its revert was refused as "4 REGRESSION(S) ... vs the last commit" - a rule that cannot
    # be followed, which OWNERSHIP section 6 says is itself the defect.
    #
    # The test is not a flag and not a word in a commit message, because either can be typed. It is
    # the tree: when the table in front of this gate is byte-identical to HEAD~1's, this commit
    # lands the state of HEAD~1 exactly, and HEAD~1 is the only honest floor for it. Nothing is
    # loosened - a commit that improves a document must still beat HEAD~1 as well as HEAD, and the
    # floor only moves back when the tree itself says the last commit is being undone.
    # WALK BACK, DO NOT ASSUME HEAD~1 IS THE ONE. A merge commit makes HEAD~1 the first parent,
    # which on 15 Dec was the bad commit itself, so a fixed depth would compare the revert against
    # the arm it is undoing and change nothing. Any recent ancestor whose table this tree restores
    # exactly is an honest floor, and the nearest one is taken.
    try:
        with open(path, encoding="utf-8") as _f:
            _here = _f.read()
    except OSError:
        _here = None
    if _here is not None and r is not None and r.returncode == 0 and _here != r.stdout:
        for _k in range(1, 9):
            _ga = sh("git show HEAD~%d:%s" % (_k, rel), timeout=60)
            if _ga is None or _ga.returncode != 0 or not _ga.stdout.strip():
                break
            if _ga.stdout == _here:
                print("  revert base: this commit lands the table of HEAD~%d exactly, so that is"
                      " the floor - a revert is not judged against the commit it undoes" % _k)
                r = _ga
                break
    if r is None or r.returncode != 0 or not r.stdout.strip():
        return {}
    import io
    out = {}
    for row in csv.DictReader(io.StringIO(r.stdout)):
        d, v = row.get("document"), (row.get("share5") or "").strip()
        if not d or not v:
            continue
        try:
            out[d] = float(v)
        except ValueError:
            continue
    return out


def read_renderers(path):
    """{document: renderer} for rows that carry one.

    A TABLE WRITTEN BEFORE THE RENDERER COLUMN EXISTED CARRIES NONE, AND NONE IS NOT "THE SAME".
    Returning "" for such a row is what lets the ratchet tell a table measured on a named build
    from a table whose build nobody recorded - and the difference matters, because two builds read
    the same .docx bytes as 0.77 and 2.80.
    """
    out = {}
    if not os.path.exists(path):
        return out
    for r in csv.DictReader(open(path, encoding="utf-8")):
        d = r.get("document")
        if not d:
            continue
        out[d] = (r.get("renderer") or "").strip()
    return out


def previous_renderers(path):
    """The renderer column of the COMMITTED table, read out of git - the other side of the ratchet."""
    r = sh("git show HEAD:%s" % os.path.relpath(path, ROOT), timeout=60)
    if r is None or r.returncode != 0 or not r.stdout.strip():
        return {}
    import io
    out = {}
    for row in csv.DictReader(io.StringIO(r.stdout)):
        d = row.get("document")
        if not d:
            continue
        out[d] = (row.get("renderer") or "").strip()
    return out


def table_renderer(renderers):
    """The one build a table was measured on, or "" when no row names one.

    A table with two builds in it is not one instrument, and a share@5 compared across it is not
    one comparison; the most common value is reported and the caller prints the mixed set.
    """
    vals = [v for v in renderers.values() if v]
    if not vals:
        return ""
    from collections import Counter
    return Counter(vals).most_common(1)[0][0]


REBASELINE = os.path.join(ROOT, "benchmarks", "RENDERER-REBASELINE.json")


def load_rebaselines(ref=None):
    """The recorded renderer boundaries: [{"from":..,"to":..,"reason":..}, ...].

    A RENDERER BOUNDARY IS A REAL EVENT AND IT MUST BE WRITTEN DOWN IN THE COMMIT THAT CROSSES IT.
    The share@5 comparison between two builds is not a comparison of two measurements of one thing,
    so the ratchet cannot judge it - but a ratchet that simply stopped judging at every boundary
    would be a detector switched off, which is worse. So crossing a boundary is allowed only when
    the commit carries the event, with its reason, and the movement it caused; and the rows that
    moved are printed either way.
    """
    try:
        d = _read_json(REBASELINE, ref)
    except Exception:
        d = None
    if not d:
        return []
    ev = d.get("events") if isinstance(d, dict) else d
    return [e for e in (ev or []) if isinstance(e, dict)]


def renderer_boundary(gbase):
    """(cur, prev, event|None) when this commit crosses a renderer boundary, else None."""
    _cur = table_renderer(read_renderers(RANK))
    _prev = table_renderer(previous_renderers(RANK))
    if _cur == _prev:
        return None
    if not _cur and not _prev:
        return None
    _f, _t = (_prev or "unrecorded"), (_cur or "unrecorded")
    # AN EVENT ALREADY IN THE PARENT IS SPENT - the same discipline justified_docs() uses.
    _now = load_rebaselines(None)
    _was = load_rebaselines(gbase) if gbase else []
    _spent = {(e.get("from"), e.get("to")) for e in _was}
    _event = None
    for e in _now:
        if (e.get("from"), e.get("to")) == (_f, _t) and (e.get("from"), e.get("to")) not in _spent:
            _event = e
    return _f, _t, _event


# ---------------------------------------------------------------------------------------------
# THE DEBT LEVEL IS A COMMITTED WATERMARK, NOT WHATEVER THE LAST COMMIT HAPPENED TO MEASURE.
#
# THE HOLE THIS CLOSES. `previous_table()` reads `git show HEAD:<table>`, so the floor a commit is
# judged against is the table that commit is about to become. That is correct for the pre-commit
# hook and useless for the post-commit one - and the post-commit one is the hook the pipeline
# actually depends on, because `git commit --no-verify` silences pre-commit and every commit in
# this history was made with it (postcommit-gate.sh says so in its own header). By the time it
# runs, the table it reads as "the last measurement" IS the table it is judging: every clause
# compares the table with itself, `debt_head` is recomputed from the new table, and the gate
# answers PASS.
#
# Measured 08 Dec, in a throwaway copy of bf1f29c62: 72 documents were moved from clean to
# baseline+5.00 (debt 63 -> 135), `--stamp` certified the table, the commit landed, and
# `regress.py --check` printed "PASS - nothing got worse ... and the table matches this engine"
# with exit 0. postcommit-gate.sh then exited 0 and left the commit standing. The pre-commit run
# refused it, which is exactly why the hole survived: the check that fires before the base moves
# is not the check the pipeline relies on.
#
# SO THE DEBT SET IS FROZEN IN A FILE, AND IT MAY ONLY SHRINK.
#
#   DEBT-SNAPSHOT.json   {document: share5} for every document in debt when it was last frozen.
#                        The gate compares the tree against THIS, not against HEAD's table, so
#                        landing a worse table cannot move the floor it will next be judged by.
#   DEBT-JUSTIFIED.json  {document: reason}. A document may join the debt, deepen in it, be
#                        unfrozen, or have its frozen level raised, ONLY when its entry here is
#                        added or CHANGED by the commit being judged. Not a flag, not an
#                        environment variable, not a waiver file sitting in the tree from an
#                        earlier run: a line in this commit's diff, which is a line a reviewer
#                        sees, and which has to be written again for the next one.
#
# A STAMP MAY RECORD A NEW ENGINE. IT MAY NOT RECORD A NEW DEBT. stamp() runs the same check and
# refuses, so "measure, stamp, commit, PASS" cannot happen at all - the stamp is the step that
# re-bases what the tables claim, and it is the step that must not be able to re-base the debt.
DEBT = os.path.join(HERE, "DEBT-SNAPSHOT.json")
JUSTIFY = os.path.join(HERE, "DEBT-JUSTIFIED.json")


def _rel(path):
    return os.path.relpath(path, ROOT)


def _ref_exists(ref):
    r = sh("git rev-parse --verify --quiet %s^{commit}" % ref, timeout=30)
    return bool(r is not None and r.returncode == 0 and (r.stdout or "").strip())


def _file_at(ref, path):
    """The text of a tracked file at `ref`, or None when it is not there."""
    if not ref:
        return None
    r = sh("git show %s:%s" % (ref, _rel(path)), timeout=60)
    if r is None or r.returncode != 0:
        return None
    return r.stdout


def commit_base():
    """The commit the change in front of this gate is judged against.

    PRE-COMMIT AND POST-COMMIT ASK THE SAME QUESTION ABOUT DIFFERENT COMMITS, and neither caller
    can say which it is - both hooks run `regress.py --check` with no arguments. So the base is
    read from the tree: a tree with tracked changes in it is a commit being prepared (base HEAD);
    a clean tree is a commit that has just landed (base HEAD~1). It is read FIRST, before any leg
    of this gate writes a log line into the tree and makes it dirty for the wrong reason.

    When the two orderings disagree - a post-commit run that finds the tree dirty for an unrelated
    reason - nothing is lost: the pre-commit run of that same commit has already judged it against
    HEAD, and justified_docs() reads HEAD, HEAD~1 and the base together so the justification leg
    does not depend on this guess at all.
    """
    if not _ref_exists("HEAD"):
        return None
    r = sh("git status --porcelain --untracked-files=no", timeout=60)
    dirty = bool((r.stdout or "").strip()) if (r is not None and r.returncode == 0) else True
    if dirty:
        return "HEAD"
    return "HEAD~1" if _ref_exists("HEAD~1") else "HEAD"


def _read_json(path, ref=None):
    """A JSON object from `ref` (or the working tree), or None when it is not there.

    PRESENT AND EMPTY IS NOT ABSENT. A file that exists and will not parse returns {} - the caller
    then sees no frozen level and refuses, which is the safe direction. A file that is not there
    at all returns None, which is the only case that may be treated as a bootstrap.
    """
    txt = _file_at(ref, path) if ref else None
    if txt is None and not ref:
        try:
            txt = open(path, encoding="utf-8").read()
        except Exception:
            return None
    if txt is None:
        return None
    try:
        d = json.loads(txt)
    except Exception:
        return {}
    return d if isinstance(d, dict) else {}


def load_debt_snapshot(ref=None):
    """(present, {document: frozen share5}) for the snapshot at `ref`; None = the working tree."""
    d = _read_json(DEBT, ref)
    if d is None:
        return False, {}
    docs = d.get("documents")
    out = {}
    if isinstance(docs, dict):
        for k, v in docs.items():
            try:
                out[str(k)] = float(v)
            except (TypeError, ValueError):
                continue
    return True, out


def load_justifications(ref=None):
    """{document: reason} from DEBT-JUSTIFIED.json at `ref`; None = the working tree."""
    return _read_json(JUSTIFY, ref) or {}


def justified_docs(gbase):
    """The documents whose justification THIS commit adds or changes.

    AN ENTRY ALREADY IN THE TREE IS NOT A JUSTIFICATION FOR THIS COMMIT. It justified the commit
    that added it; reusing it is the same trick as reusing a stamp, and one written paragraph must
    not authorise every later increase of the same document. So the test is a diff against the
    commit being judged, and nothing else: an entry that is already in that commit's parent is
    spent, and the next raise has to be written down again.

    THIS IS THE ONE PLACE THAT DEPENDS ON commit_base() GETTING IT RIGHT, and it fails closed when
    it does not: a post-commit run that finds the tree dirty judges against HEAD, sees the
    justification already there, and refuses. The pre-commit run of the same commit has already
    allowed it, so the cost of that mistake is a re-run on a clean tree, not a hole.

    THAT "RE-RUN ON A CLEAN TREE" IS NOT AVAILABLE WHEN THE COMMIT IS A REPORT, AND IT LIVELOCKED
    THE PIPELINE. Measured 11 Dec: an engine change landed at f0121d29d with its justification in
    the same diff, and every commit after it was refused - the report commit, then the report commit
    again, then the debt freeze that would have ended it - because each one was judged against HEAD,
    where that justification is already spent, while the table still measured the level the raise
    recorded. A snapshot at 2.70 with a table at 4.05 is a movement no commit can justify, because
    the only commit that could has already landed.

    So when the base IS HEAD - the post-commit case, where the commit in front of the gate is the
    one just made - the parent of HEAD is what the commit added to, and the justification is read
    against it. That is the same question the pre-commit run asked, asked again on the same commit,
    which is exactly what a post-commit gate is for. It cannot authorise a LATER raise: that raise
    lands in a commit whose own parent already holds the justification, so it is spent there again.
    """
    now = load_justifications(None)
    if not now:
        return set()
    if not gbase:
        return {d for d, why in now.items() if str(why or "").strip()}
    if gbase == "HEAD" and _ref_exists("HEAD~1"):
        gbase = "HEAD~1"
    was = load_justifications(gbase)
    return {d for d, why in now.items()
            if str(why or "").strip() and was.get(d) != why}


def google_refused():
    """{document: (pages, want)} for every document Google REFUSES on page count today.

    A REFUSED DOCUMENT HAS NO LIBREOFFICE SCORE THAT MEANS ANYTHING.

    `page_count_refused` is gverify's verdict that Google renders this document at a different
    number of pages than the source has. The reader the user opens therefore does not show that
    page at all - the conversion has failed there - so its share5 on the LibreOffice render
    measures a rendering nobody reads. Freezing it at that number makes the ratchet refuse every
    change that touches the document, including the ones that would fix it.

    Measured 08 Dec: 191 of 244 documents are in this state, and every engine change that
    improves Google's page count moves some of them on LibreOffice. That is why eight attempts
    were rejected and this class never moved.

    The class is not exempted from being measured and not silenced: the ratchet prints every
    document it steps over, with the Google overshoot it is judged on.
    """
    out = {}
    for f in glob.glob(os.path.join(ROOT, "benchmarks", "gverify", "*.json")):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        if d.get("status") != "page_count_refused":
            continue
        out[os.path.basename(f)[:-5]] = (d.get("pages"), d.get("want"))
    return out



def unverified_clean():
    """[(renderer, document)] that were CLEAN and are no longer measured on this engine.

    THE ONE PLACE A NEW REFUSAL CAN HIDE, and the gate was blind to it.

    `_newly_refused` blames a change only for a document that HAD a row in the previous table. That
    is the right rule for blaming - an unmeasured document is not this change's fault - but it
    leaves a hole: a document that was clean, then went stale, is not in the refusal set at all,
    because a stale row is not re-read. Measured 22 Dec: Google carried 29 rows on the tree engine
    and 215 stale, so 215 documents could have become refused and this gate would still have
    printed PASS.

    This does not blame the change and does not refuse the commit. It says the truth: the coverage
    is not there, so a PASS would be a claim about documents nobody re-measured. The commit is the
    fixer's decision; the label is the gate's honesty.
    """
    # THE CURRENCY TEST IS gverify'S OWN, NOT A STAMP COMPARE.
    #
    # The first version of this function compared the record's engine stamp to the tree's, and
    # measured 22 Dec it named 91 documents. That was wrong in the direction that costs trust: a
    # record whose `word/document.xml` hash is the one this build emits is CURRENT even when its
    # engine stamp is older, because the shipped .docx is the same bytes - gverify._record_current()
    # has said so since 19 Dec, and the report reads "233 of 244" on that basis. Comparing stamps
    # alone would have called 91 documents unverified when the real number is far smaller, which is
    # the same disease as every other number in this file that did not describe its own thing.
    try:
        import gverify as _gv
    except Exception:
        return []
    out = []
    for label, pattern in (("google", os.path.join(ROOT, "benchmarks", "gverify", "*.json")),
                           ("libreoffice", os.path.join(ROOT, "benchmarks", "gverify-lo", "*.json"))):
        for f in glob.glob(pattern):
            try:
                d = json.load(open(f, encoding="utf-8"))
            except Exception:
                continue
            name = d.get("document") or os.path.basename(f)[:-5]
            if str(name).startswith("."):
                continue
            if d.get("status") == "page_count_refused":
                continue                      # already counted by google_refused()
            if d.get("failed"):
                continue                      # was not clean; nothing to certify
            try:
                if _gv._record_current(name, d):
                    continue                  # bytes or engine match: this verdict still holds
            except Exception:
                continue                      # cannot tell -> do not accuse the change
            out.append((label, name))
    return out


def google_refused_at(ref):
    """{document} that Google refused on page count at `ref`, in ONE git call.

    `google_refused()` reads the working tree. This reads a commit, because the question the gate
    has to answer is not "is this document refused" but "did THIS CHANGE refuse it".
    """
    if not ref:
        return set()
    r = sh("git grep -l '%s' %s -- benchmarks/gverify" % ('"status": "page_count_refused"', ref),
           timeout=180)
    if r is None or r.returncode != 0:
        return set()
    out = set()
    for line in (r.stdout or "").splitlines():
        b = os.path.basename(line.strip())
        if b.endswith(".json"):
            out.add(b[:-5])
    return out


def renderer_reseat(gbase=None):
    """True when the debt levels THIS COMMIT IS JUDGED AGAINST were frozen on another build.

    A DEBT LEVEL IS A NUMBER ON ONE INSTRUMENT, so the snapshot records the renderer it was frozen
    on and this asks the one question that survives the commit it is part of: were the levels I am
    compared against measured by the build that made this table?

    THE TEST IS THE SNAPSHOT AT gbase, NOT A DIFF OF TWO TABLES. The first version compared this
    table's renderer against the last commit's, which is true exactly once: the commit that lands the
    re-baseline re-enters the gate post-commit, finds its own table on both sides, sees no boundary,
    and the debt it just re-seated reads as an unjustified raise - measured 10 Dec, the gate undid
    the commit it had just passed. A fact about the instrument outlives the commit that records it;
    a diff between two tables does not.

    Measured 10 Dec: four of the six rows that rose are documents the engine change does not touch at
    all, and the two it does touch read the identical share@5 on both byte sets. Google is untouched
    by this: every row is still judged there, and a newly refused document is still refused whatever
    the LibreOffice build.
    """
    _tab_r = table_renderer(read_renderers(RANK))
    if not _tab_r:
        return False          # this table names no build, so there is nothing to re-seat onto
    try:
        rec = _read_json(DEBT, gbase) if gbase else json.load(open(DEBT, encoding="utf-8"))
    except Exception:
        return False
    if not rec:
        return False
    _snap_r = (rec.get("renderer") or "").strip()
    if _snap_r == _tab_r:
        return False
    # A SNAPSHOT WITH NO BUILD IN IT IS THE SAME CASE AS A TABLE WITH NO RENDERER COLUMN: the levels
    # were frozen on a build nobody recorded, and they cannot be assumed to be this one. That is a
    # boundary exactly once - the freeze writes the field, and it is spent from then on.
    # AND IT IS NOT A LICENCE WITHOUT A RECORD: the event must be in RENDERER-REBASELINE.json naming
    # the build being crossed onto. Editing the snapshot alone opens nothing.
    return any((e.get("to") or "").strip() == _tab_r for e in load_rebaselines(None))


def debt_problems(gbase):
    """(problems, seeded) - every way this change moves the debt ratchet.

    Each problem is (document, before, now, kind, justified). `before` is the frozen level in the
    commit being judged and never the level in the tree: a snapshot this change rewrites is a
    PROPOSED level, and only the justification decides whether it may be adopted.

        RAISED    the frozen level itself went up (or a document was frozen for the first time)
        DEEPENED  a frozen document measured worse than its frozen level
        JOINED    a document that was not in debt now is
        UNFROZEN  a frozen document was dropped from the snapshot while still in debt
    """
    cur, rbase = read_rank(RANK), read_rank(RANK_BASE)
    has_before, before_all = load_debt_snapshot(gbase) if gbase else (False, {})
    has_now, now_all = load_debt_snapshot(None)
    # A SEED IS THE ONE COMMIT THAT MAY ADOPT ITS OWN NUMBERS, AND IT IS SAID OUT LOUD.
    #
    # The first commit that introduces the file has nothing to be compared with. It is allowed,
    # because the alternative is a gate that cannot be installed - but it is not silent, and it
    # cannot be reached again: a commit that REMOVES the file is refused below, so "delete it and
    # re-seed it worse" needs a deletion to land first, and that deletion is the thing this leg
    # exists to refuse.
    seeded = bool(has_now and not has_before)
    if seeded:
        before_all = dict(now_all)
    just = justified_docs(gbase)
    # THE RENDERER BOUNDARY IS A JUSTIFICATION OF ITS OWN KIND, and it is named in the record it
    # requires rather than in DEBT-JUSTIFIED.json, because it is one event about the instrument and
    # not 244 separate reasons about 244 documents.
    _reseat = renderer_reseat(gbase)
    refused = google_refused()
    out = []
    for d in sorted(set(cur) | set(before_all) | set(now_all)):
        c, before, now = cur.get(d), before_all.get(d), now_all.get(d)
        j = d in just
        if _reseat:
            j = ("renderer boundary: this table was measured by a different LibreOffice build - "
                 "benchmarks/RENDERER-REBASELINE.json")
        if d in refused and not j:
            _p, _w = refused[d]
            if _p is not None and _w is not None and _p != _w:
                j = "page-count class: Google renders %d pages for %d - judged there" % (_p, _w)
        if not seeded and now is not None and (before is None or now > before + 1e-9):
            out.append((d, before, now, "RAISED", j))
        if before is not None and c is not None and c > before + 1e-9:
            out.append((d, before, c, "DEEPENED", j))
        if before is None and now is None and c is not None and d in rbase and c > rbase[d] + 1e-9:
            out.append((d, rbase[d], c, "JOINED", j))
        if before is not None and now is None and c is not None and c > rbase.get(d, 0.0) + 1e-9:
            out.append((d, before, c, "UNFROZEN", j))
    return out, seeded


def debt_ratchet(gbase, quiet=False):
    """Print the debt ratchet, and return how many REFUSALS it produced.

    A justification does not hide the movement: every allowed one is printed with its reason, so a
    run that raises the debt is visible in the gate's own output and not only in a diff.
    """
    has_now, frozen = load_debt_snapshot(None)
    if not has_now:
        print("  debt ratchet: UNFROZEN - %s is not there" % _rel(DEBT))
        print("                There is no debt level to compare against, so \"nothing got worse\"")
        print("                is a claim about nothing. Restore it from git, or seed it with")
        print("                regress.py --freeze-debt in a commit that says so.")
        return 1
    problems, seeded = debt_problems(gbase)
    if seeded:
        print("  debt ratchet: SEEDED by this commit - the level was not frozen before it, and is")
        print("                frozen now at %d document(s). A seed cannot happen twice: removing"
              % len(frozen))
        print("                the file is refused, so it cannot be re-seeded worse.")
    elif not quiet:
        print("  debt ratchet: %d document(s) frozen in %s" % (len(frozen), _rel(DEBT)))
    bad = [p for p in problems if not p[4]]
    ok = [p for p in problems if p[4]]
    for d, b, c, kind, _j in ok:
        print("  debt: JUSTIFIED  %-34s %s -> %.2f   %s   (%s)"
              % (d[:34], "-" if b is None else "%.2f" % b, c, kind,
                 str(_j if isinstance(_j, str) else "")[:60]
                 or (load_justifications(None).get(d) or "")[:60]))
    if bad:
        print("  debt ratchet: %d document(s) move the debt and are NOT justified in this commit"
              % len(bad))
        for d, b, c, kind, _j in bad[:12]:
            print("    %-40s %-8s %s -> %s" % (d[:40], kind,
                                               "-" if b is None else "%.2f" % b, "%.2f" % c))
        if len(bad) > 12:
            print("    ... and %d more" % (len(bad) - 12))
        print("               A stamp may record a new engine. It may not record a new debt: a")
        print("               document joins the debt only when %s names it in THIS" % _rel(JUSTIFY))
        print("               commit with the reason, and the level is frozen with --freeze-debt.")
        return len(bad)
    if problems:
        print("  debt ratchet: %d movement(s), every one justified in this commit - allowed"
              % len(problems))
    else:
        print("  debt ratchet: no document joined or deepened the debt")
    return 0


_REFUSED_FAILS_CACHE = []


def refused_fails():
    """How many of Google's checks a REFUSED document fails: ALL of them.

    A `page_count_refused` record is gverify's verdict that Google rendered the document at a
    different number of pages than the source has. No line-by-line comparison exists, and none can:
    the page the reader opens is the wrong number of pages, so the conversion has failed there. The
    document therefore fails every check the instrument offers, and that is what it must count as on
    the committed side.

    WHY THIS EXISTS. `google_failed_committed()` and `google_failed_now()` both used to `continue`
    past a refused document, so it had an entry on NEITHER side. A document that STOPPED being
    refused - the exact transition Stage A exists to produce - was therefore absent from `g_before`,
    the LibreOffice allowance at the bottom of this file could never fire for it
    (`if _c is None or _d not in g_after or _d not in g_before: _kept.append(_it)` refuses
    unconditionally), and its LibreOffice movement was an unconditional regression. Measured
    10 Dec: an arm that took 7 of 8 documents from 2 pages to 1 in Google, losing no check, could
    not be committed for this reason alone. The gate was structurally unable to score the very
    transition the goal is made of.

    THIS IS A FALSE NEGATIVE BEING FIXED, NOT A GUARD BEING LOOSENED.
    * Every document measured on both sides compares exactly as before - not one number moves.
    * A document that BECOMES refused is now caught TWICE, where it used to be caught once: it
      carries the sentinel on the now side against a real count on the committed side, so it enters
      the Google-regression clause below, and `google_refused_at()` still refuses a new refusal
      outright. The gate gets STRICTER there, not looser.
    * A document refused on both sides reads the same number on both sides and moves nothing.
    * The one thing that changes is that refused -> measured is visible as the improvement it is,
      and it is PRINTED with the word REFUSED-CLASS so nobody has to infer it.

    The number is read from the instrument, never assumed: the largest `total` a measured record
    carries today is 47 (histogram 41:8, 42:146, 44:2, 47:72), and a refusal fails all of them.
    """
    if _REFUSED_FAILS_CACHE:
        return _REFUSED_FAILS_CACHE[0]
    best = 0
    d = os.path.join(ROOT, "benchmarks", "gverify")
    for f in (os.listdir(d) if os.path.isdir(d) else []):
        if not f.endswith(".json"):
            continue
        try:
            j = json.load(open(os.path.join(d, f), encoding="utf-8"))
        except Exception:
            continue
        t = j.get("total")
        if isinstance(t, int):
            best = max(best, t)
    _REFUSED_FAILS_CACHE.append(best or 47)
    return _REFUSED_FAILS_CACHE[0]


# FILLED BY google_failed_committed(): the committed rows whose verdict does NOT describe the bytes
# this build emits. A row in here is not a baseline - see the note where g_before is consumed.
HEAD_STALE = {}

# FILLED BY google_failed_committed(): the `word/document.xml` hash each HEAD_STALE row was measured
# on. Read by the NO BASELINE loop, which needs it to tell two different rows apart - see there.
HEAD_STALE_DOCXML = {}


def _head_manifest_docxml():
    """{document: sha256 of word/document.xml} from HEAD's benchmarks/DOCX-HASHES.json.

    The manifest is the last landed build's own output, committed with it. It answers the one
    question the NO BASELINE loop could not ask before: was this stored verdict taken on the
    bytes HEAD's engine emitted, or on bytes no engine in the repository ever emitted? The first
    is a `before` for the before/after comparison this gate exists to make; the second is not.

    THE MANIFEST IS READ ONLY WHEN IT IS HEAD'S OWN BUILD, THE SAME TWO PROOFS gverify.py USES
    (`gverify._manifest_docxml`, `_engine_commit_recorded_manifest`). A manifest recorded before
    the last engine commit describes an older build; a stored verdict that agrees with it is not
    a `before` for HEAD's bytes, and keeping it would refuse an honest correction as a regression
    - the 20 Dec defect this whole loop exists to prevent, in the other direction. Untrusted
    answers {} and the loop falls back to today's NO BASELINE behaviour.
    """
    try:
        r = subprocess.run(["git", "-C", ROOT, "show", "HEAD:benchmarks/DOCX-HASHES.json"],
                           capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            return {}
        j = json.loads(r.stdout)
        v = j.get("docx") or {}
        if not isinstance(v, dict) or not v:
            return {}
        _trusted = False
        try:
            import datetime as _dt
            _at = (j.get("at") or "").strip()
            _t = _dt.datetime.strptime(_at, "%Y-%m-%dT%H:%M:%S").replace(
                tzinfo=_dt.timezone.utc).timestamp() if _at else None
            e = subprocess.run(["git", "-C", ROOT, "log", "-1", "--format=%ct", "--", "app/src"],
                               capture_output=True, text=True, timeout=60)
            _eng = float((e.stdout or "").strip()) if e.returncode == 0 and e.stdout.strip() else None
            _trusted = _t is not None and _eng is not None and _t >= _eng
            if not _trusted and _eng is not None:
                h = subprocess.run(["git", "-C", ROOT, "log", "-1", "--format=%H", "--", "app/src"],
                                   capture_output=True, text=True, timeout=60)
                _sha = (h.stdout or "").strip()
                if _sha:
                    n = subprocess.run(["git", "-C", ROOT, "diff-tree", "--no-commit-id",
                                        "--name-only", "-r", _sha],
                                       capture_output=True, text=True, timeout=60)
                    _trusted = "benchmarks/DOCX-HASHES.json" in (n.stdout or "").split()
        except Exception:
            _trusted = False
        return v if _trusted else {}
    except Exception:
        return {}

# FILLED BY google_failed_committed() / google_failed_now(): {document: (runs out of tolerance,
# worst displacement in pt)}. Two numbers no check count can carry - see displacement_worse().
HEAD_DISP = {}
NOW_DISP = {}

# FILLED BY google_failed_committed() / google_failed_now(): {document: (set(failed names), stamp)}.
#
# A DOCUMENT WHOSE BYTES MOVED IS STILL A DOCUMENT, AND A COUNT CANNOT SEE IT LOSE A CHECK.
#
# Measured 26 Dec 2026 (FINDINGS/26DEC-regrB-01-...-26DEC-fixer.md): the encoding attempt 3 arm moved
# Prakashan_Print_Fidelity_Handbook's word/document.xml, and the document LOST 13_text_colours in
# Google while its failing COUNT went 29 -> 28 (it gained another check at the same time). The row
# was in HEAD_STALE, so the consumer loop popped it out of g_before, and the only Google clause left
# (`g_after[d] > g_before[d]`) is a COUNT and never ran for it. `regress.py --check` passed a commit
# that had lost a Google check on a document whose bytes moved.
#
# The name sets are what the count cannot carry. They are compared only between two records that
# carry the same checks_stamp, because two check codes name the same defect differently and a
# comparison across them would refuse a re-score in which no document got worse.
HEAD_FAILED_NAMES = {}
NOW_FAILED_NAMES = {}


# Committed rows whose displacement was measured by a check code that is not the one in the tree.
# Read by the caller that prints the skip; never used to allow anything.
CROSS_STAMP_DISP = []


def _checks_now():
    """The content hash of verify_google.py - the same rule as gverify._checks_now()."""
    try:
        import hashlib
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "verify_google.py"), "rb") as f:
            return "sha1:" + hashlib.sha1(f.read()).hexdigest()[:16]
    except Exception:
        return "unknown"


def _fail_count(d):
    """How many of the 42 checks a Google record says failed - from the numbers, not the list.

    A RECORD'S `passed` AND ITS `failed` LIST MUST AGREE, AND ONE OF THEM DID NOT.

    Measured 23 Dec 2026: 380_runbook_terminal_output read `passed: 37, total: 42` with FOUR names
    in `failed`. 37 + 4 = 41, so the record contradicted itself and the fifth failing check was
    invisible to every reader that counted the list - the gate included. When the corpus was
    re-scored on the check code in the tree, that record's honest 5 was compared against the
    committed 4 and the gate refused a commit in which no document had changed: same
    word/document.xml, same engine, same page count.

    The larger of the two counts is taken, because a record that cannot add up under-reports and
    never over-reports: `total - passed` comes from the same two numbers the renderer printed.
    Measured over the committed store, this changes exactly one document - the one above.
    """
    n = len(d.get("failed") or [])
    try:
        n = max(n, int(d.get("total")) - int(d.get("passed")))
    except Exception:
        pass
    return n


def google_failed_committed():
    """{document: how many of the 42 checks GOOGLE fails}, from the committed gverify results.

    THE GATE MEASURES THE RENDERER THE USER HAS. Decided 20 Nov: this tool is used in Google Docs,
    not LibreOffice, so a document is judged by what Google does with it.

    LibreOffice stays useful - fast, all 213, catches crashes - but it cannot be the authority:

        regress.py scored share@5 on a soffice render. LibreOffice draws the floating <w:drawing>
        exactly where the PDF drew it. A w:pBdr can never be pixel-identical to it. So every document
        whose rules are already right in LibreOffice MUST get worse the moment its rules become
        borders - however well they are placed - and those are exactly the documents Google fails
        (145 of them, against 2 in LibreOffice).
    """
    out = {}
    HEAD_FAILED_NAMES.clear()
    r = sh("git ls-tree -r --name-only HEAD benchmarks/gverify 2>/dev/null", timeout=60)
    if r is None or r.returncode != 0:
        return out
    rels = [x.strip() for x in (r.stdout or "").splitlines()
            if x.strip().endswith(".json")]
    # ONE git PROCESS FOR ALL 214 BLOBS, NOT 214 OF THEM.
    #
    # Measured 29 Nov: `git show HEAD:<path>` costs 0.8-2.7 s on this pod's filesystem, and this
    # loop made 214 of those calls, so `regress.py --check` never finished inside a 300 s call
    # (4 m 45 s and still running, killed). The pre-commit hook runs exactly this function, so
    # NO commit could land through the gate at all - the hook is not strict, it is unaffordable.
    # `git cat-file --batch` reads the same blobs in one process: 8.2 s for all 214.
    blobs = _cat_file_batch(["HEAD:%s" % x for x in rels]) if rels else {}
    for rel in rels:
        txt = blobs.get("HEAD:%s" % rel)
        if txt is None:
            continue
        try:
            d = json.loads(txt)
        except Exception:
            continue
        if d.get("status") == "page_count_refused":
            # A REFUSAL IS NOT A SKIP - see refused_fails().
            out[os.path.basename(rel)[:-5]] = refused_fails()
            continue
        out[os.path.basename(rel)[:-5]] = _fail_count(d)
        # THE NAMES, FOR THE DOCUMENTS THE COUNT CLAUSE CANNOT REACH - see HEAD_FAILED_NAMES.
        HEAD_FAILED_NAMES[os.path.basename(rel)[:-5]] = (
            set(d.get("failed") or ()), d.get("checks_stamp") or "")
        # THE DISPLACEMENT, WHICH NO CHECK COUNT CAN SEE. See displacement_worse().
        _dp = d.get("displacement") or {}
        # THE DISPLACEMENT IS A MEASUREMENT, AND TWO MEASUREMENTS ARE ONLY COMPARABLE WHEN THE SAME
        # INSTRUMENT TOOK THEM. `n_out` and `worst_dy` are produced by 18_displacement inside
        # verify_google.py, so a committed row scored by an older check code and a working-tree row
        # scored by the one in the tree are two readings of one document by two different checks.
        #
        # Measured 23 Dec 2026, and it is why this condition exists: the whole corpus was re-scored
        # on the check code in the tree with every word/document.xml identical - not one document
        # changed - and six documents "lost fidelity": 375_attendance_register 322 -> 360 runs out
        # of the SAME 459 matched, 80_gstin_pan_cin_ifsc_table 57 -> 58 of the same 60. The
        # denominator did not move, so this is not the matcher finding more runs; the new code
        # places the same runs against the baseline differently. Refusing that would have blocked a
        # measurement correction in which no document got worse, which is the opposite of what this
        # gate is for.
        #
        # Nothing is silenced: a document skipped for this reason is named below with both stamps,
        # and the comparison resumes as soon as both sides carry the same stamp - which happens on
        # the very next commit, because the re-scored rows are committed with it.
        _stamp = d.get("checks_stamp")
        if not _stamp and isinstance(d.get("checks"), str):
            _stamp = d.get("checks")
        if _stamp and _stamp != _checks_now():
            CROSS_STAMP_DISP.append((os.path.basename(rel)[:-5], _stamp))
        elif isinstance(_dp, dict) and _dp.get("n_out") is not None:
            HEAD_DISP[os.path.basename(rel)[:-5]] = (int(_dp.get("n_out") or 0),
                                                     float(_dp.get("worst_dy") or 0.0))
        if not _verdict_on_this_build(os.path.basename(rel)[:-5], d):
            HEAD_STALE[os.path.basename(rel)[:-5]] = (d.get("engine") or "?",
                                                      (d.get("docxml") or "")[:8])
            HEAD_STALE_DOCXML[os.path.basename(rel)[:-5]] = d.get("docxml") or ""
    return out


def google_failed_now():
    """The same count from the working tree - what Google says after the change."""
    out = {}
    NOW_FAILED_NAMES.clear()
    d = os.path.join(ROOT, "benchmarks", "gverify")
    if not os.path.isdir(d):
        return out
    for f in os.listdir(d):
        if not f.endswith(".json"):
            continue
        try:
            j = json.load(open(os.path.join(d, f), encoding="utf-8"))
        except Exception:
            continue
        if j.get("status") == "page_count_refused":
            # A REFUSAL IS NOT A SKIP - see refused_fails().
            out[f[:-5]] = refused_fails()
            continue
        out[f[:-5]] = _fail_count(j)
        NOW_FAILED_NAMES[f[:-5]] = (set(j.get("failed") or ()), j.get("checks_stamp") or "")
        _dp = j.get("displacement") or {}
        if isinstance(_dp, dict) and _dp.get("n_out") is not None:
            NOW_DISP[f[:-5]] = (int(_dp.get("n_out") or 0),
                                float(_dp.get("worst_dy") or 0.0))
    return out



def displacement_worse(g_before, g_after, accept=()):
    """Documents whose Google displacement got worse and whose checks did not get better.

    WHY A CHECK COUNT IS NOT ENOUGH TO JUDGE AN ARM. `18_displacement` is ONE check that passes
    only when EVERY matched run is within the 4-run budget, so a document already failing it can
    lose a great deal of fidelity and its check count does not move. Measured 21 Dec 2026: the
    cell-growth arm (the invented per-row cell line-excess charge removed where the cell already
    declares a full line box) was measured on six documents in Google and reported as "not one
    check lost or gained" - 44/47 before and after, five times. The records' own displacement
    field says otherwise: each of the five gains exactly one run outside the budget, and on
    326_itr_computation three runs move from 25.62 pt to 38.07 pt (the signature block) while
    `e-Filed under the Digital Signature of t` joins at 39.87 pt. The arm was 70 pt better on
    `351_omr_answer_sheet` and worse on five documents, and a check-count comparison could not
    see it in either direction.

    THE RULE, AND WHY IT IS THIS SHAPE. A rise in `n_out` is refused unless the document's Google
    failing-check count FELL in the same change - i.e. a measured fidelity cost is allowed when
    it buys a check, which is the trade every coupled fix in this pipeline makes, and refused
    when it buys nothing.

    AND IT MUST NOT USE HEAD_STALE AS A GATE, WHICH IS THE OPPOSITE OF THE CHECK-COUNT CLAUSE.
    HEAD_STALE holds the committed rows whose `word/document.xml` this build does not emit - and
    that set is EXACTLY the documents the change altered, because altering them is what changed
    their bytes. Gated on it, this guard can only ever approve the documents a change touches:
    measured 21 Dec, the arm's 33 changed documents all fell into HEAD_STALE and the guard found
    nothing while five of them were measurably worse. Displacement can only move when the bytes
    move, so a document whose bytes this change altered is the one case a before/after comparison
    is FOR. The cost is that a committed row measured on bytes no build ever emitted is compared
    too, and a rise there would be a false refusal - visible, named with both numbers, and
    investigable, which is the direction a gate must err in.

    NOT A LOOSENING OF ANYTHING. Nothing that passed before fails now; this is a new refusal for
    a movement that was invisible, which is the same shape as the Google check-count clause above
    it and the debt ratchet beside it.
    """
    bad = []
    for _d in sorted(NOW_DISP):
        if _d not in HEAD_DISP or _d in accept:
            continue
        _b, _a = HEAD_DISP[_d], NOW_DISP[_d]
        if _a[0] <= _b[0]:
            continue
        _cf, _ca = g_before.get(_d), g_after.get(_d)
        if _cf is not None and _ca is not None and _ca < _cf:
            continue   # bought a check: the trade every coupled fix makes
        bad.append((_d, _b, _a))
    return bad


_DEBT_N = 0


DOCX_CHANGED = os.path.join(ROOT, "benchmarks", "DOCX-CHANGED.json")

# The engine's own output. Read by google_safe.py and by `_verdict_on_this_build` below.
DOCX_OUT = "/scratch/work/p2w/out"
_DOCXML_MEMO = {}


def _docxml_sha(name):
    """sha256 of `word/document.xml` in the .docx this build emits for `name`, or None."""
    if name in _DOCXML_MEMO:
        return _DOCXML_MEMO[name]
    v = None
    p = os.path.join(DOCX_OUT, name + ".docx")
    if os.path.exists(p):
        try:
            import zipfile
            with zipfile.ZipFile(p) as z:
                v = hashlib.sha256(z.read("word/document.xml")).hexdigest()
        except Exception:
            v = None
    _DOCXML_MEMO[name] = v
    return v


def _verdict_on_this_build(name, d):
    """Does this stored verdict describe the .docx this build emits?

    THE ENGINE FINGERPRINT ANSWERS A COARSER QUESTION THAN THE ONE BEING ASKED. A verdict is a fact
    about the bytes that were rendered and about the source PDF, so an engine change that leaves a
    document's `word/document.xml` byte-identical cannot invalidate it - and this gate's own docx
    leg already says so: `unchanged_bytes_set` excuses a document whose content hash did not move
    on the ground that "a document whose bytes this change did not touch cannot have been made
    worse by this change". Reading the fingerprint alone contradicted that rule two screens below
    it. Measured 16 Dec: a patch that produced identical `word/document.xml` on 244 of 244
    documents printed "google-leg: BLIND" and "lo-leg: BLIND" and refused the commit as an
    unmeasured engine.

    Same rule, same reason, same field as `gverify._record_current`: the engine fingerprint, or the
    `docxml` hash the verdict carries. A verdict with neither stays unknown, which is the old
    behaviour and can only be stricter.
    """
    # THE BYTES DECIDE WHEN THE RECORD NAMES THEM - the same rule gverify._record_current was
    # given on 19 Dec, which this helper never got. It returned True the moment the engine hash
    # matched and only consulted `docxml` when it did not, so a row carrying the tree's engine stamp
    # and a `word/document.xml` the tree does not emit read as current. Measured 20 Dec:
    # `table-across-page-break-repeated-header` carried engine a252139c AND docxml 20c50434 while the
    # build emits d677f6a8; the gate accepted its old 2-failing number as a baseline, the honest
    # re-render said 3, and the gate called the correction a regression and refused a store that had
    # just become true. An engine hash says which CODE was compiled; it cannot say which .docx was
    # rendered. A record with no docxml still falls back to the stamp - the old behaviour.
    was = d.get("docxml")
    now = _docxml_sha(name) if was else None
    if was and now:
        return now == was
    return str(d.get("engine") or "") == engine_fingerprint("docx")


def _docx_changed_is_this_build():
    """True only when `benchmarks/DOCX-CHANGED.json` differs from the copy in HEAD.

    A changed-list is a statement about ONE build. It is committed so the next run can read which
    documents a landed change reached - but that also means a list written for an old arm sits in
    the tree and would excuse the same documents for every later build. A build flag does not move
    the engine fingerprint (it hashes the .java only), so the stamp check cannot tell the two
    builds apart. The only quantity that can is whether the file was written again: a list this
    run's conversion produced is uncommitted or modified, and a list nobody rewrote is HEAD's.

    Never raises: an unreadable or git-less tree returns False, which sends the caller to the
    strict path (every clause runs). That direction is the only safe one.
    """
    try:
        r = subprocess.run(["git", "-C", ROOT, "diff", "--quiet", "HEAD", "--",
                            os.path.relpath(DOCX_CHANGED, ROOT)],
                           capture_output=True, text=True, timeout=30)
        if r.returncode == 0:
            return False        # identical to HEAD: written by an earlier commit
        if r.returncode == 1:
            return True         # modified in the working tree: this run wrote it
        return False
    except Exception:
        return False



def unchanged_bytes_set():
    """The documents whose `.docx` CONTENT this build did not change, or (None, reason).

    WHY THIS EXISTS. `docx_regressions()` compares this table's share@5 against HEAD's and refuses a
    rise. That comparison is only about the change when the `.docx` moved. Measured 11 Dec: the
    cell-gap arm was built, converted 244/244, and `regress.py --check` refused it on four documents
    (`scan-tilted-08` 0.17 -> 0.23, `scan-form-shadow-06`, `scan-form-clean-05`,
    `hand-note-ruled-01`) whose zip entries were byte-identical between the HEAD build and the arm's
    build - `diff -rq` over the unpacked parts printed nothing. A document whose bytes this change
    did not touch cannot have been made worse by this change; the movement is the instrument between
    two LibreOffice runs, which `benchmarks/RENDERER-REBASELINE.json` already has a record for.

    SO THE RULE IS NARROW AND IT IS PROVEN, NOT ASSUMED:

        a document is excused from the TABLE clauses only when this commit's build produced a
        `.docx` whose content hash equals the previous build's - the strongest available statement
        that the change did not reach it.

    THREE THINGS KEEP IT FROM BECOMING A LICENCE:

      1. The list must carry the engine stamp of the build it describes, and that stamp must equal
         the engine in the tree. A stale `DOCX-CHANGED.json` excuses nothing; the gate says so.
      2. It is excused from the two TABLE clauses and from nothing else. A NEW GOOGLE REFUSAL is
         never excused - a refusal is a page the reader cannot open, and this rule was not written
         to trade one for a number.
      3. Every excused row is PRINTED, with both numbers and the word UNCHANGED-BYTES. An unchanged
         document that moves is evidence about the instrument and it stays visible; the point is
         that it cannot block a change it cannot have caused.
    """
    try:
        d = json.load(open(DOCX_CHANGED, encoding="utf-8"))
    except Exception as e:
        return None, "no readable %s (%s)" % (os.path.basename(DOCX_CHANGED), type(e).__name__)
    todo = d.get("todo")
    if not isinstance(todo, list):
        return None, "%s carries no todo list" % os.path.basename(DOCX_CHANGED)
    was = str(d.get("engine") or "")
    now = engine_fingerprint("docx")
    if not was:
        return None, ("%s carries no engine stamp, so it cannot say which build it describes"
                      % os.path.basename(DOCX_CHANGED))
    if was != now:
        return None, ("%s describes engine %s, the tree is %s - a list from another build names a "
                      "different set of documents" % (os.path.basename(DOCX_CHANGED), was, now))
    of = d.get("of")
    if not isinstance(of, int) or of < len(todo):
        return None, ("%s is malformed (of=%r, %d moved)" % (os.path.basename(DOCX_CHANGED), of,
                                                             len(todo)))
    # THE ENGINE STAMP IS NOT ENOUGH, AND A COMMITTED LIST IS THE PROOF.
    #
    # Measured 16 Dec. `benchmarks/DOCX-CHANGED.json` is a COMMITTED artifact: commit 88337c44c
    # wrote it on 15 Dec for the in-cell wrap arm and it carries `engine 7cef7b3b4a2da27c`, nine
    # moved documents and the arm's own reason. A later build that changes a BUILD FLAG - not a
    # .java - hashes the same engine fingerprint, so `was != now` passed and this function handed
    # back "engine 7cef7b3b4a2da27c, 9 of 244 moved" for a build that moved ALL 244 (verified by
    # hashing every .docx against the HEAD build: 244 of 244 differ). The gate then printed
    # "234 of 243 .docx unchanged in this build" and excused 235 documents from the table clauses
    # on the strength of a list describing a different change, and the run read PASS.
    #
    # Two holes, one fix each:
    #   1. A list must describe THIS build, not a build of the same .java. So it may only be
    #      trusted when the working tree MODIFIES it (produced by this run's conversion) - a list
    #      identical to the one in HEAD was written by some earlier commit and names that commit's
    #      documents.
    #   2. When it cannot be trusted, return None: every table clause then runs, which is the
    #      behaviour that existed before this rule and can only be STRICTER.
    if not _docx_changed_is_this_build():
        return None, ("%s is committed and unmodified, so it describes the change that wrote it, "
                      "not this build" % os.path.basename(DOCX_CHANGED))
    changed = set(str(x) for x in todo)
    return changed, "engine %s, %d of %d moved" % (was, len(changed), of)


# WHAT THE CONVERSION READS. A change to any of these can move a `.docx`; nothing else in the tree
# can. The list is explicit and not a directory on purpose: `tools/p2w-bench/` also holds the state
# files every run rewrites (RUN.json, ATTEMPTS.json, TIMELINE.jsonl), and a clause that fired on a
# heartbeat would refuse every commit in the pipeline.
BUILD_INPUTS = (
    "app/src/main/java",
    "benchmarks/p2w.py",
    "tools/p2w-bench/corpus-convert.py",
    "tools/p2w-bench/rowgap.py",
    "tools/p2w-bench/linebox.py",
    "tools/p2w-bench/page-fit.py",
    "tools/p2w-bench/merge-anchor-carriers.py",
    "tools/p2w-bench/merge-baseline-paragraphs.py",
    "tools/p2w-bench/ocr-sidecar.py",
)


def build_inputs_moved():
    """Did THIS working tree change something that can move a `.docx`?

    THE QUESTION THE GATE COULD NOT ASK. Measured 21 Dec, in the run that wrote
    FINDINGS/21DEC-THE-ROWGAP-ARM-WORSENS-25-DOCUMENTS-AND-THE-GATE-PASSED-IT-21DEC-relay.md: the
    rowgap post-pass was switched on (`rowgap.py enabled()` 0 -> 1), the corpus was rebuilt, 61 of
    244 documents' `word/document.xml` moved, 25 of them got worse - and `regress.py --check`
    printed PASS, naming not one of the 25. The reason is structural, not a bug in a comparison:
    `docx_regressions()` compares RANKING.csv against HEAD's RANKING.csv, and RANKING.csv is not
    rewritten by a build. So the table compared the store against itself, and "did the store get
    worse" has the answer no. The Google leg already refuses to be silent in this situation (see
    the guard beginning "A GOOGLE LEG THAT CANNOT SEE THE CHANGE MUST SAY SO, NOT PASS"); the docx
    leg had no equivalent.

    A rebuild of an unchanged tree is NOT this question. On a pod that has just cloned and built
    `HEAD`, one or two documents can come back with bytes that differ from the committed manifest
    for reasons that belong to the pod (a font, an OCR sidecar, a zip the build wrote differently),
    and those documents are already named by the NO BASELINE lines. Refusing every commit on a
    fresh pod would be a gate that cannot be obeyed, which is its own defect. What this function
    separates is: did a COMMIT'S change move bytes, or did the pod merely rebuild?
    """
    try:
        r = subprocess.run(["git", "-C", ROOT, "diff", "--name-only", "HEAD", "--"]
                           + list(BUILD_INPUTS), capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            return False
        return bool((r.stdout or "").strip())
    except Exception:
        return False


def moved_vs_head():
    """The documents whose `word/document.xml` differs from HEAD's committed manifest.

    HEAD's `benchmarks/DOCX-HASHES.json` is the manifest of the last landed build, and it holds the
    sha256 of `word/document.xml` - NOT of the .docx file, because a .docx is not deterministic as a
    file: two conversions of one PDF by one engine differ only in zip local-header timestamps
    (corpus-changed.py's `_sha` measured that on 24 Nov). `word/document.xml` is the part the engine
    writes, it is stable across builds of the same sources, and it moves exactly when the document
    moves. That is the test, and it is the same quantity `gverify.py` stamps on every row.

    MEASURED THIS RUN, both directions: on a clean rebuild of HEAD this returns **0 of 244**, and
    the rowgap post-pass on the same tree returns **62** - the same 62 `corpus-changed.py` reports.
    """
    try:
        r = subprocess.run(["git", "-C", ROOT, "show", "HEAD:benchmarks/DOCX-HASHES.json"],
                           capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            return None
        was = json.loads(r.stdout).get("docx") or {}
    except Exception:
        return None
    if not isinstance(was, dict) or not was:
        return None
    moved = []
    for name, old in was.items():
        now = _docxml_sha(name)
        if not now:
            continue                      # not built on this pod: nothing to say about it
        if now != old:
            moved.append(name)
    return moved


def moved_unmeasured(moved=None):
    """The documents this build MOVED whose stored Google verdict describes OTHER bytes.

    A verdict is a fact about bytes, and the store names the bytes: every row in
    `benchmarks/gverify/` carries the `word/document.xml` hash it was taken on. A document whose
    bytes this build moved, whose verdict names different bytes, has NO measurement - so the gate
    has no number for it and may not print "no document got worse" about it.

    TWO NUMBERS ARE REQUIRED AND BOTH ARE EXACT, WHICH IS WHAT KEEPS THIS FROM MISFIRING:

      * it must have MOVED in this build (`moved_vs_head()`, against HEAD's committed manifest) -
        so a document whose stored verdict is merely old, on bytes no build ever emitted
        (`table-across-page-break-repeated-header`, verdict on 20c50434 while HEAD's manifest and
        this build both say d677f6a8), is NOT counted: that row's staleness predates this tree and
        it is already named by the NO BASELINE line;
      * and its verdict must not name the bytes this build emits.

    MEASURED 21 DEC, and this is why the second form was rejected: the first form read
    `benchmarks/DOCX-CHANGED.json`'s todo list and refused on a population of 1 while the change had
    moved 62, because `corpus-changed.py --record` had REFUSED to rewrite the list ("score them
    first"). A gate whose population comes from a file a run can forget to write is the same disease
    as a number that does not describe the thing it is printed against. The second form hashed the
    whole `.docx` against the manifest and got 244 of 244 on a plain rebuild, because the manifest
    holds `document.xml` and not the file - a hash that moves when nothing did cannot separate a
    change from a rebuild.
    """
    if moved is None:
        moved = moved_vs_head()
    out = []
    for name in sorted(moved or ()):
        now = _docxml_sha(name)
        if not now:
            continue
        p = os.path.join(ROOT, "benchmarks", "gverify", name + ".json")
        if not os.path.exists(p):
            out.append((name, "no Google verdict at all"))
            continue
        try:
            d = json.load(open(p, encoding="utf-8"))
        except Exception:
            out.append((name, "unreadable Google verdict"))
            continue
        was = d.get("docxml")
        if not was:
            continue                      # old row: the engine stamp is its evidence
        if was != now:
            out.append((name, "its verdict is on document.xml %s, this build emits %s"
                        % (was[:8], now[:8])))
    return out


def docx_regressions(gbase=None):
    global _DEBT_N
    cur, base = read_rank(RANK), read_rank(RANK_BASE)
    prev = previous_table(RANK)
    if not base:
        return [], "no baseline table"
    # EXEMPT AND PRESENT IS NOT MISSING. Exempt AND ABSENT still is: a row that is gone from the
    # table entirely is a deletion, whatever EXEMPT.json says about its score.
    exempt = exempt_docx() & read_documents(RANK)
    refused_pc = google_refused()
    # A CHANGE THAT REFUSES A DOCUMENT IT DID NOT REFUSE BEFORE IS A REGRESSION.
    #
    # Every refused document is skipped by the loop below - correctly, because its LibreOffice
    # score measures a rendering nobody opens - but that also made the gate blind to the refusal
    # itself. Measured 07 Dec: `fa45d2bad` withdrew the pitch rung on tables over ten rows, the
    # number of Google page-count refusals went from 8 to 191 in one afternoon, and
    # `regress.py --check` printed PASS because the LibreOffice leg had genuinely improved
    # (very-long-single-column-table share5 38.84 -> 2.36). The user's rule is that Google is the
    # truth and LibreOffice is a proxy, and here the instrument believed the proxy.
    #
    # A document counts as newly refused only when it HAD a row in the previous table - so a
    # document that was never measured, or a new document, is not blamed on this change.
    # A ROW WITH NO BASELINE FOR THESE BYTES CANNOT BECOME A REGRESSION BY BEING MEASURED.
    #
    # The NO BASELINE clause below drops a HEAD row whose `word/document.xml` this build does not
    # emit from `g_before`, because a verdict taken on bytes no build emits is not a "before".
    # The refusal clause was left behind, and it is the same defect one field over. Measured
    # 24 Dec: 305_vaccination_certificate was scored 0.75 at HEAD on docxml 110fce4e, the tree
    # emits 7647966d, and Google refuses the new bytes at 2 pages - so the gate called the first
    # true measurement of this build a regression and refused the store. HEAD_STALE is filled by
    # google_failed_committed(), so it is read here (the call is the same one made further down)
    # and the stale rows are named by the NO BASELINE loop below, never dropped silently.
    _refused_base = google_refused_at(gbase)
    g_before = google_failed_committed()
    # THE BASE VERDICT MUST DESCRIBE THESE BYTES TOO - the same NO BASELINE rule, read at the
    # commit the change is judged against. Pre-commit (base HEAD) and post-commit (base HEAD~1)
    # must answer the same way: at HEAD~1 the record for 305_vaccination_certificate was a SCORE
    # taken on docxml 110fce4e while this build emits 7647966d, so its absence from the refusal
    # set at the base is not evidence that this change refused it. Only a base verdict that
    # describes the bytes this build emits can make a refusal a regression.
    _base_stale = set()
    if gbase:
        for _d in refused_pc:
            if _d in _refused_base or _d not in prev:
                continue
            _txt = _file_at(gbase, "benchmarks/gverify/%s.json" % _d)
            if not _txt:
                continue
            try:
                _bj = json.loads(_txt)
            except Exception:
                continue
            if not _verdict_on_this_build(_d, _bj):
                _base_stale.add(_d)
                print("  docx: NO BASELINE %-34s the verdict at %s is on engine %s / document.xml %s,"
                      " which this build does not emit" % (_d[:34], gbase, _bj.get("engine") or "?",
                                                           (_bj.get("docxml") or "")[:8]))
                print("        - a refusal of these bytes is not a regression")
    _newly_refused = sorted(d for d in refused_pc
                            if d in prev and d not in _refused_base
                            and d not in _base_stale and d not in HEAD_STALE)
    worse = []
    # THE DEBT THE TREE ALREADY CARRIES IS FROZEN, AND IT MAY ONLY SHRINK.
    #
    # What this gate is for is refusing a COMMIT that makes a document worse. It was also refusing
    # every commit because the TREE is worse than the 15 Nov floor - 84 documents on 28 Nov - and
    # those two facts are not the same fact. The effect was total: the hook refuses an engine fix, a
    # tools file, a findings file and the run's own report alike, so four fixer slots ended "nothing
    # kept" and the 84 could not be paid down by any change at all. A gate that freezes a tree
    # guarantees the tree.
    #
    # The floor is not deleted, it is made non-growing:
    #
    #   a document that was at or above its 15 Nov baseline at HEAD keeps that absolute floor -
    #   any movement up is refused, exactly as before;
    #   a document that was ALREADY worse than its baseline at HEAD is in the debt. It may improve
    #   freely, and it may not get worse than its last measurement - the ratchet below, unchanged,
    #   is what enforces that. It is the per-commit form of "no document gets worse".
    #
    # So no commit can add a document to the debt, and none can deepen one: `pv` is the table the
    # last commit measured, so a debt document drifting from 4.13 to 5.00 is refused by the ratchet
    # clause. The debt can only be paid down. Falsified 28 Nov in gate_test.py - a table that moves
    # a clean document up is refused, a debt document moved up is refused, and a debt-only shrink
    # passes.
    # THE DEBT SET IS THE FROZEN ONE, NOT ONE RE-DERIVED FROM THE TABLE BEING JUDGED.
    #
    # This read `{d for d, v in prev.items() if v > base[d]}`. `prev` is HEAD's table, so a commit
    # that lands a worse table re-derives a larger debt from its own numbers and every later run
    # judges the table against itself - the hole this file's DEBT-SNAPSHOT.json block describes.
    # Membership now comes from the frozen snapshot: a document is in the debt because it was
    # frozen in, and it leaves only by being paid down.
    _has_frozen, _frozen = load_debt_snapshot(gbase) if gbase else load_debt_snapshot(None)
    if not _has_frozen:
        # A SEED ADOPTS ITS OWN NUMBERS, exactly as debt_problems() does, or the commit that
        # installs the freeze would be refused for the debt it is installing it against.
        _frozen = load_debt_snapshot(None)[1]
    # MEMBERSHIP IS THE FREEZE, AND THE HEAD TABLE IS KEPT ONLY AS AN EXEMPTION FROM THE 15 NOV
    # FLOOR - NEVER AS AN AUTHORITY.
    #
    # A document already worse than its baseline at HEAD was in the debt before this change, so the
    # absolute 15 Nov floor must not be re-applied to it: refusing it would refuse a document that
    # is only IMPROVING, and the debt could never be paid down. That is all this set does now. It
    # cannot authorise a join, because a document that joins is in neither half of it, and it
    # cannot authorise a deepening, because debt_ratchet() measures every one of them against the
    # frozen level. The freeze is the ratchet; this is the exemption.
    #
    # A JUSTIFIED DOCUMENT IS EXEMPT FROM THE TWO TABLE CLAUSES BELOW, AND FROM NOTHING ELSE. It is
    # not exempt from the gate: debt_ratchet() re-examines it against the frozen level, allows it
    # only when the justification is in THIS commit, and prints it with its reason, so the movement
    # is visible rather than merely absent from a list of regressions.
    _just = justified_docs(gbase)
    # A RENDERER BOUNDARY IS NOT A REGRESSION, AND IT IS NOT A LICENCE EITHER.
    #
    # docx_regressions() compares this table's share@5 against the last commit's and fails on any
    # rise. When the two tables were produced by two different LibreOffice builds, that comparison
    # is between two instruments, not between two measurements of one thing: measured 10 Dec,
    # `two-tables-stacked-with-no-gap`'s .docx is byte-identical to HEAD's and reads 0.77 on the
    # committed build and 2.80 on two independent pods. Every .docx engine change was refused by
    # that row alone, whatever it did.
    #
    # So the boundary is allowed to be crossed ONLY when this commit carries the event in
    # benchmarks/RENDERER-REBASELINE.json, naming the build it came from, the build it goes to, and
    # the reason. The rows that moved are printed either way, and the table this commit lands is the
    # new floor for every later commit - the ratchet is re-seated, not switched off. Without the
    # record the two table clauses run exactly as before, and the commit is refused on them.
    _skip_tables = False
    _rb = renderer_boundary(gbase)
    if _rb:
        _rf, _rt, _rev = _rb
        print("  renderer   : %s -> %s - the two tables were measured by different LibreOffice"
              % (_rf[:40], _rt[:40]))
        print("               builds, so a share@5 rise between them is the instrument, not the change.")
        if _rev is not None:
            _skip_tables = True
            print("               RE-BASELINE RECORDED in this commit: %s"
                  % str(_rev.get("reason") or "")[:100])
            print("               The table this commit lands is the new floor.")
        else:
            print("               NO re-baseline is recorded for this boundary in this commit, so the")
            print("               table clauses below run as before and any rise is refused. Record the")
            print("               event in benchmarks/RENDERER-REBASELINE.json with its reason to cross it.")
    debt_head = set(_frozen) | _just | {d for d, v in prev.items()
                                        if base.get(d) is not None and v > base[d] + 1e-9}
    # THE BYTES ARE THE STRONGEST EVIDENCE AVAILABLE ABOUT WHICH DOCUMENTS THIS CHANGE REACHED.
    # `_unchanged` is the set the build says it did NOT move; None when the list cannot be trusted,
    # in which case every clause below runs exactly as it did before this rule existed.
    _unchanged, _unchanged_why = unchanged_bytes_set()
    if _unchanged is None:
        print("  docx bytes : no usable changed-list (%s)" % _unchanged_why)
        print("               a rise is judged as a regression, as before")
    else:
        print("  docx bytes : %d of %d .docx unchanged in this build (%s)"
              % (len(cur) - len(_unchanged & set(cur)) if cur else 0, len(cur) or 0, _unchanged_why))
    _DEBT_N = len(_frozen) or len(debt_head)
    for d in set(base) | set(prev):
        c = cur.get(d)
        if d in refused_pc and c is not None:
            continue   # judged on Google: Google refuses this document entirely
        b, pv = base.get(d), prev.get(d)
        if c is None:
            if d in exempt:
                print("  docx: EXEMPT  %-38s no score in the table, and EXEMPT.json says it"
                      % d[:38])
                print("        cannot be measured - not a missing measurement")
                continue
            worse.append((d, b, None, "MISSING from the current table"))
            continue
        if d in _just:
            continue
        if pv is not None and c > pv + 1e-9:
            if _skip_tables:
                print("  docx: RE-SEAT %-38s %.2f -> %.2f vs the last commit (renderer boundary)"
                      % (d[:38], pv, c))
                continue
            if _unchanged is not None and d not in _unchanged:
                print("  docx: UNCHANGED-BYTES %-26s %.2f -> %.2f vs the last commit"
                      % (d[:26], pv, c))
                print("        this build's .docx for it is byte-identical to HEAD's, so this"
                      " change cannot have caused the movement - the instrument moved it.")
                continue
            worse.append((d, pv, c, "share@5 up %.2f -> %.2f vs the last commit" % (pv, c)))
        elif b is not None and c > b + 1e-9 and d not in debt_head:
            if _skip_tables:
                print("  docx: RE-SEAT %-38s %.2f -> %.2f vs the 15 Nov baseline (renderer boundary)"
                      % (d[:38], b, c))
                continue
            if _unchanged is not None and d not in _unchanged:
                print("  docx: UNCHANGED-BYTES %-26s %.2f -> %.2f vs the 15 Nov baseline"
                      % (d[:26], b, c))
                print("        this build's .docx for it is byte-identical to HEAD's, so this"
                      " change cannot have caused the movement - the instrument moved it.")
                continue
            worse.append((d, b, c, "share@5 up %.2f -> %.2f vs the 15 Nov baseline" % (b, c)))
    for d in _newly_refused:
        _pp, _ww = refused_pc[d]
        worse.append((d, prev.get(d), None,
                      "Google now renders it at %s pages where the source has %s - refused, so "
                      "there is no page the reader can open" % (_pp, _ww)))

    # A LIBREOFFICE REGRESSION IS ALLOWED WHEN GOOGLE IMPROVED ON THE SAME DOCUMENT.
    # The user opens Google; a border can never be pixel-identical to the drawing LibreOffice
    # draws, so this class is always a LibreOffice regression - see google_failed_committed.
    g_before = google_failed_committed()
    g_after = google_failed_now()

    # A REGRESSION NEEDS A BASELINE THAT DESCRIBES THESE BYTES.
    #
    # `g_before` is HEAD's store. A row there whose verdict was taken on a `word/document.xml` this
    # build does not emit is not a "before" - it is a measurement of a document nobody has. Comparing
    # against it makes a CORRECTION read as a regression. Measured 20 Dec:
    # `table-across-page-break-repeated-header` carried docxml 20c50434 in HEAD, which NO engine in
    # the repository emits, while the tree emits d677f6a8; re-rendering it honestly moved 2 -> 3
    # failing and the gate refused the store that had just become true. The rule being protected -
    # "no document gets worse" - is about a document, and a document whose only prior number was
    # wrong cannot get worse; it can only be measured. So a stale row leaves `g_before`, and every
    # one of them is named below, so nothing is dropped silently.
    #
    # THIS IS NOT A LOOSENING. A row measured on THESE bytes is still vetoed per document, and the
    # stale row's new number is still written, still reported and still counts towards the pending
    # list - it simply has no "before" to be worse than.
    # TWO ROWS WERE CALLED THE SAME THING BY THIS LOOP AND THEY ARE NOT THE SAME ROW.
    #
    # A row is in HEAD_STALE because its stored verdict names a `word/document.xml` this build does
    # not emit. That happens in two ways, and only one of them leaves the row with no `before`:
    #
    #   (1) the stored verdict was taken on the bytes HEAD's engine emitted, and THIS change moved
    #       them. HEAD's record IS the before, and this is the before/after comparison the gate
    #       exists to make. The row was being dropped anyway, and with it the clause below -
    #       "a LibreOffice regression is ALLOWED when Google improved on the same document"
    #       (OWNERSHIP 4t) - which needs `d in g_before` to fire at all. So for exactly the
    #       documents a change alters, the rule the gate states could never be applied: measured
    #       29 Dec, attempt 60 cleared 410/413/414 in Google and their LibreOffice share@5 rose,
    #       and the gate could not read the Google gain it had itself measured.
    #   (2) the stored verdict was taken on bytes no engine emitted (the 20 Dec
    #       table-across-page-break-repeated-header row: docxml 20c50434 in HEAD, emitted by
    #       nothing). That row has no `before` and still leaves `g_before`.
    #
    # HEAD's own manifest, benchmarks/DOCX-HASHES.json, is what separates them: it is the
    # last landed build's output. A stored row whose docxml equals the manifest entry was measured
    # on HEAD's bytes; one that does not was not.
    #
    # NOT A LOOSENING. Keeping a (1) row in `g_before` turns ON clauses that were blind to it:
    # `_gbad_all` now sees a moved document that fails MORE Google checks (previously invisible),
    # and `_net` now counts its gain. The LibreOffice allowance that follows only fires when the
    # same document's Google failing count FELL. Every row in (2) behaves exactly as before.
    _manifest = _head_manifest_docxml()
    for _d in sorted(HEAD_STALE):
        _e, _h = HEAD_STALE[_d]
        if _manifest.get(_d) and _manifest.get(_d) == HEAD_STALE_DOCXML.get(_d):
            print('  docx: BASELINE    %-34s HEAD verdict is on document.xml %s, the bytes HEAD\'s own'
                  % (_d[:34], _h or "?"))
            print('        build emitted - this change moved them, so HEAD is the before, and the'
                  ' LibreOffice allowance below can be evaluated for it')
            continue
        print('  docx: NO BASELINE %-34s HEAD verdict is on engine %s / document.xml %s, which this'
              % (_d[:34], _e, _h or "?"))
        print('        build does not emit - the new number is the first true one, not a regression')
        g_before.pop(_d, None)
        # THE DISPLACEMENT HALF OF THE SAME STALE ROW, AND IT WAS LEFT BEHIND.
        #
        # `g_before` and `HEAD_DISP` are two views of ONE committed row: the failing-check count and
        # the displacement numbers out of the same JSON. The paragraph above drops the row from
        # `g_before` because a verdict taken on bytes no build emits is not a "before" - but
        # `HEAD_DISP` kept it, and `displacement_worse()` then read a baseline this very loop had
        # just declared invalid.
        #
        # Measured 22 Dec 2026, and it is the exact defect the paragraph above was written to fix,
        # one field over. `table-across-page-break-repeated-header` is the only HEAD_STALE row. Its
        # committed verdict is 3 failing checks, the tree emits a document.xml that verdict was not
        # taken on, and re-measuring honestly moved it to 2 failing - a GAIN. Because `g_before`
        # no longer held it, `displacement_worse()` found `_cf is None`, could not see the gain, and
        # refused the commit on `runs out 451 -> 465`. The measured document gained a check and the
        # gate called it a fidelity loss. The 22 Dec run could not commit the last document of the
        # corpus through the gate at all.
        #
        # NOT A LOOSENING: only a row that already left `g_before` leaves `HEAD_DISP`, so nothing
        # measured on THESE bytes is excused. A stale row still gets its new number written,
        # reported, and counted against the pending list; it still cannot be judged worse than a
        # number nobody ever measured.
        HEAD_DISP.pop(_d, None)

    # A GOOGLE LEG THAT CANNOT SEE THE CHANGE MUST SAY SO, NOT PASS.
    #
    # Measured 30 Nov 20:02: the guarded row-border patch was built, converted 214/214, and measured on
    # 209 documents in Google. `regress.py --check` PASSED - "no document got worse" - while the Google
    # store showed 30 new failing check-instances (01_page_count 0 -> 5, 55_orientation_mix 0 -> 5,
    # 32_stroke_lines 4 -> 9). Two documents went clean and thirty failures arrived.
    #
    # The mechanism was not broken. g_before reads HEAD and g_after reads the working tree, and both were
    # right. What was wrong was the order: the fresh results had not been written into
    # benchmarks/gverify/ when --check ran, so g_after still described the engine before the change and
    # the comparison was between a thing and itself. Zero regressions is the correct answer to that
    # question, and a useless one.
    #
    # The gate cannot force the order. It can refuse to be silent about it: if no Google result in the
    # working tree carries the engine the tree holds, the Google leg has not seen this change, and
    # a PASS from it covers the LibreOffice leg only.
    #
    # THE KEY IS THE FINGERPRINT, NOT THE MTIME. It was the mtime of the newest `.java`, and that
    # raises a false alarm on a tree that changed nothing: measured 11 Dec 07:45, the fixer edited
    # `DocxWriter.java` for an arm and reverted it, so the source hash was back to `689aeca8027c0078`
    # and all 244 Google records carried that exact fingerprint - and the gate still printed
    # "BLIND - no Google result is newer than the engine source (newest result 0.4 h older than the
    # newest .java)", because a reverted file keeps its new mtime. A blind leg that is only pretending
    # to be blind is the same defect as a PASS that did not look, one turn further round: it teaches a
    # run to re-measure 244 documents in Google for nothing. The records already say which engine
    # measured them - `_write` stamps `engine` on every one - so ask them, exactly as the LibreOffice
    # leg below was corrected to do on 08 Dec.
    try:
        _gvdir = os.path.join(ROOT, "benchmarks", "gverify")
        _gfp = engine_fingerprint("docx")
        _gon, _goff = 0, 0
        for _f in os.listdir(_gvdir):
            if not _f.endswith(".json"):
                continue
            try:
                _rec = json.load(open(os.path.join(_gvdir, _f), encoding="utf-8"))
            except Exception:
                _rec = {}
            if _verdict_on_this_build(_f[:-5], _rec):
                _gon += 1
            else:
                _goff += 1
        if _goff and not _gon:
            # The mtime is still worth printing as a hint, because it says how long ago the last
            # Google pass was; it is no longer what decides.
            _newest_gv = max((os.path.getmtime(os.path.join(_gvdir, f))
                              for f in os.listdir(_gvdir) if f.endswith(".json")), default=0)
            _newest_engine = 0
            for _dp, _dn, _fn in os.walk(os.path.join(ROOT, "app", "src", "main", "java")):
                for _f in _fn:
                    if _f.endswith(".java"):
                        _newest_engine = max(_newest_engine,
                                             os.path.getmtime(os.path.join(_dp, _f)))
            _hrs = max(0.0, (_newest_engine - _newest_gv) / 3600.0)
            print("  google-leg : BLIND - no Google result carries the engine in the tree")
            print("               (%d rows on other engines or with no stamp; the newest is "
                  "%.1f h older than the newest .java)" % (_goff, _hrs))
            print("               A PASS here covers the LibreOffice leg only. Collect the Google")
            print("               results into benchmarks/gverify/ and re-run before believing it.")
        elif _goff:
            print("  google-leg : %d of %d results carry the engine in the tree, %d do not"
                  % (_gon, _gon + _goff, _goff))
        elif _gon:
            print("  google-leg : all %d results carry the engine in the tree" % _gon)
    except Exception:
        pass
    # THE LIBREOFFICE LEG HAS THE SAME HOLE, AND IT IS WIDER.
    #
    # The Google check above asks whether any result is newer than the engine source. The LibreOffice
    # store answers a better question - it stamps every row with the engine that measured it - so it
    # can say exactly how much of the table the tree's engine actually produced.
    #
    # Measured 03 Dec: benchmarks/gverify-lo/ held 147 rows on 2d7332b4, 65 on e2e92d44 and 2 on
    # a05b20eb, while the engine in the tree was 6c932780 - so no row at all carried it, and
    # RANKING.csv, which the docx ratchet reads, described an engine the tree does not contain. The
    # fixer's 70611ba re-measured 17 rows and said so truthfully; those 17 were part of 149 stale.
    #
    # A warning and not a refusal, for the same reason as the Google one: the gate cannot force the
    # order a run measures in, and refusing would block every commit until a 149-document restamp
    # finished. It can refuse to be silent.
    try:
        _lodir = os.path.join(ROOT, "benchmarks", "gverify-lo")
        # THE LIBREOFFICE RECORDS CARRY A .DOCX FINGERPRINT, SO THE CHECK MUST ASK FOR ONE.
        #
        # engine_fingerprint() with no argument hashes EVERY .java in the engine directory, docx and
        # txt together, and returns a value no LibreOffice record can ever hold - those records are
        # written with the docx-only fingerprint, because a soffice render is a .docx render.
        # Measured 08 Dec: the bare call returned 7fd7ead1edd4e1ce while engine_fingerprint("docx")
        # returned 8f71d2d3e9039904, so _e == _fp was false for all 244 rows and the gate printed
        # "lo-leg: BLIND - no LibreOffice result carries the engine in the tree" on a corpus that
        # had just been re-measured on exactly that engine.
        _fp = engine_fingerprint("docx")
        _on, _off = 0, 0
        for _f in os.listdir(_lodir):
            if not _f.endswith(".json"):
                continue
            try:
                _rec = json.load(open(os.path.join(_lodir, _f), encoding="utf-8"))
            except Exception:
                _rec = {}
            if _verdict_on_this_build(_f[:-5], _rec):
                _on += 1
            else:
                _off += 1
        if _off and not _on:
            print("  lo-leg     : BLIND - no LibreOffice result carries the engine in the tree")
            print("               (%d rows on other engines; RANKING.csv may describe an engine this "
                  "tree does not contain)" % _off)
        elif _off:
            print("  lo-leg     : %d of %d results carry the engine in the tree, %d do not"
                  % (_on, _on + _off, _off))
    except Exception:
        pass
    _kept, _allowed = [], []
    for _it in worse:
        _d, _b, _c = _it[0], _it[1], _it[2]
        if _c is None or _d not in g_after or _d not in g_before:
            _kept.append(_it); continue
        if g_after[_d] < g_before[_d]:
            _allowed.append((_d, _b, _c, g_before[_d], g_after[_d]))
        else:
            _kept.append(_it)
    for _d, _b, _c, _gb, _ga in _allowed:
        _cls = "  REFUSED-CLASS" if (_gb >= refused_fails() > _ga) else ""
        print('  docx: ALLOWED  %-38s %.2f -> %.2f in LibreOffice, Google %d -> %d failing%s'
              % (_d[:38], _b if _b is not None else 0, _c, _gb, _ga, _cls))
    if _allowed:
        print('  docx: %d LibreOffice regression(s) allowed - Google improved on the same' % len(_allowed))
        print('        document, and Google is the renderer the user opens.')
    # A GOOGLE REGRESSION IS THE ONE THAT MATTERS, AND IT WAS INVISIBLE HERE.
    #
    # g_before/g_after above is used only to ALLOW a LibreOffice regression when Google improved on
    # the same document. Nothing refused the opposite: an engine change that takes a document from
    # 42/42 in Google to 39/42. Found on 21 Nov - 310_court_judgment went 42/42 to 39/42
    # (43_within_10pt_x, 47_margins, 60_text_column_right_edge) on engine 462353f, the run's report
    # said 'Regressions: none', and the gate passed - because the ratchet measures LibreOffice share
    # and the user does not open LibreOffice.
    #
    # The user's rule: Google is the authority. A document that fails MORE of Google's 42 checks than
    # it did in the committed results is a regression, whatever LibreOffice says.
    # A COUPLED FIX CANNOT LAND UNDER AN UNCONDITIONAL PER-DOCUMENT VETO.
    #
    # 18_displacement is 103 documents in Google, and its fix makes mobile-bill and
    # insurance-policy-schedule lose content - measured at +0.70 pt/row on w:trHeight hRule=atLeast,
    # factor 0.9634. Under "no document may regress" that fix is unbannable, so 103 documents stay
    # broken to protect 2. The rule as written guarantees zero progress on every coupled defect.
    #
    # The exception is opt-in, named and bounded - not a loosening:
    #   P2W_ACCEPT_WORSE='mobile-bill,insurance-policy-schedule' regress.py --check
    # and it is granted ONLY if the corpus is a net improvement in Google, so a change that just
    # breaks things is still refused. Everything not named is still vetoed per document.
    _accept = {s.strip() for s in (os.environ.get('P2W_ACCEPT_WORSE') or '').split(',') if s.strip()}
    _gbad_all = [(d, g_before[d], g_after[d]) for d in sorted(g_after)
                  if d in g_before and g_after[d] > g_before[d]]
    _gbad, _accepted = [], []
    for _it in _gbad_all:
        (_accepted if _it[0] in _accept else _gbad).append(_it)
    _net = sum(max(0, g_before[d] - g_after[d]) for d in g_after if d in g_before)
    if _accepted and _net <= sum(b - a for _d, a, b in _accepted):
        _gbad = _gbad_all
        _accepted = []
    elif _accepted:
        for _d, _a, _b in _accepted:
            print('  docx: ACCEPTED %-38s Google %d -> %d failing, net corpus -%d'
                  % (_d[:38], _a, _b, _net))
    if _gbad:
        _lines = ['%d document(s) fail MORE of Google\'s 42 checks than the committed results:' % len(_gbad)]
        for _d, _b, _a in _gbad[:10]:
            _lines.append('  %s  %d -> %d failing' % (_d, _b, _a))
        _lines.append('Google is the renderer the user opens. LibreOffice agreeing is not a defence.')
        return _kept, chr(10).join(_lines)
    # A DOCUMENT WHOSE BYTES MOVED LOST A GOOGLE CHECK AND THE COUNT CLAUSE ABOVE COULD NOT SEE IT.
    #
    # Measured 26 Dec 2026: the encoding attempt 3 arm moved Prakashan_Print_Fidelity_Handbook's
    # word/document.xml and the document lost 13_text_colours in Google - while its failing COUNT
    # went 29 -> 28, because it gained another check in the same arm. The row is in HEAD_STALE, so
    # the loop above pops it out of g_before and `_gbad_all` (which reads `d in g_before`) never
    # looks at it. A count is not a check name: a swap of one check for another is invisible to it.
    #
    # This is the SAME comparison the clause above makes, made on the field that clause cannot read:
    # the NAME SET, for the rows it cannot reach. Both records must carry the same checks_stamp -
    # two check codes name the same defect differently, and a re-score in which no document got
    # worse must not read as a loss. A row with no name record on either side is named and skipped,
    # never silently dropped.
    # THE SCOPE IS EVERY DOCUMENT, NOT ONLY THE ONES WHOSE BYTES MOVED.
    #
    # Measured 27 Dec 2026 (fixer slot 06:17 IST): the 27DEC tablechecks page-reader correction
    # (tools/p2w-bench/tablechecks.py) changes exactly two verdicts on one document -
    # 75_merged_header_cell_three_columns 65_table_span_down (1,1,False)->(1,0,True) and
    # 66_table_cell_width (1,0,True)->(1,1,False) - and moves no .docx byte. Its failed set swaps
    # 64,65 -> 64,66 at the same 43/47, so the count clause reads 43 -> 43 and is silent; and
    # because this loop ran over HEAD_STALE only, and a document whose word/document.xml did not
    # move is not in HEAD_STALE, the name clause was silent too. A check that passed became a
    # check that failed and the gate would print PASS.
    #
    # A check name that was passing and now fails is a document getting worse whatever moved its
    # bytes - a check-side change moves no byte at all. So the loop is every document present on
    # both sides; the checks_stamp guard inside it is what keeps a re-score under a different
    # check code from reading as a loss.
    _stale_names = []
    for _d in sorted(set(HEAD_FAILED_NAMES) & set(NOW_FAILED_NAMES)):
        _old = HEAD_FAILED_NAMES.get(_d)
        _new = NOW_FAILED_NAMES.get(_d)
        if _old is None or _new is None:
            continue
        if _old[1] and _new[1] and _old[1] != _new[1]:
            print('  docx: not compared for lost check names: %-30s measured by check code %s,\n'
                  '        the tree is %s - two check codes do not name the same check'
                  % (_d[:30], _old[1][:16], _new[1][:16]))
            continue
        _added = sorted(_new[0] - _old[0])
        if _added:
            _stale_names.append((_d, _added))
    if _stale_names:
        _lines = ['%d document(s) newly fail Google check(s) the committed verdict passed:'
                  % len(_stale_names)]
        for _d, _names in _stale_names[:10]:
            _lines.append('  %s  newly fails %s' % (_d, ', '.join(_names)))
        _lines.append('A check name is not a count: the check-count clause above cannot see a'
                      ' document that swaps one failing check for another, and it is blind to a'
                      ' document whose bytes did not move at all - a check-side change moves no'
                      ' byte. A document whose word/document.xml moved is still the case a'
                      ' before/after comparison is FOR.')
        return _kept, chr(10).join(_lines)
    # A DISPLACEMENT COMPARISON ACROSS TWO CHECK CODES IS NOT A COMPARISON. Say so, and name the
    # documents, so the skip is evidence a reader can act on rather than a detector going quiet.
    if CROSS_STAMP_DISP:
        print('  docx: %d committed row(s) not compared for displacement - measured by a check code'
              ' that is not the one in the tree' % len(CROSS_STAMP_DISP))
        for _d, _st in CROSS_STAMP_DISP[:6]:
            print('        %-38s %s' % (_d[:38], _st))
        if len(CROSS_STAMP_DISP) > 6:
            print('        ... and %d more' % (len(CROSS_STAMP_DISP) - 6))
    # THE DISPLACEMENT MOVEMENT NO CHECK COUNT CAN SEE - see displacement_worse().
    _dbad = displacement_worse(g_before, g_after, accept=_accept)
    if _dbad:
        _lines = ['%d document(s) lose Google fidelity without gaining a check: more runs outside'
                  ' the 4-run displacement budget than the committed results had' % len(_dbad)]
        for _d, _b, _a in _dbad[:10]:
            _lines.append('  %s  runs out %d -> %d, worst %.2f -> %.2f pt'
                          % (_d, _b[0], _a[0], _b[1], _a[1]))
        _lines.append('18_displacement passes only when EVERY run is inside the budget, so a'
                      ' document already failing it can lose a great deal and keep its count.')
        _lines.append('A fidelity cost that buys a check is allowed; one that buys nothing is not.')
        return _kept, chr(10).join(_lines)
    # A DOCUMENT THIS COMMIT MOVED AND NOBODY RE-MEASURED IS NOT A PASS, IT IS A BLIND SPOT.
    #
    # Measured 21 Dec (FINDINGS/21DEC-THE-ROWGAP-ARM-WORSENS-25-DOCUMENTS-AND-THE-GATE-PASSED-IT-21DEC-relay.md):
    # the rowgap post-pass was switched on, 61 of 244 documents moved, 25 got worse on the
    # LibreOffice leg - and this gate printed PASS. Every clause above is a comparison of two
    # numbers, and for a document whose bytes moved and was not re-measured both numbers are the
    # SAME number, so every clause is silent by construction. The gate was not lying; it was
    # answering a narrower question than the verdict it printed.
    #
    # The fix is not to re-measure here - that costs 90 s a document and this gate runs in a
    # pre-commit hook - it is to stop printing a verdict the gate has not earned. A document whose
    # `word/document.xml` this build moved, and whose stored verdict names a different
    # `word/document.xml`, has no measurement. The commit is refused, and the documents are named,
    # so the run measures them (or reverts the change) instead of reading PASS.
    #
    # WHY THIS IS NOT A LOOSENING AND NOT A WEDGE. It fires only when the working tree differs from
    # HEAD in something the conversion READS (see BUILD_INPUTS) - i.e. only for a commit that could
    # have moved the bytes. A pod that has just cloned HEAD and built it has not changed a build
    # input, so a rebuild that leaves one document with different bytes (measured today:
    # Prakashan_Print_Fidelity_Handbook) is named by the NO BASELINE line above and does not stop
    # the commit; that row's staleness predates this tree.
    if build_inputs_moved():
        _mv = moved_vs_head()
        _blind = moved_unmeasured(_mv) if _mv else []
        if _blind:
            _lines = ['%d document(s) have NO measurement of the bytes this change produces:'
                      % len(_blind)]
            for _d, _why in _blind[:12]:
                _lines.append('  %s  %s' % (_d, _why))
            if len(_blind) > 12:
                _lines.append('  ... and %d more' % (len(_blind) - 12))
            _lines.append('The LibreOffice table clauses above compare RANKING.csv with HEAD\'s'
                          ' RANKING.csv, and a build does not rewrite RANKING.csv, so for these'
                          ' documents they compared the store with itself. Measure them'
                          ' (`gverify.py --lo <name>` for the LibreOffice leg, a Google render for'
                          ' the primary one) or revert the change. Do not read this as a'
                          ' regression: it is the gate saying it has no number.')
            return _kept, chr(10).join(_lines)
    worse = _kept
    return worse, ""


def txt_regressions():
    cur, base = read_txt(TXT), read_txt(TXT_BASE)
    if not base:
        return [], "no baseline table"
    worse = []
    for d, b in base.items():
        c = cur.get(d)
        if c is None:
            worse.append((d, sorted(b), None, "MISSING from the current table"))
        elif c - b:
            worse.append((d, sorted(b), sorted(c), "new failing: %s" % ", ".join(sorted(c - b))))
    return worse, ""


def load_stamp():
    try:
        return json.load(open(STAMP, encoding="utf-8"))
    except Exception:
        return {}


def _newer_than_engine(relpath, fmt=None):
    """True when `relpath` was committed after the last change to the engine sources IT depends on.

    THE WHOLE ENGINE DIRECTORY IS THE WRONG REFERENCE FOR A FORMAT-SPECIFIC TABLE. Measured 08 Dec:
    a change to DocxWriter.java alone moved this timestamp, so `--stamp` refused RANKING-TXT.csv
    with "older than the last engine change" for a .txt table the change could not touch - the .txt
    writer was byte-identical and its table had been measured one second after it last moved.

    `fmt` narrows the reference to the sources that format actually reads, using the same exclude
    sets the fingerprint uses, so the two instruments agree about what "the engine" means.
    """
    def _t(p):
        r = sh("git log -1 --format=%%ct -- %s" % p, timeout=30)
        try:
            return int((r.stdout or "").strip() or 0)
        except Exception:
            return 0
    eng = _t("app/src/main/java/com/kavopdf/app/engine/")
    _names = []
    if fmt in ("docx", "txt"):
        _ex = DOCX_EXCLUDES if fmt == "docx" else TXT_EXCLUDES
        try:
            _names = sorted(n for n in os.listdir(ENGINE_DIR)
                            if n.endswith(".java") and n not in _ex)
        except Exception:
            _names = []
        _times = [t for t in (_t("app/src/main/java/com/kavopdf/app/engine/" + n) for n in _names) if t]
        if _times:
            eng = max(_times)
    # AN UNCOMMITTED ENGINE CHANGE IS IN NO COMMIT, SO THE COMMIT TIME CANNOT SPEAK ABOUT IT.
    #
    # Measured 30 Dec 2026: a08bc71f1 edited PdfToWord.java (the docx engine) and ran
    # `regress.py --stamp --only docx`. `git log -1 -- PdfToWord.java` still named 0418e9386,
    # the same commit that last touched benchmarks/RANKING.csv, so `tbl >= eng` was True and the
    # stamp wrote the NEW fingerprint over a table measured on the PREVIOUS engine. The next run
    # could not claim the slot at all: regress.py --check refused every commit on main
    # ("table measured on 6766bc0114fdab3b, the tree is 5ff76e96bfc1f1db") until the whole
    # corpus was re-measured - this function said "the table is newer than the engine" for an
    # engine that had never been committed.
    #
    # A modified, staged or untracked engine source is evidence that the engine the table was
    # measured on is not the engine in the tree. The only proof for a dirty engine is
    # STATE.json - a completed measurement of THIS tree (_measured_on_this_tree()), which is
    # exactly the path stamp() already accepts.
    try:
        _paths = ["app/src/main/java/com/kavopdf/app/engine/" + n for n in _names] or [
            "app/src/main/java/com/kavopdf/app/engine/"]
        _st = sh("git status --porcelain -- %s" % " ".join(_paths), timeout=30)
        if _st is not None and (_st.stdout or "").strip():
            return False
    except Exception:
        pass
    tbl = _t(relpath)
    return bool(eng and tbl and tbl >= eng)


def _measured_on_this_tree():
    """True when benchmarks/STATE.json records a COMPLETED measurement of the tree as it is now.

    THE STAMP HAD NO WAY TO ACCEPT A MEASUREMENT MADE BEFORE ITS OWN COMMIT, AND THAT IS A DEADLOCK.
    stamp() refuses unless the table was committed after the engine, and the pre-commit hook refuses
    that commit until the stamp matches the tree. So an engine change measured in the working tree
    could never be committed at all: measured 23 Nov, 212/212 scored, 0 documents worse, and the
    hook still said "REFUSED - this commit would land a regression or an unmeasured engine".
    Two rules that cannot both be satisfied, which is the shape of "measured, fix not landed" in the
    ledger for two runs running.

    The evidence this accepts is the one gate.py writes and nothing else writes: a STATE.json whose
    measurement layer is complete and whose `engine` is the CURRENT tree's identity (head + the sha1
    of the engine diff, the same formula gate.py uses). Touching a file cannot produce it; only a run
    that measured the corpus on this exact source can.
    """
    try:
        st = json.load(open(os.path.join(ROOT, "benchmarks", "STATE.json"), encoding="utf-8"))
    except Exception:
        return None
    if not ((st.get("layers") or {}).get("measurement") or {}).get("complete"):
        return None
    try:
        h = (sh("git log -1 --format=%h -- app/src/main/java/com/kavopdf/app/engine/",
                timeout=30).stdout or "").strip()
        d = (sh("{ git diff -- app/src/main/java/com/kavopdf/app/engine/; "
                "git diff --cached -- app/src/main/java/com/kavopdf/app/engine/; } | sha1sum",
                timeout=60).stdout or "").split()
        d = d[0] if d else ""
        if d and d != "da39a3ee5e6b4b0d3255bfef95601890afd80709":
            live = "%s+%s" % (h, d[:10])
        else:
            live = h
    except Exception:
        return None
    if live and st.get("engine") == live:
        return "%s, %s document(s) scored" % (live, ((st["layers"]["measurement"]).get("of")))
    return None


def _txt_measured_on_this_tree():
    """The .txt half's copy of _measured_on_this_tree(): STATE-TXT.json, written by --apply.

    THE .TXT GATE WAS UNSATISFIABLE FOR ANY ENGINE CHANGE THAT MOVED NO VERDICT.
    `stamp()` accepts a .txt table only when RANKING-TXT.csv was COMMITTED after the last engine
    change, and that is a proxy for "measured after". When an engine change re-converts the corpus
    and the re-score produces the SAME verdicts, the table's bytes do not change, so its last commit
    stays the old one and no amount of measuring can satisfy the rule. Measured 05 Dec, this run:
    all 244 documents re-converted on the tree's engine (ef0f3dc7d378f4bb) and re-scored in 36 s,
    `--report` said "244 scored | 244 unchanged", `--apply` wrote a byte-identical RANKING-TXT.csv -
    and `regress.py --stamp --only txt` still refused with "RANKING-TXT.csv is older than the last
    engine change", leaving every commit in the tree refused by the hook. The measurement existed;
    the gate had no way to see it.

    The docx half already accepts this shape of evidence: a STATE.json whose measurement layer is
    complete and whose `engine` is the live fingerprint. The .txt half writes exactly that record,
    STATE-TXT.json, and restamp_txt.py's `_stamp_engine()` computes the id from the engine sources
    (not from a commit), so it cannot be produced by touching a file. Reading it here is the same
    rule, not a weaker one.
    """
    try:
        st = json.load(open(os.path.join(HERE, "txt", "STATE-TXT.json"), encoding="utf-8"))
    except Exception:
        return None
    eng = (st.get("engine") or "").strip()
    scored = st.get("scored") or 0
    if eng and eng == engine_fingerprint("txt") and scored:
        return "%s, %s document(s) scored" % (eng, scored)
    return None


def stamp(scope):
    """Stamp the formats this change can move - but only if a table was measured on this engine.

    A STAMP IS A CLAIM THAT SOMETHING WAS MEASURED. This wrote the live fingerprint into the stamp
    file unconditionally, so a commit that changed the engine and ran --stamp in the same breath
    made the tables claim they had been measured on code that had never been run. Measured 23 Nov:
    commit 5beb8b9d changed DocxWriter.java by 89 lines AND rewrote this stamp file in the same
    commit, while benchmarks/RANKING.csv was still the one committed four hours earlier. After that
    measure_gate printed "engine docx 4a607e4b793fb348, tree 4a607e4b793fb348 - READY" and
    regress.py printed "the table matches this engine", and neither was true.

    So the stamp now refuses unless the table for that format was committed after the engine it
    claims to describe. Re-measure, then stamp. --allow-engine-change does not bypass this: it
    exists for a deliberate unproven change, not for claiming a measurement that never happened.
    """
    fp = engine_fingerprint()
    rec = load_stamp()
    if not isinstance(rec, dict):
        rec = {}
    rec.pop("engine", None)
    # A measurement made in the working tree, before the commit that carries it, is evidence too -
    # see _measured_on_this_tree(). Without this the stamp and the pre-commit hook deadlock.
    _ev = _measured_on_this_tree()
    _refused = []
    for f in scope:
        _tbl = "benchmarks/RANKING.csv" if f == "docx" else "tools/p2w-bench/txt/RANKING-TXT.csv"
        # EACH FORMAT'S OWN RECORD. The docx half's evidence is STATE.json; the .txt half's is
        # STATE-TXT.json, written by restamp_txt.py --apply. Reading STATE.json for a .txt stamp was
        # the wrong question: STATE.json is the .docx measurement, so it could never say a .txt table
        # had been measured, and a .txt-only engine change had no evidence path at all.
        _ev_f = _ev if f == "docx" else _txt_measured_on_this_tree()
        if not _newer_than_engine(_tbl, f):
            if _ev_f:
                print("  %s: %s is not committed after the engine, but %s records a "
                      "completed measurement of this exact tree (%s)"
                      % (f, _tbl, "STATE.json" if f == "docx" else "STATE-TXT.json", _ev_f))
            else:
                _refused.append((f, _tbl))
    # A STAMP MAY RECORD A NEW ENGINE. IT MAY NOT RECORD A NEW DEBT.
    #
    # This is the step the hole went through. `--stamp` wrote the live fingerprint into the stamp
    # file, the stamp file went into the same commit as the worse table, and from then on the gate
    # compared that table with itself. The stamp is the instrument that re-bases what the tables
    # claim; it must not be able to re-base the debt at the same time, so it asks the same
    # question --check asks, and refuses on the same terms.
    _gbase = commit_base()
    if debt_ratchet(_gbase, quiet=True):
        print("REFUSED to stamp: the table this stamp would certify moves the debt ratchet, and")
        print("nothing in this commit justifies it. A stamp records which engine made a table -")
        print("it is not permission for the table to be worse than the frozen level.")
        print("Either pay the debt down, or name each document that joins it in %s"
              % _rel(JUSTIFY))
        print("with the reason and freeze the level with --freeze-debt, in this same commit.")
        return 2

    if _refused:
        print("REFUSED to stamp: a stamp says a table was measured on this engine, and it was not.")
        for f, t in _refused:
            print("  %s: %s is older than the last engine change" % (f, t))
        print("Re-measure the corpus on this engine, then stamp. Stamping without measuring makes")
        print("measure_gate print READY and regress.py print \"the table matches this engine\" for a")
        print("table measured on code that no longer exists - which is what happened on 23 Nov.")
        return 2
    for f in scope:
        rec[f] = engine_fingerprint(f)
    os.makedirs(os.path.dirname(STAMP), exist_ok=True)
    json.dump(rec, open(STAMP, "w", encoding="utf-8"), indent=1)
    print("  stamped %s to engine %s" % (", ".join(sorted(scope)), fp))
    return 0


def freeze_debt():
    """Write DEBT-SNAPSHOT.json from the table, and only where the ratchet already allows it.

    NOT AN OVERRIDE. It cannot raise the frozen level of any document whose justification is not in
    this commit - debt_problems() refuses first, and the write happens after. It exists because a
    snapshot that never moves down is a ratchet with a slack rope: a document that improves from
    27.89 to 0.50 would keep the right to drift back to 27.89, which is the exact failure
    previous_table() was written to stop. Downward it is free; upward it is the justification, or
    nothing.
    """
    gbase = commit_base()
    has_now, _frozen = load_debt_snapshot(None)
    # THE FIRST SEED HAS NOTHING TO RATCHET AGAINST, so it is written and said out loud. It cannot
    # be reached twice: a commit that removes the file is refused by debt_ratchet(), so "delete it
    # and re-seed it worse" needs a deletion to land first, and that is the refusal.
    problems, seeded = ([], True) if not has_now else debt_problems(gbase)
    bad = [p for p in problems if not p[4]]
    if bad:
        print("REFUSED to freeze: %d document(s) would move the debt without a justification in "
              "this commit" % len(bad))
        for d, b, c, kind, _j in bad[:12]:
            print("    %-40s %-8s %s -> %s" % (d[:40], kind,
                                               "-" if b is None else "%.2f" % b, "%.2f" % c))
        print("Name them in %s first, in the same commit, then freeze." % _rel(JUSTIFY))
        return 2
    cur, rbase = read_rank(RANK), read_rank(RANK_BASE)
    just = justified_docs(gbase)
    # A RE-SEAT ONTO A NEW RENDERER ADOPTS THE LEVELS MEASURED ON IT. Without this the freeze kept
    # min(new, old) for every row the boundary moved, so the snapshot stayed on the old build's
    # numbers while the table moved to the new one - and those rows read DEEPENED for ever, which is
    # the same permanent refusal by a different route. Measured 10 Dec: 7 rows, after the first
    # freeze, still compared against the build they were no longer measured on.
    _reseat = renderer_reseat(gbase)
    old = _frozen if has_now else {}
    docs = {}
    for d, v in cur.items():
        in_debt = d in rbase and v > rbase[d] + 1e-9
        if not in_debt and d not in old:
            continue
        if not in_debt:
            continue                      # paid down: the row leaves the freeze
        # a justified raise may be adopted; anything else may only tighten
        docs[d] = (round(v, 2) if (d not in old or d in just or _reseat)
                   else min(round(v, 2), old[d]))
    for d, v in old.items():
        docs.setdefault(d, v)             # frozen, and not measurable right now: stays frozen
    rec = {
        "taken_at": time.strftime("%Y-%m-%d %H:%M", time.gmtime()),
        "baseline": _rel(RANK_BASE),
        "renderer": table_renderer(read_renderers(RANK)),
        "count": len(docs),
        "documents": dict(sorted(docs.items())),
    }
    tmp = DEBT + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(rec, f, indent=1, sort_keys=True)
        f.write("\n")
    os.replace(tmp, DEBT)
    print("  froze %d document(s) into %s" % (len(docs), _rel(DEBT)))
    if seeded:
        print("  SEEDED: the level was not frozen before this commit")
    return 0


def scope_of_change():
    """Which formats this change can move, derived by scope.py. Defaults to BOTH when unsure."""
    r = sh("python3 tools/p2w-bench/scope.py", timeout=120)
    if r is None or r.returncode != 0:
        return {"docx", "txt"}, "scope.py failed - assuming both"
    out = r.stdout
    if "BOTH formats" in out:
        return {"docx", "txt"}, "scope.py: both"
    if "nothing to check" in out:
        return set(), "scope.py: no engine change"
    return ({"txt"} if "txt" in out and "docx" not in out else
            {"docx"} if "docx" in out and "txt" not in out else {"docx", "txt"}), "scope.py: " + out.splitlines()[0].strip()


def check(allow_engine_change, only=None):
    fail = 0
    # THE BASE IS READ BEFORE ANYTHING WRITES TO THE TREE. See commit_base().
    gbase = commit_base()
    fp = engine_fingerprint()
    scope, why = scope_of_change()
    if only:
        scope = set(only)
        why = "forced by --only"
    print("  engine fingerprint : %s" % fp)
    print("  scope of the change: %s   (%s)" % (", ".join(sorted(scope)) or "nothing", why))

    need_docx = "docx" in scope
    need_txt = "txt" in scope

    st = load_stamp()
    if not allow_engine_change:
        # THE STAMP IS CHECKED FOR EVERY FORMAT, INCLUDING THE SKIPPED ONES.
        #
        # It used to run only inside `if not needed: continue`, so when scope.py said "no engine
        # change" BOTH formats were skipped and the stamp was never read - the commit passed having
        # verified neither the corpus nor the table's provenance. That is the one path by which a
        # commit could land without a full-corpus regression check, and it was reachable from a
        # tooling-only change, which is most commits.
        #
        # Skipping the measurement is only sound when the table IS the full-corpus measurement of
        # the engine in the tree. The stamp is what says so. If it does not match, the skip is not a
        # pass - it is an unmeasured table, and the run must measure before it commits.
        # EVERY FORMAT, WHETHER OR NOT IT IS BEING RE-MEASURED. A format that is not re-measured is
        # being passed on the strength of the table alone, so the table's stamp is the ONLY thing
        # standing between this commit and an unmeasured corpus. Checking it only for the formats
        # that are being measured checks it exactly where it is least needed.
        #
        # EXCEPT WHEN scope.py HAS PROVED THE FORMAT CANNOT MOVE, AND THAT EXCEPTION IS THE ONLY
        # WAY THE .TXT HALF COULD EVER LAND A COMMIT. engine_fingerprint() hashes every .java in
        # the engine, so a change to TxtWriter.java moves the hash the DOCX table was stamped
        # with - and this loop then refused the commit for an unmeasured docx change that scope.py
        # had just proved (method by method) cannot reach a docx byte. Measured 20 Nov: the
        # per-table-column .txt fix, 10 documents better and 0 worse, could not be committed at
        # all, and that is why 46 documents have failed the same .txt checks for a month.
        # The proof is scope.py's METHOD_FORMAT table; the format still gets its own table check
        # below (docx_regressions() runs unconditionally), so nothing is being waved through.
        # A change scope.py cannot attribute leaves scope EMPTY, and that stays strict: an
        # unproven change checks both stamps, exactly as before.
        strict = not scope
        for f in ("docx", "txt"):
            if not strict and f not in scope:
                print("  %s: out of scope - scope.py proved this change cannot move it" % f)
                continue
            was = st.get(f)
            fp = engine_fingerprint(f)
            if was is None:
                print("  UNSTAMPED (%s): the table does not say which engine made it, so" % f)
                print("             'no regressions' is a claim about nothing.")
                fail = 1
            elif was != fp:
                print("  ENGINE CHANGED (%s): table measured on %s, the tree is %s" % (f, was, fp))
                print("             An unmeasured change is not a pass. Re-measure, then --stamp.")
                fail = 1

    # THE TABLE IS CHECKED EVEN WHEN THE ENGINE DID NOT CHANGE.
    #
    # This read `docx_regressions() if need_docx else ([], "")`, so a run that did not touch the engine
    # skipped the check. Falsified 19 Nov: a document's share5 was changed from 0.00 to 99.00 and
    # committed, and the gate answered PASS with "docx: not re-measured - the tree is the engine the
    # table was measured on".
    #
    # The stamp says the table was MADE by this engine. It does not say the numbers in it are right,
    # and a baseline run re-measures every document and can write a worse table without touching a line
    # of engine code - a soffice failure, a truncated render, a bad read. Over two months that is the
    # difference between a ratchet and a table nobody is checking.
    #
    # Reading two CSVs costs milliseconds. It runs every time.
    d_bad, d_err = docx_regressions(gbase)
    if not need_docx:
        if d_bad:
            print("  docx: %d REGRESSION(S) in the table even though the engine did not change"
                  % len(d_bad))
            for d, b, c, why in d_bad[:10]:
                print("    %-44s %.2f -> %s   %s"
                      % (d[:44], b, "-" if c is None else "%.2f" % c, why))
            print("             The engine is unchanged, so the numbers should be too. Something")
            print("             re-measured and got worse - that is not a pass.")
            fail = 1
        print("  docx: not re-measured - the tree is the engine the table was measured on (%s)"
              % (st.get("docx") or "?"))
    elif d_err:
        print("  docx: %s - cannot check" % d_err)
        fail = 1
    elif d_bad:
        print("  docx: %d REGRESSION(S)" % len(d_bad))
        for d, b, c, why in d_bad[:10]:
            # b is None when the document is in the previous table but not in the 15 Nov
            # baseline - a document added since. The printer used to crash on it
            # ("must be real number, not NoneType") instead of naming the row, so a gate that
            # had found a regression reported a traceback and no reason.
            print("    %-44s %s -> %s   %s" % (d[:44],
                  "-" if b is None else "%.2f" % b,
                  "-" if c is None else "%.2f" % c, why))
        fail = 1
    else:
        _debt = _DEBT_N
        if _debt:
            print("  docx: no document got worse, and no new one joined the debt")
            print("  docx: %d document(s) are frozen in %s as worse than the 15 Nov"
                  % (_debt, _rel(DEBT)))
            print("        baseline - frozen, not forgiven: the table may pay that debt down,")
            print("        never up, and the freeze does not move when the table does")
        else:
            print("  docx: no document worse than baseline")

    # SAME HOLE AS THE .docx SIDE, found by the same falsification. A .txt whose failed_ids went from
    # '-' to 't13' was committed with no engine change and the gate answered PASS, because this read
    # `txt_regressions() if need_txt else ([], "")` and need_txt was False.
    #
    # read_txt reads `failed_ids`, not the `failed` count - a falsification that changed only the count
    # proved nothing, and that is worth writing down: a test that cannot fail is not a test.
    t_bad, t_err = txt_regressions()
    if not need_txt:
        if t_bad:
            print("  txt : %d REGRESSION(S) in the table even though the engine did not change"
                  % len(t_bad))
            for d, b, c, why in t_bad[:10]:
                print("    %-44s %s" % (d[:44], why))
            print("             The engine is unchanged, so the numbers should be too.")
            fail = 1
        print("  txt : not re-measured - the tree is the engine the table was measured on (%s)"
              % (st.get("txt") or "?"))
    elif t_err:
        print("  txt : %s - cannot check" % t_err)
        fail = 1
    elif t_bad:
        print("  txt : %d REGRESSION(S)" % len(t_bad))
        for d, b, c, why in t_bad[:10]:
            print("    %-44s %s" % (d[:44], why))
        fail = 1
    else:
        print("  txt : no document worse than baseline")

    # THE DEBT LEVEL IS RATCHETED HERE, AND THIS LEG IS THE ONE THAT SURVIVES A LANDED COMMIT.
    #
    # Everything above compares the tree with HEAD's table, so it is silent the moment the table
    # and HEAD are the same table - which is exactly the state the post-commit hook runs in. This
    # leg compares the tree with DEBT-SNAPSHOT.json instead, and that file does not move when a
    # commit lands.
    if debt_ratchet(gbase):
        fail = 1

    print()
    # A CONSTRUCT GOOGLE IGNORES MUST NOT SPREAD. This is the 3.53.5 lesson as a check instead of a
    # paragraph: w:framePr passed LibreOffice, died in Google, and shipped - every stamp on the phone
    # broke while every CI count stayed identical, because CI measured LibreOffice. The same shape has
    # cost the corpus five more times (w:w, w:spacing, embedded faces, floating <w:drawing> rules,
    # w:before at a page top), so it is read from the bytes of the .docx rather than from anyone's
    # memory. A ratchet, not a ban: the corpus already carries them, and what is refused is a
    # document that GAINS one.
    _skipped = []
    try:
        # THE CORPUS IS BUILT HERE, NOT LEFT TO WHOEVER REMEMBERS.
        #
        # This gate prints "no .docx output directory - cannot check" when the converted corpus is
        # absent, and on 24 Nov that is exactly what it did for every run: the 213 .docx are output of the
        # engine, so any engine change makes them stale, and rebuilding them took 38 minutes sequentially
        # inside a run shorter than that. The gate was never slow - it finishes in 12.6 s - it was being
        # handed nothing to read, so the one check that stops a construct Google ignores from spreading
        # never ran and 0 patches landed.
        #
        # THE CORPUS IS BUILT HERE, NOT LEFT TO WHOEVER REMEMBERS.
        #
        # This gate prints "no .docx output directory - cannot check" when the converted corpus is absent,
        # and on 24 Nov that is what it did for every run: the 213 .docx are output of the engine, so any
        # engine change makes them stale, and rebuilding them took 38 minutes sequentially inside a run
        # shorter than that. The gate was never slow - it finishes in seconds - it was handed nothing to read.
        #
        # corpus-slice.py builds it in slices that fit one call and converts only what is missing for THIS
        # engine, writing the stamp when every document is done. A cold pod needs two gate calls: the first
        # fills one slice and ends at the ceiling, the second finishes and stamps. That is the design, and
        # a first call that ends at 290 s is not a refusal.
        _cc = subprocess.run([sys.executable, os.path.join(HERE, "corpus-slice.py"),
                              "--budget", "240", "-j", "4"],
                             capture_output=True, text=True, timeout=2400)
        if _cc.returncode != 0:
            # A GATE THAT PRINTS A WARNING AND THEN PASSES IS NOT A GATE. Measured 24 Nov: this
            # printed "corpus : could not be built (3) - no corpus PDFs found" and then PASS, so both
            # regress.py and measure_gate.py certified a state neither could read. The fix that added
            # this call introduced that; a failed input is a failed gate.
            # AND A CORPUS THAT COULD NOT BE BUILT IS ONLY A REFUSAL WHEN THERE IS AN ENGINE CHANGE TO
            # MEASURE. When `scope` is empty the stored table already describes the engine in the tree - this
            # gate says so two lines earlier, "not re-measured - the tree is the engine the table was measured
            # on". There is nothing for a fresh corpus to tell us, and refusing anyway blocks every commit
            # that touches no engine code: a brief, a finding, a report.
            #
            # Measured 28 Nov: `scope of the change: nothing`, corpus build failed with
            # `ClassNotFoundException: ConvertAll`, and the gate answered REFUSED. Runs that only wanted to
            # commit a finding could not, which is why the 16:47 relay ran 13 minutes and spent 8 of them on
            # a report it then could not land.
            #
            # The reasoning above stays true where it applies: an engine change with no corpus is a failed
            # gate and must refuse. This only stops it refusing work that never asked the engine anything.
            print("  corpus : could not be built (%d) - the .docx checks cannot run" % _cc.returncode)
            if scope:
                fail = 1
            else:
                print("           not a refusal: no engine change, so there is nothing to re-measure")
            for _l in (_cc.stdout or "").strip().splitlines()[-3:]:
                print("    %s" % _l.strip())
        _gs = subprocess.run([sys.executable, os.path.join(HERE, "google_safe.py"),
                              "--corpus", "--check"], capture_output=True, text=True, timeout=180)
        if _gs.returncode == 1:
            # A CONSTRUCT CHECK IS A .DOCX CHECK, AND IT FOLLOWS THE SAME SCOPE EXCEPTION AS THE
            # .DOCX TABLE ABOVE. google_safe.py reads /scratch/work/p2w/out - the engine's own output -
            # so what it can refuse is a change that makes the ENGINE spread a construct Google drops.
            # A change scope.py has proved cannot move the .docx cannot do that, and this leg used to
            # refuse it anyway: measured 05 Dec, a .txt-only run printed "docx: out of scope - scope.py
            # proved this change cannot move it" and "txt : no document worse than baseline", then
            # answered REFUSED because the pod's corpus carried a spread the run did not create and
            # could not fix. A gate that refuses on a fact outside the diff stops being information.
            #
            # THE NUMBERS ARE STILL PRINTED. The spread is real and the next run has to see it; what
            # changes is only whether THIS commit is refused for it.
            _lines = [l.strip() for l in (_gs.stdout or "").strip().splitlines()[-6:] if l.strip()]
            # google_safe.py's own last lines begin with its verdict word. Echoing "REFUSED" and then
            # passing is a gate contradicting itself in one breath, which is how a real refusal gets
            # read as noise. The counts are echoed; the verdict word is not.
            _counts = [l for l in _lines if not l.upper().startswith(("REFUSED", "THE MARK MAY",
                                                                     "RE-BASE"))]
            for _l in _counts:
                print("  %s" % _l)
            if need_docx:
                fail = 1
            else:
                print("  google-safe : OVER ITS MARK - but this change cannot move a .docx, so it is "
                      "reported and not refused here. The spread belongs to the tree, not to this diff.")
        elif _gs.returncode == 3:
            # EXIT 3 IS NOT ONE REASON, AND THIS PRINTED THE WRONG ONE FOR MONTHS. google_safe.py
            # returns 3 for "no .docx output directory" AND for "cannot compare: the mark was recorded
            # over N documents, this corpus is M". This leg printed the first for both, so a stale mark
            # read as a missing corpus - a leg that had never run looked like a leg with nothing to read.
            # Measured 04 Dec: the mark was recorded over 214 documents and the corpus is 243, so this
            # printed "no .docx output directory" while 243 .docx sat in /scratch/work/p2w/out, and the
            # one check that stops a construct Google ignores from spreading had not run since the
            # corpus grew. A gate that reports the wrong reason cannot be fixed by whoever reads it.
            # So print the tool's own last word instead of guessing at it.
            _why = [l.strip() for l in ((_gs.stderr or "") + "\n" + (_gs.stdout or "")).splitlines()
                    if l.strip()]
            print("  google-safe : SKIPPED - %s" % (_why[-1] if _why else "exit 3, and it gave no reason"))
            _skipped.append("google-safe")
        else:
            print("  google-safe : no construct Google ignores has spread")
    except Exception as _e:
        print("  google-safe : cannot run (%s)" % _e)

    if fail:
        print("  REFUSED. This commit would land a regression or an unmeasured engine.")
        print("  There is no override. Fix the change or revert it.")
    else:
        # A PASS THAT SILENTLY EXCLUDES ONE OF ITS OWN CHECKS IS NOT A PASS.
        #
        # The headline said "PASS - nothing got worse in both formats, and the table matches this
        # engine" whether or not google-safe ran, and the skip was a second line a reader could stop
        # before. Measured 08 Dec: the 03:52 run reported "the gate is PASS on the unchanged tree"
        # while google-safe was SKIPPED and asking for --mark, so the construct ratchet this gate
        # exists to enforce had not been consulted at all.
        _cov = ("both formats" if (need_docx and need_txt) else
                ("the .docx only" if need_docx else "the .txt only"))
        if _skipped:
            print("  PASS (%d check(s) DID NOT RUN: %s) - nothing got worse in %s, and the table "
                  "matches this engine." % (len(_skipped), ", ".join(_skipped), _cov))
            print("  This PASS covers the checks that ran. The ones named above were not consulted.")
        else:
            _unc = unverified_clean()
            if _unc:
                # A PASS IS A CLAIM ABOUT THE DOCUMENTS THAT WERE RE-MEASURED. Say how many were
                # not, and name the count on each renderer, because a clean figure with no
                # coverage behind it is the disease this gate exists to catch.
                _g = sum(1 for r in _unc if r[0] == "google")
                _l = sum(1 for r in _unc if r[0] == "libreoffice")
                print("  CANNOT CERTIFY - nothing got worse in %s, but %d document(s) that were "
                      "CLEAN are not measured on this engine (google %d, libreoffice %d)."
                      % (_cov, len(_unc), _g, _l))
                print("  A new refusal can hide in those %d. Re-measure them before reading this "
                      "as a clean corpus:" % len(_unc))
                for _r, _n in _unc[:6]:
                    print("     %-12s %s" % (_r, _n))
                if len(_unc) > 6:
                    print("     ... and %d more" % (len(_unc) - 6))
            else:
                print("  PASS - nothing got worse in %s, and the table matches this engine." % _cov)
        # A STALE MANIFEST SHUTS THE GATE ON EVERY COLD POD, AND THIS CHECK SAID NOTHING ABOUT IT.
        #
        # Measured 29 Dec 2026: the 02:00 run landed attempt 55 (engine 315bbe2480f682a8) and did
        # not re-record benchmarks/DOCX-HASHES.json (still 2026-12-28T23:11:02).
        # gverify._manifest_docxml trusts the manifest only when its `at` >= the newest app/src
        # commit, so it answered None, _record_current fell back to an engine-string compare and
        # snapshot.py read 4 frozen rows open + 3 undecided on a cold pod (classpick: PENDING
        # FIRST) while the SAME commit on a built pod read CLEAR. This gate printed PASS through
        # all of it. A warning, not a refusal: a run that cannot build must not be blocked, but a
        # run that reads PASS must be told the gate it is about to read is pod-dependent.
        try:
            import gverify as _gvm
            if _gvm._manifest_docxml("60_page_border") is None:
                print("  WARNING: benchmarks/DOCX-HASHES.json is older than the newest engine commit")
                print("  (or its timestamp is unreadable), so gverify._manifest_docxml refuses it and")
                print("  the gate reads pod-dependent: 4 frozen rows open + 3 undecided on a cold pod.")
                print("  Fix: python3 tools/p2w-bench/corpus-changed.py --record after a full build.")
        except Exception:
            pass
    return fail


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--stamp", action="store_true")
    ap.add_argument("--allow-engine-change", action="store_true")
    ap.add_argument("--only", default="", help="force the scope: docx, txt, or both")
    ap.add_argument("--freeze-debt", action="store_true",
                    help="write DEBT-SNAPSHOT.json from the table - down freely, up only for a "
                         "document this commit justifies")
    a = ap.parse_args(argv)
    if a.freeze_debt:
        return freeze_debt()
    if a.stamp:
        scope, _ = scope_of_change()
        if a.only:
            scope = {"both": {"docx", "txt"}}.get(a.only, {x.strip() for x in a.only.split(",") if x.strip()})
        return stamp(scope or {"docx", "txt"})
    if a.check:
        # A COMMITTED CONFLICT MARKER IS A REGRESSION, AND THIS GATE DID NOT LOOK FOR ONE.
        #
        # Three separate failures came from a rebase that committed its markers instead of
        # resolving them, and none of them was caught here:
        #
        #   - ROUND.json was rewritten out of a conflict resolution on 29 Nov: phase went
        #     fix -> measure, history was wiped, round reset to 1, and the file still carried
        #     `<<<<<<< HEAD`. The fixer then stood aside on a finished phase, every run,
        #     indefinitely - "the phase that looks busy and is idle".
        #   - CLASS-HISTORY.jsonl and HANDOFF-ARCHIVE.jsonl carried nine markers between them,
        #     so 315 and 625 parseable rows sat beside 6 and 3 unparseable ones. Those two files
        #     are how one run tells the next what it did.
        #   - A run's attempt counter was lost the same way, and the release guard reads it.
        #
        # A marker is not a merge artefact to tidy later: it makes a .jsonl invalid, a .json
        # unparseable and a .py unsyntaxable, and it ships silently because nothing reads those
        # files until something depends on them. So the gate refuses on one.
        _bad = []
        try:
            # RUN GIT AT THE REPO ROOT, NOT AT THIS FILE'S DIRECTORY.
            # `git ls-files` with cwd=tools/p2w-bench lists only that subtree, and lists it
            # relative to itself - so joining the result onto HERE/../.. looked for
            # <root>/TIMELINE.jsonl instead of <root>/tools/p2w-bench/TIMELINE.jsonl and every
            # path missed. Caught by putting a marker in TIMELINE.jsonl and watching this check
            # pass anyway: a guard that cannot fire is worse than no guard, because it reads as
            # one.
            _root = os.path.normpath(os.path.join(HERE, "..", ".."))
            _files = subprocess.run(["git", "ls-files"], capture_output=True, text=True,
                                    timeout=60, cwd=_root).stdout.split()
            for _f in _files:
                _fp = os.path.join(_root, _f)
                try:
                    with open(_fp, encoding="utf-8", errors="ignore") as _fh:
                        for _i, _ln in enumerate(_fh, 1):
                            _t = _ln.rstrip("\n")
                            if _t.startswith("<<<<<<< ") or _t.startswith(">>>>>>> ") or _t == "=======":
                                _bad.append((_f, _i))
                                break
                except (OSError, UnicodeError):
                    continue
        except Exception:
            _bad = []
        if _bad:
            print("  conflict markers: %d tracked file(s) carry a committed merge marker" % len(_bad))
            for _f, _i in _bad[:10]:
                print("    %-52s line %d" % (_f[:52], _i))
            print("             A marker makes a .jsonl invalid and a .json unparseable, and the")
            print("             state files it lands in are what every other tool reads.")
            print("             Resolve the conflict and keep BOTH sides - never pick one.")
            print("  REFUSED. A committed conflict marker is a regression.")
            return 1
        only = None
        if a.only:
            only = ({"docx", "txt"} if a.only == "both"
                    else {x.strip() for x in a.only.split(",") if x.strip()})
        return check(a.allow_engine_change, only)
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
