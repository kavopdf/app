#!/usr/bin/env python3
"""Which constructs in an emitted .docx does Google Docs ignore?

    python3 tools/p2w-bench/google_safe.py <file.docx>          # what is in this one
    python3 tools/p2w-bench/google_safe.py --corpus             # every .docx in the output dir
    python3 tools/p2w-bench/google_safe.py --corpus --check     # exit 1 if anything is over its mark
    python3 tools/p2w-bench/google_safe.py --corpus --mark      # record today's counts as the mark

WHY THIS IS A TOOL AND NOT A PARAGRAPH IN THE BRIEF.

The project has already lost once to a construct LibreOffice honours and Google does not: `w:framePr`
shipped as 3.53.5 and broke every stamp on the phone, with every CI count identical, because CI measured
LibreOffice. LESSONS.md has carried that lesson ever since and it has been re-learned five more times:

    w:w and w:spacing (character width)   Google ignores all of it      132 documents
    embedded .odttf faces                 Google ignores them
    floating <w:drawing> rules            Google drops the shape       143 documents
    w:before at the top of a page         Google renders 0.33 of 55 pt 104 documents

A rule a run has to remember is a rule a run skips. This is a check it cannot skip: it reads the bytes
that actually go into the .docx, so a construct is caught whether or not anyone remembered the lesson.

THE MARK IS A RATCHET, NOT A BAN. Every document already carries floating drawings, so a hard ban would
refuse the whole corpus on day one and change nothing. What is refused is a document that GAINS a
construct it did not have, or a corpus whose total goes up. That stops the next 3.53.5 while letting the
existing damage be worked down.
"""
import json, os, re, sys, time, zipfile, glob

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
MARK = os.path.join(HERE, "GOOGLE-SAFE-MARK.json")

# A CONSTRUCT THAT IS RENAMED KEEPS ITS MARK, OR THE GATE REFUSES EVERY COMMIT FOR A WHOLE RUN.
#
# MEASURED 24 Nov: commit fe15f40a renamed the "page-top" construct to "w:before-any" (the pattern
# always matched any w:before; the label was the lie) and added the real page-top pattern as
# "w:before-after-pagebreak". The mark still held the old key. The next scan found w:before-any in
# 213 documents against a mark of 0 and refused the commit - and --mark could not repair it either,
# because the mark may only fall and 213 > 0. That is a rename presented as a spread: the corpus did
# not change, the label did. Carrier counts prove it, 213 before and 213 after.
#
# An alias is a statement about NAMES, not a way to raise a number: the count still has to fall from
# where the old name was.
RENAMED = {
    "w:before-any": "w:before-page-top",
}


def _marked(was, key):
    """The mark for this construct, following one rename. None when the mark never had it."""
    c = (was or {}).get("carriers", {})
    if key in c:
        return c[key]
    old = RENAMED.get(key)
    if old and old in c:
        return c[old]
    return None


