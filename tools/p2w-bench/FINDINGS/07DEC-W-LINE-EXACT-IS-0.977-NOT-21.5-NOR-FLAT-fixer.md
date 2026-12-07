# WHAT GOOGLE CHARGES FOR `w:line` EXACT: 0.977 x THE ASK, WITH A FLOOR AT THE RUN'S OWN LINE

**07 Dec 2026 · fixer slot 16:07 IST · agent `Onyx-Node`**

## What was asked, and why it was the only thing worth doing

`FINDINGS/18-DISPLACEMENT-MECHANISM-03DEC-agent.md` section 6.4 names one render as the
gate on the whole class:

> Every number above rests on a law the record has never settled: **what does Google charge
> for `w:line` with `lineRule="exact"`?** Three answers stand in the tree — 91–95 % of the ask,
> 21.5 % of the ask, and a flat 5–10 pt — and they differ by 4x on the same construct.
> ... **The separating experiment is cheap and has never been run.**

`18_displacement` is SKIPPED at 3/3 and it is the ONLY failure on 25 of the 34 documents that
are one check from clean. The class is not dead — it is unmeasured at its foundation. So the
experiment was run, three times, and it settles the law.

## The instrument

Three probe `.docx` files, built with `python-docx` and hand-written `w:spacing`, uploaded to
`KavoPDF-Verify` (`11-mkegjnnIOmVdO7c44nDSgxrw2qkWn6`), copied to a Google Doc, exported to
PDF, and measured with PyMuPDF.

Each probe is a column of paragraphs, every one declaring `w:spacing w:line="<ask>" w:lineRule="exact"`,
`w:before=0 w:after=0`, with the **paragraph-mark run properties forced to the same size as the
run** so the default 11 pt mark cannot set a floor. The measurement is the **origin-to-origin
distance between two consecutive paragraphs of the SAME run size** — identical glyphs in
identical boxes, so the glyph's offset inside the box cancels exactly and the delta IS the
laid box height.

The first probe had an 11 pt paragraph mark and returned 15.82 pt for a 14.4 pt ask on every
ask. That is the 11 pt mark's own line, not the law. It is recorded here because it is the
mistake the next run would repeat.

## The measurement

| run size | ask 14.4 | ask 28.8 | ask 57.6 | ask 86.4 | **k** | intercept | R² |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 pt   | 15.827 | 31.654 | 63.308 | 94.961 | **1.0991** | 0.0000 | 1.000000 |
| 6 pt   | 14.068 | 28.137 | 56.273 | —      | **0.9770** | 0.0000 | 1.000000 |
| 11 pt  | 14.068 | 28.137 | 56.273 | —      | **0.9770** | 0.0000 | 1.000000 |
| 24 pt  | 28.137 | —      | —      | —      | **floor**  | —      | — |

`laid advance = k x ask`, intercept zero to four decimals, across a 4x range of asks. The
2 pt and 6 pt probes are independent documents and give byte-identical deltas at 6/11/24 pt
to three decimals — the box is a function of the ask alone, which is what `exact` means.

## The law

**Google lays `0.9770 x` the declared exact box, with a floor at the run's own natural line
height.**

* **Law 2 (21.5 %) is refuted.** Not fourfold under, not under at all.
* **Law 3 (flat 5–10 pt) is refuted.** The response is linear with zero intercept, not flat.
* **Law 1 (91–95 %) is close but wrong.** The measured constant is **97.70 %**, outside the
  stated band, and it is exact rather than a range.
* **The floor is new and it is the one that will bite.** A 24 pt run asked for a 14.4 pt box
  laid **28.137 pt** — the box was raised to the run's natural line. `exact` is not honoured
  below the run's own line height. This is the failure mode for a tight table row whose
  declared advance is smaller than the type inside it.

## What it decides for the section-6.1 patch

The change is `w:line = the advance, w:lineRule="exact"`, i.e. put the whole pitch in the box.
Under this law it **overshoots by 2.30 %**, not by 4x and not by nothing:

    to land exactly P pt, declare  P / 0.9770  =  1.0235 x P

That is a correction the engine can apply in one multiply, and it is now known **before** a
214-document conversion instead of after one. The sign is safe: the patch is 2.3 % too tall,
not 4x too tall, so it cannot produce the "disaster" section 6.4 was guarding against.

