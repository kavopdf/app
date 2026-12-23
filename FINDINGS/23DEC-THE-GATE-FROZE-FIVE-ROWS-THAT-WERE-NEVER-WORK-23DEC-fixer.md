# The gate froze five rows that were never work, and could never clear them

**23 Dec 2026 · fixer slot 09:59 IST · `tools/p2w-bench/snapshot.py` · Stage D**

## The defect

`classpick.py` — the gate that decides whether Stage C may start — refused with

    refused: PENDING FIRST: 28 frozen row(s) carry no attempt record:
             agent:pendB-01, agent:regrA-01, agent:stagA-01

Five of those 28 were not work and never had been. The snapshot was taken on 07 Dec from
`pending.py`'s live queue, and that queue carries more than documents and defect classes: it also
carried **subagent assignment rows**, keyed `agent:<id>` from `HANDOFF.json`, and one row whose key
was a prose title, `measure:the docx table`.

    GATE-SNAPSHOT.json ids, the five:
      agent:pendB-01        agent:stagA-01     measure:the docx table
      agent:regrA-01        agent:stagA-02

A subagent's name is not a document and not a defect. There is no patch to land on it, no
measurement to take of it, and no skip limit that its kind earns — `agent` and `measure` are not
kinds `pending.py` can even emit today, which is why none of the five is in the live queue. The gate
therefore owed five rows that nothing could ever decide, and it printed them as work for every run
since 07 Dec.

## The fix, and the direction it fails in

`snapshot.py` now splits the frozen ids into **work** and **non-work** with positive evidence, and
returns both. An id is non-work only when all three hold:

* its `who` is not a corpus document (`benchmarks/RANKING.csv`, the published 244), **and**
* its kind is not a findings-group kind, **and**
* `findings-group.py` does not know `who` as a group key.

If the document list or the group list cannot be read, **every id stays work** — a reader that cannot
tell must not accuse a real row of being nothing, so this guard fails in the same direction as every
other one in the file: the gate stays shut. The non-work ids are returned in their own field
(`nonwork_ids`) and printed by `snapshot.py` under the sentence *"not work, and never was - listed so
the gate can say it out loud"*. Nothing is dropped in silence.

## Measured, before and after

    before:  frozen 68 | open 24 | undecided 28 | deferred 135
    after:   frozen 68 | open 24 | undecided 22 | deferred 130

    snapshot.py now prints:
      not work, and never was - listed so the gate can say it out loud:
        agent:pendB-01   (not a corpus document and not a finding group)
        agent:regrA-01   ...
        agent:stagA-01   ...
        agent:stagA-02   ...
        measure:the docx table   (not a corpus document and not a finding group)

The `deferred` count falls 135 → 130 for an unrelated and correct reason: the five .txt rows for
`eq-matrix-05`, `script-bengali-02`, `script-kannada-05`, `script-malayalam-06` and `script-tamil-01`
left the live queue when `RANKING-TXT.csv` was re-measured in the same run (see
`23DEC-THE-TXT-STORE-WAS-FIVE-DOCUMENTS-BEHIND-THE-ENGINE-23DEC-fixer.md`).

`classpick.py` now answers `PENDING FIRST: 22 frozen row(s) carry no attempt record`, naming the
defect groups, which is the truth.

## Pinned by a test

`tools/p2w-bench/test_snapshot_nonwork.py` — 17 cases: a document id is work whatever its kind; a
group id is work; the five subagent/prose ids are named and not dropped; work + non-work is exactly
the frozen list; and an unreadable document or group list accuses nobody.

    python3 tools/p2w-bench/test_snapshot_nonwork.py     RESULT: 0 failure(s)

## What this does NOT close

The other 22 undecided rows are real: 20 defect groups, `page-count:60_page_border`,
`regression:332_bom_on_drawing`, `regression:333_datasheet_spec_tables`. They need decided attempts,
one at a time, exactly as before. This fix only stopped the gate counting names that were never work.
