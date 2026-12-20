# PENDING COULD NOT SEE 235 OF THE 244 VERDICTS - AND THAT IS WHY THE LIST NEVER CLOSED

**20 Dec 2026, fixer run, agent Onyx-Node. Measured, committed, and proved both ways.**

## The symptom, as the tools printed it

Two tools, one store, opposite answers - in the same run, minutes apart:

    python3 tools/p2w-bench/gverify.py --report
      243 verified | 21 pass every check offered | 222 fail at least one | 0 refused
      current against the engine in the tree (52aee07e3fb0f26f): google 243 of 243
      of those, carrying the engine stamp itself: google 8 of 243
        (the rest are current because their word/document.xml is the hash this build emits)

    python3 tools/p2w-bench/pending.py
      PENDING (137)
        of these: 0 closeable by a patch (scored, failing a check),
                  0 blocked on a Google measurement, 137 with no verdict

`gverify` said every document in the store had a verdict true of this build. `pending` said not
one row had a verdict it could act on. Both were reading `benchmarks/gverify/*.json`.

## The cause, counted

    store rows: 244
    engines in the store: [('a252139c6eb989ca', 236), ('52aee07e3fb0f26f', 8)]

`gverify._record_current` accepts a record two ways: the record's engine is the tree's engine, **or**
the record's `docxml` is the hash of the `word/document.xml` this build emits. The second way is a
byte proof - the same `.docx`, so the same render, so the same verdict - and it is what makes 235 of
the 236 older rows current. `pending.py` asked a third question, three times, in one file:

* the `open` catch-all compared the record's `engine` **string** with the tree's engine hash;
* the summary under the header compared it again, the same way;
* the regression rows did not ask at all, so a verdict from **any** engine counted.

A string compare can see 8 of the 244 records. That is the whole defect.

## The cost

`open` catch-all: a document that Google fails was dropped from the list whenever its LibreOffice
`share5` was at or below 1.0 - the branch that ran when `pending` believed Google had never seen it.
So **47 documents that Google fails were in no row at all**, and no run would ever have picked them
up. That is the failure the user named: "fixing used to happen on every document and it has to keep
happening on every document".

## The fix

One currency rule, in one place, taken from the tool that owns it: `pending._verdict_current(name,
rec)` delegates to `gverify._record_current`, with the same engine-string fallback `gverify` itself
takes when the pod has no bytes to hash. It is used by the `open` catch-all, by the summary counts,
and (for correctness, no behaviour change today) by the regression branch.

It loosens nothing. It reads **more** evidence, and a row leaves the list only when the verdict says
the document is clean.

## Measured, before and after

| | before | after |
|---|---:|---:|
| PENDING | 137 | **184** |
| closeable by a patch (scored, failing a check) | 0 | **159** |
| blocked on a Google measurement | 0 | 0 |
| with no verdict | 137 | **25** |
| regression rows (counted separately) | 100 | 100 |
| closed by a measurement (regression-proxy) | 55 | 55 |

The total went **up**, and that is the point: the 47 are documents Google fails that the list could
not see. The closeable count going 0 -> 159 is the number that changes what a run does - it is the
first time since the store moved engine that `pending.py` has been able to name a row a patch can
actually close.

## Proved both ways

* Every one of the 74 `open` rows now on the list was spot-checked against the store: the record's
  `docxml` equals `gverify._docxml_sha(name)` on this build, and the record carries a real `failed`
  list. Prakashan_Print_Fidelity_Handbook 28/47 failing 19, one-page-rotated-180-degrees 42/47
  failing 5, table-inside-two-column-page 45/47 failing 2.
* `python3 tools/p2w-bench/regress.py --check` -> **PASS** on the full corpus, debt ratchet unchanged
  at 170, no document worse in either format. A tools-only change cannot move a document, and this
  one did not.
* The regression branch's currency test is a no-op today: adding it changed nothing (184 / 159 / 25
  identical). It is kept because the rule must be one rule.

## What would overturn this

If `_docxml_sha` ever returns a hash for a `.docx` this build does **not** emit - a stale
`/scratch/work/p2w/out` - then every "current" verdict is a lie of exactly the kind OWNERSHIP 4b
describes. The guard is `measure_gate.py`: it printed `engine docx 52aee07e3fb0f26f, tree
52aee07e3fb0f26f - READY - every document measured`, so the build on this pod is this tree's build.
A run that finds `engine docx != tree` must not trust this fix's numbers; it must re-measure.