# Every entry is a construct Google Docs does not honour, measured, with the finding that proves it.
IGNORED = [
    ("w:framePr", "framePr",
     re.compile(r"<w:framePr\b"),
     "PLAN-DECISIONS F2 / LESSONS.md: Google renders the paragraph as body text at the left margin. "
     "Shipped as 3.53.5 and broke every stamp."),
    ("w:drawing", "floating-drawing",
     re.compile(r"<w:drawing>"),
     "FINDINGS/RULES-ARE-DRAWINGS-GOOGLE-DROPS-THEM.md: Google does not lay out floating drawings from "
     "an imported .docx. It drops the shape and leaves the anchor."),
    ("wp:anchor", "anchored-object",
     re.compile(r"<wp:anchor\b"),
     "Same as above: an anchored object is the wrapper a floating drawing arrives in."),
    ("w:w", "char-width",
     re.compile(r"<w:w\s+w:val="),
     "FINDINGS/GOOGLE-IGNORES-CHARACTER-WIDTH-2424.md: measured four ways, Google honours no "
     "character-width control at all."),
    ("w:spacing-letter", "letter-spacing",
     re.compile(r"<w:spacing\b[^>]*w:val=\"-?\d+\""),
     "Same finding: w:spacing is ignored along with w:w."),
    ("w:position", "vertical-raise",
     re.compile(r"<w:position\b"),
     "Google ignores w:position; a raised or lowered run renders on the baseline."),
    # ADDED 04 Dec. Measured on four documents of three shapes (313, 316, 321, 370), each uploaded,
    # converted and exported by Google Docs, scored with verify_google.py: the Google verdict was
    # byte-for-byte the same failure set with the construct and without it. LibreOffice honours it
    # and it fixed the same documents there - which is exactly the trap this list exists to catch.
    ("w:jc-distribute", "justify-distribute",
     re.compile(r"<w:jc\s+w:val=\"distribute\""),
     "FINDINGS/60ed-01-60-DISTRIBUTE-IS-IGNORED-BY-GOOGLE-04DEC-fixer.md: Google imports a w:jc=distribute "
     "paragraph as plain left alignment. Measured 4/4 documents, identical verdicts either way."),
    # RENAMED 24 Nov: this pattern matches ANY w:before, not a page top. Measured by an agent on a
    # 6-paragraph document: 214 matches, table cells included, while the defect is only a w:before
    # AT a page top. The count was quoted as '210 documents, 20786 instances' as if it were page-top
    # gaps. It is not. The label now says what it measures, and the real page-top construct follows.
    ("w:before-any", "before-gap",
     re.compile(r'<w:spacing\b[^>]*w:before="'),
     "ANY paragraph or cell before-gap - not a defect on its own (Google honours it 1:1 except at a page top)."),
    ("w:before-after-pagebreak", "page-top-gap",
     re.compile(r'<w:br\s+w:type="page"\s*/>(?:(?!<w:p[ >]).)*?<w:p\b(?:(?!<w:p[ >]).)*?w:before="([1-9]\d*)"', re.S),
     "Google drops w:before at a page top after a hard break: 55.15 pt asked, 0.33 rendered."),
    ("w:before-first-para", "page1-top-gap",
     re.compile(r'<w:body>\s*(?:(?!<w:p[ >]).)*?<w:p\b(?:(?!<w:p[ >]).)*?w:before="([1-9]\d*)"', re.S),
     "Page one has no preceding break, so the page-top defect there is a w:before on the first body paragraph (72_bank_statement: one page, 99 before-gaps, fails 18_displacement)."),
]

EMBEDDED_FONT = ("embedded-font", "FINDINGS/GOOGLE-IGNORES-CHARACTER-WIDTH-2424.md: an embedded face is "
                                   "ignored, so the width it was chosen for is not the width Google uses.")


def scan(path):
    """{construct: count} for one .docx. Counts, not booleans - a ratchet needs a number."""
    out = {}
    try:
        with zipfile.ZipFile(path) as z:
            names = z.namelist()
            x = z.read("word/document.xml").decode("utf-8", "ignore")
    except Exception as e:
        return {"error": str(e)}
    for label, _short, pat, _why in IGNORED:
        n = len(pat.findall(x))
        if n:
            out[label] = n
    if any(n.startswith("word/fonts/") for n in names):
        out["embedded-font"] = 1
    return out


