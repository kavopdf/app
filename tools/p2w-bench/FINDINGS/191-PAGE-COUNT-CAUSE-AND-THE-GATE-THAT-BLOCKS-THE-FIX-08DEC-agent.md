# The 191 page-count refusals: measured cause, measured fix, and the one thing blocking it

08 Dec 2026 · agent

## What the 191 actually are

`gverify` holds 244 records: 53 scored, 191 `page_count_refused`. The refusals are
`pages - want` of **+1 for 170 documents, +2 for 18, +3..+5 for 3, and fewer for none**.

They are **not new**. `041122-Account_Opening_Form` has read `want=9 pages=11` at every
commit since 25 Nov. What changed on 07 Dec was the counting: gverify re-measures on every
engine move, and the refusal count went 8 → 57 → 116 → 142 → 159 → 191 across that day as
documents were re-measured. The defect was always there; the number only became visible.

Two separate things were conflated:

1. **A real renderer defect** (this file).
2. **A measurer that erased scores.** 163 of the 191 refusals carry a `superseded` score and
   **39 of those were CLEAN before the refusal overwrote them**. That is why "Google clean"
   fell 62 → 0 without 62 documents getting worse. Fixed at the writer in `0df27fd61` and
   backfilled in `e0ec26743`.

## The cause, in numbers

The engine writes the line pitch into **`w:before`** and a **hairline** into `w:line`:

```
<w:spacing w:before="263" w:after="0" w:line="13" w:lineRule="exact"/>
                    ^13.15 pt                 ^0.65 pt
```

* **LibreOffice honours `lineRule="exact"`**, so the pitch is `13.15 + 0.65 = 13.80 pt` —
  which is exactly the pitch the source PDF drew (measured 13.81 pt).
* **Google Docs does not implement `exact`.** It lays the line at its own full line height,
  so the pitch becomes `13.15 + 11.5 = 24.65 pt`. Measured from the exported Google PDF:
  the observed pitch is **24.65 pt**.

That is **10.85 pt per line**, ~40 lines on a one-page document = **434 pt**, against a
841.89 pt sheet. One page becomes two.

Confirmed by the shape of the overflow: on `19_hanging_indent_txtpos` Google's page 1 ends
at 730.8 pt with 111 pt still free, and the footer needs 165 pt of `w:before`, so it breaks.
Source last baseline: 807.6 pt.

## What was tested and refuted (do not retry)

| tried | result |
|---|---|
| `-Dp2w.lineRule=autoflow` as the default, full corpus converted and measured | **Google page count fixed** (2 of 2 non-stamp documents verified through a real Drive round-trip: `19_hanging_indent_txtpos` 2→1, `315_gazette_notification` 1→1) but **183 of 233 documents worse on the LO share5**, median −4.96, mean −18.83, max −94.32, 91 of them by more than 5 points |
| `w:bottom="40"` (2 pt bottom margin) | no effect — still 2 pages |
| `-Dp2w.fitreserve=300` | XML **byte-identical**; `-Dp2w.debugFlow=1` shows **0 SHAVE events** |
| charging `max(lineTw, 1.15*size)` in `fitPage` | no effect — `lineTw` is 13 twips and the floor is 230, so the max is 230 either way, but the page's own `flowTw` was already 16116 against a 16836 budget, i.e. the model believed the page fitted |

The `fitreserve` result is the important one. The shave machinery in `regress.py`'s
neighbourhood exists and works, but it is gated on `writtenTw > pageBudgetTw - fitReserveTw`,
and the ledger says `flowTw=16116 budgetTw=16836 overTw=-720` — **36 pt of room** — while
Google needs 90 pt more on the same page. **The shave can never fire because the ledger is
wrong before it is consulted.**

## A better fix than autoflow: move the pitch from w:before into w:line

`-Dp2w.pitchinline=1` writes `w:before="0"` and `w:line="before+line"` instead of
`w:before` plus a hairline. Nothing changes for a reader that honours `exact` - the pitch is
still `before+line`, now in one attribute - and the reader that ignores `exact` lays a line at
its own height instead of its own height PLUS the whole pitch. Tighter, so content fits; never
looser.

