# 26 DEC — `defect-group-big:chars-missing`: the gap-cap-alone arm REPLICATED (not a new attempt — the same arm as attempt 2/10, 25 Dec 19:36) — same 7 gains, one CLEAN, same 2 REFUSALS. REVERTED.

**Run:** fixer, 26 Dec slot 04:00 IST · **Row:** `defect-group-big:chars-missing`, frozen ·
**Outcome: reverted, NOT COUNTED AS AN ATTEMPT** · **Stage:** B — Google refused **0 of 244**,
LibreOffice refused **0 of 244**; snapshot **12 of 68 frozen rows still open**.

> **READ THIS FIRST: this run re-spent attempt 2.** Attempt 2 of this row (25 Dec 19:36,
> `ATTEMPTS.json` history) is the same gap-cap-alone arm, measured at doses 20000 and 4000, with
> the same two refusals. This run read the 25 Dec agent finding (which predates attempt 2) and did
> not check the ledger's last history entry before building. The arm is REFUTED and must not be
> built a third time. `skip.py --attempt` was called and then undone
> (`git checkout HEAD -- ATTEMPTS.json`): the ledger stays at **2/10**, because an attempt must be
> a different approach and this was not one. The measurement below is a replication of attempt 2,
> at dose 4800 in addition to 20000.

## What was attempted

The 25 Dec agent read (`25DEC-defeB-04-CHARS-MISSING-...-25DEC-agent.md`) named the one arm the
group's 33 findings never measured: the **gap-cap-alone** arm, re-derived onto HEAD.

`DocxWriter.gapCapTw(ctx)` returns `spendGaps ? 20000 : 2400`. The 120 pt ceiling decides whether a
gap is written as a flowing paragraph or as an anchored DrawingML box, and Google rasterises the
box (`04_chars_missing`). The instrument (from `patches/gapcap-instrument.patch`, which no longer
applies at HEAD — it was re-derived by hand):

* `gapCapTwEff(ctx)`: same as `gapCapTw(ctx)` but reads `-Dp2w.gapcap=<twips>` when `spendGaps` is
  false; with no property set it returns exactly `gapCapTw(ctx)`, so the default build is unchanged.
* the five `gapCapTw(ctx)` call sites (`:6223`, `:6249`, `:7237`, `:7274`, `:7294` at HEAD) call it.

Built (engine `4568122e93669a20` with the flag), corpus converted 244/244 in 2.2 min.

## Measured — Google (primary)

**Dose 20000** (`-Dp2w.gapcap=20000`): 10 of 244 `word/document.xml` moved (vs the HEAD manifest).
All 10 measured with `gcheck.py --tag p2w-gapcap-26dec --suffix gcap26a --jobs 4`:

| document | HEAD failed | this arm failed | verdict |
|---|---:|---:|---|
| `20_numbered_list_separate_column_txtpos` | 6 | **0 — CLEAN** | **CLEAN** |
| `66_two_col_footnotes_bottom` | 7 | 2 | gained 5 checks |
| `gst-invoice-horizontal-rules-only` | 10 | 4 | gained 6 checks |
| `magazine-2col-pullquote-spanning` | 9 | 4 | gained 5 checks |
| `330_cad_drawing_sheet` | 4 | 2 | gained 2 checks |
| `331_pid_diagram` | 9 | 8 | gained 1 check |
| `400_comic_page_speech_bubbles` | 7 | 6 | gained 2, **gained a new failure `26_text_overlap`** |
| `65_two_col_full_width_figure_caption` | 8 | 8 | identical |
| `newspaper-2col-fullwidth-headline` | 1 page | **2 pages — REFUSED** | **NEW REFUSAL** |
| `Prakashan_Print_Fidelity_Handbook` | 10 pages | **11 pages — REFUSED** | **NEW REFUSAL** |

Google refused **0 -> 2 of 244**. Two documents become page-count refusals that were not refused
before — the change is refused by `regress.py --check`'s refusal clause and by Stage A.

**Dose 4800** (`-Dp2w.gapcap=4800`): 7 of 244 moved (the 3 smallest-gap carriers drop out:
`331_pid_diagram`, `66_two_col_footnotes_bottom`, `gst-invoice-horizontal-rules-only`). All 7
measured (`gcheck.py --tag p2w-gapcap4800-26dec --suffix gcap48a`):

| document | HEAD failed | this arm failed |
|---|---:|---:|
| `20_numbered_list_separate_column_txtpos` | 6 | **0 — CLEAN** |
| `magazine-2col-pullquote-spanning` | 9 | 4 |
| `330_cad_drawing_sheet` | 4 | 2 |
| `400_comic_page_speech_bubbles` | 7 | 7 |
| `65_two_col_full_width_figure_caption` | 8 | 8 |
| `newspaper-2col-fullwidth-headline` | 1 page | **2 pages — REFUSED** |
| `Prakashan_Print_Fidelity_Handbook` | 10 pages | **11 pages — REFUSED** |

The same two documents are refused at both doses: the refusal is not a dose artefact, it is the
mechanism (spending the gap turns an anchored box back into flow text and the page overflows).

## Why it is reverted

Google is primary: the arm turns 7 documents better and one CLEAN, and it creates **2 page-count
refusals**. `regress.py --check` must pass and no document may get worse; a document that is
refused is the worst state there is. Reverted.

    git checkout HEAD -- DocxWriter.java benchmarks/gverify benchmarks/gverify-lo
    bash tools/p2w-bench/build-engine.sh      -> engine 108b18688a15b3fc
    python3 tools/p2w-bench/corpus-convert.py --ensure   -> 244 at 108b18688a15b3fc
    regress.py --check -> PASS; gverify.py --report -> 0 refused both gates, 28 Google clean

## What this proves about the row (attempt 2/10 stands; this run added no new attempt)

* The gap-cap ceiling **is** a real lever on `04_chars_missing`: one document goes clean and six
  gain checks from a single constant. The class is NOT a ruling.
* It is not landable as a constant. The discriminator has to separate the 7 gainers from
  `newspaper-2col-fullwidth-headline` and `Prakashan_Print_Fidelity_Handbook`; both refused
  documents overflow by a small amount (526 words on newspaper page 2; 170 words + 64
  drawing/image objects on Prakashan page 11) and both are multi-column layouts.
* **Do not re-spend**: a dose sweep (4800 / 20000) — both refuse the same two documents.
* Untried and named by the agent: a scope that keeps the anchored-box path on the pages that
  would overflow (e.g. gate the raised cap on the page's own fit test `pageFits`, which is the
  existing `spendGaps` mechanism, or on the page's remaining budget) — this attempt did not build
  one.

## Artifacts

    release   p2w-gapcap-26dec       (10 .docx, dose 20000)
    release   p2w-gapcap4800-26dec   (7 .docx, dose 4800)
    ledger    ATTEMPTS.json unchanged: defect-group-big:chars-missing still 2/10 (this run's record was undone as a duplicate)
    engine    back at 108b18688a15b3fc
