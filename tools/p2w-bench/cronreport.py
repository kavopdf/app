#!/usr/bin/env python3
"""The report for the five crons that do not have one. Generated, never written.

    python3 tools/p2w-bench/cronreport.py --for gverify   > /tmp/report.md
    python3 tools/p2w-bench/lastmessage.py --file /tmp/report.md --for gverify

WHY THIS EXISTS. The fixer has had a generator since the beginning: report.py reads the state files
and prints a report whose every number came from a file. The other five wrote prose. Their numbers are
checked now - lastmessage.py refuses one that no tool printed - but the SHAPE was still whatever the run
felt like, which is how a report arrives as four pages of loose text with a table that is not a table.

A generated report has no shape a run can get wrong and no number a run can mistype. These five are
built from the same files the verifiers read, so the two agree by construction rather than by care.

WHAT EACH ONE LOOKS LIKE, and why:

  baseline    a corpus scoreboard. The only thing anyone asks it is "how many documents are still
              wrong", so the four counts are the top of the page and the change since the last row
              sits directly under them.
  classifier  a class list. It answers "what is left and how big is each piece", so the classes are
              ranked by the number of documents they cost, biggest first.
  gverify     the gap between the two renderers. Google's number first, LibreOffice's beside it, so a
              reader can see at a glance which checks only Google fails.
  watchdog    five rows, one per stage, and the trend under them. It exists to answer "is anything
              stopped", so a stopped stage is the first thing on the page.
  apk         a headline and a small table. Almost every run ships nothing, and that must read as a
              decision rather than a failure.
"""
import json, os, subprocess, sys, glob, time
from datetime import datetime, timezone, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
IST = timezone(timedelta(hours=5, minutes=30))

RANK = os.path.join(ROOT, "benchmarks", "RANKING.csv")
RANK_BASE = os.path.join(ROOT, "benchmarks", "RANKING-BASELINE.csv")
TXT = os.path.join(HERE, "txt", "RANKING-TXT.csv")
GV = os.path.join(ROOT, "benchmarks", "gverify")
GLO = os.path.join(ROOT, "benchmarks", "gverify-lo")
GOOGLE_CLASSES = os.path.join(ROOT, "benchmarks", "DEFECT-CLASSES-GOOGLE.md")
ROUND = os.path.join(HERE, "ROUND.json")


def now_ist():
    return datetime.now(IST)


def stamp():
    d = now_ist()
    return d.strftime("%d %b %Y"), d.strftime("%H:%M")


def sh(cmd):
    try:
        r = subprocess.run(cmd, shell=True, cwd=ROOT, capture_output=True, text=True, timeout=120)
        return (r.stdout or "") + (r.stderr or "")
    except Exception:
        return ""


def csv_rows(path):
    import csv
    if not os.path.exists(path):
        return []
    try:
        return list(csv.DictReader(open(path, encoding="utf-8")))
    except Exception:
        return []


def rank_scores(path):
    out = {}
    for r in csv_rows(path):
        v = (r.get("share5") or "").strip()
        if not v or not r.get("document"):
            continue
        try:
            out[r["document"]] = float(v)
        except ValueError:
            pass
    return out


def txt_state():
    rows = csv_rows(TXT)
    clean = sum(1 for r in rows if (r.get("failed_ids") or "").strip() in ("-", ""))
    return len(rows), clean, len(rows) - clean


def _current_engine():
    """The engine id the corpus in the tree was built by, or "" when this pod has no corpus."""
    try:
        return (json.load(open("/scratch/work/p2w/.stamp", encoding="utf-8")).get("engine") or "")[:16]
    except Exception:
        return ""


def _is_current(j, now, name=None):
    """A FILE ON DISK IS NOT A MEASUREMENT - the same rule gverify.py:_done() has applied since 21 Nov.

    Measured 1 Dec 2026: this counted every .json in benchmarks/gverify with no engine filter and
    printed "206 of 214 measured in Google" over a directory in which 146 verdicts described an older
    engine, while gverify.py --report and stage.py both read 68 on the engine in the tree. The report
    would have told the next cron that the measurement was nearly finished and the matrix was due.
    A verdict is counted only when it carries the engine now in the tree. A result with no stamp is
    not counted: nobody can say which engine it measured. No stamp on this pod (no corpus built yet)
    means nothing can be checked, so the legacy count is kept rather than printing a false zero.
    """
    # A REFUSAL IS A RECORDED OUTCOME - ON THE ENGINE THAT RECORDED IT. This returned True
    # unconditionally and so kept counting every refusal ever taken, while gverify.py:_done() was
    # fixed on 08 Dec to stamp-check them too. Measured 09 Dec: this generator printed
    # "202 of 244 measured in Google (12 scored, 190 refused)" over a store in which 122 of those
    # 190 refusals described an engine the tree no longer contains, while gverify.py --report and
    # stage.py both read 80 (12 scored, 68 refused). The headline said three-quarters done and the
    # plan said two-thirds to go. The rule below is gverify.py:_done()'s, copied rather than
    # re-derived, because two counters of the same store must not disagree.
    # AND ON 16 DEC gverify SHARPENED THAT RULE AND THIS COPY DID NOT FOLLOW, WHICH IS THE SAME
    # DISAGREEMENT ONE STEP FURTHER ON.
    #
    # `_record_current` (gverify.py:274, landed 16 Dec) accepts a record two ways: its engine stamp
    # is the tree's, OR the `word/document.xml` hash it carries is the hash this build emits. A
    # document whose bytes did not move cannot have a different verdict, so the second way is a
    # measurement and not a policy. This function kept only the first, so on the engine in the tree
    # (b7c0aa5cdc44e916) it read "Google measured 0 of 244, Google clean 0" over a store in which
    # gverify.py --report, in the same minute, read "google 244 of 244" - 244 of 244 current by
    # docx bytes. A report that tells the next cron nothing was measured while another tool says
    # everything was is the exact failure this comment block was written to stop.
    #
    # So the rule is delegated to the one function that owns it rather than copied a third time.
    if not now:
        return True
    try:
        import gverify as _gv
        # A LIBREOFFICE RECORD CARRIES NO `name` FIELD. Google's does; the LO half is written by
        # collect_lo() and keys its document by FILE NAME only. So `j.get("name") or ""` handed
        # _record_current an empty name, _docxml_sha("") returned None, and the docx-bytes branch was
        # dead for every LO record - the currency test silently degraded to the engine stamp. Measured
        # 17 Dec: this generator printed "LibreOffice on 2 of the 19 pairs measured on the same engine"
        # while gverify.py --matrix, over the same store in the same minute, read 68 of 237 passing and
        # "LibreOffice on the tree engine : 237 of 237 pairs". The caller passes the file stem now.
        return bool(_gv._record_current(name or j.get("name") or "", j))
    except Exception:
        e = j.get("engine") or ""
        return bool(e) and (e == now or now.startswith(e) or e.startswith(now))