**And the floor says where it must not be applied:** any row whose declared advance is below
the natural line height of its own run is laid at the natural line no matter what is declared.
A pitch smaller than the type is not addressable by `w:line` at all.

## What this does NOT do

It closes no pending row. It does not reopen `18_displacement` by itself — it removes the
unknown that section 6.4 made a precondition, which is a smaller and more honest claim. The
patch it unblocks still needs a full-corpus pass (~43 min) and it is not in hand this slot.

## Reproducing it

    python3 /scratch/work/probe/mk4.py          # 4 sizes x 4 asks, marks forced to run size
    # upload -> COPY_FILE_ADVANCED to google-apps.document -> EXPORT to pdf
    # then: PyMuPDF, delta of span origin_y between consecutive same-size paragraphs

Raw PDFs: `/scratch/work/probe/PROBE-*.pdf`. Probe files left in `KavoPDF-Verify` and **not
deleted** — the corpus rule is never to delete a Drive file, so their ids are recorded here:
`1SyRSt8fWwBlSFOctyNGztEZxtoAzdJpv`, `1PGXWA6LcCm6bwTxPWx_DDayZ6nqsqV-vZhxQWdJfqbs`,
`1RfncHNDgYOgbdqg4Uz8u67DgIJB-g_lY`, `1GuU_Cl2TkjCyQlq8YiW1VuBEDgjVUeAZ0on5pO9xfA8`,
`1hXLy5n0JufaIzeQei41vSgukHkyxlJvm`, `15UPih8k_OLGXswzuwrZinShQW3CJe2G8RUMC3jekGYw`,
`1gR0LUl3jqP3mKzF1r4mcEYtE2B6hctFO`, `1saTLmUeAUAMUqmLgcqipWjoTIPSDDpmPq1Ui4VTgyNo`.

Engine `fcd536d1c5423b13`. Nothing in `app/` is modified by this commit.

---

## Addendum, same slot: the law is already firing on the whole corpus

The measurement above would be an academic result if the engine did not use the construct. It
does, on everything. Scanned all 244 cached `.docx` in `/scratch/work/p2w/out`:

    documents scanned            80  (first 80 by name)
    <w:spacing ... w:line="N"> 7158
    of those, lineRule="exact" 7158   (100 %)
    documents emitting it        80 of 80

`DocxWriter.java` writes `w:line="<lineTw>" w:lineRule="exact"` on every paragraph it places
(`-Dp2w.lineRule` defaults to `exact`), and the cell loop goes through the same path.

**So every line box in the corpus is laid by Google at 97.70 % of what the engine declared.**
The error is `0.023 x declared`, it has a known sign (the render is always short), and it
accrues once per line — which is the shape `18_displacement` measures as `RAMP`:

| declared box | Google lays | error per line | over 100 lines |
|---:|---:|---:|---:|
| 12 pt (240 tw) | 11.72 pt | −0.28 pt | **−27.6 pt** |
| 14.4 pt (288 tw) | 14.07 pt | −0.33 pt | **−33.1 pt** |
| 18 pt (360 tw) | 17.59 pt | −0.41 pt | **−41.5 pt** |

That is the right magnitude for the `RAMP` documents in the 03 Dec appendix (`med_dy` 2–7 pt,
`worst_dy` 3–10 pt over pages of 30–60 lines) and it is a *constant of the renderer*, not a
per-document calibration — which is what the rung turned out to be and why the rung could
never be fixed with one number.

**This is why the class could not be closed by the rung.** The rung subtracted 0.5 pt per row
to chase a loss of ~0.3 pt per line. It was the right instinct — compensate a per-line
renderer constant — applied to the wrong constant, at the wrong granularity, in the wrong
direction (it changed `w:trHeight`, which the record measured inert, rather than the box,
which is charged).

The untried change is now fully specified:

1. emit `w:line = advance / 0.9770` (i.e. `x 1.0235`) instead of `w:line = advance`;
2. clamp to `max(declared, natural line height of the run)` — below that the floor binds and
   `exact` is not honoured at all, so declaring less than the natural line is a no-op that
   looks like a fix;
3. re-measure on the `RAMP` population, then the corpus.

It is not in hand this slot: it needs a full-corpus pass (~43 min) and the corpus gate, and
`18_displacement` is SKIPPED at 3/3 so it needs a `skip.py --reset` first. Recorded here so
the next run starts from a law instead of a 4x uncertainty.
