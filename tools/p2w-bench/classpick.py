#!/usr/bin/env python3
"""Which class this run works on. Rotation, by how many documents each one costs.

    python3 tools/p2w-bench/classpick.py            # the class to take, and why
    python3 tools/p2w-bench/classpick.py --json     # the same, machine-readable
    python3 tools/p2w-bench/classpick.py --status   # where the rotation stands

THE RULE, in the user's words (20 Nov):

    "ek class me jab tak improvement ho raha hai tab tak kaam hota rahe agar kisi class me poore ek
     run me multiple attempt try karne ke baad bhi ek bhi documents improvement nhi ho raha hai toh
     next turn me dusre sabse jyada documents wale class par kaam ho aur yeh silsila rotation based
     chalna chahiye"

So: ranked by documents, biggest first. Stay on a class while it is producing movement. When a whole
run of attempts on it produced nothing, move to the next class in the ranking. When the ranking runs
out, wrap round and start again - a class that failed once is not a class that failed for ever, and the
engine will have changed by the time it comes round.

WHY NOT ALWAYS THE EASIEST. The handoff on 20 Nov said take 25_invisible_text because its LibreOffice
tail is one document and the gate therefore cannot refuse it. That is a good first pick and a bad
policy: if every run takes the easiest class, the hard ones are never touched and the corpus never
finishes. The rotation starts at the biggest and moves on when a class stalls, which reaches the easy
ones early anyway - 25_invisible_text is the seventh biggest - without ever abandoning the hard ones.

WHERE THE EVIDENCE COMES FROM. benchmarks/DEFECT-CLASSES-GOOGLE.md for the ranking (Google's counts,
because Google is the renderer the user opens), and ATTEMPTS.json for what has actually been tried -
`moved` is how many documents an attempt improved, and it is the only honest measure of progress.
"""
import json, os, sys
from datetime import datetime, timezone, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
IST = timezone(timedelta(hours=5, minutes=30))

CLASSES = os.path.join(ROOT, "benchmarks", "DEFECT-CLASSES-GOOGLE.md")
CLASSES_TXT = os.path.join(HERE, "txt", "DEFECT-CLASSES-TXT.md")
ATTEMPTS = os.path.join(HERE, "ATTEMPTS.json")
ROTATION = os.path.join(HERE, "ROTATION.json")
GV = os.path.join(ROOT, "benchmarks", "gverify")
GV_LO = os.path.join(ROOT, "benchmarks", "gverify-lo")


def refusals():
    """(google_refused, google_measured, lo_refused, lo_measured), read from the two stores.

    STAGE A IS THE USER'S FIRST ORDER AND THIS TOOL WAS POINTING PAST IT.

    User, 10 Dec: "1. pahle google render par aur LO par refusal zero ho jaaye 2. wo sabhi pending kaam
    khatam ho jaaye jiske baad new documents fixing start ho jaaye 3. new documents fixing start ho
    jaaye". While either refusal count is above zero, the ONLY legal row is `00_page_count`
    `[page-count]` - OWNERSHIP.md §4 says so in the same words.

    Measured 15 Dec: both counts were above zero (Google 9 of 146 measured, LibreOffice 3 of 244) and
    this tool answered `refused: PENDING FIRST: 52 item(s) you can close` - which sends a run at the
    pending list, the work the order says comes SECOND. A gate that refuses the only legal row and
    points at an illegal one is worse than no gate: it is obeyed.

    A refusal is counted whatever engine its record carries. That is deliberate and it is the
    conservative direction: a record on an older engine may already be fixed, and the cost of
    believing it is one run spent on a page-count row, which is what STAGE A asks for anyway.
    """
    try:
        import gverify as _gv
        tree = _gv._engine_now()
    except Exception:
        tree = None

    def _count(path):
        """(refused, records, CURRENT on the engine in the tree, refused among those).

        "CURRENT" IS NOT "CARRIES THE ENGINE STAMP", AND THIS TOOL PRINTED THE STAMP COUNT.
        Measured 17 Dec: `gverify.py --report` read `google 236 of 236, libreoffice 244 of 244`
        current, while this line read "0 of the 244 rows are on the engine in the tree" - because
        a record is also current when its `word/document.xml` hash is the one this build emits,
        and for 236 of the Google rows that is the reason. The 15:08 watchdog read this same 0 and
        concluded "the instrument is one engine behind", which is a run spent on the wrong
        question. The test below is gverify's own `_record_current`, so the two tools cannot
        disagree about what current means.
        """
        n = m = t = nt = 0
        try:
            for f in os.listdir(path):
                if not f.endswith(".json"):
                    continue
                try:
                    j = json.load(open(os.path.join(path, f), encoding="utf-8"))
                except Exception:
                    continue
                if not isinstance(j, dict) or "checks" not in j and "total" not in j:
                    continue
                m += 1
                ref = j.get("status") == "page_count_refused"
                if ref:
                    n += 1
                try:
                    cur = _gv._record_current(f[:-5], j)
                except Exception:
                    cur = bool(tree and (j.get("engine") or "")[:16] == tree[:16])
                if cur:
                    t += 1
                    if ref:
                        nt += 1
        except Exception:
            return 0, 0, 0, 0
        return n, m, t, nt
    g, gm, gt, gt_r = _count(GV)
    l, lm, lt, lt_r = _count(GV_LO)
    return {"google": g, "google_rows": gm, "google_tree": gt, "google_tree_refused": gt_r,
            "lo": l, "lo_rows": lm, "lo_tree": lt, "lo_tree_refused": lt_r}

LEVERAGE_RATIO = 3.0
MIN_ATTEMPTS_FOR_A_VERDICT = 2


def now_str():
    return datetime.now(IST).strftime("%Y-%m-%d %H:%M")


def load(path, default):
    try:
        return json.load(open(path, encoding="utf-8"))
    except Exception:
        return default


def save(path, obj):
    tmp = path + ".tmp"
    json.dump(obj, open(tmp, "w", encoding="utf-8"), indent=1)
    os.replace(tmp, path)


def ranking():
    """[(class, google_docs)] biggest first, from the capability table.

    READ THE COLUMN BY ITS HEADER, NEVER BY ITS POSITION.

    This read c[5] because the table had six columns and google was the sixth. On 21 Nov a `status`
    column was added for round.py's open_classes(), the table became seven columns, and c[5] silently
    became `libreoffice` instead of `google`. Nothing crashed. The rotation simply started ranking by
    the renderer nobody opens - 60_text_column_right_edge at 28 instead of 57, 18_displacement at 19
    instead of 125 - and the two largest classes, 32_stroke_lines at 145 and 05_chars_extra at 141,
    fell off the top of the list entirely. A positional read of a table someone else edits is a bug
    waiting for an edit.
    """
    out = []
    if not os.path.exists(CLASSES):
        return out
    col = None
    for line in open(CLASSES, encoding="utf-8"):
        cells = [x.strip() for x in line.strip().strip("|").split("|")]
        if col is None:
            # the header row: find where `google` sits
            if "google" in [c.lower() for c in cells]:
                col = [c.lower() for c in cells].index("google")
            continue
        if not line.startswith("| `") or col >= len(cells):
            continue
        name = cells[0].strip("` ")
        try:
            out.append((name, int(cells[col].strip("*"))))
        except ValueError:
            continue
    return sorted(out, key=lambda x: -x[1])


def ranking_txt():
    """[(check, documents)] for the .txt half, biggest first.

    Read by header, for the same reason as ranking() above: a status column was added to this table on
    21 Nov and a positional read would have started counting the wrong cell the moment anyone added one
    more.
    """
    out = []
    if not os.path.exists(CLASSES_TXT):
        return out
    col = None
    for line in open(CLASSES_TXT, encoding="utf-8"):
        cells = [x.strip() for x in line.strip().strip("|").split("|")]
        if col is None:
            if "documents" in [c.lower() for c in cells]:
                col = [c.lower() for c in cells].index("documents")
            continue
        if not line.startswith("| `") or col >= len(cells):
            continue
        try:
            out.append((cells[0].strip("` "), int(cells[col].strip("*"))))
        except ValueError:
            continue
    return sorted(out, key=lambda x: -x[1])


def _at_iso(at, year):
    """Normalise a history `at` to the ISO form the `since` comparison expects.

    MEASURED 30 Dec 2026: 9 of 655 history records carry "30 Dec 04:27" (day-month, no year)
    instead of "2026-12-30 04:27", and a plain string compare against an ISO `since` puts five of
    them on the WRONG side - "29 Dec 23:33" >= "2026-12-30 15:05" is True because '3' > '2'. So
    attempts_for(18_displacement, "2026-12-30 15:05") returned n=1 where the true answer is 0, and
    that phantom row was read by _pick's open-LEAD loop as a lead that does not exist. Four more
    compare the other way and drop a real record from every since-window.
    """
    if not at or at[:4].isdigit():
        return at
    try:
        import datetime as _dt
        return "%d-%s" % (int(year), _dt.datetime.strptime(at, "%d %b %H:%M").strftime("%m-%d %H:%M"))
    except Exception:
        return at


def attempts_for(cls, since=None):
    """The attempts recorded on a class, optionally only those at or after `since`."""
    d = load(ATTEMPTS, {})
    rec = d.get(cls) or d.get(TXT_CHECK_LEDGER.get(cls, ""), {}) or {}
    h = rec.get("history") or []
    if since:
        _y = since[:4] if since[:4].isdigit() else "2026"
        h = [x for x in h if (_at_iso(x.get("at") or "", _y) or "") >= since]
    return h