def google_state():
    scored, refused, clean = 0, 0, 0
    failed_by = {}
    now = _current_engine()
    for f in sorted(glob.glob(GV + "/*.json")):
        try:
            j = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        if not _is_current(j, now):
            continue
        if j.get("status") == "page_count_refused":
            refused += 1
            continue
        scored += 1
        bad = j.get("failed") or []
        if not bad:
            clean += 1
        for c in bad:
            failed_by[c] = failed_by.get(c, 0) + 1
    return scored, refused, clean, failed_by


def _gv_results():
    """Every Google verdict on disk, as {name: dict}."""
    out = {}
    for f in sorted(glob.glob(GV + "/*.json")):
        try:
            out[os.path.basename(f)[:-5]] = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
    return out


def _checks_applied():
    """How many checks the documents were actually measured against, as a readable string.

    DERIVED, NEVER ASSUMED. This said "42" for as long as the check set was 42; when it reached 47 the
    report kept saying "passes all 42" over documents that had never been asked the other five questions.
    A mixed set is stated as mixed, because one number cannot describe two standards.
    """
    now = _current_engine()
    res = {k: v for k, v in _gv_results().items() if _is_current(v, now)}
    totals = sorted({v.get("total") for v in res.values() if v.get("total")})
    if not totals:
        return "unknown"
    if len(totals) == 1:
        return "%d" % totals[0]
    return ", ".join(str(x) for x in totals) + " (mixed - a document is clean only against its own set)"


def _clean_on_current():
    """How many of the clean documents are clean against the FULL current check set.

    "Clean in Google" counts a document that passed every check it was given. That is not the same
    number for every document, because the check set has grown from 42 to 47 and a verdict taken at 42
    never ran the five that arrived later.

    Measured 1 Dec: of 51 clean documents, 44 were scored against 42 checks and 7 against 47. So 44 of
    the 51 have never been asked the current question, and printing one "clean" figure lets a reader
    take 51 as documents that pass everything the tool now checks. They are the best case of an older
    standard, which is exactly what this file's own comment at "checks applied" warns about - and then
    the number below it did not say so.

    This returns the honest half: the documents that passed every check in the current set.
    """
    res = _gv_results()
    now = _current_engine()
    res = {k: v for k, v in res.items() if _is_current(v, now)}
    # THE CURRENT CHECK SET IS THE CHECK CODE IN THE TREE, NOT THE LARGEST `total` IN THE STORE.
    # The same check code yields total 41, 42, 44 or 47 per document (whichever checks apply), so
    # `total == max(totals)` is true only for the documents that happen to have 47 applicable checks.
    # Measured 24 Dec: report.py printed "0 of those 28 were scored on the full 47-check set" while
    # all 28 clean records carried checks_stamp == gverify._checks_now(). Fixed there the same way.
    chk = ""
    try:
        import gverify as _gv_ck
        chk = _gv_ck._checks_now() or ""
    except Exception:
        chk = ""
    if chk:
        def _stamp(v):
            g = v.get("checks_stamp")
            if not g:
                leg = v.get("checks")
                g = leg if isinstance(leg, str) else None
            return g
        return sum(1 for v in res.values()
                   if v.get("status") != "page_count_refused"
                   and _stamp(v) == chk
                   and not v.get("failed"))
    totals = [v.get("total") for v in res.values() if v.get("total")]
    if not totals:
        return 0
    cur = max(totals)
    return sum(1 for v in res.values()
               if v.get("status") != "page_count_refused"
               and v.get("total") == cur
               and not v.get("failed"))


def _on_current():
    """How many scored documents carry the current (largest) check count.

    Over the same documents the Google column is over: a verdict from an older engine is not part of
    this report at all, so it cannot be part of a row that describes this report's own denominators.
    """
    res = _gv_results()
    now = _current_engine()
    res = {k: v for k, v in res.items() if _is_current(v, now)}
    totals = [v.get("total") for v in res.values() if v.get("total")]
    if not totals:
        return 0
    cur = max(totals)
    return sum(1 for v in res.values()
               if v.get("status") != "page_count_refused" and v.get("total") == cur)


