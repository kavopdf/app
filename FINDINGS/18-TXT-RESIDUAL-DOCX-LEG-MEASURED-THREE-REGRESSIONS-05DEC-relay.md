# 18 / TXT-RESIDUAL — the docx leg is now measured, and it is the reason the patch cannot land

**05 Dec 2026, relay slot 21:27–22:57. Outcome: `lead` — a full-corpus measurement, not a landed change.**

## What was asked

`pending.py` item 5/6 and `classpick.py --leverage` both say the same thing: the TXT-RESIDUAL patch
(`FINDINGS/TXT-RESIDUAL-REBASED-05DEC-fixer.patch`) was measured on the `.txt` side and never landed,
because "`regress.py --check` is a corpus-wide claim and needs ~43 min of `score-slice.py`; this slot had
~35 left". Every run since 04 Dec has hit that wall.

This run paid the 43 minutes. The answer is not what the `.txt` evidence predicted.

## What was done

1. Applied `FINDINGS/TXT-RESIDUAL-REBASED-05DEC-fixer.patch` to
   `app/src/main/java/com/kavopdf/app/engine/PdfToWord.java` (`git apply --check` clean).
2. Rebuilt the engine with `pod-prep.sh` (12 engine sources + ConvertAll + ConvertOne → `out/`).
3. Scored the whole corpus on the patched engine: `score-slice.py` × 8 slices, **243/243 measured**
   (engine `8a4821be4bbb253d`, docx `8a4821be`, txt `1857f097f3cdc117`).
4. `rank.py` published `RANKING.csv`; `STATE.json` verdict:
   `REGRESSION: 2 document(s) worse than baseline`.
5. Diffed the patched `RANKING.csv` against `git show HEAD:benchmarks/RANKING.csv`, `share5` per document.

## The measurement

Docx leg, `share5` (lower is better), patched vs HEAD, 244 documents compared:

| document | share5 HEAD | share5 patched | delta |
|---|---:|---:|---:|
| `checkbox-mixed-07` | 0.00 | 14.99 | **+14.99** |
| `70_magazine_drop_cap_photo_caption` | 1.16 | 13.98 | **+12.82** |
| `eq-mixed-06` | 8.25 | 11.24 | **+2.99** |

Documents worse by more than 0.5 share5: **3**. Documents better by more than 0.5 share5: **0**.
`rank.py` reports 2 above its own threshold; the third (`eq-mixed-06`) clears the same 0.5 bar and is
named here because a probe that hides a third regression is not a probe.

Census after the patched run: content-loss 17, displacement 102, mixed 16, clean 108 (median share@1px
44.6 / 28.2 / 35.6 / 1.9 %).

## Why this contradicts the .txt evidence, and which one is right

`FINDINGS/TXT-RESIDUAL-REBASED-AND-MEASURED-05DEC-fixer.md` reports, on the `.txt` side: rows intact
8,419 → 8,556 (**+137**), no non-space character lost, the corpus's only `t08` FAIL removed. An
independent re-measurement this run (`tools/p2w-bench/FINDINGS/` and the agent report
`t08-population-44-to-0-verdict.md`) reproduced that exactly and found all seven affected documents
LEGITIMATE at the `.txt` level.

Both are true. The patch drops a column cut when the gutter is prose; that joins rows in the `.txt`
(where it wins) **and** removes a two-column structure from the `.docx` (where it loses). The three
regressions above are pages where the cut was load-bearing for the `.docx` and not for the `.txt`.

**The docx leg is the binding constraint. Non-negotiable 3 says no document gets worse, so this patch
does not land, whatever the `.txt` gains are.**

## What the next run should do with this

- **Do not re-run this measurement.** It is done: 243/243 on the patched engine, and the three
  regressions are named. The next attempt on this construct must change the *guard*, not re-measure it.
- The guard that needs narrowing is `proseGutter()` (PdfToWord.java:3681). It drops the cut when both
  bands look like prose (≥3 lines each, neither a `markerBand`, each band's longest line ≥50 % of that
  band's measure for ≥3 lines, narrow band ≥10 % of the wide one). `checkbox-mixed-07` is a form whose
  label column and value column both pass all of that, so the cut is dropped and the form's `.docx`
  loses its columns.
- The cheap discriminator to test next: a band whose lines **end at the gutter** (left band) and a band
  whose lines **start at it** (right band) is a form when the left band's lines are short *and* the
  right band's first token is a value, not prose. Failing that, restrict the drop to bands where the
  left band is a pure counter (`1`, `2`, `1.`) or a page-number stub — the legal-pleading and TOC
  cases, which are the ones with real `.txt` upside — and leave every other two-band page alone.
- A narrowed guard still needs a full `score-slice.py` run (243/243, ~40 min at the rate measured
  here: 40, 36, 41, 36, 43, 36, 7 slices). Budget one whole slot for it; it does not fit beside an
  analysis.

## State left behind

- Engine source is back at HEAD (`PdfToWord.java` unmodified); `benchmarks/RANKING.csv` and
  `STATE.json` restored from HEAD; `benchmarks/CENSUS.csv/.md` restored from HEAD.
- `regress.py --check` **PASSES** at HEAD (scope: txt; docx not re-measured because the tree is the
  engine the table was measured on).
- The patch file itself is untouched in `FINDINGS/`. Nothing was deleted.
- The pod's converted corpus (`/scratch/work/p2w/`) and its `.stamp` are from the **patched** engine
  (`8a4821be4bbb253d`). A run that needs the gate's corpus leg to match the tree must re-convert;
  `regress.py --check` reads the committed table, not the corpus directory, so it passes regardless.
