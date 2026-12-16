# THE CEILING ON THE JUDGED-OVERRUN SHAVE IS NOT A GATE EITHER - AND THE REAL BLOCKER ON STAGE A IS THE COST OF MEASURING AN ENGINE CHANGE

**16 Dec 2026, relay slot (`:10`), stage A.** Google refused **9 of 244**, LibreOffice refused **0 of
244**, both read live off `gverify.py --report` on engine `7cef7b3b4a2da27c` with **244 of 244** rows
on the engine in the tree. Stage A is the only stage; `classpick.py` names `00_page_count`.

This run built the arm the 16 Dec fixer's handoff named as next, measured it harder than it was
measured before, and **did not land it**. The engine is reverted to `7cef7b3b4a2da27c`, the corpus
is rebuilt on it, `benchmarks/gverify/` is restored to HEAD, and `regress.py --check` reads **PASS**
on the full corpus. The patch is kept at
`FINDINGS/JUDGED-OVERRUN-SHAVE-CEILING-16DEC-relay.patch`.

---

## 1. The arm, built and proved inert by default

`DocxWriter.java`, three changes, all property-gated so that the default build is HEAD:

1. `judgedShaveMaxTw()` - reads `-Dp2w.judgedShaveMax=N`, **0 by default**. When N > 0, a page whose
   judged height overruns the sheet by at most N twips pays that overrun
   (`(writtenTw + googleExtraTwSeen) - pageBudgetTw`) out of `shaveLastBodyGap`, with **no
   bookkeeping** - no `writtenTw -=`, no `ctx.flowTw -=`, which is what the 16 Dec fixer measured
   handing `11_stamp_with_signature_image` and `62_two_col_newsletter_pull_quote` an extra paragraph.
2. `colCharge()` - reads `-Dp2w.colCharge`, **on by default**, gating the two `googleLineExcessTw`
   charge sites (`flowRow`, `flowFromBox`). This is arm 5 of
   `THE-IN-COLUMN-CHARGE-IS-THE-OVERCOUNT-16DEC-agent.md`, kept as a switch rather than a change so
   the arm and the control are one binary.

**Proved inert by default, not assumed.** HEAD converted with `corpus-convert.py` and the default
build of this engine converted with `corpus-convert.py` produce **byte-identical
`word/document.xml` on 244 of 244** documents. The change cannot move anything unless a property
turns it on.

## 2. Blast radius, at two ceilings - both measured on the whole corpus

`corpus-convert.py --force` on 244, `word/document.xml` compared by sha256 against the HEAD build:

| ceiling | documents changed of 244 |
|---:|---|
| `judgedShaveMax=999999` (every overrunning page) | **10** |
| `judgedShaveMax=500` | **6** |

The ten at the open ceiling: `342_packing_list`, `374_org_chart`, `375_attendance_register`,
`405_sheet_music_lyrics`, `42_table_coloured_header_alternating_rows`,
`56_table_indented_from_margin`, `62_two_col_newsletter_pull_quote`, `77_arabic_rtl_document`,
`form16-part-b`, `price-list-right-aligned-amounts`.

The six at 500: `374_org_chart`, `375_attendance_register`, `42_table_coloured_header_alternating_rows`,
`56_table_indented_from_margin`, `form16-part-b`, `price-list-right-aligned-amounts`.

## 3. The overruns, off the engine's own `-Dp2w.debugFlow=1`

`JUDGEDSH over=` printed by the build itself, one conversion per document:

| document | judged overrun (tw) | Google pages today | refusal? |
|---|---:|---:|---|
| `form16-part-b` | 148 | 1 | no |
| `375_attendance_register` | 162 | 1 | no |
| `42_table_coloured_header_alternating_rows` | 246 | 1 | no |
| `56_table_indented_from_margin` | 299 | 1 | no |
| **`price-list-right-aligned-amounts`** | **428** | **2** | **YES** |
| `374_org_chart` | 443 | 1 | no |
| `77_arabic_rtl_document` | 598 | 1 | no |
| `405_sheet_music_lyrics` | 1515 | 1 | no |
| `342_packing_list` | 2162 | 1 | no |
| `62_two_col_newsletter_pull_quote` | 6180 | 1 | no |

**Read the refusal row against its neighbours.** `price-list` at **428** sits between
`56_table_indented_from_margin` at **299** and `374_org_chart` at **443**, and neither of those is
refused. A ceiling that admits 428 admits at least four documents Google already fits; a ceiling that
excludes 443 excludes 428 too and clears nothing. **The overrun's size does not separate a refused
page from a clean one**, so the ceiling - the one narrowing the 16 Dec fixer's §8 named as the thing
that "could plausibly rescue `62`" - is refuted as a gate, by measurement, on the same day it was
proposed.

And `62` is excluded by the ceiling only for the reason that does not help: it is over by 6180, which
is the *accumulated* excess of a construct Google does not re-lay, not a page that is too tall.

## 4. The one refusal it reaches, and the render that confirms it

**`price-list-right-aligned-amounts` is 2 pages in Google and 1 in the arm.** Real Drive round trip
this session, release `p2w-judgedsh-16dec-relay`, suffix `jsh500`, the bytes fetched and hashed by
`gpage.py`:

    price-list-right-aligned-amounts              1