# TWO NAMES FOR ONE ROW, AND THE ROTATION ONLY EVER LOOKED UP ONE OF THEM.
#
# Measured 28 Dec 2026 on this tree: `classpick.py` suggested `t15_page_width` as the next .txt
# class, and its reason said "nothing recorded on it since 2026-12-28 13:08 yet". skip.py had closed
# that row 22 days earlier - three attempts, three refutations, state skipped - but the record sits
# in ATTEMPTS.json under TXT_PAGE_WIDTH, so attempts_for('t15_page_width') read a zero-length
# history and the rotation believed the class had never been tried. The same call returned
# `04_chars_missing` for the .docx half the run after skip.py marked it SKIPPED at 3 of 3.
#
# classpick's `dead` set was ROTATION.json's `exhausted` dict, which holds two entries; skip.py's
# ledger holds 92 skipped rows. A class skip.py has skipped is not work, so it is dead here too.
#
# The map is only for a check whose ledger key is a different string. It is a rename, not a guess:
# the TXT_PAGE_WIDTH record's own history is the t15_page_width work (its reasons name t15).
TXT_CHECK_LEDGER = {
    "t15_page_width": "TXT_PAGE_WIDTH",
}


def skipped_classes():
    """{class: why} for every row skip.py has marked skipped, keyed as the ranking names it.

    Read live from ATTEMPTS.json, which is where skip.py keeps its state (skip.py: PATH).
    """
    d = load(ATTEMPTS, {})
    out = {}
    if isinstance(d, dict):
        for k, v in d.items():
            if isinstance(v, dict) and v.get("state") == "skipped":
                out[k] = "skip.py skipped this class: %s" % (v.get("why") or "no reason recorded")
    for check, key in TXT_CHECK_LEDGER.items():
        if key in out:
            out[check] = out[key]
    return out


def moved_of(history):
    """Documents this history actually moved, counting only the attempts that were measured.

    `x.get("moved") or 0` summed a None - "not measured" - as a zero, so an attempt that never read a
    number was indistinguishable from one that read a number and found nothing moved. 47_margins holds
    moved=[2, 2, 0, None, 1, 0, 1, 0]: five of those eight rows are measurements, three are not, and
    the old sum called it six moved from eight attempts either way.

    A None is skipped, not zeroed. `measured_of()` says how many rows the sum rests on, so a caller
    that wants to know whether an empty total means "nothing moved" or "nothing was read" can ask.
    """
    return sum(int(x["moved"]) for x in history
               if isinstance(x.get("moved"), int) and not isinstance(x.get("moved"), bool))


def measured_of(history):
    """How many rows of a history carry a real moved count - the denominator moved_of() rests on."""
    return sum(1 for x in history
               if isinstance(x.get("moved"), int) and not isinstance(x.get("moved"), bool))


def exhausted():
    """Classes a run has already given up on, with the reason it wrote down.

    THE TWO LEDGERS DO NOT SHARE A NAMESPACE, and that cost the rotation its whole memory. ATTEMPTS.json
    is keyed by the classifier's class names - `content-present-partly-displaced` - while the capability
    table is keyed by the check names Google reports - `32_stroke_lines`. Eighteen attempts sit under the
    first and the rotation cannot see a single one under the second, so it would have started at
    `32_stroke_lines` and spent a nineteenth run on the same wall.

    So a run records the class it exhausted here, in the table's own namespace, with the reason. It is
    evidence, not a rule: nothing is hard-coded, and the entry is written by the run that proved it.
    A class listed here is skipped by the rotation and reached again only after a full cycle - the engine
    will have changed by then.
    """
    rot = load(ROTATION, {})
    hand = dict(rot.get("exhausted") or {})
    # AND THE LEDGER DERIVES THE REST, WHERE THE NAMES ALREADY AGREE.
    #
    # The docstring above says the two ledgers do not share a namespace, and for 13 of the 23 attempt
    # keys that is true - `content-present-partly-displaced` is not a check name. But 10 of them ARE:
    # 18_displacement (57 attempts), 47_margins (18), 32_stroke_lines (17), 00_page_count (9),
    # 60_text_column_right_edge (5), 04_chars_missing (4). Those need no mapping, and a mapping written
    # by hand for the other 13 would be a guess that switches a real class off for good.
    #
    # So an exact name match with five attempts and at most one document moved is exhausted, derived
    # rather than remembered. A hand-written entry still wins: it is loaded first and never overwritten.
    try:
        from verify_google import all_check_ids
        _ids = set(all_check_ids())
        for _k, _v in (load(ATTEMPTS, {}) or {}).items():
            if _k not in _ids or _k in hand:
                continue
            _h = (_v or {}).get("history") or []
            _mv = sum(int(x.get("moved") or 0) for x in _h if isinstance(x.get("moved"), int))
            # A LIFETIME SUM CANNOT SEE A WALL. 47_margins held 18 attempts that moved 6 documents between
            # them and 8 reverts at the end; the sum said 6 > 1, so the class was never exhausted and the
            # rotation returned to it again and again. What matters is whether the RECENT attempts still move
            # anything - a class that moved 6 last week and nothing since is one where the current approach
            # has stopped working.
            #
            # So the tail decides as well. A class whose last measured attempts moved nothing is spent,
            # whatever the lifetime total says; the lifetime rule stays, because five attempts that never
            # moved anything is the same wall reached faster.
            _tail = [x.get("moved") for x in _h[-5:]]
            _tail_m = [m for m in _tail if isinstance(m, int)]
            # AND THE OUTCOME IS THE SHARPER SIGNAL. 47_margins holds 18 attempts of which 8 are reverted -
            # the last five carry moved [None, 1, 0, 1, 0], so a moved-sum rule reads progress where the
            # ledger records eight straight reversions. A reverted attempt is one that was applied and did
            # not hold; three of them in the recent tail means this approach has been tried and has failed.
            _tail_oc = [x.get("outcome") for x in _h[-5:]]
            _tail_rev = sum(1 for o in _tail_oc if o == "reverted")
            # A KEPT ATTEMPT AFTER THE REVERSIONS OVERTURNS THEM.
            #
            # Measured 30 Dec 2026: 18_displacement's last five attempts are
            # [kept(moved 18), reverted, reverted, reverted, kept] - three reversions, then a
            # LANDED attempt at 13:59 that took 415_inline_images to 42/42 and Google clean 39->40.
            # The count over the whole tail read the three reversions and called the class spent,
            # so removing the 25 Nov hand-written exhaustion would have re-added it on the same
            # call. "Three reverts in the recent tail means this approach has failed" is only true
            # while nothing has landed since: the reversions must be counted AFTER the most recent
            # kept/partial, not across it.
            _last_landed = -1
            for _i, _o in enumerate(_tail_oc):
                if _o in ("kept", "partial"):
                    _last_landed = _i
            _tail_rev = sum(1 for o in _tail_oc[_last_landed + 1:] if o == "reverted")
            _tail_dead = (len(_tail_m) >= 3 and sum(_tail_m) == 0) or _tail_rev >= 3
            if len(_h) >= 5 and (_mv <= 1 or _tail_dead):
                hand[_k] = ("derived: %d attempt(s), %d moved lifetime, last %d measured moved %d - from ATTEMPTS.json" % (len(_h), _mv, len(_tail_m), sum(_tail_m)))
    except Exception:
        pass
    return hand


def clean_if_fixed_alone():
    """{check: how many documents would be CLEAN if this check alone were cleared}.

    The honest partner of clean_leverage()'s fractional share. A document counts here only when
    this check is the sole entry in its `failed` list.
    """
    out = {}
    if not os.path.isdir(GV):
        return out
    for f in os.listdir(GV):
        if not f.endswith(".json"):
            continue
        try:
            j = json.load(open(os.path.join(GV, f), encoding="utf-8"))
        except Exception:
            continue
        failed = j.get("failed") or []
        if len(failed) == 1:
            out[failed[0]] = out.get(failed[0], 0) + 1
    return out


def _ceiling():
    """Print the ceiling: how many documents can EVER become clean while a class is skipped.

    THE GATE SAYS "OPEN" AND THE CEILING SAYS 32 OF 244. Measured 28 Dec 2026 on the store in the
    tree: 30 documents clean; 206 fail `18_displacement`, which skip.py has skipped since 23 Dec;
    61 fail `04_chars_missing`, also skipped. A document that fails a skipped check cannot become
    clean by any class classpick will hand out, so the clean count is bounded above by the
    documents whose failed set holds no skipped check - 32 of 244, against a goal of 243. No tool
    printed that number: snapshot.py was CLEAR, classpick.py suggested a class worth 1 document,
    and nothing said the goal was out of reach until the skipped class was reopened.
    """
    try:
        dead = set(skipped_classes())
    except Exception:
        return
    clean = 0
    reach = 0
    blocked = 0
    held = {}
    for f in os.listdir(GV):
        if not f.endswith(".json"):
            continue
        try:
            j = json.load(open(os.path.join(GV, f), encoding="utf-8"))
        except Exception:
            continue
        failed = set(j.get("failed") or [])
        if not failed:
            clean += 1
            reach += 1
        elif failed & dead:
            blocked += 1
            for c in (failed & dead):
                held[c] = held.get(c, 0) + 1
        else:
            reach += 1
    print("  THE CEILING WHILE A CLASS IS SKIPPED")
    print("  " + "-" * 54)
    print("  clean now                            : %d of 244" % clean)
    print("  ceiling, skipped classes stay skipped: %d of 244   (goal 243)" % reach)
    print("  documents held back by a skipped class: %d" % blocked)
    for c, n in sorted(held.items(), key=lambda x: -x[1])[:5]:
        print("      %-28s %d document(s)" % (c, n))
    if reach < 243:
        print()
        print("  NO CLASS classpick CAN HAND OUT REACHES 243. %d of 244 documents fail a check that a" % blocked)
        print("  skipped class owns; the only work that raises the clean count past %d is reopening one" % reach)
        print("  of those classes (skip.py --reset <class>) and attempting it again.")
    return


