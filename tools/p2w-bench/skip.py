#!/usr/bin/env python3
"""Attempt counts and the skip rule, for the rows in ATTEMPTS.json. Skip after the kind's limit.

WHAT THIS FILE ACTUALLY HOLDS, because the first line used to say "per-item" and that was wrong:

  ATTEMPTS.json is the CLASS ledger. attempt.py writes it keyed by the problem name from
  benchmarks/DEFECT-CLASSES.md - `18_displacement`, `content-present-partly-displaced`,
  `TXT_COLUMN_REORDER`. So what appears here are CLASSES, not individual pending items.

  pending.py's list is a different thing: it holds per-document rows, findings, measurements.
  A class is never in that list, and a pending row is never in this ledger.

  The two meet in exactly one place: pending.py reads this file for `state == skipped` and drops
  a row whose id is "kind:who". A class key like `18_displacement` has no colon, so it never
  matches a pending row - it is a record that the class was abandoned, and classpick.py reads it
  to stop handing that class out.

A run that keeps retrying one hard class looks busy and moves nothing. The goal is the corpus,
not any single class. So a row that is not fixed after its limit is SKIPPED, and the run moves on.
A skipped row is not deleted: it stays in this file and is revisited in the last stage of the last
cycle, and `--reset` puts it back.

WHAT COUNTS AS AN ATTEMPT: a real change, built and measured, that did not close the row. Not a
read, not a grep, not "I thought about it". If nothing was changed, it is not an attempt.

State lives in tools/p2w-bench/ATTEMPTS.json and is committed, because the cron's sandbox is new
every run.
"""
import json, os, sys, datetime

MAX_ATTEMPTS = 3

# NOT EVERY KIND OF WORK DESERVES THE SAME NUMBER OF TRIES.
#
# A regression row is one document failing one check - a narrow, mechanical thing that a second and
# third angle can still crack, so it gets ten. A page-count row is a whole-document reflow and there
# are only two mechanisms behind it (the row-height ladder and the w:before flat), so five is plenty
# and a sixth attempt is the same two mechanisms again. Everything else gets the original three.
#
# Keyed by the item's own `kind` from pending.py. Anything not named here uses MAX_ATTEMPTS.
LIMITS = {
    # User, 07 Dec: "regression ko bhi 5 attempt kar do". It was ten, on the argument that a regression
    # is a third angle on an already-answered question. Ten attempts on a row that has not moved is not
    # more evidence, it is a longer queue - and the queue is what stops the next document being fixed.
    'regression': 5,
    'page-count': 5,
    # THE CLASS-LEVEL RECORD FOR THE SAME WORK. `attempt.py` writes ATTEMPTS.json keyed by the
    # problem name from DEFECT-CLASSES.md, and a run that records its Stage A arm there writes
    # `00_page_count` - a key with no colon, so `limit_for` fell through to MAX_ATTEMPTS (3) and the
    # row was parked at 3 while pending.py's own page-count rows still get 5. Measured 15 Dec: the
    # ledger said `SKIPPED: 00_page_count after 56 attempts of 3` while 15 Google + 6 LibreOffice
    # refusals stood, which is the exact contradiction OWNERSHIP 4.1 forbids - while a refusal stands,
    # a page-count row is the only work there is.
    '00_page_count': 5,
    # A BIG FINDINGS GROUP HAS ALREADY FAILED SEVERAL ANGLES BEFORE IT REACHED THIS LIST.
    # User, 07 Dec: "jo kaam bada ho usko 3 attempt mat dena unko 5 attempt dena". Three attempts on a
    # group of twenty or more findings is the same three attempts that already failed - it earns five.
    # User, 07 Dec: "DEFECT-GROUP-BIG ke attempt limit ko double kar do". Five was the argument that
    # a group of twenty or more findings has already survived several angles. It has - and it is still
    # open, which is the point: a construct that big is several sub-defects wearing one name, and five
    # attempts is not enough to find out which one is load-bearing. Ten.
    'defect-group-big': 10,
    # Same instruction, same reasoning: three was too few for a construct that no attempt has closed.
    'defect-group': 6,
    # A CLOSED GROUP IS ONE WHERE EVERY FILE REFUTES AND NONE SAYS TO LAND. It is in the queue so that
    # nothing is left out (user, 07 Dec: "kuch bhi bachna nhi chahiye"), but the work is to VERIFY the
    # refutation, not to re-open the question. One attempt is the whole job.
    'defect-group-closed': 1,
    # A CHECK CLASS THAT IS THE SOLE BLOCKER ON 47 DOCUMENTS IS NOT A THREE-ATTEMPT CLASS.
    #
    # LIMITS is keyed by the pending row's `kind`, and a class key like `18_displacement` has no
    # colon and no entry, so `limit_for` fell through to MAX_ATTEMPTS = 3 - while the class was
    # parked at 38 recorded attempts. Measured 21 Dec on the 243 byte-current Google records: of
    # the 47 documents that fail EXACTLY ONE check, all 47 fail `18_displacement` and nothing else,
    # and no other check has a single solo document. Google clean is 21 of 243; the 47 are the only
    # documents one check away from clean, so the class is worth 21 -> 68 on its own.
    #
    # A parked class is invisible work: pending.py:263 keeps those rows only as `blocked_by_skip`,
    # so the queue shows 178 rows while the highest-leverage one is not among them. The user's rule
    # of 07 Dec applies at least as strongly here - a big construct that has survived several angles
    # gets more tries, not three. Ten, the same as `defect-group-big`.
    '18_displacement': 10,
    # A MEASUREMENT ROW IS NOT AN ATTEMPT ROW.
    #
    # Measured 07 Dec: regression-proxy carried no entry here, so limit_for() fell through to
    # MAX_ATTEMPTS and `skip.py --status` printed 53 rows at three attempts each - 159 attempts that
    # would have been spent on rows a single `gverify.py --lo-stale` pass closes. Zero is the honest
    # number: the work is to re-measure the document, and re-measurement is not an attempt.
    'regression-proxy': 0,
}

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ATTEMPTS.json')