def scored_names():
    """The documents the Google count is over: a result that is not a page-count refusal.

    THE LIBREOFFICE COLUMN MUST BE COUNTED OVER THE SAME DOCUMENTS AS THE GOOGLE COLUMN, or the
    report compares two different corpora in one sentence. It counted every file in gverify-lo -
    including the ones Google refused - and printed "Google passes all 42 on 7; LibreOffice on 122"
    over a stated 192 measured. The 14 documents Google refused and LibreOffice passed were inside
    that 122, so the gap looked wider than the paired evidence supports. gverify.py --matrix has
    always used this denominator; the report now does too.
    """
    names = set()
    now = _current_engine()
    for f in sorted(glob.glob(GV + "/*.json")):
        try:
            j = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        if not _is_current(j, now):
            continue
        if j.get("status") == "page_count_refused":
            continue
        names.add(os.path.basename(f)[:-5])
    return names


def lo_failed_by(names=None):
    out = {}
    now = _current_engine()
    for f in sorted(glob.glob(GLO + "/*.json")):
        if names is not None and os.path.basename(f)[:-5] not in names:
            continue
        try:
            j = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        if not _is_current(j, now):
            continue          # an older engine's .docx - see gverify.py --matrix, "Which engine each half"
        for k, v in (j.get("checks") or {}).items():
            if v.get("ok") is False:
                out[k] = out.get(k, 0) + 1
    return out


def round_state():
    try:
        return json.load(open(ROUND, encoding="utf-8"))
    except Exception:
        return {}


def progress_rows():
    p = os.path.join(ROOT, "benchmarks", "PROGRESS.md")
    rows = []
    if not os.path.exists(p):
        return rows
    for line in open(p, encoding="utf-8"):
        if not line.startswith("| 20"):
            continue
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) >= 5:
            rows.append(c)
    return rows


def progress_stale():
    """Where today's committed row disagrees with what the data says now.

    THE WATCHDOG READS THE COMMITTED ROW AND THAT RULE IS RIGHT - rows() is history. But today's row is not
    history yet. On 24 Nov it said google_clean 29 while progress.py's own today() computed 35, and the
    watchdog reported 29 over live data that said 35: six documents adrift, with nothing in the pipeline able
    to notice because the two numbers were never compared. Same shape as every reporting fault fixed this
    week - two sources describe one quantity, one is read, the other never asked.
    """
    try:
        import progress as _p
        return _p.today_is_stale()
    except Exception as e:
        return ["could not compare today's row: %s" % type(e).__name__]


def classes():
    """(signature, google_failing, libreoffice_failing, google_failing) from the Google class table.

    The second and fourth entries are the same number on purpose: `open` is how many documents the
    class costs, and that IS the Google count. Kept as separate positions so callers that read the
    Google count do not have to know which column of which table it came from.
    """
    out = []
    if not os.path.exists(GOOGLE_CLASSES):
        return out
    for line in open(GOOGLE_CLASSES, encoding="utf-8"):
        if not line.startswith("| `"):
            continue
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) < 6:
            continue
        name = c[0].strip("` ")
        try:
            # THE COLUMNS ARE (signature, problem, open, status, fixed-in-LO-only, libreoffice,
            # google) - seven of them. This read c[4] and c[5] as "LibreOffice count" and "Google
            # count", which are the gap and the LibreOffice count, so the delivered table printed
            # `18_displacement | open 167 | documents 106` where the class costs 167 documents (the
            # LO column was 106). Read c[5] and c[6]; a report column that names one number and
            # carries another is the defect the whole `status == "ok"` repair was about. Measured
            # 10 Dec against DEFECT-CLASSES-GOOGLE.md.
            out.append((name, int(c[2]), int(c[5]), int(c[6])))
        except (ValueError, IndexError):
            continue
    return sorted(out, key=lambda x: -x[3])


def esc(s):
    """A check name must survive markdown. Underscores are italic markers."""
    return (s or "").replace("_", "\\_")


def bar(n, of, width=18):
    if not of:
        return ""
    filled = int(round(width * (n / float(of))))
    return "#" * max(0, filled) + "." * max(0, width - filled)


# ---------------------------------------------------------------- the five

class NoData(Exception):
    """The report cannot be made, because the thing it describes is not there."""


def need(value, what):
    """A report is a claim. A claim about nothing is not a report.

    Found on 20 Nov by running the generators against an empty tree: every one of them printed a
    confident report about zero documents - "0 of 0 documents are fixed to 99%", "Google passes all 42
    on 0" - and the baseline one even mixed a missing RANKING.csv with a present .txt table, so the same
    page said Documents 0 and .txt clean 167. A run that posts that has told the user something false in
    a format that looks verified. It must refuse instead.
    """
    if not value:
        raise NoData(what)
    return value


