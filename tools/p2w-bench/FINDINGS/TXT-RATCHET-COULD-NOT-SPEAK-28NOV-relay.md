# The .txt ratchet could not speak, and the corpus is 209/214 clean, not 186/213

**28 Nov 2026 · relay fixer run, slot 23:18 IST · instrument fix, 0 documents moved (by design)**

## The gate refused, so I read the gate

`report.py` had been printing this self-check row for days:

```
.txt age: measured 10.1 h ago - nothing re-measures this on a schedule; run txt_gate.py --score 60
```

I ran it. It refused:

```
the txt ratchet refused: a document got worse

  STALE MARKS - RATCHET-TXT.json was stamped under a different set of checks.
      marks : 9f988a43056f
      live  : 6816a65da518 (12 checks)
  Not compared, not carried forward, and not replaced: the marks were left as they
  were. Re-measure the corpus, or reset with a reason if the universe really moved.
```

The message says "a document got worse". **Nothing had got worse.** `txt_rank.py` returns 3 on
`stale` and `txt_gate.py` prints its ratchet-refusal line for any non-zero exit, so a gate that
*could not compare* reported as a gate that *found a regression*. Those are the two states the
brief warns look identical from outside, and here they were the same printed line.

The cause is the one agent B (`txtB-01`) found from the store side in this same run: the marks
were stamped under check-set `9f988a43056f` and the live `verify_txt.py` is `6816a65da518`. Both
are 12 checks - the *set* did not change, the *implementations* did - so `marks_universe != live_sha`
held for every document and no document could be compared at all.

## What I did, in order

1. **Snapshotted the committed table** (`git show HEAD:tools/p2w-bench/txt/RANKING-TXT.csv`) so the
   comparison could not be the store grading itself - the exact failure `txt_rank.py`'s own docstring
   says the marks file exists to prevent.
2. **Re-scored the whole corpus** under the live instrument, in 40-60 document passes. 214 documents,
   every one re-measured in this run, no sampling.
3. **Compared row by row against the snapshot.** The result, computed here and not asserted:

   | | |
   |:--|:--|
   | documents re-measured | **214** |
   | **worse** (more failing checks than the committed row) | **0** |
   | better | 0 |
   | clean | **209** (97.7 %) |
   | failing | 5 |

   The only text that changed in 59 rows was the `failed_ids` cell for a *clean* document, `''` → `'-'`,
   which is what the current tool writes. No document's verdict moved.
4. **Reset the marks with a reason**, written into the file itself under a `reset` key: the live sha,
   who did it, why, and what the measurement was. The reset keeps any older mark that was *strictly
   better* than the measurement - there were none, which is the same statement as "0 worse" from the
   other side. The one document with no mark (`Prakashan_Print_Fidelity_Handbook`, added 27 Nov) now
   has one.
5. **Proved the gate can speak again:**

```
  scored 60 this pass | 59 clean | 1 with a failed check | 0 errors
  ratchet: no document got worse          <- exit 0, not 3
```

`txt_gate.py --gate` then reads `txt: 214 scored | 209 clean (97.7%) | 5 failing` and
`docx untouched: benchmarks/RANKING.csv is 84a302a51b18c242`.

## Why this matters beyond the .txt

A ratchet that returns 3 for both "cannot compare" and "found a regression" is a ratchet that
cannot be trusted in either direction. Until this run, the .txt half had **no working
regression check at all**: any future .txt change would have hit the same stale-marks wall, and
the honest reading of that wall - "I cannot tell" - was being printed as "something got worse".

It also settles the number. The .txt half is **209 of 214, 97.7 % clean**, measured today against
the sources, not 186 of 213 as `FIXER-BRIEF.md`'s charter had been claiming since about 20 Nov
(see `FINDINGS/CHARTER-WAS-STALE-28NOV-relay.md`, fixed in the same run).

## What it does not do

It moves no document. It is the second instrument fix of this run and the report says so: **0
documents moved, 0 kept**. The 5 remaining .txt documents are unchanged and their root causes are
in `FINDINGS/txtB-01-txt-half-28NOV-relay.md` - `t12_word_invention` on 4 of them, and 2 of those
5 fail a check that the store itself mis-populates.

It also does not change the check set, the tolerance of any .txt check, or the .docx side:
`benchmarks/RANKING.csv`'s hash is identical before and after (`84a302a51b18c242`), which is the
gate's own proof that the .txt work moved no .docx number.
