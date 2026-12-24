"""Freeze the queue that blocks the gate, so the queue cannot outrun the work.

THE PROBLEM THIS SOLVES.

Measured 07 Dec: the pending list was 64 at 15:00 and 68 at 17:30 without a single row being
closed. Every subagent that committed a finding added a row; every new finding added a row. The
gate reads `len(pending)` and refuses new work until that number is zero, so a list that grows as
fast as it is worked never reaches zero and the gate never opens. The fixer is then correct to keep
working the list, and the list is the reason it never gets to the corpus.

The rule the user asked for, in their words: "agar pending list me aur kaam add hote rahenge toh
pending kaam kabhi khatam hee nhi hoga ... sirf abhi ke jo pending kaam hai unke poora hote hee gate
open ho jaaye ... baaki jo pending list me add honge unko baad me kiya jaayega".

WHAT A SNAPSHOT IS, AND WHAT IT IS NOT.

It is NOT an amnesty. Every id in the snapshot is still owed, and the gate counts it. It is a
WATERMARK: the gate counts the rows that existed when the snapshot was taken, and nothing newer.
A row added after the snapshot does not block, and it does not vanish - it sits in pending.py, it
is printed, and the fixer picks it up once the snapshot is clear or in the spare time of a run.

WHY THE WATERMARK IS BY ID AND NOT BY COUNT.

A count would be satisfied by closing one row and adding another - the gate would open while the
same work was still owed. Ids cannot be traded that way: `regression:very-long-single-column-table`
either closed or it did not.

WHAT CLOSES A SNAPSHOT ROW.

The same two things that close any row: an attempt that lands, or attempts that prove it cannot
(skip.py's limit). A row that is annotated `blocked_by_skip` also counts as closed - its class is
exhausted, so there is nothing left to try on it until someone unskips the class.

RE-TAKING IS DELIBERATE, NOT AUTOMATIC.

If the snapshot were re-taken on every run, the watermark would move forward with the list and the
gate would never open - the same disease. It is re-taken only when it is clear, by a person or by a
run that has finished the old one and wants the next batch.
"""
import json
import os
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SNAP = os.path.join(HERE, "GATE-SNAPSHOT.json")


def _pending_payload():
    """The whole queue payload from pending.py --json, or {} when it cannot be read.

    THE PROXY NAMES LIVE IN THIS PAYLOAD AND NOWHERE ELSE. `pending` is the work list; `proxy_docs`
    names the documents whose row is a `regression-proxy` - a kind that takes zero attempts by the
    ledger's own rule. status() needs both, so it reads the payload once rather than shelling out
    twice. An unreadable queue returns {}, which makes every caller fall back to "cannot tell" and
    leaves the gate shut, the same direction every other guard in this file fails.
    """
    import subprocess
    import sys
    try:
        r = subprocess.run([sys.executable, os.path.join(HERE, "pending.py"), "--json"],
                           capture_output=True, text=True, timeout=180)
        d = json.loads(r.stdout or "{}")
        return d if isinstance(d, dict) else {}
    except Exception:
        return {}


def _pending_rows():
    """The queue as pending.py sees it right now. [] when the queue cannot be read."""
    return (_pending_payload().get("pending") or [])


def row_id(r):
    """The id a row is keyed by, in the same shape pending.py prints."""
    return "%s:%s" % (r.get("kind"), r.get("who"))


def load():
    try:
        with open(SNAP, encoding="utf-8") as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except Exception:
        return {}


def save(d):
    try:
        tmp = SNAP + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(d, f, indent=1, sort_keys=True)
        os.replace(tmp, SNAP)
    except Exception:
        pass


def take(reason=""):
    """Freeze the current queue. Returns the snapshot dict."""
    rows = _pending_rows()
    ids = sorted(row_id(r) for r in rows)
    d = {
        "taken_at": time.strftime("%Y-%m-%d %H:%M", time.gmtime(time.time() + 19800)),
        "taken_ts": time.time(),
        "reason": reason,
        "ids": ids,
        "frozen": len(ids),
    }
    save(d)
    return d