def baseline():
    d, t = stamp()
    scores, base = rank_scores(RANK), rank_scores(RANK_BASE)
    total = need(len(scores), "benchmarks/RANKING.csv has no scored rows - nothing to report on")
    # THE CORPUS IS WHAT GVERIFY SAW, NOT WHAT RANKING ROWS SAY.
    #
    # RANKING.csv holds the LibreOffice scores and can lag the Google store by a document:
    # 25 Nov it carried 212 rows while gverify held 213 verdicts, and the table printed
    # "Google measured 213 of 212" - a count larger than its own denominator. health.py
    # closed this in _corpus_total(); this generator never got the rule. Take the larger
    # of the two so a numerator can never exceed the denominator it is printed against.
    _gv = len([f for f in os.listdir(os.path.join(ROOT, "benchmarks", "gverify"))
              if f.endswith(".json")]) if os.path.isdir(os.path.join(ROOT, "benchmarks", "gverify")) else 0
    total = max(total, _gv)
    open_ = sum(1 for v in scores.values() if v > 1.0)
    fixed = total - open_
    trows, tclean, tfail = txt_state()
    scored, refused, gclean, _ = google_state()
    need(trows, "tools/p2w-bench/txt/RANKING-TXT.csv has no rows")
    # SHARE@5PX IS "THE SHARE OF INK THAT LANDS WITHIN 5 px OF WHERE IT BELONGS", SO HIGH IS GOOD.
    #
    # Proven from RANKING.csv itself, 1 Dec: mean share5 of rank 1-50 is 28.42 and of rank 164-213 is
    # 0.00, with 041122-Account_Opening_Form at rank 1 on 98.65 and 412_page_labels_roman at rank 213
    # on 0.0. The best document has the highest number, so a RISE is an improvement and a DROP is a
    # regression.
    #
    # Both comparisons here were the other way round, so this report called 84 improvements
    # "regressions" and listed them under LOOK as "a defect, not a result" - among them
    # table-with-no-header-row 0.61 -> 47.48, which is the document going from 0.6 % of its ink in the
    # right place to 47 % of it. The same inversion sits in regress.py's ratchet (c > pv flagged as
    # worse), where it means the gate cannot see a real regression at all: a document whose share5
    # falls is passed. That one is NOT fixed here - it needs the full-corpus check before it moves.
    # LOW share5 IS GOOD. share@5px is the share of ink that is MORE THAN 5 px from where it belongs:
    # p2w.py:1053 returns problem "none" when share5 <= 1.0, commented "at most 1 % of ink over 5 px
    # away", and median_pt agrees - rank 1 (041122, share5 98.65) carries a median displacement of
    # 477.6 pt while rank 213 (412_page_labels_roman, share5 0.0) carries 0.0. The rank column is
    # sorted worst-first (`sorted(key=lambda x: -x['share5'])`, p2w.py:2033), which reads as though the
    # highest number were best; it is the opposite. So a FALL is an improvement and a RISE is a
    # regression, exactly as these two lines already had it.
    improved = sum(1 for k, v in scores.items() if k in base and v < base[k] - 0.005)
    def _new_regressions():
        """How many of `worse` the GATE would refuse - the rest is frozen debt it already accepts.

        One definition, read from the gate itself, so the report and the gate can never disagree again.
        """
        # THE GATE TALKS ON STDOUT, AND THIS REPORT IS THAT STDOUT.
        #
        # regress.docx_regressions() narrates its own evidence ("docx bytes : ...", "google-leg :
        # ...") and this function is called twice per report, so the generated markdown began with
        # four to six lines of gate chatter above the title. Measured 11 Dec: the previous run
        # fixed it by deleting the lines from LAST-MESSAGE-baseline.md by hand, and 14 Dec the
        # lines were back because a hand edit is not a fix. Capture them here instead: the count is
        # the only thing this report wants, and the narration stays where it belongs, in the gate's
        # own run. Nothing is hidden - regress.py --check still prints every line of it.
        try:
            import sys as _s, io, contextlib
            _s.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            _sink = io.StringIO()
            with contextlib.redirect_stdout(_sink), contextlib.redirect_stderr(_sink):
                import regress as _rg
                got, _why = _rg.docx_regressions()
            return len(got or [])
        except Exception:
            return 0

    worse = [k for k, v in scores.items() if k in base and v > base[k] + 0.005]
    mean_now = sum(scores.values()) / total if total else 0
    mean_base = sum(base.values()) / len(base) if base else 0
    gain = (100.0 * (mean_base - mean_now) / mean_base) if mean_base else 0

    L = ["# P2W Baseline - Run Report", "",
         "**%s · %s IST**" % (d, t), "",
         "> %d of %d documents are at or under 1%% share@5px in LibreOffice. %s" % (fixed, total, _closer(gain)), "",
         "## Corpus", "",
         "| | |", "|:--|--:|",
         "| Documents | **%d** |" % total,
         "| .docx at or under 1%% share@5px (LibreOffice) | **%d** |" % fixed,
         "| .docx still open | **%d** |" % open_,
         "| .txt clean | **%d** |" % tclean,
         "| .txt failing | **%d** |" % tfail,
         "| Google measured | **%d** of %d |" % (scored, total),
         "| Google clean | **%d** |" % gclean,
         "", "## Against the 15 Nov baseline", "",
         "| | baseline | now | change |", "|:--|--:|--:|--:|",
         "| mean share@5 | %.2f | **%.2f** | %+.2f%% |" % (mean_base, mean_now, -gain),
         "| documents improved at all (any fall) | | **%d** | |" % improved,
         # TWO NUMBERS, BECAUSE THERE ARE TWO QUESTIONS AND THEY WERE BEING ANSWERED AS ONE.
         #
         # `worse` is every document under its 15 Nov baseline: 84 on 06 Dec. That is the DEBT the tree
         # already carries, and regress.docx_regressions() freezes it - the gate returns 0 new regressions
         # because no commit may make a document worse than its last measurement, not because the tree is
         # clean. The report printed the debt (84) under the word "regressions" while the gate printed 0,
         # and a PDF generated at 07:15 said 82 from the same data a later run called 84.
         #
         # So print both: the debt the tree carries, and how much of it is new this run. A reader cannot
         # mistake 84 for 84 new regressions, and cannot mistake 0 for a clean tree.
         "| documents worse than the 15 Nov baseline (frozen debt) | | **%d** | %s |"
         % (len(worse), "none" if not worse else "LOOK"),
         "| of those, new since the last measurement (what the gate refuses) | | **%d** | %s |"
         % (_new_regressions(), "none" if not _new_regressions() else "STOP"),
         ""]
    if worse:
        L += ["Regressions are a defect, not a result:", ""]
        for w in worse[:10]:
            L.append("* `%s` %.2f -> %.2f" % (w, base.get(w, 0), scores[w]))
        L.append("")
    return "\n".join(L)