def clean_leverage():
    """{check: how much of a CLEAN document it is worth}, biggest first.

    WHY THIS AND NOT "documents affected".

    Ranking by documents affected says 32_stroke_lines is worth 145 documents. Measured 21 Nov, fixing
    it alone takes exactly TWO documents to clean, because those 145 documents each fail several checks
    and losing one failure does not make a document clean.

    The user wants 99% or better, and a document is only at 99% when ALL 42 checks pass. So the question
    is not "how many documents does this check touch" but "how much of a clean document is this check
    holding back". A check that is the ONLY failure on a document is worth 1.0 of that document. A check
    that is one of five failures is worth 0.2 - clearing it moves the document a fifth of the way.

    Measured on the corpus:

        fix 05_chars_extra + 18_displacement + 32_stroke_lines   -> 35 documents become clean (6 -> 41)
        add 59_shape_anchor                                      -> 44 clean
        add 25_invisible_text                                    -> 57 clean

    Those five are one construct family - a floating <w:drawing> per rule, plus the shapes it carries -
    which is why they travel together. One fix, five checks, 51 documents.
    """
    out = {}
    if not os.path.isdir(GV):
        return out
    for f in os.listdir(GV):
        if not f.endswith(".json"):
            continue
        try:
            j = json.load(open(os.path.join(GV, f), encoding="utf-8"))
        except Exception:
            continue
        # A REFUSED DOCUMENT IS WORTH A WHOLE DOCUMENT, AND THIS USED TO SKIP IT.
        #
        # gverify writes page_count_refused when Google reflows the document into a different number of
        # pages, and every other check on it is unknown. This loop skipped those files, so
        # 00_page_count - the class that owns them - scored ZERO clean leverage while sitting on 21
        # documents. Measured 22 Nov: 00_page_count was in the ranking at 21 documents and absent from
        # the leverage table entirely, so the tool could never suggest it and the 21 could never be
        # fixed. The user asked "jo 21 documents hai wo kab fix honge" and the honest answer was "never,
        # because nothing scores them".
        #
        # They are not worthless - they are the opposite. A refused document fails exactly one thing
        # (the page count) and is unmeasured on the rest, so clearing that one check makes the whole
        # document measurable. That is worth 1.0 of a clean document, the maximum any single check can
        # be worth.
        if j.get("status") == "page_count_refused":
            out["00_page_count"] = out.get("00_page_count", 0.0) + 1.0
            continue
        failed = j.get("failed") or []
        if not failed:
            continue
        share = 1.0 / len(failed)
        for c in failed:
            out[c] = out.get(c, 0.0) + share
    return out


LEAD_ATTEMPT_BUDGET = 3   # fruitless attempts before a lead stops outranking the rotation
STALE = {}


def open_leads():
    """{class: reason} for every class holding an unlanded lead, most recent first.

    A LEAD WAS ONLY VISIBLE FROM INSIDE ITS OWN CLASS. `_pick` checked the lead on the class the
    rotation was sitting on, so a lead on a DIFFERENT class was invisible: on 22 Nov 18_displacement
    held an open lead from 06:17 - "15 documents re-measured through Google on HEAD, every one is
    41/42 failing 18_displacement alone" - and the tool still said "staying on 32_stroke_lines".
    The most valuable thing in the pipeline was sitting one class away, unread.

    An open lead is the highest-priority work there is, whatever class holds it. This scans every
    class, so it cannot be missed again.
    """
    out = {}
    if not os.path.exists(ATTEMPTS):
        return out
    try:
        d = json.load(open(ATTEMPTS, encoding="utf-8"))
    except Exception:
        return out
    for cls, v in d.items():
        if not isinstance(v, dict):
            continue
        h = v.get("history") or []
        # A LEAD THAT NOTHING LANDS ON IS NOT A LEAD, IT IS A LOOP.
        #
        # This closed a lead only on "kept" or "partial", so a class whose every attempt was refuted
        # or reverted held an open lead for ever - and _pick returns an open lead before it consults
        # the rotation at all. Measured 23 Nov: 18_displacement held a lead from 06:17, twenty
        # attempts had been spent on it, four documents had moved, and every run still answered
        # "18_displacement holds an open LEAD and nothing outranks it". Behind it sat
        # 04_chars_missing with 65 documents and 25_invisible_text with 48, both at zero attempts.
        #
        # A lead now expires after LEAD_ATTEMPT_BUDGET attempts that landed nothing. It is not
        # forgotten - it is reported as STALE so the next run still sees what was tried and why it
        # failed - but it stops outranking work that has never been attempted.
        # COUNT ATTEMPTS SINCE SOMETHING LAST LANDED, NOT SINCE THE LEAD WAS WRITTEN. A run ends by
        # recording a lead, so the lead is always the newest entry and a counter that stopped at it
        # would read zero for ever. What matters is how many attempts have gone by without a "kept" or
        # "partial" - that is the user's own rule: multiple attempts and not one document improved.
        since_landed = 0
        found = None
        for x in reversed(h):
            o = (x.get("outcome") or "")
            if o in ("kept", "partial"):
                break            # something landed - the class is not stalled
            if o == "lead" and found is None:
                found = x
            since_landed += 1    # an attempt that landed nothing
        if found is not None:
            _r = str(found.get("reason") or "")
            if since_landed < LEAD_ATTEMPT_BUDGET:
                out[cls] = "%s - %s" % (found.get("at") or "?", _r[:120])
            else:
                STALE[cls] = "%s - %s (STALE: %d attempts since it landed nothing)" % (
                    found.get("at") or "?", _r[:90], since_landed)
    return out


def _solo_counts():
    """{check: documents that fail ONLY this check} - the ones a fix can finish outright.

    WHICH ROWS COUNT AS CURRENT IS gverify's OWN DEFINITION, NOT THE ENGINE STAMP.

    Measured 30 Dec 2026: this filtered on `v['engine'] == .stamp['engine']` and answered {} on a
    pod whose store is 244 of 244 current - `gverify.py --report` printed "244 of 244 current"
    the same minute, because a record is ALSO current when its `word/document.xml` hash is the
    one this build emits (`gverify._record_current`). Only 1 of the 244 rows carries the tree's
    engine string; the other 243 are current by bytes. So the completion value of EVERY class read
    0, `by_expected_fixes` scored them all on kept-rate alone, and the picker answered
    `51_field_values` - one document that fails 23 checks, which no fix of that class can finish -
    while 50 documents were one `18_displacement` away. The same defect classpick's own `refusals()`
    fixed with the same call ("THIS TOOL PRINTED THE STAMP COUNT"); this function did not get it.
    """
    import json as _j, glob as _g, os as _o
    out = {}
    try:
        import gverify as _gv
    except Exception:
        _gv = None
    try:
        eng = (_j.load(open('/scratch/work/p2w/.stamp', encoding='utf-8')).get('engine') or '')
    except Exception:
        eng = ''
    for f in _g.glob(_o.path.join(HERE, '..', '..', 'benchmarks', 'gverify', '*.json')):
        try:
            v = _j.load(open(f, encoding='utf-8'))
        except Exception:
            continue
        if _gv is not None:
            try:
                if not _gv._record_current(_o.path.basename(f)[:-5], v):
                    continue
            except Exception:
                pass
        elif eng and (v.get('engine') or '') != eng:
            continue
        fl = v.get('failed') or []
        if len(fl) == 1:
            out[fl[0]] = out.get(fl[0], 0) + 1
    return out


SOLO = _solo_counts()


