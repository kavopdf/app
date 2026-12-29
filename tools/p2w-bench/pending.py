#!/usr/bin/env python3
"""pending.py - nothing new starts while anything is unfinished.

WHY THIS EXISTS

A fixer run can end with work half-done in four different ways, and each one leaves a different
kind of debt:

  * it wrote down what the next run should do, and the next run took a fresh class instead
  * it deployed a subagent, and the finding never arrived - or arrived and nobody read it
  * it kept a fix that was measured on thirty documents, and the other 180 were never checked
  * it hit a wall, wrote it in BLOCKERS.md, and the wall is still there

None of those is visible from the class list. A run that picks the biggest OPEN class looks
productive and leaves the debt to grow. So this tool answers one question - is anything
unfinished? - and the brief makes it a gate: while it lists something, that is the work.

    python3 tools/p2w-bench/pending.py            # human
    python3 tools/p2w-bench/pending.py --json     # machine

Exit 0  nothing pending - a new class may be taken
Exit 1  pending - the items printed are the work, in the order they should be done
"""
import json, os, re, sys, time, time

try:
    from beacon import beat
except Exception:
    def beat(*a, **k):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
# THE REPO ROOT. Findings are written to BOTH FINDINGS/ trees - tools/p2w-bench/FINDINGS/ has
# 621 files and the repo-root FINDINGS/ has 182, and the newest, most important one (report 12,
# the finding that took two documents to 47/47) was in the half nothing read. See _findings().
ROOT = os.path.dirname(os.path.dirname(HERE))
HANDOFF  = os.path.join(HERE, "HANDOFF.json")
ATTEMPTS = os.path.join(HERE, "ATTEMPTS.json")
GATE_SNAP = os.path.join(HERE, "GATE-SNAPSHOT.json")
BLOCKERS = os.path.join(HERE, "BLOCKERS.md")
RATCHET_GOOGLE = os.path.join(HERE, "RATCHET-GOOGLE.json")
FINDINGS = os.path.join(HERE, "FINDINGS")
RUN      = os.path.join(HERE, "RUN.json")

# An agent still 'running' after this long has almost certainly died with its run. The finding may
# still arrive - that is what the file is for - but the next run should not wait on it silently.
AGENT_SILENT_MIN = 40

# AND AN AGENT THAT NEVER CAME BACK MUST EVENTUALLY LEAVE THE QUEUE.
#
# AGENT_SILENT_MIN only changes the WORDING of the row - it still appends an item, so a subagent
# that died with its run produces a pending row for ever. Measured 24 Nov: five rows sat at
# status=running with finding='' from 08:20 and 14:00, and the watchdog's own diagnosis was that
# the queue can never shrink, so classpick.py refuses to name a class, so every fixer run
# hand-picks, and today it hand-picked three classes the rotation had already demoted.
#
# Past this age with no finding, the agent is dead: it is counted once and dropped.
AGENT_DROP_MIN = 180


def _load(p, default):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return default


def _patches():
    """Every .patch in both trees, as (dir, name), the same shape _findings() returns."""
    out = []
    for d in (FINDINGS, os.path.join(ROOT, "FINDINGS")):
        try:
            for f in os.listdir(d):
                if f.endswith(".patch"):
                    out.append((os.path.abspath(d), f))
        except Exception:
            pass
    return out


def _findings():
    """Every finding .md, from BOTH trees.

    THERE ARE TWO FINDINGS DIRECTORIES AND THIS READ ONE. Measured 04 Dec: report 12's
    FINDINGS/18-PITCH-DRIFT-BOUNDED-AND-ONE-DOCUMENT-MEASURED-CLEAN-04DEC-fixer.md - the finding that
    took two documents to 47/47 in Google - sits in the REPO-ROOT FINDINGS/, while this function read
    tools/p2w-bench/FINDINGS/ only. 621 files there, 182 here, and the newest and most important was
    in the half nobody read. Returns (dir, name) so the caller can open the right file.
    """
    out = []
    for _d in (FINDINGS, os.path.join(ROOT, "FINDINGS")):
        try:
            for f in os.listdir(_d):
                if f.endswith(".md") and f != "README.md":
                    out.append((_d, f))
        except Exception:
            continue
    return out


# THE SKIP RULE HAS TO BE APPLIED HERE OR IT IS NOT APPLIED AT ALL.
#
# skip.py counts attempts and marks an item skipped after its limit. But this tool never read that
# file, so a skipped row kept coming back every run and the skip never happened - the counter and the
# list were two different opinions about the same row. Measured 05 Dec: 5 items tracked in
# ATTEMPTS.json, 95 rows in this list, and not one of the 95 consulted the counter.
#
# The id is "kind:who", both of which pending.py already emits, so it is stable across runs.
def _skip_state():
    """{id: row} from ATTEMPTS.json, keyed exactly as skip.py keys it."""
    try:
        _d = _load(ATTEMPTS, {})
    except Exception:
        return {}
    return _d if isinstance(_d, dict) else {}


def _limit_for(it):
    """How many attempts this row gets, read from skip.py rather than copied.

    The limit lives in skip.py's LIMITS and is keyed by the kind before the first colon. Copying it
    here would be a second definition that drifts; loading the file is how health.py already reads
    round.py's CLAIM_STALE_MIN, for the same reason.
    """
    try:
        import importlib.util as _ilu
        _spec = _ilu.spec_from_file_location("_skipmod", os.path.join(HERE, "skip.py"))
        _mod = _ilu.module_from_spec(_spec)
        _spec.loader.exec_module(_mod)
        return _mod.limit_for("%s:%s" % (it["kind"], it["who"]))
    except Exception:
        return None


def _attempts_for(it, _sk):
    """The attempts this row has actually had, summed over the ledger keys it has been known by.

    A findings group is re-keyed when its size tier changes (`defect-group` -> `defect-group-big`),
    and the tally stays under the old key. Reading one key counts part of the work or none of it -
    measured 25 Dec: `defect-group-big:header-footer` read 1 of 10 with 2 recorded, and
    `defect-group-big:margin` read 0 of 10 with 1 recorded. The sum is skip.py's own `attempts_for`
    so the queue and the recorder cannot disagree about the count.
    """
    _id = "%s:%s" % (it["kind"], it["who"])
    try:
        import importlib.util as _ilu
        _spec = _ilu.spec_from_file_location("_skipmod2", os.path.join(HERE, "skip.py"))
        _mod = _ilu.module_from_spec(_spec)
        _spec.loader.exec_module(_mod)
        return _mod.attempts_for(_sk, _id)
    except Exception:
        return ((_sk.get(_id) or {}).get("attempts") or 0)


def _gate_first(items):
    """Gate rows first, everything else in the order it already had.

    THE ROW THE RUN IS TOLD TO TAKE MUST BE A ROW IT MAY ATTEMPT. skip.py --attempt refuses an id
    outside the gate, and this list printed salary-slip first - not in the gate - so "take the
    queue's first row" pointed at a row that would be refused. Measured 08 Dec: 3 of the first 10
    rows were gate rows, and 62 of the 63 gate rows had never been attempted.

    READ THE SNAPSHOT FILE, NOT snapshot.status(): that function shells out to `pending.py --json`
    to learn the queue, so calling it from here is this file spawning itself - measured 08 Dec, the
    first version of this fix turned a 16-second run into a 290-second timeout.

    The matching rule is the snapshot's own: a frozen id counts as open when the whole id is in the
    queue, or when its document is (the page-count defect re-keys rows from regression:<doc> to
    page-count:<doc>, and the document is the same work under a new name).
    """
    try:
        d = _load(GATE_SNAP, {})
    except Exception:
        return items
    frozen = list((d or {}).get("ids") or [])
    if not frozen:
        return items
    have = {("%s:%s" % (it.get("kind"), it.get("who"))): it for it in items}
    by_who = {}
    for i in have:
        by_who.setdefault(i.split(":", 1)[1], []).append(i)
    open_ids = set()
    for f in frozen:
        if f in have:
            open_ids.add(f)
        else:
            c = by_who.get(f.split(":", 1)[1]) or []
            if c:
                open_ids.add(c[0])
    if not open_ids:
        return items
    return sorted(items, key=lambda it: 0 if ("%s:%s" % (it.get("kind"), it.get("who"))) in open_ids else 1)


# Outcomes a skip.py history entry can carry that mean the row is NOT decided: the attempt ran and
# found the work still owed. Kept here as data so a reader can see the whole vocabulary in one place.
_UNDECIDED_OUTCOMES = ("verification-failed", "still-failing", "not-decided")


def _skipped_ids():
    """Ids that skip.py has marked skipped. These are not work any more."""
    return set(k for k, v in _skip_state().items()
               if isinstance(v, dict) and v.get("state") == "skipped")


def _apply_skip(items):
    """Drop items skip.py has skipped, and report how many went.

    TWO KEY SPACES, AND ONLY ONE OF THEM WAS EVER COMPARED.

    Measured 07 Dec: this built the id as "<kind>:<who>" - regression:very-long-single-column-table -
    while skip.py keys its records by CLASS: 18_displacement, row-rung-one-bucket, TXT_PAGE_WIDTH.
    The two strings can never be equal, so _skipped_ids() had nine entries and this dropped nothing:
    a class could be skipped after five attempts and every document failing it came back in the next
    queue, for ever. Pending went 63 -> 64 -> 65 across the afternoon while the fixer worked.

    A row now also goes when EVERY check it fails belongs to a skipped class. Partial overlap is not
    enough - very-long-single-column-table fails 04_chars_missing, 18_displacement, 27_text_off_page
    and 44_header_footer, so skipping 18_displacement leaves three checks that still need work and
    the row stays. Dropping it would be the opposite fault: hiding work because a neighbour is done.
    """
    _sk = _skipped_ids()
    _att = _skip_state()
    if not _sk:
        # THREE VALUES, LIKE EVERY OTHER EXIT FROM THIS FUNCTION.
        #
        # Measured 23 Dec 2026: this returned two and main() unpacked three
        # (`items, _n_skipped, _n_spent = _apply_skip(items)`), so the queue printer raised
        # `ValueError: not enough values to unpack (expected 3, got 2)` and printed no queue at
        # all. It stayed hidden because `_skipped_ids()` is normally non-empty - 59 records on the
        # day - so this early return was never taken. The moment the ledger could not be read (a
        # corrupted ATTEMPTS.json, a fresh clone, every skip reset) the empty skip set took this
        # branch and the tool died instead of reporting "nothing skipped".
        #
        # A queue printer that crashes on an empty skip set is a detector going silent exactly
        # when it has least to say, and the gate reads this payload: snapshot.py fell back to
        # `live = {}` and reported 57 frozen rows open where the honest number was 23. The other
        # caller (line 1776) already slices `[:2]`, so the third value costs it nothing.
        return items, 0, 0
    # A REFUSAL IS NOT A PASS, AND IT IS NOT A SKIP EITHER.
    #
    # OWNERSHIP.md 4.1: while Google or LibreOffice refuses a document, the only row a run may take
    # is [page-count]. skip.py holds such a row open for that reason. This filter did not, so the
    # rows attempt.py had marked `skipped` BEFORE that rule existed stayed hidden: measured 16 Dec,
    # 9 Google page-count refusals in benchmarks/gverify and ONE page-count row in this queue. The
    # other eight were counted under "SKIPPED by the skip rule and not counted above" - work the
    # hard rule orders, removed from the list by a state written under a rule that no longer applies.
    # Nothing else changes: a page-count row still carries skip.py's own attempt limit, and the
    # moment both refusal counts read zero this exemption does nothing at all.
    _refusals = 0
    try:
        _refusals = len(_page_count_refused()) + len(_lo_page_count_refused())
    except Exception:
        _refusals = 0
    _keep, _gone, _spent = [], 0, 0
    for _i in items:
        _id = "%s:%s" % (_i.get("kind"), _i.get("who"))
        if _id in _sk:
            if _refusals and str(_i.get("kind")) in ("page-count", "page-count-lo"):
                _keep.append(_i)
                continue
            _gone += 1
            continue
        # A ROW WHOSE ATTEMPTS ARE SPENT IS NOT WORK, AND IT WAS BEING HANDED OUT AS ROW 1.
        #
        # Measured 19 Dec 2026: nine `regression` rows sat at exactly 5 of 5 attempts with their
        # state still `open`, so this queue listed `regression:eq-display-02` (5 of 5) as row 1 and
        # a run that took it would have made a sixth attempt on a budget the order had already
        # spent - the row's own line says "attempts: 5 of 5" while the list says "take this next".
        # attempt.py marks a row skipped at the moment it records the attempt that reaches the
        # limit, but a row whose last attempt was recorded before that block existed never got the
        # mark and nothing ever re-read it. The limit is skip.py's own `limit_for`, so this test
        # cannot disagree with attempt.py's, and a page-count row stays open under the same
        # mandatory rule attempt.py applies: a refusal outranks the budget.
        _lim = _limit_for(_i)
        if _lim:
            _rec = _skip_state().get(_id) or {}
            _n_tried = _attempts_for(_i, _att)
            # AN ATTEMPT THAT PROVED THE WORK IS STILL OWED IS NOT A SPENT BUDGET.
            #
            # The spent rule above drops a row at its limit because "a budget already spent is not
            # work". True for a row whose attempts tried and failed to land. FALSE for a
            # `defect-group-closed` row, whose one attempt is a VERIFICATION: if the verification
            # finds the class still failing, the row has not been decided - it has been proved open,
            # and dropping it is the detector going quiet exactly when it fired.
            #
            # Measured 23 Dec: `defect-group-closed:symbol` was verified against the stores, its own
            # check t03_symbols still failed on Prakashan_Print_Fidelity_Handbook, the attempt was
            # recorded with outcome `verification-failed`, and this rule then removed the row from
            # the queue at 1 of 1 - a failing class with no row anywhere. The outcome is read from
            # skip.py's own record, so the two tools cannot disagree about what was decided.
            _undecided = (_rec.get("history") or [{}])[-1].get("outcome") in _UNDECIDED_OUTCOMES
            if (_n_tried >= _lim and not _refusals and not _undecided
                    and str(_i.get("kind")) not in ("page-count", "page-count-lo")):
                _gone += 1
                _spent += 1
                continue
        # THE CHECKS THIS ROW FAILS, READ FROM ITS OWN `what`. A regression row carries them as
        # "Google on this engine 43/47, failing 04_chars_missing, 18_displacement, ...".
        _checks = []
        _what = str(_i.get("what") or "")
        if "failing " in _what:
            _tail = _what.split("failing ", 1)[1]
            for _c in _tail.replace(";", ",").split(","):
                _c = _c.strip().strip(".")
                if _c and not _c[0].isdigit() or (_c and _c[0].isdigit() and "_" in _c):
                    if _c:
                        _checks.append(_c)
        if _checks and all(_c in _sk for _c in _checks):
            # ANNOTATE, DO NOT DROP. A ROW THAT VANISHES IS A ROW NOBODY RE-OPENS.
            #
            # Dropping it would take pending 65 -> 64 and look like progress while the document was
            # simply hidden - and the user's standing rule is that nothing is left out. Keeping it with
            # the reason written on it does the two things that matter: the fixer stops spending
            # attempts on a class that is already skipped, and the row is still on the list for the
            # day someone unskips it.
            _i = dict(_i)
            _i["why"] = ("%s - every check it fails belongs to a skipped class (%s), so no attempt "
                         "here can land until one of them is unskipped"
                         % (str(_i.get("why") or "").rstrip("."),
                            ", ".join(sorted(set(_checks)))[:90]))
            _i["blocked_by_skip"] = sorted(set(_checks))
            _keep.append(_i)
            continue
        _keep.append(_i)
    return _keep, _gone, _spent
