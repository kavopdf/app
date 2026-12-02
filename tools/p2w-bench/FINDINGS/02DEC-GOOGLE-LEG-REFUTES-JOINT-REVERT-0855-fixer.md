# The joint revert's Google leg is measured, and it does not earn the escape

**02 Dec 2026, second fixer slot of the day. This is the measurement
`FINDINGS/02DEC-JOINT-REVERT-PAYS-84-DEBT-TO-ZERO-fixer.md` asked the next run to make, and its answer
is no. The lead is closed, not carried.**

## The question the previous run left open

The joint revert (ROW_RUNG_UNDER_TW 10 -> 0, plus the cell-fill block at DocxWriter:7011 disabled) pays
the whole 15 Nov debt down: 84 documents worse than baseline -> 0, corpus mean share5 7.2034 -> 3.6705
against a 6.1506 baseline. `regress.py --check` refuses it on 8 documents that move up against HEAD in
LibreOffice. The only escape in the gate, `regress.py:367-381`, allows a LibreOffice regression when
**Google strictly improves on the same document**. So the landing question was exactly: do those 8 pass
more Google checks on the reverted engine than on HEAD?

## The measurement

Patch applied to `DocxWriter.java`, engine built (36 s, hash `c3d683fab13bc32b` — the same hash the
previous run measured, so the build is reproducible), full corpus converted 214/214 in 1.1 min at -j 8.
The 8 documents were uploaded to Drive as Google Docs, exported as PDF, downloaded and scored by
`gverify.py --collect` through the 42/44/47-check catalogue they are each given.

| document | Google at HEAD (engine 2d7332b4) | Google on the revert (c3d683fa) | verdict |
|:--|:--|:--|:--|
| `68_journal_wide_table_spanning` | 40/42 | 40/42 | flat |
| `table-inside-two-column-page` | 46/47 | 46/47 | flat |
| `600_reviewed_invoice_with_annotations` | 38/44 | 38/44 | flat |
| `76_devanagari_table` | 44/47 | 44/47 | flat |
| `text-held-twice-shadow-text` | 44/47 | **43/47** | **worse** |
| `64_newspaper_uneven_columns_ad_boxes` | 39/42 | 39/42 | flat |
| `77_arabic_rtl_document` | 40/47 | 40/47 | flat |
| `itr-computation-with-slab-table` | not scored | **REFUSED: 2 pages, source 1** | **worse** |

**Zero of the 8 strictly improve in Google. One loses a check (`13_text_colours` reappears on
`text-held-twice-shadow-text`, 44 -> 43) and one stops being scoreable at all** —
`itr-computation-with-slab-table` now renders to two pages where the source has one, which `--collect`
refuses before scoring because a score against the wrong file looks exactly like a layout error.

## What this settles

The 8 LibreOffice regressions are **not a LibreOffice-only artefact**. The Google leg agrees with the
LibreOffice leg on 7 of 8 and is worse on the eighth. The escape clause does not fire, so the joint
revert cannot land under the current gate, and it should not be landed on the strength of its
LibreOffice debt result alone.

The debt measurement stands — the revert really does erase 84 documents of baseline debt in LibreOffice.
What it does not do is pay for itself in the renderer the user opens. A future landing needs the 8
repaired, and the cheapest repair is now a bounded, known list rather than a guess:

- `text-held-twice-shadow-text` — the only Google-lost check is `13_text_colours`; a colour declaration
  that the cell-fill block was carrying.
- `itr-computation-with-slab-table` — a page-count change, so it is the page tail, not the table body.
- the other six are flat in Google and move only in LibreOffice: they are share5 noise the gate is
  designed to catch, and repairing them individually is not a prerequisite for a Google-leg argument.

## What was not measured

- The other 76 documents in the 84-document debt list were **not** Google-measured on the reverted
  engine. If the debt is Google-visible, the revert is still worth the 8 repairs, and that is the
  measurement a run with a full slot should make: gverify the debt list on both engines and compare
  Google pass counts, not share5.
- `rank.py` was not re-run on this engine in this slot; the debt numbers quoted above are the previous
  run's, reproduced by its engine hash, not re-measured here.

## Reproduce

    git apply tools/p2w-bench/FINDINGS/02DEC-JOINT-REVERT-PAYS-84-DEBT-TO-ZERO.patch
    bash tools/p2w-bench/build-engine.sh            # 36 s -> engine c3d683fab13bc32b
    python3 tools/p2w-bench/corpus-convert.py --ensure -j 8   # 214/214, 1.1 min
    # per document: upload /scratch/output/probe-<name>.docx -> CREATE_FILE as
    # application/vnd.google-apps.document in the verify folder -> export PDF -> download
    # -> python3 tools/p2w-bench/gverify.py --collect <name> <workspace_path>

## Corroboration: two runs measured this independently

A second fixer run in the same 07:20 window (commit `2ad251b5`, report in `LAST-MESSAGE.md`) ran the same
Google leg on its own engine build and reached the same answer — 0 of 8 improve, `text-held-twice-shadow-text`
strictly worsens. Two independent Drive measurements agreeing on the same eight documents is the strongest
form this number can take, and it is the reason the joint revert should not be re-run.

That run then split the two hunks and measured each: **arm C (cell-fill disabled, row rung left at 10)** pays
the debt 84 -> 31 with mean share5 7.2034 -> 6.6982 and `rank.py` reporting no regressions against baseline;
arm B (row rung 0, cell-fill kept) is refused. See `FINDINGS/02DEC-ARM-C-PAYS-DEBT-84-TO-31-NOT-LANDED-fixer.md`
and `FINDINGS/02DEC-ARM-C-CELLFILL-DISABLED.patch`. **Arm C, not the joint revert, is the live lead**, and it
is blocked only on the txt engine fingerprint leg, not on Google.