def by_expected_fixes(rows):
    """Order classes by how many documents are likely to be FIXED, not by how many are broken.

    THE RANKING WAS BY DOCUMENT COUNT, AND THAT IS WHY NOTHING GOT FIXED. Measured 23 Nov, the order read
    18_displacement 101 documents first, and that class had taken 20 attempts and moved 4. Behind it sat
    04_chars_missing with 65 documents and 25_invisible_text with 48, both at ZERO attempts - never tried,
    because the biggest class was always first and it never finished. A run that keeps taking the largest
    class spends every attempt where the yield is 0.2 documents per attempt instead of where it is 1.9.

    The user's instruction was "jisme sabse jyada documents fix karna ho" - where the most documents can be
    FIXED - and document count is not that number.

    score = documents x yield, where yield is moved/attempts shrunk toward the corpus's own average by
    attempt count (K=3). The shrinkage stops a class that moved 11 documents in its single attempt from
    taking the top on one observation, and it gives an untried class the corpus's average yield rather than
    a zero: "we have not measured it" is not "it does not work".

    rows: (name, docs, attempts, moved). Returns (name, docs, attempts, moved, score, yield), best first.
    """
    A = sum(r[2] for r in rows)
    M = sum(r[3] for r in rows)
    g = (M / A) if A else 1.0
    K = 3.0
    # COMPLETION VALUE x THE PROBABILITY THAT A FIX ACTUALLY LANDS.
    #
    # The old score was documents x yield x (3 if the class can finish anything). Two things were
    # wrong with it. "Documents" counts every document a check touches, most of which it cannot
    # finish, so a class covering 122 documents outscored one that would finish five. And yield is
    # moved/attempts, which credits a document that got better - not one that became usable.
    #
    # Measured 04 Dec: 176 documents fail, 33 are ONE check from clean, and the completion values are
    # 18_displacement 21, 60_text_column_right_edge 5, 47_margins 2, 26_text_overlap 2, then ones.
    # 18_displacement has taken 20 attempts and landed ZERO. Scoring by completion alone still put it
    # first (21 solo dwarfs everything), which is how a class can sit at the top for 200 attempts.
    # So the completion value is multiplied by the class's KEPT rate, shrunk toward the corpus average
    # by attempt count exactly as yield is. With that, 18_displacement falls to third (0.220 against
    # 32_stroke_lines 0.231 and 45_char_accuracy 0.224) - it keeps its real value, and it stops
    # leading on a record of never landing.
    _kept_all = 0
    for name, docs, att, moved in rows:
        _kept_all += sum(1 for x in attempts_for(name) if x.get("outcome") == "kept")
    gk = (_kept_all / A) if A else 0.1
    out = []
    for name, docs, att, moved in rows:
        y = (moved + g * K) / (att + K)
        _kept = sum(1 for x in attempts_for(name) if x.get("outcome") == "kept")
        _p = (_kept + gk * K) / (att + K)
        # A CHECK THAT CANNOT MAKE ANY DOCUMENT CLEAN IS WORTH ZERO DOCUMENTS, WHATEVER ITS SIZE.
        # 34 of the 40 failing checks finish nothing - every document they touch fails something
        # else too. Only six can: 18_displacement 25, 60_text_column_right_edge 6, 47_margins 3,
        # 59_shape_anchor 3, 32_stroke_lines 2, 17_matched_runs 1. The factor is 3, not infinity,
        # so the other 34 stay reachable once the six are done.
        out.append((name, docs, att, moved, (SOLO.get(name, 0) + 0.5) * _p, y))
    return sorted(out, key=lambda x: (-x[4], -x[1]))


def _pick(fmt, rot, dead):
    """The class for this format, and the reason. Same stay/rotate rule for both halves."""
    rank = ranking() if fmt == "docx" else ranking_txt()
    if not rank:
        return None, "no class table for the .%s half" % fmt, rot
    # ORDER BY EXPECTED FIXES, NOT BY SIZE. See by_expected_fixes() for the measurement.
    _rows = []
    # SKIP THE CLASSES A FRESH BLOCKER NAMES, NOT EVERY CLASS. _blocked is empty when nothing is
    # live, so this costs nothing in the normal case.
    _blocked_now = _pending_classes()
    for _n, _d in rank:
        if _n in _blocked_now:
            continue
    for _n, _d in rank:
        _h = attempts_for(_n)
        _rows.append((_n, _d, len(_h), moved_of(_h)))
    rank = [(r[0], r[1]) for r in by_expected_fixes(_rows)]
    names = [n for n, _ in rank]
    docs = dict(rank)
    cur = rot.get("class")
    since = rot.get("since")

    # A DEAD CLASS IS NOT A CLASS TO STAY ON.
    #
    # Measured 28 Dec: the rotation sat on t15_page_width and answered "nothing recorded on it since
    # 2026-12-28 13:08 yet" for ever, because skip.py's three attempts on that row are keyed
    # TXT_PAGE_WIDTH and attempts_for() read a zero-length history. The `n == 0` branch below then
    # returned the class unchanged on every call, so the .txt turn was spent on a row the ledger had
    # closed. A class in the dead set is left whatever the attempt count says.
    if cur in dead and cur in names:
        # MOVE TO A CLASS THAT CAN FINISH A DOCUMENT, NOT TO THE NEXT OPEN NAME IN THE LIST.
        #
        # Measured 30 Dec 18:20: 18_displacement was in the dead set (its last three attempts after
        # the last landing were all reverted), so this block moved the rotation to the next open
        # name in the by_expected_fixes order - `51_field_values`, score 0.23 against
        # 18_displacement's 12.86. Its one document fails 23 checks, so no fix of that class can
        # make it clean: its SOLO is 0 and it is the only class in the .docx half with SOLO > 0 that
        # is 18_displacement's 50. The rotation parked the slot on a class whose completion value is
        # zero while 50 documents were one 18_displacement away from clean.
        #
        # A class with SOLO 0 cannot move the clean count at all. While one with SOLO > 0 is open it
        # is the only class a run may spend its attempts on; and when every such class is spent, the
        # spent one is still the only work there is - returning it says so, and a class with SOLO 0
        # is never the answer. `SOLO` is read from the same current store by_expected_fixes uses.
        _nxt = next((n for n in names if n not in dead and SOLO.get(n, 0) > 0), None)
        if _nxt:
            return _nxt, ("%s is dead and the rotation may not stay on it: %s | moving to the next "
                          "open class in the .%s half that can finish a document: %s, %d documents, "
                          "%d one check from clean"
                          % (cur, dead[cur], fmt, _nxt, docs.get(_nxt, 0),
                             SOLO.get(_nxt, 0))), \
                   {"class": _nxt, "since": now_str()}
        _solo = sorted(((SOLO.get(n, 0), n) for n in names), reverse=True)
        if _solo and _solo[0][0] > 0:
            _best = _solo[0][1]
            if _best != cur:
                return _best, ("%s is dead and the rotation may not stay on it: %s | but no OPEN "
                               "class in the .%s half has a document its check alone can finish "
                               "(SOLO > 0). %s is the only class that can move the clean count: %d "
                               "documents, %d one check from clean. Back to it - the run must bring "
                               "a construct that has not been tried, not rotate to a class that "
                               "cannot finish anything."
                               % (cur, dead[cur], fmt, _best, docs.get(_best, 0),
                                  SOLO.get(_best, 0))), \
                       {"class": _best, "since": now_str()}
            return cur, ("%s is dead (%s) but it is the only class in the .%s half with a document "
                         "its check alone can finish: %d documents, %d one check from clean. No open "
                         "class can move the clean count, so the rotation stays here and the run "
                         "must bring a construct that has not been tried."
                         % (cur, dead[cur], fmt, docs.get(cur, 0), SOLO.get(cur, 0))), rot

    # ANY OPEN LEAD, ON ANY CLASS, OUTRANKS THE ROTATION. See open_leads() for why.
    _leads = open_leads()
    for _lc in names:
        if _lc in _leads:
            return _lc, ("%s holds an open LEAD and nothing outranks it: %s"
                         % (_lc, _leads[_lc])), {"class": _lc, "since": now_str()}

    if cur not in names:
        cur = next((n for n in names if n not in dead), names[0])
        return cur, ("starting the .%s rotation at the biggest: %s, %d documents"
                     % (fmt, cur, docs[cur])), {"class": cur, "since": now_str()}

    h = attempts_for(cur, since)
    moved = moved_of(h)
    n = len(h)

    # A LEAD HOLDS THE CLASS, WHATEVER IT DID TO THE DOCUMENT COUNT.
    #
    # The rotation's verdict was sum(moved), so a run that measured a construct through Google and ran
    # out of slot to implement it - the most valuable thing a run can produce - read as zero progress and
    # started counting towards rotating away. On 21 Nov that was w:tblpPr: measured, exact to 0.5 pt,
    # zero flow cost, and the class that owns 145 documents was about to be abandoned with the answer in
    # hand.
    #
    # A lead is unfinished work, not absent work. Stay until it is implemented or refuted.
    # A LEAD IS OPEN ONLY UNTIL SOMETHING LANDS. This read any(lead) over the whole window, so a lead
    # that had already been implemented - and followed by two `kept` attempts - still held the class for
    # ever. On 22 Nov that meant the rotation stayed on 32_stroke_lines after the run had already taken
    # it from 6 clean to 23.
    #
    # A lead is open when it is the most recent attempt, or when nothing since it was kept or partial.
    _open_lead = False
    for x in reversed(h):
        _o = (x.get("outcome") or "")
        if _o in ("kept", "partial"):
            break            # something landed after the lead - it is closed
        if _o == "lead":
            _open_lead = True
            break
    if _open_lead:
        return cur, ("staying on %s (%d documents, .%s): it holds an open LEAD - a construct measured "
                     "and not yet landed. Finish it before anything else; a measured lead is worth more "
                     "than a fresh attempt on any other class."
                     % (cur, docs[cur], fmt)), rot

    if n >= MIN_ATTEMPTS_FOR_A_VERDICT and moved == 0:
        # ROTATE TO A CLASS THAT CAN FINISH A DOCUMENT, NOT TO THE NEXT NAME IN THE LIST.
        #
        # Measured 30 Dec 18:20: 18_displacement had 73 attempts and moved 0 in the last run, so the
        # rotation stepped to the next name in the by_expected_fixes order - `51_field_values`,
        # score 0.23 against 18_displacement's 12.86. Its one document fails 23 checks, so no fix of
        # that class can make it clean: SOLO is 0. The rotation therefore parked the slot on a class
        # whose completion value is zero while 50 documents were one 18_displacement away from clean.
        # A class with SOLO 0 cannot move the clean count at all; while one with SOLO > 0 is open it
        # is the only class a run may spend its attempts on. `SOLO` is read from the same current
        # store `by_expected_fixes` uses, so the two cannot disagree.
        i = names.index(cur)
        nxt = None
        for step in range(1, len(names) + 1):
            cand = names[(i + step) % len(names)]
            if cand in dead:
                continue
            if SOLO.get(cand, 0) > 0:
                nxt = cand
                break
        if nxt is None:
            return cur, ("%s had %d attempt(s) since %s and moved 0 documents, but no other class in "
                         "the .%s half has a document this check alone can finish (SOLO > 0) - staying "
                         "on %s: %d document(s), %d of them one check from clean. Rotating to a class "
                         "with SOLO 0 spends the run where no fix can make a document clean."
                         % (cur, n, since, fmt, cur, docs[cur], SOLO.get(cur, 0))), rot
        return nxt, ("%s had %d attempt(s) since %s and moved 0 documents - rotating to the next "
                     "class in the .%s half that can finish a document: %s, %d documents, %d one "
                     "check from clean"
                     % (cur, n, since, fmt, nxt, docs[nxt], SOLO.get(nxt, 0))), \
               {"class": nxt, "since": now_str()}

    # LEVERAGE. A small class that is trickling must not hold a large one hostage.
    #
    # Measured 21 Nov: the rotation sat on 47_margins - 26 documents, 13 attempts, 8 moved - while
    # 32_stroke_lines (145 documents) and 05_chars_extra (141) had never been attempted. That is
    # 8 documents for thirteen attempts' work, when one construct on the biggest class is worth 145.
    # The user: "1 din me sirf 1 documents hee improvement ho toh yeh kaam 6 months se zyada lag
    # jaayega" - and they are right: at 1 document a run the corpus never finishes.
    #
    # "Stay while it moves" is a good rule between classes of similar size and a bad one when the
    # class being worked is a fifth of the biggest. So: after MIN_ATTEMPTS on the current class, if
    # the biggest unwon class is LEVERAGE_RATIO times larger, go to the biggest. The trickle resumes
    # once the big one has had its own verdict.
    if n >= MIN_ATTEMPTS_FOR_A_VERDICT:
        big = next((c for c in names if c not in dead), None)
        if (big and big != cur and docs.get(big, 0) >= LEVERAGE_RATIO * max(1, docs.get(cur, 1))):
            return big, ("%s has %d document(s) and %d attempt(s) moved only %d - %s is %d document(s),"
                         " %.1fx larger, and has not had its verdict. Working the biggest first is the"
                         " only way the corpus finishes: one construct there clears many documents at"
                         " once. %s resumes when that one has had its attempts."
                         % (cur, docs.get(cur, 0), n, moved, big, docs[big],
                            docs[big] / max(1.0, docs.get(cur, 1)), cur)), \
                   {"class": big, "since": now_str()}

    if n == 0:
        # A CLASS WITH SOLO 0 CANNOT FINISH A DOCUMENT, AND "NOTHING RECORDED YET" HOLDS IT FOR EVER.
        # Measured 30 Dec 18:20: the rotation was set to 51_field_values (SOLO 0 - its one document
        # fails 23 checks) by the rotate branch above, and this branch then returned it unchanged on
        # every call because no attempt has been recorded against it since. A slot held there cannot
        # make one document clean. Leave it for a class that can, without waiting for an attempt to
        # be logged on a class no attempt can help.
        if SOLO.get(cur, 0) == 0:
            _nxt = next((n for n in names if n not in dead and SOLO.get(n, 0) > 0), None)
            if not _nxt:
                _s = sorted(((SOLO.get(n, 0), n) for n in names), reverse=True)
                _nxt = _s[0][1] if _s and _s[0][0] > 0 else None
            if _nxt:
                return _nxt, ("%s (%d documents, .%s) has no document its check alone can finish "
                              "(SOLO 0) and nothing recorded on it since %s - moving to the class "
                              "that can finish documents: %s, %d documents, %d one check from clean"
                              % (cur, docs[cur], fmt, since, _nxt, docs[_nxt],
                                 SOLO.get(_nxt, 0))), \
                       {"class": _nxt, "since": now_str()}
        return cur, ("staying on %s (%d documents, .%s): nothing recorded on it since %s yet"
                     % (cur, docs[cur], fmt, since)), rot

    return cur, ("staying on %s (%d documents, .%s): %d attempt(s) since %s moved %d document(s)"
                 % (cur, docs[cur], fmt, n, since, moved)), rot


