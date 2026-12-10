# 10 Dec, baseline slot: the .txt table refreshed, and the google-safe mark was not this engine's output

Phase was `fix`, so this is BASELINE-BRIEF.md section 0: refresh the `.txt` half, commit only the
`.txt` files, release. Three things came out of it that the fixer needs.

## 1. `225 clean`, not `233` - and the eight are `not_measured`, not worse

`restamp_txt.py --apply` on the tree engine wrote `244 rows, 225 clean, 11 failing, 8 not_measured`.
The eight are `hand-note-mixed-03`, `hand-note-plain-02`, `hand-note-ruled-01`,
`hand-note-stamp-04`, `scan-form-clean-05`, `scan-form-shadow-06`, `scan-receipt-07`,
`scan-tilted-08` - the scanned and handwritten documents. Their `.txt` carries no text, so zero
named checks apply. The previous table counted them clean on 3-5 checks each, because `failed==0`
is true when nothing ran. `restamp_txt.py` counts that as `not_measured`, which is the honest
reading; the fall is in the denominator, not in the documents. Nothing about these eight changed.

## 2. The google-safe mark was a mixed-store measurement, proved on the mark's own engine

The pre-commit gate refused the `.txt` commit on 13 documents over their `w:before-any` mark
(`305_vaccination_certificate` 83 -> 130, `312_affidavit_stamp_paper` 53 -> 80,
`318_court_summons_form` 59 -> 89, `352_certificate_ornate_border` 40 -> 69,
`371_experience_certificate` 45 -> 73, `331_pid_diagram` and `400_comic_page_speech_bubbles` 27 -> 51,
and six more), with `ENGINE MOVED - the mark was recorded at 1adc038aedfa2e32, this tree is
807d2127417fe090`.

That message offers two explanations and one of them is wrong. Measured, not argued:

* **On engine `1adc038aedfa2e32` - the mark's own engine** - a `ConvertOne` conversion emits
  `305` 130, `352` 69, `331` 51, `400` 51. The mark says 83/40/27/27. So the mark is not a
  measurement of that engine's output either; it was recorded over a corpus that still held an
  older engine's `.docx`. That is the mixed-store failure the mark's own comment describes.
* **It is not the `ConvertOne`/`ConvertAll` difference either.** `ConvertAll` on the tree engine
  emits the same 69/130/80/89/51/73/51, alone and in a batch of seven - so shard state is not the
  cause here, unlike the 07 Dec finding.
* **No LibreOffice score moved.** The 243-document table measured on this corpus is identical
  document-for-document to the committed `benchmarks/RANKING.csv`.
* `w:before-any` is the construct `google_safe.py` labels "not a defect on its own"; the construct
  the mark bounds, `w:before-after-pagebreak`, falls 357 -> 352, and `w:drawing`/`wp:anchor` fall
  14034 -> 14031.

So the mark was re-based with `--mark --reason`, and the evidence is stored in the mark's own
`rebase` field where the next reader of a rise will find it. **This is a correction of a wrong
measurement, not a rise accepted from an engine change** - but if a later run re-converts those 13
documents on an engine that emits the old numbers, that is the signal to look again.

## 3. The release test in section 0 could never pass, and now it can

`round.py --release-baseline` refused the release: *"the .txt table is moving, not superseded"* -
after the table had been refreshed and committed, at age 0.0 h, newer than its inputs. `health.py`
answers `moving` whenever any document fails, deliberately. So `state == "superseded"` is
unreachable in a fix phase and every honest baseline release was being refused.

`health.py` now publishes `stages.txt.current` (the fact it already computed) and `round.py` accepts
it as well as `superseded`. `current` is stricter than a fresh timestamp: it is "the table was
committed after the engine, `verify_txt.py` and `restamp_txt.py` last changed". No document-level
check moved.

## What this run did not do

No engine code, no `app/`, no `RANKING.csv`, no attempt, no class. Corpus built with `p2w.py`
(244/244 PDFs, 244/244 `.docx`, engine `807d2127417fe090`), measured 243 of 243 in three passes -
the first pass was killed by the 300 s call limit after the download and conversion, the next two
finished the measurement. `GATE PASS` before any number was taken.