def _undecided_rows(frozen, decided_by_measurement=()):
    """Frozen ids that carry NO attempt record at all - the rows nobody worked.

    WHY THIS EXISTS. A frozen id closes when it leaves the live queue. Measured 23 Dec: all 68 frozen
    rows were gone from the queue and this file said CLEAR, while 28 of them had no entry in
    ATTEMPTS.json under any name - no attempt, no skip, no measurement, nothing. They did not close;
    they stopped being listed. A gate that cannot tell "closed" from "vanished" opens on work that was
    never done, and that is what it did.

    The snapshot's own docstring already said what closes a row: an attempt that lands, or attempts
    that prove it cannot. This function is that sentence, enforced: a row with zero attempts is not
    closed whatever the queue says, and the gate stays shut until every frozen id has a decided
    attempt - a fix, or the skip its kind's limit earns.

    Matching is by the trailing name, because a frozen id is `kind:who` while the ledger is keyed by
    the problem name alone (`00_page_count`) or by `kind:who`. A row is undecided only when neither
    form exists, so a real record can never be missed by a naming difference.

    AND A ROW THAT CANNOT HAVE AN ATTEMPT IS NOT A ROW THAT NEVER GOT ONE.

    `decided_by_measurement` carries the documents the live queue currently holds as
    `regression-proxy` rows. That kind takes ZERO attempts by the ledger's own rule - skip.py's
    LIMITS says so in as many words, "re-measurement is not an attempt" - and pending.py builds it
    for a document whose Google verdict lost no check since the rung, with the row's own `why`
    reading "the row is closed by that comparison, not by a revert". Demanding an attempt record
    from such a row is demanding something its kind can never produce, so the gate would count it
    undecided for ever.

    Measured 23 Dec: `page-count:60_page_border`, `regression:332_bom_on_drawing` and
    `regression:333_datasheet_spec_tables` were exactly this case - each had a CURRENT Google
    verdict on the engine in the tree, each had lost no check against the pre-rung verdict, so each
    was a proxy row - and all three were counted "carrying no attempt record". This loosens nothing:
    a row still has to show either an attempt, or the live evidence that its work is a measurement
    the pipeline has already made. A document absent from both is still undecided.
    """
    _decided = {str(_n) for _n in (decided_by_measurement or ()) if _n}
    # THE EXCUSE IS ONLY AS WIDE AS THE EVIDENCE THAT CARRIES IT.
    #
    # A proxy row is built from a GOOGLE verdict: `failed` is a list and `total` is above zero.
    # `_google_store()` throws a `page_count_refused` record away precisely because it carries no
    # such list, so a document that IS a proxy row cannot be refused by Google - which makes the
    # Google proxy real evidence for a `page-count` row and for a `regression`/`open` row.
    #
    # It is NOT evidence for a kind Google cannot see. `page-count-lo` is built for "a document
    # LibreOffice refuses while Google renders it correctly" (pending.py's own words), so its whole
    # defect is invisible in the Google store; `txt` and `regression-txt` are a separate product with
    # a separate store and baseline, and pending.py says why that separation exists - "one number
    # covering both lets either hide behind the other". Excusing those on Google evidence is exactly
    # the hide it forbids. A reviewer caught this on 23 Dec before it could ship as a rule.
    _PROXY_CAN_SPEAK_FOR = ("page-count", "regression", "open")
    try:
        with open(os.path.join(HERE, "ATTEMPTS.json"), encoding="utf-8") as f:
            att = json.load(f)
    except Exception:
        return []          # no ledger to read: say nothing rather than accuse every row
    if not isinstance(att, dict):
        return []
    names = {}
    for k, v in att.items():
        if not isinstance(v, dict):
            continue
        if (v.get("attempts") or 0) > 0:
            names[k] = True
            names[k.split(":", 1)[-1]] = True
    out = []
    for i in frozen:
        if i in names or i.split(":", 1)[-1] in names:
            continue
        if (i.split(":", 1)[0] in _PROXY_CAN_SPEAK_FOR
                and i.split(":", 1)[-1] in _decided):
            continue          # a proxy row of a kind Google can see: lost no check, still nothing new
        out.append(i)
    return sorted(out)