STALE_DAYS = 3   # a blocker older than this is reported, not obeyed


def _pending_classes():
    """Class names named by a FRESH pending item. Those classes are skipped, the rest are not.

    The gate blocked every class while any item was open, so a blocker on t01_word_accuracy stopped
    work on 18_displacement. Measured 25 Nov: 6 kept attempts landed in a day - three times the
    previous best - and the clean count did not move, because the attempts were spread across
    classes that cannot finish a document while the six that can sat behind the gate.

    A blocker names its class in its own text; a ratchet carries it in `who`. Both are read here.
    """
    import subprocess, json as _json, time as _time, re as _re
    try:
        r = subprocess.run([sys.executable, os.path.join(HERE, 'pending.py'), '--json'],
                           capture_output=True, text=True, timeout=90)
        items = (_json.loads(r.stdout).get('pending') or [])
    except Exception:
        return set()
    cut = _time.time() - STALE_DAYS * 86400
    out = set()
    for it in items:
        if it.get('kind') == 'agent':
            continue
        ts = it.get('ts') or 0
        if ts and ts < cut:
            continue          # aged out: reported by pending.py, not obeyed
        who = (it.get('who') or '')
        blob = ' '.join([who, it.get('what') or '', it.get('why') or ''])
        for m in _re.findall(r'\b(\d\d_[a-z_]+|t\d\d_[a-z_]+)\b', blob):
            out.add(m)
        if _re.match(r'^(\d\d|t\d\d)_', who):
            out.add(who)
    return out


def _pending_fresh():
    """How many actionable items were filed in the last STALE_DAYS days.

    The gate is right that nothing new should start while something is unfinishable. It is wrong to
    hold that for ever: the list currently holds 17 items, none newer than 23 November, and it refuses
    every class while they sit there. The six checks that can clean 40 documents have not been worked
    since.

    A blocker filed today is a stop - something just broke. One filed three days ago and not closed by
    any run since is either mis-filed or beyond this pipeline, and gating on it stops the work that
    would have closed the newer ones.
    """
    import subprocess, json as _json, time as _time
    try:
        r = subprocess.run([sys.executable, os.path.join(HERE, 'pending.py'), '--json'],
                           capture_output=True, text=True, timeout=90)
        items = (_json.loads(r.stdout).get('pending') or [])
    except Exception:
        return 0
    # NO ITEM AGES OUT OF THIS GATE. THE USER SAID SO, ON 07 DEC.
    #
    # "fixer tab tak sirf pending kaam hee kare jab tak sabhi fix ya skip nhi hote aur tab tak koi new
    # kaam na kar paaye aur jab pending zero ho jaaye tabhi new kaam start ho".
    #
    # The STALE_DAYS window was added when the list held 17 items none newer than 23 November and it
    # refused every class for ever. That was a real problem and the wrong fix: an item three days old is
    # not less of a job, it is a job nobody did. The right fix is that every item must CLOSE - by an
    # attempt that lands, or by attempts that prove it cannot - and skip.py already gives each one its
    # limit. Nothing silently ages out; nothing is ignored.
    #
    # So every actionable item counts, whatever its date. The gate opens when pending.py prints zero.
    n = 0
    for it in items:
        if it.get('kind') == 'agent':
            continue          # an agent row carries no date this can read
        n += 1
    return n