# THE TWO STORES THAT OWN THE REFUSAL COUNTS. The same pair attempt.py reads, and they must agree:
# both tools enforce one gate, so both must answer "is a refusal standing" the same way.
_GOOGLE_STORE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))), 'benchmarks', 'gverify')
_LO_STORE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))), 'benchmarks', 'gverify-lo')


def _current_refused(store):
    """Names in `store` whose refusal is a refusal OF THE BYTES THIS BUILD EMITS.

    A `page_count_refused` RECORD IS NOT A STANDING REFUSAL ONCE THE DOCUMENT MOVED.
    Measured 24 Dec 2026: `305_vaccination_certificate` carried a refusal recorded 23:04 on engine
    f909929be1cbc03c whose `docxml` was 7647966d..., while the build in the tree emits 110fce4e...
    `gverify.py --report` said "refused (page count), both gates: google 0 of 238" because it counts
    only rows `_record_current()` accepts, and `pending.py` said "0 blocked on a Google measurement
    (page_count_refused - no check to pass)". THIS FILE counted the raw record and answered 1, and
    attempt.py printed "1 Google refused, HARD RULE 0 orders those rows" and admitted page-count rows
    past the frozen watermark - three tools, two answers, about the one number that decides the
    stage.

    The currency rule is gverify's (`_record_current`): a record that names its document's bytes is
    current only when this build emits those bytes; one that predates `docxml` falls back to the
    engine stamp. One implementation owns it; this reads it rather than re-deciding it.
    """
    s = set()
    if not os.path.isdir(store):
        return s
    _cur = None
    try:
        import importlib.util as _ilu
        _spc = _ilu.spec_from_file_location(
            "_gverify_for_skip", os.path.join(os.path.dirname(os.path.abspath(__file__)), "gverify.py"))
        _gv = _ilu.module_from_spec(_spc)
        _spc.loader.exec_module(_gv)
        _cur = _gv._record_current
    except Exception:
        _cur = None
    for fn in os.listdir(store):
        if not fn.endswith('.json'):
            continue
        try:
            with open(os.path.join(store, fn), encoding='utf-8') as fh:
                d = json.load(fh)
        except Exception:
            continue
        if d.get('status') != 'page_count_refused':
            continue
        # A READER THAT CANNOT APPLY THE CURRENCY RULE MUST NOT INVENT A REFUSAL IT CANNOT DATE,
        # and must not hide one either: with gverify unloadable the raw record is all the evidence
        # there is, which is the direction this file has always failed in.
        if _cur is not None:
            try:
                if not _cur(fn[:-5], d):
                    continue
            except Exception:
                pass
        s.add(fn[:-5])
    return s


def count_refusals_by_store():
    """(google, libreoffice, distinct) refused documents - the sum is NOT a document count.

    A document refused by BOTH renderers was counted twice: measured 11 Dec, 26 Google and 8
    LibreOffice over 29 distinct documents, printed as "34 refusal(s) stand". Stage A needs both
    halves at zero, so both are printed and the document count is what the sentence is about.
    """
    names = [_current_refused(_GOOGLE_STORE), _current_refused(_LO_STORE)]
    return len(names[0]), len(names[1]), len(names[0] | names[1])


