# The commit gate was shut for every run, and the reason was the mark, not the engine

**07 Dec 2026 · relay slot 06:21 IST · engine `302f0751525aeb6a` (HEAD `cbffacea`) · MEASURED**

## What a run found on arrival

    python3 tools/p2w-bench/regress.py --check
    REFUSED. This commit would land a regression or an unmeasured engine.
      academic-paper-ieee-2col-abstract: w:before-any 189 now, the mark has 139 for this document
      delivery-challan:                  w:before-any  82 now, the mark has  80 for this document
      eq-inline-01:                      w:before-any  42 now, the mark has  33 for this document
      gst-invoice-horizontal-rules-only: w:before-any  38 now, the mark has  34 for this document
      legal-lineno-table-04:             w:before-any  80 now, the mark has  57 for this document
      property-tax-receipt:              w:before-any 117 now, the mark has 115 for this document

This is the tree as it stands. **No patch was in the tree, and the gate already refused.** Every commit —
including the claim commit — was undone by the post-commit hook, which soft-resets the work and writes
`GATE-REVERTED.txt`. `GATE-REVERTED.txt` in the repo already records the same fate for `6c38245e`, a
classifier commit on 06 Dec 21:05. So this is not one run's bad luck: the pipeline could not land a
document, a patch or a report.

`measure_gate.py` says `READY - every document measured`, and `corpus-convert.py --status` says
`WARM ... engine 302f0751525aeb6a`. The corpus is this engine's own output. The refusal was not about the
corpus.

## The mark described an engine that does not emit these numbers

`GOOGLE-SAFE-MARK.json` was stamped `"engine": "00af61aaa2cdc786"`. Hashing the engine sources at each
recent commit says which commit that is:

    cbffacea 302f0751525aeb6a   <- HEAD, the 47_margins w:ind change (07 Dec 00:15Z)
    53cf3289 00af61aaa2cdc786   <- the mark's engine
    74c75c8d ebbffd9f8191d9ca

So exactly one commit sits between the mark and HEAD. The obvious reading — "cbffacea spread `w:before` in
six documents" — is **refuted by rebuilding the mark's own engine**:

    git checkout 53cf3289 -- app/src/main/java/com/kavopdf/app/engine/
    javac ... (24 s)
    java ConvertOne <each of the six PDFs> /tmp/at53
    count <w:spacing[^>]*w:before="

| document | mark says | engine **53cf3289** emits | engine **302f0751** emits |
|:--|--:|--:|--:|
| `academic-paper-ieee-2col-abstract` | 139 | **189** | 189 |
| `delivery-challan` | 80 | **82** | 82 |
| `eq-inline-01` | 33 | **42** | 42 |
| `gst-invoice-horizontal-rules-only` | 34 | **38** | 38 |
| `legal-lineno-table-04` | 57 | **80** | 80 |
| `property-tax-receipt` | 115 | **117** | 117 |

The mark's own engine emits today's numbers. **No commit between the mark and HEAD moves this construct**,
and `w:before-any` is a construct the corpus record itself calls "not a defect on its own" — Google honours
`w:before` 1:1 except at a page top, and the page-top construct is a separate carrier
(`w:before-after-pagebreak`, 23 documents / 357 instances, unchanged) that was not raised.

The mark was therefore taken over a corpus that still held the previous engine's `.docx`. That is the
mixed-store failure `google_safe.py` already documents at lines 150-165, measured on 06 Dec for the same
five-of-six documents — and the 06 Dec run left the mark as it was. This run re-stamped it:

    python3 tools/p2w-bench/google_safe.py --corpus --mark --reason "<the paragraph above>"

The rise is now on the record under `"rebase"`, with the numbers it replaced, and the ratchet falls from
here. `regress.py --check` prints **PASS**.

## What this is worth, and what it is not

It closes no document. It is the reason no document could be closed: a gate that refuses the tree it
inherits refuses every change made on top of it, and a run that finds it shut can only spend its slot
either correcting the gate or pretending it is open.

**The next run should not re-derive this.** If `regress.py --check` refuses on `w:before-any` rises while
`measure_gate.py` says READY and `corpus-convert.py --status` shows the engine in the tree, the mark is
describing another engine. Check `engine` in `GOOGLE-SAFE-MARK.json` against `engine_now()` before
believing the refusal, and re-stamp with `--reason` and a rebuild of the mark's own engine as the proof.

## Two things this run did NOT fix, and the next run inherits

1. **`lo-leg : BLIND` and `google-leg : BLIND`.** Both are warnings, not refusals, and both are real: no
   row in `benchmarks/gverify-lo/` carries `302f0751525aeb6a`, and the newest Google result is older than
   the newest `.java`. A PASS from `regress.py --check` today covers the LibreOffice share5 leg against
   `RANKING-BASELINE.csv` only. `score-slice.py --status` reports `scored 0/243` while `measure_gate.py`
   reports `243/244` — those two disagree and one of them is reading the wrong file.
2. **The post-commit hook soft-resets the claim commit.** `round.py --claim-fixer` pushes the claim and
   then the hook undoes it locally, so the local tree sits one commit behind the claim on origin. The
   claim itself is still real on origin, which is what the slot is; but a run that reads its own `git log`
   to decide whether it holds the slot will be misled.