# A PROVEN FIX THAT WAS NEVER LANDED IS OUTSTANDING WORK, AND NOTHING COUNTED IT.
#
# Measured 04 Dec: FINDINGS/18-PITCH-DRIFT-BOUNDED-AND-ONE-DOCUMENT-MEASURED-CLEAN-04DEC-fixer.md
# records two documents taken to 47/47 in Google - table-with-no-header-row and
# 320_balance_sheet_statutory - and says in its own fourth paragraph "Neither is landed in the engine
# yet". pending.py printed "NOTHING PENDING", so the next run was free to take a new class while the
# only measured, renderer-proven win on the board sat unlanded. The finding was in the tree and its
# own text said it had not landed; nothing read it.
#
# The marker is explicit on purpose. A finding is only outstanding if it SAYS it did not land - four
# of the 182 findings carry that phrase, so this cannot flood the queue, and a finding that never
# mentions landing is not claimed either way.
_UNLANDED = (
    "is not landed", "is landed in the engine yet", "not landed in the engine",
    "neither is landed", "nothing was landed",
)


# ONLY RECENT ONES. Measured 04 Dec: the phrase matches 18 findings, and the oldest is from 25 Nov -
# a week in which the engine changed many times, so "not landed" in a 25 Nov finding says nothing about
# today. An unfiltered list would print 18 items and tell every run "do not take a new class until it
# is empty", which blocks the pipeline on stale notes. A finding is outstanding only if it is recent
# enough that the engine it measured is still the engine in the tree.
UNLANDED_MAX_AGE_H = 48


def _unlanded_findings():
    """Findings that say, in their own words, that their fix was not landed - recent ones only."""
    out = []
    _cut = time.time() - UNLANDED_MAX_AGE_H * 3600
    _mon = {m: i + 1 for i, m in enumerate(
        ("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"))}
    for _d, name in _findings():
        _fp = os.path.join(_d, name)
        # THE FILE'S mtime IS USELESS HERE - a fresh clone stamps every file with the checkout time,
        # so a week-old finding and this morning's look identical. The finding's OWN NAME carries the
        # date (25NOV, 02DEC, 04DEC), so the age is read from that. A name with no date is not
        # surfaced: this item exists to catch a fix that is still fresh, and "unknown age" is not
        # evidence that it is.
        _m = re.search(r"(\d{2})([A-Za-z]{3})", name)
        if not _m:
            continue
        _mo = _mon.get(_m.group(2).lower())
        if not _mo:
            continue
        try:
            _ts = time.mktime((time.localtime().tm_year, _mo, int(_m.group(1)),
                               23, 59, 0, 0, 0, -1))
            if _ts > time.time() + 86400:          # a December name read in January is last year
                _ts = time.mktime((time.localtime().tm_year - 1, _mo, int(_m.group(1)),
                                   23, 59, 0, 0, 0, -1))
        except Exception:
            continue
        if _ts < _cut:
            continue
        try:
            text = open(_fp, encoding="utf-8", errors="replace").read()
        except Exception:
            continue
        low = text.lower()
        hit = next((m for m in _UNLANDED if m in low), None)
        if not hit:
            continue
        # A REFUTED ARM HAS NOTHING TO LAND, AND IT WAS BEING COUNTED AS WORK TO LAND.
        #
        # The phrase list matches "nothing was landed", and a finding that says "Nothing was landed:
        # the arm is refuted, and the engine is back on ef0f3dc7" matches it exactly - so a record of
        # a measured REFUTATION was printed to every run as work it must land first. Measured 06 Dec:
        # the first three items of the list were all refutations, and the fixer's own commit says it
        # opened them, found they were already resolved, and moved on. The list said 89 items; the
        # work in it was smaller.
        #
        # The distinction is not the word "refuted" - a finding may refute one arm and still say
        # "apply this patch" for another. It is whether the finding asks for a LANDING. So: refuted,
        # and no instruction to land anything, means the row is a record and not a queue item.
        _landing = ("land this", "apply this", "git apply", "apply the patch", "land the",
                    "must land", "needs landing", "patch is ready", "patch verified")
        if "refut" in low and not any(_l in low for _l in _landing):
            continue
        # THE AUTHOR'S OWN HEADLINE OUTRANKS A SECTION THEY WROTE EARLIER.
        #
        # A finding is written when its fix is NOT landed, so it carries a section like
        # "## Why it is NOT landed" - and when the fix lands later, nobody rewrites the body, they write
        # the next finding. Measured 06 Dec: `TXT-COLUMN-REORDER-FIXED-05DEC-agent.md` opens with
        # "Column interleaving is FIXED on the test documents" and says "landed" seven times, yet its
        # body still has that heading, so the phrase match put it back in the queue as work to land -
        # while the fix has been in HEAD since 627669db. The 15:57 report counted this class of row as
        # "14 rows without a build".
        #
        # The first markdown heading is the author's verdict on the file. If it says FIXED or LANDED,
        # the row is a record of a finished job, whatever a later section was arguing at the time.
        _title = ""
        for _ln in text.splitlines():
            if _ln.strip().startswith("#"):
                _title = _ln.strip().lstrip("#").strip().lower()
                break
        if _title and ("fixed" in _title or "landed" in _title):
            continue
        # the SENTENCE that carries the marker, so the item says what it means. A markdown heading
        # ("## Why it is not landed") carries the words but not the meaning, so headings are skipped
        # and the first real sentence after one is taken.
        lines = text.splitlines()
        line = ""
        for _i, ln in enumerate(lines):
            t = ln.strip()
            if hit not in t.lower():
                continue
            if t and not t.startswith(("#", "|", ">")):
                line = t
                break
            # the marker is in a heading or a table row: the meaning is in the lines under it
            for _nx in lines[_i + 1:_i + 6]:
                _t = _nx.strip()
                if _t and not _t.startswith(("#", "|", ">", "-", "*", "```")):
                    line = _t
                    break
            if line:
                break
        if not line:
            line = "(the finding says it did not land; open it for the measurement)"
        out.append({"file": name, "says": line[:240]})
    out.sort(key=lambda d: d["file"])
    return out


def _finding_landed(a):
    """Did this agent actually land a finding?

    AN AGENT IS NOT SILENT JUST BECAUSE TIME PASSED. This list called every agent older than the
    threshold "no finding committed - it may have died" without ever looking. Measured 18 Nov: two
    agents were reported dead at 59 minutes while both of their findings sat in FINDINGS/ - A at
    10,100 bytes and B at 12,406 bytes, committed an hour earlier. The run that read this list would
    have re-deployed work it already had.
    """
    # A LANDED FINDING IS A LANDED FINDING WHATEVER CASE IT WAS FILED IN, AND THE ANGLE IS NOT IN
    # THE FILENAME. Two more ways this test lied, found 30 Nov: agent gateExplore-02 was reported
    # "deployed 86 min ago and no finding committed - it may have died" while
    # FINDINGS/GATE-PRODUCER-LEG-29NOV.md had been sitting there for a day, because (a) the match was
    # case-sensitive and (b) it also demanded the agent's ANGLE ("Explore") appear in the filename -
    # but the angle is the approach, not the subject, and no finding is ever named after it.
    # Normalise both sides and match on the class alone.
    def _norm(t):
        return "".join(ch for ch in str(t).lower() if ch.isalnum())
    d = os.path.join(HERE, "FINDINGS")
    if not os.path.isdir(d):
        return ""
    cls = (a.get("class") or "").split(" / ")[0].strip()
    if not cls:
        return ""
    _c = _norm(cls)
    if not _c:
        return ""
    for f in sorted(os.listdir(d)):
        if _c in _norm(f):
            return f
    return ""


def _retired_files():
    """The .md names RETIRED.md says describe a pipeline that no longer runs.

    A blocker comparing the live tables against one of these is not a defect in the live pipeline
    and cannot be closed by any run. round.py already refuses to read them; this is the same guard
    for pending.py, which was counting them as owed work.
    """
    import re
    out = []
    try:
        with open(os.path.join(HERE, "RETIRED.md"), encoding="utf-8") as f:
            for line in f:
                if not line.lstrip().startswith("|"):
                    continue
                for name in re.findall(r"`([A-Za-z0-9_.-]+[.]md)`", line):
                    if name not in out:
                        out.append(name)
    except Exception:
        return []
    return out


def _epoch(s):
    """Epoch seconds from "YYYY-MM-DD HH:MM", or 0 when it does not parse."""
    import datetime as _dt
    for fmt in ('%Y-%m-%d %H:%M', '%Y-%m-%d'):
        try:
            return _dt.datetime.strptime((s or '').strip()[:16], fmt).timestamp()
        except Exception:
            pass
    return 0


# A CARRIED-OVER NOTE THAT HAS BEEN RE-APPENDED TO ITSELF IS ONE ITEM, NOT FIFTY.
#
# HANDOFF.json's `next` is written by every run, and a run that reads classpick's refusal writes that
# refusal back into it. The next run reads the field, is refused again, and writes again - so the field
# grows by one copy of the SAME paragraph per run, and pending.py printed it verbatim as item 1.
# Measured 27 Nov: item 1 was 26,417 bytes, the same three-sentence paragraph 42 times, the only
# difference between copies being the number in "PENDING FIRST: N item(s)". The item is the first thing
# the brief tells a run to read, so an unreadable item 1 is how every run came to skip the list and take
# a class instead.
#
# This is PRESENTATION ONLY: the row is still one carry-over, still first, still carries the instruction.
# Nothing is dropped from the queue - the duplicates are copies of one note, not separate work. The count
# inside the note is also labelled for what it is: the number the run that wrote it saw, not today's.
CARRY_MAX_CHARS = 1400


def _collapse_carry(text):
    """Return (printable text, how many copies of the paragraph it held).

    Inert on a normal handoff: when the note is not self-repeated the text comes back unchanged.
    """
    import re as _re
    raw = (text or "").strip()
    n = len(_re.findall(r"PENDING FIRST: \d+ item", raw))
    if n > 1:
        # Split into sentences and keep the first occurrence of each. The stamp line is identical
        # between copies except for its number, so it is matched and collapsed separately - otherwise
        # 42 near-identical lines survive a pass that was meant to leave one paragraph.
        parts = [p for p in _re.split(r"(?<=[.!?])\s+", raw) if p.strip()]
        seen, kept = set(), []
        for p in parts:
            key = " ".join(p.split())
            if key in seen:
                continue
            seen.add(key)
            kept.append(p)
        out, stamped = [], False
        for p in kept:
            if _re.match(r"PENDING FIRST: \d+ item", p):
                if stamped:
                    continue
                stamped = True
            out.append(p)
        raw = " ".join(out)
    if len(raw) > CARRY_MAX_CHARS:
        raw = (raw[:CARRY_MAX_CHARS].rstrip()
               + " [...] truncated by pending.py - the carried note was %d bytes" % len(text or ""))
    return raw, n


# A DOCUMENT THAT WAS FINE AND IS NOW WORSE IS THE FIRST THING TO FIX, NOT THE LAST.
#
# Measured 04 Dec: benchmarks/RANKING.csv against benchmarks/RANKING-BASELINE.csv (the 15 Nov
# reference) shows 84 documents whose share5 rose - and share5 is the fraction of text pixels more
# than 5 pt from where the source put them, so a RISE is damage. The worst is
# table-with-no-header-row at 0.61 -> 46.58. The brief carried a GATE for this ("no document may get
# worse") but a gate only stops the next one; nothing turned the existing damage into work, so
# pending.py printed PENDING (1) and every run went looking for a new class while 84 documents sat
# worse than they were on 15 Nov.
#
# EVERY RISE IS A REGRESSION. Measured 04 Dec: 84 documents sit worse than the 15 Nov baseline, and
# the first cut of this list carried a 1.0 share-point floor, which silently dropped 18 of them - the
# ones between 0.01 and 1.0. The user's rule: "documents improvement ho sakta hai lekin regression
# nhi" - an improvement may be small and still be an improvement, but a regression is damage however
# small, and a floor that hides the small ones is a floor that hides real damage.
#
# So the floor is gone: any rise at all is listed. The ordering still puts the worst first, so the
# run spends its slot where the damage is largest, but every damaged document is on the list and none
# is written off as noise.
REGRESSION_MIN = 0.0
RANKING = os.path.join(ROOT, "benchmarks", "RANKING.csv")
BASELINE = os.path.join(ROOT, "benchmarks", "RANKING-BASELINE.csv")


_CLOSED_STORE_INDEX = None