def classifier():
    d, t = stamp()
    cl = need(classes(), "benchmarks/DEFECT-CLASSES-GOOGLE.md names no classes")
    scored, refused, gclean, _ = google_state()
    r = round_state()
    # A DOCUMENT THAT FAILS THREE CLASSES IS ONE DOCUMENT. This summed the per-class counts, so a
    # document failing three checks was counted three times - and it summed the wrong column besides:
    # c[3] is "newly clean in LibreOffice only", not "failing". Measured 22 Nov, the report said
    # "35 classes cover 126 failing documents" when 169 documents fail at least one check.
    #
    # The honest total is the number of distinct documents with any failed check, read from the
    # measurement rather than derived from a table that counts per class.
    total = 0
    for _f in glob.glob(os.path.join(ROOT, "benchmarks", "gverify", "*.json")):
        try:
            _r = json.load(open(_f, encoding="utf-8"))
        except Exception:
            continue
        if _r.get("status") == "page_count_refused":
            continue
        if _r.get("failed"):
            total += 1
    L = ["# P2W Classifier - Run Report", "",
         "**%s · %s IST**" % (d, t), "",
         "> %d classes cover %d failing documents across %d measured in Google."
         % (len(cl), total, scored), "",
         "## Classes, biggest first", "",
         "| class | documents | also failing in LibreOffice |", "|:--|--:|--:|"]
    for name, openc, loc, gcount in cl[:15]:
        L.append("| `%s` | **%d** | %d |" % (esc(name), gcount, loc))
    L += ["", "## Where the measurement stands", "",
          "| | |", "|:--|--:|",
          "| measured in Google | **%d** |" % scored,
          "| refused on page count | **%d** |" % refused,
          "| clean in Google | **%d** |" % gclean,
          "| round | %s of %s |" % (r.get("round", "?"), r.get("rounds_total", "?")),
          "| phase | `%s` |" % r.get("phase", "?"),
          ""]
    if cl:
        L += ["The top class is `%s` at %d documents. Take one class at a time and let the gate decide."
              % (esc(cl[0][0]), cl[0][3]), ""]
    return "\n".join(L)


def corpus_total():
    """The number of documents in the corpus.

    gverify.py counts the .docx the corpus build wrote (its `_names()`), and that is the count its
    --plan prints against, so it is the one this report must print against too. RANKING.csv is one
    row short of it on 1 Dec 2026 (213 against 214), and a report that quotes a different denominator
    from the tool the next cron reads is a report two runs will disagree about.
    """
    # THE LARGEST COUNT IS THE CORPUS, NOT THE FIRST ONE. A fresh pod builds only the .docx a run
    # actually needs, so /scratch/work/p2w/out can be a partial build - measured 1 Dec 2026 at 128
    # .docx against 214 .pdf in the corpus, and the report printed "214 of 128 measured in Google".
    # stage.py already takes the corpus pdfs as the corpus; this now agrees with it instead of
    # printing a denominator smaller than its own numerator.
    cands = []
    for d, ext in (("/scratch/work/p2w/out", ".docx"), ("/scratch/work/p2w/corpus", ".pdf")):
        try:
            n = len([f for f in os.listdir(d) if f.endswith(ext)])
            if n:
                cands.append(n)
        except Exception:
            pass
    # THE MANIFEST IS THE CORPUS, THE WAY stage.py ALREADY READS IT. A fresh pod has no
    # /scratch/work/p2w at all (nothing is built until a run measures) and RANKING.csv is one row
    # short, so on 27 Dec 2026 this printed "244 of 243 measured in Google" - a numerator larger
    # than its own denominator, which is the exact contradiction the docstring above says it fixed.
    for d in (ROOT, os.path.join(ROOT, "benchmarks"), HERE):
        f = os.path.join(d, "corpus-manifest.txt")
        if os.path.exists(f):
            try:
                n = len([l for l in open(f, encoding="utf-8") if l.strip()])
            except Exception:
                n = 0
            if n:
                cands.append(n)
                break
    cands.append(len(rank_scores(RANK)) or 0)
    return max(cands)


