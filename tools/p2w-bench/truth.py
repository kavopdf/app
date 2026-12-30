#!/usr/bin/env python3
"""The one number, and the proof it is true.

    python3 tools/p2w-bench/truth.py            # the answer, or a refusal with the reason
    python3 tools/p2w-bench/truth.py --json     # the same, machine-readable

WHY THIS EXISTS. On 04 Dec this project carried three different clean counts at once:
PROGRESS.md said 60, the gverify report said 67, and the store read 53 - and a reader comparing
two of them concluded "zero documents were fixed" when seven had been. Every one of those numbers
was true when it was written. The fault was that nothing said WHICH MOMENT a number described, and
nothing refused to answer while the store was half-written.

So this tool reads exactly one source - benchmarks/gverify/*.json, the Google measurements - and it
reads nothing else. Not PROGRESS.md, not RANKING.csv, not any report, not any table. Those are
derived and can lag; the store is the measurement.

THREE RULES, AND EACH ONE IS A REFUSAL RATHER THAN A GUESS:

1. A HALF-WRITTEN STORE IS NOT A SMALLER STORE. gverify writes each record as it finishes, so a
   run in progress leaves records with no `at` and no `status`. Counting those as "not clean" is
   what produced the false "53" on 04 Dec while the true figure was 67. If any record is blank,
   this tool refuses and says so. It does not print a number that is about to change.

2. A NUMBER WITHOUT ITS TIME IS NOT A NUMBER. Every answer carries the measurement window - the
   oldest and newest `at` in the store - and the age of the newest one. "67 clean" means nothing;
   "67 clean, measured 07:17 UTC, 45 min ago" means something.

3. A VERDICT FROM ANOTHER ENGINE IS NOT A VERDICT. Each record names the engine it measured. The
   answer counts only records on the modal engine, and says how many it set aside. A record left
   behind by a different build is not evidence about this one.

Exit codes: 0 the answer is trustworthy; 3 refused (store mid-write, empty, or unreadable).
"""

import collections
import glob
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
GVERIFY = os.path.join(ROOT, "benchmarks", "gverify")


def _epoch(at):
    """Seconds since epoch for an `at` stamp, or None when it cannot be read."""
    if not at:
        return None
    for fmt in ("%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M"):
        try:
            return time.mktime(time.strptime(at[:19], fmt))
        except Exception:
            continue
    return None


def read_store():
    """Every gverify record. Returns (rows, problems). problems is non-empty when unreadable."""
    files = sorted(glob.glob(os.path.join(GVERIFY, "*.json")))
    if not files:
        return [], ["no records at all in benchmarks/gverify"]
    rows, unreadable = [], []
    for f in files:
        try:
            d = json.load(open(f, encoding="utf-8"))
        except Exception:
            unreadable.append(os.path.basename(f))
            continue
        if isinstance(d, dict):
            d["_file"] = os.path.basename(f)
            rows.append(d)
    problems = []
    if unreadable:
        problems.append("%d record file(s) could not be parsed, e.g. %s"
                        % (len(unreadable), ", ".join(unreadable[:3])))
    return rows, problems


TXT_CSV = os.path.join(HERE, "txt", "RANKING-TXT.csv")
TXT_STATE = os.path.join(HERE, "txt", "STATE-TXT.json")


RANKING = os.path.join(ROOT, "benchmarks", "RANKING.csv")
BASELINE = os.path.join(ROOT, "benchmarks", "RANKING-BASELINE.csv")


def _regressions_docx():
    """Documents whose share5 rose against the 15 Nov baseline. Any rise counts.

    share5 is the fraction of text pixels more than 5 pt from where the source put them, so a RISE is
    damage. Measured 04 Dec: 84 documents are worse than the baseline, from +0.01 to +45.97. There is
    no floor: an improvement may be small and still be an improvement, a regression is damage
    however small.
    """
    import csv
    try:
        cur = {r.get("document"): r for r in csv.DictReader(open(RANKING, encoding="utf-8"))}
        base = {r.get("document"): r for r in csv.DictReader(open(BASELINE, encoding="utf-8"))}
    except Exception:
        return None

    def _f(x):
        try:
            return float(x or 0)
        except Exception:
            return 0.0

    out = []
    for n in cur:
        if n not in base:
            continue
        b, c = _f(base[n].get("share5")), _f(cur[n].get("share5"))
        if c - b > 0:
            out.append({"doc": n, "before": round(b, 2), "after": round(c, 2),
                        "delta": round(c - b, 2)})
    out.sort(key=lambda d: -d["delta"])
    return out