def _closed_group_refuted(_fg, _key):
    """[(document, [check, ...])] that refute a prose-`closed` group, read from the stores.

    A FINDING'S OWN WORDS ARE NOT A MEASUREMENT OF THE CORPUS. `findings-group.py` marks a group
    closed when every file contains a refute word and none a land word - a keyword scan of prose.
    pending.py then emitted it as `defect-group-closed`, a kind skip.py gives ONE attempt ("the work
    is to VERIFY the refutation"), so the first attempt auto-skipped the row.

    Measured 23 Dec: the `symbol` group is filed closed while `Prakashan_Print_Fidelity_Handbook`,
    a document its own files name, still fails t03_symbols and t07_symbol_counts in the .txt store.
    The verification attempt recorded exactly that and reset the skip to avoid silencing the check.

    So before trusting `closed`, ask the stores: does a document the group's own files name still
    fail a check the group's own files name? A hit means the group is NOT closed and the caller
    carries it as an open defect group, with the attempts its size earns.
    """
    global _CLOSED_STORE_INDEX
    if _CLOSED_STORE_INDEX is None:
        _fail = {}
        try:
            for _n, _rec in _google_store().items():
                _fail.setdefault(_n, set()).update(_rec.get("failed") or ())
        except Exception:
            pass
        try:
            import csv as _csv
            for _r in _csv.DictReader(open(TXT_RANK, encoding="utf-8")):
                _fl = {x for x in (_r.get("failed_ids") or "").split() if x and x != "-"}
                if _fl:
                    _fail.setdefault(_r.get("document") or "", set()).update(_fl)
        except Exception:
            pass
        _docs = set()
        try:
            import csv as _csv2
            for _r in _csv2.DictReader(open(RANKING, encoding="utf-8")):
                if _r.get("document"):
                    _docs.add(_r["document"])
        except Exception:
            _docs = set(_fail)
        _checks = set()
        for _s in _fail.values():
            _checks.update(_s)
        try:
            _bodies = _fg.bodies_by_topic()
        except Exception:
            _bodies = {}
        _CLOSED_STORE_INDEX = (_fail, _docs, _checks, _bodies)
    _fail, _docs, _checks, _bodies = _CLOSED_STORE_INDEX
    try:
        return _fg.closed_is_measured(_bodies.get(_key), _fail, _docs, _checks, _key)
    except Exception:
        return []


def _regressions():
    """Documents worse than the 15 Nov baseline on share5, worst first."""
    import csv
    try:
        cur = {r.get("document"): r for r in csv.DictReader(open(RANKING, encoding="utf-8"))}
        base = {r.get("document"): r for r in csv.DictReader(open(BASELINE, encoding="utf-8"))}
    except Exception:
        return []

    def _f(x):
        try:
            return float(x or 0)
        except Exception:
            return 0.0

    out = []
    for name in cur:
        if name not in base:
            continue
        b, c = _f(base[name].get("share5")), _f(cur[name].get("share5"))
        if c - b > REGRESSION_MIN:      # strictly greater: unchanged is not a regression
            out.append({"doc": name, "before": b, "after": c, "delta": c - b})
    out.sort(key=lambda d: -d["delta"])
    return out


def _verdict_current(name, rec):
    """Is this stored Google record true of the bytes this build emits?

    ONE CURRENCY RULE, AND IT LIVES IN THE TOOL THAT OWNS IT.

    pending.py used to answer this question three times, three ways, in one file:

      * the `open` catch-all compared the record's `engine` STRING with the tree's engine hash;
      * the summary under the header compared it again, the same way;
      * the regression rows did not ask at all, so a verdict from any engine counted.

    A string compare is only one of the two ways a verdict can be true of the bytes this build
    emits. gverify.py's `_record_current` is the other, and the sharper one: a record whose
    `docxml` is the hash this build emits describes the SAME .docx, so its verdict is true of the
    tree whatever engine compiled it.

    MEASURED 20 Dec 2026 on the tree engine 52aee07e3fb0f26f: the committed store holds 244
    records, 236 stamped a252139c6eb989ca and 8 stamped the tree's engine. `gverify.py --report`
    read that store as "google 243 of 243" current, because 235 of the 236 carry a `docxml` this
    build emits. `pending.py` read the SAME store as 137 rows "with no verdict" and 0 closeable,
    because a string compare can see only the 8. Two tools, one store, opposite answers - the same
    defect gverify.py's own `_record_current` comment already records ("pending.py read the same
    store as 'Google on this engine 39/42' for row 1").

    The cost is not cosmetic: a list that cannot see 235 verdicts cannot tell a clean document from
    an unmeasured one, so it cannot say which rows are real work, and the gate it holds shut can
    never open. This loosens nothing - it reads MORE evidence, and a row leaves the list only when
    the verdict says the document is clean.
    """
    if not isinstance(rec, dict) or not rec:
        return False
    try:
        import gverify as _gv
        return bool(_gv._record_current(name, rec))
    except Exception:
        # The bytes cannot be hashed on this pod and the engine string is the only evidence there
        # is - exactly the fallback gverify._record_current itself takes.
        try:
            import regress as _rg2
            _fp = _rg2.engine_fingerprint("docx")
        except Exception:
            _fp = ""
        e = str(rec.get("engine") or "")
        return bool(_fp and e and (e == _fp or _fp.startswith(e) or e.startswith(_fp)))


def _google_store():
    """Every gverify verdict in the committed store, keyed by document name.

    WHY THE REGRESSION LIST NEEDS THIS. `_regressions()` compares `share5`, which is a LibreOffice
    measurement, against the 15 Nov baseline. Google is the truth (FIXER-BRIEF, rule 1), and the two
    disagree: measured 04 Dec, `electricity-bill` rose 16.24 -> 36.78 in the proxy and scored 47/47 in
    Google, and `table-with-no-header-row` - the list's own number one at +45.97 - is in the store's
    Clean table. A run that "restores" one of those to its baseline value trades a Google-clean
    document for a proxy number, which is the trade `regress.py` exists to refuse.

    So the verdict is read here and the row is moved to the end of the list, not deleted: the share5
    debt is real and still has to be paid down, but it is not the first work in the corpus.
    """
    import glob as _glob
    gv = {}
    try:
        for _f in _glob.glob(os.path.join(HERE, "..", "..", "benchmarks", "gverify", "*.json")):
            _j = json.load(open(_f, encoding="utf-8"))
            # A VERDICT IS A `failed` LIST AND A `total`, NOT A `status` FIELD. This first keyed on
            # status and at, then on status alone - both wrong. Measured 04 Dec: 49 records carry a
            # complete failed list and a total but no status and no at, committed that way at 13:04;
            # 14 of them are clean. Requiring a status dropped all 49 and the Google check went
            # blind on a sixth of the corpus. A page-count refusal is a finished state and carries
            # no verdict, so it is skipped; anything else without a failed list is not a verdict.
            if (r_status := (_j.get("status") or "")) == "page_count_refused":
                continue
            if not isinstance(_j.get("failed"), list) or not (_j.get("total") or 0) > 0:
                continue
            gv[os.path.basename(_f)[:-5]] = _j
    except Exception:
        pass
    return gv


# THE COMMIT THAT STARTED THE RISE, AND WHY IT IS A DATE AND NOT A CLASS.
# Measured 04 Dec by two independent routes: `git log` on app/.../engine/ between the 15 Nov baseline
# and HEAD, and a render of the target document at each candidate commit and its parent. Exactly one
# engine commit raised share5 on the documents at the top of this list - 8fb4f503 (27 Nov), which
# declares a pitch-bound table row 10 twips (0.5 pt) under its height. Everything between that commit
# and HEAD moved the same documents by 0.0 to -0.5. So "the last Google verdict taken before 27 Nov
# 02:13:46 UTC" is a well-defined reference point, and a document's Google verdict can be compared
# against it without guessing which of 84 documents the rung moved.
RUNG_CUT = "2026-11-27T02:13:46"
_PRE_RUNG = None
# True when the git history this list needs could not be read, so the proxy split did not run. The
# reader is told, because the alternative is a number that is quietly 37 rows too big.
_RUNG_UNAVAILABLE = False


def _google_before_rung():
    """document -> the last Google verdict committed BEFORE the rung landed.

    WHY THIS EXISTS AND WHY THE EXISTING CHECK WAS NOT ENOUGH. `_google_store()` reads the store as
    it stands, which holds only each document's LATEST verdict; the history is in git, because every
    re-measurement rewrites the file. The regression branch above closes a row only when the document
    is fully CLEAN in Google. That leaves every document that still fails something but has failed
    nothing NEW: its share5 rose, so it sits at the top of this list, while the renderer the user
    opens shows it exactly as good as it was before the rise.

    Measured 04 Dec over the 73 share5 regressions: 45 have lost no Google check since the rung, 28
    have. Cross-checked against an independent reading of the same history by a second agent, which
    split the top 40 as 15 worse / 13 neutral / 12 better - the same 62% that lost nothing. Working
    the 45 in share5 order spends a run trading a Google number for a proxy number, which is the
    trade `regress.py` exists to refuse. So they are moved to the proxy rows, not deleted.

    A ROW IS ONLY CLOSED WHEN THE VERDICT IS COMPARABLE. A check that was not offered cannot be lost,
    so the reference must have been offered no MORE checks than today; where the universe shrank the
    row stays work. Where the history cannot be read at all (a shallow clone, no git) this returns {}
    and every row behaves exactly as it did before - the change can make the list more honest, never
    blinder.
    """
    global _PRE_RUNG
    if _PRE_RUNG is not None:
        return _PRE_RUNG
    _PRE_RUNG = {}
    global _RUNG_UNAVAILABLE
    try:
        import subprocess
        root = os.path.join(HERE, "..", "..")
        # A SHALLOW CLONE IS DEEPENED BEFORE IT IS READ, NOT MERELY APOLOGISED FOR.
        #
        # Measured 20 Dec 2026, this relay: the clone the fixer cron works in was SHALLOW - six
        # commits, five entries in .git/shallow - even though the run cloned without `--depth`.
        # `pending.py` detected it, set _RUNG_UNAVAILABLE and printed the note below, and then
        # printed `PENDING (243)` where the same tree on a full clone prints `PENDING (194)`.
        # A note under a wrong headline is still a wrong headline: this run read 243 first, took
        # row 1 on it, and only found the 49-row gap when it re-read the list after
        # `git fetch --unshallow`. gverify.py has deepened its own clone since 19 Dec for exactly
        # this reason; the list that decides which row a run works had no such guard.
        #
        # The deepen is best-effort and never fatal: where there is no network, or the clone is
        # already full, nothing changes and the note below still tells the reader the truth.
        try:
            _sh = subprocess.run(
                ["git", "-C", root, "rev-parse", "--is-shallow-repository"],
                capture_output=True, text=True, timeout=20).stdout.strip()
            if _sh == "true":
                # A KILLED UNSHALLOW LEAVES .git/shallow.lock BEHIND AND EVERY LATER FETCH FAILS ON IT.
                #
                # Measured 29 Dec 2026: a tool call that timed out while `round.py --claim-fixer` was
                # running killed the fetch mid-flight; the lock survived, so the deepen below failed
                # with "Unable to create '.git/shallow.lock': File exists" for the rest of the run,
                # `_RUNG_UNAVAILABLE` stayed True and snapshot.py read "3 frozen row(s) carry no
                # attempt record" on a tree where a full clone reads CLEAR. A lock older than five
                # minutes has no live writer: remove it and try once more.
                _lk = os.path.join(root, ".git", "shallow.lock")
                try:
                    if os.path.exists(_lk) and (time.time() - os.path.getmtime(_lk)) > 300:
                        os.remove(_lk)
                except Exception:
                    pass
                subprocess.run(["git", "-C", root, "fetch", "-q", "--unshallow"],
                               capture_output=True, text=True, timeout=240)
        except Exception:
            pass
        # ONE call for the whole history, date and file list together: a `git show -s` per commit is
        # 76 more subprocesses and this runs on every pending.py, which many tools call.
        log = subprocess.run(
            ["git", "-C", root, "log", "--format=@@%H|%cI", "--name-only", "--",
             "benchmarks/gverify"], capture_output=True, text=True, timeout=120).stdout
        global _RUNG_UNAVAILABLE
        # document -> [commit sha, ...] newest first, from the pre-rung commits only
        touched, cur = {}, None
        for line in log.splitlines():
            if line.startswith("@@"):
                _sha, _, _when = line[2:].strip().partition("|")
                cur = _sha if _when[:19] < RUNG_CUT else None
            elif line.strip() and cur:
                f = line.strip()
                if f.startswith("benchmarks/gverify/") and f.endswith(".json"):
                    touched.setdefault(os.path.basename(f)[:-5], []).append(cur)
        # ONLY THE DOCUMENTS THE CALLER CAN USE. Resolving all 244 costs 244 blob reads for a list
        # that asks about the share5 regressions; measured 04 Dec, 9.2 s for all of them against
        # 3.1 s for the ones on this list, on a script several tools call.
        _wanted = {r["doc"] for r in _regressions()}
        # A SHALLOW CLONE HAS NO HISTORY TO READ, AND THAT USED TO BE SILENT.
        #
        # `--depth 1` gives exactly one commit - today's - so nothing before the 27 Nov rung is
        # reachable and `touched` comes back empty while 60-odd rows still need classifying. That is
        # not "nothing to do", it is "cannot tell". Measured 04 Dec on the same tree: a shallow clone
        # printed PENDING (88), a full clone printed PENDING (51). The 37-row difference is rows the
        # tool could not classify, not damage, and a run reading the bigger number goes hunting for
        # regressions that do not exist.
        if _wanted and not touched:
            _RUNG_UNAVAILABLE = True
        # ONE blob read per document, not one per (commit, document) pair: take the newest pre-rung
        # commit that touched the document and read that verdict; fall back only if it is unusable.
        for doc, shas in touched.items():
            if doc not in _wanted:
                continue
            for sha in shas:
                blob = subprocess.run(["git", "-C", root, "show", "%s:benchmarks/gverify/%s.json"
                                       % (sha, doc)], capture_output=True, text=True,
                                      timeout=60).stdout
                if not blob.strip():
                    continue
                try:
                    j = json.loads(blob)
                except Exception:
                    continue
                if isinstance(j.get("failed"), list) and (j.get("total") or 0) > 0:
                    _PRE_RUNG[doc] = j
                    break
    except Exception:
        _PRE_RUNG = {}
    # A SHALLOW CLONE MUST NOT TURN A PROXY ROW INTO WORK.
    #
    # The proxy split is the difference between "this document lost a Google check since the rung"
    # and "its LibreOffice share5 rose and Google lost nothing". It reads the git history of
    # benchmarks/gverify, and a `--depth 1` clone has none. Measured 29 Dec 2026 on the SAME tree:
    # a shallow clone printed PENDING (183) where a full clone prints 129, and snapshot.py read
    # "3 frozen row(s) carry no attempt record" where it reads CLEAR - so the gate that decides
    # whether Stage C may open was decided by the clone depth, not by the documents.
    #
    # The pre-rung verdicts are an immutable historical fact: RUNG_CUT is a fixed date and no commit
    # after it can add a verdict before it. They are committed once in
    # benchmarks/PRE-RUNG-GOOGLE.json, and this is the fallback that makes the classification the
    # same on a shallow clone as on a full one. Git still wins where it can be read: the cache is
    # consulted only for a document the history did not answer, and the "cannot classify" note is
    # lifted only when the cache has answered EVERY document the list asks about.
    try:
        with open(os.path.join(HERE, "..", "..", "benchmarks", "PRE-RUNG-GOOGLE.json"),
                  encoding="utf-8") as _cf:
            _cv = (json.load(_cf) or {}).get("verdicts") or {}
    except Exception:
        _cv = {}
    if _cv:
        _want_all = {r["doc"] for r in _regressions()}
        _from_cache = 0
        for _d in _want_all:
            if _d in _PRE_RUNG:
                continue
            _j = _cv.get(_d)
            if (isinstance(_j, dict) and isinstance(_j.get("failed"), list)
                    and (_j.get("total") or 0) > 0):
                _PRE_RUNG[_d] = _j
                _from_cache += 1
        # THE CACHE ANSWERS EXACTLY THE DOCUMENTS THE HISTORY ANSWERS - both hold the newest
        # pre-rung verdict committed for a document, and the 14 share5 regressions with no
        # committed pre-rung verdict are regression rows on a full clone too. So a cache that
        # filled anything means the split ran as completely as a full clone's does, and the
        # "could not classify" note is lifted.
        if _from_cache:
            _RUNG_UNAVAILABLE = False
    return _PRE_RUNG
    _PRE_RUNG = {}
    try:
        import subprocess
        root = os.path.join(HERE, "..", "..")
        # ONE call for the whole history, date and file list together: a `git show -s` per commit is
        # 76 more subprocesses and this function runs on every pending.py, which many tools call.
        log = subprocess.run(
            ["git", "-C", root, "log", "--format=@@%H|%cI", "--name-only", "--",
             "benchmarks/gverify"], capture_output=True, text=True, timeout=120).stdout
        commits, cur = [], None
        for line in log.splitlines():
            if line.startswith("@@"):
                _sha, _, _when = line[2:].strip().partition("|")
                cur = [_sha, _when, []]
                commits.append(cur)
            elif line.strip() and cur is not None:
                cur[2].append(line.strip())
        keep = []
        for sha, when, files in commits:              # newest first
            if when[:19] < RUNG_CUT:
                keep.append((sha, files))
        for sha, files in keep:                       # newest first: first hit wins
            for f in files:
                if not f.startswith("benchmarks/gverify/") or not f.endswith(".json"):
                    continue
                doc = os.path.basename(f)[:-5]
                if doc in _PRE_RUNG:
                    continue
                blob = subprocess.run(["git", "-C", root, "show", "%s:%s" % (sha, f)],
                                      capture_output=True, text=True, timeout=60).stdout
                if not blob.strip():
                    continue
                try:
                    j = json.loads(blob)
                except Exception:
                    continue
                if isinstance(j.get("failed"), list) and (j.get("total") or 0) > 0:
                    _PRE_RUNG[doc] = j
    except Exception:
        _PRE_RUNG = {}
    return _PRE_RUNG