def _pending():
    """(actionable, decision_needed, first few actionable) from pending.py.

    ACTIONABLE, NOT TOTAL. pending.py lists 81 items on 23 Nov and 59 of them are blockers whose own
    "can I fix it" column begins with "no" - they need a decision, not a patch. A gate that waited for
    all 81 would never open, which is worse than no gate at all. The 22 the fixer can actually close are
    what must be cleared first: the dead agents, the ratchets, and the blockers that carry a real action.

    Run as a subprocess with --json rather than reimplementing pending.py's rules: pending.py is the single
    authority on what is outstanding, and a second copy of that logic is how two answers to one question
    start.
    """
    # THE SNAPSHOT IS READ FIRST, BEFORE ANY SUBPROCESS, BECAUSE IT NEEDS NO SUBPROCESS.
    #
    # Measured 23 Dec: the refusal printed "CANNOT READ THE QUEUE: BlockingIOError" while the real,
    # stable answer was 31 frozen rows with no attempt record. The snapshot check sat AFTER the
    # pending.py subprocess, so when the sandbox could not fork, the run never reached the real
    # reason and was told about a fork error instead - a cause it cannot act on and cannot reproduce,
    # because the same fork succeeds on the next call. A reason that changes between two runs of the
    # same command is not a reason, it is noise.
    #
    # The snapshot is a file read. It cannot fail the way a fork fails. So it goes first, and the
    # answer it gives is the one the run acts on.
    try:
        import snapshot as _snap_first
        _sf = _snap_first.status()
        if _sf.get("available"):
            _n = int(_sf.get("undecided") or 0) + int(_sf.get("open") or 0)
            if _n:
                # NOTHING HERE IS WRITTEN. The count and the reason come from snapshot.status(),
                # which owns both; this only forwards them with the first names. A hard-coded
                # sentence would go stale the moment the snapshot moved - the same disease as a
                # number written into a prompt.
                _ids = (list(_sf.get("undecided_ids") or []) + list(_sf.get("open_ids") or []))[:3]
                return (_n, 0, "%s: %s" % (_sf.get("reason") or _sf.get("verdict") or "",
                                           ", ".join(_ids)))
    except Exception:
        pass

    import subprocess, json as _json
    try:
        r = subprocess.run([sys.executable, os.path.join(HERE, "pending.py"), "--json"],
                           capture_output=True, text=True, timeout=90)
        # pending.py PRINTS A HUMAN NOTE BEFORE ITS JSON, AND THIS LINE USED TO DIE ON IT.
        #
        # Measured 23 Dec: `pending.py --json` emits "note: 5 proven fix(es) are inside a topic group,
        # not listed twice" on stdout ahead of the JSON. json.loads() then raised, the except below
        # returned (0, 0, "") - and that is the whole PENDING FIRST gate, so the gate read "nothing
        # owed" on every run while 296 rows stood and 31 frozen rows had no attempt at all. A gate
        # that fails open is not a gate; it is a silence that looks like a pass.
        #
        # So the document is found, not assumed to start at byte zero.
        _raw = r.stdout or ""
        _start = _raw.find("{")
        if _start < 0:
            raise ValueError("pending.py --json printed no JSON object")
        d = _json.loads(_raw[_start:])
        items = d.get("pending") or []
    except Exception as _e:
        # A GATE THAT CANNOT READ THE QUEUE MUST NOT SAY THE QUEUE IS EMPTY.
        #
        # Measured 23 Dec: subprocess.run() raised BlockingIOError [Errno 11] because the sandbox
        # would not start a process, and this handler returned (0, 0, "") - which is the same answer
        # as a genuinely clear queue. Every caller reads 0 as "nothing owed" and opens Stage C. So a
        # sandbox that cannot fork silently unlocks the gate, and the gate looks like it passed.
        #
        # A failure to measure is not a measurement. This returns a non-zero count with the reason in
        # the head, so PENDING FIRST refuses and the run reports that it could not read the queue
        # instead of reporting that there was nothing to read.
        # NOTHING WRITTEN HERE EITHER: the type and the message are what happened, and that is all
        # this can honestly say. The sentence that used to follow them ("the gate cannot certify
        # zero") was a hard-coded claim about behaviour; the behaviour is visible in the return.
        return (1, 0, "%s: %s" % (type(_e).__name__, str(_e)[:90]))
    # ONE RULE, ONE COPY. This used to test the literal string "can i fix it: no", so an item that
    # answered "n/a", "not needed" or "no action - it is a record, not a lock" counted as work a fixer
    # could close and held this gate shut. pending.py.fixer_can() is the single definition.
    try:
        sys.path.insert(0, HERE)
        from pending import fixer_can as _fixer_can
    except Exception:
        def _fixer_can(it):
            why = (it.get("why") or "").lower()
            return not why.startswith("can i fix it: no")
    # THE GATE COUNTS THE SNAPSHOT, NOT THE LIST, WHEN A SNAPSHOT EXISTS.
    #
    # Measured 07 Dec: the queue was 64 at 15:00 and 68 at 17:30 without a row being closed -
    # every subagent that committed a finding added one. A gate that waits for a list which grows
    # as fast as it is worked never opens, so the fixer is correct to keep working it and the
    # corpus is never reached.
    #
    # snapshot.py freezes the rows that existed when it was taken. The gate then counts those and
    # nothing newer. A row added afterwards does not block and does not vanish: pending.py still
    # prints it and the fixer picks it up once the snapshot is clear.
    #
    # A missing or unreadable snapshot is NOT a finished queue - it falls through to the live list,
    # because a watermark nobody took must not read as "nothing owed".
    try:
        import snapshot as _snap
        _ss = _snap.status()
        if _ss.get("available"):
            # A FROZEN ROW WITH NO ATTEMPT IS STILL OWED, AND THIS LINE USED TO MISS IT.
            #
            # The filter below keeps only items whose id is in open_ids. Measured 23 Dec: open_ids was
            # empty - every frozen row had left the live queue - so `items` became empty and this gate
            # read as "nothing owed", while 31 of the 68 frozen ids had no attempt record under any
            # name. snapshot.py's own print said NOT clear; this function, which is the gate the
            # fixer actually obeys, never looked at that number. Two readers of one snapshot
            # disagreeing is the exact shape of failure this repository keeps catching.
            #
            # So the undecided list is a refusal here too. The user's rule: every frozen row gets a
            # decided attempt first, a fix or the skip its kind's limit earns, and only then Stage C.
            _und = list(_ss.get("undecided_ids") or [])
            if _und:
                # THREE VALUES, BECAUSE THAT IS WHAT THIS FUNCTION RETURNS. The first draft returned
                # `None, message` - a two-tuple - and every caller does `_np, _nd, _nw = _pending()`,
                # so the refusal would have crashed instead of refusing. Measured 23 Dec on the first
                # run after the patch: _pending() came back (0, 0, "") because the block never fired.
                #
                # Actionable is set to a non-zero count and the names go in the head string, so the
                # existing PENDING FIRST refusal carries them without a second code path.
                return (len(_und), 0, "%s: %s" % (_ss.get("reason") or _ss.get("verdict") or "",
                                                  ", ".join(_und[:3])))
            # AN OPEN FROZEN ROW BLOCKS WHETHER OR NOT THE LIVE LIST MENTIONS IT.
            #
            # Measured 23 Dec by driving this function with a readable queue and three snapshot
            # states. undecided=31 refused (31), undecided=0 proceeded (0) - both correct - and
            # open=1 ALSO returned 0. The filter below keeps only live items whose id is in open_ids,
            # so a frozen row that pending.py does not list - a class id like `regression:xyz` rather
            # than a document - was filtered out and the gate read as clear while a frozen row was
            # still owed. Owed is owed: the snapshot is the authority on what is owed, and the live
            # list only decides what to work next.
            _open = list(_ss.get("open_ids") or [])
            if _open:
                return (len(_open), 0,
                        "frozen rows still open (the snapshot is the authority, not the live list): "
                        + ", ".join(_open[:3]))
            _frozen = set(_ss.get("open_ids") or [])
            items = [it for it in items if _snap.row_id(it) in _frozen]
    except Exception:
        pass
    act, dec = [], 0
    for it in items:
        if it.get("kind") == "blocker" and not _fixer_can(it):
            dec += 1
        else:
            act.append(it)
    head = " | ".join("%s %s" % (i.get("kind"), i.get("who")) for i in act[:3])
    return len(act), dec, head


TXT_GOAL_CLEAN = 243   # OWNERSHIP.md 0: 243 of 244 documents clean on the .txt checks


def _txt_clean():
    """(clean, scored) from txt/STATE-TXT.json, or (None, None) when it cannot be read."""
    try:
        d = load(os.path.join(HERE, "txt", "STATE-TXT.json"), {})
        return int(d.get("clean")), int(d.get("scored"))
    except Exception:
        return None, None