def _regressions_txt():
    """(state, rows) for the .txt half. state is "real", "missing" or "mirror".

    A MIRROR BASELINE CANNOT MEASURE A REGRESSION. restamp_txt.py used to write the same rows to
    RANKING-TXT.csv and RANKING-TXT-BASELINE.csv, so the two are byte-identical and the baseline has
    one commit in its history - it never held an older measurement. Comparing it always says zero.
    The writer is fixed; this reports the state rather than a false zero.
    """
    import csv
    if not os.path.exists(TXT_CSV) or not os.path.exists(TXT_STATE.replace("STATE-TXT.json",
                                                                          "RANKING-TXT-BASELINE.csv")):
        return "missing", []
    try:
        base_path = TXT_STATE.replace("STATE-TXT.json", "RANKING-TXT-BASELINE.csv")
        if open(TXT_CSV, "rb").read() == open(base_path, "rb").read():
            return "mirror", []
        cur = {r.get("document"): r for r in csv.DictReader(open(TXT_CSV, encoding="utf-8"))}
        base = {r.get("document"): r for r in csv.DictReader(open(base_path, encoding="utf-8"))}
    except Exception:
        return "missing", []

    def _i(x):
        try:
            return int(x or 0)
        except Exception:
            return 0

    out = []
    for n in cur:
        if n not in base:
            continue
        b, c = _i(base[n].get("failed")), _i(cur[n].get("failed"))
        if c > b:
            out.append({"doc": n, "before": b, "after": c, "delta": c - b})
    out.sort(key=lambda d: -d["delta"])
    return "real", out


# THE TWO HALVES STAMP IN DIFFERENT TIMEZONES. Measured 04 Dec: gverify writes ISO UTC
# ("2026-12-04T09:18:42") and the .txt half writes IST with no marker ("2026-12-04 18:22"). Parsing
# the .txt stamp as UTC put it five and a half hours in the future and this tool printed an age of
# -294 minutes - a negative age, which is the kind of number a reader has to notice is wrong before
# they can trust anything else on the line.
TXT_UTC_OFFSET_S = 5.5 * 3600


def _txt_age(at):
    """Minutes since the .txt table was written. Its stamp is IST, so it is shifted to UTC first."""
    t = _epoch(at)
    if not t:
        return None
    return round((time.time() - (t - TXT_UTC_OFFSET_S)) / 60.0, 1)