Control is the store row on `7cef7b3b4a2da27c` (**2**) and the 16 Dec fixer's own control release
`p2w-lastgap-ctl-16dec-fixer` (**2**). So the construct is real for the second session running.

**And it reaches only one of the nine.** `300_prescription_rx`, `330_cad_drawing_sheet`,
`eq-matrix-05`, `itr-computation-with-slab-table`, `script-devanagari-heavy-08`,
`041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled` and
`Prakashan_Print_Fidelity_Handbook` print **no `JUDGEDSH` line at all** - they never reach this
branch, so no ceiling can reach them. This arm's whole ceiling in Stage A is **one document, at a
cost of five clean documents' ink.**

## 5. The handoff's proposed combination could not have worked, and here is why

The 16 Dec fixer's §8 said the next run should build the §3 block on top of `!ctx.inColumn` "because
`62` is a column document, so the in-column fix is the one thing that could plausibly rescue it".
That reasoning is refuted by arm 5's own measurement, already in the repository: arm 5's change set on
244 documents was `315_gazette_notification`, `361_product_catalogue_grid`, `63_three_column_brochure`,
`legal-pleading-us-01`, `newsletter-3col-header-footer` - **`62` is not in it**. A fix that does not
change a document's bytes cannot change its verdict, so `!ctx.inColumn` cannot rescue `62` by any
route. (This run did not build the combined arm; it is refuted on arm 5's committed byte list, which
is the cheaper proof.)

## 6. Why it did not land: the cost of measuring an engine change, measured

Two numbers, both taken this run:

1. **A pixel pass starts at zero every run.** `score-slice.py --status` on this pod read
   `scored 0/243, 243 to go`. The results live under `/scratch/work/p2w/`, which does not survive a
   sandbox, and nothing carries them forward on a byte proof the way `grestamp.py` carries a Google
   verdict. The documented cost is **43 minutes**, and it is paid again on every engine change, by
   every run.
2. **The Google leg costs four agent round trips per document** (`--stage`, upload, export,
   download, `--collect`), so the six documents this arm moves cost 24 round trips on top of the 43
   minutes.

Together that is the whole of a slot, for one refusal, with five clean documents' ink at risk. That
is why the arm is a patch and not a commit - **not** because the construct is wrong. The construct is
right and it is now confirmed on two documents across two sessions.

## 7. Two instrument defects found on the way, both worth fixing before the next engine change

**(a) `grestamp.py --prove` reports phantom changes when one side was converted by
`variant-convert.py`.** Measured this run:

    prove out_head(variant-convert) vs out(corpus-convert)  -> unchanged 230, changed 14
    prove head(corpus-convert)     vs out(corpus-convert)  -> changed 6, and the same 6 the arm moves

The 8 extra were `hand-note-ruled-01`, `hand-note-plain-02`, `hand-note-mixed-03`,
`hand-note-stamp-04`, `scan-form-clean-05`, `scan-form-shadow-06`, `scan-receipt-07`,
`scan-tilted-08`. Two builds of the SAME engine, converted by the two tools, differ on those 8; the
same engine converted twice by `corpus-convert.py` differs on **0**. So the proof is only as good as
the converter, and a run that feeds it a `variant-convert` directory concludes that 8 documents need
a real render that they do not. **`grestamp.py --prove` should refuse a directory it did not
produce**, or the two converters must agree.

**(b) The pixel leg has no carry-forward.** Every other leg of the gate now has a byte proof:
`grestamp.py` for Google, `regress.py` for the table. The 43-minute pixel pass does not, so an engine
change that moves 6 documents still costs 244 documents of scoring. **This is the single highest-value
tool the pipeline is missing**, and it is the reason Stage A has not moved in days.

## 8. What the next run should do, in order

1. **Build the pixel carry-forward first** (`score-slice.py` / `rank.py` side): a document whose
   `word/document.xml` is byte-identical to the measured build cannot have a different share@5, and
   the same proof `grestamp.py` already uses is available. Six documents scored instead of 243 turns
   the pixel leg from 43 minutes into two, and every later engine change inherits it.
2. **Fix (a)**, so the Google carry-forward is not defeated by a converter.
3. **Then** land this patch - it clears `price-list-right-aligned-amounts` 2 -> 1 in Google, and with
   both carry-forwards the cost is six real renders and a two-minute score.
4. Do **not** rebuild the ceiling arm, the `!hasColumnBands` arm, the `shaveGapThatCanPay` arm or the
   `!ctx.inColumn` arm alone. All four are measured and closed. Do not rebuild the floored-line or
   `trHeight` families - `FIXER-BRIEF.md` closes them with measurements.

## 9. State after this run

* Engine `7cef7b3b4a2da27c`, corpus rebuilt on it, 244 of 244.
* `benchmarks/gverify/` restored to HEAD: **google 244 of 244, libreoffice 244 of 244** rows on the
  engine in the tree.
* `regress.py --check`: **PASS** on the full corpus, `google-safe` PASS.
* Google refused **9 of 244**, LibreOffice refused **0 of 244**, Google clean **13** - unchanged.
  Stage A is still the only stage.
* Nothing deleted. One release published (`p2w-judgedsh-16dec-relay`) and it is evidence; it stays.
* Attempt recorded: `page-count:price-list-right-aligned-amounts`, attempt 9, `reverted`,
  `moved 1`, `google 1`, `completed 0`.