# THE MARK DID NOT SAY WHICH ENGINE IT MEASURED, AND THAT IS THE SAME BUG AS NOT SAYING WHICH CORPUS.
#
# Measured 06 Dec. The mark was recorded at 20:02 UTC (commit b27469b4) and the pre-commit gate refused
# every commit with `w:before-any` rises in five documents (policy-2col-spanning-section-heading 69 ->
# 130, legal-lineno-table-04 57 -> 80, gst-invoice-horizontal-rules-only 34 -> 38, delivery-challan
# 80 -> 82, property-tax-receipt 115 -> 117). There is NO engine commit between b27469b4 and HEAD, and
# the current engine run twice on the same PDF emits 130 both times with a byte-identical
# word/document.xml (117,641 bytes). So the mark's 69 was not produced by this engine's output: it was
# recorded over a corpus that still held documents from the engine before it - the same mixed-store
# failure 56a8a910 measured on the score table ("63 of 243 records carried the previous engine's docx
# key while rank.py stamped the new one").
#
# A per-document carrier count is a property of the ENGINE as much as of the corpus. Recording the
# engine makes the comparison checkable instead of leaving a run to guess whether a rise is its own
# diff or the tree it inherited.
def engine_now():
    """The engine fingerprint the docx leg is stamped with - TxtWriter.java excluded, as regress.py does."""
    import hashlib
    d = os.path.join(ROOT, "app", "src", "main", "java", "com", "kavopdf", "app", "engine")
    if not os.path.isdir(d):
        return "NO-ENGINE-DIR"
    h = hashlib.sha256()
    for name in sorted(os.listdir(d)):
        if not name.endswith(".java") or name == "TxtWriter.java":
            continue
        h.update(name.encode())
        with open(os.path.join(d, name), "rb") as f:
            h.update(f.read())
    return h.hexdigest()[:16]


def corpus_dir():
    for d in ("/scratch/work/p2w/out", os.path.join(ROOT, "benchmarks", "out")):
        if os.path.isdir(d) and glob.glob(os.path.join(d, "*.docx")):
            return d
    return None


def predict(only=None, quiet=False):
    """Which known-ignored constructs does each .docx carry, and so which checks will fail.

    THIS IS A LAW AT THE CONSTRUCT LEVEL, AND IT WAS OVERSTATED AT THE DOCUMENT LEVEL.
    Corrected 24 Nov after an agent measured the store: of 191 scored documents, 163 carry
    w:drawing and PASS 32_stroke_lines, 19 pass without it, and only 9 fail with it - so
    "a floating drawing has never passed" is FALSE as a document-level statement. What survives
    is the narrower per-rule reading: the check scores RULE GEOMETRY, and a rule whose only
    carrier is a floating drawing is not counted as an isolated rule. Do not price a patch for
    32_stroke_lines against 192 documents; the real number is 9. An anchored text box is
    rasterised by Google on import, which is 166 of the failures in 04_chars_missing,
    45_char_accuracy, 13_text_colours, 44_header_footer and 17_matched_runs.
    13_text_colours, 44_header_footer and 17_matched_runs.

    So a patch can be judged in SECONDS instead of a 54-minute restamp: if the construct counts
    did not move, the Google verdict cannot have moved either. It is not the truth - Google is -
    but it is the reason to spend the truth.
    """
    d = corpus_dir()
    if not d:
        print("  no .docx output directory", file=sys.stderr)
        return 3
    files = sorted(glob.glob(os.path.join(d, '*.docx')))
    if only:
        files = [f for f in files if only in os.path.basename(f)]
    out = {}
    for f in files:
        name = os.path.basename(f)[:-5]
        r = scan(f)
        if r.get('error'):
            continue
        if r:
            out[name] = r
    dest = os.path.join(os.path.dirname(HERE), '..', 'benchmarks', 'GOOGLE-PREDICT.json')
    try:
        json.dump({'documents': out, 'at': time.strftime('%Y-%m-%dT%H:%M:%S')},
                  open(dest, 'w', encoding='utf-8'), indent=0)
    except Exception as e:
        print("  could not write %s (%s)" % (dest, type(e).__name__), file=sys.stderr)
        return 1
    if not quiet:
        tot = {}
        for r in out.values():
            for k, v in r.items():
                tot[k] = tot.get(k, 0) + v
        print('  %d of %d documents carry a construct Google ignores' % (len(out), len(files)))
        for k, v in sorted(tot.items(), key=lambda x: -x[1])[:8]:
            docs = len([1 for r in out.values() if k in r])
            print('    %-26s %3d documents  %4d instances' % (k[:26], docs, v))
        print('  written to benchmarks/GOOGLE-PREDICT.json')
    return 0