def count_refusals():
    """Documents whose render drew the wrong number of pages, both stores summed.

    A `page_count_refused` row is not a score: the render drew a different number of pages than
    the source, so the page the reader opens is wrong and nothing was compared line by line. While
    either count is above zero HARD RULE 0 permits exactly one row kind - `[page-count]` - and the
    frozen watermark was taken when the queue could not see them.

    Measured 10 Dec: 52 Google and 9 LibreOffice refusals, pending.py listed all 52 as `page-count`,
    and the watermark carried 10 of them. The other 42 could not have an attempt recorded at all -
    skip.py answered "not one of the 59 rows the gate is waiting on" for a row the hard rule had
    ordered. A run that obeys the rule could not record that it obeyed.
    """
    # BOTH COUNTERS READ THE SAME SET, so "a refusal stands" means one thing here and in gverify's
    # report. See `_current_refused` for the 24 Dec measurement.
    return len(_current_refused(_GOOGLE_STORE) | _current_refused(_LO_STORE))


def limit_for(key):
    """How many attempts this item gets. The kind is the part before the first colon.

    A KEY WITH NO COLON STILL HAS A KIND, AND THIS FUNCTION USED TO PRETEND IT DID NOT.

    attempt.py writes ATTEMPTS.json keyed by the problem name from DEFECT-CLASSES.md, so a Stage A
    arm lands as `00_page_count` - no colon. The old first line then took the WHOLE key as the kind,
    found nothing in LIMITS, and fell through to MAX_ATTEMPTS (3). The row was parked at 3 while the
    same work reached through pending.py got the page-count limit of 5.

    Measured 23 Dec: `00_page_count` carried 217 attempts against a limit of 3 - seventy-two times
    over. Seven documents were past ten attempts. That is not a queue moving, it is one row eating
    the pipeline, and the skip rule that was supposed to stop it never applied to the row doing the
    eating.

    So the kind is looked for by NAME as well as by position: underscores and spaces are read as
    hyphens, and a key that contains a known kind takes that kind's limit. Longest kind wins, so
    `defect-group-big:x` cannot be read as `defect-group`.
    """
    kind = key.split(':', 1)[0] if ':' in key else key
    if kind in LIMITS:
        return LIMITS[kind]
    flat = kind.lower().replace('_', '-').replace(' ', '-')
    best, best_len = None, 0
    for k in LIMITS:
        if k in flat and len(k) > best_len:
            best, best_len = k, len(k)
    if best:
        return LIMITS[best]
    return MAX_ATTEMPTS


# A GROUP ROW THAT WAS RE-KEYED KEEPS THE TALLY IT ALREADY HAD.
#
# A findings group's kind is its SIZE TIER: `defect-group` while it holds fewer than 20 items and
# `defect-group-big` once it passes 20. When the tier changes the row is re-keyed, and the attempts
# already spent on it stay under the OLD key - so the gate, which reads the live key only, counts
# part of the work or none of it.
#
# Measured 25 Dec (subagent read of the ledger):
#   defect-group-big:header-footer  ledger: defect-group-big 1 + defect-group 1 -> gate read 1 of 10
#   defect-group-big:margin         ledger: defect-group 1 only               -> gate read 0 of 10
# The 25 Dec FINDINGS file named the mechanism; the counts above are the ones the ledger holds.
#
# SCOPED TO THE GROUP KINDS ON PURPOSE. Summing every key that shares a trailing name would fold
# `page-count:52_one_cm_margin_wide_body` (2) into `regression:52_one_cm_margin_wide_body` (5) and
# park a row at 7 of 5 - two different rows, two different limits, one document. Only the two tiers
# of the same findings group are the same row.
GROUP_KINDS = ('defect-group', 'defect-group-big')


def sibling_keys(d, key):
    """Every ledger key that is this row under another size-tier kind (itself included)."""
    kind, sep, who = key.partition(':')
    if not sep or kind not in GROUP_KINDS or not isinstance(d, dict):
        return [key]
    return sorted(k for k in d
                  if k.partition(':')[2] == who and k.partition(':')[0] in GROUP_KINDS)


def attempts_for(d, key):
    """The attempts this row has actually had, summed over the keys it has been known by."""
    total = 0
    for k in sibling_keys(d, key):
        v = d.get(k) or {}
        if isinstance(v, dict):
            total += v.get('attempts') or 0
    return total


def item_id(kind, who):
    """A stable id for a pending item. pending.py emits (kind, who) and both are stable across runs."""
    return '%s:%s' % (kind, who)