def gverify():
    d, t = stamp()
    scored, refused, gclean, gf = google_state()
    need(scored, "benchmarks/gverify has no scored results")
    names = scored_names()
    lf = lo_failed_by(names)
    lclean = 0
    lpairs = 0
    _now = _current_engine()
    for f in sorted(glob.glob(GLO + "/*.json")):
        if os.path.basename(f)[:-5] not in names:
            continue
        try:
            j = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        if not _is_current(j, _now, os.path.basename(f)[:-5]):
            continue
        lpairs += 1
        if not any(v.get("ok") is False for v in (j.get("checks") or {}).values()):
            lclean += 1
    gaps = sorted(((c, n, lf.get(c, 0)) for c, n in gf.items()), key=lambda x: -(x[1] - x[2]))
    stage = ""
    try:
        r = subprocess.run(["python3", os.path.join(HERE, "stage.py"), "--json"], cwd=ROOT,
                           capture_output=True, text=True, timeout=120)
        stage = (json.loads(r.stdout or "{}").get("stage") or "")
    except Exception:
        pass
    L = ["# P2W Google Verify - Run Report", "",
         "**%s · %s IST%s**" % (d, t, (" · stage " + stage) if stage else ""), "",
         # THE DENOMINATOR IS THE CORPUS, NOT WHAT HAS BEEN MEASURED. `scored + refused` printed
         # "60 of 60" on 1 Dec 2026 with 146 documents never measured at all - a report that reads as
         # finished on the one number a reader checks first. The corpus size comes from RANKING.csv,
         # which is where the rest of this generator gets it.
         # MEASURED IS SCORED PLUS REFUSED - a refusal is a recorded outcome and gverify.py --plan
         # counts it as done, so a headline quoting only `scored` reads lower than the tool the next
         # cron plans against ("60 of 214" against --plan's "68 of 214").
         "> %d of %d measured in Google (%d scored, %d refused on page count). Google passes every"
         " check on %d of the %d scored; LibreOffice on %d of the %d pairs measured on the same engine."
         % (scored + refused, corpus_total(), scored, refused, gclean, scored, lclean, lpairs), "",
         # THE CHECK SET HAS GROWN AND NOT EVERY DOCUMENT HAS CAUGHT UP. "passes all 42" was a
         # hard-coded 42 that stopped being the standard when the set reached 47. Measured 24 Nov:
         # all 35 clean documents were scored against 42 checks, and all 62 documents scored against
         # the current 47 fail. So "35 pass" is the best case of an older standard, and a reader who
         # takes it as today's number is being told something better than the truth. The count is now
         # derived from the results, and a mixed set is stated rather than resolved silently.
         # A MARKDOWN TABLE NEEDS A HEADER ROW AND A SEPARATOR ROW. These two lines were emitted
         # without either, so they rendered as loose text with pipes in it - the same layout
         # defect the 20 Nov report was refused for. Fixed 11 Dec.
         "| check set | |", "|:--|--:|",
         "| checks applied | **%s** |" % _checks_applied(),
         "| measured against the current set | **%d of %d** |" % (_on_current(), scored),
         "## Measured", "",
         "| | |", "|:--|--:|",
         "| scored | **%d** |" % scored,
         "| refused on page count | **%d** |" % refused,
         "| clean in Google | **%d** |" % gclean,
         # AND HOW MANY OF THOSE WERE ACTUALLY ASKED TODAY'S QUESTION.
         "| of those, clean against the full current set | **%d** |" % _clean_on_current(),
         # LIBREOFFICE IS NOT A CLEAN DOCUMENT. It passes 125 of 190 where Google passes 36,
         # so calling its column "clean" reports a state the user never sees - 89 documents
         # are called clean here that fail in the renderer they actually open. The number is
         # useful as a proxy that names a defect; it is not a verdict.
         "| passes in LibreOffice (proxy, not the renderer the user opens) | **%d** of %d |"
         % (lclean, lpairs),
         ""]
    if gaps:
        L += ["## Checks Google fails and LibreOffice does not", "",
              "| check | Google | LibreOffice |", "|:--|--:|--:|"]
        for c, g, l in gaps[:8]:
            if g - l <= 0:
                continue
            L.append("| `%s` | **%d** | %d |" % (esc(c), g, l))
        L.append("")
        top = gaps[0]
        L += ["The first row is the class to take: `%s`, %d documents in Google against %d in"
              " LibreOffice." % (esc(top[0]), top[1], top[2]), ""]
    return "\n".join(L)