def decide():
    """Return (class, why, new_state). Alternates the two halves, run about.

    PENDING OUTRANKS THE ROTATION, AND IT IS ENFORCED HERE BECAUSE A RULE IN A BRIEF IS NOT A MECHANISM.
    The brief has said "nothing new starts while anything is unfinished" since the beginning, and the 23
    Nov ledger shows 81 items outstanding while runs kept taking classes: 72 blockers, 5 ratchets and 4
    agents that died 550-700 minutes ago without a finding. The user asked for the pending list to be
    cleared before any new class. The same argument as the alternation below: it belongs here, where a run
    cannot skip it.

    THE .TXT HALF WAS NEVER REACHED. The brief has said since the beginning to alternate - one run on the
    largest .docx class, the next on the largest .txt check - and no run ever did, because the picker only
    ever read the Google table. Measured 20 Nov: ATTEMPTS.json held ten classes and not one of them was a
    .txt check, while 46 documents still failed a .txt check. A rule in a brief is not a mechanism.

    So the alternation is here, where a run cannot skip it: the state carries which half is next, and each
    call flips it. A .docx run is followed by a .txt run, whatever the sizes are - a pipeline that only
    fixes the format with more failures never finishes the other one.
    """
    rot = load(ROTATION, {})
    _rot_dead = dict(rot.get("exhausted") or {})
    # THE DERIVED DEAD SET EXISTED AND NOTHING CALLED IT.
    #
    # `exhausted()` above derives, from ATTEMPTS.json itself, every class whose attempts are spent -
    # it was written for exactly this and then never called: the only caller-shaped line in this file
    # was `dead = rot.get("exhausted")`, which is the two hand-written entries. So the rotation
    # proposed classes the ledger had already given up on.
    #
    # AND SKIP.PY'S OWN VERDICT IS NOT IN EITHER OF THEM. skip.py records state="skipped" in
    # ATTEMPTS.json when a row reaches its limit; measured 28 Dec that is 92 rows, including
    # 04_chars_missing (the .docx class this file had just suggested) and t15_page_width (the .txt
    # class it suggested next, recorded under TXT_PAGE_WIDTH). A skipped class is not work.
    dead = dict(exhausted())
    for _k, _v in skipped_classes().items():
        dead.setdefault(_k, _v)
    # THE ROTATION'S OWN FILE KEEPS ONLY WHAT THE ROTATION WROTE. The derived set is recomputed on
    # every call from the ledger it is derived from; writing 92 derived rows back into ROTATION.json
    # would make a stale copy the record.

    # PENDING OUTRANKS EVERYTHING. The brief has said "nothing new starts while anything is unfinished"
    # since the beginning and runs kept taking classes anyway: the 23 Nov ledger shows 81 items
    # outstanding - 72 blockers, 5 ratchets, 4 agents that died 550-700 minutes ago without a finding -
    # while every run went to a class. The user asked for the list to be cleared first. A rule in a brief
    # is not a mechanism, which is the same sentence this file already carries about the alternation.
    # AN OLD BLOCKER IS A RECORD, A NEW ONE IS A STOP. The gate was introduced because runs kept
    # taking classes with 81 items outstanding, and it worked - too well. It now holds 17 items,
    # none newer than 23 November, and it refuses every class while they sit there. The six checks
    # that can clean 40 documents have not been worked since.
    #
    # The distinction that matters is not "pending or not" but "is this still live". A blocker
    # filed today is a stop: something just broke. A blocker filed three days ago and not closed by
    # any of the runs since is either mis-filed or beyond this pipeline, and gating on it stops the
    # work that would have closed the newer ones.
    #
    # So the gate counts only items from the last STALE_DAYS days. Older ones are still printed by
    # pending.py and still in BLOCKERS.md - they are reported, not obeyed.
    _np, _nd, _nw = _pending()
    # A BLOCKER ON ONE CLASS DOES NOT STOP ANOTHER. Measured 25 Nov: 6 kept attempts landed in a
    # day, three times the previous best, and the clean count did not move - the attempts were
    # spread across classes that cannot finish a document while the six that can sat behind a gate
    # held by blockers on five classes they had nothing to do with.
    #
    # So the gate now removes the blocked CLASSES from the ranking and picks among the rest. If every
    # class is blocked, the refusal below still fires and says so.
    # STAGE A BEFORE THE PENDING LIST, BECAUSE THE USER PUT IT FIRST.
    _r = refusals()
    if _r["google"] or _r["lo"]:
        return "00_page_count", (
            "STAGE A: google %d refused (%d of the %d rows are CURRENT on the engine in the tree, %d of those "
            "refused), libreoffice %d refused of %d rows (%d current on the tree engine). While either is above "
            "zero the only legal row is 00_page_count [page-count] - the pending list and every new "
            "class wait for it (OWNERSHIP.md §4, the user's order of 10 Dec). Google is primary: a "
            "change that clears LibreOffice and adds a Google refusal is not a fix."
            % (_r["google"], _r["google_tree"], _r["google_rows"], _r["google_tree_refused"],
               _r["lo"], _r["lo_rows"], _r["lo_tree"])), rot

    _np, _nd, _nw = _pending()

    # PENDING FIRST, AND IT IS A REFUSAL, NOT A WARNING.
    #
    # User, 07 Dec: "fixer tab tak sirf pending kaam hee kare jab tak sabhi fix ya skip nhi hote aur
    # tab tak koi new kaam na kar paaye aur jab pending zero ho jaaye tabhi new kaam start ho".
    #
    # The old refusal held the list for ever and was removed; what replaced it let a run take a new
    # class with 68 items outstanding. skip.py now gives every row its limit, so the gate can be hard
    # again, and it is.
    if _np > 0:
        # THE COUNT IS NOT ALWAYS A COUNT OF ITEMS. _pending() now returns a non-zero number for two
        # different reasons: real items to close, or a refusal to certify zero because the queue could
        # not be read, or frozen rows with no attempt record. Measured 23 Dec: the gate printed
        # "PENDING FIRST: 1 item(s) you can close" while the actual reason was "CANNOT READ THE QUEUE:
        # BlockingIOError" - so a run would go looking for one pending item that does not exist, and
        # never learn that its own sandbox could not start a process.
        #
        # The reason travels in _nw. When it is one of the two refusal shapes it is printed as the
        # reason; otherwise the message is the plain count it always was.
        # NO PREFIX LIST. A reader that recognises its own sentences by their opening words is a
        # reader with a second hard-coded copy of them - and that copy is what let this line print
        # "31 item(s) you can close" while _pending() was returning the snapshot's own reason.
        # Whatever _pending() put in the head IS the reason; if it put nothing there, the plain
        # count is the truth.
        _why = (_nw or "").strip()
        if _why:
            return None, ("PENDING FIRST: %s" % _why), rot
        return None, ("PENDING FIRST: %d item(s) you can close. Take them in the order pending.py "
                          "gives. The gate is the frozen snapshot, not this list. (%d more need a "
                          "decision and do not block you.)" % (_np, _nd)), rot
    _blocked = _pending_classes()
    fmt = rot.get("next") or "docx"
    if fmt not in ("docx", "txt"):
        fmt = "docx"
    # THE .TXT HALF HAS ITS OWN GOAL AND IT IS MET. OWNERSHIP.md 0: 243 of 244 on each of the three
    # measurements. Measured 31 Dec 2026: txt clean 243 of 244 (txt/STATE-TXT.json), and classpick
    # still suggested t18_structure (2 documents, .txt) because the rotation spends every fourth
    # slot on the .txt whatever its count - a quarter of the fixer's slots on a half that cannot
    # move the goal, while the .docx stood at 43 of 244. A half at its goal is not work.
    _tc, _ts = _txt_clean()
    _txt_done = bool(_tc is not None and _ts and _tc >= TXT_GOAL_CLEAN)
    if fmt == "txt" and _txt_done:
        fmt = "docx"

    sub = rot.get(fmt) or {}
    cls, why, newsub = _pick(fmt, sub, dead)
    other = "txt" if fmt == "docx" else "docx"

    state = dict(rot)
    state[fmt] = newsub if isinstance(newsub, dict) and newsub.get("class") else sub
    # DOCX IS THE PRODUCT. TXT IS NOT, AND THE ROTATION WAS TREATING THEM AS EQUALS.
    #
    # `next` used to alternate unconditionally - docx, txt, docx, txt - so half of every fixer's
    # slots went to the .txt while the .docx carried 165 failing documents against 71 clean and
    # 137 open classes against the .txt's 11. Measured 06 Dec: 11 attempts over ten runs, 3 kept,
    # and not one .docx document became clean.
    #
    # The user's own words: "hamara main product docx hai". So the next slot goes to the .docx
    # unless the .docx has nothing left to give - no open class and nothing dead to retry - and
    # only then does the .txt get a turn. The .txt is not abandoned; it is second.
    # `_classes` DOES NOT EXIST, SO THE .TXT HALF WAS NEVER REACHED AGAIN.
    #
    # This asked for `_classes("docx")` inside a try/except that set `_docx_left = True` on any
    # failure. The function was never defined, so the call always raised AttributeError, the
    # except always fired, `_docx_left` was always True, and `next` was always "docx". The .txt
    # half could not be picked for as long as one .docx class had a document - which is always.
    #
    # Measured 09 Dec: the newest attempt on any TXT_ class was 2026-12-06 23:24 while .docx
    # attempts ran to 2026-12-09 06:44, and ROTATION.json still held "next": "docx" with the .txt
    # class stuck at t07_symbol_counts since 2026-12-06 11:33. Eleven .txt documents have been
    # failing the whole time with no run able to reach them.
    #
    # `ranking()` is the function that actually answers this question for .docx.
    _docx_left = False
    try:
        _docx_left = any(True for _c, _n in ranking() if _n)
    except Exception:
        _docx_left = True
    # AND A TURN IS OWED EVEN WHILE THE .DOCX HAS WORK. "Second" was implemented as "never":
    # the .docx carries 96 failing documents and will carry them for weeks, so waiting for an
    # empty .docx half is waiting for ever. Every FOURTH slot goes to the .txt instead -
    # three .docx runs, then one .txt run - which keeps the .docx the product at three runs in
    # four while the .txt still moves. Verified by stepping the arithmetic seven times:
    # docx, docx, docx, txt, docx, docx, docx.
    _since_txt = 0
    try:
        _since_txt = int(rot.get("docx_since_txt") or 0)
    except Exception:
        _since_txt = 0
    if fmt == "txt":
        state["docx_since_txt"] = 0
        state["next"] = "docx"
    elif other == "txt" and (_since_txt + 1) >= 3:
        state["docx_since_txt"] = 0
        state["next"] = "txt"
    else:
        state["docx_since_txt"] = _since_txt + 1
        state["next"] = "docx"
    state["exhausted"] = _rot_dead
    if cls:
        state[fmt] = {"class": cls, "since": (newsub or {}).get("since") or now_str()}
        if _txt_done:
            why = why + (" | next run: the .docx half - the .txt half is at its goal "
                         "(%d of 244 clean)" % TXT_GOAL_CLEAN)
        else:
            why = why + " | next run: the .%s half" % other
    return cls, why, state


