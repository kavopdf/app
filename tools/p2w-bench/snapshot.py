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


def _pending_rows():
    """The queue as pending.py sees it right now. [] when the queue cannot be read."""
    import subprocess
    import sys
    try:
        r = subprocess.run([sys.executable, os.path.join(HERE, "pending.py"), "--json"],
                           capture_output=True, text=True, timeout=180)
        return (json.loads(r.stdout or "{}").get("pending") or [])
    except Exception:
        return []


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



def _undecided_rows(frozen):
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
    """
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
        out.append(i)
    return sorted(out)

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
    rows = _pending_rows()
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
    _undecided = _undecided_rows(frozen)
    for i in frozen:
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
    if s["open_ids"]:
        print("still owed by the snapshot:")
        for i in s["open_ids"][:12]:
            print("    %s" % i)
        if len(s["open_ids"]) > 12:
            print("    ... and %d more" % (len(s["open_ids"]) - 12))
    elif s.get("undecided_ids"):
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
    else:
        print("the snapshot is CLEAR - the gate is open, new document work may start")
    if s["deferred_ids"]:
        print("added since the snapshot (do not block, pick up when the snapshot clears):")
        for i in s["deferred_ids"][:8]:
            print("    %s" % i)
    return 0


if __name__ == "__main__":
    import sys
    raise SystemExit(main(sys.argv[1:]))