def load():
    if not os.path.exists(PATH):
        return {}
    try:
        with open(PATH, encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return {}


def save(d):
    with open(PATH, 'w', encoding='utf-8') as f:
        json.dump(d, f, indent=1, sort_keys=True)


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')


def gate_open_ids():
    """The gate's own open ids, read once - snapshot.status() rebuilds the pending payload and is
    not cheap, so a caller that resolves many keys must not call it per key."""
    try:
        import snapshot as _snap
        return set((_snap.status() or {}).get('open_ids') or [])
    except Exception:
        return set()


def gate_id(d, key, _ids=None):
    """The spelling the gate accepts for this row - which is not always the ledger's key.

    Measured 25 Dec (two sub-agent reads of the gate's own accounting): a group row that was
    re-keyed between the two size tiers keeps its attempts under the OLD key, so the ledger holds
    `defect-group:margin` while the gate's open_ids hold `defect-group-big:margin` - and
    `cmd_attempt` refuses any id that is not in open_ids (PENDING FIRST, this file :305-335). So
    `skip.py --status` printed a row id that the recorder then refused: the one tool a run reads to
    find the id to pass to `--attempt` named an id that could not be recorded, and the id the gate
    would accept was never printed at all. The tally was summed correctly by attempts_for(); the
    NAME was not resolved. A row with two ledger keys was also printed twice - once per tier, the
    stale key showing the small tier's limit (4/6) for a row whose limit is 10.

    Group kinds only. Summing or renaming any other kind would fold two different rows that share a
    trailing name (page-count:<doc> and regression:<doc>) into one - see sibling_keys' own note.
    """
    kind, sep, who = key.partition(':')
    if not sep or kind not in GROUP_KINDS:
        return key
    if _ids is None:
        _ids = gate_open_ids()
    if key in _ids:
        return key
    for k in sibling_keys(d, key):
        if k in _ids:
            return k
    # THE GATE'S SPELLING NEED NOT BE A LEDGER KEY AT ALL. `defect-group-big:margin` is in open_ids
    # and the ledger holds only `defect-group:margin` - sibling_keys() walks the LEDGER, so it can
    # never name a key that was never written. The two tier spellings of the same `who` are the
    # row's whole vocabulary.
    for k in ('defect-group-big:' + who, 'defect-group:' + who):
        if k in _ids:
            return k
    return key


def cmd_status(d):
    if not d:
        print("  nothing recorded yet")
        return 0
    skipped = [(k, v) for k, v in d.items() if v.get('state') == 'skipped']
    openr = [(k, v) for k, v in d.items() if v.get('state') != 'skipped']
    print("  %d item(s) tracked: %d open, %d skipped" % (len(d), len(openr), len(skipped)))
    _seen = set()
    _gate_ids = gate_open_ids()
    for k, v in sorted(openr):
        _disp = gate_id(d, k, _gate_ids)
        if _disp in _seen:
            continue          # one row, one line: the gate's own id, the summed tally
        _seen.add(_disp)
        print("  OPEN     %-52s attempts %d/%d" % (_disp[:52], attempts_for(d, _disp),
                                                    limit_for(_disp)))
    for k, v in sorted(skipped):
        print("  SKIPPED  %-52s %s" % (k[:52], (v.get('why') or '')[:70]))
    return 0


def attempts_since_kept(d, key):
    """How many attempts this row has had since it last landed (or since it was reset).

    Read from the row's own `history` (the list every recorder writes: skip.py and attempt.py
    both append {at, outcome, reason}). No history at all means the lifetime tally is the only
    evidence there is, so that is what it returns. A reset lifts the skip and keeps the history,
    so the streak still starts from the last kept attempt - the reset is not a fresh budget.
    """
    e = d.get(key) or {}
    hist = e.get('history') or []
    if not hist:
        return attempts_for(d, key)
    n = 0
    for h in reversed(hist):
        if isinstance(h, dict) and h.get('outcome') == 'kept':
            break
        n += 1
    return n


def cmd_attempt(d, key, reason='', outcome='reverted', gained=None, lost=None):
    # THE GATE IS ENFORCED HERE TOO, BECAUSE THIS IS THE RECORDER THE RUNS ACTUALLY USE.
    #
    # attempt.py refuses a name that is not in the queue, but a regression row is recorded through
    # THIS tool instead - attempt.py rejects an id that is not a class in DEFECT-CLASSES.md - so the
    # gate was never consulted for the rows that matter most. Measured 08 Dec: 62 of the 63 rows the
    # gate was waiting on had zero attempts, while runs spent their whole slot on regression rows that
    # were not in the gate at all (salary-slip 2, price-list 5). The gate could not clear because
    # nothing it was waiting for was ever attempted, and no rule in a brief changes that.
    try:
        import snapshot as _snap
        _ss = _snap.status()
        if _ss.get("available") and _ss.get("open"):
            _frozen = set(_ss.get("open_ids") or [])
            if key not in _frozen:
                # A REFUSAL IS NOT A FINDING, AND THE WATERMARK WAS FROZEN WHEN IT COULD NOT SEE THEM.
                #
                # The watermark stops a run working outside the queue, which is right for rows a
                # committed finding added. A `page-count` row is not that: it is a document whose
                # render drew the wrong number of pages, the shipping defect HARD RULE 0 orders a run
                # to work while any refusal stands, and only a measurement removes it - never a commit.
                #
                # Measured 10 Dec: 52 Google and 9 LibreOffice refusals, all 52 in pending.py as
                # `page-count`, 10 of them inside the watermark. The other 42 could not be recorded,
                # so the ledger has no honest history of Stage A work and a run obeying the hard rule
                # had to use --force to write anything down. While a refusal stands, a page-count row
                # is admitted. Nothing else is: the frozen set still governs every other kind, and
                # the moment both counts read zero this branch does nothing at all.
                # `page-count-lo` IS THE SAME DEFECT ON THE SECOND RENDERER and was added to
                # pending.py on 14 Dec for the 3 documents LibreOffice refuses while Google
                # renders them correctly. A row that the recorder refuses is a row no run can
                # work, which is the fault this branch was written to stop.
                if (key.split(":", 1)[0] in ("page-count", "page-count-lo", "00_page_count")
                        and count_refusals()):
                    _g, _l, _d = count_refusals_by_store()
                    print("  admitted: %r is a page-count row and %d Google + %d LibreOffice = "
                          "%d document(s) are refused - HARD RULE 0 orders it."
                          % (key, _g, _l, _d))
                else:
                    print("  refused: PENDING FIRST - %r is not one of the %d rows the gate is waiting on."
                          % (key, _ss["open"]))
                    print("           Run pending.py and take its first row; a row outside the gate is")
                    print("           deferred until the gate is clear, by the rule this pipeline runs on.")
                    return 3
    except Exception:
        pass
    e = d.setdefault(key, {'attempts': 0, 'state': 'open'})
    _kind0 = key.split(':', 1)[0] if ':' in key else key
    _mandatory0 = (_kind0 in ('page-count', 'page-count-lo', '00_page_count')
                   and count_refusals())
    if e.get('state') == 'skipped' and not _mandatory0:
        print("  %s is SKIPPED. Reset it first with --reset if you mean to try again." % key)
        return 1
    # THE SKIP GUARD ABOVE USED TO SWALLOW THE HARD RULE.
    #
    # The mandatory branch further down already refuses to PARK a page-count row while a refusal
    # stands, and its comment records why (15 Dec: two measured arms recorded, the row parked both
    # times, 15 Google + 6 LibreOffice refusals standing). But this guard runs FIRST, so a row that
    # had been parked before the rule existed could never be recorded again: measured 17 Dec,
    # `00_page_count` stood at 94 attempts and `SKIPPED`, and `--attempt` answered "Reset it first"
    # for the one row kind OWNERSHIP 4.1 makes mandatory while 7 Google refusals stood. The run that
    # obeyed the hard rule could not write down that it had.
    #
    # So a mandatory row's skip is lifted here rather than obeyed. The tally and the history stay -
    # a reset lifts the skip, not the tally, and the same holds for this path.
    if e.get('state') == 'skipped' and _mandatory0:
        e['state'] = 'open'
        e['unskipped_at'] = now()
        e['why'] = ('skip lifted %s: a page-count row is the only work while a refusal stands '
                    '(OWNERSHIP 4.1). It had been skipped because: %s' % (now(), e.get('why')))
    _lim0 = limit_for(key)
    if _lim0 == 0:
        print("  %s takes no attempts - it is closed by a measurement, not by a change." % key)
        print("  Run `python3 tools/p2w-bench/gverify.py --lo-stale` and let the store close it.")
        return 1
    e['attempts'] = e.get('attempts', 0) + 1
    e['last_attempt'] = now()
    # THE HISTORY LINE IS THE ONE round.py COUNTS, AND THIS TOOL NEVER WROTE IT.
    #
    # round.py's _attempts_this_run() asks TRACE.md and then ATTEMPTS.json for `history` entries
    # inside the run window, and attempt.py appends exactly that. skip.py - the recorder the brief
    # tells a run to use, and the only one that accepts a per-DOCUMENT id - wrote `attempts` and
    # `last_attempt` and nothing else. So a run that did five measured arms on [page-count] rows,
    # every one recorded here, was still told "this run has recorded 0 attempt(s); the release gate
    # wants 3" and could not release its slot. That is the same defect as the frozen watermark one
    # layer down: the work is done and the ledger cannot show it.
    #
    # Two stores describe one quantity, so both now carry it. `at` is IST like every other
    # timestamp here (the sandbox clock is UTC).
    e.setdefault('history', []).append({
        'at': datetime.datetime.now(datetime.timezone.utc)
                .astimezone(datetime.timezone(datetime.timedelta(hours=5, minutes=30)))
                .strftime('%Y-%m-%d %H:%M'),
        # A LANDED ATTEMPT RECORDED AS 'reverted' IS A RECORD THAT LIES ABOUT THE TREE.
        # Measured 25 Dec (this run): `skip.py --attempt` wrote `outcome: reverted` for
        # defect-group:txt-structure attempt 6/6, which LANDED and was committed (TxtWriter.java,
        # txt gate PASS, t16_columns 5 -> 4). report.py then printed "0 kept" and its self-check
        # answered "ATTEMPTS.json has no kept record in the window - the next run will read the
        # class as parked and never find this change", while the change was in the tree and the
        # class was in fact SKIPPED at 6/6. The tally and the history are the ledger the next run
        # reads; a landed change has to be able to say so. `--kept` on the command line sets it.
        'outcome': outcome,
        # 200 CHARACTERS IS NOT A RECORD, IT IS THE FIRST SENTENCE OF ONE.
        #
        # Measured 21 Dec: `regression:80_gstin_pan_cin_ifsc_table` carries three attempts whose
        # reasons read "ATTEMPT 1 - REFUTED AS THE SAME LEVER. This row fails 23_line_pitch,
        # 18_displacement and 17_matched_runs together on a table, which is the family row 1's
        # repair addresses. Built the shipped bytes with" - cut mid-sentence at exactly 200 chars.
        # OWNERSHIP requires an attempt to carry "one line saying WHY it failed"; the truncation
        # destroys precisely the part that says what was tried and what it proved, so the next run
        # cannot answer "what did attempt 1 prove wrong?" and re-spends the attempt. The whole
        # value of the history is that a refuted lever is not re-proposed.
        #
        # A reason is bounded by the 4000 chars below, which holds a full measured paragraph and
        # its numbers; it is not a free-text field and nothing reads it as one.
        'reason': (reason or '')[:4000],
    })
    if gained:
        e['history'][-1]['gained'] = list(gained)
    if lost:
        e['history'][-1]['lost'] = list(lost)
    # THE OUTCOME LIST AND THE HISTORY ARE ONE LEDGER, AND skip.py WROTE ONLY ONE OF THEM.
    #
    # Measured 26 Dec: skip.py --attempt --kept wrote history[-1].outcome = 'kept' and left
    # `outcomes` as ["reverted"] - so the 15 rows landed through skip.py carry a kept attempt in
    # their history and no 'kept' in the field the rest of the pipeline reads. pending.py:1601
    # gates the ratchet row on `"kept" in row.get("outcomes")`, so a class landed through
    # skip.py never gets the ratchet item its landing earns; attempt.py:966 reads the same list
    # for "is this class moving", so a landed class could read as stuck. attempt.py:1029 appends
    # the outcome here; skip.py did not. One line, the same rule.
    e.setdefault('outcomes', []).append(outcome)
    # A LANDED ATTEMPT DOES NOT PARK THE ROW IT LANDED ON.
    #
    # The skip rule's own sentence (this file's docstring): "a row that is not fixed after its
    # limit is SKIPPED". OWNERSHIP.md puts it the same way: "A row closes two ways only: an
    # attempt that lands, or attempts that prove it cannot." Neither describes what this function
    # did with a KEPT attempt.
    #
    # Measured 28 Dec 2026, 20:34 IST: the previous run landed hoist v6 on `04_chars_missing`
    # (`skip.py --attempt 04_chars_missing --kept`, outcome kept, 13 documents moved, 5 Google
    # checks gained) and this branch, two lines below, set `state: "skipped"` and left the old
    # `why` ("reached 3 attempts without closing") on the row - because the lifetime tally is 9
    # against a limit of 3 and the branch reads only the tally, never the outcome. 24 minutes
    # later `classpick.py` read that ledger and printed:
    #
    #     ceiling, skipped classes stay skipped: 32 of 244   (goal 243)
    #     documents held back by a skipped class: 212   (04_chars_missing 61)
    #     NO CLASS classpick CAN HAND OUT REACHES 243
    #
    # i.e. the pipeline parked the one class that had just landed a change, cut its own ceiling
    # from 38 to 32, and told the next run the only work left was to reopen a skipped class -
    # which was the class that had just moved. A ledger that calls a landed attempt "reached its
    # limit without closing" is a ledger that lies about the tree, which is the defect class this
    # file has already had to fix twice (the outcome not written to `outcomes`, the reason cut at
    # 200 chars).
    #
    # So a kept attempt leaves the row OPEN. The tally is NOT reset and the next non-kept attempt
    # at the limit parks the row exactly as before - this lifts one park, it does not grant a
    # fresh budget to a class that is only churning.
    _kept_now = (outcome == 'kept')
    _lim = limit_for(key)
    # A PAGE-COUNT ROW IS NEVER PARKED WHILE A REFUSAL STANDS.
    #
    # OWNERSHIP 4.1 makes `[page-count]` the only row a run may take while either refusal count is
    # above zero. A skip rule that parks that row leaves the run with no legal work at all, and the
    # pipeline stops without anything being broken. The attempt limit still bounds how many angles a
    # run records - it just cannot close a queue item the hard rule has made mandatory. Measured
    # 15 Dec: two measured arms were recorded and the row went SKIPPED both times with 15 Google and
    # 6 LibreOffice refusals standing.
    _kind = key.split(':', 1)[0] if ':' in key else key
    _mandatory = (_kind in ('page-count', 'page-count-lo', '00_page_count')
                  and count_refusals())
    _total = attempts_for(d, key)
    # THE LIMIT COUNTS A STREAK OF FAILED ATTEMPTS, NOT A LIFETIME TALLY.
    #
    # Measured 30 Dec 2026, 04:40 IST: `18_displacement` was SKIPPED at its 10-attempt limit on
    # 29 Dec 23:33 - two minutes after attempt 65 LANDED two clean documents (Google clean 36 ->
    # 38) - because `attempts` is the lifetime tally, 64, and `_total >= _lim` reads it as "this
    # row has had ten tries and closed nothing". It had had 64 tries over five weeks and had
    # closed a document in each of its last two. classpick.py then printed
    #
    #     ceiling, skipped classes stay skipped: 48 of 244   (goal 243)
    #     documents held back by a skipped class: 196
    #     NO CLASS classpick CAN HAND OUT REACHES 243
    #
    # i.e. the skip rule parked the one class that was still landing and told every later run the
    # only work left was to reopen a skipped class - which was this one. This is the same defect
    # the kept-attempt branch above fixed on 28 Dec (a landed attempt must not park its own row);
    # that fix holds the row open for exactly one attempt, and the next non-kept attempt at the
    # lifetime limit parks it again.
    #
    # A budget is about "is this row churning NOW", so the number that decides it is the run of
    # attempts since the row last landed (or since it was last reset), not the tally that reaches
    # back over every angle already spent. A row that has never landed keeps the old arithmetic:
    # its streak IS its tally. A row that just landed starts its streak at zero and is parked
    # again after `limit` consecutive failed attempts, exactly as before.
    _streak = attempts_since_kept(d, key)
    if _streak >= _lim and not _mandatory and not _kept_now:
        e['state'] = 'skipped'
        e.setdefault('why', 'reached %d attempts without closing' % _lim)
        print("  %s: attempt %d/%d (streak %d since last landing) - NOW SKIPPED. Move to the next row."
              % (key, _total, _lim, _streak))
    else:
        e['state'] = 'open'
        print("  %s: attempt %d/%d (streak %d)%s" % (key, _total, _lim, _streak,
              " - held open: a page-count row is the only work while a refusal stands" if _mandatory else
              (" - held open: this attempt LANDED (kept); the tally is unchanged, and the next "
               "non-kept attempt at the limit parks the row" if _kept_now else "")))
    save(d)
    return 0


def cmd_skip(d, key, why):
    e = d.setdefault(key, {'attempts': 0})
    e['state'] = 'skipped'
    e['why'] = why
    e['skipped_at'] = now()
    save(d)
    print("  %s SKIPPED: %s" % (key, why))
    return 0


def cmd_reset(d, key):
    # A RESET RE-OPENS A CLASS. IT DOES NOT ERASE ITS HISTORY.
    #
    # Measured 14 Dec: `--reset` set `attempts` to 0 and dropped `why`, so 45 recorded attempts on
    # 00_page_count read as 0 afterwards. Two things went wrong with that.
    #
    #   1. The count is EVIDENCE. `attempt.py` parks a class at MAX_ATTEMPTS and the brief's whole
    #      "N attempts, each a different approach" rule is about that number; zeroing it makes a
    #      class that has been tried 45 times look untouched, which is the opposite of what the next
    #      run needs to know. `OWNERSHIP.md` forbids rewriting history to look better, and a reset
    #      that clears a count does exactly that by accident.
    #   2. The count is what the SKIP is keyed on, and it is also what the next run reads to decide
    #      whether another attempt is worth a slot. A reset should lift the skip, not the tally.
    #
    # So the attempt tally and the history are preserved; only the skip state is cleared. The reason
    # the class was skipped is kept too, because "it reached the limit once" is information, and it
    # is replaced by the caller's own note when there is one.
    e = d.setdefault(key, {})
    kept = e.get('attempts') or 0
    was = e.get('why')
    e['state'] = 'open'
    e['reset_at'] = now()
    if was:
        e['why'] = ('re-opened %s; the skip state was lifted, the attempt tally was NOT cleared. '
                    'It had been skipped because: %s' % (now(), was))
    save(d)
    print("  %s reset - state open, %d attempt(s) kept/%d (a reset lifts the skip, not the tally)"
          % (key, kept, limit_for(key)))
    return 0


def main(argv):
    d = load()
    if len(argv) < 2:
        print("usage: skip.py --status | --attempt <id> [--kept] \"why\" | --skip <id> \"why\" | --reset <id>")
        return 2
    c = argv[1]
    if c == '--status':
        return cmd_status(d)
    if c == '--attempt' and len(argv) >= 3:
        # --kept anywhere on the line marks a LANDED attempt; without it the record stays
        # 'reverted', which is what every refuted attempt is.
        _kept = '--kept' in argv
        _rest = [a for a in argv[3:] if a != '--kept']
        # AN ATTEMPT'S PER-DOCUMENT RESULT IS PART OF THE ATTEMPT, AND THE LEDGER KEPT ONLY A COUNT.
        #
        # Measured 01 Jan 2027, by a sub-agent asked to find a scope predicate for the exact-line-box
        # pass: attempt 118's record says "13 documents GAIN a check, 8 LOSE one" and NAMES five of
        # the eight - the other three are nowhere in the repository, and the thirteen gainers are
        # nowhere at all. `benchmarks/gverify/<stem>.json` is the HEAD store, so the arm's verdicts
        # are gone the moment the arm is reverted. The sub-agent had to score against attempt 117's
        # 18-name list instead and report its gainer count as an UPPER BOUND - a run that has to
        # guess the population of the arm it is reading cannot falsify it.
        #
        # So: `--gained a,b,c` and `--lost x,y` record the two lists on the history line, where the
        # count already lives. Optional, so every existing caller is byte-identical.
        _lists = {}
        _clean = []
        _i = 0
        while _i < len(_rest):
            if _rest[_i] in ('--gained', '--lost') and _i + 1 < len(_rest):
                _lists[_rest[_i][2:]] = [s.strip() for s in _rest[_i + 1].split(',') if s.strip()]
                _i += 2
                continue
            _clean.append(_rest[_i])
            _i += 1
        _rest = _clean
        _why = _rest[0] if _rest else ''
        # A FLAG IN THE REASON SLOT IS NOT A REASON, AND IT IS RECORDED AS THE WHOLE ATTEMPT.
        #
        # The reason is positional: `skip.py --attempt <id> [--kept] "why"`. This file has no
        # --outcome flag, so `skip.py --attempt defect-group-big:gate --outcome reverted "..."`
        # takes '--outcome' as the reason and 'reverted' is silently ignored. Measured 27 Dec
        # 2026: the gate row's attempt 9/10 was recorded with the whole reason `--outcome`, and
        # two such entries on 25 Dec took the same row 8 -> 10 and parked it at its limit
        # (repaired by hand at 21:06 the same day). Refuse the flag instead of recording it.
        if _why.startswith('-'):
            print("  refused: %r is a flag, not a reason - the reason is POSITIONAL:" % _why)
            print("           skip.py --attempt <id> [--kept] \"what was changed, what it measured\"")
            return 2
        return cmd_attempt(d, argv[2], _why,
                           'kept' if _kept else 'reverted', **_lists)
    if c == '--skip' and len(argv) >= 4:
        return cmd_skip(d, argv[2], argv[3])
    if c == '--reset' and len(argv) >= 3:
        return cmd_reset(d, argv[2])
    print("usage: skip.py --status | --attempt <id> [--kept] \"why\" | --skip <id> \"why\" | --reset <id>")
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv))