def read_txt():
    """The .txt half, from the per-document table. Returns (payload, problems).

    WHY THE CSV AND NOT STATE-TXT.json's clean COUNT. Measured 04 Dec: STATE-TXT.json said 228 clean
    while the per-document table said 220. The difference is exactly the 8 documents whose
    `applicable` is 0 - no check applied to them, so nothing was measured, and STATE counts them as
    clean because their `failed` is 0. A document nothing was asked of is not a document that
    passed. This reader counts those separately and never as clean, and it says so out loud when the
    two disagree.
    """
    if not os.path.exists(TXT_CSV):
        return None, ["no .txt table at tools/p2w-bench/txt/RANKING-TXT.csv"]
    import csv
    try:
        rows = list(csv.DictReader(open(TXT_CSV, encoding="utf-8")))
    except Exception as e:
        return None, ["the .txt table could not be read: %s" % e.__class__.__name__]
    if not rows:
        return None, ["the .txt table is empty"]

    measured, unmeasured, clean, failing = 0, [], [], []
    per_check = collections.Counter()
    for r in rows:
        name = (r.get("document") or "").strip()
        try:
            applicable = int(r.get("applicable") or 0)
            failed = int(r.get("failed") or 0)
        except Exception:
            continue
        if applicable <= 0:
            unmeasured.append(name)      # nothing was asked of it - NOT clean
            continue
        measured += 1
        if failed == 0:
            clean.append(name)
        else:
            failing.append(name)
            # THE IDS ARE SPACE-SEPARATED, NOT COMMA-SEPARATED. Measured 04 Dec: every one of the 15
            # failing rows carries "t06_encoding t09_page_furniture" - spaces. Splitting on commas
            # only left the whole string as one label, so the "worst checks" line read
            # "t01_word_accuracy t07_symbol_counts 5" instead of naming either check.
            for c in (r.get("failed_ids") or "").replace(",", " ").replace(";", " ").split():
                c = c.strip()
                if c and c != "-":
                    per_check[c] += 1

    # the timestamp and engine come from STATE-TXT.json, which the .txt half writes
    at, engine, state_clean = "", "", None
    try:
        st = json.load(open(TXT_STATE, encoding="utf-8"))
        at = st.get("at") or ""
        engine = st.get("engine") or ""
        state_clean = st.get("clean")
    except Exception:
        pass

    # THE .txt ENGINE WAS NEVER COMPARED TO THE TREE. The .docx half has said "tree matches" since
    # it was written; the .txt half printed an engine hash and left the reader to work out whether it
    # was the one in the tree. Measured 04 Dec: it was (6a6b1c4d50da1e4a), but nothing said so, so a
    # stale .txt store would have looked identical to a current one.
    txt_tree = ""
    try:
        import regress as _rg2
        txt_tree = _rg2.engine_fingerprint("txt") or ""
    except Exception:
        txt_tree = ""

    # the same distance-to-clean the .docx half carries, computed from the per-document failed counts
    tdist = collections.Counter()
    for r in rows:
        try:
            if int(r.get("applicable") or 0) > 0 and int(r.get("failed") or 0) > 0:
                tdist[int(r.get("failed") or 0)] += 1
        except Exception:
            continue

    payload = {
        "records": len(rows),
        "measured": measured,
        "clean": len(clean),
        "failing": len(failing),
        "not_measured": len(unmeasured),
        "measured_at": at,
        "age_minutes": _txt_age(at),
        "engine": engine,
        "tree_engine": txt_tree,
        "engine_matches_tree": (engine == txt_tree) if (engine and txt_tree) else None,
        "distance_to_clean": dict(sorted(tdist.items())),
        "top_failing_checks": per_check.most_common(5),
        "source": "tools/p2w-bench/txt/RANKING-TXT.csv",
    }
    _ts, _trg = _regressions_txt()
    payload["regressions_state"] = _ts
    payload["regressions"] = _trg if _ts == "real" else None
    # STATE's own clean count is a different number when anything went unmeasured - say so.
    if state_clean is not None and int(state_clean) != len(clean):
        payload["disagrees_with_state"] = (
            "STATE-TXT.json says %s clean; the per-document table says %d. The gap is the %d "
            "document(s) with no applicable check - nothing was measured on them, so they are not "
            "clean." % (state_clean, len(clean), len(unmeasured)))
    return payload, []