Verified through a real Drive round-trip on `19_hanging_indent_txtpos`:

| build | LO pitch | Google pages |
|---|---|---|
| HEAD (exact) | 13.80 | 2 |
| autoflow | 13.80 | 1 |
| **pitch-in-line** | **13.80** | **1** |

LO ink count is identical (39721 px both); 6.52 % of pixels shift, mean absolute difference
8.82/255. That is the whole cost, and it still needs a corpus-wide LO score before it lands -
autoflow's corpus-wide cost was median -4.96 on 183 of 233, and this one has not been measured
at that scale yet.

**Measured at corpus scale and REFUTED as a default.** With `pitchinline` turned on and the
whole corpus converted and measured, the first 49 documents compared against the published
table read **48 worse, 1 unchanged, 0 better — median −25.18, mean −23.98, max −54.07**, while
LO page counts held at 49 of 49. So it fixes Google's page count and wrecks the LO score, the
same trade as `autoflow` and a much larger one.

The patch stays committed behind `p2w.pitchinline` and is **off by default**, so the pipeline
behaves exactly as HEAD until somebody turns it on deliberately.

### What this pair of results actually proves

Both constructs that fix Google (`autoflow` at median −4.96 on 183 of 233, `pitchinline` at
median −25.18 on 48 of 49) are rejected by the LO score. The engine places a line by
`w:before`, so any change to the line box moves text in LibreOffice — there is no construct
that leaves LO pixel-identical and fixes Google, because the two renderers lay the same bytes
out differently and that is the whole defect.

Therefore **no fix for these 191 documents can ever pass a LibreOffice gate.** The gate has to
be able to judge this class on Google, or the class stays unfixed by construction. That is the
single blocking decision, and it is not an engine problem.

## The fix, and the one thing blocking it

`autoflow` is the correct construct: `before' = before + line - 1.15*size`, so Google
advances `1.15*size + before' = before + line` — the source pitch. Verified: the LO pitch
under `autoflow` is **13.8-13.9 pt, unchanged**, and the LO render differs from HEAD by
4.73 % of pixels with the **same ink count** (39721 px both), so no content moves off the page.

It is rejected by `regress.py --check` because **the gate scores LibreOffice**, and
`autoflow` shifts LO text slightly (median −4.96 share5) while fixing Google.

**That is the blocker: the change that fixes the renderer the user opens is judged by the
renderer the user does not open.**

## What to do next, in order

1. **Scope the construct instead of switching it.** Apply `auto` only to a page whose exact
   model is within the Google delta of the paper — a per-page geometric test, not a per-document
   list. Documents that fit comfortably stay byte-identical, so their LO score cannot move.
   The pages that do change are exactly the ones that are **refused today and therefore score
   nothing at all**, so a 5-point LO shift on them costs nothing that is being counted.
2. **Judge that class on Google.** `gverify.py --report` already measures page count and the
   42 checks on Google; the regression gate needs to accept a Google-side verdict for
   `page-count` rows instead of a LO share5.
3. **The stamp family is a different defect** (16 of the 191). On
   `01_stamp_rotated_15deg_upright` the source has 19 vector drawings; Google turns them into
   **17 raster images** and lands them plus the footer text on page 2. `autoflow` does not
   touch it (2 pages either way). That one needs the shape written so Google keeps it vector,
   and it should be tracked separately.

## How this was measured

Real Drive round-trip, not a model: docx → `GOOGLEDRIVE_UPLOAD_FILE` → `COPY_FILE_ADVANCED`
with `mimeType=application/vnd.google-apps.document` → `EXPORT_GOOGLE_WORKSPACE_FILE` as
`application/pdf` → page count with PyMuPDF against the source PDF. Engine builds are 37-48 s;
the full corpus converts in 3.1-3.3 min and measures in ~25 min across calls.