def _page_count_refused():
    """The .docx documents gverify could not compare: the render drew the wrong number of pages.

    A REFUSAL IS A DEFECT, NOT A PASS. These documents are excluded from every clean count, so they
    are invisible in the one number the pipeline steers by. Measured 04 Dec: 8 documents, and the
    fixer's own finding (00_pA-01-PAGECOUNT-8-FOUR-MECHANISMS-01DEC.md) identified four mechanisms
    and predicted five would re-render at the source page count - but nothing under app/ was changed
    and no engine build was made, so the prediction was never measured. The attempt was recorded as
    `lead` and a lead is tracked by nothing, which is how 8 documents sat unmeasured for days while
    every run took a class instead.
    """
    out = []
    # NO glob HERE. This module does not import it, and the bare `except` below swallowed the
    # NameError and returned an empty list - so the function looked like it had found no refused
    # documents while eight sat in the store. os.listdir is one line and cannot fail that way.
    _gv = os.path.join(ROOT, "benchmarks", "gverify")
    try:
        _files = [os.path.join(_gv, f) for f in os.listdir(_gv) if f.endswith(".json")]
    except Exception:
        return []
    try:
        for f in _files:
            try:
                r = json.load(open(f, encoding="utf-8"))
            except Exception:
                continue
            if (r.get("status") or "") != "page_count_refused":
                continue
            out.append({"doc": r.get("name") or os.path.basename(f)[:-5],
                        "at": (r.get("at") or "")[:16]})
    except Exception:
        return []
    out.sort(key=lambda d: d["at"] or "")
    return out


def _lo_page_count_refused():
    """The .docx LibreOffice could not compare: the SECOND renderer drew the wrong page count.

    THIS HALF HAD NO ROW AT ALL. `_page_count_refused()` reads benchmarks/gverify - the Google
    store - so a document that LibreOffice refuses while Google renders correctly appeared in no
    row of this list and no run would ever touch it. Measured 14 Dec 2026: 6 LibreOffice refusals,
    3 of them Google-clean and therefore invisible here - 78_mixed_english_devanagari_line
    (LO 2 pages for 1), legal-indian-court-03 (3 for 2), script-tamil-01 (2 for 1). Re-measured
    locally with soffice on the corpus the run had just built, so the numbers are this engine's.

    The user's order is refusals zero on BOTH renderers, and the brief says LO is the second gate
    that must also reach 243 because a document clean in Google and broken in LO breaks in Word.
    A refusal is a defect on either leg; it cannot be a defect on the leg with no row.
    """
    out = []
    _lo = os.path.join(ROOT, "benchmarks", "gverify-lo")
    try:
        _files = [os.path.join(_lo, f) for f in os.listdir(_lo) if f.endswith(".json")]
    except Exception:
        return []
    for f in _files:
        try:
            r = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        if (r.get("status") or "") != "page_count_refused":
            continue
        out.append({"doc": r.get("name") or os.path.basename(f)[:-5],
                    "at": (r.get("at") or "")[:16],
                    "pages": r.get("pages"), "want": r.get("want")})
    out.sort(key=lambda d: d["doc"])
    return out


def _txt_unmeasured():
    """The .txt documents nothing was asked of: `applicable` is 0, so no check ran.

    THESE ARE NOT CLEAN AND NOT FAILING - THEY WERE NEVER MEASURED. Measured 04 Dec: 8 documents, all
    scanned pages with no text layer (hand-note-*, scan-*). The .txt half cannot score them because
    there is no text to compare, and the OCR that would produce it is not in this path.
    """
    import csv
    out = []
    try:
        for r in csv.DictReader(open(TXT_RANK, encoding="utf-8")):
            try:
                if int(r.get("applicable") or 0) == 0:
                    out.append({"doc": r.get("document") or ""})
            except Exception:
                continue
    except Exception:
        return []
    out.sort(key=lambda d: d["doc"])
    return out


TXT_RANK = os.path.join(HERE, "txt", "RANKING-TXT.csv")
TXT_BASE = os.path.join(HERE, "txt", "RANKING-TXT-BASELINE.csv")


def _txt_regressions():
    """(state, rows) for the .txt half. state is "real", "missing" or "mirror".

    THE .txt HALF HAD NO REGRESSION CHECK AT ALL, which is how a run escaped the docx list by taking
    a .txt class. Measured 04 Dec: the fixer's 17:22 run took t01_word_accuracy and worked the .txt
    side while 52 docx regressions sat at item 1.

    AND THE BASELINE IT WOULD COMPARE AGAINST WAS A MIRROR. restamp_txt.py wrote the same rows to
    RANKING-TXT.csv and RANKING-TXT-BASELINE.csv, so the two were byte-identical and the baseline had
    one commit in its history - it had never held an older measurement. Comparing it can only ever say
    zero. That writer is fixed, but the baseline on disk is still the mirror, so this function reports
    the state instead of a false zero, and only lists rows once a real baseline exists.
    """
    import csv
    if not os.path.exists(TXT_BASE):
        return "missing", []
    if not os.path.exists(TXT_RANK):
        return "missing", []
    try:
        if open(TXT_RANK, "rb").read() == open(TXT_BASE, "rb").read():
            return "mirror", []
        cur = {r.get("document"): r for r in csv.DictReader(open(TXT_RANK, encoding="utf-8"))}
        base = {r.get("document"): r for r in csv.DictReader(open(TXT_BASE, encoding="utf-8"))}
    except Exception:
        return "missing", []

    def _i(x):
        try:
            return int(x or 0)
        except Exception:
            return 0

    out = []
    for name in cur:
        if name not in base:
            continue
        b, c = _i(base[name].get("failed")), _i(cur[name].get("failed"))
        if c > b:
            out.append({"doc": name, "before": b, "after": c, "delta": c - b})
    out.sort(key=lambda d: -d["delta"])
    return "real", out


# A GROUP THIS BIG HAS ALREADY RESISTED SEVERAL ANGLES. skip.py gives it five attempts, not three.
BIG_GROUP = 20