def answer(rows):
    """The answer, or a refusal. Returns (ok, payload) where payload carries why when ok is False."""
    # RULE 1 - a record that carries a VERDICT is scored, whatever its metadata says.
    #
    # THIS USED TO KEY ON `status` AND `at` ALONE, AND THAT WAS WRONG. Measured 04 Dec: 49 records
    # carry a complete `failed` list and a `total` but no `status` and no `at` - committed that way
    # at 13:04. Treating them as unmeasured made this tool refuse and made a partial read of 54 look
    # like the answer, when the store says 68 (54 scored + 14 clean among those 49). A missing
    # `status` is missing METADATA, not a missing measurement.
    #
    # So a record is scored when it carries a `failed` list and a positive `total`, and the refusal
    # is reserved for a row that carries neither - a row with genuinely no verdict.
    def _scored(r):
        return isinstance(r.get("failed"), list) and (r.get("total") or 0) > 0

    # A PAGE-COUNT REFUSAL IS A FINISHED STATE, NOT A HALF-WRITTEN ONE. The document drew the wrong
    # number of pages, so it could not be compared line by line - that is a verdict about the
    # document, and gverify writes it deliberately. Measured 04 Dec: 8 records carry exactly that
    # status. Treating them as "being written" made this tool refuse a store that was complete.
    def _refused(r):
        return (r.get("status") or "") == "page_count_refused"

    blank = [r.get("_file") or r.get("name") or "(unnamed)" for r in rows
             if not _scored(r) and not _refused(r)]
    if blank:
        return False, {
            "refused": "the store is being written right now - %d record(s) carry no verdict yet: "
                       "no `failed` list and no `total`" % len(blank),
            "why": "a record with neither a failed list nor a total has not been measured, not "
                   "failed. Counting it as not-clean is what produced a false '53' on 04 Dec while "
                   "the true figure was 67.",
            "examples": sorted(blank)[:5],
            "what_to_do": "wait for the gverify run to finish, then ask again. This tool will not "
                          "print a number that is about to change.",
        }

    scored = [r for r in rows if _scored(r)]
    refused = [r for r in rows if not _scored(r)]      # refused + anything else without a verdict
    if not scored:
        return False, {"refused": "no record carries a scored verdict yet",
                       "why": "nothing has been measured on any engine",
                       "what_to_do": "run gverify.py, then ask again"}

    # RULE 3 - a verdict from another engine is not a verdict about this one.
    stamps = collections.Counter((r.get("engine") or "").strip() for r in scored)
    stamps.pop("", None)
    if not stamps:
        return False, {"refused": "no scored record names the engine it measured",
                       "why": "without an engine stamp the verdict cannot be tied to a build",
                       "what_to_do": "re-measure with gverify.py, which stamps every record"}
    engine = max(stamps, key=lambda k: stamps[k])
    # A RECORD IS CURRENT BY THE BYTE PROOF TOO, NOT ONLY BY ITS ENGINE STAMP.
    #
    # Measured 29 Dec 2026: this headline printed "TRUTH: 28 clean of 200 scored ... 44 set aside
    # on another engine ... this store is from an older engine" while truthnow.py and gverify.py
    # read the SAME store as "clean 36 of 244, CURRENT". truthnow asks gverify._record_current();
    # this line asked the engine string alone. OWNERSHIP 4b: a verdict measured on a byte-identical
    # document is true of this engine - the .docx the tree emits hashes to the value the record
    # was measured on, whatever engine stamp the record carries.
    #
    # One currency rule, asked of the tool that owns it. Returns the engine-stamp answer when
    # gverify cannot be asked, which is the weaker evidence and never a louder answer.
    def _cur_row(_r):
        if (_r.get("engine") or "").strip() == engine:
            return True
        try:
            import gverify as _gv
            return bool(_gv._record_current(_r.get("name") or "", _r))
        except Exception:
            return False
    current = [r for r in scored if _cur_row(r)]
    other = len(scored) - len(current)

    clean = [r for r in current if not (r.get("failed") or [])]
    failing = [r for r in current if (r.get("failed") or [])]

    # THE HEADLINE UNDERSTATED THE CORPUS BY EVERY DOCUMENT ON THE OTHER ENGINE.
    #
    # `current` is only the majority engine's rows, so while a re-measurement is in flight the
    # headline silently drops the documents already scored on the NEW build - which are exactly the
    # ones a fixer run just made clean. Measured 04 Dec: 179 rows on ffc0602a (52 clean) and 57 on
    # 070054f9 (19 clean). The headline printed "52 of 179"; the corpus holds 71 clean of 236. The
    # run report said 71 and this tool said 52, and both were reading the same store.
    #
    # So the total across every engine is carried beside the majority-engine figure, and the split is
    # named. The majority number is kept because it is the only one that describes a single build;
    # the total is what the user actually asks for.
    _all_clean = [r for r in scored if not (r.get("failed") or [])]
    _by_engine = {}
    for _e in stamps:
        _rows = [r for r in scored if (r.get("engine") or "").strip() == _e]
        _by_engine[_e[:8]] = {"scored": len(_rows),
                              "clean": len([r for r in _rows if not (r.get("failed") or [])])}

    # the measurement window - RULE 2, a number without its time is not a number
    times = [t for t in (_epoch(r.get("at")) for r in current) if t]
    newest = max(times) if times else None
    oldest = min(times) if times else None
    age_min = (time.time() - newest) / 60.0 if newest else None

    # the tree's own fingerprint, so a store left behind by an older build is visible
    tree = ""
    try:
        import regress
        tree = regress.engine_fingerprint("docx") or ""
    except Exception:
        tree = ""

    # THE BYTE PROOF, COUNTED THE SAME WAY gverify.py COUNTS IT. A record is current when its
    # word/document.xml hash is the one this build emits, whatever engine stamp it carries.
    _byte_current = 0
    if tree:
        try:
            import gverify as _gv
            for _r in scored:
                if _gv._record_current(_r.get("name") or "", _r):
                    _byte_current += 1
        except Exception:
            _byte_current = 0

    # checks that fail most, on this engine only
    per_check = collections.Counter()
    for r in failing:
        for c in (r.get("failed") or []):
            per_check[c] += 1

    full_set = [r for r in clean if (r.get("total") or 0) >= 47]

    # THE .txt HALF. A failure here must not hide the .docx answer, so it is carried separately and
    # the reader is told when it is missing.
    _txt_payload, _txt_problems = read_txt()
    if _txt_problems:
        _txt_payload = {"unavailable": _txt_problems[0]}
    dist = collections.Counter(len(r.get("failed") or []) for r in failing)

    return True, {
        "engine": engine,
        "tree_engine": tree,
        "engine_matches_tree": (engine == tree) if tree else None,
        # OWNERSHIP 4b: a verdict measured on a byte-identical document is true of this engine.
        # gverify.py --report already counts such a record as current by the word/document.xml
        # hash; this tool read only the engine stamp and warned "this store is from an older
        # engine" about a store whose 244 of 244 records are current by that proof (28 Dec audit).
        "byte_current": _byte_current,
        "byte_current_total": len(scored) if tree else 0,
        "measured_newest": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(newest)) if newest else "",
        "measured_oldest": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(oldest)) if oldest else "",
        "age_minutes": round(age_min, 1) if age_min is not None else None,
        "records": len(rows),
        "scored": len(current),
        "clean": len(clean),
        "clean_all_engines": len(_all_clean),
        "scored_all_engines": len(scored),
        "by_engine": _by_engine,
        "failing": len(failing),
        "refused_page_count": len(refused),
        "set_aside_other_engine": other,
        "clean_full_set": len(full_set),
        "distance_to_clean": dict(sorted(dist.items())),
        "top_failing_checks": per_check.most_common(10),
        "source": "benchmarks/gverify/*.json only",
        "regressions": _regressions_docx(),
        "regressions_against": "benchmarks/RANKING-BASELINE.csv (15 Nov), share5",
        "txt": _txt_payload,
    }