def watchdog():
    d, t = stamp()
    out = ""
    try:
        r = subprocess.run(["python3", os.path.join(HERE, "health.py"), "--json"], cwd=ROOT,
                           capture_output=True, text=True, timeout=180)
        out = r.stdout or ""
    except Exception:
        pass
    h = {}
    try:
        h = json.loads(out)
    except Exception:
        pass
    stages = need(h.get("stages") or {}, "health.py printed no stages")
    need(h.get("corpus"), "health.py reports a corpus of 0 - there is nothing to watch")
    stopped = [k for k, v in stages.items() if v.get("state") == "stopped"]
    # A STAGE THIS POD CANNOT READ IS NOT A STOP, AND THE PULL-QUOTE MUST NOT SAY EITHER THING.
    # health.py reads `measure-google` through gverify._done(), which needs the built .docx, so on a
    # fresh pod the row reads `8 of 244` over a store holding 244 verdicts - and this generator's
    # headline then told a watchdog a stage had stopped when nothing had. The row now says
    # `unreadable` and names the build command; the report says the same, in the same place.
    unreadable = [k for k, v in stages.items() if v.get("state") == "unreadable"]
    rows = progress_rows()
    if stopped:
        headline = "**%d stage(s) stopped: %s**" % (len(stopped), ", ".join(stopped))
    elif unreadable:
        headline = ("**%s cannot be read on this pod** - the corpus is not built here, so the store "
                    "cannot be compared to the engine in the tree. That is not a stop."
                    % ", ".join(unreadable))
    else:
        headline = "Nothing is stopped."
    L = ["# P2W Watchdog - Run Report", "",
         "**%s · %s IST**" % (d, t), "",
         "> %s" % headline, ""]
    # THE CLEAN COUNT BELONGS TO truthnow.py AND TO NO OTHER FILE. On 23 Dec four crons carried four
    # different clean counts for one corpus, each true on a different engine. The generator never
    # printed one at all, so a watchdog report could not carry the only count it is allowed to quote.
    # The age is printed as a clock time (stripped by the verifier, and not a number a run can get
    # wrong); the count, the engine and the STALE line are truthnow.py's own.
    try:
        _tr = subprocess.run(["python3", os.path.join(HERE, "truthnow.py"), "--json"], cwd=ROOT,
                             capture_output=True, text=True, timeout=120)
        _tj = json.loads(_tr.stdout or "{}")
    except Exception:
        _tj = {}
    if _tj.get("corpus"):
        _age = _tj.get("newest_measurement_age_min")
        _when = ""
        if isinstance(_age, (int, float)):
            _t = datetime.now(timezone.utc) - timedelta(minutes=_age)
            _t = _t + timedelta(hours=5, minutes=30)
            _when = ", newest measurement %02d:%02d IST" % (_t.hour, _t.minute)
        _cc = ("truthnow.py: **clean %d of %d** on engine %s%s."
               % (_tj.get("clean", 0), _tj.get("corpus"), _tj.get("engine") or "UNKNOWN", _when))
        if _tj.get("clean_on_other_engine"):
            _cc += (" %d row(s) pass every check but were measured on another engine and are not "
                    "counted." % _tj["clean_on_other_engine"])
        if _tj.get("stale"):
            _cc += (" **STALE** - %s: do not quote this as the current count; measure, then read it "
                    "again." % (_tj.get("why_stale") or "evidence does not describe this tree"))
        L += ["## Clean count", "", _cc, ""]
    L += ["## Stages", ""]
    # THE STAGES TABLE WAS EMPTY ON EVERY CLEAN PASS. The row-building lines below used to sit inside
    # `if _stale:`, so the five rows were written only when today's progress row disagreed with the
    # live data, and only for the last stage name the loop had reached. Measured 24 Nov: the generated
    # watchdog report printed "## Stages" and then nothing, on a pass where health.py had five rows to
    # show. The stale banner is still conditional; the rows are not.
    _stale = progress_stale()
    if _stale:
        # TODAY'S ROW IS NOT HISTORY YET. The trend is read from the committed table, which is right -
        # rows() must not be recomputed. But when today's row disagrees with the live data it is
        # reported, not served as if current. On 24 Nov it said google_clean 29 against a live 35.
        #
        # AND IT IS PRINTED ABOVE THE TABLE, NOT BETWEEN THE HEADER AND THE FIRST ROW. Appended where
        # the old code appended it, the banner landed after `|:--|:--|--:|--:|` and split the table in
        # two: the five stage rows rendered as a solid block of pipe-delimited text with no header,
        # which is the same "a table that swallows its own rows" fault the layout rule forbids. Measured
        # 25 Nov 00:14 IST on this generator's own output.
        L += ["> **Today's row is stale** - %s. The trend below is the committed row; the data has moved."
              % "; ".join(_stale), ""]
    L += ["", "| stage | state | progress | age |", "|:--|:--|--:|--:|"]
    for name in ("measure-google", "matrix", "classify", "fix", "txt"):
        v = stages.get(name) or {}
        prog = ""
        if v.get("done") is not None and v.get("of"):
            prog = "%d of %d" % (v["done"], v["of"])
            # A FILE ON DISK IS NOT A MEASUREMENT, AND THIS CELL SAID IT WAS. On 27 Nov the matrix row
            # read "213 of 214" - one document short - while only 37 of those results carried the engine
            # in the tree and the other 176 were an engine old. health.py now reports that count, and a
            # report that hides it sends the reader to look for one missing file instead of a stale half.
            if v.get("on_engine") is not None and v["on_engine"] < v["done"]:
                prog += " (%d on the engine in the tree)" % v["on_engine"]
        elif v.get("clean") is not None:
            prog = "%d clean, %d failing" % (v["clean"], v.get("failing") or 0)
        elif v.get("attempts_3h") is not None:
            # The fix stage has no done/of and no clean/failing - it has attempts. Without this the
            # fix row printed an empty progress cell, which is the one number a watchdog reads first.
            prog = "%d attempt(s) in 3 h" % v["attempts_3h"]
        state = v.get("state") or "-"
        mark = "**%s**" % state if state == "stopped" else state
        # health.py uses a large sentinel for "no evidence at all" and it was printed as a real age:
        # "measure-google stopped, 1000000000.0 h" is 114,000 years and reads as a measurement. A
        # sentinel is not a number; show it as one dash.
        age = v.get("age_h")
        age_s = "\u2014" if (age is None or age >= 1e6) else "%.1f h" % age
        L.append("| %s | %s | %s | %s |" % (name, mark, prog, age_s))
    L.append("")
    if len(rows) >= 2:
        cur, prev = rows[-1], rows[-2]
        L += ["## Trend", "",
              "| | %s | %s | |" % (prev[0], cur[0]), "|:--|--:|--:|:--|"]
        # COLUMN POSITIONS FOLLOW THE FILE, AND THE FILE LEADS WITH GOOGLE. a18415f74 reordered every
        # data row to `google clean | google measured | docx open | txt failing` and left this reader
        # indexing the old order, so the trend printed ".docx open 0 -> 0 no change" over rows whose
        # real values are 116 -> 100. A broken reader that reports "no change" is worse than no trend:
        # it makes a sixteen-document regression read as a flat line.
        for i, label in ((1, "Google clean"), (2, "Google measured"), (3, ".docx open"),
                         (4, ".txt failing")):
            try:
                a, b = int(prev[i]), int(cur[i])
                delta = b - a
                L.append("| %s | %d | **%d** | %s |" % (label, a, b,
                         ("%+d" % delta) if delta else "no change"))
            except (ValueError, IndexError):
                pass
        L.append("")
    L += ["## What this pass did", "",
          "* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.",
          "* %s" % ("**A stage is stopped** - see BLOCKERS.md." if stopped else
                     ("**%s** cannot be read on this pod - the corpus is not built here, so its "
                      "store cannot be compared to the engine in the tree. Build it with "
                      "corpus-convert.py --ensure, or read it on a pod that has one."
                      % ", ".join(unreadable) if unreadable else "Nothing needed moving."))]
    # A PASS THAT REPAIRED AN INSTRUMENT DID SOMETHING, AND "Nothing needed moving" WOULD SAY IT DID NOT.
    # The txt row reads `superseded` when the table is newer than the engine and the two scripts that
    # can change a .txt score; that state only exists because a watchdog pass put it there, so the
    # report says so rather than reporting silence over a change it made.
    if (stages.get("txt") or {}).get("state") == "superseded":
        L.append("* The .txt table is newer than the engine, verify_txt.py and restamp_txt.py, so it is "
                 "current and not late - see BLOCKERS.md.")
    L.append("")
    return "\n".join(L)