# A FROZEN ID IS NOT AUTOMATICALLY A PIECE OF WORK.
#
# The snapshot was taken from `pending.py`'s live queue on 07 Dec. That queue carries more than
# documents and defect classes: it also carried SUBAGENT ASSIGNMENT rows, keyed `agent:<id>` from
# HANDOFF.json, and at least one row whose key was a prose title (`measure:the docx table`).
# Measured 23 Dec: four `agent:` ids and that one prose id sat in the 68 frozen rows, they are not in
# the live queue, and nothing can ever decide them - a subagent's name is not a document and not a
# defect, so there is no patch, no measurement and no skip limit that closes it. The gate then read
# `28 frozen row(s) carry no attempt record` for ever and Stage C could not open on a queue that was
# 5/28 empty by construction.
#
# THE RULE IS POSITIVE EVIDENCE, AND IT FAILS CLOSED. An id is NOT work only when all three hold:
#   * its `who` is not a corpus document (benchmarks/RANKING.csv, the published 244), AND
#   * its kind is not a findings-group kind, AND
#   * findings-group.py does not know `who` as a group key.
# If the document list or the group list cannot be read, every id stays WORK - a reader that cannot
# tell must not accuse a real row of being nothing, so the failure mode is "keep the gate shut", the
# same direction every other guard in this file fails.
_NONWORK_CACHE = {}


def _corpus_docs():
    """The 244 published document names, or None when the table cannot be read."""
    import csv
    path = os.path.join(os.path.dirname(os.path.dirname(HERE)), "benchmarks", "RANKING.csv")
    try:
        with open(path, encoding="utf-8") as f:
            return {r["document"] for r in csv.DictReader(f) if r.get("document")}
    except Exception:
        return None


def _group_keys():
    """The finding-group keys findings-group.py knows, or None when it cannot be loaded."""
    try:
        import importlib.util as _ilu
        spec = _ilu.spec_from_file_location("findings_group",
                                           os.path.join(HERE, "findings-group.py"))
        mod = _ilu.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return set(mod.build().keys())
    except Exception:
        return None


def _is_work(frozen_id, docs, groups):
    """False only with positive evidence that the id was never a piece of work."""
    if docs is None or groups is None:
        return True
    kind, _, who = frozen_id.partition(":")
    if who in docs:
        return True
    if kind.startswith("defect-group") or kind in ("class", "topic"):
        return True
    if who in groups:
        return True
    return False


def _split_nonwork(frozen):
    """(work_ids, nonwork_ids) - nonwork is listed, never silently dropped."""
    docs, groups = _corpus_docs(), _group_keys()
    work, nonwork = [], []
    for i in frozen:
        (work if _is_work(i, docs, groups) else nonwork).append(i)
    return work, nonwork


def status():
    """What the gate should count, and what it should not.

    Returns {available, frozen, open_ids, open, deferred, deferred_ids}. `available` is False when
    no snapshot exists - and that is NOT the same as "nothing owed". With no snapshot the caller
    must fall back to the live queue, because a missing watermark is not a finished queue.
    """
    d = load()
    if not d or "ids" not in d:
        return {"available": False}
    frozen = list(d.get("ids") or [])
    payload = _pending_payload()
    rows = payload.get("pending") or []
    _proxy_docs = payload.get("proxy_docs") or []
    live = {row_id(r): r for r in rows}
    # A FROZEN ROW WHOSE DOCUMENT IS STILL IN THE QUEUE UNDER ANOTHER KIND IS THE SAME ROW.
    #
    # A row no longer in the live queue was treated as CLOSED - landed, skipped, or annotated.
    # Right when the work is gone, wrong when it was RE-KEYED: when the page-count defect swallowed
    # a document its row changed from regression:<doc> to page-count:<doc>, and the gate counted it
    # finished while the document sat open under the new id. Measured 08 Dec: 13 of the 68 frozen ids
    # were not in the live queue, 8 were the same document re-keyed, and the gate reported 55 open
    # when 63 were - so those 8 were outside the gate and outside the fixer's reach at once.
    #
    # Match on the document, not only on the whole id: a frozen id whose `who` is still queued
    # resolves to that live id and counts as open; only a document gone from the queue is closed.
    _by_who = {}
    for _i in live:
        _by_who.setdefault(_i.split(":", 1)[1], []).append(_i)
    open_ids, _rekeyed, _closed = [], [], []
    # NOTHING IS DROPPED BEFORE THE WORK LIST IS BUILT, SO THE SPLIT CANNOT HIDE A ROW: the non-work
    # ids are returned in their own field and printed by main() below.
    _work, _nonwork = _split_nonwork(frozen)
    _undecided = [i for i in _undecided_rows(frozen, _proxy_docs) if i in set(_work)]
    for i in frozen:
        if i not in set(_work):
            continue          # not a document and not a defect class: nothing to work, nothing owed
        if i in live:
            open_ids.append(i)
            continue
        _cand = _by_who.get(i.split(":", 1)[1]) or []
        if _cand:
            open_ids.append(_cand[0])
            _rekeyed.append((i, _cand[0]))
        else:
            _closed.append(i)
    deferred = [i for i in live if i not in set(open_ids)]
    return {
        "available": True,
        "frozen": len(frozen),
        "open_ids": open_ids,
        "open": len(open_ids),
        "deferred": len(deferred),
        "deferred_ids": deferred,
        "taken_at": d.get("taken_at"),
        "rekeyed": _rekeyed,
        "closed_ids": _closed,
        "undecided_ids": _undecided,
        "undecided": len(_undecided),
        # A ROW THAT WAS NEVER WORK IS NOT A ROW THAT WAS SKIPPED, AND THE DIFFERENCE IS THE REASON
        # IT IS PRINTED: these ids are named in the report so that "the gate is clear" can never
        # mean "some rows were quietly forgotten".
        "nonwork_ids": _nonwork,
        "nonwork": len(_nonwork),
        # THE REASON LIVES WITH THE DATA THAT PRODUCES IT, NOT IN THE CONSUMER.
        #
        # 23 Dec: classpick.py was given a hard-coded sentence naming the frozen rows, and a
        # hard-coded sentence goes stale the moment the state changes - the same disease as a number
        # written into a prompt. So the verdict is composed here, from the fields themselves, and a
        # reader that wants to say why says whatever this returns. No sentence is copied anywhere.
        "verdict": ("CLEAR" if not _undecided and not open_ids
                    else "NOT CLEAR: %d undecided, %d open" % (len(_undecided), len(open_ids))),
        "reason": ("nothing owed by the snapshot" if not _undecided and not open_ids else
                   ("%d frozen row(s) carry no attempt record" % len(_undecided) if _undecided
                    else "%d frozen row(s) still open" % len(open_ids))),
    }


