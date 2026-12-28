#!/usr/bin/env python3
"""restamp_txt.py - re-score every .txt with the current verifier and record what moved.

WHY. Two bugs were fixed in verify_txt.py on 19 Nov: t13 matched an amount by TOKEN and always
took its first occurrence, so two columns holding the same figures were judged against one of
them; and t12 counted a punctuation-only token, which strips to "", as a word the writer had
invented. Both fixes change what the verifier says, so every number in RANKING-TXT.csv was taken
with an instrument that no longer exists. A score you cannot reproduce is not a score.

The tool is resumable. Each document's result is appended to a JSONL as it is scored, so a call
that runs out of time loses nothing and the next call starts where this one stopped.

    python3 tools/p2w-bench/restamp_txt.py --run [--budget 260]
    python3 tools/p2w-bench/restamp_txt.py --report
    python3 tools/p2w-bench/restamp_txt.py --apply          # only after --report looks right

--apply is deliberately a separate step. It writes RANKING-TXT.csv and RANKING-TXT-BASELINE.csv
and STATE-TXT.json. A --run that scores the LAST outstanding document and stops there exits 2 and
says so, because regress.py --stamp --only txt stamps the engine fingerprint onto whatever table is
in the tree - and a table nobody rewrote is a table measured on the engine before this one.
from the new results, and it refuses while any document is unscored.
"""
import argparse, csv, importlib.util, io, contextlib, json, os, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
CORPUS = "/scratch/work/p2w/corpus"
OUT = "/scratch/work/p2w/out"
RANK = os.path.join(HERE, "txt", "RANKING-TXT.csv")
NEW = os.path.join(HERE, "txt", "RESTAMP-TXT.jsonl")
BASELINE = os.path.join(HERE, "txt", "RANKING-TXT-BASELINE.csv")


def _stamp_engine():
    """sha256(name+bytes of every engine/*.java)[:16] - the id the store is keyed on.

    NOT a commit. `git log -1 --format=%h` answers an 8-char abbreviation that matches nothing,
    so this tool stamped STATE-TXT.json with "engine 85b8735f" while the tree was 981ff1fa35e2cf67.
    report.py, gverify.py and classify_google.py were each fixed for this on 25 Nov; this was the
    fourth copy of the same wrong question.
    """
    try:
        # THE .txt FINGERPRINT, NOT THE .docx ONE. This read `.stamp`'s "engine", which
        # corpus-convert.py writes for the .docx half - a hash over EVERY engine source. The .txt
        # half excludes DocxWriter (regress.TXT_EXCLUDES), so the two ids are different numbers for
        # the same tree, and regress.py --stamp compares STATE-TXT.json's "engine" against the .txt
        # one. Measured 09 Dec: this wrote 11f0dad23f85d2d8 where the tree's .txt id was
        # 0fc48e588021e808, so `--apply` published a table and `regress.py --stamp --only txt`
        # refused it with "RANKING-TXT.csv is older than the last engine change" - and no amount of
        # re-scoring could satisfy it, because the id written here could never equal the id read
        # there. The canonical function is regress.engine_fingerprint("txt"); asking it is the same
        # question the gate asks.
        import importlib.util as _ilu
        _spec = _ilu.spec_from_file_location("_rg", os.path.join(HERE, "regress.py"))
        _rg = _ilu.module_from_spec(_spec)
        _spec.loader.exec_module(_rg)
        v = (_rg.engine_fingerprint("txt") or "").strip()
        if v:
            return v
    except Exception:
        pass
    try:
        import json as _json
        with open(os.path.join(REPO, "..", ".stamp"), encoding="utf-8") as fh:
            v = (_json.load(fh).get("engine") or "").strip()
        if v:
            return v
    except Exception:
        pass
    try:
        import hashlib as _hl
        d = os.path.join(REPO, "app", "src", "main", "java", "com", "kavopdf", "app", "engine")
        h = _hl.sha256()
        for n in sorted(os.listdir(d)):
            if n.endswith(".java"):
                h.update(n.encode())
                h.update(open(os.path.join(d, n), "rb").read())
        return h.hexdigest()[:16]
    except Exception:
        return ""