def main(argv):
    if "--leverage" in argv:
        # THE GATE MUST REACH THIS PATH TOO. decide() refuses a class while pending work is open, but
        # --leverage is a separate branch that never calls decide(), so a run that reads the leverage
        # table sees a ranked list and picks from it without ever being told the gate is shut. The 04:52
        # run did exactly that: classpick exited 3 with "PENDING FIRST: 18 item(s)" on the plain path,
        # and the run went to 18_displacement anyway because it had read --leverage instead.
        _r = refusals()
        if _r["google"] or _r["lo"]:
            print("refused: STAGE A: google %d refused (%d of %d rows CURRENT on the tree engine), "
                  "libreoffice %d refused of %d rows - the only legal row is 00_page_count "
                  "[page-count]. Pending rows and new classes wait for it."
                  % (_r["google"], _r["google_tree"], _r["google_rows"], _r["lo"], _r["lo_rows"]))
            print("")
        _np, _nd, _nw = _pending()
        if _np > 0:
            print("refused: PENDING FIRST: %d item(s) you can close - take them in the order "
                  "pending.py gives before any new class. (%d more need a decision and do not block "
                  "you.) %s" % (_np, _nd, _nw))
            print("")
            print("The leverage table below is what each check is WORTH, not permission to take one.")
            print("")
        # WHAT EACH CHECK IS WORTH IN CLEAN DOCUMENTS.
        #
        # "Documents affected" is the metric the table ranks by, and it is the wrong one: fixing
        # 32_stroke_lines alone takes exactly TWO documents to clean, because those 145 documents each
        # fail several checks and losing one failure does not make a document clean.
        #
        # This prints what a fix is actually worth, and then shows which checks travel together - because
        # checks that always co-occur are one construct and one fix clears all of them.
        lv = clean_leverage()
        if not lv:
            print("no gverify results - cannot compute leverage", file=sys.stderr)
            return 3
        # THE COLUMN IS A SHARE, NOT A COUNT, AND ITS HEADER SAID THE OPPOSITE.
        #
        # clean_leverage() sums 1/len(failed) per document: a check that is the ONLY failure is
        # worth 1.0 of that document, one of five worth 0.2. The table printed that sum under the
        # header "worth, in CLEAN documents", so 18_displacement read as "worth 100.2 clean
        # documents" while clearing it ALONE makes exactly the documents clean where it is the only
        # failure (53 of 244 on 28 Dec). Measured 28 Dec: the header is what a run quotes, and the
        # run that quoted it took 18_displacement for the eleventh time. Both numbers are printed
        # now, each under its own name: the share, and the count that clearing it alone produces.
        solo = clean_if_fixed_alone()
        print("  %-30s %8s %14s" % ("check", "share", "alone -> clean"))
        print("  " + "-" * 54)
        for c, v in sorted(lv.items(), key=lambda x: -x[1]):
            print("  %-30s %8.1f %14d" % (c, v, solo.get(c, 0)))
        print()
        print("  share = the sum of 1/len(failed) over the documents that fail this check: how much of")
        print("          a clean document the check is holding back, NOT a count of documents.")
        print("  alone -> clean = the documents where this check is the ONLY failure. That is the whole")
        print("          of what clearing it on its own can produce, and it is the number to quote.")
        print()
        _ceiling()
        # the shapes: which sets of checks a document fails, most common first
        from collections import Counter
        sets = Counter()
        for f in os.listdir(GV):
            if not f.endswith(".json"):
                continue
            try:
                j = json.load(open(os.path.join(GV, f), encoding="utf-8"))
            except Exception:
                continue
            if j.get("status") == "page_count_refused":
                continue
            fs = frozenset(j.get("failed") or [])
            if fs:
                sets[fs] += 1
        if sets:
            print()
            print("  the shapes - a set of checks one document fails, most common first:")
            print("  %5s  %s" % ("docs", "checks"))
            print("  " + "-" * 52)
            for st, n in sets.most_common(8):
                print("  %5d  %s" % (n, ", ".join(sorted(st))[:60]))
            print()
            print("  Checks that always travel together are ONE CONSTRUCT. One fix clears all of them;")
            print("  fixing one of five has done a fifth of the work.")
        # THE WORTH TABLE IS NOT THE CHOICE, AND THIS BRANCH NEVER SAID SO. Measured 04 Dec: a run
        # read this table, saw 18_displacement at 51.8, and took it - for the eleventh time in twenty
        # runs, on a class that has landed nothing in 200+ attempts, while 45_char_accuracy returned
        # 4 documents per run. The table answers "what is a check worth", not "which class next", and
        # nothing on this path said that out loud. Print the class the rotation would take, here, so
        # the two readings cannot be confused.
        try:
            _c, _w, _s = decide()
            if _c:
                print()
                print("  the class the rotation would take: %s" % _c)
                print("  why: %s" % (str(_w or "no reason recorded")[:220]))
                print("  the table above says what a check is WORTH. It is not permission to take it.")
                print("  worth is not return: ATTEMPTS.json carries moved/attempts per class.")
        except Exception:
            pass
        return 3 if _np > 0 else 0   # same exit code the plain path uses when the gate is shut

    # IT ADVISES. IT DOES NOT DECIDE.
    #
    # The user, 21 Nov: "agar ham rotation wala kaam hee khatam kar de aur poora decision fixer ko hee de de
    # ... mujhe lagta hai rotation ki wajah se bohot saare leads choot gye honge".
    #
    # They were right, and the record says so. The rotation ranked by the LibreOffice column for two days
    # and dropped the 145-document class off the list. It sat on a 3-document class for 19 attempts. It
    # parked the two largest classes on the strength of one approach. And on 21 Nov it was about to walk
    # away from a measured lead worth 36.3 clean documents because sum(moved) said zero.
    #
    # What it was good for is one thing: remembering. That memory is not the rotation - it is
    # ATTEMPTS.json, FINDINGS/, HYPOTHESES.md and the class tables, and every one of them is read by the
    # run anyway.
    #
    # So this prints the evidence and a suggestion, and the run decides. There is no rule that the run must
    # take the suggestion, and there is no penalty for not taking it - only the requirement that whatever
    # it takes, it says why in the report.
    cls, why, state = decide()
    if "--exhaust" in argv:
        # the run records the class it gave up on, and why. Never silently.
        i = argv.index("--exhaust") + 1
        if i >= len(argv):
            print("--exhaust needs a class name", file=sys.stderr)
            return 2
        name = argv[i].strip()
        why = " ".join(argv[i + 1:]).strip() or "no reason recorded"
        rot = load(ROTATION, {})
        dead = rot.get("exhausted") or {}
        dead[name] = "%s - %s" % (now_str(), why)
        rot["exhausted"] = dead
        save(ROTATION, rot)
        print("recorded as exhausted: %s" % name)
        print("  reason: %s" % why)
        return 0
    if "--status" in argv:
        rot = load(ROTATION, {})
        # THE DISPLAY MUST SHOW THE ORDER THE PICKER ACTUALLY USES. It printed ranking(), which is by
        # document count, while _pick had already been changed to order by expected fixes - so a run
        # reading this status would see 18_displacement at number 1 and go there by hand, which is
        # exactly the loop the reordering exists to break.
        _r0 = ranking()
        _rows0 = [(n, d, len(attempts_for(n)), moved_of(attempts_for(n))) for n, d in _r0]
        rank = [(r[0], r[1]) for r in by_expected_fixes(_rows0)] if _rows0 else _r0
        print("rotation")
        print("  current : %s" % (rot.get("class") or "-"))
        print("  since   : %s" % (rot.get("since") or "-"))
        print("  ranking :")
        # THE SAME DEAD SET _pick USES. This printed ROTATION.json's two hand-written entries
        # while the picker was skipping 93 classes, so the status showed a class as open that the
        # picker had already refused - a display that disagrees with the thing it displays.
        dead = dict(exhausted())
        for _k, _v in skipped_classes().items():
            dead.setdefault(_k, _v)
        if dead:
            print("  exhausted:")
            for k, v in dead.items():
                print("    %s  (%s)" % (k, v))
            print("  ranking :")
        for i, (n, c) in enumerate(rank[:12]):
            mark = "  <- now" if n == rot.get("class") else ("  [exhausted]" if n in dead else "")
            h = attempts_for(n)
            print("    %2d. %-30s %4d docs  %2d attempt(s), moved %d%s"
                  % (i + 1, n, c, len(h), moved_of(h), mark))
        return 0
    if "--json" in argv:
        print(json.dumps({"class": cls, "why": why, "state": state}, indent=1))
        return 0
    if cls is None:
        print("refused: %s" % why, file=sys.stderr)
        return 3
    # THE EXHAUSTED MAP MUST SURVIVE THE POINTER WRITE. This wrote `state` alone, so every call that
    # moved the rotation silently erased the record of which classes were exhausted - and the very next
    # call put the rotation straight back on 32_stroke_lines, the class 18 attempts had already failed on.
    # Found by watching it happen: after marking two classes dead it still picked the first.
    merged = dict(load(ROTATION, {}))
    merged.update(state)
    merged["exhausted"] = (load(ROTATION, {}).get("exhausted")
                           or state.get("exhausted") or {})
    save(ROTATION, merged)
    # THE CEILING BELONGS ON THIS PATH TOO - IT IS THE PATH A RUN ACTUALLY READS. Measured
    # 28 Dec: this printed a suggestion worth 1 document while 212 of 244 were held by skipped
    # classes, and nothing on the page said the goal could not be reached from here.
    _ceiling()
    print("")
    print("suggest : %s" % cls)
    print("because : %s" % why)
    print("")
    print("  THAT IS A SUGGESTION, NOT AN ORDER. You decide, on this evidence plus what you have read")
    print("  in FINDINGS/ and HYPOTHESES.md. Take it, or take something else and say why. What you may")
    print("  not do is take something without a reason - the report has to carry the reason.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