def main(argv):
    if "--take" in argv:
        reason = ""
        if "--reason" in argv:
            try:
                reason = argv[argv.index("--reason") + 1]
            except Exception:
                reason = ""
        d = take(reason)
        print("snapshot taken: %d row(s) frozen at %s" % (d["frozen"], d["taken_at"]))
        print("the gate now counts these %d and nothing newer" % d["frozen"])
        return 0
    if "--clear" in argv:
        save({})
        print("snapshot cleared - the gate falls back to the live queue")
        return 0
    s = status()
    if not s.get("available"):
        print("no snapshot - the gate counts the live queue")
        return 0
    print("snapshot taken %s: %d frozen, %d still open, %d deferred (added since)"
          % (s.get("taken_at"), s["frozen"], s["open"], s["deferred"]))
    if s.get("nonwork_ids"):
        print("not work, and never was - listed so the gate can say it out loud:")
        for i in s["nonwork_ids"]:
            print("    %s   (not a corpus document and not a finding group)" % i)
    if s["open_ids"]:
        print("still owed by the snapshot:")
        for i in s["open_ids"][:12]:
            print("    %s" % i)
        if len(s["open_ids"]) > 12:
            print("    ... and %d more" % (len(s["open_ids"]) - 12))
    if s.get("undecided_ids"):
        # A ROW THAT VANISHED IS NOT A ROW THAT CLOSED.
        #
        # Measured 23 Dec: open was 0 and this branch printed CLEAR, while 31 of the 68 frozen ids had
        # no attempt record under any name - no fix, no skip, no measurement. They left the live queue
        # without being worked. The gate must not open on that: the user's rule is that every frozen
        # row gets a decided attempt first, a fix or the skip its kind's limit earns, and only then
        # does Stage C start.
        print("the snapshot is NOT clear - %d frozen row(s) carry no attempt record at all."
              % len(s["undecided_ids"]))
        print("these did not close, they stopped being listed. Work them, or let their kind's limit")
        print("skip them, before any new class is taken:")
        for i in s["undecided_ids"][:12]:
            print("    %s" % i)
        if len(s["undecided_ids"]) > 12:
            print("    ... and %d more" % (len(s["undecided_ids"]) - 12))
    if not s["open_ids"] and not s.get("undecided_ids"):
        print("the snapshot is CLEAR - the gate is open, new document work may start")
    if s["deferred_ids"]:
        print("added since the snapshot (do not block, pick up when the snapshot clears):")
        for i in s["deferred_ids"][:8]:
            print("    %s" % i)
    return 0


if __name__ == "__main__":
    import sys
    raise SystemExit(main(sys.argv[1:]))