def verifier():
    spec = importlib.util.spec_from_file_location("v", os.path.join(HERE, "verify_txt.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def verifier_hash():
    """The identity of the thing that produced a score.

    A ROW SCORED BY AN OLDER verify_txt.py IS NOT A SCORE OF THIS ONE. done() reused every row in
    RESTAMP-TXT.jsonl, so a verifier fix changed nothing: on 25 Nov the t02 ruler was corrected and
    two documents went FAIL to PASS, and this tool still reported 202 clean because the 213 rows it
    reused had been written before the fix.

    Same discipline as .stamp for the engine: the score carries the identity of its producer, and a
    row whose producer has changed is re-scored rather than trusted.
    """
    import hashlib
    try:
        with open(os.path.join(HERE, "verify_txt.py"), "rb") as fh:
            return hashlib.sha256(fh.read()).hexdigest()[:16]
    except Exception:
        return ""


def done():
    """{document: row} for everything already scored by this run."""
    out = {}
    if not os.path.exists(NEW):
        return out
    for line in open(NEW, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        try:
            r = json.loads(line)
        except Exception:
            continue
        out[r["document"]] = r
    # THE CHECK HAS TO REMOVE THE ROW IT REFUSES. `continue` here was the last statement of the
    # loop, so it was a no-op: the row stayed in `out` and a document scored by an older
    # verify_txt.py was still counted as scored. Measured 24 Dec: after a verifier change,
    # `restamp_txt.py --run --force --budget 250` scored 0 documents in 23 s and answered
    # "every document is now scored", while all 45,745 records in RESTAMP-TXT.jsonl carried an
    # older verifier hash - so a verifier fix could never be measured, the same defect this
    # docstring's own paragraph says the verifier field was added to end.
    _vh = verifier_hash()
    for _d in [d for d, r in out.items() if (r.get("verifier") or "") != _vh]:
        del out[_d]
    return out


def universe(v):
    """The hash the marks are stamped with - the live check list, as the ratchet computes it."""
    import hashlib
    ids = sorted(v.CHECKS) if hasattr(v, "CHECKS") else []
    return hashlib.sha256(("|".join(ids)).encode()).hexdigest()[:12], len(ids)


def ensure_inputs():
    """Refuse to score against an empty sandbox. Nothing here can work without the corpus and the .txt.

    MEASURED 20 Nov IN A FRESH SANDBOX: this scored all 213 documents in zero seconds and wrote 213
    `{"error": "missing pdf or txt"}` records. It did not crash, it did not warn - it produced a file
    that looks like a completed measurement and is entirely errors, and every later run would then treat
    those 213 documents as "already scored".

    The corpus and the .txt both come from p2w.py: it builds the corpus from the corpus-v1 release, builds
    the engine, and calls ConvertOne, which writes BOTH formats into /scratch/work/p2w/out. So one run of
    p2w.py sets up this half as well - and this tool has to say so rather than quietly scoring nothing.
    """
    import glob as _g
    n_pdf = len(_g.glob(os.path.join(CORPUS, "*.pdf")))
    n_txt = len(_g.glob(os.path.join(OUT, "*.txt")))
    if n_pdf >= 200 and n_txt >= 200:
        return True
    print("refused: %d pdf in %s, %d .txt in %s" % (n_pdf, CORPUS, n_txt, OUT))
    print("  Both come from p2w.py: it builds the corpus from the corpus-v1 release, builds the engine,")
    print("  and calls ConvertOne, which writes the .docx AND the .txt into the same output directory.")
    print("  Run it first:")
    print("      cp benchmarks/p2w.py /scratch/work/ && python3 /scratch/work/p2w.py --validate")
    print("      python3 /scratch/work/p2w.py --budget 250      # repeat until it says complete")
    print("  Then come back to this tool. Scoring against an empty directory writes 213 errors that")
    print("  every later run will read as 'already scored'.")
    return False


def unpublished(rows, n):
    """True when this pass has a record for EVERY document and the table was not rewritten.

    A --run writes only txt/RESTAMP-TXT.jsonl. RANKING-TXT.csv is written by --apply. So the
    recipe that stops after --run leaves the published table holding the previous engine's
    numbers, and `regress.py --stamp --only txt` then stamps the NEW engine fingerprint onto it:
    the table then claims a measurement that was never published. Measured 01 Dec - the 01:11
    recipe omitted --apply, and the stamp is what the pre-commit hook reads.

    Detected without timestamps in the records: every document scored, and the jsonl newer than
    the table it has not been published into.
    """
    if not n or len(rows) < 1:
        return False
    seen = done()
    if any(r["document"] not in seen for r in rows):
        return False
    try:
        return os.path.getmtime(NEW) > os.path.getmtime(RANK) + 1.0
    except OSError:
        return False


def run(budget):
    if not ensure_inputs():
        return 3
    v = verifier()
    seen = done()
    rows = list(csv.DictReader(open(RANK, encoding="utf-8")))
    # A DOCUMENT IS RE-MEASURED WHEN ITS .txt CHANGED, NOT ONLY WHEN IT WAS NEVER MEASURED.
    #
    # This read `todo = [r for r in rows if r["document"] not in seen]`, so a document scored once was
    # skipped for ever. The fixer changes TxtWriter, ConvertOne writes new .txt files, and --run answers
    # "already scored: 213 | to do: 0" and measures nothing - so a .txt fix could never be seen, and the
    # .txt half could not improve by construction. That is why 46 documents have failed the same checks
    # for a month.
    #
    # Each record now carries the .txt file's size and mtime at the moment it was scored. A file that
    # differs from its record is re-measured. --force re-measures everything.
    force = "--force" in sys.argv
    def stale(r):
        d = r["document"]
        if force or d not in seen:
            return True
        rec = seen[d]
        path = os.path.join(OUT, d + ".txt")
        try:
            st = os.stat(path)
        except OSError:
            return True
        return (rec.get("txt_size") != st.st_size
                or abs((rec.get("txt_mtime") or 0) - st.st_mtime) > 1.0)
    todo = [r for r in rows if stale(r)]
    print("  already scored: %d | to do: %d" % (len(seen), len(todo)))
    t0 = time.time()
    f = open(NEW, "a", encoding="utf-8")
    n = 0
    for r in todo:
        if time.time() - t0 > budget:
            print("  budget reached after %d this call" % n)
            break
        d = r["document"]
        pdf = os.path.join(CORPUS, d + ".pdf")
        txt = os.path.join(OUT, d + ".txt")
        if not (os.path.exists(pdf) and os.path.exists(txt)):
            rec = {"document": d, "error": "missing pdf or txt"}
            f.write(json.dumps(rec) + "\n"); f.flush(); n += 1
            continue
        try:
            with contextlib.redirect_stderr(io.StringIO()):
                c = v.compare(pdf, txt)
            failed = sorted(k for k, (s, g, ok, a) in c.items() if a and not ok)
            _st = os.stat(txt)
            rec = {"document": d,
                 "verifier": verifier_hash(),
                   # TOTAL IS THE DENOMINATOR `abstained` IS COMPUTED FROM, AND THIS RECORD DID NOT
                   # CARRY IT. apply() reads `r.get("total") or (applicable + abstained)`, so with no
                   # `total` in the record the fallback fired and every document was published with
                   # abstained = 0 - the exact 23 Nov defect apply()'s own comment says was fixed,
                   # reintroduced by the producer a day later. Measured 01 Dec: a restamp of all 214
                   # rewrote 60 rows from "10,10,0,2" to "10,10,0,0", claiming two checks that never
                   # ran had passed. The abstention count is the difference between "passed every
                   # check it was offered" and "passed every check there is", and the charter says a
                   # document is judged on the checks it was actually given - so it must be published.
                   "total": len(c),
                   "applicable": sum(1 for k, (s, g, ok, a) in c.items() if a),
                   "passed": sum(1 for k, (s, g, ok, a) in c.items() if a and ok),
                   "failed": len(failed),
                   # THE PUBLISHED TABLE WRITES "-" FOR A DOCUMENT THAT FAILS NOTHING, and this
                   # producer wrote "". _ids() reads both as the empty set, so the meaning is the
                   # same - but the diff is not: re-stamping 214 documents with an empty cell
                   # rewrote all 210 clean rows, which buries the one row that really moved.
                   "failed_ids": " ".join(failed) or "-",
                   "txt_size": _st.st_size,
                   "txt_mtime": _st.st_mtime}
        except Exception as e:
            rec = {"document": d, "error": "%s: %s" % (type(e).__name__, e)}
        f.write(json.dumps(rec) + "\n"); f.flush(); n += 1
    f.close()
    print("  scored %d this call in %.0fs" % (n, time.time() - t0))
    if unpublished(rows, n):
        print("  REFUSED: every document is now scored in %s and %s was NOT rewritten."
              % (os.path.basename(NEW), os.path.basename(RANK)))
        print("  The published table still holds the previous numbers. Publish them:")
        print("      python3 tools/p2w-bench/restamp_txt.py --apply")
        print("  Exiting 2 rather than 0, because a stamp taken now would claim this table was")
        print("  measured on the engine in the tree, and it was not.")
        return 2
    return 0


def _ids(cell):
    """The check ids in a failed_ids cell.

    The published table writes a lone "-" for a document that fails nothing, and splitting that
    gives the set {"-"} - which is not a check id and which made the first version of this report
    announce 162 documents "newly clean" when every one of them had been clean all along. A
    placeholder is not a finding.
    """
    return {x for x in (cell or "").split() if x and x != "-"}


def report():
    seen = done()
    old = {r["document"]: r for r in csv.DictReader(open(RANK, encoding="utf-8"))}
    if len(seen) < len(old):
        print("  INCOMPLETE: %d of %d scored. Run --run again." % (len(seen), len(old)))
    better = worse = same = 0
    gained = []
    lost = []
    for d, r in seen.items():
        if "error" in r or d not in old:
            continue
        was = _ids(old[d]["failed_ids"])
        now = _ids(r["failed_ids"])
        if now < was:
            better += 1; gained.append((d, sorted(was - now)))
        elif now > was:
            worse += 1; lost.append((d, sorted(now - was)))
        else:
            same += 1
    print("  %d scored | %d documents newly clean, %d newly failing, %d unchanged"
          % (len(seen), better, worse, same))
    if gained:
        print("\n  NEWLY CLEAN (the old check was wrong about these):")
        for d, k in gained[:15]:
            print("    %-44s no longer fails %s" % (d[:44], ", ".join(k)))
    if lost:
        print("\n  NEWLY FAILING (the old check was too lenient):")
        for d, k in lost[:15]:
            print("    %-44s now fails %s" % (d[:44], ", ".join(k)))
    return 0


def apply():
    seen = done()
    old = {r["document"]: r for r in csv.DictReader(open(RANK, encoding="utf-8"))}
    missing = [d for d in old if d not in seen]
    if missing:
        print("  REFUSED: %d document(s) unscored, e.g. %s" % (len(missing), missing[:3]))
        print("  A partial pass must not become the baseline.")
        return 3
    fields = ["document", "applicable", "passed", "failed", "abstained", "failed_ids"]
    rows = []
    for d in old:                      # keep the published order
        r = seen[d]
        if "error" in r:
            print("  REFUSED: %s errored (%s)" % (d, r["error"]))
            return 3
        rows.append({"document": d, "applicable": r["applicable"], "passed": r["passed"],
                     "failed": r["failed"],
                       # ABSTAINED IS total - applicable, NOT applicable - passed.
                       # `applicable` is the number of checks that actually RAN, and `passed` + `failed`
                       # already add up to it - so `applicable - passed` was a second copy of the failure
                       # count wearing another name, and it read 0 whenever a document passed everything,
                       # however many checks had not run at all. Measured 23 Nov on 314_tender_rfp_boq:
                       # the ranking said 8 applicable, 8 passed, 0 abstained, and a live verify_txt.py
                       # run on the same pair said "8/12 applicable, 8 passed, 4 abstained". Four checks
                       # did not run on a bill of quantities. 12 - 8 = 4, which is what it now writes.
                       "abstained": max(0, (r.get("total") or (r["applicable"] + r.get("abstained", 0)))
                                        - r["applicable"]),
                     "failed_ids": r["failed_ids"]})
    # THE BASELINE IS A REFERENCE, NOT A MIRROR. This loop wrote the same rows to both files, so
    # every --apply overwrote the baseline with the current table. Measured 04 Dec: the two files
    # were byte-identical (same md5, same size, same mtime) and the baseline had exactly ONE commit
    # in its history - it had never held an older measurement. A "regression vs baseline" computed
    # from it can only ever say zero, because the thing it compares against moves with the thing it
    # compares.
    #
    # So the baseline is bootstrapped once and then left alone. A missing baseline is created from
    # this run; an existing one is never rewritten. To deliberately re-base - which throws away the
    # reference and must be a decision, not a side effect - delete the file and run --apply again.
    for path, tag in ((RANK, "RANKING-TXT.csv"), (BASELINE, "RANKING-TXT-BASELINE.csv")):
        if tag == "RANKING-TXT-BASELINE.csv" and os.path.exists(path):
            print("  kept %s (a baseline is a reference - delete it to re-base)" % tag)
            continue
        # Write to a temp beside the target and replace, so a crash mid-write cannot leave an
        # EMPTY table where the baseline used to be. That is not hypothetical: a NameError in
        # this function truncated both CSVs to zero bytes on 19 Nov, and the next --apply then
        # read an empty baseline and divided by zero.
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8", newline="") as f:
            # csv's default lineterminator is \r\n and THE PUBLISHED FILE IS ALREADY CRLF - so
            # the default is what keeps the diff to the rows that moved. Forcing "\n" here
            # rewrote all 213 lines and hid the thirteen real changes inside a whole-file diff.
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)
        os.replace(tmp, path)
        print("  wrote %s (%d rows)" % (tag, len(rows)))
    # THE CLASS TABLE IS BUILT FROM THIS CSV AND NOTHING ELSE, SO IT IS REFRESHED HERE.
    # Measured 28 Dec: RANKING-TXT.csv last moved on 26 Dec (Prakashan t12 FAIL->PASS) and
    # txt/DEFECT-CLASSES-TXT.md was still the 25 Dec build - 4 failing, t12 and t08 OPEN - so
    # classpick.py suggested `t12_word_invention, 2 documents` for a class whose CSV rows all
    # read failed=0. A run that took the suggestion would have worked a class with no document
    # in it. classify_txt.py writes the four records from RANKING-TXT.csv alone, so --apply is
    # the one place that can keep them from going stale again.
    try:
        import subprocess as _sp
        _r = _sp.run([sys.executable, os.path.join(HERE, "classify_txt.py")],
                     capture_output=True, text=True, timeout=180)
        if _r.returncode == 0:
            print("  refreshed the .txt class records (classify_txt.py)")
        else:
            print("  classify_txt.py exited %d - the class table is STALE: %s"
                  % (_r.returncode, (_r.stderr or _r.stdout).strip()[:200]))
    except Exception as e:
        print("  classify_txt.py not run: %s" % e)
    # ONE DEFINITION OF CLEAN, AND IT IS THE ONE THAT IS PRINTED. Computed here, before the state
    # write, so a failure inside that write cannot leave the print below without its numbers.
    _clean = sum(1 for r in rows if r["failed"] == 0 and r["applicable"] > 0)
    _nm = sum(1 for r in rows if r["applicable"] == 0)
    # THE ENGINE THIS MEASUREMENT WAS TAKEN WITH. Without it the .txt state could not say whether
    # its numbers belong to the tree, and round.py's release guard could never see a .txt change as
    # measured - the .docx state names its engine, so the fallback to the ledger was never reached.
    try:
        eng = _stamp_engine()
        st_path = os.path.join(HERE, "txt", "STATE-TXT.json")
        st = {}
        if os.path.exists(st_path):
            try:
                st = json.load(open(st_path, encoding="utf-8"))
            except Exception:
                st = {}
        # THE STATE FILE USED TO DISAGREE WITH THIS TOOL'S OWN OUTPUT. It wrote
        # `clean = sum(1 for r in rows if r["failed"] == 0)` while printing the honest split, so a
        # document with `applicable == 0` - one no check could judge - was counted as one that passed
        # everything. Measured 05 Dec: the file said clean 229 / 93.9% while the same process printed
        # "221 of 244 clean (90.6%), 8 not measured". The difference was the eight image-only scans.
        # `failed == 0` is TRUE when nothing ran; that is the false pass this whole file exists to
        # refuse. Both now read the one pair computed above.
        st["engine"] = eng
        # A TABLE'S ENGINE HASH DOES NOT DATE ITS INSTRUMENT.
        #
        # `engine` records which PdfEngine produced the .txt. It says nothing about which verify_txt.py
        # judged it. Measured 06 Dec, in the fixer's own words: "RANKING-TXT.csv was written 05 Dec on
        # the same txt engine but an older verify_txt.py; the instrument changed 06 Dec and nothing
        # re-scored." Twenty documents were carried as failing by an instrument that had already been
        # fixed, and the number that reached three reports was 224 clean when the truth was 231.
        #
        # So stamp the instrument too. A hash of the file that assigns the checks is the only thing that
        # can answer "was this table scored by the code that is in the tree".
        try:
            import hashlib as _hl
            _inst = os.path.join(HERE, "verify_txt.py")
            st["instrument"] = _hl.sha256(open(_inst, "rb").read()).hexdigest()[:16] \
                if os.path.exists(_inst) else ""
        except Exception:
            st["instrument"] = ""
        # THE TIMESTAMP MUST MOVE WHEN THE NUMBERS DO.
        #
        # This loaded the previous state and set engine, scored, clean, failing, pct and note - but never
        # `at`, so the file went on claiming the time of whatever wrote it first. Measured 08 Dec on commit
        # 155cce5a7: the table changed 233/11 -> 226/18 and `at` stayed "2026-12-07 23:00". The watchdog read
        # that pair as a real regression and blamed the engine for seven documents that were never failing;
        # a later write put 233/11 back under the same stamp. A table that can change its numbers while
        # keeping its measurement time is a table nobody can date.
        st["at"] = time.strftime("%Y-%m-%d %H:%M", time.gmtime(time.time() + 19800))
        st["scored"] = len(rows)
        st["clean"] = _clean
        st["not_measured"] = _nm
        st["failing"] = len(rows) - _clean - _nm
        st["pct"] = round(100.0 * _clean / len(rows), 1) if rows else 0.0
        # THE INHERITED `note` CARRIED HARD-CODED NUMBERS. It is loaded from the previous file and was
        # never rewritten, so it went on describing "220 clean, 16 failing" whatever this run measured.
        # A note that quotes figures is a figure; it has to be produced, not remembered.
        st["note"] = ("counted from RANKING-TXT.csv: %d rows, %d zero-applicable (not_measured), "
                      "%d clean, %d failing. Written by restamp_txt.py --apply; a document whose "
                      "applicable count is 0 is not counted clean, because failed==0 is true when "
                      "nothing ran." % (len(rows), _nm, _clean, len(rows) - _clean - _nm))
        json.dump(st, open(st_path, "w", encoding="utf-8"), indent=1)
        print("  wrote STATE-TXT.json (engine %s)" % eng)
    except Exception as e:
        print("  STATE-TXT.json not written: %s" % e)
    # A DOCUMENT NO CHECK COULD JUDGE IS NOT CLEAN. `failed == 0` is true when nothing ran, so the
    # 8 scanned documents (hand-note-*, scan-*) were counted as clean here while verify_txt.py's own
    # per-document line said "0/12 applicable ... NOT MEASURED". Measured 05 Dec: this line printed
    # "227 of 244 clean" when the honest split was 219 clean + 8 not measured. A clean count that
    # absorbs the unmeasured is the same false pass one level up.
    clean, not_measured = _clean, _nm
    print("  %d of %d clean (%.1f%%), %d not measured"
          % (clean, len(rows), 100.0 * clean / len(rows), not_measured))
    return 0


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--budget", type=int, default=260)
    ap.add_argument("--force", action="store_true", help="re-measure every document")
    a = ap.parse_args(argv)
    if a.run:    return run(a.budget)
    if a.report: return report()
    if a.apply:  return apply()
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
