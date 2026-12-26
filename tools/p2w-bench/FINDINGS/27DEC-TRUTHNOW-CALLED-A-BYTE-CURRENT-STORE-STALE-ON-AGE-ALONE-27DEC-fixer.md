# 27 DEC — truthnow.py called a byte-current store STALE on its age alone; two tools, one store, opposite answers

**Run:** fixer, 27 Dec 01:50 IST slot · **Stage D (pipeline)** · change LANDED
(`tools/p2w-bench/truthnow.py`, measurement tool — no engine file touched, corpus unchanged).

## The disagreement, as printed by the two tools

    python3 tools/p2w-bench/gverify.py --report | head -4
      244 verified | 28 pass every check offered | 216 fail at least one | 0 refused (page count)
      current against the engine in the tree (658d89848a3cca19): google 244 of 244, libreoffice 244 of 244
      CLEAN on google      28 measured on THIS engine + 0 carried from older engines = 28

    python3 tools/p2w-bench/truthnow.py
      TRUTH  clean 28 of 244
      engine 658d89848a3cca19
      measured  499 min ago
      STALE  newest measurement is 499 min old (limit 180)
      Do not quote this as the current count. Measure, then read it again.

Same store (`benchmarks/gverify/*.json`), same tree, same clean count (28 of 244), and two opposite
verdicts about whether the measurement is current. Measured in this pod: `gverify._record_current()`
accepts **244 of 244** Google records; truthnow said the store was stale.

## Which side was right, read from the file

`gverify._record_current(name, d)` is the currency rule the pipeline owns: a record is current when
its `word/document.xml` hash is the hash this build emits, falling back to the engine stamp only
when the bytes cannot be hashed. `pending.py` reads the store through it (its own docstring says so),
`gverify.py --report` reads it through it — and `truthnow.py` did not: it compared
`d["engine"] == engine_now()` and then called the store stale whenever the newest `at` was older
than `STALE_MIN = 180` minutes.

Age cannot answer the question. A store whose every row is byte-current is true of the engine in
the tree however long ago it was taken; a store whose bytes moved is stale the moment they moved,
whatever its age. The age rule made truthnow contradict gverify on a store with 244 of 244 current
records, and the cost is the one OWNERSHIP 4b names: a run that believes it must re-render 244
documents through Google — about a thousand Drive calls — to re-learn what the bytes already prove.

## The change

`tools/p2w-bench/truthnow.py`:

* new `_current(name, j)` — asks `gverify._record_current(name, j)` and returns `None` when the rule
  cannot be asked, so the caller falls back to the engine string (the weaker evidence, never a
  louder answer);
* `derive()` now counts a clean row through that rule instead of the engine string;
* `stale` is `(age_min is None) or bool(other_engine)` — a row that is not a measurement of the
  bytes this tree emits, or no timestamp at all. The age is still printed, in a new `age_note` and
  as a `CURRENT` line, so nothing is hidden.

## Measured before and after, same pod, same store

| | before | after |
|---|---:|---:|
| clean of 244 | 28 | **28** (unchanged) |
| `stale` | True — "newest measurement is 516 min old" | **False** |
| `other_engine` (rows that pass but are not current) | 0 | 0 |
| `--strict` exit | 1 | 0 |

The clean count is identical, so this change moves no number — it stops a number being called
unknown when the bytes say it is known. `gverify._record_current` is now the one implementation of
the currency rule for gverify, pending and truthnow alike.

**What would overturn it:** a Google record that `gverify._record_current` accepts while the .docx
this build emits hashes to a different `word/document.xml`. None was found: 244 of 244 accepted.
