# The 8 residual `18_displacement` documents, re-measured in Google at HEAD — and the gate made whole

**29 Nov 2026, fixer slot 23:58 IST. Pod: warm. Engine: `f4ce54f257d15f1c` (docx) / `94a1bbbf417eb7d0` (txt).**

Everything below was run in this slot. No number is quoted from another run without saying so.

## 1. The gate now runs all three legs, and passes

Carried blocker, 29 Nov: *"google-safe : SKIPPED - no .docx output directory"* — the gate was passing on
two legs out of three. That is closed in this slot by converting the whole corpus on HEAD:

```
corpus-slice.py  slice 1: 53 converted, 0 failed in 226 s   (167 to go)
corpus-slice.py  slice 2: 53 converted, 0 failed in 185 s   ( 61 to go)
corpus-slice.py  slice 3:  6 converted, 0 failed in  29 s   -> DONE, 214 documents converted,
                                                              stamp written for engine f4ce54f257d15f1c
```

Then:

```
$ python3 tools/p2w-bench/regress.py --check
  engine fingerprint : 94a1bbbf417eb7d0
  scope of the change: docx, txt   (scope.py: both)
  docx: no document got worse, and no new one joined the debt
  docx: 84 document(s) are still worse than the 15 Nov baseline at HEAD -
        frozen, not forgiven: the table may pay that debt down, never up
  txt : no document worse than baseline
  google-safe : no construct Google ignores has spread
  PASS - nothing got worse in both formats, and the table matches this engine.
```

15 s. All three legs ran. `google-safe` is the leg that was skipping.

## 2. Why no engine change landed this slot — measured, not estimated

An engine change still cannot be committed in one slot, and the cost is now arithmetic rather than a
feeling:

| step | measured this slot |
|---|---|
| full corpus re-convert after an engine move | 226 + 185 + 29 s = **440 s (7 m 20 s)** |
| `score-slice.py --status` on this pod | `scored 0/213, 213 to go` |
| a full score pass (`score-slice.py` header, and the carried blocker) | **~43 min** |
| total before `rank.py` can publish | **~50 min** |
| then `rank.py` -> `regress.py --stamp --only docx` -> `regress.py --check` | ~1 min |

`corpus-slice.py` keys each document on *(engine fingerprint, pdf content hash)*, not on mtime, so an
engine move makes **all 214** stale — there is no "only the affected documents" shortcut. 50 minutes of
measurement does not fit beside a report inside a 90-minute slot, and a run that loses its report loses
everything it learned.

**The exact sequence the next run should spend its slot on, in this order, is in `HANDOFF.md`.**

## 3. The 8 residual `18_displacement` documents, re-measured in real Google Docs

Prior run (`FINDINGS/18_displacement-RESIDUAL-8-MEASURED-IN-GOOGLE-2350-relay.md`) measured these eight
and reported 7 real failures + 1 clean. This slot re-ran all eight independently through
`probe-docx.sh` (publish to the public `probe-docx` branch -> Drive `UPLOAD_FROM_URL` -> export PDF ->
`verify_google.py`). 13-25 s each. **The table reproduced exactly:**

| document | Google at HEAD | prior run said |
|---|---:|---:|
| `31_times_body_arial_headings` | **42/42 PASS** | 42/42 PASS |
| `601_fillable_admission_form` | 37/42 FAIL | 37/42 |
| `64_newspaper_uneven_columns_ad_boxes` | 39/42 FAIL | 39/42 |
| `70_magazine_drop_cap_photo_caption` | 41/42 FAIL | 41/42 |
| `78_mixed_english_devanagari_line` | 35/42 FAIL | 35/42 |
| `brochure-3col-with-sidebar-box` | 40/42 FAIL | 40/42 |
| `gst-invoice-horizontal-rules-only` | 36/42 FAIL | 36/42 |
| `newspaper-2col-fullwidth-headline` | 38/42 FAIL | 38/42 |

## 4. A correction to the prior run's claim

The prior run wrote: *"One of the 8 is clean at HEAD, and the store does not know it."* That is
**imprecise, and in the current store it is wrong.**

`benchmarks/gverify-lo/31_times_body_arial_headings.json` at HEAD already carries
`"passed": 42, "total": 42, "ok": true, "engine": "f4ce54f257d15f1c"`. The current per-document store
knows the document is clean.

The stale row is in `benchmarks/RANKING-25NOV.csv:137` —
`31_times_body_arial_headings,1,42,18_displacement` — which is a **25 November snapshot** and is
historical by construction, not the live verdict. So this document is not a document that "needs its row
refreshed rather than a fix"; it is already counted clean by the store that counts, and the correction is
to the finding, not to the data.

**What this changes for the class:** `18_displacement` has **7** real residuals among the eight, not 8
recoverable-by-bookkeeping ones. No document in this set can be moved without an engine change, which is
blocked by §2.

## 5. What was NOT done, and why

- No engine patch applied. `FINDINGS/04_chars_missing-ZGLATCH-ERR-INSTRUMENT-29NOV-1806.patch` (the
  cumulative 15-twip row snap) and `patches/29nov-600-annotation-overlay.patch` both `git apply --check`
  clean at this HEAD. Neither can be committed without the ~50 min measurement in §2. Recorded as
  `lead`, not attempted.
- No verdict row was hand-edited. A measurement store written by hand is not a measurement.