def collect():
    items = []
    now = time.time()

    # 0. A PROVEN FIX THAT NEVER LANDED OUTRANKS EVERYTHING, AND IT NOW SITS WHERE THAT SENTENCE SAYS.
    #    It is the only item on this list already measured in the renderer the user opens, so landing
    #    it is the cheapest way to move the clean count - no engine work, no re-measure, just a commit.
    #
    #    IT USED TO BE LAST. The regressions, the .txt regressions and the two unmeasured sets were
    #    added above it, and each insertion pushed the cheapest work further down the list: measured
    #    04 Dec, the two unlanded findings sat at item 102 and 103 of 86 items while the comment above
    #    them still claimed they outranked everything. A comment that disagrees with the order is
    #    worse than no comment, because the run reads the order.
    # A FILE ALREADY INSIDE A TOPIC GROUP IS NOT A SECOND JOB.
    #
    # Measured 07 Dec in the audit: `_unlanded_findings()` listed 9 files as "land this first" while
    # the topic groups already carried all 9 - 18-WHOLE-ROW-CHARGE under text-position and measurement,
    # TXT-COLUMN-GUARD under column, and so on. The queue then showed 75 rows for 66 jobs, and a fixer
    # counting rows would think it had more work than it does.
    #
    # The priority signal is worth keeping - a proven fix really is the cheapest thing on the list - so
    # it is not deleted, it is folded into the group it belongs to. Only a finding that no topic covers
    # gets its own row, because only then is the row the only place it appears.
    _topic_files = set()
    try:
        import importlib.util as _ilu0
        _spec0 = _ilu0.spec_from_file_location("findings_group0",
                                               os.path.join(HERE, "findings-group.py"))
        _fg0 = _ilu0.module_from_spec(_spec0)
        _spec0.loader.exec_module(_fg0)
        # THE GROUP'S `files` LIST IS TRUNCATED TO TWELVE FOR DISPLAY, SO IT CANNOT ANSWER "IS THIS
        # FILE COVERED". Measured 07 Dec: using it left 9 of 9 proven fixes looking uncovered, the
        # dedupe did nothing, and the queue stayed at 75 rows for 66 jobs. Every file is classified
        # here directly, which is the same function the group was built from.
        for _d0, _n0 in _fg0._files():
            try:
                _b0 = open(os.path.join(_d0, _n0), encoding="utf-8", errors="replace").read()
            except Exception:
                _b0 = ""
            if _fg0.topic_of(_n0, _b0):
                _topic_files.add(_n0)
    except Exception:
        _topic_files = set()
    _ufs = _unlanded_findings()
    _in_topic = sum(1 for _u in _ufs if _u["file"] in _topic_files)
    for _uf in _ufs:
        if _uf["file"] in _topic_files:
            continue
        items.append({"kind": "unlanded-finding", "who": _uf["file"],
                      "what": "land this before taking a new class - it is measured in Google, not a theory",
                      "why": _uf["says"]})
    if _in_topic:
        # STDERR, NOT STDOUT. Measured 07 Dec: this line went to stdout, so `pending.py --json`
        # emitted "  note: 9 proven fix..." before the JSON and every consumer that parses the output
        # died on char 2. classpick._pending() swallowed the exception and returned (0, 0), which shut
        # the gate it was supposed to open - the fixer could take a new class with 69 items pending and
        # nothing would say why. A note is for a human reading the screen; stdout is for the machine.
        print("  note: %d proven fix(es) are inside a topic group, not listed twice" % _in_topic,
              file=sys.stderr)

    # 0a. REGRESSIONS FIRST. These documents were better on 15 Nov and a change since then made them
    #     worse. Restoring one is worth more than fixing a class that was never right, because it
    #     returns a document to a state it is known to have reached.
    _gvr = _google_store()
    _clean_in_google, _dirty_in_google, _proxy_since = [], [], []
    for _rg in _regressions():
        _g = _gvr.get(_rg["doc"]) or {}
        _failed = _g.get("failed")
        _passed, _total = _g.get("passed"), _g.get("total")
        if isinstance(_failed, list) and _g and _verdict_current(_rg["doc"], _g):
            # WHY THE THRESHOLD IS 42 AND NOT 47. A verdict's `total` is the number of checks the
            # document was OFFERED, and the sets in the store are 41 / 42 / 44 / 47: the table
            # checks 62-66 are not offered on a document with no page grid under a table, and the
            # eight hand-note scans are offered 41. A row that failed nothing failed every check it
            # was given, and a check that is not offered cannot fail. Requiring 47 here sent five
            # documents that are clean on every check they were offered back into the work list as
            # "regressions" (measured 04 Dec: 12 of the 66 share5 regressions are clean in Google on
            # this engine, 7 of them on the 47-set and 5 on the 42-set). The charter's rule is to
            # judge a document by the checks it was actually given, so the row is closed on that
            # basis and the total is printed, so nobody has to trust it silently.
            if not _failed and (_total or 0) >= 42:
                _clean_in_google.append({
                    "kind": "regression-proxy", "who": _rg["doc"],
                    "what": "share5 %.2f -> %.2f (+%.2f), but GOOGLE scores it %s/%s CLEAN on engine "
                            "%s. Do not restore the engine to bring share5 back."
                            % (_rg["before"], _rg["after"], _rg["delta"],
                               _passed if _passed is not None else "all",
                               _total if _total is not None else "all",
                               str(_g.get("engine") or "?")[:8]),
                    "why": "the rise is in the LibreOffice proxy, not in the renderer the user opens; "
                           "the row is closed by that measurement, not by a revert"})
                continue
            # NOT CLEAN, BUT HAS IT LOST ANYTHING? The row is the first work in the corpus only if
            # the renderer the user opens got worse. Compare today's failing set with the last
            # verdict committed before the rung; a check that passed then and fails now is a loss,
            # and nothing else is. Measured 04 Dec: 28 of 73 lost a check, 45 lost none.
            _pre = _google_before_rung().get(_rg["doc"]) or {}
            if isinstance(_pre.get("failed"), list) and (_pre.get("total") or 0) <= (_total or 0):
                _lost = sorted(set(_failed) - set(_pre["failed"]))
                if not _lost:
                    _proxy_since.append({
                        "kind": "regression-proxy", "who": _rg["doc"],
                        "what": "share5 %.2f -> %.2f (+%.2f), but GOOGLE lost no check: %s/%s now "
                                "against %s/%s before the rung, failing the same or fewer. "
                                "Do not restore the engine to bring share5 back."
                                % (_rg["before"], _rg["after"], _rg["delta"],
                                   _passed if _passed is not None else "?",
                                   _total if _total is not None else "?",
                                   _pre.get("passed"), _pre.get("total")),
                        "why": "the rise is in the LibreOffice proxy, not in the renderer the user "
                               "opens; the row is closed by that comparison, not by a revert"})
                    continue
            _dirty_in_google.append({
                "kind": "regression", "who": _rg["doc"],
                "what": "share5 %.2f -> %.2f (+%.2f); Google on this engine %s/%s, failing %s"
                        % (_rg["before"], _rg["after"], _rg["delta"],
                           _passed if _passed is not None else "?",
                           _total if _total is not None else "?",
                           # EVERY FAILING CHECK, NOT THE FIRST FOUR. Measured 20 Dec: 65 of the
                           # 244 Google records fail more than four checks, and the truncation was
                           # silent - row 1 (`regression:06_rect_paid_stamp_red_transparent`) printed
                           # "failing 04_chars_missing, 13_text_colours, 18_displacement,
                           # 35_rotation" while its own record
                           # (benchmarks/gverify/06_rect_paid_stamp_red_transparent.json) lists FIVE,
                           # the fifth being `59_shape_anchor`. A fixer reading the row believes it
                           # knows the defect and cannot see the one check nobody has looked at.
                           # The list is also read back by the skip-annotation parser above, which
                           # needs every name: a truncated list makes a row look closable when one of
                           # the checks it hides belongs to a skipped class.
                           ", ".join(_failed) if _failed else
                           "nothing, but only %s checks were offered - re-measure on the full set"
                           % (_total if _total is not None else "?")),
                "why": "this document was better on 15 Nov - a commit since then made it worse"})
            continue
        _dirty_in_google.append({
            "kind": "regression", "who": _rg["doc"],
            "what": "share5 %.2f -> %.2f (+%.2f). Restore it to baseline, or prove the rise is the "
                    "baseline's error." % (_rg["before"], _rg["after"], _rg["delta"]),
            "why": "this document was better on 15 Nov - a commit since then made it worse"})
    items.extend(_dirty_in_google)
    items.extend(_clean_in_google)
    items.extend(_proxy_since)

    # 0b. THE .txt HALF'S OWN REGRESSIONS. Separate store, separate baseline, separate rows - a .txt
    #     regression and a .docx regression are fixed by different code, and one number covering both
    #     lets either hide behind the other.
    _ts, _treg = _txt_regressions()
    if _ts == "real":
        for _rg in _treg:
            items.append({
                "kind": "regression-txt", "who": _rg["doc"],
                "what": "failed checks %d -> %d (+%d). Restore it to the .txt baseline."
                        % (_rg["before"], _rg["after"], _rg["delta"]),
                "why": "this .txt was better on the baseline - a change since then made it worse"})
    elif _ts == "mirror":
        items.append({
            "kind": "txt-baseline", "who": "RANKING-TXT-BASELINE.csv",
            "what": "the .txt baseline is byte-identical to the current table, so it is a mirror, "
                    "not a reference. A .txt regression check cannot be computed until a real "
                    "baseline exists.",
            "why": "restamp_txt.py used to write both files; the writer is fixed, but this baseline "
                   "on disk was overwritten and no older .txt measurement survives to restore it"})

    # 0c. THE DOCUMENTS NOBODY CAN SEE. A page-count refusal is excluded from every clean count, so
    #     it is invisible in the one number the pipeline steers by; a .txt with no applicable check is
    #     the same. Together they are 16 documents that no other section of this list reaches.
    # THE PAGE-COUNT CLASS IS WORK. It was called a renderer limit on 08 Dec and that was wrong:
    # the scoped auto construct (6fc88ecea) closed the page on 14 of 14 refusals re-measured, 3 of
    # them CLEAN, and moved 0 of 243 on the LibreOffice leg. The store is stale, not the class.
    #
    # The twelve document-wide levers failed for a reason that is now understood: a document-wide
    # construct makes every page pay for the pages in danger. Scoped to the page that overruns, the
    # same construct closes the page. The agent verified it independently with a Drive round-trip:
    # 19_hanging_indent_txtpos renders 1 page where it was 2 and refused.
    #
    # AND KEEPING THEM OUT OF THE LIST IS THE FAILURE THE USER NAMED: 190 of 244 documents that no
    # run would ever touch. They are rows like any other, with the attempt limit skip.py gives a
    # page-count row (5). A refusal is not a pass - the page the user opens is the wrong length.
    for _pc in _page_count_refused():
        items.append({
            "kind": "page-count", "who": _pc["doc"],
            "what": "the render drew the wrong number of pages, so it was never compared line by line. "
                    "Re-measure it on the current engine, then fix the page count. MEASURE WHAT THE "
                    "SURPLUS SHEET CARRIES BEFORE CHOOSING THE ARM: the class splits. Measured 10 Dec "
                    "on the bytes (FINDINGS/PAGE-COUNT-THE-SURPLUS-SHEET-IS-NOT-THE-FOOTER-GAP-10DEC-relay.md), "
                    "76_devanagari_table's surplus sheet carries the running footer alone, the page's body "
                    "already ends at 830 of 842 pt, and the footer gap is INERT - shaving it 517 -> 0 "
                    "leaves 2 pages, a real auto line box on it leaves 2 pages; taking 600 twips out of "
                    "the last BODY gap gives 1 page. 370_offer_letter has 297- and 607-twip gaps and "
                    "nothing to give - its table is laid 1.37x taller. The writer's own sum said "
                    "931 twips of slack on the first and 322 on the second, so the height the page is "
                    "JUDGED against under-counts Google by ~700-930 twips; correcting that is a "
                    "different arm from rewriting the page.",
            "why": "refused on %s - a refusal is a defect, not a pass, and the page the user opens is "
                   "the wrong number of pages" % (_pc["at"] or "an unrecorded date")})
    # 0c-bis. THE SAME DEFECT ON THE SECOND RENDERER, WHICH HAD NO ROW.
    #
    # Every row above is built from the GOOGLE store. A document LibreOffice refuses while Google
    # renders it correctly is in no row here, so the leg the user calls the second gate was
    # unrepresented in the only list a run works from. Measured 14 Dec: 3 such documents, all three
    # Indic-script pages overflowing by exactly one page - a Kannada/Devanagari header line alone
    # on the surplus sheet for 78_mixed_english_devanagari_line, the 129-character tail of
    # script-tamil-01, and the whole prayer section of legal-indian-court-03.
    #
    # Skipped where the document already has a Google page-count row above: that row is the same
    # document and Google is primary, so it is one row, not two.
    _already = set(r.get("who") for r in items if r.get("kind") == "page-count")
    for _lp in _lo_page_count_refused():
        if _lp["doc"] in _already:
            continue
        items.append({
            "kind": "page-count-lo", "who": _lp["doc"],
            "what": "LibreOffice drew the wrong number of pages, so the Word document the user opens "
                    "is the wrong length. Google renders this one correctly, so it is invisible in "
                    "every Google count and in every row above. Measure the surplus page first: "
                    "measured 14 Dec locally with soffice, the overflow is ONE page on all three "
                    "known cases. LibreOffice honours w:lineRule=\"exact\", so the pitch is the "
                    "writer's own w:before + w:line - the arm is a height the writer charges that "
                    "the source page did not, not the Google line-box defect.",
            "why": "refused on %s - LibreOffice rendered %s page(s) for %s, and a refusal is a defect, "
                   "not a pass" % (_lp["at"] or "an unrecorded date", _lp["pages"], _lp["want"])})
    # 0d. NOTHING FALLS OFF THE LIST.
    #
    # 47 of 244 corpus documents were in no row at all on 08 Dec: 26 clean, and 21 scored and open -
    # checkbox-acroform-08 at 59.42, 601_fillable_admission_form at 52.39,
    # 600_reviewed_invoice_with_annotations at 51.25. A document that is scored above the 99 % bar
    # and carries no row is a document no run will ever fix, which is the failure the user named:
    # fixing used to happen on every document and it has to keep happening on every document.
    _covered = set(r.get("who") for r in items if r.get("who"))
    # GOOGLE IS THE AUTHORITY HERE TOO, NOT THE PROXY.
    #
    # The user, 08 Dec: "hamara official and primary docx render google ka hee render hai."
    # This catch-all judged a document by share5, a LibreOffice number, and LibreOffice draws
    # constructs Google drops - so a document could read clean here while Google failed it.
    # Google's verdict on the engine in the tree decides; share5 is the stand-in only when
    # Google has not seen the document, and the row says which one spoke.
    try:
        sys.path.insert(0, HERE)
        import regress as _rg
        _fp_docx = _rg.engine_fingerprint("docx")
    except Exception:
        _fp_docx = ""

    def _google_saw(e):
        e = str(e or "")
        return bool(_fp_docx and e and (e == _fp_docx or _fp_docx.startswith(e)
                                        or e.startswith(_fp_docx)))
    try:
        _gstore = _google_store()
    except Exception:
        _gstore = {}
    # THE EXEMPTION IS READ, NOT REMEMBERED. EXEMPT.json is the one place that says which
    # documents are parked and why; a name written into this file would drift from it.
    try:
        import json as _json
        _exempt_docx = set((_json.load(open(os.path.join(HERE, "EXEMPT.json"),
                                            encoding="utf-8")).get("docx") or {}).keys())
    except Exception:
        _exempt_docx = set()
    try:
        import csv as _csv
        _cur_rows = list(_csv.DictReader(open(RANKING, encoding="utf-8")))
    except Exception:
        _cur_rows = []
    for _r in _cur_rows:
        _d = _r.get("document")
        if not _d or _d in _covered:
            continue
        # AN EXEMPT DOCUMENT IS PARKED ON PURPOSE, AND A BLANK SCORE IS NOT A PASSING ONE.
        #
        # These are two different facts and the old line could not tell them apart:
        # `float(_r.get("share5") or 0)` turned an absent score into 0.0, and the next line skips
        # anything at or below 1.0 - so a document with no score read as clean and got no row.
        #
        # EXEMPT.json is the deliberate case: 416_many_tiny_pages is 300 pages, needs three
        # 290-second calls, and the user's decision on 08 Dec is to leave it parked so it does not
        # slow every measurement. It stays out of the work list.
        #
        # Every other blank score is a document nobody measured, and that must not be invisible.
        # The two are separated here rather than by a hard-coded name.
        if _d in _exempt_docx:
            continue
        _gvv = _gstore.get(_d) or {}
        if _gvv and _verdict_current(_d, _gvv):
            _fails = _gvv.get("failed") or []
            if not _fails:
                continue          # Google passes every check it offers: genuinely clean
            _why = ("Google fails %d check(s) on the engine in the tree: %s"
                    % (len(_fails), ", ".join(_fails[:4])))
        else:
            try:
                _raw5 = (_r.get("share5") or "").strip()
                _s5 = float(_raw5) if _raw5 else None
            except Exception:
                _s5 = None
            if _s5 is not None and _s5 <= 1.0:
                continue
            _why = (("share5 %.2f on the LibreOffice proxy - Google has no verdict on this engine, "
                     "so this is a proxy reading, not the renderer the user opens" % _s5)
                    if _s5 is not None else
                    "NO SCORE on the table and no Google verdict - unmeasured is not a pass")
        items.append({
            "kind": "open",
            "who": _d,
            "what": "carried by no other row - nothing else in this list reaches it, so no run "
                    "would ever fix it.",
            "why": _why})
    for _tu in _txt_unmeasured():
        items.append({
            "kind": "txt-unmeasured", "who": _tu["doc"],
            "what": "no .txt check was applied - `applicable` is 0, so nothing ran and nothing was "
                    "compared. It is not clean and not failing; it is unmeasured.",
            "why": "a scanned page has no text layer, and the .txt half cannot score what it cannot "
                   "read. OCR, then re-measure."})

    # 0f. THE .txt DOCUMENTS THAT ARE FAILING RIGHT NOW, AS WORK THE QUEUE ACTUALLY HANDS OUT.
    #
    # The .txt half has its own complete mechanism - its own ranking, its own defect classes, its own
    # ratchet, its own engine stamp, its own gate - and NONE of it reached this queue. Measured
    # 22 Dec: pending.py carried `txt-baseline` (one row saying the baseline is a mirror) and
    # `txt-unmeasured` (the 8 scanned pages), and not one of the 11 documents that are failing on
    # .txt today. `_txt_regressions()` cannot list them either: it reports a RISE against the
    # baseline, and the baseline on disk is still a byte-identical mirror of the ranking, so it
    # returns "mirror" and no rows at all.
    #
    # So a run that finished the docx list and the txt-baseline row would find an empty queue and
    # report "nothing pending" while 11 documents were failing on the product's second half. The
    # user's words, 22 Dec: "poora tool pdf to docx and pdf to txt ke liye bna hai". A half with no
    # rows is a half nobody works.
    #
    # These are the documents, not a class: the queue's job is to say WHICH document to open. The
    # checks that failed travel with the row so the run does not have to guess.
    _txt_failing = []
    try:
        import csv as _csv_t
        for _r in _csv_t.DictReader(open(TXT_RANK, encoding="utf-8")):
            _f = (_r.get("failed_ids") or "").strip()
            if _f in ("", "-"):
                continue
            try:
                if int(_r.get("applicable") or 0) == 0:
                    continue      # unmeasured, not failing - txt-unmeasured above owns it
            except Exception:
                pass
            _txt_failing.append({"doc": _r.get("document") or "", "failed": _f})
    except Exception:
        _txt_failing = []
    _txt_failing.sort(key=lambda d: d["doc"])
    for _tf in _txt_failing:
        if not _tf["doc"]:
            continue
        items.append({
            "kind": "txt", "who": _tf["doc"],
            "what": "the .txt half of this document fails %s" % _tf["failed"],
            "why": "measured in txt/RANKING-TXT.csv by the .txt half's own checks. Work the .txt "
                   "writer, not the docx engine: this row is the .txt product."})

    # 1. What the last run said to do first.
    h = _load(HANDOFF, {})
    _next = (h.get("next") or "").strip()
    if _next:
        # A CARRY-OVER THIS RUN WROTE IS NOT PENDING WORK FOR THIS RUN.
        #
        # The documented order is: write the handoff, commit, release. But this gate treats any
        # non-empty `next` as outstanding work, so writing the handoff first made the release
        # refuse with "1 item(s) still pending" - the run blocking itself with its own note to the
        # future. The 14:15 run had to save HANDOFF.json, blank the field, release, and restore it.
        #
        # The handoff file's own mtime settles it: if it was written after this run started, this
        # run wrote it, and its note belongs to the next run, not to this one.
        _run = _load(RUN, {})
        _started = _run.get("started_ts")
        _wrote_it = False
        try:
            if _started and os.path.getmtime(HANDOFF) >= float(_started):
                _wrote_it = True
        except Exception:
            pass
        if not _wrote_it:
            _what, _copies = _collapse_carry(_next)
            _why = "HANDOFF.md says this is the first work. It is ahead of any new class."
            if _copies > 1:
                _why += (" The carried note held the same paragraph %d times (one copy per run); "
                         "one is printed. A \"PENDING FIRST: N\" inside it is the count THAT run saw - "
                         "the live count is in the header above." % _copies)
            items.append({"kind": "carry-over", "who": "the last run",
                          "what": _what,
                          "why": _why})

    # 2. Agents that were deployed and have not landed a finding.
    _dead = []
    for a in h.get("agents") or []:
        if a.get("status") != "running":
            continue
        age = None
        try:
            hh, mm = (a.get("deployed") or "").split(":")
            now_ist = time.gmtime(now + 19800)
            age = (now_ist.tm_hour * 60 + now_ist.tm_min) - (int(hh) * 60 + int(mm))
            if age < 0:
                age += 1440
        except Exception:
            pass
        landed = _finding_landed(a)
        # A LANDED FINDING IS READING WORK, NOT A BLOCKER. The item was listed for any agent still
        # marked "running", and landing a finding did not change that status - so an agent whose
        # FINDINGS/ file was already committed kept appearing as pending work, with the reason
        # "its finding LANDED ... do not re-deploy this agent". 18_dB-03 sat there like that while
        # its finding was in the repo, and it counted toward the PENDING FIRST gate that stops
        # classpick taking new work.
        #
        # The finding is committed, so the next run reads FINDINGS/ regardless. The agent is done.
        if landed:
            a["status"] = "done"
            continue
        silent = age is not None and age >= AGENT_SILENT_MIN and not landed
        if age is not None and age >= AGENT_DROP_MIN and not landed:
            _dead.append((a.get('id'), a.get('class'), age))
            continue
        items.append({"kind": "agent", "who": a.get("id") or (a.get("class", "") + "/" + a.get("angle", "")),
                      "what": "%s / %s - %s" % (a.get("class", ""), a.get("angle", ""),
                                                (a.get("question") or "")[:100]),
                      "why": ("its finding LANDED - FINDINGS/%s. Read it and act on it; do not "
                              "re-deploy this agent." % landed) if landed else
                             (("deployed %s min ago and no finding committed - it may have died with "
                               "its run. Check FINDINGS/ for %s, then either read it or re-deploy."
                               % (age, a.get("class", ""))) if silent else
                              ("deployed %s min ago, expected %s - check FINDINGS/ before you re-deploy"
                               % (age if age is not None else "?", a.get("expected") or "?")))})

    # 3. THE FINDINGS BACKLOG, AS DEFECT GROUPS - NOT AS 800 FILE ROWS.
    #
    # `_findings()` existed and was never called, so a finding was invisible as work. Wiring it in
    # then listed 789 rows: 706 findings and 83 patches, each its own line. A fixer that gives each
    # three attempts spends 2,367 attempts on it, and its own prompt forbids taking a new class until
    # the list is empty - so the backlog stopped all work instead of feeding it.
    #
    # They are not 789 jobs. They are a few dozen defects attacked from several angles over several
    # weeks, and findings-group.py says so: 1092 files collapse to 237 groups, and 18_displacement
    # alone holds 267 items and 21 patches. The queue is the GROUP, and a group is one fix.
    #
    # A closed group (every file refutes, none says to land) is not listed at all - it is the record
    # of what was tried, and the file is still there for anyone who wants it.
    try:
        import importlib.util as _ilu
        _spec = _ilu.spec_from_file_location("findings_group",
                                             os.path.join(HERE, "findings-group.py"))
        _fg = _ilu.module_from_spec(_spec)
        _spec.loader.exec_module(_fg)
        for _g in _fg.ranked(_fg.build()):
            # NOTHING IS LEFT OUT. A closed group is one where every file refutes and none says to land -
            # the record of what was tried. It is not deleted from the queue; it is listed with one
            # verification attempt, because a refutation nobody re-checked is a claim, not a result.
            # User, 07 Dec: "pending me sabhi findings daal dena kuch bhi bachna nhi chahiye".
            # A BIG GROUP IS NOT A SMALL ONE, AND THE ATTEMPT LIMIT SAYS SO.
            #
            # User, 07 Dec: "jo kaam bada ho usko 3 attempt mat dena unko 5 attempt dena". A group holding
            # twenty or more findings is not one defect seen once - it is a defect that has resisted several
            # angles already, and three attempts on it is the same three that already failed. skip.py gives
            # this kind five.
            # A CLOSED GROUP IS A CLAIM ABOUT THE FILES, NOT A RESULT ABOUT THE CORPUS.
            # Before trusting `closed`, ask the stores whether a document the group's own files
            # name still fails a check the group's own files name. A hit re-files it as an open
            # defect group, so it keeps the attempts its size earns instead of one verification
            # attempt that auto-skips it. See _closed_group_refuted().
            _refuted = _closed_group_refuted(_fg, _g["key"]) if _g.get("closed") else []
            if _g.get("closed") and not _refuted:
                _kind = "defect-group-closed"
            elif _g["items"] >= BIG_GROUP:
                _kind = "defect-group-big"
            else:
                _kind = "defect-group"
            _why_refuted = ("" if not _refuted else
                            "FILED CLOSED BUT THE STORE REFUTES IT - %s still fails %s. "
                            % (_refuted[0][0], ", ".join(_refuted[0][1]))
                            + "%d document(s) in this group's own files still fail a check its own "
                              "files name. " % len(_refuted))
            items.append({"kind": _kind,
                          "who": _g["key"],
                          "what": "%d item(s), %d patch(es), %d doc(s) named"
                                  % (_g["items"], _g["patches"], len(_g.get("docs") or [])),
                          "why": _why_refuted
                                 + ("a PATCH is ready in this group - apply it, run the full-corpus "
                                  "regression, commit. " if _g.get("patches") else
                                  "measured diagnoses, no patch yet. ")
                                 + "One fix here serves every item in the group; do not work them "
                                   "one at a time. Read them together with "
                                   "`findings-group.py --key %s`." % _g["key"]})
    except Exception as _e:
        # A queue that cannot group must still show its work, so fall back to the file rows.
        for _f in sorted(_findings()):
            try:
                _dir, _name = _f if isinstance(_f, (tuple, list)) else (FINDINGS, _f)
            except Exception:
                continue
            items.append({"kind": "unlanded-finding", "who": _name,
                          "what": "findings-group.py did not load (%s)" % _e.__class__.__name__,
                          "why": "read it and land it or record what it proved"})


    # 3. A fix that was kept but never ratcheted at corpus scale.
    att = _load(ATTEMPTS, {})
    # EVIDENCE CLOSES A RATCHET, NOT ONLY A HAND-WRITTEN STAMP. The stamp was the only exit and three runs
    # in a row did the corpus work without writing it - the 04:20 relay ran a full pass and all 6 ratchets
    # stayed pending, which keeps the gate shut. Three rows could never clear at all:
    #   00_page_count, t08_line_order, t09_page_furniture -> 0 documents fail them, nothing to ratchet
    #   25_invisible_text                                -> the store already covers 43 of 43
    # So a row is also cleared when the store proves it: no document fails the class, or RATCHET-GOOGLE.json
    # holds a fresh entry on the current engine for every document that does. The stamp still wins.
    _gv, _rt, _engine = {}, _load(RATCHET_GOOGLE, {}), ""
    try:
        import glob as _glob
        for _f in _glob.glob(os.path.join(HERE, "..", "..", "benchmarks", "gverify", "*.json")):
            _j = json.load(open(_f, encoding="utf-8"))
            # A VERDICT IS A `failed` LIST AND A `total`, NOT A `status` FIELD. This first keyed on
            # status and at, then on status alone - both wrong. Measured 04 Dec: 49 records carry a
            # complete failed list and a total but no status and no at, committed that way at 13:04;
            # 14 of them are clean. Requiring a status dropped all 49 and the Google check went
            # blind on a sixth of the corpus. A page-count refusal is a finished state and carries
            # no verdict, so it is skipped; anything else without a failed list is not a verdict.
            if (r_status := (_j.get("status") or "")) == "page_count_refused":
                continue
            if not isinstance(_j.get("failed"), list) or not (_j.get("total") or 0) > 0:
                continue
            _gv[os.path.basename(_f)[:-5]] = _j
    except Exception:
        _gv = {}
    # THE CURRENT ENGINE IS THE ONE MOST VERDICTS CARRY, not a file. There is no ENGINE file at the repo
    # root - checked - so reading one left _engine empty and the fresh-store test never ran, which is why
    # 25_invisible_text stayed pending with its store already covering 43 of 43. gverify re-measures on
    # HEAD, so the modal engine among its verdicts is HEAD by construction.
    _engine = ""
    if _gv:
        _c = {}
        for _j in _gv.values():
            _e = str(_j.get("engine") or "")[:8]
            if _e:
                _c[_e] = _c.get(_e, 0) + 1
        if _c:
            _engine = max(_c, key=_c.get)
    for cls, row in att.items():
        if "kept" not in (row.get("outcomes") or []):
            continue
        if row.get("ratchet_at"):
            continue
        _docs = [d for d, j2 in _gv.items() if cls in (j2.get("failed") or [])]
        if _gv and not _docs:
            continue                    # nothing fails this class - nothing to ratchet
        if _gv and _engine:
            # THE RATCHET STORE IS STAMPED WITH A DEAD ENGINE, SO THIS TEST COULD NEVER PASS.
            # RATCHET-GOOGLE.json holds 190 rows, every one on engine b7699196, while the tree is
            # 981ff1fa35e2cf67. The prefixes never matched, so _fresh was always empty and every kept
            # class kept a ratchet item for ever - which is why the pending list never emptied and
            # classpick answered "PENDING FIRST" instead of taking new work.
            #
            # THE GVERIFY STORE IS THE CORPUS RATCHET AND IT IS CURRENT: 213 of 213 verdicts on
            # 981ff1fa35e2cf67. If every document failing this class carries a current gverify
            # verdict, the corpus HAS been measured on this engine for this class - the same evidence
            # the commit gate already trusts.
            # THE CURRENCY RULE LIVES IN ONE PLACE, AND THIS WAS THE SECOND COPY OF IT.
            #
            # This compared the verdict's ENGINE STRING with the MODAL engine among the verdicts.
            # The modal engine is not the tree's engine: measured 29 Dec 2026 the store held 214
            # verdicts on dc5072e4a11656a6 against 3 on the tree's 315bbe2480f682a8, so `_fresh`
            # was empty for every class and three ratchet rows (04_chars_missing, 47_margins,
            # 51_field_values) sat in the queue although every document each class fails already
            # carried a verdict on the bytes this tree emits - 61 of 61, 40 of 40, 1 of 1 by
            # gverify._record_current. This is the same defect the regression branch fixed on
            # 20 Dec ("two tools, one store, opposite answers"): the answer is `_verdict_current`,
            # which asks the tool that owns the rule - engine stamp OR the word/document.xml hash
            # this build emits (and the committed manifest when the pod has no build).
            _fresh = [d for d in _docs if d in _gv and _verdict_current(d, _gv[d])]
            if len(_fresh) == len(_docs):
                continue                # the store already covers every document this class fails
        items.append({"kind": "ratchet", "who": cls,
                      "what": "kept, %s/%s moved, never ratcheted at corpus scale"
                              % (row.get("last_moved", "?"), row.get("last_total", "?")),
                      "why": ("A fix measured on its own class is unproven everywhere else. Run the "
                              "full corpus ratchet, then close it with "
                              "`python3 tools/p2w-bench/attempt.py --class %s --ratchet <docs-checked>`. "
                              "That stamp is the ONLY thing that clears this row - ratchet_google.py "
                              "--doc <name> does one document at a time, so the store builds across "
                              "slots, but only the stamp ends it." % cls)})

    # 4. Walls that were written down and not cleared.
    #
    # ONLY rows under the "## Rows" heading, and never inside a code fence. The first version of
    # this scan read the whole file and matched the format example in "How to add a row" as a real
    # blocker - a false positive of exactly the kind this pipeline is supposed to be free of. A
    # detector that reports the documentation is worse than no detector.
    # EVERY SIX-COLUMN ROW IN THE FILE, NOT ONLY THE ONES UNDER "## Rows".
    #
    # The scanner used to require a "## Rows" heading and a six-cell row. On 18 Nov all eleven of
    # the day's rows had been appended under "## Cleared this round" - including three marked "no -
    # needs a decision" - while "## Rows" held three truncated four-column rows from 16 Nov. The gate
    # reported zero blockers while four were open, and it could not have reported otherwise.
    #
    # The section name is not the truth; the "can I fix it" cell is. A row that says it was cleared
    # is cleared wherever it sits, and a row that does not is pending wherever it sits.
    try:
        in_fence = False
        for line in open(BLOCKERS, encoding="utf-8"):
            t = line.strip()
            if t.startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence or not t.startswith("| ") or t.startswith("|---"):
                continue
            cells = [c.strip() for c in t.strip("|").split("|")]
            if len(cells) < 6 or "what I was doing" in cells[1]:
                continue
            can = (cells[4] or "").lower()
            # MARKDOWN EMPHASIS IS PART OF THE CELL, NOT PART OF THE ANSWER. 24 rows answer
            # "**yes - done.**" or "**decided - ...**"; the raw startswith below read every one
            # of them as still open, so closures written down in the cell the gate itself asks for
            # never left the gate. Strip the markers the cell was formatted with, then judge it.
            can = can.lstrip("*_`~ \"'")
            if can.startswith(("yes", "fixed", "solved", "cleared", "done", "decided")):
                continue                      # the run cleared it; it is not a wall any more
            # A BLOCKER NEEDS A WAY TO CLOSE BY EVIDENCE, NOT ONLY BY A RUN DECIDING IT IS DONE.
            # Every [blocker] is lifted out of BLOCKERS.md and gated on, and some of them cannot be closed
            # at all: one says "the release is done and cannot be undone. No work was lost", which is a
            # record of a past action, not work. An item no run can close is not a gate, it is a wall - and
            # classpick refuses to name a class while any of them is listed, so the six checks that can
            # clean 40 documents sit unworked.
            #
            # Two closures are decidable from the text itself: it says the thing is done, or it says it
            # cannot be undone. Those are records. They stay in BLOCKERS.md and stop gating.
            _txt = " ".join(cells).lower()
            if any(_w in _txt for _w in ("cannot be undone", "no work was lost", "is done", "already done",
                                          "fixed -", "resolved")):
                continue

            # AND A BLOCKER WHOSE FINDING IS COMMITTED HAS BEEN DIAGNOSED. It is still real work, but it is
            # no longer a wall: the next run can read FINDINGS/ and act. Gating on it stops a class being
            # named, which stops the reading too.
            import re as _re
            # AND IT MUST LOOK WHERE THE FINDINGS ACTUALLY ARE. Two FINDINGS/ trees are committed:
            # tools/p2w-bench/FINDINGS/ (555 files) and the repo-root FINDINGS/ (98), and every
            # 29-30 Nov finding lands in the second. This checked only the first, so a blocker whose
            # own row names the file that answers it stayed on the gate.
            _f = _re.search(r"FINDINGS/([A-Za-z0-9_.-]+[.]md)", " ".join(cells))
            if _f and any(os.path.exists(os.path.join(_d, "FINDINGS", _f.group(1)))
                          for _d in (HERE, os.path.join(HERE, "..", ".."))):
                continue

            # AND A BLOCKER THAT IS A COMPARISON AGAINST A RETIRED FILE IS NOT WORK AT ALL.
            # RETIRED.md lists the documents describing a pipeline that no longer runs, and says of
            # them: "That guard is why these three can sit here harmlessly; it is not a reason to read
            # them." round.py has that guard - class_files() returns one live path on purpose.
            # pending.py did not, so every blocker phrased "X.md vs the tables" against a retired
            # document counted as owed work no run could ever close, because the thing it measures
            # against is not the current pipeline. On 28 Nov that was 28 of 64 items and it forced
            # every slot to release with --force.
            _blob = " ".join(cells)
            _ret = _retired_files()
            if any(r in _blob for r in _ret):
                continue
            items.append({"kind": "blocker", "who": cells[0],
                            "_ts": _epoch(cells[0]),
                          "what": "%s - %s" % (cells[1][:80], cells[2][:80]),
                          "why": "can I fix it: %s | needed: %s" % (cells[4], cells[5])})
    except Exception:
        pass

    # 5. THE TWO DATASETS MUST NEVER BE OLD. The user's instruction, 24 Nov: measure both continuously so
    # the latest information is always available. Neither measurement is automatic today - the :20 gverify
    # cron keeps the docx table fresh, but RANKING-TXT.csv is regenerated only by txt_gate.py, and no cron
    # calls it. Measured: the .txt table was 16.8 h old while the report printed "213 of 213 scored" as if
    # it were current, which is how 28.5 h of nothing read as progress.
    #
    # So staleness is work, here, where a run cannot skip it - the same argument as the pending gate itself.
    # A fresh table is not a nice-to-have: every decision downstream reads it.
    def _age_h(path):
        try:
            return (time.time() - os.path.getmtime(path)) / 3600.0
        except Exception:
            return None

    _ta = _age_h(os.path.join(HERE, "txt", "RANKING-TXT.csv"))
    # A FRESH CLONE STAMPS EVERY FILE "NOW", SO THIS CHECK NEVER FIRED. Measured 25 Nov 10:38: the
    # `.txt` table's mtime was 0.8 h old (it had just been checked out) while its last commit was
    # 24.3 h old, and `health.py` - which asks git - printed `txt stopped 199 clean, 14 failing 24.2 h`.
    # Two instruments, two answers, and the pending list was the one that could not see the work.
    # The commit time is when the table was last WRITTEN; the checkout time is when it was last copied.
    _tc = None
    try:
        import subprocess as _sp
        _o = _sp.run(["git", "log", "-1", "--format=%ct", "--",
                      os.path.join("tools", "p2w-bench", "txt", "RANKING-TXT.csv")],
                     cwd=os.path.dirname(os.path.dirname(HERE)),
                     capture_output=True, text=True, timeout=20)
        if _o.returncode == 0 and (_o.stdout or "").strip().isdigit():
            _tc = (time.time() - int(_o.stdout.strip())) / 3600.0
    except Exception:
        _tc = None
    if _tc is not None and (_ta is None or _tc > _ta):
        _ta = _tc
    if _ta is None:
        items.append({"kind": "measure", "who": "the .txt table",
                      "what": "RANKING-TXT.csv is missing - the .txt half has no score at all",
                      "why": "actionable - run `python3 tools/p2w-bench/txt_gate.py --score 60`"})
    elif _ta >= 6.0:
        items.append({"kind": "measure", "who": "the .txt table",
                      "what": "RANKING-TXT.csv is %.1f h old - the .txt numbers are not today's" % _ta,
                      "why": "actionable - run `python3 tools/p2w-bench/txt_gate.py --score 60`. It is "
                             "incremental: 60 documents a pass at ~10 s each, so ~4 passes cover 213 and a "
                             "full `--all` would take 35 min of a 90-min slot. Nothing else regenerates it"})

    # The docx table: fresh if the newest verdict is recent AND every scored document is on the current
    # engine. The engine is the modal one among the verdicts, for the reason classpick.py gives.
    _gv = {}
    try:
        import glob as _g2
        for _f in _g2.glob(os.path.join(HERE, "..", "..", "benchmarks", "gverify", "*.json")):
            _j = json.load(open(_f, encoding="utf-8"))
            # A VERDICT IS A `failed` LIST AND A `total`, NOT A `status` FIELD. This first keyed on
            # status and at, then on status alone - both wrong. Measured 04 Dec: 49 records carry a
            # complete failed list and a total but no status and no at, committed that way at 13:04;
            # 14 of them are clean. Requiring a status dropped all 49 and the Google check went
            # blind on a sixth of the corpus. A page-count refusal is a finished state and carries
            # no verdict, so it is skipped; anything else without a failed list is not a verdict.
            if (r_status := (_j.get("status") or "")) == "page_count_refused":
                continue
            if not isinstance(_j.get("failed"), list) or not (_j.get("total") or 0) > 0:
                continue
            _gv[os.path.basename(_f)[:-5]] = _j
    except Exception:
        _gv = {}
    if _gv:
        # THE MODAL ENGINE IS NOT THE CURRENT ENGINE, AND WHEN IT IS NOT, THIS LINE NAMES THE FRESH
        # RESULTS AS THE STALE ONES. Measured 25 Nov 10:05 on engine 85b8735f (HEAD): 191 scored results,
        # 105 stamped b7699196 (23 Nov) and 86 stamped 85b8735f. The modal engine is therefore b7699196,
        # so `_old` was the 86 documents measured TODAY and the 105 actually-stale ones were invisible -
        # an inverted count in the tool that decides what a run works on. `classpick.py` uses the modal
        # engine for a different question (which engine do the RESULTS describe) and is left alone;
        # "stale" can only mean "not the engine on HEAD", and gverify._engine_now() is the one place that
        # answers it. Same defect as stage.py's file-count, one layer further in.
        try:
            import gverify as _gvmod
            _eng = _gvmod._engine_now()
        except Exception:
            _eng = ""
        if not _eng:
            _c = {}
            for _j in _gv.values():
                _e = str(_j.get("engine") or "")[:8]
                if _e:
                    _c[_e] = _c.get(_e, 0) + 1
            _eng = max(_c, key=_c.get) if _c else ""
        # COMPARE LIKE WITH LIKE. The fallback above yields an 8-char prefix, but _engine_now() yields
        # the full 16-char id, and the comparison truncated only the STORED side. On 30 Nov that read
        # every one of 214 documents as "from an older engine" when the true count was 8 - the gate
        # was reporting a number it had manufactured. Normalise both sides to the same prefix.
        _e8 = str(_eng or "")[:8]
        # THE ENGINE STRING IS THE WEAKEST EVIDENCE IN THE ROOM, AND THIS ASKED FOR 240 GOOGLE
        # RE-MEASUREMENTS ON ITS WORD ALONE.
        #
        # Measured 29 Dec 2026 on the tree engine 315bbe2480f682a8: 240 of 244 verdicts carry the
        # engine string dc5072e4a11656a6, so this row read "240 document(s) still carry a verdict from
        # an older engine ... gverify.py --plan 240" - about a thousand Drive calls - while
        # gverify._record_current called 244 of 244 CURRENT, because each record's docxml is the
        # word/document.xml hash this tree's build emits. OWNERSHIP 4b names this waste in as many
        # words ("a run that believes the whole store is stale re-renders 244 documents through
        # Google"). pending.py already has one currency rule - _verdict_current, the same one the
        # regression branch and the ratchet branch ask - and this row was the last place that did
        # not. A verdict on another engine whose bytes did not move is not a stale verdict.
        _old = [d for d, _j in _gv.items() if not _verdict_current(d, _j)]
        if _old:
            items.append({"kind": "measure", "who": "the docx table",
                          "what": "%d document(s) still carry a verdict from an older engine: %s"
                                  % (len(_old), ", ".join(_old[:3])),
                          "why": "actionable - `python3 tools/p2w-bench/gverify.py --plan %d`; until then "
                                 "'fixed' means fixed on an engine that is not this one" % len(_old)})
        _newest = None
        try:
            import glob as _g3
            _newest = max(os.path.getmtime(x) for x in
                          _g3.glob(os.path.join(HERE, "..", "..", "benchmarks", "gverify", "*.json")))
        except Exception:
            _newest = None
        if _newest is not None:
            _ga = (time.time() - _newest) / 3600.0
            if _ga >= 3.0:
                items.append({"kind": "measure", "who": "the docx table",
                              "what": "the newest Google verdict is %.1f h old - the :20 cron has not run"
                                      % _ga,
                              "why": "actionable - `python3 tools/p2w-bench/gverify.py --plan 60`"})

    # 6. THE SAME WALL WRITTEN DOWN AGAIN AND AGAIN. The watchdog's prompt tells it, every run, to write
    # "this watchdog has no cron tool" into BLOCKERS.md with the call it would have made. Twenty-six copies
    # accumulated, and the queue read as 26 problems when it was one. The prompt cannot be edited from here
    # (no cron tool), so the collapse happens where the list is built: identical `what` text becomes one
    # row carrying how many times it was recorded and the span of dates.
    _by = {}
    _out = []
    for it in items:
        key = (it.get("kind"), " ".join(str(it.get("what") or "").split())[:120])
        if it.get("kind") in ("blocker",) and key in _by:
            first = _by[key]
            first["_n"] = first.get("_n", 1) + 1
            first["_span"] = (first.get("_span") or [str(it.get("who"))]) + [str(it.get("who"))]
            continue
        _by[key] = it
        _out.append(it)
    for it in _out:
        if it.get("_n", 1) > 1:
            _w = sorted(set(it.get("_span") or []))
            it["who"] = "%s  (recorded %d times, %s to %s)" % (
                it.get("who"), it["_n"], _w[0][:10], _w[-1][:10])
            it.pop("_span", None)
        it.pop("_n", None)
    items = _out

    return items