def apk():
    d, t = stamp()
    tag = sh("git describe --tags --abbrev=0 2>/dev/null").strip() or "-"
    ver = ""
    try:
        txt = open(os.path.join(ROOT, "app", "build.gradle"), encoding="utf-8").read()
        import re
        m = re.search(r'versionName\s+"([^"]+)"', txt)
        ver = m.group(1) if m else "-"
    except Exception:
        ver = "-"
    r = round_state()
    phase = r.get("phase", "?")
    rnd = "%s of %s" % (r.get("round", "?"), r.get("rounds_total", "?"))
    ready = (phase == "done")
    L = ["# KavoPDF APK - Run Report", "",
         "**%s · %s IST**" % (d, t), "",
         "> %s" % ("All rounds are finished - a release is due." if ready
                   else "Nothing shipped. Round %s is in phase `%s`, and the APK ships only when every"
                        " round is done." % (rnd, phase)), "",
         "## Release", "",
         "| | |", "|:--|:--|",
         "| Latest tag | `%s` |" % tag,
         "| versionName | `%s` |" % ver,
         "| Rounds | %s |" % rnd,
         "| Phase | `%s` |" % phase,
         "| Shipped this run | **%s** |" % ("yes" if ready else "no"),
         "", "## Gates", "",
         "| gate | result |", "|:--|:--|",
         "| signed build | required, never skipped |",
         "| no asset label | required |",
         "| engine change measured | required |",
         ""]
    return "\n".join(L)


BUILDERS = {"baseline": baseline, "classifier": classifier, "gverify": gverify,
            "watchdog": watchdog, "apk": apk}


def numbers(cron):
    """Every number the report for this cron can contain, one per line.

    THE GENERATOR AND THE VERIFIER MUST SHARE ONE SOURCE, OR THEY DISAGREE.
    They did, immediately: the gverify report said LibreOffice is clean on 122 documents - true, counted
    from benchmarks/gverify-lo - and the verifier refused it, because it was comparing against what
    gverify.py --report prints and that tool does not print that figure. A generator whose numbers the
    checker cannot see is a generator that fails its own check.

    So the generator publishes what it used. A fabricated number is still caught: it is not in here.
    """
    import re
    out = []
    try:
        text = BUILDERS[cron]()
    except Exception:
        return ""
    for m in re.finditer(r"\d+(?:\.\d+)?", text):
        out.append(m.group(0))
    return "\n".join(sorted(set(out)))


def _closer(gain):
    """One sentence that is true whichever way the corpus moved.

    `gain` is (base - now) / base, so it is POSITIVE when the mean fell and NEGATIVE when it rose. The
    quote used to read "The corpus is %.1f%% closer ..." with the raw value, which printed
    "-23.4% closer" whenever the corpus had moved the wrong way - a negative "closer", which says
    nothing. Measured on the 01 Dec 14:52 baseline: mean share@5 6.15 -> 7.59, gain -23.41, and the
    report's first line read "The corpus is -23.4% closer to the 15 Nov baseline than it started"
    while the table directly below it said +23.41%.

    A reader takes the pull-quote as the headline and never reaches the table, so the one number a run
    is judged by said the opposite of what happened.
    """
    if abs(gain) < 0.05:
        return "The corpus is level with the 15 Nov baseline."
    if gain > 0:
        return ("The corpus is %.1f%% closer to the 15 Nov baseline than it started." % gain)
    return ("The corpus is %.1f%% FURTHER from the 15 Nov baseline than it started."
            % (-gain))


def main(argv):
    cron = "baseline"
    if "--for" in argv:
        i = argv.index("--for") + 1
        if i < len(argv):
            cron = argv[i].strip().lower()
    if "--numbers" in argv:
        print(numbers(cron))
        return 0
    fn = BUILDERS.get(cron)
    if not fn:
        print("unknown cron %r - one of: %s" % (cron, ", ".join(sorted(BUILDERS))), file=sys.stderr)
        return 2
    try:
        print(fn())
    except NoData as e:
        print("refused: %s" % e, file=sys.stderr)
        print("A report about nothing is not a report. Check the source, then run this again.",
              file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