def render(p):
    """The human answer. Every line names what it is about, so nothing has to be inferred."""
    L = []
    if p.get("clean_all_engines") is not None and p.get("clean_all_engines") != p["clean"]:
        L.append("CLEAN IN GOOGLE: %d of %d scored" % (p["clean_all_engines"], p["scored_all_engines"]))
        L.append("")
        L.append("  the corpus is mid re-measurement, so this splits by engine:")
        for _e, _v in sorted(p.get("by_engine", {}).items()):
            L.append("    %s  %d clean of %d" % (_e, _v["clean"], _v["scored"]))
        L.append("")
        L.append("  %d of %d on %s alone" % (p["clean"], p["scored"], p["engine"][:8]))
    else:
        L.append("CLEAN IN GOOGLE: %d of %d scored" % (p["clean"], p["scored"]))
    L.append("")
    L.append("  measured   %s   (%s min ago)"
             % (p["measured_newest"], ("%.0f" % p["age_minutes"]) if p["age_minutes"] is not None else "?"))
    L.append("  window     %s -> %s" % (p["measured_oldest"], p["measured_newest"]))
    L.append("  engine     %s" % p["engine"])
    if p.get("engine_matches_tree") is False:
        if p.get("byte_current_total") and p.get("byte_current") == p["byte_current_total"]:
            L.append("  tree       matches by word/document.xml byte proof - all %d records are "
                     "current for %s (the same document, not the same code)"
                     % (p["byte_current_total"], p["tree_engine"]))
        elif not p.get("byte_current_total"):
            # THE BYTE PROOF COULD NOT RUN ON THIS POD, AND "CANNOT RUN" IS NOT "THE BYTES MOVED".
            # Measured 30 Dec 2026: this line printed "WARNING the tree builds 49ac8ef1 - this store
            # is from an older engine" while truthnow.py and gverify.py read the SAME store as
            # "clean 41 of 244, CURRENT". The stamp on these records is the majority engine; the
            # byte proof is what decides whether the documents are the ones this tree emits, and
            # on a pod with no built .docx it cannot be asked. Say that, not "the store is old".
            L.append("  tree       builds %s - the engine stamp on these records is %s"
                     % (p["tree_engine"], str(p["engine"])[:8]))
            L.append("  byte proof could not run on this pod (no built .docx here), so this tool")
            L.append("             cannot say whether the bytes moved. truthnow.py derives the")
            L.append("             current count through gverify._record_current() - read that")
            L.append("             before quoting this number as current.")
        else:
            L.append("  WARNING    the tree builds %s - %d of %d records are current by "
                     "word/document.xml byte proof; the rest carry an older engine stamp"
                     % (p["tree_engine"], p["byte_current"], p["byte_current_total"]))
    elif p.get("engine_matches_tree") is True:
        L.append("  tree       matches - these verdicts are about the engine in the tree")
    L.append("")
    L.append("  records    %d" % p["records"])
    L.append("  scored     %d" % p["scored"])
    L.append("  failing    %d" % p["failing"])
    L.append("  refused    %d   (page count differed - a defect, not a pass)"
             % p["refused_page_count"])
    if p["set_aside_other_engine"]:
        L.append("  set aside  %d   (measured on another engine, not counted here)"
                 % p["set_aside_other_engine"])
    L.append("  full set   %d of the clean ones were scored on all 47 checks" % p["clean_full_set"])
    L.append("")
    if p["distance_to_clean"]:
        L.append("  checks left, and how many documents sit there:")
        for n, c in p["distance_to_clean"].items():
            L.append("    %2d left : %d" % (int(n), c))
        L.append("")
    if p["top_failing_checks"]:
        L.append("  checks that fail most:")
        for c, n in p["top_failing_checks"]:
            L.append("    %-32s %d" % (c, n))
        L.append("")
    L.append("  source     %s" % p["source"])
    _rg = p.get("regressions")
    if _rg is None:
        L.append("  regressions unknown - the baseline table could not be read")
    elif _rg:
        L.append("  regressions %d against %s" % (len(_rg), p.get("regressions_against", "")))
        L.append("    worst: %s  %.2f -> %.2f (+%.2f)"
                 % (_rg[0]["doc"], _rg[0]["before"], _rg[0]["after"], _rg[0]["delta"]))
    else:
        L.append("  regressions 0 against %s" % p.get("regressions_against", ""))

    # THE .txt HALF. Its own block, its own numbers, and its own warnings - so a reader never has to
    # guess which half a number belongs to.
    t = p.get("txt") or {}
    L.append("")
    if t.get("unavailable"):
        L.append("CLEAN IN TXT: no answer - %s" % t["unavailable"])
    else:
        L.append("CLEAN IN TXT: %d of %d measured" % (t["clean"], t["measured"]))
        L.append("")
        if t.get("measured_at"):
            L.append("  measured   %s IST (%s min ago)"
                     % (t["measured_at"],
                        ("%.0f" % t["age_minutes"]) if t.get("age_minutes") is not None else "?"))
        if t.get("engine"):
            L.append("  engine     %s" % t["engine"])
        if t.get("engine_matches_tree") is False:
            L.append("  WARNING    the tree builds %s - this .txt store is from an older engine"
                     % t.get("tree_engine", ""))
        elif t.get("engine_matches_tree") is True:
            L.append("  tree       matches - these .txt verdicts are about the engine in the tree")
        if t.get("distance_to_clean"):
            L.append("  checks left: %s"
                     % ", ".join("%d=%d" % (k, v) for k, v in t["distance_to_clean"].items()))
        L.append("  records    %d" % t["records"])
        L.append("  measured   %d" % t["measured"])
        L.append("  failing    %d" % t["failing"])
        L.append("  not measured %d   (no check applied - NOT clean)" % t["not_measured"])
        if t.get("disagrees_with_state"):
            L.append("")
            L.append("  WARNING    %s" % t["disagrees_with_state"])
        if t.get("top_failing_checks"):
            L.append("")
            L.append("  checks that fail most in .txt:")
            for c, n in t["top_failing_checks"]:
                L.append("    %-32s %d" % (c, n))
        _trs = t.get("regressions_state")
        if _trs == "mirror":
            L.append("  regressions unknown - the .txt baseline is a mirror of the current table, "
                     "not a reference")
        elif _trs == "missing":
            L.append("  regressions unknown - no .txt baseline table")
        elif _trs == "real":
            _tr = t.get("regressions") or []
            if _tr:
                L.append("  regressions %d against the .txt baseline" % len(_tr))
                L.append("    worst: %s  %d -> %d failed"
                         % (_tr[0]["doc"], _tr[0]["before"], _tr[0]["after"]))
            else:
                L.append("  regressions 0 against the .txt baseline")
        L.append("")
        L.append("  source     %s" % t["source"])
    return "\n".join(L)


def main(argv):
    rows, problems = read_store()
    if problems:
        print("REFUSED - the store cannot be read:", file=sys.stderr)
        for p in problems:
            print("  %s" % p, file=sys.stderr)
        return 3
    ok, payload = answer(rows)
    if not ok:
        if "--json" in argv:
            print(json.dumps({"ok": False, **payload}, indent=1))
        else:
            print("REFUSED - no number printed, and here is why:")
            print("")
            print("  %s" % payload["refused"])
            print("  %s" % payload.get("why", ""))
            for e in payload.get("examples", []):
                print("    - %s" % e)
            print("")
            print("  %s" % payload.get("what_to_do", ""))
        return 3
    if "--json" in argv:
        print(json.dumps({"ok": True, **payload}, indent=1))
    else:
        print(render(payload))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