def fixer_can(it):
    """Does a fixer own this item, or does it need a ruling nobody in the pipeline can give?

    THE ANSWER IS "NO" IN MANY MORE WORDS THAN "no", AND EVERY COPY OF THIS TEST MATCHED ONLY ONE.
    Measured 30 Nov: 27 items were counted as "a fixer can close" while 15 of them answered the gate's
    own question with "n/a", "not needed", "no action - it is a record, not a lock", "no, deliberately",
    "no - missing tool", "not with the tools this pass has". None of those is closeable by a fixer, and
    every one of them was holding classpick shut. Three separate copies of the rule existed - here, in
    main()'s summary line, and in classpick.py's _pending() - so the same store printed two different
    closeable counts. This is the one copy; the other two call it.
    """
    w = (it.get("why") or "").lower()
    if "can i fix it:" not in w:
        return True                       # no answer written: open work, the fixer owns it
    ans = w.split("can i fix it:", 1)[1].strip().lstrip("*_`~ \"'")
    return ans.startswith(("yes", "actionable", "fixed", "partly", "measured", "decided"))


def main(argv):
    beat("pending.py", "reading the pending gate")
    items = collect()
    if "--json" in argv:
        # THE MACHINE READER MUST SEE THE SAME LIST THE HUMAN ONE DOES.
        # classpick.py reads this and refuses a new class while anything is listed, so a skipped row
        # left in here would hold the gate shut exactly like an unskipped one. Measured 05 Dec: the
        # text path dropped a skipped row (96 -> 95) and this path still printed 111 items with the
        # skipped document in it.
        _jitems, _n_skip = _apply_skip(items)[:2]
        _jitems = _gate_first(_jitems)
        # THE MACHINE READER GETS THE SAME ORDER AS THE HUMAN ONE - gate rows first.
        #
        # classpick.py reads this path, and skip.py --attempt now refuses an id outside the gate. If this
        # list put a non-gate row first, the picker would hand the run a row its own recorder rejects.
        # AND THE SAME SUBTRACTION THE HUMAN PATH MAKES, OR THE TWO READERS DISAGREE.
        # The text path prints len(items) - len(proxy) and calls that the work. This path printed
        # every item, so on 06 Dec it said 104 while the text said 89 - and classpick.py, which
        # reads THIS path, counted 15 rows closed by a measurement as a fixer's work.
        _jproxy = [i for i in _jitems if i.get("kind") == "regression-proxy"]
        _jwork = [i for i in _jitems if i.get("kind") != "regression-proxy"]
        # THE PROXY ROWS' NAMES, NOT ONLY THEIR COUNT, BECAUSE THE GATE HAS TO READ THEM.
        #
        # A `regression-proxy` row is DECIDED BY A MEASUREMENT, not by an attempt: skip.py's
        # LIMITS gives the kind 0 attempts in as many words ("re-measurement is not an attempt"),
        # and the row's own `why` says "the row is closed by that comparison, not by a revert".
        # This path reported only `proxy: <n>`, so snapshot.py - which reads this JSON to find the
        # live queue - could not see which documents those were. It then counted a frozen
        # `page-count:`/`regression:` id whose document had since become a proxy row as "carrying
        # no attempt record" for ever, because an attempt record is something that kind can never
        # have. Measured 23 Dec: page-count:60_page_border, regression:332_bom_on_drawing and
        # regression:333_datasheet_spec_tables were all in this state - current Google verdict,
        # no check lost, so proxy rows - and all three were counted undecided, holding the gate
        # shut on work the pipeline had already decided. The count stays as it was; the names are
        # added beside it, and `proxy_docs` is additive so no existing reader changes behaviour.
        _jproxy_docs = sorted({i.get("who") for i in _jproxy if i.get("who")})
        print(json.dumps({"pending": _jwork, "count": len(_jwork),
                          "proxy": len(_jproxy), "proxy_docs": _jproxy_docs,
                          "skipped": _n_skip,
                          "all": len(_jitems)}, indent=1))
        return 0 if not _jwork else 1

    if "--decisions" in argv:
        # THE ITEMS A FIXER CANNOT CLOSE BY AN ENGINE CHANGE ARE NOT LOST, AND THEY ARE NOT ANYONE
        # ELSE'S EITHER. 59 of the 81 items on 23 Nov are blockers whose own "can I fix it" column
        # begins with "no". An earlier version of this comment said they "need a decision from a
        # person" - there is no person. FIXER-BRIEF says so in as many words: "There is no person
        # behind this pipeline to ask. Decide on evidence." And HEALTH-BRIEF says the same thing from
        # the other end: "'A person has to decide' is not an outcome - it is a run that stopped
        # working."
        #
        # So this view exists to keep those items VISIBLE, not to hand them to somebody who is not
        # there. The run that reads it decides each one: park it with classpick.py --exhaust and the
        # evidence, or replace the approach and say which, or find that the instrument is lying and
        # fix the instrument. What it may not do is leave it open because it looks like someone
        # else's call - that is the dead end this category used to create.
        #
        # classpick.py already refuses to let them block a run (a gate that waited for them would
        # never open), and a slot release must never be gated on them either: pending work existing
        # is the normal state of this pipeline, not a reason to hold a slot.
        dec = [i for i in items
               if i.get("kind") == "blocker" and not fixer_can(i)]
        if not dec:
            print("NO DECISIONS OWED - every open item is one a fixer can close.")
            return 0
        print("NEEDS A DECISION (%d) - these are not a fixer's to close, and they do not block it." % len(dec))
        print("")
        for n, it in enumerate(dec, 1):
            print("%d. %s" % (n, it["who"]))
            print("   %s" % it["what"])
            print("   %s" % it["why"])
            print("")
        print("A fixer keeps working while these are open. They are reported so a person can decide,")
        print("not so a slot can wait.")
        return 1

    # A SKIPPED ROW IS NOT WORK. Applied here so every path below sees the same list.
    items, _n_skipped, _n_spent = _apply_skip(items)
    items = _gate_first(items)
    
    # THE ROW THE RUN IS TOLD TO TAKE MUST BE A ROW IT MAY ATTEMPT.
    #
    # skip.py --attempt now refuses an id outside the gate, and this list printed salary-slip first -
    # not in the gate - so "take the queue's first row" pointed at a row that would be refused. Two
    # tools, one queue, two orders. Measured 08 Dec: only 3 of the first 10 rows were gate rows.
    #
    # So gate rows come first, and the rest keep the order they already had: a stable sort on one
    # bit, so nothing else about the list moves.

    if not items:
        print("NOTHING PENDING - a new class may be taken.")
        print("Every carried-over item is closed, no agent is outstanding, no kept fix is")
        print("unratcheted and no blocker is open. Go to STEP 2 and pick the biggest OPEN class.")
        return 0

    # A regression-proxy row is CLOSED BY A MEASUREMENT, not by a fixer: the document is clean in
    # the renderer the user opens and only the LibreOffice number rose. It stays in the list so the
    # evidence is visible, but counting it as work is how a run goes looking for a document that has
    # nothing wrong with it. Measured 04 Dec: 12 of 66.
    _proxy = [i for i in items if i.get("kind") == "regression-proxy"]
    # A ROW WHOSE DOCUMENT HAS NO GOOGLE VERDICT CANNOT BE CLOSED BY A CODE CHANGE.
    #
    # Measured 08 Dec, by the 19:54 run and confirmed here: of 277 rows, 228 point at documents
    # that are page_count_refused in Google. A refused document is not scored - it has no check to
    # pass and no share5 to move - so no patch can close its row, and a run sent to one spends its
    # attempts on a document that cannot report a result. Rows 1 and 2 of the queue were both in
    # that 228, which is why two attempts died on the fact rather than on their own hypotheses.
    #
    # The row stays - a refusal is a defect, not a pass - but it now says which kind it is, and the
    # ones a patch can actually move are counted separately so a run knows what it is picking up.
    _gv_status = {}
    try:
        import glob as _gl
        for _f in _gl.glob(os.path.join(ROOT, "benchmarks", "gverify", "*.json")):
            try:
                _d = json.load(open(_f, encoding="utf-8"))
            except Exception:
                continue
            _gv_status[os.path.basename(_f)[:-5]] = _d
    except Exception:
        pass
    # A REFUSAL ON AN ENGINE THAT IS NO LONGER IN THE TREE IS NOT A REFUSAL.
    #
    # Measured 11 Dec: this counted every row whose stored gverify status was page_count_refused
    # without asking which engine produced it, and printed "38 blocked on a Google measurement"
    # while only 7 documents were refused on the engine in the tree (fd52b320). The other 31 were
    # refusals measured on 689aeca80 and earlier - the tree had moved five times since. So a run
    # was told 31 documents were blocked when they had no verdict at all on this engine, and the
    # number it read described an engine that was no longer here.
    #
    # The quantity is the one gverify --report prints: a row counts only when its engine matches
    # the tree. A stale row is "no verdict" - we do not know what it does on this engine - which
    # is the honest label and the one that sends a run to measure before it patches.
    _tree_engine = None
    try:
        import sys as _sys
        _here = os.path.dirname(os.path.abspath(__file__))
        if _here not in _sys.path:
            _sys.path.insert(0, _here)
        import regress as _rg
        _tree_engine = _rg.engine_fingerprint("docx")
    except Exception:
        _tree_engine = None
    _stale_refusals = 0
    _closeable = _blocked = _noverdict = 0
    # THE THREE COUNTS ARE OVER THE SAME LIST THE HEADER COUNTS.
    #
    # They were taken over `items`, which still holds the `regression-proxy` rows the header
    # subtracts, so the line under a header of 196 read "227 closeable by a patch" - a number
    # larger than the list it was describing, and 227 was the count WITH the 31 proxy rows in it.
    # Measured 19 Dec on the tree: PENDING (196), of these 227 + 0 + 25 = 252 = 196 + 31 proxy + 25.
    # A count that cannot be true of its own list is the defect this file exists to avoid.
    for _it in items:
        if _it.get("kind") == "regression-proxy":
            continue
        _v = _gv_status.get(_it.get("who") or "")
        if not _v:
            _it["closeable"] = None
            _noverdict += 1
        elif not _verdict_current(_it.get("who") or "", _v):
            # Measured on bytes this build does not emit - no verdict here, and if it was a
            # refusal that refusal is history, not a current block. THE TEST IS THE BYTES, NOT THE
            # ENGINE STRING: a record whose `docxml` is the hash this build emits describes the
            # same .docx, and gverify --report already counts it as current. A string compare here
            # printed "137 with no verdict" about a store gverify read as "243 of 243 current".
            if _v.get("status") == "page_count_refused":
                _stale_refusals += 1
            _it["closeable"] = None
            _noverdict += 1
        elif _v.get("status") == "page_count_refused":
            _it["closeable"] = False
            _blocked += 1
        else:
            _it["closeable"] = True
            _closeable += 1

            # THE ORDER IS THE FIX, NOT THE LABEL.
            #
            # Counting the two kinds apart and leaving the order alone changed nothing: the run still
            # picked row 1, and row 1 was a refused document. Measured 08 Dec - of the last 8 attempts, 6
            # were on page_count_refused documents, every one reverted within minutes, and half the runs
            # made no attempt at all because there was nothing a patch could move. Runs fell from a 50-minute
            # median to 43 and the short ones to 18-22 minutes, and the cause was not speed: it was that the
            # queue handed out work that cannot be done.
            #
            # A stable sort, so the deliberate kind order inside each group is untouched: rows a patch can
            # move come first, then the ones with no verdict yet, then the ones waiting on a measurement.
            _rank = {True: 0, None: 1, False: 2}
            items = sorted(items, key=lambda _i: _rank.get(_i.get("closeable"), 1))
    # THIS LINE USED TO SAY "this is the work. Do not take a new class until it is empty."
    #
    # That sentence contradicted the gate. Measured 23 Dec, in one run of the fixer's own path:
    # snapshot.py printed "68 frozen, 0 still open ... NOT clear - 31 frozen row(s) carry no attempt
    # record" while this line printed "PENDING (294) - this is the work. Do not take a new class
    # until it is empty." Two tools, one screen, opposite instructions - and the list this sentence
    # points at grows every time a finding is written, so a run that obeys it never finishes.
    #
    # The gate is the frozen snapshot (OWNERSHIP 4q). These rows are real and recorded and DEFERRED.
    print("PENDING (%d) - real, recorded, and DEFERRED. The gate is the frozen snapshot, not this "
          "list: run `python3 tools/p2w-bench/snapshot.py` and work the rows it names."
          % (len(items) - len(_proxy)))
    # THE TWO KINDS OF ROW, COUNTED APART.
    #
    # A row a patch can move and a row that is waiting on a Google measurement are not the same
    # work, and a queue that prints one number for both tells a run nothing about which it holds.
    print("  of these: %d closeable by a patch (scored, failing a check), %d blocked on a Google"
          % (_closeable, _blocked))
    print("            measurement (page_count_refused - no check to pass), %d with no verdict"
          % _noverdict)
    # THE 190 ARE IN THE LIST ABOVE, NOT IN A NOTE BELOW IT.
    #
    # This block used to print them as a separate paragraph with the reason they were not work.
    # They are work: the scoped construct closed 31 of 31 re-measured refusals. A class that is
    # counted in a footnote is a class no run picks up, and 190 of 244 documents in a footnote is
    # how a corpus stops moving.
    if _n_skipped:
        print("")
        print("  %d row(s) SKIPPED by the skip rule and not counted above. They stay in"
              % _n_skipped)
        print("  ATTEMPTS.json and are revisited in the last stage of the last cycle.")
        if _n_spent:
            # NAMED, NOT SILENTLY DROPPED. A row whose attempts are spent is not work, but a row
            # that vanishes from the count is a row nobody re-opens - so it is counted, said out
            # loud with the reason, and re-opened with skip.py --reset when a new angle exists.
            print("  of those, %d had spent their attempt budget (attempts at the skip.py limit)"
                  " and were being handed out as row 1 anyway" % _n_spent)
    if _RUNG_UNAVAILABLE:
        # NEVER LET THE COUNT LOOK COMPLETE WHEN PART OF IT COULD NOT BE CLASSIFIED.
        print("")
        print("  NOTE - git history is not readable in this clone, so the proxy split did not run.")
        print("         %d share5 rows are listed as work without checking whether Google lost a"
              % len([i for i in items if i.get("kind") == "regression"]))
        print("         check. Clone without --depth (the fixer cron does) for the real list.")
    # THE LIVE "YOU CAN CLOSE" COUNT, so no reader has to trust a number frozen inside a carried note.
    # Same rule classpick.py's _pending() applies: a blocker whose own "can I fix it" says no needs a
    # person, not a patch, so it is counted but does not hold the gate.
    _dec = [i for i in items
            if i.get("kind") == "blocker" and not fixer_can(i)]
    # "CAN TAKE", NOT "CAN CLOSE": the total includes the rows with no verdict yet, which need a
    # measurement before any patch can be attributed. The split two lines above says how many of
    # each; this line is the size of the queue, and it is the same list the header counts.
    print("%d a fixer can take; %d need a decision (pending.py --decisions); %d closed by a "
          "measurement (regression-proxy, listed below, not work)."
          % (len(items) - len(_dec) - len(_proxy), len(_dec), len(_proxy)))
    print("")
    for n, it in enumerate(items, 1):
        # THE ID IS ON THE ROW, BECAUSE THE FIXER WAS INVENTING ITS OWN.
        #
        # Measured 07 Dec: ATTEMPTS.json holds two key spaces at once - "regression:very-long-single-
        # column-table" (4 attempts, the row id this file computes) and "18_displacement" (19 attempts, the
        # class name the finding files use). Both are real records; neither knows about the other. So the
        # same work was counted twice under two names, and skip.py could skip one while the other came back.
        #
        # A row that prints the id it will be looked up by cannot be mis-keyed: the fixer copies the string
        # instead of choosing one.
        print("%d. [%s] %s" % (n, it["kind"], it["who"]))
        print("   id: %s:%s   <- pass this to skip.py --attempt and attempt.py --class"
              % (it["kind"], it["who"]))
        # THE ATTEMPT COUNT IS PRINTED, BECAUSE THE FIXER WAS REMEMBERING IT AND GETTING IT WRONG.
        #
        # Measured on the 08 Dec 02:52 slot's report: it claimed "Attempts recorded 3 -
        # regression:41_coloured_headings_white_bg 4/5 ... regression:365_recipe_card 1/5".
        # ATTEMPTS.json held 3 for that class, not 4, and had no 365_recipe_card row at all.
        # No tool printed either number, so both were remembered, and a remembered number is a
        # guess with a timestamp on it. A row that prints its own count cannot be mis-stated.
        # THE TALLY IS THE SIBLING SUM, NOT ONE KEY.
        #
        # Measured 26 Dec: this line printed "attempts: 5 of 10" for defect-group-big:margin while
        # skip.py --status printed 6/10 - the ledger holds 5 under defect-group-big:margin and 1
        # under defect-group:margin, because the group was re-keyed when its size tier changed.
        # _attempts_for() (line 135) exists for exactly this and sums the sibling keys through
        # skip.py's own attempts_for(); it was wired into the ordering at line 278 and never into
        # this printed line. The printed line is the number a fixer decides an attempt budget
        # from, so a number that understates it is a lie to the fixer.
        _sk_all = _skip_state()
        _st = _sk_all.get("%s:%s" % (it["kind"], it["who"])) or {}
        _n = _attempts_for(it, _sk_all)
        if not _st and not _n:
            _n = None
        _lim = _limit_for(it)
        if _n is not None or _lim:
            print("   attempts: %s of %s   <- copied from ATTEMPTS.json, not remembered"
                  % (_n if _n is not None else 0, _lim if _lim else "?"))
        print("   %s" % it["what"])
        print("   %s" % it["why"])
        print("")
    print("Order: carry-over first, then agents (read FINDINGS/, never re-deploy blind), then")
    print("ratchets, then blockers. Close them in HANDOFF/BLOCKERS/ATTEMPTS as you go - this")
    print("tool reads those files, so it goes quiet when you are actually done.")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