def main(argv):
    if not argv:
        print(__doc__.strip().split("\n\n")[0])
        return 2

    # --predict is a MODE, not a filename. Without this the flag was read as a path and the tool
    # answered "no such file: --predict" - the mechanism existed and could not be called.
    if argv[0] == "--predict":
        return predict(quiet="-q" in argv)
    if argv[0] not in ("--corpus",):
        path = argv[0]
        if not os.path.exists(path):
            print("refused: no such file: %s" % path, file=sys.stderr)
            return 3
        found = scan(path)
        if not found:
            print("  clean - carries no construct Google ignores")
            return 0
        print("  %s" % os.path.basename(path))
        for k, v in sorted(found.items()):
            why = next((w for lab, _s, _p, w in IGNORED if lab == k), EMBEDDED_FONT[1])
            print("    %-20s x%-4d  %s" % (k, v, why[:88]))
        return 0

    d = corpus_dir()
    if not d:
        print("refused: no .docx output directory - run p2w.py first", file=sys.stderr)
        return 3
    files = sorted(glob.glob(os.path.join(d, "*.docx")))
    per, totals, carriers, errors = {}, {}, {}, []
    for f in files:
        r = scan(f)
        name = os.path.basename(f)[:-5]
        per[name] = r
        # scan() RETURNS {'error': message} WHEN A .docx CANNOT BE OPENED, AND THIS LOOP USED TO ADD
        # IT TO AN INT. Measured 24 Nov: one unreadable file raised
        #   TypeError: unsupported operand type(s) for +: 'int' and 'str'
        # and took the whole google-safe check with it, so regress.py printed nothing and refused EVERY
        # commit. A crash in one file must not be a silent veto on all of them.
        for k, v in r.items():
            if not isinstance(v, int):
                continue
            totals[k] = totals.get(k, 0) + v
            carriers[k] = carriers.get(k, 0) + 1
            if r.get('error'):
                errors.append((name, r['error']))

    print("  scanned %d documents in %s" % (len(files), d))
    print()
    print("  %-20s %8s %8s" % ("construct", "docs", "instances"))
    print("  " + "-"*40)
    for k in sorted(totals, key=lambda x: -carriers.get(x, 0)):
        print("  %-20s %8d %8d" % (k, carriers.get(k, 0), totals[k]))

    if "--mark" in argv:
        # THE MARK ONLY EVER FALLS. It is the record of how much of this damage the corpus still
        # carries, and the whole point is that the number reaches zero. A --mark that could raise it
        # would let a run make the target whatever it just did, which is the same as having no target.
        try:
            was = json.load(open(MARK))
        except Exception:
            was = None
        # THE MARK IS ONLY COMPARABLE WITHIN ONE POPULATION, AND IT DID NOT SAY WHICH.
        #
        # It was recorded over 28 documents - a partial output directory in some earlier sandbox -
        # and the corpus is 213. A full corpus therefore carries w:drawing in 197 documents against
        # a mark of 28, and since the mark may only fall, EVERY commit was refused, including one
        # that changed no engine code and no .docx at all. Found 21 Nov, on the report commit of the
        # 07:58 fixer run. A mark that records what it was recorded over cannot be compared with a
        # different-sized corpus by accident.
        _was_n = (was or {}).get("corpus_docs")
        if was and (_was_n is None or _was_n != len(files)):
            print()
            print("  RE-BASE - the mark was recorded over %s documents and this corpus is %d."
                  % ("an unrecorded number of" if _was_n is None else _was_n, len(files)))
            print("  Carrier counts are not comparable across populations; the mark is re-based to")
            print("  this corpus and may only fall from here. Say so in the commit message.")
            json.dump({"at": "recorded by google_safe.py --mark (re-based: %s -> %s documents)"
                              % (_was_n, len(files)),
                       "corpus_docs": len(files), "carriers": carriers, "totals": totals,
                       "docs": per},
                      open(MARK, "w"), indent=1)
            print("  mark written: %s" % os.path.relpath(MARK, ROOT))
            return 0
        # A RISE IS REFUSED UNLESS IT COMES WITH A WRITTEN REASON, AND THE REASON IS KEPT.
        #
        # The rule that the mark may only fall exists so a run cannot make the target whatever it
        # just did. It is not a rule that a WRONG MEASUREMENT may never be corrected - but a
        # correction and a convenience look identical in a diff, so the difference has to be in the
        # file: `--reason "..."` is required to raise anything, and what it says is stored under
        # "rebase" beside the numbers it replaced. A mark raised without a reason is still refused.
        _reason = None
        for _i, _a in enumerate(argv):
            if _a == "--reason" and _i + 1 < len(argv):
                _reason = argv[_i + 1]
            elif _a.startswith("--reason="):
                _reason = _a.split("=", 1)[1]
        if was:
            raised = []
            for k, v in carriers.items():
                _was_k = _marked(was, k)
                # A construct the mark never carried is not a rise from zero: it is a new
                # measurement, and the first --mark records it. A construct whose old NAME it
                # carried is compared against that name, so a rename cannot raise it.
                if _was_k is not None and v > _was_k:
                    raised.append("%s: %d documents carry it, the mark is %d" % (k, v, _was_k))
            _was_t = (was or {}).get("totals") or {}
            for k, v in totals.items():
                _was_v = _was_t.get(k)
                if _was_v is not None and v > _was_v:
                    raised.append("%s: %d instances, the mark is %d" % (k, v, _was_v))
            if raised and not _reason:
                print()
                print("  REFUSED - the mark may only fall, and this would raise it:")
                for r in raised:
                    print("    %s" % r)
                print("  Fix the engine so it emits fewer of them, or do not commit.")
                print("  If the old mark is WRONG rather than merely low, say why:")
                print("    google_safe.py --corpus --mark --reason \"what proves the old number was")
                print("    measured on something other than this engine's output\"")
                return 1
            if raised and _reason:
                print()
                print("  RAISED, with a reason on the record:")
                for r in raised:
                    print("    %s" % r)
                print("    reason: %s" % _reason)
        _doc = {"at": "recorded by google_safe.py --mark", "corpus_docs": len(files),
                # WHICH ENGINE PRODUCED THE DOCUMENTS THESE NUMBERS WERE TAKEN FROM. Without it a
                # per-document rise cannot be told from a corpus that still held the engine before
                # this one, and the gate refuses a commit it cannot explain. See engine_now().
                "engine": engine_now(),
                "carriers": carriers, "totals": totals,
                # PER DOCUMENT, so a spread can be NAMED and not merely totalled. A corpus total
                # says a construct grew; it cannot say which document grew, and without that the
                # gate can refuse a commit it cannot explain and a run cannot tell whether the
                # growth came from its own diff or from the tree it inherited.
                "docs": per}
        if _reason:
            _doc["rebase"] = {"reason": _reason, "at": time.strftime("%Y-%m-%dT%H:%M:%S"),
                              "replaced_totals": (was or {}).get("totals") or {},
                              "replaced_carriers": (was or {}).get("carriers") or {}}
        json.dump(_doc, open(MARK, "w"), indent=1)
        print()
        print("  mark written: %s" % os.path.relpath(MARK, ROOT))
        return 0

    if "--check" in argv:
        try:
            was = json.load(open(MARK))
        except Exception:
            print()
            print("  no mark - run --mark once to record today's counts")
            return 0
        _was_n = (was or {}).get("corpus_docs")
        # THE MARK NOW CARRIES THE ENGINE IT MEASURED. Say it out loud when it is not this one: the
        # per-document comparison below is still made (the ratchet must still refuse a spread), but a
        # run reading the refusal needs to know whether the rise can be its own diff at all.
        _was_e = (was or {}).get("engine")
        _live_e = engine_now()
        if was and _was_e and _was_e != _live_e:
            print()
            print("  ENGINE MOVED - the mark was recorded at engine %s, this tree is %s."
                  % (_was_e, _live_e))
            print("  A per-document rise below may be the engine change and not this diff. Attribute it")
            print("  to a commit before fixing it, and re-stamp with --reason when the old number is")
            print("  shown to be a measurement of another engine's output.")
        if was and (_was_n is None or _was_n != len(files)):
            print()
            print("  cannot compare: the mark was recorded over %s documents, this corpus is %d."
                  % ("an unrecorded number of" if _was_n is None else _was_n, len(files)))
            print("  Carrier counts are a property of the population. Run --mark to re-base it.")
            return 3
        bad = []
        # PER DOCUMENT WHEN THE MARK CARRIES IT. The aggregate checks below answer "did the corpus
        # total rise", which is not the question the gate asks: the question is "did THIS CHANGE
        # spread a construct". A total cannot tell a document that gained from a document that lost,
        # and it refuses a tree for debt it inherited. Naming the document is both stricter (a rise
        # inside a document that already carried the construct was invisible before) and fairer.
        _was_docs = (was or {}).get("docs")
        if _was_docs:
            for name, r in sorted(per.items()):
                if not isinstance(r, dict) or r.get("error"):
                    continue
                _before = _was_docs.get(name) or {}
                for k, v in r.items():
                    if not isinstance(v, int):
                        continue
                    b = _before.get(k, 0)
                    if v > b:
                        bad.append("%s: %s %d now, the mark has %d for this document"
                                   % (name, k, v, b))
        else:
            for k, v in carriers.items():
                _was_k = _marked(was, k)
                if _was_k is not None and v > _was_k:
                    bad.append("%s: %d documents carry it, the mark is %d" % (k, v, _was_k))
        # THE RATCHET COUNTED DOCUMENTS AND NOT INSTANCES, SO IT COULD NOT SEE A CONSTRUCT SPREADING
        # INSIDE A DOCUMENT THAT ALREADY CARRIED IT. Measured 04 Dec: with the mark's w:drawing total
        # injected as 13000 against a corpus holding 13983, this returned 0 and printed "no construct
        # spread beyond the mark". Only a document-carrier rise refused. So an engine change that turned
        # one floating drawing into five hundred in the same document passed the gate that exists to stop
        # exactly that, and non-negotiable 4 is about the construct spreading, not about the population
        # of documents carrying it.
        #
        # ONLY COMPARABLE WITHIN ONE POPULATION, which is why this sits below the corpus_docs equality
        # guard above: when the population is unchanged, a rising instance total is a spread and nothing
        # else. Across a re-base it would be confounded by the added documents, so it is not applied there.
        if not _was_docs:
            _was_tot = (was or {}).get("totals") or {}
            for k, v in totals.items():
                _was_v = _was_tot.get(k)
                if _was_v is not None and v > _was_v:
                    bad.append("%s: %d instances, the mark is %d" % (k, v, _was_v))
        if bad:
            print()
            print("  REFUSED - a construct Google ignores has spread:")
            for b in bad:
                print("    %s" % b)
            return 1
        print()
        print("  no construct spread beyond the mark")
        # HOW FAR FROM ZERO. A ratchet that never says the distance is a ratchet nobody works down.
        left = sum(carriers.values())
        print("  %d document-carried constructs Google ignores remain - the target is 0" % left)
        if left:
            print("  Each one is a defect in a renderer the user opens. Removing them is engine work,")
            print("  one construct at a time, each measured across the corpus before it is committed.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
